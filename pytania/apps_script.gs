// Q Pytania: pytania z sali z głosowaniem (w stylu Slido) z rodziny Q. Osobny serwer Apps Script i osobny
// arkusz (np. „Q Pytania – zajęcia”), żeby wdrożenia i limity nie dotykały quizu.
// Karty arkusza: Sterowanie, Sesje, Pytania. Źródłem prawdy jest arkusz (każde pytanie to wiersz, gotowy
// do analizy), a CacheService trzyma złożony stan sesji do szybkiego odczytu przy odpytywaniu.

var SET = 'Sterowanie', SES = 'Sesje', QS = 'Pytania';
var SHEAD = ['Kod', 'Nazwa', 'Utworzona', 'Przyjmuje pytania', 'Moderacja', 'Podpisy', 'Wyróżnione (Id)', 'Zakończona'];
var QHEAD = ['Czas', 'Sesja', 'Id', 'Pytanie', 'Podpis', 'Status', 'Głosy', 'Autor (skrót urządzenia)', 'Głosujący (skróty urządzeń)'];
var ST = { pub: 'Opublikowane', pend: 'Do akceptacji', ans: 'Odpowiedziane', hid: 'Ukryte', del: 'Wycofane' };
var PALS = ['Morska', 'Jasna', 'Grafit i limonka', 'Bordo i złoto', 'Zielony las', 'Fiolet', 'Granat i czerwień'];
var MAXQ = 250, MAXOWN = 15, CTTL = 21600;
var SETDEF = [
  { label: 'Nazwa', def: 'Q Pytania' },
  { label: 'PIN prowadzącego', def: '', hidden: true },
  { label: 'Paleta kolorów', def: 'Morska', opts: PALS },
  { label: 'Maksymalna długość pytania (znaki)', def: 300 },
  { label: 'Odstęp między pytaniami jednej osoby (s)', def: 20 },
  { label: 'Nowe sesje: moderacja', def: 'Nie', opts: ['Tak', 'Nie'] },
  { label: 'Nowe sesje: podpisy', def: 'Nie', opts: ['Tak', 'Nie'] }
];

function sh_(n) { return SpreadsheetApp.getActive().getSheetByName(n); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function clean_(s, n) { return String(s === undefined || s === null ? '' : s).replace(/[ \t ]+/g, ' ').replace(/\s*\n\s*/g, '\n').replace(/\n{3,}/g, '\n\n').trim().slice(0, n); }
function one_(s, n) { return String(s === undefined || s === null ? '' : s).replace(/\s+/g, ' ').trim().slice(0, n); }
function hash_(s) { var h = 5381; s = String(s); for (var i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0; return h.toString(36); }
// Skrót urządzenia: zapisany w arkuszu zamiast tokenu, więc z arkusza nie da się odtworzyć tożsamości
function who_(tok) { return hash_('qp|' + tok) + hash_(tok + '|qp'); }
function yes_(v) { return String(v).trim().toUpperCase() === 'TAK'; }
function tn_(b) { return b ? 'TAK' : 'NIE'; }
function withLock_(fn) { var l = LockService.getScriptLock(); l.waitLock(15000); try { return fn(); } finally { l.releaseLock(); } }
function code_(c) { return String(c || '').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 6); }

// ---------- arkusz ----------
function ensure_() {
  if (sh_(SET) && sh_(SES) && sh_(QS)) return;
  withLock_(function () {
    var ss = SpreadsheetApp.getActive(), s;
    if (!sh_(SET)) {
      s = ss.insertSheet(SET);
      s.getRange(1, 1, 1, 2).setValues(qsecRows_([['Ustawienie', 'Wartość']]));
      s.getRange(2, 1, SETDEF.length, 2).setValues(qsecRows_(SETDEF.map(function (o) { return [o.label, o.def]; })));
      s.setFrozenRows(1);
    }
    if (!sh_(SES)) { s = ss.insertSheet(SES); s.getRange(1, 1, 1, SHEAD.length).setValues(qsecRows_([SHEAD])); s.setFrozenRows(1); }
    if (!sh_(QS)) { s = ss.insertSheet(QS); s.getRange(1, 1, 1, QHEAD.length).setValues(qsecRows_([QHEAD])); s.setFrozenRows(1); }
  });
}
function cfg_() {
  ensure_();
  var s = sh_(SET), last = Math.max(2, s.getLastRow()), c = {};
  s.getRange(2, 1, last - 1, 2).getValues().forEach(function (r) { if (r[0] !== '') c[String(r[0]).trim()] = r[1]; });
  function v(l) { for (var i = 0; i < SETDEF.length; i++) if (SETDEF[i].label === l) return c.hasOwnProperty(l) && c[l] !== '' ? c[l] : SETDEF[i].def; return ''; }
  return {
    title: String(v('Nazwa')),
    pin: String(c['PIN prowadzącego'] === undefined ? '' : c['PIN prowadzącego']).trim(),
    palette: String(v('Paleta kolorów')),
    maxLen: Math.max(60, Math.min(1000, Number(v('Maksymalna długość pytania (znaki)')) || 300)),
    gap: Math.max(0, Math.min(600, Number(v('Odstęp między pytaniami jednej osoby (s)')) || 0)),
    mod: String(v('Nowe sesje: moderacja')) === 'Tak',
    sig: String(v('Nowe sesje: podpisy')) === 'Tak'
  };
}

// ---------- sesje ----------
// Stan sesji: {code,name,created,open,mod,sig,hl,ended,row,n,ver, qs:[{id,r,t,txt,sig,st,a,vs:[]}]}
function stFromSheet_(v) { for (var k in ST) if (ST[k] === String(v).trim()) return k; return 'pub'; }
function build_(code) {
  ensure_();
  var s = sh_(SES), last = s.getLastRow(), S = null;
  if (last >= 2) s.getRange(2, 1, last - 1, SHEAD.length).getValues().forEach(function (r, i) {
    if (code_(r[0]) === code) S = { code: code, name: one_(r[1], 80), created: r[2] instanceof Date ? r[2].getTime() : Date.now(), open: yes_(r[3]), mod: yes_(r[4]), sig: yes_(r[5]), hl: String(r[6] || ''), ended: yes_(r[7]), row: i + 2 };
  });
  if (!S) return null;
  S.qs = []; S.n = 0; S.ver = Date.now();
  var q = sh_(QS), ql = q.getLastRow();
  if (ql >= 2) q.getRange(2, 1, ql - 1, QHEAD.length).getValues().forEach(function (r, i) {
    if (code_(r[1]) !== code) return;
    var id = String(r[2]), num = Number(id.split('-')[1]) || 0;
    S.n = Math.max(S.n, num);
    S.qs.push({ id: id, r: i + 2, t: r[0] instanceof Date ? r[0].getTime() : 0, txt: String(r[3]), sig: String(r[4] || ''), st: stFromSheet_(r[5]), a: String(r[7] || ''), vs: String(r[8] || '').split(',').filter(String) });
  });
  return S;
}
function load_(code) {
  code = code_(code); if (!code) return null;
  var v = CacheService.getScriptCache().get('s_' + code);
  if (v) return JSON.parse(v);
  var S = build_(code); if (S) cache_(S);
  return S;
}
function cache_(S) {
  try { CacheService.getScriptCache().put('s_' + S.code, JSON.stringify(S), CTTL); }
  catch (e) { CacheService.getScriptCache().remove('s_' + S.code); }   // za duży stan: odczyt z arkusza
}
function touch_(S) { S.ver = Math.max(Date.now(), (S.ver || 0) + 1); cache_(S); }
function writeS_(S) {
  var sh = sh_(SES);
  if (code_(sh.getRange(S.row, 1).getValue()) !== S.code) {   // wiersze przesunięte (np. po usunięciu innej sesji): szukamy po kodzie
    var last = sh.getLastRow(), col = last >= 2 ? sh.getRange(2, 1, last - 1, 1).getValues() : [];
    S.row = 0; col.forEach(function (r, i) { if (code_(r[0]) === S.code) S.row = i + 2; });
    if (!S.row) S.row = last + 1;
  }
  sh.getRange(S.row, 1, 1, SHEAD.length).setValues(qsecRows_([[S.code, S.name, new Date(S.created), tn_(S.open), tn_(S.mod), tn_(S.sig), S.hl || '', tn_(S.ended)]]));
}
function qrow_(q, code) { return [new Date(q.t), code, q.id, q.txt, q.sig, ST[q.st], q.vs.length, q.a, q.vs.join(',')]; }
// Zapis wiersza pytania; jeśli ktoś przestawił wiersze w arkuszu, wiersz jest odszukiwany po Id
function writeQ_(S, q) {
  var s = sh_(QS);
  if (String(s.getRange(q.r, 3).getValue()) !== q.id) {
    var last = s.getLastRow(), ids = last >= 2 ? s.getRange(2, 3, last - 1, 1).getValues() : [];
    q.r = 0; ids.forEach(function (x, i) { if (String(x[0]) === q.id) q.r = i + 2; });
    if (!q.r) { s.appendRow(qsecRow_(qrow_(q, S.code))); q.r = s.getLastRow(); return; }
  }
  s.getRange(q.r, 1, 1, QHEAD.length).setValues(qsecRows_([qrow_(q, S.code)]));
}
function findQ_(S, id) { for (var i = 0; i < S.qs.length; i++) if (S.qs[i].id === id) return S.qs[i]; return null; }
function newCode_() {
  var A = 'ABCDEFGHJKLMNPRSTUVWXYZ', have = {}, s = sh_(SES), last = s.getLastRow();
  if (last >= 2) s.getRange(2, 1, last - 1, 1).getValues().forEach(function (r) { have[code_(r[0])] = 1; });
  for (var t = 0; t < 80; t++) { var c = ''; for (var i = 0; i < 4; i++) c += A.charAt(Math.floor(Math.random() * A.length)); if (!have[c]) return c; }
  throw new Error('Nie udało się wylosować kodu sesji.');
}

// ---------- widoki ----------
function qpub_(q, me) { return { id: q.id, txt: q.txt, sig: q.sig, v: q.vs.length, ans: q.st === 'ans' ? 1 : 0, t: q.t, mine: me && q.vs.indexOf(me) >= 0 ? 1 : 0, own: me && q.a === me ? 1 : 0 }; }
function pub_(S, c, tok) {
  var me = tok ? who_(tok) : '', hl = S.hl ? findQ_(S, S.hl) : null;
  return {
    ok: 1, code: S.code, name: S.name, title: c.title, palette: c.palette, open: S.open ? 1 : 0, mod: S.mod ? 1 : 0, sig: S.sig ? 1 : 0, maxLen: c.maxLen,
    ver: S.ver, now: Date.now(),
    hl: hl && (hl.st === 'pub' || hl.st === 'ans') ? qpub_(hl, me) : null,
    qs: S.qs.filter(function (q) { return q.st === 'pub' || q.st === 'ans'; }).map(function (q) { return qpub_(q, me); }),
    pend: me ? S.qs.filter(function (q) { return q.st === 'pend' && q.a === me; }).map(function (q) { return { id: q.id, txt: q.txt }; }) : []
  };
}
function host_view_(S, c) {
  var people = {};
  S.qs.forEach(function (q) { if (q.a) people[q.a] = 1; q.vs.forEach(function (v) { people[v] = 1; }); });
  var o = pub_(S, c, '');
  o.ended = S.ended ? 1 : 0;
  o.all = S.qs.filter(function (q) { return q.st !== 'del'; }).map(function (q) { var x = qpub_(q, ''); x.st = q.st; return x; });
  o.hl = S.hl && findQ_(S, S.hl) ? qpub_(findQ_(S, S.hl), '') : null;
  o.people = Object.keys(people).length;
  o.authors = Object.keys(S.qs.reduce(function (m, q) { if (q.a && q.st !== 'del') m[q.a] = 1; return m; }, {})).length;
  return o;
}

// ---------- HTTP ----------
function doGet(e) {
  if (qzMoved_()) return json_(qzGone_());
  var p = e.parameter || {}, a = p.action || '', c = cfg_();
  if (a === 'config') return json_({ ok: 1, title: c.title, palette: c.palette });
  if (a === 'state') {
    var S = load_(p.s);
    if (!S) return json_({ ok: 0, error: 'nosession', title: c.title, palette: c.palette });
    if (S.ended) return json_({ ok: 0, error: 'ended', name: S.name, title: c.title, palette: c.palette });
    if (p.v && String(p.v) === String(S.ver) && p.tok) return json_({ ok: 1, same: 1, ver: S.ver });
    return json_(pub_(S, c, String(p.tok || '')));
  }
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
    if (d.type === 'ask') return json_(ask_(d, c));
    if (d.type === 'vote') return json_(vote_(d, c));
    if (d.type === 'withdraw') return json_(withdraw_(d, c));
    if (d.type === 'host') return json_(host_(d, c));
  } catch (err) { return json_({ ok: 0, error: String(err && err.message || err) }); }
  return json_({ ok: 0, error: 'unknown type' });
}

function live_(d) {
  var S = load_(d.s);
  if (!S) return { err: { ok: 0, error: 'nosession' } };
  if (S.ended) return { err: { ok: 0, error: 'ended' } };
  return { S: S };
}

function ask_(d, c) {
  var tok = String(d.tok || '').slice(0, 64), txt = clean_(d.txt, c.maxLen), cid = String(d.cid || '').slice(0, 40);
  if (!tok) return { ok: 0, error: 'Brak identyfikatora urządzenia. Odśwież stronę.' };
  if (txt.length < 3) return { ok: 0, error: 'Wpisz treść pytania.' };
  var cache = CacheService.getScriptCache();
  return withLock_(function () {
    var L = live_(d); if (L.err) return L.err; var S = L.S, me = who_(tok);
    if (cid && cache.get('cid_' + cid)) { var o0 = pub_(S, c, tok); o0.dup = 1; return o0; }   // ponowienie po zerwanym połączeniu
    if (!S.open) return { ok: 0, closed: 1, error: 'Prowadzący wstrzymał przyjmowanie pytań. Nadal możesz głosować.' };
    if (S.qs.length >= MAXQ) return { ok: 0, error: 'Osiągnięto limit pytań w tej sesji.' };
    var own = S.qs.filter(function (q) { return q.a === me && q.st !== 'del'; });
    if (own.length >= MAXOWN) return { ok: 0, error: 'Zadano już ' + MAXOWN + ' pytań z tego urządzenia.' };
    var low = txt.toLowerCase();
    if (S.qs.some(function (q) { return q.st !== 'del' && q.st !== 'hid' && q.txt.toLowerCase() === low; })) return { ok: 0, error: 'Takie pytanie już jest na liście. Zagłosuj na nie.' };
    var lastT = own.reduce(function (m, q) { return Math.max(m, q.t); }, 0), wait = Math.ceil(c.gap - (Date.now() - lastT) / 1000);
    if (wait > 0) return { ok: 0, error: 'Kolejne pytanie możesz wysłać za ' + wait + ' s.' };
    S.n = (S.n || S.qs.length) + 1;
    var q = { id: S.code + '-' + S.n, r: 0, t: Date.now(), txt: txt, sig: S.sig ? one_(d.sig, 30) : '', st: S.mod ? 'pend' : 'pub', a: me, vs: [] };
    var sh = sh_(QS); sh.appendRow(qsecRow_(qrow_(q, S.code))); q.r = sh.getLastRow();
    S.qs.push(q); touch_(S);
    if (cid) cache.put('cid_' + cid, '1', 3600);
    var o = pub_(S, c, tok); o.sent = q.st; return o;
  });
}

function vote_(d, c) {
  var tok = String(d.tok || '').slice(0, 64); if (!tok) return { ok: 0, error: 'Brak identyfikatora urządzenia.' };
  return withLock_(function () {
    var L = live_(d); if (L.err) return L.err; var S = L.S, me = who_(tok), q = findQ_(S, String(d.id || ''));
    if (!q || q.st !== 'pub') return { ok: 0, late: 1, error: q && q.st === 'ans' ? 'Na to pytanie już odpowiedziano.' : 'Tego pytania nie ma już na liście.' };
    if (q.a === me) return { ok: 0, error: 'Nie można głosować na własne pytanie.' };
    var k = q.vs.indexOf(me), on = d.on === undefined ? k < 0 : !!d.on;
    if (on && k < 0) q.vs.push(me); else if (!on && k >= 0) q.vs.splice(k, 1); else return pub_(S, c, tok);
    writeQ_(S, q); touch_(S);
    return pub_(S, c, tok);
  });
}

function withdraw_(d, c) {
  var tok = String(d.tok || '').slice(0, 64);
  return withLock_(function () {
    var L = live_(d); if (L.err) return L.err; var S = L.S, q = findQ_(S, String(d.id || ''));
    if (!q || q.a !== who_(tok)) return { ok: 0, error: 'Nie znaleziono twojego pytania.' };
    if (q.st !== 'pub' && q.st !== 'pend') return { ok: 0, error: 'Tego pytania nie można już wycofać.' };
    q.st = 'del'; if (S.hl === q.id) { S.hl = ''; writeS_(S); }
    writeQ_(S, q); touch_(S);
    return pub_(S, c, tok);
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
function list_(c) {
  ensure_();
  var s = sh_(SES), last = s.getLastRow(), out = [], cnt = {}, q = sh_(QS), ql = q.getLastRow();
  if (ql >= 2) q.getRange(2, 2, ql - 1, 5).getValues().forEach(function (r) { var k = code_(r[0]); if (String(r[4]) === ST.del) return; cnt[k] = (cnt[k] || 0) + 1; });
  if (last >= 2) s.getRange(2, 1, last - 1, SHEAD.length).getValues().forEach(function (r) {
    var k = code_(r[0]); if (!k) return;
    out.push({ code: k, name: one_(r[1], 80), created: r[2] instanceof Date ? r[2].getTime() : 0, open: yes_(r[3]) ? 1 : 0, ended: yes_(r[7]) ? 1 : 0, n: cnt[k] || 0 });
  });
  out.reverse();
  return { ok: 1, title: c.title, palette: c.palette, sessions: out.slice(0, 60), mod: c.mod ? 1 : 0, sig: c.sig ? 1 : 0 };
}
function host_(d, c) {
  var bad = pinOk_(d, c); if (bad) return bad;
  var cmd = d.cmd;
  if (cmd === 'check') return { ok: 1 };
  if (cmd === 'list') return list_(c);
  if (cmd === 'create') return withLock_(function () {
    ensure_();
    var code = newCode_(), name = one_(d.name, 80) || ('Sesja ' + Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm'));
    var S = { code: code, name: name, created: Date.now(), open: true, mod: d.mod === undefined ? c.mod : !!d.mod, sig: d.sig === undefined ? c.sig : !!d.sig, hl: '', ended: false, n: 0, qs: [] };
    S.row = sh_(SES).getLastRow() + 1; writeS_(S); touch_(S);
    return host_view_(S, c);
  });
  if (cmd === 'delete') return withLock_(function () { return del_(d, c); });
  if (cmd === 'export') return d.to === 'sheet' ? exportSheet_(d, c) : { ok: 1, sessions: exportData_(d.s) };
  if (cmd === 'state') {
    var S0 = load_(d.s); if (!S0) return { ok: 0, error: 'nosession' };
    return host_view_(S0, c);
  }
  return withLock_(function () {
    var S = load_(d.s); if (!S) return { ok: 0, error: 'nosession' };
    if (cmd === 'set') {
      if (d.open !== undefined) S.open = !!d.open;
      if (d.mod !== undefined) S.mod = !!d.mod;
      if (d.sig !== undefined) S.sig = !!d.sig;
      if (d.name !== undefined && one_(d.name, 80)) S.name = one_(d.name, 80);
      writeS_(S);
    } else if (cmd === 'q') {
      var q = findQ_(S, String(d.id || '')); if (!q || q.st === 'del') return { ok: 0, error: 'Pytanie zostało wycofane przez autora.' };
      var a = d.act, sdirty = false;
      if (a === 'hl') { S.hl = S.hl === q.id ? '' : q.id; if (q.st === 'pend' || q.st === 'hid') q.st = 'pub'; sdirty = true; }
      else if (a === 'ans') { q.st = q.st === 'ans' ? 'pub' : 'ans'; if (q.st === 'ans' && S.hl === q.id) { S.hl = ''; sdirty = true; } }
      else if (a === 'approve') q.st = 'pub';
      else if (a === 'hide') { q.st = 'hid'; if (S.hl === q.id) { S.hl = ''; sdirty = true; } }
      else if (a === 'show') q.st = 'pub';
      else return { ok: 0, error: 'Nieznana operacja' };
      writeQ_(S, q); if (sdirty) writeS_(S);
    } else if (cmd === 'approveall') {
      S.qs.forEach(function (q) { if (q.st === 'pend') { q.st = 'pub'; writeQ_(S, q); } });
    } else if (cmd === 'end') { S.ended = true; S.open = false; S.hl = ''; writeS_(S); }
    else if (cmd === 'reopen') { S.ended = false; S.open = true; writeS_(S); }
    else return { ok: 0, error: 'Nieznane polecenie' };
    touch_(S);
    return host_view_(S, c);
  });
}

// ---------- eksport: dane sesji (jednej albo wszystkich: s = '*') ----------
function exportData_(code) {
  ensure_();
  var all = code === '*', want = code_(code), ses = [], by = {}, s = sh_(SES), last = s.getLastRow(), q = sh_(QS), ql = q.getLastRow();
  if (last >= 2) s.getRange(2, 1, last - 1, SHEAD.length).getValues().forEach(function (r) {
    var k = code_(r[0]); if (!k || (!all && k !== want)) return;
    by[k] = { code: k, name: one_(r[1], 80), created: r[2] instanceof Date ? r[2].getTime() : 0, ended: yes_(r[7]) ? 1 : 0, qs: [] }; ses.push(by[k]);
  });
  if (ql >= 2) q.getRange(2, 1, ql - 1, QHEAD.length).getValues().forEach(function (r) {
    var x = by[code_(r[1])]; if (!x || String(r[5]) === ST.del) return;
    x.qs.push({ id: String(r[2]), t: r[0] instanceof Date ? r[0].getTime() : 0, txt: String(r[3]).replace(/^'/, ''), sig: String(r[4] || ''), st: String(r[5]), v: Number(r[6]) || 0 });
  });
  ses.forEach(function (x) { x.qs.sort(function (a, b) { return b.v - a.v || a.t - b.t; }); });
  return ses.sort(function (a, b) { return b.created - a.created; });
}
function exportSheet_(d, c) {
  var ses = exportData_(d.s); if (!ses.length) return { ok: 0, error: 'Nie znaleziono sesji.' };
  var tz = Session.getScriptTimeZone(), f = function (t) { return t ? new Date(t) : ''; };
  var title = 'QUOZ Pytania – ' + (ses.length === 1 ? ses[0].name : 'wszystkie sesje (' + Utilities.formatDate(new Date(), tz, 'yyyy-MM-dd') + ')');
  var ss = SpreadsheetApp.create(title), a = [['Sesja', 'Kod', 'Data sesji', 'Pytanie', 'Głosy', 'Status', 'Podpis', 'Czas']], b = [['Sesja', 'Kod', 'Data', 'Pytania', 'Odpowiedziane', 'Ukryte', 'Głosy']];
  ses.forEach(function (x) {
    x.qs.forEach(function (q) { a.push([x.name, x.code, f(x.created), q.txt, q.v, q.st, q.sig, f(q.t)]); });
    b.push([x.name, x.code, f(x.created), x.qs.length, x.qs.filter(function (q) { return q.st === ST.ans; }).length, x.qs.filter(function (q) { return q.st === ST.hid; }).length, x.qs.reduce(function (m, q) { return m + q.v; }, 0)]);
  });
  var s1 = ss.getSheets()[0]; s1.setName('Pytania'); s1.getRange(1, 1, a.length, a[0].length).setValues(qsecRows_(a)); s1.setFrozenRows(1);
  var s2 = ss.insertSheet('Sesje'); s2.getRange(1, 1, b.length, b[0].length).setValues(qsecRows_(b)); s2.setFrozenRows(1);
  try { s1.setColumnWidth(4, 520); } catch (e) {}
  try { var ps = DriveApp.getFileById(SpreadsheetApp.getActive().getId()).getParents(); if (ps.hasNext()) DriveApp.getFileById(ss.getId()).moveTo(ps.next()); } catch (e) {}
  return { ok: 1, url: ss.getUrl(), xlsx: 'https://docs.google.com/spreadsheets/d/' + ss.getId() + '/export?format=xlsx', title: title };
}

// Usunięcie zakończonej sesji: wiersz w karcie Sesje i wszystkie jej pytania (nieodwracalne)
function del_(d, c) {
  var code = code_(d.s), S = build_(code);
  if (!S) return { ok: 0, error: 'nosession' };
  if (!S.ended) return { ok: 0, error: 'Usunąć można tylko zakończoną sesję.' };
  var q = sh_(QS), ql = q.getLastRow(), rows = [];
  if (ql >= 2) q.getRange(2, 2, ql - 1, 1).getValues().forEach(function (r, i) { if (code_(r[0]) === code) rows.push(i + 2); });
  for (var k = rows.length - 1; k >= 0; k--) q.deleteRow(rows[k]);   // od dołu, żeby numery wierszy się nie przesuwały
  sh_(SES).deleteRow(S.row);
  CacheService.getScriptCache().remove('s_' + code);
  var out = list_(c); out.deleted = code; out.n = rows.length; return out;
}

// ---------- menu arkusza ----------
function onOpen() {
  qzMenu_(SpreadsheetApp.getUi().createMenu('Q Pytania')
    .addItem('Przygotuj arkusz i ustaw PIN…', 'setup')
    .addItem('Odśwież kartę Podsumowanie', 'summary')
    .addItem('Wczytaj ponownie zmiany z arkusza', 'reloadAll')
    .addSeparator()
    .addItem('Kopia zapasowa: zrób teraz', 'backupNowUi')
    .addItem('Kopia zapasowa: włącz co tydzień', 'backupOn')
    .addItem('Kopia zapasowa: wyłącz', 'backupOff')
    ).addToUi();
}
function setup() {
  ensure_();
  var ui = SpreadsheetApp.getUi(), r = ui.prompt('PIN prowadzącego (cyfry lub litery; potrzebny do tworzenia sesji i moderacji):');
  if (r.getSelectedButton() !== ui.Button.OK || !one_(r.getResponseText(), 20)) return;
  var pin = one_(r.getResponseText(), 20), s = sh_(SET), rows = s.getRange(2, 1, Math.max(1, s.getLastRow() - 1), 1).getValues(), at = -1;
  rows.forEach(function (x, i) { if (String(x[0]).trim() === 'PIN prowadzącego') at = i + 2; });
  if (at < 0) s.appendRow(qsecRow_(['PIN prowadzącego', pin])); else s.getRange(at, 2).setValue(qsecCell_(pin));
  if (qzMoved_()) { try { quozPublish_(); } catch (e) { qzP_().setProperty('QUOZ_BRUD', '1'); } }
  ui.alert('Gotowe. Arkusz ma karty Sterowanie, Sesje i Pytania, PIN jest zapisany.');
}
// Ręczne zmiany w kartach Sesje i Pytania trafiają do aplikacji po wyczyszczeniu pamięci podręcznej
function reloadAll() {
  var s = sh_(SES), last = s ? s.getLastRow() : 0;
  if (last >= 2) CacheService.getScriptCache().removeAll(s.getRange(2, 1, last - 1, 1).getValues().map(function (r) { return 's_' + code_(r[0]); }));
  SpreadsheetApp.getUi().alert('Aplikacja wczyta stan sesji ponownie z arkusza.');
}
// Podsumowanie: sesja, liczba pytań, odpowiedzianych, głosów, autorów i pięć najwyżej ocenionych pytań
function summary() {
  ensure_();
  var ses = sh_(SES), q = sh_(QS), sl = ses.getLastRow(), ql = q.getLastRow(), by = {};
  if (ql >= 2) q.getRange(2, 1, ql - 1, QHEAD.length).getValues().forEach(function (r) {
    var k = code_(r[1]); if (!k || String(r[5]) === ST.del) return;
    var b = by[k] || (by[k] = { n: 0, ans: 0, votes: 0, auth: {}, qs: [] });
    b.n++; if (String(r[5]) === ST.ans) b.ans++; b.votes += Number(r[6]) || 0; if (r[7]) b.auth[r[7]] = 1;
    if (String(r[5]) !== ST.hid) b.qs.push([Number(r[6]) || 0, String(r[3])]);
  });
  var out = [['Kod', 'Nazwa', 'Utworzona', 'Pytania', 'Odpowiedziane', 'Głosy', 'Autorzy pytań', 'Najwyżej ocenione pytania (głosy)']];
  if (sl >= 2) ses.getRange(2, 1, sl - 1, 3).getValues().forEach(function (r) {
    var k = code_(r[0]); if (!k) return; var b = by[k] || { n: 0, ans: 0, votes: 0, auth: {}, qs: [] };
    b.qs.sort(function (x, y) { return y[0] - x[0]; });
    out.push([k, r[1], r[2], b.n, b.ans, b.votes, Object.keys(b.auth).length, b.qs.slice(0, 5).map(function (x) { return '(' + x[0] + ') ' + x[1]; }).join('\n')]);
  });
  var s = sh_('Podsumowanie') || SpreadsheetApp.getActive().insertSheet('Podsumowanie');
  s.clear(); s.getRange(1, 1, out.length, out[0].length).setValues(qsecRows_(out)); s.setFrozenRows(1);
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

// ===== QUOZ: Q Pytania w bazie Supabase (od v2.0) =====
// Po przeniesieniu (menu „QUOZ: przenieś dane do bazy”) Q Pytania działa na serwerze QUOZ (supabase/functions/qpytania).
// Ustawienia redaguje się nadal w karcie Sterowanie (publikują się same w ciągu minuty); karty Sesje i Pytania
// wracają z bazy co 5 minut, a karta Podsumowanie odświeża się razem z nimi.
// Token QPYTANIA_TOKEN leży we właściwościach skryptu i w sekretach Supabase; nie trafia do repozytorium.
// Gdy okna arkusza nie działają (np. kilka kont Google w przeglądarce), w edytorze uruchom quozPolaczZEdytora,
// a potem quozPrzeniesZEdytora; wynik i token pokazuje „Dziennik wykonywania”.
var QZ = { url: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qpytania', secret: 'QPYTANIA_TOKEN', name: 'Q Pytania', edit: ['Sterowanie'], report: ['Sesje', 'Pytania'] };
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
    '\n\nUstawienia nadal zmieniasz w karcie Sterowanie (trafiają do aplikacji w ciągu minuty). Karty Sesje, Pytania i Podsumowanie wracają tu co 5 minut.';
}
function quozPrzeniesZEdytora() { Logger.log(quozImportCore_()); }
function quozImport() {
  var ui = SpreadsheetApp.getUi();
  if (qzMoved_()) { ui.alert(QZ.name + ' jest już w bazie (od ' + qzMoved_() + ').'); return; }
  if (ui.alert('Przenieść ' + QZ.name + ' do bazy QUOZ?', 'Zrób to, gdy nie trwa żadna sesja. Przenoszą się ustawienia, PIN, sesje i pytania z głosami. Potem stary adres przestaje przyjmować zapisy.', ui.ButtonSet.OK_CANCEL) !== ui.Button.OK) return;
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
function qzPayload_() { ensure_(); return { sesje: qzRows_(SES), pytania: qzRows_(QS) }; }
function qzSummary_(d) { return 'Sesje: ' + d.count.s + ', pytania: ' + d.count.q + '.'; }
function qzPubExtra_(o) {}
function qzReportArgs_(o) { return o; }
function qzReportExtra_(d) { try { summary(); } catch (e) { console.error(e); } }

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
