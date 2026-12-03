# Lekcja 9. Debugowanie: debugger, pułapki, praca krokowa

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.4.1.2</span> – „charakteryzuje zadania kompilatora, interpretera, debuggera”  
<span class="kod-kryterium">INF.04.4.1.3</span> – „analizuje błędy w kodzie za pomocą debuggera”  
<span class="kod-kryterium">INF.04.8.1.3</span> – Efekt 1. przeprowadza walidację kodu programu: „identyfikuje błędy w tworzonych programach”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz opisać zadania kompilatora, interpretera i debuggera oraz wyjaśnić, jak za pomocą pułapek, pracy krokowej i podglądu zmiennych znaleźć przyczynę awarii.

## Teoria w pigułce

### Kompilator, interpreter, debugger

| Narzędzie | Ang. | Zadanie | Przykłady |
|---|---|---|---|
| [**Kompilator**](../slownik.md#kompilator) | *compiler* | tłumaczy **cały** kod źródłowy na kod maszynowy lub pośredni, zanim program się uruchomi; zgłasza błędy składniowe i ostrzeżenia | C, C++, C# (do kodu pośredniego IL) |
| [**Interpreter**](../slownik.md#interpreter) | *interpreter* | wykonuje program **instrukcja po instrukcji** w trakcie działania; błąd wychodzi dopiero, gdy dojdzie do wadliwej linii | Python, PHP, JavaScript |
| [**Debugger**](../slownik.md#debugger) | *debugger* | pozwala zatrzymać działający program, wykonywać go krok po kroku i oglądać wartości zmiennych | debugger Visual Studio, pdb (Python) |

!!! note "Uwaga"
    C# jest kompilowany dwuetapowo: kompilator `csc` tworzy kod pośredni **IL**, a podczas uruchamiania kompilator **JIT** (*just-in-time*) zamienia go na kod maszynowy. Na egzaminie C# traktuje się jako język kompilowany.

Kompilator znajdzie błąd **składniowy** (brak średnika), ale nie znajdzie błędu **logicznego** (zły wzór). Do błędów logicznych służą testy i debugger.

### Pułapki

[**Pułapka**](../slownik.md#pulapka) (punkt przerwania, *breakpoint*) to miejsce w kodzie, w którym debugger zatrzyma program. W Visual Studio stawia się ją klawiszem ++f9++ lub kliknięciem na lewym marginesie (czerwona kropka).

Rodzaje:

- **zwykła** – zatrzymuje zawsze,
- **warunkowa** (*conditional*) – zatrzymuje, gdy warunek jest prawdziwy, np. `i == 999`; przydaje się w długich pętlach,
- **punkt śledzenia** (*tracepoint*) – nie zatrzymuje, tylko wypisuje komunikat w oknie Wyjście.

### Praca krokowa

[**Praca krokowa**](../slownik.md#praca-krokowa) (*stepping*) to wykonywanie programu po jednej instrukcji.

| Polecenie | Klawisz (VS) | Działanie |
|---|---|---|
| Start z debugowaniem / kontynuuj | ++f5++ | uruchamia program i zatrzymuje na pułapkach |
| Start bez debugowania | ++ctrl+f5++ | uruchamia bez zatrzymywania |
| Przekrocz (*Step Over*) | ++f10++ | wykonuje linię; wywołaną metodę wykonuje w całości |
| Wkrocz (*Step Into*) | ++f11++ | wchodzi do środka wywoływanej metody |
| Wyjdź (*Step Out*) | ++shift+f11++ | kończy bieżącą metodę i wraca do miejsca wywołania |
| Zatrzymaj debugowanie | ++shift+f5++ | kończy sesję |

!!! warning "Na egzaminie"
    Najczęściej mylone: **Step Into (F11)** wchodzi do metody, **Step Over (F10)** ją „przeskakuje” (wykonuje bez wchodzenia do środka).

### Okna debuggera

- **Zmienne lokalne** (*Locals*) i **Autos** – wartości zmiennych w bieżącym miejscu,
- **Czujka** (*Watch*) – wybrane zmienne i wyrażenia, np. `suma / licznik`,
- [**Stos wywołań**](../slownik.md#stos-wywolan) (*Call Stack*) – łańcuch metod, które doprowadziły do bieżącego miejsca,
- **Okno natychmiastowe** (*Immediate*) – obliczanie wyrażeń w trakcie przerwy.

### Jak debugować – krok po kroku

1. Odtwórz awarię (znajdź dane, dla których program działa źle).
2. Postaw pułapkę przed miejscem, w którym wynik zaczyna być zły.
3. Wykonuj program krokowo i porównuj wartości zmiennych z oczekiwanymi.
4. Gdy wartość różni się od oczekiwanej – znalazłeś defekt.
5. Popraw kod, a potem wykonaj **retest** i testy regresyjne.

## Przykład

Metoda ma zsumować elementy tablicy, ale dla `{ 2, 4, 6 }` zwraca 10 zamiast 12.

```csharp
public static int Suma(int[] liczby)
{
    int suma = 0;
    for (int i = 1; i < liczby.Length; i++)   // ← pułapka (F9) w tej linii
    {
        suma += liczby[i];
    }
    return suma;
}
```

Po zatrzymaniu w pętli okno *Zmienne lokalne* pokazuje przy pierwszym obrocie `i = 1` i `suma = 0`. Po ++f10++ `suma = 4` – pominięto element `liczby[0]`. Defekt: pętla zaczyna się od `1`, a powinna od `0`.

!!! example "W innych językach"
    W **Pythonie** wpisz w kodzie `breakpoint()` – program zatrzyma się w debuggerze `pdb` (polecenia `n` – next, `s` – step, `p zmienna`). W **Javie** (IntelliJ, Eclipse) działa to podobnie jak w Visual Studio, inne są tylko skróty klawiszowe.

## Schemat

```mermaid
flowchart LR
    accTitle: Kompilacja a interpretacja
    accDescr: W kompilacji cały kod źródłowy jest najpierw tłumaczony przez kompilator na program wykonywalny, który potem się uruchamia. W interpretacji interpreter czyta i wykonuje kod źródłowy instrukcja po instrukcji.
    subgraph K["Kompilacja"]
        KZ["Kod źródłowy"] --> KO["Kompilator"] --> PW["Program wykonywalny"] --> U1["Uruchomienie"]
    end
    subgraph I["Interpretacja"]
        IZ["Kod źródłowy"] --> IN["Interpreter<br/>(instrukcja po instrukcji)"] --> U2["Wynik"]
    end
```

??? note "Opis tekstowy schematu"
    Kompilacja: kod źródłowy → kompilator → program wykonywalny → uruchomienie. Interpretacja: kod źródłowy → interpreter, który wykonuje instrukcję po instrukcji → wynik.

## Najważniejsze pojęcia

- [kompilator](../slownik.md#kompilator) (*compiler*)
- [interpreter](../slownik.md#interpreter) (*interpreter*)
- [debugger](../slownik.md#debugger) (*debugger*)
- [pułapka](../slownik.md#pulapka) (*breakpoint*)
- [praca krokowa](../slownik.md#praca-krokowa) (*stepping*)
- [stos wywołań](../slownik.md#stos-wywolan) (*call stack*)
- [debugowanie](../slownik.md#debugowanie) (*debugging*)

## Na pracowni

Dostaniesz programy, które się kompilują, ale dają złe wyniki. Za pomocą pułapek (także warunkowych), pracy krokowej i okna Czujka znajdziesz i poprawisz defekty.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-09.json"></div>
