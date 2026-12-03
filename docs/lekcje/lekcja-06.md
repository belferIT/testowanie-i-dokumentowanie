# Lekcja 6. Projektowanie przypadków testowych: klasy równoważności, wartości brzegowe

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.10</span> – Efekt 3. przeprowadza testy: „planuje scenariusze testowania aplikacji”  
<span class="kod-kryterium">INF.04.8.3.11</span> – Efekt 3. przeprowadza testy: „pisze scenariusze testowania aplikacji”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz podzielić dane wejściowe na klasy równoważności, wyznaczyć wartości brzegowe i na tej podstawie zaprojektować minimalny zestaw przypadków testowych. Znasz też tablicę decyzyjną.

## Teoria w pigułce

Nie da się przetestować wszystkich wartości (zasada 2 z lekcji 1). Techniki czarnej skrzynki pomagają wybrać **niewiele testów, które znajdą jak najwięcej defektów**.

### Podział na klasy równoważności

[**Klasa równoważności**](../slownik.md#klasy-rownowaznosci) (*equivalence partition*) to zbiór wartości, które program powinien przetworzyć **tak samo**. Jeśli jedna wartość z klasy wykryje defekt, inne z tej klasy prawdopodobnie też by go wykryły – wystarczy więc **jedna wartość z każdej klasy**.

Przykład: zniżka dla osób w wieku **od 18 do 65 lat** (liczby całkowite).

| Klasa | Zakres | Poprawna? | Przykładowa wartość |
|---|---|---|---|
| K1 | wiek < 18 | niepoprawna (brak zniżki) | 10 |
| K2 | 18 ≤ wiek ≤ 65 | **poprawna** (zniżka) | 40 |
| K3 | wiek > 65 | niepoprawna (brak zniżki) | 80 |
| K4 | dane nieliczbowe, puste | niepoprawna (komunikat o błędzie) | „abc” |

Minimum: **3 testy** dla klas liczbowych (jeden z każdej), a z klasą danych nieliczbowych – 4.

!!! note "Uwaga"
    Wartości z różnych klas niepoprawnych testuje się **osobno**, po jednej w teście. Jeśli w jednym teście podasz dwie złe wartości, nie wiesz, która z nich wywołała komunikat o błędzie.

### Analiza wartości brzegowych

[**Wartości brzegowe**](../slownik.md#wartosci-brzegowe) (*boundary value analysis*) to najmniejsze i największe wartości klasy. Programiści często mylą `<` z `<=`, więc defekty kumulują się na granicach.

| Wariant | Co testujemy | Wartości dla zakresu 18–65 |
|---|---|---|
| **Dwupunktowy** (najczęstszy) | granicę i najbliższą wartość po drugiej stronie | **17, 18, 65, 66** |
| Trzypunktowy | granicę i obie wartości sąsiednie | 17, 18, 19, 64, 65, 66 |

!!! warning "Na egzaminie"
    Typowe pytanie: *„Które wartości należy przetestować metodą wartości brzegowych dla pola przyjmującego liczby od 1 do 100?”* Odpowiedź (wariant dwupunktowy): **0, 1, 100, 101**. Pułapka: odpowiedź „1 i 100” pomija wartości spoza zakresu.

### Tablica decyzyjna

[**Tablica decyzyjna**](../slownik.md#tablica-decyzyjna) (*decision table*) przydaje się, gdy wynik zależy od **kombinacji warunków**. Każda kolumna to jedna reguła = jeden przypadek testowy. Dla *n* warunków typu tak/nie jest najwyżej 2ⁿ reguł.

| Warunek / Akcja | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Ma kartę stałego klienta | T | T | N | N |
| Zamówienie ≥ 200 zł | T | N | T | N |
| **Rabat** | 15% | 5% | 10% | 0% |

### Przejścia między stanami

[**Testowanie przejść między stanami**](../slownik.md#przejscia-miedzy-stanami) (*state transition testing*) stosuje się, gdy zachowanie zależy od stanu i historii, np. konto blokuje się po 3 błędnych hasłach z rzędu. Testy obejmują każde dozwolone przejście i próby przejść niedozwolonych.

## Przykład

Klasy i wartości brzegowe zamienione na test xUnit:

```csharp
using Xunit;

public static class Bilety
{
    public static bool MaZnizke(int wiek) => wiek >= 18 && wiek <= 65;
}

public class BiletyTests
{
    [Theory]
    [InlineData(17, false)] // granica K1/K2
    [InlineData(18, true)]
    [InlineData(40, true)]  // środek klasy poprawnej
    [InlineData(65, true)]
    [InlineData(66, false)] // granica K2/K3
    public void Znizka_od_18_do_65_lat(int wiek, bool oczekiwany)
    {
        Assert.Equal(oczekiwany, Bilety.MaZnizke(wiek));
    }
}
```

Gdyby programista napisał `wiek > 18`, test dla 18 by nie przeszedł. Test z wartością 40 tego defektu by nie wykrył.

## Schemat

```mermaid
flowchart LR
    accTitle: Klasy równoważności i wartości brzegowe dla wieku 18–65
    accDescr: Oś liczbowa z trzema klasami: poniżej 18 niepoprawna, od 18 do 65 poprawna, powyżej 65 niepoprawna. Wartości brzegowe do testów to 17, 18, 65 i 66.
    K1["K1: poniżej 18<br/>❌ brak zniżki"] -->|"17 ⟷ 18"| K2["K2: 18–65<br/>✔ zniżka"]
    K2 -->|"65 ⟷ 66"| K3["K3: powyżej 65<br/>❌ brak zniżki"]
```

??? note "Opis tekstowy schematu"
    Trzy klasy wieku: K1 (poniżej 18, brak zniżki), K2 (18–65, zniżka) i K3 (powyżej 65, brak zniżki). Na granicy K1 i K2 testujemy 17 i 18, a na granicy K2 i K3 – 65 i 66.

## Najważniejsze pojęcia

- [klasy równoważności](../slownik.md#klasy-rownowaznosci) (*equivalence partitioning*)
- [wartości brzegowe](../slownik.md#wartosci-brzegowe) (*boundary value analysis*)
- [tablica decyzyjna](../slownik.md#tablica-decyzyjna) (*decision table*)
- [przejścia między stanami](../slownik.md#przejscia-miedzy-stanami) (*state transition testing*)
- [przypadek testowy](../slownik.md#przypadek-testowy) (*test case*)
- [testowanie czarnoskrzynkowe](../slownik.md#testowanie-czarnoskrzynkowe) (*black-box testing*)

## Na pracowni

Do formularza z kilkoma polami (wiek, kwota, kod pocztowy) wyznaczysz klasy równoważności i wartości brzegowe, a potem zapiszesz je jako test sparametryzowany w xUnit.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-06.json"></div>
