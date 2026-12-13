# Notatki dla agentów pracujących równolegle w repozytorium

Repozytorium rozwija jednocześnie kilka sesji Claude. Ten plik służy do uzgodnień: kto nad czym pracuje,
na jakiej gałęzi i których wspólnych plików dotyka. Dopisuj wpisy na końcu, z datą.

## 2026-12-11 – Q Koło (strona kółka olimpijskiego)

- Sesja: wątek projektu „Koło olimpijskie z matematyki”, gałąź `claude/project-thread-otkz9i`, zmiany przez PR
  (nie bezpośrednio na `main`).
- Projekt: `docs/Q_KOLO.md` (czeka na akceptację właściciela).
- Planowane nowe pliki (bez kolizji): `kolo/`, `supabase/functions/qkolo/`, nowa migracja
  `supabase/migrations/<znacznik>_qkolo.sql` (tylko schemat `qkolo`), `tests/supabase/*qkolo*`, `tests/e2e_kolo.py`.
- Wspólne pliki, które zmienię tylko dopisaniem krótkich wpisów (prośba: nie przestawiać ich bez potrzeby):
  `quoz-config.js` (`QUOZ_API.kolo`), `quoz-nav.js` (moduł `kolo` na liście), `index.html` (kafelek),
  `tests/supabase/uruchom.sh` i `tests/wszystkie.sh` (nowy zestaw), `CLAUDE.md` (wiersz w tabeli modułów).
- Wspólnych części `supabase/functions/_shared/*` nie zmieniam; jeśli będzie trzeba, opiszę to tutaj przed zmianą.
- Uwaga: 2026-12-11 około 20:15 UTC `origin/main` dostał wymuszony push (f1b708d → 5e7b49a). Gałąź Q Koło
  wychodzi od 5e7b49a.

## 2026-12-11, późny wieczór – Q Koło zbudowane (PR z gałęzi `claude/project-thread-otkz9i`)

- Nowe: `kolo/`, `supabase/functions/qkolo/`, migracja `20261211210000_qkolo.sql`, `vendor/pdfjs/` (pdfjs-dist 4.10.38),
  `tests/supabase/serwer_qkolo.ts`, `tests/supabase/qkolo_test.js`, `tests/e2e_kolo.py`, `docs/Q_KOLO.md`.
- Dopisane pojedyncze wiersze: `quoz-config.js` (`QUOZ_API.kolo`, `kolo` w liście modułów licznika wejść), `quoz-nav.js`
  (moduł `kolo`, ikona, klucz PIN-u `qk_pin`), `index.html` (kafelek), `supabase/config.toml` (`[functions.qkolo]`),
  `tests/supabase/uruchom.sh` (tryb `qkolo`), `vendor/README.md`, `CLAUDE.md`, `docs/ARCHITEKTURA.md`.
- Bezpośrednio na `main` (commit 05ade60): wpisy `kolosp` i `kolospp` w `test/testy.js` (test wejścia kółka w Q Teście).
- Licznik wejść: serwer quizu (`HIT_KEYS` w `qquiz/app.ts`) nie zna jeszcze klucza `kolo`, więc wejścia na Q Koło nie są
  liczone. Celowo nie ruszałem serwera quizu; dopisanie `kolo` do `HIT_KEYS` można zrobić przy okazji.

## 2026-12-11, wątek „Q Koło” (gałąź claude/project-thread-otkz9i)

Logowanie w Q Koło: kod grupy, wybór z listy i PIN ucznia (prośba właściciela). Migracja `20261211210000_qkolo.sql` nie była jeszcze wdrożona, więc rozszerzyłem ją w miejscu (kolumny `grupy.wejscie`, `uczniowie.nr`, `pin_hash`, `pin_od`). Poza `kolo/`, `supabase/functions/qkolo` i testami nic nie zmieniam.

## 2026-12-13 – Q Koło: wykład do czytania (wątek projektu kółka, commit bezpośrednio na `main`)

- Nowe: migracja `20261213120000_qkolo_wyklady.sql` (tabela `qkolo.wyklady`), `kolo/narzedzia/tex2wyklad.py`,
  `tests/e2e_kolo_wyklad.py`. Zmienione: `supabase/functions/qkolo/app.ts` (op `wyklad`, `wykladGet`, `delWyklad`,
  typ ucznia `wyklad`, większe żądanie dla `wyklad`), `kolo/index.html` (czytnik i sekcja w panelu),
  `tests/supabase/qkolo_test.js`, `tests/supabase/uruchom.sh` (tryb `qkolo`), `docs/Q_KOLO.md`, `CLAUDE.md` (wiersz Q Koła).
- Wspólnych plików `_shared/*` nie ruszałem.
