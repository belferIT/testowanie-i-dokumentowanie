# Lekcja 3. Metodyki testowania: czarna i biała skrzynka, testy statyczne i dynamiczne

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.1</span> – Efekt 3. przeprowadza testy: „charakteryzuje metodyki testowania”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz scharakteryzować główne metodyki testowania: odróżnić testowanie statyczne od dynamicznego oraz techniki czarnej, białej i szarej skrzynki. Umiesz też obliczyć pokrycie instrukcji i gałęzi dla prostej metody.

## Teoria w pigułce

### Testowanie statyczne i dynamiczne

| | [Testowanie statyczne](../slownik.md#testowanie-statyczne) | [Testowanie dynamiczne](../slownik.md#testowanie-dynamiczne) |
|---|---|---|
| Ang. | *static testing* | *dynamic testing* |
| Czy uruchamiamy kod? | **nie** | **tak** |
| Co badamy | kod, wymagania, projekt, dokumentację | działający program |
| Co wykrywa | defekty bezpośrednio (np. niejasne wymaganie, nieużywaną zmienną) | awarie, które potem trzeba przeanalizować |
| Przykłady | przegląd, analiza statyczna | testy jednostkowe, systemowe, wydajnościowe |

Testowanie statyczne ma dwie formy:

- [**Przegląd**](../slownik.md#przeglad) (*review*) – ludzie czytają dokument lub kod i szukają defektów. Od najmniej do najbardziej formalnego: przegląd nieformalny → przejrzenie (*walkthrough*, prowadzi autor) → przegląd techniczny (*technical review*) → [**inspekcja**](../slownik.md#inspekcja) (*inspection*: moderator, role, listy kontrolne, metryki).
- [**Analiza statyczna**](../slownik.md#analiza-statyczna) (*static analysis*) – narzędzie sprawdza kod bez uruchamiania: kompilator (ostrzeżenia), analizatory Roslyn w Visual Studio, SonarQube, ESLint, Pylint.

!!! tip "Dlaczego to ważne"
    Testowanie statyczne znajduje defekty **wcześnie** – nawet w wymaganiach, zanim powstanie jakikolwiek kod. To najtańszy moment na poprawkę (lekcja 2).

### Czarna, biała i szara skrzynka

Techniki testowania dynamicznego dzielimy według tego, **skąd tester bierze przypadki testowe**:

| Technika | Ang. | Podstawa testów | Przykłady technik |
|---|---|---|---|
| [**Czarnej skrzynki**](../slownik.md#testowanie-czarnoskrzynkowe) | *black-box* | specyfikacja, wymagania – **bez** znajomości kodu | podział na [klasy równoważności](../slownik.md#klasy-rownowaznosci), [analiza wartości brzegowych](../slownik.md#wartosci-brzegowe), tablica decyzyjna, przejścia między stanami |
| [**Białej skrzynki**](../slownik.md#testowanie-bialoskrzynkowe) | *white-box* | wewnętrzna struktura kodu | [pokrycie instrukcji](../slownik.md#pokrycie-instrukcji), [pokrycie gałęzi](../slownik.md#pokrycie-galezi) |
| [**Szarej skrzynki**](../slownik.md#testowanie-szaroskrzynkowe) | *grey-box* | częściowa wiedza o budowie (np. struktura bazy, API) | test formularza połączony ze sprawdzeniem zapisu w bazie |
| **Oparte na doświadczeniu** | *experience-based* | wiedza i intuicja testera | [zgadywanie błędów](../slownik.md#zgadywanie-bledow), [testowanie eksploracyjne](../slownik.md#testowanie-eksploracyjne) |

!!! warning "Na egzaminie"
    Klasy równoważności, wartości brzegowe i tablice decyzyjne to techniki **czarnej** skrzynki. Pokrycie instrukcji i gałęzi to techniki **białej** skrzynki. To jedno z najczęstszych pytań.

### Pokrycie kodu

[**Pokrycie instrukcji**](../slownik.md#pokrycie-instrukcji) (*statement coverage*) – jaki procent instrukcji kodu wykonały testy.

[**Pokrycie gałęzi**](../slownik.md#pokrycie-galezi) (*branch coverage*, w starszych materiałach: pokrycie decyzji) – jaki procent możliwych wyników decyzji (`true` i `false` każdego `if`, pętli, `switch`) wykonały testy.

Zależność do zapamiętania: **100% pokrycia gałęzi daje 100% pokrycia instrukcji, ale nie odwrotnie.**

### Techniki oparte na doświadczeniu

- **Zgadywanie błędów** – tester przewiduje typowe pomyłki: puste pole, zero, liczba ujemna, bardzo długi tekst, polskie znaki.
- **Testowanie eksploracyjne** – tester jednocześnie poznaje aplikację, projektuje i wykonuje testy, bez wcześniej spisanych szczegółowych kroków. Notuje, co zrobił i co znalazł.

## Przykład

```csharp
public static string Ocena(int punkty)
{
    string wynik = "niezaliczone";
    if (punkty >= 50)
    {
        wynik = "zaliczone";
    }
    return wynik;
}
```

| Testy | Pokrycie instrukcji | Pokrycie gałęzi |
|---|---|---|
| `Ocena(60)` | 100% (wykonały się wszystkie 4 instrukcje) | 50% (tylko gałąź `true`) |
| `Ocena(60)` i `Ocena(30)` | 100% | 100% (`true` i `false`) |

Jeden test daje pełne pokrycie instrukcji, ale nie sprawdza, co się dzieje, gdy warunek jest fałszywy. Gdyby programista przez pomyłkę zainicjował `wynik = "zaliczone"`, test `Ocena(60)` dalej by przechodził – defekt wykryje dopiero `Ocena(30)`.

!!! example "W innych językach"
    Pokrycie mierzą narzędzia: w C# – **coverlet** (np. `dotnet test --collect:"XPlat Code Coverage"`), w Pythonie – **coverage.py** / `pytest-cov`, w Javie – **JaCoCo**.

## Schemat

```mermaid
flowchart TB
    accTitle: Podział metodyk testowania
    accDescr: Testowanie dzieli się na statyczne bez uruchamiania kodu, czyli przeglądy i analizę statyczną, oraz dynamiczne z uruchamianiem kodu, czyli techniki czarnej skrzynki, białej skrzynki, szarej skrzynki i oparte na doświadczeniu.
    T["Testowanie"] --> S["Statyczne<br/>(bez uruchamiania)"]
    T --> D["Dynamiczne<br/>(z uruchamianiem)"]
    S --> P["Przeglądy<br/>nieformalny … inspekcja"]
    S --> AS["Analiza statyczna<br/>kompilator, linter, SonarQube"]
    D --> CZ["Czarna skrzynka<br/>klasy równoważności, wartości brzegowe"]
    D --> BI["Biała skrzynka<br/>pokrycie instrukcji i gałęzi"]
    D --> SZ["Szara skrzynka"]
    D --> DO["Oparte na doświadczeniu<br/>zgadywanie błędów, eksploracyjne"]
```

??? note "Opis tekstowy schematu"
    Testowanie dzieli się na **statyczne** (bez uruchamiania kodu: przeglądy od nieformalnego do inspekcji oraz analiza statyczna) i **dynamiczne** (z uruchamianiem kodu: techniki czarnej skrzynki, białej skrzynki, szarej skrzynki oraz techniki oparte na doświadczeniu).

## Najważniejsze pojęcia

- [testowanie statyczne](../slownik.md#testowanie-statyczne) (*static testing*)
- [testowanie dynamiczne](../slownik.md#testowanie-dynamiczne) (*dynamic testing*)
- [przegląd](../slownik.md#przeglad) (*review*) i [inspekcja](../slownik.md#inspekcja) (*inspection*)
- [analiza statyczna](../slownik.md#analiza-statyczna) (*static analysis*)
- [testowanie czarnoskrzynkowe](../slownik.md#testowanie-czarnoskrzynkowe) (*black-box testing*)
- [testowanie białoskrzynkowe](../slownik.md#testowanie-bialoskrzynkowe) (*white-box testing*)
- [pokrycie instrukcji](../slownik.md#pokrycie-instrukcji) i [pokrycie gałęzi](../slownik.md#pokrycie-galezi) (*statement / branch coverage*)
- [testowanie eksploracyjne](../slownik.md#testowanie-eksploracyjne) (*exploratory testing*)

## Na pracowni

Przeprowadzisz przegląd kodu kolegi według listy kontrolnej, uruchomisz analizator statyczny w Visual Studio i zmierzysz pokrycie kodu swoimi testami.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-03.json"></div>
