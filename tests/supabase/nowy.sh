#!/usr/bin/env bash
# Nowy QUOZ (nowy/) na lokalnych serwerach Q Testu, Q Quizu, Q Impo i Q Pytań; każdy tryb na osobnej bazie.
# Użycie: bash tests/supabase/nowy.sh [katalog na zrzuty]
set -uo pipefail
cd "$(dirname "$0")/../.."
trap 'kill $(jobs -p) 2>/dev/null; pkill -P $$ 2>/dev/null' EXIT
czekaj() { for i in $(seq 1 90); do curl -sf "http://localhost:$1/exec?action=config" >/dev/null && return; sleep 1; done; echo "Serwer na porcie $1 nie wystartował"; exit 1; }
QUOZ_DB=quoz_nowy1 bash tests/supabase/uruchom.sh qtest serwer >/tmp/quoz_nowy_test.log 2>&1 & czekaj 8795   # pierwszy tryb zakłada klaster Postgresa
QUOZ_DB=quoz_nowy2 bash tests/supabase/uruchom.sh qquiz serwer >/tmp/quoz_nowy_quiz.log 2>&1 &
QUOZ_DB=quoz_nowy3 bash tests/supabase/uruchom.sh moduly serwer >/tmp/quoz_nowy_moduly.log 2>&1 &
czekaj 8796; czekaj 8797; czekaj 8798
python3 tests/e2e_nowy.py "$@"
