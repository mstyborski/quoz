// Q Test na Supabase: ten sam kontrakt API co test/apps_script.gs (strona test/index.html nie wie, z którym serwerem rozmawia).
// Adres: …/functions/v1/qtest/<skrót testu>, np. …/qtest/ariz (skrót jak w test/testy.js).
// Zasady jak w Apps Script: telefon nigdy nie dostaje poprawnych odpowiedzi, punkty liczy serwer przy zakończeniu,
// czas na test to suma czasów wylosowanych pytań liczona od startu, po terminie (z zapasem GRACE_MS) zmiany nie są
// przyjmowane. Różnica: stan próby leży w wierszu qtest.proby i zmienia się pod blokadą tego wiersza, więc 65 osób
// zapisuje odpowiedzi równolegle. Treść testu publikuje arkusz Google (typ 'publish'), wyniki pobiera raportem ('report').
import { bump, clean, gate, hashPin, ipOf, json, log, probaPin, safeEq, stamp, TZ, type Sql, ZA_DUZO } from '../_shared/wspolne.ts';

const M = 'qtest';
// deno-lint-ignore no-explicit-any
type O = Record<string, any>;
const LAB = {
  title: 'Nazwa testu', sub: 'Podtytuł (np. przedmiot, termin)', pin: 'PIN prowadzącego', palette: 'Paleta kolorów',
  from: 'Test otwarty od', to: 'Test otwarty do', code: 'Kod dostępu (puste = bez kodu)', roster: 'Lista uczestników',
  score: 'Wynik po zakończeniu', shuffle: 'Losowa kolejność odpowiedzi A–D', tol: 'Tolerancja domyślna (odpowiedzi liczbowe)',
  sess: 'Sesja (nadaje panel prowadzącego)', paper: 'Kartka z obliczeniami', end: 'Komunikat na koniec',
  practice: 'Tryb ćwiczeń (bez prowadzącego)', limit: 'Czas na cały test (min; puste = suma czasów pytań)',
};
export const PANEL = [LAB.from, LAB.to, LAB.code, LAB.sess];   // pola, które zmienia też panel prowadzącego
const GRACE_MS = 8000;
const AHEAD = ['Sesja', 'Id próby', 'Nr albumu', 'Imię i nazwisko', 'Start', 'Koniec', 'Punkty', 'Maks.', 'Wyjścia z aplikacji', 'Czas poza aplikacją (s)', 'Stan', 'Odpowiedzi', 'Zakończenie'];
const NHEAD = ['Czas', 'Sesja', 'Id próby', 'Nr albumu', 'Imię i nazwisko', 'Pozycja', 'Wiersz pytania', 'Wersja', 'Odpowiedź', 'Punkty', 'Maks.', 'Ostatnia zmiana (s od startu)', 'Wyjścia z aplikacji (razem)'];

// ---------- drobiazgi ----------
const akey = (s: unknown) => String(s ?? '').toUpperCase().replace(/[^A-Z0-9]/g, '');
const round2 = (x: number) => Math.round(x * 100) / 100;
const newId = () => 't' + Date.now().toString(36).slice(-6) + Math.random().toString(36).slice(2, 6);
function newCode() { const a = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'; let o = ''; for (let i = 0; i < 4; i++) o += a.charAt(Math.floor(Math.random() * a.length)); return o; }
// Liczba: przecinek dziesiętny, spacje, ułamek a/b oraz proste wyrażenie z π (11π/6, 3pi/2, -2/3*pi, π^2, √2, (1+π)/2).
// Ten sam odczyt ma strona testu (numVal w test/index.html), żeby pod polem było widać, jak serwer odczyta wpis.
export function num(v: unknown): number {
  if (typeof v === 'number') return v;
  const s = String(v ?? '').replace(/\s/g, '').replace(/,/g, '.').replace(/[−–]/g, '-').replace(/[·×]/g, '*').replace(/:/g, '/')
    .replace(/sqrt/gi, '√').replace(/pi/gi, 'π');
  if (s === '' || s.length > 40 || !/^[0-9.eE+\-*/^()π√]+$/.test(s)) return NaN;
  let i = 0;
  const peek = () => s.charAt(i);
  const expr = (): number => { let x = term(); while (peek() === '+' || peek() === '-') { const o = s.charAt(i++); const y = term(); x = o === '+' ? x + y : x - y; } return x; };
  const term = (): number => {
    let x = unary();
    for (;;) {
      const c = peek();
      if (c === '*' || c === '/') { i++; const y = unary(); x = c === '*' ? x * y : x / y; }
      else if (c === 'π' || c === '√' || c === '(' || /[0-9.]/.test(c)) x *= power();   // mnożenie bez znaku: 3π, 2√2, 2(1+π)
      else return x;
    }
  };
  const unary = (): number => { const c = peek(); if (c === '-') { i++; return -unary(); } if (c === '+') { i++; return unary(); } return power(); };
  const power = (): number => { const b = prim(); if (peek() === '^') { i++; return Math.pow(b, unary()); } return b; };
  const prim = (): number => {
    const c = peek();
    if (c === 'π') { i++; return Math.PI; }
    if (c === '√') { i++; return Math.sqrt(power()); }
    if (c === '(') { i++; const x = expr(); if (peek() !== ')') throw 0; i++; return x; }
    const m = s.slice(i).match(/^(\d+\.?\d*|\.\d+)(e[+-]?\d+)?/i);
    if (!m) throw 0;
    i += m[0].length; return Number(m[0]);
  };
  try { const x = expr(); return i === s.length && isFinite(x) ? x : NaN; } catch { return NaN; }
}
const splitList = (v: unknown) => String(v ?? '').split(';').map((x) => x.trim());
// Teksty kroków: oddzielone wierszem „---” (wtedy wolno w nich użyć średnika), a bez takiego wiersza średnikiem.
const splitSteps = (v: unknown) => { const t = String(v ?? '').replace(/\r/g, ''); return (/(^|\n)[ \t]*---[ \t]*(\n|$)/.test(t) ? t.split(/(?:^|\n)[ \t]*---[ \t]*(?=\n|$)\n?/) : t.split(';')).map((x) => x.trim()); };
// Data z arkusza („RRRR-MM-DD GG:MM[:SS]”, czas warszawski) albo ISO ze strefą.
function tzOff(t: number): number {
  const p = new Intl.DateTimeFormat('en-US', { timeZone: TZ, hourCycle: 'h23', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit' }).formatToParts(new Date(t));
  const g = (k: string) => Number(p.find((x) => x.type === k)!.value);
  return (Date.UTC(g('year'), g('month') - 1, g('day'), g('hour'), g('minute'), g('second')) - Math.floor(t / 1000) * 1000) / 60000;
}
export function local(v: unknown): Date | null {
  if (v instanceof Date) return isNaN(v.getTime()) ? null : v;
  const s = String(v ?? '').replace(/^'/, '').trim();
  if (!s) return null;
  const m = s.match(/^(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{1,2}):(\d{2})(?::(\d{2}))?)?$/);
  if (!m) { const d = new Date(s); return isNaN(d.getTime()) ? null : d; }
  const u = Date.UTC(+m[1], +m[2] - 1, +m[3], +(m[4] || 0), +(m[5] || 0), +(m[6] || 0));
  let t = u - tzOff(u) * 60000; t = u - tzOff(t) * 60000;
  return new Date(t);
}
const sec = (d: Date | number | null) => d ? new Intl.DateTimeFormat('sv-SE', { timeZone: TZ, year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: false }).format(new Date(d)).replace(',', '') : '';

// ---------- test i ustawienia ----------
async function loadTest(sql: Sql, key: string): Promise<O | null> {
  const [t] = await sql`select * from qtest.testy where skrot = ${key}`;
  return t || null;
}
const limitOf = (v: unknown) => { const m = Math.round(num(v)); return m >= 1 && m <= 600 ? m : 0; };
function cfgOf(t: O) {
  const c = t.cfg || {};
  const tol = num(c[LAB.tol]);
  return {
    title: clean(c[LAB.title] || 'Sprawdzian', 80), sub: clean(c[LAB.sub], 120), palette: clean(c[LAB.palette], 40),
    from: t.od ? new Date(t.od) : null, to: t.do ? new Date(t.do) : null, code: String(t.kod || ''),
    roster: String(c[LAB.roster] || '').indexOf('Wymag') === 0, showScore: String(c[LAB.score] || '').indexOf('Nie') !== 0,
    shuffle: String(c[LAB.shuffle] || 'Tak') !== 'Nie', tol: isFinite(tol) && tol >= 0 ? tol : 0.0006, sess: String(t.sesja || 's1'),
    paper: String(c[LAB.paper] || 'Tak') !== 'Nie', endMsg: clean(c[LAB.end], 400),
    // Tryb ćwiczeń: start zawsze otwarty, a po zakończeniu próby ta sama osoba może od razu rozwiązać nowy zestaw.
    practice: /^tak/i.test(String(c[LAB.practice] ?? '').trim()),
    // Czas na cały test w minutach; 0 = suma czasów wylosowanych pytań (kolumna Czas karty Pytania).
    limit: limitOf(c[LAB.limit]),
  };
}
type C = ReturnType<typeof cfgOf>;
function win(c: C) {
  if (c.practice) return { status: 'open', to: '', practice: 1 };
  const now = Date.now();
  if (c.from && now < c.from.getTime()) return { status: 'before', from: stamp(c.from) };
  if (c.to && now > c.to.getTime()) return { status: 'after', to: stamp(c.to) };
  if (!c.from && !c.to) return { status: 'closed' };   // test bez terminu jest zamknięty: otwiera go prowadzący
  return { status: 'open', to: c.to ? stamp(c.to) : '' };
}

// ---------- pytania ----------
// Wiersze karty Pytania (z nagłówkiem) → poprawne i aktywne pytania; row = numer wiersza w arkuszu.
export function parseQuestions(rows: unknown[][], tol: number): O[] {
  const out: O[] = [];
  rows.slice(1).forEach((r, k) => {
    r = r || [];
    if (!String(r[3] ?? '').trim() || String(r[14] ?? '').trim().toUpperCase() === 'NIE') return;
    const n = Number(r[0]); if (!(n > 0)) return;
    // Rodzaj „Liczba – kroki”: kroki (a), (b), … wyświetlane kolejno; zatwierdzonego kroku nie można zmienić, a po zatwierdzeniu
    // telefon dostaje z serwera tekst z kolumny „Po zatwierdzeniu” (np. wynik potrzebny dalej). Punkty dzielą się po równo między kroki.
    const rk = String(r[2] ?? '').toLowerCase(), kind = rk.indexOf('krok') >= 0 ? 'step' : rk.indexOf('liczb') >= 0 ? 'num' : 'choice';
    const q: O = { row: k + 2, n, ver: clean(r[1], 20) || '1', kind, q: String(r[3]).replace(/\r/g, '').trim(),
      pts: num(r[12]) > 0 ? num(r[12]) : 1, time: num(r[13]) > 0 ? Math.round(num(r[13])) : 60, src: clean(r[15], 60) };
    if (kind === 'num' || kind === 'step') {
      q.vals = splitList(r[10]).filter(String).map(num);
      if (!q.vals.length || q.vals.some((x: number) => !isFinite(x))) return;
      const lab = kind === 'step' ? splitSteps(r[9]) : splitList(r[9]);
      q.labels = q.vals.map((_: number, i: number) => lab[i] || (kind === 'step' ? '(' + 'abcdefghij'.charAt(i) + ')' : q.vals.length > 1 ? 'Wynik ' + (i + 1) : 'Wynik'));
      if (kind === 'step') { const af = splitSteps(r[16]); q.after = q.vals.map((_: number, i: number) => String(af[i] ?? '').slice(0, 2000)); }
      const t = num(r[11]); q.tol = isFinite(t) && t >= 0 ? t : tol;
    } else {
      q.o = [r[4], r[5], r[6], r[7]].map((x) => String(x ?? '').trim()).filter(String);
      q.c = 'ABCD'.indexOf(String(r[8] ?? '').trim().toUpperCase());
      if (q.o.length < 2 || q.c < 0 || q.c >= q.o.length) return;
    }
    out.push(q);
  });
  return out;
}
function positions(qs: O[]): O[][] {
  const by: Record<number, O[]> = {}; qs.forEach((q) => { (by[q.n] = by[q.n] || []).push(q); });
  return Object.keys(by).map(Number).sort((a, b) => a - b).map((n) => by[n]);
}
// Nazwy umiejętności pozycji z kolumny Źródło (najczęstsza wśród wersji); pusta, gdy kolumna nie jest wypełniona.
function skills(qs: O[]): string[] {
  return positions(qs).map((vs) => {
    const n: Record<string, number> = {}; vs.forEach((q) => { if (q.src) n[q.src] = (n[q.src] || 0) + 1; });
    return Object.keys(n).sort((a, b) => n[b] - n[a])[0] || '';
  });
}
// time: czas na cały test (ustawiony w minutach albo suma czasów pytań), qtime: zawsze suma czasów pytań.
function summary(qs: O[], limit = 0) {
  const ps = positions(qs); let t = 0, p = 0;
  ps.forEach((vs) => { t += vs[0].time; p += vs[0].pts; });
  return { n: ps.length, time: limit ? limit * 60 : t, qtime: t, limit, max: round2(p) };
}
function rng(seed: string) { let s = 0; for (let i = 0; i < seed.length; i++) s = (s * 31 + seed.charCodeAt(i)) % 4294967296; return () => { s = (s * 1664525 + 1013904223) % 4294967296; return s / 4294967296; }; }
function shuffled(n: number, rnd: () => number) { const a: number[] = []; for (let i = 0; i < n; i++) a.push(i); for (let i = n - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }

// ---------- próby ----------
type A = { id: string; nr: number; sess: string; alb: string; name: string; tok: string; start: number; end: number; total: number; pos: O[]; pts: number; max: number; lv: number; lms: number; state: string; why: string };
const toA = (r: O): A => ({ id: r.id, nr: Number(r.nr) || 1, sess: r.sesja, alb: r.alb, name: r.imie, tok: r.tok, start: new Date(r.start).getTime(), end: r.koniec ? new Date(r.koniec).getTime() : 0,
  total: r.total, pos: r.pos, pts: Number(r.pts), max: Number(r.max), lv: r.lv, lms: Number(r.lms), state: r.stan, why: r.why });
async function putA(sql: Sql, a: A) {
  await sql`update qtest.proby set pos = ${sql.json(a.pos)}, pts = ${a.pts}, lv = ${a.lv}, lms = ${a.lms}, stan = ${a.state}, why = ${a.why},
    koniec = ${a.end ? new Date(a.end) : null}, zmiana = now() where id = ${a.id}`;
}
const deadline = (a: A) => a.start + a.total * 1000;
const leftS = (a: A) => Math.max(0, Math.ceil((deadline(a) - Date.now()) / 1000));
const expired = (a: A) => a.state === 'run' && Date.now() > deadline(a) + GRACE_MS;
const answered = (p: O) => p.ans !== null && p.ans !== undefined;
const byRow = (qs: O[]) => { const m: Record<number, O> = {}; qs.forEach((q) => { m[q.row] = q; }); return m; };
// Zadanie z krokami u uczestnika: treść kroków zatwierdzonych i bieżącego oraz teksty „Po zatwierdzeniu” kroków zatwierdzonych.
// Dalszych kroków telefon nie zna, żeby ich treść nie podpowiadała rachunku. Podgląd prowadzącego (host) dostaje wszystko.
const stepsDone = (p: O) => Array.isArray(p.ans) ? p.ans.length : 0;
function stepPub(q: O, p: O, host = false) {
  const k = stepsDone(p), n = q.vals.length;
  return host ? { n, labels: q.labels, after: q.after } : { n, labels: q.labels.slice(0, Math.min(k + 1, n)), after: q.after.slice(0, k) };
}
function pubAll(a: A, qm: Record<number, O>, host = false) {
  return a.pos.map((p, i) => {
    const q = qm[p.row];
    if (!q) return { i, gone: 1, kind: 'choice', q: '(Pytanie zostało usunięte z arkusza; nie odpowiadaj.)', o: [], pts: 0, time: 0 };
    const o: O = { i, kind: q.kind, q: q.q, pts: q.pts, time: q.time };
    if (q.kind === 'num') o.labels = q.labels;
    else if (q.kind === 'step') Object.assign(o, stepPub(q, p, host));
    else o.o = p.perm.map((k: number) => q.o[k]);
    return o;
  });
}
const runOut = (a: A, qm: Record<number, O>, host = false) => ({ qs: pubAll(a, qm, host), ans: a.pos.map((p) => p.ans === undefined ? null : p.ans), left: leftS(a), total: a.total });
function cleanAns(a: A, i: number, ans: unknown, qm: Record<number, O>) {
  const p = a.pos[i], q = qm[p.row];
  if (q && q.kind === 'step') return p.ans ?? null;   // kroki zapisuje tylko zatwierdzenie (typ 'step'), zwykły zapis ich nie zmienia
  if (!q || ans === null || ans === undefined) return null;
  if (q.kind === 'num') { const arr = Array.isArray(ans) ? ans : [], out = q.vals.map((_: number, k: number) => clean(arr[k], 30)); return out.some(String) ? out : null; }
  const k = Number(ans); return ans !== '' && k >= 0 && k < p.perm.length && k === Math.floor(k) ? k : null;
}
// Ocena wszystkich odpowiedzi (raz, przy zakończeniu).
function finish(a: A, why: string, qm: Record<number, O>) {
  if (a.state !== 'run') return;
  let tot = 0;
  a.pos.forEach((p) => {
    const q = qm[p.row]; let got = 0, txt = '(brak)';
    if (!q) txt = '(pytanie usunięte)';
    else if (answered(p) && q.kind === 'num') {
      txt = p.ans.join(' ; ');
      q.vals.forEach((v: number, k: number) => { const x = num(p.ans[k]); if (isFinite(x) && Math.abs(x - v) <= q.tol + 1e-12) got += q.pts / q.vals.length; });
    } else if (answered(p) && q.kind === 'step') {   // punkty za każdy krok osobno, także w tekście odpowiedzi (do reklamacji)
      const per = q.pts / q.vals.length, gk: number[] = [];
      q.vals.forEach((v: number, k: number) => { const x = num(p.ans[k]); const g = isFinite(x) && Math.abs(x - v) <= q.tol + 1e-12 ? per : 0; gk.push(round2(g)); got += g; });
      p.gk = gk;
      txt = q.vals.map((_: number, k: number) => 'abcdefghij'.charAt(k) + ') ' + (k < p.ans.length ? p.ans[k] : '(brak)') + ' [' + String(gk[k]).replace('.', ',') + ']').join(' ; ');
    } else if (answered(p)) {
      const orig = p.perm[p.ans]; txt = 'ABCD'.charAt(orig); if (orig === q.c) got = q.pts;
    }
    p.got = round2(got); tot += p.got; p.txt = txt; p.ver = q ? q.ver : ''; p.mx = q ? q.pts : 0;
  });
  a.pts = round2(tot); a.state = 'done'; a.end = Date.now(); a.why = why;
}
function finishOut(a: A, c: C) {
  const o: O = { done: 1, n: a.pos.length, answered: a.pos.filter(answered).length };
  if (c.showScore) { o.pts = a.pts; o.max = a.max; }
  if (a.why === 'prowadzacy') o.host = 1;
  // W trybie ćwiczeń (i gdy wynik jest pokazywany) uczestnik widzi, które zadania rozwiązał dobrze: 1 komplet, 0,5 część punktów, 0 brak.
  if (c.practice) { o.practice = 1; o.nr = a.nr; if (c.showScore) o.marks = a.pos.map((p) => !p.mx ? 0 : p.got >= p.mx - 1e-9 ? 1 : p.got > 0 ? 0.5 : 0); }
  return o;
}
function leaves(a: A, d: O) {   // wartości narastające z telefonu; przyjmujemy większą
  const lv = Number(d.lv), lms = Number(d.lms);
  if (isFinite(lv) && lv > (a.lv || 0)) a.lv = Math.min(Math.round(lv), 9999);
  if (isFinite(lms) && lms > (a.lms || 0)) a.lms = Math.min(Math.round(lms), 36e5 * 6);
}

async function start(sql: Sql, t: O, d: O, c: C, again = true): Promise<O> {
  const w = win(c);
  if (w.status !== 'open') return { ok: 0, win: w };
  if (c.code && akey(d.code) !== c.code) return { ok: 0, error: 'code' };
  const alb = akey(d.alb).slice(0, 20); let name = clean(d.name, 60);
  if (!alb) return { ok: 0, error: 'alb' };
  if (c.roster) { const rs = t.uczestnicy || {}; if (!rs[alb]) return { ok: 0, error: 'roster' }; name = rs[alb] || name; }
  if (name.length < 3) return { ok: 0, error: 'name' };
  const tok = clean(d.tok, 40); if (tok.length < 8) return { ok: 0, error: 'tok' };
  const qs: O[] = t.pytania || [], qm = byRow(qs), ps = positions(qs);
  const out = await sql.begin(async (tx) => {
    const [ex] = await tx`select * from qtest.proby where test = ${t.skrot} and sesja = ${c.sess} and alb = ${alb} and stan <> 'void' order by nr desc limit 1 for update`;
    let nr = 1;
    if (ex && !c.practice) {
      const a0 = toA(ex);
      if (a0.tok === tok) {                         // ten sam telefon: wznowienie
        if (expired(a0)) { finish(a0, 'czas', qm); await putA(tx, a0); }
        return a0.state === 'done' ? { ok: 1, att: a0.id, fin: finishOut(a0, c) } : { ok: 1, att: a0.id, run: runOut(a0, qm) };
      }
      return { ok: 0, error: a0.state === 'done' ? 'done' : 'taken' };
    }
    if (ex) {                                       // tryb ćwiczeń: trwający zestaw wznawiamy, zakończony otwiera drogę do nowego
      const a0 = toA(ex);
      if (a0.state === 'run' && expired(a0)) { finish(a0, 'czas', qm); await putA(tx, a0); }
      else if (a0.state === 'run' && a0.tok === tok) return { ok: 1, att: a0.id, run: runOut(a0, qm) };
      else if (a0.state === 'run') { finish(a0, 'przerwana', qm); await putA(tx, a0); }   // zestaw porzucony na innym urządzeniu
      nr = a0.nr + 1;
    }
    if (!ps.length) return { ok: 0, error: 'noq' };
    const id = newId(), rnd = rng(id + '|' + alb); let max = 0, total = 0;
    const pos = ps.map((vs) => {
      const q = vs[Math.floor(rnd() * vs.length)]; max += q.pts; total += q.time;
      return { row: q.row, perm: q.kind === 'choice' ? (c.shuffle ? shuffled(q.o.length, rnd) : q.o.map((_: unknown, k: number) => k)) : [] };
    });
    if (c.limit) total = c.limit * 60;
    const a: A = { id, nr, sess: c.sess, alb, name, tok, start: Date.now(), end: 0, total, pos, pts: 0, max: round2(max), lv: 0, lms: 0, state: 'run', why: '' };
    const ins = await tx`insert into qtest.proby (id, nr, test, sesja, alb, imie, tok, start, total, pos, max)
      values (${id}, ${nr}, ${t.skrot}, ${c.sess}, ${alb}, ${name}, ${tok}, ${new Date(a.start)}, ${total}, ${tx.json(pos)}, ${a.max})
      on conflict (test, sesja, alb, nr) where stan <> 'void' do nothing returning id`;
    if (!ins.length) return null;                     // ktoś wystartował równocześnie: sprawdzamy jeszcze raz
    return { ok: 1, att: id, run: runOut(a, qm) };
  });
  if (out) return out;
  return again ? await start(sql, t, d, c, false) : { ok: 0, error: 'taken' };
}
// Próba po identyfikatorze i tokenie telefonu, pod blokadą wiersza.
async function withAtt(sql: Sql, t: O, d: O, fn: (a: A, tx: Sql) => Promise<O>): Promise<O> {
  return await sql.begin(async (tx) => {
    const [r] = await tx`select * from qtest.proby where id = ${clean(d.att, 40)} and test = ${t.skrot} for update`;
    if (!r || r.tok !== clean(d.tok, 40)) return { ok: 0, error: 'auth' };
    return await fn(toA(r), tx as unknown as Sql);
  });
}
function resume(sql: Sql, t: O, d: O, c: C) {
  const qm = byRow(t.pytania || []);
  return withAtt(sql, t, d, async (a, tx) => {
    if (a.state === 'void') return { ok: 0, error: 'void' };
    leaves(a, d);
    if (expired(a)) finish(a, 'czas', qm);
    await putA(tx, a);
    return a.state === 'done' ? { ok: 1, fin: finishOut(a, c) } : { ok: 1, run: runOut(a, qm) };
  });
}
// Zapis odpowiedzi (paczka zmian) i ewentualne zakończenie. Po terminie (z zapasem GRACE_MS) zmiany nie są przyjmowane.
function save(sql: Sql, t: O, d: O, c: C) {
  const qm = byRow(t.pytania || []);
  return withAtt(sql, t, d, async (a, tx) => {
    if (a.state === 'void') return { ok: 0, error: 'void' };
    leaves(a, d);
    const late = expired(a); let n = 0;
    if (a.state === 'run' && !late) {
      (Array.isArray(d.items) ? d.items : []).slice(0, 200).forEach((it: O) => {
        const i = Number(it && it.i); if (!(i >= 0 && i < a.pos.length && i === Math.floor(i))) return;
        a.pos[i].ans = cleanAns(a, i, it.ans, qm); a.pos[i].at = Date.now(); n++;
      });
    }
    if (a.state === 'run' && (late || d.finish)) finish(a, late ? 'czas' : 'uczestnik', qm);
    await putA(tx, a);
    return a.state === 'done' ? { ok: 1, fin: finishOut(a, c), saved: n, late: late ? 1 : 0 } : { ok: 1, saved: n, left: leftS(a) };
  });
}
// Zatwierdzenie kroku k pozycji i w zadaniu z krokami: kroki po kolei, zatwierdzonego nie można zmienić.
// Odpowiedź: zadanie w postaci dla uczestnika (z treścią następnego kroku i tekstem „Po zatwierdzeniu”) i zatwierdzone wartości.
function step(sql: Sql, t: O, d: O, c: C) {
  const qm = byRow(t.pytania || []);
  return withAtt(sql, t, d, async (a, tx) => {
    if (a.state === 'void') return { ok: 0, error: 'void' };
    leaves(a, d);
    const i = Number(d.i), k = Number(d.k), p = a.pos[i], q = p && qm[p.row];
    if (a.state === 'run' && expired(a)) finish(a, 'czas', qm);
    if (a.state !== 'run') { await putA(tx, a); return { ok: 1, fin: finishOut(a, c) }; }
    if (!q || q.kind !== 'step') return { ok: 0, error: 'step' };
    const v = clean(d.v, 30), done = stepsDone(p);
    if (k === done - 1 && p.ans[k] === v) return { ok: 1, q: pubAll(a, qm)[i], ans: p.ans, left: leftS(a) };   // powtórzone żądanie (np. po zerwanym połączeniu)
    if (!isFinite(num(v))) return { ok: 0, error: 'num' };
    if (k !== done || k >= q.vals.length) return { ok: 0, error: 'step', q: pubAll(a, qm)[i], ans: p.ans ?? null };
    p.ans = [...(p.ans || []), v]; p.at = Date.now();
    await putA(tx, a);
    return { ok: 1, q: pubAll(a, qm)[i], ans: p.ans, left: leftS(a) };
  });
}
function ping(sql: Sql, t: O, d: O) {   // zgłoszenie wyjścia z aplikacji
  return withAtt(sql, t, d, async (a, tx) => { leaves(a, d); await putA(tx, a); return { ok: 1 }; }).then((r) => r.ok ? r : { ok: 0 });
}

// ---------- panel prowadzącego ----------
async function attempts(sql: Sql, key: string, sess: string): Promise<A[]> {
  const rows = await sql`select * from qtest.proby where test = ${key} and sesja = ${sess} and stan <> 'void'`;
  return rows.map(toA).sort((x, y) => String(x.name).localeCompare(String(y.name), 'pl') || x.nr - y.nr);
}
async function hostState(sql: Sql, key: string) {
  const t = (await loadTest(sql, key))!, c = cfgOf(t), qs: O[] = t.pytania || [], qm = byRow(qs);
  let list = await attempts(sql, key, c.sess);
  for (const a of list.filter(expired)) {      // próby porzucone po terminie kończy panel
    await sql.begin(async (tx) => {
      const [r] = await tx`select * from qtest.proby where id = ${a.id} for update`;
      const x = r && toA(r); if (x && expired(x)) { finish(x, 'czas', qm); await putA(tx as unknown as Sql, x); }
    });
  }
  if (list.some(expired)) list = await attempts(sql, key, c.sess);
  const [og] = await sql`select skrot from qtest.testy where ogolny limit 1`;
  return { ok: 1, title: c.title, sub: c.sub, win: win(c), code: c.code, sess: c.sess, roster: c.roster, sum: summary(qs, c.limit), ogolny: og ? og.skrot : '',
    practice: c.practice ? 1 : 0, skills: skills(qs),
    list: list.map((a) => ({ id: a.id, nr: a.nr, alb: a.alb, name: a.name, i: a.pos.filter(answered).length, n: a.pos.length, pts: a.pts, max: a.max, lv: a.lv || 0,
      lms: Math.round((a.lms || 0) / 1000), state: a.state, why: a.why || '', left: a.state === 'run' ? leftS(a) : 0, start: stamp(new Date(a.start)),
      end: a.end ? stamp(new Date(a.end)) : '', got: a.pos.map((p) => p.got === undefined ? null : p.got), mx: a.pos.map((p) => p.mx ?? null) })),
    from: c.from ? stamp(c.from) : '', to: c.to ? stamp(c.to) : '' };
}
async function host(sql: Sql, t: O, d: O, c: C) {
  const pr = await probaPin(sql, { mod: 'qt_pin|' + t.skrot, ip: String(d._ip), dev: d.dev, pin: String(d.pin ?? '').trim(), konta: [{ konto: '', h: t.pin_hash || '' }] });
  if (pr === 'limit') return { ok: 0, error: ZA_DUZO };
  if (!pr) return { ok: 0, error: 'pin' };
  const cmd = String(d.cmd || ''), key = t.skrot, now = Date.now();
  if (cmd === 'open') {                     // otwórz teraz na podaną liczbę minut (tylko start testu; trwające próby kończą się normalnie)
    const m = Math.min(Math.max(Number(d.min) || 15, 1), 600);
    await sql`update qtest.testy set od = ${new Date(now - 60000)}, "do" = ${new Date(now + m * 60000)}, zmiana = now() where skrot = ${key}`;
  } else if (cmd === 'close') {
    const od = !c.from || c.from.getTime() > now ? new Date(now - 120000) : c.from;
    await sql`update qtest.testy set od = ${od}, "do" = ${new Date(now - 1000)}, zmiana = now() where skrot = ${key}`;
  } else if (cmd === 'code') {
    await sql`update qtest.testy set kod = ${d.off ? '' : newCode()}, zmiana = now() where skrot = ${key}`;
  } else if (cmd === 'session') {           // nowy termin: nowe próby, poprzednie zostają w bazie i w raporcie
    const s = 's' + sec(now).slice(0, 16).replace(/-/g, '').replace(' ', '-').replace(':', '');
    await sql`update qtest.testy set sesja = ${s}, od = null, "do" = null, zmiana = now() where skrot = ${key}`;
  } else if (cmd === 'practice') {          // tryb ćwiczeń: włączenie i wyłączenie z panelu (wartość wraca też do karty Sterowanie)
    await sql`update qtest.testy set cfg = cfg || ${sql.json({ [LAB.practice]: d.on ? 'Tak' : 'Nie' })}, zmiana = now() where skrot = ${key}`;
  } else if (cmd === 'limit') {             // czas na cały test w minutach (0 = suma czasów pytań); trwające próby zachowują swój czas
    const m = limitOf(d.min);
    await sql`update qtest.testy set cfg = cfg || ${sql.json({ [LAB.limit]: m || '' })}, zmiana = now() where skrot = ${key}`;
  } else if (cmd === 'ogolny') {            // link ogólny: wskazanie tego testu (zastępuje poprzedni) albo zdjęcie go z linku
    await sql.begin(async (tx) => {
      if (d.on) {
        await tx`update qtest.testy set ogolny = false where ogolny and skrot <> ${key}`;
        await tx`update qtest.testy set ogolny = true where skrot = ${key}`;
      } else await tx`update qtest.testy set ogolny = false where skrot = ${key}`;
      await log(tx as unknown as Sql, M, 'panel', d.on ? 'test pod linkiem ogólnym' : 'zdjęcie testu z linku ogólnego', key);
    });
  } else if (cmd === 'finish') {            // zakończenie próby za uczestnika, który wyszedł bez „Zakończ test”; ocena jak po jego zakończeniu
    const qm = byRow(t.pytania || []);
    await sql.begin(async (tx) => {             // próba już zakończona lub anulowana zostaje bez zmian; panel pokaże jej stan
      const [r] = await tx`select * from qtest.proby where id = ${clean(d.id, 40)} and test = ${key} and sesja = ${c.sess} for update`;
      const a = r && toA(r); if (!a || a.state !== 'run') return;
      finish(a, expired(a) ? 'czas' : 'prowadzacy', qm); await putA(tx as unknown as Sql, a);
      await log(tx as unknown as Sql, M, 'panel', 'zakończenie próby przez prowadzącego', key + ': ' + a.id);
    });
  } else if (cmd === 'reset') {             // zezwól na ponowny start (bieżąca próba zostaje w raporcie jako anulowana)
    await sql`update qtest.proby set stan = 'void', koniec = coalesce(koniec, now()), zmiana = now()
      where test = ${key} and sesja = ${c.sess} and alb = ${akey(d.alb)} and stan <> 'void'`;
  } else if (cmd === 'preview') {           // podgląd: losowanie jak przy starcie, bez zapisu próby (telefon i tak nie dostaje kluczy)
    const qs: O[] = t.pytania || [], ps = positions(qs), id = newId(), rnd = rng(id); let total = 0;
    if (!ps.length) return { ok: 0, error: 'noq' };
    const pos = ps.map((vs) => {
      const q = vs[Math.floor(rnd() * vs.length)]; total += q.time;
      return { row: q.row, perm: q.kind === 'choice' ? (c.shuffle ? shuffled(q.o.length, rnd) : q.o.map((_: unknown, k: number) => k)) : [] };
    });
    if (c.limit) total = c.limit * 60;
    const a = { id, nr: 1, sess: '', alb: '', name: '', tok: '', start: now, end: 0, total, pos, pts: 0, max: 0, lv: 0, lms: 0, state: 'run', why: '' } as A;
    return { ok: 1, preview: runOut(a, byRow(qs), true) };
  } else if (cmd !== 'state' && cmd !== 'results') return { ok: 0, error: 'cmd' };   // 'results': raport pobiera arkusz
  const st: O = await hostState(sql, key);
  if (cmd === 'results') st.msg = 'Arkusz pobiera wyniki z bazy co 5 minut. Od razu: w arkuszu menu Q Test → „QUOZ: pobierz wyniki teraz”.';
  return st;
}

// ---------- arkusz: publikacja treści i raport ----------
// cfg: zmienione wiersze karty Sterowanie (etykieta → wartość); qs, users: całe karty Pytania i Uczestnicy (z nagłówkiem).
// arch (tylko przy przeniesieniu): dotychczasowe karty Próby i Odpowiedzi.
export async function publish(sql: Sql, key: string, d: O): Promise<O> {
  if (!/^[a-z0-9]{1,20}$/.test(key)) return { ok: 0, error: 'Skrót testu: małe litery i cyfry, najwyżej 20 znaków.' };
  const inc: O = d.cfg && typeof d.cfg === 'object' ? d.cfg : {};
  return await sql.begin(async (tx) => {
    await tx`insert into qtest.testy (skrot) values (${key}) on conflict do nothing`;
    const [t] = await tx`select * from qtest.testy where skrot = ${key} for update`;
    const cfg: O = { ...(t.cfg || {}) }, set: O = {};
    for (const [k0, v] of Object.entries(inc)) {
      const k = clean(k0, 80); if (!k) continue;
      if (k === LAB.pin) { const p = clean(v, 40); set.pin_hash = p ? await hashPin(p) : ''; }
      else if (k === LAB.from) set.od = local(v);
      else if (k === LAB.to) set.do = local(v);
      else if (k === LAB.code) set.kod = akey(v);
      else if (k === LAB.sess) set.sesja = clean(v, 40) || 's1';
      else cfg[k] = typeof v === 'number' || typeof v === 'boolean' ? v : String(v ?? '').slice(0, 2000);
    }
    const tol = num(cfg[LAB.tol]);
    const qs = Array.isArray(d.qs) ? parseQuestions(d.qs, isFinite(tol) && tol >= 0 ? tol : 0.0006) : t.pytania;
    let users = t.uczestnicy;
    if (Array.isArray(d.users)) { users = {}; d.users.slice(1).forEach((r: unknown[]) => { const k = akey(r && r[0]); if (k) users[k] = clean(r[1], 60); }); }
    if (d.arch) {
      const [{ n }] = await tx`select (select count(*) from qtest.proby where test = ${key}) + (select count(*) from qtest.archiwum where test = ${key}) as n`;
      if (Number(n) > 0) return { ok: 0, error: 'Ten test ma już próby w bazie; przeniesienie wykonuje się tylko raz.' };
      for (const karta of ['Próby', 'Odpowiedzi']) {
        const rows = (Array.isArray(d.arch[karta]) ? d.arch[karta] : []).slice(1).filter((r: unknown[]) => Array.isArray(r) && r.some((x) => x !== '' && x !== null));
        for (let i = 0; i < rows.length; i += 500) {
          const part = rows.slice(i, i + 500).map((r: unknown[]) => ({ test: key, karta, wiersz: tx.json(r as never) }));
          await tx`insert into qtest.archiwum ${tx(part, 'test', 'karta', 'wiersz')}`;
        }
      }
      // nowy termin: próby rozpoczęte w Apps Script nie blokują startu w bazie, więc przenosimy test między terminami
      set.sesja = 's' + sec(Date.now()).slice(0, 16).replace(/-/g, '').replace(' ', '-').replace(':', '');
    }
    await tx`update qtest.testy set cfg = ${tx.json(cfg)}, pytania = ${tx.json(qs)}, uczestnicy = ${tx.json(users)}, opublikowano = now(),
      pin_hash = ${'pin_hash' in set ? set.pin_hash : t.pin_hash}, od = ${'od' in set ? set.od : t.od}, "do" = ${'do' in set ? set.do : t.do},
      kod = ${'kod' in set ? set.kod : t.kod}, sesja = ${'sesja' in set ? set.sesja : t.sesja}, zmiana = now() where skrot = ${key}`;
    await log(tx as unknown as Sql, M, 'arkusz', d.arch ? 'przeniesienie z arkusza' : 'publikacja z arkusza', key);
    return { ok: 1, sum: summary(qs, limitOf(cfg[LAB.limit])), rows: Array.isArray(d.qs) ? Math.max(0, d.qs.length - 1) : null, pin: !!(('pin_hash' in set ? set.pin_hash : t.pin_hash)) };
  });
}
const STAN: O = { run: 'w trakcie', done: 'zakończony', void: 'anulowany' };
const WHY: O = { czas: 'koniec czasu', uczestnik: 'przez uczestnika', prowadzacy: 'przez prowadzącego', przerwana: 'przerwana (nowy zestaw na innym urządzeniu)' };
// Raport do arkusza: karty Próby, Odpowiedzi (archiwum + baza) i Wyniki (bieżący termin), pola panelu do karty Sterowanie.
export async function report(sql: Sql, key: string, since = ''): Promise<O> {
  const t = await loadTest(sql, key); if (!t) return { ok: 0, error: 'Nie ma takiego testu w bazie.' };
  const [{ at }] = await sql`select greatest(${t.zmiana}::timestamptz, (select max(zmiana) from qtest.proby where test = ${key})) as at`;
  const atS = new Date(at).toISOString();
  if (since && since === atS) return { ok: 1, same: 1, at: atS };
  const c = cfgOf(t), qs: O[] = t.pytania || [], sm = summary(qs);
  const rows = (await sql`select * from qtest.proby where test = ${key} order by start, id`).map(toA);
  const arch = await sql`select karta, wiersz from qtest.archiwum where test = ${key} order by id`;
  const P = [AHEAD, ...arch.filter((r) => r.karta === 'Próby').map((r) => r.wiersz)];
  const N = [NHEAD, ...arch.filter((r) => r.karta === 'Odpowiedzi').map((r) => r.wiersz)];
  for (const a of rows) {
    P.push([a.sess, a.id, a.alb, a.name, sec(a.start), sec(a.end), round2(a.pts), a.max, a.lv || 0, Math.round((a.lms || 0) / 1000), a.state,
      a.pos.filter(answered).length + '/' + a.pos.length, WHY[a.why] ?? (a.why ? 'przez uczestnika' : '')]);
    if (a.pos.length && a.pos[0].txt !== undefined) a.pos.forEach((p, i) => N.push([sec(a.end), a.sess, a.id, a.alb, a.name, i + 1, p.row, p.ver ?? '', p.txt ?? '(brak)',
      p.got || 0, p.mx || 0, p.at ? round2((p.at - a.start) / 1000) : '', a.lv || 0]));
  }
  // W trybie ćwiczeń karta Wyniki ma wiersz na każdą próbę (kolumna „Próba”), a nagłówki P1, P2, … niosą nazwę umiejętności.
  const sk = skills(qs);
  const head = ['Nr albumu', 'Imię i nazwisko', ...(c.practice ? ['Próba'] : []), 'Start', 'Koniec', 'Punkty', 'Maks.', '%', 'Wyjścia z aplikacji', 'Czas poza aplikacją (s)', 'Stan'];
  for (let k = 1; k <= sm.n; k++) head.push('P' + k + (c.practice && sk[k - 1] ? ' ' + sk[k - 1] : ''));
  const W = [head];
  rows.filter((a) => a.sess === c.sess && a.state !== 'void').sort((x, y) => String(x.name).localeCompare(String(y.name), 'pl') || x.nr - y.nr).forEach((a) => {
    const r: unknown[] = [a.alb, a.name, ...(c.practice ? [a.nr] : []), sec(a.start), sec(a.end), a.pts, a.max, a.max ? Math.round(100 * a.pts / a.max) : 0, a.lv || 0, Math.round((a.lms || 0) / 1000), STAN[a.state] || a.state];
    for (let j = 0; j < sm.n; j++) r.push(a.pos[j] && a.pos[j].got !== undefined ? a.pos[j].got : '');
    W.push(r as string[]);
  });
  const panel: O = { [LAB.from]: c.from ? stamp(c.from) : '', [LAB.to]: c.to ? stamp(c.to) : '', [LAB.code]: c.code, [LAB.sess]: c.sess };
  if (t.cfg && LAB.practice in t.cfg) panel[LAB.practice] = c.practice ? 'Tak' : 'Nie';   // zmiana z panelu wraca do Sterowania
  if (t.cfg && LAB.limit in t.cfg) panel[LAB.limit] = c.limit || '';
  return { ok: 1, at: atS, panel, sheets: { 'Próby': P, 'Odpowiedzi': N, 'Wyniki': W } };
}

// Czyszczenie wyników: archiwum z arkusza i próby z wcześniejszych terminów. Próby bieżącego terminu zostają.
export async function clearOld(sql: Sql, key: string): Promise<O> {
  const t = await loadTest(sql, key); if (!t) return { ok: 0, error: 'Nie ma takiego testu w bazie.' };
  const a = await sql`delete from qtest.archiwum where test = ${key}`;
  const p = await sql`delete from qtest.proby where test = ${key} and sesja <> ${t.sesja}`;
  await sql`update qtest.testy set zmiana = now() where skrot = ${key}`;
  await log(sql, M, 'arkusz', 'usunięcie wyników z wcześniejszych terminów', key + ': ' + (a.count + p.count));
  return { ok: 1, archiwum: a.count, proby: p.count };
}

// ---------- wejście ----------
// key: skrót testu z adresu (…/qtest/<skrót>); dla adresu bez skrótu zmienna QTEST_DOMYSLNY albo 'domyslny'.
// Link ogólny strony (bez ?t=) pyta o test zapytaniem GET ?action=ogolny, które działa przy każdym skrócie.
export function keyOf(req: Request, env: (k: string) => string | undefined): string {
  const seg = new URL(req.url).pathname.split('/').filter(Boolean), i = seg.lastIndexOf('qtest');
  return (i >= 0 && seg[i + 1] ? seg[i + 1] : env('QTEST_DOMYSLNY') || 'domyslny').toLowerCase();
}
export async function handle(req: Request, sql: Sql, env: (k: string) => string | undefined, key = keyOf(req, env)): Promise<Response> {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST', 'Access-Control-Allow-Headers': 'content-type' } });
  try {
    if (!/^[a-z0-9]{1,20}$/.test(key)) return json({ ok: 0, error: 'Nie ma takiego testu.' });
    if (req.method === 'GET') {
      const p = new URL(req.url).searchParams;
      if (p.get('action') === 'ogolny') {            // link ogólny (bez ?t=): skrót wskazanego testu albo pusty, gdy żaden nie jest wskazany
        const [o] = await sql`select skrot from qtest.testy where ogolny limit 1`;
        return json({ ok: 1, t: o ? o.skrot : '' });
      }
      if (p.get('action') !== 'config') return json({ ok: 0, error: 'action' });
      const t = await loadTest(sql, key); if (!t) return json({ ok: 0, error: 'Nie ma takiego testu.' });
      const c = cfgOf(t), sm = summary(t.pytania || [], c.limit);
      return json({ ok: 1, title: c.title, sub: c.sub, palette: c.palette, win: win(c), needCode: !!c.code, roster: c.roster, n: sm.n, time: sm.time, max: sm.max, paper: c.paper, endMsg: c.endMsg, practice: c.practice ? 1 : 0 });
    }
    const body = await req.text();
    const big = body.startsWith('{"type":"publish"') && body.length <= 20e6;   // przeniesienie całego arkusza może być duże
    const g = await gate(sql, req, big ? '' : body, M); if (g) return json(g);
    let d: O; try { d = JSON.parse(body); } catch { return json({ ok: 0, error: 'json' }); }
    if (!d || typeof d !== 'object') return json({ ok: 0, error: 'json' });
    d._ip = ipOf(req);   // adres do limitów prób
    if (d.type === 'publish' || d.type === 'report' || d.type === 'clear') {
      const tok = env('QTEST_TOKEN') || '';
      if (tok.length < 32 || !safeEq(String(d.token ?? ''), tok)) { await bump(sql, 'qt_token_blad', 600); return json({ ok: 0, error: 'token' }); }
      if (d.type === 'clear') return json(await clearOld(sql, key));
      return json(d.type === 'publish' ? await publish(sql, key, d) : await report(sql, key, String(d.since || '')));
    }
    const t = await loadTest(sql, key); if (!t) return json({ ok: 0, error: 'Nie ma takiego testu.' });
    const c = cfgOf(t);
    if (d.type === 'start') return json(await start(sql, t, d, c));
    if (d.type === 'resume') return json(await resume(sql, t, d, c));
    if (d.type === 'save') return json(await save(sql, t, d, c));
    if (d.type === 'ping') return json(await ping(sql, t, d));
    if (d.type === 'step') return json(await step(sql, t, d, c));
    if (d.type === 'host') return json(await host(sql, t, d, c));
    return json({ ok: 0, error: 'type' });
  } catch (err) {
    console.error(err);
    return json({ ok: 0, busy: 1, error: 'Błąd serwera. Spróbuj ponownie za chwilę.' });
  }
}
