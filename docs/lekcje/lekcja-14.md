# Lekcja 14. Automatyzacja testów i ciągła integracja

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.13</span> – Efekt 3. przeprowadza testy: „automatyzuje proces testowania”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz ocenić, które testy warto zautomatyzować, i wyjaśnić, jak działa ciągła integracja (CI). Umiesz też odczytać prosty plik konfiguracji GitHub Actions.

## Teoria w pigułce

### Automatyzacja testów

[**Automatyzacja testów**](../slownik.md#automatyzacja-testow) (*test automation*) to wykonywanie testów przez program, a nie przez człowieka: skrypt sam uruchamia testy, porównuje wyniki z oczekiwanymi i tworzy raport.

| Warto automatyzować | Nie warto (lub trudno) automatyzować |
|---|---|
| testy **regresyjne** – powtarzane po każdej zmianie | testy jednorazowe |
| testy dymne każdej nowej wersji | testy **użyteczności** (wymagają oceny człowieka) |
| testy z wieloma zestawami danych | testy **eksploracyjne** |
| testy wydajnościowe i obciążeniowe (tysiące wirtualnych użytkowników) | funkcje, których interfejs ciągle się zmienia |
| obliczenia, walidacje, API | ocenę wyglądu i estetyki |

**Zalety:** szybkość, powtarzalność, brak zmęczenia i pomyłek, możliwość uruchamiania w nocy i po każdej zmianie.
**Koszty:** napisanie i **utrzymanie** skryptów (przy zmianach w aplikacji testy też trzeba poprawiać), narzędzia, szkolenie zespołu.

!!! note "Uwaga"
    Test, który raz przechodzi, a raz nie, choć kod się nie zmienił, to **test niestabilny** (*flaky test*). Przyczyny: zależność od czasu, kolejności, sieci, losowych danych. Takie testy podkopują zaufanie do automatyzacji i trzeba je naprawiać.

### Ciągła integracja

[**Ciągła integracja**](../slownik.md#ciagla-integracja) (*continuous integration, CI*) to praktyka, w której programiści często (co najmniej codziennie) łączą swoje zmiany z główną gałęzią repozytorium. Każda zmiana **automatycznie** uruchamia:

1. pobranie kodu z repozytorium,
2. kompilację,
3. testy (jednostkowe, potem integracyjne),
4. analizę statyczną i pomiar pokrycia,
5. raport – jeśli coś się nie udało, autor zmiany od razu dostaje informację.

Ciąg tych kroków to [**potok**](../slownik.md#potok-ci-cd) (*pipeline*).

**Ciągłe dostarczanie** (*continuous delivery, CD*) idzie dalej: każda wersja, która przeszła testy, jest gotowa do wdrożenia jednym kliknięciem. **Ciągłe wdrażanie** (*continuous deployment*) wdraża ją automatycznie.

Narzędzia CI/CD: **GitHub Actions**, GitLab CI, Jenkins, Azure DevOps.

!!! warning "Na egzaminie"
    CI = **automatyczna kompilacja i testy po każdym wysłaniu zmian do repozytorium**. Główny cel: wykryć defekt **jak najszybciej**, póki programista pamięta, co zmieniał.

### Testy UI w automatyzacji

Testy przez interfejs (Selenium, Playwright – lekcja 16) są najwolniejsze i najbardziej kruche. Zgodnie z piramidą testów (lekcja 4) automatyzuje się nimi tylko najważniejsze ścieżki, a większość sprawdzeń zostawia się testom jednostkowym i integracyjnym.

## Przykład

Plik `.github/workflows/testy.yml` – GitHub Actions kompiluje projekt .NET i uruchamia testy przy każdym `push` i pull requeście:

```yaml
name: Testy

on:
  push:
    branches: [main]
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4          # 1. pobranie kodu
      - uses: actions/setup-dotnet@v4      # 2. instalacja .NET
        with:
          dotnet-version: "8.0.x"
      - run: dotnet restore                # 3. pobranie pakietów
      - run: dotnet build --no-restore     # 4. kompilacja
      - run: dotnet test --no-build --collect:"XPlat Code Coverage"   # 5. testy + pokrycie
```

Jeśli którykolwiek test nie przejdzie, przebieg zakończy się błędem (czerwony krzyżyk przy commicie), a pull request pokaże, że zmiana coś psuje.

!!! example "W innych językach"
    Dla **Pythona** kroki to `actions/setup-python`, `pip install -r requirements.txt` i `pytest`. Dla **Javy** – `actions/setup-java` i `mvn test`. Sama idea potoku jest taka sama.

## Schemat

```mermaid
flowchart LR
    accTitle: Przepływ ciągłej integracji
    accDescr: Programista wysyła zmianę do repozytorium, serwer CI automatycznie kompiluje kod i uruchamia testy. Jeśli testy przejdą, wersja może zostać wdrożona. Jeśli nie, programista dostaje powiadomienie i poprawia kod.
    D["👩‍💻 git push"] --> R["Repozytorium"]
    R --> B["Kompilacja"]
    B --> T{"Testy<br/>i analiza"}
    T -->|"✔ zaliczone"| W["Gotowe do wdrożenia (CD)"]
    T -->|"✘ błąd"| N["Powiadomienie autora"]
    N -.-> D
```

??? note "Opis tekstowy schematu"
    Programista wysyła zmianę (git push) do repozytorium. Serwer CI kompiluje kod i uruchamia testy oraz analizę. Gdy wszystko przejdzie, wersja jest gotowa do wdrożenia. Gdy coś się nie uda, autor dostaje powiadomienie, poprawia kod i wysyła zmianę ponownie.

## Najważniejsze pojęcia

- [automatyzacja testów](../slownik.md#automatyzacja-testow) (*test automation*)
- [ciągła integracja](../slownik.md#ciagla-integracja) (*continuous integration, CI*)
- [potok CI/CD](../slownik.md#potok-ci-cd) (*pipeline*)
- [testowanie regresyjne](../slownik.md#testowanie-regresyjne) (*regression testing*)
- [test dymny](../slownik.md#test-dymny) (*smoke test*)
- [piramida testów](../slownik.md#piramida-testow) (*test pyramid*)

## Na pracowni

Wyślesz projekt z testami xUnit do repozytorium GitHub i skonfigurujesz GitHub Actions tak, aby testy uruchamiały się przy każdym `push`. Potem celowo zepsujesz test i zobaczysz, jak CI to wychwyci.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-14.json"></div>
