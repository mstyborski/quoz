// QUOZ: sezonowy motyw świąteczny (paleta czerwień i zieleń + ozdoby rysowane kredką).
// Włącza go i wyłącza prowadzący w panelu quizu (v2/#admin → Ustawienia → „Motyw świąteczny”); stan trzyma serwer quizu
// (właściwość skryptu „quoz_swieta”), a strona pyta o niego najwyżej raz na 30 minut i tylko od listopada do stycznia.
// Podgląd bez włączania dla wszystkich: dopisz do adresu ?swieta=1 (albo ?swieta=0, żeby na chwilę go ukryć).
// Uczestnik może wyłączyć same ozdoby w „Mój wygląd”; przy skórce „Wysoki kontrast” ozdób nie ma, a spokojny tryb
// zatrzymuje śnieg, sanie i migotanie. Plik wczytuje się w <head> przed quoz-profil.js (same ozdoby; skórkę „Święta” usunięto w Q Maturze 2026-12-11, w pozostałych modułach 2026-12-15).
(function () {
  if (window.QSwieta) return;
  var SRV = window.QUOZ_HUB || 'https://script.google.com/macros/s/AKfycbz4e9oBETSZ1E2W5HgDCMPa7KP2Uzk7VcQupOLNoCw4yFNaVEXits1yqmRA9E-XT5jb/exec';
  var K = 'quoz_swieta', TTL = 30 * 60 * 1000;
  function lsGet(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function lsSet(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function inSeason() { var m = new Date().getMonth(); return m === 10 || m === 11 || m === 0; }   // listopad–styczeń
  var forced = null;
  try { var q = new URLSearchParams(location.search).get('swieta'); if (q === '1' || q === '0') forced = q === '1'; } catch (e) {}
  function cached() { try { return JSON.parse(lsGet(K) || 'null'); } catch (e) { return null; } }
  function on() { if (forced !== null) return forced; var c = cached(); return !!(inSeason() && c && c.on); }
  function prof() { try { return JSON.parse(lsGet('quoz_profil') || '{}') || {}; } catch (e) { return {}; } }
  function calm() {
    var h = document.documentElement, b = document.body;
    return h.classList.contains('q-calm') || !!(b && b.classList.contains('calm')) || prof().calm === true ||
      (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  }
  function deco() {
    var p = prof(), h = document.documentElement;
    // Q Matura: wybrana skórka „Święta” daje ozdoby niezależnie od przełącznika prowadzącego
    if (!on() && h.getAttribute('data-theme') !== 'swieta') return false;
    if (p.xmas === false) return false;
    if (/^(japonia|misa|alhambra)$/.test(h.getAttribute('data-qskin') || h.getAttribute('data-theme') || '')) return false;   // własna scena skórki
    return h.getAttribute('data-qskin') !== 'kontrast' && h.getAttribute('data-theme') !== 'kontrast';
  }
  function set(v) {
    var c = cached(), was = on();
    lsSet(K, JSON.stringify({ on: !!v, t: Date.now() }));
    if (was !== on() || !c) { if (window.QProfil) QProfil.apply(); else sync(); }
  }
  function refresh() {
    if (forced !== null || !inSeason() || typeof fetch !== 'function') return;
    var c = cached(); if (c && Date.now() - c.t < TTL) return;
    // rozrzut w czasie: przy wejściu całej grupy naraz serwer nie dostaje wszystkich zapytań w jednej sekundzie
    setTimeout(function () {
      fetch(SRV + '?action=season', { cache: 'no-store' }).then(function (r) { return r.json(); })
        .then(function (d) { if (d && 'swieta' in d) set(!!d.swieta); }).catch(function () {});
    }, c ? 2000 + Math.random() * 10000 : 300 + Math.random() * 1500);
  }

  // ---------- rysunki (kredka pastelowa: falujący kontur i ziarno) ----------
  var OUT = '#4a3f3a', SNOW = '#fbfaf5', SNOWL = '#8e98ad', WIN = '#f7dc8e';
  var RED = '#cf6a5c', RED2 = '#e5998b', GRN = '#5f9468', GRN2 = '#8dbb8a', CRM = '#efdcbc', OCH = '#e3b25c';
  function f(n) { return Math.round(n * 10) / 10; }
  var FILTER = '<filter id="qx-cr" x="-3%" y="-8%" width="106%" height="116%"><feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="2" seed="4" result="w"/>' +
    '<feDisplacementMap in="SourceGraphic" in2="w" scale="2.2" xChannelSelector="R" yChannelSelector="G" result="d"/>' +
    '<feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="9" result="g"/>' +
    '<feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -0.45 1.14" result="ga"/><feComposite in="d" in2="ga" operator="in"/></filter>';

  function pine(x, b, h, snowy) {
    var s = '', tiers = [[0, .46, .3], [.24, .74, .42], [.48, 1, .55]];
    tiers.forEach(function (t) {
      var top = b - h + t[0] * h, bot = b - h + t[1] * h - 3, hw = t[2] * h * .62;
      s += '<path d="M' + f(x) + ' ' + f(top) + 'L' + f(x + hw) + ' ' + f(bot) + 'Q' + f(x + hw * .5) + ' ' + f(bot + 2.5) + ' ' + f(x) + ' ' + f(bot - .5) + 'Q' + f(x - hw * .5) + ' ' + f(bot + 2.5) + ' ' + f(x - hw) + ' ' + f(bot) + 'Z" fill="' + GRN + '"/>';
      if (snowy) s += '<path d="M' + f(x) + ' ' + f(top) + 'L' + f(x + hw * .42) + ' ' + f(top + (bot - top) * .45) + 'Q' + f(x) + ' ' + f(top + (bot - top) * .3) + ' ' + f(x - hw * .42) + ' ' + f(top + (bot - top) * .45) + 'Z" fill="' + SNOW + '"/>';
    });
    return '<g stroke="#3e6b4c" stroke-width="1.1" stroke-linejoin="round"><rect x="' + f(x - 1.8) + '" y="' + f(b - 4) + '" width="3.6" height="4" fill="#8a5a44"/>' + s + '</g>';
  }
  function house(x, w, h, wall, roof, o) {
    o = o || {}; var b = 152, t = b - h, rh = w * .48, s = '', cx = x + w / 2;
    if (o.ch) {
      var chx = x + w * .7, cht = t - rh * .78;
      s += '<path class="qx-smoke" d="M' + f(chx + 3.5) + ' ' + f(cht - 2) + 'q-5 -6 0 -11t0 -12" fill="none" stroke="#c9cfda" stroke-width="2.2" stroke-linecap="round"/>' +
        '<rect x="' + f(chx) + '" y="' + f(cht) + '" width="7" height="' + f(rh * .6) + '" fill="#b5654f" stroke="' + OUT + '" stroke-width="1.1"/>' +
        '<rect x="' + f(chx - 1.5) + '" y="' + f(cht - 2.5) + '" width="10" height="3.5" rx="1.8" fill="' + SNOW + '" stroke="' + SNOWL + '" stroke-width=".9"/>';
    }
    s += '<rect x="' + f(x) + '" y="' + f(t) + '" width="' + f(w) + '" height="' + f(h) + '" fill="' + wall + '" stroke="' + OUT + '" stroke-width="1.2" stroke-linejoin="round"/>';
    s += '<path d="M' + f(x - 5) + ' ' + f(t + 1) + 'L' + f(cx) + ' ' + f(t - rh) + 'L' + f(x + w + 5) + ' ' + f(t + 1) + 'Z" fill="' + roof + '" stroke="' + OUT + '" stroke-width="1.2" stroke-linejoin="round"/>';
    var k = .3, lx = x - 5 + k * (w / 2 + 5), rx = x + w + 5 - k * (w / 2 + 5), ly = t + 1 - k * (rh + 1), d = 'M' + f(cx) + ' ' + f(t - rh - 2) + 'L' + f(rx + 1) + ' ' + f(ly);
    for (var i = 1; i <= 4; i++) { var px = rx - (rx - lx) * i / 4; d += 'Q' + f(px + (rx - lx) / 8) + ' ' + f(ly + (i % 2 ? 5 : 3)) + ' ' + f(px) + ' ' + f(ly + (i === 4 ? 0 : .5)); }
    s += '<path d="' + d + 'Z" fill="' + SNOW + '" stroke="' + SNOWL + '" stroke-width="1" stroke-linejoin="round"/>';
    var nw = w >= 52 ? 2 : 1, door = w >= 46;
    for (var j = 0; j < nw; j++) {
      var wx = nw === 1 ? (door ? x + w * .25 - 4.5 : cx - 4.5) : (j === 0 ? x + w * .2 - 4.5 : x + w * .8 - 4.5), wy = t + h * .26;
      s += '<circle cx="' + f(wx + 4.5) + '" cy="' + f(wy + 4.5) + '" r="9" fill="' + WIN + '" opacity=".28"/>' +
        '<rect x="' + f(wx) + '" y="' + f(wy) + '" width="9" height="9" rx="1" fill="' + WIN + '" stroke="' + OUT + '" stroke-width="1"/>' +
        '<path d="M' + f(wx + 4.5) + ' ' + f(wy) + 'v9M' + f(wx) + ' ' + f(wy + 4.5) + 'h9" stroke="' + OUT + '" stroke-width=".8"/>';
    }
    if (door) {
      var dx = nw === 2 ? cx - 4.5 : x + w * .72 - 4.5;
      s += '<path d="M' + f(dx) + ' ' + b + 'v-11q4.5 -5 9 0v11Z" fill="#8a5a44" stroke="' + OUT + '" stroke-width="1"/>' +
        (o.wreath ? '<circle cx="' + f(dx + 4.5) + '" cy="' + f(b - 9) + '" r="2.6" fill="none" stroke="' + GRN + '" stroke-width="1.6"/><circle cx="' + f(dx + 4.5) + '" cy="' + f(b - 6.6) + '" r=".9" fill="' + RED + '"/>' : '');
    }
    return '<g>' + s + '</g>';
  }
  function star4(x, y, r, cls) { return '<path class="' + (cls || '') + '" d="M' + f(x) + ' ' + f(y - r) + 'Q' + f(x + r * .18) + ' ' + f(y - r * .18) + ' ' + f(x + r) + ' ' + f(y) + 'Q' + f(x + r * .18) + ' ' + f(y + r * .18) + ' ' + f(x) + ' ' + f(y + r) + 'Q' + f(x - r * .18) + ' ' + f(y + r * .18) + ' ' + f(x - r) + ' ' + f(y) + 'Q' + f(x - r * .18) + ' ' + f(y - r * .18) + ' ' + f(x) + ' ' + f(y - r) + 'Z" fill="#f6e7b0"/>'; }
  function star5(x, y, r) { var p = ''; for (var i = 0; i < 10; i++) { var a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * .45 : r; p += (i ? 'L' : 'M') + f(x + rr * Math.cos(a)) + ' ' + f(y + rr * Math.sin(a)); } return p + 'Z'; }
  function bigTree(x) {
    var s = '<rect x="' + (x - 5) + '" y="140" width="10" height="12" fill="#8a5a44" stroke="' + OUT + '" stroke-width="1.1"/>';
    [[104, 146, 42], [84, 124, 32], [67, 102, 21]].forEach(function (t) {
      var a = t[0], bb = t[1], hw = t[2];
      s += '<path d="M' + x + ' ' + a + 'L' + (x + hw) + ' ' + bb + 'Q' + f(x + hw * .5) + ' ' + (bb + 4) + ' ' + x + ' ' + (bb - 1) + 'Q' + f(x - hw * .5) + ' ' + (bb + 4) + ' ' + (x - hw) + ' ' + bb + 'Z" fill="' + GRN + '" stroke="#3e6b4c" stroke-width="1.2" stroke-linejoin="round"/>' +
        '<path d="M' + (x - hw + 3) + ' ' + (bb - 1) + 'Q' + f(x - hw * .5) + ' ' + (bb + 2.5) + ' ' + x + ' ' + (bb - 2) + 'Q' + f(x + hw * .5) + ' ' + (bb + 2.5) + ' ' + (x + hw - 3) + ' ' + (bb - 1) + '" fill="none" stroke="' + SNOW + '" stroke-width="2.4" stroke-linecap="round"/>';
    });
    s += '<path d="M' + (x - 14) + ' 92Q' + x + ' 100 ' + (x + 16) + ' 90M' + (x - 25) + ' 114Q' + x + ' 124 ' + (x + 27) + ' 111M' + (x - 34) + ' 135Q' + x + ' 145 ' + (x + 37) + ' 132" fill="none" stroke="' + OCH + '" stroke-width="1.6" stroke-dasharray="3 2.5" stroke-linecap="round"/>';
    [[-8, 88, RED], [9, 84, OCH], [-17, 108, '#7fa7c9'], [5, 109, RED], [20, 104, GRN2], [-26, 130, OCH], [-6, 131, '#7fa7c9'], [14, 128, RED], [31, 126, OCH], [0, 97, '#7fa7c9']].forEach(function (b, i) {
      s += '<circle class="qx-tw' + (i % 3) + '" cx="' + (x + b[0]) + '" cy="' + b[1] + '" r="2.9" fill="' + b[2] + '" stroke="' + OUT + '" stroke-width=".8"/>';
    });
    s += '<path class="qx-star" d="' + star5(x, 64, 7.5) + '" fill="#f2c94c" stroke="#b07f1e" stroke-width="1" stroke-linejoin="round"/>';
    // prezenty pod choinką
    s += '<g stroke="' + OUT + '" stroke-width="1"><rect x="' + (x - 32) + '" y="140" width="13" height="12" fill="' + RED + '"/><path d="M' + (x - 25.5) + ' 140v12M' + (x - 32) + ' 146h13" stroke="' + OCH + '" stroke-width="2"/>' +
      '<rect x="' + (x + 20) + '" y="143" width="11" height="9" fill="' + GRN2 + '"/><path d="M' + (x + 25.5) + ' 143v9" stroke="' + RED + '" stroke-width="2"/>' +
      '<rect x="' + (x - 18) + '" y="145" width="9" height="7" fill="' + CRM + '"/><path d="M' + (x - 13.5) + ' 145v7" stroke="' + GRN + '" stroke-width="1.8"/></g>';
    return s;
  }
  function santa(x) {
    var b = 152, s = '<g stroke="' + OUT + '" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round">';
    s += '<ellipse cx="' + (x - 5) + '" cy="' + (b - 1.5) + '" rx="5" ry="2.6" fill="#3d3532"/><ellipse cx="' + (x + 5) + '" cy="' + (b - 1.5) + '" rx="5" ry="2.6" fill="#3d3532"/>';
    s += '<path d="M' + (x - 11) + ' ' + (b - 3) + 'Q' + (x - 12) + ' ' + (b - 24) + ' ' + x + ' ' + (b - 27) + 'Q' + (x + 12) + ' ' + (b - 24) + ' ' + (x + 11) + ' ' + (b - 3) + 'Z" fill="' + RED + '"/>';
    s += '<rect x="' + (x - 11.5) + '" y="' + (b - 6) + '" width="23" height="4" rx="2" fill="' + SNOW + '"/>';
    s += '<rect x="' + (x - 11) + '" y="' + (b - 15) + '" width="22" height="3.6" fill="#3d3532"/><rect x="' + (x - 2.5) + '" y="' + (b - 15.6) + '" width="5" height="4.8" fill="none" stroke="#e3b25c" stroke-width="1.2"/>';
    s += '<path d="M' + (x - 10) + ' ' + (b - 22) + 'q-6 6 -4 13" fill="none" stroke="' + RED + '" stroke-width="4.2"/><circle cx="' + (x - 14) + '" cy="' + (b - 9) + '" r="2.5" fill="' + GRN + '"/>';
    s += '<g class="qx-wave"><path d="M' + (x + 9) + ' ' + (b - 22) + 'q7 -4 9 -13" fill="none" stroke="' + RED + '" stroke-width="4.2"/><circle cx="' + (x + 18) + '" cy="' + (b - 36) + '" r="2.6" fill="' + GRN + '"/></g>';
    s += '<circle cx="' + x + '" cy="' + (b - 33) + '" r="6.5" fill="#f2c9a8"/>';
    s += '<path d="M' + (x - 7) + ' ' + (b - 33) + 'Q' + (x - 8) + ' ' + (b - 21) + ' ' + x + ' ' + (b - 19) + 'Q' + (x + 8) + ' ' + (b - 21) + ' ' + (x + 7) + ' ' + (b - 33) + 'Q' + x + ' ' + (b - 28) + ' ' + (x - 7) + ' ' + (b - 33) + 'Z" fill="' + SNOW + '"/>';
    s += '<circle cx="' + x + '" cy="' + (b - 31.5) + '" r="1.6" fill="#e5998b" stroke="none"/><circle cx="' + (x - 2.6) + '" cy="' + (b - 34.5) + '" r=".9" fill="' + OUT + '" stroke="none"/><circle cx="' + (x + 2.6) + '" cy="' + (b - 34.5) + '" r=".9" fill="' + OUT + '" stroke="none"/>';
    s += '<path d="M' + (x - 7) + ' ' + (b - 37) + 'Q' + (x - 2) + ' ' + (b - 50) + ' ' + (x + 10) + ' ' + (b - 46) + 'L' + (x + 7) + ' ' + (b - 37) + 'Z" fill="' + RED + '"/>';
    s += '<rect x="' + (x - 8) + '" y="' + (b - 39.5) + '" width="16" height="4" rx="2" fill="' + SNOW + '"/><circle cx="' + (x + 11) + '" cy="' + (b - 46) + '" r="2.6" fill="' + SNOW + '"/>';
    return s + '</g>';
  }
  function snowman(x) {
    return '<g stroke="' + SNOWL + '" stroke-width="1.1"><circle cx="' + x + '" cy="143" r="9.5" fill="' + SNOW + '"/><circle cx="' + x + '" cy="128" r="7" fill="' + SNOW + '"/>' +
      '<circle cx="' + x + '" cy="117" r="5.2" fill="' + SNOW + '"/></g><path d="M' + (x - 5) + ' 122.5q5 2.5 10 0l1.5 5" fill="none" stroke="' + RED + '" stroke-width="2.4" stroke-linecap="round"/>' +
      '<path d="M' + x + ' 117.5l5.5 1.2l-5.5 1.1Z" fill="#e8955a"/><circle cx="' + (x - 1.8) + '" cy="115.6" r=".8" fill="' + OUT + '"/><circle cx="' + (x + 1.8) + '" cy="115.6" r=".8" fill="' + OUT + '"/>' +
      '<path d="M' + (x - 5) + ' 112.5h10M' + (x - 3.4) + ' 112.5v-6h6.8v6" fill="#3d3532" stroke="#3d3532" stroke-width="1.2"/>' +
      '<path d="M' + (x - 7) + ' 128l-7 -6M' + (x + 7) + ' 128l7 -5" stroke="#8a5a44" stroke-width="1.3" stroke-linecap="round"/>';
  }
  function village() {
    var s = '<svg viewBox="0 0 1200 170" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg">' +
      '<defs>' + FILTER + '<linearGradient id="qx-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4d5b82" stop-opacity="0"/><stop offset=".42" stop-color="#4d5b82" stop-opacity=".5"/><stop offset="1" stop-color="#46547a" stop-opacity=".82"/></linearGradient></defs>' +
      '<rect width="1200" height="170" fill="url(#qx-sky)"/><g filter="url(#qx-cr)">';
    [[300, 82, 2.6], [355, 96, 2], [540, 72, 2.2], [610, 90, 3], [680, 70, 2], [860, 80, 2.4], [930, 95, 2], [1000, 76, 2.8], [230, 100, 2], [1080, 88, 2.2], [120, 84, 2.6], [705, 98, 1.8]].forEach(function (p, i) { s += star4(p[0], p[1], p[2], 'qx-tw' + (i % 3)); });
    s += '<path d="M478 70a11 11 0 1 0 9 17a9 9 0 1 1 -9 -17Z" fill="#f6e7b0" stroke="#d9c58a" stroke-width="1"/>';
    var hills = 'M0 122', yy = [122, 104, 118, 101, 115, 108, 119, 103, 114, 106, 120, 110, 118];
    for (var i = 1; i < yy.length; i++) hills += 'Q' + f((i - .5) * 100) + ' ' + (yy[i - 1] + yy[i]) / 2 + ' ' + (i * 100) + ' ' + yy[i];
    s += '<path d="' + hills + 'L1200 170L0 170Z" fill="#dfe6ef" stroke="' + SNOWL + '" stroke-width="1"/>';
    [[60, 120, 20], [175, 112, 16], [430, 113, 14], [690, 118, 15], [1040, 112, 18], [1145, 118, 15], [585, 109, 12]].forEach(function (p) { s += pine(p[0], p[1], p[2], true); });
    s += house(70, 50, 36, CRM, '#9c4a42', { ch: 1 }) + house(250, 44, 32, RED2, '#4b6f57') + house(310, 62, 44, CRM, '#9c4a42', { ch: 1, wreath: 1 }) +
      house(388, 40, 30, GRN2, '#9c4a42') + house(560, 54, 40, RED, '#4b6f57', { ch: 1, wreath: 1 }) + house(630, 42, 30, CRM, '#4b6f57') +
      house(905, 48, 36, GRN2, '#9c4a42', { ch: 1 }) + house(968, 58, 42, RED2, '#4b6f57', { wreath: 1 }) + house(1080, 44, 32, CRM, '#9c4a42', { ch: 1 });
    [[205, 152, 34], [455, 152, 28], [700, 152, 30], [868, 152, 36], [1045, 152, 30], [1170, 152, 34], [30, 152, 30]].forEach(function (p) { s += pine(p[0], p[1], p[2], true); });
    s += snowman(510) + bigTree(775) + santa(835);
    var g = 'M0 151';
    for (var k = 1; k <= 20; k++) g += 'Q' + (k * 60 - 30) + ' ' + (k % 2 ? 147 : 155) + ' ' + (k * 60) + ' ' + (k % 3 ? 151 : 150);
    s += '<path d="' + g + 'L1200 170L0 170Z" fill="' + SNOW + '" stroke="' + SNOWL + '" stroke-width="1.1"/>';
    return s + '</g></svg>';
  }
  function sleigh() {
    var s = '<svg viewBox="0 0 210 72" xmlns="http://www.w3.org/2000/svg"><defs>' + FILTER.replace('qx-cr', 'qx-cr2') + '</defs><g filter="url(#qx-cr2)" stroke="' + OUT + '" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round">';
    function deer(cx, lead) {
      var r = '<path d="M' + (cx - 10) + ' 40l-9 7M' + (cx - 6) + ' 41l-6 9M' + (cx + 8) + ' 40l9 5M' + (cx + 11) + ' 38l11 2" fill="none" stroke="#7a5a40" stroke-width="2.2"/>';
      r += '<ellipse cx="' + cx + '" cy="35" rx="15" ry="7.5" fill="#b08560"/><path d="M' + (cx - 15) + ' 33l-4 -3l1 5Z" fill="' + SNOW + '"/>';
      r += '<path d="M' + (cx + 9) + ' 31q4 -8 9 -11" fill="none" stroke="#b08560" stroke-width="6"/>';
      r += '<ellipse cx="' + (cx + 21) + '" cy="19" rx="6.5" ry="5" fill="#b08560"/><circle cx="' + (cx + 22.5) + '" cy="17.5" r="1" fill="' + OUT + '" stroke="none"/>';
      r += '<circle cx="' + (cx + 27.5) + '" cy="20" r="' + (lead ? 2.6 : 1.8) + '" fill="' + (lead ? '#e0574b' : '#5a4436') + '"/>';
      r += '<path d="M' + (cx + 18) + ' 15l-3 -8l-4 -1M' + (cx + 16) + ' 9l3 -3M' + (cx + 21) + ' 14l1 -8l4 -2M' + (cx + 22) + ' 8l-3 -3" fill="none" stroke="#8a5a44" stroke-width="1.6"/>';
      return r + '<path d="M' + (cx - 4) + ' 30q6 3 12 0" fill="none" stroke="' + RED + '" stroke-width="2.2"/>';
    }
    s += '<path d="M92 40C115 34 120 36 140 33M92 42C130 40 140 38 175 33" fill="none" stroke="' + OCH + '" stroke-width="1.6"/>';
    s += deer(128, false) + deer(170, true);
    s += '<path d="M10 62H86q10 0 10 -9" fill="none" stroke="' + OCH + '" stroke-width="2.6"/><path d="M30 56v6M72 56v6" stroke="' + OCH + '" stroke-width="2"/>';
    s += '<ellipse cx="28" cy="24" rx="12" ry="12" fill="#a8825e"/><path d="M22 14l3 -6l3 5" fill="#a8825e"/><rect x="24" y="8" width="8" height="7" fill="' + GRN2 + '"/><path d="M28 8v7" stroke="' + RED + '" stroke-width="1.6"/>';
    s += '<circle cx="58" cy="25" r="10.5" fill="' + RED + '"/><circle cx="61" cy="12" r="6.2" fill="#f2c9a8"/><path d="M54.5 12q0 9 6.5 10q6.5 -1 6.5 -10q-6.5 4 -13 0Z" fill="' + SNOW + '"/>';
    s += '<path d="M55 8q2 -9 -9 -7l-1 4l10 4Z" fill="' + RED + '"/><circle cx="45" cy="5" r="2.4" fill="' + SNOW + '"/><rect x="54" y="6" width="14" height="3.5" rx="1.7" fill="' + SNOW + '"/>';
    s += '<circle cx="63.5" cy="11" r=".9" fill="' + OUT + '" stroke="none"/><path d="M66 24q8 -4 10 -14" fill="none" stroke="' + RED + '" stroke-width="4"/><circle cx="76" cy="9" r="2.5" fill="' + GRN + '"/>';
    s += '<path d="M14 30H84q10 0 10 10v4q0 10 -12 10H26q-14 0 -14 -12Z" fill="' + RED + '"/><path d="M18 36H88" stroke="' + OCH + '" stroke-width="1.8" stroke-dasharray="3 3"/>';
    s += '<path d="M14 30q-6 -2 -6 -9q4 2 8 9" fill="' + RED + '"/>';
    return s + '</g></svg>';
  }
  // Kredkowa faktura (szum i zniekształcenie) jest kosztowna: ruch pod tym filtrem kazał przeglądarce liczyć cały pas domków
  // od nowa w każdej klatce i zacinał inne animacje na stronie. Dlatego nieruchoma część to obraz, liczony raz, a migoczące
  // gwiazdy, bombki, dym i machająca ręka leżą w osobnej warstwie bez filtru.
  function img(svg) { return '<img alt="" src="data:image/svg+xml,' + encodeURIComponent(svg) + '">'; }
  function villageHtml() {
    var mv = '', st = village().replace(/<g class="qx-wave">[\s\S]*?<\/g>|<(?:path|circle) class="qx-(?:tw[12]|star|smoke)"[^>]*\/>/g, function (m) {
      mv += m.indexOf('qx-wave') > 0 ? '<g stroke="' + OUT + '" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round">' + m + '</g>' : m; return '';
    });
    return img(st) + '<svg viewBox="0 0 1200 170" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg">' + mv + '</svg>';
  }
  function garlandUrl() {
    var g = '<svg xmlns="http://www.w3.org/2000/svg" width="240" height="46" viewBox="0 0 240 46"><defs>' + FILTER + '</defs><g filter="url(#qx-cr)" stroke="' + OUT + '" stroke-width="1.1" stroke-linejoin="round">' +
      '<path d="M-2 5Q120 34 242 5" fill="none" stroke="#3e6b4c" stroke-width="4.5" stroke-linecap="round"/><path d="M-2 5Q120 34 242 5" fill="none" stroke="' + GRN2 + '" stroke-width="1.6" stroke-dasharray="2 4" stroke-linecap="round"/>';
    [[60, 13.8, RED, 6], [120, 17.5, GRN, 7], [180, 13.8, OCH, 6]].forEach(function (b) {
      g += '<path d="M' + b[0] + ' ' + b[1] + 'v' + (b[3] + 1) + '" stroke="' + OUT + '" stroke-width=".9"/><rect x="' + (b[0] - 2.3) + '" y="' + (b[1] + b[3] - 1) + '" width="4.6" height="3.4" rx=".8" fill="' + OCH + '"/>' +
        '<circle cx="' + b[0] + '" cy="' + (b[1] + b[3] + 2.4 + b[3] * .9) + '" r="' + (b[3] * .95) + '" fill="' + b[2] + '"/>' +
        '<path d="M' + (b[0] - b[3] * .45) + ' ' + (b[1] + b[3] + 1 + b[3] * .7) + 'q' + (b[3] * .2) + ' -' + (b[3] * .35) + ' ' + (b[3] * .55) + ' -' + (b[3] * .45) + '" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="1.6" stroke-linecap="round"/>';
    });
    g += '<path d="M0 4q-9 -5 -15 2q7 -1 6 5q4 -5 9 -7ZM0 4q9 -5 15 2q-7 -1 -6 5q-4 -5 -9 -7Z" fill="' + GRN + '"/><circle cx="-1.5" cy="6" r="2.4" fill="' + RED + '"/><circle cx="2.2" cy="6.8" r="2.2" fill="' + RED + '"/>';
    g += '<path d="M240 4q-9 -5 -15 2q7 -1 6 5q4 -5 9 -7ZM240 4q9 -5 15 2q-7 -1 -6 5q-4 -5 -9 -7Z" fill="' + GRN + '"/><circle cx="238.5" cy="6" r="2.4" fill="' + RED + '"/><circle cx="242.2" cy="6.8" r="2.2" fill="' + RED + '"/>';
    g += '</g></svg>';
    return 'url("data:image/svg+xml,' + encodeURIComponent(g) + '")';
  }

  // ---------- warstwa ozdób ----------
  var CSS = [
    '.qx-vil,.qx-top,.qx-snow,.qx-sleigh{position:fixed;pointer-events:none;z-index:-1}',
    '.qx-vil{left:0;right:0;bottom:var(--qx-off,0px);height:clamp(78px,14.2vw,180px)}',
    '.qx-vil img,.qx-vil svg{position:absolute;inset:0;display:block;width:100%;height:100%}.qx-vil img{-webkit-mask-image:linear-gradient(to bottom,transparent,#000 38%);mask-image:linear-gradient(to bottom,transparent,#000 38%)}',
    '.qx-top{left:0;right:0;top:0;height:46px;background-repeat:repeat-x;background-size:240px 46px;background-position:center top;opacity:.92}',
    '.qx-snow{inset:0;overflow:hidden}',
    '.qx-snow i{position:absolute;top:-14px;left:var(--x);width:var(--s);height:var(--s);border-radius:50%;background:#dbe4ef;box-shadow:0 0 0 1px rgba(110,130,165,.28);opacity:.85;animation:qxfall var(--d) linear var(--dl) infinite}',
    '@keyframes qxfall{0%{transform:translate(0,0)}50%{transform:translate(var(--w),52vh)}100%{transform:translate(0,104vh)}}',
    '.qx-sleigh{left:0;bottom:calc(var(--qx-off,0px) + clamp(78px,14.2vw,180px) * .5);width:clamp(120px,13vw,190px);transform:translateX(-120%);animation:qxride 75s linear 4s infinite}',
    '.qx-sleigh img{display:block;width:100%;animation:qxbob 2.6s ease-in-out infinite}',
    '@keyframes qxride{0%{transform:translate(-120%,22px)}16%{transform:translate(48vw,-14px)}32%{transform:translate(calc(100vw + 10px),4px)}100%{transform:translate(calc(100vw + 10px),4px)}}',
    '@keyframes qxbob{50%{transform:translateY(-5px) rotate(-1.5deg)}}',
    '.qx-vil .qx-tw1{animation:qxtw 3.2s ease-in-out infinite}.qx-vil .qx-tw2{animation:qxtw 4.4s ease-in-out 1.1s infinite}',
    '.qx-vil .qx-star{animation:qxtw 5s ease-in-out infinite;transform-box:fill-box;transform-origin:center}',
    '@keyframes qxtw{50%{opacity:.35}}',
    '.qx-vil .qx-wave{transform-box:fill-box;transform-origin:0% 100%;animation:qxwave 2.4s ease-in-out infinite}',
    '@keyframes qxwave{0%,60%,100%{transform:rotate(0)}20%{transform:rotate(14deg)}40%{transform:rotate(-6deg)}}',
    '.qx-vil .qx-smoke{animation:qxsmoke 6s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 100%}',
    '@keyframes qxsmoke{50%{transform:translateY(-2px) scaleX(1.25);opacity:.55}}',
    'html.qx-calm .qx-snow,html.qx-calm .qx-sleigh{display:none}',
    'html.qx-calm .qx-vil *{animation:none!important}',
    '@media print{.qx-vil,.qx-top,.qx-snow,.qx-sleigh{display:none}}'
  ].join('\n');
  var els = null;
  function build() {
    if (els || !document.body) return;
    if (!document.getElementById('qx-css')) { var st = document.createElement('style'); st.id = 'qx-css'; st.textContent = CSS; document.head.appendChild(st); }
    var top = document.createElement('div'); top.className = 'qx-top'; top.style.backgroundImage = garlandUrl();
    var vil = document.createElement('div'); vil.className = 'qx-vil'; vil.innerHTML = villageHtml();
    var sl = document.createElement('div'); sl.className = 'qx-sleigh'; sl.innerHTML = img(sleigh());
    var sn = document.createElement('div'); sn.className = 'qx-snow';
    var h = ''; for (var i = 0; i < 16; i++) {
      var sz = 3 + Math.random() * 5;
      h += '<i style="--x:' + (Math.random() * 100).toFixed(1) + '%;--s:' + sz.toFixed(1) + 'px;--d:' + (16 + Math.random() * 14).toFixed(1) + 's;--dl:-' + (Math.random() * 30).toFixed(1) + 's;--w:' + (Math.random() * 60 - 30).toFixed(0) + 'px"></i>';
    }
    sn.innerHTML = h;
    els = [top, sn, vil, sl];
    els.forEach(function (e) { e.setAttribute('aria-hidden', 'true'); document.body.appendChild(e); });
    offset();
  }
  function remove() { if (els) els.forEach(function (e) { e.remove(); }); els = null; }
  // dolne paski (menu QUOZ na telefonie, pasek prowadzącego na ekranie TV, zakładki Q Matury): wioska stoi na nich, a nie pod nimi
  function offset() {
    var off = 0;
    ['.qn-bar', '.hostbar', '.hbar', '#tabbar'].forEach(function (s) {
      var e = document.querySelector(s); if (!e) return;
      var cs = getComputedStyle(e); if (cs.position !== 'fixed' || cs.display === 'none') return;
      var r = e.getBoundingClientRect(); if (r.height && r.top < innerHeight && r.bottom >= innerHeight - 2) off = Math.max(off, r.height);
    });
    document.documentElement.style.setProperty('--qx-off', off + 'px');
  }
  function sync() {
    var h = document.documentElement;
    h.classList.toggle('qx-on', on());
    if (!document.body) return;
    h.classList.toggle('qx-calm', calm());
    if (deco()) { if (els && !els[0].isConnected) els = null; build(); offset(); } else remove();
  }
  window.QSwieta = { on: on, set: set, sync: sync, deco: deco, forced: function () { return forced; } };
  window.addEventListener('storage', function (e) { if (e.key === K || e.key === 'quoz_profil') { if (window.QProfil) QProfil.apply(); else sync(); } });
  function start() { sync(); refresh(); window.addEventListener('resize', offset); setInterval(function () { if (els || deco()) sync(); }, 2000); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
