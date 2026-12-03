#!/usr/bin/env python3
"""
Buduje talię fiszek Anki ze słownika pojęć (scripts/slownik.json):
  * docs/pliki/slownik-anki.apkg

Każde hasło daje dwie karty: „pojęcie → definicja” i „definicja → pojęcie”
(w drugiej karcie nazwa pojęcia jest w definicji zasłonięta). Karty dostają
etykiety lekcja-NN wyznaczone z odnośników w lekcjach (jak w docs/slownik.md).

Identyfikatory talii, modelu i notatek są stałe, więc ponowny import nowszej
wersji aktualizuje karty i zachowuje postępy nauki.

Wymaga: pip install genanki  (tylko lokalnie; plik wynikowy jest w repozytorium).
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

import genanki

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generuj import ROOT, klucz_pl, uzycia_hasel  # noqa: E402

OUT = ROOT / "docs" / "pliki" / "slownik-anki.apkg"
URL_SLOWNIKA = "https://belferit.github.io/testowanie-i-dokumentowanie/slownik/"

# Stałe identyfikatory – NIE zmieniać, bo import przestanie aktualizować istniejące karty.
ID_TALII = 1_733_210_401
ID_MODELU = 1_733_210_402

CSS = """
.card { font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; font-size: 20px;
        text-align: center; color: #1f2328; background: #fff; line-height: 1.45; padding: 0 12px; }
.nightMode.card, .night_mode .card { color: #e6edf3; background: #1e1e1e; }
.haslo { font-size: 1.5em; font-weight: 700; }
.ang { color: #6e7781; font-style: italic; margin-top: .3em; }
.opis { text-align: left; max-width: 38em; margin: 0 auto; }
.pytanie { color: #6e7781; font-size: .8em; margin-bottom: .8em; }
.lekcje, .zrodlo { color: #6e7781; font-size: .7em; margin-top: 1.2em; }
.zrodlo a { color: inherit; }
code { font-family: ui-monospace, Consolas, monospace; font-size: .9em;
       background: rgba(127,127,127,.15); padding: 0 .25em; border-radius: 3px; }
hr#answer { margin: 1em 0; }
"""

MODEL = genanki.Model(
    ID_MODELU,
    "Słownik – Testowanie i dokumentowanie",
    fields=[
        {"name": "Id"},
        {"name": "Hasło"},
        {"name": "Angielski"},
        {"name": "Definicja"},
        {"name": "DefinicjaUkryta"},
        {"name": "Lekcje"},
        {"name": "Link"},
    ],
    templates=[
        {
            "name": "Pojęcie → definicja",
            "qfmt": '<div class="pytanie">Co oznacza pojęcie?</div>'
                    '<div class="haslo">{{Hasło}}</div>'
                    '{{#Angielski}}<div class="ang">{{Angielski}}</div>{{/Angielski}}',
            "afmt": '{{FrontSide}}<hr id="answer"><div class="opis">{{Definicja}}</div>'
                    '{{#Lekcje}}<div class="lekcje">{{Lekcje}}</div>{{/Lekcje}}'
                    '<div class="zrodlo"><a href="{{Link}}">Słownik pojęć</a></div>',
        },
        {
            "name": "Definicja → pojęcie",
            "qfmt": '<div class="pytanie">Jakie to pojęcie?</div>'
                    '<div class="opis">{{DefinicjaUkryta}}</div>',
            "afmt": '{{FrontSide}}<hr id="answer"><div class="haslo">{{Hasło}}</div>'
                    '{{#Angielski}}<div class="ang">{{Angielski}}</div>{{/Angielski}}'
                    '{{#Lekcje}}<div class="lekcje">{{Lekcje}}</div>{{/Lekcje}}'
                    '<div class="zrodlo"><a href="{{Link}}">Słownik pojęć</a></div>',
        },
    ],
    css=CSS,
)


class Notatka(genanki.Note):
    @property
    def guid(self):  # stabilny GUID z identyfikatora hasła
        return genanki.guid_for("tida-slownik", self.fields[0])


def md_na_html(tekst: str) -> str:
    """Minimalny Markdown używany w słowniku: `kod`, **pogrubienie**, *kursywa*."""
    czesci = re.split(r"(`[^`]+`)", tekst)
    wynik = []
    for c in czesci:
        if c.startswith("`") and c.endswith("`") and len(c) > 1:
            wynik.append(f"<code>{html.escape(c[1:-1])}</code>")
        else:
            c = html.escape(c)
            c = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", c)
            c = re.sub(r"\*(.+?)\*", r"<i>\1</i>", c)
            wynik.append(c)
    return "".join(wynik)


def zaslon(tekst: str, haslo: str) -> str:
    """Zasłania w definicji nazwę pojęcia, także w odmianie (np. „testowania regresyjnego”)."""
    slowa = [re.escape(w[:-1] if len(w) > 4 else w) + r"\w*" for w in haslo.split()]
    return re.sub(r"(?<![\w`])" + r"\s+".join(slowa), "[…]", tekst, flags=re.I)


def main() -> int:
    hasla = json.loads((ROOT / "scripts" / "slownik.json").read_text(encoding="utf-8"))
    hasla.sort(key=lambda h: klucz_pl(h["haslo"]))
    uzycia = uzycia_hasel()

    talia = genanki.Deck(ID_TALII, "Testowanie i dokumentowanie aplikacji::Słownik pojęć")
    talia.description = (
        "Fiszki ze słownika pojęć kursu „Testowanie i dokumentowanie aplikacji” (INF.04). "
        f'<a href="{URL_SLOWNIKA}">Słownik online</a>'
    )
    for h in hasla:
        lekcje = sorted(uzycia.get(h["id"], []))
        ang = h.get("ang", "").strip().strip("*")
        talia.add_note(Notatka(
            model=MODEL,
            fields=[
                h["id"],
                html.escape(h["haslo"]),
                html.escape(ang),
                md_na_html(h["opis"]),
                md_na_html(zaslon(h["opis"], h["haslo"])),
                ("Lekcje: " + ", ".join(map(str, lekcje))) if lekcje else "",
                f"{URL_SLOWNIKA}#{h['id']}",
            ],
            tags=["tida-slownik"] + [f"lekcja-{n:02d}" for n in lekcje],
        ))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    genanki.Package(talia).write_to_file(OUT)
    print(f"Zapisano {OUT.relative_to(ROOT)}: {len(hasla)} haseł, {2 * len(hasla)} kart.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
