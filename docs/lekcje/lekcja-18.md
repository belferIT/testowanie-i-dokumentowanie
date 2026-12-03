# Lekcja 18. Testy wydajnościowe i obciążeniowe

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.5</span> – Efekt 3. przeprowadza testy: „przeprowadza testy niefunkcjonalne: użyteczności, wydajnościowe, obciążeniowe, zgodności, bezpieczeństwa”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz odróżnić test wydajnościowy, obciążeniowy, przeciążeniowy i długotrwały, nazwać mierzone wskaźniki i dobrać narzędzie do takich testów.

## Teoria w pigułce

### Rodzaje testów

[**Testy wydajnościowe**](../slownik.md#testy-wydajnosciowe) (*performance testing*) to szeroka grupa testów sprawdzających, jak szybko i oszczędnie działa system. Najważniejsze odmiany:

| Odmiana | Ang. | Ruch | Pytanie |
|---|---|---|---|
| Wydajnościowy (w węższym sensie) | *performance* | typowy, oczekiwany | Jakie są czasy odpowiedzi w normalnej pracy? |
| [**Obciążeniowy**](../slownik.md#testy-obciazeniowe) | *load* | rosnący aż do **przewidywanego maksimum** | Czy system spełnia wymagania przy największym spodziewanym ruchu? |
| [**Przeciążeniowy**](../slownik.md#testy-przeciazeniowe) | *stress* | **powyżej** maksimum, do załamania | Kiedy i jak system się psuje, czy potem wraca do pracy? |
| Skokowy | *spike* | nagły skok, np. ×10 w minutę | Czy przetrwa start sprzedaży biletów? |
| Długotrwały | *soak / endurance* | typowy przez wiele godzin | Czy nie ma wycieków pamięci i spadku wydajności w czasie? |
| Skalowalności | *scalability* | rosnący, z dokładaniem serwerów | Czy dodanie zasobów proporcjonalnie zwiększa wydajność? |

!!! warning "Na egzaminie"
    **Obciążeniowy** = do granicy przewidzianej w wymaganiach (np. 1000 użytkowników). **Przeciążeniowy** = celowo **ponad** granicę, żeby zobaczyć punkt załamania i sposób odzyskiwania.

### Co się mierzy

| Wskaźnik | Ang. | Przykład |
|---|---|---|
| **Czas odpowiedzi** | *response time* | średnio 0,8 s; 95% żądań poniżej 1,5 s (95. percentyl) |
| [**Przepustowość**](../slownik.md#przepustowosc) | *throughput* | 350 żądań na sekundę |
| Liczba jednoczesnych użytkowników | *concurrent users* | 2000 |
| Odsetek błędów | *error rate* | 0,1% odpowiedzi z kodem 5xx |
| Zużycie zasobów | *resource utilization* | procesor 70%, pamięć 3 GB, dysk, sieć |

Wymaganie wydajnościowe musi być **mierzalne**, np. „przy 500 jednoczesnych użytkownikach 95% wyszukiwań kończy się w czasie poniżej 2 s, a odsetek błędów nie przekracza 1%”.

### Jak przeprowadzić test obciążeniowy

1. Ustal cele i wymagania (liczby!).
2. Przygotuj środowisko **zbliżone do produkcyjnego** (lekcja 8) i realistyczne dane.
3. Przygotuj skrypt scenariusza: logowanie → wyszukiwanie → koszyk, z przerwami na „myślenie” użytkownika.
4. Uruchamiaj ruch stopniowo, mierz wskaźniki po stronie klienta i serwera.
5. Znajdź **wąskie gardło** (*bottleneck*), np. wolne zapytanie SQL czy brak indeksu. Popraw je i powtórz test.

### Narzędzia

- **Apache JMeter** – darmowy, graficzny, bardzo popularny,
- **k6**, **Gatling**, **Locust** – scenariusze pisane w kodzie (JavaScript, Scala, Python),
- **BenchmarkDotNet** – dokładne pomiary wydajności pojedynczych metod w C#,
- **profiler** (np. *Narzędzia diagnostyczne* w Visual Studio) – pokazuje, które metody zużywają najwięcej czasu i pamięci.

## Przykład

Prosty pomiar czasu wykonania metody w C# klasą `Stopwatch`:

```csharp
using System;
using System.Diagnostics;
using System.Linq;

var liczby = Enumerable.Range(1, 1_000_000).ToList();

var stoper = Stopwatch.StartNew();
long sumaParzystych = liczby.Where(x => x % 2 == 0).Sum(x => (long)x);
stoper.Stop();

Console.WriteLine($"Suma: {sumaParzystych}, czas: {stoper.ElapsedMilliseconds} ms");
```

!!! note "Uwaga"
    Pojedynczy pomiar `Stopwatch` jest niedokładny (rozgrzewanie JIT, inne procesy). Do poważnych pomiarów metod używa się BenchmarkDotNet, który powtarza pomiar wiele razy i liczy statystyki. Asercje na czas w zwykłych testach jednostkowych często dają **testy niestabilne**.

!!! example "W innych językach"
    **Python:** moduł `timeit` (pomiar metod) i Locust (obciążenie, scenariusze w Pythonie). **Java:** JMH (pomiar metod), JMeter (obciążenie).

## Schemat

```mermaid
flowchart LR
    accTitle: Odmiany testów wydajnościowych według poziomu ruchu
    accDescr: Wraz ze wzrostem ruchu przechodzimy od testu wydajnościowego przy typowym ruchu, przez test obciążeniowy do przewidywanego maksimum, do testu przeciążeniowego powyżej maksimum aż do załamania systemu.
    A["Ruch typowy<br/>test wydajnościowy"] --> B["Ruch do maksimum z wymagań<br/>test obciążeniowy"] --> C["Ruch ponad maksimum<br/>test przeciążeniowy"] --> D["💥 Punkt załamania<br/>i odzyskiwanie"]
```

??? note "Opis tekstowy schematu"
    Wraz ze wzrostem ruchu: ruch typowy (test wydajnościowy) → ruch do maksimum z wymagań (test obciążeniowy) → ruch ponad maksimum (test przeciążeniowy) → punkt załamania systemu i sprawdzenie, czy system potrafi wrócić do pracy.

## Najważniejsze pojęcia

- [testy wydajnościowe](../slownik.md#testy-wydajnosciowe) (*performance testing*)
- [testy obciążeniowe](../slownik.md#testy-obciazeniowe) (*load testing*)
- [testy przeciążeniowe](../slownik.md#testy-przeciazeniowe) (*stress testing*)
- [przepustowość](../slownik.md#przepustowosc) (*throughput*)
- [profiler](../slownik.md#profiler) (*profiler*)
- [testy niefunkcjonalne](../slownik.md#testy-niefunkcjonalne) (*non-functional testing*)

## Na pracowni

Przygotujesz w JMeterze scenariusz obciążenia prostej aplikacji internetowej, stopniowo zwiększysz liczbę wirtualnych użytkowników i odczytasz czasy odpowiedzi oraz moment, w którym pojawiają się błędy.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-18.json"></div>
