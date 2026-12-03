# Lekcja 24. Komentarze w kodzie: kiedy i jak

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.2.1</span> – Efekt 2. dokumentuje tworzoną aplikację: „stosuje komentarze w kodzie źródłowym programu”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz stosować różne rodzaje komentarzy w C# (i rozpoznać je w Pythonie i Javie), odróżnić komentarz potrzebny od zbędnego i pisać kod, który wymaga mało komentarzy.

## Teoria w pigułce

### Rodzaje komentarzy

[**Komentarz**](../slownik.md#komentarz) (*comment*) to tekst w kodzie źródłowym, który kompilator lub interpreter pomija. Służy ludziom: innym programistom i Tobie za kilka miesięcy.

| Rodzaj | C# | Java | Python |
|---|---|---|---|
| jednoliniowy | `// tekst` | `// tekst` | `# tekst` |
| wieloliniowy (blokowy) | `/* tekst */` | `/* tekst */` | brak – kilka linii z `#` |
| [dokumentacyjny](../slownik.md#komentarz-dokumentacyjny) | `/// <summary>…</summary>` (XML) | `/** … */` (Javadoc) | `"""…"""` (docstring) |

Komentarze dokumentacyjne opisują **interfejs** klasy lub metody (co robi, parametry, wynik). Narzędzia potrafią z nich wygenerować dokumentację, a Visual Studio pokazuje je w podpowiedziach IntelliSense. Szczegóły w lekcji 25.

### Kiedy komentować

Najważniejsza zasada: **kod mówi „co” i „jak”, komentarz mówi „dlaczego”.**

| ✔ Dobry komentarz | ✘ Zbędny lub szkodliwy komentarz |
|---|---|
| wyjaśnia **powód** decyzji: `// API NBP zwraca kurs z dnia poprzedniego w weekendy` | powtarza kod: `i++; // zwiększ i o 1` |
| ostrzega: `// Nie zmieniać kolejności – wymaga tego format pliku JPK` | jest nieaktualny i opisuje stary kod |
| odsyła do źródła: `// Algorytm sumy kontrolnej PESEL wg ustawy o ewidencji ludności` | zastępuje złą nazwę: `int d; // liczba dni` |
| oznacza zadania: `// TODO: obsłużyć brak połączenia` | to zakomentowany stary kod (od tego jest Git) |
| dokumentuje publiczne API (`///`) | obraża lub zawiera żarty niezrozumiałe dla innych |

!!! warning "Na egzaminie"
    W C# `//` to komentarz jednoliniowy, `/* */` – blokowy, a `///` – **dokumentacyjny XML**. W Pythonie komentarz zaczyna się od `#`, a docstring to tekst w potrójnym cudzysłowie `"""` na początku funkcji lub klasy.

### Kod samodokumentujący się

Zanim napiszesz komentarz, sprawdź, czy nie wystarczy lepsza nazwa albo wydzielenie metody:

```csharp
// Przed
if (u.W >= 18 && u.Z) { ... }    // pełnoletni i ma zgodę

// Po – komentarz niepotrzebny
if (uczestnik.JestPelnoletni && uczestnik.MaZgodeRodzica) { ... }
```

### Znaczniki zadań

Visual Studio zbiera komentarze `// TODO`, `// HACK` i inne w oknie **Lista zadań** (*Task List*). To wygodny sposób na zaznaczenie rzeczy do zrobienia, ale takie komentarze trzeba regularnie przeglądać i usuwać.

### Komentarze a standard zespołu

Zespół ustala wspólne reguły (lekcja 30), np.: komentarze po polsku lub po angielsku, obowiązkowe komentarze `///` dla publicznych metod, zakaz zakomentowanego kodu w repozytorium.

## Przykład

```csharp
using System.Linq;

public static class Pesel
{
    // Wagi cyfr do sumy kontrolnej – zgodnie z zasadami nadawania numeru PESEL
    private static readonly int[] Wagi = { 1, 3, 7, 9, 1, 3, 7, 9, 1, 3 };

    /// <summary>
    /// Sprawdza, czy numer PESEL ma poprawną cyfrę kontrolną.
    /// </summary>
    /// <param name="pesel">Numer PESEL – dokładnie 11 cyfr.</param>
    /// <returns><c>true</c>, jeśli cyfra kontrolna się zgadza.</returns>
    public static bool CzyPoprawny(string pesel)
    {
        if (pesel.Length != 11 || !pesel.All(char.IsDigit))
            return false;

        int suma = 0;
        for (int i = 0; i < 10; i++)
            suma += (pesel[i] - '0') * Wagi[i];

        /* Cyfra kontrolna to dopełnienie ostatniej cyfry sumy do 10.
           Gdy ostatnia cyfra sumy wynosi 0, cyfra kontrolna też wynosi 0 – stąd modulo 10. */
        int kontrolna = (10 - suma % 10) % 10;
        return kontrolna == pesel[10] - '0';
    }
}
```

!!! example "W innych językach"
    **Python:**
    ```python
    def czy_poprawny(pesel: str) -> bool:
        """Sprawdza, czy numer PESEL ma poprawną cyfrę kontrolną."""
        # Wagi zgodne z zasadami nadawania numeru PESEL
        ...
    ```
    **Java:** komentarz `/** Sprawdza, czy ... @param pesel ... @return ... */` nad metodą.

## Schemat

```mermaid
flowchart TB
    accTitle: Czy ten komentarz jest potrzebny?
    accDescr: Schemat decyzji: jeśli komentarz tylko powtarza kod, usuń go. Jeśli wyjaśnia to, co da się wyrazić lepszą nazwą lub wydzieleniem metody, popraw kod. Jeśli wyjaśnia powód, ostrzega albo dokumentuje publiczne API, zostaw go.
    A{"Komentarz powtarza kod?"} -->|"tak"| U["Usuń"]
    A -->|"nie"| B{"Wystarczy lepsza nazwa<br/>lub wydzielenie metody?"}
    B -->|"tak"| P["Popraw kod, usuń komentarz"]
    B -->|"nie"| C["Zostaw: wyjaśnia DLACZEGO,<br/>ostrzega lub dokumentuje API"]
```

??? note "Opis tekstowy schematu"
    Jeśli komentarz powtarza kod – usuń go. Jeśli to samo da się wyrazić lepszą nazwą albo wydzieleniem metody – popraw kod i usuń komentarz. W pozostałych przypadkach (wyjaśnia dlaczego, ostrzega, dokumentuje publiczne API) – zostaw komentarz.

## Najważniejsze pojęcia

- [komentarz](../slownik.md#komentarz) (*comment*)
- [komentarz dokumentacyjny](../slownik.md#komentarz-dokumentacyjny) (*documentation comment*)
- [docstring](../slownik.md#docstring) (Python)
- [refaktoryzacja](../slownik.md#refaktoryzacja) (*refactoring*)
- [standard kodowania](../slownik.md#standard-kodowania) (*coding standard*)

## Na pracowni

Dostaniesz kod z komentarzami złymi i dobrymi. Usuniesz zbędne, poprawisz nieaktualne, a brakujące wyjaśnienia i komentarze `///` dopiszesz we własnym projekcie.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-24.json"></div>
