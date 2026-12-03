# Szablon: dokumentacja wdrożenia

| Pole | Wartość |
|---|---|
| **System** | [nazwa] |
| **Wdrażana wersja** | [np. 1.4.3, tag v1.4.3] |
| **Data / okno serwisowe** | [np. sobota 22:00–2:00] |
| **Odpowiedzialny za wdrożenie** | [ ] |
| **Kontakt awaryjny** | [ ] |

## 1. Wymagania systemowe

| Element | Wymaganie |
|---|---|
| System operacyjny | [np. Windows Server 2022 / Ubuntu 24.04] |
| Środowisko uruchomieniowe | [np. ASP.NET Core Runtime 8.0] |
| Baza danych | [np. SQL Server 2022] |
| Sprzęt | [CPU, RAM, dysk] |
| Sieć | [porty, domena, certyfikat SSL] |

## 2. Architektura wdrożenia

[Schemat: które elementy działają na których serwerach]

## 3. Przygotowanie

- [ ] wykonana kopia zapasowa bazy i plików poprzedniej wersji
- [ ] użytkownicy poinformowani o przerwie
- [ ] wdrożenie przećwiczone na środowisku przedprodukcyjnym

## 4. Instalacja krok po kroku

| Nr | Czynność / polecenie | Oczekiwany wynik |
|---|---|---|
| 1 | [np. dotnet publish -c Release -o ./publish] | [paczka w folderze publish] |
| 2 | [np. dotnet ef database update] | [migracje zastosowane] |
| 3 | [ ] | [ ] |

## 5. Konfiguracja

| Ustawienie | Gdzie | Opis |
|---|---|---|
| ConnectionStrings__Baza | zmienna środowiskowa | łańcuch połączenia z bazą (**wartości nie zapisujemy w dokumentacji**) |
| [ ] | [appsettings.Production.json] | [ ] |

## 6. Weryfikacja po wdrożeniu (test dymny)

- [ ] strona główna odpowiada (HTTP 200)
- [ ] logowanie testowego użytkownika działa
- [ ] [najważniejsza funkcja] działa
- [ ] w logach brak błędów krytycznych

## 7. Plan wycofania (rollback)

**Kiedy:** [np. test dymny nieudany lub defekt krytyczny w ciągu 30 min]

1. [Zatrzymaj aplikację]
2. [Przywróć pliki poprzedniej wersji]
3. [Przywróć bazę z kopii wykonanej w kroku 3]
4. [Uruchom i zweryfikuj poprzednią wersję]

## 8. Utrzymanie

- **Kopie zapasowe:** [co, jak często, gdzie, jak odtworzyć]
- **Logi i monitorowanie:** [gdzie są logi, adres /health, powiadomienia]
- **Aktualizacje:** [procedura]

## 9. Protokół wdrożenia

| Data | Wersja | Wykonał | Wynik | Uwagi |
|---|---|---|---|---|
| [ ] | [ ] | [ ] | [udane / wycofane] | [ ] |
