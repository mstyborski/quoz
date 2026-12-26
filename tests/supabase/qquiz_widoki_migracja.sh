#!/usr/bin/env bash
# Migracja domyślnych widoków wyników Q Quizu: zapisana „Lista” przechodzi na nowe widoki (także w quizie bliskiej osoby), inne wybory zostają.
# Użycie: bash tests/supabase/qquiz_widoki_migracja.sh   (wymaga DATABASE_URL z tests/supabase/uruchom.sh; niczego nie zapisuje w bazie)
set -euo pipefail
cd "$(dirname "$0")/../.."
M=supabase/migrations/20261226210000_qquiz_widoki_domyslne.sql
W=$(psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -qAt <<SQL
begin;
delete from qquiz.kv;
insert into qquiz.kv (klucz, v) values
  ('ustawienia', '[{"section":"S"},{"label":"Nazwa quizu","value":"Lista"},{"label":"Ranking w trakcie gry","value":"Lista","opts":["Lista"]},{"label":"Wyniki na przerwie","value":"Lista"},{"label":"Wynik końcowy","value":"Lista"}]'),
  ('abcde/ustawienia', '[{"label":"Ranking w trakcie gry","value":"Wyścig"},{"label":"Wynik końcowy","value":"Lista"}]'),
  ('fghij/ustawienia', '[]'), ('tresc', '"Lista"');
\i $M
select klucz || '=' || coalesce((select string_agg(coalesce(o->>'value', o->>'section'), ',' order by n) from jsonb_array_elements(case when jsonb_typeof(v) = 'array' then v else '[]' end) with ordinality e(o, n)), v::text) from qquiz.kv order by klucz;
rollback;
SQL
)
[[ "$W" == $'abcde/ustawienia=Wyścig,Podium\nfghij/ustawienia=[]\ntresc="Lista"\nustawienia=S,Lista,Wieżowce,Reflektory,Podium' ]] && echo "ok   migracja domyślnych widoków" || { echo "FAIL migracja domyślnych widoków: $W"; exit 1; }
