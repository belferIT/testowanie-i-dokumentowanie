# Lekcja 27. Pomoc programu i instrukcja użytkownika

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.2.3</span> – Efekt 2. dokumentuje tworzoną aplikację: „pisze dokumenty pomocy programu”  
<span class="kod-kryterium">INF.04.8.2.4</span> – Efekt 2. dokumentuje tworzoną aplikację: „pisze instrukcję użytkownika aplikacji”  
<span class="kod-kryterium">INF.04.8.2.5</span> – Efekt 2. dokumentuje tworzoną aplikację: „pisze instrukcję użytkownika programu”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz wymienić formy pomocy wbudowanej w program, zaplanować układ instrukcji użytkownika aplikacji i programu oraz pisać instrukcje zrozumiałe dla osoby, która nie zna kodu.

## Teoria w pigułce

### Dokumentacja dla użytkownika

Dokumentacja kodu (lekcja 25) jest dla programistów. [**Dokumentacja użytkownika**](../slownik.md#instrukcja-uzytkownika) jest dla osób, które **korzystają** z programu: chcą wykonać zadanie, a nie wiedzieć, jak działa kod. Ma dwie formy:

| | [**Pomoc programu**](../slownik.md#pomoc-programu) | **Instrukcja użytkownika** |
|---|---|---|
| Ang. | *online help, in-app help* | *user manual, user guide* |
| Gdzie | **wewnątrz** programu lub na stronie pomocy | osobny dokument (PDF, strona WWW, wydruk) |
| Kiedy czytana | w chwili problemu, przy konkretnym ekranie | przed rozpoczęciem pracy lub do nauki |
| Długość | krótkie fragmenty | pełny opis |

### Formy pomocy programu

- [**pomoc kontekstowa**](../slownik.md#pomoc-kontekstowa) – klawisz ++f1++ lub ikona „?” otwiera opis **bieżącego** ekranu lub pola,
- **podpowiedzi** (*tooltips*) po najechaniu na przycisk,
- **teksty pomocnicze** przy polach formularza (np. „Format: 00-000”),
- **samouczek** przy pierwszym uruchomieniu (*onboarding*), kreatory krok po kroku,
- **FAQ** – najczęściej zadawane pytania,
- w programach konsolowych: parametr `--help` (`-h`, `/?`) wypisujący składnię i opcje,
- pomoc online z wyszukiwarką, filmy instruktażowe.

### Instrukcja użytkownika aplikacji i programu

Podstawa programowa wymienia osobno instrukcję **aplikacji** i **programu**. W praktyce mają ten sam układ. Różnią się szczegółami:

- **aplikacja** (internetowa, mobilna) – logowanie i konto, praca w przeglądarce lub na telefonie, uprawnienia (np. dostęp do aparatu), aktualizacje ze sklepu,
- **program** (desktopowy, konsolowy) – instalacja, wymagania sprzętowe, uruchamianie, parametry wiersza poleceń, pliki konfiguracyjne.

Typowy układ instrukcji:

1. Strona tytułowa (nazwa, **wersja programu**, data) i spis treści.
2. **Wprowadzenie** – do czego służy program i dla kogo jest instrukcja.
3. **Wymagania** – system, przeglądarka, sprzęt, konto.
4. **Instalacja i pierwsze uruchomienie** (dla aplikacji – rejestracja i logowanie).
5. **Opis interfejsu** – główne ekrany z opisanymi zrzutami.
6. **Opis funkcji** – zadania użytkownika krok po kroku („Jak dodać ucznia”, „Jak wyeksportować oceny”).
7. **Rozwiązywanie problemów** i komunikaty o błędach – co oznaczają, co zrobić.
8. FAQ, słowniczek pojęć, kontakt z pomocą techniczną.

### Jak pisać dla użytkownika

- pisz dla **konkretnego odbiorcy** – język ucznia, nauczyciela, księgowej, a nie programisty,
- **jedno zadanie = jedna procedura**, kroki numerowane, w trybie rozkazującym: „Kliknij **Zapisz**”,
- nazwy przycisków i menu **dokładnie** jak w programie, wyróżnione (pogrubienie),
- **zrzuty ekranu** z zaznaczonymi elementami, aktualne dla opisywanej wersji,
- podawaj **wynik** kroku („Pojawi się komunikat *Zapisano*”), żeby użytkownik wiedział, że mu się udało,
- ostrzeżenia **przed** krokiem, którego nie da się cofnąć.

!!! warning "Na egzaminie"
    Instrukcja użytkownika **nie zawiera** kodu źródłowego ani opisu klas – to dokumentacja kodu. Pomoc kontekstowa pokazuje informacje **dotyczące miejsca**, w którym użytkownik jest w danej chwili.

## Przykład

=== "Pomoc w programie konsolowym (C#)"

    ```csharp
    using System;
    using System.Linq;

    if (args.Length == 0 || args.Contains("--help") || args.Contains("-h"))
    {
        Console.WriteLine("""
            Konwerter ocen – wersja 1.0

            Użycie:
              konwerter <plik.csv> [--format json|xml]

            Opcje:
              --format   format pliku wynikowego (domyślnie: json)
              -h, --help wyświetla tę pomoc

            Przykład:
              konwerter oceny_4TP.csv --format xml
            """);
        return;
    }
    ```

=== "Fragment instrukcji użytkownika"

    ```markdown
    ## Jak wyeksportować oceny klasy do pliku CSV

    Funkcja dostępna dla nauczycieli i wychowawców.

    1. W menu głównym wybierz **Oceny**.
    2. Z listy **Klasa** wybierz klasę, np. *4TP*.
    3. Kliknij **Eksportuj** → **CSV**.
       Pojawi się okno zapisu pliku.
    4. Wskaż folder i kliknij **Zapisz**.

    Wynik: w wybranym folderze pojawi się plik `4TP_oceny.csv`.

    > **Uwaga:** plik zawiera dane osobowe uczniów. Nie przesyłaj go
    > niezaszyfrowaną pocztą.
    ```

!!! info "Szablon"
    Szablon instrukcji użytkownika do pobrania znajdziesz w dziale [Szablony](../szablony/index.md).

## Schemat

```mermaid
flowchart TB
    accTitle: Rodzaje dokumentacji użytkownika
    accDescr: Dokumentacja użytkownika dzieli się na pomoc wbudowaną w program, czyli pomoc kontekstową F1, podpowiedzi, samouczek i FAQ, oraz instrukcję użytkownika w postaci osobnego dokumentu: wprowadzenie, wymagania, instalacja, opis funkcji i rozwiązywanie problemów.
    U["Dokumentacja użytkownika"] --> P["Pomoc programu<br/>(wewnątrz programu)"]
    U --> I["Instrukcja użytkownika<br/>(osobny dokument)"]
    P --> P1["pomoc kontekstowa F1"]
    P --> P2["podpowiedzi, teksty przy polach"]
    P --> P3["samouczek, FAQ, --help"]
    I --> I1["wprowadzenie, wymagania"]
    I --> I2["instalacja, pierwsze uruchomienie"]
    I --> I3["funkcje krok po kroku, problemy"]
```

??? note "Opis tekstowy schematu"
    Dokumentacja użytkownika dzieli się na pomoc programu (wewnątrz programu: pomoc kontekstowa F1, podpowiedzi i teksty przy polach, samouczek, FAQ, parametr --help) oraz instrukcję użytkownika (osobny dokument: wprowadzenie i wymagania, instalacja i pierwsze uruchomienie, funkcje krok po kroku i rozwiązywanie problemów).

## Najważniejsze pojęcia

- [pomoc programu](../slownik.md#pomoc-programu) (*online help*)
- [pomoc kontekstowa](../slownik.md#pomoc-kontekstowa) (*context-sensitive help*)
- [instrukcja użytkownika](../slownik.md#instrukcja-uzytkownika) (*user manual*)
- [użyteczność](../slownik.md#uzytecznosc) (*usability*)
- [dokumentacja kodu](../slownik.md#dokumentacja-kodu) (*code documentation*)

## Na pracowni

Do aplikacji z zajęć napiszesz instrukcję użytkownika według szablonu (ze zrzutami ekranu) i dodasz do programu pomoc: podpowiedzi przy polach i ekran pomocy lub parametr `--help`. Potem ktoś z klasy sprawdzi, czy da się z niej skorzystać bez Twojej pomocy.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-27.json"></div>
