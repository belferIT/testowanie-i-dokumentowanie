# Lekcja 8. Środowiska i narzędzia testowe

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.1.1</span> – Efekt 1. przeprowadza walidację kodu programu: „dobiera narzędzia i środowisko do testowania programów”  
<span class="kod-kryterium">INF.04.8.3.9</span> – Efekt 3. przeprowadza testy: „przygotowuje środowiska testowe”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz dobrać narzędzia do rodzaju testów i języka programowania, opisać środowiska używane w projekcie (deweloperskie, testowe, przedprodukcyjne, produkcyjne) i wyjaśnić, jak przygotować środowisko testowe.

## Teoria w pigułce

### Środowisko testowe

[**Środowisko testowe**](../slownik.md#srodowisko-testowe) (*test environment*) to sprzęt, system operacyjny, oprogramowanie, konfiguracja, sieć i dane potrzebne do wykonania testów. W projektach zwykle są osobne środowiska:

| Środowisko | Ang. | Do czego |
|---|---|---|
| Deweloperskie | *development (dev)* | komputer programisty, testy jednostkowe |
| Testowe | *test / QA* | testy integracyjne i systemowe |
| Przedprodukcyjne | *staging / pre-production* | kopia produkcji: testy akceptacyjne, wydajnościowe, próba wdrożenia |
| Produkcyjne | *production* | system używany przez klientów – **tu się nie testuje** na prawdziwych danych |

Przygotowanie środowiska testowego obejmuje:

1. instalację systemu i zależności (np. .NET SDK, serwer bazy danych) w **tych samych wersjach** co na produkcji,
2. konfigurację (pliki `appsettings.json`, zmienne środowiskowe, adresy usług),
3. przygotowanie [**danych testowych**](../slownik.md#dane-testowe) (*test data*) – sztucznych lub zanonimizowanych, **nie** prawdziwych danych osobowych (RODO),
4. zapewnienie **powtarzalności** – po każdym teście środowisko da się przywrócić do stanu początkowego.

Do szybkiego tworzenia identycznych środowisk służą **maszyny wirtualne** (np. VirtualBox, Hyper-V, Proxmox) i **kontenery** ([Docker](../slownik.md#kontener)). Plik `docker-compose.yml` może jednym poleceniem uruchomić aplikację z bazą danych.

!!! warning "Na egzaminie"
    Testy wydajnościowe i akceptacyjne przeprowadza się w środowisku **jak najbardziej zbliżonym do produkcyjnego**. Wyniki z laptopa programisty nie są wiarygodne.

### Narzędzia testowe

| Zastosowanie | C# / .NET | Python | Java | Inne |
|---|---|---|---|---|
| Testy jednostkowe ([framework testowy](../slownik.md#framework-testowy)) | **xUnit**, NUnit, MSTest | pytest, unittest | JUnit, TestNG | Jest (JavaScript) |
| Atrapy (mock) | Moq, NSubstitute | unittest.mock | Mockito | |
| Pokrycie kodu | coverlet | coverage.py | JaCoCo | |
| Testy UI (przeglądarka) | Playwright, Selenium | Playwright, Selenium | Selenium | Cypress |
| Testy API | – | – | – | Postman, Insomnia |
| Wydajność i obciążenie | BenchmarkDotNet | locust | – | JMeter, k6 |
| Analiza statyczna | analizatory Roslyn | Pylint, Ruff | SpotBugs | SonarQube, ESLint |
| Zgłaszanie defektów | – | – | – | Jira, Bugzilla, GitHub Issues |
| Ciągła integracja | – | – | – | GitHub Actions, GitLab CI, Jenkins |

**Kryteria doboru narzędzia:** język i technologia projektu, rodzaj testów, integracja ze środowiskiem programistycznym (IDE) i systemem CI, koszt licencji, umiejętności zespołu, wsparcie społeczności.

!!! note "Uwaga"
    W Visual Studio testy uruchamia i pokazuje okno **Eksplorator testów** (*Test Explorer*). To samo z wiersza poleceń robi `dotnet test`.

## Przykład

Utworzenie projektu testów xUnit dla istniejącej aplikacji (wiersz poleceń .NET):

```bash
dotnet new sln -n Sklep
dotnet new classlib -n Sklep.Logika
dotnet new xunit -n Sklep.Testy
dotnet sln add Sklep.Logika Sklep.Testy
dotnet add Sklep.Testy reference Sklep.Logika   # testy widzą kod aplikacji
dotnet test                                      # kompilacja i uruchomienie testów
```

Plik konfiguracji środowiska testowego może wskazywać osobną bazę danych:

```json
{
  "ConnectionStrings": {
    "Sklep": "Server=localhost;Database=Sklep_Test;Trusted_Connection=True;TrustServerCertificate=True"
  }
}
```

!!! example "W innych językach"
    **Python:** `pip install pytest`, testy w plikach `test_*.py`, uruchomienie `pytest`. **Java:** zależność JUnit w `pom.xml` (Maven) lub `build.gradle`, uruchomienie `mvn test`.

## Schemat

```mermaid
flowchart LR
    accTitle: Środowiska w projekcie
    accDescr: Kod przechodzi kolejno przez środowisko deweloperskie z testami jednostkowymi, testowe z testami integracyjnymi i systemowymi, przedprodukcyjne z testami akceptacyjnymi i wydajnościowymi, i trafia na produkcję.
    D["💻 Deweloperskie<br/>testy jednostkowe"] --> T["🧪 Testowe<br/>integracyjne, systemowe"]
    T --> S["🎭 Przedprodukcyjne<br/>akceptacyjne, wydajnościowe"]
    S --> P["🌐 Produkcyjne<br/>użytkownicy"]
```

??? note "Opis tekstowy schematu"
    Kolejne środowiska: deweloperskie (testy jednostkowe) → testowe (testy integracyjne i systemowe) → przedprodukcyjne (testy akceptacyjne i wydajnościowe) → produkcyjne (prawdziwi użytkownicy).

## Najważniejsze pojęcia

- [środowisko testowe](../slownik.md#srodowisko-testowe) (*test environment*)
- [dane testowe](../slownik.md#dane-testowe) (*test data*)
- [framework testowy](../slownik.md#framework-testowy) (*test framework*)
- [kontener](../slownik.md#kontener) (*container*, Docker)
- [testy akceptacyjne](../slownik.md#testy-akceptacyjne) (*acceptance testing*)
- [analiza statyczna](../slownik.md#analiza-statyczna) (*static analysis*)

## Na pracowni

Utworzysz rozwiązanie z projektem aplikacji i projektem testów xUnit, skonfigurujesz osobną bazę testową i uruchomisz testy w Eksploratorze testów oraz poleceniem `dotnet test`.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-08.json"></div>
