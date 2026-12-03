# Lekcja 30. Praca zespołowa: standardy dokumentacji, kontrola jakości

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.11.3.6</span> – „opracowuje dokumentację dotyczącą realizacji zadania według panujących standardów”  
<span class="kod-kryterium">INF.04.11.4.1</span> – „kontroluje efekty pracy zespołu”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz wyjaśnić, po co zespołowi wspólne standardy kodu i dokumentacji, przeprowadzić przegląd kodu kolegi, odróżnić zapewnienie jakości od kontroli jakości i stosować „definicję ukończenia”.

## Teoria w pigułce

### Standardy w zespole

Gdy nad projektem pracuje kilka osób, każda ma swoje przyzwyczajenia. **Standardy** sprawiają, że kod i dokumenty wyglądają tak, jakby napisała je jedna osoba – łatwiej je czytać, przeglądać i przejmować.

[**Standard kodowania**](../slownik.md#standard-kodowania) (*coding standard*) dla C# (konwencje Microsoftu):

| Element | Konwencja | Przykład |
|---|---|---|
| klasy, metody, właściwości, stałe | **PascalCase** | `KalkulatorVat`, `ObliczBrutto()`, `MaxLiczbaProb` |
| zmienne lokalne, parametry | **camelCase** | `cenaNetto`, `liczbaUczniow` |
| pola prywatne | `_camelCase` | `_repozytorium` |
| interfejsy | prefiks **I** | `IKursyWalut` |
| metody asynchroniczne | przyrostek **Async** | `PobierzDaneAsync()` |

Reguły zapisuje się w pliku **`.editorconfig`** w repozytorium. Visual Studio i polecenie `dotnet format` pilnują ich automatycznie, a analizatory Roslyn zgłaszają naruszenia.

**Standard dokumentacji** określa m.in.:

- **szablony** dokumentów (plan testów, raport o defekcie, instrukcja, README),
- język (polski / angielski), format (Markdown, PDF) i miejsce przechowywania (repozytorium, wiki),
- obowiązkowe elementy, np. komentarze `///` dla publicznych metod, numer wersji na każdym dokumencie,
- normy, na których się opiera, np. **ISO/IEC/IEEE 29119-3** (dokumentacja testów).

### Przegląd kodu

[**Przegląd kodu**](../slownik.md#przeglad) (*code review*) to sprawdzenie zmian przez innego członka zespołu, zwykle w pull requeście, zanim trafią do głównej gałęzi (zasada „czterech oczu”). Recenzent sprawdza m.in.:

- czy kod robi to, co opisano w zgłoszeniu, i czy ma **testy**,
- czy przestrzega **standardu** (nazwy, formatowanie),
- czy nie ma oczywistych defektów (`null`, granice pętli, wyjątki) i luk bezpieczeństwa,
- czy dokumentacja (komentarze, README, CHANGELOG) jest zaktualizowana.

Uwagi formułuje się **o kodzie, nie o osobie**, konkretnie i z propozycją: „Tu może wystąpić `NullReferenceException`, gdy klient nie ma adresu – może `?.`?”.

### Zapewnienie jakości a kontrola jakości

| | [**Zapewnienie jakości**](../slownik.md#zapewnienie-jakosci) (QA) | [**Kontrola jakości**](../slownik.md#kontrola-jakosci) (QC) |
|---|---|---|
| Ang. | *quality assurance* | *quality control* |
| Na czym się skupia | **proces** – jak pracujemy | **produkt** – co wytworzyliśmy |
| Cel | **zapobiegać** defektom | **wykrywać** defekty |
| Przykłady | standardy, szkolenia, szablony, CI, retrospektywy | testy, przeglądy kodu, inspekcje dokumentów |

Testowanie jest formą **kontroli jakości**.

### Kontrola efektów pracy zespołu

- [**Definicja ukończenia**](../slownik.md#definicja-ukonczenia) (*Definition of Done, DoD*) – wspólna lista warunków, które musi spełnić każde zadanie, zanim uzna się je za skończone,
- **tablica zadań** (Kanban, Jira, GitHub Projects) – widać, kto nad czym pracuje i co jest zablokowane,
- **metryki**: liczba otwartych defektów, czas ich naprawy, pokrycie testami, wyniki CI,
- **retrospektywa** – regularne spotkanie: co poszło dobrze, co poprawić w sposobie pracy.

!!! warning "Na egzaminie"
    **QA – zapobieganie, proces. QC – wykrywanie, produkt.** Przegląd kodu i testy to kontrola jakości. Ustalenie standardu kodowania to zapewnienie jakości.

## Przykład

=== "Fragment .editorconfig"

    ```ini
    root = true

    [*.cs]
    indent_style = space
    indent_size = 4

    # Interfejsy muszą zaczynać się od litery I
    dotnet_naming_rule.interfejsy_z_i.symbols  = interfejsy
    dotnet_naming_rule.interfejsy_z_i.style    = prefiks_i
    dotnet_naming_rule.interfejsy_z_i.severity = warning

    dotnet_naming_symbols.interfejsy.applicable_kinds = interface
    dotnet_naming_style.prefiks_i.required_prefix     = I
    dotnet_naming_style.prefiks_i.capitalization      = pascal_case
    ```

=== "Definicja ukończenia (przykład)"

    ```markdown
    Zadanie jest ukończone, gdy:
    - [ ] kod spełnia kryteria akceptacji zgłoszenia,
    - [ ] są testy jednostkowe nowej logiki i wszystkie testy przechodzą w CI,
    - [ ] kod przeszedł przegląd w pull requeście (co najmniej 1 osoba),
    - [ ] kod jest zgodny z .editorconfig (`dotnet format --verify-no-changes`),
    - [ ] publiczne metody mają komentarze ///,
    - [ ] zaktualizowano README / CHANGELOG / instrukcję, jeśli zmiana tego wymaga.
    ```

## Schemat

```mermaid
flowchart LR
    accTitle: Kontrola jakości w pracy zespołu
    accDescr: Programista tworzy gałąź i pull request. Automatycznie działa CI z testami i sprawdzeniem standardu, a drugi członek zespołu przeprowadza przegląd kodu. Jeśli są uwagi, autor wprowadza poprawki. Gdy CI i przegląd są pozytywne oraz spełniona jest definicja ukończenia, zmiana trafia do głównej gałęzi.
    P["Pull request"] --> CI["CI: testy,<br/>standard kodu"]
    P --> R["Przegląd kodu"]
    CI & R --> D{"Definicja<br/>ukończenia spełniona?"}
    D -->|"nie"| U["Poprawki autora"] --> P
    D -->|"tak"| M["Scalenie z main"]
```

??? note "Opis tekstowy schematu"
    Pull request uruchamia CI (testy i sprawdzenie standardu kodu) oraz przegląd kodu przez innego członka zespołu. Jeśli definicja ukończenia nie jest spełniona, autor wprowadza poprawki i aktualizuje pull request. Jeśli jest spełniona – zmiana zostaje scalona z gałęzią main.

## Najważniejsze pojęcia

- [standard kodowania](../slownik.md#standard-kodowania) (*coding standard*)
- [przegląd](../slownik.md#przeglad) (*review, code review*)
- [zapewnienie jakości](../slownik.md#zapewnienie-jakosci) (*quality assurance, QA*)
- [kontrola jakości](../slownik.md#kontrola-jakosci) (*quality control, QC*)
- [definicja ukończenia](../slownik.md#definicja-ukonczenia) (*Definition of Done*)
- [ciągła integracja](../slownik.md#ciagla-integracja) (*continuous integration*)

## Na pracowni

W zespole 3–4 osób ustalicie standard kodu (plik `.editorconfig`) i definicję ukończenia. Potem każdy przejrzy pull request kolegi według listy kontrolnej, a na koniec przeprowadzicie krótką retrospektywę.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-30.json"></div>
