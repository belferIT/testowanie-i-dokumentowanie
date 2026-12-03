# Lekcja 5. Testy funkcjonalne i niefunkcjonalne

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.2</span> – Efekt 3. przeprowadza testy: „przygotowuje testy funkcjonalne i niefunkcjonalne”  
<span class="kod-kryterium">INF.04.8.3.3</span> – Efekt 3. przeprowadza testy: „przeprowadza testy funkcjonalne”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz odróżnić wymaganie i test funkcjonalny od niefunkcjonalnego, przypisać test do właściwego typu i przygotować prosty test funkcjonalny.

## Teoria w pigułce

### Wymagania

[**Wymaganie**](../slownik.md#wymaganie) (*requirement*) opisuje, co program ma robić albo jaki ma być. Wymagania dzielimy na dwie grupy:

| | Funkcjonalne | Niefunkcjonalne |
|---|---|---|
| Pytanie | **Co** system robi? | **Jak dobrze** to robi? |
| Przykład | „Użytkownik może zresetować hasło przez e-mail.” | „Strona logowania ładuje się w czasie poniżej 2 s przy 500 użytkownikach.” |
| Sprawdzane przez | [testy funkcjonalne](../slownik.md#testy-funkcjonalne) | [testy niefunkcjonalne](../slownik.md#testy-niefunkcjonalne) |

### Testy funkcjonalne

**Testy funkcjonalne** (*functional testing*) sprawdzają, czy system wykonuje swoje funkcje zgodnie ze specyfikacją: czy liczy poprawnie, zapisuje dane, wysyła e-mail, odrzuca błędne dane. Najczęściej projektuje się je technikami czarnej skrzynki (lekcja 6).

Dobre wymaganie funkcjonalne musi być **testowalne**: da się dla niego określić oczekiwany wynik. „Program ma być wygodny” nie jest testowalne. „Zamówienie da się złożyć w najwyżej 3 krokach” – jest.

### Testy niefunkcjonalne

**Testy niefunkcjonalne** (*non-functional testing*) sprawdzają cechy jakości z normy ISO/IEC 25010 (lekcja 1). Podstawa programowa wymienia pięć rodzajów:

| Rodzaj | Co sprawdza | Lekcja |
|---|---|---|
| Użyteczności | czy obsługa jest łatwa i zrozumiała | 17 |
| Wydajnościowe | czas odpowiedzi, zużycie zasobów przy typowym ruchu | 18 |
| Obciążeniowe | zachowanie przy dużym i rosnącym ruchu | 18 |
| Zgodności | działanie w różnych przeglądarkach, systemach, urządzeniach | 19 |
| Bezpieczeństwa | ochrona danych przed nieuprawnionym dostępem | 19 |

Wymagania niefunkcjonalne muszą być **mierzalne**: zamiast „system ma być szybki” – „95% odpowiedzi w czasie poniżej 1 s”.

!!! warning "Na egzaminie"
    Jeśli w treści pytania pada **liczba użytkowników, czas, obciążenie, przeglądarka, szyfrowanie, wygoda** – to test **niefunkcjonalny**. Jeśli pada **co program ma zrobić** (policzyć, zapisać, wyświetlić) – to test **funkcjonalny**.

### Inne typy testów

- [**Test dymny**](../slownik.md#test-dymny) (*smoke test*) – krótki zestaw testów sprawdzających, czy najważniejsze funkcje w ogóle działają (aplikacja się uruchamia, logowanie działa). Wykonuje się go po każdej nowej wersji, zanim zacznie się dokładne testy.
- **Testy związane ze zmianami** – potwierdzające i regresyjne (lekcja 2).

### Przypadek testowy

Test funkcjonalny zapisuje się jako [**przypadek testowy**](../slownik.md#przypadek-testowy) (*test case*): warunki wstępne, dane wejściowe, kroki, **oczekiwany rezultat**. Test zalicza się (*pass*), gdy rzeczywisty wynik jest równy oczekiwanemu. Szczegóły w lekcji 7.

## Przykład

Wymaganie funkcjonalne: „Hasło jest poprawne, jeśli ma co najmniej 8 znaków i zawiera cyfrę.” Test funkcjonalny w xUnit sprawdza kilka przypadków naraz dzięki `[Theory]`:

```csharp
using System.Linq;
using Xunit;

public static class Walidator
{
    public static bool CzyHasloPoprawne(string haslo) =>
        haslo.Length >= 8 && haslo.Any(char.IsDigit);
}

public class WalidatorTests
{
    [Theory]
    [InlineData("tajne123", true)]    // 8 znaków, jest cyfra
    [InlineData("tajne12", false)]    // 7 znaków
    [InlineData("tajnehaslo", false)] // brak cyfry
    public void Sprawdza_dlugosc_i_cyfre(string haslo, bool oczekiwany)
    {
        Assert.Equal(oczekiwany, Walidator.CzyHasloPoprawne(haslo));
    }
}
```

Test niefunkcjonalny tej samej funkcji mógłby sprawdzić np., czy formularz rejestracji odpowiada w czasie poniżej 1 s przy 200 równoczesnych użytkownikach. Do tego służą narzędzia takie jak JMeter lub k6 (lekcja 18).

!!! example "W innych językach"
    W **pytest** odpowiednikiem `[Theory]` jest `@pytest.mark.parametrize`, a w **JUnit 5** – `@ParameterizedTest` z `@CsvSource`.

## Schemat

```mermaid
flowchart LR
    accTitle: Typy testów
    accDescr: Testy dzielą się na funkcjonalne, które sprawdzają co system robi, i niefunkcjonalne, które sprawdzają jak dobrze to robi: użyteczność, wydajność, obciążenie, zgodność i bezpieczeństwo.
    T["Typy testów"] --> F["Funkcjonalne<br/>CO system robi?"]
    T --> N["Niefunkcjonalne<br/>JAK DOBRZE?"]
    N --> U["użyteczności"]
    N --> W["wydajnościowe"]
    N --> O["obciążeniowe"]
    N --> Z["zgodności"]
    N --> B["bezpieczeństwa"]
```

??? note "Opis tekstowy schematu"
    Typy testów: funkcjonalne (co system robi) i niefunkcjonalne (jak dobrze to robi). Do niefunkcjonalnych należą testy użyteczności, wydajnościowe, obciążeniowe, zgodności i bezpieczeństwa.

## Najważniejsze pojęcia

- [wymaganie](../slownik.md#wymaganie) (*requirement*)
- [testy funkcjonalne](../slownik.md#testy-funkcjonalne) (*functional testing*)
- [testy niefunkcjonalne](../slownik.md#testy-niefunkcjonalne) (*non-functional testing*)
- [test dymny](../slownik.md#test-dymny) (*smoke test*)
- [przypadek testowy](../slownik.md#przypadek-testowy) (*test case*)
- [testowanie regresyjne](../slownik.md#testowanie-regresyjne) (*regression testing*)

## Na pracowni

Dla listy wymagań aplikacji oznaczysz, które są funkcjonalne, a które niefunkcjonalne, i przygotujesz oraz wykonasz testy funkcjonalne dla wybranej funkcji.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-05.json"></div>
