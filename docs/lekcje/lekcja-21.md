# Lekcja 21. Testy akceptacyjne i zgodność z oczekiwaniami klienta

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.15</span> – Efekt 3. przeprowadza testy: „weryfikuje zgodność aplikacji z oczekiwaniami klienta”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz opisać, jak przebiegają testy akceptacyjne, zapisać kryteria akceptacji do historyjki użytkownika (także w formacie Given–When–Then) i wyjaśnić, czym kończy się odbiór oprogramowania.

## Teoria w pigułce

### Po co testy akceptacyjne

Program może być zgodny ze specyfikacją i mimo to nie spełniać potrzeb klienta – bo specyfikacja była niepełna albo potrzeby się zmieniły. [**Testy akceptacyjne**](../slownik.md#testy-akceptacyjne) to [**walidacja**](../slownik.md#walidacja): klient i użytkownicy sprawdzają, czy system nadaje się do pracy w ich rzeczywistych warunkach. Ich wynikiem jest decyzja: **odebrać** system (wdrożyć) czy **nie**.

| Odmiana (powtórka z lekcji 4) | Kto | Co sprawdza |
|---|---|---|
| Akceptacyjne użytkownika (UAT) | przyszli użytkownicy | czy da się wykonać codzienną pracę |
| Operacyjne | administratorzy | kopie zapasowe, odtwarzanie, instalacja, monitoring |
| Kontraktowe | klient | zgodność z umową |
| Regulacyjne | klient, audytor | zgodność z prawem (np. RODO, przepisy podatkowe) |
| Alfa / beta | użytkownicy u producenta / u siebie | odbiór przez szerszą grupę |

### Historyjki i kryteria akceptacji

W projektach zwinnych wymagania zapisuje się jako [**historyjki użytkownika**](../slownik.md#historyjka-uzytkownika) (*user story*):

> **Jako** nauczyciel **chcę** wyeksportować oceny klasy do pliku CSV, **aby** wczytać je do arkusza kalkulacyjnego.

Do każdej historyjki zespół ustala z klientem [**kryteria akceptacji**](../slownik.md#kryteria-akceptacji) (*acceptance criteria*) – warunki, które muszą być spełnione, żeby uznać ją za zrobioną:

- plik ma kolumny: nazwisko, imię, przedmiot, ocena,
- polskie znaki wyświetlają się poprawnie po otwarciu w Excelu,
- eksport klasy 30-osobowej trwa najwyżej 3 sekundy.

Kryteria akceptacji są jednocześnie **podstawą testów akceptacyjnych**.

### BDD i Given–When–Then

[**BDD**](../slownik.md#bdd) (*Behavior-Driven Development*) to podejście, w którym kryteria akceptacji zapisuje się jako przykłady w prostym, ustrukturyzowanym języku **Gherkin**:

- **Given** (Zakładając, że) – stan początkowy,
- **When** (Jeżeli) – akcja użytkownika,
- **Then** (Wtedy) – oczekiwany rezultat.

Takie scenariusze rozumie klient, a narzędzia (w .NET: **Reqnroll**, dawniej SpecFlow; w Javie i JavaScripcie: Cucumber) potrafią je uruchamiać jako testy automatyczne.

### Przebieg odbioru

1. Zespół przygotowuje środowisko akceptacyjne (zbliżone do produkcji) i dane.
2. Klient z zespołem ustala scenariusze na podstawie kryteriów akceptacji.
3. Użytkownicy wykonują scenariusze i zgłaszają uwagi.
4. Defekty krytyczne są poprawiane i weryfikowane.
5. Podpisanie **protokołu odbioru** – z uwagami lub bez.

!!! warning "Na egzaminie"
    Testy akceptacyjne **wykonuje klient lub użytkownik**, a ich podstawą są **wymagania biznesowe i kryteria akceptacji**. Nie służą do szukania drobnych defektów w kodzie – te powinny zostać wykryte wcześniej.

## Przykład

Kryterium akceptacji zapisane w Gherkinie (plik `Eksport.feature`):

```gherkin
Feature: Eksport ocen do CSV

  Scenario: Nauczyciel eksportuje oceny klasy
    Given jestem zalogowany jako nauczyciel klasy "4TP"
    And klasa "4TP" ma oceny z przedmiotu "Testowanie"
    When wybieram "Eksportuj do CSV"
    Then pobiera się plik "4TP_Testowanie.csv"
    And plik zawiera kolumny "nazwisko;imię;przedmiot;ocena"
```

Narzędzie Reqnroll łączy każdy krok z metodą w C# (tzw. *step definition*), np. krok `When wybieram "Eksportuj do CSV"` wywołuje kod klikający przycisk w aplikacji, a krok `Then` zawiera asercje.

!!! example "W innych językach"
    Gherkin można pisać po polsku (`# language: pl` i słowa *Zakładając*, *Jeżeli*, *Wtedy*). W Pythonie scenariusze uruchamia biblioteka **behave**, w Javie – **Cucumber**.

## Schemat

```mermaid
flowchart LR
    accTitle: Od historyjki do odbioru
    accDescr: Klient i zespół zapisują historyjkę użytkownika, ustalają kryteria akceptacji, na ich podstawie powstają scenariusze testów akceptacyjnych, które wykonują użytkownicy. Jeśli kryteria są spełnione, klient podpisuje protokół odbioru, a jeśli nie – zespół wprowadza poprawki.
    H["Historyjka<br/>Jako… chcę… aby…"] --> K["Kryteria akceptacji"] --> S["Scenariusze<br/>Given–When–Then"] --> T{"Testy z użytkownikami<br/>kryteria spełnione?"}
    T -->|"tak"| O["✍️ Protokół odbioru"]
    T -->|"nie"| P["Poprawki"] --> T
```

??? note "Opis tekstowy schematu"
    Historyjka użytkownika → kryteria akceptacji → scenariusze Given–When–Then → testy z użytkownikami. Jeśli kryteria są spełnione – podpisanie protokołu odbioru. Jeśli nie – poprawki i ponowne testy.

## Najważniejsze pojęcia

- [testy akceptacyjne](../slownik.md#testy-akceptacyjne) (*acceptance testing*)
- [walidacja](../slownik.md#walidacja) (*validation*)
- [historyjka użytkownika](../slownik.md#historyjka-uzytkownika) (*user story*)
- [kryteria akceptacji](../slownik.md#kryteria-akceptacji) (*acceptance criteria*)
- [BDD](../slownik.md#bdd) (*Behavior-Driven Development*)
- [testy alfa i beta](../slownik.md#testy-alfa-i-beta) (*alpha / beta testing*)

## Na pracowni

Do aplikacji z zajęć napiszesz kilka historyjek użytkownika z kryteriami akceptacji w formacie Given–When–Then, a potem przeprowadzisz „odbiór” z kolegą z klasy w roli klienta.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-21.json"></div>
