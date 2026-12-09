// Q Matura: przygotowanie do matury z matematyki z rodziny Q (QUOZ). Osobny serwer Apps Script i osobny arkusz
// (folder Q/Q Matura na Dysku – dane osobowe uczniów, udostępnianie niezależne od reszty Q).
// Karty arkusza: Sterowanie, Uczniowie, Próby, Zgłoszenia, Zdarzenia, Nauczyciele, Spotkania (terminy i płatności),
// Pomoce, Ankieta (anonimowa ocena aplikacji, bez kodu ucznia).
// Treść zadań (arkusze CKE, podpowiedzi, baza wiedzy) leży w repozytorium (matura/data/content.json), a serwer
// przechowuje wyłącznie dane uczniów: próby, samoocenę, pominięcia, pulę tygodnia i ustawienia.
// Logowanie: osobisty kod ucznia nadany przez prowadzącego (karta Uczniowie). Logowanie Google przygotowane, domyślnie wyłączone.
// Prowadzący: właściciel (PIN z karty Sterowanie, login pusty) oraz nauczyciele z karty Nauczyciele (login + PIN).
// Nauczyciel widzi tylko swoich uczniów; właściciel widzi wszystkich, zakłada konta nauczycieli i ogląda statystyki zbiorcze.

var SET = 'Sterowanie', USERS = 'Uczniowie', ATT = 'Próby', FEEL = 'Zgłoszenia', EV = 'Zdarzenia', TCH = 'Nauczyciele', MEET = 'Spotkania', POMS = 'Pomoce', ANK = 'Ankieta', OPW = 'Opowieści';
var UHEAD = ['Kod', 'Imię i nazwisko', 'Poziom', 'Tryb', 'Aktywny', 'E-mail Google (na później)', 'Utworzono', 'Ostatnia aktywność', 'Data lekcji (puste = domyślna)', 'Pula (nie edytuj)', 'Pula od', 'Ustawienia (nie edytuj)', 'Uwagi', 'Nauczyciel (login; puste = właściciel)', 'Widzi spotkania (TAK/NIE)'];
var THEAD = ['Login', 'Imię i nazwisko', 'PIN', 'Aktywny', 'E-mail', 'Utworzono', 'Ostatnie logowanie', 'Data lekcji (domyślna)', 'Liczba zadań w puli', 'Uwagi'];
var AHEAD = ['Kod', 'Zadanie', 'Data', 'Znacznik czasu', 'Punkty', 'Maks.', 'Czas rozwiązywania (s)', 'Podpowiedzi', 'Wykryty błąd', 'Id (nie zmieniaj)', 'Pewność (1–3)', 'Tryb'];
// tryb próby: cały arkusz po kolei (pełna waga w prognozie), zadania wybrane przez ucznia, zadanie rozwiązane po przeczytaniu opowieści
var TRYB = { a: 'arkusz po kolei', w: 'wybór ucznia', r: 'po opowieści' };
// Pewność dopisana za kolumną Id (zgodność ze starszymi arkuszami): 1 = zgaduję, 2 = raczej tak, 3 = na pewno, puste = nie pytano
var AUID = 9;
var FHEAD = ['Kod', 'Zadanie', 'Data', 'Odczucie', 'Powody', 'Notatka ucznia', 'Punkty', 'Maks.', 'Wykryty błąd', 'Omówione', 'Id (nie zmieniaj)'];
var EHEAD = ['Kod', 'Rodzaj', 'Zadanie', 'Data', 'Typ zadania', 'Id (nie zmieniaj)'];
// Korzystanie z pomocy dydaktycznych: narzędzie, czas oglądania, skąd otwarte (zadanie / menu / ciekawostka)
var PHEAD = ['Kod', 'Data', 'Narzędzie', 'Czas (s)', 'Skąd', 'Zadanie', 'Id (nie zmieniaj)'], PSRC = { zadanie: 1, menu: 1, ciekawostka: 1 };
// Anonimowa ankieta o aplikacji: bez kodu, imienia, nauczyciela i daty (tylko miesiąc); wiersz trafia w losowe miejsce karty,
// więc kolejność wierszy nie zdradza kolejności wysłania. S1–S10: skala SUS, W1–W3: pytania własne (1–5).
var ANKHEAD = ['Miesiąc', 'Wersja ankiety', 'S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8', 'S9', 'S10', 'W1', 'W2', 'W3', 'Co pomaga', 'Co zmienić', 'Id (nie zmieniaj)'], ANKN = 13;
// Status ustalania terminu: puste = ustalone przez prowadzącego, „pasuje” = uczeń potwierdził, „nie pasuje” = uczeń prosi o inny termin,
// „do wyboru” = prowadzący dał kilka terminów, „prośba” = uczeń sam proponuje spotkanie. Terminy: „RRRR-MM-DD GG:MM; …”
// (przy „do wyboru” to propozycje prowadzącego, przy „nie pasuje” i „prośba” – ucznia).
var MHEAD = ['Kod ucznia', 'Data', 'Godzina', 'Czas (min)', 'Rodzaj', 'Opłacone', 'Notatka', 'Nauczyciel (login)', 'Utworzono', 'Id (nie zmieniaj)', 'Status', 'Terminy', 'Uwaga ucznia', 'Odpowiedź ucznia'];
// Korekta opowieści przez właściciela: zadanie, skrót treści opowieści w chwili sprawdzenia (zmiana treści unieważnia znacznik), data
var OHEAD = ['Zadanie', 'Skrót opowieści (nie zmieniaj)', 'Sprawdzono'];
function oid_(s) { return /^[A-Z]{2}-\d{4}-[0-9P]{1,2}[SX]?-\d+(\.\d+)?(-B\d?)?$/.test(String(s)) ? String(s) : ''; }
var MST = { 'pasuje': 1, 'nie pasuje': 1, 'do wyboru': 1, 'prośba': 1 };
var DURS = [15, 30, 45, 60, 90];
var SETDEF = [
  { label: 'Nazwa', def: 'Q Matura' },
  { label: 'PIN prowadzącego', def: '' },
  { label: 'Data najbliższej lekcji (domyślna)', def: '' },
  { label: 'Liczba zadań w puli tygodnia', def: 8 },
  { label: 'Logowanie Google', def: 'Wyłączone' }
];
var FEELS = { ok: 'Rozumiem', doubt: 'Mam wątpliwość', talk: 'Chcę omówić', slip: 'Rozumiem, pomyłka' };
// samoocena, która nie jest prośbą o omówienie
function quiet_(v) { return v === FEELS.ok || v === FEELS.slip; }

function sh_(n) { return SpreadsheetApp.getActive().getSheetByName(n); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function clean_(s, n) { return String(s === undefined || s === null ? '' : s).replace(/\s+/g, ' ').trim().slice(0, n); }
function withLock_(fn) { var l = LockService.getScriptLock(); l.waitLock(10000); try { return fn(); } finally { l.releaseLock(); } }
function today_() { return Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd'); }
function day_(v) {
  if (v instanceof Date) return Utilities.formatDate(v, Session.getScriptTimeZone(), 'yyyy-MM-dd');
  var s = String(v || '').replace(/^'/, ''); return /^\d{4}-\d{2}-\d{2}/.test(s) ? s.slice(0, 10) : '';
}
function stamp_(v) { return v instanceof Date ? Utilities.formatDate(v, Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm') : String(v || ''); }
// Kod ucznia: 6 znaków bez mylących liter i cyfr (0/O, 1/I/L), zapisywany jako XXX-XXX
function newCode_() { var a = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789', o = ''; for (var i = 0; i < 6; i++) o += a.charAt(Math.floor(Math.random() * a.length)); return o.slice(0, 3) + '-' + o.slice(3); }
function ckey_(s) { return String(s || '').toUpperCase().replace(/[^A-Z0-9]/g, ''); }
// Identyfikator zadania: arkusz CKE (PP-2026-05-12.1; sufiks S = formuła 2015: PP-2026-05S-12), zbiór CKE (ZB-PP-12) lub zadanie bliźniacze z sufiksem -B (PP-2026-05-12.1-B)
function tid_(s) { return /^(P[PR]-\d{4}-\d{2}S?|ZB-P[PR])-\d+(\.\d+)?(-B\d?)?$/.test(String(s)) ? String(s) : ''; }

// ---------- arkusz ----------
function ensure_() {
  if (sh_(SET) && sh_(USERS) && sh_(ATT) && sh_(FEEL) && sh_(EV) && sh_(TCH) && sh_(MEET) && sh_(POMS) && sh_(ANK) && sh_(OPW) && sh_(USERS).getRange(1, UHEAD.length).getValue() && sh_(ATT).getRange(1, AHEAD.length).getValue() && sh_(MEET).getRange(1, MHEAD.length).getValue()) return;
  withLock_(function () {
    var ss = SpreadsheetApp.getActive(), s;
    if (!sh_(SET)) {
      s = ss.insertSheet(SET);
      s.getRange(1, 1, 1, 2).setValues(qsecRows_([['Ustawienie', 'Wartość']]));
      s.getRange(2, 1, SETDEF.length, 2).setValues(qsecRows_(SETDEF.map(function (o) { return [o.label, o.def]; })));
      s.setFrozenRows(1);
    }
    [[USERS, UHEAD], [ATT, AHEAD], [FEEL, FHEAD], [EV, EHEAD], [TCH, THEAD], [MEET, MHEAD], [POMS, PHEAD], [ANK, ANKHEAD], [OPW, OHEAD]].forEach(function (x) {
      if (!sh_(x[0])) { s = ss.insertSheet(x[0]); s.getRange(1, 1, 1, x[1].length).setValues(qsecRows_([x[1]])); s.setFrozenRows(1); }
    });
    // starsze arkusze: dopisz brakujące nagłówki nowych kolumn (nauczyciel, pewność, tryb próby, widoczność i ustalanie spotkań)
    [[USERS, UHEAD], [ATT, AHEAD], [MEET, MHEAD]].forEach(function (x) {
      var g = sh_(x[0]).getRange(1, 1, 1, x[1].length), v = g.getValues()[0];
      if (v.some(function (c) { return !c; })) g.setValues(qsecRows_([x[1].map(function (h, i) { return v[i] || h; })]));
    });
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
    lesson: day_(v('Data najbliższej lekcji (domyślna)')),
    poolN: Math.max(3, Math.min(20, Number(v('Liczba zadań w puli tygodnia')) || 8)),
    google: String(v('Logowanie Google')) === 'Włączone'
  };
}
function setCfg_(label, value) {
  var s = sh_(SET), rows = s.getRange(2, 1, Math.max(1, s.getLastRow() - 1), 1).getValues(), at = -1;
  rows.forEach(function (x, i) { if (String(x[0]).trim() === label) at = i + 2; });
  if (at < 0) s.appendRow(qsecRow_([label, value])); else s.getRange(at, 2).setValue(qsecCell_(value));
}

// ---------- uczniowie ----------
function users_() {
  var s = sh_(USERS), last = s.getLastRow(), out = [];
  if (last < 2) return out;
  s.getRange(2, 1, last - 1, UHEAD.length).getValues().forEach(function (r, i) {
    if (!ckey_(r[0])) return;
    var st = {}; try { st = JSON.parse(r[11] || '{}'); } catch (e) { st = {}; }
    out.push({ row: i + 2, code: String(r[0]).trim(), key: ckey_(r[0]), name: clean_(r[1], 60), level: String(r[2]).toUpperCase() === 'PR' ? 'PR' : 'PP',
      mode: String(r[3]).toLowerCase().indexOf('konsult') === 0 ? 'konsultacje' : 'kurs', on: String(r[4]).toUpperCase() !== 'NIE',
      email: clean_(r[5], 120), created: r[6], last: r[7], lesson: day_(r[8]), pool: String(r[9] || '').split(/[;,\s]+/).filter(tid_), since: day_(r[10]), settings: st, note: String(r[12] || ''), teacher: String(r[13] || '').trim().toLowerCase(), mv: String(r[14]).toUpperCase() === 'TAK' });
  });
  return out;
}
function auth_(d) {
  var key = ckey_(d.code), cache = CacheService.getScriptCache(), fails = Number(cache.get('code_fail') || 0);
  if (key.length < 6) return { error: 'Wpisz swój kod (6 znaków, np. ABC-123).' };
  if (fails >= 30) return { error: 'Zbyt wiele błędnych kodów. Spróbuj za 10 minut.' };
  var u = users_().filter(function (x) { return x.key === key; })[0];
  if (!u) { cache.put('code_fail', String(fails + 1), 600); return { error: 'Nie znam tego kodu. Sprawdź go albo zapytaj prowadzącego.' }; }
  if (!u.on) return { error: 'Twój dostęp jest wyłączony. Skontaktuj się z prowadzącym.' };
  return u;
}

// ---------- stan ucznia ----------
function rows_(name, head, key) {
  var s = sh_(name), last = s.getLastRow();
  if (last < 2) return [];
  return s.getRange(2, 1, last - 1, head.length).getValues().map(function (r, i) { r.row = i + 2; return r; })
    .filter(function (r) { return !key || ckey_(r[0]) === key; });
}
function state_(u, c) {
  c = tcfg_(u.teacher, c);
  var attempts = {}, feel = {}, skips = [], early = 0, days = {};
  rows_(ATT, AHEAD, u.key).forEach(function (r) {
    var id = tid_(r[1]); if (!id) return;
    var d = day_(r[2]); days[d] = 1;
    (attempts[id] = attempts[id] || []).push({ p: Number(r[4]) || 0, d: d, ts: Number(r[3]) || 0, dt: Number(r[6]) || null, h: Number(r[7]) || 0, diag: String(r[8] || '') || null, c: Number(r[10]) || 0, tr: Object.keys(TRYB).filter(function (k) { return TRYB[k] === r[11]; })[0] || null });
  });
  Object.keys(attempts).forEach(function (k) { attempts[k].sort(function (a, b) { return a.ts - b.ts; }); });
  rows_(FEEL, FHEAD, u.key).forEach(function (r) {
    var id = tid_(r[1]); if (!id) return;
    var f = Object.keys(FEELS).filter(function (k) { return FEELS[k] === r[3]; })[0] || 'doubt';
    feel[id] = { f: f, r: String(r[4] || '').split(';').map(function (x) { return x.trim(); }).filter(String), note: String(r[5] || ''), p: Number(r[6]) || 0, pkt: Number(r[7]) || 1,
      diag: String(r[8] || '') || null, done: String(r[9]).toUpperCase() === 'TAK', d: day_(r[2]) };
  });
  rows_(EV, EHEAD, u.key).forEach(function (r) {
    if (r[1] === 'pominięcie') skips.push({ id: tid_(r[2]), d: day_(r[3]), typ: String(r[4]) }); else if (r[1] === 'przerwana sesja') early++;
  });
  return { name: u.name, code: u.code, level: u.level, mode: u.mode, attempts: attempts, feel: feel, skips: skips, early: early, days: Object.keys(days).filter(String),
    lesson: u.lesson || c.lesson, poolN: c.poolN, pool: u.pool.length ? { ids: u.pool, since: u.since, lesson: u.lesson || c.lesson } : null, settings: u.settings, last: stamp_(u.last), mv: u.mv, meet: u.mv ? smeets_(u) : [] };
}

function login_(d, c) {
  var u = auth_(d); if (u.error) return { ok: 0, error: u.error };
  return { ok: 1, today: today_(), state: state_(u, c) };
}

// Zapis zdarzeń z kolejki przeglądarki. Każde ma własny identyfikator (uid), więc ponowne wysłanie paczki po
// zerwanym połączeniu niczego nie dubluje. Rodzaje: attempt, feel, skip, early, pool, settings.
function sync_(d, c) {
  var u = auth_(d); if (u.error) return { ok: 0, error: u.error, relogin: 1 };
  var items = (d.items || []).slice(0, 300);
  return withLock_(function () {
    var seen = {}, now = new Date(), today = today_(), saved = 0, A = [], F = [], E = [], PM = [];
    [[ATT, AHEAD], [FEEL, FHEAD], [EV, EHEAD], [POMS, PHEAD]].forEach(function (x) { rows_(x[0], x[1], u.key).forEach(function (r) { seen[String(r[x[0] === ATT ? AUID : x[1].length - 1])] = 1; }); });
    var fs = sh_(FEEL), frows = rows_(FEEL, FHEAD, u.key);
    var cache = CacheService.getScriptCache(); // pula i ustawienia nie mają własnego wiersza: ich identyfikatory pamięta pamięć podręczna
    items.forEach(function (it) { if ((it.k === 'pool' || it.k === 'settings') && cache.get('uid_' + clean_(it.uid, 40))) seen[clean_(it.uid, 40)] = 1; });
    items.forEach(function (it) {
      var uid = clean_(it.uid, 40), id = tid_(it.id), day = day_(it.d) || today;
      if (!uid || seen[uid]) return;
      if (it.k === 'attempt' && id) {
        A.push([u.code, id, day, Number(it.ts) || now.getTime(), Math.max(0, Number(it.p) || 0), Math.max(1, Number(it.pkt) || 1), Number(it.dt) || '', Math.max(0, Math.min(3, Number(it.h) || 0)), clean_(it.diag, 300), uid, Math.max(0, Math.min(3, Math.round(Number(it.c) || 0))) || '', (TRYB.hasOwnProperty(String(it.tr)) ? TRYB[it.tr] : '')]);
      } else if (it.k === 'feel' && id && FEELS[it.f]) {
        var row = [u.code, id, day, FEELS[it.f], (it.r || []).map(function (x) { return clean_(x, 20); }).join('; '), clean_(it.note, 300), Number(it.p) || 0, Math.max(1, Number(it.pkt) || 1), clean_(it.diag, 300), 'NIE', uid];
        var old = frows.filter(function (r) { return tid_(r[1]) === id; })[0];
        if (old) fs.getRange(old.row, 1, 1, FHEAD.length).setValues(qsecRows_([row])); else F.push(row);
      } else if ((it.k === 'skip' && id) || it.k === 'early') {
        E.push([u.code, it.k === 'skip' ? 'pominięcie' : 'przerwana sesja', id, day, clean_(it.typ, 20), uid]);
      } else if (it.k === 'pom' && /^[a-z]{2,20}$/.test(String(it.t))) {
        PM.push([u.code, day, String(it.t), Math.max(1, Math.min(3600, Math.round(Number(it.s) || 0))), PSRC[it.src] ? it.src : 'menu', tid_(it.id), uid]);
      } else if (it.k === 'pool') {
        cache.put('uid_' + uid, '1', 21600);
        var ids = (it.ids || []).map(tid_).filter(String).slice(0, 20);
        if (ids.length) sh_(USERS).getRange(u.row, 9, 1, 3).setValues(qsecRows_([[day_(it.lesson) || u.lesson || '', ids.join('; '), day]]));
      } else if (it.k === 'settings') {
        cache.put('uid_' + uid, '1', 21600);
        sh_(USERS).getRange(u.row, 12).setValue(qsecCell_(JSON.stringify(it.v || {}).slice(0, 2000)));
      } else return;
      seen[uid] = 1; saved++;
    });
    [[ATT, A, AHEAD], [FEEL, F, FHEAD], [EV, E, EHEAD], [POMS, PM, PHEAD]].forEach(function (x) {
      if (x[1].length) { var s = sh_(x[0]); s.getRange(s.getLastRow() + 1, 1, x[1].length, x[2].length).setValues(qsecRows_(x[1])); }
    });
    if (saved) sh_(USERS).getRange(u.row, 8).setValue(qsecCell_(now));
    return { ok: 1, saved: saved };
  });
}

// ---------- prowadzący ----------
function teachers_() {
  var s = sh_(TCH), last = s.getLastRow(), out = [];
  if (last < 2) return out;
  s.getRange(2, 1, last - 1, THEAD.length).getValues().forEach(function (r, i) {
    var login = String(r[0] || '').trim().toLowerCase(); if (!login) return;
    out.push({ row: i + 2, login: login, name: clean_(r[1], 60), pin: String(r[2]).replace(/^'/, '').trim(), on: String(r[3]).toUpperCase() !== 'NIE', email: clean_(r[4], 120),
      created: stamp_(r[5]), last: stamp_(r[6]), lesson: day_(r[7]), poolN: Number(r[8]) || 0, note: String(r[9] || '') });
  });
  return out;
}
// ustawienia domyślne nauczyciela (data lekcji, liczba zadań w puli) zastępują ustawienia właściciela
function tcfg_(login, c) {
  if (!login) return c;
  var t = teachers_().filter(function (x) { return x.login === login; })[0]; if (!t) return c;
  var o = {}; for (var k in c) o[k] = c[k];
  if (t.lesson) o.lesson = t.lesson; if (t.poolN) o.poolN = Math.max(3, Math.min(20, t.poolN));
  return o;
}
function who_(d, c) {
  var cache = CacheService.getScriptCache(), fails = Number(cache.get('pin_fail') || 0);
  if (fails >= 10) return { error: 'Zbyt wiele błędnych PIN-ów. Spróbuj ponownie za 10 minut.' };
  var login = String(d.login || '').trim().toLowerCase(), pin = String(d.pin || '').trim();
  if (!login) {
    if (!c.pin) return { error: 'Nie ustawiono PIN-u prowadzącego (arkusz, karta Sterowanie).' };
    if (pin === c.pin) return { role: 'owner', login: '', name: 'właściciel' };
  } else {
    var t = teachers_().filter(function (x) { return x.login === login; })[0];
    if (t && t.on && t.pin && pin === t.pin) { sh_(TCH).getRange(t.row, 7).setValue(qsecCell_(new Date())); return { role: 'teacher', login: t.login, name: t.name }; }
    if (t && !t.on && pin === t.pin) return { error: 'Twoje konto jest wyłączone. Skontaktuj się z właścicielem Q Matura.' };
  }
  cache.put('pin_fail', String(fails + 1), 600); return { error: 'pin' };
}
function mine_(me, u) { return me.role === 'owner' || u.teacher === me.login; }
function roster_(c, me) {
  var us = users_().filter(function (u) { return mine_(me, u); }), att = rows_(ATT, AHEAD), fl = rows_(FEEL, FHEAD), n = {}, f = {};
  att.forEach(function (r) { var k = ckey_(r[0]); n[k] = (n[k] || 0) + 1; });
  fl.forEach(function (r) { var k = ckey_(r[0]); if (!quiet_(r[3]) && String(r[9]).toUpperCase() !== 'TAK') f[k] = (f[k] || 0) + 1; });
  return us.map(function (u) { return { code: u.code, name: u.name, level: u.level, mode: u.mode, on: u.on, last: stamp_(u.last), attempts: n[u.key] || 0, open: f[u.key] || 0, lesson: u.lesson || tcfg_(u.teacher, c).lesson, note: u.note, teacher: u.teacher, mv: u.mv }; });
}
function tlist_() { return teachers_().map(function (t) { return { login: t.login, name: t.name, on: t.on, email: t.email, created: t.created, last: t.last }; }); }
function newPin_() { var p = ''; for (var i = 0; i < 6; i++) p += Math.floor(Math.random() * 10); return p; }
function slug_(s) {
  var m = { 'ą': 'a', 'ć': 'c', 'ę': 'e', 'ł': 'l', 'ń': 'n', 'ó': 'o', 'ś': 's', 'ź': 'z', 'ż': 'z' };
  var w = String(s).toLowerCase().replace(/[ąćęłńóśźż]/g, function (x) { return m[x]; }).replace(/[^a-z ]/g, '').trim().split(/\s+/);
  return (w.length > 1 ? w[0].charAt(0) + w[w.length - 1] : w[0] || 'nauczyciel').slice(0, 20);
}
// Statystyki dla właściciela: surowe sumy (zadanie × nauczyciel, tydzień × nauczyciel, powody zgłoszeń).
// Przypisanie zadań do działów i wykresy liczy przeglądarka – serwer nie zna treści zadań.
function stats_(c) {
  var us = users_(), byKey = {}, T = {}, now = new Date(), wk = function (d) { var x = new Date(d + 'T12:00:00'); x.setDate(x.getDate() - ((x.getDay() + 6) % 7)); return Utilities.formatDate(x, Session.getScriptTimeZone(), 'yyyy-MM-dd'); };
  us.forEach(function (u) { byKey[u.key] = u; var t = u.teacher || ''; T[t] = T[t] || { students: 0, active7: 0, attempts: 0, a7: 0, a30: 0, got: 0, max: 0, hints: 0, open: 0, levels: { PP: 0, PR: 0 } }; T[t].students++; T[t].levels[u.level]++; });
  var tasks = {}, weeks = {}, last = {}, d7 = Utilities.formatDate(new Date(now.getTime() - 7 * 864e5), Session.getScriptTimeZone(), 'yyyy-MM-dd'), d30 = Utilities.formatDate(new Date(now.getTime() - 30 * 864e5), Session.getScriptTimeZone(), 'yyyy-MM-dd');
  rows_(ATT, AHEAD).forEach(function (r) {
    var u = byKey[ckey_(r[0])], id = tid_(r[1]); if (!u || !id) return;
    var t = u.teacher || '', d = day_(r[2]), p = Number(r[4]) || 0, m = Math.max(1, Number(r[5]) || 1), g = T[t];
    g.attempts++; g.got += p; g.max += m; if (Number(r[7]) > 0) g.hints++;
    if (d >= d7) { g.a7++; last[u.key] = 1; } if (d >= d30) g.a30++;
    var k = id + '|' + t; tasks[k] = tasks[k] || [0, 0, 0]; tasks[k][0]++; tasks[k][1] += p; tasks[k][2] += m;
    var w = wk(d) + '|' + t; weeks[w] = (weeks[w] || 0) + 1;
  });
  Object.keys(last).forEach(function (k) { T[byKey[k].teacher || ''].active7++; });
  var reasons = {};
  rows_(FEEL, FHEAD).forEach(function (r) {
    var u = byKey[ckey_(r[0])]; if (!u || r[3] === FEELS.ok) return; var t = u.teacher || '';
    if (r[3] === FEELS.slip) { T[t].slips = (T[t].slips || 0) + 1; return; }
    if (String(r[9]).toUpperCase() !== 'TAK') T[t].open++;
    String(r[4] || '').split(';').map(function (x) { return x.trim(); }).filter(String).forEach(function (x) { var k = x + '|' + t; reasons[k] = (reasons[k] || 0) + 1; });
  });
  var pom = {}, pst = {};
  rows_(POMS, PHEAD).forEach(function (r) {
    var u = byKey[ckey_(r[0])], tool = String(r[2]); if (!u || !/^[a-z]{2,20}$/.test(tool)) return; var k = tool + '|' + (u.teacher || ''), src = PSRC[r[4]] ? String(r[4]) : 'menu';
    var o = pom[k] = pom[k] || { n: 0, s: 0, st: 0, zadanie: 0, menu: 0, ciekawostka: 0, d7: 0 }; o.n++; o.s += Number(r[3]) || 0; o[src]++; if (day_(r[1]) >= d7) o.d7++;
    if (!pst[k + '|' + u.key]) { pst[k + '|' + u.key] = 1; o.st++; }
  });
  return { teachers: T, tasks: tasks, weeks: weeks, reasons: reasons, pom: pom, names: tlist_(), today: today_() };
}
// Spotkania i konsultacje: termin, czas trwania, płatność. Prowadzący widzi spotkania swoich uczniów (właściciel – wszystkie).
function hhmm_(v) {
  if (v instanceof Date) return Utilities.formatDate(v, Session.getScriptTimeZone(), 'HH:mm');
  var m = String(v || '').replace(/^'/, '').match(/^(\d{1,2}):(\d{2})/); return m && +m[1] < 24 && +m[2] < 60 ? ('0' + m[1]).slice(-2) + ':' + m[2] : '';
}
function meets_(me, key) {
  var mineK = {}; users_().forEach(function (u) { if (mine_(me, u)) mineK[u.key] = u.name; });
  return rows_(MEET, MHEAD, key).filter(function (r) { return ckey_(r[0]) in mineK && r[9]; }).map(function (r) {
    return { id: String(r[9]), code: String(r[0]).trim(), name: mineK[ckey_(r[0])], date: day_(r[1]), time: hhmm_(r[2]), dur: Number(r[3]) || 0,
      kind: String(r[4]) === 'konsultacje' ? 'konsultacje' : 'spotkanie', paid: String(r[5]).toUpperCase() === 'TAK', note: String(r[6] || ''), teacher: String(r[7] || ''),
      st: mst_(r[10]), opts: opts_(r[11]), snote: String(r[12] || ''), sat: stamp_(r[13]) };
  }).sort(function (a, b) { return (a.date + a.time) < (b.date + b.time) ? -1 : 1; });
}
function mst_(v) { v = String(v || '').trim().toLowerCase(); return MST[v] ? v : ''; }
// termin „RRRR-MM-DD GG:MM” (godzina może być pusta); lista najwyżej 3 terminów, bez powtórzeń
function slot_(x) {
  var t = String(x || '').trim(), o = typeof x === 'object' && x ? x : { date: t.slice(0, 10), time: t.slice(11) };
  var d = day_(o.date), t = hhmm_(o.time); return d ? (d + (t ? ' ' + t : '')) : '';
}
function opts_(v) {
  var seen = {}; return (Array.isArray(v) ? v : String(v || '').split(';')).map(slot_).filter(function (x) { if (!x || seen[x]) return false; seen[x] = 1; return true; }).slice(0, 3);
}
// spotkania widoczne dla ucznia: od dziś w przód oraz otwarte prośby; bez płatności i notatek prowadzącego
function smeets_(u) {
  var t0 = today_();
  return rows_(MEET, MHEAD, u.key).filter(function (r) { return r[9] && (day_(r[1]) >= t0 || mst_(r[10]) === 'prośba' || mst_(r[10]) === 'nie pasuje'); }).map(function (r) {
    return { id: String(r[9]), date: day_(r[1]), time: hhmm_(r[2]), dur: Number(r[3]) || 0, kind: String(r[4]) === 'konsultacje' ? 'konsultacje' : 'spotkanie', st: mst_(r[10]), opts: opts_(r[11]), snote: String(r[12] || '') };
  }).sort(function (a, b) { return (a.date + a.time) < (b.date + b.time) ? -1 : 1; });
}
// uczeń odpowiada na termin: ok (pasuje), pick (wybiera jeden z terminów), no (nie pasuje + własne propozycje), ask (prosi o spotkanie)
function smeet_(d) {
  var u = auth_(d); if (u.error) return { ok: 0, error: u.error };
  if (!u.mv) return { ok: 0, error: 'Spotkania ustala z Tobą prowadzący.' };
  var op = String(d.op || ''), note = clean_(d.note, 300);
  return withLock_(function () {
    var s = sh_(MEET);
    if (op === 'ask') {
      var o = opts_(d.opts); if (!o.length) return { ok: 0, error: 'Podaj przynajmniej jeden termin.' };
      if (smeets_(u).filter(function (m) { return m.st === 'prośba'; }).length >= 2) return { ok: 0, error: 'Masz już dwie prośby czekające na odpowiedź.' };
      var prev = rows_(MEET, MHEAD, u.key).filter(function (r) { return r[9]; }).pop(), dur = prev && DURS.indexOf(Number(prev[3])) >= 0 ? Number(prev[3]) : 60;
      var mid = 'M' + new Date().getTime().toString(36) + Math.floor(Math.random() * 1e4).toString(36);
      s.appendRow(qsecRow_([u.code, "'" + o[0].slice(0, 10), "'" + o[0].slice(11), dur, u.mode === 'konsultacje' ? 'konsultacje' : 'spotkanie', 'NIE', '', u.teacher, new Date(), mid, 'prośba', o.join('; '), note, new Date()]));
      return { ok: 1, meet: smeets_(u) };
    }
    var r = rows_(MEET, MHEAD, u.key).filter(function (x) { return String(x[9]) === String(d.id); })[0];
    if (!r) return { ok: 0, error: 'Nie ma takiego spotkania.' };
    var set = function (col, v) { s.getRange(r.row, col).setValue(qsecCell_(v)); };
    if (op === 'ok') { set(11, 'pasuje'); set(12, ''); set(13, note); }
    else if (op === 'pick') {
      var all = [slot_({ date: day_(r[1]), time: hhmm_(r[2]) })].concat(mst_(r[10]) === 'do wyboru' ? opts_(r[11]) : []), p = slot_(d.slot);
      if (all.indexOf(p) < 0) return { ok: 0, error: 'Tego terminu nie ma na liście.' };
      set(2, "'" + p.slice(0, 10)); set(3, "'" + p.slice(11)); set(11, 'pasuje'); set(12, ''); set(13, note);
    } else if (op === 'no') {
      var o2 = opts_(d.opts); if (!o2.length && !note) return { ok: 0, error: 'Podaj termin, który Ci pasuje, albo napisz kilka słów.' };
      set(11, 'nie pasuje'); set(12, o2.join('; ')); set(13, note);
    } else if (op === 'cancel' && mst_(r[10]) === 'prośba') s.deleteRow(r.row);
    else return { ok: 0, error: 'Nieznana operacja.' };
    if (op !== 'cancel') s.getRange(r.row, 14).setValue(new Date());
    return { ok: 1, meet: smeets_(u) };
  });
}
// usuwa podane wiersze karty, od dołu, łącząc sąsiednie wiersze w jeden zakres (mniej wywołań arkusza)
// Arkusz Google nie pozwala usunąć wszystkich wierszy pod nagłówkiem, więc w razie potrzeby najpierw dokłada pusty wiersz.
function delRows_(s, rows) {
  rows = rows.slice().sort(function (a, b) { return b - a; });
  if (rows.length && s.getMaxRows() <= rows.length + 1) s.insertRowsAfter(s.getMaxRows(), 1);
  for (var i = 0; i < rows.length;) {
    var j = i; while (j + 1 < rows.length && rows[j + 1] === rows[j] - 1) j++;
    s.deleteRows(rows[j], j - i + 1); i = j + 1;
  }
  return rows.length;
}
function meetRow_(me, id) { return rows_(MEET, MHEAD).filter(function (r) { return String(r[9]) === String(id); })[0]; }
function admin_(d, c) {
  var me = who_(d, c); if (me.error) return { ok: 0, error: me.error };
  var op = d.op, owner = me.role === 'owner';
  if (op === 'load') { var cc = tcfg_(me.login, c); return { ok: 1, title: c.title, lesson: cc.lesson, poolN: cc.poolN, students: roster_(c, me), me: me, teachers: owner ? tlist_() : [], meetings: meets_(me) }; }
  if (op === 'meetings') return { ok: 1, meetings: meets_(me) };
  if (op === 'student') {
    var u = users_().filter(function (x) { return x.key === ckey_(d.code); })[0];
    return u && mine_(me, u) ? { ok: 1, today: today_(), state: state_(u, c), pom: rows_(POMS, PHEAD, u.key).map(function (r) { return { t: String(r[2]), d: day_(r[1]), s: Number(r[3]) || 0, src: String(r[4]), id: tid_(r[5]) }; }) } : { ok: 0, error: 'Nie ma ucznia o tym kodzie.' };
  }
  if (op === 'stats') return owner ? { ok: 1, stats: stats_(c) } : { ok: 0, error: 'Statystyki zbiorcze widzi tylko właściciel.' };
  if (op === 'survey') return owner ? { ok: 1, survey: surveyStats_() } : { ok: 0, error: 'Wyniki ankiety widzi tylko właściciel.' };
  if (op === 'opowLoad') {
    if (!owner) return { ok: 0, error: 'Korektę opowieści prowadzi tylko właściciel.' };
    var rev = {};
    rows_(OPW, OHEAD).forEach(function (r) { var k = oid_(r[0]); if (k) rev[k] = { h: String(r[1]), d: day_(r[2]) }; });
    return { ok: 1, rev: rev };
  }
  if (op === 'opowSet') {
    if (!owner) return { ok: 0, error: 'Korektę opowieści prowadzi tylko właściciel.' };
    var id = oid_(d.id), hh = String(d.h || '').replace(/[^a-z0-9]/g, '').slice(0, 12);
    if (!id || (d.on && !hh)) return { ok: 0, error: 'Nieprawidłowe zadanie.' };
    return withLock_(function () {
      var s = sh_(OPW), row = (rows_(OPW, OHEAD).filter(function (r) { return String(r[0]) === id; })[0] || {}).row;
      if (d.on) {
        var r = qsecRow_([id, hh, today_()]);
        if (row) s.getRange(row, 1, 1, 3).setValues([r]); else s.appendRow(r);
      } else if (row) s.deleteRow(row);
      return { ok: 1, id: id, on: d.on ? 1 : 0, h: d.on ? hh : '', d: d.on ? today_() : '' };
    });
  }
  return withLock_(function () {
    if (op === 'add') {
      var name = clean_(d.name, 60); if (name.length < 2) return { ok: 0, error: 'Podaj imię ucznia.' };
      var keys = {}; users_().forEach(function (x) { keys[x.key] = 1; });
      var code; do { code = newCode_(); } while (keys[ckey_(code)]);
      sh_(USERS).appendRow(qsecRow_([code, name, d.level === 'PR' ? 'PR' : 'PP', d.mode === 'konsultacje' ? 'konsultacje' : 'kurs', 'TAK', '', new Date(), '', '', '', '', '', '', me.role === 'owner' ? clean_(d.teacher, 40).toLowerCase() : me.login]));
      return { ok: 1, code: code, students: roster_(c, me) };
    }
    if (op === 'set') {
      var u2 = users_().filter(function (x) { return x.key === ckey_(d.code); })[0]; if (!u2 || !mine_(me, u2)) return { ok: 0, error: 'Nie ma ucznia o tym kodzie.' };
      var s = sh_(USERS);
      if (d.name !== undefined) s.getRange(u2.row, 2).setValue(qsecCell_(clean_(d.name, 60)));
      if (d.level !== undefined) s.getRange(u2.row, 3).setValue(qsecCell_(d.level === 'PR' ? 'PR' : 'PP'));
      if (d.mode !== undefined) s.getRange(u2.row, 4).setValue(qsecCell_(d.mode === 'konsultacje' ? 'konsultacje' : 'kurs'));
      if (d.on !== undefined) s.getRange(u2.row, 5).setValue(qsecCell_(d.on ? 'TAK' : 'NIE'));
      if (d.lesson !== undefined) s.getRange(u2.row, 9).setValue(qsecCell_(day_(d.lesson)));
      if (d.pool !== undefined) s.getRange(u2.row, 10, 1, 2).setValues(qsecRows_([[(d.pool || []).map(tid_).filter(String).slice(0, 20).join('; '), today_()]]));
      if (d.note !== undefined) s.getRange(u2.row, 13).setValue(qsecCell_(String(d.note).slice(0, 1000)));
      if (d.teacher !== undefined && owner) s.getRange(u2.row, 14).setValue(qsecCell_(clean_(d.teacher, 40).toLowerCase()));
      if (d.mv !== undefined) s.getRange(u2.row, 15).setValue(qsecCell_(d.mv ? 'TAK' : 'NIE'));
      return { ok: 1, students: roster_(c, me) };
    }
    if (op === 'defaults') {
      if (!owner) {
        var t = teachers_().filter(function (x) { return x.login === me.login; })[0];
        if (d.lesson !== undefined) sh_(TCH).getRange(t.row, 8).setValue(qsecCell_(day_(d.lesson)));
        if (d.poolN !== undefined) sh_(TCH).getRange(t.row, 9).setValue(qsecCell_(Math.max(3, Math.min(20, Number(d.poolN) || 8))));
        var ct = tcfg_(me.login, c); return { ok: 1, lesson: ct.lesson, poolN: ct.poolN, students: roster_(c, me) };
      }
      if (d.lesson !== undefined) setCfg_('Data najbliższej lekcji (domyślna)', day_(d.lesson));
      if (d.poolN !== undefined) setCfg_('Liczba zadań w puli tygodnia', Math.max(3, Math.min(20, Number(d.poolN) || 8)));
      var c2 = cfg_(); return { ok: 1, lesson: c2.lesson, poolN: c2.poolN, students: roster_(c2, me) };
    }
    if (op === 'addTeacher' && owner) {
      var nm = clean_(d.name, 60); if (nm.length < 3) return { ok: 0, error: 'Podaj imię i nazwisko nauczyciela.' };
      var have = {}; teachers_().forEach(function (x) { have[x.login] = 1; });
      var base = slug_(nm), lg = base, i = 2; while (have[lg]) lg = base + (i++);
      var pin = newPin_();
      sh_(TCH).appendRow(qsecRow_([lg, nm, "'" + pin, 'TAK', clean_(d.email, 120), new Date(), '', '', '', '']));
      return { ok: 1, login: lg, pin: pin, teachers: tlist_() };
    }
    if (op === 'setTeacher' && owner) {
      var tt = teachers_().filter(function (x) { return x.login === String(d.tlogin || '').toLowerCase(); })[0]; if (!tt) return { ok: 0, error: 'Nie ma takiego nauczyciela.' };
      var res = { ok: 1 };
      if (d.on !== undefined) sh_(TCH).getRange(tt.row, 4).setValue(qsecCell_(d.on ? 'TAK' : 'NIE'));
      if (d.newPin) { res.pin = newPin_(); sh_(TCH).getRange(tt.row, 3).setValue(qsecCell_("'" + res.pin)); }
      res.teachers = tlist_(); return res;
    }
    if (op === 'meetAdd') {
      var um = users_().filter(function (x) { return x.key === ckey_(d.code); })[0]; if (!um || !mine_(me, um)) return { ok: 0, error: 'Nie ma ucznia o tym kodzie.' };
      var md = day_(d.date); if (!md) return { ok: 0, error: 'Podaj datę spotkania.' };
      var dur = Number(d.dur); if (DURS.indexOf(dur) < 0) return { ok: 0, error: 'Czas spotkania: 15, 30, 45, 60 albo 90 minut.' };
      var mid = 'M' + new Date().getTime().toString(36) + Math.floor(Math.random() * 1e4).toString(36);
      var mo = opts_(d.opts).filter(function (x) { return x !== slot_({ date: md, time: d.time }); });
      sh_(MEET).appendRow(qsecRow_([um.code, "'" + md, "'" + hhmm_(d.time), dur, d.kind === 'konsultacje' ? 'konsultacje' : 'spotkanie', d.paid ? 'TAK' : 'NIE', clean_(d.note, 300), um.teacher, new Date(), mid, mo.length ? 'do wyboru' : '', mo.join('; '), '', '']));
      return { ok: 1, id: mid, meetings: meets_(me) };
    }
    if (op === 'meetSet') {
      var mr = meetRow_(me, d.id), uo = mr && users_().filter(function (x) { return x.key === ckey_(mr[0]); })[0];
      if (!mr || !uo || !mine_(me, uo)) return { ok: 0, error: 'Nie ma takiego spotkania.' };
      if (d.del) sh_(MEET).deleteRow(mr.row);
      else {
        if (d.paid !== undefined) sh_(MEET).getRange(mr.row, 6).setValue(qsecCell_(d.paid ? 'TAK' : 'NIE'));
        if (d.date !== undefined && day_(d.date)) sh_(MEET).getRange(mr.row, 2).setValue(qsecCell_("'" + day_(d.date)));
        if (d.time !== undefined) sh_(MEET).getRange(mr.row, 3).setValue(qsecCell_("'" + hhmm_(d.time)));
        if (d.dur !== undefined && DURS.indexOf(Number(d.dur)) >= 0) sh_(MEET).getRange(mr.row, 4).setValue(Number(d.dur));
        if (d.note !== undefined) sh_(MEET).getRange(mr.row, 7).setValue(qsecCell_(clean_(d.note, 300)));
        // prowadzący przyjmuje termin zaproponowany przez ucznia albo zmienia datę: ustalone, propozycje znikają
        if (d.accept !== undefined) { var ac = slot_(d.accept); if (ac) { sh_(MEET).getRange(mr.row, 2, 1, 2).setValues(qsecRows_([["'" + ac.slice(0, 10), "'" + ac.slice(11)]])); d.clearSt = 1; } }
        if (d.clearSt || (d.date !== undefined && mst_(mr[10]) !== 'do wyboru')) sh_(MEET).getRange(mr.row, 11, 1, 2).setValues(qsecRows_([['', '']]));
      }
      return { ok: 1, meetings: meets_(me) };
    }
    if (op === 'discussed') {
      var ud = users_().filter(function (x) { return x.key === ckey_(d.code); })[0]; if (!ud || !mine_(me, ud)) return { ok: 0, error: 'Nie ma ucznia o tym kodzie.' };
      var key = ckey_(d.code), ids = (d.ids || []).map(tid_), fs = sh_(FEEL), k = 0;
      rows_(FEEL, FHEAD, key).forEach(function (r) { if (ids.indexOf(tid_(r[1])) >= 0) { fs.getRange(r.row, 10).setValue(qsecCell_('TAK')); k++; } });
      return { ok: 1, marked: k };
    }
    // Usunięcie ucznia (prawo do usunięcia danych): wiersz z karty Uczniowie oraz wszystkie jego wiersze z kart Próby, Zgłoszenia,
    // Zdarzenia, Pomoce i Spotkania. Ankieta jest anonimowa i nie ma powiązania z uczniem, więc zostaje bez zmian.
    // Zabezpieczenie: żądanie musi powtórzyć kod ucznia w polu confirm. Dane zostają jeszcze w kopiach zapasowych (BK_KEEP tygodni).
    if (op === 'delStudent') {
      var ux = users_().filter(function (x) { return x.key === ckey_(d.code); })[0]; if (!ux || !mine_(me, ux)) return { ok: 0, error: 'Nie ma ucznia o tym kodzie.' };
      if (ckey_(d.confirm) !== ux.key) return { ok: 0, error: 'Aby usunąć ucznia, wpisz jego kod.' };
      var gone = {};
      [[ATT, AHEAD], [FEEL, FHEAD], [EV, EHEAD], [POMS, PHEAD], [MEET, MHEAD]].forEach(function (x) {
        gone[x[0]] = delRows_(sh_(x[0]), rows_(x[0], x[1], ux.key).map(function (r) { return r.row; }));
      });
      delRows_(sh_(USERS), [ux.row]);
      return { ok: 1, removed: gone, students: roster_(c, me), meetings: meets_(me) };
    }
    return { ok: 0, error: 'Nieznana operacja' };
  });
}

function doGet(e) {
  var p = e.parameter || {}, c = cfg_();
  if (p.action === 'config') return json_({ ok: 1, title: c.title, google: c.google });
  return json_({ ok: 0, error: 'unknown action' });
}
// ---------- ankieta ----------
// Kod ucznia służy tylko do sprawdzenia, że ankietę wypełnia uczestnik kursu; nie jest zapisywany przy odpowiedziach.
// Jedna ankieta na ucznia w miesiącu: we właściwościach skryptu leży lista skrótów (kod + miesiąc), niepowiązana z wierszami.
function hsh_(s) { var h = 2166136261; for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = (h * 16777619) >>> 0; } return h.toString(36); }
function month_() { return today_().slice(0, 7); }
function survey_(d) {
  var u = auth_(d); if (u.error) return { ok: 0, error: u.error };
  var a = (d.a || []).slice(0, ANKN).map(function (x) { return Math.round(Number(x)); });
  if (a.length !== ANKN || a.some(function (x) { return !(x >= 1 && x <= 5); })) return { ok: 0, error: 'Zaznacz odpowiedź przy każdym stwierdzeniu.' };
  var cache = CacheService.getScriptCache(), hk = 'ank_h_' + Math.floor(Date.now() / 3600000), hn = Number(cache.get(hk) || 0);
  if (hn >= 40) return { ok: 0, error: 'Teraz wpływa wiele ankiet. Spróbuj za godzinę.' };
  return withLock_(function () {
    var m = month_(), P = PropertiesService.getScriptProperties(), pk = 'ank_' + m, done = String(P.getProperty(pk) || '').split(',').filter(String), me = hsh_(u.key + '|' + m);
    if (done.indexOf(me) >= 0) return { ok: 1, again: 1 };
    var s = sh_(ANK), last = s.getLastRow(), at = last + 1;
    if (last >= 2) { var r = 1 + Math.floor(Math.random() * last); s.insertRowAfter(r); at = r + 1; }
    s.getRange(at, 1, 1, ANKHEAD.length).setValues(qsecRows_([["'" + m, clean_(d.v, 5)].concat(a, [clean_(d.t1, 500), clean_(d.t2, 500), Utilities.getUuid ? Utilities.getUuid() : String(Math.random()).slice(2)])]));
    done.push(me); P.setProperty(pk, done.join(','));
    cache.put(hk, String(hn + 1), 3600);
    return { ok: 1 };
  });
}
// Zestawienie dla właściciela: średnie, wynik SUS (0–100) i odpowiedzi otwarte w losowej kolejności; poniżej 3 ankiet – tylko liczba.
function surveyStats_() {
  var rows = rows_(ANK, ANKHEAD).filter(function (r) { return Number(r[2]) >= 1; }), n = rows.length;
  if (n < 3) return { n: n };
  var mean = [], sus = [], txt = [[], []], months = {};
  for (var j = 0; j < ANKN; j++) mean.push(rows.reduce(function (t, r) { return t + (Number(r[2 + j]) || 0); }, 0) / n);
  rows.forEach(function (r) {
    var x = 0; for (var j = 0; j < 10; j++) { var v = Number(r[2 + j]) || 3; x += j % 2 === 0 ? v - 1 : 5 - v; } sus.push(x * 2.5);
    var mo = r[0] instanceof Date ? Utilities.formatDate(r[0], Session.getScriptTimeZone(), 'yyyy-MM') : String(r[0]).replace(/^'/, '').slice(0, 7); months[mo] = (months[mo] || 0) + 1;
    [15, 16].forEach(function (k, i) { var t = String(r[k] || '').trim(); if (t) txt[i].push(t); });
  });
  txt.forEach(function (L) { for (var i = L.length - 1; i > 0; i--) { var k = Math.floor(Math.random() * (i + 1)), t = L[i]; L[i] = L[k]; L[k] = t; } });
  return { n: n, mean: mean, sus: sus.sort(function (a, b) { return a - b; }), months: months, plus: txt[0], minus: txt[1] };
}

function doPost(e) {
  var qg = qsecGate_(e); if (qg) return json_(qg);
  return doPostApp_(e);
}
function doPostApp_(e) {
  // Po przeniesieniu do bazy QUOZ arkusz jest już tylko raportem: stary serwer niczego nie zapisuje (zapis zginąłby
  // przy nocnym pobraniu raportu), a strona z nowym adresem prosi o odświeżenie.
  if (PropertiesService.getScriptProperties().getProperty('QUOZ_PRZENIESIONO'))
    return json_({ ok: 0, relogin: 1, error: 'Q Matura działa już pod nowym adresem. Odśwież stronę (zamknij i otwórz aplikację ponownie).' });
  try {
    var d = JSON.parse(e.postData.contents), c = cfg_();
    if (d.type === 'login') return json_(login_(d, c));
    if (d.type === 'sync') return json_(sync_(d, c));
    if (d.type === 'admin') return json_(admin_(d, c));
    if (d.type === 'survey') return json_(survey_(d));
    if (d.type === 'meet') return json_(smeet_(d));
  } catch (err) { return json_({ ok: 0, error: String(err && err.message || err) }); }
  return json_({ ok: 0, error: 'unknown type' });
}

// ---------- menu arkusza ----------
function onOpen() {
  SpreadsheetApp.getUi().createMenu('Q Matura')
    .addItem('Przygotuj arkusz i ustaw PIN…', 'setup')
    .addItem('Dodaj ucznia…', 'addStudentUi')
    .addItem('Dodaj nauczyciela…', 'addTeacherUi')
    .addSeparator()
    .addItem('Kopia zapasowa: zrób teraz', 'backupNowUi')
    .addItem('Kopia zapasowa: włącz co tydzień', 'backupOn')
    .addItem('Kopia zapasowa: wyłącz', 'backupOff')
    .addSeparator()
    .addItem('QUOZ: połącz z bazą (adres i tokeny)…', 'quozSetup')
    .addItem('QUOZ: przenieś dane do bazy', 'quozImport')
    .addItem('QUOZ: pobierz raport z bazy teraz', 'quozExportUi')
    .addItem('QUOZ: pobieraj raport co noc', 'quozNightlyOn')
    .addItem('QUOZ: nie pobieraj raportu co noc', 'quozNightlyOff')
    .addToUi();
}
function setup() {
  ensure_();
  var ui = SpreadsheetApp.getUi(), r = ui.prompt('PIN prowadzącego (do panelu #admin):');
  if (r.getSelectedButton() !== ui.Button.OK || !clean_(r.getResponseText(), 20)) return;
  setCfg_('PIN prowadzącego', clean_(r.getResponseText(), 20));
  ui.alert('Gotowe. Arkusz ma karty Sterowanie, Uczniowie, Próby, Zgłoszenia i Zdarzenia, PIN jest zapisany.');
}
function addStudentUi() {
  ensure_();
  var ui = SpreadsheetApp.getUi(), r = ui.prompt('Imię i nazwisko ucznia:');
  if (r.getSelectedButton() !== ui.Button.OK || clean_(r.getResponseText(), 60).length < 2) return;
  var res = withLock_(function () {
    var keys = {}; users_().forEach(function (x) { keys[x.key] = 1; });
    var code; do { code = newCode_(); } while (keys[ckey_(code)]);
    sh_(USERS).appendRow(qsecRow_([code, clean_(r.getResponseText(), 60), 'PP', 'kurs', 'TAK', '', new Date(), '', '', '', '', '', '', '']));
    return code;
  });
  ui.alert('Kod ucznia: ' + res + '\nUczeń wpisuje go raz na stronie Q Matura (albo otwiera link matura/?k=' + ckey_(res) + ').');
}

function addTeacherUi() {
  ensure_();
  var ui = SpreadsheetApp.getUi(), r = ui.prompt('Imię i nazwisko nauczyciela:');
  if (r.getSelectedButton() !== ui.Button.OK || clean_(r.getResponseText(), 60).length < 3) return;
  var res = admin_({ op: 'addTeacher', name: r.getResponseText(), pin: cfg_().pin }, cfg_());
  ui.alert(res.ok ? 'Login: ' + res.login + '\nPIN: ' + res.pin + '\nNauczyciel wchodzi na stronę Q Matura z dopiskiem #admin.' : res.error);
}

// ---------- przeniesienie do bazy QUOZ (Supabase) ----------
// Tokeny generuje ten skrypt i trzyma we właściwościach skryptu; właściciel wkleja je raz w Supabase
// (Edge Functions → Secrets: QUOZ_IMPORT_TOKEN, QUOZ_EXPORT_TOKEN). Dane idą z arkusza prosto do bazy.
var QZ_SHEETS = [SET, USERS, TCH, ATT, FEEL, EV, POMS, MEET, ANK, OPW];
function qzToken_() { var a = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789', o = ''; for (var i = 0; i < 40; i++) o += a.charAt(Math.floor(Math.random() * a.length)); return o; }
function quozSetup() {
  var ui = SpreadsheetApp.getUi(), P = PropertiesService.getScriptProperties();
  var r = ui.prompt('Adres serwera Q Matury w QUOZ', 'np. https://abcdefgh.supabase.co/functions/v1/qmatura', ui.ButtonSet.OK_CANCEL);
  if (r.getSelectedButton() !== ui.Button.OK) return;
  var url = String(r.getResponseText()).trim();
  if (!/^https:\/\/[a-z0-9]+\.supabase\.co\/functions\/v1\/qmatura$/.test(url)) { ui.alert('To nie wygląda na adres serwera Q Matury w Supabase.'); return; }
  P.setProperty('QUOZ_URL', url);
  if (!P.getProperty('QUOZ_IMPORT_TOKEN')) P.setProperty('QUOZ_IMPORT_TOKEN', qzToken_());
  if (!P.getProperty('QUOZ_EXPORT_TOKEN')) P.setProperty('QUOZ_EXPORT_TOKEN', qzToken_());
  ui.alert('Adres zapisany. Teraz w Supabase: projekt quoz → Edge Functions → Secrets → „Add new secret” i dodaj dwa sekrety:\n\n' +
    'QUOZ_IMPORT_TOKEN = ' + P.getProperty('QUOZ_IMPORT_TOKEN') + '\n\nQUOZ_EXPORT_TOKEN = ' + P.getProperty('QUOZ_EXPORT_TOKEN') +
    '\n\nTokenów nie wysyłaj nikomu. Po przeniesieniu danych sekret QUOZ_IMPORT_TOKEN można w Supabase usunąć.');
}
function qzCell_(v) { return v instanceof Date ? Utilities.formatDate(v, Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm:ss') : v; }
function quozSheets_() {
  var out = {};
  QZ_SHEETS.forEach(function (n) { var s = sh_(n); if (s && s.getLastRow() >= 1) out[n] = s.getRange(1, 1, s.getLastRow(), s.getLastColumn()).getValues().map(function (r) { return r.map(qzCell_); }); });
  return out;
}
function qzCall_(type, extra) {
  var P = PropertiesService.getScriptProperties(), url = P.getProperty('QUOZ_URL'), tok = P.getProperty(type === 'import' ? 'QUOZ_IMPORT_TOKEN' : 'QUOZ_EXPORT_TOKEN');
  if (!url || !tok) throw new Error('Najpierw użyj „QUOZ: połącz z bazą”.');
  var o = { type: type, token: tok }; for (var k in extra) o[k] = extra[k];
  var r = UrlFetchApp.fetch(url, { method: 'post', contentType: 'text/plain;charset=utf-8', payload: JSON.stringify(o), muteHttpExceptions: true });
  var d; try { d = JSON.parse(r.getContentText()); } catch (e) { throw new Error('Serwer odpowiedział nieoczekiwanie (HTTP ' + r.getResponseCode() + ').'); }
  if (!d.ok) throw new Error(d.error === 'token' ? 'Serwer nie przyjął tokenu. Sprawdź sekrety w Supabase.' : d.error);
  return d;
}
function quozImport() {
  var ui = SpreadsheetApp.getUi();
  if (ui.alert('Przenieść dane Q Matury do bazy QUOZ?', 'Po przeniesieniu ten arkusz przestaje przyjmować zapisy uczniów i staje się raportem. ' +
    'Zrób to tuż przed zmianą adresu serwera w aplikacji.', ui.ButtonSet.OK_CANCEL) !== ui.Button.OK) return;
  try {
    backupNow();
    var d = qzCall_('import', { sheets: quozSheets_() });
    PropertiesService.getScriptProperties().setProperty('QUOZ_PRZENIESIONO', Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm'));
    ui.alert('Dane przeniesione (kopia arkusza jest w folderze „Kopie”).\n' + JSON.stringify(d.imported) + '\n\nArkusz nie przyjmuje już zapisów. Raport z bazy pobierzesz z menu QUOZ.');
  } catch (e) { ui.alert('Przeniesienie nie powiodło się: ' + e.message); }
}
// Raport: karty arkusza nadpisane danymi z bazy (bez karty Sterowanie). Tylko po przeniesieniu, żeby nie zatrzeć żywych danych.
function quozExport() {
  if (!PropertiesService.getScriptProperties().getProperty('QUOZ_PRZENIESIONO')) throw new Error('Raport pobiera się dopiero po przeniesieniu danych do bazy.');
  var d = qzCall_('export', {}), ss = SpreadsheetApp.getActive(), n = 0;
  Object.keys(d.sheets).forEach(function (name) {
    if (name === SET) return;
    var rows = d.sheets[name], s = sh_(name) || ss.insertSheet(name), w = Math.max(rows[0].length, s.getLastColumn(), 1);
    if (s.getLastRow()) s.getRange(1, 1, s.getLastRow(), w).clearContent();
    rows = rows.map(function (r) { while (r.length < rows[0].length) r.push(''); return r; });
    s.getRange(1, 1, rows.length, rows[0].length).setValues(qsecRows_(rows)); s.setFrozenRows(1); n += rows.length - 1;
  });
  setCfg_('Raport z bazy QUOZ', Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm'));
  return n;
}
function quozExportUi() { try { SpreadsheetApp.getUi().alert('Raport pobrany: ' + quozExport() + ' wierszy.'); } catch (e) { SpreadsheetApp.getUi().alert(e.message); } }
function quozNightly() { quozExport(); }
function quozNightlyOff() { var n = 0; ScriptApp.getProjectTriggers().forEach(function (t) { if (t.getHandlerFunction() === 'quozNightly') { ScriptApp.deleteTrigger(t); n++; } }); SpreadsheetApp.getUi().alert(n ? 'Nocne pobieranie raportu wyłączone.' : 'Nocne pobieranie nie było włączone.'); }
function quozNightlyOn() {
  ScriptApp.getProjectTriggers().forEach(function (t) { if (t.getHandlerFunction() === 'quozNightly') ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('quozNightly').timeBased().everyDays(1).atHour(4).create();
  SpreadsheetApp.getUi().alert('Raport z bazy będzie pobierany codziennie ok. 4:00.');
}

// Kopia całego arkusza trafia do podfolderu „Kopie” w folderze, w którym leży arkusz (np. Q/Q Matura/Kopie).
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
