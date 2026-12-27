// Przeniesienie danych z arkusza do bazy QUOZ: menu Apps Script (quozSheets_ w matura/apps_script.gs, na mocku arkusza)
// buduje paczkę, serwer Supabase (lokalnie tests/supabase/serwer.ts) ją importuje, a eksport oddaje te same wiersze.
// Użycie: node tests/supabase/import_test.js [http://localhost:8794]   (uruchamiane przez tests/supabase/uruchom.sh)
'use strict';
process.env.TZ = 'Europe/Warsaw';   // jak strefa skryptu Apps Script
const fs = require('fs'), path = require('path'), vm = require('vm'), { execSync } = require('child_process');
const { makeEnv } = require('../server.js');
const BASE = process.argv[2] || 'http://localhost:8794', ROOT = path.join(__dirname, '..', '..');
const ok = (c, m) => { if (!c) { console.log('BŁĄD ' + m); process.exit(1); } console.log('ok   ' + m); };
const post = async (o) => (await fetch(BASE + '/exec', { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(o) })).json();
const sheet = async (n) => (await fetch(BASE + '/__sheet?n=' + encodeURIComponent(n))).json();
(async () => {
  const fx = JSON.parse(fs.readFileSync(path.join(ROOT, 'tests/matura_fixture.json'), 'utf8'));
  // arkusz „z życia”: nauczyciel, próby z datami jako Date, zgłoszenie omówione, spotkanie, ankieta
  fx.sheets['Nauczyciele'] = { data: [['Login', 'Imię i nazwisko', 'PIN', 'Aktywny', 'E-mail', 'Utworzono', 'Ostatnie logowanie', 'Data lekcji (domyślna)', 'Liczba zadań w puli', 'Uwagi'],
    ['akowalska', 'Anna Kowalska', "'482913", 'TAK', '', '2026-12-02', '', '2026-12-20', 5, '']] };
  fx.sheets['Uczniowie'].data[2][13] = 'akowalska';
  fx.sheets['Próby'].data.push(['ABC-234', 'PP-2026-05-1', '2026-12-03', 1733200000000, 1, 1, 40, 1, '', 'u1', 3, 'wybór ucznia'], ['ABC-234', 'PP-2026-05-4', '2026-12-03', 1733200100000, 0, 1, 9, 0, 'Odwrócenie', 'u2', '', '']);
  fx.sheets['Zgłoszenia'].data.push(['ABC-234', 'PP-2026-05-4', '2026-12-03', 'Chcę omówić', 'koncepcja', 'nie wiem', 0, 1, '', 'TAK', 'f1']);
  fx.sheets['Zdarzenia'].data.push(['ABC-234', 'pominięcie', 'PP-2026-05-7', '2026-12-03', 'otwarte', 's1']);
  const env = makeEnv(fx); vm.createContext(env);
  vm.runInContext(fs.readFileSync(path.join(ROOT, 'matura/apps_script.gs'), 'utf8'), env);
  env.ensure_();
  env.__ss.getSheetByName('Próby').d[1][2] = vm.runInContext("new Date('2026-12-03T00:00:00+01:00')", env);   // data jako obiekt Date, jak w prawdziwym arkuszu
  const sheets = env.quozSheets_();
  ok(sheets['Próby'][1][2] === '2026-12-03 00:00:00', 'daty z arkusza wysyłane jako tekst w strefie Warszawy');
  // pusta baza (serwer testowy po /__reset ma dane z fixture, więc import zwykły musi odmówić)
  await fetch(BASE + '/__reset');
  ok((await post({ type: 'import', token: 'zly', sheets })).error === 'token', 'import bez właściwego tokenu odrzucony');
  ok(/nie jest pusta/.test((await post({ type: 'import', token: 'test-import-token-0123456789abcdef0123', sheets })).error), 'import do niepustej bazy odrzucony');
  const q = 'psql -h /tmp -p 54329 -U postgres -d ' + (process.env.QUOZ_DB || 'quoz_test') + ' -q -c';
  execSync(q + ' "truncate qmatura.uczniowie, wspolne.prowadzacy cascade"');
  const r = await post({ type: 'import', token: 'test-import-token-0123456789abcdef0123', sheets });
  ok(r.ok && r.imported.Uczniowie === 2 && r.imported.Nauczyciele === 1 && r.imported.zdarzenia === 4, 'import: uczniowie, nauczyciel, zdarzenia (' + JSON.stringify(r.imported) + ')');
  const P = await sheet('Próby'), F = await sheet('Zgłoszenia'), U = await sheet('Uczniowie');
  ok(P.length === 3 && P[1][2] === '2026-12-03' && P[1][11] === 'wybór ucznia' && P[1][10] === 3, 'Próby po imporcie: data, tryb, pewność');
  ok(F[1][9] === 'TAK' && F[1][4] === 'koncepcja', 'Zgłoszenia po imporcie: omówione i powody');
  ok(U.find((x) => x[0] === 'XYZ-789')[13] === 'akowalska', 'uczeń przypisany do nauczyciela');
  ok((await post({ type: 'admin', pin: '1213', op: 'load' })).ok === 1, 'PIN właściciela z karty Sterowanie działa (zapisany jako skrót)');
  ok((await post({ type: 'admin', login: 'akowalska', pin: '482913', op: 'load' })).ok === 1, 'PIN nauczyciela działa po imporcie');
  const pins = execSync(q.replace(' -q -c', ' -At -c') + ' "select string_agg(pin_hash, \' \') from wspolne.prowadzacy"').toString();
  ok(!/1213|482913/.test(pins), 'w bazie nie ma PIN-ów jawnym tekstem');
  const ex = await post({ type: 'export', token: 'test-export-token-0123456789abcdef0123' });
  ok(ex.ok && ex.sheets['Próby'].length === 3 && !JSON.stringify(ex.sheets['Nauczyciele']).includes('482913'), 'eksport na token: karty bez PIN-ów');
  await fetch(BASE + '/__reset');
  console.log('Import i eksport arkusza: wszystkie testy zaliczone');
})().catch((e) => { console.error(e); process.exit(1); });
