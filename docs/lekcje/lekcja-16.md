# Lekcja 16. Testy interfejsu i testowanie prototypu

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.7</span> – Efekt 3. przeprowadza testy: „przeprowadza testy interfejsu”  
<span class="kod-kryterium">INF.04.8.3.8</span> – Efekt 3. przeprowadza testy: „testuje prototyp projektu interfejsu”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz wymienić, co sprawdza się w testach graficznego interfejsu użytkownika i interfejsu API, oraz wyjaśnić, jak i po co testuje się prototyp, zanim powstanie kod.

## Teoria w pigułce

### Dwa znaczenia „interfejsu”

| | Interfejs użytkownika (GUI) | Interfejs programistyczny (API) |
|---|---|---|
| Kto z niego korzysta | człowiek | inny program (aplikacja mobilna, front-end, inny system) |
| Co testujemy | ekrany, formularze, przyciski, komunikaty, nawigację | żądania i odpowiedzi HTTP, formaty danych (JSON), kody statusu |
| Narzędzia | ręcznie; Playwright, Selenium, Appium (mobilne) | Postman, Insomnia, testy w xUnit z `HttpClient` |

### Testy GUI – lista kontrolna

[**Testy interfejsu użytkownika**](../slownik.md#testy-interfejsu) (*GUI testing*) sprawdzają m.in.:

- **pola formularzy** – walidacja, długość, wymagane pola, komunikaty błędów obok pola,
- **przyciski i linki** – czy działają, czy są aktywne tylko wtedy, gdy powinny,
- **nawigację** – kolejność przechodzenia klawiszem ++tab++, przycisk „Wstecz”, menu,
- **komunikaty** – czy są zrozumiałe, po polsku, bez technicznych szczegółów (np. bez treści wyjątku),
- **układ** – na różnych rozdzielczościach i orientacjach ekranu (responsywność),
- **spójność** – te same kolory, czcionki i nazwy w całej aplikacji,
- **dostępność** – kontrast, opisy obrazów, obsługa czytnika ekranu (lekcja 17).

### Testy API

Przy testach API sprawdza się, czy dla danego żądania serwer zwraca właściwy **kod statusu** i **dane**:

| Kod | Znaczenie | Przykład testu |
|---|---|---|
| 200 OK | sukces | `GET /api/produkty/5` zwraca produkt |
| 201 Created | utworzono zasób | `POST /api/produkty` |
| 400 Bad Request | złe dane wejściowe | brak wymaganego pola |
| 401 / 403 | brak uwierzytelnienia / uprawnień | żądanie bez tokenu |
| 404 Not Found | brak zasobu | `GET /api/produkty/99999` |
| 500 Internal Server Error | błąd serwera – **zawsze defekt** | |

### Testowanie prototypu

[**Prototyp**](../slownik.md#prototyp) (*prototype*) to wczesna, uproszczona wersja interfejsu, która pozwala sprawdzić pomysł, zanim zostanie zaprogramowany.

| Rodzaj | Opis | Narzędzia |
|---|---|---|
| **Niskiej wierności** (*low-fidelity*), [szkic ekranu](../slownik.md#szkic-ekranu) (*wireframe*) | szkic układu: prostokąty, bez kolorów i grafiki | kartka, Balsamiq, draw.io |
| **Wysokiej wierności** (*high-fidelity*) | wygląda prawie jak gotowa aplikacja, można klikać między ekranami | Figma, Adobe XD, Penpot |

Prototyp testuje się z **użytkownikami**: dostają zadanie („zamów pizzę na jutro na 18:00”), a obserwator notuje, gdzie się zawahali i czego nie znaleźli. Zmiana prototypu kosztuje minuty, zmiana gotowej aplikacji – dni.

!!! warning "Na egzaminie"
    Testowanie prototypu to **wczesne testowanie** (lekcja 2) – pozwala wykryć problemy z wymaganiami i użytecznością **przed** napisaniem kodu, kiedy poprawki są najtańsze.

## Przykład

Automatyczny test GUI w C# z biblioteką Playwright: błędne hasło powinno wyświetlić komunikat.

```csharp
using System.Threading.Tasks;
using Microsoft.Playwright;
using Xunit;

public class LogowanieUiTests
{
    [Fact]
    public async Task Bledne_haslo_pokazuje_komunikat()
    {
        using var playwright = await Playwright.CreateAsync();
        await using var browser = await playwright.Chromium.LaunchAsync();
        var page = await browser.NewPageAsync();

        await page.GotoAsync("https://localhost:5001/logowanie");
        await page.FillAsync("#login", "jan.kowalski");
        await page.FillAsync("#haslo", "Zle_haslo1");
        await page.ClickAsync("button[type=submit]");

        Assert.True(await page.IsVisibleAsync("text=Nieprawidłowy login lub hasło"));
    }
}
```

!!! example "W innych językach"
    Playwright ma takie samo API w **Pythonie** (`page.fill("#login", "jan")`) i **Javie**. Testy API w Pythonie pisze się często z biblioteką `requests` i pytest.

## Schemat

```mermaid
flowchart LR
    accTitle: Od szkicu do aplikacji
    accDescr: Interfejs powstaje etapami: szkic niskiej wierności, prototyp wysokiej wierności, gotowa aplikacja. Po każdym etapie wykonuje się testy z użytkownikami, a uwagi wracają do poprzedniego etapu. Koszt zmian rośnie z każdym etapem.
    S["✏️ Szkic ekranu<br/>(niska wierność)"] --> P["🖱️ Prototyp klikalny<br/>(wysoka wierność)"] --> A["📱 Aplikacja"]
    S -.->|"test z użytkownikami"| S
    P -.->|"test z użytkownikami"| P
    A -.->|"testy GUI i API"| A
```

??? note "Opis tekstowy schematu"
    Interfejs powstaje etapami: szkic ekranu (niska wierność) → prototyp klikalny (wysoka wierność) → aplikacja. Na każdym etapie przeprowadza się testy – z użytkownikami dla szkicu i prototypu, testy GUI i API dla aplikacji. Im później wprowadzana zmiana, tym jest droższa.

## Najważniejsze pojęcia

- [testy interfejsu](../slownik.md#testy-interfejsu) (*GUI / API testing*)
- [prototyp](../slownik.md#prototyp) (*prototype*)
- [szkic ekranu](../slownik.md#szkic-ekranu) (*wireframe*)
- [API](../slownik.md#api) (*application programming interface*)
- [użyteczność](../slownik.md#uzytecznosc) (*usability*)
- [automatyzacja testów](../slownik.md#automatyzacja-testow) (*test automation*)

## Na pracowni

Przygotujesz klikalny prototyp kilku ekranów w Figmie i przetestujesz go z kolegą z klasy, a potem przetestujesz interfejs gotowej aplikacji według listy kontrolnej i wyślesz kilka żądań do API w Postmanie.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-16.json"></div>
