# Lekcja 17. Testy użyteczności

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.5</span> – Efekt 3. przeprowadza testy: „przeprowadza testy niefunkcjonalne: użyteczności, wydajnościowe, obciążeniowe, zgodności, bezpieczeństwa”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz wyjaśnić, czym jest użyteczność i dostępność, opisać przebieg testu z użytkownikami i ocenę heurystyczną oraz wskazać typowe problemy z użytecznością.

## Teoria w pigułce

### Użyteczność

[**Użyteczność**](../slownik.md#uzytecznosc) (*usability*) to stopień, w jakim określeni użytkownicy mogą osiągnąć swoje cele **skutecznie**, **wydajnie** i z **satysfakcją** (norma ISO 9241-11).

| Miara | Pytanie | Przykład pomiaru |
|---|---|---|
| Skuteczność | Czy użytkownik wykonał zadanie? | 8 z 10 osób złożyło zamówienie |
| Wydajność | Ile go to kosztowało? | średni czas 2 min, 14 kliknięć |
| Satysfakcja | Jak się z tym czuł? | ankieta, np. kwestionariusz SUS |

### Metody testowania użyteczności

**1. Test z użytkownikami.** Przedstawiciele docelowych użytkowników wykonują przygotowane zadania, a moderator obserwuje i nie podpowiada. Często stosuje się metodę **myślenia na głos** (*think aloud*): uczestnik mówi, co robi i czego szuka. Już **5 uczestników** ujawnia większość najpoważniejszych problemów (obserwacja Jakoba Nielsena). Lepiej zrobić kilka małych testów po kolejnych poprawkach niż jeden duży.

**2. Ocena heurystyczna** (*heuristic evaluation*). Eksperci sprawdzają interfejs według listy zasad. Najbardziej znana to **10 heurystyk Nielsena**, m.in.:

- widoczność stanu systemu (np. pasek postępu przy wysyłaniu),
- zgodność z rzeczywistością (język użytkownika, a nie programisty),
- kontrola i swoboda użytkownika (przycisk „Cofnij”, „Anuluj”),
- spójność i standardy (ta sama ikona – ta sama funkcja),
- zapobieganie błędom (np. potwierdzenie przed usunięciem),
- rozpoznawanie zamiast przypominania (podpowiedzi, listy wyboru),
- pomoc w rozpoznaniu i naprawie błędów (zrozumiałe komunikaty).

**3. Ankiety i analityka** – kwestionariusz SUS (*System Usability Scale*: 10 pytań, wynik 0–100), mapy kliknięć, nagrania sesji, statystyki porzuconych formularzy.

**4. Testy A/B** – dwie wersje ekranu pokazywane różnym użytkownikom. Wygrywa ta, która daje lepsze wyniki (np. więcej zamówień).

### Dostępność

[**Dostępność**](../slownik.md#dostepnosc) (*accessibility*) oznacza, że z aplikacji mogą korzystać także osoby z niepełnosprawnościami: niewidome (czytnik ekranu), słabowidzące, z daltonizmem, niesłyszące, z ograniczoną sprawnością rąk. Standard to [**WCAG**](../slownik.md#wcag) (*Web Content Accessibility Guidelines*), poziom **AA** jest zwykle wymagany. W Polsce instytucje publiczne mają obowiązek dostępności cyfrowej na mocy ustawy.

Przykładowe wymagania WCAG (AA):

- kontrast tekstu do tła co najmniej **4,5 : 1** (dla dużego tekstu 3 : 1),
- **tekst alternatywny** dla obrazów i ikon,
- obsługa całej aplikacji **klawiaturą**, widoczny fokus,
- informacja nie może być przekazywana **tylko kolorem** (np. błędne pole: czerwona ramka i komunikat),
- etykiety przy polach formularzy.

Narzędzia: WAVE, Lighthouse (w Chrome), Accessibility Insights, czytniki ekranu NVDA i TalkBack.

!!! warning "Na egzaminie"
    Test użyteczności to test **niefunkcjonalny**. Wykonują go **użytkownicy** (lub eksperci w ocenie heurystycznej), a nie automat. Nie da się go w pełni zautomatyzować.

## Przykład

Dostępność w aplikacji .NET MAUI: opis obrazu dla czytnika ekranu i nagłówek czytany jako nagłówek.

```xml
<VerticalStackLayout Padding="20" Spacing="12">
    <Label Text="Twoje zamówienia"
           FontSize="24"
           SemanticProperties.HeadingLevel="Level1" />

    <Image Source="koszyk.png"
           SemanticProperties.Description="Koszyk z trzema produktami" />

    <Button Text="Zamów"
            SemanticProperties.Hint="Przechodzi do płatności za produkty w koszyku" />
</VerticalStackLayout>
```

Bez `SemanticProperties.Description` czytnik ekranu przeczyta tylko „obraz”, a osoba niewidoma nie dowie się, co przedstawia.

!!! example "W innych technologiach"
    Na stronach WWW to samo zapewniają atrybut `alt` w `<img>`, element `<label for="...">` przy polach i atrybuty `aria-*`.

## Schemat

```mermaid
flowchart LR
    accTitle: Przebieg testu użyteczności z użytkownikami
    accDescr: Test użyteczności przebiega w krokach: przygotowanie zadań i rekrutacja uczestników, sesja z obserwacją i myśleniem na głos, analiza notatek i nagrań, raport z listą problemów i priorytetami, poprawki, a potem kolejny test.
    P["Przygotowanie<br/>zadania, uczestnicy"] --> S["Sesja<br/>obserwacja, myślenie na głos"]
    S --> A["Analiza<br/>notatki, nagrania, czasy"]
    A --> R["Raport<br/>problemy i priorytety"]
    R --> Z["Poprawki"] --> P
```

??? note "Opis tekstowy schematu"
    Przygotowanie (zadania, uczestnicy) → sesja (obserwacja, myślenie na głos) → analiza (notatki, nagrania, czasy) → raport (problemy i priorytety) → poprawki → kolejny test.

## Najważniejsze pojęcia

- [użyteczność](../slownik.md#uzytecznosc) (*usability*)
- [dostępność](../slownik.md#dostepnosc) (*accessibility*)
- [WCAG](../slownik.md#wcag) (*Web Content Accessibility Guidelines*)
- [ocena heurystyczna](../slownik.md#ocena-heurystyczna) (*heuristic evaluation*)
- [testy niefunkcjonalne](../slownik.md#testy-niefunkcjonalne) (*non-functional testing*)
- [prototyp](../slownik.md#prototyp) (*prototype*)

## Na pracowni

Przeprowadzisz ocenę heurystyczną aplikacji kolegi z klasy, sprawdzisz jej dostępność narzędziem Lighthouse lub WAVE, a potem zorganizujesz krótki test z dwoma użytkownikami i spiszesz znalezione problemy.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-17.json"></div>
