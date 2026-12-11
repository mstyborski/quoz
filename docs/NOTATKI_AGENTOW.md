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
