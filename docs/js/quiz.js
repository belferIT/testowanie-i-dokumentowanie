/*
 * quiz.js – quizy do kursu „Testowanie i dokumentowanie aplikacji”.
 * Czysty JavaScript, bez frameworków. Działa po załadowaniu strony także bez sieci.
 *
 * Tryby (atrybut data-mode na elemencie .quiz):
 *
 *   lesson (domyślny) – pytania z lekcji, natychmiastowa informacja i wyjaśnienie
 *     <div class="quiz" data-src="../quiz/lekcja-05.json"></div>
 *
 *   test – sprawdzian lub egzamin próbny: losowanie, licznik czasu, wynik na końcu
 *     <div class="quiz" data-mode="test" data-index="../quiz/index.json"
 *          data-lekcje="1-14" data-count="20" data-time="20" data-pass="50"></div>
 *     (zamiast data-index można podać data-src="a.json,b.json")
 *
 *   bank – wszystkie pytania z filtrem po lekcji
 *     <div class="quiz" data-mode="bank" data-index="../quiz/index.json"></div>
 *
 * Format pytania w pliku JSON (tablica obiektów):
 *   { "id": "L01-01", "lekcja": 1, "kryterium": "INF.04.8.1.3",
 *     "pytanie": "…", "odpowiedzi": ["…","…","…","…"], "poprawna": 0,
 *     "wyjasnienie": "…" }
 * W pytaniu i odpowiedziach można użyć `kodu w linii` oraz bloków ```kodu```.
 */
(function () {
  "use strict";

  var LITERY = ["A", "B", "C", "D"];
  var PREFIKS = "tida:";

  /* ---------- localStorage (bezpiecznie) ---------- */
  var schowek = {
    czytaj: function (klucz) {
      try {
        var v = window.localStorage.getItem(PREFIKS + klucz);
        return v ? JSON.parse(v) : null;
      } catch (e) {
        return null;
      }
    },
    zapisz: function (klucz, wartosc) {
      try {
        window.localStorage.setItem(PREFIKS + klucz, JSON.stringify(wartosc));
      } catch (e) {
        /* tryb prywatny, brak miejsca – pomijamy */
      }
    }
  };

  /* ---------- narzędzia ---------- */
  function el(tag, klasa, tekst) {
    var e = document.createElement(tag);
    if (klasa) e.className = klasa;
    if (tekst !== undefined) e.textContent = tekst;
    return e;
  }

  function escapeHtml(s) {
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  /* Minimalny Markdown: bloki ``` ``` oraz `kod w linii`. */
  function formatuj(tekst) {
    var czesci = String(tekst).split("```");
    var html = "";
    for (var i = 0; i < czesci.length; i++) {
      if (i % 2 === 1) {
        var kod = czesci[i].replace(/^[a-zA-Z#+]*\n/, "");
        html += '<pre class="quiz__kod"><code>' + escapeHtml(kod.replace(/\n$/, "")) + "</code></pre>";
      } else {
        html += escapeHtml(czesci[i])
          .replace(/`([^`]+)`/g, "<code>$1</code>")
          .replace(/\n/g, "<br>");
      }
    }
    return html;
  }

  function tasuj(tab) {
    var a = tab.slice();
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = a[i];
      a[i] = a[j];
      a[j] = t;
    }
    return a;
  }

  function adres(wzgledny, baza) {
    return new URL(wzgledny, baza || document.baseURI).href;
  }

  function pobierzJson(url) {
    return fetch(url, { cache: "no-cache" }).then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status + " – " + url);
      return r.json();
    });
  }

  /* Zakres lekcji: "1-14", "16-22", "1,2,5", "*" */
  function wZakresie(nr, zakres) {
    if (!zakres || zakres === "*") return true;
    return zakres.split(",").some(function (cz) {
      var p = cz.trim().split("-");
      if (p.length === 2) return nr >= +p[0] && nr <= +p[1];
      return nr === +p[0];
    });
  }

  function poprawnePytanie(p) {
    return (
      p &&
      typeof p.pytanie === "string" &&
      Array.isArray(p.odpowiedzi) &&
      p.odpowiedzi.length === 4 &&
      typeof p.poprawna === "number" &&
      p.poprawna >= 0 &&
      p.poprawna < 4
    );
  }

  /* Wczytuje pytania z data-src (lista plików) albo data-index (+ data-lekcje). */
  function wczytajPytania(kontener) {
    var src = kontener.getAttribute("data-src");
    var indeks = kontener.getAttribute("data-index");
    var zakres = kontener.getAttribute("data-lekcje");
    var listaPlikow;

    if (src) {
      listaPlikow = Promise.resolve(
        src.split(",").map(function (s) {
          return { url: adres(s.trim()) };
        })
      );
    } else if (indeks) {
      var urlIndeksu = adres(indeks);
      listaPlikow = pobierzJson(urlIndeksu).then(function (dane) {
        return (dane.pliki || [])
          .filter(function (p) {
            return wZakresie(p.lekcja, zakres);
          })
          .map(function (p) {
            return { url: adres(p.plik, urlIndeksu), lekcja: p.lekcja, temat: p.temat };
          });
      });
    } else {
      return Promise.reject(new Error("Brak atrybutu data-src lub data-index."));
    }

    return listaPlikow.then(function (pliki) {
      return Promise.all(
        pliki.map(function (p) {
          // Brakujący plik (lekcja w przygotowaniu) nie psuje całego testu.
          return pobierzJson(p.url).catch(function () {
            return [];
          });
        })
      ).then(function (wyniki) {
        var wszystkie = [];
        wyniki.forEach(function (lista) {
          (Array.isArray(lista) ? lista : []).forEach(function (p) {
            if (poprawnePytanie(p)) wszystkie.push(p);
          });
        });
        return { pytania: wszystkie, pliki: pliki };
      });
    });
  }

  /* ---------- pojedyncze pytanie ---------- */
  /*
   * opcje.natychmiast – po kliknięciu od razu pokaż ocenę i wyjaśnienie
   * opcje.tasujOdpowiedzi – losowa kolejność odpowiedzi
   * opcje.poWyborze(nrPytania, czyDobrze)
   */
  function zbudujPytanie(p, nr, opcje) {
    var kolejnosc = [0, 1, 2, 3];
    if (opcje.tasujOdpowiedzi) kolejnosc = tasuj(kolejnosc);

    var art = el("article", "quiz__pytanie");
    art.setAttribute("aria-labelledby", "q-" + opcje.prefiks + "-" + nr);

    var naglowek = el("p", "quiz__tresc");
    naglowek.id = "q-" + opcje.prefiks + "-" + nr;
    naglowek.innerHTML =
      '<span class="quiz__nr">' + (nr + 1) + ".</span> " + formatuj(p.pytanie);
    art.appendChild(naglowek);

    if (opcje.pokazLekcje && p.lekcja) {
      var meta = el("p", "quiz__meta", "Lekcja " + p.lekcja + (p.kryterium ? " · " + p.kryterium : ""));
      art.appendChild(meta);
    }

    var lista = el("div", "quiz__odpowiedzi");
    lista.setAttribute("role", "group");
    lista.setAttribute("aria-label", "Odpowiedzi do pytania " + (nr + 1));

    var info = el("div", "quiz__info");
    info.setAttribute("aria-live", "polite");

    var przyciski = [];
    var stan = { wybrana: null, zablokowane: false };

    kolejnosc.forEach(function (idxOryg, pozycja) {
      var b = el("button", "quiz__odp");
      b.type = "button";
      b.setAttribute("data-idx", idxOryg);
      b.setAttribute("aria-pressed", "false");
      b.innerHTML =
        '<span class="quiz__litera" aria-hidden="true">' +
        LITERY[pozycja] +
        "</span><span class=\"quiz__tekst\">" +
        formatuj(p.odpowiedzi[idxOryg]) +
        "</span>";
      b.setAttribute("aria-label", LITERY[pozycja] + ". " + p.odpowiedzi[idxOryg]);
      b.addEventListener("click", function () {
        if (stan.zablokowane) return;
        stan.wybrana = idxOryg;
        przyciski.forEach(function (x) {
          x.classList.remove("is-wybrana");
          x.setAttribute("aria-pressed", "false");
        });
        b.classList.add("is-wybrana");
        b.setAttribute("aria-pressed", "true");
        if (opcje.natychmiast) {
          ocen();
        }
        if (opcje.poWyborze) opcje.poWyborze(nr, idxOryg === p.poprawna);
      });
      przyciski.push(b);
      lista.appendChild(b);
    });

    art.appendChild(lista);
    art.appendChild(info);

    function ocen() {
      stan.zablokowane = true;
      var dobrze = stan.wybrana === p.poprawna;
      przyciski.forEach(function (x) {
        x.disabled = true;
        var idx = +x.getAttribute("data-idx");
        if (idx === p.poprawna) x.classList.add("is-poprawna");
        else if (idx === stan.wybrana) x.classList.add("is-bledna");
      });
      art.classList.add(dobrze ? "is-dobrze" : stan.wybrana === null ? "is-brak" : "is-zle");
      var werdykt = el(
        "p",
        "quiz__werdykt",
        dobrze ? "✔ Dobrze!" : stan.wybrana === null ? "– Brak odpowiedzi." : "✘ Źle."
      );
      info.innerHTML = "";
      info.appendChild(werdykt);
      if (p.wyjasnienie) {
        var w = el("p", "quiz__wyjasnienie");
        w.innerHTML = formatuj(p.wyjasnienie);
        info.appendChild(w);
      }
      return dobrze;
    }

    return {
      element: art,
      ocen: ocen,
      stan: stan,
      dobrze: function () {
        return stan.wybrana === p.poprawna;
      }
    };
  }

  /* ---------- tryb: lekcja ---------- */
  function trybLekcja(kontener, pytania, kluczZapisu) {
    var prefiks = "l" + Math.random().toString(36).slice(2, 7);
    var odpowiedziane = 0;
    var dobre = 0;
    var wynikEl = el("div", "quiz__wynik");
    wynikEl.setAttribute("aria-live", "polite");

    var poprzedni = schowek.czytaj(kluczZapisu);
    var naglowek = el("div", "quiz__pasek");
    naglowek.appendChild(el("span", "", "Pytań: " + pytania.length));
    if (poprzedni && typeof poprzedni.najlepszy === "number") {
      naglowek.appendChild(el("span", "quiz__poprzedni", "Twój najlepszy wynik: " + poprzedni.najlepszy + "%"));
    }
    kontener.appendChild(naglowek);

    pytania.forEach(function (p, i) {
      var q = zbudujPytanie(p, i, {
        prefiks: prefiks,
        natychmiast: true,
        poWyborze: function (_nr, czyDobrze) {
          odpowiedziane++;
          if (czyDobrze) dobre++;
          if (odpowiedziane === pytania.length) koniec();
        }
      });
      kontener.appendChild(q.element);
    });

    var reset = el("button", "md-button quiz__reset", "Rozwiąż jeszcze raz");
    reset.type = "button";
    reset.addEventListener("click", function () {
      kontener.innerHTML = "";
      trybLekcja(kontener, pytania, kluczZapisu);
      kontener.scrollIntoView({ behavior: "smooth", block: "start" });
    });

    kontener.appendChild(wynikEl);
    kontener.appendChild(reset);

    function koniec() {
      var proc = Math.round((dobre / pytania.length) * 100);
      wynikEl.innerHTML = "";
      wynikEl.appendChild(
        el("p", "quiz__wynik-tekst", "Wynik: " + dobre + " / " + pytania.length + " (" + proc + "%)")
      );
      wynikEl.appendChild(
        el(
          "p",
          "",
          proc >= 50
            ? "Próg egzaminacyjny (50%) osiągnięty. " + (proc < 80 ? "Przejrzyj wyjaśnienia błędnych odpowiedzi." : "Świetnie!")
            : "Poniżej progu 50%. Wróć do teorii i spróbuj ponownie."
        )
      );
      var stary = schowek.czytaj(kluczZapisu) || {};
      schowek.zapisz(kluczZapisu, {
        najlepszy: Math.max(proc, stary.najlepszy || 0),
        ostatni: proc,
        data: new Date().toISOString()
      });
    }
  }

  /* ---------- tryb: test (sprawdzian / egzamin próbny) ---------- */
  function trybTest(kontener, wszystkie, kluczZapisu) {
    var ile = parseInt(kontener.getAttribute("data-count") || "20", 10);
    var minuty = parseFloat(kontener.getAttribute("data-time") || "20");
    var prog = parseFloat(kontener.getAttribute("data-pass") || "50");
    var tytul = kontener.getAttribute("data-title") || "Test";
    ile = Math.min(ile, wszystkie.length);

    var historia = schowek.czytaj(kluczZapisu) || [];

    var start = el("div", "quiz__start");
    start.appendChild(el("p", "quiz__start-tytul", tytul));
    var opis = el("ul", "quiz__start-lista");
    [
      "Liczba pytań: " + ile + " (losowane z puli " + wszystkie.length + ")",
      "Czas: " + minuty + " min",
      "Próg zaliczenia: " + prog + "%",
      "Wynik i wyjaśnienia zobaczysz po zakończeniu."
    ].forEach(function (t) {
      opis.appendChild(el("li", "", t));
    });
    start.appendChild(opis);
    if (wszystkie.length < ile || ile === 0) {
      start.appendChild(el("p", "quiz__uwaga", "Brak pytań w wybranym zakresie."));
    }
    if (historia.length) {
      var ost = historia[historia.length - 1];
      start.appendChild(
        el("p", "quiz__poprzedni", "Ostatnie podejście: " + ost.wynik + "% (" + new Date(ost.data).toLocaleDateString("pl-PL") + ")")
      );
    }
    var btnStart = el("button", "md-button md-button--primary", "Rozpocznij");
    btnStart.type = "button";
    btnStart.disabled = ile === 0;
    start.appendChild(btnStart);
    kontener.appendChild(start);

    btnStart.addEventListener("click", function () {
      kontener.innerHTML = "";
      uruchom();
    });

    function uruchom() {
      var wylosowane = tasuj(wszystkie).slice(0, ile);
      var prefiks = "t" + Math.random().toString(36).slice(2, 7);
      var zakonczony = false;
      var odpowiedziane = 0;

      var pasek = el("div", "quiz__pasek quiz__pasek--sticky");
      var zegar = el("span", "quiz__zegar");
      zegar.setAttribute("role", "timer");
      zegar.setAttribute("aria-live", "off");
      var licznik = el("span", "quiz__licznik", "Odpowiedzi: 0 / " + ile);
      pasek.appendChild(zegar);
      pasek.appendChild(licznik);
      kontener.appendChild(pasek);

      var obiekty = wylosowane.map(function (p, i) {
        var q = zbudujPytanie(p, i, {
          prefiks: prefiks,
          natychmiast: false,
          tasujOdpowiedzi: true,
          pokazLekcje: false,
          poWyborze: function () {
            odpowiedziane = obiekty.filter(function (o) {
              return o.stan.wybrana !== null;
            }).length;
            licznik.textContent = "Odpowiedzi: " + odpowiedziane + " / " + ile;
          }
        });
        kontener.appendChild(q.element);
        return q;
      });

      var btnKoniec = el("button", "md-button md-button--primary quiz__zakoncz", "Zakończ i sprawdź");
      btnKoniec.type = "button";
      kontener.appendChild(btnKoniec);
      var wynikEl = el("div", "quiz__wynik");
      wynikEl.setAttribute("aria-live", "polite");
      kontener.appendChild(wynikEl);

      var koniecCzasu = Date.now() + minuty * 60 * 1000;
      function tik() {
        var zostalo = Math.max(0, Math.round((koniecCzasu - Date.now()) / 1000));
        var m = Math.floor(zostalo / 60);
        var s = zostalo % 60;
        zegar.textContent = "⏱ " + m + ":" + (s < 10 ? "0" : "") + s;
        zegar.classList.toggle("is-malo", zostalo <= 60);
        if (zostalo === 0) zakoncz(true);
      }
      tik();
      var interwal = window.setInterval(tik, 1000);

      // Bez okien dialogowych: przy brakach pierwsze kliknięcie tylko ostrzega.
      var ostrzezono = false;
      btnKoniec.addEventListener("click", function () {
        var brak = ile - odpowiedziane;
        if (brak > 0 && !ostrzezono) {
          ostrzezono = true;
          btnKoniec.textContent = "Bez odpowiedzi: " + brak + ". Kliknij ponownie, aby zakończyć";
          return;
        }
        zakoncz(false);
      });

      function zakoncz(czas) {
        if (zakonczony) return;
        zakonczony = true;
        window.clearInterval(interwal);
        btnKoniec.remove();
        zegar.textContent = "Test zakończony";
        var dobre = 0;
        obiekty.forEach(function (o) {
          if (o.ocen()) dobre++;
        });
        var proc = Math.round((dobre / ile) * 100);
        var zdany = proc >= prog;
        wynikEl.innerHTML = "";
        wynikEl.classList.add(zdany ? "is-zdany" : "is-niezdany");
        if (czas) wynikEl.appendChild(el("p", "", "Czas minął – test zakończony automatycznie."));
        wynikEl.appendChild(el("p", "quiz__wynik-tekst", "Wynik: " + dobre + " / " + ile + " (" + proc + "%)"));
        wynikEl.appendChild(
          el("p", "", zdany ? "✔ Próg " + prog + "% osiągnięty." : "✘ Próg " + prog + "% nieosiągnięty.")
        );
        wynikEl.appendChild(el("p", "", "Przewiń w górę, aby zobaczyć wyjaśnienia do każdego pytania."));
        var nowy = el("button", "md-button", "Nowe losowanie");
        nowy.type = "button";
        nowy.addEventListener("click", function () {
          kontener.innerHTML = "";
          trybTest(kontener, wszystkie, kluczZapisu);
          kontener.scrollIntoView({ behavior: "smooth", block: "start" });
        });
        wynikEl.appendChild(nowy);
        // Wynik przenosimy na górę, żeby był widoczny od razu.
        kontener.insertBefore(wynikEl, pasek.nextSibling);
        wynikEl.scrollIntoView({ behavior: "smooth", block: "center" });

        historia.push({ wynik: proc, data: new Date().toISOString() });
        schowek.zapisz(kluczZapisu, historia.slice(-20));
      }
    }
  }

  /* ---------- tryb: bank pytań ---------- */
  function trybBank(kontener, dane) {
    var wszystkie = dane.pytania;
    var lekcje = {};
    dane.pliki.forEach(function (p) {
      if (p.lekcja) lekcje[p.lekcja] = p.temat || "";
    });

    var pasek = el("div", "quiz__filtr");
    var label = el("label", "", "Lekcja: ");
    var select = el("select", "quiz__select");
    select.id = "quiz-filtr-" + Math.random().toString(36).slice(2, 7);
    label.setAttribute("for", select.id);
    var optAll = el("option", "", "Wszystkie (" + wszystkie.length + ")");
    optAll.value = "*";
    select.appendChild(optAll);
    Object.keys(lekcje)
      .map(Number)
      .sort(function (a, b) {
        return a - b;
      })
      .forEach(function (nr) {
        var n = wszystkie.filter(function (p) {
          return p.lekcja === nr;
        }).length;
        if (!n) return;
        var o = el("option", "", nr + ". " + lekcje[nr] + " (" + n + ")");
        o.value = String(nr);
        select.appendChild(o);
      });
    pasek.appendChild(label);
    pasek.appendChild(select);
    kontener.appendChild(pasek);

    var lista = el("div", "quiz__bank");
    kontener.appendChild(lista);

    function pokaz() {
      lista.innerHTML = "";
      var v = select.value;
      var wybrane = wszystkie.filter(function (p) {
        return v === "*" || String(p.lekcja) === v;
      });
      var prefiks = "b" + Math.random().toString(36).slice(2, 7);
      wybrane.forEach(function (p, i) {
        var q = zbudujPytanie(p, i, { prefiks: prefiks, natychmiast: true, pokazLekcje: true });
        lista.appendChild(q.element);
      });
    }
    select.addEventListener("change", pokaz);
    pokaz();
  }

  /* ---------- inicjalizacja ---------- */
  function init(kontener) {
    if (kontener.getAttribute("data-gotowy")) return;
    kontener.setAttribute("data-gotowy", "1");
    var tryb = kontener.getAttribute("data-mode") || "lesson";
    var klucz =
      tryb + ":" + (kontener.getAttribute("data-src") || kontener.getAttribute("data-index") || "") + ":" +
      (kontener.getAttribute("data-lekcje") || "");
    kontener.classList.add("quiz--" + tryb);
    kontener.innerHTML = '<p class="quiz__ladowanie">Wczytywanie pytań…</p>';

    wczytajPytania(kontener)
      .then(function (dane) {
        kontener.innerHTML = "";
        if (!dane.pytania.length) {
          kontener.appendChild(el("p", "quiz__uwaga", "Pytania do tej części są w przygotowaniu."));
          return;
        }
        if (tryb === "test") trybTest(kontener, dane.pytania, klucz);
        else if (tryb === "bank") trybBank(kontener, dane);
        else trybLekcja(kontener, dane.pytania, klucz);
      })
      .catch(function (err) {
        kontener.innerHTML = "";
        var p = el("p", "quiz__uwaga", "Nie udało się wczytać pytań. Odśwież stronę. ");
        if (location.protocol === "file:") {
          p.textContent += "Otwierasz plik lokalnie – uruchom „mkdocs serve” albo otwórz stronę z serwera.";
        }
        kontener.appendChild(p);
        if (window.console) console.error("[quiz]", err);
      });
  }

  function start() {
    var lista = document.querySelectorAll(".quiz");
    for (var i = 0; i < lista.length; i++) init(lista[i]);
  }

  // Zgodność z natychmiastową nawigacją Material for MkDocs (navigation.instant).
  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(start);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
