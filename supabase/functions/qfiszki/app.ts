// Q Fiszki na Supabase: ten sam kontrakt API co fiszki/apps_script.gs (strona fiszki/index.html nie wie, z którym serwerem rozmawia).
// Karty i ustawienia redaguje się nadal w arkuszu (karty Karty i Sterowanie publikują się same w ciągu minuty);
// grupy, uczestników i postępy prowadzi baza, a arkusz co 5 minut pobiera raport (karty Grupy, Uczestnicy, Postępy).
// PIN-y uczestników: dawne skróty z arkusza działają do pierwszego logowania, potem zastępuje je skrót PBKDF2.
// Import z quizu czyta pytania Q Quizu prosto z bazy (schemat qquiz).
import { clean, gate, hashPin, ipOf, json, kodLimit, kodZly, log, pinOk as pinSkrot, probaPin, today, type Sql } from '../_shared/wspolne.ts';
import { cell, type Def, djb, Kv, nkey, type O, PALS, pinErr, pinValue, PIN_LABEL, publishCfg, setting, stamp, time, tn, tokenErr } from '../_shared/modul.ts';

const M = 'qfiszki', S = 'qfiszki';
export const GHEAD = ['Grupa', 'Kod zaproszenia', 'Talie (puste = wszystkie; oddziel średnikiem)', 'Aktywna'];
export const CHEAD = ['Talia', 'Przód', 'Tył', 'Podpowiedź', 'Aktywne', 'Id (nie zmieniaj)'];
export const UHEAD = ['Klucz', 'Pseudonim', 'PIN (skrót)', 'Utworzono', 'Ostatnia aktywność', 'Dane uczestnika', 'Grupa (puste = wszystkie talie)', 'Aktywny'];
export const PHEAD = ['Klucz', 'Id karty', 'Talia', 'Pudełko', 'Następna powtórka', 'Odpowiedzi', 'Pomyłki', 'Ostatnio', 'Ostatnia sesja'];
export const SETDEF: Def[] = [
  { label: 'Nazwa', def: 'Q Fiszki' },
  { label: PIN_LABEL, def: '', hidden: true },
  { label: 'Paleta kolorów', def: 'Morska', opts: PALS },
  { label: 'Odstępy powtórek w dniach (pudełka 1–5)', def: '1, 2, 4, 8, 16' },
  { label: 'Nowe karty w jednej sesji', def: 20, opts: ['5', '10', '15', '20', '30', '50'] },
  { label: 'Rejestracja nowych uczestników', def: 'Otwarta', opts: ['Otwarta', 'Zamknięta'] },
  { label: 'Pole danych uczestnika (puste = wyłączone)', def: 'Imię i nazwisko lub nr indeksu' },
];
const text = (s: unknown, n: number) => String(s ?? '').replace(/\r/g, '').trim().slice(0, n);
const ckey = (s: unknown) => String(s || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
const newId = () => 'k' + Date.now().toString(36).slice(-5) + Math.random().toString(36).slice(2, 6);
function newCode() { const a = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'; let o = ''; for (let i = 0; i < 6; i++) o += a.charAt(Math.floor(Math.random() * a.length)); return o; }
function addDays(ymd: string, n: number) { const p = ymd.split('-').map(Number); return new Date(Date.UTC(p[0], p[1] - 1, p[2] + n)).toISOString().slice(0, 10); }
const FMT = new Intl.DateTimeFormat('sv-SE', { timeZone: 'Europe/Warsaw', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hour12: false });
const fmt = (t: unknown) => { const d = time(t); return d ? FMT.format(d).replace(',', '') : ''; };

function cfgOf(m: O) {
  const raw: O = m.ustawienia || {}, v = (l: string) => setting(SETDEF, raw, l);
  const iv = v('Odstępy powtórek w dniach (pudełka 1–5)').split(/[,;\s]+/).map(Number).filter((x) => x > 0);
  while (iv.length < 5) iv.push(iv.length ? iv[iv.length - 1] * 2 : 1);
  const idl = Object.prototype.hasOwnProperty.call(raw, 'Pole danych uczestnika (puste = wyłączone)') ? clean(raw['Pole danych uczestnika (puste = wyłączone)'], 60) : String(SETDEF[6].def);
  return {
    pin: m.pin || {}, title: v('Nazwa'), palette: v('Paleta kolorów'),
    ivals: iv.slice(0, 5).map((x) => Math.min(365, Math.round(x))),
    newMax: Math.max(1, Math.min(200, Number(v('Nowe karty w jednej sesji')) || 20)),
    reg: v('Rejestracja nowych uczestników') !== 'Zamknięta',
    idLabel: idl,
    terms: termList(m.terminy),
  };
}
// Terminy kolokwiów (panel → Dostęp): nazwa, dzień RRRR-MM-DD i talie (także „Przedmiot / *”).
type Term = { name: string; date: string; decks: string[] };
export function termList(v: unknown): Term[] {
  return (Array.isArray(v) ? v : []).map((t: O) => ({ name: clean(t && t.name, 40), date: String(t && t.date || ''),
    decks: (Array.isArray(t && t.decks) ? t.decks : []).map((x: unknown) => clean(x, 60)).filter((x: string) => x) }))
    .filter((t) => t.name && /^\d{4}-\d{2}-\d{2}$/.test(t.date) && t.decks.length).slice(0, 30)
    .sort((a, b) => (a.date < b.date ? -1 : a.date > b.date ? 1 : 0));
}
type C = ReturnType<typeof cfgOf>;

// ---------- dane ----------
type Card = { id: string; deck: string; f: string; b: string; h: string; on: boolean; panel: string };
type G = { id: number; name: string; code: string; decks: string[]; on: boolean; albums: string[] };
type U = { key: string; name: string; ph: string; created: Date; last: Date | null; uid: string; group: string; on: boolean; entry: Date | null };
type P = { id: string; deck: string; box: number; next: string; n: number; bad: number; last: Date; sid: string };
async function cards(sql: Sql): Promise<Card[]> {
  return (await sql`select * from qfiszki.karty order by poz`).map((r) => ({ id: r.id, deck: r.talia, f: r.przod, b: r.tyl, h: r.podp, on: r.aktywne, panel: r.panel ? new Date(r.panel).toISOString() : '' }));
}
async function groups(sql: Sql): Promise<G[]> {
  return (await sql`select * from qfiszki.grupy order by id`).map((r) => ({ id: Number(r.id), name: r.nazwa, code: r.kod, decks: r.talie || [], on: r.aktywna, albums: r.albumy || [] }));
}
const uOf = (r: O): U => ({ key: r.klucz, name: r.pseudonim, ph: r.pin, created: r.utworzono, last: r.ostatnio, uid: r.dane, group: r.grupa, on: r.aktywny, entry: r.wejscie || null });
async function users(sql: Sql): Promise<U[]> { return (await sql`select * from qfiszki.uczestnicy order by utworzono, klucz`).map(uOf); }
async function prog(sql: Sql, key?: string): Promise<(P & { key: string })[]> {
  const rows = key ? await sql`select * from qfiszki.postepy where klucz = ${key}` : await sql`select * from qfiszki.postepy`;
  return rows.map((r) => ({ key: r.klucz, id: r.karta, deck: r.talia, box: r.pudelko, next: r.nastepna, n: r.odp, bad: r.pomylki, last: r.ostatnio, sid: r.sesja }));
}
function decks(cs: Card[]) {
  const m: O = {}, order: string[] = [];
  cs.forEach((c) => { if (!c.on) return; if (!m[c.deck]) { m[c.deck] = { name: c.deck, n: 0 }; order.push(c.deck); } m[c.deck].n++; });
  return order.map((k) => m[k] as { name: string; n: number });
}
// Grupy uczestnika: ta, w której założono konto, i każda inna, na której liście jest jego numer albumu (student zapisany na kilka
// przedmiotów ma jedno konto, jedne postępy i karty wszystkich swoich przedmiotów). Grupa z listą obejmuje tylko osoby z listy.
function groupsOf(u: Pick<U, 'group' | 'name'>, gs: G[]): G[] {
  if (!u.group) return [];
  const home = (g: G) => nkey(g.name) === nkey(u.group);
  return gs.filter((g) => g.albums.length ? onList(g, u.name) : home(g)).sort((a, b) => Number(home(b)) - Number(home(a)));
}
// Talie dostępne uczestnikowi (null = wszystkie): suma talii jego grup.
function allowed(u: Pick<U, 'group' | 'name'>, gs: G[]): string[] | null {
  if (!u.group) return null;
  const mine = groupsOf(u, gs);
  return mine.some((g) => !g.decks.length) ? null : [...new Set(mine.flatMap((g) => g.decks))];
}
const groupNames = (u: U, gs: G[]) => { const n = groupsOf(u, gs).map((g) => g.name); return n.length ? n : (u.group ? [u.group] : []); };
// Wpis grupy „Przedmiot / *” obejmuje wszystkie talie „Przedmiot / …”, także dodane później.
const subjOf = (deck: string) => { const m = String(deck).match(/^(.+?)\s+\/\s+(.+)$/); return m ? nkey(m[1]) : null; };
const canSee = (al: string[] | null, deck: string) => al === null || al.some((x) => {
  if (nkey(x) === nkey(deck)) return true;
  const w = String(x).match(/^(.+?)\s+\/\s+\*$/);
  return !!w && subjOf(deck) === nkey(w[1]);
});
// Numer albumu: same cyfry (spacje i inne znaki z wklejonej kolumny arkusza są pomijane).
const album = (v: unknown) => String(v ?? '').replace(/\D/g, '').slice(0, 12);
const albumList = (v: unknown) => [...new Set((Array.isArray(v) ? v : String(v ?? '').split(/[\n\r\t,;]+/)).map(album).filter((x) => x.length >= 3))].slice(0, 3000);
const onList = (g: G, name: string) => g.albums.indexOf(album(name)) >= 0 && /^\s*\d+\s*$/.test(name);

// ---------- logowanie ----------
async function pinOk(pin: string, key: string, stored: string) {
  if (stored.indexOf('$') > 0) return await pinSkrot(pin, stored);
  return stored === djb(key + '|' + pin + '|qf');   // dawny skrót z arkusza
}
async function access(sql: Sql, u: U, out: O): Promise<O> {
  if (!u.on) return { error: 'Dostęp do fiszek został wyłączony. Skontaktuj się z prowadzącym.' };
  if (u.group) {
    const all = await groups(sql), gs = all.filter((x) => x.on), g = gs.find((x) => nkey(x.name) === nkey(u.group)), mine = groupsOf(u, gs);
    if (!g && !mine.length) return { error: 'Twoja grupa nie ma już dostępu do fiszek. Skontaktuj się z prowadzącym.' };
    if (!mine.length) return { error: 'Twojego numeru albumu nie ma już na liście uczestników przedmiotu. Skontaktuj się z prowadzącym.' };
    out.al = allowed(u, gs);
  } else out.al = null;
  return out;
}
async function auth(sql: Sql, d: O, c: C, create: boolean): Promise<O> {
  // Numer albumu wpisany ze spacjami lub kreską („198 928”) zapisujemy samymi cyframi.
  const raw = clean(d.name, 24), name = /^[\d\s-]+$/.test(raw) ? raw.replace(/\D/g, '') : raw, key = nkey(name), pin = String(d.pin || '').trim();
  if (name.length < 2) return { error: 'Pseudonim musi mieć co najmniej 2 znaki.' };
  if (!/^\d{4,8}$/.test(pin)) return { error: 'PIN to od 4 do 8 cyfr.' };
  const [r] = await sql`select * from qfiszki.uczestnicy where klucz = ${key}`;
  if (r) {
    const u = uOf(r);
    const pr = await probaPin(sql, { mod: 'qf_ucz|' + djb(key), ip: String(d._ip), pin, na: 8, lacz: 16, konta: [{ konto: key, h: u.ph, ok: () => pinOk(pin, key, u.ph) }] });
    if (pr === 'limit') return { error: 'Zbyt wiele błędnych PIN-ów dla tego pseudonimu. Spróbuj za 10 minut.' };
    if (!pr) return { error: 'Ten pseudonim jest zajęty albo PIN jest błędny.' };
    if (u.ph.indexOf('$') < 0) await sql`update qfiszki.uczestnicy set pin = ${await hashPin(pin)} where klucz = ${key}`;
    return await access(sql, u, { key, name: u.name });
  }
  if (!create) return { error: 'Nie ma takiego uczestnika. Zaloguj się ponownie.', nouser: 1 };
  if (!c.reg) return { error: 'Rejestracja nowych uczestników jest zamknięta. Zapytaj prowadzącego.' };
  // Grupa z listą numerów albumu (np. studenci przedmiotu): pseudonimem jest numer albumu z listy, kod zaproszenia nie jest potrzebny.
  // Grupa bez listy: konto zakłada się kodem zaproszenia.
  const code = ckey(d.code);
  if (await kodLimit(sql, 'qf_code', String(d._ip))) return { error: 'Zbyt wiele nieudanych prób. Spróbuj za 10 minut.', needCode: 1 };
  const gs = (await groups(sql)).filter((x) => x.on);
  let g: G | undefined;
  if (code) {
    g = gs.find((x) => x.code && x.code === code);
    if (!g) { await kodZly(sql, 'qf_code', String(d._ip)); return { error: 'Nieprawidłowy albo nieaktywny kod zaproszenia.', needCode: 1 }; }
    if (g.albums.length && !onList(g, name)) return { error: 'Tego numeru albumu nie ma na liście uczestników przedmiotu. Sprawdź numer albo napisz do prowadzącego.' };
  } else {
    g = gs.find((x) => x.albums.length && onList(x, name));
    if (!g) {
      if (/^\s*\d+\s*$/.test(name) && gs.some((x) => x.albums.length)) return { error: 'Tego numeru albumu nie ma na liście uczestników przedmiotu. Sprawdź numer albo napisz do prowadzącego.' };
      return { error: 'Nowe konto wymaga kodu zaproszenia od prowadzącego.', needCode: 1 };
    }
  }
  const ph = await hashPin(pin);
  const ins = await sql`insert into qfiszki.uczestnicy (klucz, pseudonim, pin, ostatnio, dane, grupa) values (${key}, ${name}, ${ph}, now(), ${g.albums.length ? album(name) : clean(d.uid, 80)}, ${g.name})
    on conflict (klucz) do nothing returning klucz`;
  if (!ins.length) {   // równoczesna rejestracja tego samego pseudonimu
    const [again] = await sql`select * from qfiszki.uczestnicy where klucz = ${key}`;
    return again && await pinOk(pin, key, again.pin) ? await access(sql, uOf(again), { key, name: again.pseudonim }) : { error: 'Ten pseudonim jest zajęty albo PIN jest błędny.' };
  }
  return { key, name, created: 1, al: allowed({ group: g.name, name }, gs) };
}

function summary(deck: { name: string }, cs: Card[], pm: Record<string, P>, td: string) {
  const o = { name: deck.name, n: 0, due: 0, fresh: 0, known: 0, boxes: [0, 0, 0, 0, 0], next: '' };
  cs.forEach((c) => {
    if (!c.on || c.deck !== deck.name) return;
    o.n++;
    const p = pm[c.id];
    if (!p) { o.fresh++; return; }
    o.boxes[Math.min(5, Math.max(1, p.box)) - 1]++;
    if (p.box >= 4) o.known++;
    if (!p.next || p.next <= td) o.due++; else if (!o.next || p.next < o.next) o.next = p.next;
  });
  return o;
}
// Powtórki pod termin kolokwium: karta z zakresu najbliższego kolokwium, której plan wypada dopiero po nim, wraca
// w jednym z trzech ostatnich dni przed kolokwium (dzień wybiera skrót identyfikatora karty, żeby rozłożyć karty),
// chyba że uczestnik powtarzał ją już w tym dniu lub później. Zmienia tylko termin widoczny w aplikacji, nie zapis w bazie.
const DAY = new Intl.DateTimeFormat('sv-SE', { timeZone: 'Europe/Warsaw', year: 'numeric', month: '2-digit', day: '2-digit' });
function termFor(terms: Term[], deck: string, td: string) { return terms.find((t) => t.date > td && canSee(t.decks, deck)) || null; }
export function examNext(p: P, deck: string, terms: Term[], td: string): string {
  const t = termFor(terms, deck, td); if (!t || !p.next) return p.next;
  const cap = addDays(t.date, -1 - (parseInt(djb(p.id), 36) % 3)), last = p.last ? DAY.format(new Date(p.last)) : '';
  return p.next > cap && last < cap ? cap : p.next;
}
function withTerms<T extends P>(rows: T[], deckOf: (id: string) => string | undefined, terms: Term[], td: string) {
  if (terms.length) rows.forEach((p) => { const d = deckOf(p.id); if (d) p.next = examNext(p, d, terms, td); });
  return rows;
}
const pmap = (rows: P[]) => { const m: Record<string, P> = {}; rows.forEach((p) => { m[p.id] = p; }); return m; };

// Licznik wejść: nowe wejście, gdy od ostatniego wejścia i ostatniej odpowiedzi minęło co najmniej 30 minut
// (odświeżenie strony ani powrót do listy talii w trakcie nauki nie liczą się podwójnie).
async function countEntry(sql: Sql, key: string) {
  const [r] = await sql`select (coalesce(greatest(wejscie, ostatnio), '-infinity') < now() - interval '30 minutes') as nowe, (wejscie is null) as pierwsze
    from qfiszki.uczestnicy where klucz = ${key}`;
  if (!r) return;
  await sql`update qfiszki.uczestnicy set wejscie = now() where klucz = ${key}`;
  if (r.nowe || r.pierwsze) await sql`insert into qfiszki.wejscia (klucz, dzien, n) values (${key}, ${today()}, 1)
    on conflict (klucz, dzien) do update set n = qfiszki.wejscia.n + 1`;
}
// Pewność a wynik: cal[p][r] – liczba odpowiedzi z pewnością p (0 zgaduję, 1 chyba wiem, 2 na pewno) i oceną r (0 nie wiem, 1 prawie, 2 wiem).
const cal0 = () => [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
async function calOf(sql: Sql, key: string) {
  const c = cal0();
  (await sql`select pewnosc, ocena, count(*)::int as n from qfiszki.odpowiedzi
    where klucz = ${key} and pewnosc is not null and czas > now() - interval '30 days' group by pewnosc, ocena`).forEach((r) => { c[r.pewnosc][r.ocena] = r.n; });
  return c;
}
async function login(sql: Sql, d: O, c: C) {
  const u = await auth(sql, d, c, !!d.create);
  if (u.error) return { ok: 0, error: u.nouser ? 'Nie ma konta o tym pseudonimie. Przy pierwszym wejściu wybierz „Pierwsze wejście” i wpisz kod zaproszenia.' : u.error, needCode: u.needCode || 0, nouser: u.nouser || 0 };
  await countEntry(sql, u.key);
  const cs = await cards(sql), td = today(), dk: O = {};
  cs.forEach((x) => { dk[x.id] = x.deck; });
  const pm = pmap(withTerms(await prog(sql, u.key), (id) => dk[id], c.terms, td));
  const vis = decks(cs).filter((d) => canSee(u.al, d.name));
  const terms = c.terms.filter((t) => t.date >= td).map((t) => ({ name: t.name, date: t.date, decks: vis.filter((d) => canSee(t.decks, d.name)).map((d) => d.name) })).filter((t) => t.decks.length);
  return { ok: 1, name: u.name, created: u.created || 0, today: td, cal: await calOf(sql, u.key), terms, decks: vis.map((d) => summary(d, cs, pm, td)) };
}
async function load(sql: Sql, d: O, c: C) {
  const u = await auth(sql, d, c, false); if (u.error) return { ok: 0, error: u.error, relogin: 1 };
  // Jedna talia (deck) albo kilka naraz (decks: talie jednego przedmiotu, np. „Analiza matematyczna 3 / W8”, „… / W9”).
  const want = (Array.isArray(d.decks) && d.decks.length ? d.decks : [d.deck]).slice(0, 60).map((x: unknown) => String(x ?? ''));
  if (want.some((x: string) => !canSee(u.al, x))) return { ok: 0, error: 'Ta talia nie jest dostępna dla Twojej grupy.' };
  const td = today(), all = await cards(sql), dk: O = {};
  all.forEach((x) => { dk[x.id] = x.deck; });
  const pm = pmap(withTerms(await prog(sql, u.key), (id) => dk[id], c.terms, td));
  const cs = all.filter((x) => x.on && want.indexOf(x.deck) >= 0).map((x) => {
    const p = pm[x.id]; return { id: x.id, deck: x.deck, f: x.f, b: x.b, h: x.h, box: p ? p.box : 0, next: p ? p.next : '', bad: p ? p.bad : 0 };
  });
  if (!cs.length) return { ok: 0, error: 'Ta talia jest pusta albo została wyłączona.' };
  // Karty pojęć (wiersz „@pojecia: id, id” na tyle karty): po błędzie aplikacja pokazuje kartę pojęcia, od którego zadanie zależy.
  // Dołączamy te spoza wczytanych talii, jeśli uczestnik ma do nich dostęp.
  const have = new Set(cs.map((x) => x.id)), need = new Set<string>();
  cs.forEach((x) => { const m = x.b.match(/^@pojecia:\s*(.+)$/m); if (m) m[1].split(/[,;\s]+/).forEach((k) => { if (k && !have.has(k)) need.add(k); }); });
  const extra = all.filter((x) => x.on && need.has(x.id) && canSee(u.al, x.deck)).slice(0, 200).map((x) => {
    const p = pm[x.id]; return { id: x.id, deck: x.deck, f: x.f, b: x.b, h: x.h, box: p ? p.box : 0, next: p ? p.next : '', bad: p ? p.bad : 0 };
  });
  return { ok: 1, deck: d.deck, today: td, ivals: c.ivals, newMax: c.newMax, cards: cs, extra };
}
function leitner(box: number, r: string, ivals: number[], td: string, free: boolean, next: string) {
  if (free && r !== 'bad') return box > 0 ? { box, next: next || td } : { box: 1, next: addDays(td, ivals[0]) };
  const nb = r === 'ok' ? Math.min(5, Math.max(1, box) + 1) : (r === 'bad' ? 1 : Math.max(1, box));
  return { box: nb, next: addDays(td, r === 'almost' ? 1 : ivals[nb - 1]) };
}
async function sync(sql: Sql, d: O, c: C) {
  const u = await auth(sql, d, c, false); if (u.error) return { ok: 0, error: u.error, relogin: 1 };
  const items = (d.items || []).slice(0, 200), deckOf: O = {};
  (await cards(sql)).forEach((x) => { if (canSee(u.al, x.deck)) deckOf[x.id] = x.deck; });
  return await sql.begin(async (t) => {
    const tx = t as unknown as Sql;
    await tx`select pg_advisory_xact_lock(hashtext(${'qf_u|' + u.key}))`;
    const pm = pmap(await prog(tx, u.key)), td = today(); let saved = 0;
    for (const it of items) {
      const id = String(it.id || ''), r = it.r === 'ok' || it.r === 'bad' ? it.r : 'almost', sid = String(it.sid || '').slice(0, 40);
      const pw = it.p === 0 || it.p === 1 || it.p === 2 ? it.p : null;
      const tryb = it.m === 'm' || it.m === 'r' || it.m === 'k' ? it.m : (it.free ? 'w' : 'p');
      const luka = Math.max(0, Math.min(9, Math.floor(Number(it.g) || 0))), war = Number(it.v) >= 1 && Number(it.v) <= 50 ? Math.floor(Number(it.v)) : null;
      if (!deckOf[id]) continue;
      let p = pm[id];
      if (p && sid && p.sid === sid) continue;
      // „Zgaduję”, a potem „Wiem”: trafne zgadnięcie planujemy jak „Prawie” (karta wraca jutro), w dzienniku zostaje ocena „Wiem”
      // (decyzja właściciela, 2026-12-15).
      const nx = leitner(p ? p.box : 0, pw === 0 && r === 'ok' ? 'almost' : r, c.ivals, td, !!it.free, p ? p.next : '');
      if (p) { p.box = nx.box; p.next = nx.next; p.n++; if (r === 'bad') p.bad++; p.sid = sid; }
      else { p = { id, deck: deckOf[id], box: nx.box, next: nx.next, n: 1, bad: r === 'bad' ? 1 : 0, last: new Date(), sid }; pm[id] = p; }
      await tx`insert into qfiszki.postepy (klucz, karta, talia, pudelko, nastepna, odp, pomylki, ostatnio, sesja)
        values (${u.key}, ${id}, ${deckOf[id]}, ${p.box}, ${p.next}, ${p.n}, ${p.bad}, now(), ${sid})
        on conflict (klucz, karta) do update set pudelko = excluded.pudelko, nastepna = excluded.nastepna, odp = excluded.odp,
          pomylki = excluded.pomylki, ostatnio = now(), sesja = excluded.sesja`;
      await tx`insert into qfiszki.odpowiedzi (klucz, karta, talia, ocena, pewnosc, tryb, wpis, luka, wariant)
        values (${u.key}, ${id}, ${deckOf[id]}, ${r === 'ok' ? 2 : r === 'bad' ? 0 : 1}, ${pw}, ${tryb}, ${it.w === 1}, ${luka}, ${war})`;
      saved++;
    }
    if (saved) await tx`update qfiszki.uczestnicy set ostatnio = now(), zmiana = now() where klucz = ${u.key}`;
    return { ok: 1, saved };
  });
}

// ---------- prowadzący ----------
async function stats(sql: Sql, deck: string, c: C) {
  const cs = (await cards(sql)).filter((x) => x.on && x.deck === deck), ids: O = {}, td = today();
  cs.forEach((x) => { ids[x.id] = x; });
  const by: O = {}, card: O = {};
  withTerms(await prog(sql), (id) => ids[id] ? deck : undefined, c.terms, td).forEach((p) => {
    if (!ids[p.id]) return;
    const b = by[p.key] || (by[p.key] = { seen: 0, known: 0, due: 0, n: 0, bad: 0, boxes: [0, 0, 0, 0, 0], last: null });
    b.seen++; b.n += p.n; b.bad += p.bad; b.boxes[Math.min(5, Math.max(1, p.box)) - 1]++;
    if (p.box >= 4) b.known++;
    if (!p.next || p.next <= td) b.due++;
    if (p.last && (!b.last || p.last > b.last)) b.last = p.last;
    const k = card[p.id] || (card[p.id] = { n: 0, bad: 0, users: 0, box1: 0, boxSum: 0 });
    k.n += p.n; k.bad += p.bad; k.users++; k.boxSum += p.box; if (p.box === 1) k.box1++;
  });
  // Pewność a wynik w tej talii: na osobę i na kartę („na pewno”, a ocena „nie wiem” lub „prawie”)
  const pc: O = {}, kc: O = {}, all = cal0(), list = Object.keys(ids);
  if (list.length) (await sql`select klucz, karta, pewnosc, ocena, count(*)::int as n from qfiszki.odpowiedzi
    where karta in ${sql(list)} and pewnosc is not null group by klucz, karta, pewnosc, ocena`).forEach((r) => {
    (pc[r.klucz] || (pc[r.klucz] = cal0()))[r.pewnosc][r.ocena] += r.n; all[r.pewnosc][r.ocena] += r.n;
    const k = kc[r.karta] || (kc[r.karta] = { sure: 0, sureBad: 0 });
    if (r.pewnosc === 2) { k.sure += r.n; if (r.ocena < 2) k.sureBad += r.n; }
  });
  const gs = await groups(sql);
  const people = (await users(sql)).filter((u) => canSee(allowed(u, gs), deck) || by[u.key]).map((u) => {
    const b = by[u.key] || { seen: 0, known: 0, due: 0, n: 0, bad: 0, boxes: [0, 0, 0, 0, 0], last: null };
    return { name: u.name, uid: u.uid, group: groupNames(u, gs).join(', '), on: u.on, total: cs.length, seen: b.seen, known: b.known, due: b.due, fresh: cs.length - b.seen, answers: b.n,
      acc: b.n ? Math.round(100 * (b.n - b.bad) / b.n) : null, boxes: b.boxes, last: b.last ? fmt(b.last) : '', cal: pc[u.key] || null };
  }).sort((a, b) => b.known - a.known || b.seen - a.seen || (a.name < b.name ? -1 : 1));
  const hard = cs.map((x) => {
    const k = card[x.id] || { n: 0, bad: 0, users: 0, box1: 0, boxSum: 0 };
    const q = kc[x.id] || { sure: 0, sureBad: 0 };
    return { id: x.id, f: x.f, b: x.b, answers: k.n, err: k.n ? Math.round(100 * k.bad / k.n) : null, users: k.users, box1: k.box1, avgBox: k.users ? Math.round(10 * k.boxSum / k.users) / 10 : null, sure: q.sure, sureBad: q.sureBad };
  }).sort((a, b) => (b.err === null ? -1 : b.err) - (a.err === null ? -1 : a.err) || b.box1 - a.box1);
  const illusion = cs.map((x) => ({ id: x.id, f: x.f, b: x.b, ...(kc[x.id] || { sure: 0, sureBad: 0 }) })).filter((x) => x.sureBad > 0)
    .sort((a, b) => b.sureBad - a.sureBad || b.sureBad / b.sure - a.sureBad / a.sure).slice(0, 15);
  return { deck, cards: cs.length, people, hard, cal: all, illusion };
}
// Aktywność: wejścia z ostatnich 30 dni (dzień po dniu) oraz zestawienie każdej osoby; filtr grupy działa w panelu.
async function ruch(sql: Sql) {
  const td = today(), od = addDays(td, -29), us = await users(sql), gs = await groups(sql);
  const days = (await sql`select klucz, dzien::text as d, n from qfiszki.wejscia where dzien >= ${od} order by dzien`).map((r) => [r.klucz, r.d, Number(r.n)]);
  const tot: O = {};
  (await sql`select klucz, sum(n)::int as n, count(*)::int as dni, max(dzien)::text as ost from qfiszki.wejscia group by klucz`).forEach((r) => { tot[r.klucz] = r; });
  const pr: O = {};
  (await sql`select klucz, sum(odp)::int as odp, count(*)::int as karty, count(*) filter (where pudelko >= 4)::int as opan from qfiszki.postepy group by klucz`).forEach((r) => { pr[r.klucz] = r; });
  const [wd] = await sql`select coalesce(min(dzien), current_date)::text as od from qfiszki.wejscia`;
  // Pewność a wynik i tryb przeplatany (od wdrożenia dziennika odpowiedzi, 2026-12-15)
  const pw: O = {};
  // wr: [z zapisem odpowiedzi, w tym „Wiem”, bez zapisu, w tym „Wiem”]
  (await sql`select klucz, pewnosc, ocena, tryb, wpis, count(*)::int as n from qfiszki.odpowiedzi group by klucz, pewnosc, ocena, tryb, wpis`).forEach((r) => {
    const x = pw[r.klucz] || (pw[r.klucz] = { cal: cal0(), mix: 0, wr: [0, 0, 0, 0] });
    if (r.pewnosc !== null) x.cal[r.pewnosc][r.ocena] += r.n;
    if (r.tryb === 'm') x.mix += r.n;
    const j = r.wpis ? 0 : 2; x.wr[j] += r.n; if (r.ocena === 2) x.wr[j + 1] += r.n;
  });
  return { ok: 1, today: td, from: od, since: wd.od,
    groups: gs.map((g) => ({ name: g.name, albums: g.albums })),
    users: us.map((u) => { const t = tot[u.key] || {}, p = pr[u.key] || {};
      return { key: u.key, name: u.name, uid: u.uid, group: u.group, groups: groupNames(u, gs), on: u.on, created: fmt(u.created), entry: fmt(u.entry),
        n: t.n || 0, days: t.dni || 0, answers: p.odp || 0, seen: p.karty || 0, known: p.opan || 0, last: fmt(u.last),
        cal: pw[u.key] ? pw[u.key].cal : null, mix: pw[u.key] ? pw[u.key].mix : 0, wr: pw[u.key] ? pw[u.key].wr : [0, 0, 0, 0] }; }),
    days };
}
async function accessView(sql: Sql) {
  const gs = await groups(sql), us = await users(sql), n: O = {};
  const all: O = {};   // n: konta założone w grupie, all: razem z osobami z listy, które mają konto w innej grupie
  us.forEach((u) => { const k = nkey(u.group); n[k] = (n[k] || 0) + 1; groupNames(u, gs).forEach((x) => { all[nkey(x)] = (all[nkey(x)] || 0) + 1; }); });
  return { ok: 1, decks: decks(await cards(sql)).map((d) => d.name), today: today(), terms: termList((await new Kv(sql, S).all()).terminy),
    groups: gs.map((g) => ({ name: g.name, code: g.code, decks: g.decks, on: g.on, users: n[nkey(g.name)] || 0, members: all[nkey(g.name)] || 0, albums: g.albums })),
    users: us.map((u) => ({ key: u.key, name: u.name, uid: u.uid, group: u.group, groups: groupNames(u, gs), on: u.on, last: fmt(u.last) })) };
}
const gDecks = (v: unknown) => (Array.isArray(v) ? v : []).map((x) => clean(x, 60)).filter((x) => x);

// Import z quizu: pytania Q Quizu z bazy (kolumny jak w karcie Pytania).
async function quizRows(sql: Sql): Promise<string[][]> {
  return (await sql`select v from qquiz.pytania where prow = '' order by poz, id`).map((r) => (r.v as unknown[]).map((x) => x === null || x === undefined ? '' : String(x))).filter((r) => String(r[1] || '').trim());
}
function quizBack(r: string[]) {
  const kind = String(r[11] || '').toLowerCase(); let a: string;
  if (kind.indexOf('liczb') >= 0) { const tol = String(r[14] || '').trim(); a = String(r[13] || '').trim() + (tol && Number(tol.replace(',', '.')) ? ' (± ' + tol + ')' : ''); }
  else {
    const k = 'ABCD'.indexOf(String(r[6] || '').trim().toUpperCase()), tf = kind.indexOf('prawda') >= 0;
    a = tf ? (k === 1 ? String(r[3] || 'Fałsz') : String(r[2] || 'Prawda')) : (k >= 0 ? String(r[2 + k] || '') : '');
  }
  const ex = text(r[12], 1500);
  return text(a, 800) + (ex ? '\n\n' + ex : '');
}

async function cardList(sql: Sql) {
  const cs = await cards(sql), order: string[] = [], n: O = {};
  cs.forEach((x) => { if (!(x.deck in n)) { n[x.deck] = 0; order.push(x.deck); } n[x.deck]++; });
  return { ok: 1, decks: order.map((k) => ({ name: k, n: n[k] })), cards: cs.map((x) => ({ id: x.id, deck: x.deck, f: x.f, b: x.b, h: x.h, on: x.on })) };
}
async function admin(sql: Sql, d: O, c: C) {
  const bad = await pinErr(sql, 'qf', c.pin, d); if (bad) return bad;
  const op = d.op;
  if (op === 'load') { const n = await sql`select count(*)::int as n from qfiszki.uczestnicy`; const q = await sql`select count(*)::int as n from qquiz.pytania where prow = ''`; return { ok: 1, title: c.title, palette: c.palette, decks: decks(await cards(sql)), users: n[0].n, quiz: q[0].n > 0, edit: 1 }; }
  if (op === 'stats') return { ok: 1, stats: await stats(sql, String(d.deck || ''), c) };
  if (op === 'quizcats') {
    const m: O = {}, order: string[] = [];
    (await quizRows(sql)).forEach((r) => { const k = clean(r[0], 60) || 'Bez kategorii'; if (!m[k]) { m[k] = 0; order.push(k); } m[k]++; });
    return { ok: 1, cats: order.map((k) => ({ name: k, n: m[k] })) };
  }
  if (op === 'import') {
    return await sql.begin(async (t) => {
      const tx = t as unknown as Sql;
      await tx`select pg_advisory_xact_lock(hashtext('qf_admin'))`;
      const cat = String(d.cat || 'Wszystkie'), deck = clean(d.deck, 60), onlyOn = d.onlyActive !== false, have: O = {}, add: O[] = [];
      let skip = 0;
      const cs = await cards(tx); cs.forEach((x) => { have[nkey(x.deck) + '|' + nkey(x.f)] = 1; });
      const [mp] = await tx`select coalesce(max(poz), 0)::int as m from qfiszki.karty`;
      (await quizRows(tx)).forEach((r) => {
        const rc = clean(r[0], 60) || 'Bez kategorii';
        if (cat !== 'Wszystkie' && rc !== cat) return;
        if (onlyOn && String(r[7]).toUpperCase() !== 'TAK') return;
        const dk = deck || rc, f = text(r[1], 1500), b = quizBack(r);
        if (!b) return;
        if (have[nkey(dk) + '|' + nkey(f)]) { skip++; return; }
        have[nkey(dk) + '|' + nkey(f)] = 1;
        add.push({ id: newId() + add.length, poz: mp.m + 1 + add.length, talia: dk, przod: f, tyl: b, podp: '', aktywne: true, panel: new Date() });
      });
      if (add.length) await tx`insert into qfiszki.karty ${tx(add)}`;
      if (add.length) await new Kv(tx, S).put('karty', new Date().toISOString());
      return { ok: 1, added: add.length, skipped: skip };
    });
  }
  if (op === 'cards') return await cardList(sql);
  if (op === 'csave' || op === 'cdel' || op === 'con' || op === 'cren') {
    const r: O = await sql.begin(async (t) => {
      const tx = t as unknown as Sql, kv = new Kv(tx, S);
      await tx`select pg_advisory_xact_lock(hashtext('qf_admin'))`;
      const ids = (Array.isArray(d.ids) ? d.ids : []).map((x: unknown) => String(x)).slice(0, 5000);
      let msg = '';
      if (op === 'csave') {
        const deck = clean(d.deck, 60), f = text(d.f, 1500);
        if (!deck || !f) return { ok: 0, error: 'Karta musi mieć talię i treść pytania.' };
        const row = { talia: deck, przod: f, tyl: text(d.b, 2500), podp: text(d.h, 500), aktywne: d.on !== false };
        if (d.id) {
          const up = await tx`update qfiszki.karty set talia = ${row.talia}, przod = ${row.przod}, tyl = ${row.tyl}, podp = ${row.podp}, aktywne = ${row.aktywne}, panel = now() where id = ${String(d.id)} returning id`;
          if (!up.length) return { ok: 0, error: 'Tej karty już nie ma (mogła zostać usunięta w arkuszu).' };
          await tx`update qfiszki.postepy set talia = ${deck} where karta = ${String(d.id)}`;
          await tx`update qfiszki.odpowiedzi set talia = ${deck} where karta = ${String(d.id)}`;
          msg = 'Zapisano kartę.';
        } else {
          const [mp] = await tx`select coalesce(max(poz), 0)::int as m from qfiszki.karty`;
          await tx`insert into qfiszki.karty (id, poz, talia, przod, tyl, podp, aktywne, panel) values (${newId()}, ${mp.m + 1}, ${row.talia}, ${row.przod}, ${row.tyl}, ${row.podp}, ${row.aktywne}, now())`;
          msg = 'Dodano kartę.';
        }
      } else if (op === 'con') {
        const n = (await tx`update qfiszki.karty set aktywne = ${!!d.on}, panel = now() where id in ${tx(ids.length ? ids : [''])} returning id`).length;
        msg = (d.on ? 'Włączono' : 'Wyłączono') + ' karty: ' + n + '.';
      } else if (op === 'cdel') {
        const gone = (await tx`delete from qfiszki.karty where id in ${tx(ids.length ? ids : [''])} returning id`).map((x) => x.id as string);
        // Usunięte w panelu nie wracają przy publikacji arkusza, dopóki arkusz nie dostanie nowej karty Karty.
        const m = await kv.all(), dead: O = m.kusun || {}, now = new Date().toISOString(), old = new Date(Date.now() - 60 * 86400000).toISOString();
        Object.keys(dead).forEach((k) => { if (String(dead[k]) < old) delete dead[k]; });
        gone.forEach((k) => { dead[k] = now; });
        await kv.put('kusun', dead);
        msg = 'Usunięto karty: ' + gone.length + '.';
      } else {
        const from = clean(d.deck, 60), to = clean(d.to, 60);
        if (!from || !to) return { ok: 0, error: 'Podaj nową nazwę talii.' };
        if (nkey(from) !== nkey(to) && (await cards(tx)).some((x) => nkey(x.deck) === nkey(to))) return { ok: 0, error: 'Talia o tej nazwie już istnieje.' };
        const n = (await tx`update qfiszki.karty set talia = ${to}, panel = now() where talia = ${from} returning id`).length;
        await tx`update qfiszki.postepy set talia = ${to} where talia = ${from}`;
        await tx`update qfiszki.odpowiedzi set talia = ${to} where talia = ${from}`;
        for (const g of await groups(tx)) {
          if (g.decks.some((x) => x === from)) await tx`update qfiszki.grupy set talie = ${g.decks.map((x) => x === from ? to : x)}, zmiana = now() where id = ${g.id}`;
        }
        msg = 'Zmieniono nazwę talii (' + n + ' ' + (n === 1 ? 'karta' : 'kart') + ').';
      }
      await kv.put('karty', new Date().toISOString());
      return { ok: 1, msg };
    });
    if (!r.ok) return r;
    return { ...(await cardList(sql)), msg: r.msg };
  }
  if (op === 'access') return await accessView(sql);
  if (op === 'tset') {
    const list = termList(d.terms);
    await new Kv(sql, S).put('terminy', list);
    return { ...(await accessView(sql)), msg: list.length ? 'Zapisano terminy kolokwiów: ' + list.length + '.' : 'Usunięto terminy kolokwiów.' };
  }
  if (op === 'ruch') return await ruch(sql);
  if (op === 'udel') {
    // Usunięcie konta razem z postępami (prawo do usunięcia danych). Osoba może później założyć konto od nowa z kodem grupy.
    const r: O = await sql.begin(async (t) => {
      const tx = t as unknown as Sql, key = String(d.key ?? '');
      await tx`select pg_advisory_xact_lock(hashtext('qf_admin'))`;
      const [u] = await tx`delete from qfiszki.uczestnicy where klucz = ${key} returning pseudonim`;
      if (!u) return { ok: 0, error: 'Nie ma takiego uczestnika.' };
      await tx`delete from qfiszki.postepy where klucz = ${key}`;
      return { ok: 1, msg: 'Usunięto konto ' + u.pseudonim + ' i jego postępy.' };
    });
    if (!r.ok) return r;
    return { ...(await accessView(sql)), msg: r.msg };
  }
  if (op === 'upin') {
    // Nowy PIN zamiast zapomnianego: losuje go serwer i oddaje tylko w tej odpowiedzi, w bazie zostaje skrót. Konto i postępy się nie
    // zmieniają, a stary PIN przestaje działać na wszystkich urządzeniach. Kasujemy też licznik błędnych prób tego konta.
    const key = String(d.key ?? ''), nowy = String(crypto.getRandomValues(new Uint32Array(1))[0] % 1000000).padStart(6, '0');
    const [u] = await sql`update qfiszki.uczestnicy set pin = ${await hashPin(nowy)}, zmiana = now() where klucz = ${key} returning pseudonim`;
    if (!u) return { ok: 0, error: 'Nie ma takiego uczestnika.' };
    await sql`delete from wspolne.limity where starts_with(klucz, ${'qf_ucz|' + djb(key) + '|'})`;
    return { ok: 1, name: u.pseudonim, nowyPin: nowy };
  }
  if (op === 'uset' || op === 'gadd' || op === 'gset' || op === 'gdel') {
    const r: O = await sql.begin(async (t) => {
      const tx = t as unknown as Sql;
      await tx`select pg_advisory_xact_lock(hashtext('qf_admin'))`;
      const gs = await groups(tx);
      if (op === 'uset') {
        const [u] = await tx`select pseudonim from qfiszki.uczestnicy where klucz = ${String(d.key)}`;
        if (!u) return { ok: 0, error: 'Nie ma takiego uczestnika.' };
        if (Object.prototype.hasOwnProperty.call(d, 'group')) {
          const g = clean(d.group, 40);
          if (g && !gs.some((x) => nkey(x.name) === nkey(g))) return { ok: 0, error: 'Nie ma takiej grupy.' };
          await tx`update qfiszki.uczestnicy set grupa = ${g}, zmiana = now() where klucz = ${String(d.key)}`;
        }
        if (Object.prototype.hasOwnProperty.call(d, 'on')) await tx`update qfiszki.uczestnicy set aktywny = ${!!d.on}, zmiana = now() where klucz = ${String(d.key)}`;
        return { ok: 1, msg: 'Zapisano: ' + u.pseudonim + '.' };
      }
      if (op === 'gadd') {
        const name = clean(d.name, 40);
        if (!name) return { ok: 0, error: 'Podaj nazwę grupy.' };
        if (gs.some((x) => nkey(x.name) === nkey(name))) return { ok: 0, error: 'Grupa o tej nazwie już istnieje.' };
        await tx`insert into qfiszki.grupy (nazwa, kod, talie) values (${name}, ${newCode()}, ${gDecks(d.decks)})`;
        return { ok: 1, msg: 'Dodano grupę ' + name + '.' };
      }
      const g = gs.find((x) => nkey(x.name) === nkey(d.name));
      if (!g) return { ok: 0, error: 'Nie ma takiej grupy.' };
      if (op === 'gdel') {
        // Uczestnicy usuwanej grupy przechodzą do innej grupy albo zostają bez grupy z zablokowanym dostępem
        // (konto bez grupy widziałoby wszystkie talie). Konta i postępy zostają.
        let zost = 0;
        const mem = await tx`select klucz, pseudonim from qfiszki.uczestnicy where regexp_replace(lower(trim(grupa)), '[[:space:]]+', ' ', 'g') = ${nkey(g.name)}`;
        const to = clean(d.to, 40);
        const tg = to ? gs.find((x) => nkey(x.name) === nkey(to) && x.id !== g.id) : null;
        if (to && !tg) return { ok: 0, error: 'Nie ma grupy, do której mają przejść uczestnicy.' };
        if (mem.length && !tg && !d.block) return { ok: 0, error: 'Grupa ma uczestników: wskaż, co się z nimi stanie.' };
        if (mem.length) {
          if (tg) await tx`update qfiszki.uczestnicy set grupa = ${tg.name}, zmiana = now() where regexp_replace(lower(trim(grupa)), '[[:space:]]+', ' ', 'g') = ${nkey(g.name)}`;
          else {
            // student, który jest też na liście innej grupy, zostaje w niej z dostępem
            const inni = gs.filter((x) => x.id !== g.id && x.albums.length);
            for (const r of mem) { const x = inni.find((y) => onList(y, r.pseudonim)); if (x) { await tx`update qfiszki.uczestnicy set grupa = ${x.name}, zmiana = now() where klucz = ${r.klucz}`; zost++; } }
            await tx`update qfiszki.uczestnicy set grupa = '', aktywny = false, zmiana = now() where regexp_replace(lower(trim(grupa)), '[[:space:]]+', ' ', 'g') = ${nkey(g.name)}`;
          }
        }
        await tx`delete from qfiszki.grupy where id = ${g.id}`;
        return { ok: 1, msg: 'Usunięto grupę ' + g.name + '.' + (mem.length ? (tg ? ' Uczestnicy (' + mem.length + ') są teraz w grupie ' + tg.name + '.' : (zost ? ' W innych grupach z listą zostają: ' + zost + '.' : '') + (mem.length > zost ? ' Uczestnicy (' + (mem.length - zost) + ') są bez grupy, z zablokowanym dostępem.' : '')) : '') };
      }
      if (d.newCode) await tx`update qfiszki.grupy set kod = ${newCode()}, zmiana = now() where id = ${g.id}`;
      if (Object.prototype.hasOwnProperty.call(d, 'decks')) await tx`update qfiszki.grupy set talie = ${gDecks(d.decks)}, zmiana = now() where id = ${g.id}`;
      if (Object.prototype.hasOwnProperty.call(d, 'on')) await tx`update qfiszki.grupy set aktywna = ${!!d.on}, zmiana = now() where id = ${g.id}`;
      if (Object.prototype.hasOwnProperty.call(d, 'albums')) {
        const al = albumList(d.albums);
        await tx`update qfiszki.grupy set albumy = ${al}, zmiana = now() where id = ${g.id}`;
        return { ok: 1, msg: al.length ? 'Lista grupy ' + g.name + ': ' + al.length + ' ' + (al.length === 1 ? 'numer albumu' : 'numerów albumu') + '.' : 'Grupa ' + g.name + ' nie ma już listy numerów albumu (wystarczy kod zaproszenia).' };
      }
      return { ok: 1, msg: d.newCode ? 'Nowy kod grupy ' + g.name + ' (stary przestał działać).' : 'Zapisano grupę ' + g.name + '.' };
    });
    if (!r.ok) return r;
    return { ...(await accessView(sql)), msg: r.msg };
  }
  return { ok: 0, error: 'Nieznana operacja' };
}

// ---------- arkusz: przeniesienie, publikacja (Sterowanie i Karty), raport ----------
// Karty z arkusza: [nagłówek, …wiersze]; wiersz bez talii albo przodu jest pomijany, identyfikator nadaje arkusz.
function cardRows(rows: unknown[][]): O[] {
  const out: O[] = [], seen = new Set<string>();
  (rows || []).slice(1).forEach((r) => {
    const deck = clean(cell(r[0]), 60), f = text(cell(r[1]), 1500);
    let id = cell(r[5]).trim();
    if (!deck || !f) return;
    if (!id || seen.has(id)) id = newId() + out.length;
    seen.add(id);
    out.push({ id, poz: out.length + 1, talia: deck, przod: f, tyl: text(cell(r[2]), 2500), podp: text(cell(r[3]), 500), aktywne: cell(r[4]).toUpperCase() !== 'NIE' });
  });
  return out;
}
// ks: znacznik ostatniej karty Karty, którą arkusz dostał z raportu. Karty zmienione w panelu później (albo w ogóle, gdy
// arkusz znacznika nie przysyła) zostają w wersji z panelu; karty usunięte w panelu nie wracają; nowe z panelu idą na koniec.
async function putCards(tx: Sql, rows: unknown[][], ks?: string, dead?: O) {
  const sheet = cardRows(rows), ksv = String(ks || '');
  const keep = new Map<string, Card>();
  (await cards(tx)).forEach((x) => { if (x.panel && (!ksv || x.panel > ksv)) keep.set(x.id, x); });
  const out: O[] = [], used = new Set<string>();
  sheet.forEach((r) => {
    const id = String(r.id), k = keep.get(id);
    if (used.has(id)) return;
    if (k) { used.add(id); out.push({ id, poz: 0, talia: k.deck, przod: k.f, tyl: k.b, podp: k.h, aktywne: k.on, panel: k.panel }); return; }
    if (dead && dead[id] && (!ksv || String(dead[id]) > ksv)) return;
    used.add(id); out.push({ ...r, panel: null });
  });
  keep.forEach((k, id) => { if (!used.has(id)) out.push({ id, poz: 0, talia: k.deck, przod: k.f, tyl: k.b, podp: k.h, aktywne: k.on, panel: k.panel }); });
  out.forEach((r, i) => { r.poz = i + 1; });
  await tx`delete from qfiszki.karty`;
  for (let i = 0; i < out.length; i += 500) await tx`insert into qfiszki.karty ${tx(out.slice(i, i + 500), 'id', 'poz', 'talia', 'przod', 'tyl', 'podp', 'aktywne', 'panel')}`;
  return out.length;
}
export async function importAll(sql: Sql, d: O, force = false) {
  return await sql.begin(async (t) => {
    const tx = t as unknown as Sql, kv = new Kv(tx, S);
    await tx`select pg_advisory_xact_lock(hashtext('qf_admin'))`;
    const m = await kv.all();
    if (m.przeniesiono && !force) return { ok: 0, error: 'Dane Q Fiszek są już w bazie (przeniesione ' + m.przeniesiono + ').' };
    await tx`delete from qfiszki.postepy`; await tx`delete from qfiszki.uczestnicy`; await tx`delete from qfiszki.grupy`;
    const cfg: O = {}; let pin = '';
    Object.entries((d.cfg || {}) as O).forEach(([k, v]) => { if (k === PIN_LABEL) pin = cell(v).trim(); else cfg[k] = cell(v); });
    await kv.put('ustawienia', cfg);
    await kv.put('pin', await pinValue(pin.slice(0, 40)));
    await tx`delete from qfiszki.karty`;
    const nk = await putCards(tx, d.karty || []);
    const gs = ((d.grupy || []) as unknown[][]).slice(1).map((r) => ({ nazwa: clean(cell(r[0]), 40), kod: ckey(r[1]),
      talie: cell(r[2]).split(/[;\n]/).map((x) => clean(x, 60)).filter((x) => x), aktywna: cell(r[3]).toUpperCase() !== 'NIE' })).filter((g) => g.nazwa);
    if (gs.length) await tx`insert into qfiszki.grupy ${tx(gs)}`;
    const keys = new Set<string>();
    const us = ((d.uczestnicy || []) as unknown[][]).slice(1).filter((r) => cell(r[0]) && cell(r[2])).map((r) => ({
      klucz: cell(r[0]), pseudonim: cell(r[1]) || cell(r[0]), pin: cell(r[2]), utworzono: time(r[3]) || new Date(), ostatnio: time(r[4]),
      dane: cell(r[5]), grupa: clean(cell(r[6]), 40), aktywny: cell(r[7]).toUpperCase() !== 'NIE' })).filter((u) => !keys.has(u.klucz) && keys.add(u.klucz));
    for (let i = 0; i < us.length; i += 500) await tx`insert into qfiszki.uczestnicy ${tx(us.slice(i, i + 500))}`;
    const pk = new Set<string>();
    const ps = ((d.postepy || []) as unknown[][]).slice(1).filter((r) => keys.has(cell(r[0])) && cell(r[1])).map((r) => {
      const n = time(r[4]);
      return { klucz: cell(r[0]), karta: cell(r[1]), talia: cell(r[2]), pudelko: Math.min(5, Math.max(1, Number(r[3]) || 1)),
        nastepna: /^\d{4}-\d\d-\d\d/.test(cell(r[4])) && cell(r[4]).length <= 10 ? cell(r[4]).slice(0, 10) : (n ? FMT.format(n).slice(0, 10) : ''),
        odp: Number(r[5]) || 0, pomylki: Number(r[6]) || 0, ostatnio: time(r[7]) || new Date(), sesja: cell(r[8]) };
    }).filter((p) => !pk.has(p.klucz + '|' + p.karta) && pk.add(p.klucz + '|' + p.karta));
    for (let i = 0; i < ps.length; i += 1000) await tx`insert into qfiszki.postepy ${tx(ps.slice(i, i + 1000))}`;
    await kv.put('przeniesiono', new Date().toISOString());
    await log(tx, M, 'arkusz', 'import', us.length + ' uczestników');
    return { ok: 1, count: { k: nk, g: gs.length, u: us.length, p: ps.length }, pin: !!pin };
  });
}
export async function publish(sql: Sql, d: O) {
  const r = await publishCfg(new Kv(sql, S), M, d.cfg);
  let k: number | undefined;
  if (Array.isArray(d.karty)) k = await sql.begin(async (t) => { const tx = t as unknown as Sql; await tx`select pg_advisory_xact_lock(hashtext('qf_admin'))`; return await putCards(tx, d.karty, d.ksince, (await new Kv(tx, S).all()).kusun); });
  return { ok: 1, ...r, karty: k };
}
export async function report(sql: Sql, d: O) {
  const at = await stamp(sql, S, ['select max(zmiana) as t from qfiszki.uczestnicy', 'select max(zmiana) as t from qfiszki.grupy', 'select max(ostatnio) as t from qfiszki.postepy']);
  if (d.since && d.since === at) return { ok: 1, same: 1, at };
  const m = await new Kv(sql, S).all(), us = await users(sql), gs = await groups(sql);
  const ps = await sql`select * from qfiszki.postepy order by klucz, ostatnio`;
  const out: O = { ok: 1, at, panel: m.ustawienia || {}, sheets: {
    'Grupy': [GHEAD, ...gs.map((g) => [g.name, g.code, g.decks.join('; '), tn(g.on)])],
    'Uczestnicy': [UHEAD, ...us.map((u) => [u.key, u.name, '(w bazie)', time(u.created)?.toISOString() || '', u.last ? new Date(u.last).toISOString() : '', u.uid, u.group, tn(u.on)])],
    'Postępy': [PHEAD, ...ps.map((p) => [p.klucz, p.karta, p.talia, p.pudelko, p.nastepna, p.odp, p.pomylki, new Date(p.ostatnio).toISOString(), p.sesja])],
  } };
  // Karty wracają do arkusza po zmianie w panelu (import z quizu, redakcja talii), której arkusz jeszcze nie ma.
  // kfull: pełna karta Karty; Apps Script od v2.1 zastępuje nią arkusz (v2.0 tylko dopisuje brakujące karty).
  if (m.karty && (!d.ksince || String(m.karty) > String(d.ksince))) {
    const cs = await cards(sql);
    out.karty = [CHEAD, ...cs.map((c) => [c.deck, c.f, c.b, c.h, c.on ? 'TAK' : 'NIE', c.id])]; out.kat = m.karty; out.kfull = 1;
  }
  return out;
}

// ---------- HTTP ----------
export async function handle(req: Request, sql: Sql, env: (k: string) => string | undefined): Promise<Response> {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST', 'Access-Control-Allow-Headers': 'content-type' } });
  try {
    const kv = new Kv(sql, S);
    if (req.method === 'GET') {
      const p: O = Object.fromEntries(new URL(req.url).searchParams), c = cfgOf(await kv.all());
      if (p.action === 'config') return json({ ok: 1, title: c.title, palette: c.palette, idLabel: c.idLabel, reg: c.reg, newMax: c.newMax, ivals: c.ivals });
      return json({ ok: 0, error: 'unknown action' });
    }
    const body = await req.text();
    const big = /^\{"type":"(import|publish)"/.test(body) && body.length <= 20e6;
    const gt = await gate(sql, req, big ? '' : body, M); if (gt) return json(gt);
    let d: O; try { d = JSON.parse(body); } catch { return json({ ok: 0, error: 'json' }); }
    if (!d || typeof d !== 'object') return json({ ok: 0, error: 'json' });
    d._ip = ipOf(req);   // adres do limitów prób
    if (['import', 'publish', 'report'].indexOf(d.type) >= 0) {
      const te = await tokenErr(sql, 'qf', d.token, env('QFISZKI_TOKEN')); if (te) return te;
      if (d.type === 'import') return json(await importAll(sql, d));
      if (d.type === 'publish') return json(await publish(sql, d));
      return json(await report(sql, d));
    }
    const c = cfgOf(await kv.all());
    if (d.type === 'login') return json(await login(sql, d, c));
    if (d.type === 'load') return json(await load(sql, d, c));
    if (d.type === 'sync') return json(await sync(sql, d, c));
    if (d.type === 'admin') return json(await admin(sql, d, c));
    return json({ ok: 0, error: 'unknown type' });
  } catch (err) {
    console.error(err);
    return json({ ok: 0, busy: 1, error: 'Błąd serwera. Spróbuj ponownie za chwilę.' });
  }
}
