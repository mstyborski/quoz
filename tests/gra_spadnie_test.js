// Q Matura: rachunki gry „Gdzie spadnie?” (bez przeglądarki). Użycie: node tests/gra_spadnie_test.js
const A = require('assert'), L = require('../matura/gra.js'), { readFileSync } = require('fs'), { join } = require('path');
for (const r of L.RUNDY) {
  const w = L.wzor(r.h); A(w.a < 0, 'parabola skierowana w dół');
  r.h.forEach((v, n) => A.strictEqual(L.wys(r.h, n), v));
  A.strictEqual(L.wys(r.h, r.cel), 0); for (let n = 1; n < r.cel; n++) A(L.wys(r.h, n) > 0 && Number.isInteger(L.wys(r.h, n)));
}
const Z = L.ZAD; A.strictEqual(L.szczyt(Z.h), Z.odp[Z.ok]); A.strictEqual(L.wys(Z.h, 2), L.wys(Z.h, 4)); A.deepStrictEqual(L.wzor(Z.h), { a: -1, b: 6, c: 7 });
// zdanie na koniec gry: zadanie z funkcji kwadratowej jest w każdym arkuszu podstawowym
const k = JSON.parse(readFileSync(join(__dirname, '../matura/data/katalog.json'), 'utf8')), T = k.zadania.map((r) => Object.fromEntries(k.kol.map((n, i) => [n, r[i]])));
const P = T.filter((t) => t.poziom === 'PP' && !t.blizniak_od && !t.pz), ark = new Set(P.map((t) => t.arkusz)), z = new Set(P.filter((t) => t.wym_szczegolowe.some((c) => /^V\.(7|8|9|10|11)$/.test(c))).map((t) => t.arkusz));
const bez = [...ark].filter((a) => !z.has(a)); A.deepStrictEqual(bez, [], 'arkusze bez funkcji kwadratowej: ' + bez);
console.log(`ok   gra „Gdzie spadnie?”: ${L.RUNDY.length} rund, zadanie i ${ark.size} arkuszy podstawowych`);
