// Q Test: sprawdzian na telefonie z rodziny QUOZ. Osobny serwer Apps Script i osobny arkusz (np. „Q Test – sprawdziany”).
// Karty arkusza: Sterowanie, Pytania, Uczestnicy, Próby, Odpowiedzi, Wyniki.
// Zasady: telefon nigdy nie dostaje poprawnych odpowiedzi; punkty liczy serwer po zakończeniu. Czas na test to suma
// kolumny Czas wylosowanych pytań, liczona przez serwer od startu; uczestnik swobodnie przechodzi między pytaniami
// i zmienia odpowiedzi (zapis na bieżąco), po terminie test kończy się z zapisanymi odpowiedziami. Jedna próba na numer albumu
// w danym terminie (sesji). Pozycja testu (kolumna Nr) może mieć kilka wersji; każdy uczestnik dostaje losową wersję
// każdej pozycji i (opcjonalnie) losową kolejność odpowiedzi A–D. Telefon zgłasza wyjście z aplikacji (przełączenie
// karty lub programu); liczba wyjść trafia do wyników. Prowadzący (#host, PIN) otwiera i zamyka test, widzi postęp
// i może zezwolić na ponowny start (np. po awarii telefonu).

var SET = 'Sterowanie', QS = 'Pytania', USERS = 'Uczestnicy', ATT = 'Próby', ANS = 'Odpowiedzi', RES = 'Wyniki';
var QHEAD = ['Nr', 'Wersja', 'Rodzaj (A–D / Liczba)', 'Treść', 'A', 'B', 'C', 'D', 'Poprawna (A–D)',
  'Pola liczbowe (etykiety; oddziel średnikiem)', 'Wartości (oddziel średnikiem; ułamek lub liczba)', 'Tolerancja (puste = domyślna)',
  'Punkty', 'Czas (s)', 'Aktywne', 'Źródło'];
var UHEAD = ['Nr albumu', 'Imię i nazwisko', 'Uwagi'];
var AHEAD = ['Sesja', 'Id próby', 'Nr albumu', 'Imię i nazwisko', 'Start', 'Koniec', 'Punkty', 'Maks.', 'Wyjścia z aplikacji', 'Czas poza aplikacją (s)', 'Stan', 'Odpowiedzi', 'Zakończenie'];
var NHEAD = ['Czas', 'Sesja', 'Id próby', 'Nr albumu', 'Imię i nazwisko', 'Pozycja', 'Wiersz pytania', 'Wersja', 'Odpowiedź', 'Punkty', 'Maks.', 'Ostatnia zmiana (s od startu)', 'Wyjścia z aplikacji (razem)'];
var PALS = ['Morska', 'Jasna', 'Grafit i limonka', 'Bordo i złoto', 'Zielony las', 'Fiolet', 'Granat i czerwień'];
var SETDEF = [
  { label: 'Nazwa testu', def: 'Sprawdzian' },
  { label: 'Podtytuł (np. przedmiot, termin)', def: '' },
  { label: 'PIN prowadzącego', def: '' },
  { label: 'Paleta kolorów', def: 'Morska' },
  { label: 'Test otwarty od', def: '' },
  { label: 'Test otwarty do', def: '' },
  { label: 'Kod dostępu (puste = bez kodu)', def: '' },
  { label: 'Lista uczestników', def: 'Dowolna' },
  { label: 'Wynik po zakończeniu', def: 'Pokaż punkty' },
  { label: 'Losowa kolejność odpowiedzi A–D', def: 'Tak' },
  { label: 'Tolerancja domyślna (odpowiedzi liczbowe)', def: '0.0006' },
  { label: 'Sesja (nadaje panel prowadzącego)', def: 's1' },
  { label: 'Kartka z obliczeniami', def: 'Tak' },
  { label: 'Komunikat na koniec', def: '' }
];
var GRACE_MS = 8000;   // zapas na opóźnienie sieci przy ostatniej sekundzie testu
// Wydajność przy dużej grupie (65+ osób): ustawienia i pytania idą z pamięci podręcznej (unieważnianej przy edycji arkusza
// i przy zmianach z panelu), blokada obejmuje tylko stan próby w ScriptProperties. Żądania uczestników w ogóle nie piszą do
// arkusza: start i zakończenie próby zostawiają znacznik W|r|<id> albo W|d|<id>, a karty Próby, Odpowiedzi i Wyniki
// uzupełnia paczkami flushWrites_ (panel prowadzącego co kilka sekund, menu arkusza, a awaryjnie co FLUSH_EVERY_MS
// jedno z żądań uczestników). Paczka ma własną blokadę dokumentu, więc nie wstrzymuje zapisów odpowiedzi.
var CFG_TTL = 30, QS_TTL = 120, RES_EVERY_MS = 45000, FLUSH_EVERY_MS = 90000;
function cache_() { return CacheService.getScriptCache(); }
function cget_(k) { try { var v = cache_().get(k); return v ? JSON.parse(v) : null; } catch (e) { return null; } }
function cput_(k, o, ttl) { try { var v = JSON.stringify(o); if (v.length < 95000) cache_().put(k, v, ttl); } catch (e) {} }
function cdrop_() { try { cache_().removeAll(['cfg', 'qs', 'ens']); } catch (e) {} QMEMO = null; CMEMO = null; }
// Ręczna edycja arkusza (np. poprawka pytania w trakcie testu) od razu unieważnia pamięć podręczną.
function onEdit() { cdrop_(); }

function sh_(n) { return SpreadsheetApp.getActive().getSheetByName(n); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function clean_(s, n) { return String(s === undefined || s === null ? '' : s).replace(/\s+/g, ' ').trim().slice(0, n); }
function akey_(s) { return String(s || '').toUpperCase().replace(/[^A-Z0-9]/g, ''); }        // numer albumu / kod
function withLock_(fn) { var l = LockService.getScriptLock(); l.waitLock(20000); try { return fn(); } finally { l.releaseLock(); } }
function withDocLock_(fn) { var l = LockService.getDocumentLock(); l.waitLock(25000); try { return fn(); } finally { l.releaseLock(); } }
function props_() { return PropertiesService.getScriptProperties(); }
function newId_() { return 't' + Date.now().toString(36).slice(-6) + Math.random().toString(36).slice(2, 6); }
function newCode_() { var a = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789', o = ''; for (var i = 0; i < 4; i++) o += a.charAt(Math.floor(Math.random() * a.length)); return o; }
function toDate_(v) { if (v === '' || v === null || v === undefined) return null; var d = v instanceof Date ? v : new Date(String(v).replace(' ', 'T')); return isNaN(d.getTime()) ? null : d; }
function fmt_(d) { return Utilities.formatDate(d, Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm'); }
function round2_(x) { return Math.round(x * 100) / 100; }

// ---------- ustawienia ----------
function ensure_() {
  if (cache_().get('ens')) return;
  if (sh_(SET) && sh_(QS) && sh_(USERS) && sh_(ATT) && sh_(ANS)) { cache_().put('ens', '1', 600); return; }
  withLock_(function () {
    var ss = SpreadsheetApp.getActive(), s;
    if (!sh_(SET)) {
      s = ss.insertSheet(SET); s.getRange(1, 1, 1, 2).setValues(qsecRows_([['Ustawienie', 'Wartość']]));
      s.getRange(2, 1, SETDEF.length, 2).setValues(qsecRows_(SETDEF.map(function (o) { return [o.label, o.def]; }))); s.setFrozenRows(1);
    }
    if (!sh_(QS)) { s = ss.insertSheet(QS); s.getRange(1, 1, 1, QHEAD.length).setValues(qsecRows_([QHEAD])); s.setFrozenRows(1); }
    if (!sh_(USERS)) { s = ss.insertSheet(USERS); s.getRange(1, 1, 1, UHEAD.length).setValues(qsecRows_([UHEAD])); s.setFrozenRows(1); }
    if (!sh_(ATT)) { s = ss.insertSheet(ATT); s.getRange(1, 1, 1, AHEAD.length).setValues(qsecRows_([AHEAD])); s.setFrozenRows(1); }
    if (!sh_(ANS)) { s = ss.insertSheet(ANS); s.getRange(1, 1, 1, NHEAD.length).setValues(qsecRows_([NHEAD])); s.setFrozenRows(1); }
  });
}
function cfgRaw_() {
  var s = sh_(SET), c = {}, at = {};
  if (!s) return { c: c, at: at };
  s.getRange(2, 1, Math.max(1, s.getLastRow() - 1), 2).getValues().forEach(function (r, i) { var k = String(r[0]).trim(); if (k) { c[k] = r[1]; at[k] = i + 2; } });
  return { c: c, at: at };
}
var CMEMO = null;
function cfg_() {
  if (CMEMO) return CMEMO;
  var c = cget_('cfg'); if (!c) { c = cfgRaw_().c; cput_('cfg', c, CFG_TTL); }
  CMEMO = cfgObj_(c); return CMEMO;
}
function cfgObj_(c) {
  return {
    title: clean_(c['Nazwa testu'] || 'Sprawdzian', 80),
    sub: clean_(c['Podtytuł (np. przedmiot, termin)'], 120),
    pin: String(c['PIN prowadzącego'] === undefined ? '' : c['PIN prowadzącego']).trim(),
    palette: clean_(c['Paleta kolorów'], 40),
    from: toDate_(c['Test otwarty od']),
    to: toDate_(c['Test otwarty do']),
    code: akey_(c['Kod dostępu (puste = bez kodu)']),
    roster: String(c['Lista uczestników'] || '').indexOf('Wymag') === 0,
    showScore: String(c['Wynik po zakończeniu'] || '').indexOf('Nie') !== 0,
    shuffle: String(c['Losowa kolejność odpowiedzi A–D'] || 'Tak') !== 'Nie',
    tol: (function (v) { var x = num_(v); return isFinite(x) && x >= 0 ? x : 0.0006; })(c['Tolerancja domyślna (odpowiedzi liczbowe)']),
    sess: clean_(c['Sesja (nadaje panel prowadzącego)'] || 's1', 40) || 's1',
    paper: String(c['Kartka z obliczeniami'] || 'Tak') !== 'Nie',
    endMsg: clean_(c['Komunikat na koniec'], 400)
  };
}
function setCfg_(label, value) {
  var r = cfgRaw_(), s = sh_(SET);
  if (r.at[label]) s.getRange(r.at[label], 2).setValue(qsecCell_(value)); else s.appendRow(qsecRow_([label, value]));
  cdrop_();
}
function window_(c) {
  var now = Date.now();
  if (c.from && now < c.from.getTime()) return { status: 'before', from: fmt_(c.from) };
  if (c.to && now > c.to.getTime()) return { status: 'after', to: fmt_(c.to) };
  if (!c.from && !c.to) return { status: 'closed' };   // test bez terminu jest zamknięty: otwiera go prowadzący
  return { status: 'open', to: c.to ? fmt_(c.to) : '' };
}

// ---------- pytania ----------
// Liczba: przecinek dziesiętny, spacje i ułamek a/b (także ze znakiem) są akceptowane.
function num_(v) {
  if (typeof v === 'number') return v;
  var s = String(v === undefined || v === null ? '' : v).replace(/\s/g, '').replace(/,/g, '.').replace(/−/g, '-');
  if (s === '') return NaN;
  var m = s.match(/^([+-]?\d*\.?\d+)\/([+-]?\d*\.?\d+)$/);
  if (m) { var b = Number(m[2]); return b === 0 ? NaN : Number(m[1]) / b; }
  return /^[+-]?(\d+\.?\d*|\.\d+)(e[+-]?\d+)?$/i.test(s) ? Number(s) : NaN;
}
function splitList_(v) { return String(v === undefined || v === null ? '' : v).split(';').map(function (x) { return x.trim(); }); }
var QMEMO = null;   // pytania czytane raz na wywołanie serwera
function questions_(c) {
  if (QMEMO) return QMEMO;
  var hit = cget_('qs'); if (hit) { QMEMO = hit; return hit; }
  var s = sh_(QS); if (!s || s.getLastRow() < 2) return [];
  var out = [];
  s.getRange(2, 1, s.getLastRow() - 1, QHEAD.length).getValues().forEach(function (r, k) {
    if (!String(r[3]).trim() || String(r[14]).trim().toUpperCase() === 'NIE') return;
    var n = Number(r[0]); if (!(n > 0)) return;
    var kind = String(r[2]).toLowerCase().indexOf('liczb') >= 0 ? 'num' : 'choice';
    var q = { row: k + 2, n: n, ver: clean_(r[1], 20) || '1', kind: kind, q: String(r[3]).replace(/\r/g, '').trim(),
      pts: num_(r[12]) > 0 ? num_(r[12]) : 1, time: num_(r[13]) > 0 ? Math.round(num_(r[13])) : 60 };
    if (kind === 'num') {
      q.vals = splitList_(r[10]).filter(String).map(num_);
      if (!q.vals.length || q.vals.some(function (x) { return !isFinite(x); })) return;
      var lab = splitList_(r[9]); q.labels = q.vals.map(function (x, i) { return lab[i] || (q.vals.length > 1 ? 'Wynik ' + (i + 1) : 'Wynik'); });
      var t = num_(r[11]); q.tol = isFinite(t) && t >= 0 ? t : c.tol;
    } else {
      q.o = [r[4], r[5], r[6], r[7]].map(function (x) { return String(x).trim(); }).filter(String);
      q.c = 'ABCD'.indexOf(String(r[8]).trim().toUpperCase());
      if (q.o.length < 2 || q.c < 0 || q.c >= q.o.length) return;
    }
    out.push(q);
  });
  QMEMO = out; cput_('qs', out, QS_TTL);
  return out;
}
function positions_(qs) {   // { n: [wersje...] } posortowane po Nr
  var by = {}; qs.forEach(function (q) { (by[q.n] = by[q.n] || []).push(q); });
  return Object.keys(by).map(Number).sort(function (a, b) { return a - b; }).map(function (n) { return by[n]; });
}
function summary_(c) {
  var ps = positions_(questions_(c)), t = 0, p = 0;
  ps.forEach(function (vs) { t += vs[0].time; p += vs[0].pts; });
  return { n: ps.length, time: t, max: round2_(p) };
}
function rng_(seed) { var s = 0, str = String(seed), i; for (i = 0; i < str.length; i++) s = (s * 31 + str.charCodeAt(i)) % 4294967296; return function () { s = (s * 1664525 + 1013904223) % 4294967296; return s / 4294967296; }; }
function shuffled_(n, rnd) { var a = [], i; for (i = 0; i < n; i++) a.push(i); for (i = n - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

// ---------- próby (stan w ScriptProperties, zapis w arkuszu) ----------
function ukey_(sess, alb) { return 'U|' + sess + '|' + alb; }
function getA_(id) { var v = props_().getProperty('A|' + id); return v ? JSON.parse(v) : null; }
function putA_(a) { props_().setProperty('A|' + a.id, JSON.stringify(a)); }
var QROW = null;
function qById_(row) {
  var qs = questions_(cfg_());
  if (!QROW || QROW.src !== qs) { QROW = { src: qs, m: {} }; qs.forEach(function (q) { QROW.m[q.row] = q; }); }
  return QROW.m[row] || null;
}
function roster_() {
  var s = sh_(USERS), m = {}; if (!s || s.getLastRow() < 2) return m;
  s.getRange(2, 1, s.getLastRow() - 1, 2).getValues().forEach(function (r) { var k = akey_(r[0]); if (k) m[k] = clean_(r[1], 60); });
  return m;
}
function attVals_(a) {
  return [a.sess, a.id, a.alb, a.name, new Date(a.start), a.end ? new Date(a.end) : '', round2_(a.pts), a.max, a.lv || 0, Math.round((a.lms || 0) / 1000), a.state,
    a.pos.filter(answered_).length + '/' + a.pos.length, a.why === 'czas' ? 'koniec czasu' : (a.why ? 'przez uczestnika' : '')];
}
function writeAtt_(a) { writeAtts_([a]); }
// Wiele prób naraz: istniejące wiersze (po identyfikatorze) nadpisuje jednym zapisem bloku, nowe dopisuje jednym zapisem.
function writeAtts_(list) {
  if (!list.length) return;
  var s = sh_(ATT), last = s.getLastRow(), at = {}, add = [], upd = {};
  if (last >= 2) s.getRange(2, 2, last - 1, 1).getValues().forEach(function (r, i) { at[String(r[0])] = i + 2; });
  list.forEach(function (a) { var v = attVals_(a); if (at[a.id]) upd[at[a.id]] = v; else { add.push(v); at[a.id] = -1; } });
  var rs = Object.keys(upd).map(Number);
  if (rs.length) {
    var lo = Math.min.apply(null, rs), hi = Math.max.apply(null, rs);
    var blk = s.getRange(lo, 1, hi - lo + 1, AHEAD.length).getValues();
    rs.forEach(function (r) { blk[r - lo] = upd[r]; });
    s.getRange(lo, 1, blk.length, AHEAD.length).setValues(qsecRows_(blk));
  }
  if (add.length) s.getRange(last + 1, 1, add.length, AHEAD.length).setValues(qsecRows_(add));
}
// Termin próby: start + suma czasów wylosowanych pytań (kolumna Czas). Odpowiedzi można zmieniać do terminu.
function deadline_(a) { return a.start + a.total * 1000; }
function leftS_(a) { return Math.max(0, Math.ceil((deadline_(a) - Date.now()) / 1000)); }
// Pytania dla telefonu: bez poprawnych odpowiedzi; odpowiedzi A–D w kolejności tej próby.
function pubAll_(a) {
  return a.pos.map(function (p, i) {
    var q = qById_(p.row);
    if (!q) return { i: i, gone: 1, kind: 'choice', q: '(Pytanie zostało usunięte z arkusza; nie odpowiadaj.)', o: [], pts: 0, time: 0 };
    var o = { i: i, kind: q.kind, q: q.q, pts: q.pts, time: q.time };
    if (q.kind === 'num') o.labels = q.labels; else o.o = p.perm.map(function (k) { return q.o[k]; });
    return o;
  });
}
function runOut_(a) { return { qs: pubAll_(a), ans: a.pos.map(function (p) { return p.ans === undefined ? null : p.ans; }), left: leftS_(a), total: a.total }; }
function cleanAns_(a, i, ans) {
  var p = a.pos[i], q = qById_(p.row); if (!q || ans === null || ans === undefined) return null;
  if (q.kind === 'num') { var arr = Array.isArray(ans) ? ans : [], out = q.vals.map(function (v, k) { return clean_(arr[k], 30); }); return out.some(String) ? out : null; }
  var k = Number(ans); return ans !== '' && k >= 0 && k < p.perm.length && k === Math.floor(k) ? k : null;
}
function answered_(p) { return p.ans !== null && p.ans !== undefined; }
// Ocena wszystkich odpowiedzi i zapis do kart Odpowiedzi i Próby (raz, przy zakończeniu).
function finish_(a, why) {
  if (a.state !== 'run') return;
  var tot = 0;
  a.pos.forEach(function (p, i) {
    var q = qById_(p.row), got = 0, txt = '(brak)';
    if (!q) txt = '(pytanie usunięte)';
    else if (answered_(p) && q.kind === 'num') {
      txt = p.ans.join(' ; ');
      q.vals.forEach(function (v, k) { var x = num_(p.ans[k]); if (isFinite(x) && Math.abs(x - v) <= q.tol + 1e-12) got += q.pts / q.vals.length; });
    } else if (answered_(p)) {
      var orig = p.perm[p.ans]; txt = 'ABCD'.charAt(orig); if (orig === q.c) got = q.pts;
    }
    p.got = round2_(got); tot += p.got; p.txt = txt; p.ver = q ? q.ver : ''; p.mx = q ? q.pts : 0;
  });
  a.pts = round2_(tot); a.state = 'done'; a.end = Date.now(); a.why = why;
  mark_('d', a.id);
}
function ansRows_(a) {
  return a.pos.map(function (p, i) {
    return [new Date(a.end), a.sess, a.id, a.alb, a.name, i + 1, p.row, p.ver === undefined ? '' : p.ver, p.txt === undefined ? '(brak)' : p.txt,
      p.got || 0, p.mx || 0, p.at ? round2_((p.at - a.start) / 1000) : '', a.lv || 0];
  });
}
// Zapisy do arkusza odkładane na po zwolnieniu blokady (kolejność zachowana).
var LATER = [];
function later_() { var fs = LATER; LATER = []; fs.forEach(function (f) { try { f(); } catch (e) { console.error(e); } }); }

// ---------- zapis do arkusza paczkami ----------
// Znacznik W|r|<id> (próba rozpoczęta) albo W|d|<id> (zakończona) ustawia się pod blokadą skryptu razem ze stanem próby.
function mark_(kind, id) { props_().setProperty('W|' + kind + '|' + id, '1'); try { cache_().put('wq_p', '1', 21600); } catch (e) {} }
// Przenosi oznaczone próby do kart Próby i Odpowiedzi: jeden odczyt kolumny identyfikatorów, jeden zapis zmienionych
// wierszy i jeden dopisek nowych. wait = false: gdy paczkę robi już inne wywołanie, wraca od razu (-1).
function flushWrites_(wait) {
  var pr = props_(), has = function (k) { return k.indexOf('W|') === 0; };
  if (!pr.getKeys().some(has)) { try { cache_().remove('wq_p'); } catch (e) {} return 0; }
  var l = LockService.getDocumentLock(); if (!l.tryLock(wait ? 25000 : 0)) return -1;
  var n = 0;
  try {
    var keys = pr.getKeys().filter(has), ids = {}, done = [], rows = [];
    keys.forEach(function (k) { var p = k.split('|'); ids[p[2]] = 1; if (p[1] === 'd') done.push(p[2]); });
    var atts = Object.keys(ids).map(getA_).filter(function (a) { return a; }), byId = {};
    atts.forEach(function (a) { byId[a.id] = a; });
    done.forEach(function (id) { var a = byId[id]; if (a && a.state === 'done') rows = rows.concat(ansRows_(a)); });
    if (rows.length) { var s = sh_(ANS); s.getRange(s.getLastRow() + 1, 1, rows.length, rows[0].length).setValues(qsecRows_(rows)); }
    writeAtts_(atts);
    keys.forEach(function (k) { pr.deleteProperty(k); });
    if (done.length) pr.setProperty('RES_DIRTY', '1');
    n = keys.length;
  } finally { l.releaseLock(); }
  try { cache_().put('wq_at', String(Date.now()), 21600); } catch (e) {}
  return n;
}
// Awaryjnie, gdy panel prowadzącego jest zamknięty: najwyżej raz na FLUSH_EVERY_MS paczkę robi jedno żądanie uczestnika.
function flushSoon_() {
  try {
    var c = cache_(); if (!c.get('wq_p')) return;
    if (Date.now() - Number(c.get('wq_at') || 0) < FLUSH_EVERY_MS) return;
    c.put('wq_at', String(Date.now()), 21600);
    if (flushWrites_(false) >= 0) resultsSoon_();
  } catch (e) { console.error(e); }
}
// Karta Wyniki przepisuje się w całości, więc najwyżej co RES_EVERY_MS (panel prowadzącego odświeża ją przy każdej paczce).
function resultsSoon_() {
  var pr = props_(); if (!pr.getProperty('RES_DIRTY')) return;
  if (Date.now() - Number(pr.getProperty('RES_AT') || 0) < RES_EVERY_MS) return;
  pr.setProperty('RES_AT', String(Date.now())); pr.deleteProperty('RES_DIRTY');
  writeResults_(cfg_());
}
function expired_(a) { return a.state === 'run' && Date.now() > deadline_(a) + GRACE_MS; }
function finishOut_(a, c) {
  var o = { done: 1, n: a.pos.length, answered: a.pos.filter(answered_).length };
  if (c.showScore) { o.pts = a.pts; o.max = a.max; }
  return o;
}

function start_(d, c) {
  var w = window_(c);
  if (w.status !== 'open') return { ok: 0, win: w };
  if (c.code && akey_(d.code) !== c.code) return { ok: 0, error: 'code' };
  var alb = akey_(d.alb).slice(0, 20), name = clean_(d.name, 60);
  if (!alb) return { ok: 0, error: 'alb' };
  if (c.roster) { var rs = roster_(); if (!rs[alb]) return { ok: 0, error: 'roster' }; name = rs[alb] || name; }
  if (name.length < 3) return { ok: 0, error: 'name' };
  var tok = clean_(d.tok, 40); if (tok.length < 8) return { ok: 0, error: 'tok' };
  var ps = positions_(questions_(c));   // odczyt pytań poza blokadą: start całej grupy naraz
  return withLock_(function () {
    var pr = props_(), ex = pr.getProperty(ukey_(c.sess, alb));
    if (ex) {
      var a0 = getA_(ex);
      if (a0 && a0.tok === tok) {                         // ten sam telefon: wznowienie
        if (expired_(a0)) { finish_(a0, 'czas'); putA_(a0); }
        return a0.state === 'done' ? { ok: 1, att: a0.id, fin: finishOut_(a0, c) } : { ok: 1, att: a0.id, run: runOut_(a0) };
      }
      return { ok: 0, error: a0 && a0.state === 'done' ? 'done' : 'taken' };
    }
    if (!ps.length) return { ok: 0, error: 'noq' };
    var id = newId_(), rnd = rng_(id + '|' + alb), max = 0, total = 0;
    var pos = ps.map(function (vs) {
      var q = vs[Math.floor(rnd() * vs.length)]; max += q.pts; total += q.time;
      return { row: q.row, perm: q.kind === 'choice' ? (c.shuffle ? shuffled_(q.o.length, rnd) : q.o.map(function (x, k) { return k; })) : [] };
    });
    var a = { id: id, sess: c.sess, alb: alb, name: name, tok: tok, start: Date.now(), end: 0, total: total, pos: pos, pts: 0, max: round2_(max), lv: 0, lms: 0, state: 'run' };
    putA_(a); pr.setProperty(ukey_(c.sess, alb), id); mark_('r', id);
    return { ok: 1, att: id, run: runOut_(a) };
  });
}
function auth_(d) { var a = getA_(clean_(d.att, 40)); return a && a.tok === clean_(d.tok, 40) ? a : null; }
function leaves_(a, d) {   // wartości narastające z telefonu; przyjmujemy większą
  var lv = Number(d.lv), lms = Number(d.lms);
  if (isFinite(lv) && lv > (a.lv || 0)) a.lv = Math.min(lv, 9999);
  if (isFinite(lms) && lms > (a.lms || 0)) a.lms = Math.min(lms, 36e5 * 6);
}
function resume_(d, c) {
  return withLock_(function () {
    var a = auth_(d); if (!a) return { ok: 0, error: 'auth' };
    if (a.state === 'void') return { ok: 0, error: 'void' };
    leaves_(a, d);
    if (expired_(a)) finish_(a, 'czas');
    putA_(a);
    return a.state === 'done' ? { ok: 1, fin: finishOut_(a, c) } : { ok: 1, run: runOut_(a) };
  });
}
// Zapis odpowiedzi (paczka zmian) i ewentualne zakończenie. Po terminie (z zapasem GRACE_MS) zmiany nie są przyjmowane:
// test kończy się z odpowiedziami zapisanymi wcześniej.
function save_(d, c) {
  return withLock_(function () {
    var a = auth_(d); if (!a) return { ok: 0, error: 'auth' };
    if (a.state === 'void') return { ok: 0, error: 'void' };
    leaves_(a, d);
    var late = expired_(a), n = 0;
    if (a.state === 'run' && !late) {
      (Array.isArray(d.items) ? d.items : []).slice(0, 200).forEach(function (it) {
        var i = Number(it && it.i); if (!(i >= 0 && i < a.pos.length && i === Math.floor(i))) return;
        a.pos[i].ans = cleanAns_(a, i, it.ans); a.pos[i].at = Date.now(); n++;
      });
    }
    if (a.state === 'run' && (late || d.finish)) finish_(a, late ? 'czas' : 'uczestnik');
    putA_(a);
    return a.state === 'done' ? { ok: 1, fin: finishOut_(a, c), saved: n, late: late ? 1 : 0 } : { ok: 1, saved: n, left: leftS_(a) };
  });
}
function ping_(d) {   // zgłoszenie wyjścia z aplikacji
  return withLock_(function () { var a = auth_(d); if (!a) return { ok: 0 }; leaves_(a, d); putA_(a); return { ok: 1 }; });
}

// ---------- wyniki ----------
function attempts_(sess) {
  var all = props_().getProperties(), out = [];
  Object.keys(all).forEach(function (k) {
    if (k.indexOf('U|' + sess + '|') !== 0) return;
    var v = all['A|' + all[k]]; if (v) { try { out.push(JSON.parse(v)); } catch (e) {} }
  });
  return out.sort(function (x, y) { return String(x.name).localeCompare(String(y.name), 'pl'); });
}
function writeResults_(c) {
  var ss = SpreadsheetApp.getActive(), s = sh_(RES) || ss.insertSheet(RES), sm = summary_(c);
  var head = ['Nr albumu', 'Imię i nazwisko', 'Start', 'Koniec', 'Punkty', 'Maks.', '%', 'Wyjścia z aplikacji', 'Czas poza aplikacją (s)', 'Stan'];   // P1… = punkty za pozycje
  for (var k = 1; k <= sm.n; k++) head.push('P' + k);
  var rows = [head];
  attempts_(c.sess).forEach(function (a) {
    var r = [a.alb, a.name, new Date(a.start), a.end ? new Date(a.end) : '', a.pts, a.max, a.max ? Math.round(100 * a.pts / a.max) : 0, a.lv || 0, Math.round((a.lms || 0) / 1000),
      { run: 'w trakcie', done: 'zakończony', 'void': 'anulowany' }[a.state] || a.state];
    for (var j = 0; j < sm.n; j++) r.push(a.pos[j] && a.pos[j].got !== undefined ? a.pos[j].got : '');
    rows.push(r);
  });
  var w = Math.max(head.length, s.getLastRow() ? 40 : head.length);
  s.getRange(1, 1, Math.max(s.getLastRow(), 1), w).clearContent();
  rows.forEach(function (r) { while (r.length < head.length) r.push(''); });
  s.getRange(1, 1, rows.length, head.length).setValues(qsecRows_(rows)); s.setFrozenRows(1);
}

// ---------- panel prowadzącego ----------
function pinOk_(d, c) {
  var cache = CacheService.getScriptCache(), n = Number(cache.get('pinfail') || 0);
  if (n >= 10) return false;
  if (!c.pin || String(d.pin) !== c.pin) { cache.put('pinfail', String(n + 1), 600); return false; }
  return true;
}
function hostState_(c) {
  var sm = summary_(c), list = attempts_(c.sess), fin = 0;
  list.forEach(function (a) { if (expired_(a)) withLock_(function () { var x = getA_(a.id); if (x && expired_(x)) { finish_(x, 'czas'); putA_(x); fin++; } }); });
  if (fin) list = attempts_(c.sess);
  later_(); try { flushWrites_(false); } catch (e) { console.error(e); }
  var pr = props_(); if (pr.getProperty('RES_DIRTY')) { pr.deleteProperty('RES_DIRTY'); pr.setProperty('RES_AT', String(Date.now())); try { writeResults_(c); } catch (e) {} }
  list = list.map(function (a) {
    return { alb: a.alb, name: a.name, i: a.pos.filter(answered_).length, n: a.pos.length, pts: a.pts, max: a.max, lv: a.lv || 0, lms: Math.round((a.lms || 0) / 1000),
      state: a.state, why: a.why || '', left: a.state === 'run' ? leftS_(a) : 0, start: fmt_(new Date(a.start)), got: a.pos.map(function (p) { return p.got === undefined ? null : p.got; }) };
  });
  return { ok: 1, title: c.title, sub: c.sub, win: window_(c), code: c.code, sess: c.sess, roster: c.roster, sum: sm, list: list,
    from: c.from ? fmt_(c.from) : '', to: c.to ? fmt_(c.to) : '' };
}
function host_(d, c) {
  if (!pinOk_(d, c)) return { ok: 0, error: 'pin' };
  var cmd = String(d.cmd || '');
  if (cmd === 'open') {                     // otwórz teraz na podaną liczbę minut (tylko start testu; trwające próby kończą się normalnie)
    // Zapis jako data (chwila w czasie), nie tekst: tekst arkusz odczytałby w swojej strefie czasowej, która może różnić się od strefy skryptu.
    var m = Math.min(Math.max(Number(d.min) || 15, 1), 600), now = Date.now();
    setCfg_('Test otwarty od', new Date(now - 60000)); setCfg_('Test otwarty do', new Date(now + m * 60000));
  } else if (cmd === 'close') {
    setCfg_('Test otwarty do', new Date(Date.now() - 1000));
    var f0 = cfg_().from; if (!f0 || f0.getTime() > Date.now()) setCfg_('Test otwarty od', new Date(Date.now() - 120000));
  } else if (cmd === 'code') {
    setCfg_('Kod dostępu (puste = bez kodu)', d.off ? '' : newCode_());
  } else if (cmd === 'session') {           // nowy termin: nowe próby, poprzednie zostają w arkuszu
    flushWrites_(true);
    withLock_(function () {
      var pr = props_(), old = c.sess;
      pr.getKeys().forEach(function (k) { if (k.indexOf('U|') === 0 && k.indexOf('U|' + old + '|') !== 0) { var id = pr.getProperty(k); pr.deleteProperty('A|' + id); pr.deleteProperty(k); } });
      setCfg_('Sesja (nadaje panel prowadzącego)', 's' + Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyyMMdd-HHmm'));
      setCfg_('Test otwarty od', ''); setCfg_('Test otwarty do', '');
    });
  } else if (cmd === 'reset') {             // zezwól na ponowny start (bieżąca próba zostaje w arkuszu jako anulowana)
    var alb = akey_(d.alb);
    flushWrites_(true);                     // odpowiedzi zakończonej próby trafiają do arkusza przed jej usunięciem
    withLock_(function () {
      var pr = props_(), id = pr.getProperty(ukey_(c.sess, alb)); if (!id) return;
      var a = getA_(id); if (a) { a.state = 'void'; a.end = Date.now(); LATER.push(function () { withDocLock_(function () { writeAtt_(a); }); }); }
      pr.deleteProperty('A|' + id); pr.deleteProperty(ukey_(c.sess, alb));
    });
  } else if (cmd === 'results') { flushWrites_(true); props_().setProperty('RES_AT', String(Date.now())); props_().deleteProperty('RES_DIRTY'); writeResults_(c); }
  else if (cmd === 'preview') {           // podgląd: losowanie jak przy starcie, bez zapisu próby (telefon i tak nie dostaje kluczy)
    var ps = positions_(questions_(c)), id = newId_(), rnd = rng_(id), total = 0;
    if (!ps.length) return { ok: 0, error: 'noq' };
    var pos = ps.map(function (vs) {
      var q = vs[Math.floor(rnd() * vs.length)]; total += q.time;
      return { row: q.row, perm: q.kind === 'choice' ? (c.shuffle ? shuffled_(q.o.length, rnd) : q.o.map(function (x, k) { return k; })) : [] };
    });
    return { ok: 1, preview: runOut_({ id: id, start: Date.now(), total: total, pos: pos, state: 'run' }) };
  }
  else if (cmd !== 'state') return { ok: 0, error: 'cmd' };
  return hostState_(cfg_());
}

// ---------- wejście ----------
function doGet(e) {
  QMEMO = null; CMEMO = null; LATER = []; ensure_();
  var p = (e && e.parameter) || {}, c = cfg_();
  if (p.action === 'config') { var sm = summary_(c); return json_({ ok: 1, title: c.title, sub: c.sub, palette: c.palette, win: window_(c), needCode: !!c.code, roster: c.roster, n: sm.n, time: sm.time, max: sm.max, paper: c.paper, endMsg: c.endMsg }); }
  return json_({ ok: 0, error: 'action' });
}
function doPost(e) {
  var qg = qsecGate_(e); if (qg) return json_(qg);
  return doPostApp_(e);
}
function doPostApp_(e) {
  // Po przeniesieniu do bazy QUOZ arkusz jest redaktorem treści i raportem: stary serwer niczego nie zapisuje.
  if (props_().getProperty('QUOZ_PRZENIESIONO')) return json_({ ok: 0, error: 'Q Test działa już pod nowym adresem. Odśwież stronę.' });
  QMEMO = null; CMEMO = null; LATER = []; ensure_();
  var d; try { d = JSON.parse(e.postData.contents); } catch (x) { return json_({ ok: 0, error: 'json' }); }
  var c = cfg_(), t = d.type, out;
  if (t === 'start') out = start_(d, c);
  else if (t === 'resume') out = resume_(d, c);
  else if (t === 'save') out = save_(d, c);
  else if (t === 'ping') out = ping_(d);
  else if (t === 'host') out = host_(d, c);
  else out = { ok: 0, error: 'type' };
  later_();   // zapisy do arkusza po zwolnieniu blokady
  if (t !== 'host') flushSoon_();
  return json_(out);
}

// ---------- menu arkusza ----------
function onOpen() {
  // Po przeniesieniu do bazy menu pokazuje najpierw polecenia codzienne; przygotowanie i łączenie z bazą są na końcu.
  var moved = false; try { moved = !!props_().getProperty('QUOZ_PRZENIESIONO'); } catch (e) {}
  var m = SpreadsheetApp.getUi().createMenu('Q Test');
  if (moved) {
    m.addItem('Sprawdź pytania', 'checkQuestions')
      .addItem('Opublikuj zmiany teraz', 'quozPublishUi')
      .addItem('Pobierz wyniki teraz', 'quozReportUi')
      .addSeparator()
      .addItem('Kopia zapasowa: zrób teraz', 'backupNowUi')
      .addItem('Kopia zapasowa: włącz co tydzień', 'backupOn')
      .addItem('Kopia zapasowa: wyłącz', 'backupOff')
      .addSeparator()
      .addItem('Uzupełnij Sterowanie i listy wyboru', 'formatSheets')
      .addItem('Wyczyść wyniki z wcześniejszych terminów…', 'quozClearUi')
      .addItem('Połączenie z bazą (adres i token)…', 'quozSetup');
  } else {
    m.addItem('Przygotuj arkusz i ustaw PIN…', 'setup')
      .addItem('Sprawdź pytania', 'checkQuestions')
      .addItem('Odśwież kartę Wyniki', 'refreshResults')
      .addItem('Uzupełnij Sterowanie i listy wyboru', 'formatSheets')
      .addSeparator()
      .addItem('QUOZ: połącz z bazą (adres i token)…', 'quozSetup')
      .addItem('QUOZ: przenieś test do bazy', 'quozImport')
      .addSeparator()
      .addItem('Kopia zapasowa: zrób teraz', 'backupNowUi')
      .addItem('Kopia zapasowa: włącz co tydzień', 'backupOn')
      .addItem('Kopia zapasowa: wyłącz', 'backupOff');
  }
  m.addToUi();
}
// Listy wyboru i opisy pól: dopisuje brakujące wiersze Sterowania (np. „Kartka z obliczeniami”), ustawia listy rozwijane
// w Sterowaniu i w kolumnach Rodzaj, Poprawna i Aktywne karty Pytania oraz notatki z objaśnieniem przy nagłówkach.
var SETLIST = {
  'Paleta kolorów': PALS, 'Lista uczestników': ['Dowolna', 'Wymagana'], 'Wynik po zakończeniu': ['Pokaż punkty', 'Nie pokazuj'],
  'Losowa kolejność odpowiedzi A–D': ['Tak', 'Nie'], 'Kartka z obliczeniami': ['Tak', 'Nie']
};
var SETNOTE = {
  'Kartka z obliczeniami': 'Tak: uczestnik widzi w zasadach i na końcu prośbę o podpisaną kartkę z obliczeniami. Nie: bez tej prośby.',
  'Komunikat na koniec': 'Zdanie na ekranie po zakończeniu testu. Puste: „Poprawne odpowiedzi omówimy po zakończeniu testu przez wszystkich.”',
  'Tolerancja domyślna (odpowiedzi liczbowe)': 'Największy dopuszczalny błąd odpowiedzi liczbowej, np. 0.0006 (trzy miejsca po przecinku).',
  'Test otwarty od': 'Zwykle ustawia panel prowadzącego („Otwórz start”). Puste pola od i do: start zamknięty.',
  'Sesja (nadaje panel prowadzącego)': 'Nie zmieniaj ręcznie: „Nowy termin” w panelu nadaje nową sesję.'
};
function formatSheets() {
  ensure_();
  var r = cfgRaw_(), s = sh_(SET);
  SETDEF.forEach(function (o) { if (!r.at[o.label]) s.appendRow(qsecRow_([o.label, o.def])); });
  r = cfgRaw_();
  Object.keys(SETLIST).forEach(function (k) {
    if (r.at[k]) s.getRange(r.at[k], 2).setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(SETLIST[k], true).setAllowInvalid(false).build());
  });
  Object.keys(SETNOTE).forEach(function (k) { if (r.at[k]) s.getRange(r.at[k], 1).setNote(SETNOTE[k]); });
  var q = sh_(QS), n = Math.max(q.getMaxRows() - 1, 1), list = function (v) { return SpreadsheetApp.newDataValidation().requireValueInList(v, true).setAllowInvalid(true).build(); };
  q.getRange(2, 3, n, 1).setDataValidation(list(['A–D', 'Liczba']));
  q.getRange(2, 9, n, 1).setDataValidation(list(['A', 'B', 'C', 'D']));
  q.getRange(2, 15, n, 1).setDataValidation(list(['TAK', 'NIE']));
  var notes = { 1: 'Numer pozycji w teście. Wiersze z tym samym Nr to wersje jednej pozycji (każdy uczestnik dostaje jedną).',
    3: 'A–D: pytanie zamknięte. Liczba: odpowiedź liczbowa w polach z kolumny „Pola liczbowe”.',
    9: 'Litera poprawnej odpowiedzi (tylko A–D).', 10: 'Etykiety pól oddzielone średnikiem, np. „Punkt x; Wartość”.',
    11: 'Poprawne wartości oddzielone średnikiem; można wpisać ułamek, np. 27/256.', 13: 'Punkty za pozycję (przy kilku polach dzielą się po równo).',
    14: 'Czas w sekundach; czas testu to suma czasów pozycji.', 15: 'NIE wyłącza wiersz z testu.' };
  Object.keys(notes).forEach(function (c) { q.getRange(1, Number(c)).setNote(notes[c]); });
  cdrop_();
  SpreadsheetApp.getUi().alert('Gotowe. Sterowanie ma wszystkie pola i listy wyboru, a karta Pytania listy w kolumnach Rodzaj, Poprawna i Aktywne oraz objaśnienia w nagłówkach (najedź na nagłówek).');
}
function setup() {
  ensure_();
  var ui = SpreadsheetApp.getUi(), r = ui.prompt('PIN prowadzącego (potrzebny do panelu #host):');
  if (r.getSelectedButton() !== ui.Button.OK || !clean_(r.getResponseText(), 20)) return;
  setCfg_('PIN prowadzącego', clean_(r.getResponseText(), 20));
  ui.alert('Gotowe. Arkusz ma karty Sterowanie, Pytania, Uczestnicy, Próby i Odpowiedzi, PIN jest zapisany.');
}
function checkQuestions() {
  var c = cfg_(), s = sh_(QS), all = s.getLastRow() - 1, qs = questions_(c), ps = positions_(qs), sm = summary_(c), warn = [];
  ps.forEach(function (vs) {
    var t = vs.map(function (q) { return q.time; }), p = vs.map(function (q) { return q.pts; });
    if (Math.min.apply(null, t) !== Math.max.apply(null, t)) warn.push('Nr ' + vs[0].n + ': wersje mają różny czas.');
    if (Math.min.apply(null, p) !== Math.max.apply(null, p)) warn.push('Nr ' + vs[0].n + ': wersje mają różną liczbę punktów.');
  });
  var ok = {}, skip = []; qs.forEach(function (q) { ok[q.row] = 1; });
  if (all > 0) s.getRange(2, 1, all, QHEAD.length).getValues().forEach(function (r, k) {
    if (String(r[3]).trim() && String(r[14]).trim().toUpperCase() !== 'NIE' && !ok[k + 2]) skip.push(k + 2);
  });
  if (skip.length) warn.push('Wiersze pomijane mimo treści (brak Nr, poprawnej odpowiedzi albo wartości liczbowej): ' + skip.slice(0, 30).join(', ') + (skip.length > 30 ? '…' : '') + '.');
  SpreadsheetApp.getUi().alert('Wierszy z treścią: ' + Math.max(0, all) + ', poprawnych i aktywnych: ' + qs.length + '.\nPozycji w teście: ' + sm.n +
    ', łączny czas: ' + Math.floor(sm.time / 60) + ' min ' + (sm.time % 60) + ' s, maksimum: ' + sm.max + ' pkt.' + (warn.length ? '\n\nUwagi:\n' + warn.join('\n') : '') +
    '\n\nWiersz jest pomijany, gdy brak treści, Nr, poprawnej odpowiedzi (A–D) albo wartości liczbowej.');
}
function refreshResults() { if (props_().getProperty('QUOZ_PRZENIESIONO')) { quozReportUi(); return; } cdrop_(); flushWrites_(true); props_().deleteProperty('RES_DIRTY'); writeResults_(cfg_()); }

// ---------- baza QUOZ (Supabase) ----------
// Po przeniesieniu test działa na serwerze QUOZ, a ten arkusz zostaje miejscem redagowania i raportem:
// zmiany w kartach Sterowanie, Pytania i Uczestnicy publikują się same w ciągu minuty (albo od razu z menu),
// a karty Próby, Odpowiedzi i Wyniki oraz pola panelu (termin, kod, sesja) wracają z bazy co 5 minut.
// Token QTEST_TOKEN jest wspólny dla wszystkich arkuszy Q Testu właściciela; leży we właściwościach skryptu i w Supabase.
function qzToken_() { var a = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789', o = ''; for (var i = 0; i < 40; i++) o += a.charAt(Math.floor(Math.random() * a.length)); return o; }
function qzCell_(v) { return v instanceof Date ? Utilities.formatDate(v, Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm:ss') : v; }
function quozSetup() {
  var ui = SpreadsheetApp.getUi(), P = props_();
  var r = ui.prompt('Adres tego testu w QUOZ', 'np. https://abcdefgh.supabase.co/functions/v1/qtest/ariz (na końcu skrót testu: małe litery i cyfry)', ui.ButtonSet.OK_CANCEL);
  if (r.getSelectedButton() !== ui.Button.OK) return;
  var url = String(r.getResponseText()).trim();
  if (!/^https:\/\/[a-z0-9]+\.supabase\.co\/functions\/v1\/qtest\/[a-z0-9]{1,20}$/.test(url)) { ui.alert('To nie wygląda na adres testu w QUOZ (…/functions/v1/qtest/<skrót>).'); return; }
  var old = P.getProperty('QUOZ_URL');
  if (old && old !== url && P.getProperty('QUOZ_PRZENIESIONO')) {
    // Kopia skoroszytu innego testu: właściwości skryptu przechodzą z kopią, więc nowy adres oznacza nowy test w bazie.
    if (ui.alert('Nowy test w bazie?', 'Ten arkusz był połączony z adresem\n' + old + '\n\nPo zmianie adresu będzie nowym testem: trzeba go przenieść do bazy (następny krok), a stary test zostaje bez zmian.', ui.ButtonSet.OK_CANCEL) !== ui.Button.OK) return;
    P.getKeys().forEach(function (k) { if (k.indexOf('QUOZ_') === 0) P.deleteProperty(k); });
    ScriptApp.getProjectTriggers().forEach(function (t) { if (/^quoz/.test(t.getHandlerFunction())) ScriptApp.deleteTrigger(t); });
  }
  P.setProperty('QUOZ_URL', url);
  if (!P.getProperty('QTEST_TOKEN')) {
    var t = ui.prompt('Token Q Testu', 'Jeśli inny arkusz Q Testu jest już połączony, wklej jego token (menu w tamtym arkuszu pokazuje go przy łączeniu). Zostaw puste, aby utworzyć nowy.', ui.ButtonSet.OK_CANCEL);
    if (t.getSelectedButton() !== ui.Button.OK) return;
    var v = String(t.getResponseText()).trim();
    if (v && v.length < 32) { ui.alert('Token ma co najmniej 32 znaki.'); return; }
    P.setProperty('QTEST_TOKEN', v || qzToken_());
    if (!v) { ui.alert('Adres zapisany. Teraz w Supabase: projekt quoz → Edge Functions → Secrets → „Add new secret”:\n\nQTEST_TOKEN = ' + P.getProperty('QTEST_TOKEN') + '\n\nTokenu nie wysyłaj nikomu.'); return; }
  }
  ui.alert('Adres zapisany. Token: ' + P.getProperty('QTEST_TOKEN') + '\n(ten sam w Supabase jako sekret QTEST_TOKEN)');
  if (!P.getProperty('QUOZ_PRZENIESIONO')) quozImport();
}
function qtSter_() { var r = cfgRaw_().c, o = {}; Object.keys(r).forEach(function (k) { o[k] = qzCell_(r[k]); }); return o; }
function qtRows_(n) { var s = sh_(n); return s && s.getLastRow() ? s.getRange(1, 1, s.getLastRow(), s.getLastColumn()).getValues().map(function (r) { return r.map(qzCell_); }) : []; }
function qzCall_(type, extra) {
  var P = props_(), url = P.getProperty('QUOZ_URL'), tok = P.getProperty('QTEST_TOKEN');
  if (!url || !tok) throw new Error('Najpierw użyj „QUOZ: połącz z bazą”.');
  var o = { type: type, token: tok }; for (var k in extra) o[k] = extra[k];
  var r = UrlFetchApp.fetch(url, { method: 'post', contentType: 'text/plain;charset=utf-8', payload: JSON.stringify(o), muteHttpExceptions: true });
  var d; try { d = JSON.parse(r.getContentText()); } catch (e) { throw new Error('Serwer odpowiedział nieoczekiwanie (HTTP ' + r.getResponseCode() + ').'); }
  if (!d.ok) throw new Error(d.error === 'token' ? 'Serwer nie przyjął tokenu. Sprawdź sekret QTEST_TOKEN w Supabase.' : d.error);
  return d;
}
// Publikacja: zmienione wiersze Sterowania (względem ostatniej publikacji) oraz całe karty Pytania i Uczestnicy.
function quozPublish_(full, arch) {
  var P = props_(), cur = qtSter_(), snap = full ? {} : JSON.parse(P.getProperty('QUOZ_STER') || '{}'), diff = {};
  Object.keys(cur).forEach(function (k) { if (cur[k] !== snap[k]) diff[k] = cur[k]; });
  var o = { cfg: diff, qs: qtRows_(QS), users: qtRows_(USERS) }; if (arch) o.arch = arch;
  var d = qzCall_('publish', o);
  P.setProperty('QUOZ_STER', JSON.stringify(cur));
  return d;
}
function qtSum_(d) { return 'Pozycji w teście: ' + d.sum.n + ', łączny czas: ' + Math.floor(d.sum.time / 60) + ' min, maksimum: ' + d.sum.max + ' pkt.' + (d.pin ? '' : '\nUwaga: brak PIN-u prowadzącego, panel jest zamknięty.'); }
// Raport: karty Próby, Odpowiedzi, Wyniki z bazy; pola panelu wracają do Sterowania, o ile nie czekają tu na publikację.
function quozReport_() {
  var P = props_(), d = qzCall_('report', { since: P.getProperty('QUOZ_AT') || '' }), n = 0;
  if (d.same) return -1;
  var ss = SpreadsheetApp.getActive();
  [ATT, ANS, RES].forEach(function (name) {
    var rows = d.sheets[name], s = sh_(name) || ss.insertSheet(name), w = Math.max(rows[0].length, s.getLastColumn(), 1);
    if (s.getLastRow()) s.getRange(1, 1, s.getLastRow(), w).clearContent();
    rows = rows.map(function (r) { r = r.slice(0, rows[0].length); while (r.length < rows[0].length) r.push(''); return r; });
    s.getRange(1, 1, rows.length, rows[0].length).setValues(qsecRows_(rows)); s.setFrozenRows(1); n += rows.length - 1;
  });
  var snap = JSON.parse(P.getProperty('QUOZ_STER') || '{}'), cur = qtSter_(), str = function (v) { return v === undefined || v === null ? '' : String(v); }, done = [];
  Object.keys(d.panel).forEach(function (k) { if (str(cur[k]) === str(snap[k]) && str(cur[k]) !== str(d.panel[k])) { setCfg_(k, d.panel[k]); done.push(k); } });
  setCfg_('Raport z bazy QUOZ', Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm')); done.push('Raport z bazy QUOZ');
  var after = qtSter_(); done.forEach(function (k) { snap[k] = after[k]; });
  P.setProperty('QUOZ_STER', JSON.stringify(snap)); P.setProperty('QUOZ_AT', d.at);
  return n;
}
function quozImport() {
  var ui = SpreadsheetApp.getUi(), P = props_();
  if (P.getProperty('QUOZ_PRZENIESIONO')) { ui.alert('Ten test jest już w bazie (od ' + P.getProperty('QUOZ_PRZENIESIONO') + ').'); return; }
  if (ui.alert('Przenieść test do bazy QUOZ?', 'Zrób to między terminami, gdy nikt nie pisze testu. Potem ten arkusz służy do redagowania pytań i jako raport, a stary adres przestaje przyjmować odpowiedzi.', ui.ButtonSet.OK_CANCEL) !== ui.Button.OK) return;
  try {
    flushWrites_(true); backupNow();
    var d = quozPublish_(true, { 'Próby': qtRows_(ATT), 'Odpowiedzi': qtRows_(ANS) });
    P.setProperty('QUOZ_PRZENIESIONO', Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm'));
    P.deleteProperty('QUOZ_AT'); quozTriggers_(); quozReport_();
    ui.alert('Test przeniesiony (kopia arkusza jest w folderze „Kopie”).\n' + qtSum_(d) + '\n\nZmiany w kartach Sterowanie, Pytania i Uczestnicy publikują się same w ciągu minuty, a wyniki wracają co 5 minut.');
  } catch (e) { ui.alert('Przeniesienie nie powiodło się: ' + e.message); }
}
function quozTriggers_() {
  ScriptApp.getProjectTriggers().forEach(function (t) { if (['quozTick', 'quozEdited'].indexOf(t.getHandlerFunction()) >= 0) ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('quozEdited').forSpreadsheet(SpreadsheetApp.getActive()).onEdit().create();
  ScriptApp.newTrigger('quozTick').timeBased().everyMinutes(1).create();
}
function quozEdited(e) {
  try { var n = e && e.range ? e.range.getSheet().getName() : ''; if (n === SET || n === QS || n === USERS) props_().setProperty('QUOZ_BRUD', '1'); } catch (x) {}
}
function quozTick() {
  var P = props_(); if (!P.getProperty('QUOZ_PRZENIESIONO')) return;
  if (P.getProperty('QUOZ_BRUD')) { P.deleteProperty('QUOZ_BRUD'); try { quozPublish_(false); } catch (e) { P.setProperty('QUOZ_BRUD', '1'); console.error(e); } }
  if (new Date().getMinutes() % 5 === 0) { try { quozReport_(); } catch (e) { console.error(e); } }
}
function quozPublishUi() {
  try { props_().deleteProperty('QUOZ_BRUD'); SpreadsheetApp.getUi().alert('Opublikowano.\n' + qtSum_(quozPublish_(false))); }
  catch (e) { props_().setProperty('QUOZ_BRUD', '1'); SpreadsheetApp.getUi().alert(e.message); }
}
// Usuwa z bazy wyniki sprzed bieżącego terminu (i sprzed przeniesienia); wcześniej kopia arkusza trafia do folderu „Kopie”.
function quozClearUi() {
  var ui = SpreadsheetApp.getUi();
  if (ui.alert('Wyczyścić wyniki z wcześniejszych terminów?', 'Karty Próby, Odpowiedzi i Wyniki zostaną wyczyszczone w arkuszu i w bazie, z wyjątkiem bieżącego terminu. Najpierw zapiszę kopię arkusza w folderze „Kopie”. Tego nie da się cofnąć w bazie.', ui.ButtonSet.OK_CANCEL) !== ui.Button.OK) return;
  try {
    backupNow(); var d = qzCall_('clear', {}); props_().deleteProperty('QUOZ_AT'); quozReport_();
    ui.alert('Wyczyszczone: ' + d.proby + ' prób z bazy i ' + d.archiwum + ' wierszy sprzed przeniesienia. Kopia arkusza jest w folderze „Kopie”.');
  } catch (e) { ui.alert(e.message); }
}
function quozReportUi() {
  try { var n = quozReport_(); SpreadsheetApp.getUi().alert(n < 0 ? 'Od ostatniego pobrania nic się nie zmieniło.' : 'Wyniki pobrane: ' + n + ' wierszy.'); }
  catch (e) { SpreadsheetApp.getUi().alert(e.message); }
}

// ---------- kopia zapasowa (wspólna dla rodziny QUOZ) ----------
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
