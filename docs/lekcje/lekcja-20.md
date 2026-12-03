# Lekcja 20. Zgłaszanie i raportowanie błędów (Jira, Bugzilla, GitHub Issues)

<!-- EFEKT:START -->
<div class="efekt-pp" markdown>

**Efekt z podstawy programowej**

<span class="kod-kryterium">INF.04.8.3.6</span> – Efekt 3. przeprowadza testy: „korzysta z systemów raportowania błędów, np. BugZilla, JIRA”  
<span class="kod-kryterium">INF.04.8.3.12</span> – Efekt 3. przeprowadza testy: „raportuje błędy po przeprowadzonych testach”  

</div>
<!-- EFEKT:END -->

**Cel lekcji:** Po tej lekcji potrafisz napisać dobry raport o defekcie, odróżnić wagę od priorytetu, opisać cykl życia defektu i wskazać narzędzia do śledzenia zgłoszeń.

## Teoria w pigułce

### Raport o defekcie

[**Raport o defekcie**](../slownik.md#raport-o-defekcie) (zgłoszenie błędu, *defect report, bug report*) informuje zespół o zaobserwowanej awarii tak, żeby programista mógł ją **odtworzyć** i poprawić. Typowe pola:

| Pole | Przykład |
|---|---|
| Identyfikator | BUG-142 (nadaje system) |
| **Tytuł** – krótki i konkretny | „Koszyk: suma nie uwzględnia rabatu przy 2 i więcej produktach” |
| Środowisko i wersja | wersja 1.4.2, Windows 11, Chrome 131 |
| **Kroki do odtworzenia** | 1. Zaloguj się jako `test01`. 2. Dodaj 2 produkty po 50 zł. 3. Wpisz kod `RABAT10`. |
| **Oczekiwany rezultat** | suma 90,00 zł |
| **Rzeczywisty rezultat** | suma 100,00 zł |
| [**Waga**](../slownik.md#waga-i-priorytet) (*severity*) | wysoka |
| [**Priorytet**](../slownik.md#waga-i-priorytet) (*priority*) | wysoki |
| Załączniki | zrzut ekranu, nagranie, log, plik z danymi |
| Zgłaszający, przypisany, status | tester A, programista B, Nowy |

### Waga a priorytet

| | Waga (*severity*) | Priorytet (*priority*) |
|---|---|---|
| Pytanie | **Jak poważny** jest wpływ na system? | **Jak szybko** trzeba poprawić? |
| Kto ustala | zwykle tester | zwykle kierownik projektu / właściciel produktu |
| Przykład: literówka w nazwie firmy na stronie głównej | **niska** | **wysoki** (wizerunek) |
| Przykład: awaria raportu rocznego, używanego raz w roku za 10 miesięcy | **wysoka** | **niski** |

!!! warning "Na egzaminie"
    **Waga = skutek techniczny**, **priorytet = kolejność naprawy** wynikająca z potrzeb biznesu. Te dwie wartości mogą się różnić.

### Zasady dobrego zgłoszenia

- **jeden defekt = jedno zgłoszenie**,
- kroki tak dokładne, żeby **każdy** mógł odtworzyć awarię,
- fakty zamiast opinii, bez ocen autora kodu („program głupio liczy” – ❌),
- przed zgłoszeniem sprawdź, czy ktoś nie zgłosił tego samego (**duplikat**),
- dołącz dowody: zrzut ekranu, log, dane testowe.

### Cykl życia defektu

[**Cykl życia defektu**](../slownik.md#cykl-zycia-defektu) (*defect lifecycle*) to kolejne statusy zgłoszenia. Nazwy różnią się w narzędziach, ale typowy przebieg wygląda tak:

**Nowy → Przypisany → W naprawie → Naprawiony → Do weryfikacji (retest) → Zamknięty.**

Jeśli retest wykaże, że defekt nadal występuje – **Ponownie otwarty**. Zgłoszenie może też zostać **Odrzucone** (to nie defekt, np. działanie zgodne z wymaganiami), oznaczone jako **Duplikat** albo **Odroczone** (poprawka w kolejnej wersji).

### Narzędzia

| Narzędzie | Opis |
|---|---|
| **Jira** (Atlassian) | najpopularniejsze w firmach; zgłoszenia, tablice Scrum i Kanban, raporty |
| **Bugzilla** | darmowe, open source, używane m.in. przez Mozillę |
| **GitHub Issues** / GitLab Issues | zgłoszenia powiązane bezpośrednio z repozytorium i commitami |
| Redmine, MantisBT, Azure Boards | inne popularne systemy |

### Raportowanie po testach

Poza pojedynczymi zgłoszeniami tester raportuje też **zbiorczo**: ile defektów znaleziono, o jakiej wadze, ile poprawiono, ile pozostało otwartych. To część dokumentacji z testów (lekcja 26).

## Przykład

Zgłoszenie w GitHub Issues zapisuje się w Markdownie:

```markdown
### Koszyk: suma nie uwzględnia rabatu przy 2 i więcej produktach

**Wersja / środowisko:** 1.4.2, Windows 11, Chrome 131
**Waga:** wysoka · **Priorytet:** wysoki

**Kroki do odtworzenia**
1. Zaloguj się jako `test01` (hasło w dokumentacji testów).
2. Dodaj do koszyka 2 produkty po 50,00 zł.
3. Wpisz kod rabatowy `RABAT10` i kliknij „Zastosuj”.

**Oczekiwany rezultat:** suma 90,00 zł (rabat 10%).
**Rzeczywisty rezultat:** suma 100,00 zł, komunikat „Kod zastosowany”.

**Uwagi:** dla 1 produktu rabat działa poprawnie.
**Załączniki:** koszyk.png
```

!!! info "Szablon"
    Szablon raportu z błędu do pobrania znajdziesz w dziale [Szablony](../szablony/index.md).

## Schemat

```mermaid
stateDiagram-v2
    accTitle: Cykl życia defektu
    accDescr: Zgłoszenie zaczyna jako Nowy, potem zostaje Przypisane, jest W naprawie, Naprawione i trafia Do weryfikacji. Po udanym reteście zostaje Zamknięte, po nieudanym – Ponownie otwarte i wraca do naprawy. Nowe zgłoszenie może też zostać Odrzucone.
    [*] --> Nowy
    Nowy --> Przypisany
    Nowy --> Odrzucony
    Przypisany --> W_naprawie
    W_naprawie --> Naprawiony
    Naprawiony --> Do_weryfikacji
    Do_weryfikacji --> Zamkniety: retest OK
    Do_weryfikacji --> Ponownie_otwarty: retest nieudany
    Ponownie_otwarty --> W_naprawie
    Zamkniety --> [*]
    Odrzucony --> [*]
```

??? note "Opis tekstowy schematu"
    Nowy → Przypisany → W naprawie → Naprawiony → Do weryfikacji. Jeśli retest się uda – Zamknięty. Jeśli nie – Ponownie otwarty i powrót do naprawy. Nowe zgłoszenie może też zostać Odrzucone.

## Najważniejsze pojęcia

- [raport o defekcie](../slownik.md#raport-o-defekcie) (*defect report*)
- [waga i priorytet](../slownik.md#waga-i-priorytet) (*severity / priority*)
- [cykl życia defektu](../slownik.md#cykl-zycia-defektu) (*defect lifecycle*)
- [system śledzenia defektów](../slownik.md#system-sledzenia-defektow) (*bug tracker*: Jira, Bugzilla)
- [testowanie potwierdzające](../slownik.md#testowanie-potwierdzajace) (*confirmation testing*)
- [awaria](../slownik.md#awaria) (*failure*)

## Na pracowni

Przetestujesz aplikację z celowo wprowadzonymi defektami i każdy z nich zgłosisz w GitHub Issues (lub Jira) według szablonu, a po poprawkach przeprowadzisz retest i zamkniesz zgłoszenia.

## Sprawdź się

<div class="quiz" data-src="../quiz/lekcja-20.json"></div>
