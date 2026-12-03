# Lekcja 1. Jakość oprogramowania; błąd, defekt, awaria

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.1.3</span> – Efekt 1. przeprowadza walidację kodu programu: „identyfikuje błędy w tworzonych programach”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz wyjaśnić, czym jest jakość oprogramowania, i odróżnić błąd od defektu i awarii. Umiesz też wskazać, gdzie w prostym programie jest defekt i jaką awarię powoduje.

## Teoria w pigułce

### Co to jest jakość oprogramowania

**Jakość oprogramowania** (*software quality*) to stopień, w jakim program spełnia wymagania i oczekiwania użytkowników. Program wysokiej jakości robi to, co ma robić, działa stabilnie, szybko, bezpiecznie i da się go łatwo rozwijać.

Cechy jakości opisuje norma **ISO/IEC 25010**. Najczęściej używane cechy:

| Cecha | Pytanie kontrolne | Przykład |
|---|---|---|
| Przydatność funkcjonalna | Czy robi to, co trzeba? | Kalkulator poprawnie liczy VAT. |
| Wydajność | Czy działa szybko i oszczędnie? | Wyszukiwanie trwa poniżej 1 s. |
| Kompatybilność | Czy współpracuje z innymi systemami? | Eksport do pliku CSV otwiera się w Excelu. |
| Użyteczność | Czy łatwo z niego korzystać? | Nowy użytkownik sam założy konto. |
| Niezawodność | Czy działa bez przerw i awarii? | Aplikacja nie zawiesza się przy braku sieci. |
| Bezpieczeństwo | Czy chroni dane? | Hasła są przechowywane jako skróty. |
| Utrzymywalność | Czy łatwo go poprawiać i rozwijać? | Kod jest podzielony na małe klasy. |
| Przenaszalność | Czy działa w innym środowisku? | Ta sama aplikacja na Androidzie i iOS. |

!!! note "Uwaga"
    Nowsze wydanie normy (2023) dodaje cechę *safety* (bezpieczeństwo użytkowania, czyli brak zagrożenia dla ludzi i otoczenia) i zmienia niektóre nazwy. Na egzaminie wystarczy znajomość cech z tabeli.

### Błąd, defekt, awaria

Słowo „błąd” w mowie potocznej znaczy wszystko. W testowaniu (zgodnie z terminologią ISTQB) rozróżniamy trzy pojęcia:

| Pojęcie | Ang. | Kto lub co? | Przykład |
|---|---|---|---|
| [**Błąd**](../slownik.md#blad) (pomyłka) | *error, mistake* | **człowiek** się myli | Programista zapomina, że `int / int` daje liczbę całkowitą. |
| [**Defekt**](../slownik.md#defekt) | *defect, bug, fault* | **wada w produkcie** (kodzie, dokumencie) | W kodzie jest `suma / oceny.Length` bez rzutowania na `double`. |
| [**Awaria**](../slownik.md#awaria) | *failure* | **zaobserwowane** złe działanie | Średnia z ocen 3 i 4 wyświetla się jako 3 zamiast 3,5. |

Łańcuch zawsze wygląda tak: **błąd człowieka → defekt w produkcie → awaria podczas działania**.

Nie każdy defekt powoduje awarię. Defekt w kodzie, który nigdy się nie wykonuje, albo w warunku, który w praktyce nie zachodzi, może „spać” latami. Awarię mogą też wywołać warunki środowiska (np. brak pamięci, promieniowanie, przerwa w zasilaniu), a nie defekt w kodzie.

!!! warning "Na egzaminie"
    Pytania często podają krótką historię i pytają, czym jest jej element. Szukaj słów-kluczy: *pomylił się, źle zrozumiał* → **błąd**; *w kodzie jest, w dokumentacji jest* → **defekt**; *użytkownik zauważył, program wyświetlił, zawiesił się* → **awaria**.

**Przyczyna źródłowa** (*root cause*) to pierwotny powód błędu, np. niejasno zapisane wymaganie, pośpiech, brak wiedzy. Usunięcie przyczyny źródłowej zapobiega podobnym defektom w przyszłości.

### Testowanie a debugowanie

| | [Testowanie](../slownik.md#testowanie) | [Debugowanie](../slownik.md#debugowanie) |
|---|---|---|
| Cel | wywołać awarię, wykryć defekty | znaleźć przyczynę awarii w kodzie i ją usunąć |
| Kto zwykle | tester (lub programista) | programista |
| Wynik | raport: co nie działa | poprawiony kod |

### Siedem zasad testowania

1. Testowanie ujawnia obecność defektów, ale nie dowodzi ich braku.
2. Testowanie gruntowne (wszystkich kombinacji) jest niemożliwe.
3. Wczesne testowanie oszczędza czas i pieniądze.
4. Defekty się kumulują – większość jest w kilku modułach.
5. Testy się „zużywają” – powtarzane bez zmian przestają znajdować nowe defekty (paradoks pestycydów).
6. Testowanie zależy od kontekstu – inaczej testuje się grę, a inaczej system bankowy.
7. Przekonanie o braku defektów jest błędem – program bez defektów może nadal nie spełniać potrzeb klienta.

## Przykład

Metoda ma liczyć średnią ocen ucznia. Znajdź defekt.

```csharp
public static class Dziennik
{
    public static double Srednia(int[] oceny)
    {
        int suma = 0;
        foreach (int ocena in oceny)
        {
            suma += ocena;
        }
        return suma / oceny.Length;   // defekt: dzielenie całkowite
    }
}
```

- **Błąd:** programista nie pamiętał, że dzielenie dwóch liczb `int` w C# daje wynik całkowity.
- **Defekt:** wyrażenie `suma / oceny.Length`.
- **Awaria:** `Dziennik.Srednia(new[] { 3, 4 })` zwraca `3`, a nie `3.5`.

Poprawka: `return (double)suma / oceny.Length;`

Ten kod ma jeszcze drugi defekt: dla pustej tablicy (`oceny.Length == 0`) wersja bez rzutowania rzuci wyjątek `DivideByZeroException`, a wersja z `double` zwróci `NaN`. Dobry tester sprawdza też takie przypadki skrajne.

!!! example "W innych językach"
    W **Pythonie 3** operator `/` zawsze daje liczbę zmiennoprzecinkową (`7 / 2 == 3.5`), a dzielenie całkowite zapisuje się `//`. W **Javie** działa to tak jak w C#: `7 / 2 == 3`.

## Schemat

```mermaid
flowchart LR
    accTitle: Łańcuch błąd – defekt – awaria
    accDescr: Człowiek popełnia błąd, który wprowadza defekt do kodu lub dokumentu. Wykonanie wadliwego fragmentu powoduje awarię widoczną dla użytkownika. Testowanie wykrywa awarię, a debugowanie usuwa defekt.
    A["👤 Błąd<br/>(pomyłka człowieka)"] --> B["🐞 Defekt<br/>(wada w kodzie)"]
    B -->|"wykonanie kodu"| C["💥 Awaria<br/>(złe działanie)"]
    C -.->|"testowanie wykrywa"| T["🔍 Raport"]
    T -.->|"debugowanie usuwa"| B
```

??? note "Opis tekstowy schematu"
    Człowiek popełnia **błąd**, który wprowadza **defekt** do kodu. Gdy wadliwy fragment zostanie wykonany, pojawia się **awaria**. Testowanie wykrywa awarię i kończy się raportem, a debugowanie pozwala znaleźć i usunąć defekt.

## Najważniejsze pojęcia

- [jakość oprogramowania](../slownik.md#jakosc-oprogramowania) (*software quality*)
- [błąd](../slownik.md#blad) (*error, mistake*)
- [defekt](../slownik.md#defekt) (*defect, bug, fault*)
- [awaria](../slownik.md#awaria) (*failure*)
- [przyczyna źródłowa](../slownik.md#przyczyna-zrodlowa) (*root cause*)
- [testowanie](../slownik.md#testowanie) (*testing*)
- [debugowanie](../slownik.md#debugowanie) (*debugging*)
- [ISO/IEC 25010](../slownik.md#iso-iec-25010) (model jakości produktu)

## Na pracowni

Dostaniesz krótkie programy z ukrytymi defektami. Twoim zadaniem będzie wywołać awarię, opisać ją i wskazać defekt w kodzie.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-01.json"></div>
