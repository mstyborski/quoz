# QUOZ: architektura, bezpieczeństwo i migracja

Dokument dla osoby, która rozwija QUOZ albo przenosi go na własny hosting i szybszą bazę danych. Zasada nadrzędna:
**strony nie wiedzą, gdzie i na czym działa serwer**. Znają tylko adres i kontrakt API, więc każdy moduł można przenieść
osobno, bez zmian w interfejsie.

## 1. Obecny układ

| Warstwa | Teraz | Docelowo (przykład) |
|---|---|---|
| Strony (HTML, JS, CSS) | GitHub Pages, `mstyborski.github.io/quoz/` | dowolny serwer plików statycznych (nginx, Caddy) pod własną domeną |
| Serwery modułów | Google Apps Script, po jednym projekcie na moduł | jedna aplikacja (np. Node.js + Fastify) z trasami `/v2`, `/impo`, `/pytania`, `/fiszki`, `/test`, `/matura` |
| Dane trwałe | arkusze Google w folderze Q | PostgreSQL (na start wystarczy SQLite) |
| Stan na żywo (gra, sesja, liczniki) | CacheService i PropertiesService | Redis albo pamięć procesu |
| Biblioteki | `vendor/` w repozytorium | bez zmian |

Każdy moduł ma własny serwer i arkusz: v2 (Quiz oraz Głosowanie i opinie), impo, pytania, fiszki, test, matura.
Adresy serwerów są w modułach (`var SCRIPT_URL=…`), a **`quoz-config.js` pozwala je nadpisać w jednym miejscu**
(`QUOZ_API.v2`, `QUOZ_API.impo`, …). Przeniesienie modułu sprowadza się do uruchomienia nowego serwera z tym samym
kontraktem i wpisania jego adresu w `quoz-config.js`.

## 2. Kontrakt API (wspólny dla wszystkich modułów)

- `GET <adres>?action=<nazwa>&…`: odczyty (konfiguracja, stan gry), odpowiedź JSON.
- `POST <adres>`: treść JSON z polem `type` (np. `join`, `answer`, `admin`), wysyłana jako
  `Content-Type: text/plain;charset=utf-8`. Celowo nie jako `application/json`, żeby przeglądarka nie wysyłała
  zapytania wstępnego CORS. Nowy serwer musi przyjąć `text/plain` i sparsować JSON samodzielnie.
- Odpowiedź zawsze JSON. Sukces: `{ ok: 1, … }`. Błąd: `{ ok: 0, error: '…' }`, gdzie `error: 'pin'` oznacza błędny
  PIN, a `busy: 1` przeciążenie (strona może ponowić).
- Operacje prowadzącego: `type: 'admin'` (lub `host`) z polami `pin` i `op`. PIN jest sprawdzany przy każdym
  żądaniu, bez sesji i ciasteczek.
- Nagłówek `Access-Control-Allow-Origin` musi wskazywać domenę stron (Apps Script robi to sam).

| Moduł | GET `action` | POST `type` | `op` panelu |
|---|---|---|---|
| v2 | `config`, `questions`, `state`, `freerank`, `pstate`, `gp`, `gpquestions`, `gpsubmit`*, `claim`*, `season` | `result`, `join`, `answer`, `host`, `pvote`, `popin`, `hit`, `admin` | `load`, `set`, `season`, `traffic`, `qsave`, `qactive`, `qdelete`, `qmove`, `psave`, `pactive`, `pdelete`, `pmove`, `pticket`, `phist`, `phname`, `pexport` |
| impo | `config`, `state`, `hstate`, `cats` | `join`, `leave`, `host`, `next`, `vote`, `clue`, `guess`, `admin` | `load`, `set`, `wsave`, `wactive`, `wdelete`, `wbulk`, `catrename` |
| pytania | `config`, `state` | `ask`, `vote`, `withdraw`, `host`, `pub`, `ans`, `hid`, `pend`, `del` | (polecenia prowadzącego jako `type`) |
| fiszki | `config` | `login`, `load`, `sync`, `admin` | `load`, `access`, `uset`, `gadd`, `gset`, `import`, `quizcats`, `stats` |
| test | `config` | `start`, `resume`, `save`, `ping`, `host` | (polecenia jako `cmd` w `host`) |
| kolo | `config`, `board`, `slajd` | `login`, `stan`, `odp`, `wsk`, `gotowe`, `pomoc`, `slajdy`, `admin` | `load`, `group`, `delGroup`, `settings`, `addStudents`, `setStudent`, `delStudent`, `exportStudent`, `meeting`, `delMeeting`, `task`, `delTask`, `moveTask`, `import`, `reveal`, `hide`, `live`, `postepy`, `prez`, `slajd`, `prezSet`, `delPrez`, `prezToken` |
| impreza | `config`, `wydarzenie`, `sala`, `logo` | `gosc` (`op`: `ja`, `odpowiedz`, `wezZadanie`, `oddajZadanie`, `zapiszPytanie`, `usunPytanie`, `usunMojeDane`), `admin` | `wydarzenia`, `zestawienie`, `zapiszWydarzenie`, `zapiszLogo`, `dodajGoscia`, `edytujGoscia`, `usunGoscia`, `zapiszZadanie`, `usunZadanie`, `usunPrzydzial`, `kolejnosc`, `moderujPytanie`, `eksportCsv`, `eksportQuiz`, `trybSali`, `ogloszenie`, `usunWydarzenie` |
| regaty | `config` | `admin` | `load`, `zapisz`, `usun`, `notatka`, `usunNotatke`, `miejsce`, `osoba`, `wczytaj` (z `proba: 1` tylko sprawdza plik) |
| gra | `config` | `nowa`, `wejdz`, `stan`, `odp`, `prow` (bez PIN-u; gracz ma `ja` i `klucz`), `krok` (pomiar źródeł wejść) | `prow`: `start`, `dalej`, `koncz`, `karty`, `jeszcze`, `zamknij`, `styl`, `usun`; `admin` (PIN właściciela): `zrodla`, `ustaw` |
| matura | `config` | `login`, `sync`, `admin`, `survey`, `meet`, `konta` | `load`, `student`, `add`, `set`, `defaults`, `discussed`, `delStudent`, `exportStudent`, `addTeacher`, `setTeacher`, `meetAdd`, `meetSet`, `stats`, `survey`, `logowanie`, `accounts` |

\* `gpsubmit` i `claim` zapisują dane mimo metody GET (zgodność wsteczna). Na nowym serwerze warto przyjmować je
także jako POST, a GET wycofać po zmianie stron.

Szczegóły pól są w kodzie: `doGet`/`doPostApp_` w `*/apps_script.gs` i funkcje `get()`/`postJ()` w `*/index.html`.
Najpewniejszą specyfikacją są testy `tests/e2e_*.py`, które przechodzą przez cały kontrakt na lokalnym mocku
(`tests/server.js`). Ten sam zestaw testów można skierować na nowy serwer i porównać wyniki.

**Licznik wejść.** Każda strona wysyła raz na wczytanie (z `quoz-config.js`, przez `navigator.sendBeacon`) POST
`{type:'hit', p:'<moduł>[:panel|:ekran]', u:0|1, a:0|1}` do serwera centralnego (`QUOZ_HUB`, obecnie v2). Serwer liczy
wejścia i urządzenia dziennie (bez ciasteczek, IP i identyfikatorów); panel czyta je operacją `traffic`. Na nowym
serwerze: tabela `traffic(day, page, views, devices)` z inkrementacją w bazie zamiast pamięci podręcznej.

**Baza zadań Q Matury.** Treść zadań nie jest w arkuszu Google, tylko w repozytorium: `matura/data/arkusze/<ID>.json`
(jeden plik na arkusz egzaminacyjny, źródło prawdy), z którego `matura/narzedzia/buduj.py` buduje mały
`matura/data/katalog.json` (metadane wszystkich zadań, skróty plików) i rdzeń `content.json`. Strona pobiera przy
starcie tylko katalog i rdzeń, a plik arkusza dopiero przy rozwiązywaniu jego zadań, więc liczba zadań nie wpływa
na start aplikacji. Narzędzie sprawdza każde zadanie (pola wg typu, klucz, wymagania, numerację diagnoz, wszystkie
wzory w KaTeX). Przy migracji pliki arkuszy wczytuje się do tabeli `tasks(id, arkusz, poziom, dane JSONB)`,
a katalog staje się zapytaniem o kolumny metadanych; kontrakt dla strony (katalog + arkusz na żądanie) zostaje.

**Quiz ABCD Q Matury.** Wyniki quizu leżą wyłącznie w `localStorage` urządzenia ucznia (`qm_quiz_<kod>`): rekord, liczba gier, błędy (identyfikator → znacznik czasu) do powtórek. Serwer o quizie nic nie wie – przy migracji nie ma tu czego przenosić.

**Ankieta Q Matury.** Żądanie `survey` (kod ucznia tylko do weryfikacji, niezapisywany) dopisuje wiersz w losowym miejscu karty `Ankieta`: miesiąc, wersja, 13 odpowiedzi 1–5 (S1–S10 to skala SUS), dwa teksty. Ochrona przed powtórzeniem: lista skrótów „kod + miesiąc” we właściwościach skryptu (`ank_RRRR-MM`). Wyniki: `admin`/`survey`, tylko właściciel, od 3 odpowiedzi. Przy migracji tabela bez klucza obcego do uczniów.

**Animacje Q Matury** (do grudnia 2026 „pomoce dydaktyczne”). `matura/pomoce.html` to samodzielna strona statyczna z siedmioma kategoriami (lista `GROUPS`, w aplikacji `POMG`) (bez backendu i bibliotek):
przedziały, schemat Hornera, twierdzenie Bézouta, trójkąt Pascala, dwumian Newtona, schematy kombinatoryczne, schemat Bernoulliego, średnie, układ kartezjański, funkcja liniowa i kwadratowa, przesuwanie o wektor, symetrie, równanie okręgu, położenie dwóch okręgów, funkcje trygonometryczne, wzory redukcyjne, twierdzenia sinusów i cosinusów, pochodna, ciągi, prawdopodobieństwo klasyczne i warunkowe, prawdopodobieństwo całkowite, wartość oczekiwana, granica funkcji (Heine i ε–δ), bryły (objętości i pola), zasada Cavalieriego (objętość kuli), kule n-wymiarowe. Korzystanie z nich trafia do karty „Pomoce” (narzędzie, czas, skąd otwarte) i do statystyk właściciela. Q Matura ładuje ją
dopiero po kliknięciu, w ramce z tego samego źródła (`#<narzędzie>`, `?emb=1`), i przekazuje jej kolory skórki.
Przypisanie do zadań to stała `POM` w `matura/index.html` (kody wymagań i wzorzec w treści). Nowe narzędzie to nowa
funkcja w `pomoce.html` i wpis w `POM`. Na własnym hostingu ramki muszą być dozwolone dla tego samego źródła.

## 3. Model danych: arkusze → tabele

Każda karta arkusza to w praktyce tabela z nagłówkiem w wierszu 1. Przy migracji:

- karta **Sterowanie** (etykieta → wartość) staje się tabelą `settings(module, label, value)`;
- karty z wierszami zdarzeń (np. Odpowiedzi live, Odpowiedzi ankiet, Próby, Zgłoszenia) stają się tabelami
  z kluczem głównym, znacznikiem czasu i indeksami po identyfikatorze gry/sesji/ucznia;
- identyfikatory, które dziś są numerem wiersza (`row` w panelach), zastępuje stały klucz (`id`). W kontrakcie API
  pole może nadal nazywać się `row`, ale wartością jest `id`;
- karty liczone (Ranking, Klasyfikacja GP, Wyniki, Statystyki) nie są danymi źródłowymi: na nowym serwerze to
  widoki SQL albo raporty generowane na żądanie;
- stan na żywo (PropertiesService: `state`, `pstate`, gry Impo, sesje Pytań) przechodzi do Redis z czasem wygaśnięcia.

Eksport danych: każdy arkusz można pobrać jako XLSX/CSV (Plik → Pobierz). Skrypt importu na nowym serwerze czyta
karty po nazwach nagłówków, nie po pozycjach kolumn.

## 4. Kolejność migracji (proponowana)

1. **Strony:** skopiować repozytorium na własny serwer statyczny pod własną domeną i ustawić nagłówki (sekcja 6).
   Serwery nadal w Apps Script, nic poza adresem się nie zmienia.
2. **Pierwszy moduł:** najlepiej Q Test albo quiz, bo te moduły najbardziej odczuwają limit Apps Script przy dużej
   grupie (około 30 jednoczesnych wykonań na konto). Nowy serwer z tym samym kontraktem, import danych, testy e2e,
   wpis adresu w `quoz-config.js`.
3. Kolejne moduły tak samo. Arkusze mogą zostać jako kopia i raport (eksport nocny z bazy), jeśli prowadzący
   chce dalej oglądać dane w Google.

## 4a. Supabase (od grudnia 2026)

Projekt `quoz` w organizacji Supabase właściciela (plan Pro, region Frankfurt). Jeden projekt, osobne schematy:
`wspolne` (konta prowadzących, ustawienia modułów, limity żądań, dziennik dostępu), `qmatura`, `qtest` i kolejne.
Kod: `supabase/migrations/*.sql` (schemat bazy), `supabase/functions/<moduł>/` (serwery jako Edge Functions,
Deno), `supabase/functions/_shared/` (czas, limity, PIN-y). Serwer modułu to `app.ts` z funkcją `handle()`; ten sam
plik działa w Supabase i w lokalnym serwerze testowym `tests/supabase/serwer.ts`.

- **Kontrakt bez zmian.** Adres serwera: `https://<projekt>.supabase.co/functions/v1/<moduł>`, ten sam GET/POST
  `text/plain` co w Apps Script. `verify_jwt = false`, więc strony nie wysyłają żadnego klucza Supabase.
- **Dostęp do bazy ma tylko serwer** (rola `postgres` przez `SUPABASE_DB_URL`). Wszystkie tabele mają RLS bez polityk,
  role `anon` i `authenticated` nie mają uprawnień. PIN-y są haszowane (PBKDF2), nie leżą w bazie jawnym tekstem.
- **Wdrażanie wyłącznie przez GitHub Actions** (`.github/workflows/supabase.yml`) po pushu na `main`. Sekrety leżą
  tylko w ustawieniach repozytorium. Środowisko Claude nie łączy się z Supabase i nie widzi danych produkcyjnych.
- **Dziennik zdarzeń ucznia** (`qmatura.zdarzenia`): próby, samoocena, pominięcia, animacje, wejścia, serie zadań, czytanie rozwiązań, wzory, zmiany puli i ustawień,
  tylko dopisywane, z unikalnym `uid` w obrębie ucznia. Stan ucznia, karta Zgłoszenia (najnowsza samoocena zadania)
  i statystyki liczą się z dziennika; to podstawa pod odstępy powtórek i opanowanie wymagań.
- **Import i eksport.** Operacje `import` i `export` (token z sekretów funkcji `QUOZ_IMPORT_TOKEN`,
  `QUOZ_EXPORT_TOKEN`) przyjmują i zwracają karty w układzie arkusza Google. Import jednorazowo przenosi dane z arkusza
  prosto do bazy; eksport zasila arkusz raportów właściciela. Bez ustawionego tokenu obie są wyłączone.
- **Logowanie przez Google, Apple i e-mail (Q Matura, od 2026-12-10).** Supabase Auth w przepływie PKCE, po stronie przeglądarki
  `quoz-konto.js` (bez bibliotek). `login` przyjmuje token dostępu (`auth`, opcjonalnie `via` i `code`); serwer sprawdza go
  przez `GET /auth/v1/user` i szuka ucznia w `qmatura.konta` (auth_id → kod), a przy pierwszym logowaniu łączy konto z kodem
  albo z adresem e-mail wpisanym przez prowadzącego. Dalej strona pracuje z kodem ucznia, jak przed zmianą. `konta` (uczeń):
  lista, połączenie, odłączenie; `accounts` i `logowanie` (prowadzący, właściciel). `GET ?action=config` zwraca `auth`
  (adres, klucz publiczny, włączone sposoby) tylko wtedy, gdy właściciel włączył któryś sposób. Konfiguracja dostawców
  i szablony wiadomości: `docs/LOGOWANIE.md`.
- **RODO.** `exportStudent` zwraca wszystko, co serwer wie o uczniu, `delStudent` usuwa ucznia kaskadowo ze wszystkimi
  zdarzeniami i spotkaniami; kopie zapasowe Supabase znikają po 7 dniach. `wspolne.dziennik_dostepu` zapisuje
  oglądanie raportów, zmiany, usunięcia, import i eksport.

- **Q Test** (`supabase/functions/qtest/`, schemat `qtest`). Adres testu: `…/functions/v1/qtest/<skrót>` (skrót jak
  w `test/testy.js`; adres bazowy w `QUOZ_API.test`; link strony bez `?t=` pyta `GET ?action=ogolny` o test wskazany
  w panelu poleceniem `ogolny`, kolumna `qtest.testy.ogolny`, domyślnie żaden). Stan próby leży w wierszu `qtest.proby` i zmienia się pod
  blokadą tego wiersza (`select … for update`), jedną próbę na album w terminie pilnuje częściowy indeks unikalny.
  Arkusz Google zostaje miejscem redagowania i raportem: menu „QUOZ” w `test/apps_script.gs` (od v1.5) jednorazowo
  przenosi test (karty Próby i Odpowiedzi trafiają do `qtest.archiwum`), potem co minutę publikuje zmiany kart
  Sterowanie, Pytania i Uczestnicy (`publish`; ze Sterowania tylko wiersze zmienione od ostatniej publikacji, żeby nie
  nadpisać terminu i kodu ustawionych w panelu) i co 5 minut pobiera raport (`report`: Próby, Odpowiedzi, Wyniki, pola
  panelu). Obie operacje wymagają sekretu `QTEST_TOKEN`, wspólnego dla wszystkich arkuszy Q Testu właściciela.

- **Q Quiz** (moduł `v2`: Quiz, Głosowanie i opinie, Grand Prix; `supabase/functions/qquiz/`, schemat `qquiz`).
  Adres `…/functions/v1/qquiz` w `QUOZ_API.v2`; ten sam serwer obsługuje motyw świąteczny (`action=season`,
  `wspolne.ustawienia`) i licznik wejść całego QUOZ (`type: 'hit'`, tabela `wspolne.ruch`), bo `QUOZ_HUB` wskazuje
  serwer quizu. Stan gry i sesji głosowania leży w `qquiz.kv` i zmienia się pod blokadą wiersza; odpowiedzi graczy,
  dołączenia, wyniki GP i opinie zapisują się pod blokadą doradczą gracza (`pg_advisory_xact_lock`), więc gracze nie
  czekają na siebie. Pytania i tematy mają stałe `id` i pozycję `poz`; panel nadal mówi o „wierszach” (miejsce na
  liście + 1), a gra pamięta `id`. Treść redaguje się w panelu (decyzja właściciela z 2026-12-09); dochodzi
  wczytywanie pytań i tematów z pliku XLSX/CSV (`op: 'qimport' | 'pimport'`, `mode: 'append' | 'replace'`,
  walidacja jak w edytorze, błąd w jednym wierszu odrzuca cały plik). Menu „QUOZ” w `v2/apps_script.gs` jednorazowo
  przenosi wszystko (`import`: ustawienia z listami wyboru, PIN jako skrót, pytania, kategorie, tematy, wyniki,
  pseudonimy, historie, licznik wejść), potem co 5 minut przekazuje listę plików z folderu na Dysku i kartę Terminarz GP
  (`sync`) i pobiera raport (`report`: karty wyników w dawnym układzie, kopia Pytań, Kategorii i Ankiet tylko po zmianie
  w panelu). Z dowolnej karty można wysłać pytania albo tematy (`tresc`), a koniec sezonu GP i usunięcie gracza idą
  przez `gparch` i `release`. Operacje arkusza wymagają sekretu `QQUIZ_TOKEN`. Eksport historii głosowań do nowego
  arkusza Google zastępuje plik XLSX (`gexp: 0` w odpowiedzi). Zdjęcia graczy (od 2026-12-26, domyślnie wyłączone) leżą
  w `qquiz.foto` jako JPEG 320 × 320; telefon wysyła je z kodem urządzenia (`type: 'foto'`, `name`, `tok`, `img`), a serwer
  oddaje (`ids`) i usuwa (`usun`) tylko z PIN-em. `fotoPurge` kasuje zdjęcia poprzednich gier i starsze niż 24 godziny. Reakcje graczy
  (od 2026-12-26) leżą w `qquiz.reakcje`: jeden wiersz na gracza, więc limit 10 sekund sprawdza samo zapytanie (`type: 'reakcja'`,
  `name`, `tok`, `ikona`; odpowiedź podaje w `za`, za ile ms wolno wysłać następną), a stan gry z `full=1` zwraca w `rea` te
  z ostatnich 12 sekund; znikają z nową grą, najpóźniej po godzinie od wysłania przy najbliższym sprzątaniu.
  Widoki wyników (od 2026-12-26): `state&full=1` podaje w `rank` do 20 osób z polami `pp`, `pr` (punkty i miejsce przed
  ostatnim pytaniem), `ok` i `seria`, w `widok` wybór z ustawień, a przy podium `podium: {o, z}`; miejsca odsłania
  komenda `host` → `odslon`.
  Quizy bliskich (od 2026-12-26, migracja `20261226200000`): właściciel zakłada w panelu osobne quizy (`qquiz.prowadzacy`),
  a każde żądanie z `kod` dotyczy tylko jednego z nich; bez `kod` – quizu właściciela. Rozdziela je kolumna `prow`
  oraz kod w kluczach `kv`, zakresach pseudonimów i identyfikatorach gier i sesji. PIN i blokada po błędnych PIN-ach są
  osobne. Operacje `bLista`, `bDodaj`, `bPin`, `bKopia`, `bStan`, `bUsun` (z `kod_b`) działają tylko z PIN-em właściciela.
  Nieznany albo wyłączony kod daje `{ ok: 0, brak: 1 }`. Raport, przeniesienie i inne operacje arkusza pomijają te quizy.

- **Q Impo, Q Pytania, Q Fiszki** (`supabase/functions/qimpo/`, `qpytania/`, `qfiszki/`, schematy o tych samych nazwach,
  migracja `20261210150000`, wspólne części w `supabase/functions/_shared/modul.ts`). Adresy `…/functions/v1/<funkcja>`
  w `QUOZ_API.impo`, `.pytania`, `.fiszki` po przeniesieniu danych przez właściciela. Ustawienia z karty Sterowanie leżą
  w `<schemat>.kv` (`ustawienia`: etykieta → wartość, `pin`: skrót PBKDF2); menu „QUOZ” w `<moduł>/apps_script.gs` (od v2.0)
  jednorazowo przenosi dane (`import`, także z edytora: `quozPolaczZEdytora`, `quozPrzeniesZEdytora`), co minutę publikuje
  zmienione wiersze Sterowania (`publish`; w Fiszkach także całą kartę Karty) i co 5 minut pobiera raport (`report`).
  Sekrety: `QIMPO_TOKEN`, `QPYTANIA_TOKEN`, `QFISZKI_TOKEN`. Q Impo: pokój gry to jeden wiersz `qimpo.gry` z całym stanem
  w JSON pod blokadą wiersza; hasła redaguje się w panelu (`#admin`), arkusz dostaje karty Hasła i Historia rund.
  Q Pytania: każda zmiana blokuje wiersz sesji i podnosi jej wersję, odpytywanie z `v` kosztuje jedno małe zapytanie;
  autor i głosujący to skróty urządzeń jak w arkuszu; eksport do nowego arkusza Google zastępuje plik XLSX (lista sesji
  zwraca `gexp: 0`). Q Fiszki: karty redaguje się w arkuszu, grupy i dostęp w panelu; dawne skróty PIN-ów uczestników
  działają do pierwszego logowania, potem zastępuje je PBKDF2; import z quizu czyta `qquiz.pytania`, a karty dodane
  importem dopisują się w arkuszu przy raporcie (publikacja z arkusza ich nie usuwa, bo arkusz ma je już u siebie).

- **Q Koło** (`supabase/functions/qkolo/`, schemat `qkolo`, adres `…/functions/v1/qkolo` w `QUOZ_API.kolo`, od 2026-12-11).
  Bez arkusza Google: treść zadań, rozwiązania i slajdy leżą w bazie, bo repozytorium jest publiczne. Panel sprawdza PIN
  właściciela z `wspolne.prowadzacy`. Uczeń dostaje zadania bez klucza, rozwiązanie dopiero po odsłonięciu, obrazy slajdów
  przez przepustkę z `qkolo.odnosniki` i tylko do granicy odsłonięcia (`prezentacje.widoczne_do`). Tablica (`GET board`)
  zwraca same liczby. Odpytywanie ucznia co 3,5 s kosztuje jedno zapytanie, gdy wersja grupy (`qkolo.zajecia.wersja`) się
  nie zmieniła. Konta wygasłe dawniej niż okres przechowywania (domyślnie 30 dni) serwer usuwa sam. Opis: `docs/Q_KOLO.md`.

- **Q Impreza** (`supabase/functions/qimpreza/`, schemat `qimpreza`, adres `…/functions/v1/qimpreza` w `QUOZ_API.impreza`, od 2026-12-16).
  Bez arkusza Google. Wydarzenie zakłada właściciel (PIN z `wspolne.prowadzacy`); gospodarz wchodzi kodem wydarzenia i PIN-em
  wydarzenia (`wydarzenia.pin_hash`) i widzi tylko je. Gość uwierzytelnia się kodem wydarzenia i osobistym kodem z fragmentu
  adresu (`#g=…`); zły i nieistniejący kod dają ten sam błąd, z limitem prób na adres. Odczyty publiczne (`wydarzenie`, `sala`,
  `logo`) nie zawierają gości. Limit miejsc w zadaniu pilnuje transakcja z blokadą wiersza zadania. Logo w `qimpreza.loga`
  (do 200 KB, SVG bez skryptów, odpowiedź z nagłówkiem CSP `sandbox`). Wydarzenie po `usun_po` (domyślnie termin + 30 dni) serwer
  usuwa kaskadowo. Eksport pytań to wiersze karty Pytania Quizu (A–P); test sprawdza je funkcją `normQ` serwera Quizu.
  Powiadomienie gospodarza o odpowiedzi gościa: `POST https://api.resend.com/emails` z sekretem `RESEND_API_KEY` (bez klucza
  albo adresu w `wydarzenia.powiadom` nic nie wychodzi; limit 5 s, błąd tylko w dzienniku funkcji). Wiadomość zawiera imię gościa,
  odpowiedź, liczbę osób, jedzenie i uwagę, więc Resend jest podmiotem przetwarzającym. Ten sam tekst idzie GET-em do
  `api.callmebot.com/whatsapp.php` na numery z `wydarzenia.whatsapp` (klucz CallMeBot zapisany przy wydarzeniu, nie wraca do przeglądarki).
  Ciekawostki i pytania gościa to osobne wpisy (dodanie w transakcji z blokadą wiersza gościa, poprawa i usunięcie po `id`),
  najwyżej tyle, ile osób w odpowiedzi (para co najmniej 2), więc kilka osób z jednego linku nie nadpisuje sobie wpisów.

- **Źródła wejść** (`quoz-zrodla.js`, tabela `qgra.wejscia`, od 2027-01). Dopisek `?z=miejsce` w adresie i etapy liczone jako dzienne sumy
  (`dzien`, `zrodlo`, `krok`, `ile`). Bez identyfikatora osoby lub urządzenia i bez zapisu w przeglądarce, więc powrotów nie rozpoznajemy.
  Przeglądarka zgłasza etapy `strona`, `wybor` i `quiz`, a `gra`, `start` i `koniec` liczy serwer. Zestawienie, limit czynnych gier i przerwa
  (`qgra.ustawienia`): `nowy/zrodla/`, PIN właściciela.
- **Gra dla bliskich** (`supabase/functions/qgra/`, schemat `qgra`, adres `…/functions/v1/qgra` w `QUOZ_API.gra`, od 2027-01). Grę zakłada
  każdy, bez PIN-u, dlatego: limit 20 gier na godzinę z adresu i 500 łącznie, 20 osób w grze, kody sześcioznakowe z `kodLimit`, klucze graczy
  w bazie jako skróty, gra niedostępna po 24 godzinach i wtedy usuwana. Czas, punkty i koniec pytania liczy serwer; poprawna odpowiedź
  wychodzi z serwera dopiero po zakończeniu pytania. Z `qquiz.pytania` korzysta tylko do odczytu.
- **Q Regaty** (`supabase/functions/qregaty/`, schemat `qregaty`, adres `…/functions/v1/qregaty` w `QUOZ_API.regaty`, od 2026-12-27).
  Bez arkusza Google. Etap 1: jedyną rolą jest właściciel (PIN z `wspolne.prowadzacy`), publicznych odczytów z danymi nie ma. Tabele:
  `starty` (stały `klucz` RRRR-NN; ponowne wczytanie pliku trafia w ten sam wiersz), `notatki` (przy starcie albo samodzielne,
  `poziom` dla przyszłych widoków załogi i sekcji), `miejsca` (położenie miejscowości spoza listy w `regaty/mapa.js`). Każde
  polecenie oddaje cały pamiętnik, a strona trzyma jego kopię w `localStorage.qr_dane` do czytania bez zasięgu. Dane startów
  i nazwiska nie trafiają do repozytorium: właściciel wczytuje je z pliku CSV w panelu. Imiona i nazwiska załogi można poprawić
  albo usunąć we wszystkich startach jednym poleceniem (`osoba`). PESEL-i ani danych kontaktowych moduł nie przyjmuje.
  Podgląd współgospodarza (`type: podglad`): kod wydarzenia i 16-znakowy kod z `wydarzenia.podglad` (fragment adresu), ten sam
  limit błędnych prób co u gości; zwraca odpowiedzi, uwagi, jedzenie i zadania gości, bez ich kodów, pytań i ciekawostek.

## 5. Model bezpieczeństwa

Strony są publiczne, a wszystkie decyzje zapadają na serwerze. Zasady obowiązujące przy każdej zmianie:

1. **Telefon nie dostaje nic, czego nie wolno mu wiedzieć** (np. poprawnych odpowiedzi w Q Test, hasła impostora).
2. **Każda operacja prowadzącego sprawdza PIN na serwerze** przez `qsecPin_`: blokada po 10 błędach w 10 minut,
   pusty PIN oznacza zamknięty panel. PIN prowadzącego: co najmniej 8 cyfr. Na nowym serwerze warto przejść na
   hasło z kontem i sesją (np. ciasteczko HttpOnly), zachowując `pin` w kontrakcie dla zgodności.
3. **Dane od uczestników są niezaufane.** Na stronach wyświetla się je wyłącznie przez `esc()` (neutralizacja HTML,
   łącznie z apostrofem). Na serwerze wszystko, co trafia do arkusza, przechodzi przez `qsecCell_`/`qsecRow_`/
   `qsecRows_` (tekst zaczynający się od `= + - @` nie staje się formułą). Na nowym serwerze: zapytania
   parametryzowane do bazy i ta sama neutralizacja przy eksporcie do CSV/XLSX.
   Na Supabase PIN sprawdza `probaPin` (`_shared/wspolne.ts`, od 2026-12-27): próba jest zliczana przed sprawdzeniem i zwracana
   po trafieniu, więc żądania równoległe nie omijają limitu. Liczniki: 10 na adres (`cf-connecting-ip`) i 50 łącznie w 10 minut;
   urządzenie prowadzącego (pole `dev`, losowy identyfikator z `quoz-config.js`, w bazie skrót na 90 dni) ma własne 10 prób.
   Uczestnik Fiszek: 8 na adres i 16 łącznie, uczeń Koła: 5 i 10. Kody uczniów, kody grup i zaproszeń (`kodLimit`, `kodZly`): zliczane
   tylko błędne, 30 na adres i 300 łącznie. Nowe miejsce z PIN-em musi korzystać z `probaPin`. Test: `tests/supabase/limity_test.js`.
4. **Limity:** `qsecGate_` ogranicza rozmiar żądania (250 kB) i liczbę zapisów na minutę dla całego modułu (900),
   a moduły mają własne limity (pytania z urządzenia, próby logowania, odstęp między pytaniami). Na nowym serwerze:
   limit na adres IP i na urządzenie (np. w reverse proxy) zamiast jednego globalnego licznika.
5. **Biblioteki z `vendor/`**, nie z CDN. Nowe biblioteki dodaje się tak samo (vendor/README.md).
6. **Panele nie dają się osadzić w cudzej stronie** (`quoz-config.js`; docelowo nagłówek, sekcja 6) i nie są
   indeksowane (`<meta name="robots" content="noindex">`, `robots.txt`; ten ostatni zacznie działać dopiero pod
   własną domeną, bo na GitHub Pages liczy się plik w katalogu głównym konta).
7. **Dane osobowe** (Q Matura, dane uczestnika w quizie, numery albumów w Q Test) są tylko w arkuszach i nie trafiają
   do publicznych odpowiedzi. Arkusze udostępnia się wyłącznie prowadzącemu.

Wspólna warstwa `QSEC` jest identyczna we wszystkich `apps_script.gs` (koniec pliku). Zmieniając ją, trzeba zmienić
wszystkie kopie.

## 6. Nagłówki na własnym hostingu

GitHub Pages nie pozwala ich ustawić; na własnym serwerze należy dodać (przykład dla nginx):

```
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
add_header X-Content-Type-Options "nosniff" always;
add_header X-Frame-Options "SAMEORIGIN" always;   # Q Matura osadza własne pomoce dydaktyczne (pomoce.html) w ramce
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header Permissions-Policy "camera=(), microphone=(), geolocation=()" always;
add_header X-Robots-Tag "noindex, nofollow" always;
add_header Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https:; media-src 'self' https:; connect-src 'self' https://script.google.com https://script.googleusercontent.com https://api.quoz.pl; frame-ancestors 'self'" always;
```

`'unsafe-inline'` jest potrzebne, dopóki skrypty stron są w plikach HTML. Docelowo warto je wydzielić do plików `.js`
i usunąć tę zgodę. Czcionki Google można też przenieść do `vendor/`, wtedy z CSP znikają domeny Google.

## 5a. Ochrona treści Q Matury (od 2026-12-28)

Zadania z rozwiązaniami i opowieściami leżą w bazie (`qmatura.arkusze`, jeden wiersz na arkusz) i wydaje je serwer: `POST {type: 'arkusz', id, code}`
uczniowi z czynnym dostępem albo `{type: 'admin', op: 'arkusz', id, pin, login}` prowadzącemu. Odpowiedź: `{ok: 1, h, ark}`, gdzie `h` to skrót pliku
z `katalog.json`. Odmowa ma `odm: 1`, brak arkusza w bazie `brak: 1`. Kolumna `uczniowie.pakiet`: `null` – bez ograniczeń (wszyscy dotychczasowi uczniowie
i konta zakładane przez prowadzących), `PP` – tylko poziom podstawowy, `PR` – oba. Limit: 300 pobrań na ucznia dziennie (sam licznik, bez zapisu,
co pobrano). Publiczne zostają `katalog.json` (metadane), `content.json`, wzory, podstawy, ciekawostki, „Znajdź błąd” i „Rozpoznaj metodę”.

Źródłem treści są pliki `matura/data/arkusze/*.json`; po pushu na `main` wgrywa je do bazy krok „Arkusze Q Matury do bazy” w `supabase.yml`
(`matura/narzedzia/wgraj.py`). Strona (`loadSheet` w `matura/index.html`) pamięta pobrane arkusze w Cache API, żeby działały bez połączenia;
kasuje je wylogowanie. Od 2027-01-01 tych plików nie ma na publikowanych stronach, są jeszcze
w publicznym repozytorium i jego historii; pełna ochrona wymaga jego ukrycia. Test: `tests/e2e_matura_ochrona.py`.

**Publikacja stron bez płatnych treści (od 2027-01-01).** `.github/zestaw.mjs` składa `dist/pages` w tym samym układzie katalogów, więc adresy
pod `/quoz/` się nie zmieniają. Pomija arkusze i opowieści, serwery, testy, dokumentację, narzędzia, skrypty Apps Script i pliki README. Budowanie kończy się
błędem, gdy publikowany plik zawiera rozwiązanie albo opowieść z arkuszy (wyjątek: jedno zadanie w prototypie `matura/mowione/`), gdy strona odsyła do pliku
spoza zestawu albo gdy w repozytorium pojawi się nowy katalog główny lub nieznany rodzaj pliku; wtedy trzeba zdecydować, czy ma być publiczny.
Workflow `pages.yml` publikuje zestaw po każdym pushu na `main`; gdy kontrola się nie powiedzie, zostaje poprzednia wersja stron.
`matura/narzedzia/domena/buduj.mjs` pomija te same dwa katalogi w `app.qmatura.pl`. Adres aplikacji z dopiskiem `?serwer` wyłącza pamięć urządzenia
i plik zapasowy, więc pokazuje, czy serwer wydaje zadania.

Zostało ukrycie repozytorium: GitHub Pro, potem zmiana na prywatne (robi to właściciel), a po niej sprawdzenie, czy działa Pages i czy Cloudflare
oraz środowisko „produkcja” mają dostęp.

## 6a. Q Matura pod qmatura.pl (w przygotowaniu, od 2026-12-23)

Domena `qmatura.pl` (OVHcloud, DNS w Cloudflare): `qmatura.pl` – strona sprzedażowa, `app.qmatura.pl` – aplikacja, formularz i panel. Oba adresy obsługuje
Cloudflare Workers (same pliki statyczne) z tego samego repozytorium: gałąź `main`, Build command `node matura/narzedzia/domena/buduj.mjs`,
Deploy command `npx wrangler deploy -c matura/narzedzia/domena/<aplikacja albo strona>.jsonc`:

| Projekt | Katalog wynikowy | Domena |
|---|---|---|
| `qmatura-app` | `dist/aplikacja` | `app.qmatura.pl` |
| `qmatura-strona` | `dist/strona` | `qmatura.pl` |

Panel prowadzącego: `app.qmatura.pl/panel` (przekierowanie na `/#admin`), bo pod nową domeną nie ma strony głównej QUOZ z „Wejściem dla prowadzących”.

Skrypt kopiuje `matura/` do katalogu głównego domeny, dokłada wspólne pliki i `vendor/`, a adresy podmienia tylko w kopii, więc strony na GitHub Pages
działają bez zmian. Jeżeli w źródłach zmieni się podmieniany adres albo powstanie odwołanie do pliku spoza kopii, budowanie kończy się błędem i na
domenie zostaje poprzednia wersja. Dane przeglądarki (kod ucznia, kolejka wyników, zakreślenia, PIN) są przypisane do adresu. `matura/przenosiny.js`
czeka, aż niewysłane wyniki trafią na serwer, sprawdza, czy nowy adres odpowiada, i przekazuje kod, ustawienia i zakreślenia we fragmencie adresu (po `#`).
Nowy adres przyjmuje je tylko od `mstyborski.github.io` i od razu usuwa z paska. PIN-y i loginy nie są przenoszone. Aplikacja otwarta z ikony pokazuje
wiadomość z nowym adresem i kodem ucznia.

