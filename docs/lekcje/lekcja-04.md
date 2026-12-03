# Lekcja 4. Poziomy testów: jednostkowe, integracyjne, systemowe, akceptacyjne

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.1</span> – Efekt 3. przeprowadza testy: „charakteryzuje metodyki testowania”  
<span class="kod-kryterium">INF.04.8.3.4</span> – Efekt 3. przeprowadza testy: „przeprowadza testy w kolejnych fazach projektu informatycznego”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz wymienić cztery poziomy testów, powiedzieć, co się na każdym z nich sprawdza, kto je wykonuje i w jakim środowisku. Umiesz też wyjaśnić, czym jest piramida testów.

## Teoria w pigułce

**Poziom testów** (*test level*) to grupa testów wykonywanych dla jednego etapu tworzenia programu. W modelu V (lekcja 2) każdy poziom ma swój odpowiednik po lewej stronie litery V.

| Poziom | Co testujemy | Podstawa testów | Kto zwykle | Typowe defekty |
|---|---|---|---|---|
| [**Jednostkowe**](../slownik.md#testy-jednostkowe) (modułowe, *unit / component*) | pojedynczą metodę lub klasę, w izolacji | projekt szczegółowy, kod | programista | zła logika, złe obliczenia |
| [**Integracyjne**](../slownik.md#testy-integracyjne) (*integration*) | współpracę modułów lub systemów | projekt architektury, interfejsy, API | programista / tester | złe dane przekazywane między modułami, niezgodne formaty |
| [**Systemowe**](../slownik.md#testy-systemowe) (*system*) | cały system jako całość | specyfikacja wymagań | niezależny tester | brak funkcji, złe działanie całego procesu |
| [**Akceptacyjne**](../slownik.md#testy-akceptacyjne) (*acceptance*) | czy system nadaje się do użycia przez klienta | wymagania biznesowe, umowa | klient, użytkownicy | system nie pasuje do pracy użytkowników |

### Kilka ważnych szczegółów

**Testy jednostkowe** są szybkie (milisekundy) i jest ich najwięcej. Moduł testuje się w izolacji – zależności, np. bazę danych, zastępuje się atrapami (lekcja 13).

**Testy integracyjne** dzielą się na:

- integrację **modułów** – np. klasa `ZamowienieService` + repozytorium z bazą danych,
- integrację **systemów** – np. sklep internetowy + bramka płatności + firma kurierska.

Strategie łączenia: **wielki wybuch** (*big bang* – wszystko naraz, trudno znaleźć przyczynę awarii) albo **przyrostowo**, moduł po module (zstępująco lub wstępująco).

**Testy systemowe** wykonuje się w środowisku jak najbardziej podobnym do produkcyjnego. Obejmują testy funkcjonalne i niefunkcjonalne (wydajność, bezpieczeństwo, użyteczność).

**Testy akceptacyjne** mają kilka odmian:

| Odmiana | Opis |
|---|---|
| Akceptacyjne użytkownika (UAT) | przyszli użytkownicy sprawdzają, czy mogą wykonać swoją pracę |
| Operacyjne | administratorzy sprawdzają kopie zapasowe, odtwarzanie po awarii, instalację |
| Kontraktowe i regulacyjne | zgodność z umową i z przepisami (np. RODO) |
| [**Alfa i beta**](../slownik.md#testy-alfa-i-beta) | alfa – u producenta, z udziałem użytkowników; beta – u użytkowników, w ich środowisku (np. wersja beta aplikacji w sklepie) |

!!! warning "Na egzaminie"
    Pamiętaj: **alfa = u producenta**, **beta = u klienta/użytkowników**. Testy akceptacyjne wykonuje **klient lub użytkownik**, a nie programista.

### Piramida testów

[**Piramida testów**](../slownik.md#piramida-testow) (*test pyramid*) pokazuje, ile testów warto mieć na każdym poziomie: dużo szybkich i tanich testów jednostkowych na dole, mniej integracyjnych w środku i najmniej powolnych testów całego systemu (np. przez interfejs użytkownika) na górze.

!!! note "Uwaga"
    Poziom testów (*gdzie* testujemy) to co innego niż typ testów (*co* sprawdzamy: funkcje, wydajność, bezpieczeństwo). Typy omawia lekcja 5. Na każdym poziomie można wykonywać różne typy testów.

## Przykład

Ten sam kod, dwa poziomy testów. Klasa liczy cenę biletu, a serwis pobiera cennik z repozytorium.

```csharp
using Xunit;

public interface ICennik
{
    decimal CenaNormalna(string linia);
}

public class KalkulatorBiletu
{
    private readonly ICennik _cennik;
    public KalkulatorBiletu(ICennik cennik) => _cennik = cennik;

    public decimal Cena(string linia, bool ulgowy)
    {
        decimal cena = _cennik.CenaNormalna(linia);
        return ulgowy ? cena * 0.5m : cena;
    }
}

// Test jednostkowy: cennik zastąpiony prostą atrapą, test sprawdza tylko logikę ulgi.
public class StalyCennik : ICennik
{
    public decimal CenaNormalna(string linia) => 4.00m;
}

public class KalkulatorBiletuTests
{
    [Fact]
    public void Bilet_ulgowy_kosztuje_polowe_ceny()
    {
        var kalkulator = new KalkulatorBiletu(new StalyCennik());

        Assert.Equal(2.00m, kalkulator.Cena("12", ulgowy: true));
    }
}
```

Test **integracyjny** użyłby prawdziwej klasy cennika czytającej dane z bazy i sprawdziłby, czy obie klasy dobrze ze sobą współpracują.

## Schemat

```mermaid
flowchart TB
    accTitle: Piramida testów
    accDescr: Na górze najmniej testów systemowych i akceptacyjnych, w środku testy integracyjne, na dole najwięcej testów jednostkowych. Im wyżej, tym testy wolniejsze i droższe.
    E2E["▲ Testy systemowe / akceptacyjne (E2E)<br/>najmniej, wolne, drogie"]
    INT["Testy integracyjne<br/>średnio"]
    UNIT["Testy jednostkowe<br/>najwięcej, szybkie, tanie"]
    E2E --- INT --- UNIT
```

??? note "Opis tekstowy schematu"
    Piramida testów od góry: testy systemowe i akceptacyjne (najmniej, wolne i drogie), testy integracyjne (średnio), testy jednostkowe (najwięcej, szybkie i tanie).

## Najważniejsze pojęcia

- [testy jednostkowe](../slownik.md#testy-jednostkowe) (*unit / component testing*)
- [testy integracyjne](../slownik.md#testy-integracyjne) (*integration testing*)
- [testy systemowe](../slownik.md#testy-systemowe) (*system testing*)
- [testy akceptacyjne](../slownik.md#testy-akceptacyjne) (*acceptance testing*)
- [testy alfa i beta](../slownik.md#testy-alfa-i-beta) (*alpha / beta testing*)
- [piramida testów](../slownik.md#piramida-testow) (*test pyramid*)
- [model V](../slownik.md#model-v) (*V-model*)

## Na pracowni

Do jednej aplikacji napiszesz test jednostkowy i test integracyjny tej samej funkcji i porównasz, co każdy z nich sprawdza i jak długo trwa.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-04.json"></div>
