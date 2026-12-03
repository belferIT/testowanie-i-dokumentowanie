# Lekcja 22. Optymalizacja i refaktoryzacja kodu

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.1.5</span> – Efekt 1. przeprowadza walidację kodu programu: „optymalizuje kod źródłowy”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz odróżnić optymalizację od refaktoryzacji, rozpoznać typowe „zapachy kodu” i wskazać proste sposoby przyspieszenia programu, w tym właściwy wybór struktury danych.

## Teoria w pigułce

### Dwa różne cele

| | [**Optymalizacja**](../slownik.md#optymalizacja) | [**Refaktoryzacja**](../slownik.md#refaktoryzacja) |
|---|---|---|
| Ang. | *optimization* | *refactoring* |
| Cel | program działa **szybciej** lub zużywa **mniej zasobów** (pamięci, sieci, dysku) | kod jest **czytelniejszy** i łatwiejszy do zmian |
| Czy zmienia działanie? | wynik ten sam, zmienia się wydajność | **nie** – zachowanie programu się nie zmienia |
| Zabezpieczenie | pomiary przed i po + testy | **testy** (najlepiej automatyczne) |

Obie czynności wymagają testów, bo przy przerabianiu kodu łatwo coś zepsuć.

### Optymalizacja

**Zasada 1: najpierw zmierz.** Nie zgaduj, co jest wolne – użyj [profilera](../slownik.md#profiler) albo pomiaru czasu (lekcja 18). Zwykle za większość czasu odpowiada niewielki fragment kodu. Optymalizacja „na zapas” (*premature optimization*) zaciemnia kod i często nic nie daje.

**Złożoność obliczeniowa** opisuje, jak rośnie czas działania wraz z ilością danych *n*:

| Złożoność | Nazwa | Przykład | 1000 → 1 000 000 elementów |
|---|---|---|---|
| O(1) | stała | odczyt `tablica[i]`, `HashSet.Contains` | bez zmian |
| O(log n) | logarytmiczna | wyszukiwanie binarne | ~2 razy dłużej |
| O(n) | liniowa | jedna pętla, `List.Contains` | 1000 razy dłużej |
| O(n²) | kwadratowa | pętla w pętli, sortowanie bąbelkowe | milion razy dłużej |

Typowe optymalizacje:

- właściwa **struktura danych**: `HashSet` lub `Dictionary` zamiast wielokrotnego `List.Contains`,
- `StringBuilder` zamiast sklejania tekstu `+=` w pętli,
- obliczenie stałej wartości **przed** pętlą, a nie w każdym obrocie,
- mniej zapytań do bazy: jedno zapytanie zamiast zapytania w pętli, **indeksy** w tabelach,
- buforowanie (*cache*) wyników, które się nie zmieniają.

### Refaktoryzacja

**Zapachy kodu** (*code smells*) to sygnały, że kod warto poprawić:

| Zapach | Refaktoryzacja |
|---|---|
| zbyt długa metoda | **wydziel metodę** (*Extract Method*) |
| powielony kod (kopiuj–wklej) | wydziel wspólną metodę – zasada **DRY** (*Don't Repeat Yourself*) |
| nic niemówiące nazwy: `x`, `tmp`, `Metoda1` | **zmień nazwę** (*Rename*) |
| „magiczne liczby”, np. `if (wiek >= 18)` w wielu miejscach | **zastąp stałą**: `const int WiekPelnoletnosci = 18;` |
| zagnieżdżone `if` na wiele poziomów | uprość warunek, wczesny `return` |
| bardzo duża klasa robiąca wszystko | podziel na mniejsze klasy |

Inne zasady: **KISS** (*Keep It Simple, Stupid*) – najprostsze rozwiązanie, które działa, oraz **YAGNI** (*You Aren't Gonna Need It*) – nie dopisuj funkcji „na przyszłość”.

Visual Studio pomaga w refaktoryzacji: ++ctrl+period++ (szybkie akcje), ++ctrl+r++ ++ctrl+r++ (zmiana nazwy), ++ctrl+r++ ++ctrl+m++ (wydzielenie metody).

!!! warning "Na egzaminie"
    **Refaktoryzacja nie zmienia działania programu.** Jeśli zmiana dodaje funkcję albo poprawia defekt, to nie jest refaktoryzacja. Kolejność: najpierw testy, potem refaktoryzacja małymi krokami i testy po każdym kroku.

## Przykład

=== "Optymalizacja"

    ```csharp
    using System.Collections.Generic;
    using System.Text;

    public static class Raporty
    {
        // Przed: += w pętli tworzy nowy string przy każdym obrocie
        public static string ListaWolna(List<string> nazwiska)
        {
            string wynik = "";
            foreach (var n in nazwiska) wynik += n + "\n";
            return wynik;
        }

        // Po: StringBuilder dopisuje do jednego bufora
        public static string ListaSzybka(List<string> nazwiska)
        {
            var sb = new StringBuilder();
            foreach (var n in nazwiska) sb.AppendLine(n);
            return sb.ToString();
        }

        // Sprawdzanie przynależności: HashSet.Contains to O(1), List.Contains – O(n)
        public static int IluZapisanych(List<string> lista, List<string> zapisani)
        {
            var zbior = new HashSet<string>(zapisani);
            int licznik = 0;
            foreach (var osoba in lista)
                if (zbior.Contains(osoba)) licznik++;
            return licznik;
        }
    }
    ```

=== "Refaktoryzacja"

    ```csharp
    // Przed: magiczne liczby, nieczytelne nazwy
    public static class B
    {
        public static decimal Oblicz(decimal k, int w)
        {
            if (w < 26) return k * 0.49m;
            return k;
        }
    }

    // Po: to samo działanie, czytelny kod
    public static class Bilety
    {
        private const int WiekUlgiStudenckiej = 26;
        private const decimal MnoznikUlgi = 0.49m;   // ulga 51%

        public static decimal CenaBiletu(decimal cenaNormalna, int wiek) =>
            wiek < WiekUlgiStudenckiej ? cenaNormalna * MnoznikUlgi : cenaNormalna;
    }
    ```

!!! example "W innych językach"
    **Python:** `set` zamiast `list` przy sprawdzaniu `in`, `"".join(lista)` zamiast sklejania w pętli. **Java:** `HashSet` i `StringBuilder` działają tak samo jak w C#.

## Schemat

```mermaid
flowchart LR
    accTitle: Bezpieczna refaktoryzacja i optymalizacja
    accDescr: Najpierw upewniamy się, że testy przechodzą, przy optymalizacji mierzymy wydajność, potem wprowadzamy małą zmianę i uruchamiamy testy. Jeśli testy nie przechodzą, cofamy zmianę. Jeśli przechodzą, mierzymy ponownie i przechodzimy do następnej małej zmiany.
    A["✔ Testy przechodzą<br/>(+ pomiar)"] --> B["Mała zmiana"] --> C{"Testy?"}
    C -->|"✘"| D["Cofnij zmianę"] --> B
    C -->|"✔"| E["Pomiar / commit"] --> B
```

??? note "Opis tekstowy schematu"
    Zaczynamy od zielonych testów (i pomiaru przy optymalizacji). Wprowadzamy małą zmianę i uruchamiamy testy. Jeśli nie przechodzą – cofamy zmianę. Jeśli przechodzą – mierzymy, zapisujemy zmianę (commit) i robimy kolejny mały krok.

## Najważniejsze pojęcia

- [optymalizacja](../slownik.md#optymalizacja) (*optimization*)
- [refaktoryzacja](../slownik.md#refaktoryzacja) (*refactoring*)
- [złożoność obliczeniowa](../slownik.md#zlozonosc-obliczeniowa) (*computational complexity*)
- [zapach kodu](../slownik.md#zapach-kodu) (*code smell*)
- [profiler](../slownik.md#profiler) (*profiler*)
- [testowanie regresyjne](../slownik.md#testowanie-regresyjne) (*regression testing*)

## Na pracowni

Dostaniesz działający, ale nieczytelny i wolny program z testami. Najpierw zmierzysz jego wydajność, potem zrefaktoryzujesz go i zoptymalizujesz małymi krokami, uruchamiając testy po każdej zmianie.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-22.json"></div>
