// Q Quiz na Supabase: ten sam kontrakt API co v2/apps_script.gs (strona v2/index.html nie wie, z którym serwerem rozmawia).
// Quiz na żywo, tryb dowolny („Wyzwanie”), Grand Prix, Głosowanie i opinie, panel prowadzącego (#admin, #historia),
// motyw świąteczny i licznik wejść całego QUOZ. Różnice wobec Apps Script: zamiast jednej blokady skryptu każda operacja
// blokuje tylko to, co zmienia (wiersz stanu gry, gracza, pseudonim), a pytania i tematy mają stałe id, więc „wiersz”
// w panelu to tylko miejsce na liście. Arkusz Google przenosi dane raz (typ 'import'), może dosyłać pytania i tematy
// ('tresc'), przekazuje mapę plików z folderu na Dysku i terminarz GP ('sync') i pobiera raport z wynikami ('report').
import { bump, clean, dayOf, gate, hashPin, ipOf, json, log, probaPin, safeEq, TZ, type Sql, ZA_DUZO } from '../_shared/wspolne.ts';

const M = 'qquiz';
// deno-lint-ignore no-explicit-any
type O = Record<string, any>;
const QCOLS = 16, PCOLS = 10, PMAXLEN = 280, PMAXOP = 20;
export const QHEAD_ALL = ['Kategoria', 'Pytanie', 'A', 'B', 'C', 'D', 'Poprawna', 'Aktywne', 'Typ (Tekst / Zdjęcie / Muzyka)', 'Źródło', 'Podpis',
  'Rodzaj odpowiedzi (A–D / Prawda/Fałsz / Liczba)', 'Wyjaśnienie po odpowiedzi', 'Wartość poprawna (Liczba)', 'Tolerancja (Liczba)', 'Podkategoria (np. wykład)'];
export const PHEAD = ['Zestaw', 'Rodzaj (Głosowanie / Głosowanie jawne / Opinia)', 'Temat', 'Opcja 1', 'Opcja 2', 'Opcja 3', 'Opcja 4', 'Opcja 5', 'Opcja 6', 'Aktywne'];
const PIN_LABEL = 'PIN prowadzącego';
// Podkategoria pytania (kolumna P, np. numer wykładu) i wybór podkategorii do gry. Ustawienia nie ma w karcie Sterowanie
// arkusza, więc serwer dokłada je zaraz po „Kategoria do gry”; pusta wartość oznacza wszystkie podkategorie.
export const SUB_LABEL = 'Podkategorie do gry';
export const subList = (v: unknown) => String(v ?? '').split(/[,;\n]/).map((x) => nkey(x)).filter((x) => x);
// Zdjęcia profilowe graczy (gra na żywo): domyślnie wyłączone, serwer dokłada ustawienie do sekcji „Uczestnicy”.
export const FOTO_LABEL = 'Zdjęcia graczy (gra na żywo)';
const FOTO_H = 24, FOTO_MAX = 60000, FOTO_PX = 640, FOTO_N = 300;
// Dżingiel na ekranie dla sali przed pierwszym pytaniem: ustawienie dokładane tak samo jak podkategorie. Start gry ustawia
// wtedy początek pierwszego pytania o INTRO_MS później, a do tego czasu stan gry pokazuje fazę 'intro' (bez treści pytania).
export const JING_LABEL = 'Dżingiel przed pierwszym pytaniem';
// Wartość „Tak” z pierwszej wersji ustawienia oznacza dżingiel sylwestrowy.
const JING_OPTS = ['Nie', 'Krótki', 'Kredka', 'Wycinanka', 'Sylwestrowy'],
  JING_KIND: O = { 'Krótki': 'krotki', 'Kredka': 'kredka', 'Wycinanka': 'wycinanka', 'Sylwestrowy': 'start' };
const INTRO_MS: O = { krotki: 4500, kredka: 4500, wycinanka: 4500, start: 9500 };
const inIntro = (st: O) => st.phase === 'question' && st.startedAt > Date.now();
// Reakcje graczy (ikonka z pseudonimem leci przez ekran sali): domyślnie włączone, najwyżej jedna na 10 sekund od gracza.
// Nazwy ikonek muszą być zgodne z v2/reakcje.js.
export const REA_LABEL = 'Reakcje graczy (gra na żywo)';
const REA_MS = 10000, REA_KEEP = 12, REA_IK = ['serce', 'brawo', 'smiech', 'zdziwienie', 'radosc'];
// Widok wyników na ekranie sali (gra na żywo): domyślnie lista; serwer dokłada własną sekcję przed „Przerwy”. Widoki rysuje v2/wyniki.js.
export const WID_SEC = 'WYNIKI NA EKRANIE SALI (gra na żywo)';
const WID = ['Lista', 'Wieżowce', 'Piramida szampana', 'Wyścig'];
export const WID_SET: O[] = [
  { label: 'Ranking w trakcie gry', value: 'Wieżowce', opts: WID.concat(['Reflektory']), strict: true },
  { label: 'Wyniki na przerwie', value: 'Reflektory', opts: WID.concat(['Reflektory']), strict: true },
  { label: 'Wynik końcowy', value: 'Podium', opts: WID.concat(['Podium']), strict: true },
];
const KIND_NAME: O = { opin: 'Opinia', open: 'Głosowanie jawne', vote: 'Głosowanie' };

// ---------- drobiazgi ----------
export const nkey = (n: unknown) => String(n ?? '').trim().toLowerCase().replace(/\s+/g, ' ');
export function num(v: unknown): number {
  if (typeof v === 'number') return v;
  const s = String(v ?? '').replace(/\s/g, '').replace(',', '.');
  return s === '' ? NaN : Number(s);
}
const kindOf = (v: unknown) => { const s = String(v || '').toLowerCase(); return s.indexOf('prawda') >= 0 ? 'tf' : (s.indexOf('liczb') >= 0 ? 'num' : 'choice'); };
const pkind = (v: unknown) => { const s = String(v || '').toLowerCase(); return s.indexOf('jawn') >= 0 ? 'open' : (s.indexOf('opin') >= 0 ? 'opin' : 'vote'); };
const str = (x: unknown) => x === null || x === undefined ? '' : String(x);
function tzOff(t: number): number {
  const p = new Intl.DateTimeFormat('en-US', { timeZone: TZ, hourCycle: 'h23', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit' }).formatToParts(new Date(t));
  const g = (k: string) => Number(p.find((x) => x.type === k)!.value);
  return (Date.UTC(g('year'), g('month') - 1, g('day'), g('hour'), g('minute'), g('second')) - Math.floor(t / 1000) * 1000) / 60000;
}
// Data z ustawień („RRRR-MM-DD GG:MM”, czas warszawski) albo ISO ze strefą (daty z arkusza).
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
const FMIN = new Intl.DateTimeFormat('sv-SE', { timeZone: TZ, year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hour12: false });
export const fmtMin = (d: Date | number) => FMIN.format(new Date(d)).replace(',', '');
// Komórka z arkusza jako tekst (daty jak w panelu Apps Script: RRRR-MM-DD GG:MM).
function cell(v: unknown): string {
  if (v === null || v === undefined) return '';
  if (typeof v === 'string' && /^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?Z$/.test(v)) return fmtMin(new Date(v));
  return String(v);
}
const esc1 = (x: string) => /^[=+]/.test(x) ? "'" + x : x;

// ---------- quizy bliskich ----------
// p = kod quizu bliskiej osoby (tabela qquiz.prowadzacy), '' = quiz właściciela. Każde zapytanie do tabel z kolumną prow musi
// ją uwzględnić; klucze w kv, zakresy pseudonimów oraz identyfikatory gier i sesji zawierają kod, więc się nie powtarzają.
const KOD_RE = /^[a-z0-9]{5}$/;
const pk = (p: string, k: string) => p ? p + '/' + k : k;
const newId = (l: 'g' | 'p', p: string, now = Date.now()) => l + now + (p ? '_' + p : '');
const idTime = (id: unknown) => parseInt(String(id).slice(1), 10) || 0;

// ---------- stan modułu (jedno zapytanie na żądanie) ----------
type K = { ustawienia: O[]; pin: O; kategorie: string[]; stan: O; pstan: O; folder: O; terminarz: unknown[][]; tresc: string; swieta: boolean };
async function loadK(sql: Sql, p = ''): Promise<K> {
  const rows = await sql`select klucz, v from qquiz.kv where ${p ? sql`klucz like ${p + '/%'}` : sql`klucz not like '%/%'`}
    union all select 'swieta', wartosc from wspolne.ustawienia where modul = 'quoz' and klucz = 'swieta'`;
  const m: O = {}; rows.forEach((r) => { m[p && r.klucz.indexOf(p + '/') === 0 ? r.klucz.slice(p.length + 1) : r.klucz] = r.v; });
  return {
    ustawienia: withWid(withRea(withFoto(withSub(Array.isArray(m.ustawienia) ? m.ustawienia : [])))), pin: m.pin || {}, kategorie: Array.isArray(m.kategorie) ? m.kategorie : [],
    stan: m.stan || { game: p ? 'g0_' + p : 'g0', phase: 'lobby', i: -1, ids: [], startedAt: 0 }, pstan: m.pstan || { sid: p ? 'p0_' + p : 'p0', phase: 'lobby', i: -1, ids: [] },
    folder: m.folder || {}, terminarz: Array.isArray(m.terminarz) ? m.terminarz : [], tresc: String(m.tresc || ''), swieta: m.swieta === true || m.swieta === '1',
  };
}
function withSub(list: O[]): O[] {
  const add = (l: O[], after: string, it: O) => {
    if (l.some((o) => o.label === it.label)) return l;
    const i = l.findIndex((o) => o.label === after);
    return i < 0 ? l.concat([it]) : l.slice(0, i + 1).concat([it], l.slice(i + 1));
  };
  return add(add(list, 'Kategoria do gry', { label: SUB_LABEL, value: '', kind: 'subs' }),
    'Czas na pytanie (s)', { label: JING_LABEL, value: 'Nie' })
    .map((o) => o.label === JING_LABEL ? { ...o, value: o.value === 'Tak' ? 'Sylwestrowy' : o.value, opts: JING_OPTS, strict: true } : o);
}
function withFoto(list: O[]): O[] {
  if (!list.length || list.some((o) => o.label === FOTO_LABEL)) return list;
  let i = list.findIndex((o) => o.label === 'Informacja przy polu danych');
  if (i < 0) i = list.findIndex((o) => o.label === SUB_LABEL);
  return list.slice(0, i + 1).concat([{ label: FOTO_LABEL, value: 'Wyłączone', opts: ['Wyłączone', 'Włączone'], strict: true }], list.slice(i + 1));
}
function withRea(list: O[]): O[] {
  if (!list.length || list.some((o) => o.label === REA_LABEL)) return list;
  const i = list.findIndex((o) => o.label === FOTO_LABEL);
  return list.slice(0, i + 1).concat([{ label: REA_LABEL, value: 'Włączone', opts: ['Wyłączone', 'Włączone'], strict: true }], list.slice(i + 1));
}
function withWid(list: O[]): O[] {
  const add = WID_SET.filter((w) => !list.some((o) => o.label === w.label)).map((w) => ({ ...w }));
  if (!list.length || !add.length) return list;
  const sec = list.findIndex((o) => o.section && String(o.section).indexOf('WYNIKI NA EKRANIE') >= 0);
  if (sec >= 0) return list.slice(0, sec + 1).concat(add, list.slice(sec + 1));
  let i = list.findIndex((o) => o.section && /PRZERWY/i.test(String(o.section)));
  if (i < 0) i = list.length;
  return list.slice(0, i).concat([{ section: WID_SEC }], add, list.slice(i));
}
async function putKv(sql: Sql, p: string, k: string, v: unknown) {
  await sql`insert into qquiz.kv (klucz, v, zmiana) values (${pk(p, k)}, ${sql.json(v as never)}, now())
    on conflict (klucz) do update set v = excluded.v, zmiana = now()`;
}
const touchTresc = (sql: Sql, p = '') => putKv(sql, p, 'tresc', new Date().toISOString());

function cfgOf(k: K) {
  const c: O = {};
  k.ustawienia.forEach((o) => { if (o.label) c[o.label] = o.value; });
  const open = c['Odblokowane pytania (tryb dowolny)'];
  const lim = (v: unknown) => (v === '' || v === undefined || String(v).toLowerCase().indexOf('bez') === 0) ? 999 : (Number(v) || 999);
  return {
    mode: c['Tryb gry'] === 'Na żywo' ? 'live' : (String(c['Tryb gry'] || '').indexOf('Głosowanie') === 0 ? 'poll' : 'free'),
    pset: String(c['Zestaw głosowań i opinii'] || 'Wszystkie').trim() || 'Wszystkie',
    category: String(c['Kategoria do gry'] || 'Wszystkie'),
    subs: subList(c[SUB_LABEL]),
    time: Number(c['Czas na pytanie (s)']) || 20,
    jingle: JING_KIND[c[JING_LABEL]] || '',
    phone: String(c['Telefon w trybie na żywo pokazuje'] || '').indexOf('Tylko') === 0 ? 'buttons' : 'full',
    open: (c['Gra z przerwami'] === 'Nie' || open === '' || open === undefined || String(open).toLowerCase() === 'wszystkie') ? 999 : Number(open) || 0,
    pinLen: Number(k.pin.n) || 0,
    change: c['Zmiana odpowiedzi w czasie pytania'] === 'Tak',
    folder: (() => { const v = String(c['Folder ze zdjęciami i nagraniami (link lub ID)'] || '').trim(); const m = v.match(/folders\/([\w-]+)/); return m ? m[1] : v; })(),
    nq: (() => { const v = c['Liczba pytań w quizie'], n = Number(v); return (v === '' || v === undefined || isNaN(n) || n <= 0) ? 0 : n; })(),
    breaks: c['Gra z przerwami'] !== 'Nie',
    breakText: String(c['Tekst na planszy podczas przerwy'] || 'Za chwilę wracamy do gry…'),
    logo: String(c['Logo (nazwa pliku z folderu lub adres)'] || '').trim(),
    palette: String(c['Paleta kolorów'] || '').trim(),
    idOn: c['Dane uczestnika (opcjonalne)'] === 'Włączone',
    idLabel: String(c['Etykieta pola danych uczestnika'] || 'Imię i nazwisko lub nr indeksu'),
    idInfo: String(c['Informacja przy polu danych'] || 'Nie wyświetlamy tego na ekranie. Podaj, jeśli chcesz być uwzględniony w nagrodach.'),
    freeLimit: lim(c['Tryb dowolny: limit prób']),
    freeBest: String(c['Tryb dowolny: zasada punktów'] || '').indexOf('Tylko') !== 0,
    random: c['Losowa kolejność pytań'] === 'Tak',
    freeRank: c['Tryb dowolny: ranking po grze'] !== 'Nie',
    streak: c['Bonus za serię poprawnych odpowiedzi'] === 'Tak',
    teams: String(c['Drużyny (nazwy po przecinku)'] || '').split(/[,;\n]/).map((x) => x.trim().slice(0, 30)).filter((x) => x).slice(0, 12),
    teamAvg: String(c['Wynik drużyny'] || '').indexOf('Suma') !== 0,
    peer: c['Ponowne głosowanie (peer instruction)'] === 'Tak',
    round: (() => { const n = Number(c['Runda quizu']); return isNaN(n) || n <= 0 ? 0 : Math.floor(n); })(),
    freeFrom: local(c['Tryb dowolny: otwarty od']),
    freeTo: local(c['Tryb dowolny: otwarty do']),
    foto: c[FOTO_LABEL] === 'Włączone',
    reak: c[REA_LABEL] === 'Włączone',
    widok: { r: c['Ranking w trakcie gry'] || WID_SET[0].value, p: c['Wyniki na przerwie'] || WID_SET[1].value, k: c['Wynik końcowy'] || WID_SET[2].value },
    title: String(c['Nazwa quizu'] || 'Quiz').trim(),
    sub: Object.prototype.hasOwnProperty.call(c, 'Podtytuł (np. nazwa wydarzenia)') ? String(c['Podtytuł (np. nazwa wydarzenia)']).trim() : '',
    gp: c['Grand Prix'] === 'Włączone',
    gpName: String(c['Nazwa sezonu Grand Prix'] || 'Grand Prix'),
    gpN: Number(c['Liczba pytań w rundzie']) || 5,
    gpPool: String(c['Pula pytań (kategoria)'] || 'Wszystkie'),
    gpLimit: lim(c['Limit prób w rundzie']),
    gpBest: String(c['Zasada punktów'] || '').indexOf('Tylko') !== 0,
  };
}
type C = ReturnType<typeof cfgOf>;

// Kontekst żądania: stan, ustawienia i (na żądanie) lista pytań, tematów i pamięć wyszukiwań muzyki.
class X {
  k!: K; c!: C;
  private _q: O[] | null = null; private _p: O[] | null = null; private _m: O | null = null;
  constructor(public sql: Sql, public p = '') {}
  async init() { this.k = await loadK(this.sql, this.p); this.c = cfgOf(this.k); return this; }
  async qrows() { if (!this._q) this._q = (await this.sql`select id, v from qquiz.pytania where prow = ${this.p} order by poz, id`).map((r, i) => ({ id: Number(r.id), row: i + 2, v: r.v })); return this._q; }
  async prows() { if (!this._p) this._p = (await this.sql`select id, v from qquiz.ankiety where prow = ${this.p} order by poz, id`).map((r, i) => ({ id: Number(r.id), row: i + 2, v: r.v })); return this._p; }
  async mcache() { if (!this._m) { this._m = {}; (await this.sql`select klucz, v from qquiz.media where do_kiedy > now()`).forEach((r) => { this._m![r.klucz] = r.v; }); } return this._m; }
  reset() { this._q = null; this._p = null; }
}

// ---------- pytania ----------
async function questions(x: X, category: string, subs: string[] = [], off = false): Promise<O[]> {
  const out: O[] = [];
  (await x.qrows()).forEach((it) => {
    const r = it.v as string[];
    if (!r[1] || (!off && String(r[7]).toUpperCase() !== 'TAK')) return;
    if (category && category !== 'Wszystkie' && String(r[0]) !== category) return;
    if (subs.length && subs.indexOf(nkey(r[15])) < 0) return;
    const kind = kindOf(r[11]);
    const q: O = { id: it.id, row: it.row, cat: str(r[0]), sub: str(r[15]).trim(), q: str(r[1]).trim(), kind, typ: str(r[8] || 'Tekst').trim(), src: str(r[9]).trim(), cap: str(r[10]).trim(), expl: str(r[12]).trim() };
    if (kind === 'num') {
      q.val = num(r[13]); q.tol = Math.abs(num(r[14])) || 0; q.o = []; q.c = -1;
      if (!isFinite(q.val)) return;
    } else {
      q.o = kind === 'tf' ? [str(r[2] || 'Prawda'), str(r[3] || 'Fałsz')] : [r[2], r[3], r[4], r[5]].map(str);
      q.c = 'ABCD'.indexOf(str(r[6]).trim().toUpperCase());
      if (q.c < 0 || q.c >= q.o.length) return;
    }
    out.push(q);
  });
  return out;
}
// Pytanie z trwającej gry: także wyłączone w jej trakcie (np. „Wyłącz użyte” w panelu), żeby gra się nie zacięła.
async function questionById(x: X, id: number) { return (await questions(x, 'Wszystkie', [], true)).find((q) => q.id === Number(id)) || null; }
async function pick(x: X, seedStr: string | number) {
  const c = x.c, list = await questions(x, c.category, c.subs);
  if (c.random) {
    let s = 0, i; const st = String(seedStr) + '|' + c.category + (c.subs.length ? '|' + c.subs.join(',') : '');
    for (i = 0; i < st.length; i++) s = (s * 31 + st.charCodeAt(i)) % 4294967296;
    const rnd = () => { s = (s * 1664525 + 1013904223) % 4294967296; return s / 4294967296; };
    for (i = list.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)), t = list[i]; list[i] = list[j]; list[j] = t; }
  }
  const off = (c.round && c.nq) ? (c.round - 1) * c.nq : 0;
  return list.slice(off, off + (c.nq || 999));
}
const freeSeed = (c: C) => c.freeFrom ? c.freeFrom.getTime() : dayOf(new Date()).replace(/-/g, '');

function score(q: O, ans: unknown, ms: number, time: number) {
  const speed = Math.max(0, 1 - ms / (time * 1000)); let ok = 0, f = 0;
  if (q.kind === 'num') {
    const v = num(ans);
    if (isFinite(v)) { const err = Math.abs(v - q.val); if (err <= q.tol + 1e-9) { ok = 1; f = q.tol > 0 ? 1 - 0.5 * err / q.tol : 1; } }
  } else if (Number(ans) === q.c) { ok = 1; f = 1; }
  return { ok, pts: ok ? Math.round(f * (500 + 500 * speed)) : 0 };
}
async function pubQ(x: X, q: O, reveal: boolean) {
  const md = await mediaFor(x, q), o: O = { id: q.id, q: q.q, o: q.o, kind: q.kind, cat: q.cat, sub: q.sub, typ: q.typ, img: md.img, audio: md.audio };
  if (reveal) { o.c = q.c; o.cap = q.cap || md.auto || ''; o.expl = q.expl; if (q.kind === 'num') { o.val = q.val; o.tol = q.tol; } }
  return o;
}

// ---------- zdjęcia i muzyka ----------
// Pliki z folderu na Dysku: mapę nazwa → id przysyła arkusz (folder i pliki udostępnia „każdy z linkiem”).
// Muzyka bez pliku: fragment z iTunes, wynik w pamięci na 6 h (brak wyniku na 10 min).
async function mediaFor(x: X, q: O): Promise<O> {
  if (!q.src || q.typ === 'Tekst') return {};
  const src = String(q.src), out: O = {};
  let id: string | null = x.k.folder[src.toLowerCase()] || null;
  if (!id) { const mm = src.match(/\/d\/([\w-]{10,})|[?&]id=([\w-]{10,})/); if (mm) id = mm[1] || mm[2]; }
  if (q.typ === 'Zdjęcie') {
    if (id) out.img = 'https://lh3.googleusercontent.com/d/' + id + '=w1600';
    else if (/^https?:/i.test(src)) out.img = src;
  } else if (q.typ === 'Muzyka') {
    if (id) out.audio = 'https://drive.google.com/uc?export=download&id=' + id;
    else if (/^https?:/i.test(src)) out.audio = src;
    else {
      const ck = 'm|' + q.typ + '|' + src, mc = await x.mcache();
      if (mc[ck]) return mc[ck];
      const term = src.replace(/[–—\-]+/g, ' ').replace(/\s+/g, ' ').trim();
      for (const cc of ['PL', 'US']) {
        if (out.audio) break;
        try {
          const r = await (await fetch('https://itunes.apple.com/search?media=music&entity=song&limit=10&country=' + cc + '&term=' + encodeURIComponent(term), { signal: AbortSignal.timeout(4000) })).json();
          const t = (r.results || []).filter((v: O) => v.previewUrl)[0];
          if (t) { out.audio = t.previewUrl; out.auto = t.artistName + ' – ' + t.trackName; }
          else out.err = 'iTunes: brak wyników dla "' + term + '"';
        } catch (e) { out.err = String(e); }
      }
      if (out.audio) delete out.err;
      mc[ck] = out;
      await x.sql`insert into qquiz.media (klucz, v, do_kiedy) values (${ck}, ${x.sql.json(out)}, now() + ${out.audio ? '6 hours' : '10 minutes'}::interval)
        on conflict (klucz) do update set v = excluded.v, do_kiedy = excluded.do_kiedy`;
    }
  }
  if (!out.img && !out.audio && !out.err) out.err = x.p ? 'Nie znaleziono pliku "' + src + '" (podaj pełny adres zdjęcia albo nagrania).' : 'Nie znaleziono pliku "' + src + '" w folderze (sprawdź nazwę i pole Folder w ustawieniach; listę plików przysyła arkusz co kilka minut).';
  return out;
}

function freeWindow(c: C, graceMs = 0) {
  const now = Date.now(), a = c.freeFrom ? c.freeFrom.getTime() : 0, b = c.freeTo ? c.freeTo.getTime() : 0;
  return { status: (a && now < a) ? 'before' : ((b && now > b + graceMs) ? 'after' : 'open'), from: a, to: b };
}
async function withMeta(x: X, o: O) {
  const c = x.c, lg = c.logo ? ((await mediaFor(x, { typ: 'Zdjęcie', src: c.logo })).img || '') : '';
  o.title = c.title; o.sub = c.sub; o.logo = lg; o.palette = c.palette; o.brk = c.breakText;
  o.idl = c.idOn ? { label: c.idLabel, info: c.idInfo } : null;
  return o;
}

// ---------- pseudonimy ----------
async function claim(sql: Sql, p: string, scope: string, name: string, tok: unknown, uid?: unknown): Promise<O> {
  const key = nkey(name);
  if (!key) return { ok: 0 };
  const u = uid ? String(uid).slice(0, 60) : '';
  const ins = await sql`insert into qquiz.pseudonimy (prow, zakres, klucz, pseudonim, tok, uid) values (${p}, ${scope}, ${key}, ${String(name).trim().slice(0, 20)}, ${String(tok)}, ${u})
    on conflict (zakres, klucz) do nothing returning tok`;
  if (ins.length) return { ok: 1 };
  const [r] = await sql`select tok from qquiz.pseudonimy where zakres = ${scope} and klucz = ${key}`;
  if (!r || String(r.tok) !== String(tok)) return { ok: 0, taken: 1 };
  if (u) await sql`update qquiz.pseudonimy set uid = ${u} where zakres = ${scope} and klucz = ${key}`;
  return { ok: 1 };
}
async function uidMap(sql: Sql, scope: string) {
  const m: O = {};
  (await sql`select klucz, uid from qquiz.pseudonimy where zakres = ${scope} and uid <> ''`).forEach((r) => { m[r.klucz] = r.uid; });
  return m;
}

// ---------- zdjęcia graczy ----------
// Publiczny stan gry podaje tylko, kto ma zdjęcie (pseudonim → id); samo zdjęcie serwer oddaje wyłącznie z PIN-em prowadzącego.
// Zdjęcia poprzednich gier i starsze niż 24 godziny usuwa każde wejście na dowolną stronę QUOZ (licznik wejść) i do Quizu.
async function fotoPurge(sql: Sql) {
  await sql`delete from qquiz.foto f where f.czas < now() - make_interval(hours => ${FOTO_H})
    or not exists (select 1 from qquiz.kv where (klucz = 'stan' or klucz like '%/stan') and v->>'game' = f.gra)`;
  await sql`delete from qquiz.reakcje where czas < now() - interval '1 hour'`;
}
// JPEG w base64: nagłówek, rozmiar pliku i wymiary (z segmentu SOF), żeby ekran sali nie dostał niczego innego niż małe zdjęcie.
export function jpegOk(b: string): boolean {
  if (b.length > FOTO_MAX * 4 / 3 + 4 || !/^[A-Za-z0-9+/]+={0,2}$/.test(b)) return false;
  let a: Uint8Array; try { a = Uint8Array.from(atob(b), (c) => c.charCodeAt(0)); } catch { return false; }
  if (a[0] !== 0xff || a[1] !== 0xd8) return false;
  for (let i = 2; i + 9 < a.length;) {
    if (a[i] !== 0xff) return false;
    const m = a[i + 1], len = a[i + 2] * 256 + a[i + 3];
    if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) {
      const h = a[i + 5] * 256 + a[i + 6], w = a[i + 7] * 256 + a[i + 8];
      return w > 0 && h > 0 && w <= FOTO_PX && h <= FOTO_PX;
    }
    if (m === 0xda || len < 2) return false;
    i += 2 + len;
  }
  return false;
}
async function foto(x: X, d: O): Promise<O> {
  const sql = x.sql, game = x.k.stan.game;
  if (d.pin !== undefined) {   // ekran sali i panel
    const pe = await pinErr(x, d); if (pe) return pe;
    if (d.usun !== undefined) {
      const r = await sql`update qquiz.foto set dane = '', id = '' where gra = ${game} and klucz = ${nkey(d.usun)}`;
      return { ok: 1, n: r.count };
    }
    const ids = (Array.isArray(d.ids) ? d.ids : []).slice(0, 30).map(String), out: O = {};
    if (x.c.foto && ids.length) (await sql`select id, dane from qquiz.foto where gra = ${game} and dane <> '' and id = any(${ids})
      and czas > now() - make_interval(hours => ${FOTO_H})`).forEach((r) => { out[r.id] = r.dane; });
    return { ok: 1, foto: out };
  }
  const key = nkey(String(d.name || '').slice(0, 20)), img = String(d.img || '');
  const [own] = await sql`select tok from qquiz.pseudonimy where zakres = ${game} and klucz = ${key}`;
  if (!own || !d.tok || String(own.tok) !== String(d.tok)) return { ok: 0, tok: 1 };
  if (!img) { await sql`delete from qquiz.foto where gra = ${game} and klucz = ${key} and dane <> ''`; return { ok: 1, id: '' }; }
  if (!x.c.foto || x.c.mode !== 'live') return { ok: 0, off: 1 };
  if (!jpegOk(img)) return { ok: 0, zle: 1 };
  if (await bump(sql, 'qq_foto|' + game + '|' + key, 600) > 20) return { ok: 0, limit: 1 };
  await fotoPurge(sql);
  const [{ n }] = await sql`select count(*)::int as n from qquiz.foto where gra = ${game} and klucz <> ${key}`;
  if (n >= FOTO_N) return { ok: 0, limit: 1 };
  const id = crypto.randomUUID().slice(0, 13);
  const r = await sql`insert into qquiz.foto as f (gra, klucz, id, dane) values (${game}, ${key}, ${id}, ${img})
    on conflict (gra, klucz) do update set id = excluded.id, dane = excluded.dane, czas = now() where f.dane <> '' returning id`;
  return r.length ? { ok: 1, id } : { ok: 0, blok: 1 };
}

// ---------- reakcje graczy ----------
// Limit pilnuje baza: wiersz gracza zmienia się dopiero po REA_MS od poprzedniej reakcji. za – za ile ms wolno wysłać następną.
async function reakcja(x: X, d: O): Promise<O> {
  const sql = x.sql, game = x.k.stan.game, name = String(d.name || '').slice(0, 20), key = nkey(name), ik = String(d.ikona || '');
  if (!x.c.reak || x.c.mode !== 'live') return { ok: 0, off: 1 };
  if (REA_IK.indexOf(ik) < 0) return { ok: 0 };
  const [own] = await sql`select tok, pseudonim from qquiz.pseudonimy where zakres = ${game} and klucz = ${key}`;
  if (!own || !d.tok || String(own.tok) !== String(d.tok)) return { ok: 0, tok: 1 };
  const r = await sql`insert into qquiz.reakcje as r (prow, gra, klucz, gracz, ikona) values (${x.p}, ${game}, ${key}, ${own.pseudonim}, ${ik})
    on conflict (gra, klucz) do update set nr = excluded.nr, ikona = excluded.ikona, czas = now()
    where r.czas <= now() - make_interval(secs => ${REA_MS / 1000}) returning nr`;
  if (r.length) return { ok: 1, za: REA_MS };
  const [w] = await sql`select ceil(extract(epoch from now() - czas) * 1000)::int as ms from qquiz.reakcje where gra = ${game} and klucz = ${key}`;
  return { ok: 0, limit: 1, za: Math.max(0, REA_MS - (w ? w.ms : 0)) };
}

// ---------- gra na żywo ----------
// Wiersze w układzie karty „Odpowiedzi live”: czas, gra, pseudonim, pytanie, wybór, poprawna, punkty, ms, głosowanie, drużyna.
async function liveRaw(sql: Sql, game: string): Promise<unknown[][]> {
  return (await sql`select czas, gra, gracz, i, wybor, ok, pkt, ms, runda, druzyna from qquiz.live where gra = ${game} order by id`)
    .map((r) => [r.czas, r.gra, r.gracz, r.i, r.wybor, r.ok, r.pkt, r.ms, r.runda, r.druzyna]);
}
function liveRows(raw: unknown[][]) {
  const seen: O = {}, out: unknown[][] = [];
  raw.forEach((r) => {
    if (Number(r[3]) < 0) { out.push(r); return; }
    const k = String(r[2]) + '|' + r[3];
    if (seen[k] === undefined) { seen[k] = out.length; out.push(r); }
    else if (String(out[seen[k]][4]) !== String(r[4])) out[seen[k]] = r;
  });
  return out;
}
const bonus = (n: number) => n >= 2 ? Math.min(n - 1, 5) * 100 : 0;
function liveScores(raw: unknown[][], streakOn: boolean) {
  const by: O = {}; let maxI = -1;
  liveRows(raw).forEach((r) => {
    const n = String(r[2]), i = Number(r[3]);
    if (!by[n]) by[n] = { name: n, pts: 0, good: 0, team: '', streak: 0, bonus: 0, lb: {}, ans: {} };
    if (i < 0) { if (r[9]) by[n].team = String(r[9]); return; }
    by[n].pts += Number(r[6]) || 0; by[n].good += Number(r[5]) || 0; by[n].ans[i] = Number(r[5]) || 0;
    if (i > maxI) maxI = i;
  });
  return Object.keys(by).map((k) => {
    const p = by[k]; let st = 0;
    if (streakOn) for (let i = 0; i <= maxI; i++) {
      if (p.ans[i]) { st++; const b = bonus(st); if (b) { p.lb[i] = b; p.bonus += b; } } else if (Object.prototype.hasOwnProperty.call(p.ans, i) || i < maxI) st = 0;
    }
    p.seria = 0; for (let i = maxI; i >= 0 && p.ans[i]; i--) p.seria++;
    p.streak = st; p.pts += p.bonus; delete p.ans;
    return p;
  }).sort((a, b) => b.pts - a.pts);
}
function teamRank(arr: O[], c: C) {
  if (!c.teams.length) return null;
  const by: O = {};
  c.teams.forEach((t) => { by[t] = { team: t, sum: 0, n: 0 }; });
  arr.forEach((p) => { if (p.team && by[p.team]) { by[p.team].sum += p.pts; by[p.team].n++; } });
  return Object.keys(by).map((k) => { const t = by[k]; t.pts = c.teamAvg ? (t.n ? Math.round(t.sum / t.n) : 0) : t.sum; return t; })
    .sort((a, b) => b.pts - a.pts || b.n - a.n);
}
function dist(q: O, rows: unknown[][]) {
  if (q.kind === 'num') return rows.map((r) => Number(r[4])).filter(isFinite).slice(0, 400);
  const d = q.o.map(() => 0);
  rows.forEach((r) => { const k = Number(r[4]); if (k >= 0 && k < d.length) d[k]++; });
  return d;
}
function roundRows(raw: unknown[][], i: number, rnd: number) {
  const by: O = {};
  raw.forEach((r) => { if (Number(r[3]) === i && (Number(r[8]) || 1) === rnd) by[String(r[2])] = r; });
  return Object.keys(by).map((k) => by[k]);
}
async function stateOut(x: X, p: O) {
  const c = x.c, st: O = inIntro(x.k.stan) ? { ...x.k.stan, phase: 'intro' } : x.k.stan, out: O = {
    mode: c.mode, phone: c.phone, time: c.time, change: c.change, title: c.title, sub: c.sub, now: Date.now(),
    game: st.game, phase: st.phase, i: st.i, n: st.ids.length, startedAt: st.startedAt, round: st.round || 1, peer: c.peer,
  };
  let q: O | null = null;
  if (st.i >= 0 && st.i < st.ids.length && ['question', 'discuss', 'reveal', 'ranking'].indexOf(st.phase) >= 0) {
    q = await questionById(x, st.ids[st.i]);
    if (q) out.q = await pubQ(x, q, st.phase === 'reveal' || st.phase === 'ranking');
  }
  const raw = await liveRaw(x.sql, st.game), rk = liveScores(raw, c.streak);
  out.streakOn = c.streak; out.teams = c.teams.length ? c.teams : null;
  const name = p.name ? String(p.name) : '';
  // podium odsłaniane przez prowadzącego: o – odsłonięte miejsca, z – wszystkie
  if (st.phase === 'final' && c.widok.k === 'Podium' && rk.length) { const z = Math.min(3, rk.length); out.podium = { o: Math.min(z, Number(st.odsl) || 0), z }; }
  // zdjęcia: gracz widzi stan swojego ('' brak, 'x' usunięte przez prowadzącego), ekran sali i panel – kto je ma
  out.foto = c.foto ? 1 : 0;
  if (c.foto && (name || p.full)) {
    const by: O = {};
    (await x.sql`select klucz, id from qquiz.foto where gra = ${st.game} and czas > now() - make_interval(hours => ${FOTO_H})`).forEach((r) => { by[r.klucz] = r.id || 'x'; });
    if (name) out.mfot = by[nkey(name)] || '';
    if (p.full) { out.fot = {}; rk.forEach((r) => { const f = by[nkey(r.name)]; if (f && f !== 'x') out.fot[r.name] = f; }); }
  }
  // reakcje: telefon dowiaduje się, że są włączone, a ekran sali dostaje te z ostatnich sekund
  out.reak = c.reak ? 1 : 0;
  if (c.reak && p.full && c.mode === 'live') {
    out.rea = (await x.sql`select nr, gracz, ikona from qquiz.reakcje where gra = ${st.game} and czas > now() - make_interval(secs => ${REA_KEEP}) order by nr`)
      .map((r) => ({ nr: Number(r.nr), n: r.gracz, k: r.ikona }));
  }
  if (name && st.phase === 'question') {
    const mine = raw.filter((r) => String(r[2]) === name.slice(0, 20) && Number(r[3]) === st.i && (Number(r[8]) || 1) === (st.round || 1)).pop();
    if (mine) out.mine = Number(mine[4]);
  }
  if (name) {
    let pos = -1, me: O | null = null;
    rk.forEach((r, k) => { if (r.name === name) { pos = k + 1; me = r; } });
    const m = me as O | null;
    out.me = m ? { pts: m.pts, good: m.good, place: pos, of: rk.length, team: m.team, streak: m.streak } : null;
    if (m && m.team) {
      const tr = teamRank(rk, c) || [];
      tr.forEach((t, k) => { if (t.team === m.team) out.me.tplace = { place: k + 1, of: tr.length, pts: t.pts }; });
    }
    const lr = liveRows(raw);
    if (m && st.phase === 'reveal') {
      const mine = lr.filter((r) => String(r[2]) === name && Number(r[3]) === st.i)[0];
      out.last = mine ? { choice: Number(mine[4]), ok: Number(mine[5]), pts: Number(mine[6]), bonus: m.lb[st.i] || 0 } : null;
    }
    if (st.phase === 'discuss') {
      const m1 = lr.filter((r) => String(r[2]) === name && Number(r[3]) === st.i)[0];
      out.first = m1 ? Number(m1[4]) : null;
    }
  }
  if (p.full) {
    const rows = liveRows(raw);
    out.joined = rk.length;
    out.answered = (st.round || 1) > 1 ? roundRows(raw, st.i, st.round).length : rows.filter((r) => Number(r[3]) === st.i).length;
    if (st.phase === 'lobby' || st.phase === 'intro') out.jingle = c.jingle;
    if (st.phase === 'lobby') { out.names = rk.map((r) => r.name); out.nteam = rk.map((r) => r.team || ''); }
    if (c.teams.length && st.phase !== 'lobby') out.trank = teamRank(rk, c);
    if ((st.phase === 'reveal' || st.phase === 'discuss') && q) {
      out.dist = dist(q, rows.filter((r) => Number(r[3]) === st.i));
      if ((st.round || 1) === 2 || st.phase === 'discuss') out.dist1 = dist(q, roundRows(raw, st.i, 1));
      if (st.phase === 'discuss') delete out.dist;
    }
    if (['reveal', 'ranking', 'break', 'final'].indexOf(st.phase) >= 0) {
      // pp i pr: punkty i miejsce przed ostatnim pytaniem, ok: dobra odpowiedź na nie (ruch w widokach wyników)
      const was: O = {}, good: O = {};
      liveScores(raw.filter((r) => Number(r[3]) < st.i), c.streak).forEach((r, k) => { was[r.name] = { p: r.pts, r: k + 1 }; });
      rows.forEach((r) => { if (Number(r[3]) === st.i && Number(r[5])) good[String(r[2])] = 1; });
      out.rank = rk.slice(0, 20).map((r) => ({ name: r.name, pts: r.pts, good: r.good, team: r.team, streak: r.streak, seria: r.seria, ok: good[r.name] || 0, pp: st.i > 0 && was[r.name] ? was[r.name].p : 0, pr: st.i > 0 && was[r.name] ? was[r.name].r : 0 }));
      out.widok = c.widok;
    }
    if (c.mode === 'free') out.freerank = (await freeRanking(x.sql, x.p, c)).slice(0, 10);
  }
  return out;
}
// Zapis zakończonej gry na żywo do historii (raz na grę).
async function archiveLive(sql: Sql, prow: string, game: string, c: C, nq: number | '') {
  if (!game) return 0;
  return await sql.begin(async (tx) => {
    await tx`select pg_advisory_xact_lock(hashtext(${'qq_arch|' + game}))`;
    const [h] = await tx`select 1 from qquiz.historia where gra = ${game} limit 1`;
    if (h) return 0;
    const arr = liveScores(await liveRaw(tx as unknown as Sql, game), c.streak);
    if (!arr.length) return 0;
    const uids = await uidMap(tx as unknown as Sql, game), when = new Date(idTime(game) || Date.now()), quiz = c.title + (c.sub ? ' · ' + c.sub : '');
    const rows = arr.map((p, i) => ({ prow, czas_gry: when, tryb: 'Na żywo', gra: game, quiz, miejsce: i + 1, pseudonim: p.name, dane: uids[nkey(p.name)] || '', pkt: p.pts, dobre: p.good, lpytan: String(nq) }));
    await tx`insert into qquiz.historia ${tx(rows, 'prow', 'czas_gry', 'tryb', 'gra', 'quiz', 'miejsce', 'pseudonim', 'dane', 'pkt', 'dobre', 'lpytan')}`;
    return rows.length;
  });
}

// ---------- tryb dowolny ----------
async function freeRows(sql: Sql, p: string, c: C) {
  const from = c.freeFrom ? c.freeFrom : new Date(0);
  return (await sql`select id, czas, pseudonim, pkt, dobre, proba from qquiz.wolne where prow = ${p} and czas >= ${from} order by id`)
    .map((r) => ({ name: String(r.pseudonim), key: nkey(r.pseudonim), pts: Number(r.pkt) || 0, good: Number(r.dobre) || 0, att: String(r.proba || ('w' + r.id)) }))
    .filter((r) => r.name);
}
function freeAttempts(key: string, rows: O[]) {
  const seen: O = {}, out: string[] = [];
  rows.forEach((r) => { if (r.key === key && !seen[r.att]) { seen[r.att] = 1; out.push(r.att); } });
  return out;
}
async function freeRanking(sql: Sql, prow: string, c: C) {
  const by: O = {};
  (await freeRows(sql, prow, c)).forEach((r) => {
    const p = by[r.key] || (by[r.key] = { name: r.name, order: [], att: {} });
    if (!p.att[r.att]) { p.att[r.att] = { pts: r.pts, good: r.good }; p.order.push(r.att); }
    else if (r.pts >= p.att[r.att].pts) p.att[r.att] = { pts: r.pts, good: r.good };
  });
  return Object.keys(by).map((k) => {
    const p = by[k]; let pk = p.att[p.order[0]];
    if (c.freeBest) p.order.forEach((a: string) => { if (p.att[a].pts > pk.pts) pk = p.att[a]; });
    return { name: p.name, pts: pk.pts, good: pk.good, tries: p.order.length };
  }).sort((a, b) => b.pts - a.pts);
}

// ---------- Grand Prix ----------
function rounds(k: K) {
  const now = Date.now(), out: O[] = [];
  k.terminarz.forEach((r) => {
    const n = Number(r[0]); if (!n) return;
    const a = local(r[1]), b = local(r[2]), f = str(r[5]).trim(); let st;
    if (f === 'Otwarta' || f === 'Zamknięta') st = f;
    else if (a && now < a.getTime()) st = 'Zaplanowana';
    else if (b && now > b.getTime()) st = 'Zamknięta';
    else st = 'Otwarta';
    out.push({ n, start: a ? a.getTime() : 0, end: b ? b.getTime() : 0, pool: str(r[3]), cnt: Number(r[4]) || 0, status: st });
  });
  return out;
}
const openRound = (k: K) => { const rs = rounds(k).filter((r) => r.status === 'Otwarta'); return rs.length ? rs[rs.length - 1] : null; };
const nextRound = (k: K) => rounds(k).filter((r) => r.status === 'Zaplanowana').sort((a, b) => a.start - b.start)[0] || null;
async function roundQuestions(x: X, round: O) {
  const c = x.c, pool = round.pool && round.pool !== 'Wszystkie' ? round.pool : c.gpPool;
  const qs = (await questions(x, pool === 'Wszystkie' ? '' : pool)).sort((a, b) => a.row - b.row);
  let seed = round.n * 7919 + 13;
  const rnd = () => { seed = (seed * 1664525 + 1013904223) % 4294967296; return seed / 4294967296; };
  for (let i = qs.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)), t = qs[i]; qs[i] = qs[j]; qs[j] = t; }
  return qs.slice(0, round.cnt || c.gpN);
}
async function gpRows(sql: Sql, p: string) {
  return (await sql`select czas, runda, klucz, pseudonim, proba, pkt, dobre from qquiz.gp_odp where prow = ${p} order by id`)
    .map((r) => [r.czas, r.runda, r.klucz, r.pseudonim, r.proba, r.pkt, r.dobre]);
}
async function gpRanking(x: X) {
  const by: O = {}; let maxRound = 0;
  (await gpRows(x.sql, x.p)).forEach((r) => {
    const k = String(r[2]), n = Number(r[1]), pts = Number(r[5]) || 0; if (!k) return;
    if (n > maxRound) maxRound = n;
    const p = by[k] || (by[k] = { name: String(r[3]), key: k, per: {}, total: 0, rounds: 0 });
    if (p.per[n] === undefined) p.per[n] = pts;
    else if (x.c.gpBest && pts > p.per[n]) p.per[n] = pts;
  });
  const arr: O[] & { maxRound?: number } = Object.keys(by).map((k) => {
    const p = by[k]; Object.keys(p.per).forEach((n) => { p.total += p.per[n]; p.rounds++; }); return p;
  });
  arr.sort((a, b) => b.total - a.total || b.rounds - a.rounds);
  rounds(x.k).forEach((r) => { if (r.n > maxRound) maxRound = r.n; });
  arr.maxRound = Math.min(Math.max(maxRound, 1), 20);
  return arr;
}
async function gpPublic(x: X, name: string) {
  const c = x.c, rk = (await gpRanking(x)).slice(0, 30).map((p) => ({ name: p.name, key: p.key, total: p.total, rounds: p.rounds }));
  const out: O = { on: c.gp, name: c.gpName, title: c.title, sub: c.sub, change: c.change, best: c.gpBest, limit: c.gpLimit, time: c.time, now: Date.now(), rank: rk.slice(0, 20) };
  const r = openRound(x.k), nx = nextRound(x.k);
  if (c.gp && r) {
    out.round = { n: r.n, end: r.end, start: r.start, count: (await roundQuestions(x, r)).length };
    if (name) {
      const [{ n }] = await x.sql`select count(*)::int as n from qquiz.gp_odp where prow = ${x.p} and runda = ${r.n} and klucz = ${nkey(name)}`;
      out.tries = n;
    }
  }
  if (c.gp && !r && nx) out.next = { n: nx.n, start: nx.start };
  if (name) rk.forEach((p, i) => { if (p.key === nkey(name)) out.me = { total: p.total, place: i + 1, rounds: p.rounds, of: rk.length }; });
  return out;
}
async function gpQuestions(x: X) {
  const r = openRound(x.k);
  if (!x.c.gp || !r) return { ok: 0, closed: 1 };
  const qs = await roundQuestions(x, r), out = [];
  for (const q of qs) out.push(await pubQ(x, q, false));
  return { ok: 1, round: r.n, end: r.end, time: x.c.time, change: x.c.change, questions: out };
}
async function gpSubmit(x: X, p: O) {
  const c = x.c, r = openRound(x.k);
  if (!c.gp || !r) return { ok: 0, closed: 1 };
  if (Number(p.round) !== r.n) return { ok: 0, closed: 1 };
  const name = String(p.name || '').trim().slice(0, 20), key = nkey(name);
  if (!key || !p.tok) return { ok: 0 };
  const qs = await roundQuestions(x, r);
  const det: O[] = [];
  const res = await x.sql.begin(async (tx) => {
    const t = tx as unknown as Sql;
    await tx`select pg_advisory_xact_lock(hashtext(${'qq_gp|' + x.p + '|' + key}))`;
    if (!(await claim(t, x.p, pk(x.p, 'gp'), name, p.tok)).ok) return { ok: 0, taken: 1 };
    const [{ n: tries }] = await tx`select count(*)::int as n from qquiz.gp_odp where prow = ${x.p} and runda = ${r.n} and klucz = ${key}`;
    if (tries >= c.gpLimit) return { ok: 0, limit: 1 };
    const a = String(p.a || '').split(','), m = String(p.m || '').split(',');
    let pts = 0, good = 0, gst = 0;
    for (let i = 0; i < qs.length; i++) {
      const q = qs[i], raw = a[i] === undefined ? '' : String(a[i]);
      let ch: number | null = raw === '' ? NaN : num(raw);
      if (!isFinite(ch as number)) ch = q.kind === 'num' ? null : -1;
      const ms = Math.min(c.time * 1000, Math.max(0, Number(m[i]) || 0));
      const sc = ch === null ? { ok: 0, pts: 0 } : score(q, ch, ms, c.time); let bon = 0;
      if (sc.ok) { good++; gst++; bon = c.streak ? bonus(gst) : 0; } else gst = 0;
      pts += sc.pts + bon;
      det.push({ bonus: bon, ch, c: q.c, ok: sc.ok, kind: q.kind, val: q.val, tol: q.tol, expl: q.expl, cap: q.cap || (await mediaFor(x, q)).auto || '' });
    }
    await tx`insert into qquiz.gp_odp (prow, runda, klucz, pseudonim, proba, pkt, dobre) values (${x.p}, ${r.n}, ${key}, ${name}, ${tries + 1}, ${pts}, ${good})`;
    return { ok: 1, pts, good, n: qs.length, attempt: tries + 1, left: Math.max(0, c.gpLimit - tries - 1) };
  });
  if (!res.ok) return res;
  const rk = await gpRanking(x); let place = 0, tot = 0;
  rk.forEach((v, i) => { if (v.key === key) { place = i + 1; tot = v.total; } });
  return { ...res, details: det, total: tot, place, of: rk.length };
}

// ---------- PIN prowadzącego ----------
// Limit prób osobny dla każdego quizu (probaPin w _shared/wspolne.ts); brak PIN-u zamyka panel i ekran TV.
async function pinErr(x: X, d: O): Promise<O | null> {
  if (!x.k.pin.h) return { ok: 0, error: 'Nie ustawiono PIN-u prowadzącego (panel: Ustawienia).' };
  const r = await probaPin(x.sql, { mod: 'qq_pin|' + x.p, ip: String(d._ip), dev: d.dev, pin: String(d.pin ?? '').trim(), konta: [{ konto: '', h: x.k.pin.h }] });
  return r === 'limit' ? { ok: 0, error: ZA_DUZO } : r ? null : { ok: 0, error: 'pin' };
}

// ---------- komendy ekranu TV (gra na żywo) ----------
async function host(x: X, d: O) {
  const pe = await pinErr(x, d); if (pe) return pe;
  const c = x.c, cmd = d.cmd, now = Date.now();
  const picked = cmd === 'start' ? await pick(x, 'g' + now) : [], ids0 = picked.map((q) => q.id);
  let prevGame = '', prevN: number | '' = '';
  const r: O = await x.sql.begin(async (tx) => {
    await tx`insert into qquiz.kv (klucz, v) values (${pk(x.p, 'stan')}, ${tx.json(x.k.stan)}) on conflict do nothing`;
    const [row] = await tx`select v from qquiz.kv where klucz = ${pk(x.p, 'stan')} for update`;
    let st: O = row.v;
    if (cmd === 'reset') {
      prevGame = st.game; prevN = st.ids.length;
      st = { game: newId('g', x.p, now), phase: 'lobby', i: -1, ids: [], startedAt: 0 };
    } else if (cmd === 'start') {
      if (!ids0.length) return { ok: 0, error: 'brak pytań' };
      st.ids = ids0; st.i = 0; st.phase = 'question'; st.startedAt = now + (INTRO_MS[c.jingle] || 0); st.round = 1;
      // migawka pytań do zakładki „Wyniki” (analiza pytań działa także po późniejszej zmianie treści)
      const pyt = picked.map((q) => ({ id: q.id, q: q.q, o: q.o, kind: q.kind, c: q.c, val: q.val, tol: q.tol, cat: q.cat }));
      await tx`insert into qquiz.gry (prow, gra, quiz, pyt) values (${x.p}, ${st.game}, ${c.title + (c.sub ? ' · ' + c.sub : '')}, ${tx.json(pyt)})
        on conflict (gra) do update set pyt = excluded.pyt, quiz = excluded.quiz, czas = now()`;
    } else if (cmd === 'skip' || (inIntro(st) && (cmd === 'next' || cmd === 'reveal' || cmd === 'discuss'))) { if (inIntro(st)) st.startedAt = now; }
    else if (cmd === 'reveal') { if (st.phase === 'question' || st.phase === 'discuss') st.phase = 'reveal'; }
    else if (cmd === 'discuss') { if (st.phase === 'question' && (st.round || 1) === 1) st.phase = 'discuss'; }
    else if (cmd === 'revote') { if (st.phase === 'discuss') { st.phase = 'question'; st.round = 2; st.startedAt = now; } }
    else if (cmd === 'break') { if (st.phase === 'reveal' || st.phase === 'ranking') st.phase = 'break'; }
    else if (cmd === 'ranking') { if (st.phase === 'reveal') st.phase = 'ranking'; }
    else if (cmd === 'next') { if (st.i + 1 < st.ids.length) { st.i++; st.phase = 'question'; st.startedAt = now; st.round = 1; } else if (st.phase !== 'final') { st.phase = 'final'; st.odsl = 0; } }
    else if (cmd === 'odslon') { if (st.phase === 'final') st.odsl = Math.min(3, (Number(st.odsl) || 0) + 1); }
    else if (cmd === 'final') { if (st.phase !== 'final') { st.phase = 'final'; st.odsl = 0; } }
    await tx`update qquiz.kv set v = ${tx.json(st)}, zmiana = now() where klucz = ${pk(x.p, 'stan')}`;
    return { ok: 1, phase: st.phase, i: st.i, st };
  });
  if (!r.ok) return r;
  try {
    if (prevGame) { await x.sql`delete from qquiz.reakcje where gra = ${prevGame}`; await fotoPurge(x.sql); await archiveLive(x.sql, x.p, prevGame, c, prevN); }
    if (r.st.phase === 'final') await archiveLive(x.sql, x.p, r.st.game, c, r.st.ids.length);
  } catch (e) { console.error(e); }
  return { ok: 1, phase: r.phase, i: r.i };
}

// ---------- głosowanie i opinie ----------
async function ptopics(x: X, set: string) {
  const out: O[] = [];
  (await x.prows()).forEach((it) => {
    const r = it.v as string[];
    if (!r[2] || String(r[9]).toUpperCase() === 'NIE') return;
    if (set && set !== 'Wszystkie' && str(r[0]).trim() !== set) return;
    const t = { id: it.id, row: it.row, set: str(r[0]).trim(), kind: pkind(r[1]), t: str(r[2]).trim(), o: r.slice(3, 9).map(str).map((v) => v.trim()).filter((v) => v) };
    if (t.kind !== 'opin' && t.o.length < 2) return;
    out.push(t);
  });
  return out;
}
const ptopicById = async (x: X, id: number) => (await ptopics(x, 'Wszystkie')).find((t) => t.id === Number(id)) || null;
// Odpowiedzi bieżącej strony: [kod, rodzaj, wartość, id opinii, ukryta, głosujący]
async function pRows(sql: Sql, sid: string, i: number) {
  return (await sql`select tok, rodzaj, wartosc, cid, ukryta, kto from qquiz.ankiety_odp where sesja = ${sid} and i = ${i} order by id`)
    .map((r) => [String(r.tok), String(r.rodzaj), String(r.wartosc), String(r.cid), r.ukryta ? 1 : 0, String(r.kto)]);
}
function pAgg(t: O, rows: unknown[][]) {
  if (t.kind !== 'opin') {
    const last: O = {}, who: O = {}, d = t.o.map(() => 0), names: string[][] = t.o.map(() => []);
    rows.forEach((r) => { if (r[1] === 'G') { last[r[0] as string] = Number(r[2]); who[r[0] as string] = r[5]; } });
    Object.keys(last).forEach((k) => { const v = last[k]; if (v >= 0 && v < d.length) { d[v]++; if (who[k]) names[v].push(who[k]); } });
    const out: O = { counts: d, voters: Object.keys(last).length };
    if (t.kind === 'open') out.names = names.map((a) => a.sort((p, q) => p.localeCompare(q, 'pl')));
    return out;
  }
  const ops = rows.filter((r) => r[1] === 'O' && !r[4]).map((r) => ({ id: r[3], text: r[2] }));
  return { opinions: ops.slice(-300), authors: Object.keys(rows.reduce((m: O, r) => { if (r[1] === 'O') m[r[0] as string] = 1; return m; }, {})).length, total: ops.length };
}
async function pStateOut(x: X, p: O) {
  const ps = x.k.pstan, out: O = { mode: x.c.mode, sid: ps.sid, phase: ps.phase, i: ps.i, n: ps.ids.length, now: Date.now() };
  if (ps.phase === 'topic' && ps.i >= 0 && ps.i < ps.ids.length) {
    const t = await ptopicById(x, ps.ids[ps.i]);
    if (t) {
      out.t = { kind: t.kind, t: t.t, o: t.o };
      const rows = await pRows(x.sql, ps.sid, ps.i), agg: O = pAgg(t, rows);
      out.agg = p.full ? agg : (t.kind !== 'opin' ? { voters: agg.voters } : { authors: agg.authors });
      if (p.tok) {
        const mine = rows.filter((r) => r[0] === String(p.tok));
        if (t.kind !== 'opin') { const g = mine.filter((r) => r[1] === 'G').pop(); out.mine = g ? Number(g[2]) : null; }
        else out.mine = mine.filter((r) => r[1] === 'O').length;
      }
    }
  }
  return out;
}
async function pAnswer(x: X, d: O) {
  const ps = x.k.pstan, tok = String(d.tok || '').slice(0, 60);
  if (!tok) return { ok: 0 };
  if (ps.phase !== 'topic' || String(d.sid) !== ps.sid || Number(d.i) !== ps.i) return { ok: 0, late: 1 };
  const t = await ptopicById(x, ps.ids[ps.i]);
  if (!t) return { ok: 0 };
  if (d.type === 'pvote') {
    const ch = Number(d.choice);
    if (t.kind === 'opin' || !(ch >= 0 && ch < t.o.length && ch === Math.floor(ch))) return { ok: 0 };
    const who = t.kind === 'open' ? String(d.who || '').replace(/\s+/g, ' ').trim().slice(0, 60) : '';
    if (t.kind === 'open' && who.length < 3) return { ok: 0, who: 1 };
    await x.sql`insert into qquiz.ankiety_odp (prow, sesja, i, tok, rodzaj, wartosc, kto) values (${x.p}, ${ps.sid}, ${ps.i}, ${tok}, 'G', ${String(ch)}, ${who})`;
    return { ok: 1 };
  }
  const text = String(d.text || '').replace(/\s+/g, ' ').trim().slice(0, PMAXLEN), cid = String(d.cid || '').slice(0, 40);
  if (t.kind !== 'opin' || !text || !cid) return { ok: 0 };
  return await x.sql.begin(async (tx) => {
    await tx`select pg_advisory_xact_lock(hashtext(${'qq_op|' + tok}))`;
    const [dup] = await tx`select 1 from qquiz.ankiety_odp where prow = ${x.p} and cid = ${cid} limit 1`;
    if (dup) return { ok: 1, dup: 1 };
    const [{ n }] = await tx`select count(*)::int as n from qquiz.ankiety_odp where sesja = ${ps.sid} and i = ${ps.i} and tok = ${tok} and rodzaj = 'O'`;
    if (n >= PMAXOP) return { ok: 0, limit: 1 };
    await tx`insert into qquiz.ankiety_odp (prow, sesja, i, tok, rodzaj, wartosc, cid) values (${x.p}, ${ps.sid}, ${ps.i}, ${tok}, 'O', ${text}, ${cid})`;
    return { ok: 1 };
  });
}
async function pHost(x: X, d: O) {
  const pe = await pinErr(x, d); if (pe) return pe;
  const cmd = d.cmd;
  if (cmd === 'phide') {
    const oid = String(d.oid || '');
    if (oid) await x.sql`update qquiz.ankiety_odp set ukryta = true where id = (select id from qquiz.ankiety_odp where prow = ${x.p} and cid = ${oid} order by id limit 1)`;
    return { ok: 1 };
  }
  const ids0 = cmd === 'pstart' ? (await ptopics(x, x.c.pset)) : [];
  return await x.sql.begin(async (tx) => {
    await tx`insert into qquiz.kv (klucz, v) values (${pk(x.p, 'pstan')}, ${tx.json(x.k.pstan)}) on conflict do nothing`;
    const [row] = await tx`select v from qquiz.kv where klucz = ${pk(x.p, 'pstan')} for update`;
    let ps: O = row.v;
    if (cmd === 'pstart') {
      if (!ids0.length) return { ok: 0, error: 'Brak aktywnych tematów w zestawie „' + x.c.pset + '”.' };
      ps = { sid: newId('p', x.p), phase: 'topic', i: 0, ids: ids0.map((t) => t.id) };
      const now = new Date(), rows = ids0.map((t, i) => ({ prow: x.p, sesja: ps.sid, czas: now, nazwa: '', zestaw: x.c.pset, nr: i + 1, rodzaj: KIND_NAME[t.kind], temat: t.t, opcje: t.o.join(' | ') }));
      await tx`insert into qquiz.historia_glos ${tx(rows, 'prow', 'sesja', 'czas', 'nazwa', 'zestaw', 'nr', 'rodzaj', 'temat', 'opcje')}`;
    } else if (cmd === 'pnext') { if (ps.phase === 'topic') { if (ps.i + 1 < ps.ids.length) ps.i++; else ps.phase = 'end'; } }
    else if (cmd === 'pprev') { if (ps.phase === 'end') ps.phase = 'topic'; else if (ps.i > 0) ps.i--; }
    else if (cmd === 'pend') ps.phase = 'end';
    else if (cmd === 'preset') ps = { sid: newId('p', x.p), phase: 'lobby', i: -1, ids: [] };
    else return { ok: 0 };
    await tx`update qquiz.kv set v = ${tx.json(ps)}, zmiana = now() where klucz = ${pk(x.p, 'pstan')}`;
    return { ok: 1, phase: ps.phase, i: ps.i };
  });
}
// Historia sesji głosowań: spis tematów (historia_glos) i odpowiedzi; sesje sprzed spisu z samych odpowiedzi.
async function pHistAll(x: X) {
  const ses: O = {}, order: string[] = [];
  const S = (sid: string) => { if (!ses[sid]) { ses[sid] = { sid, start: 0, name: '', set: '', topics: {}, first: 0, last: 0, logged: false }; order.push(sid); } return ses[sid]; };
  (await x.sql`select sesja, czas, nazwa, zestaw, nr, rodzaj, temat, opcje from qquiz.historia_glos where prow = ${x.p} order by id`).forEach((r) => {
    const sid = String(r.sesja); if (!sid) return;
    const s = S(sid); s.logged = true;
    if (r.czas) s.start = new Date(r.czas).getTime();
    if (r.nazwa) s.name = String(r.nazwa); if (r.zestaw) s.set = String(r.zestaw);
    const i = Number(r.nr) - 1; if (i < 0) return;
    s.topics[i] = { i, kind: pkind(r.rodzaj), t: String(r.temat), o: String(r.opcje || '').split('|').map((v) => v.trim()).filter(String) };
  });
  const cur = x.k.pstan;
  if (cur.ids && cur.ids.length && !ses[cur.sid]) {
    const y = S(cur.sid); y.start = idTime(cur.sid);
    for (let i = 0; i < cur.ids.length; i++) { const t = await ptopicById(x, cur.ids[i]); if (t) y.topics[i] = { i, kind: t.kind, t: t.t, o: t.o }; }
  }
  (await x.sql`select czas, sesja, i, tok, rodzaj, wartosc, cid, ukryta, kto from qquiz.ankiety_odp where prow = ${x.p} order by id`).forEach((q) => {
    const r = [q.czas, q.sesja, q.i, q.tok, q.rodzaj, q.wartosc, q.cid, q.ukryta ? 'TAK' : '', q.kto];
    const sid = String(r[1]); if (!sid || /^p0(_|$)/.test(sid)) return;
    const s = S(sid), i = Number(r[2]), tm = r[0] ? new Date(r[0]).getTime() : 0;
    if (tm) { if (!s.first || tm < s.first) s.first = tm; if (tm > s.last) s.last = tm; }
    let t = s.topics[i];
    if (!t) t = s.topics[i] = { i, kind: String(r[4]) === 'O' ? 'opin' : 'vote', t: 'Temat nr ' + (i + 1) + ' (treść nieznana: sesja sprzed zapisu historii)', o: [], unknown: 1 };
    (t.rows || (t.rows = [])).push(r);
  });
  return order.map((sid) => {
    const s = ses[sid]; if (!s.start) s.start = s.first || idTime(sid);
    const ts = Object.keys(s.topics).map(Number).sort((a, b) => a - b).map((i) => pHistTopic(s.topics[i]));
    const people: O = {}; ts.forEach((t) => { (t._who || []).forEach((w: string) => { people[w] = 1; }); delete t._who; });
    return { sid, start: s.start, name: s.name, set: s.set, logged: s.logged, topics: ts, people: Object.keys(people).length, answers: ts.reduce((a, t) => a + (t.kind === 'opin' ? t.total : t.voters), 0) };
  }).filter((s) => s.topics.length).sort((a, b) => b.start - a.start);
}
function pHistTopic(t: O) {
  const rows: unknown[][] = t.rows || [], out: O = { i: t.i, kind: t.kind, t: t.t, o: t.o.slice(), unknown: t.unknown ? 1 : 0 }, who: O = {};
  rows.forEach((r) => { who[String(r[3])] = 1; });
  out._who = Object.keys(who);
  if (t.kind !== 'opin') {
    const last: O = {}, nm: O = {};
    rows.forEach((r) => { if (String(r[4]) === 'G') { last[String(r[3])] = Number(r[5]); nm[String(r[3])] = String(r[8] || ''); } });
    const mx = Object.keys(last).reduce((m, k) => Math.max(m, last[k] + 1), 0);
    while (out.o.length < mx) out.o.push('Opcja ' + (out.o.length + 1));
    out.counts = out.o.map(() => 0);
    if (t.kind === 'open') out.names = out.o.map(() => []);
    Object.keys(last).forEach((k) => { const v = last[k]; if (v >= 0 && v < out.counts.length) { out.counts[v]++; if (out.names && nm[k]) out.names[v].push(nm[k]); } });
    out.voters = Object.keys(last).length;
  } else {
    out.opinions = rows.filter((r) => String(r[4]) === 'O').map((r) => ({ text: String(r[5]).replace(/^'/, ''), at: r[0] ? new Date(r[0] as string).getTime() : 0, hidden: String(r[7]) === 'TAK' ? 1 : 0 }));
    out.total = out.opinions.filter((o: O) => !o.hidden).length;
    out.authors = out._who.length;
  }
  return out;
}

// ---------- panel #admin ----------
function admSettings(k: K) {
  return k.ustawienia.map((o) => {
    if (o.section !== undefined) return { section: o.section };
    const r: O = { label: o.label, value: o.label === PIN_LABEL ? '' : str(o.value), row: o.row };
    if (o.cats) { r.opts = ['Wszystkie', ...k.kategorie]; r.strict = !!o.strict; }
    else if (Array.isArray(o.opts)) { r.opts = o.opts; r.strict = !!o.strict; }
    if (o.kind) r.kind = o.kind;
    if (o.readonly) r.readonly = true;
    return r;
  });
}
const gameActive = (k: K) => ['question', 'reveal', 'ranking', 'break'].indexOf(k.stan.phase) >= 0;
const pActive = (k: K) => k.pstan.phase === 'topic';
// Pytania użyte w grach na żywo: pokazane na ekranie, czyli do ostatniego pytania z odpowiedzią (w bieżącej grze do bieżącego).
// Rozpoznawane po id albo, po ponownym wczytaniu listy z pliku, po treści. Zwraca funkcję: wiersz → czas ostatniej gry albo 0.
async function usedQuestions(x: X) {
  const st = x.k.stan, cur = st.phase !== 'lobby' && !inIntro(st) ? st.i : -1, by: O = {};
  (await x.sql`select p.v->>'id' id, p.v->>'q' q, max(g.czas) czas from qquiz.gry g
      left join (select gra, max(i) i from qquiz.live where prow = ${x.p} group by gra) l on l.gra = g.gra
      cross join lateral jsonb_array_elements(g.pyt) with ordinality p(v, nr)
      where g.prow = ${x.p} and p.nr - 1 <= greatest(coalesce(l.i, -1), case when g.gra = ${st.game} then ${cur}::int else -1 end)
      group by 1, 2`).forEach((r) => {
    const t = new Date(r.czas).getTime();
    for (const k of ['i' + r.id, 'q' + nkey(r.q)]) by[k] = Math.max(by[k] || 0, t);
  });
  return (r: O): number => Math.max(by['i' + r.id] || 0, by['q' + nkey(r.v[1])] || 0);
}
async function admLoad(x: X) {
  const c = x.c, st = x.k.stan, rows = await x.qrows(), prows = await x.prows(), used = await usedQuestions(x);
  const rowOf = (list: O[], id: number) => (list.find((r) => r.id === id) || {}).row;
  return {
    ok: 1, settings: admSettings(x.k), categories: x.k.kategorie.slice(), questions: rows.map((r) => ({ row: r.row, id: r.id, v: r.v, u: used(r) })),
    media: Object.keys(x.k.folder).filter((n) => /\.[a-z0-9]{2,5}$/.test(n)).sort(),
    topics: prows.map((r) => ({ row: r.row, v: r.v })), pgame: { phase: x.k.pstan.phase, i: x.k.pstan.i, n: x.k.pstan.ids.length },
    puse: (await ptopics(x, c.pset)).map((t) => t.row),
    game: { phase: st.phase, i: st.i, n: st.ids.length, active: gameActive(x.k) },
    use: (await pick(x, 'g' + Date.now())).map((q) => rowOf(rows, q.id)), random: c.random, title: c.title, sub: c.sub, swieta: x.k.swieta,
    weakPin: c.pinLen < 8, wlasc: x.p ? 0 : 1, imp: 1, gexp: 0, wyn: 1, uzyte: 1,
  };
}
async function admSet(x: X, changes: O[]) {
  const by: O = {}; x.k.ustawienia.forEach((o) => { if (o.label) by[o.label] = o; });
  const list = admSettings(x.k), byOpts: O = {}; list.forEach((o: O) => { if (o.label) byOpts[o.label] = o; });
  for (const ch of changes) {
    const o = by[ch.label], v = String(ch.value === undefined ? '' : ch.value).trim(), oo = byOpts[ch.label];
    if (!o || o.readonly) return { ok: 0, error: 'Nie można zmienić ustawienia: ' + ch.label };
    if (oo.strict && oo.opts && oo.opts.indexOf(v) < 0) return { ok: 0, error: 'Niedozwolona wartość „' + v + '” dla: ' + ch.label };
    if (o.label === PIN_LABEL && !/^\d{4,12}$/.test(v)) return { ok: 0, error: 'PIN musi mieć od 4 do 12 cyfr (zalecane co najmniej 8).' };
    if (o.kind === 'datetime' && v && !/^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$/.test(v)) return { ok: 0, error: 'Data w formacie RRRR-MM-DD GG:MM: ' + ch.label };
  }
  for (const ch of changes) {
    const v = String(ch.value === undefined ? '' : ch.value).trim();
    if (ch.label === PIN_LABEL) { await putKv(x.sql, x.p, 'pin', { h: await hashPin(v), n: v.length }); await log(x.sql, M, 'panel', 'zmiana PIN-u', x.p); }
    else by[ch.label].value = v;
  }
  await putKv(x.sql, x.p, 'ustawienia', x.k.ustawienia);
  if (changes.some((ch) => ch.label === FOTO_LABEL && String(ch.value) !== 'Włączone')) await x.sql`delete from qquiz.foto where gra = ${x.k.stan.game}`;
  return { ok: 1 };
}
// Normalizacja pytania z panelu (te same zasady co w Apps Script).
export function normQ(src: unknown[]): { v?: string[]; error?: string } {
  const v = (src || []).slice(0, QCOLS).map((s) => String(s === undefined || s === null ? '' : s).trim());
  while (v.length < QCOLS) v.push('');
  if (!v[0]) return { error: 'Podaj kategorię.' };
  if (!v[1]) return { error: 'Podaj treść pytania.' };
  const kind = kindOf(v[11]);
  v[11] = kind === 'tf' ? 'Prawda/Fałsz' : (kind === 'num' ? 'Liczba' : 'A–D');
  if (kind === 'num') {
    if (!isFinite(num(v[13]))) return { error: 'Podaj poprawną wartość liczbową.' };
    if (v[14] !== '' && !(num(v[14]) >= 0)) return { error: 'Tolerancja musi być liczbą nieujemną.' };
    v[13] = String(num(v[13])); v[14] = v[14] === '' ? '' : String(num(v[14]));
    v[2] = v[3] = v[4] = v[5] = v[6] = '';
  } else {
    v[13] = v[14] = '';
    if (kind === 'tf') { v[2] = v[2] || 'Prawda'; v[3] = v[3] || 'Fałsz'; v[4] = v[5] = ''; }
    else for (let k = 2; k <= 5; k++) if (!v[k]) return { error: 'Uzupełnij odpowiedź ' + 'ABCD'[k - 2] + '.' };
    v[6] = v[6].toUpperCase();
    if ((kind === 'tf' ? 'AB' : 'ABCD').indexOf(v[6]) < 0 || v[6].length !== 1) return { error: 'Wskaż poprawną odpowiedź.' };
  }
  v[7] = v[7].toUpperCase() === 'NIE' ? 'NIE' : 'TAK';
  if (['Tekst', 'Zdjęcie', 'Muzyka'].indexOf(v[8]) < 0) v[8] = 'Tekst';
  if (v[8] !== 'Tekst' && !v[9]) return { error: 'Pytanie typu ' + v[8] + ' wymaga źródła (plik, adres albo „wykonawca – tytuł”).' };
  return { v: v.map(esc1) };
}
export function normP(src: unknown[]): { v?: string[]; error?: string } {
  const v = (src || []).slice(0, PCOLS).map((s) => String(s === undefined || s === null ? '' : s).trim());
  while (v.length < PCOLS) v.push('');
  v[1] = KIND_NAME[pkind(v[1])];
  v[9] = v[9].toUpperCase() === 'NIE' ? 'NIE' : 'TAK';
  if (!v[0]) v[0] = 'Ogólny';
  if (!v[2]) return { error: 'Podaj temat.' };
  if (v[1] !== 'Opinia') {
    const opts = v.slice(3, 9).filter((s) => s);
    if (opts.length < 2) return { error: 'Głosowanie wymaga co najmniej dwóch opcji.' };
    for (let k = 3; k < 9; k++) v[k] = opts[k - 3] || '';
  } else for (let j = 3; j < 9; j++) v[j] = '';
  return { v: v.map(esc1) };
}
// Wspólne operacje na liście (pytania albo tematy): sprawdzenie „wiersza”, wstawienie, przesunięcie, przenumerowanie.
type L = { tab: 'pytania' | 'ankiety'; col: number; what: string; gone: string };
const LQ: L = { tab: 'pytania', col: 1, what: 'Pytanie', gone: 'zmieniło się' };
const LP: L = { tab: 'ankiety', col: 2, what: 'Temat', gone: 'zmienił się' };
function checkRow(l: L, list: O[], row: unknown, orig: unknown): { it?: O; error?: string } {
  const r = Number(row), it = list[r - 2];
  if (!(r >= 2) || !it) return { error: l.what + ' nie istnieje (wiersz ' + r + ').' };
  if (String(it.v[l.col]).replace(/^'/, '') !== String(orig).replace(/^'/, '') && String(it.v[l.col]) !== String(orig)) return { error: l.what + ' w wierszu ' + r + ' ' + l.gone + ' w międzyczasie. Odśwież listę.' };
  return { it };
}
async function renumber(sql: Sql, p: string, l: L) {
  await sql.unsafe(`update qquiz.${l.tab} p set poz = s.n from (select id, row_number() over (order by poz, id) as n from qquiz.${l.tab} where prow = $1) s where p.id = s.id and p.poz <> s.n`, [p]);
}
async function listSave(x: X, l: L, d: O, v: string[], busy: boolean, busyMsg: string) {
  const list = l.tab === 'pytania' ? await x.qrows() : await x.prows(), row = Number(d.row) || 0;
  if (row) {
    const ch = checkRow(l, list, row, d.orig); if (ch.error) return { ok: 0, error: ch.error };
    await x.sql.unsafe(`update qquiz.${l.tab} set v = $1 where id = $2`, [x.sql.json(v) as never, ch.it!.id]);
    return { ok: 1, row };
  }
  const after = Number(d.after) || 0;
  let poz: number;
  if (after >= 2 && after < list.length + 1) {
    if (busy) return { ok: 0, error: busyMsg };
    poz = after - 1 + 0.5;   // po przenumerowaniu poz = miejsce na liście (1, 2, …)
  } else poz = list.length + 1;
  await renumber(x.sql, x.p, l);
  await x.sql.unsafe(`insert into qquiz.${l.tab} (poz, v, prow) values ($1, $2, $3)`, [poz, x.sql.json(v) as never, x.p]);
  await renumber(x.sql, x.p, l);
  return { ok: 1, row: after >= 2 && after < list.length + 1 ? after + 1 : list.length + 2 };
}
async function listShift(x: X, l: L, d: O, kind: 'delete' | 'move') {
  const list = l.tab === 'pytania' ? await x.qrows() : await x.prows(), row = Number(d.row), ch = checkRow(l, list, row, d.orig);
  if (ch.error) return { ok: 0, error: ch.error };
  if (kind === 'delete') { await x.sql.unsafe(`delete from qquiz.${l.tab} where id = $1`, [ch.it!.id]); await renumber(x.sql, x.p, l); return { ok: 1 }; }
  const to = Number(d.to) || (row + (Number(d.dir) < 0 ? -1 : 1));
  if (to < 2 || to > list.length + 1 || to === row) return { ok: 1 };
  await renumber(x.sql, x.p, l);
  await x.sql.unsafe(`update qquiz.${l.tab} set poz = $1 where id = $2`, [(to - 1) + (row < to ? 0.5 : -0.5), ch.it!.id]);
  await renumber(x.sql, x.p, l);
  return { ok: 1 };
}
async function addCategory(x: X, cat: string) {
  if (!cat || cat === 'Wszystkie' || x.k.kategorie.indexOf(cat) >= 0) return;
  x.k.kategorie.push(cat);
  await putKv(x.sql, x.p, 'kategorie', x.k.kategorie);
}
// Wczytanie wielu pytań lub tematów (plik XLSX/CSV z panelu albo karta arkusza): dopisanie na końcu albo zastąpienie listy.
async function bulk(x: X, l: L, rows: unknown[][], mode: string, strict: boolean) {
  const isQ = l.tab === 'pytania', vals: string[][] = [], errs: string[] = [];
  (Array.isArray(rows) ? rows : []).forEach((r, k) => {
    if (!Array.isArray(r) || r.every((s) => s === '' || s === null || s === undefined)) return;
    const cells = r.map(cell);
    if (k === 0 && /^(pytanie|temat)$/i.test(String(cells[isQ ? 1 : 2]).trim())) return;   // wiersz nagłówków
    if (strict) { const n = isQ ? normQ(cells) : normP(cells); if (n.error) errs.push('wiersz ' + (k + 1) + ': ' + n.error); else vals.push(n.v!); }
    else { const v = cells.slice(0, isQ ? QCOLS : PCOLS); while (v.length < (isQ ? QCOLS : PCOLS)) v.push(''); vals.push(v); }
  });
  if (errs.length) return { ok: 0, error: 'Nie wczytano niczego. Popraw ' + (errs.length === 1 ? 'błąd' : 'błędy') + ' w pliku: ' + errs.slice(0, 5).join('; ') + (errs.length > 5 ? ' (i ' + (errs.length - 5) + ' więcej)' : '') + '.' };
  if (!vals.length) return { ok: 0, error: 'W pliku nie ma ' + (isQ ? 'pytań' : 'tematów') + '.' };
  if (mode === 'replace') {
    if (isQ ? gameActive(x.k) : pActive(x.k)) return { ok: 0, error: isQ ? 'Trwa gra na żywo. Listę pytań można zastąpić w lobby albo po wyniku końcowym.' : 'Trwa sesja głosowania. Listę tematów można zastąpić przed startem albo po zakończeniu.' };
    await x.sql.unsafe(`delete from qquiz.${l.tab} where prow = $1`, [x.p]);
  }
  const [{ m }] = await x.sql.unsafe(`select coalesce(max(poz), 0) as m from qquiz.${l.tab} where prow = $1`, [x.p]);
  const recs = vals.map((v, i) => ({ prow: x.p, poz: Number(m) + i + 1, v: x.sql.json(v as never) }));
  for (let i = 0; i < recs.length; i += 500) await x.sql`insert into ${x.sql('qquiz.' + l.tab)} ${x.sql(recs.slice(i, i + 500), 'prow', 'poz', 'v')}`;
  if (isQ) for (const v of vals) await addCategory(x, v[0]);
  return { ok: 1, n: vals.length };
}

const PTICKET = 'Bilet wyjścia';
const PTICKET_TOPICS = [
  ['Głosowanie', 'Jak pewnie czujesz się z dzisiejszym materiałem?', '1 – zupełnie niejasne', '2', '3', '4', '5 – wszystko jasne'],
  ['Głosowanie', 'Tempo zajęć', 'Za wolne', 'W sam raz', 'Za szybkie'],
  ['Opinia', 'Co było dziś najmniej jasne?'],
];
async function admPTicket(x: X, d: O) {
  const have = (await x.prows()).some((r) => String(r.v[0]).trim() === PTICKET);
  if (!have) {
    if (pActive(x.k)) return { ok: 0, error: 'Trwa sesja głosowania. Szablon można dodać przed startem albo po zakończeniu sesji.' };
    const rows = PTICKET_TOPICS.map((t) => { const v = [PTICKET, t[0], t[1], ...t.slice(2)]; while (v.length < PCOLS - 1) v.push(''); v.push('TAK'); return v; });
    const r = await bulk(x, LP, rows, 'append', false); if (!r.ok) return r;
  }
  if (d.activate) { const r = await admSet(x, [{ label: 'Zestaw głosowań i opinii', value: PTICKET }]); if (!r.ok) return r; }
  return { ok: 1 };
}

async function admin(x: X, d: O): Promise<O> {
  const pe = await pinErr(x, d); if (pe) return pe;
  const op = d.op;
  if (op === 'load') {
    if (x.p) await x.sql`update qquiz.prowadzacy set ostatnio = now() where kod = ${x.p} and (ostatnio is null or ostatnio < now() - interval '10 minutes')`;
    return await admLoad(x);
  }
  if (x.p && (op === 'traffic' || op === 'season')) return { ok: 0, error: 'Ta część panelu należy do właściciela QUOZ.' };
  if (/^b[A-Z]/.test(String(op || ''))) return x.p ? { ok: 0, error: 'Ta część panelu należy do właściciela QUOZ.' } : await bliscy(x, d);
  if (op === 'traffic') return await traffic(x.sql, Number(d.days) || 90);
  if (op === 'phist') return { ok: 1, sessions: await pHistAll(x), title: x.c.title, gexp: 0 };
  if (op === 'pexport') return { ok: 0, error: 'Quiz działa na nowym serwerze: historię pobierzesz jako plik XLSX (przycisk „Pobierz XLSX”), który otworzysz także w Arkuszach Google.' };
  if (op === 'wyniki') return await wyniki(x);
  if (op === 'wynik') return await wynik(x, d);
  if (op === 'wukryj') {
    const rodzaj = d.rodzaj === 'wolne' ? 'wolne' : 'live', klucz = String(d.klucz || '').slice(0, 200);
    if (!klucz) return { ok: 0, error: 'Brak gry do usunięcia.' };
    if (rodzaj === 'live' && klucz === x.k.stan.game && gameActive(x.k)) return { ok: 0, error: 'Ta gra właśnie trwa. Usuniesz ją z panelu po wyniku końcowym.' };
    await x.sql`insert into qquiz.ukryte (prow, rodzaj, klucz) values (${x.p}, ${rodzaj}, ${pk(x.p, klucz)}) on conflict (rodzaj, klucz) do update set czas = now()`;
    return await wyniki(x);
  }
  if (op === 'phname') {
    const name = String(d.name || '').replace(/\s+/g, ' ').trim().slice(0, 80);
    const r = await x.sql`update qquiz.historia_glos set nazwa = ${esc1(name)} where prow = ${x.p} and sesja = ${String(d.sid || '')}`;
    return r.count ? { ok: 1, sessions: await pHistAll(x) } : { ok: 0, error: 'Tej sesji nie ma w spisie historii (sesja sprzed zapisu historii).' };
  }
  const r: O = await x.sql.begin(async (tx) => {
    await tx`select pg_advisory_xact_lock(hashtext(${pk(x.p, 'qq_admin')}))`;
    const t = new X(tx as unknown as Sql, x.p); await t.init();
    let res: O;
    const Q = (v: string[]) => v;
    if (op === 'set') res = await admSet(t, Array.isArray(d.changes) ? d.changes : []);
    else if (op === 'qsave') {
      const n = normQ(d.v || []); if (n.error) return { ok: 0, error: n.error };
      res = await listSave(t, LQ, d, Q(n.v!), gameActive(t.k), 'W trakcie gry na żywo nowe pytanie można dodać tylko na końcu listy.');
      if (res.ok) await addCategory(t, n.v![0]);
    } else if (op === 'qactive') {
      const list = await t.qrows(), items = Array.isArray(d.items) ? d.items : [], val = String(d.value).toUpperCase() === 'NIE' ? 'NIE' : 'TAK';
      const its: O[] = [];
      for (const it of items) { const ch = checkRow(LQ, list, it.row, it.orig); if (ch.error) return { ok: 0, error: ch.error }; its.push(ch.it!); }
      for (const it of its) { it.v[7] = val; await tx`update qquiz.pytania set v = ${tx.json(it.v)} where id = ${it.id}`; }
      res = { ok: 1 };
    } else if (op === 'qdelete' || op === 'qmove') {
      if (gameActive(t.k)) return { ok: 0, error: 'Trwa gra na żywo. Usuwanie i zmiana kolejności pytań są możliwe w lobby albo po wyniku końcowym.' };
      res = await listShift(t, LQ, d, op === 'qdelete' ? 'delete' : 'move');
    } else if (op === 'qimport') res = await bulk(t, LQ, d.rows, d.mode === 'replace' ? 'replace' : 'append', true);
    else if (op === 'psave') {
      const n = normP(d.v || []); if (n.error) return { ok: 0, error: n.error };
      res = await listSave(t, LP, d, n.v!, pActive(t.k), 'Trwa sesja głosowania: nowy temat można dodać tylko na końcu listy.');
    } else if (op === 'pactive') {
      const ch = checkRow(LP, await t.prows(), d.row, d.orig); if (ch.error) return { ok: 0, error: ch.error };
      ch.it!.v[9] = String(d.value).toUpperCase() === 'NIE' ? 'NIE' : 'TAK';
      await tx`update qquiz.ankiety set v = ${tx.json(ch.it!.v)} where id = ${ch.it!.id}`;
      res = { ok: 1 };
    } else if (op === 'pdelete' || op === 'pmove') {
      if (pActive(t.k)) return { ok: 0, error: 'Trwa sesja głosowania. Usuwanie i zmiana kolejności tematów są możliwe przed startem albo po zakończeniu.' };
      res = await listShift(t, LP, d, op === 'pdelete' ? 'delete' : 'move');
    } else if (op === 'pimport') res = await bulk(t, LP, d.rows, d.mode === 'replace' ? 'replace' : 'append', true);
    else if (op === 'pticket') res = await admPTicket(t, d);
    else if (op === 'season') {
      await tx`insert into wspolne.ustawienia (modul, klucz, wartosc) values ('quoz', 'swieta', ${tx.json(!!d.on)}) on conflict (modul, klucz) do update set wartosc = excluded.wartosc`;
      res = { ok: 1 };
    } else return { ok: 0, error: 'Nieznana operacja' };
    if (res.ok && op !== 'season' && op !== 'set') await touchTresc(tx as unknown as Sql, x.p);
    if (res.ok && op === 'set') await touchTresc(tx as unknown as Sql, x.p);
    return res;
  });
  if (!r.ok) return r;
  const fresh = await new X(x.sql, x.p).init();
  const out: O = await admLoad(fresh);
  if (r.n !== undefined) out.n = r.n;
  return out;
}

// ---------- quizy bliskich: zakładka „Bliscy” w panelu właściciela ----------
// Właściciel zakłada quiz, podaje osobie link z kodem (?q=kod) i PIN, może dołożyć jej swoje pytania, wyłączyć quiz albo go usunąć.
// Widzi tylko liczby, bez treści cudzych pytań i wyników. PIN wraca do przeglądarki tylko raz, przy utworzeniu; w bazie jest skrót.
const BRAK = { ok: 0, brak: 1, error: 'Tego quizu nie ma albo jest wyłączony. Sprawdź link u osoby, która go przysłała.' };
const BLISCY_MAX = 30;
const PTABS = ['pytania', 'ankiety', 'pseudonimy', 'live', 'wolne', 'gp_odp', 'ankiety_odp', 'historia_glos', 'historia', 'gry', 'ukryte', 'reakcje'];
// Kod quizu z żądania: '' = quiz właściciela, null = nieznany albo wyłączony.
async function przestrzen(sql: Sql, kod: unknown): Promise<string | null> {
  if (kod === undefined || kod === null || kod === '') return '';
  const k = String(kod).toLowerCase(); if (!KOD_RE.test(k)) return null;
  const [r] = await sql`select 1 from qquiz.prowadzacy where kod = ${k} and aktywny`;
  return r ? k : null;
}
const losowe = (abc: string, n: number) => {
  let out = ''; const lim = 256 - 256 % abc.length;
  while (out.length < n) for (const b of crypto.getRandomValues(new Uint8Array(16))) if (b < lim && out.length < n) out += abc[b % abc.length];
  return out;
};
// Ustawienia nowego quizu: te same pola co u właściciela, bez Grand Prix, folderu na Dysku i adresów (należą do arkusza właściciela).
// Pola związane z wydarzeniami właściciela wracają do wartości początkowych, pozostałe (np. czas na pytanie) przechodzą bez zmian.
const NOWE: O = {
  'Nazwa quizu': 'Quiz', 'Podtytuł (np. nazwa wydarzenia)': '', 'Tryb gry': 'Na żywo', 'Kategoria do gry': 'Wszystkie', [SUB_LABEL]: '',
  'Zestaw głosowań i opinii': 'Wszystkie', 'Liczba pytań w quizie': '10', 'Runda quizu': 'Wszystkie', 'Drużyny (nazwy po przecinku)': '',
  'Logo (nazwa pliku z folderu lub adres)': '', 'Dane uczestnika (opcjonalne)': 'Wyłączone', 'Odblokowane pytania (tryb dowolny)': 'Wszystkie',
  'Tryb dowolny: otwarty od': '', 'Tryb dowolny: otwarty do': '', 'Ponowne głosowanie (peer instruction)': 'Nie', [FOTO_LABEL]: 'Wyłączone', [REA_LABEL]: 'Włączone',
};
export function noweUstawienia(list: O[]): O[] {
  const out: O[] = []; let off = false;
  list.forEach((o) => {
    if (o.section !== undefined) off = /GRAND PRIX|MULTIMEDIA|ADRESY/i.test(String(o.section));
    if (off || o.readonly) return;
    if (o.section !== undefined) { out.push({ section: o.section }); return; }
    const n: O = { ...o, value: Object.prototype.hasOwnProperty.call(NOWE, o.label) ? NOWE[o.label] : o.label === PIN_LABEL ? '' : o.value };
    if (n.opts && !n.strict && /^(Nazwa quizu|Podtytuł)/.test(o.label)) delete n.opts;
    out.push(n);
  });
  return out;
}
// Kopia pytań właściciela z wybranych kategorii: wszystkie włączone, bez powtórzeń tych, które już są w quizie tej osoby.
// Zdjęcia i nagrania z folderu właściciela dostają pełny adres, bo nowy quiz nie zna mapy folderu.
async function kopiuj(x: X, kod: string, kat: string[]) {
  const t = await new X(x.sql, kod).init(), klucz = (v: string[]) => nkey(v[0]) + '|' + nkey(v[1]), jest = new Set((await t.qrows()).map((r) => klucz(r.v)));
  const rows = (await x.qrows()).filter((r) => r.v[1] && kat.indexOf(String(r.v[0])) >= 0 && !jest.has(klucz(r.v))).map((r) => {
    const v = r.v.map(str); while (v.length < QCOLS) v.push('');
    const id = v[9] ? x.k.folder[v[9].trim().toLowerCase()] : '';
    if (id) v[9] = 'https://drive.google.com/file/d/' + id + '/view';
    v[7] = 'TAK'; return v;
  });
  if (!rows.length) return 0;
  const r = await bulk(t, LQ, rows, 'append', false);
  return r.ok ? rows.length : 0;
}
async function bliscyLista(x: X) {
  const rows = await x.sql`select p.kod, p.nazwa, p.aktywny, p.utworzono, p.ostatnio,
      (select count(*)::int from qquiz.pytania q where q.prow = p.kod) pytan,
      (select count(distinct gra)::int from qquiz.live l where l.prow = p.kod and l.i >= 0) gier,
      (select v->>'phase' from qquiz.kv where klucz = p.kod || '/stan') faza
    from qquiz.prowadzacy p order by p.utworzono`;
  const kat: O = {}; (await x.qrows()).forEach((r) => { if (r.v[1]) kat[r.v[0]] = (kat[r.v[0]] || 0) + 1; });
  return { ok: 1, max: BLISCY_MAX, kategorie: Object.keys(kat).map((n) => ({ n, ile: kat[n] })),
    bliscy: rows.map((r) => ({ kod: r.kod, nazwa: r.nazwa, on: r.aktywny ? 1 : 0, od: r.utworzono, ost: r.ostatnio, pytan: r.pytan, gier: r.gier,
      trwa: ['question', 'discuss', 'reveal', 'ranking', 'break'].indexOf(r.faza) >= 0 ? 1 : 0 })) };
}
async function bliscy(x: X, d: O): Promise<O> {
  const op = d.op, kod = String(d.kod_b || ''), kat = (Array.isArray(d.kat) ? d.kat : []).map(String);
  if (op === 'bLista') return await bliscyLista(x);
  const r: O = await x.sql.begin(async (tx) => {
    const t = tx as unknown as Sql, o = await new X(t).init();
    await tx`select pg_advisory_xact_lock(hashtext('qq_bliscy'))`;
    if (op === 'bDodaj') {
      const nazwa = clean(d.nazwa, 40); if (!nazwa) return { ok: 0, error: 'Podaj imię osoby.' };
      const [{ n }] = await tx`select count(*)::int as n from qquiz.prowadzacy`;
      if (n >= BLISCY_MAX) return { ok: 0, error: 'Można założyć najwyżej ' + BLISCY_MAX + ' quizów. Usuń któryś z nieużywanych.' };
      let k = ''; const pin = losowe('0123456789', 8);
      for (;;) { k = losowe('abcdefghjkmnpqrstuvwxyz23456789', 5); if ((await tx`insert into qquiz.prowadzacy (kod, nazwa) values (${k}, ${nazwa}) on conflict do nothing returning kod`).length) break; }
      await putKv(t, k, 'pin', { h: await hashPin(pin), n: pin.length });
      await putKv(t, k, 'ustawienia', noweUstawienia(o.k.ustawienia));
      await putKv(t, k, 'kategorie', []);
      await putKv(t, k, 'stan', { game: newId('g', k), phase: 'lobby', i: -1, ids: [], startedAt: 0 });
      await putKv(t, k, 'pstan', { sid: newId('p', k), phase: 'lobby', i: -1, ids: [] });
      const ile = kat.length ? await kopiuj(o, k, kat) : 0;
      if (!ile) await putKv(t, k, 'kategorie', ['Ogólne']);
      await log(t, M, 'panel', 'nowy quiz bliskiej osoby', k);
      return { ok: 1, nowy: { kod: k, pin, nazwa }, n: ile };
    }
    const [b] = await tx`select kod, nazwa from qquiz.prowadzacy where kod = ${kod} for update`;
    if (!b) return { ok: 0, error: 'Tego quizu już nie ma. Odśwież listę.' };
    if (op === 'bPin') {
      const pin = losowe('0123456789', 8);
      await putKv(t, kod, 'pin', { h: await hashPin(pin), n: pin.length });
      await tx`delete from wspolne.limity where starts_with(klucz, ${'qq_pin|' + kod + '|'})`;
      await log(t, M, 'panel', 'nowy PIN quizu bliskiej osoby', kod);
      return { ok: 1, nowy: { kod, pin, nazwa: b.nazwa } };
    }
    if (op === 'bKopia') {
      if (!kat.length) return { ok: 0, error: 'Zaznacz co najmniej jedną kategorię.' };
      await tx`select pg_advisory_xact_lock(hashtext(${pk(kod, 'qq_admin')}))`;
      return { ok: 1, n: await kopiuj(o, kod, kat) };
    }
    if (op === 'bStan') { await tx`update qquiz.prowadzacy set aktywny = ${!!d.on} where kod = ${kod}`; return { ok: 1 }; }
    if (op === 'bUsun') {
      for (const tab of PTABS) await tx.unsafe(`delete from qquiz.${tab} where prow = $1`, [kod]);
      await tx`delete from qquiz.foto where right(gra, 6) = ${'_' + kod}`;
      await tx`delete from qquiz.kv where klucz like ${kod + '/%'}`;
      await tx`delete from qquiz.prowadzacy where kod = ${kod}`;
      await log(t, M, 'panel', 'usunięcie quizu bliskiej osoby', kod);
      return { ok: 1 };
    }
    return { ok: 0, error: 'Nieznana operacja' };
  });
  return r.ok ? { ...await bliscyLista(await new X(x.sql).init()), ...r } : r;
}

// ---------- zakładka „Wyniki” w panelu ----------
// Gry na żywo, sesje Wyzwania (dzień i nazwa quizu) i klasyfikacja Grand Prix. Dane uczestnika tylko za PIN-em panelu.
// „Usuń z panelu” zapisuje grę w qquiz.ukryte: dane zostają w bazie i w raporcie do arkusza Google.
async function wyniki(x: X) {
  const sql = x.sql, hid: O = {};
  (await sql`select rodzaj, klucz, czas from qquiz.ukryte where prow = ${x.p}`).forEach((r) => { hid[r.rodzaj + '|' + (x.p ? r.klucz.slice(x.p.length + 1) : r.klucz)] = new Date(r.czas).getTime(); });
  const gry: O = {};
  (await sql`select gra, quiz, jsonb_array_length(pyt) n from qquiz.gry where prow = ${x.p}`).forEach((r) => { gry[r.gra] = r; });
  const hq: O = {};
  (await sql`select gra, min(quiz) quiz, min(lpytan) lp from qquiz.historia where prow = ${x.p} group by gra`).forEach((r) => { hq[r.gra] = r; });
  const live = (await sql`select gra, min(czas) od, max(czas) koniec, count(distinct gracz) graczy, count(*) filter (where i >= 0) odp, max(i) maxi
      from qquiz.live where prow = ${x.p} group by gra order by min(czas) desc`)
    .filter((r) => !hid['live|' + r.gra] && Number(r.odp) > 0)
    .map((r) => ({ klucz: r.gra, czas: r.od, koniec: r.koniec, quiz: (gry[r.gra] || {}).quiz || (hq[r.gra] || {}).quiz || '', graczy: Number(r.graczy),
      pytan: gry[r.gra] ? Number(gry[r.gra].n) : (Number((hq[r.gra] || {}).lp) || Number(r.maxi) + 1), biezaca: r.gra === x.k.stan.game, trwa: r.gra === x.k.stan.game && gameActive(x.k) }));
  const by: O = {};
  (await sql`select czas, pseudonim, quiz from qquiz.wolne where prow = ${x.p} order by id`).forEach((r) => {
    // sesja Wyzwania ukryta do chwili usunięcia; późniejsze wyniki z tego dnia wracają na listę
    const k = (r.quiz || '') + '|' + dayOf(new Date(r.czas)), h = hid['wolne|' + k]; if (h && new Date(r.czas).getTime() <= h) return;
    const g = by[k] || (by[k] = { klucz: k, quiz: r.quiz || '', dzien: dayOf(new Date(r.czas)), czas: r.czas, ludzie: {}, prob: 0 });
    g.ludzie[nkey(r.pseudonim)] = 1; g.prob++;
  });
  const wolne = Object.keys(by).map((k) => { const g = by[k]; return { klucz: g.klucz, quiz: g.quiz, dzien: g.dzien, czas: g.czas, graczy: Object.keys(g.ludzie).length, prob: g.prob }; })
    .sort((a, b) => String(b.dzien).localeCompare(String(a.dzien)));
  let gp: O | null = null;
  const gr = await gpRanking(x);
  if (gr.length || x.c.gp) gp = { nazwa: x.c.gpName, rund: gr.maxRound, best: x.c.gpBest, rank: gr.map((p, i) => ({ miejsce: i + 1, name: p.name, total: p.total, rounds: p.rounds, per: p.per })) };
  return { ok: 1, live, wolne, gp };
}
async function wynik(x: X, d: O) {
  const sql = x.sql;
  if (d.rodzaj === 'wolne') {
    const k = String(d.klucz || ''), cut = k.lastIndexOf('|'), quiz = k.slice(0, cut), dzien = k.slice(cut + 1);
    const rows0 = (await sql`select id, czas, pseudonim, pkt, dobre, uid, proba from qquiz.wolne where prow = ${x.p} and quiz = ${quiz} order by id`);
    const [uk] = await sql`select czas from qquiz.ukryte where rodzaj = 'wolne' and klucz = ${pk(x.p, k)}`, cut0 = uk ? new Date(uk.czas).getTime() : 0;
    const rows = rows0.filter((r) => dayOf(new Date(r.czas)) === dzien && new Date(r.czas).getTime() > cut0);
    const by: O = {};
    rows.forEach((r) => {
      const key = nkey(r.pseudonim), att = String(r.proba || ('w' + r.id));
      const p = by[key] || (by[key] = { name: String(r.pseudonim), dane: '', att: {}, order: [] });
      if (r.uid) p.dane = String(r.uid);
      if (!p.att[att]) { p.att[att] = { pts: Number(r.pkt) || 0, good: Number(r.dobre) || 0, czas: r.czas }; p.order.push(att); }
      else if ((Number(r.pkt) || 0) >= p.att[att].pts) p.att[att] = { pts: Number(r.pkt) || 0, good: Number(r.dobre) || 0, czas: r.czas };
    });
    const rank = Object.keys(by).map((kk) => {
      const p = by[kk], first = p.att[p.order[0]]; let best = first;
      p.order.forEach((a: string) => { if (p.att[a].pts > best.pts) best = p.att[a]; });
      return { name: p.name, dane: p.dane, pts: best.pts, good: best.good, first: first.pts, tries: p.order.length };
    }).sort((a, b) => b.pts - a.pts).map((r, i) => ({ miejsce: i + 1, ...r }));
    return { ok: 1, rodzaj: 'wolne', klucz: k, quiz, dzien, rank };
  }
  const game = String(d.klucz || '');
  const [own] = await sql`select 1 from qquiz.live where gra = ${game} and prow = ${x.p} limit 1`;
  const raw = own ? await liveRaw(sql, game) : [];
  if (!raw.length) return { ok: 0, error: 'Tej gry nie ma w bazie.' };
  const [g] = await sql`select quiz, pyt from qquiz.gry where gra = ${game}`;
  const uids = await uidMap(sql, game);
  const rank = liveScores(raw, x.c.streak).map((p, i) => ({ miejsce: i + 1, name: p.name, dane: uids[nkey(p.name)] || '', team: p.team, pts: p.pts, good: p.good }));
  const pyt: O[] = g ? g.pyt : [];
  const per: O = {};
  liveRows(raw).forEach((r) => {
    const i = Number(r[3]); if (i < 0) return;
    const s = per[i] || (per[i] = { i, n: 0, ok: 0, ms: 0, dist: {} as O, vals: [] as number[] });
    s.n++; s.ok += Number(r[5]) ? 1 : 0; s.ms += Number(r[7]) || 0;
    const w = r[4] === null || r[4] === '' ? NaN : Number(r[4]); if (isFinite(w)) { s.dist[String(w)] = (s.dist[String(w)] || 0) + 1; s.vals.push(w); }
  });
  const nq = Math.max(pyt.length, ...Object.keys(per).map((k) => Number(k) + 1), 0);
  const pytania = [] as O[];
  for (let i = 0; i < nq; i++) {
    const s = per[i] || { n: 0, ok: 0, ms: 0, dist: {}, vals: [] }, q = pyt[i] || null;
    pytania.push({ i, q: q ? q.q : '', o: q ? q.o : [], kind: q ? q.kind : '', c: q ? q.c : null, val: q ? q.val : null, tol: q ? q.tol : null,
      n: s.n, ok: s.ok, ms: s.n ? Math.round(s.ms / s.n) : 0, dist: q && q.kind === 'num' ? null : s.dist, vals: q && q.kind === 'num' ? s.vals : null });
  }
  return { ok: 1, rodzaj: 'live', klucz: game, quiz: g ? g.quiz : '', czas: raw[0][0], graczy: rank.length, rank, pytania, trwa: game === x.k.stan.game && gameActive(x.k) };
}

// ---------- licznik wejść QUOZ ----------
const HIT_MODS = ['start', 'profil', 'v2', 'glos', 'impo', 'pytania', 'fiszki', 'test', 'matura'], HIT_KINDS = ['', ':panel', ':ekran'];
const HIT_KEYS = HIT_MODS.flatMap((m) => HIT_KINDS.map((k) => m + k));
async function hit(sql: Sql, d: O) {
  const p = String(d.p || '');
  if (HIT_KEYS.indexOf(p) < 0) return { ok: 0 };
  const day = dayOf(new Date());
  await sql`insert into wspolne.ruch (dzien, strona, wejscia, urzadzenia) values (${day}, ${p}, 1, ${d.u ? 1 : 0})
    on conflict (dzien, strona) do update set wejscia = wspolne.ruch.wejscia + 1, urzadzenia = wspolne.ruch.urzadzenia + excluded.urzadzenia`;
  if (d.a) await sql`insert into wspolne.ruch (dzien, strona, wejscia, urzadzenia) values (${day}, '*', 0, 1)
    on conflict (dzien, strona) do update set urzadzenia = wspolne.ruch.urzadzenia + 1`;
  return { ok: 1 };
}
async function traffic(sql: Sql, days: number) {
  days = Math.max(1, Math.min(400, days));
  const from = dayOf(new Date(Date.now() - (days - 1) * 864e5)), by: O = {};
  (await sql`select dzien::text as d, strona, wejscia, urzadzenia from wspolne.ruch where dzien >= ${from}`).forEach((r) => {
    (by[r.d] || (by[r.d] = {}))[r.strona] = [r.wejscia, r.urzadzenia];
  });
  const out = [];
  for (let i = days - 1; i >= 0; i--) { const day = dayOf(new Date(Date.now() - i * 864e5)); out.push({ d: day, p: by[day] || {} }); }
  return { ok: 1, days: out };
}

// ---------- arkusz Google: przeniesienie, treść, pliki, raport ----------
// Przeniesienie (raz): ustawienia z listami wyboru, PIN, pytania, kategorie, tematy, wyniki, pseudonimy, historia, licznik wejść.
export async function importAll(sql: Sql, d: O, force = false) {
  return await sql.begin(async (tx) => {
    await tx`select pg_advisory_xact_lock(hashtext('qq_admin'))`;
    const [{ n }] = await tx`select (select count(*) from qquiz.pytania where prow = '') + (select count(*) from qquiz.ankiety where prow = '') + (select count(*) from qquiz.live where prow = '') + (select count(*) from qquiz.wolne where prow = '') as n`;
    if (Number(n) > 0 && !force) return { ok: 0, error: 'Baza Quizu ma już dane; przeniesienie wykonuje się tylko raz. Pytania i tematy można dosłać pozycją „wyślij pytania i tematy z arkusza”.' };
    for (const t of ['pytania', 'ankiety', 'pseudonimy', 'live', 'wolne', 'gp_odp', 'ankiety_odp', 'historia_glos', 'historia']) await tx.unsafe(`delete from qquiz.${t} where prow = ''`);
    await tx`delete from qquiz.foto where gra not like '%\\_%'`;
    await tx`delete from qquiz.kv where klucz not in ('stan', 'pstan') and klucz not like '%/%'`;
    const t = tx as unknown as Sql, cards: O = d.cards || {};
    const rowsOf = (name: string, cols: number) => (Array.isArray(cards[name]) ? cards[name] : []).slice(1)
      .filter((r: unknown[]) => Array.isArray(r) && r.some((v) => v !== '' && v !== null && v !== undefined))
      .map((r: unknown[]) => { const a = r.slice(0, cols); while (a.length < cols) a.push(''); return a; });
    const D = (v: unknown) => { const x = v ? new Date(String(v)) : null; return x && !isNaN(x.getTime()) ? x : null; };
    const N = (v: unknown) => { const x = Number(v); return isFinite(x) ? x : 0; };
    const ins = async (table: string, recs: O[], cols: string[]) => {
      for (let i = 0; i < recs.length; i += 500) await tx`insert into ${tx('qquiz.' + table)} ${tx(recs.slice(i, i + 500), ...cols)}`;
    };
    // ustawienia (bez PIN-u w treści) i PIN jako skrót
    const sets: O[] = (Array.isArray(d.settings) ? d.settings : []).map((o: O) => o.section !== undefined ? { section: String(o.section) } :
      { label: String(o.label), value: o.label === PIN_LABEL ? '' : cell(o.value), row: o.row, ...(o.cats ? { cats: 1, strict: !!o.strict } : Array.isArray(o.opts) ? { opts: o.opts.map(String), strict: !!o.strict } : {}), ...(o.kind ? { kind: o.kind } : {}), ...(o.readonly ? { readonly: true } : {}) });
    await putKv(t, '', 'ustawienia', sets);
    const pin = String(d.pin ?? '').trim();
    await putKv(t, '', 'pin', /^\d{4,12}$/.test(pin) ? { h: await hashPin(pin), n: pin.length } : {});
    await putKv(t, '', 'kategorie', (Array.isArray(d.kategorie) ? d.kategorie : []).map(String).map((s: string) => s.trim()).filter((s: string) => s && s !== 'Wszystkie'));
    await putKv(t, '', 'folder', d.folder && typeof d.folder === 'object' ? d.folder : {});
    await putKv(t, '', 'terminarz', Array.isArray(d.terminarz) ? d.terminarz : []);
    await ins('pytania', rowsOf('Pytania', QCOLS).map((v: unknown[], i: number) => ({ poz: i + 1, v: tx.json(v.map(cell) as never) })), ['poz', 'v']);
    await ins('ankiety', rowsOf('Ankiety', PCOLS).map((v: unknown[], i: number) => ({ poz: i + 1, v: tx.json(v.map(cell) as never) })), ['poz', 'v']);
    const seenN: O = {};
    await ins('pseudonimy', rowsOf('Pseudonimy', 6).filter((r: unknown[]) => { const k = r[0] + '|' + r[1]; if (!r[1] || seenN[k]) return false; seenN[k] = 1; return true; })
      .map((r: unknown[]) => ({ zakres: str(r[0]), klucz: str(r[1]), pseudonim: str(r[2]), tok: str(r[3]), czas: D(r[4]) || new Date(), uid: str(r[5]) })), ['zakres', 'klucz', 'pseudonim', 'tok', 'czas', 'uid']);
    await ins('live', rowsOf('Odpowiedzi live', 10).map((r: unknown[]) => ({ czas: D(r[0]) || new Date(), gra: str(r[1]), gracz: str(r[2]), i: N(r[3]), wybor: N(r[4]), ok: N(r[5]), pkt: N(r[6]), ms: Math.round(N(r[7])), runda: N(r[8]) || 1, druzyna: str(r[9]) })),
      ['czas', 'gra', 'gracz', 'i', 'wybor', 'ok', 'pkt', 'ms', 'runda', 'druzyna']);
    await ins('wolne', rowsOf('Odpowiedzi', 7).filter((r: unknown[]) => r[1] !== '').map((r: unknown[]) => ({ czas: D(r[0]) || new Date(), pseudonim: str(r[1]), pkt: N(r[2]), dobre: N(r[3]), uid: str(r[4]), quiz: str(r[5]), proba: str(r[6]) })),
      ['czas', 'pseudonim', 'pkt', 'dobre', 'uid', 'quiz', 'proba']);
    await ins('gp_odp', rowsOf('Odpowiedzi GP', 7).filter((r: unknown[]) => r[2] !== '').map((r: unknown[]) => ({ czas: D(r[0]) || new Date(), runda: N(r[1]), klucz: str(r[2]), pseudonim: str(r[3]), proba: N(r[4]), pkt: N(r[5]), dobre: N(r[6]) })),
      ['czas', 'runda', 'klucz', 'pseudonim', 'proba', 'pkt', 'dobre']);
    await ins('ankiety_odp', rowsOf('Odpowiedzi ankiet', 9).filter((r: unknown[]) => r[4] === 'G' || r[4] === 'O').map((r: unknown[]) => ({ czas: D(r[0]) || new Date(), sesja: str(r[1]), i: N(r[2]), tok: str(r[3]), rodzaj: str(r[4]), wartosc: str(r[5]).replace(/^'/, ''), cid: str(r[6]), ukryta: str(r[7]) === 'TAK', kto: str(r[8]).replace(/^'/, '') })),
      ['czas', 'sesja', 'i', 'tok', 'rodzaj', 'wartosc', 'cid', 'ukryta', 'kto']);
    await ins('historia_glos', rowsOf('Historia głosowań', 8).filter((r: unknown[]) => r[0] !== '').map((r: unknown[]) => ({ sesja: str(r[0]), czas: D(r[1]), nazwa: str(r[2]).replace(/^'/, ''), zestaw: str(r[3]), nr: N(r[4]), rodzaj: str(r[5]), temat: str(r[6]), opcje: str(r[7]) })),
      ['sesja', 'czas', 'nazwa', 'zestaw', 'nr', 'rodzaj', 'temat', 'opcje']);
    await ins('historia', rowsOf('Historia wyników', 10).map((r: unknown[]) => ({ czas_gry: D(r[0]), tryb: str(r[1]) || 'Na żywo', gra: str(r[2]), quiz: str(r[3]), miejsce: r[4] === '' ? null : N(r[4]), pseudonim: str(r[5]), dane: str(r[6]), pkt: r[7] === '' ? null : N(r[7]), dobre: r[8] === '' ? null : N(r[8]), lpytan: str(r[9]) })),
      ['czas_gry', 'tryb', 'gra', 'quiz', 'miejsce', 'pseudonim', 'dane', 'pkt', 'dobre', 'lpytan']);
    // licznik wejść z Apps Script: {"RRRR-MM-DD": {strona: [wejścia, urządzenia]}}
    const ruch: O = d.ruch && typeof d.ruch === 'object' ? d.ruch : {};
    for (const [day, pages] of Object.entries(ruch)) {
      if (!/^\d{4}-\d\d-\d\d$/.test(day) || !pages || typeof pages !== 'object') continue;
      for (const [pg, a] of Object.entries(pages as O)) {
        if (!Array.isArray(a)) continue;
        await tx`insert into wspolne.ruch (dzien, strona, wejscia, urzadzenia) values (${day}, ${String(pg).slice(0, 30)}, ${N(a[0])}, ${N(a[1])})
          on conflict (dzien, strona) do update set wejscia = wspolne.ruch.wejscia + excluded.wejscia, urzadzenia = wspolne.ruch.urzadzenia + excluded.urzadzenia`;
      }
    }
    if (d.swieta !== undefined) await tx`insert into wspolne.ustawienia (modul, klucz, wartosc) values ('quoz', 'swieta', ${tx.json(!!d.swieta)}) on conflict (modul, klucz) do update set wartosc = excluded.wartosc`;
    // gra i sesja głosowania zaczynają od lobby; wcześniejsze gry są w historii
    const now = Date.now();
    await putKv(t, '', 'stan', { game: 'g' + now, phase: 'lobby', i: -1, ids: [], startedAt: 0 });
    await putKv(t, '', 'pstan', { sid: 'p' + now, phase: 'lobby', i: -1, ids: [] });
    await touchTresc(t);
    await log(t, M, 'arkusz', 'przeniesienie z arkusza');
    const [c] = await tx`select (select count(*) from qquiz.pytania where prow = '')::int as p, (select count(*) from qquiz.ankiety where prow = '')::int as a, (select count(*) from qquiz.live where prow = '')::int as l,
      (select count(*) from qquiz.wolne where prow = '')::int as w, (select count(*) from qquiz.gp_odp where prow = '')::int as g, (select count(*) from qquiz.ankiety_odp where prow = '')::int as o, (select count(*) from qquiz.historia where prow = '')::int as h`;
    return { ok: 1, count: c, pin: !!pin };
  });
}
// Dosłanie treści z arkusza: pytania (karta Pytania), kategorie i tematy (karta Ankiety); dopisanie albo zastąpienie.
async function tresc(sql: Sql, d: O) {
  return await sql.begin(async (tx) => {
    await tx`select pg_advisory_xact_lock(hashtext('qq_admin'))`;
    const x = await new X(tx as unknown as Sql).init(), mode = d.mode === 'replace' ? 'replace' : 'append', out: O = { ok: 1 };
    if (Array.isArray(d.kategorie)) for (const k of d.kategorie) await addCategory(x, String(k).trim());
    if (Array.isArray(d.qs)) { const r = await bulk(x, LQ, d.qs, mode, d.strict !== false); if (!r.ok) return r; out.qs = r.n; }
    if (Array.isArray(d.ps)) { const r = await bulk(x, LP, d.ps, mode, d.strict !== false); if (!r.ok) return r; out.ps = r.n; }
    await touchTresc(tx as unknown as Sql);
    await log(tx as unknown as Sql, M, 'arkusz', 'wysłanie treści z arkusza', mode);
    return out;
  });
}
// Menu arkusza: koniec sezonu Grand Prix (klasyfikację arkusz kopiuje wcześniej do nowej karty) i usunięcie gracza.
async function gpArchive(sql: Sql) {
  const a = await sql`delete from qquiz.gp_odp where prow = ''`, b = await sql`delete from qquiz.pseudonimy where zakres = 'gp'`;
  await log(sql, M, 'arkusz', 'koniec sezonu Grand Prix', String(a.count + b.count));
  return { ok: 1, n: a.count + b.count };
}
async function release(sql: Sql, name: string) {
  const key = nkey(name); if (!key) return { ok: 0, error: 'Podaj pseudonim.' };
  const k = await loadK(sql);
  const a = await sql`delete from qquiz.pseudonimy where prow = '' and klucz = ${key}`;
  const ids = (await sql`select id, gracz from qquiz.live where gra = ${k.stan.game}`).filter((r) => nkey(r.gracz) === key).map((r) => r.id);
  const b = ids.length ? await sql`delete from qquiz.live where id = any(${ids})` : { count: 0 };
  await sql`delete from qquiz.foto where gra = ${k.stan.game} and klucz = ${key}`;
  await sql`delete from qquiz.reakcje where gra = ${k.stan.game} and klucz = ${key}`;
  await log(sql, M, 'arkusz', 'usunięcie gracza', key);
  return { ok: 1, n: a.count + b.count };
}
async function sync(sql: Sql, d: O) {
  if (d.folder && typeof d.folder === 'object') await putKv(sql, '', 'folder', d.folder);
  if (Array.isArray(d.terminarz)) await putKv(sql, '', 'terminarz', d.terminarz);
  return { ok: 1 };
}
// Raport do arkusza: karty w układzie z Apps Script. Karty treści (Pytania, Kategorie, Ankiety) tylko po zmianie w panelu.
export async function report(sql: Sql, d: O = {}) {
  const x = await new X(sql).init(), c = x.c;
  const [sig] = await sql`select concat_ws('|', (select max(zmiana) from qquiz.kv where klucz not like '%/%'), (select max(id) from qquiz.live where prow = ''), (select max(id) from qquiz.wolne where prow = ''),
    (select max(id) from qquiz.gp_odp where prow = ''), (select max(id) from qquiz.ankiety_odp where prow = ''), (select count(*) from qquiz.ankiety_odp where prow = '' and ukryta), (select max(id) from qquiz.historia_glos where prow = ''),
    (select string_agg(nazwa, ',') from qquiz.historia_glos where prow = ''), (select max(id) from qquiz.historia where prow = ''), (select count(*) from qquiz.pseudonimy where prow = ''), (select max(czas) from qquiz.pseudonimy where prow = ''),
    (select string_agg(uid, ',') from qquiz.pseudonimy where prow = '')) as s`;
  const at = await (async () => { const b = new TextEncoder().encode(sig.s || ''); const h = await crypto.subtle.digest('SHA-256', b); return btoa(String.fromCharCode(...new Uint8Array(h))).slice(0, 24); })();
  const tat = x.k.tresc;
  if (d.since && d.since === at && (d.tsince === tat)) return { ok: 1, same: 1, at, tat };
  const sheets: O = {};
  const F = (v: unknown) => v ? new Date(v as string).toISOString() : '';
  sheets['Odpowiedzi'] = [['Czas', 'Pseudonim', 'Punkty', 'Poprawne', 'Dane uczestnika', 'Quiz', 'Próba'],
    ...(await sql`select * from qquiz.wolne where prow = '' order by id`).map((r) => [F(r.czas), r.pseudonim, r.pkt, r.dobre, r.uid, r.quiz, r.proba])];
  sheets['Odpowiedzi live'] = [['Czas', 'Gra', 'Pseudonim', 'Pytanie', 'Wybór', 'Poprawna', 'Punkty', 'ms', 'Głosowanie', 'Drużyna'],
    ...(await sql`select * from qquiz.live where prow = '' order by id`).map((r) => [F(r.czas), r.gra, r.gracz, r.i, r.wybor, r.ok, r.pkt, r.ms, r.i < 0 ? '' : r.runda, r.druzyna])];
  sheets['Odpowiedzi GP'] = [['Czas', 'Runda', 'Klucz', 'Pseudonim', 'Próba', 'Punkty', 'Poprawne'],
    ...(await gpRows(sql, '')).map((r) => [F(r[0]), ...r.slice(1)])];
  sheets['Odpowiedzi ankiet'] = [['Czas', 'Sesja', 'Temat (nr)', 'Kod urządzenia', 'Rodzaj', 'Wartość', 'Id opinii', 'Ukryta', 'Głosujący (głosowanie jawne)'],
    ...(await sql`select * from qquiz.ankiety_odp where prow = '' order by id`).map((r) => [F(r.czas), r.sesja, r.i, r.tok, r.rodzaj, r.rodzaj === 'G' ? Number(r.wartosc) : r.wartosc, r.cid, r.ukryta ? 'TAK' : '', r.kto])];
  sheets['Historia głosowań'] = [['Sesja', 'Rozpoczęta', 'Nazwa', 'Zestaw', 'Nr', 'Rodzaj', 'Temat', 'Opcje (oddzielone |)'],
    ...(await sql`select * from qquiz.historia_glos where prow = '' order by id`).map((r) => [r.sesja, F(r.czas), r.nazwa, r.zestaw, r.nr, r.rodzaj, r.temat, r.opcje])];
  sheets['Historia wyników'] = [['Data gry', 'Tryb', 'Identyfikator gry', 'Quiz', 'Miejsce', 'Pseudonim', 'Dane uczestnika', 'Punkty', 'Poprawne', 'Liczba pytań'],
    ...(await sql`select * from qquiz.historia where prow = '' order by id`).map((r) => [F(r.czas_gry), r.tryb, r.gra, r.quiz, r.miejsce ?? '', r.pseudonim, r.dane, r.pkt ?? '', r.dobre ?? '', r.lpytan])];
  const names = await sql`select * from qquiz.pseudonimy where prow = '' order by czas, zakres, klucz`;
  sheets['Pseudonimy'] = [['Gra', 'Klucz', 'Pseudonim', 'Kod urządzenia', 'Czas', 'Dane uczestnika (niewidoczne na ekranie)'],
    ...names.map((r) => [r.zakres, r.klucz, r.pseudonim, r.tok, F(r.czas), r.uid])];
  // Ranking: tryb dowolny albo bieżąca gra na żywo (jak karta Ranking w Apps Script; kolumny wykresu Z:AA zostają)
  const st = x.k.stan;
  if (c.mode === 'free') {
    const u = await uidMap(sql, 'free');
    sheets['Ranking'] = [['Tryb dowolny · ' + c.title + (c.sub ? ' · ' + c.sub : '') + ' ' + (c.freeBest ? '(najlepszy wynik gracza)' : '(pierwsza próba gracza)'), '', '', '', ''],
      ['Miejsce', 'Pseudonim', 'Punkty', 'Poprawne', 'Dane uczestnika'], ...(await freeRanking(sql, '', c)).slice(0, 295).map((p, i) => [i + 1, p.name, p.pts, p.good, u[nkey(p.name)] || ''])];
  } else {
    const u = await uidMap(sql, st.game), rk = liveScores(await liveRaw(sql, st.game), c.streak);
    sheets['Ranking'] = [[rk.length ? 'Gra na żywo · ' + c.title + (c.sub ? ' · ' + c.sub : '') + ' · ' + fmtMin(idTime(st.game) || Date.now()) : 'Gra na żywo · czekamy na graczy', '', '', '', ''],
      ['Miejsce', 'Pseudonim', 'Punkty', 'Poprawne', 'Dane uczestnika'], ...rk.slice(0, 295).map((p, i) => [i + 1, p.name, p.pts, p.good, u[nkey(p.name)] || ''])];
  }
  const gp = await gpRanking(x), m = gp.maxRound || 1, head: unknown[] = ['Miejsce', 'Pseudonim', 'Suma', 'Rozegrane rundy'];
  for (let k = 1; k <= m; k++) head.push('Runda ' + k);
  sheets['Klasyfikacja GP'] = [head, ...gp.map((p, i) => { const row: unknown[] = [i + 1, p.name, p.total, p.rounds]; for (let n = 1; n <= m; n++) row.push(p.per[n] === undefined ? '' : p.per[n]); return row; })];
  // Wyniki imienne: kto (dane niewidoczne na ekranie) ile zdobył punktów
  const free: O = {}, gpk: O = {}, live: O = {};
  (await freeRanking(sql, '', c)).forEach((r) => { free[nkey(r.name)] = r; });
  gp.forEach((r) => { gpk[r.key] = { pts: r.total, good: '' }; });
  liveScores(await liveRaw(sql, st.game), c.streak).forEach((r) => { live[nkey(r.name)] = r; });
  const wi = names.map((r) => {
    const scope = String(r.zakres), key = String(r.klucz), sc = scope === 'free' ? free[key] : (scope === 'gp' ? gpk[key] : (scope === st.game ? live[key] : null));
    const mode = scope === 'free' ? 'Wyzwanie' : (scope === 'gp' ? 'Grand Prix' : (scope === st.game ? 'Na żywo (bieżąca gra)' : 'Na żywo (wcześniejsza gra)'));
    return [mode, String(r.pseudonim), String(r.uid || ''), sc ? (sc.pts !== undefined ? sc.pts : sc.total) : '', sc && sc.good !== undefined ? sc.good : '', F(r.czas)];
  }).sort((a, b) => a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : (Number(b[3]) || 0) - (Number(a[3]) || 0));
  sheets['Wyniki imienne'] = [['Tryb', 'Pseudonim', 'Dane uczestnika', 'Punkty', 'Poprawne', 'Rejestracja'], ...wi];
  const panel: O = {};
  x.k.ustawienia.forEach((o) => { if (o.label && o.label !== PIN_LABEL && !o.readonly) panel[o.label] = str(o.value); });
  const out: O = { ok: 1, at, tat, panel, sheets };
  if (d.tsince !== tat) {
    out.tresc = {
      'Pytania': [QHEAD_ALL, ...(await x.qrows()).map((r) => r.v)],
      'Kategorie': [['Kategorie'], ['Wszystkie'], ...x.k.kategorie.map((k) => [k])],
      'Ankiety': [PHEAD, ...(await x.prows()).map((r) => r.v)],
    };
  }
  return out;
}

// ---------- wejście ----------
export async function handle(req: Request, sql: Sql, env: (k: string) => string | undefined): Promise<Response> {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST', 'Access-Control-Allow-Headers': 'content-type' } });
  try {
    if (req.method === 'GET') {
      const p: O = Object.fromEntries(new URL(req.url).searchParams), action = p.action || '';
      if (action === 'season') {
        const [r] = await sql`select wartosc from wspolne.ustawienia where modul = 'quoz' and klucz = 'swieta'`;
        return json({ ok: 1, swieta: !!(r && (r.wartosc === true || r.wartosc === '1')) });
      }
      if (action === 'gpsubmit' || action === 'claim') { const g = await gate(sql, req, '', M); if (g) return json(g); }
      const q = await przestrzen(sql, p.kod); if (q === null) return json(BRAK);
      const x = await new X(sql, q).init(), c = x.c;
      if (action === '') return json({ open: c.open });
      if (action === 'config') await fotoPurge(sql);
      if (action === 'config') return json(await withMeta(x, { win: freeWindow(c, 0), mode: c.mode, open: c.open, time: c.time, phone: c.phone, category: c.category, change: c.change, flimit: c.freeLimit, fbest: c.freeBest, frank: c.freeRank, streak: c.streak, teams: c.teams.length ? c.teams : null, foto: c.foto ? 1 : 0 }));
      if (action === 'questions') {
        const qs = []; for (const q of await pick(x, freeSeed(c))) qs.push(await pubQ(x, q, true));
        return json(await withMeta(x, { win: freeWindow(c, 0), time: c.time, open: c.open, change: c.change, questions: qs }));
      }
      if (action === 'state') return json(await withMeta(x, await stateOut(x, p)));
      if (action === 'freerank') {
        if (!c.freeRank) return json({ ok: 0, off: 1 });
        const fr = await freeRanking(sql, x.p, c), key = nkey(p.name || ''); let me = null;
        fr.forEach((r, k) => { if (nkey(r.name) === key) me = { place: k + 1, of: fr.length, pts: r.pts, good: r.good, pct: fr.length > 1 ? Math.round(100 * fr.filter((v) => v.pts < r.pts).length / (fr.length - 1)) : 100 }; });
        return json({ ok: 1, best: c.freeBest, top: fr.slice(0, 10).map((r) => ({ name: r.name, pts: r.pts })), me });
      }
      if (action === 'pstate') return json(await withMeta(x, await pStateOut(x, p)));
      if (action === 'gp') return json(await withMeta(x, await gpPublic(x, String(p.name || '').slice(0, 20))));
      if (action === 'gpquestions') return json(await withMeta(x, await gpQuestions(x)));
      if (action === 'gpsubmit') return json(await gpSubmit(x, p));
      if (action === 'claim') {
        const scope = p.scope === 'live' ? x.k.stan.game : pk(x.p, p.scope === 'gp' ? 'gp' : 'free');
        if (!p.tok) return json({ ok: 0 });
        const cr: O = await claim(sql, x.p, scope, String(p.name || '').slice(0, 20), p.tok, p.id);
        if (cr.ok && scope === pk(x.p, 'free')) { cr.tries = freeAttempts(nkey(p.name), await freeRows(sql, x.p, c)).length; cr.limit = c.freeLimit; cr.best = c.freeBest; }
        return json(cr);
      }
      return json({ error: 'unknown action' });
    }
    const body = await req.text();
    const big = /^\{"type":"(import|tresc)"/.test(body) && body.length <= 30e6;   // przeniesienie całego arkusza może być duże
    const g = await gate(sql, req, big ? '' : body, M); if (g) return json(g);
    let d: O; try { d = JSON.parse(body); } catch { return json({ ok: 0, error: 'json' }); }
    if (!d || typeof d !== 'object') return json({ ok: 0, error: 'json' });
    d._ip = ipOf(req);   // adres do limitów prób
    const type = d.type || 'result';
    if (type === 'hit') { await fotoPurge(sql); return json(await hit(sql, d)); }
    if (['import', 'tresc', 'sync', 'report', 'gparch', 'release'].indexOf(type) >= 0) {
      const tok = env('QQUIZ_TOKEN') || '';
      if (tok.length < 32 || !safeEq(String(d.token ?? ''), tok)) { await bump(sql, 'qq_token_blad', 600); return json({ ok: 0, error: 'token' }); }
      if (type === 'import') return json(await importAll(sql, d));
      if (type === 'tresc') return json(await tresc(sql, d));
      if (type === 'sync') return json(await sync(sql, d));
      if (type === 'gparch') return json(await gpArchive(sql));
      if (type === 'release') return json(await release(sql, String(d.name || '')));
      return json(await report(sql, d));
    }
    const q0 = await przestrzen(sql, d.kod); if (q0 === null) return json(BRAK);
    const x = await new X(sql, q0).init(), c = x.c;
    if (type === 'result') {
      if (freeWindow(c, 300000).status !== 'open') return json({ ok: 0, closed: 1 });
      const name = String(d.name ?? '').slice(0, 20);
      if (d.tok && !(await claim(sql, x.p, pk(x.p, 'free'), name, d.tok)).ok) return json({ ok: 0, taken: 1 });
      const att = String(d.att || ('x' + Date.now())).slice(0, 24);
      return json(await sql.begin(async (tx) => {
        await tx`select pg_advisory_xact_lock(hashtext(${'qq_free|' + x.p + '|' + nkey(name)}))`;
        const at = freeAttempts(nkey(name), await freeRows(tx as unknown as Sql, x.p, c));
        if (at.indexOf(att) < 0 && at.length >= c.freeLimit) return { ok: 0, limit: 1 };
        await tx`insert into qquiz.wolne (prow, pseudonim, pkt, dobre, uid, quiz, proba) values (${x.p}, ${name}, ${Number(d.pts) || 0}, ${Number(d.good) || 0}, ${String(d.id || '').slice(0, 60)}, ${c.title + (c.sub ? ' · ' + c.sub : '')}, ${att})`;
        return { ok: 1 };
      }));
    }
    if (type === 'host' && String(d.cmd || '').charAt(0) === 'p') return json(await pHost(x, d));
    if (type === 'host') return json(await host(x, d));
    if (type === 'pvote' || type === 'popin') return json(await pAnswer(x, d));
    if (type === 'foto') return json(await foto(x, d));
    if (type === 'reakcja') return json(await reakcja(x, d));
    if (type === 'admin') return json(await admin(x, d));
    const st = x.k.stan, name = String(d.name || '').slice(0, 20);
    if (!name) return json({ ok: 0 });
    if (type === 'join') {
      if (!d.tok || !(await claim(sql, x.p, st.game, name, d.tok)).ok) return json({ ok: 0, taken: 1 });
      if (c.teams.length && c.teams.indexOf(String(d.team || '')) < 0) return json({ ok: 0, team: 1 });
      const team = c.teams.indexOf(String(d.team || '')) >= 0 ? String(d.team) : '';
      await sql.begin(async (tx) => {
        await tx`select pg_advisory_xact_lock(hashtext(${'qq_pl|' + st.game + '|' + name}))`;
        const [j] = await tx`select 1 from qquiz.live where gra = ${st.game} and gracz = ${name} and i = -1 limit 1`;
        if (!j) await tx`insert into qquiz.live (prow, gra, gracz, i, wybor, druzyna) values (${x.p}, ${st.game}, ${name}, -1, -1, ${team})`;
      });
      return json({ ok: 1 });
    }
    if (type === 'answer') {
      const i = Number(d.i), choice = num(d.choice), now = Date.now(), rnd = Number(d.round) || 1;
      if (st.game !== (d.game || st.game) || st.phase !== 'question' || i !== st.i || rnd !== (st.round || 1)) return json({ ok: 0, late: 1 });
      if (now < st.startedAt || now - st.startedAt > (c.time * 1000) + 2000) return json({ ok: 0, late: 1 });
      const q = await questionById(x, st.ids[i]);
      if (!q || !isFinite(choice) || (q.kind !== 'num' && !(choice >= 0 && choice < q.o.length && choice === Math.floor(choice)))) return json({ ok: 0 });
      return json(await sql.begin(async (tx) => {
        await tx`select pg_advisory_xact_lock(hashtext(${'qq_pl|' + st.game + '|' + name}))`;
        const [prev] = await tx`select wybor from qquiz.live where gra = ${st.game} and gracz = ${name} and i = ${i} and runda = ${st.round || 1} order by id desc limit 1`;
        if (prev && Number(prev.wybor) === choice) return { ok: 1, dup: 1, choice };
        if (prev && !c.change) return { ok: 0, dup: 1, choice: Number(prev.wybor) };
        const ms = Math.min(c.time * 1000, Math.max(Number(d.ms) || 0, now - st.startedAt - 2000, 0));
        const sc = score(q, choice, ms, c.time);
        await tx`insert into qquiz.live (prow, gra, gracz, i, wybor, ok, pkt, ms, runda) values (${x.p}, ${st.game}, ${name}, ${i}, ${choice}, ${sc.ok}, ${sc.pts}, ${Math.round(ms)}, ${st.round || 1})`;
        return { ok: 1, choice };
      }));
    }
    return json({ ok: 0 });
  } catch (err) {
    console.error(err);
    return json({ ok: 0, busy: 1, error: 'Błąd serwera. Spróbuj ponownie za chwilę.' });
  }
}

// Dla testów: zmiana jednego ustawienia z pominięciem panelu (odpowiednik edycji karty Sterowanie).
export async function setSetting(sql: Sql, label: string, value: string) {
  if (label === PIN_LABEL) { await putKv(sql, '', 'pin', value ? { h: await hashPin(value), n: value.length } : {}); return; }
  const k = await loadK(sql);
  k.ustawienia.forEach((o) => { if (o.label === label) o.value = value; });
  await putKv(sql, '', 'ustawienia', k.ustawienia);
}
export const _test = { clean };
