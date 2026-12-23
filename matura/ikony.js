// Q Matura: proste ikony animacji dla skórek bez własnych symboli (wszystkie poza „Misą tybetańską” i „Alhambrą”, które mają symbole z symbole.js).
// Jeden rysunek na animację, złożony z kilku linii, okręgów i punktów. Kolory i tło nadaje skórka przez zmienne CSS
// (--i0 osie, --i1 linia główna, --i2 linia druga, --i3 punkty, --ibg tło, --ig linie pomocnicze); motyw skórki
// (fala, wydma, gwiazdka, stokrotka, mak, pas) to osobny element tła włączany w CSS. QIco(id) zwraca SVG albo '' (brak ikony).
(function () {
  if (window.QIco) return;
  var p = function (d, c) { return '<path class="' + c + '" d="' + d + '"/>'; };
  var c = function (x, y, r, k) { return '<circle class="' + k + '" cx="' + x + '" cy="' + y + '" r="' + r + '"/>'; };
  var r = function (x, y, w, h, k, rx) { return '<rect class="' + k + '" x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '"' + (rx ? ' rx="' + rx + '"' : '') + '/>'; };
  var dot = function (x, y) { return c(x, y, 3.2, 'qd'); };
  var grid = p('M16 6V42M32 6V42M6 16H42M6 32H42', 'qg');
  var ICO = {
    kartezjusz: p('M6 27H42M21 42V6', 'qx') + p('M21 14H33V27', 'qg qs') + dot(33, 14),
    liniowa: p('M6 32H42M14 42V6', 'qx') + p('M7 41L40 9', 'q1') + dot(14, 34.2),
    kwadratowa: p('M6 34H42', 'qx') + p('M10 8Q24 52 38 8', 'q1') + dot(24, 30),
    viete: p('M6 22H42', 'qx') + p('M10 10Q24 46 38 10', 'q1') + dot(15.9, 22) + dot(32.1, 22),
    wektor: p('M5 20Q13 44 21 20', 'qg qs') + p('M25 9Q33 33 41 9', 'q1') + p('M14 35L29 24', 'q2') + p('M24.6 23.9L29 24L27.7 28.2', 'q2'),
    kratkah: grid + p('M24 6V42M6 24H42', 'q2 qs qn') + p('M27 7C28 17 31 21 41 21', 'q1') + p('M7 27C17 27 20 31 21 41', 'q1'),
    kratkaw: grid + p('M7 39C21 38 29 30 33 7', 'q1') + p('M9 41C10 27 18 19 41 15', 'q2'),
    tryg: p('M6 24H42M24 42V6', 'qx') + c(24, 24, 14, 'q1') + p('M24 24L33.9 14.1', 'q2') + p('M33.9 14.1V24', 'qg qs') + dot(33.9, 14.1),
    kratka: grid + p('M6 24C10 12 14 12 18 24S26 36 30 24S38 12 42 24', 'q1'),
    redukcyjne: p('M6 24C10 12 14 12 18 24S26 36 30 24S38 12 42 24', 'qg qs') + p('M6 24C10 36 14 36 18 24S26 12 30 24S38 36 42 24', 'q1') + p('M17 7H29', 'q2') + p('M26.5 4.5L29 7L26.5 9.5', 'q2'),
    sinusy: c(24, 25, 15, 'q2') + p('M24 10L12 34L38.5 29Z', 'q1'),
    kosinusy: p('M8 37H40L18 11Z', 'q1') + p('M16 37A8 8 0 0 0 13.1 30.9', 'q2'),
    pitagoras: r(6, 17, 12, 12, 'qf', 1) + r(18, 29, 14, 14, 'qf', 1) + p('M18 17L32 29L44 15L30 3Z', 'q2') + p('M18 29V17L32 29Z', 'q1'),
    przedzialy: p('M5 31H43', 'qx') + p('M14 31H34', 'q1 qw') + dot(14, 31) + c(34, 31, 3.4, 'qh'),
    reszty: p('M18 6V42M30 6V42', 'qg') + [0, 1, 2].map(function (j) { return [0, 1, 2].map(function (i) { return c(12 + 12 * j, 12 + 12 * i, 4, ['qd', 'qf2', 'qf'][j]); }).join(''); }).join(''),
    newton: r(9, 9, 18, 18, 'qf', 1.5) + r(29, 29, 10, 10, 'qf2', 1.5) + r(29, 9, 10, 18, 'qt', 1.5) + r(9, 29, 18, 10, 'qt', 1.5),
    horner: p('M8 15H40M15 8V40', 'q1') + dot(23, 23) + dot(31, 23) + dot(39, 23) + p('M17 30H41', 'qg') + c(23, 36, 3.2, 'qf2') + c(31, 36, 3.2, 'qf2') + c(39, 36, 3.2, 'qf2'),
    bezout: p('M5 26H43', 'qx') + p('M7 38C14 6 22 6 26 26S36 44 41 12', 'q1') + dot(26, 26),
    ciagm: r(9, 22, 7, 12, 'qf', 2) + r(20.5, 14, 7, 20, 'qf', 2) + r(32, 6, 7, 28, 'qf', 2) + p('M6 41H42', 'qx') + c(21, 41, 3.6, 'qd'),
    ciagi: r(8, 31, 5, 9, 'qf', 2) + r(16, 26, 5, 14, 'qf', 2) + r(24, 21, 5, 19, 'qf', 2) + r(32, 13, 5, 27, 'qf', 2) + p('M10.5 26L34.5 8', 'q2 qs'),
    granica: p('M6 14H42', 'q2 qs') + p('M7 40C14 20 24 15.5 41 15', 'q1'),
    darboux: p('M5 26H43', 'qx') + p('M8 40C20 38 26 30 28 24S34 10 41 8', 'q1') + p('M14 26V38M36 26V11', 'q2 qs') + dot(27, 26),
    pochodna: p('M7 36C16 6 32 6 41 30', 'q1') + p('M6.7 28.3L25.1 7.1', 'q2') + dot(15.9, 17.7),
    okrag: c(24, 24, 15, 'q1') + p('M24 24L35 13.8', 'q2') + dot(24, 24),
    okregi: c(18, 24, 11, 'q1') + c(31, 24, 10, 'q2'),
    symetrie: p('M24 5V43', 'qg qs') + p('M8 34L18 12L21 32Z', 'q1') + p('M40 34L30 12L27 32Z', 'q2'),
    bryly: p('M8 16H30V38H8Z', 'q1') + p('M8 16L18 8H40V30L30 38M30 16L40 8', 'q1') + p('M8 38L18 30H40M18 30V8', 'qg qs'),
    przekroje: p('M8 16H30V38H8Z', 'q1') + p('M8 16L18 8H40V30L30 38M30 16L40 8', 'q1') + p('M8 38L30 16L40 8L18 30Z', 'qt q2'),
    podobne: r(6, 30, 11, 11, 'qf2', 1.5) + r(20, 8, 22, 22, 'qf', 1.5) + p('M31 8V30M20 19H42', 'qg') + p('M20 36H42', 'q2'),
    cavalieri: r(7, 11, 14, 5, 'qf', 1.5) + r(7, 18, 14, 5, 'qf', 1.5) + r(7, 25, 14, 5, 'qf', 1.5) + r(7, 32, 14, 5, 'qf', 1.5) + r(31, 11, 14, 5, 'qf2', 1.5) + r(29, 18, 14, 5, 'qf2', 1.5) + r(26, 25, 14, 5, 'qf2', 1.5) + r(28, 32, 14, 5, 'qf2', 1.5),
    pascal: [[24, 9], [19, 17.5], [29, 17.5], [14, 26], [24, 26], [34, 26], [9, 34.5], [19, 34.5], [29, 34.5], [39, 34.5]].map(function (q, i) { return c(q[0], q[1], 3.4, i == 4 ? 'qf2' : 'qd'); }).join(''),
    kombi: r(9, 12, 15, 22, 'qh', 3) + r(17, 14, 15, 22, 'qh', 3) + r(25, 16, 15, 22, 'qf', 3),
    kostki: r(9, 9, 8, 8, 'qh', 2) + r(20, 9, 8, 8, 'qh', 2) + r(31, 9, 8, 8, 'qf', 2) + r(9, 20, 8, 8, 'qh', 2) + r(20, 20, 8, 8, 'qf', 2) + r(31, 20, 8, 8, 'qh', 2) + r(9, 31, 8, 8, 'qf', 2) + r(20, 31, 8, 8, 'qh', 2) + r(31, 31, 8, 8, 'qh', 2),
    prawd: r(9, 9, 30, 30, 'q1', 6) + dot(17, 17) + dot(24, 24) + dot(31, 31),
    calk: p('M8 24L22 13M8 24L22 35', 'q1') + p('M22 13L38 8M22 13L38 18M22 35L38 30M22 35L38 40', 'q2') + dot(8, 24) + c(22, 13, 2.6, 'qd') + c(22, 35, 2.6, 'qd'),
    bernoulli: r(7, 33, 5, 7, 'qf', 1.5) + r(14, 24, 5, 16, 'qf', 1.5) + r(21, 14, 5, 26, 'qf2', 1.5) + r(28, 19, 5, 21, 'qf', 1.5) + r(35, 30, 5, 10, 'qf', 1.5),
    oczek: p('M24 22L17 38H31Z', 'q2') + p('M6 22H42', 'q1') + c(10, 16, 4, 'qd') + c(36, 17.5, 3, 'qd') + c(29, 18, 2.4, 'qd'),
    srednie: p('M6 36H42', 'qx') + p('M8 36A16 16 0 0 1 40 36', 'q1') + p('M18 36V22.3', 'q2') + dot(18, 22.3),
    fraktale: p('M24 7L42 39H6Z', 'q1') + p('M15 23H33L24 39Z', 'q2') + p('M19.5 15H28.5L24 23ZM10.5 31H19.5L15 39ZM28.5 31H37.5L33 39Z', 'qg'),
    buffon: p('M6 13H42M6 24H42M6 35H42', 'qg') + p('M10 31L20 17', 'q1') + p('M24 9L36 15', 'q2') + p('M27 40L33 27', 'q1'),
    kulen: r(8, 8, 32, 32, 'qg', 2) + c(16, 16, 8, 'q1') + c(32, 16, 8, 'q1') + c(16, 32, 8, 'q1') + c(32, 32, 8, 'q1') + c(24, 24, 3.3, 'qf2')
  };
  // tło: kwadrat albo koło (skórka wybiera w CSS) i motywy skórek
  var BG = '<rect class="qbs" width="48" height="48" rx="12"/><circle class="qbc" cx="24" cy="24" r="23"/>' +
    '<path class="qmw" d="M0 42C6 39 10 39 16 42S26 45 32 42S42 39 48 42V48H0Z"/>' +
    '<path class="qmd" d="M0 43C10 38 18 38 26 42S40 44 48 40V48H0Z"/>' +
    '<path class="qms" d="M40 4.5L41.2 7.3L44 8.5L41.2 9.7L40 12.5L38.8 9.7L36 8.5L38.8 7.3Z"/>' +
    '<rect class="qmb" width="48" height="4"/>' +
    '<use class="qmf qmf1" href="#fl-daisy" x="31" y="31" width="17" height="17"/><use class="qmf qmf2" href="#fl-poppy" x="31" y="31" width="17" height="17"/>';
  window.QIco = function (id) {
    if (!ICO[id]) return '';
    return '<svg class="qico" viewBox="0 0 48 48" aria-hidden="true">' + BG + '<g class="qfg">' + ICO[id] + '</g></svg>';
  };
  window.QIco.ids = Object.keys(ICO);
})();
