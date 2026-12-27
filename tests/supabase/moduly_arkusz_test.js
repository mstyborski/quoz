// Q Impo, Q Pytania, Q Fiszki: arkusz Google ↔ baza QUOZ. Prawdziwy <moduł>/apps_script.gs na mocku arkusza najpierw działa
// jak dawniej (gra, sesja, konto uczestnika), potem z edytora łączy się z bazą i przenosi dane (quozPolaczZEdytora,
// quozPrzeniesZEdytora), publikuje zmiany z karty Sterowanie (i Karty w Fiszkach) i pobiera raport.
// Serwery: tests/supabase/serwer_moduly.ts (porty 8797–8799). Użycie: node tests/supabase/moduly_arkusz_test.js
'use strict';
process.env.TZ = 'Europe/Warsaw';
const fs = require('fs'), path = require('path'), vm = require('vm'), { execFileSync } = require('child_process');
const { makeEnv } = require('../server.js');
const ROOT = path.join(__dirname, '..', '..'), PIN = '1213';
const PORTS = { impo: 8797, pytania: 8798, fiszki: 8799 };
const TOKENS = { impo: 'test-qimpo-token-0123456789abcdef01234', pytania: 'test-qpytania-token-0123456789abcdef0123', fiszki: 'test-qfiszki-token-0123456789abcdef01234' };
const ok = (c, m) => { if (!c) { console.log('BŁĄD ' + m); process.exit(1); } console.log('ok   ' + m); };

function sheetEnv(mod) {
  const env = makeEnv(JSON.parse(fs.readFileSync(path.join(ROOT, 'tests', mod + '_fixture.json'), 'utf8')));
  const alerts = [], logs = [], trig = [];
  env.SpreadsheetApp.getUi = () => ({ createMenu: () => ({ items: [], addItem(a, f) { this.items.push(f); return this; }, addSeparator() { return this; }, addToUi() { env.__menu = this.items; } }),
    alert: (a, b) => { alerts.push(String(a) + ' ' + (typeof b === 'string' ? b : '')); return 'OK'; },
    prompt: () => ({ getSelectedButton: () => 'OK', getResponseText: () => '' }),
    Button: { OK: 'OK', YES: 'YES', NO: 'NO', CANCEL: 'CANCEL', CLOSE: 'CLOSE' }, ButtonSet: { OK_CANCEL: 1, YES_NO: 2, YES_NO_CANCEL: 3 } });
  env.ScriptApp = { getProjectTriggers: () => trig, deleteTrigger: (t) => trig.splice(trig.indexOf(t), 1),
    newTrigger: (h) => { const b = { forSpreadsheet: () => b, onEdit: () => b, timeBased: () => b, everyMinutes: () => b, onWeekDay: () => b, atHour: () => b, create: () => trig.push({ getHandlerFunction: () => h }) }; return b; },
    WeekDay: { SUNDAY: 0 } };
  const base = 'http://localhost:' + PORTS[mod];
  // adres produkcyjny z kodu podmieniamy na lokalny serwer
  env.UrlFetchApp = { fetch: (url, o) => { const out = execFileSync('curl', ['-s', '-X', 'POST', '--data-binary', '@-', base + '/exec'], { input: o.payload }).toString(); return { getContentText: () => out, getResponseCode: () => 200 }; } };
  env.Logger = { log: (s) => logs.push(String(s)) };
  env.console = console;
  vm.createContext(env);
  vm.runInContext(fs.readFileSync(path.join(ROOT, mod, 'apps_script.gs'), 'utf8'), env);
  vm.runInContext('backupNow = function () { return "kopia"; }', env);
  const rows = (n) => (env.__ss.getSheetByName(n) || { d: [] }).d.filter((r) => r.some((x) => x !== '' && x !== null && x !== undefined));
  const old = (o) => JSON.parse(env.doPost({ postData: { contents: JSON.stringify(o) } }).t);
  const setSter = (k, v) => { const r = env.__ss.getSheetByName('Sterowanie').d.find((x) => x[0] === k); r[1] = v; env.quozEdited({ range: { getSheet: () => ({ getName: () => 'Sterowanie' }) } }); };
  const post = async (o) => (await fetch(base + '/exec', { method: 'POST', body: JSON.stringify(o) })).json();
  const get = async (q) => (await fetch(base + '/exec?' + q)).json();
  const tick5 = () => { const D = Date; global.Date = class extends D { constructor(...a) { super(...(a.length ? a : [2026, 11, 10, 12, 5])); } static now() { return D.now(); } }; env.Date = global.Date; try { env.quozTick(); } finally { global.Date = D; env.Date = D; } };
  return { env, alerts, logs, rows, old, setSter, post, get, base, tick5 };
}
async function prepare(t, mod) {
  await fetch(t.base + '/__wipe');
  t.env.onOpen(); ok(t.env.__menu.includes('quozImport') && !t.env.__menu.includes('quozReportUi'), mod + ': menu przed przeniesieniem ma „połącz” i „przenieś”');
  t.env.quozPolaczZEdytora();
  ok(/Add new secret/.test(t.logs[0]) && t.logs[0].includes(t.env.QZ.secret), mod + ': z edytora – adres zapisany, instrukcja sekretu w dzienniku');
  // w testach sekret ma wartość ze stałej serwera testowego (jak po dodaniu go w Supabase)
  t.env.PropertiesService.getScriptProperties().setProperty(t.env.QZ.secret, TOKENS[mod]);
  t.env.quozPrzeniesZEdytora();
  ok(/przeniesione do bazy/.test(t.logs[1]), mod + ': przeniesienie z edytora: ' + t.logs[1].split('\n')[2]);
  t.env.quozPrzeniesZEdytora();
  ok(/jest już w bazie/.test(t.logs[2]), mod + ': drugie przeniesienie odrzucone');
  ok(/nowym adresem/.test(t.old({ type: 'host', cmd: 'check', pin: PIN }).error), mod + ': stary adres odmawia po przeniesieniu');
  t.env.onOpen(); ok(t.env.__menu.includes('quozReportUi') && !t.env.__menu.includes('quozImport'), mod + ': menu po przeniesieniu: wyślij zmiany, pobierz raport');
}

(async () => {
  // ---------- Q Impo ----------
  {
    const t = sheetEnv('impo');
    t.env.ensure_();
    const g = JSON.parse(t.env.doPost({ postData: { contents: JSON.stringify({ type: 'host', cmd: 'create', pin: PIN }) } }).t);
    ['Ala', 'Bartek', 'Celina'].forEach((n, i) => t.old({ type: 'join', g: g.code, tok: 't' + i, name: n }));
    ok(t.old({ type: 'host', cmd: 'deal', g: g.code, pin: PIN }).ok === 1, 'impo: Apps Script – runda rozdana (wpis w historii)');
    const nw = t.rows('Hasła').length - 1;
    await prepare(t, 'impo');
    const L = await t.post({ type: 'admin', op: 'load', pin: PIN });
    ok(L.ok && L.words.length === nw, 'impo: wszystkie hasła w bazie (' + nw + ')');
    const c = await t.post({ type: 'host', cmd: 'create', pin: PIN });
    for (const [i, n] of ['Ala', 'Bartek', 'Celina'].entries()) await t.post({ type: 'join', g: c.code, tok: 'n' + i, name: n });
    ok((await t.post({ type: 'host', cmd: 'deal', g: c.code, pin: PIN })).phase === 'play', 'impo: nowy serwer – runda rozdana');
    await t.post({ type: 'admin', op: 'wbulk', pin: PIN, cat: 'Testowa', text: 'Kompas; Busola' });
    await t.post({ type: 'admin', op: 'set', pin: PIN, changes: [{ label: 'Paleta kolorów', value: 'Fiolet' }] });
    t.env.quozReportUi();
    ok(t.rows('Historia rund').length === 3, 'impo: raport – historia rund z obu serwerów');
    ok(t.rows('Hasła').some((r) => r[1] === 'Kompas' && r[2] === 'Busola'), 'impo: raport – hasło dodane w panelu jest w arkuszu');
    ok(t.rows('Sterowanie').find((r) => r[0] === 'Paleta kolorów')[1] === 'Fiolet', 'impo: ustawienie z panelu wraca do Sterowania');
    t.setSter('Nazwa gry', 'Impostor na rejsie'); t.env.quozTick();
    ok((await t.get('action=config')).title === 'Impostor na rejsie', 'impo: zmiana w karcie Sterowanie opublikowana w ciągu minuty');
    t.setSter('PIN prowadzącego', '24681357'); t.env.quozTick();
    ok((await t.post({ type: 'host', cmd: 'check', pin: '24681357' })).ok === 1 && (await t.post({ type: 'host', cmd: 'check', pin: PIN })).error === 'pin', 'impo: nowy PIN z arkusza działa, stary nie');
    t.tick5(); ok(true, 'impo: przebieg co 5 minut bez błędu');
  }
  // ---------- Q Pytania ----------
  {
    const t = sheetEnv('pytania');
    const s = t.old({ type: 'host', cmd: 'create', pin: PIN, name: 'Wykład 1' });
    t.old({ type: 'ask', s: s.code, tok: 'dev-a', txt: 'Czy będzie kolokwium?' });
    t.old({ type: 'ask', s: s.code, tok: 'dev-b', txt: 'Gdzie są slajdy?' });
    t.old({ type: 'vote', s: s.code, tok: 'dev-b', id: s.code + '-1', on: true });
    await prepare(t, 'pytania');
    const st = await t.get('action=state&s=' + s.code + '&tok=dev-b');
    ok(st.ok && st.qs.length === 2 && st.qs.find((q) => q.id === s.code + '-1').mine === 1, 'pytania: sesja, pytania i głos urządzenia przeniesione (ten sam skrót urządzenia)');
    const a = await t.post({ type: 'ask', s: s.code, tok: 'dev-c', txt: 'Czy można korzystać ze wzorów?' });
    ok(a.ok && a.sent === 'pub' && a.qs.some((q) => q.id === s.code + '-3'), 'pytania: nowe pytanie dostaje kolejny numer');
    t.env.quozReportUi();
    ok(t.rows('Pytania').length === 4 && t.rows('Sesje').length === 2, 'pytania: raport – karty Sesje i Pytania');
    ok(t.rows('Podsumowanie').some((r) => r[0] === s.code && r[3] === 3), 'pytania: karta Podsumowanie odświeżona po raporcie');
    t.setSter('Odstęp między pytaniami jednej osoby (s)', 0); t.setSter('Nazwa', 'Pytania z sali'); t.env.quozTick();
    ok((await t.get('action=config')).title === 'Pytania z sali', 'pytania: zmiana w karcie Sterowanie opublikowana');
    const r = await t.post({ type: 'host', cmd: 'export', s: '*', to: 'sheet', pin: PIN });
    ok(r.ok === 0 && /XLSX/.test(r.error), 'pytania: eksport do nowego arkusza Google zastąpiony plikiem XLSX');
  }
  // ---------- Q Fiszki ----------
  {
    const t = sheetEnv('fiszki');
    const code = t.rows('Grupy')[1][1];
    const r0 = t.old({ type: 'login', create: 1, name: 'Ola', pin: '4321', code });
    ok(r0.ok && r0.created === 1, 'fiszki: Apps Script – konto założone kodem grupy');
    const deck = r0.decks[0].name, L0 = t.old({ type: 'load', name: 'Ola', pin: '4321', deck });
    t.old({ type: 'sync', name: 'Ola', pin: '4321', items: [{ id: L0.cards[0].id, r: 'ok', sid: 's1' }] });
    await prepare(t, 'fiszki');
    const L = await t.post({ type: 'login', name: 'Ola', pin: '4321' });
    ok(L.ok && L.decks.find((d) => d.name === deck).boxes[1] === 1, 'fiszki: dawny PIN działa w bazie, postęp przeniesiony');
    const ph = execFileSync('psql', ['-h', '/tmp', '-p', '54329', '-U', 'postgres', '-d', process.env.QUOZ_DB || 'quoz_test', '-At', '-c', "select pin from qfiszki.uczestnicy where klucz = 'ola'"]).toString().trim();
    ok(ph.split('$').length === 3, 'fiszki: po logowaniu dawny skrót PIN-u zastąpiony PBKDF2');
    ok((await t.post({ type: 'login', name: 'Ola', pin: '4321' })).ok === 1 && (await t.post({ type: 'login', name: 'Ola', pin: '1111' })).ok === 0, 'fiszki: logowanie po zmianie skrótu');
    const k = t.env.__ss.getSheetByName('Karty').d; k.push([deck, 'Nowa karta z arkusza', 'Odpowiedź', '', 'TAK', '']);
    t.env.quozEdited({ range: { getSheet: () => ({ getName: () => 'Karty' }) } }); t.env.quozTick();
    const L2 = await t.post({ type: 'load', name: 'Ola', pin: '4321', deck });
    ok(L2.cards.some((c) => c.f === 'Nowa karta z arkusza') && L2.cards.find((c) => c.id === L0.cards[0].id).box === 2, 'fiszki: karta dopisana w arkuszu trafia do aplikacji, postęp zostaje');
    // v2.2: wiersze wpisane bez zdarzenia edycji (skrypt, API Arkuszy) też trafiają do aplikacji
    k.push([deck, 'Karta wklejona przez API', 'Odpowiedź', '', 'TAK', 'api-01']); t.env.quozTick();
    ok((await t.post({ type: 'load', name: 'Ola', pin: '4321', deck })).cards.some((c) => c.f === 'Karta wklejona przez API'), 'fiszki: karta dopisana bez zdarzenia edycji trafia do aplikacji (skrót kart)');
    const im = await t.post({ type: 'admin', op: 'import', pin: PIN, cat: 'Wszystkie', deck: 'Z quizu' });
    ok(im.ok && im.added > 0, 'fiszki: import z quizu w panelu (pytania Q Quizu z bazy): ' + im.added);
    t.env.quozReportUi();
    ok(t.rows('Karty').filter((r) => r[0] === 'Z quizu').length === im.added, 'fiszki: karty z importu dopisane w karcie Karty');
    ok(t.rows('Uczestnicy').some((r) => r[0] === 'ola' && r[2] === '(w bazie)') && !JSON.stringify(t.rows('Uczestnicy')).includes('4321'), 'fiszki: raport – uczestnicy bez PIN-ów');
    ok(t.rows('Postępy').some((r) => r[0] === 'ola' && r[3] === 2), 'fiszki: raport – postępy');
    t.env.quozTick();
    const L3 = await t.post({ type: 'login', name: 'Ola', pin: '4321' });
    ok(L3.ok, 'fiszki: kolejna publikacja kart (z dopisanymi z importu) nie psuje logowania');
    const n = execFileSync('psql', ['-h', '/tmp', '-p', '54329', '-U', 'postgres', '-d', process.env.QUOZ_DB || 'quoz_test', '-At', '-c', "select count(*) from qfiszki.karty where talia = 'Z quizu'"]).toString().trim();
    t.env.PropertiesService.getScriptProperties().setProperty('QUOZ_BRUD', '1'); t.env.quozTick();
    const n2 = execFileSync('psql', ['-h', '/tmp', '-p', '54329', '-U', 'postgres', '-d', process.env.QUOZ_DB || 'quoz_test', '-At', '-c', "select count(*) from qfiszki.karty where talia = 'Z quizu'"]).toString().trim();
    ok(n === n2 && Number(n) === im.added, 'fiszki: publikacja z arkusza zachowuje karty z importu');
    // redakcja talii w panelu (v2.1): scalanie z publikacją arkusza i pełna karta Karty w raporcie
    const id0 = L0.cards[0].id, K = () => t.env.__ss.getSheetByName('Karty').d, row = (id) => K().find((r) => r[5] === id);
    const idN = row(L2.cards.find((c) => c.f === 'Nowa karta z arkusza').id)[5];
    const cs = await t.post({ type: 'admin', op: 'csave', pin: PIN, id: id0, deck, f: 'Zmienione w panelu', b: 'Tył z panelu', h: '', on: true });
    ok(cs.ok && cs.cards.find((c) => c.id === id0).f === 'Zmienione w panelu', 'fiszki: panel – zapis karty');
    const idDel = cs.cards.find((c) => c.deck === 'Z quizu').id;
    ok((await t.post({ type: 'admin', op: 'cdel', pin: PIN, ids: [idDel] })).cards.every((c) => c.id !== idDel), 'fiszki: panel – usunięcie karty');
    row(idN)[1] = 'Nowa karta z arkusza (poprawiona)';
    t.env.quozEdited({ range: { getSheet: () => ({ getName: () => 'Karty' }) } }); t.env.quozTick();
    const L4 = await t.post({ type: 'load', name: 'Ola', pin: '4321', deck });
    ok(L4.cards.find((c) => c.id === id0).f === 'Zmienione w panelu' && L4.cards.some((c) => c.f === 'Nowa karta z arkusza (poprawiona)'), 'fiszki: publikacja arkusza zachowuje kartę zmienioną w panelu i przyjmuje inne zmiany');
    ok(L4.cards.find((c) => c.id === id0).box === 2, 'fiszki: zmiana treści w panelu nie kasuje postępu');
    const C1 = await t.post({ type: 'admin', op: 'cards', pin: PIN });
    ok(C1.cards.every((c) => c.id !== idDel), 'fiszki: karta usunięta w panelu nie wraca z arkusza');
    t.env.quozReportUi();
    ok(row(id0)[1] === 'Zmienione w panelu' && !row(idDel) && row(idN)[1] === 'Nowa karta z arkusza (poprawiona)', 'fiszki: raport zastępuje kartę Karty wersją z bazy');
    row(id0)[1] = 'Poprawione w arkuszu';
    t.env.quozEdited({ range: { getSheet: () => ({ getName: () => 'Karty' }) } }); t.env.quozTick();
    const L5 = await t.post({ type: 'load', name: 'Ola', pin: '4321', deck });
    ok(L5.cards.find((c) => c.id === id0).f === 'Poprawione w arkuszu', 'fiszki: po raporcie arkusz znów redaguje tę kartę');
    const rn = await t.post({ type: 'admin', op: 'cren', pin: PIN, deck: 'Z quizu', to: 'Żeglarstwo' });
    ok(rn.ok && rn.decks.some((d) => d.name === 'Żeglarstwo') && !rn.decks.some((d) => d.name === 'Z quizu'), 'fiszki: panel – zmiana nazwy talii');
    // zakładki przedmiotów (v2.3): „Karty – przedmiot” według części nazwy talii przed „ / ”
    const ss = t.env.__ss, tab = (n) => (ss.getSheetByName(n) || { d: [] }).d.slice(1).filter((r) => r[1]);
    K().push(['Analiza X / W1', 'Pierwsza karta przedmiotu', 'a', '', 'TAK', ''], ['Analiza X / W2', 'Druga karta przedmiotu', 'b', '', 'TAK', ''], ['Przedmiot Y / K1', 'Karta Y', 'c', '', 'TAK', '']);
    t.env.quozRozdzielUi();
    ok(tab('Karty – Analiza X').length === 2 && tab('Karty – Przedmiot Y').length === 1 && !tab('Karty').some((r) => r[0].includes(' / ')), 'fiszki: karty przedmiotów przeniesione do zakładek „Karty – przedmiot”');
    ok(tab('Karty').some((r) => r[0] === deck), 'fiszki: talie bez przedmiotu zostają w zakładce Karty');
    t.env.quozTick();
    let C2 = await t.post({ type: 'admin', op: 'cards', pin: PIN });
    ok(['Pierwsza karta przedmiotu', 'Druga karta przedmiotu', 'Karta Y'].every((f) => C2.cards.some((c) => c.f === f)) && C2.cards.some((c) => c.id === id0), 'fiszki: publikacja wysyła karty ze wszystkich zakładek');
    ok(tab('Karty – Analiza X').every((r) => r[5]), 'fiszki: karty w zakładkach przedmiotów dostają Id');
    // zmiana nazwy zakładki: nowe karty przedmiotu trafiają tam, gdzie leżą jego karty
    const sx = ss.sheets['Karty – Analiza X']; delete ss.sheets['Karty – Analiza X']; sx.name = 'Karty – AX'; ss.sheets['Karty – AX'] = sx;
    await t.post({ type: 'admin', op: 'csave', pin: PIN, deck: 'Analiza X / W3', f: 'Karta z panelu', b: 'd', h: '', on: true });
    t.env.quozReportUi();
    ok(tab('Karty – AX').length === 3 && tab('Karty – AX').some((r) => r[1] === 'Karta z panelu') && !ss.getSheetByName('Karty – Analiza X'), 'fiszki: raport zapisuje kartę z panelu w zakładce jej przedmiotu (także po zmianie nazwy zakładki)');
    ok(tab('Karty – Przedmiot Y').length === 1 && !tab('Karty').some((r) => r[0].includes(' / ')) && tab('Karty').some((r) => r[5] === id0), 'fiszki: raport nie przenosi kart między zakładkami');
    sx.d.find((r) => r[1] === 'Druga karta przedmiotu')[2] = 'b poprawione';
    t.env.quozEdited({ range: { getSheet: () => ({ getName: () => 'Karty – AX' }) } }); t.env.quozTick();
    C2 = await t.post({ type: 'admin', op: 'cards', pin: PIN });
    ok(C2.cards.find((c) => c.f === 'Druga karta przedmiotu').b === 'b poprawione' && C2.cards.some((c) => c.f === 'Karta z panelu'), 'fiszki: zmiana w zakładce przedmiotu trafia do aplikacji');
    // karta dopisana przez raport (bez pełnej wersji) dla nowego przedmiotu zakłada zakładkę
    await t.post({ type: 'admin', op: 'csave', pin: PIN, deck: 'Nowy Z / A', f: 'Karta Z', b: 'e', h: '', on: true });
    t.env.quozReportUi();
    ok(tab('Karty – Nowy Z').length === 1, 'fiszki: nowy przedmiot dostaje własną zakładkę');
  }
  console.log('Q Impo, Q Pytania, Q Fiszki: arkusz ↔ baza – wszystkie testy zaliczone');
})().catch((e) => { console.error(e); process.exit(1); });
