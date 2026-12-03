# Lekcja 13. Testy integracyjne, atrapy (mock, stub)

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.4</span> – Efekt 3. przeprowadza testy: „przeprowadza testy w kolejnych fazach projektu informatycznego”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz wyjaśnić, czym różnią się strategie integracji, do czego służą atrapy, i odróżnić zaślepkę (stub) od mocka i sterownika.

## Teoria w pigułce

### Testy integracyjne

[**Testy integracyjne**](../slownik.md#testy-integracyjne) sprawdzają **interfejsy i współpracę** między modułami lub systemami: czy dane są przekazywane w dobrym formacie, w dobrej kolejności i czy obie strony rozumieją je tak samo. Typowe defekty: zła kolejność parametrów, inne jednostki (złote i grosze), inny format daty, brak obsługi błędu z drugiej strony.

### Strategie integracji

| Strategia | Jak | Plusy | Minusy |
|---|---|---|---|
| **Wielki wybuch** (*big bang*) | wszystkie moduły naraz | szybki start | trudno znaleźć przyczynę awarii |
| **Zstępująca** (*top-down*) | od modułu głównego w dół; brakujące moduły niższe zastępują **zaślepki** | wcześnie widać działanie całości | potrzeba wielu zaślepek |
| **Wstępująca** (*bottom-up*) | od modułów najniższych w górę; moduł wyższy zastępuje **sterownik** | dokładnie przetestowane podstawy | całość widać dopiero na końcu |

### Atrapy

[**Atrapa**](../slownik.md#atrapa) (*test double*) to obiekt, który w teście zastępuje prawdziwą zależność: bazę danych, usługę sieciową, zegar systemowy, wysyłkę e-maili. Dzięki atrapom test jest szybki, powtarzalny i niezależny od świata zewnętrznego.

| Rodzaj | Ang. | Do czego służy |
|---|---|---|
| [**Zaślepka**](../slownik.md#zaslepka) | *stub* | zwraca **przygotowane z góry dane**, np. kurs euro zawsze 4,30 |
| [**Mock**](../slownik.md#mock) (obiekt pozorny) | *mock* | jak zaślepka, ale dodatkowo **sprawdza, czy i jak go wywołano** (np. „metodę `Wyslij` wywołano dokładnie raz”) |
| **Fake** (imitacja) | *fake* | uproszczona, ale działająca implementacja, np. baza danych w pamięci |
| **Szpieg** | *spy* | zapisuje wywołania, żeby test mógł je potem sprawdzić |
| [**Sterownik**](../slownik.md#sterownik) | *driver* | kod, który **wywołuje** testowany moduł zamiast brakującego modułu wyższego poziomu |

!!! warning "Na egzaminie"
    **Zaślepka** zastępuje moduł **wywoływany** (niższy) i zwraca gotowe dane. **Sterownik** zastępuje moduł **wywołujący** (wyższy). Mock to zaślepka, która **weryfikuje wywołania**.

### Wstrzykiwanie zależności

Żeby podmienić zależność na atrapę, klasa nie może sama tworzyć obiektu `new BazaDanych()`. Zależność dostaje z zewnątrz, zwykle przez konstruktor, jako **interfejs**. To [**wstrzykiwanie zależności**](../slownik.md#wstrzykiwanie-zaleznosci) (*dependency injection*).

W .NET atrapy tworzy się ręcznie albo biblioteką **Moq** lub **NSubstitute**.

## Przykład

Kantor przelicza waluty, pobierając kurs z usługi sieciowej. W teście usługę zastępuje atrapa.

```csharp
public interface IKursyWalut
{
    decimal Kurs(string waluta);
}

public class Kantor
{
    private readonly IKursyWalut _kursy;
    public Kantor(IKursyWalut kursy) => _kursy = kursy;   // wstrzykiwanie zależności

    public decimal NaZlote(decimal kwota, string waluta) => kwota * _kursy.Kurs(waluta);
}
```

=== "Zaślepka napisana ręcznie"

    ```csharp
    using Xunit;

    public class StalyKurs : IKursyWalut
    {
        public decimal Kurs(string waluta) => 4.30m;
    }

    public class KantorTests
    {
        [Fact]
        public void Przelicza_euro_na_zlote()
        {
            var kantor = new Kantor(new StalyKurs());

            Assert.Equal(430m, kantor.NaZlote(100m, "EUR"));
        }
    }
    ```

=== "Mock (biblioteka Moq)"

    ```csharp
    using Moq;
    using Xunit;

    public class KantorMockTests
    {
        [Fact]
        public void Pobiera_kurs_wlasciwej_waluty_dokladnie_raz()
        {
            var kursy = new Mock<IKursyWalut>();
            kursy.Setup(k => k.Kurs("EUR")).Returns(4.30m);
            var kantor = new Kantor(kursy.Object);

            decimal wynik = kantor.NaZlote(100m, "EUR");

            Assert.Equal(430m, wynik);
            kursy.Verify(k => k.Kurs("EUR"), Times.Once);   // weryfikacja wywołania
        }
    }
    ```

Test **integracyjny** użyłby prawdziwej klasy łączącej się z usługą kursów (np. API NBP) w środowisku testowym i sprawdziłby, czy dane są poprawnie pobierane i przeliczane.

!!! example "W innych językach"
    **Python:** `unittest.mock.Mock()` – `kursy.kurs.return_value = 4.30`, weryfikacja: `kursy.kurs.assert_called_once_with("EUR")`. **Java:** Mockito – `when(kursy.kurs("EUR")).thenReturn(...)` i `verify(kursy).kurs("EUR")`.

## Schemat

```mermaid
flowchart TB
    accTitle: Zaślepka i sterownik w integracji
    accDescr: W integracji zstępującej testowany moduł wyższego poziomu wywołuje zaślepkę zamiast brakującego modułu niższego. W integracji wstępującej sterownik wywołuje testowany moduł niższego poziomu zamiast brakującego modułu wyższego.
    subgraph TD["Zstępująca (top-down)"]
        M1["Testowany moduł<br/>wyższego poziomu"] -->|"wywołuje"| Z["Zaślepka (stub)<br/>zamiast modułu niższego"]
    end
    subgraph BU["Wstępująca (bottom-up)"]
        S["Sterownik (driver)<br/>zamiast modułu wyższego"] -->|"wywołuje"| M2["Testowany moduł<br/>niższego poziomu"]
    end
```

??? note "Opis tekstowy schematu"
    Integracja zstępująca: testowany moduł wyższego poziomu wywołuje zaślepkę, która zastępuje brakujący moduł niższy. Integracja wstępująca: sterownik zastępuje brakujący moduł wyższy i wywołuje testowany moduł niższego poziomu.

## Najważniejsze pojęcia

- [testy integracyjne](../slownik.md#testy-integracyjne) (*integration testing*)
- [atrapa](../slownik.md#atrapa) (*test double*)
- [zaślepka](../slownik.md#zaslepka) (*stub*)
- [mock](../slownik.md#mock) (*mock object*)
- [sterownik](../slownik.md#sterownik) (*driver*)
- [wstrzykiwanie zależności](../slownik.md#wstrzykiwanie-zaleznosci) (*dependency injection*)

## Na pracowni

Klasę zależną od bazy danych lub usługi sieciowej przetestujesz jednostkowo z zaślepką i mockiem (Moq), a potem napiszesz test integracyjny z prawdziwą bazą testową.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-13.json"></div>
