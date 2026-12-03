# Lekcja 28. Dokumentacja wdrożenia projektu

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.2.6</span> – Efekt 2. dokumentuje tworzoną aplikację: „pisze dokumentację wdrożenia projektu”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz wymienić części dokumentacji wdrożenia, opisać wymagania, instalację i konfigurację aplikacji .NET oraz przygotować plan wycofania zmian (rollback).

## Teoria w pigułce

### Wdrożenie i jego dokumentacja

[**Wdrożenie**](../slownik.md#wdrozenie) (*deployment*) to przeniesienie gotowej wersji programu do środowiska produkcyjnego i uruchomienie jej dla użytkowników. [**Dokumentacja wdrożenia**](../slownik.md#dokumentacja-wdrozenia) (*deployment documentation*) opisuje, **jak to zrobić powtarzalnie i bezpiecznie**. Jej odbiorcami są administratorzy, zespół DevOps i pomoc techniczna klienta, a nie użytkownicy końcowi.

### Zawartość dokumentacji wdrożenia

| Część | Co zawiera |
|---|---|
| **Informacje ogólne** | nazwa systemu, wersja, data, osoby odpowiedzialne, kontakt |
| **Wymagania systemowe** | sprzęt (procesor, RAM, dysk), system operacyjny, środowisko uruchomieniowe (np. .NET 8 Runtime), serwer WWW, baza danych, porty, certyfikat SSL |
| **Architektura wdrożenia** | które elementy działają na których serwerach (np. diagram wdrożenia UML) |
| **Przygotowanie środowiska** | instalacja zależności, utworzenie bazy i użytkowników, uprawnienia |
| **Instalacja krok po kroku** | polecenia, kolejność, oczekiwany wynik każdego kroku |
| [**Konfiguracja**](../slownik.md#plik-konfiguracyjny) | pliki (`appsettings.json`), zmienne środowiskowe, łańcuchy połączenia, klucze API |
| **Migracja danych** | aktualizacja struktury bazy, import danych |
| **Weryfikacja** | test dymny po wdrożeniu – co sprawdzić, żeby wiedzieć, że działa |
| [**Plan wycofania**](../slownik.md#plan-wycofania) (*rollback*) | jak wrócić do poprzedniej wersji, gdy coś pójdzie źle |
| **Utrzymanie** | kopie zapasowe, logi, monitorowanie, aktualizacje |

!!! warning "Bezpieczeństwo"
    Haseł, kluczy API i łańcuchów połączenia z hasłem **nie zapisuje się w dokumentacji ani w repozytorium**. Dokumentacja podaje tylko **nazwę** ustawienia i miejsce, w którym je ustawić (zmienna środowiskowa, menedżer sekretów, np. Azure Key Vault).

### Plan wdrożenia

Przed wdrożeniem większej zmiany przygotowuje się **plan wdrożenia**: termin (często tzw. **okno serwisowe** w nocy lub w weekend), kolejne kroki z osobami odpowiedzialnymi, kryteria sukcesu, ryzyka i decyzję, kiedy uruchomić plan wycofania. Użytkowników informuje się wcześniej o przerwie.

### Środowiska i wersje

Wdrożenie przechodzi przez kolejne środowiska (lekcja 8): testowe → **przedprodukcyjne** (próba wdrożenia według dokumentacji!) → produkcyjne. Każde wdrożenie dotyczy konkretnej, oznaczonej wersji (tag w Git, lekcja 29). W dokumentacji zapisuje się, **która wersja** jest wdrożona i **co się zmieniło** (CHANGELOG).

!!! note "Uwaga"
    Coraz częściej wdrożenie jest **zautomatyzowane** (potok CD, lekcja 14), a aplikacja jest dostarczana jako **kontener** Docker. Dokumentacja nadal jest potrzebna: opisuje konfigurację, wymagania, weryfikację i rollback.

!!! tip "Na egzaminie"
    Dokumentacja wdrożenia odpowiada na pytania: **na czym** (wymagania), **jak zainstalować**, **jak skonfigurować**, **jak sprawdzić**, że działa, i **jak wycofać** zmiany.

## Przykład

Fragment instrukcji instalacji aplikacji ASP.NET Core:

```bash
# 1. Przygotowanie paczki (na serwerze budowania)
dotnet publish Sklep.Web -c Release -o ./publish

# 2. Aktualizacja bazy danych (migracje Entity Framework Core)
dotnet ef database update --project Sklep.Dane

# 3. Ustawienie łańcucha połączenia jako zmiennej środowiskowej (nie w pliku!)
export ConnectionStrings__Sklep="Server=db01;Database=Sklep;User Id=sklep_app;Password=***"

# 4. Uruchomienie i test dymny
dotnet ./publish/Sklep.Web.dll
curl -I https://sklep.example.com/health     # oczekiwany wynik: HTTP/1.1 200 OK
```

Plik `appsettings.Production.json` – ustawienia bez haseł:

```json
{
  "Logging": { "LogLevel": { "Default": "Warning" } },
  "AllowedHosts": "sklep.example.com",
  "Platnosci": { "Tryb": "produkcja", "LimitZamowienia": 10000 }
}
```

!!! example "Podwójne podkreślenie"
    W .NET zmienna środowiskowa `ConnectionStrings__Sklep` nadpisuje ustawienie `ConnectionStrings:Sklep` z pliku `appsettings.json` – dwa znaki `_` oznaczają zagnieżdżenie.

!!! info "Szablon"
    Szablon dokumentacji wdrożenia do pobrania znajdziesz w dziale [Szablony](../szablony/index.md).

## Schemat

```mermaid
flowchart LR
    accTitle: Przebieg wdrożenia z planem wycofania
    accDescr: Wdrożenie przebiega w krokach: kopia zapasowa, instalacja nowej wersji, konfiguracja, migracja bazy i test dymny. Jeśli test dymny się uda, wdrożenie jest zakończone i użytkownicy są informowani. Jeśli nie, uruchamia się plan wycofania i przywraca poprzednią wersję z kopii.
    B["Kopia zapasowa"] --> I["Instalacja"] --> K["Konfiguracja"] --> M["Migracja bazy"] --> T{"Test dymny"}
    T -->|"✔"| OK["Wdrożono<br/>informacja dla użytkowników"]
    T -->|"✘"| R["Plan wycofania<br/>przywrócenie poprzedniej wersji"]
```

??? note "Opis tekstowy schematu"
    Kopia zapasowa → instalacja → konfiguracja → migracja bazy → test dymny. Jeśli test dymny się uda – wdrożenie zakończone i informacja dla użytkowników. Jeśli nie – uruchomienie planu wycofania i przywrócenie poprzedniej wersji.

## Najważniejsze pojęcia

- [wdrożenie](../slownik.md#wdrozenie) (*deployment*)
- [dokumentacja wdrożenia](../slownik.md#dokumentacja-wdrozenia) (*deployment documentation*)
- [plan wycofania](../slownik.md#plan-wycofania) (*rollback plan*)
- [plik konfiguracyjny](../slownik.md#plik-konfiguracyjny) (*configuration file*)
- [środowisko testowe](../slownik.md#srodowisko-testowe) (*test environment*)
- [test dymny](../slownik.md#test-dymny) (*smoke test*)

## Na pracowni

Napiszesz dokumentację wdrożenia swojej aplikacji według szablonu, a kolega z klasy spróbuje ją wdrożyć na czystej maszynie wirtualnej wyłącznie na jej podstawie.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-28.json"></div>
