#!/usr/bin/env python3
"""
Generator i walidator kursu „Testowanie i dokumentowanie aplikacji”.

Jedno źródło prawdy: lista kryteriów i rozkład materiału poniżej.
Skrypt:
  * generuje docs/mapa-kursu.md, docs/zgodnosc-z-podstawa.md, docs/quiz/index.json,
  * tworzy strony-zaślepki dla lekcji, które jeszcze nie mają treści,
  * sprawdza pokrycie wszystkich kryteriów INF.04.8,
  * sprawdza, czy każda lekcja cytuje dosłownie swoje kryteria,
  * waliduje pliki quizów (4 odpowiedzi, jedna poprawna, unikalne id…).

Użycie:
  python scripts/generuj.py           # generuj + sprawdź
  python scripts/generuj.py --check   # tylko sprawdź (np. w CI); kod 1 przy błędach
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
LEKCJE = DOCS / "lekcje"
QUIZ = DOCS / "quiz"
ZNACZNIK_SZKIELETU = "<!-- SZKIELET: plik wygenerowany automatycznie, zastąp treścią lekcji -->"

# --------------------------------------------------------------------------
# Podstawa programowa – cytaty dosłowne
# --------------------------------------------------------------------------
EFEKTY_8 = {
    "INF.04.8.1": "przeprowadza walidację kodu programu",
    "INF.04.8.2": "dokumentuje tworzoną aplikację",
    "INF.04.8.3": "przeprowadza testy",
}

KRYTERIA: dict[str, str] = {
    "INF.04.8.1.1": "dobiera narzędzia i środowisko do testowania programów",
    "INF.04.8.1.2": "wykonuje testy tworzonych programów",
    "INF.04.8.1.3": "identyfikuje błędy w tworzonych programach",
    "INF.04.8.1.4": "poprawia błędy w tworzonych programach, skryptach",
    "INF.04.8.1.5": "optymalizuje kod źródłowy",
    "INF.04.8.2.1": "stosuje komentarze w kodzie źródłowym programu",
    "INF.04.8.2.2": "pisze dokumentację kodu",
    "INF.04.8.2.3": "pisze dokumenty pomocy programu",
    "INF.04.8.2.4": "pisze instrukcję użytkownika aplikacji",
    "INF.04.8.2.5": "pisze instrukcję użytkownika programu",
    "INF.04.8.2.6": "pisze dokumentację wdrożenia projektu",
    "INF.04.8.2.7": "przygotowuje dokumentację z wykonanych testów",
    "INF.04.8.3.1": "charakteryzuje metodyki testowania",
    "INF.04.8.3.2": "przygotowuje testy funkcjonalne i niefunkcjonalne",
    "INF.04.8.3.3": "przeprowadza testy funkcjonalne",
    "INF.04.8.3.4": "przeprowadza testy w kolejnych fazach projektu informatycznego",
    "INF.04.8.3.5": "przeprowadza testy niefunkcjonalne: użyteczności, wydajnościowe, obciążeniowe, zgodności, bezpieczeństwa",
    "INF.04.8.3.6": "korzysta z systemów raportowania błędów, np. BugZilla, JIRA",
    "INF.04.8.3.7": "przeprowadza testy interfejsu",
    "INF.04.8.3.8": "testuje prototyp projektu interfejsu",
    "INF.04.8.3.9": "przygotowuje środowiska testowe",
    "INF.04.8.3.10": "planuje scenariusze testowania aplikacji",
    "INF.04.8.3.11": "pisze scenariusze testowania aplikacji",
    "INF.04.8.3.12": "raportuje błędy po przeprowadzonych testach",
    "INF.04.8.3.13": "automatyzuje proces testowania",
    "INF.04.8.3.14": "testuje aplikację",
    "INF.04.8.3.15": "weryfikuje zgodność aplikacji z oczekiwaniami klienta",
    # powiązane z innych jednostek
    "INF.04.3.5.4": "korzysta z systemu kontroli wersji, np. Git",
    "INF.04.4.1.2": "charakteryzuje zadania kompilatora, interpretera, debuggera",
    "INF.04.4.1.3": "analizuje błędy w kodzie za pomocą debuggera",
    "INF.04.11.3.6": "opracowuje dokumentację dotyczącą realizacji zadania według panujących standardów",
    "INF.04.11.4.1": "kontroluje efekty pracy zespołu",
}

POWIAZANE_JEDNOSTKI = {
    "INF.04.3": "Programowanie aplikacji (kontrola wersji)",
    "INF.04.4": "Programowanie obiektowe / narzędzia programisty",
    "INF.04.11": "Kompetencje personalne i społeczne / organizacja pracy",
}

# --------------------------------------------------------------------------
# Rozkład materiału
# --------------------------------------------------------------------------
def K(*kody: str) -> list[str]:
    return ["INF.04." + k for k in kody]

ROZKLAD = [
    # nr, temat, kryteria, typ
    (1, "Jakość oprogramowania; błąd, defekt, awaria", K("8.1.3"), "lekcja"),
    (2, "Testowanie w cyklu życia oprogramowania, model V", K("8.3.4"), "lekcja"),
    (3, "Metodyki testowania: czarna i biała skrzynka, testy statyczne i dynamiczne", K("8.3.1"), "lekcja"),
    (4, "Poziomy testów: jednostkowe, integracyjne, systemowe, akceptacyjne", K("8.3.1", "8.3.4"), "lekcja"),
    (5, "Testy funkcjonalne i niefunkcjonalne", K("8.3.2", "8.3.3"), "lekcja"),
    (6, "Projektowanie przypadków testowych: klasy równoważności, wartości brzegowe", K("8.3.10", "8.3.11"), "lekcja"),
    (7, "Plan testów i scenariusze testowe", K("8.3.10", "8.3.11"), "lekcja"),
    (8, "Środowiska i narzędzia testowe", K("8.1.1", "8.3.9"), "lekcja"),
    (9, "Debugowanie: debugger, pułapki, praca krokowa", K("4.1.2", "4.1.3", "8.1.3"), "lekcja"),
    (10, "Typowe błędy w kodzie i ich poprawianie", K("8.1.3", "8.1.4"), "lekcja"),
    (11, "Testy jednostkowe i asercje (xUnit)", K("8.1.2", "8.3.3"), "lekcja"),
    (12, "TDD i pokrycie kodu testami", K("8.1.2", "8.3.14"), "lekcja"),
    (13, "Testy integracyjne, atrapy (mock, stub)", K("8.3.4"), "lekcja"),
    (14, "Automatyzacja testów i ciągła integracja", K("8.3.13"), "lekcja"),
    (15, "Sprawdzian 1 (lekcje 1–14)", [], "sprawdzian:1-14"),
    (16, "Testy interfejsu i testowanie prototypu", K("8.3.7", "8.3.8"), "lekcja"),
    (17, "Testy użyteczności", K("8.3.5"), "lekcja"),
    (18, "Testy wydajnościowe i obciążeniowe", K("8.3.5"), "lekcja"),
    (19, "Testy zgodności i bezpieczeństwa", K("8.3.5"), "lekcja"),
    (20, "Zgłaszanie i raportowanie błędów (Jira, Bugzilla, GitHub Issues)", K("8.3.6", "8.3.12"), "lekcja"),
    (21, "Testy akceptacyjne i zgodność z oczekiwaniami klienta", K("8.3.15"), "lekcja"),
    (22, "Optymalizacja i refaktoryzacja kodu", K("8.1.5"), "lekcja"),
    (23, "Sprawdzian 2 (lekcje 16–22)", [], "sprawdzian:16-22"),
    (24, "Komentarze w kodzie: kiedy i jak", K("8.2.1"), "lekcja"),
    (25, "Dokumentacja kodu i jej generowanie (XML doc, DocFX, Doxygen, Javadoc)", K("8.2.2"), "lekcja"),
    (26, "Dokumentacja z wykonanych testów", K("8.2.7"), "lekcja"),
    (27, "Pomoc programu i instrukcja użytkownika", K("8.2.3", "8.2.4", "8.2.5"), "lekcja"),
    (28, "Dokumentacja wdrożenia projektu", K("8.2.6"), "lekcja"),
    (29, "Git w testowaniu i dokumentowaniu (README, CHANGELOG, wersjonowanie)", K("3.5.4"), "lekcja"),
    (30, "Praca zespołowa: standardy dokumentacji, kontrola jakości", K("11.3.6", "11.4.1"), "lekcja"),
    (31, "Sprawdzian 3 (lekcje 24–30)", [], "sprawdzian:24-30"),
    (32, "Powtórka przed egzaminem INF.04 – test próbny", [], "powtorka"),
]


def kotwica(kod: str) -> str:
    return kod.lower().replace(".", "-")


def krotki(kod: str) -> str:
    """INF.04.8.3.10 -> 8.3.10"""
    return kod.replace("INF.04.", "")


def plik_lekcji(nr: int) -> Path:
    return LEKCJE / f"lekcja-{nr:02d}.md"


def plik_quizu(nr: int) -> Path:
    return QUIZ / f"lekcja-{nr:02d}.json"


def wczytaj_quiz(nr: int) -> list | None:
    p = plik_quizu(nr)
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def czy_szkielet(nr: int) -> bool:
    p = plik_lekcji(nr)
    return (not p.exists()) or ZNACZNIK_SZKIELETU in p.read_text(encoding="utf-8")


def pokrycie() -> dict[str, list[int]]:
    wynik: dict[str, list[int]] = {k: [] for k in KRYTERIA}
    for nr, _t, kryt, typ in ROZKLAD:
        for k in kryt:
            wynik[k].append(nr)
    return wynik


# --------------------------------------------------------------------------
# Generowanie
# --------------------------------------------------------------------------
def blok_efektu(kryteria: list[str]) -> str:
    """Blok „Efekt z podstawy programowej” – wspólny dla lekcji i zaślepek."""
    linie = ['<div class="efekt-pp" markdown>', "", "**Efekt z podstawy programowej**", ""]
    for k in kryteria:
        nadrzedny = ".".join(k.split(".")[:4])
        ef = EFEKTY_8.get(nadrzedny)
        if ef:
            linie.append(
                f'<span class="kod-kryterium">{k}</span> – Efekt {k.split(".")[3]}. {ef}: '
                f"„{KRYTERIA[k]}”  "
            )
        else:
            linie.append(f'<span class="kod-kryterium">{k}</span> – „{KRYTERIA[k]}”  ')
    linie += ["", "</div>"]
    return "\n".join(linie)


def generuj_zaslepke(nr: int, temat: str, kryteria: list[str]) -> str:
    return f"""{ZNACZNIK_SZKIELETU}
# Lekcja {nr}. {temat}

{blok_efektu(kryteria)}

!!! info "Lekcja w przygotowaniu"
    Treść tej lekcji jest w przygotowaniu. Wróć do [mapy kursu](../mapa-kursu.md).
"""


def generuj_mape() -> str:
    linie = [
        "# Mapa kursu",
        "",
        "Przedmiot: **Testowanie i dokumentowanie aplikacji** [zt], klasa IV, 1 godz. tygodniowo, **32 godziny**.",
        "Kolumna *Kryteria* odsyła do strony [Zgodność z podstawą programową](zgodnosc-z-podstawa.md).",
        "",
        "| Nr | Temat | Kryteria | Pytania |",
        "|---:|---|---|:---:|",
    ]
    for nr, temat, kryt, typ in ROZKLAD:
        link = f"[{temat}](lekcje/lekcja-{nr:02d}.md)"
        if typ.startswith("sprawdzian"):
            link = f"**{link}**"
            kr = "—"
            pyt = "20 losowych"
        elif typ == "powtorka":
            kr = "całość"
            pyt = "40 losowych"
        else:
            kr = ", ".join(f"[{krotki(k)}](zgodnosc-z-podstawa.md#{kotwica(k)})" for k in kryt)
            q = wczytaj_quiz(nr)
            pyt = str(len(q)) if q else "w przygot."
            if czy_szkielet(nr):
                link += " *(w przygotowaniu)*"
        linie.append(f"| {nr} | {link} | {kr} | {pyt} |")
    linie += [
        "",
        '!!! tip "Jak korzystać z kursu"',
        "    Po każdej lekcji rozwiąż quiz **Sprawdź się**. Wynik zapisuje się w Twojej przeglądarce. "
        "Przed sprawdzianem przejrzyj [słownik pojęć](slownik.md) i rozwiąż pytania z [banku pytań](bank-pytan.md).",
        "",
    ]
    return "\n".join(linie)


def generuj_zgodnosc() -> str:
    pk = pokrycie()
    kryt8 = [k for k in KRYTERIA if k.startswith("INF.04.8.")]
    pokryte = [k for k in kryt8 if pk[k]]
    linie = [
        "# Zgodność z podstawą programową",
        "",
        "Zawód **technik programista 351406**, kwalifikacja **INF.04. Projektowanie, programowanie i testowanie aplikacji**, "
        "jednostka efektów kształcenia **INF.04.8. Testowanie i dokumentowanie aplikacji**.",
        "",
    ]
    if len(pokryte) == len(kryt8):
        linie += [
            f'!!! success "Pokrycie: {len(pokryte)} / {len(kryt8)} kryteriów INF.04.8"',
            "    Każde kryterium weryfikacji z jednostki INF.04.8 jest realizowane co najmniej na jednej lekcji. "
            "Lekcje sprawdzianów i powtórki (15, 23, 31, 32) nie są liczone do pokrycia.",
            "",
        ]
    else:
        brak = ", ".join(krotki(k) for k in kryt8 if not pk[k])
        linie += [
            f'!!! failure "Pokrycie: {len(pokryte)} / {len(kryt8)} kryteriów INF.04.8"',
            f"    Brak lekcji dla: {brak}.",
            "",
        ]

    def wiersz(k: str) -> str:
        lekcje = pk[k]
        linki = ", ".join(f"[{n}](lekcje/lekcja-{n:02d}.md)" for n in lekcje) or "—"
        znak = '<span class="ok" title="pokryte">✔</span>' if lekcje else '<span class="brak" title="brak">✘</span>'
        return f'| <span id="{kotwica(k)}"></span>{znak}&nbsp;{krotki(k)} | {KRYTERIA[k]} | {linki} |'

    for ef, opis in EFEKTY_8.items():
        nr_ef = ef.split(".")[-1]
        linie += [
            f"## Efekt {nr_ef}. {opis}",
            "",
            "| Kryterium | Treść (cytat) | Lekcje |",
            "|---|---|---|",
        ]
        linie += [wiersz(k) for k in kryt8 if k.startswith(ef + ".")]
        linie.append("")

    linie += [
        "## Powiązane kryteria z innych jednostek INF.04",
        "",
        "| Kryterium | Treść (cytat) | Lekcje |",
        "|---|---|---|",
    ]
    linie += [wiersz(k) for k in KRYTERIA if not k.startswith("INF.04.8.")]
    linie += [
        "",
        "## Lekcje sprawdzające",
        "",
        "| Lekcja | Zakres |",
        "|---|---|",
        "| [15. Sprawdzian 1](lekcje/lekcja-15.md) | lekcje 1–14 |",
        "| [23. Sprawdzian 2](lekcje/lekcja-23.md) | lekcje 16–22 |",
        "| [31. Sprawdzian 3](lekcje/lekcja-31.md) | lekcje 24–30 |",
        "| [32. Powtórka – test próbny](lekcje/lekcja-32.md) | cała jednostka INF.04.8 |",
        "",
    ]
    return "\n".join(linie)


ALFABET = "aąbcćdeęfghijklłmnńoópqrsśtuvwxyzźż"


def klucz_pl(tekst: str) -> list[int]:
    return [ALFABET.index(c) if c in ALFABET else 100 + ord(c) for c in tekst.lower()]


def uzycia_hasel() -> dict[str, set[int]]:
    """Numery lekcji, które linkują do danego hasła słownika (id hasła -> zbiór numerów)."""
    uzycia: dict[str, set[int]] = {}
    for nr, *_ in ROZKLAD:
        p = plik_lekcji(nr)
        if p.exists():
            for kot in re.findall(r"slownik\.md#([a-z0-9-]+)", p.read_text(encoding="utf-8")):
                uzycia.setdefault(kot, set()).add(nr)
    return uzycia


def generuj_slownik() -> tuple[str, int]:
    """Słownik z scripts/slownik.json; lekcje przy haśle wyznaczane z odnośników w lekcjach."""
    hasla = json.loads((ROOT / "scripts" / "slownik.json").read_text(encoding="utf-8"))
    uzycia = uzycia_hasel()
    hasla.sort(key=lambda h: klucz_pl(h["haslo"]))
    litery = []
    for h in hasla:
        l = h["haslo"][0].upper()
        if l not in litery:
            litery.append(l)
    linie = [
        "---",
        "hide:",
        "  - toc",
        "---",
        "",
        "# Słownik pojęć",
        "",
        f"Słownik zawiera **{len(hasla)} haseł**. Terminologia jest zgodna z sylabusem ISTQB (w polskim tłumaczeniu), "
        "z angielskim odpowiednikiem w nawiasie. Przy każdym haśle są odnośniki do lekcji, w których pojęcie się pojawia.",
        "",
        '!!! tip "Fiszki Anki"',
        "    Wszystkie hasła słownika są też dostępne jako talia fiszek do programu [Anki](https://apps.ankiweb.net/) "
        "(komputer, AnkiDroid, AnkiMobile). Każde hasło daje dwie karty: *pojęcie → definicja* oraz *definicja → pojęcie*; "
        "karty mają etykiety z numerami lekcji.",
        "",
        "    [:material-download: Pobierz talię (.apkg)](pliki/slownik-anki.apkg){ .md-button }",
        "",
        "    Plik otwórz w Anki (*Plik → Importuj*). Ponowny import nowszej wersji aktualizuje karty i zachowuje postępy nauki.",
        "",
        "**Litery:** " + " · ".join(f"[{l}](#litera-{klucz_kotwicy(l)})" for l in litery),
        "",
    ]
    biezaca = None
    for h in hasla:
        l = h["haslo"][0].upper()
        if l != biezaca:
            biezaca = l
            linie += [f"## {l} {{#litera-{klucz_kotwicy(l)}}}", ""]
        ang = f"({h['ang']}) " if h.get("ang") else ""
        lekcje = sorted(uzycia.get(h["id"], []))
        odn = (" → " + ", ".join(f"[Lekcja {n}](lekcje/lekcja-{n:02d}.md)" for n in lekcje)) if lekcje else ""
        linie += [f"### {h['haslo']} {{#{h['id']}}}", f"{ang}{h['opis']}{odn}", ""]
    return "\n".join(linie), len(hasla)


def klucz_kotwicy(litera: str) -> str:
    zamiana = {"Ą": "a1", "Ć": "c1", "Ę": "e1", "Ł": "l1", "Ń": "n1", "Ó": "o1", "Ś": "s1", "Ź": "z1", "Ż": "z2"}
    return zamiana.get(litera, litera.lower())


def generuj_indeks() -> dict:
    pliki = []
    for nr, temat, kryt, typ in ROZKLAD:
        q = wczytaj_quiz(nr)
        if q:
            pliki.append({"lekcja": nr, "temat": temat, "plik": plik_quizu(nr).name, "liczba": len(q)})
    return {"pliki": pliki, "razem": sum(p["liczba"] for p in pliki)}


# --------------------------------------------------------------------------
# Walidacja
# --------------------------------------------------------------------------
def waliduj() -> tuple[list[str], list[str]]:
    bledy: list[str] = []
    ostrz: list[str] = []

    pk = pokrycie()
    for k in KRYTERIA:
        if k.startswith("INF.04.8.") and not pk[k]:
            bledy.append(f"Kryterium {k} nie jest przypisane do żadnej lekcji.")

    hasla = {h["id"] for h in json.loads((ROOT / "scripts" / "slownik.json").read_text(encoding="utf-8"))}
    if len(hasla) < 60:
        bledy.append(f"Słownik ma {len(hasla)} haseł (wymagane co najmniej 60).")
    for nr, *_ in ROZKLAD:
        p = plik_lekcji(nr)
        if p.exists():
            for kot in set(re.findall(r"slownik\.md#([a-z0-9-]+)", p.read_text(encoding="utf-8"))):
                if kot not in hasla:
                    bledy.append(f"Lekcja {nr}: odnośnik do nieistniejącego hasła słownika #{kot}.")

    ids: set[str] = set()
    for nr, temat, kryt, typ in ROZKLAD:
        p = plik_lekcji(nr)
        if not p.exists():
            bledy.append(f"Brak pliku {p.relative_to(ROOT)}")
            continue
        tresc = p.read_text(encoding="utf-8")
        for k in kryt:
            if KRYTERIA[k] not in tresc:
                bledy.append(f"Lekcja {nr}: brak dosłownego cytatu kryterium {k}.")
        if typ == "lekcja" and not czy_szkielet(nr):
            if f'data-src="../quiz/lekcja-{nr:02d}.json"' not in tresc:
                bledy.append(f"Lekcja {nr}: brak znacznika quizu.")
            if "../slownik.md#" not in tresc:
                ostrz.append(f"Lekcja {nr}: brak odnośników do słownika.")

        q = wczytaj_quiz(nr)
        if q is None:
            if typ == "lekcja" and not czy_szkielet(nr):
                bledy.append(f"Lekcja {nr}: brak pliku quizu.")
            continue
        if typ == "lekcja" and not czy_szkielet(nr) and not (8 <= len(q) <= 10):
            ostrz.append(f"Lekcja {nr}: quiz ma {len(q)} pytań (oczekiwane 8–10).")
        for i, pyt in enumerate(q):
            gdzie = f"{plik_quizu(nr).name}[{i}]"
            for pole in ("id", "lekcja", "kryterium", "pytanie", "odpowiedzi", "poprawna", "wyjasnienie"):
                if pole not in pyt:
                    bledy.append(f"{gdzie}: brak pola '{pole}'.")
            if pyt.get("id") in ids:
                bledy.append(f"{gdzie}: powtórzone id {pyt.get('id')}.")
            ids.add(pyt.get("id"))
            if pyt.get("lekcja") != nr:
                bledy.append(f"{gdzie}: pole lekcja={pyt.get('lekcja')} ≠ {nr}.")
            odp = pyt.get("odpowiedzi", [])
            if len(odp) != 4:
                bledy.append(f"{gdzie}: wymagane 4 odpowiedzi, jest {len(odp)}.")
            if len(set(o.strip().lower() for o in odp)) != len(odp):
                bledy.append(f"{gdzie}: powtórzone odpowiedzi.")
            if not isinstance(pyt.get("poprawna"), int) or not 0 <= pyt.get("poprawna", -1) <= 3:
                bledy.append(f"{gdzie}: pole poprawna musi być liczbą 0–3.")
            if pyt.get("kryterium") not in KRYTERIA:
                bledy.append(f"{gdzie}: nieznane kryterium {pyt.get('kryterium')}.")
            elif kryt and pyt.get("kryterium") not in kryt:
                ostrz.append(f"{gdzie}: kryterium {pyt.get('kryterium')} spoza kryteriów lekcji.")
            if re.search(r"\b(odpowied\w*|wariant\w*)\s+[ABCD]\b", pyt.get("wyjasnienie", ""), re.I):
                ostrz.append(f"{gdzie}: wyjaśnienie odwołuje się do litery – odpowiedzi w testach są tasowane.")
            if len(pyt.get("wyjasnienie", "")) < 40:
                ostrz.append(f"{gdzie}: bardzo krótkie wyjaśnienie.")
    return bledy, ostrz


def main() -> int:
    tylko_sprawdz = "--check" in sys.argv
    if not tylko_sprawdz:
        LEKCJE.mkdir(parents=True, exist_ok=True)
        for nr, temat, kryt, typ in ROZKLAD:
            if typ == "lekcja" and czy_szkielet(nr):
                plik_lekcji(nr).write_text(generuj_zaslepke(nr, temat, kryt), encoding="utf-8")
            elif kryt and plik_lekcji(nr).exists():
                # Odśwież blok z cytatem kryteriów między znacznikami EFEKT.
                t = plik_lekcji(nr).read_text(encoding="utf-8")
                nowy = re.sub(
                    r"<!-- EFEKT:START -->.*?<!-- EFEKT:END -->",
                    lambda _m: "<!-- EFEKT:START -->\n" + blok_efektu(kryt) + "\n<!-- EFEKT:END -->",
                    t,
                    flags=re.S,
                )
                if nowy != t:
                    plik_lekcji(nr).write_text(nowy, encoding="utf-8")
        (DOCS / "mapa-kursu.md").write_text(generuj_mape(), encoding="utf-8")
        (DOCS / "zgodnosc-z-podstawa.md").write_text(generuj_zgodnosc(), encoding="utf-8")
        tresc_slownika, _ = generuj_slownik()
        (DOCS / "slownik.md").write_text(tresc_slownika, encoding="utf-8")
        (QUIZ / "index.json").write_text(
            json.dumps(generuj_indeks(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    bledy, ostrz = waliduj()
    for o in ostrz:
        print("OSTRZEŻENIE:", o)
    for b in bledy:
        print("BŁĄD:", b)
    idx = generuj_indeks()
    wszystkie = sum(1 for *_x, typ in ROZKLAD if typ == "lekcja")
    gotowe = sum(1 for nr, _t, _k, typ in ROZKLAD if typ == "lekcja" and not czy_szkielet(nr))
    _, ile_hasel = generuj_slownik()
    print(f"Lekcje z treścią: {gotowe}/{wszystkie} · pytań w banku: {idx['razem']} · haseł w słowniku: {ile_hasel} · "
          f"błędy: {len(bledy)} · ostrzeżenia: {len(ostrz)}")
    return 1 if bledy else 0


if __name__ == "__main__":
    sys.exit(main())
