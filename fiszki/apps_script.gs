// Q Fiszki: nauka z fiszek z rodziny Q. Osobny serwer Apps Script i osobny arkusz (np. „Q Fiszki – talie”),
// żeby wdrożenia nie dotykały quizu. Karty arkusza: Sterowanie, Karty (i od v2.3 „Karty – przedmiot”), Grupy, Uczestnicy, Postępy, Statystyki.
// Dostęp: nowe konto wymaga kodu zaproszenia grupy (karta Grupy); grupa wyznacza widoczne talie.
// Prowadzący może zablokować uczestnika (Uczestnicy, kolumna Aktywny) albo całą grupę (Grupy, Aktywna).
// Powtórki: system Leitnera (pudełka 1–5, odstępy z karty Sterowanie). Postęp zapisuje serwer,
// więc prowadzący widzi wyniki uczestników, a uczestnik może uczyć się z różnych urządzeń.

var GROUPS = 'Grupy', GHEAD = ['Grupa', 'Kod zaproszenia', 'Talie (puste = wszystkie; oddziel średnikiem)', 'Aktywna'];
var SET = 'Sterowanie', CARDS = 'Karty', USERS = 'Uczestnicy', PROG = 'Postępy', STATS = 'Statystyki';
var CHEAD = ['Talia', 'Przód', 'Tył', 'Podpowiedź', 'Aktywne', 'Id (nie zmieniaj)'];
var UHEAD = ['Klucz', 'Pseudonim', 'PIN (skrót)', 'Utworzono', 'Ostatnia aktywność', 'Dane uczestnika', 'Grupa (puste = wszystkie talie)', 'Aktywny'];
var PHEAD = ['Klucz', 'Id karty', 'Talia', 'Pudełko', 'Następna powtórka', 'Odpowiedzi', 'Pomyłki', 'Ostatnio', 'Ostatnia sesja'];
var PALS = ['Morska', 'Jasna', 'Grafit i limonka', 'Bordo i złoto', 'Zielony las', 'Fiolet', 'Granat i czerwień'];
var SETDEF = [
  { label: 'Nazwa', def: 'Q Fiszki' },
  { label: 'PIN prowadzącego', def: '', hidden: true },
  { label: 'Paleta kolorów', def: 'Morska', opts: PALS },
  { label: 'Odstępy powtórek w dniach (pudełka 1–5)', def: '1, 2, 4, 8, 16' },
  { label: 'Nowe karty w jednej sesji', def: 20, opts: ['5', '10', '15', '20', '30', '50'] },
  { label: 'Rejestracja nowych uczestników', def: 'Otwarta', opts: ['Otwarta', 'Zamknięta'] },
  { label: 'Pole danych uczestnika (puste = wyłączone)', def: 'Imię i nazwisko lub nr indeksu' },
  { label: 'Arkusz quizu do importu (link lub ID)', def: '' }
];

function sh_(n) { return SpreadsheetApp.getActive().getSheetByName(n); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function nkey_(n) { return String(n).trim().toLowerCase().replace(/\s+/g, ' '); }
function clean_(s, n) { return String(s === undefined || s === null ? '' : s).replace(/\s+/g, ' ').trim().slice(0, n); }
function text_(s, n) { return String(s === undefined || s === null ? '' : s).replace(/\r/g, '').trim().slice(0, n); }
function hash_(s) { var h = 5381; s = String(s); for (var i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0; return h.toString(36); }
function withLock_(fn) { var l = LockService.getScriptLock(); l.waitLock(10000); try { return fn(); } finally { l.releaseLock(); } }
function newId_() { return 'k' + Date.now().toString(36).slice(-5) + Math.random().toString(36).slice(2, 6); }

// ---------- daty (tekst rrrr-mm-dd w strefie skryptu) ----------
function today_() { return Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd'); }
function day_(v) {
  if (v instanceof Date) return Utilities.formatDate(v, Session.getScriptTimeZone(), 'yyyy-MM-dd');
  var s = String(v || '').replace(/^'/, ''); return /^\d{4}-\d{2}-\d{2}/.test(s) ? s.slice(0, 10) : '';
}
function addDays_(ymd, n) {
  var p = ymd.split('-').map(Number), d = new Date(Date.UTC(p[0], p[1] - 1, p[2] + n));
  return d.toISOString().slice(0, 10);
}

// ---------- arkusz ----------
function ensure_() {
  if (sh_(SET) && sh_(CARDS) && sh_(USERS) && sh_(PROG) && sh_(GROUPS)) { ensureUserCols_(); return; }
  withLock_(function () {
    var ss = SpreadsheetApp.getActive(), s;
    if (!sh_(SET)) {
      s = ss.insertSheet(SET);
      s.getRange(1, 1, 1, 2).setValues(qsecRows_([['Ustawienie', 'Wartość']]));
      s.getRange(2, 1, SETDEF.length, 2).setValues(qsecRows_(SETDEF.map(function (o) { return [o.label, o.def]; })));
      s.setFrozenRows(1);
    }
    if (!sh_(CARDS)) {
      s = ss.insertSheet(CARDS); s.getRange(1, 1, 1, CHEAD.length).setValues(qsecRows_([CHEAD])); s.setFrozenRows(1);
      var rows = starter_(); s.getRange(2, 1, rows.length, CHEAD.length).setValues(qsecRows_(rows));
    }
    if (!sh_(USERS)) { s = ss.insertSheet(USERS); s.getRange(1, 1, 1, UHEAD.length).setValues(qsecRows_([UHEAD])); s.setFrozenRows(1); }
    if (!sh_(GROUPS)) { s = ss.insertSheet(GROUPS); s.getRange(1, 1, 2, GHEAD.length).setValues(qsecRows_([GHEAD, ['Moja grupa', newCode_(), '', 'TAK']])); s.setFrozenRows(1); }
    if (!sh_(PROG)) { s = ss.insertSheet(PROG); s.getRange(1, 1, 1, PHEAD.length).setValues(qsecRows_([PHEAD])); s.setFrozenRows(1); }
  });
}

// Arkusze sprzed wprowadzenia grup dostają kolumny Grupa i Aktywny
function ensureUserCols_() {
  var s = sh_(USERS); if (String(s.getRange(1, 7).getValue()) === UHEAD[6]) return;
  s.getRange(1, 7, 1, 2).setValues(qsecRows_([[UHEAD[6], UHEAD[7]]]));
}
// Kod zaproszenia: 6 znaków bez mylących liter i cyfr (0/O, 1/I/L)
function newCode_() { var a = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789', o = ''; for (var i = 0; i < 6; i++) o += a.charAt(Math.floor(Math.random() * a.length)); return o; }
function ckey_(s) { return String(s || '').toUpperCase().replace(/[^A-Z0-9]/g, ''); }
function groups_() {
  var s = sh_(GROUPS), last = s.getLastRow(), out = [];
  if (last < 2) return out;
  s.getRange(2, 1, last - 1, GHEAD.length).getValues().forEach(function (r, i) {
    var name = clean_(r[0], 40); if (!name) return;
    var decks = String(r[2] || '').split(/[;\n]/).map(function (x) { return clean_(x, 60); }).filter(String);
    out.push({ row: i + 2, name: name, code: ckey_(r[1]), decks: decks, on: String(r[3]).toUpperCase() !== 'NIE' });
  });
  return out;
}
// Talie widoczne dla uczestnika: null = wszystkie (konto bez grupy, np. prowadzącego)
function allowed_(u, gs) {
  if (!u.group) return null;
  var g = (gs || groups_()).filter(function (x) { return nkey_(x.name) === nkey_(u.group); })[0];
  if (!g) return [];
  return g.decks.length ? g.decks : null;
}
function canSee_(al, deck) { return al === null || al.some(function (x) { return nkey_(x) === nkey_(deck); }); }

function cfg_() {
  ensure_();
  var s = sh_(SET), last = Math.max(2, s.getLastRow()), c = {};
  s.getRange(2, 1, last - 1, 2).getValues().forEach(function (r) { if (r[0] !== '') c[String(r[0]).trim()] = r[1]; });
  function v(l) { for (var i = 0; i < SETDEF.length; i++) if (SETDEF[i].label === l) return c.hasOwnProperty(l) && c[l] !== '' ? c[l] : SETDEF[i].def; return ''; }
  var iv = String(v('Odstępy powtórek w dniach (pudełka 1–5)')).split(/[,;\s]+/).map(Number).filter(function (x) { return x > 0; });
  while (iv.length < 5) iv.push(iv.length ? iv[iv.length - 1] * 2 : 1);
  var src = String(c['Arkusz quizu do importu (link lub ID)'] || '').trim(), m = src.match(/\/d\/([\w-]+)/);
  return {
    raw: c,
    title: String(v('Nazwa')),
    pin: String(c['PIN prowadzącego'] === undefined ? '' : c['PIN prowadzącego']).trim(),
    palette: String(v('Paleta kolorów')),
    ivals: iv.slice(0, 5).map(function (x) { return Math.min(365, Math.round(x)); }),
    newMax: Math.max(1, Math.min(200, Number(v('Nowe karty w jednej sesji')) || 20)),
    reg: String(v('Rejestracja nowych uczestników')) !== 'Zamknięta',
    idLabel: c.hasOwnProperty('Pole danych uczestnika (puste = wyłączone)') ? clean_(c['Pole danych uczestnika (puste = wyłączone)'], 60) : SETDEF[6].def,
    quizId: m ? m[1] : src
  };
}

// Karty leżą w zakładce „Karty” i (od v2.3) w zakładkach przedmiotów „Karty – …”. Przedmiot to część nazwy talii
// przed „ / ”, np. „Analiza matematyczna 3 / W8”. Talie bez przedmiotu zostają w zakładce „Karty”.
var CPRE = /^Karty\s*[–-]\s*\S/;
function isCardSheet_(n) { return n === CARDS || CPRE.test(String(n)); }
function cardSheets_() {
  ensure_();
  return [sh_(CARDS)].concat(SpreadsheetApp.getActive().getSheets().filter(function (s) { return CPRE.test(s.getName()); }));
}
function subj_(deck) { var d = String(deck || ''), i = d.indexOf(' / '); return i > 0 ? d.slice(0, i).trim() : ''; }
// Wszystkie wiersze kart z nagłówkiem, ze wszystkich zakładek kart po kolei (publikacja i skrót zmian).
function cardRows_() {
  var out = [CHEAD];
  cardSheets_().forEach(function (s) { qzRows_(s.getName()).slice(1).forEach(function (r) { out.push(r.slice(0, CHEAD.length)); }); });
  return out;
}
// Karty: [{row, sheet, deck, f, b, h, on, id}]. Brakujące identyfikatory są nadawane i zapisywane w arkuszu,
// dzięki czemu poprawienie treści karty nie kasuje postępów.
function cards_() {
  var out = [];
  cardSheets_().forEach(function (s) {
    var last = s.getLastRow(), mine = [], miss = false;
    if (last < 2) return;
    s.getRange(2, 1, last - 1, CHEAD.length).getValues().forEach(function (r, i) {
      var deck = clean_(r[0], 60), f = text_(r[1], 1500);
      if (!deck || !f) return;
      if (!String(r[5]).trim()) miss = true;
      mine.push({ row: i + 2, sheet: s.getName(), deck: deck, f: f, b: text_(r[2], 2500), h: text_(r[3], 500), on: String(r[4]).toUpperCase() !== 'NIE', id: String(r[5]).trim() });
    });
    if (miss) withLock_(function () {
      var col = s.getRange(2, 6, last - 1, 1).getValues();
      mine.forEach(function (c) { if (!c.id) { c.id = String(col[c.row - 2][0]).trim() || newId_(); col[c.row - 2][0] = c.id; } });
      s.getRange(2, 6, last - 1, 1).setValues(qsecRows_(col));
    });
    out = out.concat(mine);
  });
  return out;
}
// Zakładka dla kart przedmiotu: ta, w której już są jego karty, inaczej nowa „Karty – przedmiot”.
function cardSheetFor_(deck, where) {
  var sb = subj_(deck);
  if (!sb) return CARDS;
  if (where && where[sb]) return where[sb];
  var n = ('Karty – ' + sb).replace(/[\[\]*?:\/\\]/g, ' ').slice(0, 95).trim();
  if (where) where[sb] = n;
  return n;
}
function subjWhere_() {
  var w = {};
  cardSheets_().forEach(function (s) {
    if (s.getName() === CARDS || s.getLastRow() < 2) return;
    s.getRange(2, 1, s.getLastRow() - 1, 1).getValues().forEach(function (r) { var sb = subj_(r[0]); if (sb && !w[sb]) w[sb] = s.getName(); });
  });
  return w;
}
// Dopisuje wiersze kart na koniec zakładek ich przedmiotów (zakładkę zakłada w razie potrzeby).
function appendCards_(rows) {
  var w = subjWhere_(), by = {};
  rows.forEach(function (r) { var n = cardSheetFor_(r[0], w); (by[n] = by[n] || []).push(r); });
  Object.keys(by).forEach(function (n) {
    var s = sh_(n);
    if (!s) { s = SpreadsheetApp.getActive().insertSheet(n); s.getRange(1, 1, 1, CHEAD.length).setValues(qsecRows_([CHEAD])); s.setFrozenRows(1); }
    s.getRange(Math.max(1, s.getLastRow()) + 1, 1, by[n].length, CHEAD.length).setValues(qsecRows_(by[n]));
  });
}
// Rozkłada pełną listę kart (z nagłówkiem) na zakładki według przedmiotów; zakładki przedmiotów bez kart zostają puste.
function writeCards_(rows) {
  var w = subjWhere_(), by = {};
  by[CARDS] = [];
  cardSheets_().forEach(function (s) { by[s.getName()] = []; });
  rows.slice(1).forEach(function (r) { var n = cardSheetFor_(r[0], w); (by[n] = by[n] || []).push(r); });
  Object.keys(by).forEach(function (n) { qzWrite_(n, [rows[0]].concat(by[n])); });
}
// Jednorazowo (v2.3) i z menu: karty przedmiotów z zakładki „Karty” przechodzą do zakładek „Karty – przedmiot”.
function splitCards_() {
  var mv = qzRows_(CARDS).slice(1).filter(function (r) { return subj_(r[0]); }).length;
  if (mv) writeCards_(cardRows_().filter(function (r, i) { return i === 0 || String(r[0]).trim() || String(r[1]).trim(); }));
  return mv;
}
function decks_(cs) {
  var m = {}, order = [];
  cs.forEach(function (c) { if (!c.on) return; if (!m[c.deck]) { m[c.deck] = { name: c.deck, n: 0 }; order.push(c.deck); } m[c.deck].n++; });
  return order.map(function (k) { return m[k]; });
}

// Postępy: wszystkie wiersze albo tylko jednego uczestnika
function prog_(key) {
  var s = sh_(PROG), last = s.getLastRow(), out = [];
  if (last < 2) return out;
  s.getRange(2, 1, last - 1, PHEAD.length).getValues().forEach(function (r, i) {
    if (!r[0] || (key && String(r[0]) !== key)) return;
    out.push({ row: i + 2, key: String(r[0]), id: String(r[1]), deck: String(r[2]), box: Number(r[3]) || 1, next: day_(r[4]), n: Number(r[5]) || 0, bad: Number(r[6]) || 0, last: r[7], sid: String(r[8] || '') });
  });
  return out;
}

// ---------- uczestnicy ----------
function users_() {
  var s = sh_(USERS), last = s.getLastRow(), out = [];
  if (last < 2) return out;
  s.getRange(2, 1, last - 1, UHEAD.length).getValues().forEach(function (r, i) {
    if (r[0]) out.push({ row: i + 2, key: String(r[0]), name: String(r[1]), ph: String(r[2]), created: r[3], last: r[4], uid: String(r[5] || ''),
      group: clean_(r[6], 40), on: String(r[7]).toUpperCase() !== 'NIE' });
  });
  return out;
}
// Logowanie pseudonimem i PIN-em (4–8 cyfr). create=1 zakłada konto przy pierwszym wejściu,
// ale tylko z ważnym kodem zaproszenia aktywnej grupy. Zwraca też listę dozwolonych talii (al).
function auth_(d, c, create) {
  var name = clean_(d.name, 24), key = nkey_(name), pin = String(d.pin || '').trim();
  if (name.length < 2) return { error: 'Pseudonim musi mieć co najmniej 2 znaki.' };
  if (!/^\d{4,8}$/.test(pin)) return { error: 'PIN to od 4 do 8 cyfr.' };
  var cache = CacheService.getScriptCache(), fk = 'fail_' + hash_(key), fails = Number(cache.get(fk) || 0);
  if (fails >= 8) return { error: 'Zbyt wiele błędnych PIN-ów dla tego pseudonimu. Spróbuj za 10 minut.' };
  var ph = hash_(key + '|' + pin + '|qf'), u = users_().filter(function (x) { return x.key === key; })[0];
  if (u) {
    if (u.ph !== ph) { cache.put(fk, String(fails + 1), 600); return { error: 'Ten pseudonim jest zajęty albo PIN jest błędny.' }; }
    return access_(u, { key: key, name: u.name, row: u.row });
  }
  if (!create) return { error: 'Nie ma takiego uczestnika. Zaloguj się ponownie.' };
  if (!c.reg) return { error: 'Rejestracja nowych uczestników jest zamknięta. Zapytaj prowadzącego.' };
  var code = ckey_(d.code), ck = 'code_fail', cf = Number(cache.get(ck) || 0);
  if (!code) return { error: 'Nowe konto wymaga kodu zaproszenia od prowadzącego.', needCode: 1 };
  if (cf >= 20) return { error: 'Zbyt wiele błędnych kodów. Spróbuj za 10 minut.', needCode: 1 };
  var g = groups_().filter(function (x) { return x.on && x.code && x.code === code; })[0];
  if (!g) { cache.put(ck, String(cf + 1), 600); return { error: 'Nieprawidłowy albo nieaktywny kod zaproszenia.', needCode: 1 }; }
  return withLock_(function () {
    var again = users_().filter(function (x) { return x.key === key; })[0];
    if (again) return again.ph === ph ? access_(again, { key: key, name: again.name, row: again.row }) : { error: 'Ten pseudonim jest zajęty albo PIN jest błędny.' };
    sh_(USERS).appendRow(qsecRow_([key, name, ph, new Date(), new Date(), clean_(d.uid, 80), g.name, 'TAK']));
    return { key: key, name: name, row: sh_(USERS).getLastRow(), created: 1, al: g.decks.length ? g.decks : null };
  });
}

// Podsumowanie talii dla uczestnika: liczba kart, do powtórki dziś, nowe, opanowane, rozkład pudełek
// Blokada uczestnika lub grupy działa od następnego zapytania (także w trwającej sesji)
function access_(u, out) {
  if (!u.on) return { error: 'Dostęp do fiszek został wyłączony. Skontaktuj się z prowadzącym.' };
  if (u.group) {
    var gs = groups_(), g = gs.filter(function (x) { return nkey_(x.name) === nkey_(u.group); })[0];
    if (!g || !g.on) return { error: 'Twoja grupa nie ma już dostępu do fiszek. Skontaktuj się z prowadzącym.' };
    out.al = allowed_(u, gs);
  } else out.al = null;
  return out;
}

function summary_(deck, cs, pm, today) {
  var o = { name: deck.name, n: 0, due: 0, fresh: 0, known: 0, boxes: [0, 0, 0, 0, 0], next: '' };
  cs.forEach(function (c) {
    if (!c.on || c.deck !== deck.name) return;
    o.n++;
    var p = pm[c.id];
    if (!p) { o.fresh++; return; }
    o.boxes[Math.min(5, Math.max(1, p.box)) - 1]++;
    if (p.box >= 4) o.known++;
    if (!p.next || p.next <= today) o.due++; else if (!o.next || p.next < o.next) o.next = p.next;
  });
  return o;
}
function pmap_(rows) { var m = {}; rows.forEach(function (p) { m[p.id] = p; }); return m; }

function login_(d, c) {
  var u = auth_(d, c, !!d.create); if (u.error) return { ok: 0, error: u.error, needCode: u.needCode || 0 };
  var cs = cards_(), pm = pmap_(prog_(u.key)), today = today_();
  return { ok: 1, name: u.name, created: u.created || 0, today: today, decks: decks_(cs).filter(function (dk) { return canSee_(u.al, dk.name); }).map(function (dk) { return summary_(dk, cs, pm, today); }) };
}

function load_(d, c) {
  var u = auth_(d, c, false); if (u.error) return { ok: 0, error: u.error, relogin: 1 };
  if (!canSee_(u.al, d.deck)) return { ok: 0, error: 'Ta talia nie jest dostępna dla Twojej grupy.' };
  var pm = pmap_(prog_(u.key)), today = today_();
  var cards = cards_().filter(function (x) { return x.on && x.deck === d.deck; }).map(function (x) {
    var p = pm[x.id]; return { id: x.id, f: x.f, b: x.b, h: x.h, box: p ? p.box : 0, next: p ? p.next : '', bad: p ? p.bad : 0 };
  });
  if (!cards.length) return { ok: 0, error: 'Ta talia jest pusta albo została wyłączona.' };
  return { ok: 1, deck: d.deck, today: today, ivals: c.ivals, newMax: c.newMax, cards: cards };
}

// Leitner: wiem → pudełko wyżej, nie wiem → pudełko 1, prawie → to samo pudełko i powtórka jutro.
// Nauka dowolna (poza terminem): tylko „nie wiem” cofa kartę do pudełka 1; „wiem” i „prawie” nie zmieniają
// pudełka ani terminu, żeby powtórki tuż po nauce nie zawyżały opanowania. Nowa karta trafia do pudełka 1.
function leitner_(box, r, ivals, today, free, next) {
  if (free && r !== 'bad') return box > 0 ? { box: box, next: next || today } : { box: 1, next: addDays_(today, ivals[0]) };
  var nb = r === 'ok' ? Math.min(5, Math.max(1, box) + 1) : (r === 'bad' ? 1 : Math.max(1, box));
  return { box: nb, next: addDays_(today, r === 'almost' ? 1 : ivals[nb - 1]) };
}

// Zapis odpowiedzi: items [{id, r: ok|almost|bad, sid, free: 1 w nauce dowolnej}]. Jedna karta w jednej sesji liczy się raz,
// więc ponowne wysłanie tej samej paczki po zerwanym połączeniu niczego nie psuje.
function sync_(d, c) {
  var u = auth_(d, c, false); if (u.error) return { ok: 0, error: u.error, relogin: 1 };
  var items = (d.items || []).slice(0, 200), deckOf = {};
  cards_().forEach(function (x) { if (canSee_(u.al, x.deck)) deckOf[x.id] = x.deck; });
  return withLock_(function () {
    var s = sh_(PROG), pm = pmap_(prog_(u.key)), today = today_(), now = new Date(), add = [], saved = 0;
    items.forEach(function (it) {
      var id = String(it.id || ''), r = it.r === 'ok' || it.r === 'bad' ? it.r : 'almost', sid = String(it.sid || '').slice(0, 40);
      if (!deckOf[id]) return;
      var p = pm[id];
      if (p && sid && p.sid === sid) return;
      var nx = leitner_(p ? p.box : 0, r, c.ivals, today, !!it.free, p ? p.next : '');
      if (p) {
        p.box = nx.box; p.next = nx.next; p.n++; if (r === 'bad') p.bad++; p.sid = sid;
        s.getRange(p.row, 4, 1, 6).setValues(qsecRows_([[p.box, p.next, p.n, p.bad, now, sid]]));
      } else {
        p = { id: id, box: nx.box, next: nx.next, n: 1, bad: r === 'bad' ? 1 : 0, sid: sid };
        pm[id] = p; add.push([u.key, id, deckOf[id], p.box, p.next, 1, p.bad, now, sid]);
      }
      saved++;
    });
    if (add.length) s.getRange(s.getLastRow() + 1, 1, add.length, PHEAD.length).setValues(qsecRows_(add));
    if (saved) sh_(USERS).getRange(u.row, 5).setValue(qsecCell_(now));
    return { ok: 1, saved: saved };
  });
}

// ---------- prowadzący ----------
function pinOk_(d, c) {
  var cache = CacheService.getScriptCache(), fails = Number(cache.get('pin_fail') || 0);
  if (fails >= 10) return { ok: 0, error: 'Zbyt wiele błędnych PIN-ów. Spróbuj ponownie za 10 minut.' };
  if (!c.pin) return { ok: 0, error: 'Nie ustawiono PIN-u prowadzącego (arkusz, karta Sterowanie).' };
  if (String(d.pin || '').trim() !== c.pin) { cache.put('pin_fail', String(fails + 1), 600); return { ok: 0, error: 'pin' }; }
  return null;
}

// Statystyki talii: wiersz na uczestnika i lista kart od najtrudniejszej
function stats_(deck) {
  var cs = cards_().filter(function (x) { return x.on && x.deck === deck; }), ids = {}, today = today_();
  cs.forEach(function (x) { ids[x.id] = x; });
  var by = {}, card = {};
  prog_().forEach(function (p) {
    if (!ids[p.id]) return;
    var b = by[p.key] || (by[p.key] = { seen: 0, known: 0, due: 0, n: 0, bad: 0, boxes: [0, 0, 0, 0, 0], last: null });
    b.seen++; b.n += p.n; b.bad += p.bad; b.boxes[Math.min(5, Math.max(1, p.box)) - 1]++;
    if (p.box >= 4) b.known++;
    if (!p.next || p.next <= today) b.due++;
    if (p.last instanceof Date && (!b.last || p.last > b.last)) b.last = p.last;
    var k = card[p.id] || (card[p.id] = { n: 0, bad: 0, users: 0, box1: 0, boxSum: 0 });
    k.n += p.n; k.bad += p.bad; k.users++; k.boxSum += p.box; if (p.box === 1) k.box1++;
  });
  var gs = groups_();
  var people = users_().filter(function (u) { return canSee_(allowed_(u, gs), deck) || by[u.key]; }).map(function (u) {
    var b = by[u.key] || { seen: 0, known: 0, due: 0, n: 0, bad: 0, boxes: [0, 0, 0, 0, 0], last: null };
    return { name: u.name, uid: u.uid, group: u.group, on: u.on, total: cs.length, seen: b.seen, known: b.known, due: b.due, fresh: cs.length - b.seen, answers: b.n,
      acc: b.n ? Math.round(100 * (b.n - b.bad) / b.n) : null, boxes: b.boxes, last: b.last ? Utilities.formatDate(b.last, Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm') : '' };
  }).sort(function (a, b) { return b.known - a.known || b.seen - a.seen || (a.name < b.name ? -1 : 1); });
  var hard = cs.map(function (x) {
    var k = card[x.id] || { n: 0, bad: 0, users: 0, box1: 0, boxSum: 0 };
    return { id: x.id, f: x.f, b: x.b, answers: k.n, err: k.n ? Math.round(100 * k.bad / k.n) : null, users: k.users, box1: k.box1, avgBox: k.users ? Math.round(10 * k.boxSum / k.users) / 10 : null };
  }).sort(function (a, b) { return (b.err === null ? -1 : b.err) - (a.err === null ? -1 : a.err) || b.box1 - a.box1; });
  return { deck: deck, cards: cs.length, people: people, hard: hard };
}

function admin_(d, c) {
  var bad = pinOk_(d, c); if (bad) return bad;
  var op = d.op;
  if (op === 'load') {
    var cs = cards_();
    return { ok: 1, title: c.title, palette: c.palette, decks: decks_(cs), users: users_().length, quiz: !!c.quizId };
  }
  if (op === 'stats') return { ok: 1, stats: stats_(String(d.deck || '')) };
  if (op === 'quizcats') return quizCats_(c);
  if (op === 'import') return withLock_(function () { return importQuiz_(c, d); });
  if (op === 'access') return access2_();
  if (op === 'uset' || op === 'gadd' || op === 'gset') {
    var r = withLock_(function () { return op === 'uset' ? uSet_(d) : (op === 'gadd' ? gAdd_(d) : gSet_(d)); });
    if (!r.ok) return r;
    var out = access2_(); out.msg = r.msg; return out;
  }
  return { ok: 0, error: 'Nieznana operacja' };
}

// ---------- dostęp: grupy i uczestnicy (panel prowadzącego) ----------
function access2_() {
  var gs = groups_(), us = users_(), n = {};
  us.forEach(function (u) { var k = nkey_(u.group); n[k] = (n[k] || 0) + 1; });
  return { ok: 1, decks: decks_(cards_()).map(function (d) { return d.name; }),
    groups: gs.map(function (g) { return { name: g.name, code: g.code, decks: g.decks, on: g.on, users: n[nkey_(g.name)] || 0 }; }),
    users: us.map(function (u) { return { key: u.key, name: u.name, uid: u.uid, group: u.group, on: u.on,
      last: u.last instanceof Date ? Utilities.formatDate(u.last, Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm') : String(u.last || '') }; }) };
}
function uSet_(d) {
  var u = users_().filter(function (x) { return x.key === String(d.key); })[0];
  if (!u) return { ok: 0, error: 'Nie ma takiego uczestnika.' };
  var s = sh_(USERS);
  if (d.hasOwnProperty('group')) {
    var g = clean_(d.group, 40);
    if (g && !groups_().some(function (x) { return nkey_(x.name) === nkey_(g); })) return { ok: 0, error: 'Nie ma takiej grupy.' };
    s.getRange(u.row, 7).setValue(qsecCell_(g));
  }
  if (d.hasOwnProperty('on')) s.getRange(u.row, 8).setValue(qsecCell_(d.on ? 'TAK' : 'NIE'));
  return { ok: 1, msg: 'Zapisano: ' + u.name + '.' };
}
function gDecks_(v) { return (v || []).map(function (x) { return clean_(x, 60); }).filter(String).join('; '); }
function gAdd_(d) {
  var name = clean_(d.name, 40);
  if (!name) return { ok: 0, error: 'Podaj nazwę grupy.' };
  if (groups_().some(function (x) { return nkey_(x.name) === nkey_(name); })) return { ok: 0, error: 'Grupa o tej nazwie już istnieje.' };
  sh_(GROUPS).appendRow(qsecRow_([name, newCode_(), gDecks_(d.decks), 'TAK']));
  return { ok: 1, msg: 'Dodano grupę ' + name + '.' };
}
function gSet_(d) {
  var g = groups_().filter(function (x) { return nkey_(x.name) === nkey_(d.name); })[0];
  if (!g) return { ok: 0, error: 'Nie ma takiej grupy.' };
  var s = sh_(GROUPS);
  if (d.newCode) s.getRange(g.row, 2).setValue(qsecCell_(newCode_()));
  if (d.hasOwnProperty('decks')) s.getRange(g.row, 3).setValue(qsecCell_(gDecks_(d.decks)));
  if (d.hasOwnProperty('on')) s.getRange(g.row, 4).setValue(qsecCell_(d.on ? 'TAK' : 'NIE'));
  return { ok: 1, msg: d.newCode ? 'Nowy kod grupy ' + g.name + ' (stary przestał działać).' : 'Zapisano grupę ' + g.name + '.' };
}

// ---------- import z quizu (karta Pytania, tylko odczyt) ----------
// Kolumny Pytania: A Kategoria, B Pytanie, C–F odpowiedzi A–D, G Poprawna, H Aktywne, …, L Rodzaj odpowiedzi,
// M Wyjaśnienie, N Wartość poprawna (Liczba), O Tolerancja (Liczba)
function quizRows_(c) {
  if (!c.quizId) throw new Error('Wpisz link lub ID arkusza quizu w karcie Sterowanie („Arkusz quizu do importu”).');
  var s = SpreadsheetApp.openById(c.quizId).getSheetByName('Pytania');
  if (!s) throw new Error('W arkuszu quizu nie ma karty Pytania.');
  var last = s.getLastRow(); if (last < 2) return [];
  return s.getRange(2, 1, last - 1, 15).getValues().filter(function (r) { return String(r[1]).trim(); });
}
function quizCats_(c) {
  var m = {}, order = [];
  quizRows_(c).forEach(function (r) { var k = clean_(r[0], 60) || 'Bez kategorii'; if (!m[k]) { m[k] = 0; order.push(k); } m[k]++; });
  return { ok: 1, cats: order.map(function (k) { return { name: k, n: m[k] }; }) };
}
function quizBack_(r) {
  var kind = String(r[11] || '').toLowerCase(), a;
  if (kind.indexOf('liczb') >= 0) { var tol = String(r[14]).trim(); a = String(r[13]).trim() + (tol && Number(String(tol).replace(',', '.')) ? ' (± ' + tol + ')' : ''); }
  else {
    var k = 'ABCD'.indexOf(String(r[6]).trim().toUpperCase()), tf = kind.indexOf('prawda') >= 0;
    a = tf ? (k === 1 ? String(r[3] || 'Fałsz') : String(r[2] || 'Prawda')) : (k >= 0 ? String(r[2 + k]) : '');
  }
  var ex = text_(r[12], 1500);
  return text_(a, 800) + (ex ? '\n\n' + ex : '');
}
function importQuiz_(c, d) {
  var cat = String(d.cat || 'Wszystkie'), deck = clean_(d.deck, 60), onlyOn = d.onlyActive !== false;
  var have = {}, add = [], skip = 0;
  cards_().forEach(function (x) { have[nkey_(x.deck) + '|' + nkey_(x.f)] = 1; });
  quizRows_(c).forEach(function (r) {
    var rc = clean_(r[0], 60) || 'Bez kategorii';
    if (cat !== 'Wszystkie' && rc !== cat) return;
    if (onlyOn && String(r[7]).toUpperCase() !== 'TAK') return;
    var dk = deck || rc, f = text_(r[1], 1500), b = quizBack_(r);
    if (!b) return;
    if (have[nkey_(dk) + '|' + nkey_(f)]) { skip++; return; }
    have[nkey_(dk) + '|' + nkey_(f)] = 1;
    add.push([dk, f, b, '', 'TAK', newId_()]);
  });
  if (add.length) appendCards_(add);
  return { ok: 1, added: add.length, skipped: skip };
}

// ---------- wejście HTTP ----------
function doGet(e) {
  if (qzMoved_()) return json_(qzGone_());
  var p = e.parameter || {}, a = p.action || '', c = cfg_();
  if (a === 'config') return json_({ ok: 1, title: c.title, palette: c.palette, idLabel: c.idLabel, reg: c.reg });
  return json_({ ok: 0, error: 'unknown action' });
}
function doPost(e) {
  if (qzMoved_()) return json_(qzGone_());
  var qg = qsecGate_(e); if (qg) return json_(qg);
  return doPostApp_(e);
}
function doPostApp_(e) {
  try {
    var d = JSON.parse(e.postData.contents), c = cfg_();
    if (d.type === 'login') return json_(login_(d, c));
    if (d.type === 'load') return json_(load_(d, c));
    if (d.type === 'sync') return json_(sync_(d, c));
    if (d.type === 'admin') return json_(admin_(d, c));
  } catch (err) { return json_({ ok: 0, error: String(err && err.message || err) }); }
  return json_({ ok: 0, error: 'unknown type' });
}

// ---------- menu arkusza ----------
function onOpen() {
  qzMenu_(SpreadsheetApp.getUi().createMenu('Q Fiszki')
    .addItem('Przygotuj arkusz i ustaw PIN…', 'setup')
    .addItem('Odśwież kartę Statystyki', 'writeStats')
    .addSeparator()
    .addItem('Kopia zapasowa: zrób teraz', 'backupNowUi')
    .addItem('Kopia zapasowa: włącz co tydzień', 'backupOn')
    .addItem('Kopia zapasowa: wyłącz', 'backupOff')
    ).addToUi();
}
function setup() {
  ensure_();
  var ui = SpreadsheetApp.getUi(), r = ui.prompt('PIN prowadzącego (potrzebny do panelu postępów i importu):');
  if (r.getSelectedButton() !== ui.Button.OK || !clean_(r.getResponseText(), 20)) return;
  var s = sh_(SET), rows = s.getRange(2, 1, Math.max(1, s.getLastRow() - 1), 1).getValues(), at = -1;
  rows.forEach(function (x, i) { if (String(x[0]).trim() === 'PIN prowadzącego') at = i + 2; });
  if (at < 0) s.appendRow(qsecRow_(['PIN prowadzącego', clean_(r.getResponseText(), 20)])); else s.getRange(at, 2).setValue(qsecCell_(clean_(r.getResponseText(), 20)));
  cards_();
  if (qzMoved_()) { try { quozPublish_(); } catch (e) { qzP_().setProperty('QUOZ_BRUD', '1'); } }
  ui.alert('Gotowe. Arkusz ma karty Sterowanie, Karty, Uczestnicy i Postępy, PIN jest zapisany.');
}
// Karta Statystyki: tabela uczestnik × talia (do wydruku lub dalszej analizy w arkuszu)
function writeStats() {
  var ss = SpreadsheetApp.getActive(), s = sh_(STATS) || ss.insertSheet(STATS), out = [['Talia', 'Pseudonim', 'Dane uczestnika', 'Kart w talii', 'Widziane', 'Opanowane (pudełko 4–5)', 'Do powtórki', 'Nowe (niewidziane)', 'Skuteczność %', 'Ostatnia nauka']];
  decks_(cards_()).forEach(function (dk) {
    stats_(dk.name).people.forEach(function (p) { out.push([dk.name, p.name, p.uid, p.total, p.seen, p.known, p.due, p.fresh, p.acc === null ? '' : p.acc, p.last]); });
  });
  s.getRange(1, 1, Math.max(s.getLastRow(), 1), 10).clearContent();
  s.getRange(1, 1, out.length, 10).setValues(qsecRows_(out)); s.setFrozenRows(1);
}

// Talia startowa: pokazuje zapis wzorów ($…$ w treści, $$…$$ jako wzór wyświetlany)
function starter_() {
  var D = 'Przykład: RR2';
  return [
    [D, 'Rozwiązanie ogólne równania $y\'\' + \\omega^2 y = 0$', '$y(t) = C_1\\cos\\omega t + C_2\\sin\\omega t$', 'Równanie charakterystyczne: $\\lambda^2+\\omega^2=0$', 'TAK', ''],
    [D, 'Układ $x\' = Ax$, para wartości własnych $\\lambda = \\alpha \\pm i\\beta$, wektor własny $v = a + ib$. Postać rozwiązań rzeczywistych?', '$$x(t) = e^{\\alpha t}\\big(C_1(a\\cos\\beta t - b\\sin\\beta t) + C_2(a\\sin\\beta t + b\\cos\\beta t)\\big)$$', 'Część rzeczywista i urojona $e^{\\lambda t}v$', 'TAK', ''],
    [D, 'Kiedy punkt równowagi układu $x\' = Ax$ ($\\det A \\neq 0$) jest asymptotycznie stabilny?', 'Gdy wszystkie wartości własne mają ujemne części rzeczywiste: $\\operatorname{Re}\\lambda_i < 0$.', '', 'TAK', ''],
    [D, 'Ślad i wyznacznik: kiedy punkt równowagi układu 2×2 jest siodłem?', '$\\det A < 0$', 'Wartości własne rzeczywiste przeciwnych znaków', 'TAK', ''],
    [D, 'Wrońskian dwóch rozwiązań $y_1, y_2$ równania $y\'\' + p(t)y\' + q(t)y = 0$', '$$W(t) = W(t_0)\\exp\\Big(-\\int_{t_0}^{t} p(s)\\,ds\\Big)$$ (wzór Abela–Liouville\'a)', '', 'TAK', '']
  ];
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

// ===== QUOZ: Q Fiszki w bazie Supabase (od v2.0) =====
// Po przeniesieniu (menu „QUOZ: przenieś dane do bazy”) Q Fiszki działa na serwerze QUOZ (supabase/functions/qfiszki).
// Ustawienia redaguje się w arkuszu (Sterowanie publikuje się samo w ciągu minuty). Karty można redagować w arkuszu
// albo w panelu (zakładka „Talie”, od v2.1): po zmianie w panelu raport zastępuje kartę Karty wersją z bazy, o ile
// w arkuszu nie czekają niewysłane zmiany; wtedy najpierw idzie publikacja, a serwer zachowuje karty zmienione w panelu.
// Grupy i dostęp uczestników zmienia się w panelu, a karty Grupy, Uczestnicy i Postępy wracają z bazy co 5 minut.
// Token QFISZKI_TOKEN leży we właściwościach skryptu i w sekretach Supabase; nie trafia do repozytorium.
// Gdy okna arkusza nie działają (np. kilka kont Google w przeglądarce), w edytorze uruchom quozPolaczZEdytora,
// a potem quozPrzeniesZEdytora; wynik i token pokazuje „Dziennik wykonywania”.
var QZ = { url: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qfiszki', secret: 'QFISZKI_TOKEN', name: 'Q Fiszki', edit: ['Sterowanie', 'Karty'], report: ['Grupy', 'Uczestnicy', 'Postępy'] };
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
    '\n\nUstawienia redagujesz w arkuszu (zmiany trafiają do aplikacji w ciągu minuty). Karty redagujesz w arkuszu albo w panelu (zakładka „Talie”). Grupy i dostęp uczestników zmieniasz w panelu; karty Grupy, Uczestnicy i Postępy wracają tu co 5 minut.';
}
function quozPrzeniesZEdytora() { Logger.log(quozImportCore_()); }
function quozImport() {
  var ui = SpreadsheetApp.getUi();
  if (qzMoved_()) { ui.alert(QZ.name + ' jest już w bazie (od ' + qzMoved_() + ').'); return; }
  if (ui.alert('Przenieść ' + QZ.name + ' do bazy QUOZ?', 'Przenoszą się ustawienia, PIN, karty, grupy, uczestnicy (z PIN-ami w postaci skrótów) i postępy. Potem stary adres przestaje przyjmować zapisy.', ui.ButtonSet.OK_CANCEL) !== ui.Button.OK) return;
  try { ui.alert(quozImportCore_()); } catch (e) { ui.alert('Przeniesienie nie powiodło się: ' + e.message); }
}
function quozTriggers_() {
  ScriptApp.getProjectTriggers().forEach(function (t) { if (['quozTick', 'quozEdited'].indexOf(t.getHandlerFunction()) >= 0) ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('quozEdited').forSpreadsheet(SpreadsheetApp.getActive()).onEdit().create();
  ScriptApp.newTrigger('quozTick').timeBased().everyMinutes(1).create();
}
function quozEdited(e) {
  try { var n = e && e.range ? e.range.getSheet().getName() : ''; if (QZ.edit.indexOf(n) >= 0 || isCardSheet_(n)) qzP_().setProperty('QUOZ_BRUD', '1'); } catch (x) {}
}
// Co minutę: zmiany z arkusza (gdy były), co 5 minut raport z bazy. Zmiany wykrywa zdarzenie edycji albo (od v2.2)
// porównanie skrótu kart Sterowanie i Karty z ostatnią publikacją, bo wklejanie przez skrypt lub API nie wywołuje onEdit.
function qzHash_() { cards_(); return hash_(JSON.stringify(cardRows_().map(function (r) { return r.map(qzCell_); })) + '|' + JSON.stringify(qzSter_())); }
function qzDirty_() { return !!qzP_().getProperty('QUOZ_BRUD') || qzP_().getProperty('QZ_HASH') !== qzHash_(); }
function quozTick() {
  var P = qzP_(); if (!qzMoved_()) return;
  if (!P.getProperty('QZ_PODZIAL')) { try { splitCards_(); P.setProperty('QZ_PODZIAL', '1'); } catch (e) { console.error(e); } }
  if (qzDirty_()) { P.deleteProperty('QUOZ_BRUD'); try { quozPublish_(); } catch (e) { P.setProperty('QUOZ_BRUD', '1'); console.error(e); } }
  if (new Date().getMinutes() % 5 === 0) { try { quozReport_(); } catch (e) { console.error(e); } }
}
// Publikacja: zmienione wiersze karty Sterowanie (względem ostatniej publikacji) oraz cała karta Karty.
function quozPublish_() {
  var P = qzP_(), cur = qzSter_(), snap = JSON.parse(P.getProperty('QZ_STER') || '{}'), diff = {};
  Object.keys(cur).forEach(function (k) { if (String(cur[k]) !== String(snap[k])) diff[k] = cur[k]; });
  var h = qzHash_(), o = { cfg: diff }; qzPubExtra_(o);
  var d = qzCall_('publish', o);
  P.setProperty('QZ_STER', JSON.stringify(cur)); P.setProperty('QZ_HASH', h);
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
  var P = qzP_(), clean = !qzDirty_(), d = qzCall_('report', qzReportArgs_({ since: P.getProperty('QZ_AT') || '' }));
  if (d.same) return -1;
  var n = 0;
  QZ.report.forEach(function (name) { if (d.sheets[name]) { qzWrite_(name, d.sheets[name]); n += d.sheets[name].length - 1; } });
  qzReportExtra_(d, clean);
  var snap = JSON.parse(P.getProperty('QZ_STER') || '{}'), cur = qzSter_(), s = sh_(SET), str = function (v) { return v === undefined || v === null ? '' : String(v); };
  Object.keys(d.panel || {}).forEach(function (k) {
    if (str(cur[k]) !== str(snap[k]) || str(cur[k]) === str(d.panel[k])) return;
    var rows = s.getRange(2, 1, Math.max(1, s.getLastRow() - 1), 1).getValues(), at = -1;
    rows.forEach(function (x, i) { if (String(x[0]).trim() === k) at = i + 2; });
    if (at < 0) s.appendRow(qsecRow_([k, d.panel[k]])); else s.getRange(at, 2).setValue(qsecCell_(d.panel[k]));
    snap[k] = d.panel[k];
  });
  P.setProperty('QZ_STER', JSON.stringify(snap)); P.setProperty('QZ_AT', d.at);
  if (clean) P.setProperty('QZ_HASH', qzHash_());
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
function quozRozdzielUi() {
  var n = splitCards_(); qzP_().setProperty('QZ_PODZIAL', '1');
  SpreadsheetApp.getUi().alert(n ? 'Przeniesiono ' + n + ' kart do zakładek „Karty – przedmiot”.' : 'Zakładka Karty nie ma kart z przedmiotem (talia „Przedmiot / część”).');
}
function qzMenu_(m) {
  m.addSeparator();
  if (!qzMoved_()) return m.addItem('QUOZ: połącz z bazą', 'quozPolacz').addItem('QUOZ: przenieś dane do bazy', 'quozImport');
  return m.addItem('QUOZ: wyślij zmiany z arkusza teraz', 'quozPublishUi').addItem('QUOZ: pobierz raport z bazy teraz', 'quozReportUi')
    .addItem('QUOZ: rozdziel karty na zakładki przedmiotów', 'quozRozdzielUi');
}
function qzPayload_() { cards_(); return { karty: cardRows_(), grupy: qzRows_(GROUPS), uczestnicy: qzRows_(USERS), postepy: qzRows_(PROG) }; }
function qzSummary_(d) { return 'Karty: ' + d.count.k + ', grupy: ' + d.count.g + ', uczestnicy: ' + d.count.u + ', wiersze postępów: ' + d.count.p + '.'; }
function qzPubExtra_(o) { cards_(); o.karty = cardRows_(); o.ksince = qzP_().getProperty('QZ_KAT') || ''; }
function qzReportArgs_(o) { o.ksince = qzP_().getProperty('QZ_KAT') || ''; return o; }
// Karty zmienione w panelu: przy pełnej wersji (kfull) raport zastępuje kartę Karty, chyba że w arkuszu czekają
// niewysłane zmiany. Wtedy tylko dopisuje nowe karty, a pełna wersja przyjdzie z następnym raportem.
function qzReportExtra_(d, clean) {
  if (!d.karty) return;
  if (d.kfull && clean) { writeCards_(d.karty); qzP_().setProperty('QZ_KAT', d.kat); return; }
  var have = {}, add = [];
  cardRows_().slice(1).forEach(function (r) { have[String(r[5]).trim()] = 1; });
  d.karty.slice(1).forEach(function (r) { if (!have[r[5]]) add.push(r); });
  if (add.length) appendCards_(add);
  if (!d.kfull) qzP_().setProperty('QZ_KAT', d.kat);
}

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
