// Q Matura: rachunki gry „Gdzie spadnie?” (bez przeglądarki). Użycie: node tests/gra_spadnie_test.js
const A = require('assert'), L = require('../matura/gra.js'), { readFileSync } = require('fs'), { join } = require('path');
for (const r of L.RUNDY) {
  const w = L.wzor(r.h); A(w.a < 0, 'parabola skierowana w dół');
  r.h.forEach((v, n) => A.strictEqual(L.wys(r.h, n), v));
  A.strictEqual(L.wys(r.h, r.cel), 0); for (let n = 1; n < r.cel; n++) A(L.wys(r.h, n) > 0 && Number.isInteger(L.wys(r.h, n)));
}
const Z = L.ZAD; A.strictEqual(L.szczyt(Z.h), Z.odp[Z.ok]); A.strictEqual(L.wys(Z.h, 2), L.wys(Z.h, 4)); A.deepStrictEqual(L.wzor(Z.h), { a: -1, b: 6, c: 7 });
// po grze: bez oporu tor to parabola ze wzoru, z oporem piłka spada bliżej i bardziej stromo
const [vx, vy] = L.START, a = L.tor(vx, vy, 0), b = L.tor(vx, vy, L.OPOR), kat = (p) => { const [u, v] = p.slice(-2); return (u[1] - v[1]) / (v[0] - u[0]); };
for (const [x, y] of a) A(Math.abs(y - (vy * x / vx - 9.81 * x * x / (2 * vx * vx))) < 1e-6); A(b.at(-1)[0] < .85 * a.at(-1)[0] && kat(b) > 1.1 * kat(a));
const r0 = (k) => { const p = L.tor(5, 5, k); return p.at(-1)[0]; }; A(1 - r0(L.OPOR) / r0(0) < 1 - b.at(-1)[0] / a.at(-1)[0]);
// zdanie na koniec gry: zadanie z funkcji kwadratowej jest w każdym arkuszu podstawowym
const k = JSON.parse(readFileSync(join(__dirname, '../matura/data/katalog.json'), 'utf8')), T = k.zadania.map((r) => Object.fromEntries(k.kol.map((n, i) => [n, r[i]])));
const P = T.filter((t) => t.poziom === 'PP' && !t.blizniak_od && !t.pz), ark = new Set(P.map((t) => t.arkusz)), z = new Set(P.filter((t) => t.wym_szczegolowe.some((c) => /^V\.(7|8|9|10|11)$/.test(c))).map((t) => t.arkusz));
const bez = [...ark].filter((a) => !z.has(a)); A.deepStrictEqual(bez, [], 'arkusze bez funkcji kwadratowej: ' + bez);
console.log(`ok   gra „Gdzie spadnie?”: ${L.RUNDY.length} rund, zadanie i ${ark.size} arkuszy podstawowych`);
