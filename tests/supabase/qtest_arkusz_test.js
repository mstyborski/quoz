// Q Test: arkusz Google ↔ baza QUOZ. Menu z test/apps_script.gs (na mocku arkusza) przenosi test do bazy, publikuje zmiany
// z kart Sterowanie, Pytania i Uczestnicy oraz pobiera raport (Próby, Odpowiedzi, Wyniki i pola panelu).
// Serwer: tests/supabase/serwer_qtest.ts (test 'test'). Użycie: node tests/supabase/qtest_arkusz_test.js [http://localhost:8795]
'use strict';
process.env.TZ = 'Europe/Warsaw';
const fs = require('fs'), path = require('path'), vm = require('vm'), { execFileSync, execSync } = require('child_process');
const { makeEnv } = require('../server.js');
const BASE = process.argv[2] || 'http://localhost:8795', ROOT = path.join(__dirname, '..', '..'), PIN = '1213';
const TOKEN = 'test-qtest-token-0123456789abcdef0123';
const ok = (c, m) => { if (!c) { console.log('BŁĄD ' + m); process.exit(1); } console.log('ok   ' + m); };
const post = async (o) => (await fetch(BASE + '/exec', { method: 'POST', body: JSON.stringify(o) })).json();
const cfg = async () => (await fetch(BASE + '/exec?action=config')).json();
(async () => {
  const env = makeEnv(JSON.parse(fs.readFileSync(path.join(ROOT, 'tests/test_fixture.json'), 'utf8')));
  const alerts = [];
  env.SpreadsheetApp.getUi = () => ({ createMenu: () => ({ addItem() { return this; }, addSeparator() { return this; }, addToUi() {} }),
    alert: (a, b) => { alerts.push(String(a) + ' ' + String(b || '')); return 'OK'; }, Button: { OK: 'OK' }, ButtonSet: { OK_CANCEL: 1 } });
  const trig = [];
  env.ScriptApp = { getProjectTriggers: () => trig, deleteTrigger: (t) => trig.splice(trig.indexOf(t), 1),
    newTrigger: (h) => { const b = { forSpreadsheet: () => b, onEdit: () => b, timeBased: () => b, everyMinutes: () => b, create: () => trig.push({ getHandlerFunction: () => h }) }; return b; } };
  env.UrlFetchApp = { fetch: (url, o) => { const out = execFileSync('curl', ['-s', '-X', 'POST', '--data-binary', '@-', url], { input: o.payload }).toString(); return { getContentText: () => out, getResponseCode: () => 200 }; } };
  vm.createContext(env);
  vm.runInContext(fs.readFileSync(path.join(ROOT, 'test/apps_script.gs'), 'utf8'), env);
  vm.runInContext('backupNow = function () { return "kopia"; }', env);
  const gs = (o) => JSON.parse(env.doPost({ postData: { contents: JSON.stringify(o) } }).t);
  const rows = (n) => env.__ss.getSheetByName(n).d.filter((r) => r.some((x) => x !== '' && x !== null && x !== undefined));   // clearContent w mocku zostawia puste wiersze
  const ster = (k) => { const r = rows('Sterowanie').find((x) => x[0] === k); return r ? r[1] : undefined; };
  const setSter = (k, v) => { rows('Sterowanie').find((x) => x[0] === k)[1] = v; vm.runInContext('cdrop_()', env); env.quozEdited({ range: { getSheet: () => ({ getName: () => 'Sterowanie' }) } }); };

  // historia z Apps Script: jedna zakończona próba w kartach Próby i Odpowiedzi
  gs({ type: 'host', pin: PIN, cmd: 'open', min: 30 });
  const r = gs({ type: 'start', alb: '777', name: 'Stara Próba', tok: 'starytoken1' });
  gs({ type: 'save', att: r.att, tok: 'starytoken1', items: [{ i: 0, ans: 0 }], finish: 1 });
  gs({ type: 'host', pin: PIN, cmd: 'state' });
  ok(rows('Próby').length === 2 && rows('Odpowiedzi').length === 16, 'arkusz przed przeniesieniem: 1 próba, 15 odpowiedzi');

  // przeniesienie do pustego testu w bazie
  execSync('psql -h /tmp -p 54329 -U postgres -d ' + (process.env.QUOZ_DB || 'quoz_test') + ' -q -c "delete from qtest.testy where skrot = \'test\'"');
  vm.runInContext(`props_().setProperty('QUOZ_URL', '${BASE}/exec'); props_().setProperty('QTEST_TOKEN', 'zly-token-0123456789abcdef0123456789')`, env);
  env.quozImport();
  ok(/nie przyjął tokenu/.test(alerts.pop()), 'przeniesienie ze złym tokenem odrzucone');
  vm.runInContext(`props_().setProperty('QTEST_TOKEN', '${TOKEN}')`, env);
  env.quozImport();
  const a1 = alerts.pop();
  ok(/Test przeniesiony/.test(a1) && /Pozycji w teście: 15/.test(a1), 'przeniesienie: ' + a1.split('\n')[1]);
  ok(trig.map((t) => t.getHandlerFunction()).sort().join() === 'quozEdited,quozTick', 'wyzwalacze: publikacja po edycji i raport co 5 minut');
  ok(/nowym adresem/.test(gs({ type: 'start', alb: '1', name: 'Ktoś Nowy', tok: 'tokentoken9' }).error), 'stary adres odmawia zapisów po przeniesieniu');
  ok(rows('Próby').length === 2 && rows('Próby')[1][3] === 'Stara Próba' && rows('Odpowiedzi').length === 16, 'raport zachowuje próby sprzed przeniesienia');
  ok(String(ster('Sesja (nadaje panel prowadzącego)')).startsWith('s20'), 'nowy termin po przeniesieniu wpisany do Sterowania');
  ok((await post({ type: 'host', pin: PIN, cmd: 'state' })).ok === 1, 'PIN prowadzącego działa w bazie');
  ok(!execSync('psql -h /tmp -p 54329 -U postgres -d ' + (process.env.QUOZ_DB || 'quoz_test') + ' -At -c "select pin_hash from qtest.testy where skrot = \'test\'"').toString().includes(PIN), 'PIN w bazie tylko jako skrót');

  // zmiany w arkuszu publikują się same (quozTick)
  setSter('Nazwa testu', 'Kolokwium poprawkowe');
  rows('Pytania')[1][14] = 'NIE'; rows('Pytania')[2][14] = 'NIE';   // pozycja 1 wyłączona (obie wersje)
  env.quozEdited({ range: { getSheet: () => ({ getName: () => 'Pytania' }) } });
  env.quozTick();
  const c1 = await cfg();
  ok(c1.title === 'Kolokwium poprawkowe' && c1.n === 14, 'edycja Sterowania i Pytań opublikowana automatycznie');
  setSter('Kod dostępu (puste = bez kodu)', 'abcd');
  env.quozTick();
  ok((await cfg()).needCode === true, 'kod dostępu wpisany w arkuszu działa w bazie');

  // panel prowadzącego zmienia termin, arkusz go pobiera razem z wynikami
  await post({ type: 'host', pin: PIN, cmd: 'code', off: 1 });
  await post({ type: 'host', pin: PIN, cmd: 'open', min: 45 });
  const s = await post({ type: 'start', alb: '888', name: 'Nowa Próba', tok: 'nowytoken01' });
  await post({ type: 'save', att: s.att, tok: 'nowytoken01', items: [{ i: 0, ans: 0 }], finish: 1 });
  env.quozReportUi();
  ok(/Wyniki pobrane/.test(alerts.pop()), 'raport pobrany z menu');
  ok(rows('Próby').length === 3 && rows('Próby')[2][3] === 'Nowa Próba' && rows('Odpowiedzi').length === 30, 'Próby i Odpowiedzi: stare z arkusza i nowe z bazy');
  ok(rows('Wyniki').length === 2 && rows('Wyniki')[1][1] === 'Nowa Próba', 'Wyniki: bieżący termin');
  ok(ster('Kod dostępu (puste = bez kodu)') === '' && /^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$/.test(String(ster('Test otwarty do'))), 'pola panelu (kod, termin) wróciły do Sterowania');
  env.quozReportUi();
  ok(/nic się nie zmieniło/.test(alerts.pop()), 'raport bez zmian nie przepisuje kart');
  env.quozTick();
  ok((await cfg()).needCode === false, 'pola pobrane z panelu nie wracają do bazy jako zmiana z arkusza');
  env.quozClearUi();
  const c2 = alerts.pop();
  ok(/Wyczyszczone: 0 prób z bazy i 16 wierszy/.test(c2) && rows('Próby').length === 2 && rows('Próby')[1][3] === 'Nowa Próba' && rows('Odpowiedzi').length === 15, 'czyszczenie: znika historia sprzed przeniesienia, bieżący termin zostaje');
  setSter('Sesja (nadaje panel prowadzącego)', 's-drugi'); env.quozTick();   // nowy termin (panel nadaje nazwę z dokładnością do minuty)
  env.quozClearUi(); alerts.pop();
  ok(rows('Próby').length === 1 && rows('Odpowiedzi').length === 1 && rows('Wyniki').length === 1, 'po nowym terminie czyszczenie zostawia same nagłówki');
  await fetch(BASE + '/__reset');
  console.log('Q Test: arkusz ↔ baza – wszystkie testy zaliczone');
})().catch((e) => { console.error(e); process.exit(1); });
