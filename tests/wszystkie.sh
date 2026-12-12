#!/usr/bin/env bash
# Uruchamia wszystkie testy end-to-end QUOZ na lokalnych mockach.
# Użycie: bash tests/wszystkie.sh            (wszystkie moduły)
#         bash tests/wszystkie.sh matura     (tylko wybrane: v2 impo fiszki pytania matura test)
# Wymagania: Node 18+, Python 3 z pakietem playwright i przeglądarką Chromium.
set -u
cd "$(dirname "$0")/.."
export KATEX=vendor/katex MARKED=vendor/marked.min.js QRJS=vendor/qrcode.min.js XLSXJS=vendor/xlsx.full.min.js

declare -A GS=([v2]=v2/apps_script.gs [impo]=impo/apps_script.gs [fiszki]=fiszki/apps_script.gs [pytania]=pytania/apps_script.gs [matura]=matura/apps_script.gs [test]=test/apps_script.gs)
declare -A FIX=([v2]=tests/fixture.json [impo]=tests/impo_fixture.json [fiszki]=tests/fiszki_fixture.json [pytania]=tests/pytania_fixture.json [matura]=tests/matura_fixture.json [test]=tests/test_fixture.json)
declare -A PORT=([v2]=8787 [impo]=8788 [fiszki]=8789 [pytania]=8790 [matura]=8791 [test]=8792)
declare -A TESTS=(
  [v2]="e2e_live e2e_admin e2e_kinds e2e_open e2e_freerank e2e_teams e2e_poll e2e_hist"
  [impo]="e2e_impo" [fiszki]="e2e_fiszki" [pytania]="e2e_pytania"
  [matura]="e2e_matura e2e_matura_odswiez e2e_matura_poziomy" [test]="e2e_test e2e_profil e2e_nav")
MODS=${*:-"v2 impo fiszki pytania matura test"}

PIDS=(); trap 'kill ${PIDS[@]} 2>/dev/null' EXIT
start() { GS=${GS[$1]} FIX=${FIX[$1]} node tests/server.js ${PORT[$1]} >/tmp/quoz_mock_$1.log 2>&1 & PIDS+=($!); }
for m in $MODS; do start $m; done
# test bezpieczeństwa potrzebuje serwerów v2 i matury
[[ " $MODS " == *" v2 "* && " $MODS " != *" matura "* ]] && start matura
sleep 2

FAIL=0; SUMMARY=()
run() { local name=$1 url=$2; echo "=== $name"
  if python3 tests/$name.py $url; then SUMMARY+=("ok    $name"); else SUMMARY+=("BŁĄD  $name"); FAIL=1; fi
  curl -s "$url/__reset" >/dev/null 2>&1; }
for m in $MODS; do for t in ${TESTS[$m]}; do run $t http://localhost:${PORT[$m]}; done; done
[[ " $MODS " == *" v2 "* ]] && run e2e_security http://localhost:8787
if [[ " $MODS " == *" test "* ]]; then echo "=== obciazenie_test"
  if node tests/obciazenie_test.js; then SUMMARY+=("ok    obciazenie_test"); else SUMMARY+=("BŁĄD  obciazenie_test"); FAIL=1; fi; fi

echo; printf '%s\n' "${SUMMARY[@]}"
[[ $FAIL == 0 ]] && echo "Wszystkie testy zaliczone." || echo "Są błędy – szczegóły wyżej, logi mocków w /tmp/quoz_mock_*.log."
exit $FAIL
