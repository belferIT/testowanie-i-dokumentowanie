# Lekcja 26. Dokumentacja z wykonanych testów

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.2.7</span> – Efekt 2. dokumentuje tworzoną aplikację: „przygotowuje dokumentację z wykonanych testów”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz wymienić dokumenty powstające w trakcie i po testach, obliczyć podstawowe miary z wyników testów i przygotować raport końcowy z testów.

## Teoria w pigułce

### Dokumenty testowe

Norma **ISO/IEC/IEEE 29119-3** opisuje dokumenty związane z testowaniem. W szkolnych i małych projektach najważniejsze są:

| Dokument | Kiedy powstaje | Zawartość |
|---|---|---|
| Plan testów | przed testami | zakres, podejście, harmonogram, kryteria (lekcja 7) |
| Przypadki i scenariusze testowe | przed wykonaniem | kroki, dane, oczekiwane rezultaty (lekcja 7) |
| [**Dziennik testów**](../slownik.md#dziennik-testow) (*test log*) | w trakcie wykonania | co, kiedy, kto, w jakiej wersji i z jakim wynikiem wykonał |
| Raporty o defektach | w trakcie wykonania | opis każdej awarii (lekcja 20) |
| **Raport z postępu testów** (*test progress report*) | okresowo, np. co tydzień | ile wykonano, ile zostało, problemy, ryzyka |
| [**Raport końcowy z testów**](../slownik.md#raport-z-testow) (*test completion report*) | po zakończeniu testów | podsumowanie wyników i rekomendacja |

### Miary (metryki) testów

| Miara | Jak liczyć | Przykład |
|---|---|---|
| Postęp wykonania | wykonane / zaplanowane | 180 / 200 = **90%** |
| Odsetek zaliczonych | zaliczone / wykonane | 162 / 180 = **90%** |
| Przypadki zablokowane | nie dało się wykonać (np. brak danych, środowisko nie działa) | 6 |
| Defekty wg wagi | krytyczne / wysokie / średnie / niskie | 1 / 4 / 9 / 12 |
| Defekty otwarte i zamknięte | stan w systemie zgłoszeń | 8 otwartych, 18 zamkniętych |
| Pokrycie wymagań | wymagania z testami / wszystkie wymagania ([macierz śledzenia](../slownik.md#macierz-sledzenia)) | 48 / 50 = **96%** |
| Pokrycie kodu | z narzędzia (lekcja 12) | 78% linii |

!!! warning "Na egzaminie"
    Uważaj, od czego liczysz procent. **Odsetek zaliczonych** liczy się od **wykonanych** testów, a **postęp** – od **zaplanowanych**. Test **zablokowany** to nie to samo co **niezaliczony**: niezaliczony został wykonany i dał zły wynik, a zablokowanego nie dało się wykonać.

### Raport końcowy z testów

Typowe części raportu końcowego:

1. **Informacje ogólne** – projekt, wersja, okres testów, autorzy.
2. **Zakres** – co przetestowano, a czego nie (i dlaczego).
3. **Odstępstwa od planu** – np. pominięte testy wydajności z powodu braku środowiska.
4. **Wyniki** – miary z tabeli powyżej, najważniejsze defekty.
5. **Ocena jakości i ryzyka** – co może sprawić problem po wdrożeniu.
6. **Rekomendacja** – czy produkt jest gotowy do wydania, z uzasadnieniem (porównanie z **kryteriami wyjścia** z planu testów).
7. **Wnioski** (*lessons learned*) – co poprawić w kolejnym projekcie.

### Automatyczne raporty

Frameworki testowe i systemy CI tworzą raporty automatycznie. `dotnet test` może zapisać wyniki do pliku TRX (format Visual Studio), HTML lub JUnit XML. GitHub Actions i inne systemy CI pokazują je przy każdym przebiegu potoku. Taki raport to dowód wykonania testów, który można dołączyć do dokumentacji.

## Przykład

Zapis wyników testów do plików raportu:

```bash
dotnet test --logger "trx;LogFileName=wyniki.trx" --logger "html;LogFileName=wyniki.html"
```

Fragment raportu końcowego (zapis w Markdownie, np. w repozytorium projektu):

```markdown
## Raport końcowy z testów – „Dziennik ocen” v1.2.0

**Okres testów:** 2–13.03 · **Środowisko:** staging, Windows Server 2022, SQL Server 2022

| Miara                   | Wartość          |
|-------------------------|------------------|
| Przypadki zaplanowane   | 120              |
| Wykonane                | 116 (97%)        |
| Zaliczone               | 109 (94% wykonanych) |
| Niezaliczone            | 7                |
| Zablokowane             | 4 (brak modułu SMS) |
| Defekty: kryt./wys./śr./nis. | 0 / 2 / 6 / 9 |
| Otwarte defekty         | 3 (średnie, niskie) |

**Rekomendacja:** wersja spełnia kryteria wyjścia (brak otwartych defektów
krytycznych i wysokich). Rekomendujemy wydanie. Moduł SMS – testy w wersji 1.2.1.
```

## Schemat

```mermaid
flowchart LR
    accTitle: Dokumenty powstające w procesie testowym
    accDescr: Przed testami powstaje plan testów i przypadki testowe. W trakcie wykonania prowadzi się dziennik testów, raporty o defektach i okresowe raporty z postępu. Po zakończeniu powstaje raport końcowy z rekomendacją.
    subgraph Przed
        P["Plan testów"] --> PT["Przypadki testowe"]
    end
    subgraph Wtrakcie["W trakcie"]
        D["Dziennik testów"]
        R["Raporty o defektach"]
        RP["Raporty z postępu"]
    end
    subgraph Po
        RK["Raport końcowy<br/>+ rekomendacja"]
    end
    PT --> D & R & RP
    D & R & RP --> RK
```

??? note "Opis tekstowy schematu"
    Przed testami: plan testów i przypadki testowe. W trakcie: dziennik testów, raporty o defektach i raporty z postępu. Po testach: raport końcowy z rekomendacją, oparty na wszystkich dokumentach z etapu wykonania.

## Najważniejsze pojęcia

- [raport z testów](../slownik.md#raport-z-testow) (*test report*)
- [dziennik testów](../slownik.md#dziennik-testow) (*test log*)
- [macierz śledzenia](../slownik.md#macierz-sledzenia) (*traceability matrix*)
- [kryteria wejścia i wyjścia](../slownik.md#kryteria-wejscia-i-wyjscia) (*entry / exit criteria*)
- [raport o defekcie](../slownik.md#raport-o-defekcie) (*defect report*)
- [plan testów](../slownik.md#plan-testow) (*test plan*)

## Na pracowni

Na podstawie testów wykonanych w poprzednich tygodniach przygotujesz dziennik testów i raport końcowy z miarami i rekomendacją, dołączając automatyczny raport z `dotnet test`.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-26.json"></div>
