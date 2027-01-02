#!/usr/bin/env bash
# Testy Q Matury na Postgresie (bez Supabase i bez Dockera): lokalny klaster Postgres 16, migracje z supabase/migrations,
# serwer tests/supabase/serwer.ts (Deno) i ten sam test e2e co dla Apps Script.
# Użycie: bash tests/supabase/uruchom.sh            (Q Matura: zakłada bazę, uruchamia serwer, e2e_matura, import, logowanie, poziomy, odświeżanie, minuta oddechu, termin dostępu, nauczyciele, opinie, prośby o dostęp, kalendarz)
#         bash tests/supabase/uruchom.sh qtest      (Q Test: e2e_test.py, 65 osób naraz, tryb ćwiczeń, czas testu, zakończenie za uczestnika, link ogólny, zadania z krokami; „qtest serwer” – sam serwer)
#         bash tests/supabase/uruchom.sh moduly     (Q Impo, Q Pytania, Q Fiszki: e2e, arkusz ↔ baza, obciążenie; „moduly serwer” – same serwery)
#         bash tests/supabase/uruchom.sh qquiz      (Q Quiz: testy e2e Quizu i Głosowań, 65 graczy, arkusz; „qquiz serwer” – sam serwer)
#         bash tests/supabase/uruchom.sh qkolo      (Q Koło: test API i e2e ucznia, tablicy i panelu; „qkolo serwer” – sam serwer)
#         bash tests/supabase/uruchom.sh qimpreza   (Q Impreza: test API i e2e gościa, panelu i ekranu sali; „qimpreza serwer” – sam serwer)
#         bash tests/supabase/uruchom.sh qregaty    (Q Regaty: test API i e2e pamiętnika, mapy i wczytywania pliku; „qregaty serwer” – sam serwer)
#         bash tests/supabase/uruchom.sh qgra       (gra dla bliskich nowy/gra/: test API i e2e z czterema telefonami i ekranem sali; „qgra serwer” – sam serwer)
#         bash tests/supabase/uruchom.sh limity     (limity prób PIN-ów i kodów we wszystkich dziewięciu modułach, około minuty)
#         bash tests/supabase/uruchom.sh logowanie  (Q Matura: tylko logowanie przez Google, Apple i e-mail na atrapie Supabase Auth)
#         bash tests/supabase/uruchom.sh serwer     (tylko baza i serwer na porcie 8794, do ręcznego oglądania)
# Wymagania: Postgres 16 (initdb, pg_ctl), Deno (np. npm i -g deno), Python 3 z Playwright.
set -euo pipefail
cd "$(dirname "$0")/../.."
PGBIN=${PGBIN:-$(ls -d /usr/lib/postgresql/*/bin 2>/dev/null | sort -V | tail -1)}
DIR=${QUOZ_PG:-/tmp/quoz_pg}; PORT_PG=54329; PORT=${PORT_M:-8794}
DB=${QUOZ_DB:-quoz_test}   # osobna baza (QUOZ_DB) i port Q Matury (PORT_M) pozwalają uruchomić kilka trybów naraz
DENO=${DENO:-$(command -v deno || echo /tmp/dn/node_modules/.bin/deno)}
RUN=(); [[ $(id -u) == 0 ]] && RUN=(su postgres -c)
pgdo() { if [[ ${#RUN[@]} -gt 0 ]]; then "${RUN[@]}" "$*"; else bash -c "$*"; fi; }

if ! pg_isready -h /tmp -p $PORT_PG >/dev/null 2>&1; then
  rm -rf "$DIR"; mkdir -p "$DIR"; [[ $(id -u) == 0 ]] && chown postgres "$DIR"
  pgdo "$PGBIN/initdb -D $DIR/data -U postgres --auth=trust -E UTF8 >/dev/null"
  pgdo "$PGBIN/pg_ctl -D $DIR/data -o '-p $PORT_PG -k /tmp' -l $DIR/log start >/dev/null"
  sleep 2
fi
P="psql -h /tmp -p $PORT_PG -U postgres -v ON_ERROR_STOP=1 -q"
$P -c "drop database if exists $DB" -c "create database $DB"
# role, które w Supabase istnieją zawsze (migracje odbierają im uprawnienia)
$P -d $DB -c "do \$\$ begin create role anon nologin; exception when duplicate_object then null; end \$\$;" \
  -c "do \$\$ begin create role authenticated nologin; exception when duplicate_object then null; end \$\$;"
for f in supabase/migrations/*.sql; do $P -d $DB -f "$f"; done
python3 matura/narzedzia/wgraj.py | $P -d $DB   # treści arkuszy Q Matury, jak we wdrożeniu

export DATABASE_URL="postgres://postgres@localhost:$PORT_PG/$DB"
if [[ "${1:-}" == limity ]]; then   # limity prób: wszystkie serwery na jednej bazie, porty 8811–8819
  PIDS=(); trap 'kill ${PIDS[*]} 2>/dev/null' EXIT; FAIL=0; p=8811; L=()
  for m in "qmatura serwer.ts" "qquiz serwer_qquiz.ts" "qtest serwer_qtest.ts" "impo serwer_moduly.ts impo" "pytania serwer_moduly.ts pytania" "fiszki serwer_moduly.ts fiszki" "qkolo serwer_qkolo.ts" "qimpreza serwer_qimpreza.ts" "qregaty serwer_qregaty.ts"; do
    set -- $m; f=$2; n=$1; shift 2
    "$DENO" run --allow-net --allow-read --allow-env tests/supabase/$f "$@" $p > /tmp/quoz_limity_$n.log 2>&1 & PIDS+=($!); L+=("$n:$p"); p=$((p+1))
  done
  for x in "${L[@]}"; do
    for i in $(seq 1 60); do curl -sf "http://localhost:${x#*:}/exec?action=config" >/dev/null && break; sleep 1; done
    node tests/supabase/limity_test.js ${x%:*} http://localhost:${x#*:} || FAIL=1
  done
  python3 tests/supabase/limity_ui.py http://localhost:8812 http://localhost:8813 || FAIL=1   # panel w przeglądarce
  exit $FAIL
fi
if [[ "${1:-}" == qquiz ]]; then   # Q Quiz (v2): serwer na porcie 8796 i testy e2e Quizu oraz Głosowań
  "$DENO" run --allow-net --allow-read --allow-env tests/supabase/serwer_qquiz.ts 8796 > /tmp/quoz_qquiz.log 2>&1 &
  SRV=$!; trap 'kill $SRV 2>/dev/null' EXIT
  for i in $(seq 1 60); do curl -sf "http://localhost:8796/exec?action=config" >/dev/null && break; sleep 1; done
  curl -sf "http://localhost:8796/exec?action=config" >/dev/null || { cat /tmp/quoz_qquiz.log; exit 1; }
  if [[ "${2:-}" == serwer ]]; then echo "Serwer: http://localhost:8796/v2/  (Ctrl+C kończy)"; wait $SRV; exit; fi
  export QQ_DENO=1; FAIL=0
  for t in ${QQ_TESTY:-e2e_live e2e_admin e2e_kinds e2e_open e2e_freerank e2e_teams e2e_poll e2e_hist e2e_quiz_foto e2e_quiz_reakcje e2e_quiz_start e2e_quiz_wyniki e2e_quiz_bliscy}; do
    echo "== $t"; python3 tests/$t.py http://localhost:8796 || FAIL=1
  done
  # zabezpieczenia (formuły, blokada PIN-u, rozmiar żądania) razem z serwerem Q Matury na tej samej bazie
  "$DENO" run --allow-net --allow-read --allow-env tests/supabase/serwer.ts $PORT > /tmp/quoz_supabase.log 2>&1 &
  SRV2=$!; trap 'kill $SRV $SRV2 2>/dev/null' EXIT
  for i in $(seq 1 60); do curl -sf "http://localhost:$PORT/exec?action=config" >/dev/null && break; sleep 1; done
  python3 tests/e2e_security.py http://localhost:8796 http://localhost:$PORT || FAIL=1
  node tests/supabase/obciazenie_qquiz.js http://localhost:8796 || FAIL=1
  node tests/supabase/qquiz_arkusz_test.js http://localhost:8796 || FAIL=1
  node tests/supabase/qquiz_podkategorie_test.js http://localhost:8796 || FAIL=1
  node tests/supabase/qquiz_wyniki_test.js http://localhost:8796 || FAIL=1
  node tests/supabase/qquiz_bliscy_test.js http://localhost:8796 || FAIL=1
  bash tests/supabase/qquiz_widoki_migracja.sh || FAIL=1
  exit $FAIL
fi
if [[ "${1:-}" == moduly ]]; then   # Q Impo, Q Pytania, Q Fiszki: serwery na portach 8797–8799, testy e2e i arkusz ↔ baza
  PIDS=()
  for m in impo:8797 pytania:8798 fiszki:8799; do
    "$DENO" run --allow-net --allow-read --allow-env tests/supabase/serwer_moduly.ts ${m%:*} ${m#*:} > /tmp/quoz_${m%:*}.log 2>&1 &
    PIDS+=($!)
  done
  trap 'kill ${PIDS[*]} 2>/dev/null' EXIT
  for p in 8797 8798 8799; do
    for i in $(seq 1 60); do curl -sf "http://localhost:$p/exec?action=config" >/dev/null && break; sleep 1; done
    curl -sf "http://localhost:$p/exec?action=config" >/dev/null || { cat /tmp/quoz_*.log; exit 1; }
  done
  if [[ "${2:-}" == serwer ]]; then echo "Serwery: http://localhost:8797/impo/ :8798/pytania/ :8799/fiszki/  (Ctrl+C kończy)"; wait; exit; fi
  export QQ_DENO=1; FAIL=0
  echo "== e2e_impo"; python3 tests/e2e_impo.py http://localhost:8797 || FAIL=1
  echo "== e2e_impo_jeden"; python3 tests/e2e_impo_jeden.py http://localhost:8797 || FAIL=1
  echo "== e2e_pytania"; XLSXJS=vendor/xlsx.full.min.js python3 tests/e2e_pytania.py http://localhost:8798 || FAIL=1
  echo "== e2e_fiszki"; KATEX=vendor/katex python3 tests/e2e_fiszki.py http://localhost:8799 ${FISZKI_SHOTS:-} || FAIL=1
  echo "== e2e_fiszki_nowe"; python3 tests/czworki_test.py && python3 tests/e2e_fiszki_nowe.py http://localhost:8799 ${FISZKI_SHOTS:-} || FAIL=1
  "$DENO" run --allow-env --allow-read --allow-net tests/supabase/qfiszki_terminy_test.ts || FAIL=1
  node tests/supabase/moduly_arkusz_test.js || FAIL=1
  node tests/supabase/obciazenie_moduly.js || FAIL=1
  exit $FAIL
fi
if [[ "${1:-}" == qkolo ]]; then   # Q Koło: serwer na porcie 8800, test API i test e2e
  "$DENO" run --allow-net --allow-read --allow-env tests/supabase/serwer_qkolo.ts 8800 > /tmp/quoz_qkolo.log 2>&1 &
  SRV=$!; trap 'kill $SRV 2>/dev/null' EXIT
  for i in $(seq 1 60); do curl -sf "http://localhost:8800/exec?action=config" >/dev/null && break; sleep 1; done
  curl -sf "http://localhost:8800/exec?action=config" >/dev/null || { cat /tmp/quoz_qkolo.log; exit 1; }
  if [[ "${2:-}" == serwer ]]; then echo "Serwer: http://localhost:8800/kolo/  (Ctrl+C kończy)"; wait $SRV; exit; fi
  FAIL=0
  node tests/supabase/qkolo_test.js http://localhost:8800 || FAIL=1
  KATEX=vendor/katex python3 tests/e2e_kolo.py http://localhost:8800 ${KOLO_SHOTS:-} || FAIL=1
  python3 tests/e2e_kolo_wyklad.py http://localhost:8800 ${KOLO_SHOTS:-} || FAIL=1
  python3 kolo/narzedzia/tex2wyklad.py --test || FAIL=1
  exit $FAIL
fi
if [[ "${1:-}" == qimpreza ]]; then   # Q Impreza: serwer na porcie 8801, test API i test e2e
  "$DENO" run --allow-net --allow-read --allow-env tests/supabase/serwer_qimpreza.ts 8801 > /tmp/quoz_qimpreza.log 2>&1 &
  SRV=$!; trap 'kill $SRV 2>/dev/null' EXIT
  for i in $(seq 1 60); do curl -sf "http://localhost:8801/exec?action=config" >/dev/null && break; sleep 1; done
  curl -sf "http://localhost:8801/exec?action=config" >/dev/null || { cat /tmp/quoz_qimpreza.log; exit 1; }
  if [[ "${2:-}" == serwer ]]; then echo "Serwer: http://localhost:8801/impreza/  (Ctrl+C kończy)"; wait $SRV; exit; fi
  FAIL=0
  node tests/supabase/qimpreza_test.js http://localhost:8801 || FAIL=1
  # plik z eksportu pytań przechodzi przez tę samą walidację co wczytanie pliku w panelu Quizu (normQ)
  "$DENO" eval "import { normQ } from './supabase/functions/qquiz/app.ts'; const r = JSON.parse(Deno.readTextFileSync('/tmp/qimpreza_quiz.json')); const e = r.slice(1).map((x) => normQ(x).error).filter(Boolean); if (r.length < 2 || e.length) { console.log('Eksport do Quizu: ' + (e.join('; ') || 'brak pytań')); Deno.exit(1); } console.log('Eksport do Quizu: ' + (r.length - 1) + ' pytania przyjęte przez normQ Quizu.'); const k = JSON.parse(Deno.readTextFileSync('/tmp/qimpreza_kto.json')); const ek = k.slice(1).map((x) => normQ(x).error).filter(Boolean); if (k.length < 2 || ek.length) { console.log('Runda Kto to: ' + (ek.join('; ') || 'brak')); Deno.exit(1); } console.log('Runda Kto to: ' + (k.length - 1) + ' pytania przyjęte przez normQ Quizu.');" || FAIL=1
  python3 tests/e2e_impreza.py http://localhost:8801 ${IMPREZA_SHOTS:-} || FAIL=1
  exit $FAIL
fi
if [[ "${1:-}" == qregaty ]]; then   # Q Regaty: serwer na porcie 8802, test API i test e2e
  "$DENO" run --allow-net --allow-read --allow-env tests/supabase/serwer_qregaty.ts 8802 > /tmp/quoz_qregaty.log 2>&1 &
  SRV=$!; trap 'kill $SRV 2>/dev/null' EXIT
  for i in $(seq 1 60); do curl -sf "http://localhost:8802/exec?action=config" >/dev/null && break; sleep 1; done
  curl -sf "http://localhost:8802/exec?action=config" >/dev/null || { cat /tmp/quoz_qregaty.log; exit 1; }
  if [[ "${2:-}" == serwer ]]; then echo "Serwer: http://localhost:8802/regaty/  (Ctrl+C kończy)"; wait $SRV; exit; fi
  FAIL=0
  node tests/supabase/qregaty_test.js http://localhost:8802 || FAIL=1
  python3 tests/e2e_regaty.py http://localhost:8802 ${REGATY_SHOTS:-} || FAIL=1
  exit $FAIL
fi
if [[ "${1:-}" == qgra ]]; then   # Gra dla bliskich: serwer na porcie 8803, test API i test e2e
  "$DENO" run --allow-net --allow-read --allow-env tests/supabase/serwer_qgra.ts 8803 > /tmp/quoz_qgra.log 2>&1 &
  SRV=$!; trap 'kill $SRV 2>/dev/null' EXIT
  for i in $(seq 1 60); do curl -sf "http://localhost:8803/exec?action=config" >/dev/null && break; sleep 1; done
  curl -sf "http://localhost:8803/exec?action=config" >/dev/null || { cat /tmp/quoz_qgra.log; exit 1; }
  if [[ "${2:-}" == serwer ]]; then echo "Serwer: http://localhost:8803/nowy/gra/  (Ctrl+C kończy)"; wait $SRV; exit; fi
  FAIL=0
  node tests/supabase/qgra_test.js http://localhost:8803 || FAIL=1
  python3 tests/e2e_gra.py http://localhost:8803 ${GRA_SHOTS:-} || FAIL=1
  python3 tests/e2e_zrodla.py http://localhost:8803 ${GRA_SHOTS:-} || FAIL=1
  exit $FAIL
fi
if [[ "${1:-}" == qtest ]]; then   # Q Test: serwer na porcie 8795, e2e_test.py i symulacja 65 osób naraz
  "$DENO" run --allow-net --allow-read --allow-env tests/supabase/serwer_qtest.ts 8795 > /tmp/quoz_qtest.log 2>&1 &
  SRV=$!; trap 'kill $SRV 2>/dev/null' EXIT
  for i in $(seq 1 60); do curl -sf http://localhost:8795/exec?action=config >/dev/null && break; sleep 1; done
  curl -sf http://localhost:8795/exec?action=config >/dev/null || { cat /tmp/quoz_qtest.log; exit 1; }
  if [[ "${2:-}" == serwer ]]; then echo "Serwer: http://localhost:8795/test/  (Ctrl+C kończy)"; wait $SRV; exit; fi
  QT_DENO="$DENO" python3 tests/e2e_test.py http://localhost:8795 ${QT_SHOTS:-}
  node tests/supabase/obciazenie_qtest.js http://localhost:8795
  node tests/supabase/qtest_arkusz_test.js http://localhost:8795
  python3 tests/supabase/qtest_cwiczenia.py http://localhost:8795 ${QT_SHOTS:-}
  python3 tests/supabase/qtest_czas.py http://localhost:8795
  python3 tests/supabase/qtest_zakoncz.py http://localhost:8795
  python3 tests/supabase/qtest_link_ogolny.py http://localhost:8795 ${QT_SHOTS:-}
  # zadania z krokami i odpowiedzi z π: osobny test (KEY=kroki) na tej samej bazie
  FIX=tests/qtest_kroki_fixture.json KEY=kroki "$DENO" run --allow-net --allow-read --allow-env tests/supabase/serwer_qtest.ts 8793 > /tmp/quoz_qtest_kroki.log 2>&1 &
  SRV2=$!; trap 'kill $SRV $SRV2 2>/dev/null' EXIT
  for i in $(seq 1 60); do curl -sf http://localhost:8793/exec?action=config >/dev/null && break; sleep 1; done
  python3 tests/supabase/qtest_kroki.py http://localhost:8793 ${QT_SHOTS:-}
  exit
fi
"$DENO" run --allow-net --allow-read --allow-env tests/supabase/serwer.ts $PORT > /tmp/quoz_supabase.log 2>&1 &
SRV=$!; trap 'kill $SRV 2>/dev/null' EXIT
for i in $(seq 1 60); do curl -sf http://localhost:$PORT/exec?action=config >/dev/null && break; sleep 1; done
curl -sf http://localhost:$PORT/exec?action=config >/dev/null || { cat /tmp/quoz_supabase.log; exit 1; }
if [[ "${1:-}" == serwer ]]; then echo "Serwer: http://localhost:$PORT/matura/  (Ctrl+C kończy)"; wait $SRV; exit; fi
if [[ "${1:-}" == logowanie ]]; then python3 tests/e2e_matura_logowanie.py http://localhost:$PORT "${@:2}"; exit; fi
python3 tests/e2e_matura.py http://localhost:$PORT "${@:2}"
node tests/supabase/import_test.js http://localhost:$PORT
python3 tests/e2e_matura_logowanie.py http://localhost:$PORT
python3 tests/e2e_matura_poziomy.py http://localhost:$PORT
python3 tests/e2e_matura_kolumna.py http://localhost:$PORT
python3 tests/e2e_matura_odswiez.py http://localhost:$PORT
python3 tests/e2e_matura_oddech.py http://localhost:$PORT
python3 tests/e2e_matura_ekran.py http://localhost:$PORT
python3 tests/e2e_matura_dostep.py http://localhost:$PORT
python3 tests/e2e_matura_ochrona.py http://localhost:$PORT
python3 tests/e2e_matura_opcje.py http://localhost:$PORT
python3 tests/e2e_matura_nauczyciele.py http://localhost:$PORT
python3 tests/e2e_matura_opinie.py http://localhost:$PORT
python3 tests/e2e_matura_nabor.py http://localhost:$PORT
python3 tests/e2e_matura_kalendarz.py http://localhost:$PORT
python3 tests/e2e_matura_przenosiny.py http://localhost:$PORT
python3 tests/e2e_matura_statystyki.py http://localhost:$PORT
python3 tests/e2e_matura_przeszlosc.py http://localhost:$PORT
