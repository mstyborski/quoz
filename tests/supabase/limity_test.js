// Limit prób PIN-u i kodów (probaPin, kodLimit w supabase/functions/_shared/wspolne.ts) we wszystkich modułach.
// Sprawdza: 300 błędnych PIN-ów wysłanych naraz (z jednego adresu i z wielu), panel na znanym urządzeniu działa mimo cudzych prób
// z tej samej sieci, nieznane urządzenie w tej sieci czeka, inna sieć działa, własny licznik znanego urządzenia, konta uczestników i kody uczniów.
// Użycie (serwer modułu działa): node tests/supabase/limity_test.js <moduł> <adres>
const [M, BASE] = process.argv.slice(2);
const PIN = '1213', D1 = 'a1'.repeat(16);
let fails = 0, n = 0, seq = 0;
function ok(c, m) { n++; if (!c) { fails++; console.log('  BŁĄD: ' + m); } }
async function post(o, ip) { const r = await fetch(BASE + '/exec', { method: 'POST', headers: { 'Content-Type': 'text/plain', 'x-test-ip': ip }, body: JSON.stringify(o) }); return r.json(); }
const OP = {
  qmatura: { type: 'admin', op: 'load' }, qquiz: { type: 'admin', op: 'load' }, qtest: { type: 'host', cmd: 'state' }, pytania: { type: 'host', cmd: 'check' },
  impo: { type: 'host', cmd: 'check' }, fiszki: { type: 'admin', op: 'load' }, qkolo: { type: 'admin', op: 'load' }, qimpreza: { type: 'admin', op: 'wydarzenia' }, qregaty: { type: 'admin', op: 'load' },
}[M];
const pin = (p, ip, dev) => post({ ...OP, pin: p, ...(dev ? { dev } : {}) }, ip);
const zly = () => '9' + String(1000000 + seq++);
const ile = (r, f) => r.filter(f).length, bl = (x) => x.error === 'pin', lim = (x) => /Zbyt wiele/.test(x.error || '');
const naraz = (k, f) => Promise.all(Array.from({ length: k }, (_, i) => f(i)));
const reset = () => fetch(BASE + '/__reset');

(async () => {
  await reset();
  ok((await pin(PIN, '10.0.0.1', D1)).ok === 1, 'dobry PIN');
  let r = await naraz(300, () => pin(zly(), '10.0.0.1'));
  ok(ile(r, bl) === 10 && ile(r, lim) === 290, `300 prób naraz z jednego adresu: sprawdzone ${ile(r, bl)} (ma być 10), odrzucone ${ile(r, lim)}`);
  ok(lim(await pin(PIN, '10.0.0.1')), 'nieznane urządzenie w tej samej sieci czeka');
  ok(lim(await pin(PIN, '10.0.0.1', 'b2'.repeat(16))), 'obcy identyfikator urządzenia nie omija limitu');
  ok(bl(await pin(zly(), '10.0.0.1', D1)), 'znane urządzenie ma własny licznik');
  ok((await pin(PIN, '10.0.0.1', D1)).ok === 1, 'znane urządzenie prowadzącego działa mimo blokady sieci');
  r = await naraz(40, () => pin(PIN, '10.0.0.1', D1));
  ok(r.every((x) => x.ok === 1), '40 jednoczesnych żądań panelu prowadzącego');
  ok((await pin(PIN, '10.0.0.2')).ok === 1, 'inna sieć działa');
  r = await naraz(300, (i) => pin(zly(), '10.1.' + (i >> 8) + '.' + (i & 255)));
  ok(ile(r, bl) <= 50 && ile(r, bl) >= 35 && ile(r, bl) + ile(r, lim) === 300, `300 prób z 300 adresów: sprawdzone ${ile(r, bl)} (najwyżej 50)`);
  ok((await pin(PIN, '10.0.0.3', D1)).ok === 1, 'znane urządzenie działa także po wyczerpaniu limitu łącznego');
  r = await naraz(100, () => pin(zly(), '10.0.0.4', D1));
  ok(ile(r, bl) === 9 && ile(r, lim) === 91, `100 prób ze znanego urządzenia: sprawdzone ${ile(r, bl)} (ma być 9)`);

  if (M === 'fiszki') {
    await reset();
    const G = await post({ type: 'admin', op: 'gadd', pin: PIN, name: 'Limity' }, '10.0.0.1'), kod = JSON.stringify(G).match(/"code":"([A-Z2-9]{6})"/);
    ok(!!kod, 'grupa z kodem: ' + JSON.stringify(G).slice(0, 200));
    const L = (p, ip, o = {}) => post({ type: 'login', name: 'Limitka', pin: p, ...o }, ip);
    ok((await L('4321', '10.0.0.1', { create: 1, code: kod && kod[1] })).ok === 1, 'konto uczestnika');
    r = await naraz(100, (i) => L(String(5000 + i), '10.0.0.5'));
    ok(ile(r, (x) => /PIN jest błędny/.test(x.error)) === 8, 'uczestnik: 100 prób naraz, sprawdzone 8');
    ok((await L('4321', '10.0.0.6')).ok === 1, 'uczestnik loguje się z innej sieci');
  }
  if (M === 'qmatura') {
    await reset();
    const K = (c, ip) => post({ type: 'login', code: c }, ip), A = 'ABCDEFGHJKMN';
    r = await naraz(60, (i) => K('ZZ' + A[i % 12] + A[(i / 12) | 0] + 'ZZ', '10.0.0.5'));
    ok(ile(r, (x) => x.ok) === 0 && lim(await K('ABC-234', '10.0.0.5')), 'kody: po 30 błędnych adres czeka');
    r = await naraz(65, () => K('ABC-234', '10.0.0.6'));
    ok(r.every((x) => x.ok === 1), 'kody: 65 wejść naraz z innej sieci bez blokady');
    // nauczyciel: osobny licznik łączny
    await naraz(300, (i) => post({ ...OP, login: 'nikt', pin: zly() }, '10.2.' + (i >> 8) + '.' + (i & 255)));
    ok((await pin(PIN, '10.0.0.7')).ok === 1, 'próby na inny login nie blokują właściciela');
  }
  await reset();
  console.log(`Limity prób (${M}): ${n - fails}/${n} zaliczone.`);
  process.exit(fails ? 1 : 0);
})();
