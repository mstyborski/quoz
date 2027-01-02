#!/usr/bin/env bash
# Uruchamia wszystkie testy end-to-end QUOZ: moduły v2, impo, fiszki, pytania i test na lokalnych mockach Apps Script,
# Q Maturę na serwerze Supabase (tests/supabase/uruchom.sh: lokalny Postgres 16 i Deno), bo jej arkusz jest już tylko raportem.
# Użycie: bash tests/wszystkie.sh            (wszystkie moduły)
#         bash tests/wszystkie.sh matura     (tylko wybrane: v2 impo fiszki pytania matura test)
# Wymagania: Node 18+, Python 3 z pakietem playwright i przeglądarką Chromium; dla Q Matury Postgres 16 i Deno.
set -u
cd "$(dirname "$0")/.."
export KATEX=vendor/katex MARKED=vendor/marked.min.js QRJS=vendor/qrcode.min.js XLSXJS=vendor/xlsx.full.min.js

declare -A GS=([v2]=v2/apps_script.gs [impo]=impo/apps_script.gs [fiszki]=fiszki/apps_script.gs [pytania]=pytania/apps_script.gs [test]=test/apps_script.gs)
declare -A FIX=([v2]=tests/fixture.json [impo]=tests/impo_fixture.json [fiszki]=tests/fiszki_fixture.json [pytania]=tests/pytania_fixture.json [test]=tests/test_fixture.json)
declare -A PORT=([v2]=8787 [impo]=8788 [fiszki]=8789 [pytania]=8790 [test]=8792)
declare -A TESTS=(
  [v2]="e2e_live e2e_admin e2e_kinds e2e_open e2e_freerank e2e_quiz_powrot e2e_teams e2e_poll e2e_hist"
  [impo]="e2e_impo e2e_impo_jeden" [fiszki]="e2e_fiszki" [pytania]="e2e_pytania"
  [test]="e2e_test e2e_profil e2e_nav")
MODS=${*:-"v2 impo fiszki pytania matura test"}

PIDS=(); trap 'kill ${PIDS[@]} 2>/dev/null' EXIT
start() { GS=${GS[$1]} FIX=${FIX[$1]} node tests/server.js ${PORT[$1]} >/tmp/quoz_mock_$1.log 2>&1 & PIDS+=($!); }
# mock matury na 8791 jest potrzebny już tylko testowi bezpieczeństwa (XSS w Q Maturze, obok serwera v2)
startm() { GS=matura/apps_script.gs FIX=tests/matura_fixture.json node tests/server.js 8791 >/tmp/quoz_mock_matura.log 2>&1 & PIDS+=($!); }
for m in $MODS; do [[ $m == matura ]] || start $m; done
[[ " $MODS " == *" v2 "* ]] && startm
sleep 2

FAIL=0; SUMMARY=()
run() { local name=$1 url=$2; echo "=== $name"
  if python3 tests/$name.py $url; then SUMMARY+=("ok    $name"); else SUMMARY+=("BŁĄD  $name"); FAIL=1; fi
  curl -s "$url/__reset" >/dev/null 2>&1; }
for m in $MODS; do [[ $m == matura ]] && continue; for t in ${TESTS[$m]}; do run $t http://localhost:${PORT[$m]}; done; done
if [[ " $MODS " == *" matura "* ]]; then echo "=== Q Matura na Supabase (tests/supabase/uruchom.sh)"
  if bash tests/supabase/uruchom.sh; then SUMMARY+=("ok    matura (Supabase)"); else SUMMARY+=("BŁĄD  matura (Supabase) – potrzebne Postgres 16 i Deno, log serwera w /tmp/quoz_supabase.log"); FAIL=1; fi; fi
[[ " $MODS " == *" v2 "* ]] && run e2e_security http://localhost:8787
if [[ " $MODS " == *" test "* ]]; then echo "=== obciazenie_test"
  if node tests/obciazenie_test.js; then SUMMARY+=("ok    obciazenie_test"); else SUMMARY+=("BŁĄD  obciazenie_test"); FAIL=1; fi; fi

echo; printf '%s\n' "${SUMMARY[@]}"
[[ $FAIL == 0 ]] && echo "Wszystkie testy zaliczone." || echo "Są błędy – szczegóły wyżej, logi mocków w /tmp/quoz_mock_*.log."
exit $FAIL
