// Q Regaty: serwer pamiętnika startów (starty w regatach, załogi, wyniki wyścigów, notatki, miejsca na mapie).
// Kontrakt jak w pozostałych modułach (docs/ARCHITEKTURA.md): POST z JSON jako text/plain, odpowiedź { ok: 1, … } albo { ok: 0, error }.
// Etap 1: wszystko czyta i zmienia wyłącznie właściciel (PIN z wspolne.prowadzacy). Publicznie nie ma żadnych danych.
// Poziom notatki („ja”, „zaloga”, „sekcja”) jest zapisywany z myślą o widokach załogi i sekcji.
import { clean, gate, ipOf, json, log, probaPin, type Sql, today, ZA_DUZO } from '../_shared/wspolne.ts';

const M = 'qregaty';
// deno-lint-ignore no-explicit-any
type O = Record<string, any>;
const MAX = { starty: 2000, notatki: 5000, miejsca: 500, wiersze: 1000 };
const POZIOMY = ['ja', 'zaloga', 'sekcja'];

const text = (s: unknown, n: number) => String(s ?? '').replace(/\r\n?/g, '\n').replace(/[ \t]+\n/g, '\n').trim().slice(0, n);
const int = (v: unknown) => { const x = Math.round(Number(v)); return isFinite(x) ? x : 0; };
// Data istniejąca w kalendarzu (RRRR-MM-DD) albo ''.
export function data(v: unknown): string {
  const s = String(v ?? '').trim(); if (!/^\d{4}-\d{2}-\d{2}$/.test(s)) return '';
  const d = new Date(s + 'T00:00:00Z');
  return !isNaN(d.getTime()) && d.toISOString().slice(0, 10) === s && s >= '1950' && s < '2100' ? s : '';
}

async function owner(sql: Sql, d: O, ip: string): Promise<string | null> {
  const [t] = await sql`select pin_hash from wspolne.prowadzacy where login = '' and rola = 'owner'`;
  if (!t || !t.pin_hash) return 'Nie ustawiono PIN-u właściciela (panel Q Matury).';
  const r = await probaPin(sql, { mod: 'qr_pin', ip, dev: d.dev, pin: String(d.pin ?? '').trim(), konta: [{ konto: '', h: t.pin_hash }] });
  return r === 'limit' ? ZA_DUZO : r ? null : 'pin';
}

// ---------- start: sprawdzenie i ujednolicenie pól ----------
const POLA = ['data_od', 'data_do', 'nazwa', 'miejscowosc', 'akwen', 'przystan', 'klasa', 'ranga', 'rola', 'sternik', 'zaloga', 'zrodlo_zalogi',
  'miejsce', 'liczba_zalog', 'wyscigi', 'nr_zagla', 'punkty_pp', 'odrzucone', 'zrodlo', 'uwagi'] as const;

// Wyścigi: „1, (7), DNF” – miejsca albo skróty literowe, odrzucone w nawiasach.
export function wyscigi(v: unknown): string | null {
  const w = String(v ?? '').split(/[,;]+/).map((x) => x.replace(/\s+/g, '').toUpperCase()).filter(Boolean);
  if (w.length > 40 || w.some((x) => !/^(\d{1,3}|[A-Z]{2,4}|\((\d{1,3}|[A-Z]{2,4})\))$/.test(x))) return null;
  return w.join(', ');
}
export function osoby(v: unknown): string[] {
  const l = (Array.isArray(v) ? v : String(v ?? '').split(/[,;\n]+/)).map((x) => clean(x, 60)).filter(Boolean);
  return [...new Set(l)].slice(0, 12);
}
export function norm(e: O): { s?: O; error?: string } {
  const od = data(e.data_od), do_ = data(e.data_do || e.data_od), nazwa = clean(e.nazwa, 160);
  if (!nazwa) return { error: 'Podaj nazwę regat.' };
  if (!od || !do_) return { error: 'Podaj istniejącą datę rozpoczęcia i zakończenia.' };
  if (do_ < od) return { error: 'Data zakończenia jest wcześniejsza niż data rozpoczęcia.' };
  const licz = (v: unknown) => { const s = String(v ?? '').trim(); if (!s) return null; return /^\d{1,3}$/.test(s) && Number(s) > 0 ? Number(s) : NaN; };
  const miejsce = licz(e.miejsce), zalog = licz(e.liczba_zalog);
  if (Number.isNaN(miejsce) || Number.isNaN(zalog)) return { error: 'Miejsce i liczba załóg to liczby całkowite od 1 do 999.' };
  if (miejsce && zalog && miejsce > zalog) return { error: 'Miejsce nie może być większe niż liczba załóg.' };
  const w = wyscigi(e.wyscigi);
  if (w === null) return { error: 'Wyścigi wpisz po przecinku: miejsca albo skróty, odrzucone w nawiasach, na przykład 1, (7), DNF.' };
  const ps = String(e.punkty_pp ?? '').trim().replace(',', '.'), pkt = ps === '' ? null : Number(ps);
  if (pkt !== null && !(/^\d{1,4}(\.\d+)?$/.test(ps) && pkt < 10000)) return { error: 'Punkty w klasyfikacji to liczba, na przykład 111,8.' };
  const url = clean(e.zrodlo, 500);
  if (url && !/^https?:\/\/[^\s"<>]+$/.test(url)) return { error: 'Adres protokołu musi zaczynać się od https://.' };
  return { s: {
    data_od: od, data_do: do_, nazwa, miejscowosc: clean(e.miejscowosc, 80), akwen: clean(e.akwen, 80), przystan: clean(e.przystan, 120), klasa: clean(e.klasa, 60),
    ranga: ['PP', 'MP'].includes(e.ranga) ? e.ranga : '', rola: e.rola === 'załogant' ? 'załogant' : 'sternik', sternik: clean(e.sternik, 60), zaloga: osoby(e.zaloga),
    zrodlo_zalogi: clean(e.zrodlo_zalogi, 80), miejsce, liczba_zalog: zalog, wyscigi: w, nr_zagla: clean(e.nr_zagla, 20),
    punkty_pp: pkt === null ? null : Math.round(pkt * 100) / 100, odrzucone: ['tak', 'nie'].includes(e.odrzucone) ? e.odrzucone : '', zrodlo: url, uwagi: text(e.uwagi, 1000),
  } };
}

const wiersz = (r: O): O => ({ ...r, id: Number(r.id), punkty_pp: r.punkty_pp === null ? null : Number(r.punkty_pp) });
async function starty(sql: Sql): Promise<O[]> {
  const r = await sql`select id, klucz, data_od::text as data_od, data_do::text as data_do, nazwa, miejscowosc, akwen, przystan, klasa, ranga, rola, sternik, zaloga, zrodlo_zalogi,
    miejsce, liczba_zalog, wyscigi, nr_zagla, punkty_pp, odrzucone, zrodlo, uwagi from qregaty.starty order by data_od, id`;
  return r.map(wiersz);
}
async function load(sql: Sql): Promise<O> {
  const n = await sql`select id, start, data::text as data, tresc, poziom from qregaty.notatki order by data, id`;
  const m = await sql`select nazwa, la, lo from qregaty.miejsca order by nazwa`;
  return { ok: 1, dzis: today(), starty: await starty(sql), notatki: n.map((x: O) => ({ ...x, id: Number(x.id), start: x.start === null ? null : Number(x.start) })), miejsca: m };
}

async function wstaw(sql: Sql, klucz: string, s: O): Promise<number> {
  const w: O = { klucz, ...s };
  const [r] = await sql`insert into qregaty.starty ${sql(w, 'klucz', ...POLA)} returning id`;
  return Number(r.id);
}
// Klucz nowego startu: RRRR-NN, pierwszy wolny numer w sezonie (klucze z plików, np. 2026-A01, pozostają bez zmian).
async function nowyKlucz(sql: Sql, rok: string): Promise<string> {
  const r = await sql`select klucz from qregaty.starty where klucz like ${rok + '-%'}`, sa = new Set(r.map((x: O) => x.klucz));
  for (let i = 1; ; i++) { const k = rok + '-' + String(i).padStart(2, '0'); if (!sa.has(k)) return k; }
}

const puste = (v: unknown) => v === null || v === '' || (Array.isArray(v) && !v.length);
const rowne = (a: unknown, b: unknown) => JSON.stringify(a ?? null) === JSON.stringify(b ?? null);

// ---------- wczytanie z pliku ----------
// Wiersze rozpoznaje klucz. Nowe starty są dopisywane, a w istniejących uzupełniane tylko puste pola; z zastap także pola już wypełnione.
// Puste pole w pliku nigdy nie kasuje zapisanej wartości. Z proba: 1 serwer tylko podaje, co by się zmieniło.
async function wczytaj(sql: Sql, d: O): Promise<O> {
  const W = Array.isArray(d.wiersze) ? d.wiersze : [];
  if (!W.length) return { ok: 0, error: 'W pliku nie ma żadnego startu.' };
  if (W.length > MAX.wiersze) return { ok: 0, error: `Plik może mieć najwyżej ${MAX.wiersze} wierszy.` };
  const bledy: string[] = [], klucze = new Set<string>(), R: { klucz: string; s: O; e: O }[] = [];
  W.forEach((e: O, i: number) => {
    const klucz = clean(e && e.klucz, 40), gdzie = 'wiersz ' + (i + 2) + (klucz ? ' (' + klucz + ')' : '');
    const n = norm(e || {});
    if (!/^[\w-]{1,40}$/.test(klucz)) bledy.push(gdzie + ': brak klucza albo niedozwolone znaki w kluczu.');
    else if (klucze.has(klucz)) bledy.push(gdzie + ': klucz się powtarza.');
    else if (n.error) bledy.push(gdzie + ': ' + n.error);
    else R.push({ klucz, s: n.s!, e });
    klucze.add(klucz);
  });
  if (bledy.length) return { ok: 0, error: 'Nic nie zapisano. ' + bledy.slice(0, 5).join(' ') + (bledy.length > 5 ? ` Pozostałe błędy: ${bledy.length - 5}.` : '') };
  const wynik: O = { nowe: 0, zmienione: [], bez_zmian: 0, rozne: 0 };
  await sql.begin(async (tx) => {
    const t = tx as unknown as Sql;
    const jest = new Map((await starty(t)).map((x) => [x.klucz, x]));
    for (const { klucz, s, e } of R) {
      const x = jest.get(klucz);
      if (!x) { wynik.nowe++; if (!d.proba) await wstaw(t, klucz, s); continue; }
      const zm: O = {};
      let inne = 0;
      for (const p of POLA) {
        if (e[p] === undefined || puste(s[p]) || (typeof e[p] === 'string' && !e[p].trim()) || rowne(s[p], x[p])) continue;
        if (puste(x[p]) || d.zastap) zm[p] = s[p]; else inne++;
      }
      if (inne) wynik.rozne++;
      if (!Object.keys(zm).length) { wynik.bez_zmian++; continue; }
      const n = norm({ ...x, ...zm });   // połączenie pliku z zapisanymi danymi też musi być poprawne
      if (n.error) throw new Error('scal:' + klucz + ': ' + n.error);
      wynik.zmienione.push(x.nazwa + ' ' + x.data_od.slice(0, 4));
      if (!d.proba) await t`update qregaty.starty set ${t(n.s!, ...POLA)}, zmiana = now() where id = ${x.id}`;
    }
    const [c] = await t`select count(*)::int as n from qregaty.starty`;
    if (c.n + (d.proba ? wynik.nowe : 0) > MAX.starty) throw new Error('scal:' + `Pamiętnik mieści najwyżej ${MAX.starty} startów.`);
  });
  if (d.proba) return { ok: 1, proba: wynik };
  await log(sql, M, 'właściciel', 'wczytanie startów z pliku', `nowe ${wynik.nowe}, zmienione ${wynik.zmienione.length}`);
  return { ...(await load(sql)), wczytano: wynik };
}

// ---------- polecenia ----------
async function admin(sql: Sql, d: O): Promise<O> {
  switch (String(d.op || '')) {
    case 'load': return await load(sql);
    case 'zapisz': {
      const n = norm(d.start || {}); if (n.error) return { ok: 0, error: n.error };
      let id = int(d.id);
      if (id) {
        const r = await sql`update qregaty.starty set ${sql(n.s!, ...POLA)}, zmiana = now() where id = ${id} returning id`;
        if (!r.length) return { ok: 0, error: 'Tego startu już nie ma w pamiętniku.' };
      } else {
        const [c] = await sql`select count(*)::int as n from qregaty.starty`;
        if (c.n >= MAX.starty) return { ok: 0, error: `Pamiętnik mieści najwyżej ${MAX.starty} startów.` };
        id = await sql.begin(async (tx) => {   // jeden zapis naraz, żeby dwa nowe starty nie dostały tego samego klucza
          const t = tx as unknown as Sql;
          await t`select pg_advisory_xact_lock(hashtext('qregaty.klucz'))`;
          return await wstaw(t, await nowyKlucz(t, n.s!.data_od.slice(0, 4)), n.s!);
        }) as number;
      }
      return { ...(await load(sql)), id };
    }
    case 'usun': {
      const r = await sql`delete from qregaty.starty where id = ${int(d.id)} returning klucz`;
      if (r.length) await log(sql, M, 'właściciel', 'usunięcie startu', r[0].klucz);
      return await load(sql);
    }
    case 'notatka': {
      const tresc = text(d.tresc, 5000), dz = data(d.data), poziom = POZIOMY.includes(d.poziom) ? d.poziom : 'ja', st = int(d.start) || null;
      if (!tresc) return { ok: 0, error: 'Wpisz treść notatki.' };
      if (!dz) return { ok: 0, error: 'Podaj istniejącą datę notatki.' };
      if (st) { const [x] = await sql`select 1 from qregaty.starty where id = ${st}`; if (!x) return { ok: 0, error: 'Tego startu już nie ma w pamiętniku.' }; }
      if (int(d.id)) {
        const r = await sql`update qregaty.notatki set tresc = ${tresc}, data = ${dz}, poziom = ${poziom}, start = ${st}, zmiana = now() where id = ${int(d.id)} returning id`;
        if (!r.length) return { ok: 0, error: 'Tej notatki już nie ma.' };
      } else {
        const [c] = await sql`select count(*)::int as n from qregaty.notatki`;
        if (c.n >= MAX.notatki) return { ok: 0, error: `Pamiętnik mieści najwyżej ${MAX.notatki} notatek.` };
        await sql`insert into qregaty.notatki (start, data, tresc, poziom) values (${st}, ${dz}, ${tresc}, ${poziom})`;
      }
      return await load(sql);
    }
    case 'usunNotatke': await sql`delete from qregaty.notatki where id = ${int(d.id)}`; return await load(sql);
    case 'miejsce': {   // położenie miejscowości na mapie
      const nazwa = clean(d.nazwa, 80), la = Number(d.la), lo = Number(d.lo);
      if (!nazwa) return { ok: 0, error: 'Podaj nazwę miejscowości.' };
      if (!(la >= 48.5 && la <= 55.3 && lo >= 13.7 && lo <= 24.6)) return { ok: 0, error: 'Wskazany punkt leży poza mapą.' };
      const [c] = await sql`select count(*)::int as n from qregaty.miejsca`;
      if (c.n >= MAX.miejsca) return { ok: 0, error: `Mapa mieści najwyżej ${MAX.miejsca} własnych miejsc.` };
      await sql`insert into qregaty.miejsca (nazwa, la, lo) values (${nazwa}, ${la}, ${lo}) on conflict (nazwa) do update set la = excluded.la, lo = excluded.lo`;
      return await load(sql);
    }
    case 'osoba': {   // poprawa pisowni we wszystkich startach; puste „na” usuwa osobę z pamiętnika
      const z = clean(d.z, 60), na = clean(d.na, 60);
      if (!z) return { ok: 0, error: 'Wskaż osobę.' };
      if (!na && !d.usun) return { ok: 0, error: 'Wpisz imię i nazwisko.' };
      if (/[,;]/.test(na)) return { ok: 0, error: 'Wpisz jedną osobę, bez przecinka.' };
      const nowa = d.usun ? '' : na;
      await sql.begin(async (tx) => {
        const t = tx as unknown as Sql;
        const r = await t`select id, sternik, zaloga from qregaty.starty where sternik = ${z} or ${z} = any(zaloga) for update`;
        for (const x of r) await t`update qregaty.starty set sternik = ${x.sternik === z ? nowa : x.sternik}, zaloga = ${osoby(x.zaloga.map((o: string) => (o === z ? nowa : o)))}, zmiana = now() where id = ${x.id}`;
      });
      await log(sql, M, 'właściciel', nowa ? 'poprawa pisowni osoby' : 'usunięcie osoby z pamiętnika', '');
      return await load(sql);
    }
    case 'wczytaj':
      try { return await wczytaj(sql, d); } catch (e) {
        const m = String((e as Error).message || ''); if (m.startsWith('scal:')) return { ok: 0, error: 'Nic nie zapisano. ' + m.slice(5) };
        throw e;
      }
  }
  return { ok: 0, error: 'unknown op' };
}

// ---------- wejście ----------
export async function handle(req: Request, sql: Sql): Promise<Response> {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST', 'Access-Control-Allow-Headers': 'content-type' } });
  try {
    if (req.method === 'GET') return json(new URL(req.url).searchParams.get('action') === 'config' ? { ok: 1, title: 'Q Regaty' } : { ok: 0, error: 'unknown action' });
    const body = await req.text();
    if (body.length > 1500000) return json({ ok: 0, error: 'Żądanie jest zbyt duże.' });
    let d: O; try { d = JSON.parse(body); } catch { return json({ ok: 0, error: 'json' }); }
    if (!d || typeof d !== 'object') return json({ ok: 0, error: 'json' });
    const duze = d.type === 'admin' && d.op === 'wczytaj';   // plik z historią może przekroczyć zwykły limit treści
    const g = await gate(sql, req, duze ? '' : body, M); if (g) return json(g);
    if (d.type !== 'admin') return json({ ok: 0, error: 'unknown type' });
    const e = await owner(sql, d, ipOf(req)); if (e) return json({ ok: 0, error: e });
    return json(await admin(sql, d));
  } catch (err) {
    console.error(err);
    return json({ ok: 0, error: 'Błąd serwera. Spróbuj ponownie za chwilę.' });
  }
}
