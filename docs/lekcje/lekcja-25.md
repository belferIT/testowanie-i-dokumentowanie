# Lekcja 25. Dokumentacja kodu i jej generowanie (XML doc, DocFX, Doxygen, Javadoc)

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.2.2</span> – Efekt 2. dokumentuje tworzoną aplikację: „pisze dokumentację kodu”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz udokumentować klasę i metodę komentarzami XML w C#, dobrać właściwe znaczniki i wyjaśnić, jak z komentarzy wygenerować dokumentację narzędziami DocFX, Doxygen lub Javadoc.

## Teoria w pigułce

### Co to jest dokumentacja kodu

[**Dokumentacja kodu**](../slownik.md#dokumentacja-kodu) (*code documentation*) opisuje program **dla programistów**: jak zbudowane są klasy, co robią metody, jakie mają parametry, co zwracają i jakie wyjątki zgłaszają. Obejmuje:

- komentarze dokumentacyjne w kodzie (dokumentacja API),
- wygenerowaną z nich stronę lub plik (HTML, PDF),
- opis architektury (np. diagramy UML: klas, przypadków użycia, sekwencji),
- plik README z instrukcją uruchomienia projektu (lekcja 29).

Dokumentacja dla **użytkownika** to coś innego – omawia ją lekcja 27.

### Znaczniki komentarzy XML w C#

| Znacznik | Do czego |
|---|---|
| `<summary>` | krótki opis klasy, metody, właściwości |
| `<param name="x">` | opis parametru |
| `<returns>` | opis wartości zwracanej |
| `<exception cref="Typ">` | wyjątek, który metoda może zgłosić, i kiedy |
| `<remarks>` | dodatkowe uwagi, szczegóły |
| `<example>` + `<code>` | przykład użycia |
| `<see cref="..."/>` | odnośnik do innej klasy lub metody |
| `<paramref name="x"/>` | odwołanie do parametru w tekście |
| `<c>`…`</c>` | fragment kodu w linii |
| `<inheritdoc/>` | przejęcie opisu z klasy bazowej lub interfejsu |

Gdy w Visual Studio wpiszesz `///` nad metodą, edytor sam wstawi szablon z `<summary>`, `<param>` i `<returns>`.

### Od komentarza do dokumentacji

1. W pliku projektu `.csproj` włącz generowanie pliku XML:
   `<GenerateDocumentationFile>true</GenerateDocumentationFile>`.
   Kompilator utworzy obok biblioteki plik `NazwaProjektu.xml`. Ostrzeże też (CS1591) o publicznych elementach bez komentarza.
2. **IntelliSense** od razu pokazuje opisy podczas pisania kodu – także innym osobom, które używają Twojej biblioteki.
3. Narzędzie do generowania tworzy z komentarzy stronę HTML.

### Narzędzia do generowania dokumentacji

| Narzędzie | Języki | Format komentarzy |
|---|---|---|
| [**DocFX**](../slownik.md#generator-dokumentacji) | C#, .NET | komentarze XML `///` + pliki Markdown |
| **Doxygen** | C, C++, C#, Java, Python i inne | `///`, `/** */`, znaczniki `@param`, `\brief` |
| **Javadoc** | Java | `/** ... */` ze znacznikami `@param`, `@return`, `@throws`, `@see` |
| **Sphinx** | Python | docstringi (rozszerzenie *autodoc*) |
| **JSDoc** | JavaScript | `/** ... */` z `@param`, `@returns` |

!!! warning "Na egzaminie"
    Zapamiętaj pary: **C# → `///` XML (`<summary>`, `<param>`, `<returns>`)**, **Java → Javadoc (`@param`, `@return`, `@throws`)**, **Python → docstring**. Doxygen obsługuje wiele języków.

### Dobre praktyki

- dokumentuj przede wszystkim **publiczne** klasy i metody,
- `<summary>` mówi **co** robi metoda, a nie **jak**,
- opisz warunki brzegowe i wyjątki (np. „zgłasza `ArgumentException`, gdy kwota jest ujemna”),
- aktualizuj komentarz razem z kodem – nieaktualna dokumentacja szkodzi.

## Przykład

```csharp
using System;

namespace Sklep.Logika
{
    /// <summary>
    /// Oblicza ceny produktów z uwzględnieniem podatku VAT.
    /// </summary>
    public static class KalkulatorVat
    {
        /// <summary>
        /// Zwraca cenę brutto dla podanej ceny netto i stawki VAT.
        /// </summary>
        /// <param name="netto">Cena netto w złotych; nie może być ujemna.</param>
        /// <param name="stawka">Stawka VAT w procentach, np. <c>23</c>.</param>
        /// <returns>Cena brutto zaokrąglona do 2 miejsc po przecinku.</returns>
        /// <exception cref="ArgumentOutOfRangeException">
        /// Gdy <paramref name="netto"/> lub <paramref name="stawka"/> jest ujemna.
        /// </exception>
        /// <example>
        /// <code>
        /// decimal brutto = KalkulatorVat.Brutto(100m, 23); // 123.00
        /// </code>
        /// </example>
        public static decimal Brutto(decimal netto, int stawka)
        {
            if (netto < 0) throw new ArgumentOutOfRangeException(nameof(netto));
            if (stawka < 0) throw new ArgumentOutOfRangeException(nameof(stawka));
            return Math.Round(netto * (100 + stawka) / 100m, 2);
        }
    }
}
```

=== "Java – Javadoc"

    ```java
    /**
     * Zwraca cenę brutto dla podanej ceny netto i stawki VAT.
     *
     * @param netto  cena netto w złotych; nie może być ujemna
     * @param stawka stawka VAT w procentach, np. 23
     * @return cena brutto zaokrąglona do 2 miejsc po przecinku
     * @throws IllegalArgumentException gdy netto lub stawka jest ujemna
     */
    public static BigDecimal brutto(BigDecimal netto, int stawka) { ... }
    ```

=== "Python – docstring"

    ```python
    def brutto(netto: float, stawka: int) -> float:
        """Zwraca cenę brutto dla podanej ceny netto i stawki VAT.

        :param netto: cena netto w złotych; nie może być ujemna
        :param stawka: stawka VAT w procentach, np. 23
        :return: cena brutto zaokrąglona do 2 miejsc po przecinku
        :raises ValueError: gdy netto lub stawka jest ujemna
        """
    ```

## Schemat

```mermaid
flowchart LR
    accTitle: Generowanie dokumentacji z komentarzy
    accDescr: Kod z komentarzami XML jest kompilowany z opcją GenerateDocumentationFile, co daje plik XML z opisami. Z tego pliku korzysta IntelliSense w Visual Studio, a narzędzie DocFX generuje z niego stronę HTML z dokumentacją.
    K["Kod C# z komentarzami ///"] -->|"kompilacja<br/>GenerateDocumentationFile"| X["Plik XML z opisami"]
    X --> I["IntelliSense<br/>w Visual Studio"]
    X --> D["DocFX"] --> H["📄 Strona HTML<br/>z dokumentacją API"]
```

??? note "Opis tekstowy schematu"
    Kod C# z komentarzami /// po kompilacji z opcją GenerateDocumentationFile daje plik XML z opisami. Z pliku korzysta IntelliSense w Visual Studio, a DocFX generuje z niego stronę HTML z dokumentacją API.

## Najważniejsze pojęcia

- [dokumentacja kodu](../slownik.md#dokumentacja-kodu) (*code documentation*)
- [komentarz dokumentacyjny](../slownik.md#komentarz-dokumentacyjny) (*documentation comment*)
- [generator dokumentacji](../slownik.md#generator-dokumentacji) (DocFX, Doxygen, Javadoc)
- [docstring](../slownik.md#docstring) (Python)
- [API](../slownik.md#api) (*application programming interface*)
- [komentarz](../slownik.md#komentarz) (*comment*)

## Na pracowni

Udokumentujesz komentarzami XML publiczne klasy i metody własnego projektu, włączysz generowanie pliku dokumentacji i zbudujesz stronę dokumentacji w DocFX (lub w Doxygenie).

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-25.json"></div>
