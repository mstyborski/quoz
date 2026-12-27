// Q Quiz: arkusz Google ↔ baza QUOZ. Menu z v2/apps_script.gs (na mocku arkusza) przenosi dane do bazy, pobiera raport,
// wysyła pytania i tematy z bieżącej karty, kończy sezon GP i usuwa gracza; do tego wczytywanie z pliku (op qimport/pimport),
// lista plików z folderu (sync) i licznik wejść.
// Serwer: tests/supabase/serwer_qquiz.ts. Użycie: node tests/supabase/qquiz_arkusz_test.js [http://localhost:8796]
'use strict';
process.env.TZ = 'Europe/Warsaw';
const fs = require('fs'), path = require('path'), vm = require('vm'), { execFileSync, execSync } = require('child_process');
const { makeEnv } = require('../server.js');
const BASE = process.argv[2] || 'http://localhost:8796', ROOT = path.join(__dirname, '..', '..'), PIN = '1213';
const TOKEN = 'test-qquiz-token-0123456789abcdef0123';
const ok = (c, m) => { if (!c) { console.log('BŁĄD ' + m); process.exit(1); } console.log('ok   ' + m); };
const post = async (o) => (await fetch(BASE + '/exec', { method: 'POST', body: JSON.stringify(o) })).json();
const get = async (q) => (await fetch(BASE + '/exec?' + q)).json();
const adm = (o) => post(Object.assign({ type: 'admin', pin: PIN }, o));
const psql = (q) => execSync('psql -h /tmp -p 54329 -U postgres -d ' + (process.env.QUOZ_DB || 'quoz_test') + ' -At -c ' + JSON.stringify(q)).toString().trim();
(async () => {
  const env = makeEnv(JSON.parse(fs.readFileSync(path.join(ROOT, 'tests/fixture.json'), 'utf8')));
  const alerts = []; let answer = 'OK', prompt = ''; const queue = [];
  env.SpreadsheetApp.getUi = () => ({ createMenu: () => ({ addItem() { return this; }, addSeparator() { return this; }, addToUi() {} }),
    alert: (a, b) => { alerts.push(String(a) + ' ' + (typeof b === 'string' ? b : '')); return queue.length ? queue.shift() : answer; },
    prompt: () => ({ getSelectedButton: () => 'OK', getResponseText: () => prompt }),
    Button: { OK: 'OK', YES: 'YES', NO: 'NO', CANCEL: 'CANCEL', CLOSE: 'CLOSE' }, ButtonSet: { OK_CANCEL: 1, YES_NO: 2, YES_NO_CANCEL: 3 } });
  let active = 'Pytania';
  env.SpreadsheetApp.getActiveSheet = () => env.__ss.getSheetByName(active);
  const trig = [];
  env.ScriptApp = { getProjectTriggers: () => trig, deleteTrigger: (t) => trig.splice(trig.indexOf(t), 1),
    newTrigger: (h) => { const b = { forSpreadsheet: () => b, onEdit: () => b, timeBased: () => b, everyMinutes: () => b, create: () => trig.push({ getHandlerFunction: () => h }) }; return b; } };
  env.UrlFetchApp = { fetch: (url, o) => { const out = execFileSync('curl', ['-s', '-X', 'POST', '--data-binary', '@-', url], { input: o.payload }).toString(); return { getContentText: () => out, getResponseCode: () => 200 }; } };
  vm.createContext(env);
  vm.runInContext(fs.readFileSync(path.join(ROOT, 'v2/apps_script.gs'), 'utf8'), env);
  vm.runInContext('backupNow = function () { return "kopia"; }', env);
  const gs = (o) => JSON.parse(env.doPost({ postData: { contents: JSON.stringify(o) } }).t);
  const rows = (n) => (env.__ss.getSheetByName(n) || { d: [] }).d.filter((r) => r.some((x) => x !== '' && x !== null && x !== undefined));
  const ster = (k) => { const r = rows('Sterowanie').find((x) => x[0] === k); return r ? r[1] : undefined; };

  // dane z czasów Apps Script: gra na żywo, wynik trybu dowolnego, głosowanie, GP, licznik wejść
  rows('Sterowanie').find((x) => x[0] === 'Tryb dowolny: otwarty od')[1] = '';
  rows('Sterowanie').find((x) => x[0] === 'Tryb dowolny: otwarty do')[1] = '';
  ok(gs({ type: 'join', name: 'Stary Gracz', tok: 'tok-stary' }).ok === 1, 'Apps Script: gracz dołącza do gry');
  gs({ type: 'host', cmd: 'start', pin: PIN });
  ok(gs({ type: 'answer', name: 'Stary Gracz', i: 0, choice: 1, ms: 1200 }).ok === 1, 'Apps Script: odpowiedź zapisana');
  gs({ type: 'host', cmd: 'final', pin: PIN });
  ok(gs({ type: 'result', name: 'Wolny', tok: 'tok-wolny', pts: 2100, good: 3, att: 'a1' }).ok === 1, 'Apps Script: wynik trybu dowolnego');
  gs({ type: 'admin', op: 'psave', pin: PIN, row: 0, v: ['Zajęcia', 'Głosowanie', 'Tempo?', 'Za szybko', 'W sam raz', 'Za wolno', '', '', '', 'TAK'] });
  gs({ type: 'host', cmd: 'pstart', pin: PIN });
  const ps = JSON.parse(env.doGet({ parameter: { action: 'pstate' } }).t);
  ok(gs({ type: 'pvote', sid: ps.sid, i: 0, tok: 'dev1', choice: 1 }).ok === 1, 'Apps Script: głos w sesji głosowania');
  gs({ type: 'host', cmd: 'pend', pin: PIN });
  env.__ss.getSheetByName('Odpowiedzi GP') .appendRow([new Date(), 1, 'gp gracz', 'GP Gracz', 1, 1500, 3]);
  vm.runInContext(`PropertiesService.getScriptProperties().setProperty('st_2026-12-01', JSON.stringify({'*': [0, 4], 'v2': [9, 4]}))`, env);
  const nLive = rows('Odpowiedzi live').length - 1, nHist = rows('Historia wyników').length - 1;
  ok(nLive === 2 && nHist === 1, 'arkusz przed przeniesieniem: ' + nLive + ' wiersze gry na żywo, ' + nHist + ' wiersz historii');

  // przeniesienie do pustej bazy
  psql("delete from qquiz.pytania; delete from qquiz.ankiety; delete from qquiz.live; delete from qquiz.wolne; delete from qquiz.kv; delete from wspolne.ruch; delete from wspolne.limity where klucz like 'qq_%' or klucz like 'ip|qquiz|%'");
  vm.runInContext(`qqP_().setProperty('QUOZ_URL', '${BASE}/exec'); qqP_().setProperty('QQUIZ_TOKEN', 'zly-token-0123456789abcdef0123456789')`, env);
  env.quozImport();
  ok(/nie przyjął tokenu/.test(alerts.pop()), 'przeniesienie ze złym tokenem odrzucone');
  vm.runInContext(`qqP_().setProperty('QQUIZ_TOKEN', '${TOKEN}')`, env);
  env.quozImport();
  const a1 = alerts.pop();
  ok(/Quiz przeniesiony/.test(a1) && /Pytania: 13, tematy głosowań: 1, odpowiedzi na żywo: 2, wyniki trybu dowolnego: 1, odpowiedzi GP: 1, odpowiedzi w głosowaniach: 1, wiersze historii: 1/.test(a1), 'przeniesienie: ' + a1.split('\n')[2]);
  ok(trig.map((t) => t.getHandlerFunction()).join() === 'quozTick', 'wyzwalacz: raport co 5 minut');
  ok(/nowym adresem/.test(gs({ type: 'join', name: 'Ktoś', tok: 'x1' }).error) && /nowym adresem/.test(JSON.parse(env.doGet({ parameter: { action: 'state' } }).t).error), 'stary adres odmawia po przeniesieniu');
  ok(/w bazie QUOZ/.test(String(ster('PIN prowadzącego'))) && !psql("select v::text from qquiz.kv where klucz = 'pin'").includes(PIN), 'PIN: w arkuszu tylko informacja, w bazie skrót');
  let L = await adm({ op: 'load' });
  ok(L.ok === 1 && L.questions.length === 13 && L.topics.length === 1, 'panel na nowym serwerze: 13 pytań, 1 temat');
  const tg = L.settings.find((o) => o.label === 'Tryb gry'), kg = L.settings.find((o) => o.label === 'Kategoria do gry');
  ok(tg.strict && tg.opts.join() === 'Wyzwanie,Na żywo,Głosowanie i opinie' && kg.opts[0] === 'Wszystkie' && kg.opts.includes('Test rodzajów'), 'listy wyboru ustawień przeniesione (Kategoria do gry z karty Kategorie)');
  const hs = await adm({ op: 'phist' });
  ok(hs.sessions.length === 1 && hs.sessions[0].topics[0].counts.join() === '0,1,0', 'historia głosowań przeniesiona z rozkładem głosów');
  const fr = await get('action=freerank&name=Wolny');
  ok(fr.ok && fr.me && fr.me.pts === 2100, 'ranking trybu dowolnego z wynikiem sprzed przeniesienia');
  const tr = await adm({ op: 'traffic', days: 400 });
  ok(tr.days.find((d) => d.d === '2026-12-01').p.v2.join() === '9,4', 'licznik wejść przeniesiony');
  await post({ type: 'hit', p: 'v2', u: 1, a: 1 });
  const tr2 = await adm({ op: 'traffic', days: 1 });
  ok(tr2.days[0].p.v2.join() === '1,1' && tr2.days[0].p['*'].join() === '0,1', 'nowe wejście liczone w bazie');
  ok(rows('Historia wyników').length === 2 && rows('Historia wyników')[1][5] === 'Stary Gracz', 'raport: Historia wyników z arkusza');

  // panel zmienia ustawienie i pytanie → raport przepisuje Sterowanie i kartę Pytania
  L = await adm({ op: 'set', changes: [{ label: 'Nazwa quizu', value: 'Quiz z bazy' }] });
  L = await adm({ op: 'qsave', row: 0, after: 0, v: ['Nowa kategoria', 'Pytanie z panelu?', 'a', 'b', 'c', 'd', 'A', 'TAK', 'Tekst', '', '', '', '', '', ''] });
  ok(L.ok === 1 && L.questions.length === 14 && L.categories.includes('Nowa kategoria'), 'panel: nowe pytanie i kategoria');
  env.quozReportUi(); alerts.pop();
  ok(ster('Nazwa quizu') === 'Quiz z bazy', 'raport: ustawienie z panelu wróciło do Sterowania');
  ok(rows('Pytania').length === 15 && rows('Pytania')[14][1] === 'Pytanie z panelu?' && rows('Kategorie').some((r) => r[0] === 'Nowa kategoria'), 'raport: kopia pytań i kategorii po zmianie w panelu');
  const before = JSON.stringify(rows('Pytania'));
  rows('Pytania')[1][1] = 'Edycja w arkuszu bez wysyłania';
  env.quozTick();
  ok(rows('Pytania')[1][1] === 'Edycja w arkuszu bez wysyłania' && before !== JSON.stringify(rows('Pytania')), 'raport bez zmian w panelu nie nadpisuje karty Pytania');

  // wysyłanie z bieżącej karty
  env.__ss.insertSheet('Nowe pytania');
  env.__ss.getSheetByName('Nowe pytania').getRange(1, 1, 3, 8).setValues([['Kategoria', 'Pytanie', 'A', 'B', 'C', 'D', 'Poprawna', 'Aktywne'],
    ['Dosłane', 'Pierwsze dosłane?', '1', '2', '3', '4', 'A', 'TAK'], ['Dosłane', 'Drugie dosłane?', '1', '2', '3', '4', 'B', 'TAK']]);
  active = 'Nowe pytania'; answer = 'YES';
  env.quozSendQ();
  ok(/Wysłano: 2/.test(alerts.pop()), 'wysłanie pytań z karty „Nowe pytania” (dopisanie)');
  L = await adm({ op: 'load' });
  ok(L.questions.length === 16 && L.questions[15].v[1] === 'Drugie dosłane?' && L.categories.includes('Dosłane'), 'pytania dopisane na końcu listy, kategoria dodana');
  env.__ss.getSheetByName('Nowe pytania').getRange(3, 7).setValue('X');
  env.quozSendQ();
  ok(/Nie wysłano: Nie wczytano niczego.*wiersz 3: Wskaż poprawną odpowiedź/.test(alerts.pop()), 'błędny wiersz: nic nie wysłano, komunikat z numerem wiersza');
  active = 'Ranking'; env.quozSendQ();
  ok(/Przejdź do karty/.test(alerts.pop()), 'z karty raportu nie można wysyłać');
  env.__ss.insertSheet('Tematy');
  env.__ss.getSheetByName('Tematy').getRange(1, 1, 2, 10).setValues([['Zestaw', 'Rodzaj', 'Temat', 'Opcja 1', 'Opcja 2', '', '', '', '', 'Aktywne'], ['Nowy', 'Głosowanie', 'Czy jasne?', 'Tak', 'Nie', '', '', '', '', 'TAK']]);
  active = 'Tematy'; queue.push('NO', 'OK');
  env.quozSendP();
  const a3 = alerts.pop();
  L = await adm({ op: 'load' });
  ok(/Wysłano: 1/.test(a3) && L.topics.length === 1 && L.topics[0].v[2] === 'Czy jasne?', 'tematy z karty zastępują listę (po potwierdzeniu)');

  // plik XLSX/CSV z panelu
  L = await adm({ op: 'qimport', mode: 'append', rows: [['Kategoria', 'Pytanie'], ['Plik', 'Z pliku 1?', 'a', 'b', 'c', 'd', 'C', 'TAK'], ['Plik', 'Z pliku 2 (P/F)?', '', '', '', '', 'B', '', '', '', '', 'Prawda/Fałsz']] });
  ok(L.ok === 1 && L.n === 2 && L.questions.length === 18 && L.questions[17].v[2] === 'Prawda' && L.questions[17].v[7] === 'TAK', 'plik: dwa pytania dopisane, uzupełnione Prawda/Fałsz i Aktywne');
  const bad = await adm({ op: 'qimport', mode: 'replace', rows: [['Plik', '', 'a']] });
  ok(bad.ok === 0 && /wiersz 1: Podaj treść pytania/.test(bad.error), 'plik z błędem odrzucony w całości');
  L = await adm({ op: 'pimport', mode: 'replace', rows: [['Z pliku', 'Opinia', 'Co poprawić?']] });
  ok(L.ok === 1 && L.topics.length === 1 && L.topics[0].v[1] === 'Opinia', 'plik: tematy głosowań zastąpione');

  // pliki z folderu na Dysku (lista od arkusza) i iTunes bez sieci
  await post({ type: 'sync', token: TOKEN, folder: { 'foto.jpg': 'ID_foto_1234567890', 'foto': 'ID_foto_1234567890' } });
  L = await adm({ op: 'qsave', row: 0, v: ['Zdjęcia', 'Co widać?', 'a', 'b', 'c', 'd', 'A', 'TAK', 'Zdjęcie', 'foto.jpg', '', '', '', '', ''] });
  ok(L.media.join() === 'foto.jpg', 'panel: lista plików z folderu');
  await adm({ op: 'set', changes: [{ label: 'Kategoria do gry', value: 'Zdjęcia' }, { label: 'Tryb gry', value: 'Na żywo' }] });
  await post({ type: 'host', cmd: 'reset', pin: PIN }); await post({ type: 'host', cmd: 'start', pin: PIN });
  const s1 = await get('action=state');
  ok(s1.q && /lh3\.googleusercontent\.com\/d\/ID_foto_1234567890/.test(s1.q.img), 'zdjęcie z folderu w pytaniu na żywo');

  // gra na żywo w bazie → historia; usunięcie gracza; koniec sezonu GP
  ok((await post({ type: 'join', name: 'Nowy Gracz', tok: 'tok-n' })).ok === 1 && (await post({ type: 'answer', name: 'Nowy Gracz', i: 0, choice: 0, ms: 900 })).ok === 1, 'gra na żywo w bazie');
  await post({ type: 'host', cmd: 'final', pin: PIN });
  env.quozReportUi(); alerts.pop();
  ok(rows('Historia wyników').length === 3 && rows('Historia wyników')[2][5] === 'Nowy Gracz', 'zakończona gra trafia do Historii wyników');
  ok(rows('Ranking')[0][0].startsWith('Gra na żywo') && rows('Ranking')[2][1] === 'Nowy Gracz', 'karta Ranking z bieżącej gry');
  prompt = 'Nowy Gracz'; env.releaseName();
  ok(/Usunięto wpisów: [2-9]/.test(alerts.pop()) && (await get('action=state&full=1')).joined === 0, 'usunięcie gracza z bieżącej gry');
  answer = 'YES'; env.archiveGp();
  ok(/sezon w bazie wyzerowany/.test(alerts.pop()) && psql('select count(*) from qquiz.gp_odp') === '0' && Object.keys(env.__ss.sheets).some((n) => /Klasyfikacja GP \(kopia\)|Archiwum GP/.test(n)), 'koniec sezonu GP: kopia klasyfikacji w arkuszu, odpowiedzi GP usunięte');
  // Grand Prix: terminarz z arkusza, runda otwarta, wysłanie odpowiedzi, klasyfikacja
  await adm({ op: 'set', changes: [{ label: 'Pula pytań (kategoria)', value: 'Wszystkie' }] });
  env.__ss.getSheetByName('Terminarz GP').getRange(2, 1, 1, 6).setValues([[1, '', '', '', 3, 'Otwarta']]);
  env.quozTick();
  const gq = await get('action=gpquestions');
  ok(gq.ok === 1 && gq.round === 1 && gq.questions.length === 3 && gq.questions.every((x) => x.c === undefined), 'GP: runda z terminarza w arkuszu, 3 pytania bez poprawnych odpowiedzi');
  const sub = await get('action=gpsubmit&round=1&name=GP%20Nowy&tok=tok-gp&a=0,1,2&m=1000,1000,1000');
  ok(sub.ok === 1 && sub.n === 3 && sub.attempt === 1 && sub.place === 1 && sub.details.length === 3, 'GP: odpowiedzi ocenione, miejsce 1');
  const gpv = await get('action=gp&name=GP%20Nowy');
  ok(gpv.round && gpv.round.n === 1 && gpv.tries === 1 && gpv.me && gpv.me.total === sub.total, 'GP: stan rundy i klasyfikacja gracza');
  const taken = await get('action=gpsubmit&round=1&name=GP%20Nowy&tok=inny&a=0,1,2&m=1,1,1');
  ok(taken.ok === 0 && taken.taken === 1, 'GP: zajęty pseudonim odrzucony');
  const again = await post({ type: 'import', token: TOKEN, cards: {} });
  ok(again.ok === 0 && /tylko raz/.test(again.error), 'drugie przeniesienie odrzucone');
  await fetch(BASE + '/__reset');
  console.log('Q Quiz: arkusz ↔ baza – wszystkie testy zaliczone');
})().catch((e) => { console.error(e); process.exit(1); });
