// Quiz sezonu 2026: serwer w Apps Script (arkusz "Quiz 2026 – wyniki").
// Karty arkusza: Sterowanie, Pytania, Kategorie, Odpowiedzi, Odpowiedzi live, Ranking, Historia wyników.

var LIVE = 'Odpowiedzi live';
var NAMES = 'Pseudonimy';   // rezerwacje pseudonimów: Gra, Klucz, Pseudonim, Kod urządzenia, Czas

// Klucz pseudonimu: bez rozróżniania wielkości liter i nadmiarowych spacji.
function nkey_(n) { return String(n).trim().toLowerCase().replace(/\s+/g, ' '); }

// Rezerwacja pseudonimu w danej grze ('free' w trybie dowolnym, id gry na żywo).
// Ten sam kod urządzenia może wracać; inny kod dostaje taken=1.
function claim_(scope, name, tok, uid) {
  var lock = LockService.getScriptLock(); lock.waitLock(8000);
  try { return claimCore_(scope, name, tok, uid); } finally { lock.releaseLock(); }
}
function claimCore_(scope, name, tok, uid) {
  var key = nkey_(name);
  if (!key) return { ok: 0 };
  {
    var s = sh_(NAMES);
    if (!s) { s = SpreadsheetApp.getActive().insertSheet(NAMES); s.appendRow(qsecRow_(['Gra', 'Klucz', 'Pseudonim', 'Kod urządzenia', 'Czas', 'Dane uczestnika (niewidoczne na ekranie)'])); s.setFrozenRows(1); }
    var last = s.getLastRow();
    if (last >= 2) {
      var rows = s.getRange(2, 1, last - 1, 4).getValues();
      for (var i = 0; i < rows.length; i++) {
        if (String(rows[i][0]) === scope && String(rows[i][1]) === key) {
          if (String(rows[i][3]) !== String(tok)) return { ok: 0, taken: 1 };
          if (uid) s.getRange(i + 2, 6).setValue(qsecCell_(String(uid).slice(0, 60)));
          return { ok: 1 };
        }
      }
    }
    s.appendRow(qsecRow_([scope, key, String(name).trim().slice(0, 20), String(tok), new Date(), uid ? String(uid).slice(0, 60) : '']));
    return { ok: 1 };
  }
}

function sh_(name) { return SpreadsheetApp.getActive().getSheetByName(name); }

function cfg_() {
  var rows = sh_('Sterowanie').getRange('A2:B80').getValues(), c = {};
  rows.forEach(function (r) { if (r[0] !== '') c[String(r[0]).trim()] = r[1]; });
  var open = c['Odblokowane pytania (tryb dowolny)'];
  return {
    mode: c['Tryb gry'] === 'Na żywo' ? 'live' : (String(c['Tryb gry'] || '').indexOf('Głosowanie') === 0 ? 'poll' : 'free'),
    pset: String(c['Zestaw głosowań i opinii'] || 'Wszystkie').trim() || 'Wszystkie',
    category: String(c['Kategoria do gry'] || 'Wszystkie'),
    time: Number(c['Czas na pytanie (s)']) || 20,
    phone: String(c['Telefon w trybie na żywo pokazuje'] || '').indexOf('Tylko') === 0 ? 'buttons' : 'full',
    open: (c['Gra z przerwami'] === 'Nie' || open === '' || String(open).toLowerCase() === 'wszystkie') ? 999 : Number(open) || 0,
    pin: String(c['PIN prowadzącego'] === undefined ? '' : c['PIN prowadzącego']),
    change: c['Zmiana odpowiedzi w czasie pytania'] === 'Tak',
    folder: (function (v) { v = String(v || '').trim(); var m = v.match(/folders\/([\w-]+)/); return m ? m[1] : v; })(c['Folder ze zdjęciami i nagraniami (link lub ID)']),
    nq: (function (v) { var n = Number(v); return (v === '' || v === undefined || isNaN(n) || n <= 0) ? 0 : n; })(c['Liczba pytań w quizie']),
    breaks: c['Gra z przerwami'] !== 'Nie',
    breakText: String(c['Tekst na planszy podczas przerwy'] || 'Za chwilę wracamy do gry…'),
    logo: String(c['Logo (nazwa pliku z folderu lub adres)'] || '').trim(),
    palette: String(c['Paleta kolorów'] || '').trim(),
    idOn: c['Dane uczestnika (opcjonalne)'] === 'Włączone',
    idLabel: String(c['Etykieta pola danych uczestnika'] || 'Imię i nazwisko lub nr indeksu'),
    idInfo: String(c['Informacja przy polu danych'] || 'Nie wyświetlamy tego na ekranie. Podaj, jeśli chcesz być uwzględniony w nagrodach.'),
    freeLimit: (function (v) { return (v === '' || v === undefined || String(v).toLowerCase().indexOf('bez') === 0) ? 999 : (Number(v) || 999); })(c['Tryb dowolny: limit prób']),
    freeBest: String(c['Tryb dowolny: zasada punktów'] || '').indexOf('Tylko') !== 0,
    random: c['Losowa kolejność pytań'] === 'Tak',
    freeRank: c['Tryb dowolny: ranking po grze'] !== 'Nie',
    streak: c['Bonus za serię poprawnych odpowiedzi'] === 'Tak',
    teams: String(c['Drużyny (nazwy po przecinku)'] || '').split(/[,;\n]/).map(function (x) { return x.trim().slice(0, 30); }).filter(function (x) { return x; }).slice(0, 12),
    teamAvg: String(c['Wynik drużyny'] || '').indexOf('Suma') !== 0,
    peer: c['Ponowne głosowanie (peer instruction)'] === 'Tak',
    round: (function (v) { var n = Number(v); return isNaN(n) || n <= 0 ? 0 : Math.floor(n); })(c['Runda quizu']),
    freeFrom: toDate_(c['Tryb dowolny: otwarty od']),
    freeTo: toDate_(c['Tryb dowolny: otwarty do']),
    title: String(c['Nazwa quizu'] || 'Quiz żeglarski').trim(),
    sub: c.hasOwnProperty('Podtytuł (np. nazwa wydarzenia)') ? String(c['Podtytuł (np. nazwa wydarzenia)']).trim() : 'Podsumowanie Sezonu 2026',
    gp: c['Grand Prix'] === 'Włączone',
    gpName: String(c['Nazwa sezonu Grand Prix'] || 'Grand Prix'),
    gpN: Number(c['Liczba pytań w rundzie']) || 5,
    gpPool: String(c['Pula pytań (kategoria)'] || 'Wszystkie'),
    gpLimit: (function (v) { return (v === '' || v === undefined || String(v).toLowerCase().indexOf('bez') === 0) ? 999 : (Number(v) || 999); })(c['Limit prób w rundzie']),
    gpBest: String(c['Zasada punktów'] || '').indexOf('Tylko') !== 0
  };
}

// Pytania aktywne, z wybranej kategorii. id = numer wiersza w arkuszu.
// Pytania do gry: cała kategoria albo jej losowy wybór (Losowa kolejność pytań = Tak),
// przycięte do liczby pytań w quizie. Ten sam seed daje ten sam zestaw i kolejność.
function pick_(c, seedStr) {
  var list = questions_(c.category);
  if (c.random) {
    var s = 0, str = String(seedStr) + '|' + c.category, i;
    for (i = 0; i < str.length; i++) s = (s * 31 + str.charCodeAt(i)) % 4294967296;
    function rnd() { s = (s * 1664525 + 1013904223) % 4294967296; return s / 4294967296; }
    for (i = list.length - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)), t = list[i]; list[i] = list[j]; list[j] = t; }
  }
  var off = (c.round && c.nq) ? (c.round - 1) * c.nq : 0;   // Runda quizu: kolejna paczka pytań
  return list.slice(off, off + (c.nq || 999));
}
// Seed trybu dowolnego: wszyscy w danej sesji (okno „otwarty od” albo dany dzień) dostają ten sam zestaw.
function freeSeed_(c) {
  return c.freeFrom ? c.freeFrom.getTime() : Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyyMMdd');
}

function questions_(category) {
  var s = sh_('Pytania'), last = s.getLastRow();
  if (last < 2) return [];
  var rows = s.getRange(2, 1, last - 1, QCOLS).getValues(), out = [];
  rows.forEach(function (r, k) {
    if (!r[1] || String(r[7]).toUpperCase() !== 'TAK') return;
    if (category && category !== 'Wszystkie' && String(r[0]) !== category) return;
    var kind = kind_(r[11]), q = { id: k + 2, cat: String(r[0]), q: String(r[1]).trim(), kind: kind,
      typ: String(r[8] || 'Tekst').trim(), src: String(r[9] || '').trim(), cap: String(r[10] || '').trim(), expl: String(r[12] || '').trim() };
    if (kind === 'num') {
      q.val = num_(r[13]); q.tol = Math.abs(num_(r[14])) || 0; q.o = []; q.c = -1;
      if (!isFinite(q.val)) return;
    } else {
      q.o = kind === 'tf' ? [String(r[2] || 'Prawda'), String(r[3] || 'Fałsz')] : [r[2], r[3], r[4], r[5]].map(String);
      q.c = 'ABCD'.indexOf(String(r[6]).trim().toUpperCase());
      if (q.c < 0 || q.c >= q.o.length) return;
    }
    out.push(q);
  });
  return out;
}

// Kolumny karty Pytania: A Kategoria, B Pytanie, C–F odpowiedzi A–D, G Poprawna, H Aktywne, I Typ (multimedia),
// J Źródło, K Podpis, L Rodzaj odpowiedzi, M Wyjaśnienie, N Wartość poprawna (Liczba), O Tolerancja (Liczba)
var QCOLS = 15;
var QHEAD = ['Rodzaj odpowiedzi (A–D / Prawda/Fałsz / Liczba)', 'Wyjaśnienie po odpowiedzi', 'Wartość poprawna (Liczba)', 'Tolerancja (Liczba)'];
function kind_(v) { v = String(v || '').toLowerCase(); return v.indexOf('prawda') >= 0 ? 'tf' : (v.indexOf('liczb') >= 0 ? 'num' : 'choice'); }
function num_(v) { if (typeof v === 'number') return v; var s = String(v === undefined || v === null ? '' : v).replace(/\s/g, '').replace(',', '.'); return s === '' ? NaN : Number(s); }

// Punkty za odpowiedź: 500 za poprawność + do 500 za szybkość. Liczba: poprawna, gdy błąd ≤ tolerancja;
// im bliżej wartości dokładnej, tym więcej punktów (na granicy tolerancji połowa).
function score_(q, ans, ms, time) {
  var speed = Math.max(0, 1 - ms / (time * 1000)), ok = 0, f = 0;
  if (q.kind === 'num') {
    var x = num_(ans);
    if (isFinite(x)) { var err = Math.abs(x - q.val); if (err <= q.tol + 1e-9) { ok = 1; f = q.tol > 0 ? 1 - 0.5 * err / q.tol : 1; } }
  } else if (Number(ans) === q.c) { ok = 1; f = 1; }
  return { ok: ok, pts: ok ? Math.round(f * (500 + 500 * speed)) : 0 };
}
// Pytanie wysyłane do przeglądarki; reveal = z poprawną odpowiedzią i wyjaśnieniem.
function pubQ_(q, c, reveal) {
  var md = mediaFor_(q, c), o = { id: q.id, q: q.q, o: q.o, kind: q.kind, cat: q.cat, typ: q.typ, img: md.img, audio: md.audio };
  if (reveal) { o.c = q.c; o.cap = q.cap || md.auto || ''; o.expl = q.expl; if (q.kind === 'num') { o.val = q.val; o.tol = q.tol; } }
  return o;
}

function questionById_(id) {
  var all = questions_('Wszystkie'), i;
  for (i = 0; i < all.length; i++) if (all[i].id === id) return all[i];
  return null;
}

// ======================= ZDJĘCIA I MUZYKA =======================
// Nazwa pliku (z rozszerzeniem lub bez) -> id, z folderu na Dysku Google. Cache 5 min.
function folderMap_(c) {
  if (!c.folder) return {};
  var cache = CacheService.getScriptCache(), hit = cache.get('fm');
  if (hit) return JSON.parse(hit);
  var m = {};
  try {
    var f = DriveApp.getFolderById(c.folder);
    try { f.setSharing(DriveApp.Access.ANYONE_WITH_LINK, DriveApp.Permission.VIEW); } catch (e) {}
    var it = f.getFiles();
    while (it.hasNext()) {
      var x = it.next(), n = x.getName().toLowerCase(), b = n.replace(/\.[^.]+$/, '');
      m[n] = x.getId(); if (!m[b]) m[b] = x.getId();
    }
  } catch (e) {}
  cache.put('fm', JSON.stringify(m), 300);
  return m;
}

// Telefony nie są zalogowane na konto właściciela: plik musi być dostępny dla każdego z linkiem.
function ensurePublic_(id) {
  try {
    var f = DriveApp.getFileById(id), a = f.getSharingAccess();
    if (a !== DriveApp.Access.ANYONE_WITH_LINK && a !== DriveApp.Access.ANYONE) f.setSharing(DriveApp.Access.ANYONE_WITH_LINK, DriveApp.Permission.VIEW);
    return '';
  } catch (e) { return 'Nie udało się udostępnić pliku publicznie: ' + e; }
}

// Adres zdjęcia / dźwięku dla pytania; fragmenty muzyki szuka w iTunes. Wynik w cache 6 h.
function mediaFor_(q, c) {
  if (!q.src || q.typ === 'Tekst') return {};
  var cache = CacheService.getScriptCache(), ck = 'm|' + q.typ + '|' + q.src, hit = cache.get(ck);
  if (hit) return JSON.parse(hit);
  var out = {}, src = q.src, id = folderMap_(c)[src.toLowerCase()] || null;
  if (!id) { var mm = src.match(/\/d\/([\w-]{10,})|[?&]id=([\w-]{10,})/); if (mm) id = mm[1] || mm[2]; }
  if (id) { var w = ensurePublic_(id); if (w) out.warn = w; }
  if (q.typ === 'Zdjęcie') {
    if (id) out.img = 'https://lh3.googleusercontent.com/d/' + id + '=w1600';
    else if (/^https?:/i.test(src)) out.img = src;
  } else if (q.typ === 'Muzyka') {
    if (id) out.audio = 'https://drive.google.com/uc?export=download&id=' + id;
    else if (/^https?:/i.test(src)) out.audio = src;
    else {
      var term = src.replace(/[–—\-]+/g, ' ').replace(/\s+/g, ' ').trim(), cs = ['PL', 'US'];
      for (var ci = 0; ci < cs.length && !out.audio; ci++) {
        try {
          var r = JSON.parse(UrlFetchApp.fetch('https://itunes.apple.com/search?media=music&entity=song&limit=10&country=' + cs[ci] + '&term=' + encodeURIComponent(term), { muteHttpExceptions: true }).getContentText());
          var t = (r.results || []).filter(function (x) { return x.previewUrl; })[0];
          if (t) { out.audio = t.previewUrl; out.auto = t.artistName + ' – ' + t.trackName; }
          else out.err = 'iTunes: brak wyników dla "' + term + '"';
        } catch (e) { out.err = String(e); }
      }
      if (out.audio) delete out.err;
    }
  }
  if (!out.img && !out.audio && !out.err) out.err = 'Nie znaleziono pliku "' + src + '" w folderze (sprawdź nazwę i pole Folder w Sterowaniu).';
  if ((out.img || out.audio) && !out.warn) cache.put(ck, JSON.stringify(out), 21600);
  return out;
}

// Okno czasowe trybu dowolnego: 'open' | 'before' | 'after' (puste daty = zawsze otwarte)
function freeWindow_(c, graceMs) {
  var now = Date.now(), a = c.freeFrom ? c.freeFrom.getTime() : 0, b = c.freeTo ? c.freeTo.getTime() : 0;
  var status = (a && now < a) ? 'before' : ((b && now > b + (graceMs || 0)) ? 'after' : 'open');
  return { status: status, from: a, to: b };
}

// Wspólne dane wyglądu i ustawień dołączane do odpowiedzi
function withMeta_(o, c) {
  var lg = c.logo ? (mediaFor_({ typ: 'Zdjęcie', src: c.logo }, c).img || '') : '';
  o.title = c.title; o.sub = c.sub; o.logo = lg; o.palette = c.palette; o.brk = c.breakText;
  o.idl = c.idOn ? { label: c.idLabel, info: c.idInfo } : null;
  return o;
}

function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

function getState_() {
  var p = PropertiesService.getScriptProperties().getProperty('state');
  return p ? JSON.parse(p) : { game: 'g0', phase: 'lobby', i: -1, ids: [], startedAt: 0 };
}
function setState_(s) {
  PropertiesService.getScriptProperties().setProperty('state', JSON.stringify(s));
  CacheService.getScriptCache().removeAll(['rk', 'st', 'stfull']);
}

// Ranking gry na żywo, z cache 1,5 s
function liveRows_(game) {
  var s = sh_(LIVE), last = s.getLastRow();
  if (last < 2) return [];
  var rows = s.getRange(2, 1, last - 1, 10).getValues().filter(function (r) { return r[1] === game; });
  // przy zmianie odpowiedzi liczy się ostatni wpis gracza dla danego pytania
  var seen = {}, out = [];
  rows.forEach(function (r) {
    if (Number(r[3]) < 0) { out.push(r); return; }
    var k = String(r[2]) + '|' + r[3];
    if (seen[k] === undefined) { seen[k] = out.length; out.push(r); }
    else if (String(out[seen[k]][4]) !== String(r[4])) out[seen[k]] = r;   // ponowiony zapis tej samej odpowiedzi nie zmienia czasu
  });
  return out;
}
// Bonus za serię: druga z rzędu poprawna odpowiedź +100, trzecia +200 … maksymalnie +500 za pytanie.
function bonus_(n) { return n >= 2 ? Math.min(n - 1, 5) * 100 : 0; }
// Wyniki graczy gry na żywo: punkty, poprawne, drużyna, bieżąca seria i bonus za każde pytanie (lb: {i: bonus}).
function liveScores_(game, streakOn) {
  var by = {}, maxI = -1, rows = liveRows_(game);
  rows.forEach(function (r) {
    var n = String(r[2]), i = Number(r[3]);
    if (!by[n]) by[n] = { name: n, pts: 0, good: 0, team: '', streak: 0, bonus: 0, lb: {}, ans: {} };
    if (i < 0) { if (r[9]) by[n].team = String(r[9]); return; }
    by[n].pts += Number(r[6]) || 0; by[n].good += Number(r[5]) || 0; by[n].ans[i] = Number(r[5]) || 0;
    if (i > maxI) maxI = i;
  });
  var arr = Object.keys(by).map(function (k) {
    var p = by[k], st = 0;
    if (streakOn) for (var i = 0; i <= maxI; i++) {
      if (p.ans[i]) { st++; var b = bonus_(st); if (b) { p.lb[i] = b; p.bonus += b; } } else if (p.ans.hasOwnProperty(i) || i < maxI) st = 0;
    }
    p.streak = st; p.pts += p.bonus; delete p.ans;
    return p;
  });
  return arr.sort(function (a, b) { return b.pts - a.pts; });
}
function ranking_(game, streakOn) {
  var cache = CacheService.getScriptCache(), hit = cache.get('rk');
  if (hit) return JSON.parse(hit);
  var arr = liveScores_(game, streakOn);
  try { cache.put('rk', JSON.stringify(arr), 2); } catch (e) {}
  return arr;
}
// Ranking drużyn: średnia (domyślnie) albo suma punktów członków.
function teamRank_(arr, c) {
  if (!c.teams.length) return null;
  var by = {};
  c.teams.forEach(function (t) { by[t] = { team: t, sum: 0, n: 0 }; });
  arr.forEach(function (p) { if (p.team && by[p.team]) { by[p.team].sum += p.pts; by[p.team].n++; } });
  return Object.keys(by).map(function (k) { var t = by[k]; t.pts = c.teamAvg ? (t.n ? Math.round(t.sum / t.n) : 0) : t.sum; return t; })
    .sort(function (a, b) { return b.pts - a.pts || b.n - a.n; });
}

// ---------- Ranking bieżący (karta Ranking + wykres) i historia gier ----------
var HIST = 'Historia wyników', RANKS = 'Ranking';

function uidMap_(scope) {
  var n = sh_(NAMES), m = {};
  if (!n || n.getLastRow() < 2) return m;
  n.getRange(2, 1, n.getLastRow() - 1, 6).getValues().forEach(function (r) {
    if (String(r[0]) === String(scope) && r[5]) m[String(r[1])] = String(r[5]);
  });
  return m;
}
function liveRank_(game) { return liveScores_(game, cfg_().streak); }   // bez pamięci podręcznej
// Karta Ranking: wiersz 1 tytuł, wiersz 2 nagłówki, od wiersza 3 gracze.
// Kolumny Z:AA (formuły) zasilają wykres, więc ich nie czyścimy.
function writeRankSheet_(title, arr, uids) {
  var s = sh_(RANKS) || SpreadsheetApp.getActive().insertSheet(RANKS);
  s.getRange(1, 1, 300, 6).clearContent();
  s.getRange(1, 1, 2, 5).setValues(qsecRows_([[title, '', '', '', ''], ['Miejsce', 'Pseudonim', 'Punkty', 'Poprawne', 'Dane uczestnika']]));
  var rows = arr.slice(0, 295).map(function (p, i) { return [i + 1, p.name, p.pts, p.good, uids[nkey_(p.name)] || '']; });
  if (rows.length) s.getRange(3, 1, rows.length, 5).setValues(qsecRows_(rows));
}
function updateLiveRank_(c, st) {
  writeRankSheet_('Gra na żywo · ' + c.title + (c.sub ? ' · ' + c.sub : '') + ' · ' +
    Utilities.formatDate(new Date(Number(String(st.game).slice(1)) || Date.now()), Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm'),
    liveRank_(st.game), uidMap_(st.game));
}
// Zapis zakończonej gry na żywo do karty Historia wyników (raz na grę).
function archiveLive_(game, c) {
  if (!game) return 0;
  var props = PropertiesService.getScriptProperties();
  if (props.getProperty('arch_' + game)) return 0;
  var arr = liveRank_(game);
  if (!arr.length) return 0;
  var uids = uidMap_(game), st = getState_(), nq = st.game === game ? st.ids.length : '';
  var s = sh_(HIST);
  if (!s) { s = SpreadsheetApp.getActive().insertSheet(HIST); s.appendRow(qsecRow_(['Data gry', 'Tryb', 'Identyfikator gry', 'Quiz', 'Miejsce', 'Pseudonim', 'Dane uczestnika', 'Punkty', 'Poprawne', 'Liczba pytań'])); s.setFrozenRows(1); }
  var when = new Date(Number(String(game).slice(1)) || Date.now()), quiz = c.title + (c.sub ? ' · ' + c.sub : '');
  var rows = arr.map(function (p, i) { return [when, 'Na żywo', game, quiz, i + 1, p.name, uids[nkey_(p.name)] || '', p.pts, p.good, nq]; });
  s.getRange(s.getLastRow() + 1, 1, rows.length, 10).setValues(qsecRows_(rows));
  props.setProperty('arch_' + game, '1');
  return rows.length;
}
function saveCurrentGame() {
  var n = archiveLive_(getState_().game, cfg_());
  SpreadsheetApp.getUi().alert(n ? 'Zapisano ' + n + ' wyników w karcie "' + HIST + '".' : 'Bieżąca gra jest już zapisana albo nie ma w niej odpowiedzi.');
}

// Wiersze trybu dowolnego bieżącej sesji (od początku okna, jeśli ustawione).
// Kolumny: Czas, Pseudonim, Punkty, Poprawne, Dane uczestnika, Quiz, Próba.
function freeRows_(c) {
  var s = sh_('Odpowiedzi'), last = s.getLastRow();
  if (last < 2) return [];
  var from = c.freeFrom ? c.freeFrom.getTime() : 0;
  return s.getRange(2, 1, last - 1, 7).getValues().map(function (r, i) {
    return { t: r[0] instanceof Date ? r[0].getTime() : 0, name: String(r[1]), key: nkey_(r[1]), pts: Number(r[2]) || 0, good: Number(r[3]) || 0, att: String(r[6] || ('w' + i)) };
  }).filter(function (r) { return r.name && (!from || r.t >= from); });
}
function freeAttempts_(c, key, rows) {
  var seen = {}, out = [];
  (rows || freeRows_(c)).forEach(function (r) { if (r.key === key && !seen[r.att]) { seen[r.att] = 1; out.push(r.att); } });
  return out;
}
// Ranking: w każdej próbie liczy się jej najwyższy (końcowy) wynik;
// potem pierwsza próba albo najlepsza, zależnie od zasady w Sterowaniu.
function freeRanking_(c) {
  c = c || cfg_();
  var by = {};
  freeRows_(c).forEach(function (r) {
    var p = by[r.key] || (by[r.key] = { name: r.name, order: [], att: {} });
    if (!p.att[r.att]) { p.att[r.att] = { pts: r.pts, good: r.good }; p.order.push(r.att); }
    else if (r.pts >= p.att[r.att].pts) p.att[r.att] = { pts: r.pts, good: r.good };
  });
  return Object.keys(by).map(function (k) {
    var p = by[k], pick = p.att[p.order[0]];
    if (c.freeBest) p.order.forEach(function (a) { if (p.att[a].pts > pick.pts) pick = p.att[a]; });
    return { name: p.name, pts: pick.pts, good: pick.good, tries: p.order.length };
  }).sort(function (a, b) { return b.pts - a.pts; });
}

function akey_(st, name, i) { return 'a|' + st.game + '|' + name + '|' + i + ((st.round || 1) > 1 ? '|r' + st.round : ''); }
// Rozkład odpowiedzi: liczby głosów (A–D, Prawda/Fałsz) albo lista wartości (Liczba).
function dist_(q, rows) {
  if (q.kind === 'num') return rows.map(function (r) { return Number(r[4]); }).filter(isFinite).slice(0, 400);
  var d = q.o.map(function () { return 0; });
  rows.forEach(function (r) { var k = Number(r[4]); if (k >= 0 && k < d.length) d[k]++; });
  return d;
}
// Ostatnia odpowiedź każdego gracza w danym głosowaniu (1 albo 2) danego pytania.
function roundRows_(game, i, rnd) {
  var s = sh_(LIVE), last = s.getLastRow(), by = {};
  if (last < 2) return [];
  s.getRange(2, 1, last - 1, 9).getValues().forEach(function (r) {
    if (r[1] === game && Number(r[3]) === i && (Number(r[8]) || 1) === rnd) by[String(r[2])] = r;
  });
  return Object.keys(by).map(function (k) { return by[k]; });
}
function round1Rows_(game, i) { return roundRows_(game, i, 1); }
function stateOut_(p) {
  var c = cfg_(), st = getState_(), out = {
    mode: c.mode, phone: c.phone, time: c.time, change: c.change, title: c.title, sub: c.sub, now: Date.now(),
    game: st.game, phase: st.phase, i: st.i, n: st.ids.length, startedAt: st.startedAt, round: st.round || 1, peer: c.peer
  };
  var q = null;
  if (st.i >= 0 && st.i < st.ids.length && ['question', 'discuss', 'reveal', 'ranking'].indexOf(st.phase) >= 0) {
    q = questionById_(st.ids[st.i]);
    if (q) out.q = pubQ_(q, c, st.phase === 'reveal' || st.phase === 'ranking');
  }
  var rk = ranking_(st.game, c.streak);
  out.streakOn = c.streak; out.teams = c.teams.length ? c.teams : null;
  if (p.name && st.phase === 'question') {   // potwierdzenie dla telefonu: odpowiedź zapisana na serwerze
    var mine = CacheService.getScriptCache().get(akey_(st, String(p.name).slice(0, 20), st.i));
    if (mine !== null) out.mine = Number(mine);
  }
  if (p.name) {
    var pos = -1, me = null;
    rk.forEach(function (r, k) { if (r.name === p.name) { pos = k + 1; me = r; } });
    out.me = me ? { pts: me.pts, good: me.good, place: pos, of: rk.length, team: me.team, streak: me.streak } : null;
    if (me && me.team) {
      var tr = teamRank_(rk, c) || [];
      tr.forEach(function (t, k) { if (t.team === me.team) out.me.tplace = { place: k + 1, of: tr.length, pts: t.pts }; });
    }
    if (me && st.phase === 'reveal') {
      var mine = liveRows_(st.game).filter(function (r) { return String(r[2]) === p.name && Number(r[3]) === st.i; })[0];
      out.last = mine ? { choice: Number(mine[4]), ok: Number(mine[5]), pts: Number(mine[6]), bonus: me.lb[st.i] || 0 } : null;
    }
    if (st.phase === 'discuss') {
      var m1 = liveRows_(st.game).filter(function (r) { return String(r[2]) === p.name && Number(r[3]) === st.i; })[0];
      out.first = m1 ? Number(m1[4]) : null;
    }
  }
  if (p.full) {
    var rows = liveRows_(st.game);
    out.joined = rk.length;
    out.answered = (st.round || 1) > 1 ? roundRows_(st.game, st.i, st.round).length : rows.filter(function (r) { return Number(r[3]) === st.i; }).length;
    if (st.phase === 'lobby') { out.names = rk.map(function (r) { return r.name; }); out.nteam = rk.map(function (r) { return r.team || ''; }); }
    if (c.teams.length && st.phase !== 'lobby') out.trank = teamRank_(rk, c);
    if ((st.phase === 'reveal' || st.phase === 'discuss') && q) {
      out.dist = dist_(q, rows.filter(function (r) { return Number(r[3]) === st.i; }));
      if ((st.round || 1) === 2 || st.phase === 'discuss') out.dist1 = dist_(q, round1Rows_(st.game, st.i));
      if (st.phase === 'discuss') delete out.dist;
    }
    if (st.phase === 'reveal' || st.phase === 'ranking' || st.phase === 'break' || st.phase === 'final') out.rank = rk.slice(0, 10).map(function (r) { return { name: r.name, pts: r.pts, good: r.good, team: r.team, streak: r.streak }; });
    if (c.mode === 'free') out.freerank = freeRanking_(c).slice(0, 10);
  }
  return out;
}


// ======================= GRAND PRIX =======================
var GPA = 'Odpowiedzi GP', GPK = 'Klasyfikacja GP', GPT = 'Terminarz GP';

function toDate_(v) { if (v === '' || v === null || v === undefined) return null; var d = v instanceof Date ? v : new Date(v); return isNaN(d.getTime()) ? null : d; }

// Rundy z terminarza; status wg dat albo wymuszony ('Otwarta'/'Zamknięta')
function rounds_() {
  var s = sh_(GPT); if (!s || s.getLastRow() < 2) return [];
  var now = Date.now(), out = [];
  s.getRange(2, 1, s.getLastRow() - 1, 6).getValues().forEach(function (r) {
    var n = Number(r[0]); if (!n) return;
    var a = toDate_(r[1]), b = toDate_(r[2]), f = String(r[5] || '').trim(), st;
    if (f === 'Otwarta' || f === 'Zamknięta') st = f;
    else if (a && now < a.getTime()) st = 'Zaplanowana';
    else if (b && now > b.getTime()) st = 'Zamknięta';
    else st = 'Otwarta';
    out.push({ n: n, start: a ? a.getTime() : 0, end: b ? b.getTime() : 0, pool: String(r[3] || ''), cnt: Number(r[4]) || 0, status: st });
  });
  return out;
}
function openRound_() {
  var rs = rounds_().filter(function (r) { return r.status === 'Otwarta'; });
  return rs.length ? rs[rs.length - 1] : null;
}
function nextRound_() {
  var rs = rounds_().filter(function (r) { return r.status === 'Zaplanowana'; });
  rs.sort(function (a, b) { return a.start - b.start; });
  return rs[0] || null;
}

// Te same pytania w tej samej kolejności dla wszystkich graczy danej rundy
function roundQuestions_(round, c) {
  var pool = round.pool && round.pool !== 'Wszystkie' ? round.pool : c.gpPool;
  var qs = questions_(pool === 'Wszystkie' ? '' : pool).sort(function (a, b) { return a.id - b.id; });
  var seed = round.n * 7919 + 13;
  function rnd() { seed = (seed * 1664525 + 1013904223) % 4294967296; return seed / 4294967296; }
  for (var i = qs.length - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)), t = qs[i]; qs[i] = qs[j]; qs[j] = t; }
  return qs.slice(0, round.cnt || c.gpN);
}

function gpRows_() {
  var s = sh_(GPA); if (!s || s.getLastRow() < 2) return [];
  return s.getRange(2, 1, s.getLastRow() - 1, 7).getValues();   // czas, runda, klucz, pseudonim, próba, punkty, poprawne
}

function gpRanking_(c) {
  var by = {}, maxRound = 0;
  gpRows_().forEach(function (r) {
    var k = String(r[2]), n = Number(r[1]), pts = Number(r[5]) || 0; if (!k) return;
    if (n > maxRound) maxRound = n;
    var p = by[k] || (by[k] = { name: String(r[3]), key: k, per: {}, total: 0, rounds: 0 });
    if (p.per[n] === undefined) p.per[n] = pts;
    else if (c.gpBest && pts > p.per[n]) p.per[n] = pts;
  });
  var arr = Object.keys(by).map(function (k) {
    var p = by[k]; Object.keys(p.per).forEach(function (n) { p.total += p.per[n]; p.rounds++; }); return p;
  });
  arr.sort(function (a, b) { return b.total - a.total || b.rounds - a.rounds; });
  rounds_().forEach(function (r) { if (r.n > maxRound) maxRound = r.n; });
  arr.maxRound = Math.min(Math.max(maxRound, 1), 20);
  return arr;
}

// Odświeża zakładkę 'Klasyfikacja GP' (czytelną dla prowadzącego i do wykresu)
function writeGpSheet_(c) {
  var arr = gpRanking_(c), m = arr.maxRound, s = sh_(GPK);
  if (!s) s = SpreadsheetApp.getActive().insertSheet(GPK);
  var head = ['Miejsce', 'Pseudonim', 'Suma', 'Rozegrane rundy'], k;
  for (k = 1; k <= m; k++) head.push('Runda ' + k);
  var rows = arr.map(function (p, i) {
    var row = [i + 1, p.name, p.total, p.rounds];
    for (var n = 1; n <= m; n++) row.push(p.per[n] === undefined ? '' : p.per[n]);
    return row;
  });
  s.getRange(1, 1, 200, 24).clearContent();   // kolumny Z:AA (dane wykresu) zostają
  s.getRange(1, 1, 1, head.length).setValues(qsecRows_([head]));
  if (rows.length) s.getRange(2, 1, rows.length, head.length).setValues(qsecRows_(rows));
}

function gpPublic_(c, name) {
  var cache = CacheService.getScriptCache(), hit = cache.get('gprank'), rk;
  if (hit) rk = JSON.parse(hit);
  else {
    rk = gpRanking_(c).slice(0, 30).map(function (p) { return { name: p.name, key: p.key, total: p.total, rounds: p.rounds }; });
    cache.put('gprank', JSON.stringify(rk), 5);
  }
  var out = { on: c.gp, name: c.gpName, title: c.title, sub: c.sub, change: c.change, best: c.gpBest, limit: c.gpLimit, time: c.time, now: Date.now(), rank: rk.slice(0, 20) };
  var r = openRound_(), nx = nextRound_();
  if (c.gp && r) {
    out.round = { n: r.n, end: r.end, start: r.start, count: roundQuestions_(r, c).length };
    if (name) {
      var key = nkey_(name);
      out.tries = gpRows_().filter(function (x) { return Number(x[1]) === r.n && String(x[2]) === key; }).length;
    }
  }
  if (c.gp && !r && nx) out.next = { n: nx.n, start: nx.start };
  if (name) { rk.forEach(function (p, i) { if (p.key === nkey_(name)) out.me = { total: p.total, place: i + 1, rounds: p.rounds, of: rk.length }; }); }
  return out;
}

function gpQuestions_(c, p) {
  var r = openRound_();
  if (!c.gp || !r) return { ok: 0, closed: 1 };
  var qs = roundQuestions_(r, c);
  return { ok: 1, round: r.n, end: r.end, time: c.time, change: c.change,
    questions: qs.map(function (q) { return pubQ_(q, c, false); }) };
}

function gpSubmit_(c, p) {
  var r = openRound_();
  if (!c.gp || !r) return { ok: 0, closed: 1 };
  if (Number(p.round) !== r.n) return { ok: 0, closed: 1 };
  var name = String(p.name || '').trim().slice(0, 20), key = nkey_(name);
  if (!key || !p.tok) return { ok: 0 };
  var lock = LockService.getScriptLock(); lock.waitLock(8000);
  try {
    if (!claimCore_('gp', name, p.tok).ok) return { ok: 0, taken: 1 };
    var rows = gpRows_().filter(function (x) { return Number(x[1]) === r.n && String(x[2]) === key; });
    if (rows.length >= c.gpLimit) return { ok: 0, limit: 1 };
    var qs = roundQuestions_(r, c), a = String(p.a || '').split(','), m = String(p.m || '').split(','), pts = 0, good = 0, det = [], gst = 0;
    qs.forEach(function (q, i) {
      var raw = a[i] === undefined ? '' : String(a[i]), ch = raw === '' ? NaN : num_(raw);
      if (!isFinite(ch)) ch = q.kind === 'num' ? null : -1;
      var ms = Math.min(c.time * 1000, Math.max(0, Number(m[i]) || 0));
      var sc = ch === null ? { ok: 0, pts: 0 } : score_(q, ch, ms, c.time), bon = 0;
      if (sc.ok) { good++; gst++; bon = c.streak ? bonus_(gst) : 0; } else gst = 0;
      pts += sc.pts + bon;
      det.push({ bonus: bon, ch: ch, c: q.c, ok: sc.ok, kind: q.kind, val: q.val, tol: q.tol, expl: q.expl, cap: q.cap || mediaFor_(q, c).auto || '' });
    });
    var s = sh_(GPA);
    if (!s) { s = SpreadsheetApp.getActive().insertSheet(GPA); s.appendRow(qsecRow_(['Czas', 'Runda', 'Klucz', 'Pseudonim', 'Próba', 'Punkty', 'Poprawne'])); s.setFrozenRows(1); }
    s.appendRow(qsecRow_([new Date(), r.n, key, name, rows.length + 1, pts, good]));
    CacheService.getScriptCache().remove('gprank');
    writeGpSheet_(c);
    var rk = gpRanking_(c), place = 0, tot = 0;
    rk.forEach(function (x, i) { if (x.key === key) { place = i + 1; tot = x.total; } });
    return { ok: 1, pts: pts, good: good, n: qs.length, attempt: rows.length + 1, details: det, total: tot, place: place, of: rk.length,
      left: Math.max(0, c.gpLimit - rows.length - 1) };
  } finally { lock.releaseLock(); }
}

// ----- Menu w arkuszu: archiwizacja sezonu i zwalnianie pseudonimów -----
function onOpen() {
  if (qqMoved_()) {   // po przeniesieniu do bazy: raport, wysyłanie treści, koniec sezonu GP, usuwanie gracza, kopie
    SpreadsheetApp.getUi().createMenu('Quiz')
      .addItem('QUOZ: pobierz raport teraz', 'quozReportUi')
      .addItem('QUOZ: wyślij pytania z bieżącej karty…', 'quozSendQ')
      .addItem('QUOZ: wyślij tematy głosowań z bieżącej karty…', 'quozSendP')
      .addItem('Zakończ sezon Grand Prix i zarchiwizuj', 'archiveGp')
      .addItem('Usuń gracza / zwolnij pseudonim…', 'releaseName')
      .addSeparator()
      .addItem('Kopia zapasowa: zrób teraz', 'backupNowUi')
      .addItem('Kopia zapasowa: włącz co tydzień', 'backupOn')
      .addItem('Kopia zapasowa: wyłącz', 'backupOff')
      .addToUi();
    return;
  }
  SpreadsheetApp.getUi().createMenu('Quiz')
    .addItem('Sprawdź pytania ze zdjęciem i muzyką', 'checkMedia')
    .addItem('Zestawienie wyników z danymi uczestników', 'idReport')
    .addItem('Zapisz bieżącą grę na żywo w historii', 'saveCurrentGame')
    .addItem('Zakończ sezon Grand Prix i zarchiwizuj', 'archiveGp')
    .addItem('Usuń gracza / zwolnij pseudonim…', 'releaseName')
    .addSeparator()
    .addItem('Kopia zapasowa: zrób teraz', 'backupNowUi')
    .addItem('Kopia zapasowa: włącz co tydzień', 'backupOn')
    .addItem('Kopia zapasowa: wyłącz', 'backupOff')
    .addSeparator()
    .addItem('QUOZ: połącz z bazą', 'quozSetup')
    .addItem('QUOZ: przenieś dane do bazy', 'quozImport')
    .addToUi();
}
// Jednorazowo uruchom w edytorze (Uruchom), aby nadać zgody na Dysk i adresy zewnętrzne (iTunes).
function authorize() {
  DriveApp.getRootFolder();
  UrlFetchApp.fetch('https://itunes.apple.com/search?term=queen&media=music&limit=1');
  SpreadsheetApp.getActive().getName();
}
function checkMedia() {
  var c = cfg_(), lines = [];
  CacheService.getScriptCache().removeAll(['fm']);
  questions_('Wszystkie').forEach(function (q) {
    if (q.typ === 'Tekst' || !q.src) return;
    var m = mediaFor_(q, c);
    lines.push((m.img || m.audio ? 'OK   ' : 'BŁĄD ') + q.typ + ' · ' + q.src + (m.auto ? ' → ' + m.auto : '') + (m.err ? ' · ' + m.err : '') + (m.warn ? ' · UWAGA: ' + m.warn : ''));
  });
  SpreadsheetApp.getUi().alert(lines.length ? lines.join('\n') : 'Brak aktywnych pytań ze zdjęciem lub muzyką (kolumny Typ i Źródło w zakładce Pytania).');
}
function archiveGp() {
  var ui = SpreadsheetApp.getUi(), c = cfg_();
  if (ui.alert('Zarchiwizować klasyfikację "' + c.gpName + '" i zacząć nowy sezon od zera?', ui.ButtonSet.YES_NO) !== ui.Button.YES) return;
  if (qqMoved_()) {
    try {
      quozReportUi_silent_();
      var ss = SpreadsheetApp.getActive(), dst = sh_(GPK).copyTo(ss);
      dst.setName(('Archiwum GP ' + Utilities.formatDate(new Date(), 'Europe/Warsaw', 'yyyy-MM-dd HH-mm')).slice(0, 90));
      qqCall_('gparch', {}); qqP_().deleteProperty('QQ_AT'); quozReport_();
      ui.alert('Gotowe. Klasyfikacja została skopiowana do nowej zakładki, a sezon w bazie wyzerowany.');
    } catch (e) { ui.alert('Nie udało się: ' + e.message); }
    return;
  }
  archiveCore_(c);
  ui.alert('Gotowe. Klasyfikacja została skopiowana do nowej zakładki, a sezon wyzerowany.');
}
function archiveCore_(c) {
  writeGpSheet_(c);
  var ss = SpreadsheetApp.getActive(), src = sh_(GPK);
  var stamp = Utilities.formatDate(new Date(), 'Europe/Warsaw', 'yyyy-MM-dd HH-mm');
  var dst = src.copyTo(ss); dst.setName(('Archiwum GP ' + stamp).slice(0, 90));
  var a = sh_(GPA); if (a && a.getLastRow() > 1) a.getRange(2, 1, a.getLastRow() - 1, 7).clearContent();
  var n = sh_(NAMES);
  if (n && n.getLastRow() > 1) {
    var rows = n.getRange(2, 1, n.getLastRow() - 1, 6).getValues();
    for (var i = rows.length - 1; i >= 0; i--) if (String(rows[i][0]) === 'gp') n.deleteRow(i + 2);
  }
  writeGpSheet_(c);
  CacheService.getScriptCache().remove('gprank');
}
// Zestawienie: kto (dane niewidoczne na ekranie) ile zdobył punktów
function idReport() {
  var c = cfg_(), n = sh_(NAMES), out = [];
  if (!n || n.getLastRow() < 2) { SpreadsheetApp.getUi().alert('Brak zarejestrowanych uczestników.'); return; }
  var free = {}, gp = {}, live = {}, game = getState_().game;
  freeRanking_(c).forEach(function (r) { free[nkey_(r.name)] = r; });
  gpRanking_(c).forEach(function (r) { gp[r.key] = { pts: r.total, good: '' }; });
  liveRank_(game).forEach(function (r) { live[nkey_(r.name)] = r; });
  n.getRange(2, 1, n.getLastRow() - 1, 6).getValues().forEach(function (r) {
    var scope = String(r[0]), key = String(r[1]), sc = scope === 'free' ? free[key] : (scope === 'gp' ? gp[key] : (scope === game ? live[key] : null));
    var mode = scope === 'free' ? 'Wyzwanie' : (scope === 'gp' ? 'Grand Prix' : (scope === game ? 'Na żywo (bieżąca gra)' : 'Na żywo (wcześniejsza gra)'));
    out.push([mode, String(r[2]), String(r[5] || ''), sc ? (sc.pts !== undefined ? sc.pts : sc.total) : '', sc && sc.good !== undefined ? sc.good : '', r[4]]);
  });
  out.sort(function (a, b) { return a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : (Number(b[3]) || 0) - (Number(a[3]) || 0); });
  var s = sh_('Wyniki imienne') || SpreadsheetApp.getActive().insertSheet('Wyniki imienne');
  s.getRange(1, 1, 400, 6).clearContent();
  s.getRange(1, 1, 1, 6).setValues(qsecRows_([['Tryb', 'Pseudonim', 'Dane uczestnika', 'Punkty', 'Poprawne', 'Rejestracja']]));
  if (out.length) s.getRange(2, 1, out.length, 6).setValues(qsecRows_(out));
  SpreadsheetApp.getUi().alert('Zestawienie zapisano w zakładce "Wyniki imienne" (' + out.length + ' wierszy).');
}
function releaseName() {
  var ui = SpreadsheetApp.getUi(), r = ui.prompt('Jaki pseudonim usunąć (rezerwacja oraz gracz z bieżącej gry na żywo)?');
  if (r.getSelectedButton() !== ui.Button.OK) return;
  if (qqMoved_()) { try { var d = qqCall_('release', { name: r.getResponseText() }); ui.alert('Usunięto wpisów: ' + d.n); } catch (e) { ui.alert('Nie udało się: ' + e.message); } return; }
  ui.alert('Usunięto wpisów: ' + releaseCore_(r.getResponseText()));
}
function releaseCore_(name) {
  var key = nkey_(name), n = sh_(NAMES), cnt = 0, i, rows;
  if (n && n.getLastRow() >= 2) {
    rows = n.getRange(2, 1, n.getLastRow() - 1, 5).getValues();
    for (i = rows.length - 1; i >= 0; i--) if (String(rows[i][1]) === key) { n.deleteRow(i + 2); cnt++; }
  }
  // usuń też gracza z bieżącej gry na żywo (lista w lobby, punkty, odpowiedzi)
  var game = getState_().game, s = sh_(LIVE), cache = CacheService.getScriptCache();
  if (s && s.getLastRow() >= 2) {
    rows = s.getRange(2, 1, s.getLastRow() - 1, 8).getValues();
    for (i = rows.length - 1; i >= 0; i--) {
      if (rows[i][1] === game && nkey_(rows[i][2]) === key) {
        cache.remove('j|' + game + '|' + String(rows[i][2]));
        s.deleteRow(i + 2); cnt++;
      }
    }
  }
  cache.removeAll(['rk', 'st', 'stfull', 'gprank']);
  return cnt;
}

// Motyw świąteczny całego QUOZ (quoz-swieta.js): włącza go prowadzący w panelu #admin, strony pytają o stan akcją „season”.
function seasonOn_() { return PropertiesService.getScriptProperties().getProperty('quoz_swieta') === '1'; }

function doGet(e) {
  var p = e.parameter || {}, action = p.action || '';
  if (action === 'season') return json_({ ok: 1, swieta: seasonOn_() });   // przed cfg_(): bez czytania arkusza
  if (qqMoved_()) return json_({ ok: 0, error: 'Quiz działa już pod nowym adresem. Odśwież stronę.' });
  var c = cfg_();
  if (action === '') return json_({ open: c.open });                        // zgodność ze starą wersją quizu
  if (action === 'config') return json_(withMeta_({ win: freeWindow_(c, 0), mode: c.mode, open: c.open, time: c.time, phone: c.phone, category: c.category, change: c.change, flimit: c.freeLimit, fbest: c.freeBest, frank: c.freeRank, streak: c.streak, teams: c.teams.length ? c.teams : null }, c));
  if (action === 'questions') {
    return json_(withMeta_({ win: freeWindow_(c, 0), time: c.time, open: c.open, change: c.change, questions: pick_(c, freeSeed_(c)).map(function (q) { return pubQ_(q, c, true); }) }, c));
  }
  if (action === 'state') return json_(withMeta_(stateOut_(p), c));
  if (action === 'freerank') {               // tryb dowolny: mój wynik na tle innych graczy
    if (!c.freeRank) return json_({ ok: 0, off: 1 });
    var fr = freeRanking_(c), key = nkey_(p.name || ''), me = null;
    fr.forEach(function (r, k) { if (nkey_(r.name) === key) me = { place: k + 1, of: fr.length, pts: r.pts, good: r.good,
      pct: fr.length > 1 ? Math.round(100 * fr.filter(function (x) { return x.pts < r.pts; }).length / (fr.length - 1)) : 100 }; });
    return json_({ ok: 1, best: c.freeBest, top: fr.slice(0, 10).map(function (r) { return { name: r.name, pts: r.pts }; }), me: me });
  }
  if (action === 'pstate') return json_(withMeta_(pStateOut_(p, c), c));
  if (action === 'gp') return json_(withMeta_(gpPublic_(c, String(p.name || '').slice(0, 20)), c));
  if (action === 'gpquestions') return json_(withMeta_(gpQuestions_(c, p), c));
  if (action === 'gpsubmit' || action === 'claim') { var qg = qsecGate_(e); if (qg) return json_(qg); }
  if (action === 'gpsubmit') return json_(gpSubmit_(c, p));
  if (action === 'claim') {
    var scope = p.scope === 'live' ? getState_().game : (p.scope === 'gp' ? 'gp' : 'free');
    if (!p.tok) return json_({ ok: 0 });
    var cr = claim_(scope, String(p.name || '').slice(0, 20), p.tok, p.id);
    if (cr.ok && scope === 'free') { cr.tries = freeAttempts_(c, nkey_(p.name)).length; cr.limit = c.freeLimit; cr.best = c.freeBest; }
    return json_(cr);
  }
  return json_({ error: 'unknown action' });
}

function doPost(e) {
  var qg = qsecGate_(e); if (qg) return json_(qg);
  return doPostApp_(e);
}
function doPostApp_(e) {
  var d = JSON.parse(e.postData.contents), type = d.type || 'result';
  if (type === 'hit') return json_(hit_(d));                                 // licznik wejść: bez czytania arkusza
  if (qqMoved_()) return json_({ ok: 0, error: 'Quiz działa już pod nowym adresem. Odśwież stronę.' });
  var c = cfg_(), cache = CacheService.getScriptCache();
  if (type === 'result') {                                                   // wynik w trybie dowolnym
    if (freeWindow_(c, 300000).status !== 'open') return json_({ ok: 0, closed: 1 });
    if (d.tok && !claim_('free', String(d.name).slice(0, 20), d.tok).ok) return json_({ ok: 0, taken: 1 });
    var od = sh_('Odpowiedzi'), att = String(d.att || ('x' + Date.now())).slice(0, 24);
    var lk = LockService.getScriptLock(); lk.waitLock(8000);
    try {
      var at = freeAttempts_(c, nkey_(d.name));
      if (at.indexOf(att) < 0 && at.length >= c.freeLimit) return json_({ ok: 0, limit: 1 });
      od.appendRow(qsecRow_([new Date(), String(d.name).slice(0, 20), Number(d.pts), Number(d.good), String(d.id || '').slice(0, 60), c.title + (c.sub ? ' · ' + c.sub : ''), att]));
    } finally { lk.releaseLock(); }
    try { writeRankSheet_('Tryb dowolny · ' + c.title + (c.sub ? ' · ' + c.sub : '') + ' ' + (c.freeBest ? '(najlepszy wynik gracza)' : '(pierwsza próba gracza)'), freeRanking_(c), uidMap_('free')); } catch (e) {}
    return json_({ ok: 1 });
  }
  if (type === 'host' && String(d.cmd || '').charAt(0) === 'p') return json_(pHost_(d, c));
  if (type === 'host') return json_(host_(d, c));
  if (type === 'pvote' || type === 'popin') return json_(pAnswer_(d, c));
  if (type === 'admin') return json_(admin_(d, c));
  var st = getState_(), name = String(d.name || '').slice(0, 20);
  if (!name) return json_({ ok: 0 });
  if (type === 'join') {
    if (!d.tok || !claim_(st.game, name, d.tok).ok) return json_({ ok: 0, taken: 1 });
    if (c.teams.length && c.teams.indexOf(String(d.team || '')) < 0) return json_({ ok: 0, team: 1 });
    if (!cache.get('j|' + st.game + '|' + name)) {
      cache.put('j|' + st.game + '|' + name, '1', 21600);
      var team = c.teams.indexOf(String(d.team || '')) >= 0 ? String(d.team) : '';
      sh_(LIVE).appendRow(qsecRow_([new Date(), st.game, name, -1, -1, 0, 0, 0, '', team]));
      cache.remove('rk');
    }
    return json_({ ok: 1 });
  }
  if (type === 'answer') {
    var i = Number(d.i), choice = num_(d.choice), now = Date.now(), rnd = Number(d.round) || 1;
    if (st.game !== (d.game || st.game) || st.phase !== 'question' || i !== st.i || rnd !== (st.round || 1)) return json_({ ok: 0, late: 1 });
    if (now - st.startedAt > (c.time * 1000) + 2000) return json_({ ok: 0, late: 1 });
    var q = questionById_(st.ids[i]);
    if (!q || !isFinite(choice) || (q.kind !== 'num' && !(choice >= 0 && choice < q.o.length && choice === Math.floor(choice)))) return json_({ ok: 0 });
    var key = akey_(st, name, i);
    // Zapis pod blokadą: równoczesne appendRow bez blokady potrafią nadpisać sobie wiersze.
    // Ponowione wysłanie tej samej odpowiedzi jest potwierdzane (ok), a nie odrzucane.
    var lk = LockService.getScriptLock(); lk.waitLock(10000);
    try {
      var prev = cache.get(key);
      if (prev !== null && Number(prev) === choice) return json_({ ok: 1, dup: 1, choice: choice });
      if (prev !== null && !c.change) return json_({ ok: 0, dup: 1, choice: Number(prev) });
      var ms = Math.min(c.time * 1000, Math.max(Number(d.ms) || 0, now - st.startedAt - 2000, 0));
      var sc = score_(q, choice, ms, c.time);
      sh_(LIVE).appendRow(qsecRow_([new Date(), st.game, name, i, choice, sc.ok, sc.pts, ms, st.round || 1]));
      SpreadsheetApp.flush();
      cache.put(key, String(choice), 21600);   // dopiero po udanym zapisie
      cache.remove('rk');
    } finally { lk.releaseLock(); }
    return json_({ ok: 1, choice: choice });
  }
  return json_({ ok: 0 });
}

function host_(d, c) {
  var pe = qsecPin_(d.pin, c.pin); if (pe) return pe;
  var st = getState_(), now = Date.now(), cmd = d.cmd;
  var lock = LockService.getScriptLock(); lock.waitLock(5000);
  try {
    if (cmd === 'reset') {
      archiveLive_(st.game, c);   // poprzednia gra trafia do historii; odpowiedzi nie są kasowane
      st = { game: 'g' + now, phase: 'lobby', i: -1, ids: [], startedAt: 0 };
    } else if (cmd === 'start') {
      var ids = pick_(c, 'g' + now).map(function (q) { return q.id; });
      if (!ids.length) return { ok: 0, error: 'brak pytań' };
      st.ids = ids; st.i = 0; st.phase = 'question'; st.startedAt = now; st.round = 1;
    } else if (cmd === 'reveal') {
      if (st.phase === 'question' || st.phase === 'discuss') st.phase = 'reveal';
    } else if (cmd === 'discuss') {           // peer instruction: rozkład głosów bez poprawnej odpowiedzi
      if (st.phase === 'question' && (st.round || 1) === 1) st.phase = 'discuss';
    } else if (cmd === 'revote') {            // drugie głosowanie po dyskusji
      if (st.phase === 'discuss') { st.phase = 'question'; st.round = 2; st.startedAt = now; }
    } else if (cmd === 'break') {
      if (st.phase === 'reveal' || st.phase === 'ranking') st.phase = 'break';
    } else if (cmd === 'ranking') {
      if (st.phase === 'reveal') st.phase = 'ranking';
    } else if (cmd === 'next') {
      if (st.i + 1 < st.ids.length) { st.i++; st.phase = 'question'; st.startedAt = now; st.round = 1; }
      else st.phase = 'final';
    } else if (cmd === 'final') {
      st.phase = 'final';
    }
    setState_(st);
  } finally { lock.releaseLock(); }
  try {
    if (cmd === 'reset') writeRankSheet_('Gra na żywo · czekamy na graczy', [], {});
    else if (cmd !== 'start' && cmd !== 'replay') updateLiveRank_(c, st);
    if (st.phase === 'final') archiveLive_(st.game, c);
  } catch (e) {}
  return { ok: 1, phase: st.phase, i: st.i };
}


// ======================= PANEL #admin =======================
// Ustawienia (karta Sterowanie) i pytania (karta Pytania) edytowane z przeglądarki.
// Dostęp: PIN prowadzącego; po 10 błędnych PIN-ach w ciągu 10 minut panel jest blokowany na 10 minut.
var ADM_FIELDS = 15;   // Pytania: kolumny A–O (zob. QCOLS)

function admin_(d, c) {
  var pe = qsecPin_(d.pin, c.pin); if (pe) return pe;
  var op = d.op;
  try {
    if (op === 'load') return admLoad_(c);
    if (op === 'traffic') return traffic_(Number(d.days) || 90);     // tylko odczyt, poza blokadą
    if (op === 'phist') return { ok: 1, sessions: pHistAll_(), title: c.title };
    if (op === 'pexport') return admPExport_(d);
    if (op === 'phname') { var rn = admPHistName_(d); return rn.ok ? { ok: 1, sessions: pHistAll_() } : rn; }
    var lock = LockService.getScriptLock(); lock.waitLock(10000);
    try {
      var r;
      if (op === 'set') r = admSet_(d.changes || []);
      else if (op === 'qsave') r = admQSave_(d);
      else if (op === 'qactive') r = admQActive_(d);
      else if (op === 'qdelete') r = admQShift_(d, 'delete');
      else if (op === 'qmove') r = admQShift_(d, 'move');
      else if (op === 'psave') r = admPSave_(d);
      else if (op === 'pactive') r = admPActive_(d);
      else if (op === 'pdelete') r = admPShift_(d, 'delete');
      else if (op === 'pmove') r = admPShift_(d, 'move');
      else if (op === 'pticket') r = admPTicket_(d);
      else if (op === 'season') { PropertiesService.getScriptProperties().setProperty('quoz_swieta', d.on ? '1' : '0'); r = { ok: 1 }; }
      else return { ok: 0, error: 'Nieznana operacja' };
      if (!r.ok) return r;
    } finally { lock.releaseLock(); }
    return admLoad_(cfg_());
  } catch (e) { return { ok: 0, error: String(e && e.message || e) }; }
}

function admFmt_(v) {
  if (v instanceof Date) return Utilities.formatDate(v, Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm');
  return v === null || v === undefined ? '' : String(v);
}
function admRuleOpts_(rule) {
  if (!rule) return null;
  try {
    var t = String(rule.getCriteriaType()), v = rule.getCriteriaValues(), list = [];
    if (t === 'VALUE_IN_LIST') list = v[0].map(String);
    else if (t === 'VALUE_IN_RANGE') v[0].getValues().forEach(function (r) { r.forEach(function (x) { if (x !== '') list.push(String(x)); }); });
    else return null;
    return { opts: list, strict: !rule.getAllowInvalid() };
  } catch (e) { return null; }
}
function admSettings_() {
  var s = sh_('Sterowanie'), rg = s.getRange('A2:B80'), vals = rg.getValues(), dv = rg.getDataValidations(), out = [], sec = '';
  vals.forEach(function (r, k) {
    var label = String(r[0]).trim();
    if (!label) return;
    if (label.indexOf('▸') === 0) { sec = label.replace(/^▸\s*/, ''); out.push({ section: sec }); return; }
    var o = { label: label, value: admFmt_(r[1]), row: k + 2 }, ru = admRuleOpts_(dv[k][1]);
    if (ru) { o.opts = ru.opts; o.strict = ru.strict; }
    if (/otwarty (od|do)/.test(label)) o.kind = 'datetime';
    if (/^ADRESY/.test(sec)) o.readonly = true;
    out.push(o);
  });
  return out;
}
function admCategories_() {
  var k = sh_('Kategorie'), out = [];
  if (k && k.getLastRow() >= 2) k.getRange(2, 1, k.getLastRow() - 1, 1).getValues().forEach(function (r) { var v = String(r[0]).trim(); if (v && v !== 'Wszystkie') out.push(v); });
  return out;
}
function admQuestions_() {
  var s = sh_('Pytania'), last = s.getLastRow(), out = [];
  if (last < 2) return out;
  s.getRange(2, 1, last - 1, ADM_FIELDS).getValues().forEach(function (r, k) {
    if (r.every(function (x) { return x === ''; })) return;
    out.push({ row: k + 2, v: r.map(admFmt_) });
  });
  return out;
}
function admGameActive_() { var st = getState_(); return ['question', 'reveal', 'ranking', 'break'].indexOf(st.phase) >= 0; }
function admHeaders_() {
  var s = sh_('Pytania'), h = s.getRange(1, 12, 1, QHEAD.length).getValues()[0];
  if (h.some(function (x) { return x === ''; })) s.getRange(1, 12, 1, QHEAD.length).setValues(qsecRows_([QHEAD]));
}
function admLoad_(c) {
  try { admHeaders_(); } catch (e) {}
  var st = getState_(), media = [];
  try { media = Object.keys(folderMap_(c)).filter(function (n) { return /\.[a-z0-9]{2,5}$/.test(n); }).sort(); } catch (e) {}
  return { ok: 1, settings: admSettings_(), categories: admCategories_(), questions: admQuestions_(), media: media,
    topics: admPTopics_(), pgame: (function (ps) { return { phase: ps.phase, i: ps.i, n: ps.ids.length }; })(getP_()), puse: ptopics_(c.pset).map(function (t) { return t.id; }),
    game: { phase: st.phase, i: st.i, n: st.ids.length, active: admGameActive_() },
    use: pick_(c, 'g' + Date.now()).map(function (q) { return q.id; }), random: c.random, title: c.title, sub: c.sub, swieta: seasonOn_(), weakPin: String(c.pin).trim().length < 8 };
}

function admSet_(changes) {
  var all = admSettings_(), by = {};
  all.forEach(function (o) { if (o.label) by[o.label] = o; });
  var s = sh_('Sterowanie');
  for (var i = 0; i < changes.length; i++) {
    var ch = changes[i], o = by[ch.label], v = String(ch.value === undefined ? '' : ch.value).trim();
    if (!o || o.readonly) return { ok: 0, error: 'Nie można zmienić ustawienia: ' + ch.label };
    if (o.strict && o.opts && o.opts.indexOf(v) < 0) return { ok: 0, error: 'Niedozwolona wartość „' + v + '” dla: ' + ch.label };
    if (o.label === 'PIN prowadzącego' && !/^\d{4,12}$/.test(v)) return { ok: 0, error: 'PIN musi mieć od 4 do 12 cyfr (zalecane co najmniej 8).' };
    if (o.kind === 'datetime' && v && !/^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$/.test(v)) return { ok: 0, error: 'Data w formacie RRRR-MM-DD GG:MM: ' + ch.label };
  }
  changes.forEach(function (ch) { s.getRange(by[ch.label].row, 2).setValue(qsecCell_(String(ch.value === undefined ? '' : ch.value).trim())); });
  CacheService.getScriptCache().removeAll(['rk', 'st', 'stfull', 'fm']);
  return { ok: 1 };
}

// Ochrona przed edycją niewłaściwego wiersza: klient przesyła treść pytania, którą widział.
function admCheckRow_(s, row, orig) {
  row = Number(row);
  if (!(row >= 2) || row > s.getLastRow()) return 'Pytanie nie istnieje (wiersz ' + row + ').';
  if (String(s.getRange(row, 2).getValue()) !== String(orig)) return 'Pytanie w wierszu ' + row + ' zmieniło się w międzyczasie. Odśwież listę.';
  return '';
}
function admQSave_(d) {
  var s = sh_('Pytania'), v = (d.v || []).slice(0, ADM_FIELDS).map(function (x) { return String(x === undefined ? '' : x).trim(); });
  while (v.length < ADM_FIELDS) v.push('');
  if (!v[0]) return { ok: 0, error: 'Podaj kategorię.' };
  if (!v[1]) return { ok: 0, error: 'Podaj treść pytania.' };
  var kind = kind_(v[11]);
  v[11] = kind === 'tf' ? 'Prawda/Fałsz' : (kind === 'num' ? 'Liczba' : 'A–D');
  if (kind === 'num') {
    if (!isFinite(num_(v[13]))) return { ok: 0, error: 'Podaj poprawną wartość liczbową.' };
    if (v[14] !== '' && !(num_(v[14]) >= 0)) return { ok: 0, error: 'Tolerancja musi być liczbą nieujemną.' };
    v[13] = String(num_(v[13])); v[14] = v[14] === '' ? '' : String(num_(v[14]));
    v[2] = v[3] = v[4] = v[5] = v[6] = '';
  } else {
    v[13] = v[14] = '';
    if (kind === 'tf') { v[2] = v[2] || 'Prawda'; v[3] = v[3] || 'Fałsz'; v[4] = v[5] = ''; }
    else for (var k = 2; k <= 5; k++) if (!v[k]) return { ok: 0, error: 'Uzupełnij odpowiedź ' + 'ABCD'[k - 2] + '.' };
    v[6] = v[6].toUpperCase();
    if ((kind === 'tf' ? 'AB' : 'ABCD').indexOf(v[6]) < 0 || v[6].length !== 1) return { ok: 0, error: 'Wskaż poprawną odpowiedź.' };
  }
  v[7] = v[7].toUpperCase() === 'NIE' ? 'NIE' : 'TAK';
  if (['Tekst', 'Zdjęcie', 'Muzyka'].indexOf(v[8]) < 0) v[8] = 'Tekst';
  if (v[8] !== 'Tekst' && !v[9]) return { ok: 0, error: 'Pytanie typu ' + v[8] + ' wymaga źródła (plik, adres albo „wykonawca – tytuł”).' };
  var row = Number(d.row) || 0;
  if (row) { var e = admCheckRow_(s, row, d.orig); if (e) return { ok: 0, error: e }; }
  else {
    var after = Number(d.after) || 0;
    if (after >= 2 && after < s.getLastRow()) {
      if (admGameActive_()) return { ok: 0, error: 'W trakcie gry na żywo nowe pytanie można dodać tylko na końcu listy.' };
      s.insertRowAfter(after); row = after + 1;
    } else row = s.getLastRow() + 1;
  }
  // tekst zaczynający się od = lub + nie może zostać potraktowany jak formuła
  s.getRange(row, 1, 1, ADM_FIELDS).setValues(qsecRows_([v.map(function (x) { return /^[=+]/.test(x) ? "'" + x : x; })]));
  admAddCategory_(v[0]);
  return { ok: 1, row: row };
}
function admAddCategory_(cat) {
  if (admCategories_().indexOf(cat) >= 0) return;
  var k = sh_('Kategorie'); if (!k) return;
  if (k.getLastRow() < 20) k.getRange(k.getLastRow() + 1, 1).setValue(qsecCell_(cat));   // walidacja w arkuszu sięga A20
}
function admQActive_(d) {
  var s = sh_('Pytania'), items = d.items || [], val = String(d.value).toUpperCase() === 'NIE' ? 'NIE' : 'TAK';
  for (var i = 0; i < items.length; i++) { var e = admCheckRow_(s, items[i].row, items[i].orig); if (e) return { ok: 0, error: e }; }
  items.forEach(function (it) { s.getRange(Number(it.row), 8).setValue(qsecCell_(val)); });
  return { ok: 1 };
}
// Usuwanie i przesuwanie zmienia numery wierszy (= id pytań), więc jest zablokowane w trakcie gry na żywo.
function admQShift_(d, kind) {
  if (admGameActive_()) return { ok: 0, error: 'Trwa gra na żywo. Usuwanie i zmiana kolejności pytań są możliwe w lobby albo po wyniku końcowym.' };
  var s = sh_('Pytania'), row = Number(d.row), e = admCheckRow_(s, row, d.orig);
  if (e) return { ok: 0, error: e };
  if (kind === 'delete') { s.deleteRow(row); return { ok: 1 }; }
  // przeniesienie pytania na miejsce wiersza „to” (pozostałe przesuwają się o jeden)
  var to = Number(d.to) || (row + (Number(d.dir) < 0 ? -1 : 1));
  if (to < 2 || to > s.getLastRow() || to === row) return { ok: 1 };
  var lo = Math.min(row, to), n = Math.abs(to - row) + 1, rg = s.getRange(lo, 1, n, ADM_FIELDS), b = rg.getValues();
  if (row < to) b.push(b.shift()); else b.unshift(b.pop());
  rg.setValues(qsecRows_(b));
  return { ok: 1 };
}


// ======================= GŁOSOWANIE I OPINIE =======================
// Karta „Ankiety”: A Zestaw, B Rodzaj (Głosowanie / Opinia), C Temat, D–I Opcje 1–6 (głosowanie), J Aktywne.
// Karta „Odpowiedzi ankiet”: Czas, Sesja, Temat (nr strony), Kod urządzenia, Rodzaj (G/O), Wartość, Id opinii, Ukryta.
// Uczestnicy są anonimowi: na ekranie nie ma pseudonimów, urządzenie rozpoznaje losowy kod.
var PTOP = 'Ankiety', PANS = 'Odpowiedzi ankiet', PCOLS = 10, PMAXLEN = 280, PMAXOP = 20;
var PHEAD = ['Zestaw', 'Rodzaj (Głosowanie / Głosowanie jawne / Opinia)', 'Temat', 'Opcja 1', 'Opcja 2', 'Opcja 3', 'Opcja 4', 'Opcja 5', 'Opcja 6', 'Aktywne'];

function pSheet_() {
  var s = sh_(PTOP);
  if (!s) { s = SpreadsheetApp.getActive().insertSheet(PTOP); s.getRange(1, 1, 1, PCOLS).setValues(qsecRows_([PHEAD])); s.setFrozenRows(1); }
  return s;
}
// vote = głosowanie anonimowe, open = głosowanie jawne (z imieniem i nazwiskiem), opin = opinie
function pkind_(v) { v = String(v || '').toLowerCase(); return v.indexOf('jawn') >= 0 ? 'open' : (v.indexOf('opin') >= 0 ? 'opin' : 'vote'); }
function ptopics_(set) {
  var s = sh_(PTOP), out = [];
  if (!s || s.getLastRow() < 2) return out;
  s.getRange(2, 1, s.getLastRow() - 1, PCOLS).getValues().forEach(function (r, k) {
    if (!r[2] || String(r[9]).toUpperCase() === 'NIE') return;
    if (set && set !== 'Wszystkie' && String(r[0]).trim() !== set) return;
    var t = { id: k + 2, set: String(r[0]).trim(), kind: pkind_(r[1]), t: String(r[2]).trim(),
      o: r.slice(3, 9).map(String).map(function (x) { return x.trim(); }).filter(function (x) { return x; }) };
    if (t.kind !== 'opin' && t.o.length < 2) return;
    out.push(t);
  });
  return out;
}
function ptopicById_(id) { var a = ptopics_('Wszystkie'); for (var i = 0; i < a.length; i++) if (a[i].id === id) return a[i]; return null; }
function getP_() { var v = PropertiesService.getScriptProperties().getProperty('pstate'); return v ? JSON.parse(v) : { sid: 'p0', phase: 'lobby', i: -1, ids: [] }; }
function setP_(ps) { PropertiesService.getScriptProperties().setProperty('pstate', JSON.stringify(ps)); }

// Odpowiedzi bieżącej strony (z pamięci podręcznej na 2 s): [kod, rodzaj, wartość, id, ukryta]
function pRows_(sid, i) {
  var cache = CacheService.getScriptCache(), ck = 'pr|' + sid + '|' + i, hit = cache.get(ck);
  if (hit) return JSON.parse(hit);
  var s = sh_(PANS), out = [];
  if (s && s.getLastRow() >= 2) s.getRange(2, 1, s.getLastRow() - 1, 9).getValues().forEach(function (r) {
    if (String(r[1]) === sid && Number(r[2]) === i) out.push([String(r[3]), String(r[4]), String(r[5]), String(r[6]), String(r[7]) === 'TAK' ? 1 : 0, String(r[8])]);
  });
  try { cache.put(ck, JSON.stringify(out), 2); } catch (e) {}
  return out;
}
function pAgg_(t, rows) {
  if (t.kind !== 'opin') {
    var last = {}, who = {}, d = t.o.map(function () { return 0; }), names = t.o.map(function () { return []; });
    rows.forEach(function (r) { if (r[1] === 'G') { last[r[0]] = Number(r[2]); who[r[0]] = r[5]; } });
    Object.keys(last).forEach(function (k) { var v = last[k]; if (v >= 0 && v < d.length) { d[v]++; if (who[k]) names[v].push(who[k]); } });
    var out = { counts: d, voters: Object.keys(last).length };
    if (t.kind === 'open') out.names = names.map(function (a) { return a.sort(function (x, y) { return x.localeCompare(y, 'pl'); }); });
    return out;
  }
  var ops = rows.filter(function (r) { return r[1] === 'O' && !r[4]; }).map(function (r) { return { id: r[3], text: r[2] }; });
  return { opinions: ops.slice(-300), authors: Object.keys(rows.reduce(function (m, r) { if (r[1] === 'O') m[r[0]] = 1; return m; }, {})).length, total: ops.length };
}
function pStateOut_(p, c) {
  var ps = getP_(), out = { mode: c.mode, sid: ps.sid, phase: ps.phase, i: ps.i, n: ps.ids.length, now: Date.now() };
  if (ps.phase === 'topic' && ps.i >= 0 && ps.i < ps.ids.length) {
    var t = ptopicById_(ps.ids[ps.i]);
    if (t) {
      out.t = { kind: t.kind, t: t.t, o: t.o };
      var rows = pRows_(ps.sid, ps.i), agg = pAgg_(t, rows);
      if (p.full) out.agg = agg;
      else out.agg = t.kind !== 'opin' ? { voters: agg.voters } : { authors: agg.authors };
      if (p.tok) {
        var mine = rows.filter(function (r) { return r[0] === String(p.tok); });
        if (t.kind !== 'opin') { var g = mine.filter(function (r) { return r[1] === 'G'; }).pop(); out.mine = g ? Number(g[2]) : null; }
        else out.mine = mine.filter(function (r) { return r[1] === 'O'; }).length;
      }
    }
  }
  return out;
}
function pAnswer_(d, c) {
  var ps = getP_(), tok = String(d.tok || '').slice(0, 60);
  if (!tok) return { ok: 0 };
  if (ps.phase !== 'topic' || String(d.sid) !== ps.sid || Number(d.i) !== ps.i) return { ok: 0, late: 1 };
  var t = ptopicById_(ps.ids[ps.i]);
  if (!t) return { ok: 0 };
  var cache = CacheService.getScriptCache(), lk = LockService.getScriptLock(), row;
  if (d.type === 'pvote') {
    var ch = Number(d.choice);
    if (t.kind === 'opin' || !(ch >= 0 && ch < t.o.length && ch === Math.floor(ch))) return { ok: 0 };
    var who = t.kind === 'open' ? String(d.who || '').replace(/\s+/g, ' ').trim().slice(0, 60) : '';
    if (t.kind === 'open' && who.length < 3) return { ok: 0, who: 1 };      // głosowanie jawne wymaga imienia i nazwiska
    row = [new Date(), ps.sid, ps.i, tok, 'G', ch, '', '', /^[=+\-@]/.test(who) ? "'" + who : who];
  } else {
    var text = String(d.text || '').replace(/\s+/g, ' ').trim().slice(0, PMAXLEN), cid = String(d.cid || '').slice(0, 40);
    if (t.kind !== 'opin' || !text || !cid) return { ok: 0 };
    if (cache.get('pc|' + cid)) return { ok: 1, dup: 1 };                     // ponowienie tej samej opinii
    if (pRows_(ps.sid, ps.i).filter(function (r) { return r[0] === tok && r[1] === 'O'; }).length >= PMAXOP) return { ok: 0, limit: 1 };
    row = [new Date(), ps.sid, ps.i, tok, 'O', /^[=+\-@]/.test(text) ? "'" + text : text, cid, '', ''];
  }
  lk.waitLock(10000);
  try {
    var s = sh_(PANS);
    if (!s) { s = SpreadsheetApp.getActive().insertSheet(PANS); s.appendRow(qsecRow_(['Czas', 'Sesja', 'Temat (nr)', 'Kod urządzenia', 'Rodzaj', 'Wartość', 'Id opinii', 'Ukryta', 'Głosujący (głosowanie jawne)'])); s.setFrozenRows(1); }
    else if (s.getRange(1, 9).getValue() === '') s.getRange(1, 9).setValue(qsecCell_('Głosujący (głosowanie jawne)'));
    s.appendRow(qsecRow_(row));
    SpreadsheetApp.flush();
    if (d.type === 'popin') cache.put('pc|' + row[6], '1', 21600);
    cache.remove('pr|' + ps.sid + '|' + ps.i);
  } finally { lk.releaseLock(); }
  return { ok: 1 };
}
function pHost_(d, c) {
  var pe = qsecPin_(d.pin, c.pin); if (pe) return pe;
  var ps = getP_(), cmd = d.cmd, lk = LockService.getScriptLock(); lk.waitLock(5000);
  try {
    if (cmd === 'pstart') {
      var ids = ptopics_(c.pset).map(function (t) { return t.id; });
      if (!ids.length) return { ok: 0, error: 'Brak aktywnych tematów w zestawie „' + c.pset + '”.' };
      ps = { sid: 'p' + Date.now(), phase: 'topic', i: 0, ids: ids };
      try { pLogSession_(ps, c.pset); } catch (e) {}
    } else if (cmd === 'pnext') { if (ps.phase === 'topic') { if (ps.i + 1 < ps.ids.length) ps.i++; else ps.phase = 'end'; } }
    else if (cmd === 'pprev') { if (ps.phase === 'end') ps.phase = 'topic'; else if (ps.i > 0) ps.i--; }
    else if (cmd === 'pend') ps.phase = 'end';
    else if (cmd === 'preset') ps = { sid: 'p' + Date.now(), phase: 'lobby', i: -1, ids: [] };
    else if (cmd === 'phide') {   // moderacja: ukrycie opinii z ekranu (zostaje w arkuszu z oznaczeniem)
      var s = sh_(PANS), oid = String(d.oid || '');
      if (s && oid && s.getLastRow() >= 2) {
        var col = s.getRange(2, 7, s.getLastRow() - 1, 1).getValues();
        for (var k = 0; k < col.length; k++) if (String(col[k][0]) === oid) { s.getRange(k + 2, 8).setValue(qsecCell_('TAK')); break; }
      }
      CacheService.getScriptCache().remove('pr|' + ps.sid + '|' + ps.i);
      return { ok: 1 };
    } else return { ok: 0 };
    setP_(ps);
  } finally { lk.releaseLock(); }
  return { ok: 1, phase: ps.phase, i: ps.i };
}

// --- historia sesji głosowań: karta „Historia głosowań” (spis tematów każdej sesji) ---
// Odpowiedzi zapisują tylko numer tematu w sesji, więc przy starcie sesji zapisujemy, jakie tematy (treść i opcje) w niej były.
var PHIST = 'Historia głosowań', PHHEAD = ['Sesja', 'Rozpoczęta', 'Nazwa', 'Zestaw', 'Nr', 'Rodzaj', 'Temat', 'Opcje (oddzielone |)'];
function pHistSheet_() {
  var s = sh_(PHIST);
  if (!s) { s = SpreadsheetApp.getActive().insertSheet(PHIST); s.getRange(1, 1, 1, PHHEAD.length).setValues(qsecRows_([PHHEAD])); s.setFrozenRows(1); }
  return s;
}
function pLogSession_(ps, set) {
  var now = new Date(), rows = ps.ids.map(function (id, i) {
    var t = ptopicById_(id) || { kind: 'vote', t: '(temat usunięty)', o: [] };
    return [ps.sid, now, '', set, i + 1, { opin: 'Opinia', open: 'Głosowanie jawne', vote: 'Głosowanie' }[t.kind], t.t, t.o.join(' | ')];
  });
  if (!rows.length) return;
  var s = pHistSheet_(); s.getRange(s.getLastRow() + 1, 1, rows.length, PHHEAD.length).setValues(qsecRows_(rows));
}
// Wszystkie sesje: spis z karty historii + sesje z odpowiedzi, których nie ma w spisie (sprzed wprowadzenia historii)
function pHistAll_() {
  var ses = {}, order = [], hs = sh_(PHIST);
  function S(sid) { if (!ses[sid]) { ses[sid] = { sid: sid, start: 0, name: '', set: '', topics: {}, first: 0, last: 0, logged: false }; order.push(sid); } return ses[sid]; }
  if (hs && hs.getLastRow() >= 2) hs.getRange(2, 1, hs.getLastRow() - 1, PHHEAD.length).getValues().forEach(function (r) {
    var sid = String(r[0]); if (!sid) return;
    var x = S(sid); x.logged = true;
    if (r[1] instanceof Date) x.start = r[1].getTime();
    if (r[2]) x.name = String(r[2]); if (r[3]) x.set = String(r[3]);
    var i = Number(r[4]) - 1; if (i < 0) return;
    x.topics[i] = { i: i, kind: pkind_(r[5]), t: String(r[6]), o: String(r[7] || '').split('|').map(function (v) { return v.trim(); }).filter(String) };
  });
  var cur = getP_(), as = sh_(PANS);
  if (cur.ids && cur.ids.length && !ses[cur.sid]) {   // bieżąca sesja sprzed wprowadzenia historii: tematy znane ze stanu
    var y = S(cur.sid); y.start = Number(String(cur.sid).slice(1)) || 0;
    cur.ids.forEach(function (id, i) { var t = ptopicById_(id); if (t) y.topics[i] = { i: i, kind: t.kind, t: t.t, o: t.o }; });
  }
  if (as && as.getLastRow() >= 2) as.getRange(2, 1, as.getLastRow() - 1, 9).getValues().forEach(function (r) {
    var sid = String(r[1]); if (!sid || sid === 'p0') return;
    var x = S(sid), i = Number(r[2]), tm = r[0] instanceof Date ? r[0].getTime() : 0;
    if (tm) { if (!x.first || tm < x.first) x.first = tm; if (tm > x.last) x.last = tm; }
    var t = x.topics[i];
    if (!t) t = x.topics[i] = { i: i, kind: String(r[4]) === 'O' ? 'opin' : 'vote', t: 'Temat nr ' + (i + 1) + ' (treść nieznana: sesja sprzed zapisu historii)', o: [], unknown: 1 };
    (t.rows || (t.rows = [])).push(r);
  });
  return order.map(function (sid) {
    var x = ses[sid]; if (!x.start) x.start = x.first || Number(String(sid).slice(1)) || 0;
    var ts = Object.keys(x.topics).map(Number).sort(function (a, b) { return a - b; }).map(function (i) { return pHistTopic_(x.topics[i]); });
    var people = {}; ts.forEach(function (t) { (t._who || []).forEach(function (w) { people[w] = 1; }); delete t._who; });
    return { sid: sid, start: x.start, name: x.name, set: x.set, logged: x.logged, topics: ts, people: Object.keys(people).length, answers: ts.reduce(function (a, t) { return a + (t.kind === 'opin' ? t.total : t.voters); }, 0) };
  }).filter(function (x) { return x.topics.length; }).sort(function (a, b) { return b.start - a.start; });
}
function pHistTopic_(t) {
  var rows = t.rows || [], out = { i: t.i, kind: t.kind, t: t.t, o: t.o.slice(), unknown: t.unknown ? 1 : 0 }, who = {};
  rows.forEach(function (r) { who[String(r[3])] = 1; });
  out._who = Object.keys(who);
  if (t.kind !== 'opin') {
    var last = {}, nm = {};
    rows.forEach(function (r) { if (String(r[4]) === 'G') { last[String(r[3])] = Number(r[5]); nm[String(r[3])] = String(r[8] || ''); } });
    var mx = Object.keys(last).reduce(function (m, k) { return Math.max(m, last[k] + 1); }, 0);
    while (out.o.length < mx) out.o.push('Opcja ' + (out.o.length + 1));
    out.counts = out.o.map(function () { return 0; });
    if (t.kind === 'open') out.names = out.o.map(function () { return []; });
    Object.keys(last).forEach(function (k) { var v = last[k]; if (v >= 0 && v < out.counts.length) { out.counts[v]++; if (out.names && nm[k]) out.names[v].push(nm[k]); } });
    out.voters = Object.keys(last).length;
  } else {
    out.opinions = rows.filter(function (r) { return String(r[4]) === 'O'; }).map(function (r) { return { text: String(r[5]).replace(/^'/, ''), at: r[0] instanceof Date ? r[0].getTime() : 0, hidden: String(r[7]) === 'TAK' ? 1 : 0 }; });
    out.total = out.opinions.filter(function (o) { return !o.hidden; }).length;
    out.authors = out._who.length;
  }
  return out;
}
function pHistLabel_(x) { return x.name || (Utilities.formatDate(new Date(x.start), Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm') + (x.set && x.set !== 'Wszystkie' ? ' · ' + x.set : '')); }
function admPHistName_(d) {
  var s = sh_(PHIST), sid = String(d.sid || ''), name = String(d.name || '').replace(/\s+/g, ' ').trim().slice(0, 80), n = 0;
  if (!s || s.getLastRow() < 2) return { ok: 0, error: 'Tej sesji nie ma w karcie „' + PHIST + '” (sesja sprzed zapisu historii).' };
  var col = s.getRange(2, 1, s.getLastRow() - 1, 1).getValues();
  col.forEach(function (r, k) { if (String(r[0]) === sid) { s.getRange(k + 2, 3).setValue(qsecCell_(/^[=+\-@]/.test(name) ? "'" + name : name)); n++; } });
  return n ? { ok: 1 } : { ok: 0, error: 'Tej sesji nie ma w karcie „' + PHIST + '” (sesja sprzed zapisu historii).' };
}
// Eksport do nowego arkusza Google (w tym samym folderze co arkusz quizu): dane w układzie długim + tabele z wykresami
function admPExport_(d) {
  var all = pHistAll_(), want = d.sid === '*' ? all : all.filter(function (x) { return x.sid === String(d.sid); });
  if (!want.length) return { ok: 0, error: 'Nie znaleziono sesji.' };
  var tz = Session.getScriptTimeZone(), title = 'QUOZ Głos – ' + (want.length === 1 ? pHistLabel_(want[0]) : 'wszystkie sesje (' + Utilities.formatDate(new Date(), tz, 'yyyy-MM-dd') + ')');
  var ss = SpreadsheetApp.create(title), data = [['Sesja', 'Data', 'Nr', 'Temat', 'Rodzaj', 'Opcja', 'Głosy', 'Udział (%)', 'Głosujących']], ops = [['Sesja', 'Data', 'Nr', 'Temat', 'Opinia', 'Czas', 'Ukryta']], open = [['Sesja', 'Nr', 'Temat', 'Opcja', 'Głosujący']];
  want.forEach(function (x) {
    var lab = pHistLabel_(x), dt = new Date(x.start);
    x.topics.forEach(function (t) {
      var kind = { opin: 'Opinia', open: 'Głosowanie jawne', vote: 'Głosowanie' }[t.kind];
      if (t.kind === 'opin') t.opinions.forEach(function (o) { ops.push([lab, dt, t.i + 1, t.t, o.text, o.at ? new Date(o.at) : '', o.hidden ? 'TAK' : '']); });
      else t.o.forEach(function (op, k) {
        data.push([lab, dt, t.i + 1, t.t, kind, op, t.counts[k], t.voters ? Math.round(1000 * t.counts[k] / t.voters) / 10 : 0, t.voters]);
        if (t.names) t.names[k].forEach(function (n) { open.push([lab, t.i + 1, t.t, op, n]); });
      });
    });
  });
  var sh = ss.getSheets()[0]; sh.setName('Dane');
  sh.getRange(1, 1, data.length, data[0].length).setValues(qsecRows_(data)); sh.setFrozenRows(1);
  var so = ss.insertSheet('Opinie'); so.getRange(1, 1, ops.length, ops[0].length).setValues(qsecRows_(ops)); so.setFrozenRows(1);
  if (open.length > 1) { var sj = ss.insertSheet('Głosy jawne'); sj.getRange(1, 1, open.length, open[0].length).setValues(qsecRows_(open)); sj.setFrozenRows(1); }
  if (want.length === 1) {   // jedna sesja: tabela i wykres słupkowy dla każdego głosowania
    var sw = ss.insertSheet('Wykresy', 0), row = 1;
    want[0].topics.forEach(function (t) {
      if (t.kind === 'opin') return;
      sw.getRange(row, 1).setValue(qsecCell_((t.i + 1) + '. ' + t.t + ' (głosujących: ' + t.voters + ')')).setFontWeight('bold');
      var tb = [['Opcja', 'Głosy']].concat(t.o.map(function (op, k) { return [op, t.counts[k]]; }));
      sw.getRange(row + 1, 1, tb.length, 2).setValues(qsecRows_(tb));
      try { sw.insertChart(sw.newChart().setChartType(Charts.ChartType.BAR).addRange(sw.getRange(row + 1, 1, tb.length, 2)).setOption('legend', { position: 'none' }).setOption('title', t.t).setPosition(row, 4, 0, 0).build()); } catch (e) {}
      row += Math.max(tb.length + 2, 18);
    });
    sw.setColumnWidth(1, 260);
  }
  var url = ss.getUrl();
  try { var me = DriveApp.getFileById(SpreadsheetApp.getActive().getId()).getParents(); if (me.hasNext()) DriveApp.getFileById(ss.getId()).moveTo(me.next()); } catch (e) {}
  return { ok: 1, url: url, xlsx: 'https://docs.google.com/spreadsheets/d/' + ss.getId() + '/export?format=xlsx', title: title };
}

// Szablon „Bilet wyjścia”: stały zestaw krótkich pytań na koniec zajęć. Ta sama treść tematów w każdej sesji
// pozwala w historii porównywać wyniki z kolejnych zajęć (trend pewności i tempa).
var PTICKET = 'Bilet wyjścia';
var PTICKET_TOPICS = [
  ['Głosowanie', 'Jak pewnie czujesz się z dzisiejszym materiałem?', '1 – zupełnie niejasne', '2', '3', '4', '5 – wszystko jasne'],
  ['Głosowanie', 'Tempo zajęć', 'Za wolne', 'W sam raz', 'Za szybkie'],
  ['Opinia', 'Co było dziś najmniej jasne?']
];
function admPTicket_(d) {
  var s = pSheet_(), have = s.getLastRow() >= 2 && s.getRange(2, 1, s.getLastRow() - 1, 1).getValues().some(function (r) { return String(r[0]).trim() === PTICKET; });
  if (!have) {
    if (pActive_()) return { ok: 0, error: 'Trwa sesja głosowania. Szablon można dodać przed startem albo po zakończeniu sesji.' };
    var rows = PTICKET_TOPICS.map(function (t) { var v = [PTICKET, t[0], t[1]].concat(t.slice(2)); while (v.length < PCOLS - 1) v.push(''); v.push('TAK'); return v; });
    s.getRange(s.getLastRow() + 1, 1, rows.length, PCOLS).setValues(qsecRows_(rows));
  }
  if (d.activate) { var r = admSet_([{ label: 'Zestaw głosowań i opinii', value: PTICKET }]); if (!r.ok) return r; }
  return { ok: 1 };
}

// --- panel: tematy głosowań i opinii ---
function admPTopics_() {
  var s = pSheet_(), out = [];
  if (s.getLastRow() < 2) return out;
  s.getRange(2, 1, s.getLastRow() - 1, PCOLS).getValues().forEach(function (r, k) {
    if (r.every(function (x) { return x === ''; })) return;
    out.push({ row: k + 2, v: r.map(admFmt_) });
  });
  return out;
}
function admPCheck_(s, row, orig) {
  row = Number(row);
  if (!(row >= 2) || row > s.getLastRow()) return 'Temat nie istnieje (wiersz ' + row + ').';
  if (String(s.getRange(row, 3).getValue()) !== String(orig)) return 'Temat w wierszu ' + row + ' zmienił się w międzyczasie. Odśwież listę.';
  return '';
}
function pActive_() { return getP_().phase === 'topic'; }
function admPSave_(d) {
  var s = pSheet_(), v = (d.v || []).slice(0, PCOLS).map(function (x) { return String(x === undefined ? '' : x).trim(); });
  while (v.length < PCOLS) v.push('');
  v[1] = { opin: 'Opinia', open: 'Głosowanie jawne', vote: 'Głosowanie' }[pkind_(v[1])];
  v[9] = v[9].toUpperCase() === 'NIE' ? 'NIE' : 'TAK';
  if (!v[0]) v[0] = 'Ogólny';
  if (!v[2]) return { ok: 0, error: 'Podaj temat.' };
  if (v[1] !== 'Opinia') {
    var opts = v.slice(3, 9).filter(function (x) { return x; });
    if (opts.length < 2) return { ok: 0, error: 'Głosowanie wymaga co najmniej dwóch opcji.' };
    for (var k = 3; k < 9; k++) v[k] = opts[k - 3] || '';
  } else for (var j = 3; j < 9; j++) v[j] = '';
  var row = Number(d.row) || 0;
  if (row) { var e = admPCheck_(s, row, d.orig); if (e) return { ok: 0, error: e }; }
  else {
    var after = Number(d.after) || 0;
    if (after >= 2 && after < s.getLastRow()) {
      if (pActive_()) return { ok: 0, error: 'Trwa sesja głosowania: nowy temat można dodać tylko na końcu listy.' };
      s.insertRowAfter(after); row = after + 1;
    } else row = s.getLastRow() + 1;
  }
  s.getRange(row, 1, 1, PCOLS).setValues(qsecRows_([v.map(function (x) { return /^[=+]/.test(x) ? "'" + x : x; })]));
  return { ok: 1 };
}
function admPActive_(d) {
  var s = pSheet_(), e = admPCheck_(s, d.row, d.orig);
  if (e) return { ok: 0, error: e };
  s.getRange(Number(d.row), 10).setValue(qsecCell_(String(d.value).toUpperCase() === 'NIE' ? 'NIE' : 'TAK'));
  return { ok: 1 };
}
function admPShift_(d, kind) {
  if (pActive_()) return { ok: 0, error: 'Trwa sesja głosowania. Usuwanie i zmiana kolejności tematów są możliwe przed startem albo po zakończeniu.' };
  var s = pSheet_(), row = Number(d.row), e = admPCheck_(s, row, d.orig);
  if (e) return { ok: 0, error: e };
  if (kind === 'delete') { s.deleteRow(row); return { ok: 1 }; }
  var to = Number(d.to) || row;
  if (to < 2 || to > s.getLastRow() || to === row) return { ok: 1 };
  var lo = Math.min(row, to), rg = s.getRange(lo, 1, Math.abs(to - row) + 1, PCOLS), b = rg.getValues();
  if (row < to) b.push(b.shift()); else b.unshift(b.pop());
  rg.setValues(qsecRows_(b));
  return { ok: 1 };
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

// ===== Licznik wejść QUOZ =====
// Każda strona QUOZ wysyła raz na wczytanie {type:'hit', p:'<moduł>[:panel|:ekran]', u:1|0, a:1|0}
// (u – pierwsze wejście urządzenia na tę stronę dzisiaj, a – pierwsze wejście urządzenia na QUOZ dzisiaj).
// Bez ciasteczek, adresów IP i identyfikatorów. Bieżące liczniki są w CacheService (bez blokady, żeby nie spowalniać
// gier), a co ok. 2 minuty trafiają do właściwości skryptu: jeden wpis „st_RRRR-MM-DD” na dzień, przechowywany 400 dni.
// Przy migracji: tabela traffic(day, page, views, devices) i ten sam kontrakt (POST hit, admin op 'traffic').
var HIT_MODS = ['start', 'profil', 'v2', 'glos', 'impo', 'pytania', 'fiszki', 'test', 'matura'], HIT_KINDS = ['', ':panel', ':ekran'];
function hitKeys_() { var k = ['*']; HIT_MODS.forEach(function (m) { HIT_KINDS.forEach(function (x) { k.push(m + x); }); }); return k; }
function hitDay_(t) { return Utilities.formatDate(t || new Date(), 'Europe/Warsaw', 'yyyy-MM-dd'); }
function hit_(d) {
  var p = String(d.p || '');
  if (hitKeys_().indexOf(p) < 1) return { ok: 0 };
  var day = hitDay_(), c = CacheService.getScriptCache(), kv = 'hv|' + day + '|' + p, ku = 'hu|' + day + '|' + p, ka = 'hu|' + day + '|*';
  var g = c.getAll([kv, ku, ka]), put = {};
  put[kv] = String((Number(g[kv]) || 0) + 1);
  if (d.u) put[ku] = String((Number(g[ku]) || 0) + 1);
  if (d.a) put[ka] = String((Number(g[ka]) || 0) + 1);
  c.putAll(put, 21600);
  if (Date.now() - (Number(c.get('hflush')) || 0) > 120000) { c.put('hflush', String(Date.now()), 21600); hitFlush_(); }
  return { ok: 1 };
}
// przenosi liczniki z pamięci podręcznej do właściwości (dziś i wczoraj, na przełomie doby)
function hitFlush_() {
  var lk = LockService.getDocumentLock() || LockService.getScriptLock();
  if (!lk.tryLock(50)) return;
  try {
    var c = CacheService.getScriptCache(), pr = PropertiesService.getScriptProperties(), keys = hitKeys_();
    [hitDay_(new Date(Date.now() - 864e5)), hitDay_()].forEach(function (day) {
      var ck = []; keys.forEach(function (k) { ck.push('hv|' + day + '|' + k, 'hu|' + day + '|' + k); });
      var g = c.getAll(ck), any = false, st = JSON.parse(pr.getProperty('st_' + day) || '{}'), zero = {};
      keys.forEach(function (k) {
        var v = Number(g['hv|' + day + '|' + k]) || 0, u = Number(g['hu|' + day + '|' + k]) || 0;
        if (!v && !u) return;
        any = true; st[k] = st[k] || [0, 0]; st[k][0] += v; st[k][1] += u;
        zero['hv|' + day + '|' + k] = '0'; zero['hu|' + day + '|' + k] = '0';
      });
      if (any) { pr.setProperty('st_' + day, JSON.stringify(st)); c.putAll(zero, 21600); }
    });
    if (Math.random() < 0.02) {           // sprzątanie: dni starsze niż 400
      var old = 'st_' + hitDay_(new Date(Date.now() - 400 * 864e5));
      pr.getKeys().forEach(function (k) { if (/^st_\d{4}-\d\d-\d\d$/.test(k) && k < old) pr.deleteProperty(k); });
    }
  } finally { lk.releaseLock(); }
}
// dla panelu: ostatnie „days” dni, łącznie z jeszcze nieprzeniesionymi licznikami z pamięci podręcznej
function traffic_(days) {
  hitFlush_();
  days = Math.max(1, Math.min(400, days));
  var pr = PropertiesService.getScriptProperties().getProperties(), out = [];
  for (var i = days - 1; i >= 0; i--) {
    var day = hitDay_(new Date(Date.now() - i * 864e5));
    out.push({ d: day, p: JSON.parse(pr['st_' + day] || '{}') });
  }
  return { ok: 1, days: out };
}

// ===== QUOZ: Quiz w bazie Supabase (od v3.0) =====
// Po przeniesieniu (menu „QUOZ: przenieś dane do bazy”) Quiz, Głosowania i Grand Prix działają na serwerze QUOZ
// (supabase/functions/qquiz). Ustawienia, pytania i tematy redaguje się w panelu aplikacji (#admin); ten arkusz:
// – co 5 minut pobiera raport (wyniki, historia, pseudonimy, kopia pytań i tematów po zmianie w panelu),
// – przekazuje listę plików z folderu ze zdjęciami i nagraniami oraz kartę Terminarz GP,
// – może wysłać pytania albo tematy z bieżącej karty (dopisanie na końcu albo zastąpienie listy).
// Token QQUIZ_TOKEN leży we właściwościach skryptu i w sekretach Supabase; nie trafia do repozytorium.
var QQ_RES = ['Odpowiedzi', 'Odpowiedzi live', 'Odpowiedzi GP', 'Odpowiedzi ankiet', 'Historia głosowań', 'Historia wyników', 'Pseudonimy', 'Wyniki imienne', 'Ranking', 'Klasyfikacja GP'];
function qqP_() { return PropertiesService.getScriptProperties(); }
function qqMoved_() { return qqP_().getProperty('QUOZ_PRZENIESIONO'); }
function qzToken_() { var a = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789', o = ''; for (var i = 0; i < 40; i++) o += a.charAt(Math.floor(Math.random() * a.length)); return o; }
function quozSetup() {
  var ui = SpreadsheetApp.getUi(), P = qqP_();
  var r = ui.prompt('Adres Quizu w QUOZ', 'np. https://abcdefgh.supabase.co/functions/v1/qquiz', ui.ButtonSet.OK_CANCEL);
  if (r.getSelectedButton() !== ui.Button.OK) return;
  var url = String(r.getResponseText()).trim().replace(/\/+$/, '');
  if (!/^https:\/\/[a-z0-9]+\.supabase\.co\/functions\/v1\/qquiz$/.test(url)) { ui.alert('To nie wygląda na adres Quizu w QUOZ (…/functions/v1/qquiz).'); return; }
  P.setProperty('QUOZ_URL', url);
  if (!P.getProperty('QQUIZ_TOKEN')) P.setProperty('QQUIZ_TOKEN', qzToken_());
  ui.alert('Adres zapisany. Teraz w Supabase: projekt quoz → Edge Functions → Secrets → „Add new secret”:\n\nQQUIZ_TOKEN = ' + P.getProperty('QQUIZ_TOKEN') + '\n\nTokenu nie wysyłaj nikomu. Potem użyj „QUOZ: przenieś dane do bazy”.');
}
function qqCall_(type, extra) {
  var P = qqP_(), url = P.getProperty('QUOZ_URL'), tok = P.getProperty('QQUIZ_TOKEN');
  if (!url || !tok) throw new Error('Najpierw użyj „QUOZ: połącz z bazą”.');
  var o = { type: type, token: tok }; for (var k in extra) o[k] = extra[k];
  var r = UrlFetchApp.fetch(url, { method: 'post', contentType: 'text/plain;charset=utf-8', payload: JSON.stringify(o), muteHttpExceptions: true });
  var d; try { d = JSON.parse(r.getContentText()); } catch (e) { throw new Error('Serwer odpowiedział nieoczekiwanie (HTTP ' + r.getResponseCode() + ').'); }
  if (!d.ok) throw new Error(d.error === 'token' ? 'Serwer nie przyjął tokenu. Sprawdź sekret QQUIZ_TOKEN w Supabase.' : (d.error || 'błąd serwera'));
  return d;
}
function qqRows_(n) { var s = sh_(n); return s && s.getLastRow() ? s.getRange(1, 1, s.getLastRow(), Math.max(1, s.getLastColumn())).getValues() : []; }
// Ustawienia jak w panelu, z listami wyboru; lista z karty Kategorie jest oznaczona (cats), bo rośnie razem z kategoriami.
function qqSettings_() {
  var s = sh_('Sterowanie'), rg = s.getRange('A2:B80'), vals = rg.getValues(), dv = rg.getDataValidations(), out = [], sec = '';
  vals.forEach(function (r, k) {
    var label = String(r[0]).trim(); if (!label) return;
    if (label.indexOf('▸') === 0) { sec = label.replace(/^▸\s*/, ''); out.push({ section: sec }); return; }
    var o = { label: label, value: admFmt_(r[1]), row: k + 2 }, rule = dv[k][1];
    if (rule) {
      try {
        var v = rule.getCriteriaValues();
        if (String(rule.getCriteriaType()) === 'VALUE_IN_RANGE' && v[0].getSheet().getName() === 'Kategorie') { o.cats = 1; o.strict = !rule.getAllowInvalid(); }
        else { var ru = admRuleOpts_(rule); if (ru) { o.opts = ru.opts; o.strict = ru.strict; } }
      } catch (e) {}
    }
    if (/otwarty (od|do)/.test(label)) o.kind = 'datetime';
    if (/^ADRESY/.test(sec)) o.readonly = true;
    out.push(o);
  });
  return out;
}
function qqTerm_() { var s = sh_(GPT); return s && s.getLastRow() >= 2 ? s.getRange(2, 1, s.getLastRow() - 1, 6).getValues() : []; }
// Pliki z folderu: nazwa → id; nowe pliki dostają dostęp „każdy z linkiem” (telefony nie są zalogowane).
function qqFolder_(c) {
  CacheService.getScriptCache().remove('fm');
  var m = folderMap_(c), seen = JSON.parse(qqP_().getProperty('QQ_PUBLIC') || '{}');
  Object.keys(m).forEach(function (n) { var id = m[n]; if (!seen[id]) { ensurePublic_(id); seen[id] = 1; } });
  qqP_().setProperty('QQ_PUBLIC', JSON.stringify(seen));
  return m;
}
function qqRuch_() {
  try { hitFlush_(); } catch (e) {}
  var pr = qqP_().getProperties(), o = {};
  Object.keys(pr).forEach(function (k) { var m = k.match(/^st_(\d{4}-\d\d-\d\d)$/); if (m) o[m[1]] = JSON.parse(pr[k]); });
  return o;
}
// Obejście, gdy okna arkusza nie działają (np. kilka kont Google w przeglądarce: „Błąd podczas wznawiania wykonywania
// skryptu”): obie funkcje uruchamia się w edytorze (Uruchom), a wynik i token pokazuje „Dziennik wykonywania”.
var QQ_URL_DOMYSLNY = 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qquiz';
function quozPolaczZEdytora() {
  var P = qqP_();
  P.setProperty('QUOZ_URL', QQ_URL_DOMYSLNY);
  if (!P.getProperty('QQUIZ_TOKEN')) P.setProperty('QQUIZ_TOKEN', qzToken_());
  Logger.log('Adres zapisany: ' + QQ_URL_DOMYSLNY + '\nW Supabase (Edge Functions → Secrets) dodaj sekret QQUIZ_TOKEN o wartości:\n' + P.getProperty('QQUIZ_TOKEN') + '\nPotem uruchom quozPrzeniesZEdytora.');
}
function quozPrzeniesZEdytora() {
  if (qqMoved_()) { Logger.log('Quiz jest już w bazie (od ' + qqMoved_() + ').'); return; }
  Logger.log(quozImportCore_());
}
function quozImportCore_() {
  var P = qqP_();
  backupNow();
  var c = cfg_(), cards = {};
  ['Pytania', 'Ankiety', 'Pseudonimy', 'Odpowiedzi', 'Odpowiedzi live', 'Odpowiedzi GP', 'Odpowiedzi ankiet', 'Historia głosowań', 'Historia wyników'].forEach(function (n) { cards[n] = qqRows_(n); });
  var term = qqTerm_(), folder = qqFolder_(c);
  var d = qqCall_('import', { settings: qqSettings_(), pin: String(c.pin).trim(), kategorie: admCategories_(), folder: folder, terminarz: term, ruch: qqRuch_(), swieta: seasonOn_(), cards: cards });
  P.setProperty('QUOZ_PRZENIESIONO', Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm'));
  P.setProperty('QQ_TERM', JSON.stringify(term)); P.setProperty('QQ_FOLDER', JSON.stringify(folder));
  P.deleteProperty('QQ_AT'); P.deleteProperty('QQ_TAT');
  quozTriggers_(); quozReport_();
  var pinRow = qqSettings_().filter(function (o) { return o.label === 'PIN prowadzącego'; })[0];
  if (pinRow) sh_('Sterowanie').getRange(pinRow.row, 2).setValue('(w bazie QUOZ – zmiana w panelu)');
  var n = d.count;
  return 'Quiz przeniesiony (kopia arkusza jest w folderze „Kopie”).\n\nPytania: ' + n.p + ', tematy głosowań: ' + n.a + ', odpowiedzi na żywo: ' + n.l + ', wyniki trybu dowolnego: ' + n.w + ', odpowiedzi GP: ' + n.g + ', odpowiedzi w głosowaniach: ' + n.o + ', wiersze historii: ' + n.h + '.' +
    (d.pin ? '' : '\nUwaga: brak PIN-u prowadzącego, panel jest zamknięty.') + '\n\nOd teraz ustawienia, pytania i tematy zmieniasz w panelu aplikacji. Wyniki wracają tu co 5 minut.';
}
function quozImport() {
  var ui = SpreadsheetApp.getUi();
  if (qqMoved_()) { ui.alert('Quiz jest już w bazie (od ' + qqMoved_() + ').'); return; }
  if (ui.alert('Przenieść Quiz do bazy QUOZ?', 'Zrób to, gdy nie trwa gra ani głosowanie. Przenoszą się ustawienia, PIN, pytania, kategorie, tematy głosowań, wyniki, pseudonimy, historia i licznik wejść. Potem ten arkusz służy jako raport, a stary adres przestaje przyjmować odpowiedzi.', ui.ButtonSet.OK_CANCEL) !== ui.Button.OK) return;
  try { ui.alert(quozImportCore_()); } catch (e) { ui.alert('Przeniesienie nie powiodło się: ' + e.message); }
}
function quozTriggers_() {
  ScriptApp.getProjectTriggers().forEach(function (t) { if (t.getHandlerFunction() === 'quozTick') ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('quozTick').timeBased().everyMinutes(5).create();
}
// Co 5 minut: lista plików i terminarz GP (gdy się zmieniły), potem raport.
function quozTick() {
  if (!qqMoved_()) return;
  var P = qqP_(), c = cfg_(), ex = {}, term = JSON.stringify(qqTerm_()), folder = JSON.stringify(qqFolder_(c));
  if (term !== P.getProperty('QQ_TERM')) ex.terminarz = JSON.parse(term);
  if (folder !== P.getProperty('QQ_FOLDER')) ex.folder = JSON.parse(folder);
  if (ex.terminarz || ex.folder) { qqCall_('sync', ex); P.setProperty('QQ_TERM', term); P.setProperty('QQ_FOLDER', folder); }
  quozReport_();
}
function qqWrite_(name, rows, keepW) {
  var ss = SpreadsheetApp.getActive(), s = sh_(name) || ss.insertSheet(name), w = 1;
  rows.forEach(function (r) { if (r.length > w) w = r.length; });
  rows = rows.map(function (r) { r = r.slice(); while (r.length < w) r.push(''); return r; });
  if (keepW) s.getRange(1, 1, Math.max(s.getMaxRows(), 1), keepW).clearContent();   // kolumny wykresu (Z:AA) zostają
  else if (s.getLastRow()) s.getRange(1, 1, s.getLastRow(), Math.max(w, s.getLastColumn())).clearContent();
  if (rows.length) s.getRange(1, 1, rows.length, w).setValues(qsecRows_(rows));
}
function quozReport_() {
  var P = qqP_(), d = qqCall_('report', { since: P.getProperty('QQ_AT') || '', tsince: P.getProperty('QQ_TAT') || '' });
  if (d.same) return -1;
  var iso = /^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?Z$/;
  QQ_RES.forEach(function (n) {
    var rows = (d.sheets[n] || []).map(function (r) { return r.map(function (v) { return typeof v === 'string' && iso.test(v) ? new Date(v) : v; }); });
    qqWrite_(n, rows, n === 'Ranking' ? 6 : (n === 'Klasyfikacja GP' ? 24 : 0));
  });
  if (d.tresc) Object.keys(d.tresc).forEach(function (n) { qqWrite_(n, d.tresc[n], 0); });
  var st = sh_('Sterowanie'), cur = qqSettings_();
  cur.forEach(function (o) { if (o.label && d.panel.hasOwnProperty(o.label) && String(o.value) !== String(d.panel[o.label])) st.getRange(o.row, 2).setValue(qsecCell_(d.panel[o.label])); });
  P.setProperty('QQ_AT', d.at); P.setProperty('QQ_TAT', d.tat || '');
  return 1;
}
function quozReportUi_silent_() { qqP_().deleteProperty('QQ_AT'); quozReport_(); }
function quozReportUi() {
  var ui = SpreadsheetApp.getUi();
  try { qqP_().deleteProperty('QQ_AT'); quozReport_(); ui.alert('Raport pobrany: karty z wynikami, historią i pseudonimami są aktualne.'); } catch (e) { ui.alert('Nie udało się pobrać raportu: ' + e.message); }
}
// Wysłanie pytań albo tematów z bieżącej karty (np. nowej karty z wklejonymi pytaniami) w układzie kolumn kart Pytania / Ankiety.
function qqSend_(kind) {
  var ui = SpreadsheetApp.getUi(), s = SpreadsheetApp.getActiveSheet(), n = s.getName(), what = kind === 'qs' ? 'pytania' : 'tematy głosowań';
  if (!qqMoved_()) { ui.alert('Najpierw przenieś Quiz do bazy.'); return; }
  if (QQ_RES.indexOf(n) >= 0 || n === 'Sterowanie') { ui.alert('Przejdź do karty, w której są ' + what + ' (kolumny jak w karcie ' + (kind === 'qs' ? 'Pytania' : 'Ankiety') + ').'); return; }
  var rows = qqRows_(n);
  var a = ui.alert('Wysłać ' + what + ' z karty „' + n + '”?', 'TAK – dopisz na końcu listy w aplikacji.\nNIE – zastąp całą listę w aplikacji.\n\nKolumny jak w karcie ' + (kind === 'qs' ? 'Pytania (A–O)' : 'Ankiety (A–J)') + '; wiersz nagłówków jest pomijany.', ui.ButtonSet.YES_NO_CANCEL);
  if (a === ui.Button.CANCEL || a === ui.Button.CLOSE) return;
  var mode = a === ui.Button.YES ? 'append' : 'replace';
  if (mode === 'replace' && ui.alert('Na pewno zastąpić wszystkie ' + what + ' w aplikacji treścią karty „' + n + '”?', ui.ButtonSet.OK_CANCEL) !== ui.Button.OK) return;
  try {
    var o = { mode: mode }; o[kind] = rows;
    var d = qqCall_('tresc', o);
    ui.alert('Wysłano: ' + (d[kind] || 0) + '. Kopia listy wróci do karty ' + (kind === 'qs' ? 'Pytania' : 'Ankiety') + ' przy najbliższym raporcie.');
  } catch (e) { ui.alert('Nie wysłano: ' + e.message); }
}
function quozSendQ() { qqSend_('qs'); }
function quozSendP() { qqSend_('ps'); }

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
