// Q Quiz: zakładka „Wyniki” w panelu (op wyniki, wynik, wukryj). Sprawdza: lista gier na żywo i sesji Wyzwania, szczegóły gry
// (ranking z danymi uczestnika, analiza pytań z migawki qquiz.gry), odmowę usunięcia trwającej gry, ukrycie gry z panelu
// i to, że ukryta gra nadal trafia do raportu dla arkusza Google. Serwer: tests/supabase/serwer_qquiz.ts.
// Użycie: node tests/supabase/qquiz_wyniki_test.js [http://localhost:8796]
'use strict';
const BASE = process.argv[2] || 'http://localhost:8796', PIN = '1213';
const ok = (c, m) => { if (!c) { console.log('BŁĄD ' + m); process.exit(1); } console.log('ok   ' + m); };
const post = async (o) => (await fetch(BASE + '/exec', { method: 'POST', body: JSON.stringify(o) })).json();
const get = async (q) => (await fetch(BASE + '/exec?' + q + '&t=' + Date.now())).json();
const adm = (o) => post(Object.assign({ type: 'admin', pin: PIN }, o));
const host = (cmd) => post({ type: 'host', cmd, pin: PIN });

(async () => {
  await fetch(BASE + '/__reset');
  await fetch(BASE + '/__set?label=' + encodeURIComponent('Tryb gry') + '&value=' + encodeURIComponent('Na żywo'));
  await fetch(BASE + '/__set?label=' + encodeURIComponent('Liczba pytań w quizie') + '&value=3');
  const L = await adm({ op: 'load' });
  ok(L.ok === 1 && L.wyn === 1, 'panel zna zakładkę Wyniki (wyn: 1)');
  ok((await post({ type: 'admin', pin: '0000', op: 'wyniki' })).ok !== 1, 'wyniki bez PIN-u: odmowa');
  let W = await adm({ op: 'wyniki' });
  ok(W.ok === 1 && Array.isArray(W.live) && W.live.length === 0, 'pusta baza: brak gier na liście');

  ok((await host('reset')).ok === 1, 'reset gry');
  for (const n of ['Ala', 'Bolek', 'Cezary']) ok((await post({ type: 'join', name: n, tok: 'tok-' + n })).ok === 1, 'dołącza ' + n);
  ok((await host('start')).ok === 1, 'start gry');
  let s = await get('action=state&name=Ala');
  const game = s.game;
  for (let i = 0; i < 3; i++) {
    s = await get('action=state&name=Ala');
    const n = s.q.o.length;
    await post({ type: 'answer', game, name: 'Ala', i: s.i, choice: 0, round: s.round, ms: 1200 });
    await post({ type: 'answer', game, name: 'Bolek', i: s.i, choice: 1 % n, round: s.round, ms: 2400 });
    if (i < 2) await post({ type: 'answer', game, name: 'Cezary', i: s.i, choice: 0, round: s.round, ms: 3000 });
    if (i === 0) {
      W = await adm({ op: 'wyniki' });
      const g = W.live.find((r) => r.klucz === game);
      ok(g && g.trwa === true && g.biezaca === true, 'trwająca gra na liście z oznaczeniem „trwa”');
      const H = await adm({ op: 'wukryj', rodzaj: 'live', klucz: game });
      ok(H.ok !== 1 && /trwa/.test(H.error || ''), 'trwającej gry nie da się usunąć z panelu');
    }
    await host('reveal'); await host('next');
  }
  ok((await get('action=state&name=Ala')).phase === 'final', 'wynik końcowy');

  W = await adm({ op: 'wyniki' });
  const g = W.live.find((r) => r.klucz === game);
  ok(g && g.graczy === 3 && g.pytan === 3 && g.trwa === false && g.quiz, 'lista: 3 graczy, 3 pytania, nazwa quizu z migawki (' + (g && g.quiz) + ')');
  const D = await adm({ op: 'wynik', rodzaj: 'live', klucz: game });
  ok(D.ok === 1 && D.rank.length === 3 && D.rank[0].miejsce === 1, 'szczegóły: ranking 3 osób');
  ok(D.pytania.length === 3 && D.pytania.every((p) => p.q && p.o.length >= 2), 'szczegóły: treść 3 pytań z migawki');
  ok(D.pytania[0].n === 3 && D.pytania[2].n === 2, 'liczba odpowiedzi na pytania 1 i 3');
  ok(D.pytania[0].dist['0'] === 2 && D.pytania[0].ms === 2200, 'rozkład wyborów i średni czas pytania 1');
  const okA = D.pytania.filter((p) => p.c === 0).length;
  ok(D.rank.find((r) => r.name === 'Ala').good === okA, 'Ala ma tyle dobrych, ile pytań z poprawną A (' + okA + ')');

  // Wyzwanie: sesja dnia (okno otwarte bez ograniczeń)
  for (const l of ['Tryb dowolny: otwarty od', 'Tryb dowolny: otwarty do']) await fetch(BASE + '/__set?label=' + encodeURIComponent(l) + '&value=');
  ok((await post({ type: 'result', name: 'Dorota', tok: 'tok-d', pts: 500, good: 2, att: 'a1' })).ok === 1, 'Wyzwanie: wynik Doroty');
  ok((await post({ type: 'result', name: 'Dorota', tok: 'tok-d', pts: 800, good: 3, att: 'a2' })).ok === 1, 'Wyzwanie: druga próba Doroty');
  W = await adm({ op: 'wyniki' });
  ok(W.wolne.length === 1 && W.wolne[0].graczy === 1 && W.wolne[0].prob === 2, 'lista: sesja Wyzwania (1 osoba, 2 próby)');
  const F = await adm({ op: 'wynik', rodzaj: 'wolne', klucz: W.wolne[0].klucz });
  ok(F.ok === 1 && F.rank[0].pts === 800 && F.rank[0].first === 500 && F.rank[0].tries === 2, 'Wyzwanie: najlepszy wynik, pierwsza próba, liczba prób');

  // usunięcie z panelu: znika z listy, zostaje w raporcie
  let H = await adm({ op: 'wukryj', rodzaj: 'live', klucz: game });
  ok(H.ok === 1 && !H.live.some((r) => r.klucz === game), 'gra usunięta z panelu');
  H = await adm({ op: 'wukryj', rodzaj: 'wolne', klucz: W.wolne[0].klucz });
  ok(H.ok === 1 && H.wolne.length === 0, 'sesja Wyzwania usunięta z panelu');
  await new Promise((r) => setTimeout(r, 1100));
  ok((await post({ type: 'result', name: 'Edek', tok: 'tok-e', pts: 300, good: 1, att: 'e1' })).ok === 1, 'Wyzwanie: nowy wynik po usunięciu sesji');
  W = await adm({ op: 'wyniki' });
  ok(W.wolne.length === 1 && W.wolne[0].graczy === 1, 'późniejszy wynik z tego dnia wraca na listę');
  const F2 = await adm({ op: 'wynik', rodzaj: 'wolne', klucz: W.wolne[0].klucz });
  ok(F2.rank.length === 1 && F2.rank[0].name === 'Edek', 'szczegóły pokazują tylko wyniki po usunięciu');
  const rep = await post({ type: 'report', token: process.env.QQUIZ_TOKEN || 'test-qquiz-token-0123456789abcdef0123', since: '', tsince: '' });
  if (rep.ok) {
    const txt = JSON.stringify(rep);
    ok(txt.indexOf('Bolek') >= 0 && txt.indexOf('Dorota') >= 0, 'raport do arkusza nadal zawiera usunięte gry');
  } else console.log('pominięto raport (inny token serwera): ' + rep.error);
  console.log('Wyniki w panelu: wszystko w porządku.');
})().catch((e) => { console.log('BŁĄD ' + (e.stack || e)); process.exit(1); });
