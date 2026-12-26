// Q Quiz na Postgresie: gra na żywo z N graczami naraz przez HTTP. Każdy telefon odpytuje stan co ~1,5 s (jak v2/index.html),
// dołącza, odpowiada na każde pytanie (część zmienia zdanie), ekran TV odpytuje pełny stan i prowadzi grę.
// Sprawdza: brak błędów, komplet graczy i odpowiedzi w raporcie, ranking dla wszystkich, czasy odpowiedzi serwera.
// Użycie: node tests/supabase/obciazenie_qquiz.js http://localhost:8796 [liczba_graczy=65]
'use strict';
const BASE = process.argv[2] || 'http://localhost:8796', N = Number(process.argv[3]) || 65, PIN = '1213';
const times = [];
async function timed(p) { const t0 = performance.now(); const r = await p; const d = await r.json(); times.push(performance.now() - t0); return d; }
const post = (o) => timed(fetch(BASE + '/exec', { method: 'POST', body: JSON.stringify(o) }));
const get = (q) => timed(fetch(BASE + '/exec?' + q + '&t=' + Date.now()));
const sheet = async (n) => (await fetch(BASE + '/__sheet?n=' + encodeURIComponent(n))).json();
const pause = (ms) => new Promise((r) => setTimeout(r, ms));
const host = (cmd) => post({ type: 'host', cmd, pin: PIN });

(async () => {
  await fetch(BASE + '/__reset');
  await fetch(BASE + '/__set?label=' + encodeURIComponent('Tryb gry') + '&value=' + encodeURIComponent('Na żywo'));
  await fetch(BASE + '/__set?label=' + encodeURIComponent('Bonus za serię poprawnych odpowiedzi') + '&value=Tak');
  if (!(await host('reset')).ok) throw new Error('reset');
  const errs = []; let stop = false, polls = 0;
  const names = Array.from({ length: N }, (_, k) => 'Gracz ' + String(k + 1).padStart(2, '0'));
  const t0 = performance.now();
  // telefony: dołączenie i odpytywanie stanu
  const answered = {};
  const phones = names.map(async (name, k) => {
    await get('action=config');
    const j = await post({ type: 'join', name, tok: 'tok-' + k });
    if (!j.ok) errs.push('join ' + name + ': ' + JSON.stringify(j));
    while (!stop) {
      const s = await get('action=state&name=' + encodeURIComponent(name)); polls++;
      if (s.error || s.busy) errs.push('state ' + name + ': ' + JSON.stringify(s));
      if (s.phase === 'question' && answered[name + '|' + s.i] === undefined) {
        answered[name + '|' + s.i] = 1;
        await pause(Math.random() * 1500);
        const a = await post({ type: 'answer', game: s.game, name, i: s.i, choice: (k + s.i) % s.q.o.length, round: s.round, ms: 1000 + k * 10 });
        if (!a.ok) errs.push('answer ' + name + ': ' + JSON.stringify(a));
        if (k % 5 === 0) { const b = await post({ type: 'answer', game: s.game, name, i: s.i, choice: (k + s.i + 1) % s.q.o.length, round: s.round, ms: 1500 }); if (!b.ok) errs.push('zmiana ' + name + ': ' + JSON.stringify(b)); }
      }
      await pause(1200 + Math.random() * 600);
    }
  });
  // ekran TV: czeka na graczy, prowadzi 5 pytań
  const tv = (async () => {
    for (;;) { const s = await get('action=state&full=1'); if (s.joined >= N) break; await pause(500); }
    const st = await host('start'); if (!st.ok) throw new Error('start ' + JSON.stringify(st));
    for (let q = 0; q < 5; q++) {
      for (let w = 0; w < 30; w++) { const s = await get('action=state&full=1'); if (s.answered >= N) break; await pause(400); }
      await host('reveal'); await get('action=state&full=1'); await pause(300);
      await host('next');
    }
  })();
  await tv; await pause(3000); stop = true; await Promise.all(phones);
  const wall = performance.now() - t0;
  if (errs.length) { console.error(errs.slice(0, 8).join('\n')); process.exit(1); }
  const fin = await get('action=state&full=1');
  const rows = (await sheet('Odpowiedzi live')).slice(1);
  const joins = rows.filter((r) => r[3] === -1).length, ans = rows.filter((r) => r[3] >= 0).length;
  times.sort((a, b) => a - b);
  const q = (p) => Math.round(times[Math.min(times.length - 1, Math.floor(p * times.length))]);
  console.log(`${N} graczy na żywo: ${times.length} żądań w ${(wall / 1000).toFixed(1)} s (stan odpytany ${polls} razy), mediana ${q(0.5)} ms, 95. centyl ${q(0.95)} ms, max ${q(1)} ms`);
  const changes = Math.ceil(N / 5) * 5;
  const okAll = fin.phase === 'final' && fin.joined === N && joins === N && ans === N * 5 + changes && fin.rank.length === Math.min(20, N);
  if (!okAll) { console.error('BŁĄD: faza', fin.phase, 'graczy', fin.joined, 'dołączeń', joins, 'odpowiedzi', ans, 'oczekiwano', N * 5 + changes); process.exit(1); }
  console.log('ok   raport: ' + N + ' graczy, ' + ans + ' zapisów odpowiedzi (w tym ' + changes + ' zmian zdania), ranking końcowy');
  await fetch(BASE + '/__reset');
})().catch((e) => { console.error(e); process.exit(1); });
