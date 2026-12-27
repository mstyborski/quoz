// Q Koło: serwer strony kółka olimpijskiego (docs/Q_KOLO.md). Kontrakt jak w pozostałych modułach (docs/ARCHITEKTURA.md):
// GET ?action=… (tablica, obraz slajdu), POST z JSON jako text/plain, odpowiedź { ok: 1, … } albo { ok: 0, error }.
// Uczeń loguje się kodem i widzi tylko siebie. Tablica dostaje wyłącznie liczby, bez imion. Panel tylko dla właściciela
// (PIN z wspolne.prowadzacy). Klucz odpowiedzi nigdy nie wychodzi poza panel, rozwiązanie dopiero po odsłonięciu.
import { bump, clean, gate, hashPin, ipOf, json, kodLimit, kodZly, log, probaPin, safeEq, type Sql, stamp, today, ZA_DUZO } from '../_shared/wspolne.ts';

const M = 'qkolo';
// deno-lint-ignore no-explicit-any
type O = Record<string, any>;
type Env = (k: string) => string | undefined;

const TYPY = ['otwarte', 'liczba', 'wybor'];
const LIT = 'ABCDEFGH';
const MAXSLAJD = 4 * 1024 * 1024;
const MAXSLAJDOW = 300;
const MAXWYKLAD = 4 * 1024 * 1024;   // wykład: markdown z rysunkami SVG
const DEF_PRZECH = 30;   // dni przechowywania danych ucznia po wygaśnięciu konta (decyzja właściciela, 2026-12-11)

export const ckey = (s: unknown) => String(s ?? '').toUpperCase().replace(/[^A-Z0-9]/g, '');
const num = (v: unknown, d = 0) => { const x = Number(v); return isFinite(x) ? x : d; };
const int = (v: unknown) => { const x = Math.round(Number(v)); return isFinite(x) ? x : 0; };
const timeOr = (v: unknown) => { const m = /^(\d{1,2}):(\d{2})/.exec(String(v ?? '')); return m && +m[1] < 24 && +m[2] < 60 ? m[1].padStart(2, '0') + ':' + m[2] : null; };
const HOUR = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Warsaw', hour: '2-digit', hourCycle: 'h23' });
const hourNow = () => int(HOUR.format(new Date()));
const toMin = (t: string) => { const [h, m] = String(t || '').split(':').map(Number); return h * 60 + (m || 0); };
// godzina z otwartą aplikacją: zapis najwyżej raz na godzinę na ucznia (pamięć instancji), tylko do listy obecności
const aktSeen = new Map<string, string>();
async function aktywny(sql: Sql, kod: string) {
  const k = today() + '|' + hourNow(); if (aktSeen.get(kod) === k) return;
  aktSeen.set(kod, k); if (aktSeen.size > 5000) aktSeen.clear();
  await sql`insert into qkolo.aktywnosc (kod, dzien, godz) values (${kod}, ${today()}, ${hourNow()}) on conflict do nothing`;
}
// anonimowy licznik wejść: tylko grupa, dzień i godzina
async function wejscie(sql: Sql, grupa: string) {
  await sql`insert into qkolo.ruch (grupa, dzien, godz, wejscia) values (${grupa}, ${today()}, ${hourNow()}, 1)
    on conflict (grupa, dzien, godz) do update set wejscia = qkolo.ruch.wejscia + 1`;
}
// Obecność na spotkaniu z danych aplikacji: odpowiedź lub inne działanie przy zadaniu w czasie spotkania, aplikacja otwarta
// w godzinach spotkania albo wynik testu tego spotkania. Bez godzin liczy się cały dzień spotkania. Ręczna poprawka ma pierwszeństwo.
async function obecnosc(sql: Sql, s: O): Promise<O[]> {
  const us = await sql`select kod, imie from qkolo.uczniowie where grupa = ${s.grupa} order by imie, kod`;
  if (!us.length) return [];
  const kody = us.map((u: O) => u.kod);
  const od = s.od ? Math.max(0, toMin(s.od) - 30) : 0, dd = s.do ? Math.min(24 * 60, toMin(s.do) + 30) : 24 * 60;
  const ev = s.dzien ? await sql`select kod, count(*)::int as n from qkolo.zdarzenia
    where kod in ${sql(kody)} and (przyjeto at time zone 'Europe/Warsaw')::date = ${s.dzien}::date
      and extract(hour from przyjeto at time zone 'Europe/Warsaw') * 60 + extract(minute from przyjeto at time zone 'Europe/Warsaw') between ${od} and ${dd}
    group by kod` : [];
  const ak = s.dzien ? await sql`select kod, count(*)::int as n from qkolo.aktywnosc
    where kod in ${sql(kody)} and dzien = ${s.dzien}::date and godz * 60 + 59 >= ${od} and godz * 60 <= ${dd} group by kod` : [];
  const te = await sql`select w.kod from qkolo.wyniki w join qkolo.testy t on t.id = w.test where t.spotkanie = ${s.id}`;
  const re = await sql`select kod, obecny from qkolo.obecnosc where spotkanie = ${s.id}`;
  const f = (rs: O[], k: string) => rs.find((r: O) => r.kod === k);
  return us.map((u: O) => {
    const zad = (f(ev, u.kod) || { n: 0 }).n, wej = !!f(ak, u.kod), test = !!f(te, u.kod), r = f(re, u.kod);
    const auto = zad > 0 || wej || test;
    return { code: u.kod, name: u.imie, zad, wej, test, auto, reczne: r ? r.obecny : null, obecny: r ? r.obecny : auto };
  });
}
async function meetingRow(sql: Sql, id: unknown): Promise<O | null> {
  const [s] = await sql`select id, grupa, nr, temat, dzien::text as dzien, to_char(godz_od, 'HH24:MI') as od, to_char(godz_do, 'HH24:MI') as "do"
    from qkolo.spotkania where id = ${int(id)}`;
  return s || null;
}
const dateOr = (v: unknown) => /^\d{4}-\d{2}-\d{2}$/.test(String(v ?? '')) ? String(v) : null;
const text = (s: unknown, n: number) => String(s ?? '').replace(/\r\n?/g, '\n').slice(0, n);
function rnd(n: number) { return crypto.getRandomValues(new Uint32Array(1))[0] % n; }
function newCode(): string { const a = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'; let o = ''; for (let i = 0; i < 6; i++) o += a.charAt(rnd(a.length)); return o.slice(0, 3) + '-' + o.slice(3); }
function token(): string { const b = crypto.getRandomValues(new Uint8Array(24)); return Array.from(b, (x) => x.toString(16).padStart(2, '0')).join(''); }
const uidOk = (s: unknown) => /^[A-Za-z0-9_-]{6,40}$/.test(String(s ?? '')) ? String(s) : '';

// ---------- sprawdzanie odpowiedzi ----------
// Liczba: przecinek lub kropka, ułamek a/b, spacje bez znaczenia; kilka poprawnych odpowiedzi w kluczu po średniku.
function asNum(s: string): number | null {
  const t = s.replace(/\s+/g, '').replace(/\$/g, '').replace(/,/g, '.').replace(/−/g, '-');
  if (/^[-+]?\d+(\.\d+)?$/.test(t)) return Number(t);
  const m = t.match(/^([-+]?\d+(?:\.\d+)?)\/(\d+(?:\.\d+)?)$/);
  if (m && Number(m[2]) !== 0) return Number(m[1]) / Number(m[2]);
  return null;
}
const plain = (s: string) => s.toLowerCase().replace(/\s+/g, '').replace(/\$/g, '').replace(/,/g, '.');
export function check(z: O, a: unknown): boolean | null {
  const ans = String(a ?? '').trim();
  if (!ans) return false;
  if (z.typ === 'wybor') return ans.toUpperCase() === String(z.klucz).trim().toUpperCase();
  if (z.typ === 'liczba') {
    const x = asNum(ans);
    return String(z.klucz).split(';').map((k) => k.trim()).filter(Boolean).some((k) => {
      const y = asNum(k);
      return x !== null && y !== null ? Math.abs(x - y) <= 1e-9 * Math.max(1, Math.abs(y)) : plain(k) === plain(ans);
    });
  }
  return null;
}

// ---------- import zadań z tekstu ----------
// Zadanie zaczyna się od wiersza „## Tytuł”. W środku: treść (markdown z LaTeX-em), opcje „A) …”, „Odpowiedź: …”,
// „Wskazówka: …” (może być kilka, ciągną się do następnego znacznika), „Poziom: 1–3”, „Rozwiązanie:” (do końca zadania).
export function parseTasks(src: string): { tasks: O[]; errors: string[] } {
  const lines = text(src, 500000).split('\n'), tasks: O[] = [], errors: string[] = [];
  let cur: O | null = null, mode = 'tresc';
  const end = () => {
    if (!cur) return;
    const t = cur;
    t.tresc = t.tresc.join('\n').trim(); t.rozwiazanie = t.rozwiazanie.join('\n').trim();
    t.wskazowki = t.wskazowki.map((w: string[]) => w.join('\n').trim()).filter(Boolean);
    t.typ = t.opcje.length ? 'wybor' : t.klucz ? 'liczba' : 'otwarte';
    if (!t.tresc) errors.push(`Zadanie „${t.tytul}” (wiersz ${t.wiersz}) nie ma treści.`);
    if (t.typ === 'wybor') {
      if (!t.klucz) errors.push(`Zadanie „${t.tytul}” (wiersz ${t.wiersz}) ma opcje, ale nie ma wiersza „Odpowiedź: …”.`);
      else if (!/^[A-H]$/i.test(t.klucz) || LIT.indexOf(t.klucz.toUpperCase()) >= t.opcje.length) errors.push(`Zadanie „${t.tytul}” (wiersz ${t.wiersz}): odpowiedź musi być literą jednej z opcji.`);
      else t.klucz = t.klucz.toUpperCase();
    }
    tasks.push(t); cur = null;
  };
  lines.forEach((ln, i) => {
    const h = ln.match(/^#{2,3}\s+(.*)$/);
    if (h) { end(); cur = { tytul: clean(h[1], 200), tresc: [], opcje: [], klucz: '', wskazowki: [], rozwiazanie: [], poziom: 1, wiersz: i + 1 }; mode = 'tresc'; return; }
    if (!cur) { if (ln.trim()) errors.push(`Wiersz ${i + 1}: tekst przed pierwszym zadaniem (zadanie zaczyna się od „## Tytuł”).`); return; }
    const c = cur;
    if (mode !== 'rozw') {
      let m = ln.match(/^\s*([A-H])\)\s+(.*)$/);
      if (m && mode === 'tresc' && LIT.indexOf(m[1]) === c.opcje.length) { c.opcje.push(m[2].trim()); return; }
      m = ln.match(/^\s*Odpowied[źz]\s*:\s*(.*)$/i);
      if (m) { c.klucz = m[1].trim(); mode = 'po'; return; }
      m = ln.match(/^\s*Poziom\s*:\s*([123])\s*$/i);
      if (m) { c.poziom = Number(m[1]); return; }
      m = ln.match(/^\s*Wskaz[óo]wka\s*:\s*(.*)$/i);
      if (m) { c.wskazowki.push([m[1]]); mode = 'wsk'; return; }
      m = ln.match(/^\s*Rozwi[ąa]zanie\s*:\s*(.*)$/i);
      if (m) { c.rozwiazanie.push(m[1]); mode = 'rozw'; return; }
    }
    if (mode === 'rozw') c.rozwiazanie.push(ln);
    else if (mode === 'wsk') c.wskazowki[c.wskazowki.length - 1].push(ln);
    else if (mode === 'tresc') c.tresc.push(ln);
    else if (ln.trim()) errors.push(`Wiersz ${i + 1}: po „Odpowiedź:” oczekuję „Wskazówka:”, „Poziom:” albo „Rozwiązanie:”.`);
  });
  end();
  if (!tasks.length && !errors.length) errors.push('Nie znalazłem żadnego zadania (zadanie zaczyna się od „## Tytuł”).');
  return { tasks, errors };
}

// ---------- ustawienia i porządki ----------
async function retention(sql: Sql): Promise<number> {
  const [r] = await sql`select wartosc from wspolne.ustawienia where modul = ${M} and klucz = 'przechowywanie'`;
  const n = r ? int(r.wartosc) : DEF_PRZECH;
  return n >= 0 && n <= 730 ? n : DEF_PRZECH;
}
// Usuwa uczniów, których konto wygasło dawniej niż okres przechowywania, i nieważne odnośniki. Najwyżej co 10 minut na instancję.
let lastClean = 0;
export async function cleanup(sql: Sql, force = false): Promise<number> {
  if (!force && Date.now() - lastClean < 600000) return 0;
  lastClean = Date.now();
  const days = await retention(sql);
  const del = await sql`delete from qkolo.uczniowie u using qkolo.grupy g
    where u.grupa = g.id and coalesce(u.wygasa, g.wygasa) is not null and coalesce(u.wygasa, g.wygasa) + ${days}::int < ${today()}::date returning u.kod`;
  await sql`delete from qkolo.odnosniki where do_kiedy < now()`;
  await sql`delete from qkolo.ogloszenia where wygasa is not null and wygasa + 30 < ${today()}::date`;
  await sql`delete from qkolo.ruch where dzien + 400 < ${today()}::date`;
  await sql`delete from qkolo.aktywnosc where dzien + 400 < ${today()}::date`;
  if (del.length) await log(sql, M, 'system', 'usunięcie po okresie przechowywania', String(del.length));
  return del.length;
}

async function bumpV(sql: Sql, grupa: string) {
  await sql`insert into qkolo.zajecia (grupa, wersja) values (${grupa}, 1)
    on conflict (grupa) do update set wersja = qkolo.zajecia.wersja + 1, zmiana = now()`;
}
async function live(sql: Sql, grupa: string): Promise<{ stan: O; wersja: number }> {
  const [r] = await sql`select stan, wersja from qkolo.zajecia where grupa = ${grupa}`;
  return r ? { stan: r.stan || {}, wersja: Number(r.wersja) } : { stan: {}, wersja: 0 };
}

// ---------- uczeń ----------
const UCOLS = `u.kod, u.imie, u.grupa, u.aktywny, u.pin_od, u.wygasa::text as wygasa, coalesce(u.wygasa, g.wygasa)::text as koniec, g.nazwa as gnazwa, u.ostatnio, u.utworzono`;
async function auth(sql: Sql, d: O): Promise<O> {
  const key = ckey(d.code);
  if (key.length < 6) return { error: 'Wpisz swój kod (6 znaków, np. ABC-123).' };
  if (await kodLimit(sql, 'qk_kod', String(d._ip))) return { error: 'Zbyt wiele błędnych kodów. Spróbuj ponownie za 10 minut.' };
  const [u] = await sql.unsafe(`select ${UCOLS} from qkolo.uczniowie u join qkolo.grupy g on g.id = u.grupa where u.klucz = $1`, [key]);
  if (!u) { await kodZly(sql, 'qk_kod', String(d._ip)); return { error: 'Nie znam tego kodu. Sprawdź go albo zapytaj prowadzącego.' }; }
  if (!u.aktywny) return { error: 'Twój dostęp jest wyłączony. Porozmawiaj z prowadzącym.' };
  if (u.koniec && u.koniec < today()) return { error: 'Program kółka się zakończył i konto wygasło. Dziękujemy za udział!' };
  return u;
}

// ---------- wejście z listy: kod wejścia grupy, wybór siebie z listy, własny PIN ----------
// Lista pokazuje imię i inicjał nazwiska (przy powtórce dłuższy skrót) i jest dostępna tylko z kodem wejścia grupy,
// który prowadzący podaje na sali. Pierwsze wejście ustawia PIN; prowadzący widzi, kiedy to nastąpiło, i może PIN wyzerować.
export function labels(names: string[]): string[] {
  const parts = names.map((n) => String(n).trim().split(/\s+/).filter(Boolean));
  const mk = (w: string[], k: number) => w.length < 2 ? (w[0] || '?') : w[0] + ' ' + (k >= w[w.length - 1].length ? w[w.length - 1] : w[w.length - 1].slice(0, k) + '.');
  const out = parts.map((w) => mk(w, 1));
  for (let k = 2; k < 30; k++) {
    const dups = out.map((l) => out.filter((x) => x === l).length > 1);
    if (!dups.some(Boolean)) break;
    dups.forEach((dp, i) => { if (dp) out[i] = mk(parts[i], k); });
  }
  return out;
}
async function entryGroup(sql: Sql, d: O): Promise<O> {
  if (await kodLimit(sql, 'qk_wej', String(d._ip))) return { error: 'Zbyt wiele prób. Spróbuj ponownie za 10 minut.' };
  const [g] = await sql`select id, wejscie, wygasa::text as wygasa from qkolo.grupy where id = ${ckey(d.grupa).slice(0, 8)}`;
  const w = ckey(d.wejscie);
  if (!g || !g.wejscie || !w || !safeEq(w, g.wejscie)) { await kodZly(sql, 'qk_wej', String(d._ip)); return { error: 'Nie znam tego kodu grupy. Sprawdź go albo zapytaj prowadzącego.' }; }
  if (g.wygasa && g.wygasa < today()) return { error: 'Program kółka się zakończył. Dziękujemy za udział!' };
  return g;
}
async function entry(sql: Sql, d: O): Promise<O> {
  const g = await entryGroup(sql, d); if (g.error) return { ok: 0, error: g.error };
  if (d.type === 'lista') {
    const us = await sql`select nr, imie, pin_hash is not null as pin from qkolo.uczniowie u
      where grupa = ${g.id} and aktywny and (u.wygasa is null or u.wygasa >= ${today()}::date) order by imie, nr`;
    const lb = labels(us.map((u: O) => u.imie));
    return { ok: 1, grupa: g.id, students: us.map((u: O, i: number) => ({ id: Number(u.nr), n: lb[i], pin: !!u.pin })).sort((a: O, b: O) => a.n.localeCompare(b.n, 'pl')) };
  }
  const pin = String(d.pin ?? '').trim();
  if (!/^[0-9]{4,8}$/.test(pin)) return { ok: 0, error: 'PIN to od 4 do 8 cyfr.' };
  const [u] = await sql`select kod, nr, pin_hash, aktywny, wygasa::text as wygasa from qkolo.uczniowie where nr = ${int(d.id)} and grupa = ${g.id}`;
  if (!u) return { ok: 0, error: 'Wybierz siebie z listy.' };
  if (!u.aktywny) return { ok: 0, error: 'Twój dostęp jest wyłączony. Porozmawiaj z prowadzącym.' };
  if (u.wygasa && u.wygasa < today()) return { ok: 0, error: 'Program kółka się zakończył i konto wygasło. Dziękujemy za udział!' };
  if (!u.pin_hash) {
    const r = await sql`update qkolo.uczniowie set pin_hash = ${await hashPin(pin)}, pin_od = now() where nr = ${u.nr} and pin_hash is null returning kod`;
    if (!r.length) return { ok: 0, error: 'Ktoś przed chwilą ustawił PIN dla tej osoby. Jeśli to nie Ty, powiedz prowadzącemu.' };
    await log(sql, M, '', 'ustawienie PIN-u ucznia', u.kod);
    return { ok: 1, code: u.kod, nowy: 1 };
  }
  const pr = await probaPin(sql, { mod: 'qk_upin|' + u.nr, ip: String(d._ip), pin, na: 5, lacz: 10, konta: [{ konto: '', h: u.pin_hash }] });
  if (pr === 'limit') return { ok: 0, error: 'Zbyt wiele błędnych PIN-ów. Spróbuj za 10 minut albo poproś prowadzącego o nowy PIN.' };
  if (!pr) return { ok: 0, error: 'Błędny PIN.' };
  return { ok: 1, code: u.kod };
}

// Zadanie w wersji dla ucznia i tablicy: bez klucza; rozwiązanie tylko po odsłonięciu.
// Uczeń (seen podane) dostaje treść rozwiązania dopiero po jego otwarciu (zdarzenie 'rozw'); rz = rozwiązanie jest dostępne.
const pub = (z: O, seen?: O) => ({ id: Number(z.id), sp: Number(z.spotkanie), tytul: z.tytul, tresc: z.tresc, typ: z.typ, opcje: z.opcje, nw: z.wskazowki.length,
  poziom: z.poziom, rz: rozwDost(z) ? 1 : 0,
  rozw: seen ? (rozwDost(z) && seen[String(z.id)] ? z.rozwiazanie : '') : (z.rozw_widoczne ? z.rozwiazanie : '') });
const rozwDost = (z: O) => !!z.rozwiazanie && (!!z.rozw_widoczne || !!z.rozw_na_zadanie);

// Jak uczeń rozwiązał zadanie (ewaluacja): pierwsza poprawna odpowiedź albo „gotowe” przy zadaniu otwartym.
// s: sam | wsk | rozw (co wykorzystał przed rozwiązaniem), hs: wskazówki przed rozwiązaniem, w: zaj | dom (data wobec dnia spotkania),
// r: czy otworzył rozwiązanie, dz: dzień rozwiązania. ev: zdarzenia jednego ucznia przy jednym zadaniu, w kolejności id, z polem dz.
function jak(ev: O[], typ: string, dzien: string): O {
  let h = 0, r = false, out: O = { s: '', hs: 0, w: '', r: false, dz: '' };
  for (const e of ev) {
    if (e.rodzaj === 'rozw') { r = true; out.r = true; }
    if (e.rodzaj === 'wsk') h = Math.max(h, int(e.dane.n));
    const solved = typ === 'otwarte' ? e.rodzaj === 'gotowe' : e.rodzaj === 'odp' && e.dane.ok === true;
    if (solved && !out.s) { out.s = r ? 'rozw' : h ? 'wsk' : 'sam'; out.hs = h; out.dz = e.dz || ''; out.w = dzien && e.dz ? (e.dz === dzien ? 'zaj' : 'dom') : ''; }
  }
  return out;
}

async function studentView(sql: Sql, u: O): Promise<O> {
  const { stan, wersja } = await live(sql, u.grupa);
  const sp = await sql`select id, nr, dzien::text as dzien, temat, opis from qkolo.spotkania where grupa = ${u.grupa} and otwarte order by nr, id`;
  const ids = sp.map((s: O) => s.id);
  const zs = ids.length ? await sql`select * from qkolo.zadania where spotkanie in ${sql(ids)} and not ukryte order by poz, id` : [];
  const wy = ids.length && u.kod ? await sql`select t.spotkanie, t.nazwa, t.maks, t.pary, w.pkt, w.poz from qkolo.testy t join qkolo.wyniki w on w.test = t.id
    where t.spotkanie in ${sql(ids)} and t.widoczne and w.kod = ${u.kod} order by t.id` : [];
  const tw = ids.length && !u.kod ? await sql`select spotkanie, count(*)::int as n from qkolo.testy where spotkanie in ${sql(ids)} and widoczne group by spotkanie` : [];
  const pr = ids.length ? await sql`select p.id, p.spotkanie, p.nazwa, p.widoczne_do, (select count(*)::int from qkolo.slajdy s where s.prezentacja = p.id) as n
    from qkolo.prezentacje p where p.spotkanie in ${sql(ids)} and p.widoczne_do > 0 order by p.poz, p.id` : [];
  const wk = ids.length ? await sql`select id, spotkanie, tytul, zmiana from qkolo.wyklady where spotkanie in ${sql(ids)} and widoczny order by poz, id` : [];
  const kal = await sql`select nr, dzien::text as dzien, to_char(godz_od, 'HH24:MI') as od, to_char(godz_do, 'HH24:MI') as "do", miejsce, uwagi, temat, otwarte
    from qkolo.spotkania where grupa = ${u.grupa} and dzien is not null order by dzien, godz_od nulls last, nr`;
  const og = await sql`select id, tresc, wygasa::text as wygasa, dodano from qkolo.ogloszenia
    where grupa = ${u.grupa} and (wygasa is null or wygasa >= ${today()}::date) order by dodano desc, id desc limit 20`;
  // zadanie z tablicy jest widoczne, nawet gdy jego spotkanie nie jest jeszcze otwarte
  let lz: O | null = null;
  if (stan.zadanie) {
    const [z] = await sql`select z.* from qkolo.zadania z join qkolo.spotkania s on s.id = z.spotkanie where z.id = ${stan.zadanie} and s.grupa = ${u.grupa}`;
    if (z) lz = z;
  }
  const all = lz && !zs.some((z: O) => Number(z.id) === Number(lz!.id)) ? [...zs, lz] : zs;
  const tids = all.map((z: O) => z.id);
  const ev = tids.length ? await sql`select zadanie, rodzaj, dane, przyjeto from qkolo.zdarzenia where kod = ${u.kod} and zadanie in ${sql(tids)} order by id` : [];
  const me: O = {}, seen: O = {};
  const byId: O = {}; all.forEach((z: O) => { byId[z.id] = z; });
  for (const e of ev) {
    const k = String(e.zadanie), p = me[k] || (me[k] = { a: '', ok: null, n: 0, h: 0, done: false, help: false });
    if (e.rodzaj === 'odp') { p.a = e.dane.a; p.ok = e.dane.ok; p.n++; p.t = e.przyjeto; }
    if (e.rodzaj === 'wsk') p.h = Math.max(p.h, int(e.dane.n));
    if (e.rodzaj === 'gotowe') p.done = true;
    if (e.rodzaj === 'pomoc') p.help = !!e.dane.on;
    if (e.rodzaj === 'rozw') seen[k] = 1;
  }
  // wskazówki odsłonięte przez ucznia; ocena odpowiedzi na otwarte pytanie z tablicy czeka na jego zamknięcie
  for (const [k, p] of Object.entries(me) as [string, O][]) {
    const z = byId[k]; p.hints = z ? z.wskazowki.slice(0, p.h) : [];
    const asked = stan.tryb === 'pytanie' && Number(stan.zadanie) === Number(k) && p.t && stan.od && new Date(p.t) >= new Date(stan.od);
    if (asked && stan.otwarte) p.ok = p.a ? 'czeka' : null;
    delete p.t;
  }
  return { ok: 1, v: wersja, name: u.imie, group: u.grupa, gname: u.gnazwa, koniec: u.koniec || '',
    live: { tryb: stan.tryb || 'brak', zadanie: stan.zadanie || null, otwarte: !!stan.otwarte, spotkanie: stan.spotkanie || null },
    meetings: sp.map((s: O) => ({ id: Number(s.id), nr: s.nr, dzien: s.dzien, temat: s.temat, opis: s.opis,
      tasks: zs.filter((z: O) => Number(z.spotkanie) === Number(s.id)).map((z: O) => pub(z, seen)),
      slides: pr.filter((p: O) => Number(p.spotkanie) === Number(s.id) && p.n).map((p: O) => ({ id: Number(p.id), nazwa: p.nazwa, n: Math.min(p.n, p.widoczne_do), z: p.n })),
      wyklady: wk.filter((w: O) => Number(w.spotkanie) === Number(s.id)).map((w: O) => ({ id: Number(w.id), tytul: w.tytul, z: new Date(w.zmiana).getTime() })),
      tw: (tw.find((x: O) => Number(x.spotkanie) === Number(s.id)) || { n: 0 }).n,
      wyniki: wy.filter((w: O) => Number(w.spotkanie) === Number(s.id)).map((w: O) => ({ nazwa: w.nazwa, pkt: Number(w.pkt), maks: Number(w.maks), pary: w.pary, poz: w.poz })) })),
    kalendarz: kal.map((k: O) => ({ nr: k.nr, dzien: k.dzien, od: k.od || '', do: k.do || '', miejsce: k.miejsce, uwagi: k.uwagi, temat: k.otwarte ? k.temat : '' })),
    ogloszenia: og.map((o: O) => ({ id: Number(o.id), tresc: o.tresc, wygasa: o.wygasa || '', dodano: stamp(o.dodano) })),
    liveTask: lz ? pub(lz, seen) : null, me };
}

async function taskFor(sql: Sql, u: O, id: unknown): Promise<O | null> {
  const [z] = await sql`select z.*, s.otwarte, s.grupa from qkolo.zadania z join qkolo.spotkania s on s.id = z.spotkanie where z.id = ${int(id)}`;
  if (!z || z.grupa !== u.grupa) return null;
  if (z.otwarte && !z.ukryte) return z;
  const { stan } = await live(sql, u.grupa);
  return Number(stan.zadanie) === Number(z.id) ? z : null;
}

// pv: podgląd prowadzącego (widok ucznia grupy bez konta): nic nie zapisujemy, wskazówki liczy przeglądarka.
async function student(sql: Sql, d: O, pv?: O): Promise<O> {
  const u = pv || await auth(sql, d); if (u.error) return { ok: 0, error: u.error, relogin: 1 };
  const t = String(d.type);
  if (t === 'login') {
    await sql`update qkolo.uczniowie set ostatnio = now() where kod = ${u.kod}`;
    if (!pv) { await wejscie(sql, u.grupa); await aktywny(sql, u.kod); }
    cleanup(sql).catch(() => {});
    return await studentView(sql, u);
  }
  if (t === 'stan') {
    if (!pv) await aktywny(sql, u.kod);
    if (d.v !== undefined) { const { wersja } = await live(sql, u.grupa); if (int(d.v) === wersja && !d.full) return { ok: 1, same: 1, v: wersja }; }
    return await studentView(sql, u);
  }
  if (t === 'slajdy') {
    const [p] = await sql`select p.id, p.widoczne_do, (select count(*)::int from qkolo.slajdy x where x.prezentacja = p.id) as n
      from qkolo.prezentacje p join qkolo.spotkania s on s.id = p.spotkanie where p.id = ${int(d.id)} and s.grupa = ${u.grupa} and s.otwarte and p.widoczne_do > 0`;
    if (!p) return { ok: 0, error: 'Te slajdy nie są jeszcze dostępne.' };
    return { ok: 1, t: await slideToken(sql, p.id, false), n: Math.min(p.n, p.widoczne_do), z: p.n };
  }
  if (t === 'wyklad') {
    const [w] = await sql`select w.id, w.tytul, w.tresc, w.zmiana from qkolo.wyklady w join qkolo.spotkania s on s.id = w.spotkanie
      where w.id = ${int(d.id)} and s.grupa = ${u.grupa} and s.otwarte and w.widoczny`;
    if (!w) return { ok: 0, error: 'Ten wykład nie jest teraz dostępny.' };
    const z = new Date(w.zmiana).getTime();
    if (int(d.z) === z) return { ok: 1, same: 1, z };   // uczeń ma tę wersję w pamięci telefonu
    return { ok: 1, id: Number(w.id), tytul: w.tytul, tresc: w.tresc, z };
  }
  const z = await taskFor(sql, u, d.task); if (!z) return { ok: 0, error: 'To zadanie nie jest teraz dostępne.' };
  const uid = uidOk(d.uid); if (!uid) return { ok: 0, error: 'uid' };
  const put = async (rodzaj: string, dane: O) => {
    if (pv) return;
    await sql`insert into qkolo.zdarzenia (uid, kod, zadanie, rodzaj, dane) values (${uid}, ${u.kod}, ${z.id}, ${rodzaj}, ${sql.json(dane)})
      on conflict (kod, uid) do nothing`;
    await sql`update qkolo.uczniowie set ostatnio = now() where kod = ${u.kod}`;
  };
  if (t === 'odp') {
    if (z.typ === 'otwarte') return { ok: 0, error: 'To zadanie nie ma pola odpowiedzi.' };
    const a = clean(d.a, 200); if (!a) return { ok: 0, error: 'Wpisz odpowiedź.' };
    if (z.typ === 'wybor' && (!/^[A-H]$/.test(a) || LIT.indexOf(a) >= z.opcje.length)) return { ok: 0, error: 'Wybierz jedną z odpowiedzi.' };
    const { stan } = await live(sql, u.grupa);
    const isLive = stan.tryb === 'pytanie' && Number(stan.zadanie) === Number(z.id);
    if (isLive && !stan.otwarte) return { ok: 0, error: 'Prowadzący zamknął już to pytanie.' };
    if (!pv && await bump(sql, `qk_odp|${u.kod}|${Math.floor(Date.now() / 60000)}`, 120) > 30) return { ok: 0, error: 'Za dużo odpowiedzi w ciągu minuty. Chwila przerwy.' };
    const ok = check(z, a);
    await put('odp', { a, ok });
    return { ok: 1, wynik: isLive ? 'czeka' : ok };
  }
  if (t === 'wsk') {
    const [r] = pv ? [{ n: int(d.n) }] : await sql`select coalesce(max((dane->>'n')::int), 0) as n from qkolo.zdarzenia where kod = ${u.kod} and zadanie = ${z.id} and rodzaj = 'wsk'`;
    const n = Number(r.n) + 1;
    if (n > z.wskazowki.length) return { ok: 0, error: 'To już wszystkie wskazówki.' };
    await put('wsk', { n });
    return { ok: 1, n, hint: z.wskazowki[n - 1] };
  }
  if (t === 'rozw') {
    if (!rozwDost(z)) return { ok: 0, error: 'Rozwiązanie nie jest jeszcze dostępne.' };
    const [r] = pv ? [null] : await sql`select 1 from qkolo.zdarzenia where kod = ${u.kod} and zadanie = ${z.id} and rodzaj = 'rozw' limit 1`;
    if (!r) await put('rozw', {});
    return { ok: 1, rozw: z.rozwiazanie };
  }
  if (t === 'gotowe') { await put('gotowe', {}); return { ok: 1 }; }
  if (t === 'pomoc') { await put('pomoc', { on: !!d.on }); return { ok: 1 }; }
  return { ok: 0, error: 'unknown type' };
}

// ---------- slajdy ----------
// Obraz slajdu pobiera znacznik <img>, więc zamiast kodu ucznia nosi krótkotrwałą przepustkę do jednej prezentacji.
async function slideToken(sql: Sql, id: number, pelny: boolean): Promise<string> {
  const t = token();
  await sql`insert into qkolo.odnosniki (token, prezentacja, pelny, do_kiedy) values (${t}, ${id}, ${pelny}, now() + interval '3 hours')`;
  return t;
}
async function slideGet(sql: Sql, t: string, n: number): Promise<Response> {
  const [s] = /^[0-9a-f]{48}$/.test(t) && n >= 1 ? await sql`select x.typ, x.obraz from qkolo.odnosniki o join qkolo.prezentacje p on p.id = o.prezentacja
    join qkolo.slajdy x on x.prezentacja = p.id and x.nr = ${n} where o.token = ${t} and o.do_kiedy > now() and (o.pelny or ${n} <= p.widoczne_do)` : [];
  if (!s) return new Response('Slajd jest niedostępny.', { status: 404, headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Access-Control-Allow-Origin': '*' } });
  return new Response(s.obraz, { headers: { 'Content-Type': s.typ, 'Cache-Control': 'private, max-age=3600', 'X-Content-Type-Options': 'nosniff',
    'Content-Disposition': 'inline', 'Access-Control-Allow-Origin': '*' } });
}
function imgType(b: Uint8Array): string {
  if (b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff) return 'image/jpeg';
  if (b[0] === 0x89 && b[1] === 0x50 && b[2] === 0x4e && b[3] === 0x47) return 'image/png';
  if (b[0] === 0x52 && b[1] === 0x49 && b[2] === 0x46 && b[3] === 0x46 && b[8] === 0x57 && b[9] === 0x45 && b[10] === 0x42 && b[11] === 0x50) return 'image/webp';
  return '';
}

// ---------- tablica (publiczna, bez imion) ----------
async function board(sql: Sql, g: string): Promise<O> {
  const [gr] = await sql`select id, nazwa from qkolo.grupy where id = ${g}`;
  if (!gr) return { ok: 0, error: 'Nie ma takiej grupy.' };
  const { stan, wersja } = await live(sql, g);
  const [act] = await sql`select count(*)::int as n from qkolo.uczniowie where grupa = ${g} and aktywny and ostatnio > now() - interval '3 hours'`;
  const out: O = { ok: 1, v: wersja, grupa: gr.id, nazwa: gr.nazwa, tryb: stan.tryb || 'brak', otwarte: !!stan.otwarte, wyniki: !!stan.wyniki, aktywni: act.n };
  if (stan.tryb === 'pytanie' && stan.zadanie) {
    const [z] = await sql`select z.* from qkolo.zadania z join qkolo.spotkania s on s.id = z.spotkanie where z.id = ${stan.zadanie} and s.grupa = ${g}`;
    if (z) {
      out.zadanie = pub(z);
      // ostatnia odpowiedź każdego ucznia od chwili zadania pytania
      const rows = await sql`select distinct on (kod) kod, dane from qkolo.zdarzenia where zadanie = ${z.id} and rodzaj = 'odp' and przyjeto >= ${stan.od || '1970-01-01'}
        order by kod, id desc`;
      const st: O = { n: rows.length };
      if (stan.wyniki && !stan.otwarte) {
        st.dobrze = rows.filter((r: O) => r.dane.ok === true).length;
        if (z.typ === 'wybor') { st.rozklad = z.opcje.map((_: string, i: number) => rows.filter((r: O) => r.dane.a === LIT[i]).length); st.klucz = z.klucz; }
      }
      out.stat = st;
    }
  }
  if (stan.tryb === 'praca' && stan.spotkanie) {
    const [s] = await sql`select id, nr, temat from qkolo.spotkania where id = ${stan.spotkanie} and grupa = ${g}`;
    if (s) {
      const zs = await sql`select id, tytul, poziom from qkolo.zadania where spotkanie = ${s.id} and not ukryte order by poz, id`;
      const ev = zs.length ? await sql`select zadanie, kod, rodzaj, dane from qkolo.zdarzenia where zadanie in ${sql(zs.map((z: O) => z.id))} order by id` : [];
      const done: O = {}, help: O = {};
      for (const e of ev) {
        const k = e.zadanie + '|' + e.kod;
        if (e.rodzaj === 'gotowe') done[k] = 1;
        if (e.rodzaj === 'pomoc') help[k] = e.dane.on ? 1 : 0;
      }
      out.spotkanie = { nr: s.nr, temat: s.temat };
      out.zadania = zs.map((z: O) => ({ tytul: z.tytul, poziom: z.poziom,
        gotowe: Object.keys(done).filter((k) => k.startsWith(z.id + '|')).length,
        pomoc: Object.keys(help).filter((k) => k.startsWith(z.id + '|') && help[k]).length }));
    }
  }
  return out;
}

// ---------- panel (właściciel) ----------
async function owner(sql: Sql, d: O): Promise<string | null> {
  const [t] = await sql`select pin_hash from wspolne.prowadzacy where login = '' and rola = 'owner'`;
  if (!t || !t.pin_hash) return 'Nie ustawiono PIN-u właściciela (panel Q Matury).';
  const r = await probaPin(sql, { mod: 'qk_pin', ip: String(d._ip), dev: d.dev, pin: String(d.pin ?? '').trim(), konta: [{ konto: '', h: t.pin_hash }] });
  return r === 'limit' ? ZA_DUZO : r ? null : 'pin';
}

async function adminLoad(sql: Sql): Promise<O> {
  await cleanup(sql);
  const groups = await sql`select id, nazwa, wygasa::text as wygasa, wejscie from qkolo.grupy order by poz, id`;
  const st = await sql.unsafe(`select ${UCOLS} from qkolo.uczniowie u join qkolo.grupy g on g.id = u.grupa order by u.grupa, u.utworzono, u.kod`);
  const sp = await sql`select id, grupa, nr, dzien::text as dzien, temat, opis, otwarte, to_char(godz_od, 'HH24:MI') as od, to_char(godz_do, 'HH24:MI') as "do", miejsce, uwagi
    from qkolo.spotkania order by grupa, nr, id`;
  const zs = await sql`select id, spotkanie, poz, tytul, tresc, typ, opcje, klucz, wskazowki, rozwiazanie, rozw_widoczne, rozw_na_zadanie, ukryte, poziom from qkolo.zadania order by poz, id`;
  const pr = await sql`select p.id, p.spotkanie, p.nazwa, p.widoczne_do, p.dodano, (select count(*)::int from qkolo.slajdy x where x.prezentacja = p.id) as n
    from qkolo.prezentacje p order by p.poz, p.id`;
  const wk = await sql`select id, spotkanie, tytul, widoczny, zmiana, length(tresc)::int as dl from qkolo.wyklady order by poz, id`;
  const lv = await sql`select grupa, stan, wersja from qkolo.zajecia`;
  const te = await sql`select t.id, t.spotkanie, t.nazwa, t.maks, t.n, t.pary, t.widoczne, count(w.kod)::int as ile, coalesce(avg(w.pkt), 0)::float as sr
    from qkolo.testy t left join qkolo.wyniki w on w.test = t.id group by t.id order by t.id`;
  const og = await sql`select id, grupa, tresc, wygasa::text as wygasa, dodano from qkolo.ogloszenia order by dodano desc, id desc limit 200`;
  return { ok: 1, today: today(), przechowywanie: await retention(sql),
    ogloszenia: og.map((o: O) => ({ id: Number(o.id), grupa: o.grupa, tresc: o.tresc, wygasa: o.wygasa || '', dodano: stamp(o.dodano),
      aktywne: !o.wygasa || o.wygasa >= today() })),
    groups: groups.map((g: O) => ({ ...g, live: (lv.find((l: O) => l.grupa === g.id) || { stan: {} }).stan })),
    students: st.map((u: O) => ({ code: u.kod, name: u.imie, group: u.grupa, wygasa: u.wygasa || '', koniec: u.koniec || '', on: u.aktywny, last: stamp(u.ostatnio), pin: u.pin_od ? stamp(u.pin_od) : '' })),
    meetings: sp.map((s: O) => ({ id: Number(s.id), grupa: s.grupa, nr: s.nr, dzien: s.dzien || '', temat: s.temat, opis: s.opis, otwarte: s.otwarte,
      od: s.od || '', do: s.do || '', miejsce: s.miejsce, uwagi: s.uwagi,
      tasks: zs.filter((z: O) => Number(z.spotkanie) === Number(s.id)).map((z: O) => ({ id: Number(z.id), tytul: z.tytul, tresc: z.tresc, typ: z.typ, opcje: z.opcje,
        klucz: z.klucz, wskazowki: z.wskazowki, rozwiazanie: z.rozwiazanie, rozw: z.rozw_widoczne, rz: z.rozw_na_zadanie, ukryte: z.ukryte, poziom: z.poziom })),
      slides: pr.filter((p: O) => Number(p.spotkanie) === Number(s.id)).map((p: O) => ({ id: Number(p.id), nazwa: p.nazwa, n: p.n, widoczne: p.widoczne_do, dodano: stamp(p.dodano) })),
      wyklady: wk.filter((w: O) => Number(w.spotkanie) === Number(s.id)).map((w: O) => ({ id: Number(w.id), tytul: w.tytul, widoczny: w.widoczny, dl: w.dl, zmiana: stamp(w.zmiana) })),
      testy: te.filter((t: O) => Number(t.spotkanie) === Number(s.id)).map((t: O) => ({ id: Number(t.id), nazwa: t.nazwa, maks: Number(t.maks), n: t.n, pary: t.pary, widoczne: t.widoczne, ile: t.ile, sr: Math.round(t.sr * 10) / 10 })) })) };
}

async function meetingGroup(sql: Sql, id: unknown): Promise<string | null> {
  const [s] = await sql`select grupa from qkolo.spotkania where id = ${int(id)}`; return s ? s.grupa : null;
}
async function taskGroup(sql: Sql, id: unknown): Promise<O | null> {
  const [z] = await sql`select z.id, z.spotkanie, s.grupa from qkolo.zadania z join qkolo.spotkania s on s.id = z.spotkanie where z.id = ${int(id)}`; return z || null;
}
function taskFields(d: O): O | string {
  const typ = TYPY.includes(d.typ) ? d.typ : 'otwarte';
  const opcje = (Array.isArray(d.opcje) ? d.opcje : []).map((o: unknown) => text(o, 2000).trim()).filter(Boolean).slice(0, 8);
  const wsk = (Array.isArray(d.wskazowki) ? d.wskazowki : []).map((o: unknown) => text(o, 5000).trim()).filter(Boolean).slice(0, 10);
  let klucz = clean(d.klucz, 200);
  if (!text(d.tresc, 1).trim() && !String(d.tresc ?? '').trim()) return 'Zadanie musi mieć treść.';
  if (typ === 'wybor') {
    if (opcje.length < 2) return 'Zadanie wyboru potrzebuje co najmniej dwóch odpowiedzi.';
    klucz = klucz.toUpperCase();
    if (!/^[A-H]$/.test(klucz) || LIT.indexOf(klucz) >= opcje.length) return 'Wskaż poprawną odpowiedź literą jednej z opcji.';
  }
  if (typ === 'liczba' && !klucz) return 'Podaj poprawną odpowiedź (kilka możliwych oddziel średnikiem).';
  return { typ, opcje: typ === 'wybor' ? opcje : [], klucz: typ === 'otwarte' ? '' : klucz, wskazowki: wsk, tytul: clean(d.tytul, 200), tresc: text(d.tresc, 20000),
    rozwiazanie: text(d.rozwiazanie, 40000), poziom: Math.min(3, Math.max(1, int(d.poziom) || 1)) };
}

// ---------- wyniki testów ----------
// Dopasowanie wiersza wyniku do ucznia grupy po imieniu i nazwisku (bez wielkości liter i polskich znaków);
// Q Test w testach kółka tworzy „numer albumu” z imienia i nazwiska tak samo (albZImienia w test/index.html).
const PLM: O = { 'ą': 'a', 'ć': 'c', 'ę': 'e', 'ł': 'l', 'ń': 'n', 'ó': 'o', 'ś': 's', 'ź': 'z', 'ż': 'z' };
const nkey = (s: unknown) => String(s ?? '').toLowerCase().replace(/[ąćęłńóśźż]/g, (c) => PLM[c]).toUpperCase().replace(/[^A-Z0-9]/g, '');
async function testImport(sql: Sql, d: O): Promise<O> {
  const sid = int(d.spotkanie), grupa = await meetingGroup(sql, sid); if (!grupa) return { ok: 0, error: 'Wybierz spotkanie.' };
  const nazwa = clean(d.nazwa, 120) || 'Test';
  let rows: O[] = [];
  if (d.skrot) {   // wprost z bazy Q Testu: zakończone próby bieżącego terminu
    const sk = String(d.skrot).toLowerCase().replace(/[^a-z0-9]/g, '').slice(0, 20);
    const [t] = await sql`select sesja from qtest.testy where skrot = ${sk}`; if (!t) return { ok: 0, error: 'W Q Teście nie ma testu „' + sk + '”.' };
    const pr = await sql`select alb, imie, pts, max, pos from qtest.proby where test = ${sk} and sesja = ${t.sesja} and stan = 'done' order by imie`;
    rows = pr.map((r: O) => ({ alb: r.alb, name: r.imie, pkt: Number(r.pts), maks: Number(r.max), p: (r.pos || []).map((x: O) => x.got === undefined || x.got === null ? null : Number(x.got)) }));
  } else if (Array.isArray(d.rows)) {
    rows = d.rows.slice(0, 500).map((r: O) => ({ alb: clean(r.alb, 40), name: clean(r.name, 80), pkt: Number(r.pkt) || 0, maks: Number(r.maks) || 0,
      p: (Array.isArray(r.p) ? r.p : []).slice(0, 200).map((x: unknown) => x === null || x === '' || x === undefined ? null : Number(x)) }));
  }
  if (!rows.length) return { ok: 0, error: 'Brak wyników do wczytania.' };
  const us = await sql`select kod, imie from qkolo.uczniowie where grupa = ${grupa}`;
  const byName: O = {}; us.forEach((u: O) => { byName[nkey(u.imie)] = u.kod; });
  const przyp: O = d.przypisz && typeof d.przypisz === 'object' ? d.przypisz : {};
  const ok: O[] = [], miss: O[] = [];
  for (const r of rows) {
    const k = nkey(r.alb) || nkey(r.name), kod = przyp[k] && us.some((u: O) => u.kod === przyp[k]) ? przyp[k] : byName[nkey(r.name)] || byName[nkey(r.alb)];
    if (przyp[k] === '-') continue;
    (kod ? ok : miss).push({ ...r, k, kod });
  }
  const n = Math.max(0, ...rows.map((r: O) => r.p.length)), maks = Math.max(0, ...rows.map((r: O) => r.maks));
  const id = await sql.begin(async (tx: Sql) => {
    const [t] = await tx`insert into qkolo.testy (spotkanie, nazwa, maks, n, pary) values (${sid}, ${nazwa}, ${maks}, ${n}, ${d.pary !== false})
      on conflict (spotkanie, nazwa) do update set maks = excluded.maks, n = excluded.n, pary = excluded.pary returning id`;
    for (const r of ok) await tx`insert into qkolo.wyniki (test, kod, pkt, poz) values (${t.id}, ${r.kod}, ${r.pkt}, ${tx.json(r.p)})
      on conflict (test, kod) do update set pkt = excluded.pkt, poz = excluded.poz`;
    return Number(t.id);
  });
  await bumpV(sql, grupa);
  return { ok: 1, id, n: ok.length, miss: miss.map((r: O) => ({ k: r.k, name: r.name, pkt: r.pkt })) };
}

async function admin(sql: Sql, d: O): Promise<O> {
  const e = await owner(sql, d); if (e) return { ok: 0, error: e };
  const op = String(d.op || '');
  if (op === 'load') return await adminLoad(sql);
  if (op === 'podglad') {
    const [g] = await sql`select id, nazwa, wygasa::text as wygasa from qkolo.grupy where id = ${ckey(d.grupa).slice(0, 8)}`;
    if (!g) return { ok: 0, error: 'Nie ma takiej grupy.' };
    const s = d.s && typeof d.s === 'object' ? d.s : {};
    if (!['login', 'stan', 'odp', 'wsk', 'gotowe', 'pomoc', 'rozw', 'slajdy', 'wyklad'].includes(String(s.type))) return { ok: 0, error: 'unknown type' };
    const r = await student(sql, s, { kod: '', grupa: g.id, imie: 'Widok ucznia', gnazwa: g.nazwa, koniec: g.wygasa || '', aktywny: true });
    return s.type === 'login' || s.type === 'stan' ? { ...r, podglad: 1 } : r;
  }

  if (op === 'group') {
    const id = ckey(d.id).slice(0, 8); if (!id) return { ok: 0, error: 'Podaj skrót grupy (litery i cyfry, np. SP).' };
    await sql`insert into qkolo.grupy (id, nazwa, wygasa, poz) values (${id}, ${clean(d.nazwa, 120)}, ${dateOr(d.wygasa)}, ${int(d.poz)})
      on conflict (id) do update set nazwa = excluded.nazwa, wygasa = excluded.wygasa`;
    const [g] = await sql`select wejscie from qkolo.grupy where id = ${id}`;
    if (!g.wejscie || d.wejscie === 'nowy') await sql`update qkolo.grupy set wejscie = ${ckey(newCode())} where id = ${id}`;
    return { ok: 1 };
  }
  if (op === 'delGroup') {
    const [n] = await sql`select count(*)::int as n from qkolo.uczniowie where grupa = ${String(d.id)}`;
    if (n.n) return { ok: 0, error: 'Grupa ma uczniów. Najpierw usuń albo przenieś uczniów.' };
    await sql`delete from qkolo.grupy where id = ${String(d.id)}`; return { ok: 1 };
  }
  if (op === 'settings') {
    const n = int(d.przechowywanie); if (n < 0 || n > 730) return { ok: 0, error: 'Okres przechowywania: od 0 do 730 dni.' };
    await sql`insert into wspolne.ustawienia (modul, klucz, wartosc) values (${M}, 'przechowywanie', ${sql.json(n)})
      on conflict (modul, klucz) do update set wartosc = excluded.wartosc`;
    return { ok: 1 };
  }

  // uczniowie
  if (op === 'addStudents') {
    const [g] = await sql`select id from qkolo.grupy where id = ${String(d.grupa)}`; if (!g) return { ok: 0, error: 'Wybierz grupę.' };
    const names = (Array.isArray(d.names) ? d.names : []).map((n: unknown) => clean(n, 80)).filter(Boolean);
    if (!names.length) return { ok: 0, error: 'Wpisz co najmniej jedno imię.' };
    if (names.length > 100) return { ok: 0, error: 'Najwyżej 100 osób naraz.' };
    const out: O[] = [];
    await sql.begin(async (tx: Sql) => {
      for (const nm of names) {
        for (let i = 0; i < 20; i++) {
          const kod = newCode();
          const r = await tx`insert into qkolo.uczniowie (kod, klucz, imie, grupa, wygasa) values (${kod}, ${ckey(kod)}, ${nm}, ${g.id}, ${dateOr(d.wygasa)})
            on conflict do nothing returning kod`;
          if (r.length) { out.push({ code: kod, name: nm }); break; }
        }
      }
      await log(tx, M, '', 'dodanie uczniów', `${g.id}: ${out.length}`);
    });
    return { ok: 1, added: out };
  }
  if (op === 'setStudent') {
    const [u] = await sql`select kod from qkolo.uczniowie where klucz = ${ckey(d.code)}`; if (!u) return { ok: 0, error: 'Nie ma takiego ucznia.' };
    if (d.name !== undefined) { const nm = clean(d.name, 80); if (!nm) return { ok: 0, error: 'Imię nie może być puste.' }; await sql`update qkolo.uczniowie set imie = ${nm} where kod = ${u.kod}`; }
    if (d.group !== undefined) {
      const [g] = await sql`select id from qkolo.grupy where id = ${String(d.group)}`; if (!g) return { ok: 0, error: 'Nie ma takiej grupy.' };
      await sql`update qkolo.uczniowie set grupa = ${g.id} where kod = ${u.kod}`;
    }
    if (d.wygasa !== undefined) await sql`update qkolo.uczniowie set wygasa = ${dateOr(d.wygasa)} where kod = ${u.kod}`;
    if (d.on !== undefined) await sql`update qkolo.uczniowie set aktywny = ${!!d.on} where kod = ${u.kod}`;
    if (d.resetPin) await sql`update qkolo.uczniowie set pin_hash = null, pin_od = null where kod = ${u.kod}`;
    await log(sql, M, '', 'zmiana ucznia', u.kod);
    return { ok: 1 };
  }
  if (op === 'delStudent') {
    const r = await sql`delete from qkolo.uczniowie where klucz = ${ckey(d.code)} returning kod`;
    if (!r.length) return { ok: 0, error: 'Nie ma takiego ucznia.' };
    await log(sql, M, '', 'usunięcie ucznia', r[0].kod); return { ok: 1 };
  }
  if (op === 'exportStudent') {
    const [u] = await sql.unsafe(`select ${UCOLS} from qkolo.uczniowie u join qkolo.grupy g on g.id = u.grupa where u.klucz = $1`, [ckey(d.code)]);
    if (!u) return { ok: 0, error: 'Nie ma takiego ucznia.' };
    const ev = await sql`select e.przyjeto, e.rodzaj, e.dane, z.tytul from qkolo.zdarzenia e join qkolo.zadania z on z.id = e.zadanie where e.kod = ${u.kod} order by e.id`;
    const wt = await sql`select t.nazwa, w.pkt, t.maks, w.poz from qkolo.wyniki w join qkolo.testy t on t.id = w.test where w.kod = ${u.kod}`;
    const ak = await sql`select dzien::text as dzien, godz from qkolo.aktywnosc where kod = ${u.kod} order by dzien, godz`;
    const ob = await sql`select s.nr, o.obecny from qkolo.obecnosc o join qkolo.spotkania s on s.id = o.spotkanie where o.kod = ${u.kod} order by s.nr`;
    await log(sql, M, '', 'eksport danych ucznia', u.kod);
    return { ok: 1, data: { kod: u.kod, imie: u.imie, grupa: u.grupa, wygasa: u.koniec || '', utworzono: stamp(u.utworzono), ostatnio: stamp(u.ostatnio),
      zdarzenia: ev.map((x: O) => ({ kiedy: stamp(x.przyjeto), rodzaj: x.rodzaj, zadanie: x.tytul, dane: x.dane })),
      wyniki: wt.map((x: O) => ({ test: x.nazwa, pkt: Number(x.pkt), maks: Number(x.maks), pozycje: x.poz })),
      aktywnosc: ak.map((x: O) => ({ dzien: x.dzien, godzina: x.godz })), obecnosc: ob.map((x: O) => ({ spotkanie: x.nr, obecny: x.obecny })) } };
  }

  // spotkania i zadania
  if (op === 'meeting') {
    const f: O = { nr: int(d.nr), dzien: dateOr(d.dzien), temat: clean(d.temat, 200), opis: text(d.opis, 4000), otwarte: !!d.otwarte };
    // pola kalendarza zmieniają się tylko wtedy, gdy przyszły w żądaniu (przełącznik widoczności ich nie wysyła)
    if (d.od !== undefined) f.godz_od = timeOr(d.od);
    if (d.do !== undefined) f.godz_do = timeOr(d.do);
    if (d.miejsce !== undefined) f.miejsce = clean(d.miejsce, 200);
    if (d.uwagi !== undefined) f.uwagi = text(d.uwagi, 1000).trim();
    if (f.godz_od && f.godz_do && f.godz_do <= f.godz_od) return { ok: 0, error: 'Godzina końca musi być późniejsza niż początku.' };
    let grupa: string | null;
    if (d.id) {
      grupa = await meetingGroup(sql, d.id); if (!grupa) return { ok: 0, error: 'Nie ma takiego spotkania.' };
      await sql`update qkolo.spotkania set ${sql(f)} where id = ${int(d.id)}`;
    } else {
      const [g] = await sql`select id from qkolo.grupy where id = ${String(d.grupa)}`; if (!g) return { ok: 0, error: 'Wybierz grupę.' };
      grupa = g.id;
      const [r] = await sql`insert into qkolo.spotkania ${sql({ ...f, grupa })} returning id`; d.id = r.id;
    }
    await bumpV(sql, grupa!); return { ok: 1, id: Number(d.id) };
  }
  if (op === 'ogloszenie') {   // ogłoszenie dla jednej lub kilku grup
    const tresc = text(d.tresc, 2000).trim(); if (!tresc) return { ok: 0, error: 'Wpisz treść ogłoszenia.' };
    const gs = (Array.isArray(d.grupy) ? d.grupy : [d.grupa]).map((g: unknown) => String(g ?? ''));
    const ok = gs.length ? await sql`select id from qkolo.grupy where id in ${sql(gs)}` : [];
    if (!ok.length) return { ok: 0, error: 'Wybierz grupę.' };
    const wyg = dateOr(d.wygasa);
    if (wyg && wyg < today()) return { ok: 0, error: 'Data „widoczne do” już minęła.' };
    for (const g of ok) { await sql`insert into qkolo.ogloszenia (grupa, tresc, wygasa) values (${g.id}, ${tresc}, ${wyg})`; await bumpV(sql, g.id); }
    return { ok: 1, n: ok.length };
  }
  if (op === 'delOgloszenie') {
    const r = await sql`delete from qkolo.ogloszenia where id = ${int(d.id)} returning grupa`;
    if (!r.length) return { ok: 0, error: 'Nie ma takiego ogłoszenia.' };
    await bumpV(sql, r[0].grupa); return { ok: 1 };
  }
  if (op === 'testImport') return await testImport(sql, d);
  if (op === 'testRows') {   // karty wyników uczniów do podglądu w panelu
    const rs = await sql`select u.imie, w.pkt, w.poz, t.maks, t.pary, t.nazwa from qkolo.wyniki w join qkolo.uczniowie u on u.kod = w.kod join qkolo.testy t on t.id = w.test
      where w.test = ${int(d.id)} order by u.imie`;
    return { ok: 1, rows: rs.map((r: O) => ({ name: r.imie, nazwa: r.nazwa, pkt: Number(r.pkt), maks: Number(r.maks), pary: r.pary, poz: r.poz })) };
  }
  if (op === 'testShow' || op === 'testDel') {
    const [t] = await sql`select t.id, s.grupa from qkolo.testy t join qkolo.spotkania s on s.id = t.spotkanie where t.id = ${int(d.id)}`;
    if (!t) return { ok: 0, error: 'Nie ma takiego testu.' };
    if (op === 'testDel') await sql`delete from qkolo.testy where id = ${t.id}`;
    else await sql`update qkolo.testy set widoczne = ${!!d.on} where id = ${t.id}`;
    await bumpV(sql, t.grupa); return { ok: 1 };
  }
  if (op === 'delMeeting') {
    const grupa = await meetingGroup(sql, d.id); if (!grupa) return { ok: 0, error: 'Nie ma takiego spotkania.' };
    await sql`delete from qkolo.spotkania where id = ${int(d.id)}`; await bumpV(sql, grupa); return { ok: 1 };
  }
  if (op === 'task') {
    const f = taskFields(d); if (typeof f === 'string') return { ok: 0, error: f };
    if (d.id) {
      const z = await taskGroup(sql, d.id); if (!z) return { ok: 0, error: 'Nie ma takiego zadania.' };
      await sql`update qkolo.zadania set ${sql({ ...f, zmiana: new Date() })} where id = ${z.id}`;
      await bumpV(sql, z.grupa); return { ok: 1, id: Number(z.id) };
    }
    const grupa = await meetingGroup(sql, d.spotkanie); if (!grupa) return { ok: 0, error: 'Wybierz spotkanie.' };
    const [p] = await sql`select coalesce(max(poz), 0) + 1 as p from qkolo.zadania where spotkanie = ${int(d.spotkanie)}`;
    const [r] = await sql`insert into qkolo.zadania ${sql({ ...f, spotkanie: int(d.spotkanie), poz: Number(p.p), ukryte: true })} returning id`;
    await bumpV(sql, grupa); return { ok: 1, id: Number(r.id) };
  }
  if (op === 'delTask') {
    const z = await taskGroup(sql, d.id); if (!z) return { ok: 0, error: 'Nie ma takiego zadania.' };
    await sql`delete from qkolo.zadania where id = ${z.id}`; await bumpV(sql, z.grupa); return { ok: 1 };
  }
  if (op === 'moveTask') {
    const z = await taskGroup(sql, d.id); if (!z) return { ok: 0, error: 'Nie ma takiego zadania.' };
    const list = await sql`select id from qkolo.zadania where spotkanie = ${z.spotkanie} order by poz, id`;
    const ids = list.map((r: O) => Number(r.id)), i = ids.indexOf(Number(z.id)), j = i + (int(d.dir) < 0 ? -1 : 1);
    if (j < 0 || j >= ids.length) return { ok: 1 };
    [ids[i], ids[j]] = [ids[j], ids[i]];
    await sql.begin(async (tx: Sql) => { for (let k = 0; k < ids.length; k++) await tx`update qkolo.zadania set poz = ${k + 1} where id = ${ids[k]}`; });
    await bumpV(sql, z.grupa); return { ok: 1 };
  }
  if (op === 'import') {
    const grupa = await meetingGroup(sql, d.spotkanie); if (!grupa) return { ok: 0, error: 'Wybierz spotkanie.' };
    const { tasks, errors } = parseTasks(String(d.text ?? ''));
    if (errors.length) return { ok: 0, error: 'Plik ma błędy – nic nie zapisałem.', errors: errors.slice(0, 30) };
    const sid = int(d.spotkanie);
    await sql.begin(async (tx: Sql) => {
      if (d.mode === 'replace') await tx`delete from qkolo.zadania where spotkanie = ${sid}`;
      const [p] = await tx`select coalesce(max(poz), 0) as p from qkolo.zadania where spotkanie = ${sid}`;
      let poz = Number(p.p);
      for (const t of tasks) {
        await tx`insert into qkolo.zadania (spotkanie, poz, tytul, tresc, typ, opcje, klucz, wskazowki, rozwiazanie, poziom, ukryte)
          values (${sid}, ${++poz}, ${t.tytul}, ${t.tresc}, ${t.typ}, ${tx.array(t.opcje)}::text[], ${t.klucz}, ${tx.array(t.wskazowki)}::text[], ${t.rozwiazanie}, ${t.poziom}, true)`;
      }
    });
    await bumpV(sql, grupa); return { ok: 1, n: tasks.length };
  }
  if (op === 'reveal') {
    if (d.spotkanie) {
      const grupa = await meetingGroup(sql, d.spotkanie); if (!grupa) return { ok: 0, error: 'Nie ma takiego spotkania.' };
      await sql`update qkolo.zadania set rozw_widoczne = ${d.on === true}, rozw_na_zadanie = ${d.on === 'z'} where spotkanie = ${int(d.spotkanie)} and rozwiazanie <> ''`;
      await bumpV(sql, grupa); return { ok: 1 };
    }
    const z = await taskGroup(sql, d.id); if (!z) return { ok: 0, error: 'Nie ma takiego zadania.' };
    await sql`update qkolo.zadania set rozw_widoczne = ${d.on === true}, rozw_na_zadanie = ${d.on === 'z'} where id = ${z.id}`; await bumpV(sql, z.grupa); return { ok: 1 };
  }

  if (op === 'hide') {
    if (d.spotkanie) {
      const grupa = await meetingGroup(sql, d.spotkanie); if (!grupa) return { ok: 0, error: 'Nie ma takiego spotkania.' };
      await sql`update qkolo.zadania set ukryte = ${!!d.on} where spotkanie = ${int(d.spotkanie)}`; await bumpV(sql, grupa); return { ok: 1 };
    }
    const z = await taskGroup(sql, d.id); if (!z) return { ok: 0, error: 'Nie ma takiego zadania.' };
    await sql`update qkolo.zadania set ukryte = ${!!d.on} where id = ${z.id}`; await bumpV(sql, z.grupa); return { ok: 1 };
  }

  // zajęcia na żywo
  if (op === 'live') {
    const [g] = await sql`select id from qkolo.grupy where id = ${String(d.grupa)}`; if (!g) return { ok: 0, error: 'Wybierz grupę.' };
    const { stan } = await live(sql, g.id);
    const tryb = ['brak', 'pytanie', 'praca'].includes(d.tryb) ? d.tryb : 'brak';
    const n: O = { tryb };
    if (tryb === 'pytanie') {
      const z = await taskGroup(sql, d.zadanie); if (!z || z.grupa !== g.id) return { ok: 0, error: 'Wybierz zadanie tej grupy.' };
      const same = Number(stan.zadanie) === Number(z.id) && stan.tryb === 'pytanie';
      n.zadanie = Number(z.id); n.spotkanie = Number(z.spotkanie);
      n.otwarte = d.otwarte === undefined ? true : !!d.otwarte;
      n.wyniki = !!d.wyniki;
      n.od = same && !d.odNowa ? stan.od : new Date().toISOString();
    }
    if (tryb === 'praca') {
      const grupa = await meetingGroup(sql, d.spotkanie); if (grupa !== g.id) return { ok: 0, error: 'Wybierz spotkanie tej grupy.' };
      n.spotkanie = int(d.spotkanie);
      await sql`update qkolo.spotkania set otwarte = true where id = ${n.spotkanie}`;
      // praca własna odsłania zadania spotkania (nowe zadania są ukryte do tej chwili); zostają potem dostępne, np. w domu
      if (!d.zostawUkryte) await sql`update qkolo.zadania set ukryte = false where spotkanie = ${n.spotkanie}`;
    }
    await sql`insert into qkolo.zajecia (grupa, stan, wersja) values (${g.id}, ${sql.json(n)}, 1)
      on conflict (grupa) do update set stan = excluded.stan, wersja = qkolo.zajecia.wersja + 1, zmiana = now()`;
    return { ok: 1, live: n };
  }
  if (op === 'postepy') {
    const [g] = await sql`select id from qkolo.grupy where id = ${String(d.grupa)}`; if (!g) return { ok: 0, error: 'Wybierz grupę.' };
    const sid = int(d.spotkanie);
    const zs = await sql`select z.id, z.tytul, z.typ, z.wskazowki, z.klucz, coalesce(s.dzien::text, '') as dzien from qkolo.zadania z join qkolo.spotkania s on s.id = z.spotkanie
      where s.id = ${sid} and s.grupa = ${g.id} order by z.poz, z.id`;
    const us = await sql`select kod, imie, ostatnio from qkolo.uczniowie where grupa = ${g.id} and aktywny order by imie, kod`;
    const ev = zs.length ? await sql`select kod, zadanie, rodzaj, dane, przyjeto, ((przyjeto at time zone 'Europe/Warsaw')::date)::text as dz
      from qkolo.zdarzenia where zadanie in ${sql(zs.map((z: O) => z.id))} order by id` : [];
    const cell: O = {}, evs: O = {};
    for (const e of ev) {
      const k = e.kod + '|' + e.zadanie, c = cell[k] || (cell[k] = { a: '', ok: null, n: 0, h: 0, done: false, help: false });
      if (e.rodzaj === 'odp') { c.a = e.dane.a; c.ok = e.dane.ok; c.n++; }
      if (e.rodzaj === 'wsk') c.h = Math.max(c.h, int(e.dane.n));
      if (e.rodzaj === 'gotowe') c.done = true;
      if (e.rodzaj === 'pomoc') c.help = !!e.dane.on;
      c.t = stamp(e.przyjeto); (evs[k] || (evs[k] = [])).push(e);
    }
    for (const z of zs) for (const u of us) { const k = u.kod + '|' + z.id; if (cell[k]) cell[k].j = jak(evs[k], z.typ, z.dzien); }
    await log(sql, M, '', 'podgląd postępów', `${g.id} / ${sid}`);
    return { ok: 1, tasks: zs.map((z: O) => ({ id: Number(z.id), tytul: z.tytul, typ: z.typ, nw: z.wskazowki.length, klucz: z.klucz })),
      students: us.map((u: O) => ({ code: u.kod, name: u.imie, last: stamp(u.ostatnio), cells: zs.map((z: O) => cell[u.kod + '|' + z.id] || null) })) };
  }

  // zestawienie do ewaluacji: uczeń × spotkanie (liczby zadań według sposobu rozwiązania); eksport CSV robi przeglądarka
  if (op === 'ruch') {   // anonimowy ruch: wejścia na dzień i godzinę, bez uczniów
    const dni = Math.min(400, Math.max(1, int(d.dni) || 28));
    const rs = await sql`select grupa, dzien::text as dzien, godz, wejscia from qkolo.ruch
      where dzien > ${today()}::date - ${dni}::int ${d.grupa ? sql`and grupa = ${String(d.grupa)}` : sql``} order by dzien, godz`;
    return { ok: 1, today: today(), dni, rows: rs.map((r: O) => ({ grupa: r.grupa, dzien: r.dzien, godz: r.godz, n: r.wejscia })) };
  }
  if (op === 'obecnosc') {
    const s = await meetingRow(sql, d.spotkanie); if (!s) return { ok: 0, error: 'Nie ma takiego spotkania.' };
    const rows = await obecnosc(sql, s);
    await log(sql, M, '', 'lista obecności', s.grupa + ' ' + s.nr);
    return { ok: 1, spotkanie: { id: Number(s.id), nr: s.nr, temat: s.temat, dzien: s.dzien || '', od: s.od || '', do: s.do || '' }, rows };
  }
  if (op === 'obecnoscSet') {
    const s = await meetingRow(sql, d.spotkanie); if (!s) return { ok: 0, error: 'Nie ma takiego spotkania.' };
    const [u] = await sql`select kod from qkolo.uczniowie where kod = ${String(d.code)} and grupa = ${s.grupa}`; if (!u) return { ok: 0, error: 'Nie ma takiego ucznia w grupie.' };
    if (d.obecny === null || d.obecny === undefined) await sql`delete from qkolo.obecnosc where spotkanie = ${s.id} and kod = ${u.kod}`;
    else await sql`insert into qkolo.obecnosc (spotkanie, kod, obecny) values (${s.id}, ${u.kod}, ${!!d.obecny}) on conflict (spotkanie, kod) do update set obecny = excluded.obecny`;
    return { ok: 1 };
  }
  if (op === 'frekwencja') {   // obecni na kolejnych spotkaniach grupy (do dziś)
    const sp = await sql`select id from qkolo.spotkania where grupa = ${String(d.grupa)} and dzien is not null and dzien <= ${today()}::date order by dzien, nr`;
    const out: O[] = [];
    for (const x of sp) {
      const s = (await meetingRow(sql, x.id))!; const rows = await obecnosc(sql, s);
      out.push({ id: Number(s.id), nr: s.nr, temat: s.temat, dzien: s.dzien, obecni: rows.filter((r: O) => r.obecny).length, wszyscy: rows.length });
    }
    return { ok: 1, meetings: out };
  }
  if (op === 'zestawienie') {
    const [g] = await sql`select id from qkolo.grupy where id = ${String(d.grupa)}`; if (!g) return { ok: 0, error: 'Wybierz grupę.' };
    const sp = await sql`select id, nr, temat, coalesce(dzien::text, '') as dzien from qkolo.spotkania where grupa = ${g.id} order by nr, id`;
    const zs = sp.length ? await sql`select id, spotkanie, typ from qkolo.zadania where spotkanie in ${sql(sp.map((s: O) => s.id))} and not ukryte` : [];
    const us = await sql`select kod, imie from qkolo.uczniowie where grupa = ${g.id} order by imie, kod`;
    const ev = zs.length ? await sql`select kod, zadanie, rodzaj, dane, ((przyjeto at time zone 'Europe/Warsaw')::date)::text as dz
      from qkolo.zdarzenia where zadanie in ${sql(zs.map((z: O) => z.id))} order by id` : [];
    const evs: O = {}; for (const e of ev) (evs[e.kod + '|' + e.zadanie] || (evs[e.kod + '|' + e.zadanie] = [])).push(e);
    const rows: O[] = [];
    for (const u of us) for (const s of sp) {
      const mz = zs.filter((z: O) => Number(z.spotkanie) === Number(s.id)); if (!mz.length) continue;
      const r: O = { name: u.imie, nr: s.nr, temat: s.temat, dzien: s.dzien, zadan: mz.length, sam: 0, wsk: 0, rozw: 0, nie: 0, dom: 0, otw: 0 };
      for (const z of mz) {
        const e = evs[u.kod + '|' + z.id]; if (!e) continue;
        const j = jak(e, z.typ, s.dzien);
        if (j.s) { r[j.s]++; if (j.w === 'dom') r.dom++; } else r.nie++;
        if (j.r) r.otw++;
      }
      rows.push(r);
    }
    await log(sql, M, '', 'zestawienie postępów', g.id);
    return { ok: 1, rows };
  }

  // slajdy: PDF zamienia na obrazy przeglądarka prowadzącego; serwer przyjmuje po jednym obrazie
  if (op === 'prez') {
    const grupa = await meetingGroup(sql, d.spotkanie); if (!grupa) return { ok: 0, error: 'Wybierz spotkanie.' };
    const nazwa = clean(d.nazwa, 160) || 'Slajdy';
    const [p] = await sql`select coalesce(max(poz), 0) + 1 as p from qkolo.prezentacje where spotkanie = ${int(d.spotkanie)}`;
    const [r] = await sql`insert into qkolo.prezentacje (spotkanie, nazwa, poz) values (${int(d.spotkanie)}, ${nazwa}, ${Number(p.p)}) returning id`;
    return { ok: 1, id: Number(r.id) };
  }
  if (op === 'slajd') {
    const [p] = await sql`select p.id, s.grupa from qkolo.prezentacje p join qkolo.spotkania s on s.id = p.spotkanie where p.id = ${int(d.prezentacja)}`;
    if (!p) return { ok: 0, error: 'Nie ma takiej prezentacji.' };
    const nr = int(d.nr); if (nr < 1 || nr > MAXSLAJDOW) return { ok: 0, error: `Najwyżej ${MAXSLAJDOW} slajdów.` };
    let b: Uint8Array;
    try { b = Uint8Array.from(atob(String(d.b64 || '')), (c) => c.charCodeAt(0)); } catch { return { ok: 0, error: 'Nie udało się odczytać obrazu.' }; }
    if (!b.length || b.length > MAXSLAJD) return { ok: 0, error: 'Obraz slajdu jest pusty albo większy niż 4 MB.' };
    const typ = imgType(b); if (!typ) return { ok: 0, error: 'Slajd musi być obrazem WebP, JPEG albo PNG.' };
    await sql`insert into qkolo.slajdy (prezentacja, nr, typ, szer, wys, obraz) values (${p.id}, ${nr}, ${typ}, ${int(d.szer)}, ${int(d.wys)}, ${b})
      on conflict (prezentacja, nr) do update set typ = excluded.typ, szer = excluded.szer, wys = excluded.wys, obraz = excluded.obraz`;
    await bumpV(sql, p.grupa); return { ok: 1 };
  }
  if (op === 'prezSet') {
    const [p] = await sql`select p.id, s.grupa, (select count(*)::int from qkolo.slajdy x where x.prezentacja = p.id) as n
      from qkolo.prezentacje p join qkolo.spotkania s on s.id = p.spotkanie where p.id = ${int(d.id)}`;
    if (!p) return { ok: 0, error: 'Nie ma takiej prezentacji.' };
    if (d.nazwa !== undefined) await sql`update qkolo.prezentacje set nazwa = ${clean(d.nazwa, 160) || 'Slajdy'} where id = ${p.id}`;
    if (d.widoczne !== undefined) await sql`update qkolo.prezentacje set widoczne_do = ${Math.max(0, Math.min(p.n, int(d.widoczne)))} where id = ${p.id}`;
    await bumpV(sql, p.grupa); return { ok: 1 };
  }
  if (op === 'delPrez') {
    const [p] = await sql`delete from qkolo.prezentacje where id = ${int(d.id)} returning spotkanie`;
    if (!p) return { ok: 0, error: 'Nie ma takiej prezentacji.' };
    const grupa = await meetingGroup(sql, p.spotkanie); if (grupa) await bumpV(sql, grupa);
    return { ok: 1 };
  }
  // wykład do czytania (markdown z tex2wyklad.py); nowy wykład jest ukryty
  if (op === 'wyklad') {
    const f: O = {};
    if (d.tytul !== undefined) f.tytul = clean(d.tytul, 200) || 'Wykład';
    if (d.tresc !== undefined) {
      const t = String(d.tresc ?? '').replace(/\r\n?/g, '\n');
      if (!t.trim()) return { ok: 0, error: 'Plik wykładu jest pusty.' };
      if (t.length > MAXWYKLAD) return { ok: 0, error: 'Wykład jest większy niż 4 MB.' };
      f.tresc = t; f.zmiana = new Date();
    }
    if (d.widoczny !== undefined) f.widoczny = !!d.widoczny;
    if (d.id) {
      const [w] = await sql`select w.id, s.grupa from qkolo.wyklady w join qkolo.spotkania s on s.id = w.spotkanie where w.id = ${int(d.id)}`;
      if (!w) return { ok: 0, error: 'Nie ma takiego wykładu.' };
      if (Object.keys(f).length) await sql`update qkolo.wyklady set ${sql(f)} where id = ${w.id}`;
      await bumpV(sql, w.grupa); return { ok: 1, id: Number(w.id) };
    }
    const grupa = await meetingGroup(sql, d.spotkanie); if (!grupa) return { ok: 0, error: 'Wybierz spotkanie.' };
    if (f.tresc === undefined) return { ok: 0, error: 'Wybierz plik wykładu.' };
    const [p] = await sql`select coalesce(max(poz), 0) + 1 as p from qkolo.wyklady where spotkanie = ${int(d.spotkanie)}`;
    const [r] = await sql`insert into qkolo.wyklady ${sql({ tytul: 'Wykład', ...f, widoczny: !!f.widoczny, spotkanie: int(d.spotkanie), poz: Number(p.p) })} returning id`;
    await bumpV(sql, grupa); return { ok: 1, id: Number(r.id) };
  }
  if (op === 'wykladGet') {
    const [w] = await sql`select id, tytul, tresc, zmiana from qkolo.wyklady where id = ${int(d.id)}`;
    if (!w) return { ok: 0, error: 'Nie ma takiego wykładu.' };
    return { ok: 1, id: Number(w.id), tytul: w.tytul, tresc: w.tresc, z: new Date(w.zmiana).getTime() };
  }
  if (op === 'delWyklad') {
    const [w] = await sql`delete from qkolo.wyklady where id = ${int(d.id)} returning spotkanie`;
    if (!w) return { ok: 0, error: 'Nie ma takiego wykładu.' };
    const grupa = await meetingGroup(sql, w.spotkanie); if (grupa) await bumpV(sql, grupa);
    return { ok: 1 };
  }
  if (op === 'prezToken') {
    const [p] = await sql`select id, (select count(*)::int from qkolo.slajdy x where x.prezentacja = ${int(d.id)}) as n from qkolo.prezentacje where id = ${int(d.id)}`;
    if (!p) return { ok: 0, error: 'Nie ma takiej prezentacji.' };
    return { ok: 1, t: await slideToken(sql, p.id, true), n: p.n, z: p.n };
  }
  return { ok: 0, error: 'unknown op' };
}

// ---------- wejście ----------
export async function handle(req: Request, sql: Sql, _env: Env): Promise<Response> {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST', 'Access-Control-Allow-Headers': 'content-type' } });
  try {
    if (req.method === 'GET') {
      const p = new URL(req.url).searchParams, a = p.get('action');
      if (a === 'config') {
        const gs = await sql`select id, nazwa from qkolo.grupy order by poz, id`;
        return json({ ok: 1, title: 'Q Koło', groups: gs });
      }
      if (a === 'board') return json(await board(sql, ckey(p.get('g')).slice(0, 8)));
      if (a === 'slajd') return await slideGet(sql, String(p.get('t') || ''), int(p.get('n')));
      return json({ ok: 0, error: 'unknown action' });
    }
    const body = await req.text();
    if (body.length > 25e6) return json({ ok: 0, error: 'Żądanie jest zbyt duże.' });
    let d: O; try { d = JSON.parse(body); } catch { return json({ ok: 0, error: 'json' }); }
    if (!d || typeof d !== 'object') return json({ ok: 0, error: 'json' });
    d._ip = ipOf(req);   // adres do limitów prób
    const big = d.type === 'admin' && (d.op === 'slajd' || d.op === 'wyklad');   // obraz slajdu i wykład z rysunkami mogą być większe niż zwykłe żądanie
    const g = await gate(sql, req, big ? '' : body, M); if (g) return json(g);
    if (d.type === 'admin') return json(await admin(sql, d));
    if (d.type === 'lista' || d.type === 'wejdz') return json(await entry(sql, d));
    if (['login', 'stan', 'odp', 'wsk', 'gotowe', 'pomoc', 'rozw', 'slajdy', 'wyklad'].includes(String(d.type))) return json(await student(sql, d));
    return json({ ok: 0, error: 'unknown type' });
  } catch (err) {
    console.error(err);
    return json({ ok: 0, error: 'Błąd serwera. Spróbuj ponownie za chwilę.' });
  }
}
