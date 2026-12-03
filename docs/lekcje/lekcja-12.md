# Lekcja 12. TDD i pokrycie kodu testami

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.1.2</span> – Efekt 1. przeprowadza walidację kodu programu: „wykonuje testy tworzonych programów”  
<span class="kod-kryterium">INF.04.8.3.14</span> – Efekt 3. przeprowadza testy: „testuje aplikację”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz opisać cykl TDD (czerwony – zielony – refaktoryzacja), wyjaśnić, co mierzy pokrycie kodu, i ocenić, co wynik pokrycia mówi o jakości testów.

## Teoria w pigułce

### TDD – najpierw test, potem kod

[**TDD**](../slownik.md#tdd) (*Test-Driven Development*, programowanie sterowane testami) to technika, w której programista **najpierw pisze test**, a dopiero potem kod, który ten test spełnia. Pracuje w krótkich cyklach:

| Krok | Kolor w Eksploratorze testów | Co robisz |
|---|---|---|
| 1. **Red** | 🔴 czerwony | Piszesz test nowej funkcji. Test **nie przechodzi** (albo nawet się nie kompiluje), bo kodu jeszcze nie ma. |
| 2. **Green** | 🟢 zielony | Piszesz **najprostszy** kod, który sprawia, że test przechodzi. |
| 3. **Refactor** | 🟢 zielony | Porządkujesz kod (nazwy, powtórzenia), testy nadal przechodzą. |

Potem wracasz do kroku 1 z kolejnym małym wymaganiem.

**Zalety TDD:**

- każda funkcja ma test od pierwszej chwili, a testy regresyjne powstają przy okazji,
- kod jest prostszy, bo piszesz tylko to, czego wymaga test,
- łatwiej o odwagę przy [refaktoryzacji](../slownik.md#refaktoryzacja) – testy pilnują, żeby nic się nie zepsuło,
- testy są żywą dokumentacją: pokazują, jak używać klasy.

**Wady:** na początku praca idzie wolniej i trzeba się tej techniki nauczyć. Trudno ją też stosować przy kodzie mocno związanym z interfejsem użytkownika.

!!! warning "Na egzaminie"
    Kolejność TDD: **test → kod → refaktoryzacja**. Pierwszy test **musi się nie udać**. Jeśli od razu przechodzi, to albo funkcja już istnieje, albo test niczego nie sprawdza.

### Pokrycie kodu

[**Pokrycie kodu**](../slownik.md#pokrycie-kodu) (*code coverage*) to procent kodu wykonanego podczas testów. Najczęstsze miary (lekcja 3):

| Miara | Co liczy |
|---|---|
| [pokrycie instrukcji](../slownik.md#pokrycie-instrukcji) (linii) | wykonane instrukcje / wszystkie instrukcje |
| [pokrycie gałęzi](../slownik.md#pokrycie-galezi) | wykonane gałęzie decyzji / wszystkie gałęzie |

W .NET pokrycie mierzy **coverlet**, a raport HTML tworzy **ReportGenerator**. Visual Studio Enterprise ma też wbudowaną analizę pokrycia.

### Co pokrycie mówi, a czego nie

- **Niskie pokrycie** to pewny sygnał: duża część kodu **nie była testowana**.
- **Wysokie pokrycie nie gwarantuje jakości.** Test może wykonać kod, ale nie mieć asercji albo sprawdzać złą rzecz. Pokrycie mówi, *co się wykonało*, a nie *czy wynik był dobry*.
- 100% pokrycia rzadko jest opłacalne. Zespoły ustalają próg, np. 80% dla logiki biznesowej.

!!! note "Uwaga"
    Kryterium **testuje aplikację** (8.3.14) obejmuje cały proces: dobór poziomów i typów testów (lekcje 4–5), projektowanie przypadków (6–7), testy jednostkowe (11) oraz ocenę, czy testy są wystarczające, m.in. na podstawie pokrycia.

## Przykład

TDD dla metody sprawdzającej rok przestępny. Rok jest przestępny, gdy dzieli się przez 4, ale nie przez 100, albo gdy dzieli się przez 400.

| Cykl | Red: nowy test | Green: najprostszy kod |
|---|---|---|
| 1 | `2024 → true` | `return rok % 4 == 0;` |
| 2 | `1900 → false` | `return rok % 4 == 0 && rok % 100 != 0;` |
| 3 | `2000 → true` | <code>return (rok % 4 == 0 &amp;&amp; rok % 100 != 0) &#124;&#124; rok % 400 == 0;</code> |

Kod i testy po trzecim cyklu:

```csharp
using Xunit;

public static class Kalendarz
{
    public static bool CzyPrzestepny(int rok) =>
        (rok % 4 == 0 && rok % 100 != 0) || rok % 400 == 0;
}

public class KalendarzTests
{
    [Theory]
    [InlineData(2024, true)]   // cykl 1
    [InlineData(1900, false)]  // cykl 2
    [InlineData(2000, true)]   // cykl 3
    [InlineData(2023, false)]
    public void Rozpoznaje_lata_przestepne(int rok, bool oczekiwany)
    {
        Assert.Equal(oczekiwany, Kalendarz.CzyPrzestepny(rok));
    }
}
```

Pomiar pokrycia z wiersza poleceń:

```bash
dotnet test --collect:"XPlat Code Coverage"
```

!!! example "W innych językach"
    **Python:** `pytest --cov=moj_modul` (wtyczka pytest-cov). **Java:** wtyczka JaCoCo w Maven lub Gradle tworzy raport HTML z pokryciem linii i gałęzi.

## Schemat

```mermaid
flowchart LR
    accTitle: Cykl TDD
    accDescr: Cykl TDD ma trzy kroki powtarzane w kółko: Red – napisz test, który nie przechodzi; Green – napisz najprostszy kod, aby test przeszedł; Refactor – popraw kod bez zmiany działania.
    R["🔴 Red<br/>napisz test,<br/>który nie przechodzi"] --> G["🟢 Green<br/>napisz najprostszy kod"]
    G --> F["🔵 Refactor<br/>uporządkuj kod"]
    F --> R
```

??? note "Opis tekstowy schematu"
    Cykl TDD powtarzany w kółko: Red (napisz test, który nie przechodzi) → Green (najprostszy kod, aby test przeszedł) → Refactor (uporządkuj kod, testy nadal przechodzą) → znów Red.

## Najważniejsze pojęcia

- [TDD](../slownik.md#tdd) (*Test-Driven Development*)
- [pokrycie kodu](../slownik.md#pokrycie-kodu) (*code coverage*)
- [pokrycie instrukcji](../slownik.md#pokrycie-instrukcji) (*statement coverage*)
- [pokrycie gałęzi](../slownik.md#pokrycie-galezi) (*branch coverage*)
- [refaktoryzacja](../slownik.md#refaktoryzacja) (*refactoring*)
- [testowanie regresyjne](../slownik.md#testowanie-regresyjne) (*regression testing*)

## Na pracowni

Napiszesz małą klasę metodą TDD (np. kalkulator ocen albo walidator numeru PESEL), zapiszesz w historii Git każdy krok red–green–refactor i zmierzysz pokrycie kodu.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-12.json"></div>
