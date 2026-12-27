// Q Impo na Supabase: ten sam kontrakt API co impo/apps_script.gs (strona impo/index.html nie wie, z którym serwerem rozmawia).
// Pokój gry to jeden wiersz qimpo.gry z całym stanem w JSON, blokowany przy każdej zmianie (select … for update),
// więc gracze różnych gier sobie nie przeszkadzają. Hasła i ustawienia redaguje się w panelu (#admin) albo w arkuszu
// (karta Sterowanie publikuje się sama); arkusz co 5 minut pobiera raport: hasła i historię rund.
import { clean, gate, ipOf, json, log, type Sql } from '../_shared/wspolne.ts';
import { cell, type Def, Kv, nkey, type O, PALS, panelSettings, pinErr, pinValue, PIN_LABEL, publishCfg, setting, stamp, tokenErr } from '../_shared/modul.ts';

const M = 'qimpo', S = 'qimpo';
const MAXP = 40, MAXUSED = 150, GAME_TTL = 48 * 3600 * 1000;
const CLUES = ['Nic', 'Podpowiedź (podobne hasło)', 'Podobne hasło bez informacji (tryb Tajniak)'];
const TURNS = ['Naturalna (przy stole)', 'Aplikacja wskazuje, kto mówi', 'Online: słowa wpisywane w aplikacji'];
export const SETDEF: Def[] = [
  { label: 'Nazwa gry', def: 'Q Impo' },
  { label: PIN_LABEL, def: '', hidden: true },
  { label: 'Paleta kolorów', def: 'Morska', opts: PALS },
  { label: 'Domyślny czas rundy (min)', def: 3, opts: ['0', '1', '2', '3', '4', '5', '7', '10', '15'] },
  { label: 'Domyślna liczba impostorów', def: 1, opts: ['1', '2', '3', '4'] },
  { label: 'Impostor widzi kategorię', def: 'Tak', opts: ['Tak', 'Nie'] },
  { label: 'Impostor dostaje', def: CLUES[1], opts: CLUES },
  { label: 'Kolejka wypowiedzi', def: TURNS[0], opts: TURNS },
  { label: 'Liczba kolejek wypowiedzi', def: 1, opts: ['1', '2', '3'] },
];
export const WHEAD = ['Kategoria', 'Hasło', 'Podobne hasła (dla impostora, oddzielone średnikiem)', 'Aktywne'];
export const HHEAD = ['Czas', 'Gra', 'Runda', 'Kategoria', 'Hasło', 'Podobne hasło', 'Impostorzy', 'Gracze'];

const rnd = <T>(a: T[]) => a[Math.floor(Math.random() * a.length)];
function shuffle<T>(a: T[]) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function norm(s: unknown) {
  const m: O = { 'ą': 'a', 'ć': 'c', 'ę': 'e', 'ł': 'l', 'ń': 'n', 'ó': 'o', 'ś': 's', 'ź': 'z', 'ż': 'z' };
  return String(s || '').toLowerCase().replace(/[ąćęłńóśźż]/g, (c) => m[c]).replace(/[^a-z0-9]/g, '');
}
function hash(s: string) { let h = 5381; for (let i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0; return h.toString(36); }
const code6 = (c: unknown) => String(c || '').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 6);
const altOf = (s: unknown) => String(s || '').split(/[;\n]/).map((x) => clean(x, 60)).filter((x) => x);

// ---------- ustawienia ----------
function cfgOf(m: O) {
  const raw: O = m.ustawienia || {}, v = (l: string) => setting(SETDEF, raw, l);
  const clue = v('Impostor dostaje'), t = v('Kolejka wypowiedzi');
  return {
    raw, pin: m.pin || {},
    title: v('Nazwa gry'), palette: v('Paleta kolorów'),
    opt: {
      cats: [] as string[],
      time: Math.max(0, Math.min(60, Number(v('Domyślny czas rundy (min)')) || 0)),
      imp: Math.max(1, Math.min(9, Number(v('Domyślna liczba impostorów')) || 1)),
      showCat: v('Impostor widzi kategorię') !== 'Nie',
      clue: clue.indexOf('Tajniak') >= 0 ? 'under' : (clue.indexOf('Podpow') === 0 ? 'hint' : 'none'),
      turns: t.indexOf('Online') === 0 ? 'online' : (t.indexOf('Aplikacja') === 0 ? 'show' : 'off'),
      laps: Math.max(1, Math.min(3, Number(v('Liczba kolejek wypowiedzi')) || 1)),
    },
  };
}
type C = ReturnType<typeof cfgOf>;

// ---------- hasła ----------
type W = { id: number; row: number; cat: string; word: string; alt: string[]; on: boolean };
async function words(sql: Sql): Promise<W[]> {
  return (await sql`select id, kategoria, haslo, podobne, aktywne from qimpo.hasla order by poz, id`)
    .map((r, i) => ({ id: Number(r.id), row: i + 2, cat: r.kategoria, word: r.haslo, alt: altOf(r.podobne), on: r.aktywne }));
}
function cats(ws: W[]) {
  const m: O = {}, order: string[] = [];
  ws.forEach((w) => { if (!m[w.cat]) { m[w.cat] = { name: w.cat, n: 0, all: 0 }; order.push(w.cat); } m[w.cat].all++; if (w.on) m[w.cat].n++; });
  return order.map((k) => m[k]);
}

// ---------- gra ----------
function normOpt(o: O | undefined, base: O) {
  o = o || {}; base = base || {};
  const cs = Array.isArray(o.cats) ? o.cats.map((x: unknown) => clean(x, 40)).filter((x: string) => x).slice(0, 60) : (base.cats || []);
  return {
    cats: cs,
    time: Math.max(0, Math.min(60, o.time !== undefined ? Number(o.time) || 0 : base.time || 0)),
    imp: Math.max(1, Math.min(9, o.imp !== undefined ? Math.floor(Number(o.imp)) || 1 : base.imp || 1)),
    showCat: o.showCat !== undefined ? !!o.showCat : base.showCat !== false,
    clue: ['none', 'hint', 'under'].indexOf(o.clue) >= 0 ? o.clue : (base.clue || 'hint'),
    turns: ['off', 'show', 'online'].indexOf(o.turns) >= 0 ? o.turns : (base.turns || 'off'),
    laps: Math.max(1, Math.min(3, o.laps !== undefined ? Math.floor(Number(o.laps)) || 1 : base.laps || 1)),
    pts: o.pts !== undefined ? !!o.pts : base.pts !== false,
  };
}
// Punkty całej gry (raz na rundę, przy odkryciu): złapany impostor – punkt dla każdego z pozostałych graczy rundy;
// impostor nieodkryty albo z odgadniętym hasłem – 2 punkty dla każdego impostora. Odkrycie bez głosowania nie daje punktów.
function score(g: O) {
  const d = g.deal; if (!d || g.scored === g.round) return;
  let win: string[] = [], p = 0;
  if (d.gs && d.gs.w !== undefined) { if (d.gs.ok) { win = d.imps; p = 2; } else { win = d.in.filter((t: string) => d.imps.indexOf(t) < 0); p = 1; } }
  else if (d.v && d.v.some((t: number) => t >= 0)) { const v = tally(g); if (v.verdict === 'caught') { win = d.in.filter((t: string) => d.imps.indexOf(t) < 0); p = 1; } else { win = d.imps; p = 2; } }
  else return;
  g.score = g.score || {}; win.forEach((t) => { g.score[t] = (g.score[t] || 0) + p; }); g.scored = g.round;
}
function scoreList(g: O) {
  if (!g.score || g.opt.pts === false) return undefined;
  return g.players.map((x: O) => ({ name: x.n, pts: g.score[x.t] || 0 })).sort((a: O, b: O) => b.pts - a.pts || String(a.name).localeCompare(String(b.name), 'pl'));
}
function names(g: O, toks: string[]) { const m: O = {}; g.players.forEach((p: O) => { m[p.t] = p.n; }); return toks.map((t) => m[t] || '(gracz usunięty)'); }
const turnsTotal = (g: O) => g.deal && g.deal.ord ? g.deal.ord.length * g.deal.opt.laps : 0;
const turnTok = (g: O) => { const d = g.deal; return d && d.ord && d.t < turnsTotal(g) ? d.in[d.ord[d.t % d.ord.length]] : null; };
function advance(g: O) {
  g.deal.t++;
  if (g.deal.t >= turnsTotal(g) && g.deal.opt.turns === 'online' && g.phase === 'play') { g.deal.v = g.deal.in.map(() => -1); g.phase = 'vote'; }
}
function votedNames(g: O) { const out: string[] = []; (g.deal.v || []).forEach((t: number, i: number) => { if (t >= 0) out.push(g.deal.in[i]); }); return names(g, out); }
function tally(g: O) {
  const d = g.deal, n = d.in.length, cnt: number[] = [], who: string[][] = [];
  for (let i = 0; i < n; i++) { cnt.push(0); who.push([]); }
  d.v.forEach((t: number, i: number) => { if (t >= 0) { cnt[t]++; who[t].push(d.in[i]); } });
  const nm = names(g, d.in), rows: O[] = [];
  for (let i = 0; i < n; i++) rows.push({ name: nm[i], n: cnt[i], by: names(g, who[i]), imp: d.imps.indexOf(d.in[i]) >= 0 ? 1 : 0 });
  rows.sort((a, b) => b.n - a.n);
  const votes = cnt.reduce((a, b) => a + b, 0), top = rows.length ? rows[0].n : 0;
  const lead = rows.filter((r) => r.n === top && top > 0);
  const verdict = !votes ? 'none' : (lead.length > 1 ? 'tie' : (lead[0].imp ? 'caught' : 'missed'));
  return { rows, votes, of: n, verdict, top: lead.map((r) => r.name) };
}
function pub(g: O, c: C) {
  const o: O = { ok: 1, code: g.code, title: c.title, palette: c.palette, phase: g.phase, round: g.round || 0, now: Date.now(), ver: g.ver,
    names: g.players.map((p: O) => p.n), opt: g.opt };
  const sc = scoreList(g); if (sc) o.score = sc;
  if (g.deal && g.phase !== 'lobby') {
    o.at = g.deal.at; o.time = g.deal.opt.time; o.start = g.deal.start; o.nin = g.deal.in.length; o.dopt = g.deal.opt;
    o.inNames = names(g, g.deal.in);
    if (g.deal.ord) {
      o.order = g.deal.ord.map((i: number) => o.inNames[i]);
      o.turn = g.deal.t; o.total = turnsTotal(g); o.laps = g.deal.opt.laps; o.turns = g.deal.opt.turns;
      if (g.deal.opt.turns === 'online') o.clues = g.clues || [];
    }
  }
  if (g.phase === 'vote' && g.deal) o.voted = votedNames(g);
  if (g.deal && g.deal.gs) o.guesser = names(g, [g.deal.gs.t])[0];
  if (g.phase === 'reveal' && g.deal) {
    o.rev = { word: g.deal.w, cat: g.deal.c, hint: g.deal.h, imps: names(g, g.deal.imps), clue: g.deal.opt.clue };
    if (g.deal.v) o.rev.vote = tally(g);
    if (g.deal.gs && g.deal.gs.w !== undefined) o.rev.guess = { by: o.guesser, word: g.deal.gs.w, ok: g.deal.gs.ok };
  }
  return o;
}
function canGuess(g: O, tok: string) {
  const d = g.deal;
  return !!(d && d.opt.turns === 'online' && d.opt.clue !== 'under' && !d.gs && (g.phase === 'play' || g.phase === 'vote') && d.imps.indexOf(tok) >= 0);
}
function me(g: O, tok: string) {
  const p = g.players.find((x: O) => x.t === tok);
  if (!p) return { joined: 0 };
  const m: O = { joined: 1, name: p.n };
  if (!g.deal || g.phase === 'lobby') return m;
  m.inRound = g.deal.in.indexOf(tok) >= 0 ? 1 : 0;
  if (!m.inRound) return m;
  const imp = g.deal.imps.indexOf(tok) >= 0, o = g.deal.opt;
  if (!imp) { m.role = 'crew'; m.word = g.deal.w; m.cat = g.deal.c; }
  else if (o.clue === 'under') { m.role = 'crew'; m.word = g.deal.h; m.cat = g.deal.c; }
  else { m.role = 'imp'; if (o.showCat) m.cat = g.deal.c; if (o.clue === 'hint' && g.deal.h) m.hint = g.deal.h; m.mates = o.imp > 1 ? 1 : 0; }
  if (g.phase === 'reveal') m.wasImp = imp ? 1 : 0;
  if (canGuess(g, tok)) m.canGuess = 1;
  if (g.phase === 'guess' && g.deal.gs && g.deal.gs.t === tok) m.guessing = 1;
  if (g.deal.v) { const vi = g.deal.v[g.deal.in.indexOf(tok)]; if (vi >= 0) m.vote = names(g, [g.deal.in[vi]])[0]; }
  return m;
}
async function deal(sql: Sql, g: O): Promise<O> {
  const n = g.players.length, k = g.opt.imp;
  if (n < 3) return { ok: 0, error: 'Potrzeba co najmniej 3 graczy.' };
  if (k > Math.floor((n - 1) / 2)) return { ok: 0, error: 'Za dużo impostorów: przy ' + n + ' graczach można wybrać najwyżej ' + Math.max(1, Math.floor((n - 1) / 2)) + '.' };
  const all = (await words(sql)).filter((w) => w.on);
  const ws = g.opt.cats.length ? all.filter((w) => g.opt.cats.indexOf(w.cat) >= 0) : all;
  if (!ws.length) return { ok: 0, error: 'Brak aktywnych haseł w wybranych kategoriach.' };
  let used: string[] = g.used || [];
  let pool = ws.filter((w) => used.indexOf(hash(w.cat + '|' + w.word)) < 0);
  if (!pool.length) { used = []; pool = ws; }
  const w = rnd(pool);
  used.push(hash(w.cat + '|' + w.word)); if (used.length > MAXUSED) used = used.slice(-MAXUSED);
  let hint = '';
  if (w.alt.length) hint = rnd(w.alt);
  else { const same = all.filter((x) => x.cat === w.cat && nkey(x.word) !== nkey(w.word)); if (same.length) hint = rnd(same).word; }
  const order = shuffle(g.players.map((p: O) => p.t as string));
  g.used = used; g.round = (g.round || 0) + 1;
  const ins = g.players.map((p: O) => p.t), si = Math.floor(Math.random() * ins.length);
  g.deal = { w: w.word, c: w.cat, h: hint, imps: order.slice(0, k), in: ins, start: g.players[si].n, at: Date.now(), opt: JSON.parse(JSON.stringify(g.opt)) };
  if (g.deal.opt.turns !== 'off') { g.deal.ord = ins.map((_: unknown, i: number) => (si + i) % ins.length); g.deal.t = 0; }
  g.clues = [];
  if (g.deal.opt.clue === 'under' && !hint) g.deal.opt.clue = 'none';
  g.phase = 'play';
  await sql`insert into qimpo.historia (gra, runda, kategoria, haslo, podobne, impostorzy, gracze)
    values (${g.code}, ${g.round}, ${w.cat}, ${w.word}, ${hint}, ${names(g, g.deal.imps).join(', ')}, ${g.players.map((p: O) => p.n).join(', ')})`;
  return { ok: 1 };
}

async function getG(sql: Sql, code: unknown): Promise<O | null> {
  const k = code6(code); if (!k) return null;
  const [r] = await sql`select v from qimpo.gry where kod = ${k}`;
  return r ? r.v : null;
}
// Zmiana stanu gry pod blokadą wiersza; stan zapisuje się z nową wersją, chyba że fn zwróci __save: false (odmowa).
async function withG(sql: Sql, code: unknown, fn: (g: O, tx: Sql) => Promise<O> | O): Promise<O> {
  const k = code6(code); if (!k) return { ok: 0, error: 'nogame' };
  return await sql.begin(async (t) => {
    const tx = t as unknown as Sql;
    const [r] = await tx`select v from qimpo.gry where kod = ${k} for update`;
    if (!r) return { ok: 0, error: 'nogame' };
    const g = r.v as O, ver = g.ver;
    const out = await fn(g, tx);
    if (out && out.__drop) { await tx`delete from qimpo.gry where kod = ${k}`; delete out.__drop; return out; }
    if (out && out.__save !== false) { if (g.ver === ver) bumpV(g); await tx`update qimpo.gry set v = ${tx.json(g as never)}, zmiana = now() where kod = ${k}`; }
    if (out) delete out.__save;
    return out;
  });
}

// ---------- gracze ----------
async function join(sql: Sql, d: O, c: C) {
  const tok = String(d.tok || '').slice(0, 64), name = clean(d.name, 20);
  if (!tok || !name) return { ok: 0, error: 'Podaj pseudonim.' };
  return await withG(sql, d.g, (g) => {
    if (g.phase === 'end') return { ok: 0, error: 'nogame', __save: false };
    let mine: O | null = null, taken = false;
    g.players.forEach((p: O) => { if (p.t === tok) mine = p; else if (nkey(p.n) === nkey(name)) taken = true; });
    if (taken) return { ok: 0, taken: 1, error: 'Ten pseudonim jest już zajęty w tej grze. Wybierz inny.', __save: false };
    if (mine) (mine as O).n = name;
    else { if (g.players.length >= MAXP) return { ok: 0, error: 'Gra jest pełna (' + MAXP + ' graczy).', __save: false }; g.players.push({ t: tok, n: name }); }
    bumpV(g);
    return { ...pub(g, c), me: me(g, tok) };
  });
}

async function vote(sql: Sql, d: O, c: C) {
  const tok = String(d.tok || '');
  return await withG(sql, d.g, (g) => {
    if (g.phase === 'end') return { ok: 0, error: 'nogame', __save: false };
    if (g.phase !== 'vote' || !g.deal || !g.deal.v) return { ok: 0, late: 1, error: 'Głosowanie jest zamknięte.', __save: false };
    const mi = g.deal.in.indexOf(tok), nm = names(g, g.deal.in); let t = -1;
    nm.forEach((n, i) => { if (nkey(n) === nkey(d.target)) t = i; });
    if (mi < 0) return { ok: 0, error: 'Nie bierzesz udziału w tej rundzie.', __save: false };
    if (t < 0 || t === mi) return { ok: 0, error: 'Nieprawidłowy głos.', __save: false };
    g.deal.v[mi] = t; bumpV(g);
    return { ...pub(g, c), me: me(g, tok) };
  });
}
function bumpV(g: O) { g.ver = (g.ver || 0) + 1; g.upd = Date.now(); }

async function clue(sql: Sql, d: O, c: C) {
  const tok = String(d.tok || '');
  return await withG(sql, d.g, (g) => {
    if (g.phase === 'end') return { ok: 0, error: 'nogame', __save: false };
    if (g.phase !== 'play' || !g.deal || !g.deal.ord) return { ok: 0, late: 1, error: 'Runda nie przyjmuje teraz wypowiedzi.', __save: false };
    if (turnTok(g) !== tok || Number(d.t) !== g.deal.t) return { ok: 0, late: 1, error: 'To nie twoja kolej.', __save: false };
    if (d.type === 'clue') {
      if (g.deal.opt.turns !== 'online') return { ok: 0, error: 'W tej rundzie słowa mówi się na głos.', __save: false };
      const w = clean(d.word, 30); if (!w) return { ok: 0, error: 'Wpisz słowo.', __save: false };
      g.clues = g.clues || []; g.clues[g.deal.t] = w;
    }
    advance(g); bumpV(g);
    return { ...pub(g, c), me: me(g, tok) };
  });
}

async function guess(sql: Sql, d: O, c: C) {
  const tok = String(d.tok || '');
  return await withG(sql, d.g, (g) => {
    if (g.phase === 'end') return { ok: 0, error: 'nogame', __save: false };
    if (d.step === 'start') {
      if (!canGuess(g, tok)) return { ok: 0, late: 1, error: 'Nie możesz teraz odgadywać hasła.', __save: false };
      g.deal.gs = { t: tok, at: Date.now() }; g.phase = 'guess';
    } else {
      if (g.phase !== 'guess' || !g.deal.gs || g.deal.gs.t !== tok) return { ok: 0, late: 1, error: 'Odgadywanie zostało zakończone.', __save: false };
      const w = clean(d.word, 60); if (!w) return { ok: 0, error: 'Wpisz hasło.', __save: false };
      g.deal.gs.w = w; g.deal.gs.ok = norm(w) === norm(g.deal.w) ? 1 : 0;
      g.phase = 'reveal'; score(g);
    }
    bumpV(g);
    return { ...pub(g, c), me: me(g, tok) };
  });
}

// ---------- prowadzący ----------
async function newCode(sql: Sql) {
  const A = 'ABCDEFGHJKLMNPRSTUVWXYZ';
  for (let t = 0; t < 50; t++) {
    let c = ''; for (let i = 0; i < 4; i++) c += A.charAt(Math.floor(Math.random() * A.length));
    const [r] = await sql`select 1 from qimpo.gry where kod = ${c}`;
    if (!r) return c;
  }
  throw new Error('Nie udało się wylosować kodu gry.');
}
async function host(sql: Sql, d: O, c: C) {
  const bad = await pinErr(sql, 'qi_impo', c.pin, d); if (bad) return bad;
  const cmd = d.cmd;
  if (cmd === 'check') return { ok: 1 };
  if (cmd === 'create') {
    await sql`delete from qimpo.gry where zmiana < now() - make_interval(secs => ${GAME_TTL / 1000})`;
    const g: O = { code: await newCode(sql), created: Date.now(), phase: 'lobby', round: 0, players: [], used: [], opt: normOpt(d.opt, c.opt), ver: 1, upd: Date.now() };
    await sql`insert into qimpo.gry (kod, v) values (${g.code}, ${sql.json(g as never)})`;
    return pub(g, c);
  }
  return await withG(sql, d.g, async (g, tx) => {
    if (cmd === 'opts') g.opt = normOpt(d.opt, g.opt);
    else if (cmd === 'deal') { if (d.opt) g.opt = normOpt(d.opt, g.opt); const r = await deal(tx, g); if (!r.ok) return { ...r, __save: false }; }
    else if (cmd === 'vote') { if (g.phase !== 'play') return { ok: 0, error: 'Głosowanie można rozpocząć tylko w trakcie rundy.', __save: false }; g.deal.v = g.deal.in.map(() => -1); g.phase = 'vote'; }
    else if (cmd === 'reveal') { if (['play', 'vote', 'guess'].indexOf(g.phase) < 0) return { ok: 0, error: 'Najpierw rozdaj hasła.', __save: false }; g.phase = 'reveal'; score(g); }
    else if (cmd === 'lobby') g.phase = 'lobby';
    else if (cmd === 'skip') {
      if (g.phase !== 'play' || !g.deal || !g.deal.ord || g.deal.t >= turnsTotal(g)) return { ok: 0, error: 'Nie ma kogo pominąć.', __save: false };
      if (g.deal.opt.turns === 'online') { g.clues = g.clues || []; g.clues[g.deal.t] = '—'; }
      advance(g);
    } else if (cmd === 'kick') { const k = nkey(d.name); g.players = g.players.filter((p: O) => nkey(p.n) !== k); }
    else if (cmd === 'end') return { ok: 1, ended: 1, __drop: 1 };
    else return { ok: 0, error: 'Nieznane polecenie', __save: false };
    bumpV(g);
    return pub(g, c);
  });
}

// ---------- panel haseł (#admin) ----------
async function admLoad(sql: Sql, c: C) {
  const ws = await words(sql);
  return { ok: 1, title: c.title, palette: c.palette, settings: panelSettings(SETDEF, c.raw),
    words: ws.map((w) => ({ row: w.row, cat: w.cat, word: w.word, alt: w.alt, on: w.on })), cats: cats(ws) };
}
async function admin(sql: Sql, d: O, c: C) {
  const bad = await pinErr(sql, 'qi_impo', c.pin, d); if (bad) return bad;
  const op = d.op;
  if (op === 'load') return await admLoad(sql, c);
  const r: O = await sql.begin(async (t) => {
    const tx = t as unknown as Sql;
    await tx`select pg_advisory_xact_lock(hashtext('qi_admin'))`;
    const ws = await words(tx);
    const at = (row: unknown, orig: unknown) => { const w = ws[Number(row) - 2]; return w && clean(w.word, 60) === clean(orig, 60) ? w : null; };
    const stale = { ok: 0, error: 'Lista haseł zmieniła się w międzyczasie. Odśwież panel i spróbuj ponownie.' };
    const dup = (cat: string, word: string, skip: number) => ws.some((w) => w.id !== skip && nkey(w.cat) + '|' + nkey(w.word) === nkey(cat) + '|' + nkey(word));
    const maxPoz = async () => { const [m] = await tx`select coalesce(max(poz), 0) as m from qimpo.hasla`; return Number(m.m); };
    if (op === 'set') {
      const raw: O = { ...c.raw };
      (d.changes || []).forEach((ch: O) => {
        const def = SETDEF.find((o) => o.label === ch.label && !o.hidden); if (!def) return;
        const val = clean(ch.value, 80); if (def.opts && def.opts.indexOf(val) < 0) return;
        raw[def.label] = val;
      });
      await new Kv(tx, S).put('ustawienia', raw);
      return { ok: 1, msg: 'Ustawienia zapisane.' };
    }
    if (op === 'wsave') {
      const cat = clean(d.cat, 40), word = clean(d.word, 60);
      const alt = (Array.isArray(d.alt) ? d.alt : String(d.alt || '').split(/[;\n]/)).map((x: unknown) => clean(x, 60)).filter((x: string) => x).join('; ');
      if (!cat || !word) return { ok: 0, error: 'Podaj kategorię i hasło.' };
      let w: W | null = null;
      if (Number(d.row)) { w = at(d.row, d.orig); if (!w) return stale; }
      if (dup(cat, word, w ? w.id : 0)) return { ok: 0, error: 'Hasło „' + word + '” jest już w kategorii „' + cat + '”.' };
      if (w) await tx`update qimpo.hasla set kategoria = ${cat}, haslo = ${word}, podobne = ${alt}, zmiana = now() where id = ${w.id}`;
      else await tx`insert into qimpo.hasla (poz, kategoria, haslo, podobne) values (${(await maxPoz()) + 1}, ${cat}, ${word}, ${alt})`;
      return { ok: 1, msg: w ? 'Hasło zapisane.' : 'Hasło dodane.' };
    }
    if (op === 'wactive') {
      const items = d.items || [{ row: d.row, orig: d.orig }], ids: number[] = [];
      for (const it of items) { const w = at(it.row, it.orig); if (!w) return stale; ids.push(w.id); }
      await tx`update qimpo.hasla set aktywne = ${!!d.on}, zmiana = now() where id in ${tx(ids)}`;
      return { ok: 1, msg: items.length > 1 ? 'Zmieniono ' + items.length + ' haseł.' : (d.on ? 'Hasło włączone.' : 'Hasło wyłączone.') };
    }
    if (op === 'wdelete') {
      const w = at(d.row, d.orig); if (!w) return stale;
      await tx`delete from qimpo.hasla where id = ${w.id}`;
      await new Kv(tx, S).put('usuniete', new Date().toISOString());
      return { ok: 1, msg: 'Hasło usunięte.' };
    }
    if (op === 'wbulk') {
      const cat = clean(d.cat, 40); if (!cat) return { ok: 0, error: 'Podaj kategorię.' };
      const have: O = {}; ws.forEach((w) => { have[nkey(w.cat) + '|' + nkey(w.word)] = 1; });
      const rows: string[][] = []; let skip = 0;
      String(d.text || '').split(/\r?\n/).slice(0, 500).forEach((line) => {
        const parts = line.split(/[;\t]/).map((x) => clean(x, 60)).filter((x) => x);
        if (!parts.length) return;
        const k = nkey(cat) + '|' + nkey(parts[0]);
        if (have[k]) { skip++; return; }
        have[k] = 1; rows.push([cat, parts[0], parts.slice(1).join('; ')]);
      });
      if (!rows.length) return { ok: 0, error: skip ? 'Wszystkie podane hasła już są w tej kategorii.' : 'Wpisz co najmniej jedno hasło.' };
      const p0 = await maxPoz();
      await tx`insert into qimpo.hasla ${tx(rows.map((r, i) => ({ poz: p0 + 1 + i, kategoria: r[0], haslo: r[1], podobne: r[2] })))}`;
      return { ok: 1, msg: 'Dodano haseł: ' + rows.length + (skip ? ' (pominięto powtórzenia: ' + skip + ')' : '') + '.' };
    }
    if (op === 'catrename') {
      const from = clean(d.from, 40), to = clean(d.to, 40);
      if (!from || !to) return { ok: 0, error: 'Podaj nową nazwę kategorii.' };
      const r2 = await tx`update qimpo.hasla set kategoria = ${to}, zmiana = now() where kategoria = ${from}`;
      return { ok: 1, msg: 'Zmieniono nazwę kategorii (' + r2.count + ' haseł).' };
    }
    return { ok: 0, error: 'Nieznana operacja' };
  });
  if (!r.ok) return r;
  const out: O = await admLoad(sql, cfgOf(await new Kv(sql, S).all())); if (r.msg) out.msg = r.msg; return out;
}

// ---------- arkusz: przeniesienie, publikacja, raport ----------
export async function importAll(sql: Sql, d: O, force = false) {
  return await sql.begin(async (t) => {
    const tx = t as unknown as Sql, kv = new Kv(tx, S);
    await tx`select pg_advisory_xact_lock(hashtext('qi_admin'))`;
    const m = await kv.all();
    if (m.przeniesiono && !force) return { ok: 0, error: 'Dane Q Impo są już w bazie (przeniesione ' + m.przeniesiono + ').' };
    await tx`delete from qimpo.hasla`; await tx`delete from qimpo.historia`; await tx`delete from qimpo.gry`;
    const cfg: O = {}; let pin = '';
    Object.entries((d.cfg || {}) as O).forEach(([k, v]) => { if (k === PIN_LABEL) pin = cell(v).trim(); else cfg[k] = cell(v); });
    await kv.put('ustawienia', cfg);
    await kv.put('pin', await pinValue(pin.slice(0, 40)));
    const ws = ((d.words || []) as unknown[][]).slice(1).map((r) => [clean(cell(r[0]), 40), clean(cell(r[1]), 60), altOf(cell(r[2])).join('; '), cell(r[3]).toUpperCase() !== 'NIE'] as const)
      .filter((r) => r[0] && r[1]);
    for (let i = 0; i < ws.length; i += 500) await tx`insert into qimpo.hasla ${tx(ws.slice(i, i + 500).map((r, j) => ({ poz: i + j + 1, kategoria: r[0], haslo: r[1], podobne: r[2], aktywne: r[3] })))}`;
    const hs = ((d.hist || []) as unknown[][]).slice(1).filter((r) => r[0] || r[1]).map((r) => ({
      czas: new Date(String(r[0])).getTime() ? new Date(String(r[0])) : new Date(), gra: cell(r[1]), runda: Number(r[2]) || 0, kategoria: cell(r[3]), haslo: cell(r[4]),
      podobne: cell(r[5]), impostorzy: cell(r[6]), gracze: cell(r[7]) }));
    for (let i = 0; i < hs.length; i += 500) await tx`insert into qimpo.historia ${tx(hs.slice(i, i + 500))}`;
    await kv.put('przeniesiono', new Date().toISOString());
    await log(tx, M, 'arkusz', 'import', ws.length + ' haseł');
    return { ok: 1, count: { w: ws.length, h: hs.length }, pin: !!pin };
  });
}
export async function report(sql: Sql, d: O) {
  const at = await stamp(sql, S, ['select max(zmiana) as t from qimpo.hasla', 'select max(czas) as t from qimpo.historia']);
  if (d.since && d.since === at) return { ok: 1, same: 1, at };
  const ws = await words(sql), m = await new Kv(sql, S).all();
  const hist = await sql`select * from qimpo.historia order by czas, id`;
  return { ok: 1, at, panel: m.ustawienia || {},
    sheets: {
      'Hasła': [WHEAD, ...ws.map((w) => [w.cat, w.word, w.alt.join('; '), w.on ? 'TAK' : 'NIE'])],
      'Historia rund': [HHEAD, ...hist.map((h) => [new Date(h.czas).toISOString(), h.gra, h.runda, h.kategoria, h.haslo, h.podobne, h.impostorzy, h.gracze])],
    } };
}

// ---------- HTTP ----------
export async function handle(req: Request, sql: Sql, env: (k: string) => string | undefined): Promise<Response> {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST', 'Access-Control-Allow-Headers': 'content-type' } });
  try {
    const kv = new Kv(sql, S);
    if (req.method === 'GET') {
      const p: O = Object.fromEntries(new URL(req.url).searchParams), a = p.action || '', c = cfgOf(await kv.all());
      if (a === 'config') return json({ ok: 1, title: c.title, palette: c.palette });
      if (a === 'state' || a === 'hstate') {
        const g = await getG(sql, p.g);
        if (!g || g.phase === 'end') return json({ ok: 0, error: 'nogame', title: c.title, palette: c.palette });
        const o = pub(g, c);
        if (a === 'state') o.me = me(g, String(p.tok || ''));
        return json(o);
      }
      if (a === 'cats') return json({ ok: 1, cats: cats(await words(sql)) });
      return json({ ok: 0, error: 'unknown action' });
    }
    const body = await req.text();
    const big = /^\{"type":"import"/.test(body) && body.length <= 10e6;
    const gt = await gate(sql, req, big ? '' : body, M); if (gt) return json(gt);
    let d: O; try { d = JSON.parse(body); } catch { return json({ ok: 0, error: 'json' }); }
    if (!d || typeof d !== 'object') return json({ ok: 0, error: 'json' });
    d._ip = ipOf(req);   // adres do limitów prób
    if (['import', 'publish', 'report'].indexOf(d.type) >= 0) {
      const te = await tokenErr(sql, 'qi', d.token, env('QIMPO_TOKEN')); if (te) return te;
      if (d.type === 'import') return json(await importAll(sql, d));
      if (d.type === 'publish') return json({ ok: 1, ...(await publishCfg(kv, M, d.cfg)) });
      return json(await report(sql, d));
    }
    const c = cfgOf(await kv.all());
    if (d.type === 'join') return json(await join(sql, d, c));
    if (d.type === 'vote') return json(await vote(sql, d, c));
    if (d.type === 'clue' || d.type === 'next') return json(await clue(sql, d, c));
    if (d.type === 'guess') return json(await guess(sql, d, c));
    if (d.type === 'leave') return json(await withG(sql, d.g, (g) => { g.players = g.players.filter((p: O) => p.t !== String(d.tok)); return { ok: 1 }; }));
    if (d.type === 'host') return json(await host(sql, d, c));
    if (d.type === 'admin') return json(await admin(sql, d, c));
    return json({ ok: 0, error: 'unknown type' });
  } catch (err) {
    console.error(err);
    return json({ ok: 0, busy: 1, error: 'Błąd serwera. Spróbuj ponownie za chwilę.' });
  }
}
