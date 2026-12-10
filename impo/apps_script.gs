// Q Impo: gra „Impostor” z rodziny Q. Osobny serwer Apps Script i osobny arkusz (np. „Q Impo – hasła”),
// żeby wdrożenia i limity nie dotykały quizu. Karty arkusza: Sterowanie, Hasła, Historia rund.
// Stan gier (pokoi) trzymany jest w Script Properties (trwale) i w CacheService (szybki odczyt).

var SET = 'Sterowanie', WORDS = 'Hasła', HIST = 'Historia rund';
var WHEAD = ['Kategoria', 'Hasło', 'Podobne hasła (dla impostora, oddzielone średnikiem)', 'Aktywne'];
var MAXP = 40, MAXUSED = 150, GAME_TTL = 48 * 3600 * 1000;
var CLUES = ['Nic', 'Podpowiedź (podobne hasło)', 'Podobne hasło bez informacji (tryb Tajniak)'];
var TURNS = ['Naturalna (przy stole)', 'Aplikacja wskazuje, kto mówi', 'Online: słowa wpisywane w aplikacji'];
var PALS = ['Morska', 'Jasna', 'Grafit i limonka', 'Bordo i złoto', 'Zielony las', 'Fiolet', 'Granat i czerwień'];
// Ustawienia w karcie Sterowanie (kolumna A: nazwa, B: wartość). PIN zmienia się tylko w arkuszu.
var SETDEF = [
  { label: 'Nazwa gry', def: 'Q Impo' },
  { label: 'PIN prowadzącego', def: '', hidden: true },
  { label: 'Paleta kolorów', def: 'Morska', opts: PALS },
  { label: 'Domyślny czas rundy (min)', def: 3, opts: ['0', '1', '2', '3', '4', '5', '7', '10', '15'] },
  { label: 'Domyślna liczba impostorów', def: 1, opts: ['1', '2', '3', '4'] },
  { label: 'Impostor widzi kategorię', def: 'Tak', opts: ['Tak', 'Nie'] },
  { label: 'Impostor dostaje', def: CLUES[1], opts: CLUES },
  { label: 'Kolejka wypowiedzi', def: TURNS[0], opts: TURNS },
  { label: 'Liczba kolejek wypowiedzi', def: 1, opts: ['1', '2', '3'] }
];

function sh_(n) { return SpreadsheetApp.getActive().getSheetByName(n); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function nkey_(n) { return String(n).trim().toLowerCase().replace(/\s+/g, ' '); }
function clean_(s, n) { return String(s === undefined || s === null ? '' : s).replace(/\s+/g, ' ').trim().slice(0, n); }
function rnd_(a) { return a[Math.floor(Math.random() * a.length)]; }
function shuffle_(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
// Porównanie odpowiedzi: bez wielkości liter, polskich znaków, spacji i interpunkcji
function norm_(s) {
  var m = { 'ą': 'a', 'ć': 'c', 'ę': 'e', 'ł': 'l', 'ń': 'n', 'ó': 'o', 'ś': 's', 'ź': 'z', 'ż': 'z' };
  return String(s || '').toLowerCase().replace(/[ąćęłńóśźż]/g, function (c) { return m[c]; }).replace(/[^a-z0-9]/g, '');
}
function hash_(s) { var h = 5381; s = String(s); for (var i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0; return h.toString(36); }

// ---------- arkusz ----------
function ensure_() {
  if (sh_(SET) && sh_(WORDS)) return;
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var ss = SpreadsheetApp.getActive(), s;
    if (!sh_(SET)) {
      s = ss.insertSheet(SET);
      s.getRange(1, 1, 1, 2).setValues(qsecRows_([['Ustawienie', 'Wartość']]));
      s.getRange(2, 1, SETDEF.length, 2).setValues(qsecRows_(SETDEF.map(function (o) { return [o.label, o.def]; })));
      s.setFrozenRows(1);
    }
    if (!sh_(WORDS)) {
      s = ss.insertSheet(WORDS);
      s.getRange(1, 1, 1, 4).setValues(qsecRows_([WHEAD]));
      s.setFrozenRows(1);
      var rows = starter_();
      s.getRange(2, 1, rows.length, 4).setValues(qsecRows_(rows));
    }
  } finally { lock.releaseLock(); }
}

function cfg_() {
  ensure_();
  var s = sh_(SET), last = Math.max(2, s.getLastRow()), c = {};
  s.getRange(2, 1, last - 1, 2).getValues().forEach(function (r) { if (r[0] !== '') c[String(r[0]).trim()] = r[1]; });
  function v(l) { for (var i = 0; i < SETDEF.length; i++) if (SETDEF[i].label === l) return c.hasOwnProperty(l) && c[l] !== '' ? c[l] : SETDEF[i].def; return ''; }
  var clue = String(v('Impostor dostaje'));
  return {
    raw: c,
    title: String(v('Nazwa gry')),
    pin: String(c['PIN prowadzącego'] === undefined ? '' : c['PIN prowadzącego']).trim(),
    palette: String(v('Paleta kolorów')),
    opt: {
      cats: [],
      time: Math.max(0, Math.min(60, Number(v('Domyślny czas rundy (min)')) || 0)),
      imp: Math.max(1, Math.min(9, Number(v('Domyślna liczba impostorów')) || 1)),
      showCat: String(v('Impostor widzi kategorię')) !== 'Nie',
      clue: clue.indexOf('Tajniak') >= 0 ? 'under' : (clue.indexOf('Podpow') === 0 ? 'hint' : 'none'),
      turns: (function (t) { return t.indexOf('Online') === 0 ? 'online' : (t.indexOf('Aplikacja') === 0 ? 'show' : 'off'); })(String(v('Kolejka wypowiedzi'))),
      laps: Math.max(1, Math.min(3, Number(v('Liczba kolejek wypowiedzi')) || 1))
    }
  };
}

// Hasła: [{row, cat, word, alt:[..], on}]
function words_() {
  ensure_();
  var s = sh_(WORDS), last = s.getLastRow(), out = [];
  if (last < 2) return out;
  s.getRange(2, 1, last - 1, 4).getValues().forEach(function (r, i) {
    var cat = clean_(r[0], 40), word = clean_(r[1], 60);
    if (!cat || !word) return;
    out.push({ row: i + 2, cat: cat, word: word, alt: String(r[2] || '').split(/[;\n]/).map(function (x) { return clean_(x, 60); }).filter(String), on: String(r[3]).toUpperCase() !== 'NIE' });
  });
  return out;
}
function cats_(ws) {
  var m = {}, order = [];
  ws.forEach(function (w) { if (!m[w.cat]) { m[w.cat] = { name: w.cat, n: 0, all: 0 }; order.push(w.cat); } m[w.cat].all++; if (w.on) m[w.cat].n++; });
  return order.map(function (k) { return m[k]; });
}

// ---------- gry (pokoje) ----------
function gk_(code) { return 'g_' + code; }
function getG_(code) {
  code = String(code || '').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 6);
  if (!code) return null;
  var v = CacheService.getScriptCache().get(gk_(code));
  if (!v) { v = PropertiesService.getScriptProperties().getProperty(gk_(code)); if (v) CacheService.getScriptCache().put(gk_(code), v, 21600); }
  return v ? JSON.parse(v) : null;
}
function putG_(g) {
  g.ver = (g.ver || 0) + 1; g.upd = Date.now();
  var s = JSON.stringify(g);
  PropertiesService.getScriptProperties().setProperty(gk_(g.code), s);
  CacheService.getScriptCache().put(gk_(g.code), s, 21600);
}
function dropG_(code) {
  PropertiesService.getScriptProperties().deleteProperty(gk_(code));
  CacheService.getScriptCache().remove(gk_(code));
}
function prune_() {
  var p = PropertiesService.getScriptProperties(), now = Date.now();
  p.getKeys().forEach(function (k) {
    if (k.indexOf('c_') === 0) { if (!p.getProperty('g_' + k.slice(2))) p.deleteProperty(k); return; }
    if (k.indexOf('g_') !== 0) return;
    try { var g = JSON.parse(p.getProperty(k)); if (!g || now - (g.upd || 0) > GAME_TTL) { p.deleteProperty(k); CacheService.getScriptCache().remove(k); } } catch (e) { p.deleteProperty(k); }
  });
}
function newCode_() {
  var A = 'ABCDEFGHJKLMNPRSTUVWXYZ', p = PropertiesService.getScriptProperties();
  for (var t = 0; t < 50; t++) {
    var c = ''; for (var i = 0; i < 4; i++) c += A.charAt(Math.floor(Math.random() * A.length));
    if (!p.getProperty(gk_(c))) return c;
  }
  throw new Error('Nie udało się wylosować kodu gry.');
}
function withLock_(fn) {
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try { return fn(); } finally { lock.releaseLock(); }
}

function normOpt_(o, base, ncats) {
  o = o || {}; base = base || {};
  var cats = Array.isArray(o.cats) ? o.cats.map(function (x) { return clean_(x, 40); }).filter(String).slice(0, 60) : (base.cats || []);
  return {
    cats: cats,
    time: Math.max(0, Math.min(60, o.time !== undefined ? Number(o.time) || 0 : base.time || 0)),
    imp: Math.max(1, Math.min(9, o.imp !== undefined ? Math.floor(Number(o.imp)) || 1 : base.imp || 1)),
    showCat: o.showCat !== undefined ? !!o.showCat : base.showCat !== false,
    clue: ['none', 'hint', 'under'].indexOf(o.clue) >= 0 ? o.clue : (base.clue || 'hint'),
    // Kolejka wypowiedzi: 'off' (naturalna kolejność przy stole), 'show' (aplikacja wskazuje, kto mówi), 'online' (słowa wpisywane w aplikacji)
    turns: ['off', 'show', 'online'].indexOf(o.turns) >= 0 ? o.turns : (base.turns || 'off'),
    laps: Math.max(1, Math.min(3, o.laps !== undefined ? Math.floor(Number(o.laps)) || 1 : base.laps || 1))
  };
}

// Losowanie hasła i ról
function deal_(g) {
  var n = g.players.length, k = g.opt.imp;
  if (n < 3) return { ok: 0, error: 'Potrzeba co najmniej 3 graczy.' };
  if (k > Math.floor((n - 1) / 2)) return { ok: 0, error: 'Za dużo impostorów: przy ' + n + ' graczach można wybrać najwyżej ' + Math.max(1, Math.floor((n - 1) / 2)) + '.' };
  var all = words_().filter(function (w) { return w.on; });
  var ws = g.opt.cats.length ? all.filter(function (w) { return g.opt.cats.indexOf(w.cat) >= 0; }) : all;
  if (!ws.length) return { ok: 0, error: 'Brak aktywnych haseł w wybranych kategoriach.' };
  var used = g.used || [];
  var pool = ws.filter(function (w) { return used.indexOf(hash_(w.cat + '|' + w.word)) < 0; });
  if (!pool.length) { used = []; pool = ws; }
  var w = rnd_(pool);
  used.push(hash_(w.cat + '|' + w.word)); if (used.length > MAXUSED) used = used.slice(-MAXUSED);
  // Podobne hasło: z kolumny C, a gdy jej brak – inne hasło z tej samej kategorii
  var hint = '';
  if (w.alt.length) hint = rnd_(w.alt);
  else {
    var same = all.filter(function (x) { return x.cat === w.cat && nkey_(x.word) !== nkey_(w.word); });
    if (same.length) hint = rnd_(same).word;
  }
  var order = shuffle_(g.players.map(function (p) { return p.t; }));
  g.used = used;
  g.round = (g.round || 0) + 1;
  var ins = g.players.map(function (p) { return p.t; }), si = Math.floor(Math.random() * ins.length);
  g.deal = { w: w.word, c: w.cat, h: hint, imps: order.slice(0, k), in: ins, start: g.players[si].n, at: Date.now(), opt: JSON.parse(JSON.stringify(g.opt)) };
  if (g.deal.opt.turns !== 'off') {
    // Kolejność: od losowej osoby, dalej w kolejności dołączenia (jak przy stole); g.deal.t = numer bieżącej wypowiedzi
    g.deal.ord = ins.map(function (x, i) { return (si + i) % ins.length; });
    g.deal.t = 0;
  }
  putC_(g.code, []);
  if (g.deal.opt.clue === 'under' && !hint) g.deal.opt.clue = 'none';
  g.phase = 'play';
  try {
    var s = sh_(HIST) || (function () { var x = SpreadsheetApp.getActive().insertSheet(HIST); x.appendRow(qsecRow_(['Czas', 'Gra', 'Runda', 'Kategoria', 'Hasło', 'Podobne hasło', 'Impostorzy', 'Gracze'])); x.setFrozenRows(1); return x; })();
    s.appendRow(qsecRow_([new Date(), g.code, g.round, w.cat, w.word, hint, names_(g, g.deal.imps).join(', '), g.players.map(function (p) { return p.n; }).join(', ')]));
  } catch (e) {}
  return { ok: 1 };
}
function names_(g, toks) {
  var m = {}; g.players.forEach(function (p) { m[p.t] = p.n; });
  return toks.map(function (t) { return m[t] || '(gracz usunięty)'; });
}

// Stan publiczny (ekran prowadzącego) i prywatny (telefon gracza)
// Słowa wpisane w trybie online trzymane są osobno (limit rozmiaru jednej właściwości)
function getC_(code) {
  var v = CacheService.getScriptCache().get('c_' + code);
  if (v === null) { v = PropertiesService.getScriptProperties().getProperty('c_' + code); if (v) CacheService.getScriptCache().put('c_' + code, v, 21600); }
  return v ? JSON.parse(v) : [];
}
function putC_(code, arr) {
  var s = JSON.stringify(arr);
  PropertiesService.getScriptProperties().setProperty('c_' + code, s);
  CacheService.getScriptCache().put('c_' + code, s, 21600);
}
function turnsTotal_(g) { return g.deal && g.deal.ord ? g.deal.ord.length * g.deal.opt.laps : 0; }
function turnTok_(g) { var d = g.deal; return d && d.ord && d.t < turnsTotal_(g) ? d.in[d.ord[d.t % d.ord.length]] : null; }
// Przejście do następnej wypowiedzi; po ostatniej w trybie online od razu głosowanie
function advance_(g) {
  g.deal.t++;
  if (g.deal.t >= turnsTotal_(g) && g.deal.opt.turns === 'online' && g.phase === 'play') { g.deal.v = g.deal.in.map(function () { return -1; }); g.phase = 'vote'; }
}
function pub_(g, c) {
  var o = { ok: 1, code: g.code, title: c.title, palette: c.palette, phase: g.phase, round: g.round || 0, now: Date.now(), ver: g.ver,
            names: g.players.map(function (p) { return p.n; }), opt: g.opt };
  if (g.deal && g.phase !== 'lobby') {
    o.at = g.deal.at; o.time = g.deal.opt.time; o.start = g.deal.start; o.nin = g.deal.in.length; o.dopt = g.deal.opt;
    o.inNames = names_(g, g.deal.in);
    if (g.deal.ord) {
      o.order = g.deal.ord.map(function (i) { return o.inNames[i]; });
      o.turn = g.deal.t; o.total = turnsTotal_(g); o.laps = g.deal.opt.laps; o.turns = g.deal.opt.turns;
      if (g.deal.opt.turns === 'online') o.clues = getC_(g.code);
    }
  }
  if (g.phase === 'vote' && g.deal) o.voted = votedNames_(g);
  if (g.deal && g.deal.gs) o.guesser = names_(g, [g.deal.gs.t])[0];
  if (g.phase === 'reveal' && g.deal) { o.rev = { word: g.deal.w, cat: g.deal.c, hint: g.deal.h, imps: names_(g, g.deal.imps), clue: g.deal.opt.clue }; if (g.deal.v) o.rev.vote = tally_(g); if (g.deal.gs && g.deal.gs.w !== undefined) o.rev.guess = { by: o.guesser, word: g.deal.gs.w, ok: g.deal.gs.ok }; }
  return o;
}
// Głosy: g.deal.v[i] = indeks (w g.deal.in) gracza, na którego głosuje i-ty gracz rundy, albo -1
function votedNames_(g) {
  var out = []; (g.deal.v || []).forEach(function (t, i) { if (t >= 0) out.push(g.deal.in[i]); });
  return names_(g, out);
}
function tally_(g) {
  var d = g.deal, n = d.in.length, cnt = [], who = [], i;
  for (i = 0; i < n; i++) { cnt.push(0); who.push([]); }
  d.v.forEach(function (t, i) { if (t >= 0) { cnt[t]++; who[t].push(d.in[i]); } });
  var names = names_(g, d.in), rows = [];
  for (i = 0; i < n; i++) rows.push({ name: names[i], n: cnt[i], by: names_(g, who[i]), imp: d.imps.indexOf(d.in[i]) >= 0 ? 1 : 0 });
  rows.sort(function (a, b) { return b.n - a.n; });
  var votes = cnt.reduce(function (a, b) { return a + b; }, 0), top = rows.length ? rows[0].n : 0;
  var lead = rows.filter(function (r) { return r.n === top && top > 0; });
  // Werdykt: jeden lider głosowania, który jest impostorem → złapany; remis lub brak głosów → nierozstrzygnięte
  var verdict = !votes ? 'none' : (lead.length > 1 ? 'tie' : (lead[0].imp ? 'caught' : 'missed'));
  return { rows: rows, votes: votes, of: n, verdict: verdict, top: lead.map(function (r) { return r.name; }) };
}
function me_(g, tok) {
  var p = null; g.players.forEach(function (x) { if (x.t === tok) p = x; });
  if (!p) return { joined: 0 };
  var m = { joined: 1, name: p.n };
  if (!g.deal || g.phase === 'lobby') return m;
  m.inRound = g.deal.in.indexOf(tok) >= 0 ? 1 : 0;
  if (!m.inRound) return m;
  var imp = g.deal.imps.indexOf(tok) >= 0, o = g.deal.opt;
  if (!imp) { m.role = 'crew'; m.word = g.deal.w; m.cat = g.deal.c; }
  else if (o.clue === 'under') { m.role = 'crew'; m.word = g.deal.h; m.cat = g.deal.c; }   // nie wie, że jest impostorem
  else { m.role = 'imp'; if (o.showCat) m.cat = g.deal.c; if (o.clue === 'hint' && g.deal.h) m.hint = g.deal.h; m.mates = o.imp > 1 ? 1 : 0; }
  if (g.phase === 'reveal') m.wasImp = imp ? 1 : 0;
  if (canGuess_(g, tok)) m.canGuess = 1;
  if (g.phase === 'guess' && g.deal.gs && g.deal.gs.t === tok) m.guessing = 1;
  if (g.deal.v) { var vi = g.deal.v[g.deal.in.indexOf(tok)]; if (vi >= 0) m.vote = names_(g, [g.deal.in[vi]])[0]; }
  return m;
}

// ---------- HTTP ----------
function doGet(e) {
  if (qzMoved_()) return json_(qzGone_());
  var p = e.parameter || {}, a = p.action || '', c = cfg_();
  if (a === 'config') return json_({ ok: 1, title: c.title, palette: c.palette });
  if (a === 'state' || a === 'hstate') {
    var g = getG_(p.g);
    if (!g || g.phase === 'end') return json_({ ok: 0, error: 'nogame', title: c.title, palette: c.palette });
    var o = pub_(g, c);
    if (a === 'state') o.me = me_(g, String(p.tok || ''));
    return json_(o);
  }
  if (a === 'cats') return json_({ ok: 1, cats: cats_(words_()) });
  return json_({ ok: 0, error: 'unknown action' });
}

function doPost(e) {
  if (qzMoved_()) return json_(qzGone_());
  var qg = qsecGate_(e); if (qg) return json_(qg);
  return doPostApp_(e);
}
function doPostApp_(e) {
  var d = JSON.parse(e.postData.contents), c = cfg_();
  try {
    if (d.type === 'join') return json_(join_(d, c));
    if (d.type === 'vote') return json_(vote_(d, c));
    if (d.type === 'clue' || d.type === 'next') return json_(clue_(d, c));
    if (d.type === 'guess') return json_(guess_(d, c));
    if (d.type === 'leave') return json_(withLock_(function () {
      var g = getG_(d.g); if (!g) return { ok: 0, error: 'nogame' };
      g.players = g.players.filter(function (p) { return p.t !== String(d.tok); }); putG_(g); return { ok: 1 };
    }));
    if (d.type === 'host') return json_(host_(d, c));
    if (d.type === 'admin') return json_(admin_(d, c));
  } catch (err) { return json_({ ok: 0, error: String(err && err.message || err) }); }
  return json_({ ok: 0, error: 'unknown type' });
}

function join_(d, c) {
  var tok = String(d.tok || '').slice(0, 64), name = clean_(d.name, 20);
  if (!tok || !name) return { ok: 0, error: 'Podaj pseudonim.' };
  return withLock_(function () {
    var g = getG_(d.g);
    if (!g || g.phase === 'end') return { ok: 0, error: 'nogame' };
    var mine = null, taken = false;
    g.players.forEach(function (p) { if (p.t === tok) mine = p; else if (nkey_(p.n) === nkey_(name)) taken = true; });
    if (taken) return { ok: 0, taken: 1, error: 'Ten pseudonim jest już zajęty w tej grze. Wybierz inny.' };
    if (mine) mine.n = name;
    else { if (g.players.length >= MAXP) return { ok: 0, error: 'Gra jest pełna (' + MAXP + ' graczy).' }; g.players.push({ t: tok, n: name }); }
    putG_(g);
    var o = pub_(g, c); o.me = me_(g, tok); return o;
  });
}

function vote_(d, c) {
  var tok = String(d.tok || '');
  return withLock_(function () {
    var g = getG_(d.g);
    if (!g || g.phase === 'end') return { ok: 0, error: 'nogame' };
    if (g.phase !== 'vote' || !g.deal || !g.deal.v) return { ok: 0, late: 1, error: 'Głosowanie jest zamknięte.' };
    var me = g.deal.in.indexOf(tok), names = names_(g, g.deal.in), t = -1;
    names.forEach(function (n, i) { if (nkey_(n) === nkey_(d.target)) t = i; });
    if (me < 0) return { ok: 0, error: 'Nie bierzesz udziału w tej rundzie.' };
    if (t < 0 || t === me) return { ok: 0, error: 'Nieprawidłowy głos.' };
    g.deal.v[me] = t; putG_(g);
    var o = pub_(g, c); o.me = me_(g, tok); return o;
  });
}

function clue_(d, c) {
  var tok = String(d.tok || '');
  return withLock_(function () {
    var g = getG_(d.g);
    if (!g || g.phase === 'end') return { ok: 0, error: 'nogame' };
    if (g.phase !== 'play' || !g.deal || !g.deal.ord) return { ok: 0, late: 1, error: 'Runda nie przyjmuje teraz wypowiedzi.' };
    if (turnTok_(g) !== tok || Number(d.t) !== g.deal.t) return { ok: 0, late: 1, error: 'To nie twoja kolej.' };
    if (d.type === 'clue') {
      if (g.deal.opt.turns !== 'online') return { ok: 0, error: 'W tej rundzie słowa mówi się na głos.' };
      var w = clean_(d.word, 30); if (!w) return { ok: 0, error: 'Wpisz słowo.' };
      var cl = getC_(g.code); cl[g.deal.t] = w; putC_(g.code, cl);
    }
    advance_(g); putG_(g);
    var o = pub_(g, c); o.me = me_(g, tok); return o;
  });
}

// Impostor zgłasza, że odgaduje hasło (tylko tryb online, jeden raz na rundę)
function canGuess_(g, tok) {
  var d = g.deal;
  return !!(d && d.opt.turns === 'online' && d.opt.clue !== 'under' && !d.gs && (g.phase === 'play' || g.phase === 'vote') && d.imps.indexOf(tok) >= 0);
}
function guess_(d, c) {
  var tok = String(d.tok || '');
  return withLock_(function () {
    var g = getG_(d.g);
    if (!g || g.phase === 'end') return { ok: 0, error: 'nogame' };
    if (d.step === 'start') {
      if (!canGuess_(g, tok)) return { ok: 0, late: 1, error: 'Nie możesz teraz odgadywać hasła.' };
      g.deal.gs = { t: tok, at: Date.now() }; g.phase = 'guess';
    } else {
      if (g.phase !== 'guess' || !g.deal.gs || g.deal.gs.t !== tok) return { ok: 0, late: 1, error: 'Odgadywanie zostało zakończone.' };
      var w = clean_(d.word, 60); if (!w) return { ok: 0, error: 'Wpisz hasło.' };
      g.deal.gs.w = w; g.deal.gs.ok = norm_(w) === norm_(g.deal.w) ? 1 : 0;
      g.phase = 'reveal';
    }
    putG_(g);
    var o = pub_(g, c); o.me = me_(g, tok); return o;
  });
}

function pinOk_(d, c) {
  var cache = CacheService.getScriptCache(), fails = Number(cache.get('pin_fail') || 0);
  if (fails >= 10) return { ok: 0, error: 'Zbyt wiele błędnych PIN-ów. Spróbuj ponownie za 10 minut.' };
  if (!c.pin) return { ok: 0, error: 'Nie ustawiono PIN-u prowadzącego (arkusz, karta Sterowanie).' };
  if (String(d.pin || '').trim() !== c.pin) { cache.put('pin_fail', String(fails + 1), 600); return { ok: 0, error: 'pin' }; }
  return null;
}

function host_(d, c) {
  var bad = pinOk_(d, c); if (bad) return bad;
  var cmd = d.cmd;
  if (cmd === 'check') return { ok: 1 };
  if (cmd === 'create') return withLock_(function () {
    try { prune_(); } catch (e) {}
    var g = { code: newCode_(), created: Date.now(), phase: 'lobby', round: 0, players: [], used: [], opt: normOpt_(d.opt, c.opt) };
    putG_(g); return pub_(g, c);
  });
  return withLock_(function () {
    var g = getG_(d.g);
    if (!g) return { ok: 0, error: 'nogame' };
    if (cmd === 'opts') { g.opt = normOpt_(d.opt, g.opt); }
    else if (cmd === 'deal') { if (d.opt) g.opt = normOpt_(d.opt, g.opt); var r = deal_(g); if (!r.ok) return r; }
    else if (cmd === 'vote') { if (g.phase !== 'play') return { ok: 0, error: 'Głosowanie można rozpocząć tylko w trakcie rundy.' }; g.deal.v = g.deal.in.map(function () { return -1; }); g.phase = 'vote'; }
    else if (cmd === 'reveal') { if (g.phase !== 'play' && g.phase !== 'vote' && g.phase !== 'guess') return { ok: 0, error: 'Najpierw rozdaj hasła.' }; g.phase = 'reveal'; }
    else if (cmd === 'lobby') { g.phase = 'lobby'; }
    else if (cmd === 'skip') {
      if (g.phase !== 'play' || !g.deal || !g.deal.ord || g.deal.t >= turnsTotal_(g)) return { ok: 0, error: 'Nie ma kogo pominąć.' };
      if (g.deal.opt.turns === 'online') { var cl = getC_(g.code); cl[g.deal.t] = '—'; putC_(g.code, cl); }
      advance_(g);
    }
    else if (cmd === 'kick') { var k = nkey_(d.name); g.players = g.players.filter(function (p) { return nkey_(p.n) !== k; }); }
    else if (cmd === 'end') { dropG_(g.code); PropertiesService.getScriptProperties().deleteProperty('c_' + g.code); return { ok: 1, ended: 1 }; }
    else return { ok: 0, error: 'Nieznane polecenie' };
    putG_(g);
    return pub_(g, c);
  });
}

// ---------- panel haseł (#admin) ----------
function admin_(d, c) {
  var bad = pinOk_(d, c); if (bad) return bad;
  var op = d.op;
  if (op === 'load') return admLoad_(c);
  var r = withLock_(function () {
    if (op === 'set') return admSet_(d.changes || []);
    if (op === 'wsave') return admWSave_(d);
    if (op === 'wactive') return admWActive_(d);
    if (op === 'wdelete') return admWDelete_(d);
    if (op === 'wbulk') return admWBulk_(d);
    if (op === 'catrename') return admCatRename_(d);
    return { ok: 0, error: 'Nieznana operacja' };
  });
  if (!r.ok) return r;
  var out = admLoad_(cfg_()); if (r.msg) out.msg = r.msg; return out;
}
function admLoad_(c) {
  var ws = words_();
  return {
    ok: 1, title: c.title, palette: c.palette,
    settings: SETDEF.filter(function (o) { return !o.hidden; }).map(function (o) { var v = c.raw.hasOwnProperty(o.label) ? c.raw[o.label] : o.def; return { label: o.label, value: String(v === '' ? o.def : v), opts: o.opts || null }; }),
    words: ws.map(function (w) { return { row: w.row, cat: w.cat, word: w.word, alt: w.alt, on: w.on }; }),
    cats: cats_(ws)
  };
}
function admSet_(changes) {
  var s = sh_(SET), last = s.getLastRow(), rows = s.getRange(2, 1, Math.max(1, last - 1), 1).getValues();
  changes.forEach(function (ch) {
    var def = null; SETDEF.forEach(function (o) { if (o.label === ch.label && !o.hidden) def = o; });
    if (!def) return;
    var val = clean_(ch.value, 80); if (def.opts && def.opts.indexOf(val) < 0) return;
    var at = -1; rows.forEach(function (r, i) { if (String(r[0]).trim() === def.label) at = i + 2; });
    if (at < 0) { s.appendRow(qsecRow_([def.label, val])); rows.push([def.label]); } else s.getRange(at, 2).setValue(qsecCell_(val));
  });
  return { ok: 1, msg: 'Ustawienia zapisane.' };
}
function admCheck_(row, orig) {
  var s = sh_(WORDS); row = Number(row);
  if (!(row >= 2 && row <= s.getLastRow()) || clean_(s.getRange(row, 2).getValue(), 60) !== clean_(orig, 60))
    return { ok: 0, error: 'Arkusz zmienił się w międzyczasie. Odśwież panel i spróbuj ponownie.' };
  return null;
}
function dup_(cat, word, skipRow) {
  var k = nkey_(cat) + '|' + nkey_(word), hit = false;
  words_().forEach(function (w) { if (w.row !== skipRow && nkey_(w.cat) + '|' + nkey_(w.word) === k) hit = true; });
  return hit;
}
function admWSave_(d) {
  var cat = clean_(d.cat, 40), word = clean_(d.word, 60);
  var alt = (Array.isArray(d.alt) ? d.alt : String(d.alt || '').split(/[;\n]/)).map(function (x) { return clean_(x, 60); }).filter(String).join('; ');
  if (!cat || !word) return { ok: 0, error: 'Podaj kategorię i hasło.' };
  var s = sh_(WORDS), row = Number(d.row) || 0;
  if (row) { var bad = admCheck_(row, d.orig); if (bad) return bad; }
  if (dup_(cat, word, row)) return { ok: 0, error: 'Hasło „' + word + '” jest już w kategorii „' + cat + '”.' };
  if (row) s.getRange(row, 1, 1, 3).setValues(qsecRows_([[cat, word, alt]]));
  else s.appendRow(qsecRow_([cat, word, alt, 'TAK']));
  return { ok: 1, msg: row ? 'Hasło zapisane.' : 'Hasło dodane.' };
}
function admWActive_(d) {
  var items = d.items || [{ row: d.row, orig: d.orig }];
  for (var i = 0; i < items.length; i++) { var bad = admCheck_(items[i].row, items[i].orig); if (bad) return bad; }
  items.forEach(function (it) { sh_(WORDS).getRange(Number(it.row), 4).setValue(qsecCell_(d.on ? 'TAK' : 'NIE')); });
  return { ok: 1, msg: items.length > 1 ? 'Zmieniono ' + items.length + ' haseł.' : (d.on ? 'Hasło włączone.' : 'Hasło wyłączone.') };
}
function admWDelete_(d) {
  var bad = admCheck_(d.row, d.orig); if (bad) return bad;
  sh_(WORDS).deleteRow(Number(d.row));
  return { ok: 1, msg: 'Hasło usunięte.' };
}
// Wiele haseł naraz: każda linia „hasło; podobne; podobne”
function admWBulk_(d) {
  var cat = clean_(d.cat, 40); if (!cat) return { ok: 0, error: 'Podaj kategorię.' };
  var have = {}; words_().forEach(function (w) { have[nkey_(w.cat) + '|' + nkey_(w.word)] = 1; });
  var rows = [], skip = 0;
  String(d.text || '').split(/\r?\n/).slice(0, 500).forEach(function (line) {
    var parts = line.split(/[;\t]/).map(function (x) { return clean_(x, 60); }).filter(String);
    if (!parts.length) return;
    var k = nkey_(cat) + '|' + nkey_(parts[0]);
    if (have[k]) { skip++; return; }
    have[k] = 1; rows.push([cat, parts[0], parts.slice(1).join('; '), 'TAK']);
  });
  if (!rows.length) return { ok: 0, error: skip ? 'Wszystkie podane hasła już są w tej kategorii.' : 'Wpisz co najmniej jedno hasło.' };
  var s = sh_(WORDS); s.getRange(s.getLastRow() + 1, 1, rows.length, 4).setValues(qsecRows_(rows));
  return { ok: 1, msg: 'Dodano haseł: ' + rows.length + (skip ? ' (pominięto powtórzenia: ' + skip + ')' : '') + '.' };
}
function admCatRename_(d) {
  var from = clean_(d.from, 40), to = clean_(d.to, 40);
  if (!from || !to) return { ok: 0, error: 'Podaj nową nazwę kategorii.' };
  var s = sh_(WORDS), last = s.getLastRow(); if (last < 2) return { ok: 1 };
  var r = s.getRange(2, 1, last - 1, 1), v = r.getValues(), n = 0;
  v.forEach(function (x) { if (clean_(x[0], 40) === from) { x[0] = to; n++; } });
  r.setValues(qsecRows_(v));
  return { ok: 1, msg: 'Zmieniono nazwę kategorii (' + n + ' haseł).' };
}

// ---------- menu arkusza ----------
function onOpen() {
  qzMenu_(SpreadsheetApp.getUi().createMenu('Q Impo')
    .addItem('Przygotuj arkusz i ustaw PIN…', 'setup')
    .addItem('Dopisz brakujące hasła z bazy startowej', 'addStarter')
    .addItem('Zakończ wszystkie otwarte gry', 'endAll')
    .addSeparator()
    .addItem('Kopia zapasowa: zrób teraz', 'backupNowUi')
    .addItem('Kopia zapasowa: włącz co tydzień', 'backupOn')
    .addItem('Kopia zapasowa: wyłącz', 'backupOff')
    ).addToUi();
}
function setup() {
  ensure_();
  var ui = SpreadsheetApp.getUi(), r = ui.prompt('PIN prowadzącego (cyfry lub litery; potrzebny do tworzenia gier i panelu haseł):');
  if (r.getSelectedButton() !== ui.Button.OK || !clean_(r.getResponseText(), 20)) return;
  admSetPin_(clean_(r.getResponseText(), 20));
  if (qzMoved_()) { try { quozPublish_(); } catch (e) { qzP_().setProperty('QUOZ_BRUD', '1'); } }
  ui.alert('Gotowe. Arkusz ma karty Sterowanie i Hasła, PIN jest zapisany.');
}
function admSetPin_(pin) {
  var s = sh_(SET), rows = s.getRange(2, 1, Math.max(1, s.getLastRow() - 1), 1).getValues(), at = -1;
  rows.forEach(function (x, i) { if (String(x[0]).trim() === 'PIN prowadzącego') at = i + 2; });
  if (at < 0) s.appendRow(qsecRow_(['PIN prowadzącego', pin])); else s.getRange(at, 2).setValue(qsecCell_(pin));
}
function addStarter() {
  ensure_();
  var have = {}; words_().forEach(function (w) { have[nkey_(w.cat) + '|' + nkey_(w.word)] = 1; });
  var rows = starter_().filter(function (r) { return !have[nkey_(r[0]) + '|' + nkey_(r[1])]; });
  if (rows.length) { var s = sh_(WORDS); s.getRange(s.getLastRow() + 1, 1, rows.length, 4).setValues(qsecRows_(rows)); }
  SpreadsheetApp.getUi().alert('Dopisano haseł: ' + rows.length + '.');
}
function endAll() {
  var p = PropertiesService.getScriptProperties(), n = 0;
  p.getKeys().forEach(function (k) { if (k.indexOf('g_') === 0 || k.indexOf('c_') === 0) { p.deleteProperty(k); CacheService.getScriptCache().remove(k); if (k.indexOf('g_') === 0) n++; } });
  SpreadsheetApp.getUi().alert('Zakończono gier: ' + n + '.');
}

// ---------- baza startowa ----------
// Format: kategoria → "Hasło:podobne1/podobne2, …"
var STARTER = {
  'Zwierzęta': 'Kot:Tygrys/Pies, Pies:Wilk, Słoń:Nosorożec, Żyrafa:Zebra, Pingwin:Foka, Delfin:Rekin, Orzeł:Sokół, Sowa:Nietoperz, Wiewiórka:Chomik, Krokodyl:Jaszczurka, Koń:Osioł, Krowa:Owca, Pszczoła:Osa, Żaba:Ślimak, Lis:Borsuk, Niedźwiedź:Panda, Małpa:Leniwiec',
  'Jedzenie': 'Pizza:Zapiekanka, Pierogi:Uszka, Sushi:Ramen, Rosół:Żurek, Bigos:Gulasz, Naleśniki:Gofry, Lody:Sorbet, Hamburger:Hot dog, Schabowy:Mielony, Frytki:Chipsy, Sernik:Szarlotka, Pączek:Faworki, Spaghetti:Lasagne, Jajecznica:Omlet, Popcorn:Prażynki, Czekolada:Kakao',
  'Miejsca': 'Lotnisko:Dworzec, Szpital:Przychodnia, Szkoła:Przedszkole, Biblioteka:Księgarnia, Kino:Teatr, Plaża:Basen, Zoo:Cyrk, Kościół:Klasztor, Siłownia:Hala sportowa, Supermarket:Bazar, Muzeum:Galeria sztuki, Stadion:Tor wyścigowy, Zamek:Pałac, Las:Park, Restauracja:Bar mleczny, Apteka:Drogeria, Poczta:Bank, Kemping:Hotel',
  'Zawody': 'Lekarz:Pielęgniarka, Strażak:Ratownik, Policjant:Strażnik miejski, Nauczyciel:Wykładowca, Kucharz:Kelner, Pilot:Stewardesa, Fryzjer:Kosmetyczka, Piekarz:Cukiernik, Listonosz:Kurier, Mechanik:Elektryk, Dentysta:Chirurg, Prawnik:Notariusz, Rolnik:Ogrodnik, Aktor:Piosenkarz, Programista:Informatyk, Architekt:Budowlaniec, Kierowca autobusu:Taksówkarz, Księgowy:Bankowiec',
  'Sport': 'Piłka nożna:Piłka ręczna, Koszykówka:Siatkówka, Tenis:Badminton, Pływanie:Nurkowanie, Narciarstwo:Snowboard, Boks:Kickboxing, Szachy:Warcaby, Golf:Minigolf, Żeglarstwo:Windsurfing, Kolarstwo:Wrotkarstwo, Łyżwiarstwo:Hokej, Skoki narciarskie:Saneczkarstwo, Maraton:Triathlon, Wspinaczka:Parkour, Kajakarstwo:Wioślarstwo, Rzutki:Kręgle',
  'W domu': 'Lodówka:Zamrażarka, Pralka:Zmywarka, Telewizor:Monitor, Kanapa:Fotel, Łóżko:Hamak, Lustro:Okno, Odkurzacz:Mop, Czajnik:Ekspres do kawy, Poduszka:Kołdra, Parasol:Peleryna, Nożyczki:Nóż, Szczoteczka do zębów:Grzebień, Klucze:Kłódka, Świeczka:Latarka, Zegar:Kalendarz, Kosz na śmieci:Wiadro',
  'Żeglarstwo': 'Kotwica:Boja, Ster:Wiosło, Żagiel:Latawiec, Maszt:Bom, Kamizelka ratunkowa:Koło ratunkowe, Latarnia morska:Pława, Port:Marina, Sztorm:Flauta, Węzeł:Supeł, Kapitan:Bosman, Regaty:Rejs, Jacht:Motorówka, Mewa:Albatros, Mapa:Locja, Fala:Przypływ',
  'Pojazdy': 'Rower:Hulajnoga, Samochód:Ciężarówka, Tramwaj:Trolejbus, Pociąg:Metro, Samolot:Helikopter, Statek:Prom, Balon:Sterowiec, Rakieta:Satelita, Traktor:Koparka, Karetka:Wóz strażacki, Taksówka:Limuzyna, Deskorolka:Rolki, Łódź podwodna:Batyskaf, Wyciąg narciarski:Kolejka linowa, Motocykl:Skuter',
  'Święta i okazje': 'Wigilia:Sylwester, Urodziny:Imieniny, Wesele:Zaręczyny, Andrzejki:Halloween, Walentynki:Dzień Kobiet, Choinka:Stroik, Prezent:Niespodzianka, Tort:Babka, Karnawał:Bal przebierańców, Mikołajki:Gwiazdka, Śmigus-dyngus:Pisanki, Studniówka:Matura, Jarmark bożonarodzeniowy:Festyn, Wielkanoc:Boże Ciało',
  'Natura i pogoda': 'Tęcza:Zorza polarna, Wulkan:Gejzer, Wodospad:Fontanna, Pustynia:Sawanna, Lodowiec:Góra lodowa, Piorun:Grzmot, Śnieg:Grad, Tornado:Huragan, Jaskinia:Kopalnia, Wyspa:Półwysep, Księżyc:Słońce, Gwiazda:Kometa, Mgła:Dym, Rzeka:Strumień, Jezioro:Staw, Burza:Ulewa',
  'Muzyka': 'Gitara:Ukulele, Fortepian:Organy, Skrzypce:Wiolonczela, Perkusja:Tamburyn, Trąbka:Puzon, Flet:Klarnet, Harfa:Lira, Akordeon:Harmonijka, Saksofon:Obój, Mikrofon:Megafon, Koncert:Festiwal, Chór:Orkiestra, Słuchawki:Głośnik, Karaoke:Dyskoteka',
  'Szkoła i uczelnia': 'Tablica:Flipchart, Kreda:Marker, Egzamin:Kolokwium, Wykład:Ćwiczenia, Dziekanat:Sekretariat, Stypendium:Nagroda, Plecak:Torba, Kalkulator:Liczydło, Podręcznik:Zeszyt, Akademik:Internat, Sesja:Poprawka, Dyplom:Certyfikat, Przerwa:Okienko, Linijka:Ekierka, Matematyka:Fizyka, Promotor:Recenzent',
  'Technologia': 'Smartfon:Tablet, Laptop:Komputer stacjonarny, Drukarka:Skaner, Hasło:PIN, Wi-Fi:Bluetooth, Mysz:Touchpad, Klawiatura:Pilot, E-mail:SMS, Aplikacja:Strona internetowa, Wirus:Spam, Selfie:Zdjęcie grupowe, Ładowarka:Powerbank, Gra komputerowa:Gra planszowa, Pendrive:Chmura, Robot:Dron'
};
function starter_() {
  var rows = [];
  Object.keys(STARTER).forEach(function (cat) {
    STARTER[cat].split(',').forEach(function (it) {
      var p = it.split(':'), w = clean_(p[0], 60); if (!w) return;
      rows.push([cat, w, (p[1] || '').split('/').map(function (x) { return clean_(x, 60); }).filter(String).join('; '), 'TAK']);
    });
  });
  return rows;
}

// ---------- kopia zapasowa (wspólna dla rodziny QUOZ) ----------
// Kopia całego arkusza trafia do podfolderu „Kopie” w folderze, w którym leży arkusz (np. Q/Kopie).
// Zostaje BK_KEEP najnowszych kopii tego arkusza; starsze trafiają do kosza Dysku (można je stamtąd odzyskać).
var BK_KEEP = 8;
function backupNow() {
  var ss = SpreadsheetApp.getActive(), me = DriveApp.getFileById(ss.getId()), ps = me.getParents();
  var dir = ps.hasNext() ? ps.next() : DriveApp.getRootFolder(), it = dir.getFoldersByName('Kopie');
  var bk = it.hasNext() ? it.next() : dir.createFolder('Kopie'), pre = ss.getName() + ' – kopia ';
  me.makeCopy(pre + Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd HH.mm'), bk);
  var all = [], f = bk.getFiles();
  while (f.hasNext()) { var x = f.next(); if (x.getName().indexOf(pre) === 0) all.push(x); }
  all.sort(function (a, b) { return b.getDateCreated().getTime() - a.getDateCreated().getTime(); });
  all.slice(BK_KEEP).forEach(function (x) { x.setTrashed(true); });
  return bk.getUrl();
}
function backupNowUi() { var u = backupNow(); SpreadsheetApp.getUi().alert('Kopia zapisana w folderze „Kopie”:\n' + u); }
function backupOn() {
  backupStop_();
  ScriptApp.newTrigger('backupNow').timeBased().onWeekDay(ScriptApp.WeekDay.SUNDAY).atHour(3).create();
  var u = backupNow();
  SpreadsheetApp.getUi().alert('Cotygodniowa kopia włączona: w każdą niedzielę ok. 3:00, zostaje ' + BK_KEEP + ' najnowszych kopii.\nPierwsza kopia jest już w folderze „Kopie”:\n' + u);
}
function backupOff() { SpreadsheetApp.getUi().alert(backupStop_() ? 'Cotygodniowa kopia wyłączona.' : 'Cotygodniowa kopia nie była włączona.'); }
function backupStop_() { var n = 0; ScriptApp.getProjectTriggers().forEach(function (t) { if (t.getHandlerFunction() === 'backupNow') { ScriptApp.deleteTrigger(t); n++; } }); return n; }

// ===== QUOZ: Q Impo w bazie Supabase (od v2.0) =====
// Po przeniesieniu (menu „QUOZ: przenieś dane do bazy”) Q Impo działa na serwerze QUOZ (supabase/functions/qimpo).
// Hasła i ustawienia redaguje się w panelu aplikacji (#admin); zmiany w karcie Sterowanie publikują się same w ciągu minuty,
// a karty Hasła i Historia rund wracają z bazy co 5 minut (ręczne zmiany w karcie Hasła zostaną nadpisane).
// Token QIMPO_TOKEN leży we właściwościach skryptu i w sekretach Supabase; nie trafia do repozytorium.
// Gdy okna arkusza nie działają (np. kilka kont Google w przeglądarce), w edytorze uruchom quozPolaczZEdytora,
// a potem quozPrzeniesZEdytora; wynik i token pokazuje „Dziennik wykonywania”.
var QZ = { url: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qimpo', secret: 'QIMPO_TOKEN', name: 'Q Impo', edit: ['Sterowanie'], report: ['Hasła', 'Historia rund'] };
function qzP_() { return PropertiesService.getScriptProperties(); }
function qzMoved_() { return qzP_().getProperty('QUOZ_PRZENIESIONO'); }
function qzGone_() { return { ok: 0, error: QZ.name + ' działa już pod nowym adresem. Odśwież stronę.' }; }
function qzToken_() { var a = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789', o = ''; for (var i = 0; i < 40; i++) o += a.charAt(Math.floor(Math.random() * a.length)); return o; }
function qzRows_(n) { var s = sh_(n); return s && s.getLastRow() ? s.getRange(1, 1, s.getLastRow(), Math.max(1, s.getLastColumn())).getValues() : []; }
function qzCell_(v) { return v instanceof Date ? Utilities.formatDate(v, Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm:ss') : v; }
function qzSter_() {
  var s = sh_(SET), o = {}; if (!s || s.getLastRow() < 2) return o;
  s.getRange(2, 1, s.getLastRow() - 1, 2).getValues().forEach(function (r) { var k = String(r[0]).trim(); if (k) o[k] = qzCell_(r[1]); });
  return o;
}
function qzConnect_() {
  var P = qzP_();
  P.setProperty('QUOZ_URL', QZ.url);
  if (!P.getProperty(QZ.secret)) P.setProperty(QZ.secret, qzToken_());
  return 'Adres zapisany: ' + QZ.url + '\n\nW Supabase: projekt quoz → Edge Functions → Secrets → „Add new secret”:\n' + QZ.secret + ' = ' + P.getProperty(QZ.secret) + '\n\nTokenu nie wysyłaj nikomu. Potem przenieś dane do bazy.';
}
function quozPolacz() { SpreadsheetApp.getUi().alert(qzConnect_()); }
function quozPolaczZEdytora() { Logger.log(qzConnect_() + ' (funkcja quozPrzeniesZEdytora)'); }
function qzCall_(type, extra) {
  var P = qzP_(), url = P.getProperty('QUOZ_URL'), tok = P.getProperty(QZ.secret);
  if (!url || !tok) throw new Error('Najpierw użyj „QUOZ: połącz z bazą”.');
  var o = { type: type, token: tok }; for (var k in extra) o[k] = extra[k];
  var r = UrlFetchApp.fetch(url, { method: 'post', contentType: 'text/plain;charset=utf-8', payload: JSON.stringify(o), muteHttpExceptions: true });
  var d; try { d = JSON.parse(r.getContentText()); } catch (e) { throw new Error('Serwer odpowiedział nieoczekiwanie (HTTP ' + r.getResponseCode() + ').'); }
  if (!d.ok) throw new Error(d.error === 'token' ? 'Serwer nie przyjął tokenu. Sprawdź sekret ' + QZ.secret + ' w Supabase.' : (d.error || 'błąd serwera'));
  return d;
}
function quozImportCore_() {
  var P = qzP_();
  if (qzMoved_()) return QZ.name + ' jest już w bazie (od ' + qzMoved_() + ').';
  backupNow();
  var o = qzPayload_(); o.cfg = qzSter_();
  var d = qzCall_('import', o);
  P.setProperty('QUOZ_PRZENIESIONO', Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm'));
  P.setProperty('QZ_STER', JSON.stringify(o.cfg)); P.deleteProperty('QZ_AT'); P.deleteProperty('QUOZ_BRUD');
  quozTriggers_(); quozReport_();
  return QZ.name + ' przeniesione do bazy (kopia arkusza jest w folderze „Kopie”).\n\n' + qzSummary_(d) + (d.pin ? '' : '\nUwaga: brak PIN-u prowadzącego, panel jest zamknięty.') +
    '\n\nOd teraz hasła zmieniasz w panelu aplikacji, a ustawienia w panelu albo w karcie Sterowanie (publikuje się sama w ciągu minuty). Karty Hasła i Historia rund wracają tu co 5 minut.';
}
function quozPrzeniesZEdytora() { Logger.log(quozImportCore_()); }
function quozImport() {
  var ui = SpreadsheetApp.getUi();
  if (qzMoved_()) { ui.alert(QZ.name + ' jest już w bazie (od ' + qzMoved_() + ').'); return; }
  if (ui.alert('Przenieść ' + QZ.name + ' do bazy QUOZ?', 'Zrób to, gdy nie trwa żadna gra (otwarte gry nie są przenoszone). Przenoszą się ustawienia, PIN, hasła i historia rund. Potem stary adres przestaje przyjmować zapisy.', ui.ButtonSet.OK_CANCEL) !== ui.Button.OK) return;
  try { ui.alert(quozImportCore_()); } catch (e) { ui.alert('Przeniesienie nie powiodło się: ' + e.message); }
}
function quozTriggers_() {
  ScriptApp.getProjectTriggers().forEach(function (t) { if (['quozTick', 'quozEdited'].indexOf(t.getHandlerFunction()) >= 0) ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('quozEdited').forSpreadsheet(SpreadsheetApp.getActive()).onEdit().create();
  ScriptApp.newTrigger('quozTick').timeBased().everyMinutes(1).create();
}
function quozEdited(e) {
  try { var n = e && e.range ? e.range.getSheet().getName() : ''; if (QZ.edit.indexOf(n) >= 0) qzP_().setProperty('QUOZ_BRUD', '1'); } catch (x) {}
}
// Co minutę: zmiany z arkusza (gdy były), co 5 minut raport z bazy.
function quozTick() {
  var P = qzP_(); if (!qzMoved_()) return;
  if (new Date().getMinutes() % 5 === 0) { try { quozReport_(); } catch (e) { console.error(e); } }
  if (P.getProperty('QUOZ_BRUD')) { P.deleteProperty('QUOZ_BRUD'); try { quozPublish_(); } catch (e) { P.setProperty('QUOZ_BRUD', '1'); console.error(e); } }
}
// Publikacja: zmienione wiersze karty Sterowanie (względem ostatniej publikacji).
function quozPublish_() {
  var P = qzP_(), cur = qzSter_(), snap = JSON.parse(P.getProperty('QZ_STER') || '{}'), diff = {};
  Object.keys(cur).forEach(function (k) { if (String(cur[k]) !== String(snap[k])) diff[k] = cur[k]; });
  var o = { cfg: diff }; qzPubExtra_(o);
  var d = qzCall_('publish', o);
  P.setProperty('QZ_STER', JSON.stringify(cur));
  return d;
}
function qzWrite_(name, rows) {
  var ss = SpreadsheetApp.getActive(), s = sh_(name) || ss.insertSheet(name), w = 1, iso = /^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?Z$/;
  rows.forEach(function (r) { if (r.length > w) w = r.length; });
  rows = rows.map(function (r) { r = r.map(function (v) { return typeof v === 'string' && iso.test(v) ? new Date(v) : v; }); while (r.length < w) r.push(''); return r; });
  if (s.getLastRow()) s.getRange(1, 1, s.getLastRow(), Math.max(w, s.getLastColumn())).clearContent();
  if (rows.length) { s.getRange(1, 1, rows.length, w).setValues(qsecRows_(rows)); s.setFrozenRows(1); }
}
// Raport: karty z bazy; ustawienia zmienione w aplikacji wracają do Sterowania, o ile tu nie czekają na publikację.
function quozReport_() {
  var P = qzP_(), d = qzCall_('report', qzReportArgs_({ since: P.getProperty('QZ_AT') || '' }));
  if (d.same) return -1;
  var n = 0;
  QZ.report.forEach(function (name) { if (d.sheets[name]) { qzWrite_(name, d.sheets[name]); n += d.sheets[name].length - 1; } });
  qzReportExtra_(d);
  var snap = JSON.parse(P.getProperty('QZ_STER') || '{}'), cur = qzSter_(), s = sh_(SET), str = function (v) { return v === undefined || v === null ? '' : String(v); };
  Object.keys(d.panel || {}).forEach(function (k) {
    if (str(cur[k]) !== str(snap[k]) || str(cur[k]) === str(d.panel[k])) return;
    var rows = s.getRange(2, 1, Math.max(1, s.getLastRow() - 1), 1).getValues(), at = -1;
    rows.forEach(function (x, i) { if (String(x[0]).trim() === k) at = i + 2; });
    if (at < 0) s.appendRow(qsecRow_([k, d.panel[k]])); else s.getRange(at, 2).setValue(qsecCell_(d.panel[k]));
    snap[k] = d.panel[k];
  });
  P.setProperty('QZ_STER', JSON.stringify(snap)); P.setProperty('QZ_AT', d.at);
  return n;
}
function quozPublishUi() {
  var ui = SpreadsheetApp.getUi();
  try { qzP_().deleteProperty('QUOZ_BRUD'); quozPublish_(); ui.alert('Zmiany z arkusza wysłane do aplikacji.'); } catch (e) { qzP_().setProperty('QUOZ_BRUD', '1'); ui.alert('Nie wysłano: ' + e.message); }
}
function quozReportUi() {
  var ui = SpreadsheetApp.getUi();
  try { qzP_().deleteProperty('QZ_AT'); var n = quozReport_(); ui.alert('Raport pobrany (' + n + ' wierszy).'); } catch (e) { ui.alert('Nie udało się pobrać raportu: ' + e.message); }
}
function qzMenu_(m) {
  m.addSeparator();
  if (!qzMoved_()) return m.addItem('QUOZ: połącz z bazą', 'quozPolacz').addItem('QUOZ: przenieś dane do bazy', 'quozImport');
  return m.addItem('QUOZ: wyślij zmiany z arkusza teraz', 'quozPublishUi').addItem('QUOZ: pobierz raport z bazy teraz', 'quozReportUi');
}
function qzPayload_() { ensure_(); return { words: qzRows_(WORDS), hist: qzRows_(HIST) }; }
function qzSummary_(d) { return 'Hasła: ' + d.count.w + ', rundy w historii: ' + d.count.h + '.'; }
function qzPubExtra_(o) {}
function qzReportArgs_(o) { return o; }
function qzReportExtra_(d) {}

// ===== QSEC: wspólna warstwa bezpieczeństwa QUOZ =====
// Ten sam blok jest w każdym module (v2, impo, pytania, fiszki, test, matura). Nie zależy od arkuszy, więc przy przenosinach
// na własny serwer staje się zwykłym middleware: limit żądań, neutralizacja formuł przy zapisie i sprawdzanie PIN-u.
// 1) qsecGate_  – odrzuca zbyt duże żądania i ogranicza liczbę zapisów na minutę dla całego modułu (ochrona przed botami
//                 zalewającymi arkusz; Google ma limit 10 mln komórek na plik). Zwykłe zajęcia mieszczą się z dużym zapasem.
// 2) qsecCell_  – tekst zaczynający się od = + - @ zapisuje jako tekst, nie formułę (wstrzykiwanie formuł do arkusza).
// 3) qsecPin_   – PIN z blokadą po 10 błędach w ciągu 10 minut; pusty PIN w Sterowaniu oznacza zamknięty panel.
var QSEC = { maxBody: 250000, writesPerMin: 900 };
function qsecGate_(e) {
  var n = e && e.postData && e.postData.contents ? e.postData.contents.length : 0;
  if (n > QSEC.maxBody) return { ok: 0, error: 'Żądanie jest zbyt duże.' };
  try {
    var cache = CacheService.getScriptCache(), k = 'qsec_w_' + Math.floor(Date.now() / 60000), v = Number(cache.get(k) || 0) + 1;
    cache.put(k, String(v), 120);
    if (v > QSEC.writesPerMin) return { ok: 0, busy: 1, error: 'Serwer jest chwilowo przeciążony. Spróbuj ponownie za minutę.' };
  } catch (x) {}
  return null;
}
function qsecCell_(v) { return (typeof v === 'string' && /^[=+\-@\t\r]/.test(v) && !/^[+\-]?\d[\d\s.,]*$/.test(v)) ? "'" + v : v; }
function qsecRow_(a) { return Array.isArray(a) ? a.map(qsecCell_) : a; }
function qsecRows_(a) { return Array.isArray(a) ? a.map(qsecRow_) : a; }
function qsecPin_(given, real) {
  var cache = CacheService.getScriptCache(), fails = Number(cache.get('qsec_pinfail') || 0);
  if (fails >= 10) return { ok: 0, error: 'Zbyt wiele błędnych PIN-ów. Spróbuj ponownie za 10 minut.' };
  real = String(real === undefined || real === null ? '' : real).trim();
  if (!real) return { ok: 0, error: 'Nie ustawiono PIN-u prowadzącego (arkusz, karta Sterowanie).' };
  if (String(given === undefined || given === null ? '' : given).trim() !== real) { cache.put('qsec_pinfail', String(fails + 1), 600); return { ok: 0, error: 'pin' }; }
  return null;
}
// ===== koniec QSEC =====
