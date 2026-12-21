// Q Matura: „Q Matura na ekranie” – animacja pokazująca, jak dodać aplikację do ekranu telefonu lub tabletu.
// Jeden rysunek SVG na system (iPhone, iPad, Android); wygląd zależy tylko od czasu (rysuj(t)), więc tę samą
// animację pokazuje aplikacja, strona ekran.html i skrypt nagrywający film (narzedzia/klipy/ekran.py).
// Nazwy przycisków według pomocy Apple i Google (stan: grudzień 2026). Po zmianie nazw popraw KROKI, UWAGI i rysunek.
(function () {
  'use strict';
  var NAZWY = { iphone: 'iPhone', ipad: 'iPad', android: 'Android' };
  var KROKI = {
    iphone: ['W Safari stuknij przycisk z trzema kropkami obok paska adresu.', 'Wybierz „Udostępnij”.',
      'Przewiń listę i wybierz „Do ekranu głównego”.', 'Zostaw włączoną opcję „Otwórz jako aplikację www” i stuknij „Dodaj”.',
      'Na ekranie telefonu pojawi się ikona Q Matury. Stuknij ją.', 'Q Matura zajmuje cały ekran, bez paska adresu.'],
    ipad: ['W Safari stuknij przycisk udostępniania: kwadrat ze strzałką w górę.', 'Przewiń listę i wybierz „Do ekranu głównego”.',
      'Zostaw włączoną opcję „Otwórz jako aplikację www” i stuknij „Dodaj”.',
      'Na ekranie tabletu pojawi się ikona Q Matury. Stuknij ją.', 'Q Matura zajmuje cały ekran, bez paska adresu.'],
    android: ['W Chrome stuknij trzy kropki obok paska adresu.', 'Wybierz „Zainstaluj i utwórz skrót”.', 'Stuknij „Zainstaluj”.',
      'Na ekranie pojawi się ikona Q Matury. Stuknij ją.', 'Q Matura zajmuje cały ekran, bez paska adresu.']
  };
  var STARSZE = 'W starszych wersjach systemu ta pozycja nazywa się „Do ekranu początkowego”. Jeśli jej nie widzisz, stuknij „Pokaż więcej” albo „Edytuj czynności” na końcu listy.';
  var UWAGI = {
    iphone: ['Jeśli Safari od razu pokazuje przycisk udostępniania (kwadrat ze strzałką w górę), stuknij go i przejdź do kroku 3.', STARSZE],
    ipad: [STARSZE],
    android: ['Na tablecie kroki są takie same.', 'W starszych wersjach Chrome ta pozycja nazywa się „Zainstaluj aplikację” albo „Dodaj do ekranu głównego”.',
      'W przeglądarce Samsung Internet otwórz menu i wybierz „Dodaj stronę do”, a potem „Ekran startowy”.']
  };
  // kolejne widoki: stuknięcie w kroku k prowadzi do widoku k + 1
  var WIDOKI = {
    iphone: ['strona', 'menu', 'lista', 'okno', 'pulpit', 'apka'],
    ipad: ['strona', 'lista', 'okno', 'pulpit', 'apka'],
    android: ['strona', 'menu', 'okno', 'pulpit', 'apka']
  };
  var KROK = 3200, OSTATNI = 4200;   // czas kroku w ms

  function mm(q) { try { return !!(window.matchMedia && window.matchMedia(q).matches); } catch (e) { return false; } }
  function zainstalowana() {
    return navigator.standalone === true || ['standalone', 'fullscreen', 'minimal-ui'].some(function (m) { return mm('(display-mode: ' + m + ')'); });
  }
  // system urządzenia; iPadOS przedstawia się jako Mac, rozpoznajemy go po ekranie dotykowym. Komputer: ''
  function urzadzenie() {
    var u = navigator.userAgent || '';
    if (/iPhone|iPod/.test(u)) return 'iphone';
    if (/iPad/.test(u) || (/Macintosh/.test(u) && navigator.maxTouchPoints > 1)) return 'ipad';
    return /Android/.test(u) ? 'android' : '';
  }
  // przeglądarka wbudowana w Facebooka, Messengera lub Instagram nie potrafi dodać strony do ekranu
  function wAplikacji() { return /FBAN|FBAV|FB_IAB|Instagram|Messenger/.test(navigator.userAgent || ''); }

  // Chrome na Androidzie pozwala zainstalować aplikację jednym przyciskiem
  var instal = null;
  window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); instal = e; });
  window.addEventListener('appinstalled', function () { instal = null; });

  // ---------- rysunek ----------
  var nr = 0;
  function T(x, y, s, o) {
    o = o || {};
    return '<text x="' + x + '" y="' + y + '" font-size="' + (o.r || 13) + '" fill="' + (o.k || '#1c1c1e') + '"' + (o.b ? ' font-weight="' + o.b + '"' : '') +
      (o.a ? ' text-anchor="' + o.a + '"' : '') + '>' + s + '</text>';
  }
  function R(x, y, w, h, r, k, d) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + r + '" fill="' + k + '"' + (d ? ' ' + d : '') + '/>'; }
  function ikona(x, y, a) {
    return '<svg x="' + x + '" y="' + y + '" width="' + a + '" height="' + a + '" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#064c77"/>' +
      '<circle cx="32" cy="32" r="19" fill="none" stroke="#a8d8f3" stroke-opacity=".28" stroke-width="8.5"/>' +
      '<circle cx="32" cy="32" r="19" fill="none" stroke="#f2c862" stroke-width="8.5" stroke-linecap="round" stroke-dasharray="81.18 119.38" transform="rotate(-90 32 32)"/>' +
      '<path d="M21.45 25.3L10.47 18.34" stroke="#00395b" stroke-width="6.5" stroke-linecap="round"/><path d="M21.45 25.3L10.47 18.34" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/></svg>';
  }
  function kropki(x, y, pion, k) {
    return [-5, 0, 5].map(function (d) { return '<circle cx="' + (pion ? x : x + d) + '" cy="' + (pion ? y + d : y) + '" r="1.8" fill="' + k + '"/>'; }).join('');
  }
  function udost(x, y, k) {   // kwadrat ze strzałką w górę
    return '<g fill="none" stroke="' + k + '" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M' + (x - 3.5) + ' ' + (y - 2) + 'h-3v10h13v-10h-3"/><path d="M' + x + ' ' + (y + 3) + 'v-12M' + (x - 3.5) + ' ' + (y - 5.5) + 'l3.5 -3.5l3.5 3.5"/></g>';
  }
  function plus(x, y, k) { return '<g fill="none" stroke="' + k + '" stroke-width="1.6" stroke-linecap="round"><rect x="' + (x - 7) + '" y="' + (y - 7) + '" width="14" height="14" rx="3.5"/><path d="M' + (x - 3.5) + ' ' + y + 'h7M' + x + ' ' + (y - 3.5) + 'v7"/></g>'; }

  // uproszczony ekran Start Q Matury; y0 – górna krawędź treści, dol – czy widać dolny pasek aplikacji
  function start(W, H, y0, dol) {
    var c = W / 2, r = 46, o = 2 * Math.PI * r, s = R(0, 0, W, H, 0, '#f3f6f6') + R(0, 0, W, y0 + 34, 0, '#00466e') + T(14, y0 + 22, 'Q Matura', { k: '#fff', b: 700, r: 14 });
    var y = y0 + 46, w = W - 24;
    s += R(12, y, w, 76, 12, '#fff', 'stroke="#d6e2e4"') + T(24, y + 23, 'Teraz', { b: 700, r: 13 }) + R(24, y + 33, w * .55, 7, 3.5, '#d6e2e4') + R(24, y + 47, 84, 20, 8, '#0072b2') + T(66, y + 61, 'Zaczynam', { k: '#fff', r: 10.5, a: 'middle', b: 700 });
    y += 88;
    s += R(12, y, w, 172, 12, '#00466e') + '<circle cx="' + c + '" cy="' + (y + 64) + '" r="' + r + '" fill="none" stroke="#a8d8f3" stroke-opacity=".28" stroke-width="10"/><circle cx="' + c + '" cy="' + (y + 64) + '" r="' + r + '" fill="none" stroke="#f2c862" stroke-width="10" stroke-linecap="round" stroke-dasharray="' + o * .68 + ' ' + o + '" transform="rotate(-90 ' + c + ' ' + (y + 64) + ')"/>' +
      T(c, y + 68, '68%', { k: '#fff', b: 700, r: 20, a: 'middle' }) + T(c, y + 82, 'prognoza', { k: '#cfe4f0', r: 9, a: 'middle' }) + T(c, y + 143, 'Nie zadania, a wyzwania!', { k: '#fff', b: 700, r: 13, a: 'middle' }) + R(c - 60, y + 153, 120, 5, 2.5, '#5d8cab');
    y += 184;
    s += R(12, y, w, 150, 12, '#fff', 'stroke="#d6e2e4"') + T(24, y + 23, 'Najbliższe dni', { b: 700, r: 13 });
    for (var i = 0; i < 7; i++) { var x = 24 + i * (w - 24) / 7; s += R(x, y + 36, (w - 24) / 7 - 6, 40, 7, i ? '#e6f1f8' : '#0072b2'); }
    s += R(24, y + 90, w * .7, 7, 3.5, '#d6e2e4') + R(24, y + 105, w * .5, 7, 3.5, '#d6e2e4');
    if (dol) {
      s += R(0, H - 58, W, 58, 0, '#fff') + '<path d="M0 ' + (H - 58) + 'H' + W + '" stroke="#d6e2e4"/>';
      ['Start', 'Ćwicz', 'Wzory', 'Postępy', 'Menu'].forEach(function (n, i) {
        var x = W * (i + .5) / 5, k = i ? '#5d6b6d' : '#0072b2';
        s += '<circle cx="' + x + '" cy="' + (H - 40) + '" r="6.5" fill="none" stroke="' + k + '" stroke-width="2"/>' + T(x, H - 19, n, { k: k, r: 9.5, a: 'middle', b: i ? 400 : 700 });
      });
    }
    return s;
  }
  function godzina(W, k) { return T(26, 23, '9:41', { b: 700, r: 12, k: k }) + '<rect x="' + (W - 44) + '" y="14" width="20" height="10" rx="3" fill="none" stroke="' + k + '"/>' + R(W - 42, 16, 13, 6, 1.5, k); }

  function pulpit(W, H, tab) {
    var kol = 4, a = tab ? 58 : 50, od = W / kol, s = '<rect width="' + W + '" height="' + H + '" fill="url(#TLO)"/>' + godzina(W, '#fff'), M = [0, 0], n = 0;
    var BARWY = ['#7fb2d6', '#c9a86a', '#8fc0a9', '#b79cc9', '#d79a86', '#86a9c9', '#c2c98b'];
    for (var w = 0; w < 2; w++) for (var i = 0; i < kol; i++) {
      var x = od * (i + .5) - a / 2, y = 64 + w * (a + 42);
      if (n === 7) M = [x, y]; else s += R(x, y, a, a, a * .23, BARWY[n], 'opacity=".75"') + R(x + a * .2, y + a + 9, a * .6, 5, 2.5, '#fff', 'opacity=".45"');
      n++;
    }
    s += R(14, H - a - 34, W - 28, a + 20, 22, '#fff', 'opacity=".22"');
    for (i = 0; i < kol; i++) s += R(14 + (W - 28) * (i + .5) / kol - a / 2, H - a - 24, a, a, a * .23, BARWY[(i + 3) % 7], 'opacity=".75"');
    return { s: s, m: M, a: a };
  }

  function scena(os) {
    var tab = os === 'ipad', and = os === 'android', W = tab ? 450 : 290, H = 600, id = 'qe' + (++nr), G = {}, tap = {}, N = '#0a7aff', c = W / 2;
    var pul = pulpit(W, H, tab), ik = [pul.m[0] + pul.a / 2, pul.m[1] + pul.a / 2];
    // 1. strona w przeglądarce
    if (os === 'iphone') {
      G.strona = start(W, H, 34, false) + godzina(W, '#fff') + R(0, H - 74, W, 74, 0, '#f3f6f6', 'opacity=".92"') +
        '<circle cx="32" cy="' + (H - 42) + '" r="19" fill="#fff" stroke="#d5d9dc"/><path d="M35 ' + (H - 48) + 'l-6 6l6 6" fill="none" stroke="#1c1c1e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>' +
        R(60, H - 61, W - 120, 38, 19, '#fff', 'stroke="#d5d9dc"') + T(c, H - 38, 'mstyborski.github.io', { a: 'middle', r: 12 }) +
        '<circle cx="' + (W - 32) + '" cy="' + (H - 42) + '" r="19" fill="#fff" stroke="#d5d9dc"/>' + kropki(W - 32, H - 42, false, '#1c1c1e');
      tap.strona = [W - 32, H - 42];
      var mx = W - 206, my = H - 236;
      G.menu = R(mx, my, 194, 164, 18, '#fff', 'filter="url(#CIEN)"') + R(mx + 8, my + 8, 178, 36, 10, '#e6f1f8') + udost(mx + 27, my + 26, N) + T(mx + 46, my + 31, 'Udostępnij', { r: 14, b: 600 }) +
        [0, 1, 2].map(function (i) { return R(mx + 20, my + 60 + i * 33, 14, 14, 4, '#d5d9dc') + R(mx + 46, my + 63 + i * 33, [104, 82, 118][i], 8, 4, '#e2e5e8'); }).join('');
      tap.menu = [mx + 154, my + 26];
    } else {
      var pasek = tab ? '#eef1f3' : '#fff';
      G.strona = '<g transform="translate(0 50)">' + start(W, H - 50, 34, false) + '</g>' + R(0, 0, W, 84, 0, pasek) + godzina(W, '#1c1c1e') +
        R(tab ? 90 : 14, 40, tab ? W - 180 : W - 62, 34, 17, tab ? '#fff' : '#eef1f3') + T(tab ? c : 32, 62, 'mstyborski.github.io', { r: 12, a: tab ? 'middle' : 'start' });
      if (tab) {
        G.strona += '<path d="M34 50l-6 7l6 7" fill="none" stroke="' + N + '" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>' + udost(W - 62, 57, N) + '<path d="M' + (W - 34) + ' 57h12M' + (W - 28) + ' 51v12" stroke="' + N + '" stroke-width="1.8" stroke-linecap="round"/>';
        tap.strona = [W - 62, 57];
      } else { G.strona += kropki(W - 24, 57, true, '#1c1c1e'); tap.strona = [W - 24, 57]; }
      if (and) {
        G.menu = R(W - 226, 34, 216, 336, 14, '#fff', 'filter="url(#CIEN)"') +
          [0, 1, 2, 3, 4, 6].map(function (i) { return R(W - 210, 57 + i * 44, 15, 15, 4, '#d5d9dc') + R(W - 184, 61 + i * 44, [96, 122, 78, 110, 88, 0, 104][i], 8, 4, '#e2e5e8'); }).join('') +
          R(W - 220, 266, 204, 38, 10, '#e6f1f8') + plus(W - 203, 285, '#0b57d0') + T(W - 187, 289.5, 'Zainstaluj i utwórz skrót', { r: 13, b: 600 });
        tap.menu = [W - 203, 285];
      }
    }
    // 2. lista udostępniania (iPhone: arkusz od dołu; iPad: okienko pod przyciskiem)
    var lx = tab ? W - 304 : 0, ly = tab ? 90 : 176, lw = tab ? 290 : W, lh = tab ? 380 : H - 176, py = ly + 170;
    if (!and) {
      var wiersz = function (i, w) { return R(lx + 16, py + 78 + i * 46, lw - 32, 40, 11, '#fff') + R(lx + 30, py + 94 + i * 46, w, 8, 4, '#e2e5e8') + R(lx + lw - 46, py + 91 + i * 46, 15, 15, 4, '#d5d9dc'); };
      G.lista = R(lx, ly, lw, lh + (tab ? 0 : 30), 22, '#f0f1f5', 'filter="url(#CIEN)"') + '<clipPath id="' + id + 'l"><rect x="' + lx + '" y="' + ly + '" width="' + lw + '" height="' + lh + '" rx="22"/></clipPath><g clip-path="url(#' + id + 'l)"><g data-e="przewin">' +
        ikona(lx + 18, ly + 18, 38) + T(lx + 68, ly + 35, 'Q Matura', { b: 700, r: 14 }) + T(lx + 68, ly + 51, 'mstyborski.github.io', { r: 11, k: '#6b6b70' }) +
        [0, 1, 2, 3].map(function (i) { var x = lx + lw * (i + .5) / 4; return '<circle cx="' + x + '" cy="' + (ly + 102) + '" r="24" fill="' + ['#cfe0ee', '#d8ead9', '#ecdcc7', '#e2d6ea'][i] + '"/>' + R(x - 18, ly + 135, 36, 6, 3, '#dcdfe3'); }).join('') +
        wiersz(-2, 96) + wiersz(-1, 132) + wiersz(0, 110) + wiersz(1, 90) +
        R(lx + 16, py + 78 + 92, lw - 32, 40, 11, '#fff', 'stroke="' + N + '" stroke-width="1.6"') + T(lx + 30, py + 195, 'Do ekranu głównego', { r: 14, b: 600 }) + plus(lx + lw - 38, py + 190, N) +
        wiersz(3, 118) + wiersz(4, 84) + '</g></g>';
      tap.lista = [lx + lw - 80, py + 190 - 120];
      // 3. okno „Do ekranu głównego”
      var ow = tab ? 340 : W, ox = (W - ow) / 2, oy = tab ? 130 : 60, oh = tab ? 260 : H - 30;
      G.okno = (tab ? R(0, 0, W, H, 0, '#000', 'opacity=".22"') : '') + R(ox, oy, ow, oh, 22, '#f0f1f5', 'filter="url(#CIEN)"') +
        '<circle cx="' + (ox + 30) + '" cy="' + (oy + 28) + '" r="14" fill="#fff"/><path d="M' + (ox + 25.5) + ' ' + (oy + 23.5) + 'l9 9m0 -9l-9 9" stroke="#1c1c1e" stroke-width="1.7" stroke-linecap="round"/>' +
        T(ox + ow / 2 - 8, oy + 33, 'Do ekranu głównego', { b: 700, r: 13, a: 'middle' }) + R(ox + ow - 68, oy + 13, 56, 30, 15, N) + T(ox + ow - 40, oy + 33, 'Dodaj', { k: '#fff', b: 700, r: 13, a: 'middle' }) +
        R(ox + 16, oy + 60, ow - 32, 78, 14, '#fff') + ikona(ox + 28, oy + 73, 52) + T(ox + 94, oy + 94, 'Q Matura', { r: 15 }) + '<path d="M' + (ox + 94) + ' ' + (oy + 104) + 'H' + (ox + ow - 28) + '" stroke="#e2e5e8"/>' + T(ox + 94, oy + 123, 'mstyborski.github.io', { r: 11, k: '#6b6b70' }) +
        R(ox + 16, oy + 152, ow - 32, 48, 14, '#fff') + T(ox + 28, oy + 181, 'Otwórz jako aplikację www', { r: 13 }) + R(ox + ow - 68, oy + 163, 42, 26, 13, '#34c759') + '<circle cx="' + (ox + ow - 39) + '" cy="' + (oy + 176) + '" r="11" fill="#fff"/>';
      tap.okno = [ox + ow - 40, oy + 28];
    } else {
      G.okno = R(0, 0, W, H, 0, '#000', 'opacity=".32"') + R(20, 200, W - 40, 190, 26, '#fff', 'filter="url(#CIEN)"') + T(42, 238, 'Zainstaluj aplikację', { r: 17, b: 600 }) + ikona(42, 258, 46) + T(102, 279, 'Q Matura', { r: 14, b: 600 }) + T(102, 296, 'mstyborski.github.io', { r: 11, k: '#6b6b70' }) +
        T(W - 142, 361, 'Anuluj', { r: 14, k: '#0b57d0', a: 'end', b: 600 }) + R(W - 130, 339, 96, 34, 17, '#0b57d0') + T(W - 82, 361, 'Zainstaluj', { r: 14, k: '#fff', a: 'middle', b: 600 });
      tap.okno = [W - 82, 356];
    }
    // 4. ekran z ikoną, 5. aplikacja
    G.pulpit = pul.s + '<g data-e="ikona"><g>' + ikona(pul.m[0], pul.m[1], pul.a) + '</g>' + T(ik[0], pul.m[1] + pul.a + 15, 'Q Matura', { k: '#fff', r: 11, a: 'middle', b: 600 }) + '</g>';
    tap.pulpit = ik;
    G.apka = start(W, H, 34, true) + godzina(W, '#fff');

    var kolej = WIDOKI[os], r = tab ? 22 : 36, br = 11;
    var svg = '<svg class="qe-svg" viewBox="0 0 ' + (W + 2 * br) + ' ' + (H + 2 * br) + '" role="img" aria-label="Animacja: dodawanie Q Matury do ekranu, ' + NAZWY[os] + '" font-family="-apple-system,\'Segoe UI\',Roboto,Arial,sans-serif">' +
      '<defs><clipPath id="' + id + 'e"><rect width="' + W + '" height="' + H + '" rx="' + (r - 8) + '"/></clipPath><linearGradient id="' + id + 't" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#2f6f94"/><stop offset="1" stop-color="#17324a"/></linearGradient>' +
      '<filter id="' + id + 'c" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="4" stdDeviation="9" flood-color="#000" flood-opacity=".28"/></filter></defs>' +
      R(0, 0, W + 2 * br, H + 2 * br, r, '#1b1f24') + R(1.5, 1.5, W + 2 * br - 3, H + 2 * br - 3, r - 1, 'none', 'stroke="#59626b" stroke-width="1.2"') +
      '<g transform="translate(' + br + ' ' + br + ')"><g clip-path="url(#' + id + 'e)">' + R(0, 0, W, H, 0, '#fff') +
      kolej.map(function (k) { return '<g data-w="' + k + '">' + G[k].replace(/url\(#TLO\)/g, 'url(#' + id + 't)').replace(/url\(#CIEN\)/g, 'url(#' + id + 'c)') + '</g>'; }).join('') +
      '</g>' + '<g data-e="palec"><circle data-e="fala" r="18" fill="none" stroke="#e07b00" stroke-width="3"/><circle data-e="kolo" r="17" fill="#f2a33a" fill-opacity=".34" stroke="#fff" stroke-width="2.5"/></g></g></svg>';
    return { svg: svg, W: W, H: H, tap: tap, kolej: kolej, ik: ik, a: pul.a, lista: { x: lx, y: ly, w: lw } , tab: tab };
  }

  function od(p, a, b) { p = (p - a) / (b - a); p = p < 0 ? 0 : p > 1 ? 1 : p; return p * p * (3 - 2 * p); }

  // stan rysunku w kroku k i jego części p (0–1)
  function ustaw(el, sc, k, p) {
    var n = sc.kolej.length, konc = k === n - 1, przej = konc ? 0 : od(p, .8, 1), e = function (s) { return el.querySelector('[data-e="' + s + '"]'); };
    sc.kolej.forEach(function (w, i) {
      var g = el.querySelector('[data-w="' + w + '"]'), wej = i <= k ? 1 : i === k + 1 ? przej : 0, wyj = i === k ? przej : i < k ? 1 : 0, o = 1, tr = '';
      if (w === 'strona') o = k >= n - 2 ? 0 : 1;
      else if (w === 'pulpit') o = wej;
      else if (w === 'apka') { o = Math.min(1, wej * 2.5); if (wej < 1) { var s = .15 + .85 * wej; tr = 'translate(' + sc.ik[0] * (1 - wej) + ' ' + sc.ik[1] * (1 - wej) + ') scale(' + s + ')'; } }
      else {
        o = wej * (1 - wyj);
        if (w === 'menu' || (w === 'lista' && sc.tab)) { var a = sc.tap.strona, z = .6 + .4 * wej; tr = 'translate(' + a[0] * (1 - z) + ' ' + a[1] * (1 - z) + ') scale(' + z + ')'; }
        else if (sc.kolej[1] === 'menu' && !sc.tap.lista) o = wej * (1 - wyj);
        else { tr = 'translate(0 ' + (1 - wej) * sc.H * .8 + ')'; if (wej > 0 && !wyj) o = 1; }
      }
      g.setAttribute('opacity', o); g.style.display = o > 0 ? '' : 'none'; if (tr) g.setAttribute('transform', tr); else g.removeAttribute('transform');
    });
    var w = sc.kolej[k], pr = e('przewin'), il = sc.kolej.indexOf('lista');
    if (pr) pr.setAttribute('transform', 'translate(0 ' + (-120 * (k > il ? 1 : k === il ? od(p, .05, .38) : 0)) + ')');
    var ip = sc.kolej.indexOf('pulpit'), sk = k > ip ? 1 : k === ip ? od(p, .02, .2) : 0, iko = e('ikona');
    iko.setAttribute('opacity', sk); iko.setAttribute('transform', 'translate(' + sc.ik[0] * (1 - (.4 + .6 * sk)) + ' ' + sc.ik[1] * (1 - (.4 + .6 * sk)) + ') scale(' + (.4 + .6 * sk) + ')');
    var pal = e('palec'), t = sc.tap[w];
    if (!t) { pal.setAttribute('opacity', 0); return; }
    var d = od(p, .3, .58), st = od(p, .6, .67) * (1 - od(p, .67, .76)), fa = od(p, .64, .82);
    pal.setAttribute('opacity', od(p, .26, .36) * (1 - od(p, .8, .9)));
    pal.setAttribute('transform', 'translate(' + (t[0] + (sc.W / 2 - t[0]) * .5 * (1 - d)) + ' ' + (t[1] + (t[1] > sc.H / 2 ? -90 : 110) * (1 - d)) + ')');
    e('kolo').setAttribute('r', 17 - 5 * st); e('fala').setAttribute('r', 14 + 20 * fa); e('fala').setAttribute('opacity', fa > 0 ? 1 - fa : 0);
  }

  var CSS = '.qe-tabs{display:flex;gap:6px;justify-content:center;margin:10px 0}.qe-tabs button{font:inherit;font-size:.92em;padding:8px 14px;min-height:40px;border-radius:12px;border:1.5px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}' +
    '.qe-tabs button[aria-pressed=true]{background:var(--acc2);border-color:var(--acc);color:var(--acc);font-weight:700}' +
    '.qe-uklad{display:flex;flex-direction:column;align-items:center;gap:10px}.qe-svg{display:block;height:min(38vh,430px);width:auto;max-width:100%}' +
    '.qe-kroki{list-style:none;margin:0;padding:0;width:100%}.qe-kroki button{display:flex;gap:10px;align-items:baseline;width:100%;text-align:left;font:inherit;color:var(--mut);background:none;border:0;border-radius:10px;padding:6px 8px;cursor:pointer}' +
    '.qe-kroki b{flex:none;min-width:1.2em;color:inherit}.qe-kroki button[aria-current]{background:var(--acc2);color:var(--ink)}.qe-kroki button[aria-current] b{color:var(--acc)}' +
    '.qe-ster{display:flex;gap:8px;justify-content:center}.qe-ster button{font:inherit;font-size:.9em;padding:7px 14px;min-height:40px;border-radius:10px;border:1.5px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}' +
    '.qe-uw{margin:10px 0 0;padding:0;list-style:none;color:var(--mut);font-size:.88em}.qe-uw li{margin:6px 0}.qe-kod{background:var(--acc2);border-radius:12px;padding:10px 12px;margin:12px 0 0}' +
    '@media(min-width:620px){.qe-uklad{flex-direction:row;align-items:center;gap:20px}.qe-svg{height:min(56vh,480px);flex:none;max-width:52%}.qe-pr{flex:1;min-width:0}}' +
    // na telefonie numery kroków w jednym rzędzie, a pod nimi treść bieżącego kroku: wszystko widać bez przewijania
    '.qe-teraz{margin:6px 0 10px;min-height:3em;text-align:center;text-wrap:balance}@media(max-width:619px){.qe-pr{width:100%}.qe-kroki{display:flex;justify-content:center;gap:4px}.qe-kroki button{width:40px;height:40px;padding:0;justify-content:center;align-items:center}.qe-kroki b{min-width:0}.qe-kroki span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}}@media(min-width:620px){.qe-teraz{display:none}}';
  function styl() { if (document.getElementById('qe-css')) return; var s = document.createElement('style'); s.id = 'qe-css'; s.textContent = CSS; document.head.appendChild(s); }

  // odtwarzacz w elemencie el; o: os, spokojnie (bez ruchu – kroki zmienia czytelnik), kod (kod ucznia do ponownego logowania)
  function pokaz(el, o) {
    o = o || {}; styl();
    var tu = urzadzenie(), os = o.os || tu || 'iphone', stop = o.spokojnie || mm('(prefers-reduced-motion: reduce)'), k = 0, t = 0, ost = 0, raf = 0, sc, box, li, gra;
    function widok() {
      t = 0; k = 0; sc = scena(os);
      el.innerHTML = (wAplikacji() ? '<p class="qe-kod">Ta strona jest otwarta wewnątrz innej aplikacji, na przykład Facebooka, i stąd nie można jej dodać do ekranu. Otwórz ją najpierw w ' + (os === 'android' ? 'Chrome' : 'Safari') + '.</p>' : '') +
        '<div class="qe-tabs" role="group" aria-label="Urządzenie">' + Object.keys(NAZWY).map(function (n) { return '<button data-os="' + n + '" aria-pressed="' + (n === os) + '">' + NAZWY[n] + '</button>'; }).join('') + '</div>' +
        '<div class="qe-uklad">' + sc.svg + '<div class="qe-pr"><ol class="qe-kroki">' + KROKI[os].map(function (s, i) { return '<li><button data-k="' + i + '"><b>' + (i + 1) + '</b><span>' + s + '</span></button></li>'; }).join('') + '</ol><p class="qe-teraz" aria-hidden="true"></p>' +
        '<div class="qe-ster"><button data-gra></button></div></div></div>' +
        (instal && os === 'android' ? '<p style="text-align:center;margin:12px 0 0"><button class="btn" data-instal>Zainstaluj teraz</button></p>' : '') +
        (os !== 'android' ? '<p class="qe-kod">Aplikacja otwarta z ikony ma własne logowanie, niezależne od Safari. Zaloguj się w niej przy pierwszym otwarciu.' + (o.kod ? ' Twój kod: <b style="white-space:nowrap">' + o.kod + '</b>. Rozwiązania i prognoza są zapisane na koncie. Zakreślenia w opowieściach i wyniki Quizu ABCD zostają w Safari.' : '') + '</p>' : '') +
        '<ul class="qe-uw">' + UWAGI[os].map(function (u) { return '<li>' + u + '</li>'; }).join('') + '</ul>';
      box = el.querySelector('.qe-svg'); li = [].slice.call(el.querySelectorAll('[data-k]')); gra = el.querySelector('[data-gra]');
      el.querySelectorAll('[data-os]').forEach(function (b) { b.onclick = function () { os = b.dataset.os; widok(); el.querySelector('[data-os="' + os + '"]').focus(); }; });
      li.forEach(function (b) { b.onclick = function () { stop = true; t = +b.dataset.k * KROK + (+b.dataset.k < sc.kolej.length - 1 ? .59 * KROK : 0); rys(); }; });
      gra.onclick = function () { stop = !stop; ost = 0; rys(); if (!stop) petla(); };
      var bi = el.querySelector('[data-instal]');
      if (bi) bi.onclick = function () { var e = instal; instal = null; bi.disabled = true; if (e) e.prompt(); };
      if (stop) t = .59 * KROK;
      rys();
    }
    function razem() { return (sc.kolej.length - 1) * KROK + OSTATNI; }
    function rys() {
      var n = sc.kolej.length; k = Math.min(n - 1, Math.floor(t / KROK));
      ustaw(box, sc, k, k === n - 1 ? .5 : t / KROK - k);
      li.forEach(function (b, i) { if (i === k) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current'); });
      el.querySelector('.qe-teraz').textContent = KROKI[os][k]; gra.textContent = stop ? 'Odtwórz' : 'Zatrzymaj';
    }
    function petla() { cancelAnimationFrame(raf); raf = requestAnimationFrame(function kl(z) { if (stop || !el.isConnected) return; if (ost) t = (t + Math.min(100, z - ost)) % razem(); ost = z; rys(); raf = requestAnimationFrame(kl); }); }
    widok(); if (!stop) petla();
    return { czas: function (ms) { stop = true; t = ms; rys(); }, razem: razem, koniec: function () { stop = true; cancelAnimationFrame(raf); } };
  }

  // okno z animacją (klasa .sheet z index.html)
  function otworz(o) {
    var d = document.createElement('div'), przed = document.activeElement; d.className = 'sheet';
    d.innerHTML = '<div class="box" role="dialog" aria-modal="true" aria-labelledby="qeh"><div class="row" style="justify-content:space-between;flex-wrap:nowrap"><h2 id="qeh" style="margin:0">Q Matura na ekranie telefonu i tabletu</h2><button class="btn sec" data-zamknij>Zamknij</button></div>' +
      '<p class="mut" style="margin:8px 0 0">Q Maturę można otwierać z ikony, jak zwykłą aplikację. Zajmuje wtedy cały ekran, bez paska adresu.</p><div data-gdzie></div></div>';
    document.body.appendChild(d);
    var p = pokaz(d.querySelector('[data-gdzie]'), o), zam = d.querySelector('[data-zamknij]');
    function koniec() { p.koniec(); d.remove(); document.removeEventListener('keydown', kl); if (przed && przed.isConnected) przed.focus(); }
    function kl(e) { if (e.key === 'Escape') koniec(); }
    document.addEventListener('keydown', kl); zam.onclick = koniec; zam.focus(); d.onclick = function (e) { if (e.target === d) koniec(); };
  }

  window.QEkran = { otworz: otworz, pokaz: pokaz, zainstalowana: zainstalowana, urzadzenie: urzadzenie, KROKI: KROKI, KROK: KROK };
})();
