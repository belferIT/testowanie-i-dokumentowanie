# Lekcja 7. Plan testów i scenariusze testowe

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.10</span> – Efekt 3. przeprowadza testy: „planuje scenariusze testowania aplikacji”  
<span class="kod-kryterium">INF.04.8.3.11</span> – Efekt 3. przeprowadza testy: „pisze scenariusze testowania aplikacji”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz opisać proces testowy, wymienić najważniejsze części planu testów i zapisać scenariusz oraz przypadek testowy w poprawnej formie.

## Teoria w pigułce

### Proces testowy

Testowanie to nie tylko „klikanie”. Według ISTQB **proces testowy** (*test process*) składa się z działań:

| Działanie | Pytanie | Produkt |
|---|---|---|
| Planowanie | Co, jak, kiedy, kto i czym testujemy? | plan testów |
| Monitorowanie i nadzór | Czy idziemy zgodnie z planem? | raporty z postępu |
| Analiza | **Co** testować? | warunki testowe, lista funkcji |
| Projektowanie | **Jak** testować? | przypadki testowe |
| Implementacja | Czy wszystko gotowe do testów? | scenariusze, dane testowe, środowisko |
| Wykonanie | Uruchamiamy testy | wyniki, zgłoszenia defektów |
| Ukończenie | Czego się nauczyliśmy? | raport końcowy z testów |

### Plan testów

[**Plan testów**](../slownik.md#plan-testow) (*test plan*) to dokument opisujący zakres, podejście, zasoby i harmonogram testów. Jego układ opisuje norma **ISO/IEC/IEEE 29119-3** (wcześniej IEEE 829). Typowe części:

- **zakres** – co testujemy, a czego nie (np. „bez modułu raportów”),
- **cele** i **podejście** – poziomy, typy i techniki testów,
- **środowisko** i **narzędzia**,
- **zasoby i role** – kto testuje,
- **harmonogram**,
- [**kryteria wejścia i wyjścia**](../slownik.md#kryteria-wejscia-i-wyjscia) (*entry / exit criteria*) – kiedy zaczynamy i kiedy kończymy testy, np. „wszystkie testy krytyczne zaliczone, brak otwartych defektów krytycznych”,
- **ryzyka** – co może pójść źle i jak temu zapobiec,
- **produkty testowe** – jakie dokumenty powstaną.

### Scenariusz i przypadek testowy

| | [Scenariusz testowy](../slownik.md#scenariusz-testowy) | [Przypadek testowy](../slownik.md#przypadek-testowy) |
|---|---|---|
| Ang. | *test scenario* | *test case* |
| Szczegółowość | ogólny: **co** sprawdzamy (sytuacja użytkownika) | szczegółowy: **jak** – dane, kroki, oczekiwany wynik |
| Przykład | „Rejestracja nowego użytkownika” | „Rejestracja z hasłem 7-znakowym – oczekiwany komunikat o zbyt krótkim haśle” |
| Liczba | jeden scenariusz… | …obejmuje wiele przypadków |

Elementy przypadku testowego:

1. **Identyfikator** i **tytuł**,
2. **Warunki wstępne** (*preconditions*) – np. „użytkownik jest wylogowany”,
3. **Dane testowe** (*test data*),
4. **Kroki** – ponumerowane, jednoznaczne,
5. [**Oczekiwany rezultat**](../slownik.md#oczekiwany-rezultat) (*expected result*) – ustalony **przed** wykonaniem testu, na podstawie wymagań,
6. **Rzeczywisty rezultat** i **status** (zaliczony / niezaliczony / zablokowany),
7. **Priorytet** i powiązanie z wymaganiem.

!!! warning "Na egzaminie"
    Oczekiwany rezultat **nie** pochodzi z działania programu, tylko ze **specyfikacji**. Jeśli przepiszesz wynik z działającej aplikacji, przepiszesz też jej defekty.

### Planowanie scenariuszy

Scenariusze planuje się na podstawie wymagań i [przypadków użycia](../slownik.md#przypadek-uzycia) (*use case*). Dla każdej funkcji przygotowuje się:

- **ścieżkę główną** (*happy path*) – wszystko przebiega poprawnie,
- **ścieżki alternatywne** – inne poprawne warianty,
- **ścieżki błędów** – złe dane, przerwane połączenie, brak uprawnień.

Kolejność wykonywania wyznacza **priorytet** wynikający z ryzyka: najpierw funkcje najważniejsze dla klienta i najbardziej narażone na defekty.

**Macierz śledzenia** (*traceability matrix*) łączy wymagania z przypadkami testowymi. Widać w niej, czy każde wymaganie ma testy (lekcja 26).

## Przykład

=== "Przypadek testowy"

    | Pole | Wartość |
    |---|---|
    | **ID** | TC-LOG-03 |
    | **Tytuł** | Logowanie z błędnym hasłem |
    | **Wymaganie** | REQ-07: Po błędnym haśle system wyświetla komunikat i nie loguje użytkownika |
    | **Priorytet** | wysoki |
    | **Warunki wstępne** | Istnieje konto `jan.kowalski`; użytkownik jest wylogowany |
    | **Dane testowe** | login: `jan.kowalski`, hasło: `Zle_haslo1` |
    | **Kroki** | 1. Otwórz stronę logowania. 2. Wpisz login. 3. Wpisz hasło. 4. Kliknij „Zaloguj”. |
    | **Oczekiwany rezultat** | Komunikat „Nieprawidłowy login lub hasło”; użytkownik pozostaje na stronie logowania |
    | **Rzeczywisty rezultat** | *(wypełnia tester)* |
    | **Status** | *(zaliczony / niezaliczony / zablokowany)* |

=== "Ten sam test w xUnit"

    ```csharp
    using Xunit;

    public class LogowanieService
    {
        public bool Zaloguj(string login, string haslo) =>
            login == "jan.kowalski" && haslo == "Dobre_haslo1";
    }

    public class LogowanieTests
    {
        [Fact] // TC-LOG-03, REQ-07
        public void Bledne_haslo_nie_loguje_uzytkownika()
        {
            var service = new LogowanieService();

            bool wynik = service.Zaloguj("jan.kowalski", "Zle_haslo1");

            Assert.False(wynik);
        }
    }
    ```

!!! info "Szablony"
    Gotowe szablony przypadku testowego, scenariusza i planu testów znajdziesz w dziale [Szablony](../szablony/index.md).

## Schemat

```mermaid
flowchart LR
    accTitle: Proces testowy
    accDescr: Kolejne działania procesu testowego: planowanie, analiza, projektowanie, implementacja, wykonanie i ukończenie. Monitorowanie i nadzór trwają przez cały proces.
    P["Planowanie"] --> A["Analiza"] --> PR["Projektowanie"] --> I["Implementacja"] --> W["Wykonanie"] --> U["Ukończenie"]
    M(["Monitorowanie i nadzór"]) -.-> P & A & PR & I & W & U
```

??? note "Opis tekstowy schematu"
    Proces testowy: planowanie → analiza → projektowanie → implementacja → wykonanie → ukończenie. Monitorowanie i nadzór trwają przez cały czas i obejmują wszystkie działania.

## Najważniejsze pojęcia

- [plan testów](../slownik.md#plan-testow) (*test plan*)
- [scenariusz testowy](../slownik.md#scenariusz-testowy) (*test scenario*)
- [przypadek testowy](../slownik.md#przypadek-testowy) (*test case*)
- [oczekiwany rezultat](../slownik.md#oczekiwany-rezultat) (*expected result*)
- [kryteria wejścia i wyjścia](../slownik.md#kryteria-wejscia-i-wyjscia) (*entry / exit criteria*)
- [przypadek użycia](../slownik.md#przypadek-uzycia) (*use case*)
- [macierz śledzenia](../slownik.md#macierz-sledzenia) (*traceability matrix*)

## Na pracowni

Przygotujesz uproszczony plan testów dla aplikacji z zajęć oraz kilka scenariuszy i przypadków testowych według szablonu, a potem je wykonasz i uzupełnisz wyniki.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-07.json"></div>
