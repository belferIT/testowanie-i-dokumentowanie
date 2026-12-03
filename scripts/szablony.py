#!/usr/bin/env python3
"""
Buduje pliki do pobrania z szablonów w docs/szablony/*.md:
  * docs/szablony/pliki/<nazwa>.pdf    – wersja do druku,
  * docs/szablony/pliki/szablony-markdown.zip – wszystkie szablony jako pliki .md.

Wymaga: pip install reportlab  (tylko lokalnie; pliki wynikowe są w repozytorium).
Czcionka z polskimi znakami: DejaVu Sans (ścieżkę można zmienić w FONT_DIR).
"""
from __future__ import annotations

import re
import zipfile
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (HRFlowable, ListFlowable, ListItem, Paragraph, Preformatted,
                                SimpleDocTemplate, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "szablony"
OUT = SRC / "pliki"
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")

SZABLONY = [
    "przypadek-testowy", "scenariusz-testowy", "raport-z-bledu", "plan-testow",
    "szablon-readme", "instrukcja-uzytkownika", "dokumentacja-wdrozenia",
]

pdfmetrics.registerFont(TTFont("DV", str(FONT_DIR / "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DV-B", str(FONT_DIR / "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DV-I", str(FONT_DIR / "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont("DVM", str(FONT_DIR / "DejaVuSansMono.ttf")))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DV-B", italic="DV-I", boldItalic="DV-B")

S = {
    "body": ParagraphStyle("body", fontName="DV", fontSize=10.5, leading=14.5, alignment=TA_LEFT, spaceAfter=4),
    "cell": ParagraphStyle("cell", fontName="DV", fontSize=9.5, leading=12.5),
    "h1": ParagraphStyle("h1", fontName="DV-B", fontSize=17, leading=21, spaceAfter=8, textColor=colors.HexColor("#283593")),
    "h2": ParagraphStyle("h2", fontName="DV-B", fontSize=13, leading=17, spaceBefore=10, spaceAfter=5, textColor=colors.HexColor("#283593")),
    "h3": ParagraphStyle("h3", fontName="DV-B", fontSize=11.5, leading=15, spaceBefore=6, spaceAfter=3),
    "quote": ParagraphStyle("quote", fontName="DV", fontSize=10.5, leading=14.5, leftIndent=10,
                            borderColor=colors.HexColor("#9fa8da"), borderWidth=0, borderPadding=4,
                            backColor=colors.HexColor("#eef0fa")),
    "code": ParagraphStyle("code", fontName="DVM", fontSize=8.8, leading=11.5, backColor=colors.HexColor("#f4f4f4"),
                           borderPadding=5),
}


def inline(tekst: str) -> str:
    t = tekst.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"`([^`]+)`", r'<font name="DVM">\1</font>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<i>\1</i>", t)
    t = t.replace("[ ]", "☐")
    return t


def tabela(wiersze: list[str], szer: float):
    dane = []
    for w in wiersze:
        if re.match(r"^\|\s*:?-+", w):
            continue
        komorki = [k.strip() for k in w.strip().strip("|").split("|")]
        dane.append([Paragraph(inline("" if k == "[ ]" else k) or "&nbsp;", S["cell"]) for k in komorki])
    if not dane:
        return Spacer(1, 1)
    n = max(len(r) for r in dane)
    for r in dane:
        r += [Paragraph("", S["cell"])] * (n - len(r))
    t = Table(dane, colWidths=[szer / n] * n, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#9e9e9e")),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8eaf6")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def zrodlo_md(nazwa: str) -> str:
    """Treść szablonu do pobrania (README bez zewnętrznego bloku kodu)."""
    tekst = (SRC / f"{nazwa}.md").read_text(encoding="utf-8")
    if nazwa == "szablon-readme":
        m = re.search(r"```markdown\n(.*)\n```", tekst, re.S)
        if m:
            tekst = m.group(1).replace("\n    ", "\n").replace("    git clone", "git clone")
            # bloki wcięte zamieniamy na bloki ``` w pliku do pobrania
            tekst = re.sub(r"\n\n((?:(?:git|cd|dotnet) .*\n)+)", lambda mm: "\n\n```bash\n" + mm.group(1) + "```\n", tekst)
    return tekst


def pdf(nazwa: str) -> None:
    linie = zrodlo_md(nazwa).splitlines()
    szer = A4[0] - 36 * mm
    el = []
    i = 0
    while i < len(linie):
        l = linie[i]
        if l.startswith("```"):
            blok = []
            i += 1
            while i < len(linie) and not linie[i].startswith("```"):
                blok.append(linie[i])
                i += 1
            el.append(Preformatted("\n".join(blok), S["code"]))
            el.append(Spacer(1, 4))
        elif l.startswith("|"):
            blok = []
            while i < len(linie) and linie[i].startswith("|"):
                blok.append(linie[i])
                i += 1
            el.append(tabela(blok, szer))
            el.append(Spacer(1, 6))
            continue
        elif re.match(r"^\s*(- |\d+\. )", l):
            punkty, numerowana = [], bool(re.match(r"^\s*\d+\. ", l))
            while i < len(linie) and re.match(r"^\s*(- |\d+\. )", linie[i]):
                tekst = re.sub(r"^\s*(- |\d+\. )", "", linie[i])
                punkty.append(ListItem(Paragraph(inline(tekst), S["body"]), leftIndent=14))
                i += 1
            el.append(ListFlowable(punkty, bulletType="1" if numerowana else "bullet", start="1" if numerowana else None,
                                   bulletFontName="DV", bulletFontSize=9.5, leftIndent=14))
            continue
        elif l.startswith("### "):
            el.append(Paragraph(inline(l[4:]), S["h3"]))
        elif l.startswith("## "):
            el.append(Paragraph(inline(l[3:]), S["h2"]))
        elif l.startswith("# "):
            el.append(Paragraph(inline(l[2:]), S["h1"]))
        elif l.startswith(">"):
            el.append(Paragraph(inline(l.lstrip("> ")), S["quote"]))
        elif l.strip() == "---":
            el.append(HRFlowable(width="100%", color=colors.HexColor("#bdbdbd"), spaceBefore=4, spaceAfter=6))
        elif l.strip().startswith("!["):
            el.append(Paragraph("<i>[miejsce na zrzut ekranu]</i>", S["body"]))
        elif l.strip():
            el.append(Paragraph(inline(l), S["body"]))
        i += 1

    def stopka(canvas, doc):
        canvas.saveState()
        canvas.setFont("DV", 8)
        canvas.setFillColor(colors.HexColor("#757575"))
        canvas.drawString(18 * mm, 10 * mm, "Testowanie i dokumentowanie aplikacji – szablon")
        canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"strona {doc.page}")
        canvas.restoreState()

    OUT.mkdir(exist_ok=True)
    doc = SimpleDocTemplate(str(OUT / f"{nazwa}.pdf"), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=16 * mm, bottomMargin=18 * mm, title=linie[0].lstrip("# "),
                            author="Testowanie i dokumentowanie aplikacji")
    doc.build(el, onFirstPage=stopka, onLaterPages=stopka)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    with zipfile.ZipFile(OUT / "szablony-markdown.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for n in SZABLONY:
            pdf(n)
            nazwa_pliku = "README.md" if n == "szablon-readme" else f"{n}.md"
            z.writestr(nazwa_pliku, zrodlo_md(n))
    print("Gotowe:", ", ".join(p.name for p in sorted(OUT.iterdir())))


if __name__ == "__main__":
    main()
