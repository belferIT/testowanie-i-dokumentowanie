# Lekcja 11. Testy jednostkowe i asercje (xUnit)

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.1.2</span> – Efekt 1. przeprowadza walidację kodu programu: „wykonuje testy tworzonych programów”  
<span class="kod-kryterium">INF.04.8.3.3</span> – Efekt 3. przeprowadza testy: „przeprowadza testy funkcjonalne”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz zbudować test jednostkowy według wzorca AAA, dobrać właściwą asercję xUnit i odczytać wynik testu.

## Teoria w pigułce

### Test jednostkowy

[**Test jednostkowy**](../slownik.md#testy-jednostkowe) (*unit test*) to metoda, która wywołuje kawałek kodu produkcyjnego i sprawdza wynik. Dobry test jednostkowy ma cechy **FIRST**:

| Litera | Cecha | Znaczenie |
|---|---|---|
| F | *Fast* – szybki | trwa milisekundy, można uruchamiać setki razy dziennie |
| I | *Independent* – niezależny | nie zależy od innych testów ani od kolejności |
| R | *Repeatable* – powtarzalny | ten sam wynik za każdym razem, bez sieci i bazy danych |
| S | *Self-validating* – samosprawdzający | sam mówi „zaliczony” lub „niezaliczony” – dzięki asercji |
| T | *Timely* – na czas | pisany razem z kodem (albo przed nim – lekcja 12) |

### Wzorzec AAA

Każdy test ma trzy części – [**AAA**](../slownik.md#wzorzec-aaa) (*Arrange–Act–Assert*):

1. **Arrange** (przygotuj) – utwórz obiekty i dane,
2. **Act** (wykonaj) – wywołaj testowaną metodę,
3. **Assert** (sprawdź) – porównaj wynik z oczekiwanym.

### xUnit w pigułce

| Element | Znaczenie |
|---|---|
| `[Fact]` | test bez parametrów – zawsze ten sam przypadek |
| `[Theory]` + `[InlineData(...)]` | test sparametryzowany, wykonywany dla każdego zestawu danych |
| konstruktor klasy testowej | przygotowanie przed **każdym** testem (xUnit tworzy nowy obiekt klasy dla każdego testu) |
| `IDisposable.Dispose()` | sprzątanie po każdym teście |
| `[Fact(Skip = "powód")]` | pominięcie testu |

### Asercje

[**Asercja**](../slownik.md#asercja) (*assertion*) to sprawdzenie warunku. Gdy jest fałszywa, test kończy się niepowodzeniem i pokazuje różnicę.

| Asercja | Sprawdza, czy… |
|---|---|
| `Assert.Equal(oczekiwana, rzeczywista)` | wartości są równe |
| `Assert.NotEqual(a, b)` | wartości są różne |
| `Assert.True(warunek)` / `Assert.False(warunek)` | warunek jest prawdziwy / fałszywy |
| `Assert.Null(obj)` / `Assert.NotNull(obj)` | obiekt jest / nie jest `null` |
| `Assert.Throws<TWyjatek>(() => ...)` | kod zgłasza wyjątek danego typu |
| `Assert.Contains(element, kolekcja)` | kolekcja zawiera element |
| `Assert.InRange(wartosc, min, max)` | wartość mieści się w przedziale |
| `Assert.Equal(3.14, wynik, 2)` | liczby `double` są równe z dokładnością do 2 miejsc po przecinku |

!!! warning "Na egzaminie"
    W `Assert.Equal` **pierwszy** argument to wartość **oczekiwana**, drugi – **rzeczywista** (wynik metody). Zamiana kolejności nie zmienia wyniku testu, ale komunikat o błędzie staje się mylący.

### Wynik testu

- **zaliczony** (zielony, *passed*) – wszystkie asercje prawdziwe,
- **niezaliczony** (czerwony, *failed*) – asercja fałszywa albo nieoczekiwany wyjątek,
- **pominięty** (*skipped*).

Nazwa testu powinna mówić, co jest sprawdzane, np. `Wyplata_wiekszej_kwoty_niz_saldo_zglasza_wyjatek`. Po niej od razu widać, co nie działa.

## Przykład

```csharp
using System;
using Xunit;

public class Konto
{
    public decimal Saldo { get; private set; }

    public void Wplac(decimal kwota)
    {
        if (kwota <= 0) throw new ArgumentException("Kwota musi być dodatnia.");
        Saldo += kwota;
    }

    public void Wyplac(decimal kwota)
    {
        if (kwota > Saldo) throw new InvalidOperationException("Brak środków.");
        Saldo -= kwota;
    }
}

public class KontoTests
{
    [Fact]
    public void Wplata_zwieksza_saldo()
    {
        // Arrange
        var konto = new Konto();

        // Act
        konto.Wplac(100m);

        // Assert
        Assert.Equal(100m, konto.Saldo);
    }

    [Fact]
    public void Wyplata_wiekszej_kwoty_niz_saldo_zglasza_wyjatek()
    {
        var konto = new Konto();
        konto.Wplac(50m);

        Assert.Throws<InvalidOperationException>(() => konto.Wyplac(80m));
    }

    [Theory]
    [InlineData(0)]
    [InlineData(-10)]
    public void Wplata_niedodatniej_kwoty_zglasza_wyjatek(int kwota)
    {
        var konto = new Konto();

        Assert.Throws<ArgumentException>(() => konto.Wplac(kwota));
    }
}
```

!!! example "W innych językach"
    **pytest:** zwykłe `assert konto.saldo == 100`, a wyjątek: `with pytest.raises(ValueError): ...`. **JUnit 5:** `assertEquals(100, konto.getSaldo())` i `assertThrows(IllegalStateException.class, () -> ...)`.

## Schemat

```mermaid
flowchart LR
    accTitle: Wzorzec AAA
    accDescr: Test jednostkowy składa się z trzech kroków: Arrange przygotowuje obiekty i dane, Act wywołuje testowaną metodę, Assert porównuje wynik z oczekiwanym. Jeśli asercja jest prawdziwa, test jest zaliczony, jeśli nie – niezaliczony.
    A["Arrange<br/>przygotuj dane"] --> B["Act<br/>wywołaj metodę"] --> C{"Assert<br/>wynik = oczekiwany?"}
    C -->|"tak"| P["✔ zaliczony"]
    C -->|"nie"| F["✘ niezaliczony"]
```

??? note "Opis tekstowy schematu"
    Arrange (przygotuj dane) → Act (wywołaj metodę) → Assert (czy wynik jest równy oczekiwanemu?). Tak – test zaliczony, nie – test niezaliczony.

## Najważniejsze pojęcia

- [testy jednostkowe](../slownik.md#testy-jednostkowe) (*unit testing*)
- [asercja](../slownik.md#asercja) (*assertion*)
- [wzorzec AAA](../slownik.md#wzorzec-aaa) (*Arrange–Act–Assert*)
- [framework testowy](../slownik.md#framework-testowy) (*test framework*)
- [przypadek testowy](../slownik.md#przypadek-testowy) (*test case*)
- [wyjątek](../slownik.md#wyjatek) (*exception*)

## Na pracowni

Napiszesz zestaw testów xUnit dla klasy z logiką biznesową (`[Fact]`, `[Theory]`, `Assert.Throws`), uruchomisz je i poprawisz kod tak, aby wszystkie przechodziły.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-11.json"></div>
