# Testy lokalne

Wszystkie moduły naraz: `bash tests/wszystkie.sh` (wybrane: `bash tests/wszystkie.sh matura test`). Skrypt sam uruchamia mocki na portach 8787–8792 i korzysta z bibliotek z `vendor/`. Q Maturę sprawdza na serwerze Supabase (`tests/supabase/uruchom.sh`, potrzebne Postgres 16 i Deno), bo jej arkusz jest już tylko raportem i stary serwer nie zna nowych funkcji; mock matury na 8791 służy już tylko testowi zabezpieczeń.

PIN 1213 w danych testowych dotyczy wyłącznie lokalnego mocka. PIN-y w prawdziwych arkuszach muszą być inne (co najmniej 8 cyfr), bo to repozytorium jest publiczne.

Mock uruchamia prawdziwy `v2/apps_script.gs` w Node na arkuszu w pamięci (`fixture.json`)
i serwuje `v2/index.html` z adresem serwera podmienionym na lokalny.

```
node tests/server.js 8787          # http://localhost:8787/v2/  (#tv, #gp, #admin; PIN 1213)
python3 tests/e2e_live.py          # gra na żywo: podwójne kliknięcie, utracone żądanie, potwierdzenia
python3 tests/e2e_admin.py         # panel #admin: ustawienia, pytania, blokady w trakcie gry
python3 tests/e2e_security.py      # zabezpieczenia: formuły, blokada PIN-u, XSS w Q Maturze, ramki (potrzebny też serwer matury na 8791)
```

Wymagania: Node 18+, Python 3 z pakietem `playwright` i przeglądarką Chromium.
Pomocnicze adresy mocka: `/__reset`, `/__sheet?n=<karta>`, `/__set?label=..&value=..`, `/__fail?n=1`
(kolejne żądanie z odpowiedzią kończy się błędem 500).

Te same testy Quizu i Głosowań na serwerze Supabase (`supabase/functions/qquiz`, Postgres 16 lokalnie, Deno), razem
z testem zabezpieczeń, grą na żywo 65 graczy naraz przez HTTP i współpracą z arkuszem (przeniesienie, raport, wysyłanie
pytań z karty, wczytywanie z pliku, Grand Prix). Serwer testowy udostępnia te same adresy pomocnicze; `/__sheet` zwraca
karty z raportu dla arkusza. Zmienna `QQ_DENO=1` pomija w testach to, czego serwer w bazie celowo nie robi (eksport do
nowego arkusza Google, PIN w karcie Sterowanie).

```
bash tests/supabase/uruchom.sh limity          # limity prób PIN-ów i kodów we wszystkich modułach oraz panel w przeglądarce (około minuty)
bash tests/supabase/uruchom.sh qquiz          # serwer tests/supabase/serwer_qquiz.ts na 8796: 8 testów e2e, e2e_security, obciazenie_qquiz.js, qquiz_arkusz_test.js
QQ_TESTY="e2e_live e2e_admin" bash tests/supabase/uruchom.sh qquiz   # tylko wybrane testy e2e (i testy z bazą)
bash tests/supabase/uruchom.sh qquiz serwer   # tylko baza i serwer: http://localhost:8796/v2/
```

Q Impo, Q Pytania i Q Fiszki na serwerach Supabase (`supabase/functions/qimpo`, `qpytania`, `qfiszki`): te same testy
e2e co na mocku (serwer `tests/supabase/serwer_moduly.ts`, porty 8797–8799, `/__sheet` zwraca karty z raportu,
`/__wipe` pozwala przenieść dane jeszcze raz), współpraca z arkuszem (`moduly_arkusz_test.js`: prawdziwy Apps Script
na mocku przenosi dane z edytora, publikuje Sterowanie i Karty, pobiera raport) i obciążenie (`obciazenie_moduly.js`:
40 graczy Impo, 65 osób w sesji pytań, 65 uczestników fiszek naraz).

```
bash tests/supabase/uruchom.sh moduly          # e2e_impo, e2e_pytania, e2e_fiszki, e2e_fiszki_nowe, arkusz ↔ baza, obciążenie
# Funkcje tylko serwera Supabase (punkty w Impo, przeniesienie pytań, talie w panelu Fiszek) testy sprawdzają przy QQ_DENO=1.
bash tests/supabase/uruchom.sh moduly serwer   # tylko baza i serwery: http://localhost:8797/impo/ :8798/pytania/ :8799/fiszki/
```

## Q Impo

```
GS=impo/apps_script.gs FIX=tests/impo_fixture.json node tests/server.js 8788   # http://localhost:8788/impo/  (#host, #admin; PIN 1213)
python3 tests/e2e_impo.py http://localhost:8788 [katalog_na_zrzuty]          # QRJS=<ścieżka do qrcode.min.js> rysuje kody QR bez CDN
python3 tests/e2e_impo_jeden.py http://localhost:8788 [katalog_na_zrzuty]    # gra na jednym telefonie (#jeden): imiona, karty po kolei, kto zaczyna
```

## Q Fiszki

```
GS=fiszki/apps_script.gs FIX=tests/fiszki_fixture.json node tests/server.js 8789   # http://localhost:8789/fiszki/  (#admin; PIN 1213)
python3 tests/e2e_fiszki.py http://localhost:8789 [katalog_na_zrzuty]             # KATEX=<katalog katex/dist> renderuje wzory bez CDN
```

## Q Pytania

```
GS=pytania/apps_script.gs FIX=tests/pytania_fixture.json node tests/server.js 8790   # http://localhost:8790/pytania/  (#host; PIN 1213)
python3 tests/e2e_pytania.py http://localhost:8790 [katalog_na_zrzuty]
```

## Historia głosowań i opinii

```
node tests/server.js 8787
XLSXJS=<ścieżka do xlsx.full.min.js> python3 tests/e2e_hist.py http://localhost:8787 [katalog_na_zrzuty]   # bez XLSXJS pomija test pliku XLSX
python3 tests/e2e_quiz_foto.py http://localhost:8796 [katalog_na_zrzuty]   # zdjęcia graczy; tylko serwer Supabase (uruchom.sh qquiz)
python3 tests/e2e_quiz_reakcje.py http://localhost:8796 [katalog_na_zrzuty]   # reakcje graczy na ekranie sali; tylko serwer Supabase
python3 tests/e2e_quiz_wyniki.py http://localhost:8796 [katalog_na_zrzuty]   # widoki wyników na ekranie sali; tylko serwer Supabase (uruchom.sh qquiz)
python3 tests/e2e_quiz_bliscy.py http://localhost:8796 [katalog_na_zrzuty]   # quizy bliskich: zaproszenie, dwie gry naraz, menu; tylko serwer Supabase
node tests/supabase/qquiz_bliscy_test.js http://localhost:8796   # quizy bliskich: rozdzielenie danych i uprawnień (API)
bash tests/supabase/qquiz_widoki_migracja.sh   # migracja domyślnych widoków wyników (uruchamia ją uruchom.sh qquiz)
QQ_TESTY=e2e_quiz_start bash tests/supabase/uruchom.sh qquiz   # dżingiel, użyte pytania, rozmiar pytania (tylko serwer Supabase)
```

## Q Matura

```
GS=matura/apps_script.gs FIX=tests/matura_fixture.json node tests/server.js 8791   # http://localhost:8791/matura/?k=ABC234  (#admin; PIN 1213)
MARKED=<ścieżka do marked.min.js> KATEX=<katalog katex/dist> python3 tests/e2e_matura.py http://localhost:8791 [katalog_na_zrzuty]   # bez MARKED tylko testy API
```

Mock Q Matury pokazuje stan sprzed przenosin na Supabase: `e2e_matura.py` i `e2e_matura_poziomy.py` sprawdzają funkcje, których stary serwer nie ma (limit uczniów nauczyciela, zmiana imienia), więc na mocku nie przechodzą. Właściwe testy Q Matury to zestaw Supabase poniżej.

Ten sam test na serwerze Supabase (Postgres 16 lokalnie, Deno; bez Dockera i bez połączenia z Supabase):

```
bash tests/supabase/uruchom.sh           # baza z supabase/migrations, serwer tests/supabase/serwer.ts na 8794: e2e_matura, import, logowanie, poziomy, odświeżanie, minuta oddechu, prośby o dostęp (e2e_matura_nabor), kalendarz właściciela (e2e_matura_kalendarz), „Powrót do przeszłości” (e2e_matura_przeszlosc)
bash tests/supabase/uruchom.sh serwer    # tylko baza i serwer: http://localhost:8794/matura/?k=ABC234
bash tests/supabase/uruchom.sh logowanie [katalog_na_zrzuty]   # logowanie przez Google, Apple i e-mail (tests/e2e_matura_logowanie.py)
```

Serwer testowy wykonuje ten sam kod co Edge Function (`supabase/functions/qmatura/app.ts`). `/__reset` wczytuje
`tests/matura_fixture.json` przez import z arkusza, a `/__sheet` zwraca karty z eksportu do arkusza. Pod `/auth/v1` działa
atrapa Supabase Auth (PKCE, wiadomość z linkiem i kodem); `/__auth?email=…&prov=…` ustala tożsamość przy następnym logowaniu,
`/__auth/mail?email=…` zwraca ostatnią „wysłaną” wiadomość.

## Q Test

```
GS=test/apps_script.gs FIX=tests/test_fixture.json node tests/server.js 8792   # http://localhost:8792/test/  (#host; PIN 1213)
KATEX=<katalog katex/dist> python3 tests/e2e_test.py http://localhost:8792 [katalog_na_zrzuty]   # test limitu czasu uruchamia drugi mock na porcie 8793
python3 tests/e2e_nav.py http://localhost:8792                   # wspólne menu: tryb uczestnika i prowadzącego (ten sam mock)
python3 tests/e2e_strona.py [katalog_na_zrzuty]                   # nowa strona główna (nowy/strona/), własny serwer plików, bez mocka
bash tests/supabase/nowy.sh                                          # nowy QUOZ (nowy/) na serwerach Q Testu, Quizu, Impo i Pytań
node tests/obciazenie_test.js [65]   # symulacja kolokwium: wywołania usług Google na żądanie i kompletność kart (bez mocka HTTP)
```

Ten sam test na serwerze Supabase, razem z kolokwium 65 osób naraz przez HTTP i współpracą z arkuszem (przeniesienie,
publikacja, raport):

```
bash tests/supabase/uruchom.sh qtest          # serwer tests/supabase/serwer_qtest.ts na 8795, e2e_test.py, obciazenie_qtest.js, qtest_arkusz_test.js
bash tests/supabase/uruchom.sh qtest serwer   # tylko baza i serwer: http://localhost:8795/test/
```

Żądania uczestników Q Testu nie piszą do arkusza. Karty Próby, Odpowiedzi i Wyniki uzupełnia paczkami panel prowadzącego
(przy każdym odświeżeniu, co 8 s), menu arkusza, a gdy panel jest zamknięty, jedno żądanie uczestnika co 90 s. Testy, które
czytają arkusz po działaniach uczestnika, najpierw wywołują `host('state')`.

## Q Impreza

Serwer `supabase/functions/qimpreza` na lokalnym Postgresie (port 8801, PIN właściciela 1213 tylko w danych testowych):

```
bash tests/supabase/uruchom.sh qimpreza          # qimpreza_test.js (API: limit zadań przy jednoczesnych zapisach, terminy, jedno pytanie,
                                                 # usuwanie), plik do Quizu przez normQ Quizu, e2e_impreza.py (panel, gość na iPhonie, ekran sali)
IMPREZA_SHOTS=/tmp/zrzuty bash tests/supabase/uruchom.sh qimpreza   # to samo ze zrzutami ekranu
bash tests/supabase/uruchom.sh qimpreza serwer   # tylko baza i serwer: http://localhost:8801/impreza/#admin
```

## Q Regaty

Serwer `supabase/functions/qregaty` na lokalnym Postgresie (port 8802, PIN właściciela 1213 i zmyślone osoby, tylko dane testowe):

```
bash tests/supabase/uruchom.sh qregaty           # qregaty_test.js (API: dostęp, starty, notatki, wczytanie pliku, osoby, miejsca),
                                                 # e2e_regaty.py (telefon: pamiętnik, mapa, plik, praca bez sieci, skórki)
REGATY_SHOTS=/tmp/zrzuty bash tests/supabase/uruchom.sh qregaty     # to samo ze zrzutami ekranu
bash tests/supabase/uruchom.sh qregaty serwer    # tylko baza i serwer: http://localhost:8802/regaty/
```

## Gra dla bliskich (`nowy/gra/`)

Serwer `supabase/functions/qgra` na lokalnym Postgresie (port 8803, zmyślone pytania):

```
bash tests/supabase/uruchom.sh qgra             # qgra_test.js (API), e2e_gra.py (cztery telefony i ekran sali, trzy style) i e2e_zrodla.py (źródła wejść)
GRA_SHOTS=/tmp/zrzuty bash tests/supabase/uruchom.sh qgra     # to samo ze zrzutami ekranu (katalog musi istnieć)
bash tests/supabase/uruchom.sh qgra serwer      # tylko baza i serwer: http://localhost:8803/nowy/gra/
```
