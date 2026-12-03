# Testowanie i dokumentowanie aplikacji

Strona z materiałami teoretycznymi do przedmiotu **„Testowanie i dokumentowanie aplikacji”** (technikum, zawód technik programista 351406, kwalifikacja INF.04, klasa IV, 32 godziny).

Strona: <https://belferit.github.io/testowanie-i-dokumentowanie/>

## Uruchomienie lokalne

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/generuj.py          # mapa kursu, zgodność, indeks quizów, kontrola treści
mkdocs serve                       # http://127.0.0.1:8000
```

Przed wysłaniem zmian:

```bash
python scripts/generuj.py --check
mkdocs build --strict
```

## Publikacja

Każdy `push` do gałęzi `main` uruchamia workflow `.github/workflows/deploy.yml`, który sprawdza treść, buduje stronę w trybie `--strict` i publikuje ją na GitHub Pages.

Jednorazowo w repozytorium: **Settings → Pages → Build and deployment → Source: GitHub Actions**.

## Struktura

| Ścieżka | Zawartość |
|---|---|
| `mkdocs.yml` | konfiguracja MkDocs + Material, nawigacja |
| `docs/lekcje/lekcja-NN.md` | lekcje 1–32 (szablon: `szablon-lekcji.md`) |
| `docs/quiz/lekcja-NN.json` | pytania do lekcji |
| `docs/quiz/index.json` | lista plików z pytaniami (generowana) |
| `docs/js/quiz.js` | quiz w czystym JavaScripcie |
| `docs/css/extra.css` | style (quiz, kontrast, telefon) |
| `docs/mapa-kursu.md`, `docs/zgodnosc-z-podstawa.md` | strony generowane przez `scripts/generuj.py` |
| `docs/slownik.md` | słownik – **generowany** z `scripts/slownik.json` (lekcje przy hasłach dobierane automatycznie) |
| `docs/bank-pytan.md`, `docs/egzamin-probny.md` | bank pytań i egzamin próbny |
| `docs/szablony/` | szablony dokumentów; PDF i ZIP w `pliki/` buduje `scripts/szablony.py` (wymaga `reportlab`) |
| `docs/pliki/slownik-anki.apkg` | talia fiszek Anki ze słownika (2 karty na hasło, etykiety `lekcja-NN`) – buduje `scripts/anki.py` (wymaga `genanki`); po zmianie słownika uruchom `python scripts/anki.py` |
| `scripts/generuj.py` | rozkład materiału, kryteria podstawy programowej, generowanie stron, walidacja |

## Format pytania

```json
{
  "id": "L05-01",
  "lekcja": 5,
  "kryterium": "INF.04.8.3.2",
  "pytanie": "Treść pytania (można użyć `kodu` i bloków ```kodu```)",
  "odpowiedzi": ["A", "B", "C", "D"],
  "poprawna": 0,
  "wyjasnienie": "Dlaczego poprawna jest poprawna, a pozostałe nie. Bez odwołań do liter – w testach odpowiedzi są tasowane."
}
```

## Quiz na stronie

```html
<!-- lekcja: natychmiastowa ocena i wyjaśnienie -->
<div class="quiz" data-src="../quiz/lekcja-05.json"></div>

<!-- sprawdzian: 20 pytań z lekcji 1–14, 20 minut -->
<div class="quiz" data-mode="test" data-index="../quiz/index.json"
     data-lekcje="1-14" data-count="20" data-time="20" data-pass="50"></div>

<!-- bank pytań z filtrem -->
<div class="quiz" data-mode="bank" data-index="quiz/index.json"></div>
```

## Zasady merytoryczne

- Treści i pytania są autorskie – nie kopiujemy pytań z arkuszy CKE ani tekstów z podręczników.
- Terminologia zgodna z ISTQB (polskie tłumaczenie), przy pierwszym użyciu angielski odpowiednik.
- Każde pytanie ma dokładnie jedną poprawną odpowiedź i wiarygodne dystraktory.
