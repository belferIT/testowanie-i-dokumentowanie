# Szablon: plan testów

*Układ uproszczony na podstawie ISO/IEC/IEEE 29119-3.*

| Pole | Wartość |
|---|---|
| **Projekt** | [nazwa aplikacji] |
| **Wersja planu / data** | [1.0, data] |
| **Autor** | [ ] |
| **Testowana wersja aplikacji** | [ ] |

## 1. Cel i zakres

- **Cel testów:** [np. potwierdzenie gotowości wersji 1.0 do wdrożenia u klienta]
- **W zakresie:** [moduły i funkcje, które testujemy]
- **Poza zakresem:** [czego nie testujemy i dlaczego]

## 2. Podstawa testów

[Dokumenty: specyfikacja wymagań, historyjki użytkownika, projekt interfejsu – z wersjami]

## 3. Podejście

| Poziom testów | Typy testów | Techniki | Narzędzia | Odpowiedzialny |
|---|---|---|---|---|
| Jednostkowe | funkcjonalne | biała skrzynka, pokrycie ≥ [80]% | xUnit, coverlet | programiści |
| Integracyjne | funkcjonalne | testy API, atrapy | xUnit, Postman | [ ] |
| Systemowe | funkcjonalne, niefunkcjonalne | klasy równoważności, wartości brzegowe | [ ] | [ ] |
| Akceptacyjne | UAT | scenariusze z kryteriów akceptacji | [ ] | klient |

## 4. Środowisko testowe

[Sprzęt, system, wersje oprogramowania, baza testowa, dane testowe (sztuczne / zanonimizowane), dostęp]

## 5. Kryteria

- **Kryteria wejścia:** [np. wersja przeszła test dymny, środowisko dostępne, przypadki testowe gotowe]
- **Kryteria wyjścia:** [np. 100% przypadków wysokiego priorytetu wykonanych, ≥ 95% zaliczonych, brak otwartych defektów krytycznych i wysokich]
- **Kryteria zawieszenia testów:** [np. awaria środowiska, defekt blokujący > 30% przypadków]

## 6. Harmonogram

| Etap | Od | Do | Odpowiedzialny |
|---|---|---|---|
| Przygotowanie przypadków testowych | [ ] | [ ] | [ ] |
| Testy systemowe | [ ] | [ ] | [ ] |
| Retesty i testy regresyjne | [ ] | [ ] | [ ] |
| Testy akceptacyjne | [ ] | [ ] | [ ] |
| Raport końcowy | [ ] | [ ] | [ ] |

## 7. Ryzyka

| Ryzyko | Prawdopodobieństwo | Wpływ | Działanie zapobiegawcze |
|---|---|---|---|
| [np. opóźnienie dostarczenia wersji] | [średnie] | [wysoki] | [priorytetyzacja testów wg ryzyka] |

## 8. Produkty testowe

- [ ] przypadki i scenariusze testowe
- [ ] dziennik testów
- [ ] raporty o defektach (system: [Jira / GitHub Issues])
- [ ] raport końcowy z testów
