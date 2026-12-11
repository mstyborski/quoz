// Q Matura: symbole animacji (dawniej „pomocy dydaktycznych”) w stylu papierowych makiet górskich (skórka „Misa tybetańska”).
// Każdy symbol stoi na dwóch warstwach gór; temat jest wycięty z kilku arkuszy papieru z cieniem.
// Kolory tła i gór przez zmienne CSS: --tile, --r1, --r2, --pl. QSym(id, rozmiar) zwraca SVG albo '' (brak symbolu).
(function () {
  if (window.QSym) return;
  var M = '#8c3b33', B = '#c9973e', T = '#2b7470', W = '#fffaf0', P = 'var(--pl,#4a3f5c)';
  var L = function (s) { return '<g filter="url(#qs-pp)">' + s + '</g>'; };
  var st = function (d, c, w) { return '<path d="' + d + '" fill="none" stroke="' + c + '" stroke-width="' + (w || 4) + '" stroke-linecap="round" stroke-linejoin="round"/>'; };
  var dots = function (a, f) { return a.map(f).join(''); };
  var SYM = {
    przedzialy: L('<rect x="7" y="28" width="50" height="6" rx="3" fill="' + W + '"/>') + L('<rect x="18" y="25" width="24" height="12" rx="2" fill="' + B + '"/>') + L('<circle cx="18" cy="31" r="4.5" fill="' + M + '"/><circle cx="42" cy="31" r="4" fill="' + W + '" stroke="' + M + '" stroke-width="2.4"/>'),
    reszty: L('<rect x="11" y="9" width="12" height="40" rx="3" fill="' + M + '"/>') + L('<rect x="26" y="9" width="12" height="40" rx="3" fill="' + B + '"/>') + L('<rect x="41" y="9" width="12" height="40" rx="3" fill="' + T + '"/>') + L(dots([17, 32, 47], function (x) { return '<circle cx="' + x + '" cy="17" r="2.8" fill="' + W + '"/><circle cx="' + x + '" cy="29" r="2.8" fill="' + W + '"/><circle cx="' + x + '" cy="41" r="2.8" fill="' + W + '"/>'; })),
    horner: L('<path d="M10 13H54V19H17V48H10Z" fill="' + M + '"/>') + L('<rect x="21" y="23" width="9" height="9" rx="1.5" fill="' + W + '"/><rect x="33" y="23" width="9" height="9" rx="1.5" fill="' + W + '"/><rect x="45" y="23" width="9" height="9" rx="1.5" fill="' + W + '"/>') + L('<rect x="21" y="35" width="9" height="9" rx="1.5" fill="' + B + '"/><rect x="33" y="35" width="9" height="9" rx="1.5" fill="' + B + '"/><rect x="45" y="35" width="9" height="9" rx="1.5" fill="' + T + '"/>'),
    bezout: L('<circle cx="32" cy="28" r="19" fill="' + M + '"/>') + L('<circle cx="32" cy="28" r="12.5" fill="' + W + '"/>') + L('<circle cx="32" cy="28" r="6" fill="' + B + '"/>'),
    pascal: L('<path d="M32 7L9 47H55Z" fill="' + M + '"/>') + L(dots([[32, 17], [28, 25], [36, 25], [24, 33], [32, 33], [40, 33], [20, 41], [28, 41], [36, 41], [44, 41]], function (p, i) { return '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="2.9" fill="' + (i == 4 || i == 7 || i == 8 ? W : B) + '"/>'; })),
    newton: L('<rect x="12" y="9" width="21" height="21" rx="1.5" fill="' + B + '"/>') + L('<rect x="35" y="9" width="16" height="21" rx="1.5" fill="' + W + '"/><rect x="12" y="32" width="21" height="16" rx="1.5" fill="' + W + '"/>') + L('<rect x="35" y="32" width="16" height="16" rx="1.5" fill="' + M + '"/>'),
    kombi: L('<rect x="17" y="11" width="22" height="31" rx="3" fill="' + T + '" transform="rotate(-16 28 27)"/>') + L('<rect x="21" y="11" width="22" height="31" rx="3" fill="' + M + '" transform="rotate(2 32 27)"/>') + L('<rect x="25" y="12" width="22" height="31" rx="3" fill="' + W + '" transform="rotate(16 36 28)"/><g transform="rotate(16 36 28)" fill="' + M + '"><circle cx="31" cy="19" r="2.2"/><circle cx="41" cy="27.5" r="2.2"/><circle cx="31" cy="36" r="2.2"/></g>'),
    bernoulli: L('<rect x="10" y="36" width="7" height="12" rx="1" fill="' + T + '"/><rect x="19" y="27" width="7" height="21" rx="1" fill="' + T + '"/><rect x="28" y="20" width="7" height="28" rx="1" fill="' + T + '"/><rect x="37" y="28" width="7" height="20" rx="1" fill="' + T + '"/>') + L('<circle cx="46" cy="17" r="9.5" fill="' + B + '"/>') + L('<circle cx="46" cy="17" r="5.5" fill="none" stroke="' + W + '" stroke-width="1.8"/>'),
    srednie: L('<rect x="11" y="30" width="8" height="18" rx="1" fill="' + P + '"/><rect x="21" y="16" width="8" height="32" rx="1" fill="' + P + '"/><rect x="31" y="34" width="8" height="14" rx="1" fill="' + P + '"/><rect x="41" y="23" width="8" height="25" rx="1" fill="' + P + '"/>') + L('<rect x="7" y="27" width="50" height="4" rx="2" fill="' + B + '"/>'),
    prawd: L('<rect x="26" y="19" width="25" height="25" rx="5" fill="' + M + '" transform="rotate(14 38.5 31.5)"/>') + L('<g transform="rotate(14 38.5 31.5)" fill="' + W + '"><circle cx="32" cy="25" r="2.2"/><circle cx="45" cy="38" r="2.2"/></g>') + L('<rect x="11" y="11" width="27" height="27" rx="5.5" fill="' + W + '" transform="rotate(-10 24.5 24.5)"/>') + L('<g transform="rotate(-10 24.5 24.5)" fill="' + M + '"><circle cx="17.5" cy="17.5" r="2.4"/><circle cx="24.5" cy="24.5" r="2.4"/><circle cx="31.5" cy="31.5" r="2.4"/></g>'),
    calk: L(st('M12 29L30 16L50 10M30 16L50 22M12 29L30 43L50 37M30 43L50 50', M, 3)) + L('<circle cx="12" cy="29" r="4.5" fill="' + B + '"/>' + dots([[30, 16], [30, 43], [50, 10], [50, 22], [50, 37], [50, 50]], function (p) { return '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="3.8" fill="' + W + '" stroke="' + M + '" stroke-width="2"/>'; })),
    oczek: L('<path d="M27 47H37L32 35Z" fill="' + M + '"/>') + L('<g transform="rotate(-7 32 33)"><rect x="7" y="31" width="50" height="4" rx="2" fill="' + P + '"/><rect x="11" y="23" width="8" height="8" rx="1.5" fill="' + B + '"/><rect x="41" y="19" width="12" height="12" rx="2" fill="' + B + '"/></g>'),
    ciagi: L(st('M11 46C24 44 36 36 52 11', M, 2.4)) + L(dots([[11, 46, 3.2], [21, 44, 3.7], [31, 39, 4.2], [41, 30, 4.8], [51, 13, 5.4]], function (p) { return '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="' + p[2] + '" fill="' + B + '"/>'; })),
    kartezjusz: L('<rect x="32" y="9" width="21" height="21" rx="2" fill="' + B + '"/>') + L('<rect x="8" y="28.5" width="48" height="3.4" rx="1.7" fill="' + P + '"/><rect x="30.3" y="8" width="3.4" height="42" rx="1.7" fill="' + P + '"/>') + L('<circle cx="44" cy="18" r="4.2" fill="' + M + '"/>'),
    liniowa: L('<path d="M7 46L49 11L55 18L13 53Z" fill="' + T + '"/>') + L('<circle cx="20" cy="38" r="4" fill="' + W + '"/><circle cx="40" cy="22" r="4" fill="' + B + '"/>'),
    kwadratowa: L(st('M11 10Q32 66 53 10', M, 6.5)) + L('<circle cx="32" cy="38" r="4.5" fill="' + B + '"/>'),
    viete: L('<rect x="7" y="30" width="50" height="3.4" rx="1.7" fill="' + P + '"/>') + L(st('M14 12Q32 60 50 12', M, 5)) + L('<circle cx="20.6" cy="31.7" r="4.2" fill="' + B + '"/><circle cx="43.4" cy="31.7" r="4.2" fill="' + B + '"/>') + L(st('M21 24Q32 6 43 24', T, 2.4)),
    wektor: L('<path d="M8 46L19 26L30 46Z" fill="' + W + '"/>') + L('<path d="M27 34L38 14L49 34Z" fill="' + M + '"/>') + L(st('M19 40L36 28', B, 3) + '<path d="M38.5 26.2L31.5 26.8L35.6 32.4Z" fill="' + B + '"/>'),
    symetrie: L('<path d="M29.5 47V12L12 47Z" fill="' + M + '"/>') + L('<path d="M34.5 47V12L52 47Z" fill="' + B + '"/>') + '<path d="M32 7V52" stroke="' + P + '" stroke-width="2" stroke-dasharray="3 3"/>',
    okrag: L('<circle cx="32" cy="28" r="17" fill="none" stroke="' + M + '" stroke-width="6.5"/>') + L(st('M32 28L43.5 16.5', B, 3)) + L('<circle cx="32" cy="28" r="3.6" fill="' + P + '"/>'),
    okregi: L('<circle cx="24" cy="28" r="14" fill="' + T + '"/>') + L('<circle cx="40" cy="28" r="14" fill="' + M + '" fill-opacity=".9"/>') + L('<circle cx="32" cy="28" r="2.6" fill="' + W + '"/>'),
    tryg: L('<circle cx="27" cy="27" r="17" fill="' + W + '"/>') + L('<path d="M27 27H44A17 17 0 0 0 39 15Z" fill="' + B + '"/>') + L(st('M39 15V27', M, 3) + '<circle cx="39" cy="15" r="3" fill="' + M + '"/>'),
    kratka: L('<rect x="9" y="10" width="46" height="38" rx="2" fill="' + W + '"/><path d="M15 10V48M21 10V48M27 10V48M33 10V48M39 10V48M45 10V48M51 10V48M9 16H55M9 22H55M9 35H55M9 41H55" stroke="#c9d6d8" stroke-width=".8"/>') + L(st('M9 29H55', P, 1.6)) + L(st('M9 29C14 17 17 17 21 29S29 41 33 29S41 17 45 29S52 41 55 29', M, 3.2)),
    kratkah: L('<rect x="9" y="10" width="46" height="38" rx="2" fill="' + W + '"/>') + '<path d="M30 10V48M9 26H55" stroke="' + P + '" stroke-width="1.6" stroke-dasharray="3 2.5"/>' + L(st('M33 12Q34 23 53 23', M, 3.2) + st('M27 46Q26 29 11 29', M, 3.2)),
    kratkaw: L('<rect x="9" y="10" width="46" height="38" rx="2" fill="' + W + '"/>') + L(st('M10 44C30 43 40 36 47 12', M, 3.2)) + L(st('M14 12C20 36 28 42 52 43', T, 3.2)) + L('<circle cx="31" cy="40" r="3.2" fill="' + B + '"/>'),
    sinusy: L('<circle cx="32" cy="28" r="18" fill="none" stroke="' + T + '" stroke-width="3.4"/>') + L('<path d="M32 10L15 34H49Z" fill="' + M + '"/>') + L('<circle cx="32" cy="28" r="2.6" fill="' + W + '"/>'),
    kosinusy: L('<path d="M9 46H55L22 13Z" fill="' + T + '"/>') + L(st('M55 46L22 13', M, 3.4)) + L(st('M20 46A11 11 0 0 0 16.8 38.2', B, 3)),
    redukcyjne: L(st('M6 30C13 13 20 13 27 30S41 47 48 30', P, 4)) + L(st('M15 30C22 13 29 13 36 30S50 47 57 30', M, 4)),
    granica: '<path d="M45 8V50" stroke="' + P + '" stroke-width="2" stroke-dasharray="3 3"/>' + L(st('M7 46C27 44 39 38 42 9', M, 4.5)) + L('<circle cx="42" cy="12" r="3.4" fill="' + W + '" stroke="' + B + '" stroke-width="2.2"/>'),
    pochodna: L(st('M8 46C18 9 46 9 56 46', T, 4.5)) + L(st('M11 18.5H53', M, 3.4)) + L('<circle cx="32" cy="18.5" r="4.4" fill="' + B + '"/>'),
    bryly: L('<path d="M13 22H39V48H13Z" fill="' + W + '"/>') + L('<path d="M13 22L24 11H50L39 22Z" fill="' + B + '"/>') + L('<path d="M39 22L50 11V37L39 48Z" fill="' + M + '"/>'),
    przekroje: L('<path d="M32 7L11 45L42 50Z" fill="' + B + '"/>') + L('<path d="M32 7L42 50L54 39Z" fill="' + M + '"/>') + L('<path d="M32 7L27 47.5L37 43Z" fill="' + W + '"/>'),
    cavalieri: dots([46, 42, 36, 28, 16], function (w, i) { return L('<rect x="' + (32 - w / 2) + '" y="' + (42 - i * 6) + '" width="' + w + '" height="6" rx="2" fill="' + [B, M, W, B, M][i] + '"/>'); }),
    kulen: L('<circle cx="32" cy="28" r="18" fill="' + T + '"/>') + L('<ellipse cx="32" cy="28" rx="18" ry="6.5" fill="none" stroke="' + W + '" stroke-width="1.8"/><ellipse cx="32" cy="28" rx="6.5" ry="18" fill="none" stroke="' + W + '" stroke-width="1.8"/>') + L('<circle cx="45" cy="14" r="4.5" fill="' + B + '"/>'),
    fraktale: L('<path d="M32 8L8 48H56Z" fill="' + M + '"/>') + L('<path d="M32 48L20 28H44Z" fill="' + W + '"/>') + L('<path d="M20 48L14 38H26ZM44 48L38 38H50ZM32 28L26 18H38Z" fill="' + W + '"/>'),
    buffon: L('<rect x="10" y="10" width="38" height="38" rx="2" fill="' + W + '"/>') + L('<path d="M10 48V10A38 38 0 0 1 48 48Z" fill="' + T + '"/>') + L('<circle cx="22" cy="30" r="2.6" fill="' + W + '"/><circle cx="30" cy="40" r="2.6" fill="' + W + '"/><circle cx="44" cy="16" r="2.6" fill="' + M + '"/>') + L(st('M36 30L56 20', B, 3.4))
  };
  var BASE = '<rect width="64" height="64" rx="14" fill="var(--tile,#f4ead9)"/><g clip-path="url(#qs-tc)"><g filter="url(#qs-pp)"><path d="M0 47C9 41 15 39 21 42C29 46 34 37 42 36C50 35 56 41 64 39V64H0Z" fill="var(--r1,#d3cbe0)"/></g><g filter="url(#qs-pp)"><path d="M0 55C12 50 20 51 30 54C40 57 50 50 64 52V64H0Z" fill="var(--r2,#aaa1c2)"/></g></g>';
  // definicje filtra i przycięcia raz na stronę; nie display:none, bo wtedy przeglądarki nie stosują filtrów
  function defs() {
    if (document.getElementById('qs-defs')) return;
    var d = document.createElement('div');
    d.id = 'qs-defs';
    d.setAttribute('aria-hidden', 'true');
    d.style.cssText = 'position:absolute;width:0;height:0;overflow:hidden';
    d.innerHTML = '<svg width="0" height="0"><defs><filter id="qs-pp" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="1.3" stdDeviation="1.1" flood-color="#2b1a12" flood-opacity=".38"/></filter><clipPath id="qs-tc"><rect width="64" height="64" rx="14"/></clipPath></defs></svg>';
    (document.body || document.documentElement).appendChild(d);
  }
  window.QSym = function (id, size) {
    if (!SYM[id]) return '';
    defs();
    return '<svg class="qsym" viewBox="0 0 64 64"' + (size ? ' width="' + size + '" height="' + size + '"' : '') + ' aria-hidden="true">' + BASE + SYM[id] + '</svg>';
  };
  window.QSym.ids = Object.keys(SYM);
})();
