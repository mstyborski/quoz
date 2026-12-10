# QUOZ – zasady pracy dla Claude

Ten plik jest wczytywany na początku każdej sesji. Opisuje stałe ustalenia z właścicielem projektu. Gdy ustalimy coś nowego na stałe, dopisz to tutaj w tym samym commicie.

## Właściciel i komunikacja

- Właściciel: Marcin Styborski (MSt), matematyk, wykładowca Politechniki Gdańskiej. Stopka praw autorskich: „© 2026 QUOZ · MSt”.
- Odpowiadaj po polsku, formalnie, zwięźle, prozą, bez powitań i bez przekreśleń. Na końcu pracy: co zrobiono, co sprawdzić, czy trzeba wdrożyć Apps Script.
- Uwagi właściciela przychodzą często paczkami po kilka punktów. Zaplanuj je razem, wykonaj, przetestuj raz.

## Czym jest QUOZ

Rodzina narzędzi dla grup i do nauki pod `https://mstyborski.github.io/quoz/` (GitHub Pages). Repozytorium jest **publiczne**.

| Katalog | Moduł | Serwer |
|---|---|---|
| `index.html` | strona startowa z kafelkami | – |
| `v2/` | Quiz, Głosowanie i opinie, historia wyników, podręcznik prowadzącego (`v2/podrecznik.html`) | `supabase/functions/qquiz` (arkusz `v2/apps_script.gs` jako raport) |
| `impo/` | Q Impo (Impostor) | `supabase/functions/qimpo` (arkusz `impo/apps_script.gs` jako raport) |
| `fiszki/` | Q Fiszki | `supabase/functions/qfiszki` (arkusz `fiszki/apps_script.gs`: Sterowanie, Karty, raport) |
| `pytania/` | Q Pytania (pytania z sali) | `supabase/functions/qpytania` (arkusz `pytania/apps_script.gs`: Sterowanie, raport) |
| `test/` | Q Test (sprawdzian na telefonie) | `test/apps_script.gs` |
| `matura/` | Q Matura (kurs maturalny z matematyki) | `matura/apps_script.gs` |
| `profil/` | profil i skórki użytkownika | – |
| `strona-qmatura/` | strona sprzedażowa Q Matury (wersja robocza, samodzielna; strona główna celowo krótka, szczegóły w `jak-to-dziala.html`; ustawienia w `konfiguracja.js`, sześć skórek z podglądem `?skora=…`, nagrania z aplikacji w `animacje/`, `noindex`) | – |

Wspólne pliki w katalogu głównym: `quoz-config.js` (adresy serwerów w jednym miejscu), `quoz-nav.js`, `quoz-logo.js`, `quoz-profil.js`, `quoz-swieta.js` (motyw świąteczny), `quoz-japonia.js` (skórka Japonia z tłumaczeniami), `quoz-okno.js` (wspólne okna potwierdzeń i pytań zamiast `confirm`/`prompt` oraz udostępnianie linku; używają go Impo, Pytania i Fiszki), `quoz-misa.js` (skórka Misa tybetańska z „Minutą oddechu”, na razie tylko w Q Maturze; symbole pomocy w stylu papierowych makiet górskich w `matura/symbole.js` (Misa i Alhambra), proste ikony animacji dla pozostałych skórek w `matura/ikony.js` – jeden rysunek, kolory i motyw skórki w CSS `.qico`; ten sam plik prowadzi Minutę oddechu w skórkach Alhambra – kropla na początku wdechu – i Japonia – dźwięk rin na początku i na końcu). Skórka „Alhambra” (Q Matura) jest w całości w CSS `matura/index.html`: ornamenty z cyrkla i linijki (gwiazda i krzyż, grupa p4m), ostrołuk w ramie, fryz z gwiazd pod paskiem; projekt i warianty dźwięków na kanwie https://claude.ai/artifact/TssgQysuafpifdN7zAiF3W, `haptyka.js`. Biblioteki zewnętrzne leżą w `vendor/` (KaTeX, marked, qrcode, xlsx, część fontów). Nowych bibliotek nie ładuj z CDN, tylko dodaj do `vendor/`. Fonty stron są jeszcze częściowo z Google Fonts – do przeniesienia do `vendor/fonts` przy migracji.

Architektura, kontrakt API, model bezpieczeństwa i plan migracji: `docs/ARCHITEKTURA.md`. Każdy moduł ma osobny projekt Apps Script i osobny arkusz Google w folderze „Q” na Dysku właściciela.

## Kontekst produktu

- QUOZ zaczął się jako quiz dla grup (sekcja żeglarska PG), teraz służy też do zajęć ze studentami (Q Test, Q Pytania, Q Fiszki) i do kursu maturalnego (Q Matura). Branding neutralny, logo „Q”; każdy moduł ma własną ikonę w rodzinie Q.
- Q Matura: cotygodniowe zajęcia z maturzystami (poziom podstawowy i rozszerzony, matura maj 2027). Uczniowie logują się kodem; logowanie przez Google, Apple i link lub kod z wiadomości e-mail (Supabase Auth, `quoz-konto.js`, tabela `qmatura.konta`) jest gotowe i włącza je właściciel w panelu (Konta → Logowanie uczniów) po konfiguracji dostawców według `docs/LOGOWANIE.md`. Kod od prowadzącego działa zawsze, a konto zewnętrzne jest tylko dodatkowym kluczem połączonym z kodem. Docelowo konta nauczycieli z własnymi uczniami; właściciel widzi wszystko i statystyki zbiorcze. Baza zadań ma być jak największa.
- Motto Q Matury (decyzja właściciela, 2026-12-07): **„Nie zadania, a wyzwania!”**. To świadomy wyjątek od zasady unikania sloganów. Widnieje na ekranie logowania, w karcie powitalnej na Starcie, w „Jak to działa” i na kafelku strony głównej QUOZ.
- Quiz ABCD w Q Maturze jest celowo oddzielony od pomiaru i raportu nauczyciela. Ankieta uczniów jest schowana w Ustawieniach, aplikacja nigdy o nią nie prosi.
- Q Fiszki: dostęp tylko dla osób dopuszczonych przez właściciela.
- Plany: własna domena, instalowanie modułów jako aplikacji na telefonie (Q Matura ma już manifest i ikony), profil i skórki wspólne dla całego QUOZ.

## Zasady stałe

- **Commity bezpośrednio na `main`**, bez gałęzi i PR. Wiadomość commita po polsku, zaczyna się od nazwy modułu, np. „Q Matura: …”, „QUOZ: …”.
- **Wersje Apps Script.** Każda zmiana pliku `*/apps_script.gs` wymaga ręcznego wdrożenia przez właściciela. Wtedy zawsze podaj gotowy do wklejenia opis wersji: `vX.Y · RRRR-MM-DD · opis · skrót commita`. Każdy moduł ma własną numerację. Q Matura: wdrożona v1.12 (2026-12-09: kolumna „Tryb”, karta „Opowieści”), **v1.13** przygotowana w commicie 45c1ef8 (menu „QUOZ” – przeniesienie danych do bazy Supabase i raport z bazy; po potwierdzeniu wdrożenia następna to v1.14). Q Test: wdrożona v1.5 (2026-12-09, menu „QUOZ”, test domyślny przeniesiony do bazy), **v1.6** przygotowana (menu „QUOZ: wyczyść wyniki z wcześniejszych terminów”), **v1.7** przygotowana (menu po przenosinach, listy wyboru, „Kartka z obliczeniami” i „Komunikat na koniec”, podgląd testu; zawiera v1.6); po potwierdzeniu wdrożenia następna to v1.8. Q Quiz (`v2/apps_script.gs`): wdrożona była v2.11; wersja z menu „QUOZ” (przeniesienie do bazy, raport, wysyłanie pytań z karty) to **v3.0** (commit cbb39b5); po potwierdzeniu wdrożenia następna to v3.1 (v3.0 wdrożona 2026-12-10). Q Impo (wdrożona była v1.4a), Q Pytania (v1.3a), Q Fiszki (v1.3a): wersja z menu „QUOZ” (przeniesienie do bazy) to **v2.0** (commit 067eda3), wdrożona 2026-12-10; następne to v2.1. Q Fiszki: **v2.1** wdrożona 2026-12-10 (raport zastępuje kartę Karty po zmianach talii w panelu, publikacja wysyła `ksince`); **v2.2** przygotowana (publikacja także bez zdarzenia edycji – skrót kart Sterowanie i Karty; raport nie nadpisuje niewysłanych wierszy); po potwierdzeniu wdrożenia następna to v2.3.
- **Plik .gs do skopiowania.** Przy każdej zmianie `*/apps_script.gs` w projekcie Claude (wątki) skopiuj gotowy plik do plików projektu jako `apps-script/<moduł>_v<X.Y>.gs` (np. `q-test_v1.4.gs`) i dołącz go do odpowiedzi razem z opisem wersji.
- **Supabase (migracja, od 2026-12-09).** Projekt `quoz` (Pro, Frankfurt), schematy `wspolne`, `qmatura`, `qtest`, `qquiz`, `qimpo`, `qpytania`, `qfiszki`. Kod w `supabase/` (migracje SQL, Edge Functions), opis w `docs/ARCHITEKTURA.md` (4a). Wdrażanie wyłącznie przez GitHub Actions po pushu na `main` (`.github/workflows/supabase.yml`, sekrety w ustawieniach repozytorium). Nigdy nie proś o klucze, hasła ani tokeny w czacie; środowisko Claude nie łączy się z Supabase. Migracji już wdrożonych nie zmieniaj, dopisuj nowe pliki. **Q Matura działa na Supabase od 2026-12-09** (adres w `quoz-config.js`, `QUOZ_API.matura`); zmiany jej serwera wprowadzaj w `supabase/functions/qmatura/app.ts` (nowe tabele i kolumny jako nowe migracje), testy: `bash tests/supabase/uruchom.sh`. Arkusz Google Q Matury jest już tylko raportem (menu „QUOZ”), stary serwer odmawia zapisów; `matura/apps_script.gs` zmieniaj tylko dla raportu. Maszyny GitHuba nie mają IPv6, więc migracje idą przez pooler `aws-0-eu-central-1` (workflow). Q Test ma serwer `supabase/functions/qtest/app.ts` (adres `…/qtest/<skrót>`), testy `bash tests/supabase/uruchom.sh qtest`; arkusz testu po przeniesieniu redaguje treść i pobiera raport (menu „QUOZ”, sekret `QTEST_TOKEN`). Q Quiz (moduł `v2`: Quiz, Głosowanie i opinie, Grand Prix, a także motyw świąteczny i licznik wejść całego QUOZ) ma serwer `supabase/functions/qquiz/app.ts` (adres `…/qquiz` w `QUOZ_API.v2`, działa na Supabase od 2026-12-10), testy `bash tests/supabase/uruchom.sh qquiz`; po przeniesieniu ustawienia, pytania i tematy redaguje się w panelu aplikacji (decyzja właściciela, 2026-12-09), także z pliku XLSX/CSV, a arkusz pobiera raport co 5 minut i może wysłać pytania albo tematy z bieżącej karty (menu „Quiz” → „QUOZ: …”, sekret `QQUIZ_TOKEN`). Q Impo, Q Pytania i Q Fiszki mają serwery `supabase/functions/qimpo`, `qpytania`, `qfiszki` (wspólne części w `_shared/modul.ts`, testy `bash tests/supabase/uruchom.sh moduly`); działają na Supabase od 2026-12-10 (adresy w `QUOZ_API`; dane przeniesione przez właściciela z menu „QUOZ” w arkuszu albo z edytora: `quozPolaczZEdytora`, `quozPrzeniesZEdytora`; sekrety `QIMPO_TOKEN`, `QPYTANIA_TOKEN`, `QFISZKI_TOKEN`). Po przeniesieniu karta Sterowanie publikuje się z arkusza co minutę (w Fiszkach także karta Karty), hasła Impo oraz grupy i dostęp w Fiszkach redaguje się w panelu, a arkusz pobiera raport co 5 minut. Quiz: kolumna P karty Pytania to podkategoria (np. wykład), ustawienie „Podkategorie do gry” (lista po przecinku lub średniku) zawęża grę w wybranej kategorii; przedmiot to kategoria, np. „Analiza matematyczna 3” z podkategoriami W8, W9… (decyzja właściciela, 2026-12-10; baza pytań przedmiotu: karta „Pytania quizu” w arkuszu przedmiotu, wczytywana w panelu z pliku). Fiszki: talie „Przedmiot / część” tworzą u uczestnika jeden blok przedmiotu z wyborem części (op `load` przyjmuje `decks`). Karty Fiszek można redagować także w panelu (zakładka „Talie”, decyzja z 2026-12-10: oba źródła, scalanie przez kolumnę `panel` i znacznik `ksince`). Impo i Pytania mają ekran dla sali bez PIN-u (`#sala/KOD`), który korzysta wyłącznie z publicznych odczytów. Na czas prac serwisowych modułu wpisz komunikat w `QUOZ_SERWIS` w `quoz-config.js` (Q Matura: wyniki czekają na urządzeniu).
- **Zmiany tylko w HTML/JS/danych** wchodzą same po pushu (GitHub Pages). Powiedz wprost, że wdrożenie Apps Script nie jest potrzebne.
- **Bezpieczeństwo.** Repozytorium jest publiczne: żadnych prawdziwych PIN-ów, kodów uczniów, nazwisk ani danych. PIN 1213 istnieje wyłącznie w danych testowych. Prawdziwe PIN-y mają co najmniej 8 cyfr i żyją tylko w arkuszach. Uprawnienia sprawdza serwer, nie interfejs.
- **Gotowość do migracji.** Strony znają tylko adres serwera i kontrakt API. Nie wiąż interfejsu z Apps Script; nowe funkcje projektuj tak, by dało się je przenieść na własny serwer i bazę (`docs/ARCHITEKTURA.md`).
- **Tryb uczestnika i tryb prowadzącego** (decyzja właściciela, 2026-12-09). Wspólne menu `quoz-nav.js` zna dwa tryby urządzenia. Uczestnik (domyślnie) nie widzi nigdzie odnośników do paneli: ani w menu, ani przy kafelkach strony głównej, ani na ekranach uczestnika modułów. Prowadzący to urządzenie z zapisanym PIN-em panelu albo po „Wejściu dla prowadzących” w stopce strony głównej (`localStorage.quoz_prow`); menu prowadzi wtedy do paneli, a w bieżącym module przełącza między widokami prowadzącego i widokiem uczestnika. „Wyloguj z paneli” wraca do trybu uczestnika. Nowe odnośniki do paneli dodawaj tylko w trybie prowadzącego. Test: `tests/e2e_nav.py`.
- **Telefon na pierwszym miejscu.** Wszystko musi działać jedną ręką na telefonie; sprawdzaj w trybie nocnym i przy skórkach (kontrast linków i przycisków).

## Dane osobowe (Q Matura docelowo, inne moduły ewentualnie)

Q Matura będzie przechowywać dane osobowe uczniów i nauczycieli, w tym osób niepełnoletnich. Zasady projektowe:

- Dane osobowe są wyłącznie po stronie serwera (dziś arkusz Google, docelowo własna baza). Nigdy w repozytorium, w danych testowych, w logach ani w adresach URL. Kod może pozostać publiczny, bo nie zawiera danych ani sekretów.
- Minimalizacja: zbieramy tylko to, czego wymaga funkcja. Imię i kod ucznia zamiast pełnych danych, gdy to wystarcza. Każde nowe pole danych osobowych wymaga uzasadnienia w opisie zmiany.
- Rozdzielenie ról: nauczyciel widzi tylko swoich uczniów, uczeń tylko siebie, właściciel – wszystko i statystyki zbiorcze. Sprawdzane na serwerze.
- Każda nowa funkcja przewiduje eksport danych osoby i ich usunięcie (prawa z RODO) oraz okres przechowywania.
- Dane uczniów niepełnoletnich: przed udostępnieniem aplikacji innym nauczycielom potrzebne są regulamin, polityka prywatności, umowa powierzenia z nauczycielami lub szkołami i decyzja o zgodzie rodziców. To sprawy do opinii prawnej – Claude ich nie rozstrzyga, tylko przygotowuje techniczną stronę.
- Przy migracji: hosting i baza w UE, szyfrowanie połączeń i kopii zapasowych, dziennik dostępu do danych.

## Język i treści

- Język polski jest równie ważny jak matematyka. Proste, życzliwe zdania; bez sloganów, ozdobnych metafor i sztucznych przeciwstawień typu „X, a nie Y”. Komunikat opisuje sytuację, nie ocenia osoby. Zasady szczegółowe: `matura/data/podrecznik.md`, rozdział 10.1.
- Przy trudnych do wymówienia obcych nazwiskach dodawaj wymowę: „Descartes [czyt. dekart]”.
- Wzory w materiałach dydaktycznych zapisujemy w LaTeX (KaTeX).
- Formy zależne od płci ucznia dobiera aplikacja; nie pisz form „zrobiłeś/aś”.
- **Rozwiązania jako matematyczne opowiadanie** (decyzja właściciela, 2026-12-08). Każde zadanie Q Matury ma obok zapisu skróconego (`rozwiazanie`, kilka precyzyjnych linii) pełne rozwiązanie opowiedziane zdaniami (`opowiesc`): na początku kilka zdań o tym, co mamy znaleźć i jaką drogą do tego dojdziemy, potem kroki z uzasadnieniem, odpowiedź pełnym zdaniem, nieobowiązkowo skojarzenie lub reguła do zapamiętania. Narrator w 1. os. l. mn. („zauważmy”), bez fabuły i ozdobników, każdy wzór wpleciony w zdanie. Pliki `matura/data/opowiesci/<arkusz>.md`, zasady w `matura/data/opowiesci/README.md`. Nowe zadania i bliźniaki dostają opowieść od razu. Gdy zrozumienie zadania ułatwia ruch (optymalizacja, zależność od parametru), opowieść zaczyna się od ruchomego rysunku z suwakiem (`@ruch <nazwa>`, rysunki w `matura/ruch.js`) i zachęty do doświadczania. W opowieściach działa zakreślacz (`matura/zakreslacz.js`, zapis na urządzeniu ucznia); poprawka treści opowieści kasuje zakreślenia uczniów w tym zadaniu, dlatego udostępnione już opowieści poprawiaj tylko wtedy, gdy to potrzebne. Właściciel oznacza w zakładce „Opowieści” te, które przeszły jego korektę (karta arkusza „Opowieści”, skrót treści w kolumnie `op` katalogu); poprawka treści zdejmuje znacznik.

## Testy

Wymagania: Node 18+, Python 3 z `playwright` i Chromium. Mock uruchamia prawdziwy `apps_script.gs` w Node na arkuszu z pliku `tests/*_fixture.json`. Pełna lista poleceń: `tests/README.md`. Instrukcja pracy w Claude Code dla właściciela: `docs/CLAUDE_CODE.md`. Najczęstsze:

```
node tests/server.js 8787                                                      # v2: quiz, głosowania
GS=matura/apps_script.gs FIX=tests/matura_fixture.json node tests/server.js 8791
MARKED=vendor/marked.min.js KATEX=vendor/katex python3 tests/e2e_matura.py http://localhost:8791
```

Wszystkie testy jednym poleceniem: `bash tests/wszystkie.sh` (albo tylko wybrane moduły, np. `bash tests/wszystkie.sh matura`); trwa kilkanaście minut. Po każdej zmianie uruchom testy modułu, którego dotyczy (i `tests/e2e_security.py` przy zmianach serwera). Nie zgłaszaj zakończenia, jeśli testy nie przechodzą. Przy zmianach wyglądu zrób zrzut ekranu Playwrightem i obejrzyj go.

## Q Matura – szczegóły

- Dane: `matura/data/` (`content.json`, `katalog.json`, `arkusze/*.json`, `podrecznik.md`). Podręcznik prowadzącego jest jedynym źródłem; bloki `:::uczen <id>` … `:::` trafiają też do zakładki ucznia „Metoda”.
- Arkusz CKE dodaje się skryptem `matura/narzedzia/arkusze/<ID>.py` (klasa `Arkusz` z `wspolne.py`), a bliźniaki skryptem `<ID>_B.py` (klasa `Blizniaki`, sufiks `-B`). Każdy skrypt kończy się **asercjami sprawdzającymi wszystkie wyniki** – bez nich zadanie nie wchodzi do bazy.
- Identyfikatory: `PP-RRRR-MM`, `PR-RRRR-MM`; sufiks `S` – formuła 2015, `X` – dawny arkusz II (przed 2005), `P` w miejscu miesiąca – arkusz przykładowy.
- Typy zadań: `wybor` (opcje, poprawna, `bledy` z diagnozą każdego dystraktora), `krotka` (luki przez `luka()`), `otwarte` (schemat punktowania, 2 podpowiedzi, rozwiązanie, odpowiedź). Wymagania (`wym`) według podstawy z 2024 r.; zadanie spoza podstawy dostaje uwagę „Zagadnienie spoza podstawy programowej z 2024 r.” i najbliższe wymaganie.
- Kolejność po dodaniu arkusza: skrypt arkusza → skrypt bliźniaków → opowieści w `data/opowiesci/<ID>.md` → `python3 matura/narzedzia/latwosc.py` → `python3 matura/narzedzia/buduj.py` → testy. `buduj.py` sprawdza kody wymagań, KaTeX i schematy; brakujący kod wymagania dopisz do `wym` w `content.json`.
- Łatwości: `latwosc_cke` (sprawozdania CKE, tylko sesje majowe) albo `latwosc_est` (model „przez podobieństwo” z `latwosc.py`).
- PDF-y arkuszy: `pdftotext` gubi pierwiastki i ułamki. Wątpliwe miejsca sprawdzaj w kluczu albo na obrazie strony (`pdftoppm`). Pliki wejściowe trzymaj w `wejscie/` (folder jest w `.gitignore`).
- Nazwy w aplikacji (decyzja właściciela, 2026-12-09): dawne „pomoce dydaktyczne” to dla ucznia **„Animacje”** (przy zadaniu „Zobacz na animacji”), w siedmiu kategoriach według działów (`POMG` w `index.html`, `GROUPS` w `pomoce.html` – obie listy trzymaj zgodne; litera „R” przy animacjach z wymaganiami wyłącznie rozszerzonymi). Każda animacja ma jedną nazwę w menu i w nagłówku, bez skrótów. Dalej: „Dobrane dla Ciebie” (nie „Słabe strony”), „Zadania na ten tydzień” (nie „pula”), „Postępy” w dolnym pasku, w panelu właściciela „Konta” i „Korekta opowieści”.
- Graf zależności wymagań (szkic z 2026-12-09, do korekty właściciela): `matura/data/zaleznosci.csv` (`kod;fundament;zrodlo;uwaga`, jeden wiersz na krawędź; `zrodlo`: `karta` – z kart przygotowania, `szkic` – propozycja Claude, `MSt` – poprawka właściciela). Podgląd z edycją i pobieraniem CSV: `matura/zaleznosci.html`. `buduj.py` sprawdza kody i brak pętli.
- „Rozpoznaj metodę” (decyzja właściciela, 2026-12-09): seria 10 wyborów pierwszego kroku w zakładce „Ćwicz”, pary zadań mylonych w `matura/data/metody.json` (pary z poziomem PP/PR i opisem różnicy; dla zadania trafny krok `ok`, trzy błędne `zle` z diagnozą, uzasadnienie `bo`; `buduj.py` to sprawdza). Wybory to zdarzenia `metoda` w dzienniku Supabase, widoczne w raporcie prowadzącego, bez wpływu na prognozę; rozwiązania zadań z serii mają wagę 0,5. Po zmianie treści podnieś `?v=` przy wczytaniu `metody.json` w `index.html`.
- Ciekawostki leżą bezpośrednio w `content.json` (`ciekawostki`), z przypisanym działem `dz`.
- „Podstawy” (decyzja właściciela, 2026-12-09): druga karta zakładki „Wzory” (przełącznik „Wzory CKE · Podstawy”, także w oknie „📘 Wzory” przy zadaniu). Treść w `matura/data/podstawy.json`: działy z kartami (markdown z KaTeX), lista `symbole` (wyrażenie regularne na źródle TeX, krótkie objaśnienie, karta) do dymków przy symbolach w treści i wstępie zadania (kropkowane podkreślenie), identyfikatory ciekawostek w `ciek`. Wzorów z broszury CKE tam nie powtarzamy. Po zmianie treści podnieś `wersja` w pliku i parametr `?v=` przy jego wczytaniu w `index.html`.
- Tryby pracy z arkuszem (decyzja właściciela, 2026-12-08): „Próba generalna” (cały arkusz po kolei, 180 minut) i część ścieżki mają w prognozie wagę 1, zadania wybrane samodzielnie 0,5, zadanie rozwiązane po przeczytaniu opowieści 0,25 (`TRW`, pole próby `tr`). Uczeń musi wyraźnie widzieć, że wybór obniża wartość diagnostyczną. Ścieżka arkuszy (`S.settings.path`) rozkłada zadeklarowaną liczbę arkuszy na dni do terminu; przy odkładaniu tylko ciepłe słowa i wskazówki, bez upominania.
- Start ucznia (decyzja właściciela, 2026-12-09): na górze zawsze karta „Teraz” z jednym głównym działaniem (`nowPlan()`: trwające lub bliskie spotkanie → ścieżka na dziś lub zaległa → zadania na tydzień, gdy lekcja za ≤2 dni → powtórki → zadania na tydzień → pierwsze trzy zadania → dział z celu → jedno zadanie albo „Na dziś zrobione”) i najwyżej dwiema propozycjami „Jeśli masz więcej czasu”. Pod nią oś „Najbliższe dni” (7 dni: ścieżka, powtórki, lekcja, spotkania ze statusem) i kolejne spotkania z prowadzącym, potem „Do matury”. Bez upominania.
- Cel ucznia (decyzja właściciela, 2026-12-09): opcjonalny docelowy wynik w `S.settings.goal` (`PP`, u ucznia PR także `PR`). Kreska na pierścieniu prognozy, opis drogi bez oceniania (brakujące punkty, dział o największym zysku z `goalDz`), cel przy dniu matury na osi czasu, propozycja liczby arkuszy przy ścieżce (prosta reguła z luki punktowej).

## Do zrobienia / otwarte sprawy

- Zadania spoza podstawy w arkuszach `PR-2002-05X`, `PR-2003-01X`, `PR-2003-05X`: do decyzji, czy wyłączyć je z losowania w ćwiczeniach.
- Redakcja językowa komunikatów, które uczeń widzi w aplikacji Q Matura (podręcznik już po redakcji).
- Kwestia praw autorskich do treści CKE – do opinii prawnej.
- Q Lekcja (lekcje online 1:1, iPad z rysikiem): koncepcja w `docs/Q_LEKCJA.md`, czeka na decyzje właściciela (sekcja 10) i na projekt Supabase.
- Przed otwarciem Q Matury dla innych nauczycieli: dokumenty RODO (patrz „Dane osobowe”) i decyzja o miejscu przechowywania danych.
