// Q Test na Postgresie: kolokwium N osób naraz przez HTTP (prawdziwa równoległość, w przeciwieństwie do mocka Apps Script).
// Każdy uczestnik: config, start, kilka paczek odpowiedzi, zakończenie; panel prowadzącego odpytuje co chwilę.
// Sprawdza: brak błędów, komplet prób i odpowiedzi w raporcie, czasy odpowiedzi serwera (mediana i 95. centyl).
// Użycie: node tests/supabase/obciazenie_qtest.js http://localhost:8795 [liczba_osób=65]
'use strict';
const BASE = process.argv[2] || 'http://localhost:8795', N = Number(process.argv[3]) || 65, PIN = '1213';
const times = [];
async function call(o) {
  const t0 = performance.now();
  const r = await fetch(BASE + '/exec', { method: 'POST', body: JSON.stringify(o) });
  const d = await r.json(); times.push(performance.now() - t0);
  return d;
}
const sheet = async (n) => (await fetch(BASE + '/__sheet?n=' + encodeURIComponent(n))).json();
const pause = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  await fetch(BASE + '/__reset');
  const h = await call({ type: 'host', pin: PIN, cmd: 'open', min: 90 });
  if (!h.ok) throw new Error('panel: ' + JSON.stringify(h));
  let stop = false, polls = 0;
  const panel = (async () => { while (!stop) { const s = await call({ type: 'host', pin: PIN, cmd: 'state' }); if (!s.ok) throw new Error('panel state'); polls++; await pause(300); } })();
  const t0 = performance.now();
  const errs = [];
  await Promise.all(Array.from({ length: N }, async (_, k) => {
    const tok = 'tok' + String(k).padStart(8, '0');
    await fetch(BASE + '/exec?action=config');
    const r = await call({ type: 'start', alb: 'S' + (1000 + k), name: 'Student Testowy ' + k, tok });
    if (!r.ok) { errs.push('start ' + k + ': ' + JSON.stringify(r)); return; }
    const qs = r.run.qs;
    for (let b = 0; b < qs.length; b += 3) {          // paczki po 3 odpowiedzi, jak przy szybkim klikaniu
      const items = qs.slice(b, b + 3).map((q) => ({ i: q.i, ans: q.kind === 'num' ? ['1', '2'] : (k + q.i) % q.o.length }));
      const s = await call({ type: 'save', att: r.att, tok, items, lv: k % 3, lms: 1000 * (k % 3) });
      if (!s.ok) errs.push('save ' + k + ': ' + JSON.stringify(s));
      await pause(Math.random() * 50);
    }
    const f = await call({ type: 'save', att: r.att, tok, items: [], finish: 1 });
    if (!f.ok || !f.fin) errs.push('finish ' + k + ': ' + JSON.stringify(f));
  }));
  const wall = performance.now() - t0;
  stop = true; await panel;
  if (errs.length) { console.error(errs.slice(0, 5).join('\n')); process.exit(1); }
  const P = (await sheet('Próby')).slice(1).filter((r) => String(r[2]).startsWith('S'));
  const O = (await sheet('Odpowiedzi')).slice(1).filter((r) => String(r[3]).startsWith('S'));
  const ids = new Set(P.map((r) => r[1]));
  const st = (await call({ type: 'host', pin: PIN, cmd: 'state' })).list;
  times.sort((a, b) => a - b);
  const q = (p) => Math.round(times[Math.min(times.length - 1, Math.floor(p * times.length))]);
  console.log(`${N} osób naraz: ${times.length} żądań w ${(wall / 1000).toFixed(1)} s, mediana ${q(0.5)} ms, 95. centyl ${q(0.95)} ms, max ${q(1)} ms; panel odpytany ${polls} razy`);
  const okAll = P.length === N && ids.size === N && O.length === N * 15 && P.every((r) => r[10] === 'done') && st.filter((x) => x.state === 'done').length === N;
  if (!okAll) { console.error('BŁĄD: próby', P.length, 'unikalne', ids.size, 'odpowiedzi', O.length); process.exit(1); }
  console.log('ok   raport: ' + N + ' zakończonych prób bez duplikatów, ' + O.length + ' wierszy odpowiedzi');
})().catch((e) => { console.error(e); process.exit(1); });
