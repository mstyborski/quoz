// Q Quiz: podkategorie pytań (kolumna P, np. numer wykładu) i wybór podkategorii do gry („Podkategorie do gry”).
// Sprawdza: wczytanie pliku z kolumną P, ustawienie dokładane przez serwer zaraz po „Kategoria do gry”, dobór pytań do gry
// według kategorii i podkategorii, kolejność losową z podkategoriami, raport z 16 kolumnami i pytanie z panelu z podkategorią.
// Opcjonalnie drugi argument: plik JSON {quiz: [[nagłówki], …wiersze A–P]} – wczytuje prawdziwy zestaw pytań i sprawdza, że przechodzi
// walidację serwera bez błędów. Serwer: tests/supabase/serwer_qquiz.ts.
// Użycie: node tests/supabase/qquiz_podkategorie_test.js [http://localhost:8796] [zestaw.json]
'use strict';
const fs = require('fs');
const BASE = process.argv[2] || 'http://localhost:8796', PIN = '1213', SUB = 'Podkategorie do gry';
const ok = (c, m) => { if (!c) { console.log('BŁĄD ' + m); process.exit(1); } console.log('ok   ' + m); };
const post = async (o) => (await fetch(BASE + '/exec', { method: 'POST', body: JSON.stringify(o) })).json();
const get = async (q) => (await fetch(BASE + '/exec?' + q + '&t=' + Date.now())).json();
const adm = (o) => post(Object.assign({ type: 'admin', pin: PIN }, o));
const row = (cat, q, sub, on) => [cat, q, 'a', 'b', 'c', 'd', 'A', on === false ? 'NIE' : 'TAK', 'Tekst', '', '', 'A–D', '', '', '', sub];
const setting = (L, l) => (L.settings.find((o) => o.label === l) || {}).value;

(async () => {
  await fetch(BASE + '/__reset');
  await fetch(BASE + '/__set?label=' + encodeURIComponent('Tryb gry') + '&value=' + encodeURIComponent('Na żywo'));
  let L = await adm({ op: 'load' });
  ok(L.ok === 1, 'panel: logowanie');
  const n0 = L.questions.length;
  const labels = L.settings.map((o) => o.label), ki = labels.indexOf('Kategoria do gry');
  ok(ki >= 0 && labels[ki + 1] === SUB && setting(L, SUB) === '', 'ustawienie „Podkategorie do gry” zaraz po „Kategoria do gry”, puste');

  const rows = [['Kategoria', 'Pytanie', 'A', 'B', 'C', 'D', 'Poprawna', 'Aktywne', 'Typ', 'Źródło', 'Podpis', 'Rodzaj', 'Wyjaśnienie', 'Wartość', 'Tolerancja', 'Podkategoria'],
    row('AM3', 'W8 pierwsze?', 'W8'), row('AM3', 'W8 drugie?', 'W8'), row('AM3', 'W9 pierwsze?', 'W9'),
    row('AM3', 'W10 pierwsze?', 'W10'), row('AM3', 'W10 nieaktywne?', 'W10', false), row('AM3', 'Bez podkategorii?', ''),
    row('Inny przedmiot', 'Też W8?', 'W8')];
  L = await adm({ op: 'qimport', rows, mode: 'append' });
  ok(L.ok === 1 && L.questions.length === n0 + 7, 'plik z kolumną P: 7 pytań dopisanych');
  ok(L.questions.slice(-7).map((q) => q.v[15]).join('|') === 'W8|W8|W9|W10|W10||W8', 'kolumna P zapisana w pytaniach');
  ok(L.categories.indexOf('AM3') >= 0 && L.categories.indexOf('Inny przedmiot') >= 0, 'kategorie z pliku dodane');

  L = await adm({ op: 'set', changes: [{ label: 'Kategoria do gry', value: 'AM3' }] });
  ok(L.ok === 1 && L.use.length === 5, 'kategoria AM3 bez wyboru podkategorii: 5 aktywnych pytań');
  L = await adm({ op: 'set', changes: [{ label: SUB, value: 'w8, W9' }] });
  ok(L.ok === 1 && setting(L, SUB) === 'w8, W9', 'zapis wyboru podkategorii');
  const txt = (L2) => L2.use.map((r) => L2.questions.find((q) => q.row === r).v[1]).sort().join('|');
  ok(txt(L) === 'W8 drugie?|W8 pierwsze?|W9 pierwsze?', 'do gry tylko W8 i W9 z AM3 (wielkość liter bez znaczenia), bez pytania z innej kategorii');
  L = await adm({ op: 'set', changes: [{ label: SUB, value: 'W10' }] });
  ok(txt(L) === 'W10 pierwsze?', 'W10: tylko aktywne pytanie');
  L = await adm({ op: 'set', changes: [{ label: 'Kategoria do gry', value: 'Wszystkie' }, { label: SUB, value: 'W8' }] });
  ok(txt(L) === 'Też W8?|W8 drugie?|W8 pierwsze?', 'kategoria „Wszystkie” i W8: pytania W8 ze wszystkich kategorii');
  L = await adm({ op: 'set', changes: [{ label: 'Kategoria do gry', value: 'AM3' }, { label: SUB, value: 'W8;W9;W10' }, { label: 'Losowa kolejność pytań', value: 'Tak' }] });
  ok(L.ok === 1 && L.use.length === 4, 'losowa kolejność: 4 pytania z trzech podkategorii');

  // gra na żywo: pytania z wybranych podkategorii, pole sub w pytaniu
  ok((await post({ type: 'host', cmd: 'reset', pin: PIN })).ok === 1, 'reset gry');
  ok((await post({ type: 'join', name: 'Student', tok: 'tok-s' })).ok === 1, 'uczestnik dołącza');
  ok((await post({ type: 'host', cmd: 'start', pin: PIN })).ok === 1, 'start gry');
  const seen = [];
  for (let i = 0; i < 4; i++) {
    const s = await get('action=state&name=Student');
    seen.push(s.q.sub);
    await post({ type: 'host', cmd: 'reveal', pin: PIN });
    await post({ type: 'host', cmd: 'next', pin: PIN });
  }
  ok(seen.sort().join(',') === 'W10,W8,W8,W9', 'gra: cztery pytania z W8, W9 i W10 (' + seen.join(', ') + ')');
  ok((await get('action=state&name=Student')).phase === 'final', 'po czwartym pytaniu wynik końcowy');

  // pytanie z panelu z podkategorią i raport z kolumną P
  L = await adm({ op: 'qsave', row: 0, after: 0, v: row('AM3', 'Z panelu?', 'W11') });
  ok(L.ok === 1 && L.questions[L.questions.length - 1].v[15] === 'W11', 'panel: nowe pytanie z podkategorią W11');
  const rep = await post({ type: 'report', token: process.env.QQUIZ_TOKEN || 'test-qquiz-token-0123456789abcdef0123', since: '', tsince: '' });
  if (rep.ok) {
    const P = rep.tresc && rep.tresc['Pytania'];
    ok(P && P[0].length === 16 && P[0][15].indexOf('Podkategoria') === 0 && P[P.length - 1][15] === 'W11', 'raport do arkusza: karta Pytania z kolumną P');
    ok(rep.panel[SUB] === 'W8;W9;W10', 'raport: wybór podkategorii w ustawieniach z panelu');
  } else console.log('pominięto raport (inny token serwera): ' + rep.error);

  // prawdziwy zestaw pytań (opcjonalnie)
  if (process.argv[3]) {
    const Z = JSON.parse(fs.readFileSync(process.argv[3], 'utf8')).quiz;
    const before = (await adm({ op: 'load' })).questions.length;
    L = await adm({ op: 'qimport', rows: Z, mode: 'append' });
    ok(L.ok === 1 && L.questions.length === before + Z.length - 1, 'zestaw z pliku: ' + (Z.length - 1) + ' pytań przeszło walidację serwera' + (L.ok ? '' : ': ' + L.error));
    L = await adm({ op: 'set', changes: [{ label: 'Kategoria do gry', value: Z[1][0] }, { label: SUB, value: 'W8, W9' }, { label: 'Losowa kolejność pytań', value: 'Nie' }, { label: 'Liczba pytań w quizie', value: '' }] });
    const want = Z.slice(1).filter((r) => r[0] === Z[1][0] && (r[15] === 'W8' || r[15] === 'W9')).length;
    ok(L.use.length === want, 'zestaw: W8 i W9 dają ' + want + ' pytań' + (L.use.length === want ? '' : ' (jest ' + L.use.length + ', limit ' + setting(L, 'Liczba pytań w quizie') + ')'));
  }
  console.log('Q Quiz: podkategorie – wszystkie testy zaliczone');
})().catch((e) => { console.log('BŁĄD ' + e.stack); process.exit(1); });
