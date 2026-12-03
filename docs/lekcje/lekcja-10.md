# Lekcja 10. Typowe błędy w kodzie i ich poprawianie

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.1.3</span> – Efekt 1. przeprowadza walidację kodu programu: „identyfikuje błędy w tworzonych programach”  
<span class="kod-kryterium">INF.04.8.1.4</span> – Efekt 1. przeprowadza walidację kodu programu: „poprawia błędy w tworzonych programach, skryptach”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz rozpoznać błąd składniowy, błąd wykonania i błąd logiczny, nazwać najczęstsze wyjątki w C# i zaproponować poprawkę kodu.

## Teoria w pigułce

### Trzy rodzaje błędów

| Rodzaj | Kiedy wychodzi | Kto wykryje | Przykład |
|---|---|---|---|
| [**Składniowy**](../slownik.md#blad-skladniowy) (*syntax error*) | podczas kompilacji | kompilator | brak `;`, literówka w słowie kluczowym, niezamknięty nawias |
| [**Wykonania**](../slownik.md#wyjatek) (*runtime error*) | w trakcie działania – program zgłasza **wyjątek** | testy, użytkownik | dzielenie przez zero, odwołanie do `null` |
| [**Logiczny**](../slownik.md#blad-logiczny) (*logic error*) | program działa, ale daje **zły wynik** | tylko testy | zły wzór, zły warunek, pętla o jeden obrót za krótka |

Błędy logiczne są najgroźniejsze, bo program nie sygnalizuje problemu.

### Najczęstsze wyjątki w C#

| Wyjątek | Przyczyna | Jak zapobiec |
|---|---|---|
| `NullReferenceException` | użycie obiektu, który ma wartość `null` | sprawdzenie `if (x != null)`, operatory `?.` i `??` |
| `IndexOutOfRangeException` | indeks spoza tablicy, np. `t[t.Length]` | pętla `i < t.Length`, `foreach` |
| `DivideByZeroException` | dzielenie liczby całkowitej przez 0 | sprawdzenie dzielnika |
| `FormatException` | `int.Parse("abc")` | `int.TryParse(...)` |
| `InvalidCastException` | niedozwolone rzutowanie typu | operatory `is` / `as` |
| `StackOverflowException` | nieskończona rekurencja | warunek zakończenia rekurencji |

### Typowe błędy logiczne

- **Pomyłka o jeden** (*off-by-one*) – `<=` zamiast `<`, pętla od 1 zamiast od 0.
- **Dzielenie całkowite** – `7 / 2` daje `3` (lekcja 1).
- **Porównywanie liczb zmiennoprzecinkowych** – `0.1 + 0.2 == 0.3` daje `false`, bo `double` nie zapisuje tych liczb dokładnie. Porównuj z tolerancją: `Math.Abs(a - b) < 0.0001`, a kwoty pieniężne przechowuj w typie `decimal`.
- **Zły operator logiczny** – `&&` zamiast `||`, zła negacja warunku.
- **Nieskończona pętla** – zmienna sterująca nie jest zmieniana w pętli.
- **Porównanie tekstów bez uwzględnienia wielkości liter** – `"Admin" == "admin"` daje `false`.

!!! note "Uwaga"
    C# chroni przed kilkoma klasycznymi błędami z C i C++. `if (x = 5)` dla liczby `int` się **nie skompiluje** (nie da się zamienić `int` na `bool`). Nie da się też użyć niezainicjowanej zmiennej lokalnej (błąd kompilacji CS0165).

### Poprawianie błędów

1. Odtwórz awarię i napisz test, który ją pokazuje (test nie przechodzi).
2. Znajdź defekt (debugger, analiza kodu, komunikat i stos wyjątku).
3. Popraw **przyczynę**, a nie objaw – samo „połknięcie” wyjątku w pustym `catch` ukrywa problem.
4. Uruchom test (powinien przejść) i testy regresyjne.

!!! warning "Na egzaminie"
    Pytania często pokazują krótki kod i pytają o wynik albo o typ błędu. Przelicz kod „na kartce”, linia po linii, i zwracaj uwagę na **granice pętli**, **typy liczb** i **wartości `null`**.

### Obsługa wyjątków

Wyjątki, których nie da się uniknąć (brak pliku, brak sieci), obsługuje się blokiem `try` – `catch` – `finally`. `catch` łapie konkretny typ wyjątku, a `finally` wykonuje się zawsze, np. żeby zamknąć plik.

## Przykład

Przed poprawką – program kończy się wyjątkiem `FormatException`, gdy użytkownik wpisze literę:

```csharp
Console.Write("Podaj wiek: ");
int wiek = int.Parse(Console.ReadLine());
```

Po poprawce – walidacja danych zamiast awarii:

```csharp
Console.Write("Podaj wiek: ");
string? tekst = Console.ReadLine();

if (int.TryParse(tekst, out int wiek) && wiek >= 0)
{
    Console.WriteLine($"Za rok będziesz mieć {wiek + 1} lat.");
}
else
{
    Console.WriteLine("Wiek musi być liczbą całkowitą nieujemną.");
}
```

`int.TryParse` nie rzuca wyjątku – zwraca `false`, gdy tekst nie jest liczbą (także gdy `tekst` ma wartość `null`).

!!! example "W innych językach"
    **Python:** `int("abc")` zgłasza `ValueError`, obsługa: `try: ... except ValueError: ...`. **Java:** `Integer.parseInt("abc")` zgłasza `NumberFormatException`.

## Schemat

```mermaid
flowchart TB
    accTitle: Rodzaje błędów w kodzie
    accDescr: Błąd składniowy wykrywa kompilator przed uruchomieniem. Błąd wykonania objawia się wyjątkiem w trakcie działania. Błąd logiczny daje zły wynik bez komunikatu i wykrywają go tylko testy.
    K["Kod źródłowy"] --> C{"Kompilacja"}
    C -->|"błąd składniowy"| E1["❌ Komunikat kompilatora"]
    C -->|"OK"| R{"Działanie programu"}
    R -->|"błąd wykonania"| E2["💥 Wyjątek"]
    R -->|"błąd logiczny"| E3["⚠️ Zły wynik bez komunikatu<br/>wykryją go tylko testy"]
    R -->|"brak błędów"| OK["✔ Poprawny wynik"]
```

??? note "Opis tekstowy schematu"
    Błąd składniowy zatrzymuje kompilację i kompilator wyświetla komunikat. Jeśli kompilacja się uda, w trakcie działania może wystąpić błąd wykonania (wyjątek) albo błąd logiczny (zły wynik bez komunikatu, który wykryją tylko testy).

## Najważniejsze pojęcia

- [błąd składniowy](../slownik.md#blad-skladniowy) (*syntax error*)
- [błąd logiczny](../slownik.md#blad-logiczny) (*logic error*)
- [wyjątek](../slownik.md#wyjatek) (*exception*)
- [pomyłka o jeden](../slownik.md#pomylka-o-jeden) (*off-by-one error*)
- [defekt](../slownik.md#defekt) (*defect*)
- [debugowanie](../slownik.md#debugowanie) (*debugging*)

## Na pracowni

Dostaniesz zestaw programów i skryptów z różnymi rodzajami błędów. Każdy defekt opiszesz, napiszesz test, który go pokazuje, i poprawisz kod.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-10.json"></div>
