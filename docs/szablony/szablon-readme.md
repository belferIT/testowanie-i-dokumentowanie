# Szablon: README

```markdown
# [Nazwa projektu]

[Jedno–dwa zdania: co robi program i dla kogo jest.]

![Zrzut ekranu](docs/zrzut.png)

## Funkcje

- [najważniejsza funkcja 1]
- [najważniejsza funkcja 2]

## Wymagania

- .NET [8.0] SDK
- [baza danych, np. SQL Server 2022 / SQLite]
- [system operacyjny, jeśli ma znaczenie]

## Instalacja i uruchomienie

    git clone https://github.com/[uzytkownik]/[repozytorium].git
    cd [repozytorium]
    dotnet restore
    dotnet run --project [NazwaProjektu]

## Konfiguracja

[Jakie ustawienia trzeba podać i gdzie – np. łańcuch połączenia w zmiennej
środowiskowej ConnectionStrings__Baza. Bez haseł!]

## Testy

    dotnet test

[Opcjonalnie: jak zmierzyć pokrycie, gdzie są testy integracyjne.]

## Struktura projektu

| Folder | Zawartość |
|---|---|
| src/[Projekt] | kod aplikacji |
| tests/[Projekt].Tests | testy xUnit |
| docs/ | dokumentacja |

## Dokumentacja

- [Instrukcja użytkownika](docs/instrukcja.md)
- [Dokumentacja wdrożenia](docs/wdrozenie.md)
- [Lista zmian](CHANGELOG.md)

## Autorzy

[imię i nazwisko, klasa]

## Licencja

[np. MIT]
```
