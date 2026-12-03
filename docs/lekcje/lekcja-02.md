# Lekcja 2. Testowanie w cyklu życia oprogramowania, model V

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.4</span> – Efekt 3. przeprowadza testy: „przeprowadza testy w kolejnych fazach projektu informatycznego”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz opisać, jakie testy wykonuje się w kolejnych fazach projektu informatycznego, narysować model V i odróżnić weryfikację od walidacji oraz retest od testów regresyjnych.

## Teoria w pigułce

### Cykl życia oprogramowania

[**Cykl życia oprogramowania**](../slownik.md#cykl-zycia-oprogramowania) (*software development lifecycle, SDLC*) to kolejne etapy powstawania programu: od pomysłu, przez wymagania, projekt, kodowanie i testy, po wdrożenie, utrzymanie i wycofanie z użycia.

Etapy można układać na różne sposoby. Najważniejsze modele:

| Model | Jak przebiega | Kiedy testujemy |
|---|---|---|
| [**Kaskadowy**](../slownik.md#model-kaskadowy) (*waterfall*) | etapy jeden po drugim, bez powrotów | dopiero po zakończeniu kodowania |
| [**Model V**](../slownik.md#model-v) (*V-model*) | jak kaskadowy, ale każdemu etapowi tworzenia odpowiada poziom testów | testy **projektuje się** od początku, wykonuje po kodowaniu |
| **Przyrostowy / iteracyjny** (*incremental / iterative*) | program powstaje w kawałkach, każdy kawałek przechodzi wszystkie etapy | w każdej iteracji |
| [**Zwinny**](../slownik.md#metodyka-zwinna) (*agile*, np. Scrum) | krótkie iteracje (sprinty, 1–4 tygodnie), stały kontakt z klientem | ciągle, w każdym sprincie; testy są częścią „definicji ukończenia” |

### Model V

Lewe ramię litery V to tworzenie (od ogółu do szczegółu), prawe – testowanie (od szczegółu do ogółu). Etapy leżące naprzeciw siebie są ze sobą powiązane: na podstawie dokumentu z lewej strony projektuje się testy po prawej.

| Etap tworzenia (lewe ramię) | Poziom testów (prawe ramię) |
|---|---|
| Analiza wymagań biznesowych / użytkownika | Testy akceptacyjne |
| Specyfikacja wymagań systemowych | Testy systemowe |
| Projekt architektury | Testy integracyjne |
| Projekt szczegółowy modułów | Testy jednostkowe (modułowe) |
| ↘ Kodowanie (dół litery V) ↗ | |

!!! warning "Na egzaminie"
    Częste pytanie: *„Której fazie odpowiadają testy akceptacyjne / jednostkowe?”* Zapamiętaj pary od góry: **wymagania ↔ akceptacyjne**, **specyfikacja systemu ↔ systemowe**, **architektura ↔ integracyjne**, **projekt modułów ↔ jednostkowe**.

### Weryfikacja i walidacja

| | [Weryfikacja](../slownik.md#weryfikacja) | [Walidacja](../slownik.md#walidacja) |
|---|---|---|
| Pytanie | Czy budujemy produkt **poprawnie**? | Czy budujemy **właściwy** produkt? |
| Porównujemy z | specyfikacją, projektem | rzeczywistymi potrzebami użytkownika |
| Przykład | przegląd kodu, test jednostkowy | test akceptacyjny z klientem |

### Wczesne testowanie

Im później wykryjesz defekt, tym droższa poprawka. Defekt w wymaganiu, znaleziony dopiero u klienta, oznacza zmianę projektu, kodu, testów i dokumentacji. Często podaje się przybliżoną regułę: poprawka po wdrożeniu kosztuje dziesiątki razy więcej niż na etapie wymagań.

Dlatego testowanie zaczyna się **jak najwcześniej** (*shift-left*): tester czyta wymagania, zadaje pytania i projektuje testy, zanim powstanie kod.

### Testy po zmianach

Każda zmiana w programie (poprawka, nowa funkcja, aktualizacja bibliotek) wymaga dwóch rodzajów testów:

| Rodzaj | Ang. | Co sprawdza |
|---|---|---|
| [**Testowanie potwierdzające**](../slownik.md#testowanie-potwierdzajace) (retest) | *confirmation testing* | czy **poprawiony defekt** naprawdę zniknął – powtarzamy test, który wcześniej nie przeszedł |
| [**Testowanie regresyjne**](../slownik.md#testowanie-regresyjne) | *regression testing* | czy zmiana **nie zepsuła** czegoś, co wcześniej działało |

Testy regresyjne powtarza się bardzo często, dlatego najczęściej się je automatyzuje.

!!! note "Uwaga"
    Testy wykonuje się także po wdrożeniu, w fazie **utrzymania** (*maintenance testing*): przy poprawkach, migracji na nowy serwer lub wycofywaniu funkcji.

## Przykład

Wczesne testowanie w praktyce: wymaganie brzmi „zamówienie za co najmniej 100 zł dostaje 10% rabatu”. Test można napisać od razu, na podstawie wymagania (xUnit):

```csharp
using Xunit;

public class KalkulatorZamowien
{
    public decimal DoZaplaty(decimal kwota) => kwota >= 100m ? kwota * 0.9m : kwota;
}

public class KalkulatorZamowienTests
{
    [Fact]
    public void Zamowienie_za_100_zl_dostaje_rabat_10_procent()
    {
        var kalkulator = new KalkulatorZamowien();

        decimal doZaplaty = kalkulator.DoZaplaty(100m);

        Assert.Equal(90m, doZaplaty);
    }
}
```

Już pisząc ten test, tester może zapytać klienta: *czy rabat dotyczy kwoty z kosztami dostawy, czy bez?* To jest właśnie wczesne wykrywanie defektów w wymaganiach.

!!! example "W innych językach"
    W **Pythonie** (pytest) ten sam test to funkcja `def test_rabat(): assert do_zaplaty(100) == 90`. W **Javie** (JUnit 5) metoda z adnotacją `@Test` i `assertEquals(...)`.

## Schemat

```mermaid
flowchart TB
    accTitle: Model V
    accDescr: Lewe ramię to etapy tworzenia od wymagań do projektu modułów, dół to kodowanie, prawe ramię to poziomy testów od jednostkowych do akceptacyjnych. Przerywane strzałki łączą etap z odpowiadającym mu poziomem testów.
    W["Analiza wymagań"] --> S["Specyfikacja systemu"]
    S --> A["Projekt architektury"]
    A --> M["Projekt modułów"]
    M --> K(["Kodowanie"])
    K --> TJ["Testy jednostkowe"]
    TJ --> TI["Testy integracyjne"]
    TI --> TS["Testy systemowe"]
    TS --> TA["Testy akceptacyjne"]
    W -.-> TA
    S -.-> TS
    A -.-> TI
    M -.-> TJ
```

??? note "Opis tekstowy schematu"
    Lewe ramię: analiza wymagań → specyfikacja systemu → projekt architektury → projekt modułów. Na dole: kodowanie. Prawe ramię: testy jednostkowe → integracyjne → systemowe → akceptacyjne. Pary powiązane: wymagania – testy akceptacyjne, specyfikacja systemu – testy systemowe, architektura – testy integracyjne, projekt modułów – testy jednostkowe.

## Najważniejsze pojęcia

- [cykl życia oprogramowania](../slownik.md#cykl-zycia-oprogramowania) (*SDLC*)
- [model kaskadowy](../slownik.md#model-kaskadowy) (*waterfall model*)
- [model V](../slownik.md#model-v) (*V-model*)
- [metodyka zwinna](../slownik.md#metodyka-zwinna) (*agile*)
- [weryfikacja](../slownik.md#weryfikacja) (*verification*)
- [walidacja](../slownik.md#walidacja) (*validation*)
- [testowanie potwierdzające](../slownik.md#testowanie-potwierdzajace) (*confirmation testing, retest*)
- [testowanie regresyjne](../slownik.md#testowanie-regresyjne) (*regression testing*)

## Na pracowni

Do krótkiej specyfikacji aplikacji przypiszesz, jakie testy i na jakim etapie trzeba zaplanować, a po poprawce defektu wykonasz retest i testy regresyjne.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-02.json"></div>
