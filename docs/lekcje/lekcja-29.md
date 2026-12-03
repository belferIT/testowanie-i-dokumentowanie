# Lekcja 29. Git w testowaniu i dokumentowaniu (README, CHANGELOG, wersjonowanie)

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.3.5.4</span> – „korzysta z systemu kontroli wersji, np. Git”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz wykorzystać Git do pracy z testami i dokumentacją: opisywać zmiany w commitach, oznaczać wersje zgodnie z wersjonowaniem semantycznym, prowadzić CHANGELOG i napisać dobre README.

## Teoria w pigułce

### Git w pigułce

[**Git**](../slownik.md#system-kontroli-wersji) to rozproszony **system kontroli wersji** (*version control system*). Zapamiętuje historię zmian w plikach i pozwala pracować nad kodem wielu osobom naraz.

| Pojęcie | Znaczenie | Polecenie |
|---|---|---|
| repozytorium | folder z kodem i całą historią | `git init`, `git clone` |
| [**commit**](../slownik.md#commit) | zapisany stan plików z opisem zmiany | `git add`, `git commit -m "..."` |
| gałąź (*branch*) | niezależna linia rozwoju, np. dla nowej funkcji | `git switch -c funkcja-eksport` |
| scalenie (*merge*) | połączenie zmian z dwóch gałęzi | `git merge` |
| *pull request* / *merge request* | prośba o włączenie gałęzi – miejsce na **przegląd kodu** i testy CI | GitHub, GitLab |
| znacznik (*tag*) | nazwa przypięta do commitu, zwykle numer wersji | `git tag v1.2.0` |
| historia | lista commitów | `git log --oneline` |

### Git a testowanie

- **Testy są w repozytorium razem z kodem** – każda wersja ma swoje testy.
- **CI** uruchamia testy po każdym `push` i przy każdym pull requeście (lekcja 14).
- **Przegląd kodu w pull requeście** to testowanie statyczne (lekcja 3).
- `git bisect` pomaga znaleźć commit, który wprowadził defekt: Git dzieli historię na pół, a Ty oznaczasz kolejne wersje jako dobre lub złe.
- Commit z opisem `Fixes #42` zamyka w GitHubie zgłoszenie defektu nr 42 – widać, który kod je naprawił.

### Wersjonowanie semantyczne

[**Wersjonowanie semantyczne**](../slownik.md#wersjonowanie-semantyczne) (*Semantic Versioning, SemVer*) – numer wersji **MAJOR.MINOR.PATCH**, np. `2.4.1`:

| Część | Zwiększ, gdy… | Przykład |
|---|---|---|
| **MAJOR** | zmiana **niezgodna wstecz** (stare dane lub API przestają działać) | 1.9.3 → **2.0.0** |
| **MINOR** | nowa funkcja **zgodna wstecz** | 2.0.0 → **2.1.0** |
| **PATCH** | poprawka defektu, bez nowych funkcji | 2.1.0 → **2.1.1** |

Zwiększenie części zeruje części po prawej. Wersje przed wydaniem oznacza się np. `2.0.0-beta.1`.

!!! warning "Na egzaminie"
    Poprawka błędu → **PATCH**. Nowa funkcja zgodna wstecz → **MINOR**. Zmiana łamiąca zgodność → **MAJOR**.

### README i CHANGELOG

[**README**](../slownik.md#readme) (`README.md`) to pierwszy plik, który widzi każdy, kto otworzy repozytorium. Typowe sekcje: nazwa i opis projektu, zrzut ekranu, wymagania, **instalacja i uruchomienie**, **uruchamianie testów**, sposób użycia, struktura projektu, autorzy, licencja.

[**CHANGELOG**](../slownik.md#changelog) (`CHANGELOG.md`) to lista zmian w kolejnych wersjach, pisana **dla ludzi**. Popularny format *Keep a Changelog* grupuje zmiany w sekcje: **Added** (dodano), **Changed** (zmieniono), **Fixed** (naprawiono), **Removed** (usunięto), **Security** (bezpieczeństwo).

### Dokumentacja jak kod

Coraz częściej dokumentację pisze się w Markdownie i trzyma **w repozytorium**, obok kodu (*docs as code*). Zmiany w dokumentacji przechodzą przegląd w pull requestach, a strona generuje się automatycznie – jak ta, którą czytasz (MkDocs + GitHub Actions).

Plik `.gitignore` wskazuje, czego **nie** zapisywać w repozytorium: wyników kompilacji (`bin/`, `obj/`), plików IDE, plików z hasłami.

## Przykład

```bash
git switch -c poprawka-rabatu              # nowa gałąź dla poprawki
# ... poprawka kodu i dopisanie testu ...
git add .
git commit -m "Poprawa naliczania rabatu dla 2+ produktów (Fixes #142)"
git push -u origin poprawka-rabatu         # potem pull request: przegląd + CI

# po scaleniu z main – oznaczenie wersji
git switch main
git pull
git tag -a v1.4.3 -m "Wersja 1.4.3"
git push origin v1.4.3
```

Fragment `CHANGELOG.md`:

```markdown
# Changelog

## [1.4.3] – 2027-03-14
### Fixed
- Rabat z kodu promocyjnego nalicza się poprawnie przy 2 i więcej produktach (#142).

## [1.4.0] – 2027-02-20
### Added
- Eksport zamówień do pliku CSV.
### Changed
- Nowy wygląd strony koszyka.
```

!!! info "Szablon"
    Szablon pliku README do pobrania znajdziesz w dziale [Szablony](../szablony/index.md).

## Schemat

```mermaid
gitGraph
    commit id: "Eksport CSV"
    commit id: "1.4.2" tag: "v1.4.2"
    branch poprawka-rabatu
    commit id: "Test rabatu"
    commit id: "Poprawka #142"
    checkout main
    merge poprawka-rabatu tag: "v1.4.3"
```

??? note "Opis tekstowy schematu"
    Na gałęzi main powstaje wersja oznaczona v1.4.2. Od niej odchodzi gałąź poprawka-rabatu z dwoma commitami: testem i poprawką defektu #142. Po przeglądzie i testach CI gałąź zostaje scalona z main, a commit scalający dostaje znacznik v1.4.3.

## Najważniejsze pojęcia

- [system kontroli wersji](../slownik.md#system-kontroli-wersji) (*version control system*, Git)
- [commit](../slownik.md#commit) (*commit*)
- [wersjonowanie semantyczne](../slownik.md#wersjonowanie-semantyczne) (*Semantic Versioning*)
- [README](../slownik.md#readme) (*readme file*)
- [CHANGELOG](../slownik.md#changelog) (*changelog*)
- [ciągła integracja](../slownik.md#ciagla-integracja) (*continuous integration*)

## Na pracowni

W repozytorium projektu napiszesz README i CHANGELOG, poprawisz zgłoszony defekt na osobnej gałęzi z pull requestem i przeglądem, a następnie oznaczysz nową wersję znacznikiem zgodnie z wersjonowaniem semantycznym.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-29.json"></div>
