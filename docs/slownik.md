---
hide:
  - toc
---

# Słownik pojęć

Słownik zawiera **128 haseł**. Terminologia jest zgodna z sylabusem ISTQB (w polskim tłumaczeniu), z angielskim odpowiednikiem w nawiasie. Przy każdym haśle są odnośniki do lekcji, w których pojęcie się pojawia.

!!! tip "Fiszki Anki"
    Wszystkie hasła słownika są też dostępne jako talia fiszek do programu [Anki](https://apps.ankiweb.net/) (komputer, AnkiDroid, AnkiMobile). Każde hasło daje dwie karty: *pojęcie → definicja* oraz *definicja → pojęcie*; karty mają etykiety z numerami lekcji.

    [:material-download: Pobierz talię (.apkg)](pliki/slownik-anki.apkg){ .md-button }

    Plik otwórz w Anki (*Plik → Importuj*). Ponowny import nowszej wersji aktualizuje karty i zachowuje postępy nauki.

**Litery:** [A](#litera-a) · [B](#litera-b) · [C](#litera-c) · [D](#litera-d) · [F](#litera-f) · [G](#litera-g) · [H](#litera-h) · [I](#litera-i) · [J](#litera-j) · [K](#litera-k) · [M](#litera-m) · [O](#litera-o) · [P](#litera-p) · [R](#litera-r) · [S](#litera-s) · [Ś](#litera-s1) · [T](#litera-t) · [U](#litera-u) · [W](#litera-w) · [X](#litera-x) · [Z](#litera-z)

## A {#litera-a}

### Analiza statyczna {#analiza-statyczna}
(*static analysis*) Sprawdzanie kodu źródłowego przez narzędzie, bez uruchamiania programu. Wykrywa m.in. nieużywane zmienne, nieosiągalny kod, naruszenia zasad stylu i niektóre luki bezpieczeństwa. Przykłady narzędzi: ostrzeżenia kompilatora, analizatory Roslyn, SonarQube, ESLint, Pylint. → [Lekcja 3](lekcje/lekcja-03.md), [Lekcja 8](lekcje/lekcja-08.md)

### API {#api}
(*application programming interface*) Interfejs programistyczny – zestaw operacji, przez które jeden program korzysta z innego (np. adresy i formaty żądań HTTP usługi sieciowej albo publiczne metody biblioteki). → [Lekcja 16](lekcje/lekcja-16.md), [Lekcja 25](lekcje/lekcja-25.md)

### Asercja {#asercja}
(*assertion*) Instrukcja w teście sprawdzająca, czy warunek jest spełniony, np. `Assert.Equal(oczekiwana, rzeczywista)`. Fałszywa asercja kończy test niepowodzeniem. → [Lekcja 11](lekcje/lekcja-11.md)

### Atrapa {#atrapa}
(*test double*) Obiekt zastępujący w teście prawdziwą zależność (bazę danych, usługę sieciową, zegar). Rodzaje: zaślepka, mock, fake, szpieg. → [Lekcja 13](lekcje/lekcja-13.md)

### Automatyzacja testów {#automatyzacja-testow}
(*test automation*) Wykonywanie testów przez program: skrypt uruchamia testy, porównuje wyniki z oczekiwanymi i tworzy raport. Opłaca się głównie przy testach często powtarzanych, np. regresyjnych. → [Lekcja 14](lekcje/lekcja-14.md), [Lekcja 16](lekcje/lekcja-16.md)

### Awaria {#awaria}
(*failure*) Zaobserwowane niepoprawne działanie programu, np. zły wynik, zawieszenie, komunikat o wyjątku. Najczęściej jest skutkiem wykonania kodu z defektem. → [Lekcja 1](lekcje/lekcja-01.md), [Lekcja 20](lekcje/lekcja-20.md)

## B {#litera-b}

### BDD {#bdd}
(*Behavior-Driven Development*) Podejście, w którym wymagania i kryteria akceptacji zapisuje się jako przykłady zachowania w formacie Given–When–Then (język Gherkin). Scenariusze mogą być uruchamiane jako testy automatyczne (Reqnroll, Cucumber). → [Lekcja 21](lekcje/lekcja-21.md)

### Błąd {#blad}
(*error, mistake*) Pomyłka człowieka, np. źle zrozumiane wymaganie albo nieuwaga przy pisaniu kodu. Błąd wprowadza do produktu defekt. → [Lekcja 1](lekcje/lekcja-01.md)

### Błąd logiczny {#blad-logiczny}
(*logic error*) Błąd, przy którym program kompiluje się i działa, ale daje zły wynik, np. zły wzór lub zły warunek pętli. Wykrywają go tylko testy. → [Lekcja 10](lekcje/lekcja-10.md)

### Błąd składniowy {#blad-skladniowy}
(*syntax error*) Naruszenie reguł zapisu języka programowania (np. brak średnika, niezamknięty nawias). Wykrywa go kompilator lub interpreter przed wykonaniem danej instrukcji. → [Lekcja 10](lekcje/lekcja-10.md)

## C {#litera-c}

### CHANGELOG {#changelog}
(*changelog*) Plik z listą zmian wprowadzonych w kolejnych wersjach programu, pisany dla ludzi, np. w sekcjach Added, Changed, Fixed, Removed (format Keep a Changelog). → [Lekcja 29](lekcje/lekcja-29.md)

### Ciągła integracja {#ciagla-integracja}
(*continuous integration, CI*) Praktyka częstego łączenia zmian z główną gałęzią repozytorium, przy której każda zmiana automatycznie uruchamia kompilację i testy. Pozwala szybko wykrywać defekty. → [Lekcja 14](lekcje/lekcja-14.md), [Lekcja 29](lekcje/lekcja-29.md), [Lekcja 30](lekcje/lekcja-30.md)

### Commit {#commit}
(*commit*) Zapisany w systemie kontroli wersji stan plików wraz z opisem zmiany, autorem i datą. → [Lekcja 29](lekcje/lekcja-29.md)

### Cykl życia defektu {#cykl-zycia-defektu}
(*defect lifecycle*) Kolejne statusy zgłoszenia defektu, np. Nowy → Przypisany → W naprawie → Naprawiony → Do weryfikacji → Zamknięty, z możliwością ponownego otwarcia lub odrzucenia. → [Lekcja 20](lekcje/lekcja-20.md)

### Cykl życia oprogramowania {#cykl-zycia-oprogramowania}
(*software development lifecycle, SDLC*) Kolejne etapy istnienia programu: wymagania, projekt, kodowanie, testy, wdrożenie, utrzymanie i wycofanie. Sposób ułożenia etapów opisuje model cyklu życia (np. kaskadowy, V, zwinny). → [Lekcja 2](lekcje/lekcja-02.md)

## D {#litera-d}

### Dane testowe {#dane-testowe}
(*test data*) Dane przygotowane do wykonania testów. Powinny być sztuczne lub zanonimizowane – nie używa się prawdziwych danych osobowych. → [Lekcja 8](lekcje/lekcja-08.md)

### Debugger {#debugger}
(*debugger*) Narzędzie pozwalające zatrzymać działający program (pułapki), wykonywać go krok po kroku i oglądać wartości zmiennych oraz stos wywołań. → [Lekcja 9](lekcje/lekcja-09.md)

### Debugowanie {#debugowanie}
(*debugging*) Szukanie w kodzie przyczyny awarii, jej analiza i usunięcie defektu. Wykonuje je zwykle programista, często z pomocą debuggera. To nie to samo co testowanie. → [Lekcja 1](lekcje/lekcja-01.md), [Lekcja 9](lekcje/lekcja-09.md), [Lekcja 10](lekcje/lekcja-10.md)

### Defekt {#defekt}
(*defect, bug, fault*) Wada w produkcie pracy – w kodzie, wymaganiach lub dokumentacji – która może spowodować awarię. Potocznie nazywany „bugiem”. → [Lekcja 1](lekcje/lekcja-01.md), [Lekcja 10](lekcje/lekcja-10.md)

### Definicja ukończenia {#definicja-ukonczenia}
(*Definition of Done, DoD*) Uzgodniona w zespole lista warunków, które musi spełnić każde zadanie, aby uznać je za skończone (np. testy przechodzą, kod przejrzany, dokumentacja zaktualizowana). → [Lekcja 30](lekcje/lekcja-30.md)

### Docstring {#docstring}
W Pythonie: napis w potrójnym cudzysłowie na początku modułu, klasy lub funkcji, opisujący ich działanie. Można go odczytać funkcją `help()` i wygenerować z niego dokumentację. → [Lekcja 24](lekcje/lekcja-24.md), [Lekcja 25](lekcje/lekcja-25.md)

### Dokumentacja kodu {#dokumentacja-kodu}
(*code documentation*) Opis budowy programu przeznaczony dla programistów: klasy, metody, parametry, wartości zwracane, wyjątki, architektura. Częściowo generowana z komentarzy dokumentacyjnych. → [Lekcja 25](lekcje/lekcja-25.md), [Lekcja 27](lekcje/lekcja-27.md)

### Dokumentacja wdrożenia {#dokumentacja-wdrozenia}
(*deployment documentation*) Dokument dla administratorów opisujący wymagania systemowe, instalację, konfigurację, weryfikację, plan wycofania i utrzymanie systemu. → [Lekcja 28](lekcje/lekcja-28.md)

### Dostępność {#dostepnosc}
(*accessibility*) Cecha aplikacji, dzięki której mogą z niej korzystać także osoby z niepełnosprawnościami (np. niewidome, słabowidzące, z ograniczoną sprawnością rąk). Wymagania opisuje standard WCAG. → [Lekcja 17](lekcje/lekcja-17.md)

### Dziennik testów {#dziennik-testow}
(*test log*) Chronologiczny zapis wykonania testów: co, kiedy, kto, na jakiej wersji i z jakim wynikiem przetestował. → [Lekcja 26](lekcje/lekcja-26.md)

## F {#litera-f}

### Framework testowy {#framework-testowy}
(*test framework*) Biblioteka i narzędzia do pisania i uruchamiania testów automatycznych, np. xUnit, NUnit, MSTest (C#), pytest (Python), JUnit (Java). → [Lekcja 8](lekcje/lekcja-08.md), [Lekcja 11](lekcje/lekcja-11.md)

## G {#litera-g}

### Generator dokumentacji {#generator-dokumentacji}
(*documentation generator*) Narzędzie tworzące dokumentację (np. stronę HTML) z komentarzy w kodzie: DocFX (C#), Doxygen (wiele języków), Javadoc (Java), Sphinx (Python). → [Lekcja 25](lekcje/lekcja-25.md)

## H {#litera-h}

### Historyjka użytkownika {#historyjka-uzytkownika}
(*user story*) Krótki opis wymagania z perspektywy użytkownika w formie „Jako [kto] chcę [co], aby [po co]”, uzupełniony kryteriami akceptacji. → [Lekcja 21](lekcje/lekcja-21.md)

## I {#litera-i}

### Inspekcja {#inspekcja}
(*inspection*) Najbardziej formalny rodzaj przeglądu: prowadzi go moderator, uczestnicy mają przypisane role, korzysta się z list kontrolnych, a wyniki są mierzone. → [Lekcja 3](lekcje/lekcja-03.md)

### Instrukcja użytkownika {#instrukcja-uzytkownika}
(*user manual*) Dokument dla osób korzystających z programu lub aplikacji: wymagania, instalacja lub logowanie, opis interfejsu, funkcje krok po kroku i rozwiązywanie problemów. → [Lekcja 27](lekcje/lekcja-27.md)

### Interpreter {#interpreter}
(*interpreter*) Program wykonujący kod źródłowy instrukcja po instrukcji w trakcie działania, bez wcześniejszego tłumaczenia całości (np. Python, PHP). → [Lekcja 9](lekcje/lekcja-09.md)

### ISO/IEC 25010 {#iso-iec-25010}
Międzynarodowa norma opisująca model jakości produktu programowego. Wymienia cechy jakości, m.in. przydatność funkcjonalną, wydajność, kompatybilność, użyteczność, niezawodność, bezpieczeństwo, utrzymywalność i przenaszalność. → [Lekcja 1](lekcje/lekcja-01.md)

## J {#litera-j}

### Jakość oprogramowania {#jakosc-oprogramowania}
(*software quality*) Stopień, w jakim program spełnia wymagania oraz potrzeby i oczekiwania użytkowników. → [Lekcja 1](lekcje/lekcja-01.md)

## K {#litera-k}

### Klasy równoważności {#klasy-rownowaznosci}
(*equivalence partitioning*) Technika czarnej skrzynki: dane wejściowe dzieli się na grupy (klasy), które program powinien traktować tak samo, i z każdej klasy wybiera się co najmniej jedną wartość testową. → [Lekcja 3](lekcje/lekcja-03.md), [Lekcja 6](lekcje/lekcja-06.md)

### Komentarz {#komentarz}
(*comment*) Tekst w kodzie źródłowym pomijany przez kompilator lub interpreter, przeznaczony dla ludzi. W C#: `//` i `/* */`, w Pythonie: `#`. → [Lekcja 24](lekcje/lekcja-24.md), [Lekcja 25](lekcje/lekcja-25.md)

### Komentarz dokumentacyjny {#komentarz-dokumentacyjny}
(*documentation comment*) Komentarz opisujący publiczne elementy kodu w ustalonym formacie, z którego można wygenerować dokumentację: w C# `///` z tagami XML, w Javie `/** */` (Javadoc), w Pythonie docstring. → [Lekcja 24](lekcje/lekcja-24.md), [Lekcja 25](lekcje/lekcja-25.md)

### Kompilator {#kompilator}
(*compiler*) Program tłumaczący cały kod źródłowy na kod maszynowy lub pośredni przed uruchomieniem; wykrywa błędy składniowe i zgłasza ostrzeżenia. → [Lekcja 9](lekcje/lekcja-09.md)

### Kontener {#kontener}
(*container*) Lekkie, odizolowane środowisko uruchomieniowe zawierające aplikację z zależnościami i konfiguracją (np. Docker). Pozwala powtarzalnie uruchamiać identyczne środowiska. → [Lekcja 8](lekcje/lekcja-08.md)

### Kontrola jakości {#kontrola-jakosci}
(*quality control, QC*) Działania sprawdzające wytworzony produkt w celu wykrycia defektów, np. testy, przeglądy kodu, inspekcje dokumentów. → [Lekcja 30](lekcje/lekcja-30.md)

### Kryteria akceptacji {#kryteria-akceptacji}
(*acceptance criteria*) Konkretne, sprawdzalne warunki, które musi spełnić funkcja (historyjka), aby klient ją odebrał. Są podstawą testów akceptacyjnych. → [Lekcja 21](lekcje/lekcja-21.md)

### Kryteria wejścia i wyjścia {#kryteria-wejscia-i-wyjscia}
(*entry / exit criteria*) Warunki rozpoczęcia (wejścia) i zakończenia (wyjścia) etapu testów, określone w planie testów, np. „brak otwartych defektów krytycznych”. → [Lekcja 7](lekcje/lekcja-07.md), [Lekcja 26](lekcje/lekcja-26.md)

## M {#litera-m}

### Macierz śledzenia {#macierz-sledzenia}
(*traceability matrix*) Tabela łącząca wymagania z przypadkami testowymi. Pokazuje, czy każde wymaganie ma testy, i które testy dotyczą zmienionego wymagania. → [Lekcja 7](lekcje/lekcja-07.md), [Lekcja 26](lekcje/lekcja-26.md)

### Metodyka zwinna {#metodyka-zwinna}
(*agile*) Podejście do wytwarzania oprogramowania w krótkich iteracjach, ze stałym kontaktem z klientem i gotowością na zmiany. Najpopularniejszy przykład to Scrum. Testowanie odbywa się w każdej iteracji. → [Lekcja 2](lekcje/lekcja-02.md)

### Mock {#mock}
(*mock object*, obiekt pozorny) Atrapa, która poza zwracaniem przygotowanych wartości pozwala sprawdzić, czy i jak została wywołana (np. `Verify` w bibliotece Moq). → [Lekcja 13](lekcje/lekcja-13.md)

### Model kaskadowy {#model-kaskadowy}
(*waterfall model*) Model cyklu życia, w którym etapy następują po sobie, a do poprzedniego etapu się nie wraca. Testowanie odbywa się dopiero po zakończeniu kodowania. → [Lekcja 2](lekcje/lekcja-02.md)

### Model V {#model-v}
(*V-model*) Model cyklu życia, w którym każdemu etapowi tworzenia odpowiada poziom testów: wymaganiom – testy akceptacyjne, specyfikacji systemu – systemowe, architekturze – integracyjne, projektowi modułów – jednostkowe. → [Lekcja 2](lekcje/lekcja-02.md), [Lekcja 4](lekcje/lekcja-04.md)

## O {#litera-o}

### Ocena heurystyczna {#ocena-heurystyczna}
(*heuristic evaluation*) Metoda badania użyteczności, w której eksperci sprawdzają interfejs według listy zasad (heurystyk), np. 10 heurystyk Nielsena. → [Lekcja 17](lekcje/lekcja-17.md)

### Oczekiwany rezultat {#oczekiwany-rezultat}
(*expected result*) Wynik, jaki powinien dać test zgodnie ze specyfikacją; ustala się go przed wykonaniem testu i porównuje z rzeczywistym rezultatem. → [Lekcja 7](lekcje/lekcja-07.md)

### Optymalizacja {#optymalizacja}
(*optimization*) Zmiana programu tak, aby działał szybciej lub zużywał mniej zasobów, przy zachowaniu tych samych wyników. Zaczyna się od pomiaru. → [Lekcja 22](lekcje/lekcja-22.md)

## P {#litera-p}

### Piramida testów {#piramida-testow}
(*test pyramid*) Model pokazujący proporcje testów automatycznych: najwięcej szybkich testów jednostkowych, mniej integracyjnych i najmniej wolnych testów całego systemu przez interfejs. → [Lekcja 4](lekcje/lekcja-04.md), [Lekcja 14](lekcje/lekcja-14.md)

### Plan testów {#plan-testow}
(*test plan*) Dokument opisujący zakres, cele, podejście, zasoby, harmonogram, środowisko, ryzyka oraz kryteria wejścia i wyjścia testów. → [Lekcja 7](lekcje/lekcja-07.md), [Lekcja 26](lekcje/lekcja-26.md)

### Plan wycofania {#plan-wycofania}
(*rollback plan*) Opis sposobu szybkiego powrotu do poprzedniej, działającej wersji systemu, gdy wdrożenie się nie powiedzie. → [Lekcja 28](lekcje/lekcja-28.md)

### Plik konfiguracyjny {#plik-konfiguracyjny}
(*configuration file*) Plik z ustawieniami aplikacji niezależnymi od kodu, np. `appsettings.json` w .NET. Hasła i klucze przechowuje się poza nim (zmienne środowiskowe, menedżer sekretów). → [Lekcja 28](lekcje/lekcja-28.md)

### Pokrycie gałęzi {#pokrycie-galezi}
(*branch coverage*) Odsetek gałęzi (wyników decyzji: true i false w instrukcjach if, pętlach, switch) wykonanych przez testy. 100% pokrycia gałęzi oznacza też 100% pokrycia instrukcji. → [Lekcja 3](lekcje/lekcja-03.md), [Lekcja 12](lekcje/lekcja-12.md)

### Pokrycie instrukcji {#pokrycie-instrukcji}
(*statement coverage*) Odsetek instrukcji kodu wykonanych przez testy. Najsłabsza miara pokrycia kodu. → [Lekcja 3](lekcje/lekcja-03.md), [Lekcja 12](lekcje/lekcja-12.md)

### Pokrycie kodu {#pokrycie-kodu}
(*code coverage*) Procent kodu (instrukcji, gałęzi) wykonanego podczas testów. Niskie pokrycie wskazuje nieprzetestowany kod; wysokie nie gwarantuje dobrych testów. → [Lekcja 12](lekcje/lekcja-12.md)

### Pomoc kontekstowa {#pomoc-kontekstowa}
(*context-sensitive help*) Pomoc dotycząca miejsca, w którym użytkownik jest w danej chwili, np. opis bieżącego okna wyświetlany po naciśnięciu F1. → [Lekcja 27](lekcje/lekcja-27.md)

### Pomoc programu {#pomoc-programu}
(*online help*) Informacje dla użytkownika dostępne wewnątrz programu: pomoc kontekstowa, podpowiedzi, teksty przy polach, samouczek, FAQ, parametr `--help`. → [Lekcja 27](lekcje/lekcja-27.md)

### Pomyłka o jeden {#pomylka-o-jeden}
(*off-by-one error*) Błąd logiczny polegający na wykonaniu pętli lub obliczenia o jeden raz za dużo lub za mało, np. `<=` zamiast `<` w warunku pętli. → [Lekcja 10](lekcje/lekcja-10.md)

### Potok CI/CD {#potok-ci-cd}
(*pipeline*) Zautomatyzowany ciąg kroków uruchamiany po zmianie w repozytorium: pobranie kodu, kompilacja, testy, analiza, ewentualnie wdrożenie (np. GitHub Actions). → [Lekcja 14](lekcje/lekcja-14.md)

### Praca krokowa {#praca-krokowa}
(*stepping*) Wykonywanie programu w debuggerze po jednej instrukcji: Step Over (F10), Step Into (F11), Step Out (Shift+F11) w Visual Studio. → [Lekcja 9](lekcje/lekcja-09.md)

### Profiler {#profiler}
(*profiler*) Narzędzie mierzące działający program: które metody zużywają najwięcej czasu procesora i pamięci. Pomaga znaleźć wąskie gardła. → [Lekcja 18](lekcje/lekcja-18.md), [Lekcja 22](lekcje/lekcja-22.md)

### Prototyp {#prototyp}
(*prototype*) Wczesna, uproszczona wersja interfejsu (od szkicu do klikalnej makiety), służąca do sprawdzenia pomysłu z użytkownikami przed napisaniem kodu. → [Lekcja 16](lekcje/lekcja-16.md), [Lekcja 17](lekcje/lekcja-17.md)

### Przegląd {#przeglad}
(*review*) Testowanie statyczne, w którym ludzie czytają produkt pracy (kod, wymagania, projekt) i szukają defektów. Rodzaje: nieformalny, przejrzenie, techniczny, inspekcja. → [Lekcja 3](lekcje/lekcja-03.md), [Lekcja 30](lekcje/lekcja-30.md)

### Przejścia między stanami {#przejscia-miedzy-stanami}
(*state transition testing*) Technika czarnej skrzynki dla systemów, których zachowanie zależy od stanu i historii zdarzeń (np. blokada konta po 3 błędnych hasłach). Testuje dozwolone i niedozwolone przejścia. → [Lekcja 6](lekcje/lekcja-06.md)

### Przepustowość {#przepustowosc}
(*throughput*) Liczba operacji (np. żądań) obsłużonych przez system w jednostce czasu, np. 350 żądań na sekundę. → [Lekcja 18](lekcje/lekcja-18.md)

### Przyczyna źródłowa {#przyczyna-zrodlowa}
(*root cause*) Pierwotny powód, dla którego doszło do błędu i defektu, np. niejasne wymaganie, presja czasu, brak wiedzy. Jej usunięcie zapobiega podobnym defektom w przyszłości. → [Lekcja 1](lekcje/lekcja-01.md)

### Przypadek testowy {#przypadek-testowy}
(*test case*) Opis pojedynczego testu: identyfikator, warunki wstępne, dane testowe, kroki, oczekiwany rezultat, a po wykonaniu – rzeczywisty rezultat i status. → [Lekcja 5](lekcje/lekcja-05.md), [Lekcja 6](lekcje/lekcja-06.md), [Lekcja 7](lekcje/lekcja-07.md), [Lekcja 11](lekcje/lekcja-11.md)

### Przypadek użycia {#przypadek-uzycia}
(*use case*) Opis interakcji użytkownika (aktora) z systemem prowadzącej do określonego celu, z przebiegiem głównym i alternatywnymi. Podstawa projektowania scenariuszy testowych. → [Lekcja 7](lekcje/lekcja-07.md)

### Pułapka {#pulapka}
(*breakpoint*, punkt przerwania) Miejsce w kodzie, w którym debugger zatrzymuje program (w Visual Studio klawisz F9). Może być warunkowa – zatrzymuje tylko przy spełnionym warunku. → [Lekcja 9](lekcje/lekcja-09.md)

## R {#litera-r}

### Raport o defekcie {#raport-o-defekcie}
(*defect report, bug report*) Zgłoszenie zaobserwowanej awarii: tytuł, środowisko, kroki do odtworzenia, oczekiwany i rzeczywisty rezultat, waga, priorytet, załączniki. → [Lekcja 20](lekcje/lekcja-20.md), [Lekcja 26](lekcje/lekcja-26.md)

### Raport z testów {#raport-z-testow}
(*test report*) Dokument podsumowujący testy: raport z postępu (okresowy) lub raport końcowy z wynikami, miarami, ryzykami i rekomendacją dotyczącą wydania. → [Lekcja 26](lekcje/lekcja-26.md)

### README {#readme}
(*readme file*) Plik (zwykle `README.md`) w głównym folderze repozytorium z opisem projektu, wymaganiami, instrukcją instalacji, uruchomienia i testów. → [Lekcja 29](lekcje/lekcja-29.md)

### Refaktoryzacja {#refaktoryzacja}
(*refactoring*) Poprawianie struktury i czytelności kodu bez zmiany jego zewnętrznego działania, np. zmiana nazw, wydzielenie metody, usunięcie powtórzeń. Wymaga testów. → [Lekcja 12](lekcje/lekcja-12.md), [Lekcja 22](lekcje/lekcja-22.md), [Lekcja 24](lekcje/lekcja-24.md)

## S {#litera-s}

### Scenariusz testowy {#scenariusz-testowy}
(*test scenario*) Ogólny opis sytuacji lub funkcji do przetestowania (np. „rejestracja użytkownika”), który obejmuje zwykle kilka szczegółowych przypadków testowych. → [Lekcja 7](lekcje/lekcja-07.md)

### SQL injection {#sql-injection}
(wstrzyknięcie SQL) Atak polegający na przemyceniu fragmentu polecenia SQL w danych wejściowych, gdy aplikacja skleja zapytanie z tekstem od użytkownika. Ochrona: zapytania parametryzowane. → [Lekcja 19](lekcje/lekcja-19.md)

### Standard kodowania {#standard-kodowania}
(*coding standard*) Uzgodnione w zespole zasady pisania kodu: nazewnictwo (np. PascalCase dla metod w C#), formatowanie, komentarze. Zapisywany np. w pliku `.editorconfig`. → [Lekcja 24](lekcje/lekcja-24.md), [Lekcja 30](lekcje/lekcja-30.md)

### Sterownik {#sterownik}
(*driver*) W testach integracyjnych: kod wywołujący testowany moduł zamiast brakującego modułu wyższego poziomu (integracja wstępująca). → [Lekcja 13](lekcje/lekcja-13.md)

### Stos wywołań {#stos-wywolan}
(*call stack*) Lista aktywnych wywołań metod prowadzących do bieżącego miejsca w programie; widoczna w oknie debuggera i w komunikacie wyjątku. → [Lekcja 9](lekcje/lekcja-09.md)

### System kontroli wersji {#system-kontroli-wersji}
(*version control system*) Narzędzie przechowujące historię zmian plików i ułatwiające pracę zespołową (gałęzie, scalanie). Najpopularniejszy jest Git. → [Lekcja 29](lekcje/lekcja-29.md)

### System śledzenia defektów {#system-sledzenia-defektow}
(*bug tracker, issue tracker*) Narzędzie do zgłaszania defektów i śledzenia ich statusu, np. Jira, Bugzilla, GitHub Issues, Redmine. → [Lekcja 20](lekcje/lekcja-20.md)

### Szkic ekranu {#szkic-ekranu}
(*wireframe*) Prototyp niskiej wierności: schematyczny układ elementów ekranu (prostokąty, etykiety), bez kolorów i grafiki. → [Lekcja 16](lekcje/lekcja-16.md)

## Ś {#litera-s1}

### Środowisko testowe {#srodowisko-testowe}
(*test environment*) Sprzęt, system, oprogramowanie, konfiguracja, sieć i dane potrzebne do wykonania testów. Dla testów systemowych i wydajnościowych powinno przypominać produkcyjne. → [Lekcja 8](lekcje/lekcja-08.md), [Lekcja 28](lekcje/lekcja-28.md)

## T {#litera-t}

### Tablica decyzyjna {#tablica-decyzyjna}
(*decision table*) Technika czarnej skrzynki dla wymagań, w których wynik zależy od kombinacji warunków. Każda kolumna (reguła) to jeden przypadek testowy; przy n warunkach tak/nie – najwyżej 2ⁿ reguł. → [Lekcja 6](lekcje/lekcja-06.md)

### TDD {#tdd}
(*Test-Driven Development*) Programowanie sterowane testami: najpierw test, który nie przechodzi (red), potem najprostszy kod (green), następnie refaktoryzacja – w krótkich cyklach. → [Lekcja 12](lekcje/lekcja-12.md)

### Testowanie {#testowanie}
(*testing*) Proces sprawdzania programu i związanej z nim dokumentacji, aby wykryć defekty, ocenić jakość i upewnić się, że produkt spełnia wymagania. Obejmuje planowanie, projektowanie, wykonanie testów i raportowanie wyników. → [Lekcja 1](lekcje/lekcja-01.md)

### Testowanie białoskrzynkowe {#testowanie-bialoskrzynkowe}
(*white-box testing*) Testowanie oparte na wewnętrznej strukturze programu. Tester zna kod i projektuje testy tak, aby wykonały określone instrukcje lub gałęzie. → [Lekcja 3](lekcje/lekcja-03.md)

### Testowanie czarnoskrzynkowe {#testowanie-czarnoskrzynkowe}
(*black-box testing*) Testowanie oparte na specyfikacji, bez znajomości kodu. Techniki: klasy równoważności, wartości brzegowe, tablice decyzyjne, przejścia między stanami. → [Lekcja 3](lekcje/lekcja-03.md), [Lekcja 6](lekcje/lekcja-06.md)

### Testowanie dynamiczne {#testowanie-dynamiczne}
(*dynamic testing*) Testowanie, które wymaga uruchomienia programu, np. testy jednostkowe, systemowe, wydajnościowe. → [Lekcja 3](lekcje/lekcja-03.md)

### Testowanie eksploracyjne {#testowanie-eksploracyjne}
(*exploratory testing*) Technika oparta na doświadczeniu: tester równocześnie poznaje aplikację, projektuje i wykonuje testy, bez szczegółowego scenariusza przygotowanego wcześniej. → [Lekcja 3](lekcje/lekcja-03.md)

### Testowanie potwierdzające {#testowanie-potwierdzajace}
(*confirmation testing*, potocznie *retest*) Ponowne wykonanie testu, który wcześniej wykazał awarię, aby sprawdzić, czy poprawka usunęła defekt. → [Lekcja 2](lekcje/lekcja-02.md), [Lekcja 20](lekcje/lekcja-20.md)

### Testowanie regresyjne {#testowanie-regresyjne}
(*regression testing*) Testowanie po zmianie w programie, które sprawdza, czy zmiana nie zepsuła funkcji działających wcześniej. Zwykle automatyzowane. → [Lekcja 2](lekcje/lekcja-02.md), [Lekcja 5](lekcje/lekcja-05.md), [Lekcja 12](lekcje/lekcja-12.md), [Lekcja 14](lekcje/lekcja-14.md), [Lekcja 22](lekcje/lekcja-22.md)

### Testowanie statyczne {#testowanie-statyczne}
(*static testing*) Testowanie bez uruchamiania programu: przeglądy i analiza statyczna. Można je stosować do kodu, wymagań i dokumentacji. → [Lekcja 3](lekcje/lekcja-03.md)

### Testowanie szaroskrzynkowe {#testowanie-szaroskrzynkowe}
(*grey-box testing*) Testowanie przez interfejs programu, przy częściowej znajomości jego budowy, np. struktury bazy danych lub API. → [Lekcja 3](lekcje/lekcja-03.md)

### Testy akceptacyjne {#testy-akceptacyjne}
(*acceptance testing*) Poziom testów, na którym klient lub użytkownicy sprawdzają, czy system spełnia ich potrzeby i może zostać odebrany. Odmiany: UAT, operacyjne, kontraktowe, regulacyjne, alfa i beta. → [Lekcja 4](lekcje/lekcja-04.md), [Lekcja 8](lekcje/lekcja-08.md), [Lekcja 21](lekcje/lekcja-21.md)

### Testy alfa i beta {#testy-alfa-i-beta}
(*alpha / beta testing*) Odmiany testów akceptacyjnych: alfa – w siedzibie producenta, z udziałem użytkowników; beta – u użytkowników, w ich własnym środowisku. → [Lekcja 4](lekcje/lekcja-04.md), [Lekcja 21](lekcje/lekcja-21.md)

### Testy bezpieczeństwa {#testy-bezpieczenstwa}
(*security testing*) Testy niefunkcjonalne sprawdzające ochronę danych i funkcji przed nieuprawnionym dostępem: uwierzytelnianie, autoryzację, odporność na ataki (np. SQL injection, XSS). → [Lekcja 19](lekcje/lekcja-19.md)

### Testy funkcjonalne {#testy-funkcjonalne}
(*functional testing*) Testy sprawdzające, czy system wykonuje swoje funkcje zgodnie ze specyfikacją – co system robi. → [Lekcja 5](lekcje/lekcja-05.md)

### Testy integracyjne {#testy-integracyjne}
(*integration testing*) Poziom testów sprawdzający współpracę i interfejsy między modułami lub systemami. Strategie: wielki wybuch, zstępująca, wstępująca. → [Lekcja 4](lekcje/lekcja-04.md), [Lekcja 13](lekcje/lekcja-13.md)

### Testy interfejsu {#testy-interfejsu}
(*GUI / API testing*) Testy graficznego interfejsu użytkownika (formularze, przyciski, komunikaty, nawigacja) lub interfejsu programistycznego API (żądania, odpowiedzi, kody statusu). → [Lekcja 16](lekcje/lekcja-16.md)

### Testy jednostkowe {#testy-jednostkowe}
(*unit testing, component testing*) Poziom testów sprawdzający pojedyncze moduły (metody, klasy) w izolacji. Zwykle automatyczne, pisane przez programistów, np. w xUnit. → [Lekcja 4](lekcje/lekcja-04.md), [Lekcja 11](lekcje/lekcja-11.md)

### Testy niefunkcjonalne {#testy-niefunkcjonalne}
(*non-functional testing*) Testy sprawdzające, jak dobrze działa system: użyteczność, wydajność, obciążenie, zgodność, bezpieczeństwo i inne cechy jakości. → [Lekcja 5](lekcje/lekcja-05.md), [Lekcja 17](lekcje/lekcja-17.md), [Lekcja 18](lekcje/lekcja-18.md)

### Testy obciążeniowe {#testy-obciazeniowe}
(*load testing*) Testy wydajnościowe przy ruchu rosnącym do przewidywanego maksimum z wymagań (np. 2000 użytkowników). → [Lekcja 18](lekcje/lekcja-18.md)

### Testy penetracyjne {#testy-penetracyjne}
(*penetration testing*) Kontrolowany atak na system przeprowadzany przez specjalistów za zgodą właściciela w celu znalezienia luk bezpieczeństwa. → [Lekcja 19](lekcje/lekcja-19.md)

### Testy przeciążeniowe {#testy-przeciazeniowe}
(*stress testing*) Testy przy ruchu przekraczającym przewidywane maksimum, pokazujące punkt załamania systemu i sposób odzyskiwania sprawności. → [Lekcja 18](lekcje/lekcja-18.md)

### Testy systemowe {#testy-systemowe}
(*system testing*) Poziom testów sprawdzający cały, zintegrowany system pod kątem zgodności ze specyfikacją wymagań, w środowisku zbliżonym do produkcyjnego. → [Lekcja 4](lekcje/lekcja-04.md)

### Testy wydajnościowe {#testy-wydajnosciowe}
(*performance testing*) Testy mierzące czas odpowiedzi, przepustowość i zużycie zasobów systemu. Odmiany: obciążeniowe, przeciążeniowe, skokowe, długotrwałe, skalowalności. → [Lekcja 18](lekcje/lekcja-18.md)

### Testy zgodności {#testy-zgodnosci}
(*compatibility testing*) Testy sprawdzające działanie aplikacji w różnych przeglądarkach, systemach, na różnych urządzeniach oraz współdziałanie z innymi systemami. → [Lekcja 19](lekcje/lekcja-19.md)

### Test dymny {#test-dymny}
(*smoke test*) Krótki zestaw testów sprawdzający, czy najważniejsze funkcje nowej wersji w ogóle działają, zanim zacznie się dokładne testowanie (także po wdrożeniu). → [Lekcja 5](lekcje/lekcja-05.md), [Lekcja 14](lekcje/lekcja-14.md), [Lekcja 28](lekcje/lekcja-28.md)

## U {#litera-u}

### Uwierzytelnianie i autoryzacja {#uwierzytelnianie-i-autoryzacja}
(*authentication / authorization*) Uwierzytelnianie potwierdza tożsamość użytkownika („kim jesteś?”, np. logowanie). Autoryzacja sprawdza uprawnienia („co ci wolno?”). → [Lekcja 19](lekcje/lekcja-19.md)

### Użyteczność {#uzytecznosc}
(*usability*) Stopień, w jakim użytkownicy mogą osiągnąć swoje cele skutecznie, wydajnie i z satysfakcją (ISO 9241-11). Badana testami z użytkownikami i oceną heurystyczną. → [Lekcja 16](lekcje/lekcja-16.md), [Lekcja 17](lekcje/lekcja-17.md), [Lekcja 27](lekcje/lekcja-27.md)

## W {#litera-w}

### Waga i priorytet {#waga-i-priorytet}
(*severity / priority*) Waga defektu opisuje jego wpływ na działanie systemu, a priorytet – jak pilnie trzeba go naprawić. Mogą się różnić (np. literówka na stronie głównej: niska waga, wysoki priorytet). → [Lekcja 20](lekcje/lekcja-20.md)

### Walidacja {#walidacja}
(*validation*) Sprawdzenie, czy produkt spełnia rzeczywiste potrzeby użytkownika i nadaje się do zamierzonego użycia. Odpowiada na pytanie: „Czy budujemy właściwy produkt?”. → [Lekcja 2](lekcje/lekcja-02.md), [Lekcja 21](lekcje/lekcja-21.md)

### Wartości brzegowe {#wartosci-brzegowe}
(*boundary value analysis*) Technika czarnej skrzynki: testuje się wartości na granicach klas równoważności (np. 49 i 50 dla progu „od 50”), bo na granicach programiści najczęściej się mylą. → [Lekcja 3](lekcje/lekcja-03.md), [Lekcja 6](lekcje/lekcja-06.md)

### WCAG {#wcag}
(*Web Content Accessibility Guidelines*) Międzynarodowe wytyczne dostępności treści cyfrowych. Poziom AA wymaga m.in. kontrastu tekstu co najmniej 4,5 : 1, tekstów alternatywnych i obsługi klawiaturą. → [Lekcja 17](lekcje/lekcja-17.md)

### Wdrożenie {#wdrozenie}
(*deployment*) Przeniesienie gotowej wersji programu do środowiska produkcyjnego i udostępnienie jej użytkownikom. → [Lekcja 28](lekcje/lekcja-28.md)

### Wersjonowanie semantyczne {#wersjonowanie-semantyczne}
(*Semantic Versioning, SemVer*) Numeracja wersji MAJOR.MINOR.PATCH: MAJOR – zmiany niezgodne wstecz, MINOR – nowe funkcje zgodne wstecz, PATCH – poprawki defektów. → [Lekcja 29](lekcje/lekcja-29.md)

### Weryfikacja {#weryfikacja}
(*verification*) Sprawdzenie, czy produkt jest zgodny ze specyfikacją i projektem. Odpowiada na pytanie: „Czy budujemy produkt poprawnie?”. → [Lekcja 2](lekcje/lekcja-02.md)

### Wstrzykiwanie zależności {#wstrzykiwanie-zaleznosci}
(*dependency injection*) Przekazywanie klasie jej zależności z zewnątrz (zwykle przez konstruktor, jako interfejs) zamiast tworzenia ich wewnątrz. Umożliwia podmianę zależności na atrapy w testach. → [Lekcja 13](lekcje/lekcja-13.md)

### Wyjątek {#wyjatek}
(*exception*) Obiekt sygnalizujący błąd wykonania programu, np. `NullReferenceException`, `IndexOutOfRangeException`. Obsługiwany blokiem `try`–`catch`–`finally`. → [Lekcja 10](lekcje/lekcja-10.md), [Lekcja 11](lekcje/lekcja-11.md)

### Wymaganie {#wymaganie}
(*requirement*) Opis tego, co system ma robić (wymaganie funkcjonalne) lub jaki ma być (wymaganie niefunkcjonalne, np. czas odpowiedzi). Powinno być jednoznaczne i testowalne. → [Lekcja 5](lekcje/lekcja-05.md)

### Wzorzec AAA {#wzorzec-aaa}
(*Arrange–Act–Assert*) Układ testu jednostkowego: przygotuj dane (Arrange), wywołaj testowaną metodę (Act), sprawdź wynik asercją (Assert). → [Lekcja 11](lekcje/lekcja-11.md)

## X {#litera-x}

### XSS {#xss}
(*cross-site scripting*) Atak polegający na wstrzyknięciu skryptu (np. w komentarzu), który wykonuje się w przeglądarkach innych użytkowników. Ochrona: kodowanie wyświetlanych danych. → [Lekcja 19](lekcje/lekcja-19.md)

## Z {#litera-z}

### Zapach kodu {#zapach-kodu}
(*code smell*) Cecha kodu sygnalizująca potrzebę refaktoryzacji, np. zbyt długa metoda, powielony kod, magiczne liczby, nic niemówiące nazwy. → [Lekcja 22](lekcje/lekcja-22.md)

### Zapewnienie jakości {#zapewnienie-jakosci}
(*quality assurance, QA*) Działania skierowane na proces wytwarzania, które mają zapobiegać defektom: standardy, szkolenia, szablony, przeglądy procesu, ciągła integracja. → [Lekcja 30](lekcje/lekcja-30.md)

### Zaślepka {#zaslepka}
(*stub*) Atrapa zastępująca moduł wywoływany przez testowany kod i zwracająca z góry przygotowane dane (np. stały kurs waluty). → [Lekcja 13](lekcje/lekcja-13.md)

### Zgadywanie błędów {#zgadywanie-bledow}
(*error guessing*) Technika oparta na doświadczeniu: tester przewiduje typowe pomyłki programistów (puste pole, zero, wartość ujemna, bardzo długi tekst) i projektuje testy, które je wykryją. → [Lekcja 3](lekcje/lekcja-03.md)

### Złożoność obliczeniowa {#zlozonosc-obliczeniowa}
(*computational complexity*) Opis, jak rośnie czas działania (lub zużycie pamięci) algorytmu wraz z rozmiarem danych n, np. O(1), O(log n), O(n), O(n²). → [Lekcja 22](lekcje/lekcja-22.md)
