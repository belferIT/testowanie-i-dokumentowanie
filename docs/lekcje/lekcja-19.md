# Lekcja 19. Testy zgodności i bezpieczeństwa

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.5</span> – Efekt 3. przeprowadza testy: „przeprowadza testy niefunkcjonalne: użyteczności, wydajnościowe, obciążeniowe, zgodności, bezpieczeństwa”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz zaplanować testy zgodności aplikacji z różnymi środowiskami, wymienić najczęstsze podatności (m.in. SQL injection i XSS) i wyjaśnić, jak się je testuje i jak się przed nimi chronić.

## Teoria w pigułce

### Testy zgodności

[**Testy zgodności**](../slownik.md#testy-zgodnosci) (kompatybilności, *compatibility testing*) sprawdzają, czy aplikacja działa poprawnie w różnych środowiskach i współpracuje z innymi systemami.

| Obszar | Przykłady |
|---|---|
| Przeglądarki | Chrome, Firefox, Edge, Safari – w kilku wersjach |
| Systemy operacyjne | Windows 10/11, macOS, Linux; Android i iOS w różnych wersjach |
| Urządzenia i ekrany | telefon, tablet, komputer; różne rozdzielczości, orientacja |
| Współdziałanie | wymiana danych z innymi systemami (formaty CSV, JSON, XML, PDF) |
| Wersje | aktualizacja z poprzedniej wersji aplikacji, zgodność wstecz plików i API |

Nie da się sprawdzić wszystkich kombinacji. Wybiera się je na podstawie **statystyk użytkowników** (z których przeglądarek i telefonów naprawdę korzystają). Pomagają **emulatory** (Android Studio, symulator iOS) oraz chmury urządzeń, np. BrowserStack.

### Testy bezpieczeństwa

[**Testy bezpieczeństwa**](../slownik.md#testy-bezpieczenstwa) (*security testing*) sprawdzają, czy system chroni dane i funkcje przed nieuprawnionym dostępem. Podstawą są trzy cechy (triada **CIA**):

- **poufność** (*confidentiality*) – dane widzą tylko uprawnieni,
- **integralność** (*integrity*) – danych nie da się zmienić bez uprawnień,
- **dostępność** (*availability*) – system działa, gdy jest potrzebny.

| Pojęcie | Znaczenie | Przykład testu |
|---|---|---|
| [**Uwierzytelnianie**](../slownik.md#uwierzytelnianie-i-autoryzacja) (*authentication*) | **kim jesteś?** | logowanie, blokada po wielu nieudanych próbach, siła hasła |
| [**Autoryzacja**](../slownik.md#uwierzytelnianie-i-autoryzacja) (*authorization*) | **co ci wolno?** | czy uczeń, zmieniając adres `/oceny/12` na `/oceny/13`, zobaczy oceny innej osoby |

### Najczęstsze podatności

Listę najważniejszych zagrożeń aplikacji internetowych publikuje organizacja **OWASP** (*OWASP Top 10*). Najważniejsze dla programisty:

| Podatność | Na czym polega | Ochrona |
|---|---|---|
| [**SQL injection**](../slownik.md#sql-injection) (wstrzyknięcie SQL) | dane od użytkownika doklejone do zapytania zmieniają jego sens, np. login `' OR '1'='1` | **zapytania parametryzowane**, ORM (Entity Framework) |
| [**XSS**](../slownik.md#xss) (*cross-site scripting*) | skrypt wpisany np. w komentarzu wykonuje się w przeglądarce innych osób | kodowanie (escapowanie) danych wyświetlanych na stronie |
| Błędna kontrola dostępu | brak sprawdzania uprawnień na serwerze | autoryzacja każdego żądania po stronie serwera |
| Słabe przechowywanie haseł | hasła jawnym tekstem lub słabym skrótem | skróty z solą: bcrypt, PBKDF2, Argon2 |
| Brak szyfrowania transmisji | dane przesyłane przez HTTP | HTTPS (TLS) |

### Jak się testuje bezpieczeństwo

- **przegląd kodu** i **analiza statyczna** (SAST) – szukanie podatności w kodzie, np. SonarQube,
- **skanery podatności** (DAST) – automatyczne „atakowanie” działającej aplikacji, np. OWASP ZAP,
- [**testy penetracyjne**](../slownik.md#testy-penetracyjne) (*penetration testing*) – kontrolowany atak przeprowadzany przez specjalistów **za zgodą** właściciela systemu.

!!! warning "Uwaga – prawo"
    Testy bezpieczeństwa wykonuje się **wyłącznie na własnych systemach** albo za pisemną zgodą właściciela. Próby włamania do cudzych systemów są przestępstwem.

## Przykład

Logowanie podatne na SQL injection i jego poprawiona wersja (ADO.NET, biblioteka `Microsoft.Data.SqlClient`):

```csharp
using Microsoft.Data.SqlClient;

public static class Logowanie
{
    // ❌ PODATNE: tekst od użytkownika staje się częścią polecenia SQL
    public static string ZapytaniePodatne(string login) =>
        "SELECT Id FROM Uzytkownicy WHERE Login = '" + login + "'";

    // ✔ BEZPIECZNE: login przekazany jako parametr, a nie jako fragment SQL
    public static SqlCommand ZapytanieBezpieczne(SqlConnection polaczenie, string login)
    {
        var polecenie = new SqlCommand("SELECT Id FROM Uzytkownicy WHERE Login = @login", polaczenie);
        polecenie.Parameters.AddWithValue("@login", login);
        return polecenie;
    }
}
```

Dla loginu `' OR '1'='1` pierwsza metoda zbuduje zapytanie `... WHERE Login = '' OR '1'='1'`, które zwróci wszystkich użytkowników. W drugiej metodzie ten sam tekst jest tylko wartością do porównania.

!!! example "W innych językach"
    **Python** (sqlite3): `cur.execute("SELECT id FROM uzytkownicy WHERE login = ?", (login,))`. **Java** (JDBC): `PreparedStatement` z `?` i `setString(1, login)`. **PHP**: PDO z `prepare()` i `execute()`.

## Schemat

```mermaid
flowchart LR
    accTitle: SQL injection – zapytanie sklejane a parametryzowane
    accDescr: Gdy dane użytkownika są doklejane do tekstu zapytania, złośliwy tekst zmienia polecenie SQL i atak się udaje. Gdy dane trafiają jako parametr, baza traktuje je wyłącznie jako wartość i atak się nie udaje.
    U["Dane od użytkownika<br/>' OR '1'='1"] --> K["Sklejanie tekstu zapytania"] --> X["💥 Zmienione polecenie SQL<br/>wyciek danych"]
    U --> P["Zapytanie parametryzowane"] --> OK["✔ Tekst traktowany jako wartość<br/>atak nieudany"]
```

??? note "Opis tekstowy schematu"
    Ten sam złośliwy tekst od użytkownika: jeśli zostanie doklejony do zapytania, zmienia polecenie SQL i prowadzi do wycieku danych. Jeśli zostanie przekazany jako parametr, baza traktuje go tylko jako wartość i atak się nie udaje.

## Najważniejsze pojęcia

- [testy zgodności](../slownik.md#testy-zgodnosci) (*compatibility testing*)
- [testy bezpieczeństwa](../slownik.md#testy-bezpieczenstwa) (*security testing*)
- [uwierzytelnianie i autoryzacja](../slownik.md#uwierzytelnianie-i-autoryzacja) (*authentication / authorization*)
- [SQL injection](../slownik.md#sql-injection) (wstrzyknięcie SQL)
- [XSS](../slownik.md#xss) (*cross-site scripting*)
- [testy penetracyjne](../slownik.md#testy-penetracyjne) (*penetration testing*)

## Na pracowni

Sprawdzisz działanie swojej aplikacji w kilku przeglądarkach i na emulatorze telefonu, a w przygotowanej podatnej aplikacji szkoleniowej znajdziesz i poprawisz miejsca narażone na SQL injection i XSS.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-19.json"></div>
