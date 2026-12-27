// Q Pytania na Supabase: ten sam kontrakt API co pytania/apps_script.gs (strona pytania/index.html nie wie, z którym serwerem rozmawia).
// Każda zmiana w sesji blokuje tylko wiersz tej sesji (select … for update) i podnosi jej wersję, więc odpytywanie
// telefonów („czy coś się zmieniło?”) kosztuje jedno małe zapytanie. Ustawienia publikuje arkusz (karta Sterowanie);
// arkusz co 5 minut pobiera raport: karty Sesje i Pytania w dawnym układzie. Eksport do nowego arkusza Google
// nie jest dostępny (serwer nie ma dostępu do Dysku właściciela); zostaje plik XLSX z panelu.
import { clean as one, gate, ipOf, json, log, type Sql } from '../_shared/wspolne.ts';
import { cell, type Def, djb, Kv, type O, PALS, pinErr, pinValue, PIN_LABEL, publishCfg, setting, stamp, time, tn, tokenErr, yes } from '../_shared/modul.ts';

const M = 'qpytania', S = 'qpytania';
const MAXQ = 250, MAXOWN = 15;
export const SHEAD = ['Kod', 'Nazwa', 'Utworzona', 'Przyjmuje pytania', 'Moderacja', 'Podpisy', 'Wyróżnione (Id)', 'Zakończona'];
export const QHEAD = ['Czas', 'Sesja', 'Id', 'Pytanie', 'Podpis', 'Status', 'Głosy', 'Autor (skrót urządzenia)', 'Głosujący (skróty urządzeń)'];
const ST: O = { pub: 'Opublikowane', pend: 'Do akceptacji', ans: 'Odpowiedziane', hid: 'Ukryte', del: 'Wycofane' };
export const SETDEF: Def[] = [
  { label: 'Nazwa', def: 'Q Pytania' },
  { label: PIN_LABEL, def: '', hidden: true },
  { label: 'Paleta kolorów', def: 'Morska', opts: PALS },
  { label: 'Maksymalna długość pytania (znaki)', def: 300 },
  { label: 'Odstęp między pytaniami jednej osoby (s)', def: 20 },
  { label: 'Nowe sesje: moderacja', def: 'Nie', opts: ['Tak', 'Nie'] },
  { label: 'Nowe sesje: podpisy', def: 'Nie', opts: ['Tak', 'Nie'] },
];

// Treść wielowierszowa jak w Apps Script (clean_): pojedyncze spacje, najwyżej jedna pusta linia.
const txt = (s: unknown, n: number) => String(s ?? '').replace(/[ \t ]+/g, ' ').replace(/\s*\n\s*/g, '\n').replace(/\n{3,}/g, '\n\n').trim().slice(0, n);
const who = (tok: string) => djb('qp|' + tok) + djb(tok + '|qp');
const code6 = (c: unknown) => String(c || '').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 6);
const stOf = (v: unknown) => { const s = cell(v).trim(); for (const k in ST) if (ST[k] === s) return k; return 'pub'; };

function cfgOf(m: O) {
  const raw: O = m.ustawienia || {}, v = (l: string) => setting(SETDEF, raw, l);
  return {
    pin: m.pin || {}, title: v('Nazwa'), palette: v('Paleta kolorów'),
    maxLen: Math.max(60, Math.min(1000, Number(v('Maksymalna długość pytania (znaki)')) || 300)),
    gap: Math.max(0, Math.min(600, Number(v('Odstęp między pytaniami jednej osoby (s)')) || 0)),
    mod: v('Nowe sesje: moderacja') === 'Tak', sig: v('Nowe sesje: podpisy') === 'Tak',
  };
}
type C = ReturnType<typeof cfgOf>;

// ---------- sesja ----------
type Q = { id: string; t: number; txt: string; sig: string; st: string; a: string; vs: string[] };
type Ses = { code: string; name: string; created: number; open: boolean; mod: boolean; sig: boolean; hl: string; ended: boolean; n: number; ver: number; qs: Q[] };
async function load(sql: Sql, code: unknown, lock = false): Promise<Ses | null> {
  const k = code6(code); if (!k) return null;
  const [s] = lock ? await sql`select * from qpytania.sesje where kod = ${k} for update` : await sql`select * from qpytania.sesje where kod = ${k}`;
  if (!s) return null;
  const qs = (await sql`select id, czas, tresc, podpis, status, autor, glosy from qpytania.pytania where sesja = ${k} order by czas, id`)
    .map((r) => ({ id: r.id, t: new Date(r.czas).getTime(), txt: r.tresc, sig: r.podpis, st: r.status, a: r.autor, vs: r.glosy || [] }));
  return { code: k, name: s.nazwa, created: new Date(s.utworzona).getTime(), open: s.otwarta, mod: s.moderacja, sig: s.podpisy, hl: s.wyroznione, ended: s.zakonczona, n: s.n, ver: Number(s.ver), qs };
}
async function saveS(sql: Sql, S0: Ses) {
  S0.ver = Math.max(Date.now(), S0.ver + 1);
  await sql`update qpytania.sesje set nazwa = ${S0.name}, otwarta = ${S0.open}, moderacja = ${S0.mod}, podpisy = ${S0.sig}, wyroznione = ${S0.hl},
    zakonczona = ${S0.ended}, n = ${S0.n}, ver = ${S0.ver}, zmiana = now() where kod = ${S0.code}`;
}
async function saveQ(sql: Sql, q: Q) {
  await sql`update qpytania.pytania set status = ${q.st}, glosy = ${q.vs}, zmiana = now() where id = ${q.id}`;
}
const findQ = (S0: Ses, id: string) => S0.qs.find((q) => q.id === id) || null;

function qpub(q: Q, mine: string) { return { id: q.id, txt: q.txt, sig: q.sig, v: q.vs.length, ans: q.st === 'ans' ? 1 : 0, t: q.t, mine: mine && q.vs.indexOf(mine) >= 0 ? 1 : 0, own: mine && q.a === mine ? 1 : 0 }; }
function pub(S0: Ses, c: C, tok: string) {
  const mine = tok ? who(tok) : '', hl = S0.hl ? findQ(S0, S0.hl) : null;
  return {
    ok: 1, code: S0.code, name: S0.name, title: c.title, palette: c.palette, open: S0.open ? 1 : 0, mod: S0.mod ? 1 : 0, sig: S0.sig ? 1 : 0, maxLen: c.maxLen,
    ver: S0.ver, now: Date.now(),
    hl: hl && (hl.st === 'pub' || hl.st === 'ans') ? qpub(hl, mine) : null,
    qs: S0.qs.filter((q) => q.st === 'pub' || q.st === 'ans').map((q) => qpub(q, mine)),
    pend: mine ? S0.qs.filter((q) => q.st === 'pend' && q.a === mine).map((q) => ({ id: q.id, txt: q.txt })) : [],
  };
}
function hostView(S0: Ses, c: C) {
  const people: O = {};
  S0.qs.forEach((q) => { if (q.a) people[q.a] = 1; q.vs.forEach((v) => { people[v] = 1; }); });
  const o: O = pub(S0, c, '');
  o.ended = S0.ended ? 1 : 0;
  o.all = S0.qs.filter((q) => q.st !== 'del').map((q) => ({ ...qpub(q, ''), st: q.st }));
  const h = S0.hl ? findQ(S0, S0.hl) : null;
  o.hl = h ? qpub(h, '') : null;
  o.people = Object.keys(people).length;
  o.authors = Object.keys(S0.qs.reduce((m: O, q) => { if (q.a && q.st !== 'del') m[q.a] = 1; return m; }, {})).length;
  return o;
}

// Zmiana w sesji pod blokadą jej wiersza.
async function inSes(sql: Sql, code: unknown, fn: (S0: Ses, tx: Sql) => Promise<O>): Promise<O> {
  return await sql.begin(async (t) => {
    const tx = t as unknown as Sql, S0 = await load(tx, code, true);
    if (!S0) return { ok: 0, error: 'nosession' };
    return await fn(S0, tx);
  });
}

// ---------- uczestnik ----------
async function ask(sql: Sql, d: O, c: C) {
  const tok = String(d.tok || '').slice(0, 64), t = txt(d.txt, c.maxLen), cid = String(d.cid || '').slice(0, 40);
  if (!tok) return { ok: 0, error: 'Brak identyfikatora urządzenia. Odśwież stronę.' };
  if (t.length < 3) return { ok: 0, error: 'Wpisz treść pytania.' };
  return await inSes(sql, d.s, async (S0, tx) => {
    if (S0.ended) return { ok: 0, error: 'ended' };
    const mine = who(tok);
    if (cid) { const [dup] = await tx`select 1 from qpytania.pytania where cid = ${cid}`; if (dup) return { ...pub(S0, c, tok), dup: 1 }; }
    if (!S0.open) return { ok: 0, closed: 1, error: 'Prowadzący wstrzymał przyjmowanie pytań. Nadal możesz głosować.' };
    if (S0.qs.length >= MAXQ) return { ok: 0, error: 'Osiągnięto limit pytań w tej sesji.' };
    const own = S0.qs.filter((q) => q.a === mine && q.st !== 'del');
    if (own.length >= MAXOWN) return { ok: 0, error: 'Zadano już ' + MAXOWN + ' pytań z tego urządzenia.' };
    const low = t.toLowerCase();
    if (S0.qs.some((q) => q.st !== 'del' && q.st !== 'hid' && q.txt.toLowerCase() === low)) return { ok: 0, error: 'Takie pytanie już jest na liście. Zagłosuj na nie.' };
    const lastT = own.reduce((m, q) => Math.max(m, q.t), 0), wait = Math.ceil(c.gap - (Date.now() - lastT) / 1000);
    if (wait > 0) return { ok: 0, error: 'Kolejne pytanie możesz wysłać za ' + wait + ' s.' };
    S0.n = (S0.n || S0.qs.length) + 1;
    const q: Q = { id: S0.code + '-' + S0.n, t: Date.now(), txt: t, sig: S0.sig ? one(d.sig, 30) : '', st: S0.mod ? 'pend' : 'pub', a: mine, vs: [] };
    await tx`insert into qpytania.pytania (id, sesja, czas, tresc, podpis, status, autor, cid) values (${q.id}, ${S0.code}, ${new Date(q.t)}, ${q.txt}, ${q.sig}, ${q.st}, ${q.a}, ${cid || null})`;
    S0.qs.push(q); await saveS(tx, S0);
    return { ...pub(S0, c, tok), sent: q.st };
  });
}
async function vote(sql: Sql, d: O, c: C) {
  const tok = String(d.tok || '').slice(0, 64); if (!tok) return { ok: 0, error: 'Brak identyfikatora urządzenia.' };
  return await inSes(sql, d.s, async (S0, tx) => {
    if (S0.ended) return { ok: 0, error: 'ended' };
    const mine = who(tok), q = findQ(S0, String(d.id || ''));
    if (!q || q.st !== 'pub') return { ok: 0, late: 1, error: q && q.st === 'ans' ? 'Na to pytanie już odpowiedziano.' : 'Tego pytania nie ma już na liście.' };
    if (q.a === mine) return { ok: 0, error: 'Nie można głosować na własne pytanie.' };
    const k = q.vs.indexOf(mine), on = d.on === undefined ? k < 0 : !!d.on;
    if (on && k < 0) q.vs.push(mine); else if (!on && k >= 0) q.vs.splice(k, 1); else return pub(S0, c, tok);
    await saveQ(tx, q); await saveS(tx, S0);
    return pub(S0, c, tok);
  });
}
async function withdraw(sql: Sql, d: O, c: C) {
  const tok = String(d.tok || '').slice(0, 64);
  return await inSes(sql, d.s, async (S0, tx) => {
    if (S0.ended) return { ok: 0, error: 'ended' };
    const q = findQ(S0, String(d.id || ''));
    if (!q || q.a !== who(tok)) return { ok: 0, error: 'Nie znaleziono twojego pytania.' };
    if (q.st !== 'pub' && q.st !== 'pend') return { ok: 0, error: 'Tego pytania nie można już wycofać.' };
    q.st = 'del'; if (S0.hl === q.id) S0.hl = '';
    await saveQ(tx, q); await saveS(tx, S0);
    return pub(S0, c, tok);
  });
}

// ---------- prowadzący ----------
async function list(sql: Sql, c: C) {
  const rows = await sql`select s.kod, s.nazwa, s.utworzona, s.otwarta, s.zakonczona,
      (select count(*) from qpytania.pytania p where p.sesja = s.kod and p.status <> 'del')::int as n,
      (select count(*) from qpytania.pytania p where p.sesja = s.kod and p.status = 'ans')::int as a,
      (select coalesce(sum(coalesce(array_length(p.glosy, 1), 0)), 0) from qpytania.pytania p where p.sesja = s.kod and p.status in ('pub', 'ans'))::int as v
    from qpytania.sesje s order by s.utworzona desc limit 60`;
  return { ok: 1, title: c.title, palette: c.palette, mod: c.mod ? 1 : 0, sig: c.sig ? 1 : 0, gexp: 0,
    sessions: rows.map((r) => ({ code: r.kod, name: r.nazwa, created: new Date(r.utworzona).getTime(), open: r.otwarta ? 1 : 0, ended: r.zakonczona ? 1 : 0, n: r.n, a: r.a, v: r.v })) };
}
async function exportData(sql: Sql, code: unknown) {
  const all = code === '*', want = code6(code);
  const ses = all ? await sql`select * from qpytania.sesje order by utworzona desc` : await sql`select * from qpytania.sesje where kod = ${want}`;
  const qs = all ? await sql`select * from qpytania.pytania where status <> 'del'` : await sql`select * from qpytania.pytania where sesja = ${want} and status <> 'del'`;
  return ses.map((s) => {
    const list = qs.filter((q) => q.sesja === s.kod).map((q) => ({ id: q.id, t: new Date(q.czas).getTime(), txt: q.tresc, sig: q.podpis, st: ST[q.status], v: (q.glosy || []).length }));
    list.sort((a, b) => b.v - a.v || a.t - b.t);
    return { code: s.kod, name: s.nazwa, created: new Date(s.utworzona).getTime(), ended: s.zakonczona ? 1 : 0, qs: list };
  });
}
async function newCode(sql: Sql) {
  const A = 'ABCDEFGHJKLMNPRSTUVWXYZ';
  for (let t = 0; t < 80; t++) {
    let c = ''; for (let i = 0; i < 4; i++) c += A.charAt(Math.floor(Math.random() * A.length));
    const [r] = await sql`select 1 from qpytania.sesje where kod = ${c}`; if (!r) return c;
  }
  throw new Error('Nie udało się wylosować kodu sesji.');
}
const FMT = new Intl.DateTimeFormat('sv-SE', { timeZone: 'Europe/Warsaw', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hour12: false });
async function host(sql: Sql, d: O, c: C) {
  const bad = await pinErr(sql, 'qp', c.pin, d); if (bad) return bad;
  const cmd = d.cmd;
  if (cmd === 'check') return { ok: 1 };
  if (cmd === 'list') return await list(sql, c);
  if (cmd === 'create') {
    const code = await newCode(sql), name = one(d.name, 80) || ('Sesja ' + FMT.format(new Date()).replace(',', ''));
    const S0: Ses = { code, name, created: Date.now(), open: true, mod: d.mod === undefined ? c.mod : !!d.mod, sig: d.sig === undefined ? c.sig : !!d.sig, hl: '', ended: false, n: 0, ver: Date.now(), qs: [] };
    // „from”: przeniesienie pytań bez odpowiedzi (opublikowanych) z zakończonej sesji, razem z głosami
    const src = d.from ? await load(sql, d.from) : null;
    const carry = src ? src.qs.filter((q) => q.st === 'pub').slice(0, MAXQ) : [];
    await sql.begin(async (tx) => {
      await tx`insert into qpytania.sesje (kod, nazwa, utworzona, otwarta, moderacja, podpisy, ver) values (${code}, ${name}, ${new Date(S0.created)}, true, ${S0.mod}, ${S0.sig}, ${S0.ver})`;
      if (!carry.length) return;
      const now = Date.now(), rows = carry.map((q, i) => ({ id: code + '-' + (i + 1), sesja: code, czas: new Date(now + i), tresc: q.txt, podpis: q.sig, status: 'pub', autor: q.a, glosy: q.vs }));
      await tx`insert into qpytania.pytania ${tx(rows, 'id', 'sesja', 'czas', 'tresc', 'podpis', 'status', 'autor', 'glosy')}`;
      await tx`update qpytania.sesje set n = ${rows.length} where kod = ${code}`;
      S0.n = rows.length;
      S0.qs = rows.map((r) => ({ id: r.id, t: r.czas.getTime(), txt: r.tresc, sig: r.podpis, st: 'pub', a: r.autor, vs: r.glosy }));
    });
    if (carry.length) await log(sql, M, 'prowadzący', 'przeniesienie pytań', src!.code + ' → ' + code + ' (' + carry.length + ')');
    return { ...hostView(S0, c), carried: carry.length };
  }
  if (cmd === 'delete') {
    const code = code6(d.s), [s] = await sql`select zakonczona from qpytania.sesje where kod = ${code}`;
    if (!s) return { ok: 0, error: 'nosession' };
    if (!s.zakonczona) return { ok: 0, error: 'Usunąć można tylko zakończoną sesję.' };
    const [n] = await sql`select count(*)::int as n from qpytania.pytania where sesja = ${code}`;
    await sql`delete from qpytania.sesje where kod = ${code}`;
    await new Kv(sql, S).put('usuniete', new Date().toISOString());
    await log(sql, M, 'prowadzący', 'usunięcie sesji', code);
    return { ...(await list(sql, c)), deleted: code, n: n.n };
  }
  if (cmd === 'export') {
    if (d.to === 'sheet') return { ok: 0, error: 'Eksport do arkusza Google nie jest już dostępny. Pobierz plik XLSX i otwórz go w Arkuszach Google.' };
    return { ok: 1, sessions: await exportData(sql, d.s) };
  }
  if (cmd === 'state') { const S0 = await load(sql, d.s); return S0 ? hostView(S0, c) : { ok: 0, error: 'nosession' }; }
  return await inSes(sql, d.s, async (S0, tx) => {
    if (cmd === 'set') {
      if (d.open !== undefined) S0.open = !!d.open;
      if (d.mod !== undefined) S0.mod = !!d.mod;
      if (d.sig !== undefined) S0.sig = !!d.sig;
      if (d.name !== undefined && one(d.name, 80)) S0.name = one(d.name, 80);
    } else if (cmd === 'q') {
      const q = findQ(S0, String(d.id || '')); if (!q || q.st === 'del') return { ok: 0, error: 'Pytanie zostało wycofane przez autora.' };
      const a = d.act;
      if (a === 'hl') { S0.hl = S0.hl === q.id ? '' : q.id; if (q.st === 'pend' || q.st === 'hid') q.st = 'pub'; }
      else if (a === 'ans') { q.st = q.st === 'ans' ? 'pub' : 'ans'; if (q.st === 'ans' && S0.hl === q.id) S0.hl = ''; }
      else if (a === 'approve') q.st = 'pub';
      else if (a === 'hide') { q.st = 'hid'; if (S0.hl === q.id) S0.hl = ''; }
      else if (a === 'show') q.st = 'pub';
      else return { ok: 0, error: 'Nieznana operacja' };
      await saveQ(tx, q);
    } else if (cmd === 'approveall') {
      for (const q of S0.qs) if (q.st === 'pend') { q.st = 'pub'; await saveQ(tx, q); }
    } else if (cmd === 'end') { S0.ended = true; S0.open = false; S0.hl = ''; }
    else if (cmd === 'reopen') { S0.ended = false; S0.open = true; }
    else return { ok: 0, error: 'Nieznane polecenie' };
    await saveS(tx, S0);
    return hostView(S0, c);
  });
}

// ---------- arkusz: przeniesienie, publikacja, raport ----------
export async function importAll(sql: Sql, d: O, force = false) {
  return await sql.begin(async (t) => {
    const tx = t as unknown as Sql, kv = new Kv(tx, S);
    await tx`select pg_advisory_xact_lock(hashtext('qp_admin'))`;
    const m = await kv.all();
    if (m.przeniesiono && !force) return { ok: 0, error: 'Dane Q Pytań są już w bazie (przeniesione ' + m.przeniesiono + ').' };
    await tx`delete from qpytania.sesje`;
    const cfg: O = {}; let pin = '';
    Object.entries((d.cfg || {}) as O).forEach(([k, v]) => { if (k === PIN_LABEL) pin = cell(v).trim(); else cfg[k] = cell(v); });
    await kv.put('ustawienia', cfg);
    await kv.put('pin', await pinValue(pin.slice(0, 40)));
    const ses = new Map<string, O>();
    ((d.sesje || []) as unknown[][]).slice(1).forEach((r) => {
      const k = code6(r[0]); if (!k || ses.has(k)) return;
      ses.set(k, { kod: k, nazwa: one(cell(r[1]), 80) || k, utworzona: time(r[2]) || new Date(), otwarta: yes(r[3]), moderacja: yes(r[4]), podpisy: yes(r[5]), wyroznione: cell(r[6]), zakonczona: yes(r[7]), n: 0, ver: Date.now() });
    });
    const qs: O[] = [], seen = new Set<string>();
    ((d.pytania || []) as unknown[][]).slice(1).forEach((r) => {
      const k = code6(r[1]), id = cell(r[2]).trim(); if (!k || !id || !ses.has(k) || seen.has(id)) return;
      seen.add(id);
      const s = ses.get(k)!; s.n = Math.max(s.n, Number(id.split('-')[1]) || 0);
      qs.push({ id, sesja: k, czas: time(r[0]) || new Date(), tresc: cell(r[3]), podpis: cell(r[4]), status: stOf(r[5]), autor: cell(r[7]), glosy: cell(r[8]).split(',').filter((x) => x) });
    });
    const sl = [...ses.values()];
    for (let i = 0; i < sl.length; i += 500) await tx`insert into qpytania.sesje ${tx(sl.slice(i, i + 500))}`;
    for (let i = 0; i < qs.length; i += 500) await tx`insert into qpytania.pytania ${tx(qs.slice(i, i + 500), 'id', 'sesja', 'czas', 'tresc', 'podpis', 'status', 'autor', 'glosy')}`;
    await kv.put('przeniesiono', new Date().toISOString());
    await log(tx, M, 'arkusz', 'import', sl.length + ' sesji');
    return { ok: 1, count: { s: sl.length, q: qs.length }, pin: !!pin };
  });
}
export async function report(sql: Sql, d: O) {
  const at = await stamp(sql, S, ['select max(zmiana) as t from qpytania.sesje', 'select max(zmiana) as t from qpytania.pytania']);
  if (d.since && d.since === at) return { ok: 1, same: 1, at };
  const m = await new Kv(sql, S).all();
  const ses = await sql`select * from qpytania.sesje order by utworzona, kod`;
  const qs = await sql`select * from qpytania.pytania order by czas, id`;
  return { ok: 1, at, panel: m.ustawienia || {}, sheets: {
    'Sesje': [SHEAD, ...ses.map((s) => [s.kod, s.nazwa, new Date(s.utworzona).toISOString(), tn(s.otwarta), tn(s.moderacja), tn(s.podpisy), s.wyroznione, tn(s.zakonczona)])],
    'Pytania': [QHEAD, ...qs.map((q) => [new Date(q.czas).toISOString(), q.sesja, q.id, q.tresc, q.podpis, ST[q.status], (q.glosy || []).length, q.autor, (q.glosy || []).join(',')])],
  } };
}

// ---------- HTTP ----------
export async function handle(req: Request, sql: Sql, env: (k: string) => string | undefined): Promise<Response> {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST', 'Access-Control-Allow-Headers': 'content-type' } });
  try {
    const kv = new Kv(sql, S);
    if (req.method === 'GET') {
      const p: O = Object.fromEntries(new URL(req.url).searchParams), a = p.action || '';
      if (a === 'state' && p.v && p.tok) {   // najczęstsze zapytanie: tylko wersja sesji
        const [s] = await sql`select ver, zakonczona from qpytania.sesje where kod = ${code6(p.s)}`;
        if (s && !s.zakonczona && String(s.ver) === String(p.v)) return json({ ok: 1, same: 1, ver: Number(s.ver) });
      }
      const c = cfgOf(await kv.all());
      if (a === 'config') return json({ ok: 1, title: c.title, palette: c.palette });
      if (a === 'state') {
        const S0 = await load(sql, p.s);
        if (!S0) return json({ ok: 0, error: 'nosession', title: c.title, palette: c.palette });
        if (S0.ended) return json({ ok: 0, error: 'ended', name: S0.name, title: c.title, palette: c.palette });
        return json(pub(S0, c, String(p.tok || '')));
      }
      return json({ ok: 0, error: 'unknown action' });
    }
    const body = await req.text();
    const big = /^\{"type":"import"/.test(body) && body.length <= 20e6;
    const gt = await gate(sql, req, big ? '' : body, M); if (gt) return json(gt);
    let d: O; try { d = JSON.parse(body); } catch { return json({ ok: 0, error: 'json' }); }
    if (!d || typeof d !== 'object') return json({ ok: 0, error: 'json' });
    d._ip = ipOf(req);   // adres do limitów prób
    if (['import', 'publish', 'report'].indexOf(d.type) >= 0) {
      const te = await tokenErr(sql, 'qp', d.token, env('QPYTANIA_TOKEN')); if (te) return te;
      if (d.type === 'import') return json(await importAll(sql, d));
      if (d.type === 'publish') return json({ ok: 1, ...(await publishCfg(kv, M, d.cfg)) });
      return json(await report(sql, d));
    }
    const c = cfgOf(await kv.all());
    if (d.type === 'ask') return json(await ask(sql, d, c));
    if (d.type === 'vote') return json(await vote(sql, d, c));
    if (d.type === 'withdraw') return json(await withdraw(sql, d, c));
    if (d.type === 'host') return json(await host(sql, d, c));
    return json({ ok: 0, error: 'unknown type' });
  } catch (err) {
    console.error(err);
    return json({ ok: 0, busy: 1, error: 'Błąd serwera. Spróbuj ponownie za chwilę.' });
  }
}
