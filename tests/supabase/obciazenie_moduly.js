// Obciążenie Q Impo, Q Pytań i Q Fiszek na serwerach w bazie (tests/supabase/serwer_moduly.ts, porty 8797–8799):
// 40 graczy w jednej grze Impo (dołączenie, odpytywanie stanu, głosowanie), 65 osób w jednej sesji pytań
// (pytania, głosy, odpytywanie) i 65 uczestników fiszek naraz (logowanie, talia, zapis postępów).
// Użycie: node tests/supabase/obciazenie_moduly.js
'use strict';
const PIN = '1213', T = [];
const ok = (c, m) => { if (!c) { console.log('BŁĄD ' + m); process.exit(1); } console.log('ok   ' + m); };
async function call(port, o, q) {
  const t0 = Date.now();
  const r = await fetch('http://localhost:' + port + '/exec' + (q ? '?' + q : ''), o ? { method: 'POST', body: JSON.stringify(o) } : undefined);
  const d = await r.json(); T.push(Date.now() - t0); return d;
}
const stat = (label) => { const s = T.slice().sort((a, b) => a - b), m = s[Math.floor(s.length / 2)], p = s[Math.floor(s.length * 0.95)]; ok(p < 1500, `${label}: ${s.length} żądań, mediana ${m} ms, p95 ${p} ms`); T.length = 0; };

(async () => {
  for (const p of [8797, 8798, 8799]) await fetch('http://localhost:' + p + '/__reset');   // dane z fikstur (wcześniejsze testy zmieniają PIN-y)
  // Q Impo: 40 graczy
  const g = await call(8797, { type: 'host', cmd: 'create', pin: PIN });
  const J = await Promise.all(Array.from({ length: 40 }, (_, i) => call(8797, { type: 'join', g: g.code, tok: 'L' + i, name: 'Gracz ' + i })));
  ok(J.every((r) => r.ok) && J.some((r) => r.names.length === 40), 'impo: 40 graczy dołączyło naraz');
  ok((await call(8797, { type: 'host', cmd: 'deal', g: g.code, pin: PIN, opt: { imp: 3 } })).phase === 'play', 'impo: rozdanie');
  await Promise.all(Array.from({ length: 40 }, (_, i) => call(8797, null, 'action=state&g=' + g.code + '&tok=L' + i)));
  await call(8797, { type: 'host', cmd: 'vote', g: g.code, pin: PIN });
  const V = await Promise.all(Array.from({ length: 40 }, (_, i) => call(8797, { type: 'vote', g: g.code, tok: 'L' + i, target: 'Gracz ' + ((i + 1) % 40) })));
  ok(V.every((r) => r.ok), 'impo: 40 głosów naraz przyjętych');
  const R = await call(8797, { type: 'host', cmd: 'reveal', g: g.code, pin: PIN });
  ok(R.rev.vote.votes === 40, 'impo: wszystkie głosy policzone (żaden nie zginął przy równoczesnym zapisie)');
  stat('impo');

  // Q Pytania: 65 osób
  const s = await call(8798, { type: 'host', cmd: 'create', pin: PIN, name: 'Obciążenie' });
  const A = await Promise.all(Array.from({ length: 65 }, (_, i) => call(8798, { type: 'ask', s: s.code, tok: 'P' + i, txt: 'Pytanie numer ' + i + ' z sali', cid: 'c' + i })));
  ok(A.every((r) => r.ok), 'pytania: 65 pytań naraz przyjętych');
  const ids = A.map((r) => r.qs.find((q) => q.own).id);
  ok(new Set(ids).size === 65, 'pytania: numery pytań bez powtórzeń');
  const VV = await Promise.all(Array.from({ length: 65 }, (_, i) => call(8798, { type: 'vote', s: s.code, tok: 'P' + i, id: ids[(i + 1) % 65], on: true })));
  ok(VV.every((r) => r.ok), 'pytania: 65 głosów naraz');
  const P = await Promise.all(Array.from({ length: 65 }, (_, i) => call(8798, null, 'action=state&s=' + s.code + '&tok=P' + i)));
  ok(P.every((r) => r.qs.length === 65 && r.qs.every((q) => q.v === 1)), 'pytania: każde pytanie ma dokładnie jeden głos');
  const dup = await call(8798, { type: 'ask', s: s.code, tok: 'P0', txt: 'Pytanie numer 0 z sali', cid: 'c0' });
  ok(dup.ok && dup.dup === 1, 'pytania: ponowienie tej samej wysyłki nie dubluje pytania');
  stat('pytania');

  // Q Fiszki: 65 uczestników
  const code = 'ABC234';
  const L = await Promise.all(Array.from({ length: 65 }, (_, i) => call(8799, { type: 'login', create: 1, name: 'Student ' + i, pin: '12' + String(i).padStart(2, '0'), code })));
  ok(L.every((r) => r.ok && r.created === 1), 'fiszki: 65 kont założonych naraz');
  const D = await Promise.all(Array.from({ length: 65 }, (_, i) => call(8799, { type: 'load', name: 'Student ' + i, pin: '12' + String(i).padStart(2, '0'), deck: 'RR2' })));
  const S = await Promise.all(D.map((d, i) => call(8799, { type: 'sync', name: 'Student ' + i, pin: '12' + String(i).padStart(2, '0'), items: d.cards.map((c) => ({ id: c.id, r: 'ok', sid: 'x' + i })) })));
  ok(S.every((r) => r.ok && r.saved === D[0].cards.length), 'fiszki: 65 paczek postępów zapisanych naraz');
  stat('fiszki');
  console.log('Obciążenie modułów: wszystkie testy zaliczone');
})().catch((e) => { console.error(e); process.exit(1); });
