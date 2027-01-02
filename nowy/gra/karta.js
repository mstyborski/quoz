// Karta po grze: cały film jako funkcja czasu (z makiety wieczoru, bez wyboru muzyki).
// KARTA.rysuj(ctx, t, { id, imie, data, fakt, l }) rysuje kartę jednej osoby, KARTA.miniatura(d) samą kartę na ekran sali; 1080 x 1920, t w sekundach.
// d.l: szybkość, trafność, końcówka (0–99) z odpowiedzi gracza; d.stoi: bez konfetti (ruch w miejscu po filmie).
(function () {
  var W = 1080, H = 1920, KW = 820, KH = 1230, CZAS = 10.5, TAU = Math.PI * 2;
  var D = '"Red Hat Display",sans-serif', T = '"Red Hat Text",sans-serif', INK = '#12131f', TYL = '#f4452f', TYL2 = '#d92d1f';
  // Barwy i zwierzęta tytułów; "fakt" to zdanie z danych gry (tu przykładowe), bez form zależnych od płci.
  var TYT = {
    kot:      { tyt: 'Nerwy ze stali',      bg: '#e2263a', ray: '#c91a30', halo: '#fff3d6', ak: '#c3162b', pas: ['#e2263a', '#ffc93c', '#171426'] },
    jerzyk:   { tyt: 'Szybciej niż błysk',  bg: '#2a6df5', ray: '#1c5ae0', halo: '#123fb8', ak: '#1b4fd6', pas: ['#2a6df5', '#ffd23c', '#ff5d8f'] },
    sowa:     { tyt: 'Mądra głowa',         bg: '#35208a', ray: '#2a1875', halo: '#ffd45c', ak: '#4a2bb5', pas: ['#5a35c8', '#ff7a59', '#2fd0c0'] },
    lis:      { tyt: 'Nos do zagadek',      bg: '#0b7570', ray: '#086560', halo: '#ffd45c', ak: '#0b6d68', pas: ['#0d7d78', '#ff6b2c', '#ffd45c'] },
    wieloryb: { tyt: 'Drugi oddech',        bg: '#e5481d', ray: '#d13b12', halo: '#ffd07a', ak: '#c23a10', pas: ['#123a8c', '#ff7a3d', '#2fd0c0'] },
    paw:      { tyt: 'Dusza zabawy',        bg: '#b3175f', ray: '#9c0f50', halo: '#ffb545', ak: '#a81458', pas: ['#13b8a6', '#ffc93c', '#1c62e8'] }
  };
  var KAF = [['q', '#1d4ed8', '#fff'], ['u', '#8b2fc9', '#fff'], ['i', '#ffcf33', INK], ['z', '#0b8f80', '#fff']];
  var ob = {}, buf = {}, qr = null;

  var kl = function (x, a, b) { return Math.max(0, Math.min(1, (x - a) / (b - a))) };
  var plyn = function (x) { return x * x * (3 - 2 * x) };
  var odbij = function (x) { if (x <= 0) return 0; if (x >= 1) return 1; var c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2) };
  var los = function (n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x) };
  function plotno(k, w, h) { var c = buf[k]; if (!c) { c = buf[k] = document.createElement('canvas'); c.width = w; c.height = h } return c }
  function ramka(x, a, b, w, h, r) { x.beginPath(); x.moveTo(a + r, b); x.arcTo(a + w, b, a + w, b + h, r); x.arcTo(a + w, b + h, a, b + h, r); x.arcTo(a, b + h, a, b, r); x.arcTo(a, b, a + w, b, r); x.closePath() }
  function promienie(x, cx, cy, R, n, kat, kol) { x.fillStyle = kol; x.beginPath(); for (var i = 0; i < n; i++) { var a = kat + i * TAU / n; x.moveTo(cx, cy); x.lineTo(cx + R * Math.cos(a), cy + R * Math.sin(a)); x.lineTo(cx + R * Math.cos(a + TAU / n / 2), cy + R * Math.sin(a + TAU / n / 2)) } x.fill() }
  // teksty na karcie w języku gracza; TL dostaje polski tekst
  var TL = null, tl = function (s) { return TL && s.length > 1 ? TL(s) : s };
  function napis(x, s, a, b, roz, waga, kol, max, kroj, wyr) { s = tl(s); x.font = waga + ' ' + roz + 'px ' + (kroj || D); if (max) { var m = x.measureText(s).width; if (m > max) x.font = waga + ' ' + Math.floor(roz * max / m) + 'px ' + (kroj || D) } x.fillStyle = kol; x.textAlign = wyr || 'center'; x.textBaseline = 'alphabetic'; x.fillText(s, a, b) }
  function lamany(x, s, a, b, roz, inter, max, kol) { s = tl(s); x.font = '500 ' + roz + 'px ' + T; x.fillStyle = kol; x.textAlign = 'center'; var w = [s], z = s.split(' '), naj = 1e9; if (x.measureText(s).width > max) for (var j = 1; j < z.length; j++) { if (z[j - 1].length < 2) continue; var A = z.slice(0, j).join(' '), B = z.slice(j).join(' '), m = Math.max(x.measureText(A).width, x.measureText(B).width); if (m < naj) { naj = m; w = [A, B] } } w.forEach(function (z, i) { x.fillText(z, a, b + i * inter) }) }

  // Kafelek z literą, obrót wokół osi pionowej
  function kafelek(x, cx, cy, b, lit, tlo, kol, kat, skala) {
    x.save(); x.translate(cx, cy); x.scale((skala || 1) * Math.max(.02, Math.abs(Math.cos(kat || 0))), skala || 1);
    x.fillStyle = tlo; ramka(x, -b / 2, -b / 2, b, b, b * .23); x.fill();
    napis(x, lit, 0, b * (lit === 'q' ? .16 : lit === 'i' ? .27 : .235), b * .86, 900, kol); x.restore();
  }

  // ZESTAWY OBRAZÓW: z – dawne karty ze zwierzętami, a – Art (dzieła malarzy), s – Smart (krzywe i bryły). Art i Smart to okazy kolekcjonerskie:
  // tło i postać na osobnych warstwach, postać wystaje z ramy, metaliczna obwódka i folia zależą od poziomu karty.
  var Z = 'z', POZ = ['Kolekcjonerska', 'Rzadka', 'Unikat'], KOLEJ = ['jerzyk', 'lis', 'kot', 'paw', 'wieloryb', 'sowa'];
  // p: poziom, zależny od tego, jak rzadko zdarza się takie osiągnięcie; l: szybkość, trafność, końcówka (0–99, z danych gry; tu przykładowe)
  var OK = {
    jerzyk:   { p: 1, l: [97, 85, 72], a: 'Józef Chełmoński, „Czwórka”, 1881', s: 'Cykloida: po niej kulka stacza się najszybciej' },
    lis:      { p: 2, l: [74, 80, 88], a: 'Leonardo da Vinci, „Dama z gronostajem”, ok. 1490', s: 'Krzywa Hilberta: jedna linia przez cały labirynt' },
    kot:      { p: 1, l: [52, 75, 99], a: 'Jacek Malczewski, „Autoportret w białym stroju”, 1914', s: 'Hiperboloida: krzywa bryła z prostych prętów' },
    paw:      { p: 0, l: [70, 65, 71], a: 'Vincent van Gogh, autoportret w słomkowym kapeluszu, 1887', s: 'Epitrochoida: ślad koła, które toczy się po kole' },
    wieloryb: { p: 0, l: [61, 65, 93], a: 'Józef Chełmoński, „Babie lato”, 1875', s: 'Atraktor Lorenza: droga, która się nie powtarza' },
    sowa:     { p: 1, l: [66, 85, 84], a: 'Jacques-Louis David, Sokrates (fragment obrazu z 1787)', s: 'Słonecznik: każde ziarno o 137,5° dalej' }
  };
  var METAL = [['#7e8b9c', '#f7fbff', '#a3b0c1', '#ffffff', '#76838f'], ['#94620f', '#ffe9a0', '#d2942a', '#fff7cf', '#a06c16'], ['#ff5d8f', '#ffd23f', '#4be0b0', '#4aa8ff', '#b96bff', '#ff5d8f']];
  function metal(x, p, f, w, h) { var g = x.createLinearGradient(0, 0, w, h), k = METAL[p], n = 3 * (k.length - 1), q = (f * .09) % 1; for (var i = 0; i <= n; i++) { var u = i / n; g.addColorStop(u, k[(i + (Math.floor(q * (k.length - 1)))) % (k.length - 1)]) } return g }
  function folia(x, p, f) { // tęczowy połysk przesuwa się razem z ruchem karty
    var o = -700 + 500 * Math.sin(f * .9), g = x.createLinearGradient(o, 0, o + 1900, 900), n = 14; for (var i = 0; i <= n; i++) g.addColorStop(i / n, 'hsla(' + (i * 77 % 360) + ',95%,62%,' + (i & 1 ? 0 : [.3, .5, .85][p]) + ')');
    x.save(); x.globalCompositeOperation = 'overlay'; x.fillStyle = g; x.fillRect(0, 0, KW, 720); x.restore();
    if (p === 2) for (i = 0; i < 34; i++) { var a = 50 + los(i + 400) * 720, b = 50 + los(i + 500) * 640, r = (5 + los(i + 600) * 13) * Math.pow(Math.abs(Math.sin(f * 1.7 + i * 1.9)), 3); if (r < 1) continue; x.fillStyle = '#fff'; x.beginPath(); for (var j = 0; j < 8; j++) { var R = j & 1 ? r * .22 : r * 1.5; x.lineTo(a + R * Math.cos(j * TAU / 8), b + R * Math.sin(j * TAU / 8)) } x.fill() }
  }
  function gwiazda(x, a, b, r) { x.beginPath(); for (var i = 0; i < 10; i++) { var R = i & 1 ? r * .45 : r, u = -TAU / 4 + i * TAU / 10; x.lineTo(a + R * Math.cos(u), b + R * Math.sin(u)) } x.fill() }
  function poziom(x, p, f, y) { var cx = KW / 2; var t = tl(POZ[p]); x.font = '900 34px ' + D; var w = x.measureText(t).width + 112, a = cx - w / 2; x.shadowColor = 'rgba(8,8,30,.45)'; x.shadowBlur = 14; x.shadowOffsetY = 5; x.fillStyle = metal(x, p, f + 1, KW, 760); ramka(x, a, y, w, 60, 30); x.fill(); x.shadowColor = 'transparent'; x.strokeStyle = INK; x.lineWidth = 4; x.stroke(); x.fillStyle = INK; gwiazda(x, a + 38, y + 31, 17); napis(x, t, a + 66, y + 42, 34, 900, INK, 0, D, 'left') }
  function okaz(d, f, mala) {
    var s = TYT[d.id], o = { p: OK[d.id].p, a: OK[d.id].a, s: OK[d.id].s, l: d.l || OK[d.id].l }, n = Z === 'a' ? 'art' : 'smart', c = plotno((mala ? 'm' : 'okaz') + Z + d.id, KW, KH), x = c.getContext('2d'), cx = KW / 2, CI = Z === 's', T0 = CI ? '#fbefd5' : INK, T1 = CI ? '#ffcf54' : s.ak, TL = CI ? '#12132e' : '#fbefd5', px = 7 * Math.sin(f * 1.3), py = 4 * Math.sin(f * 1.7 + 1);
    x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, KW, KH); x.fillStyle = metal(x, o.p, f, KW, KH); ramka(x, 0, 0, KW, KH, 58); x.fill(); x.strokeStyle = 'rgba(255,255,255,.65)'; x.lineWidth = 3; ramka(x, 6, 6, KW - 12, KH - 12, 53); x.stroke();
    x.save(); ramka(x, 32, 32, 756, 1166, 34); x.fillStyle = INK; x.fill(); x.clip(); x.save(); x.beginPath(); x.rect(0, 0, KW, 716); x.clip(); x.drawImage(ob['c-' + n + '-' + d.id + '-t'], -8 - px, -8 - py, KW + 16, 768); folia(x, o.p, f + los(o.l[0]) * 3); x.restore();
    x.fillStyle = TL; x.fillRect(0, 722, KW, 500); x.restore(); x.save(); ramka(x, 32, 32, 756, 1166, 34); x.strokeStyle = INK; x.lineWidth = 5; x.stroke(); x.restore();
    x.drawImage(ob['c-' + n + '-' + d.id + '-f'], px, py * .6);
    if (Z === 'a') { x.fillStyle = TL; x.fillRect(35, 719, 750, 14) } x.fillStyle = INK; x.fillRect(35, 714, 750, 6);
    var we = function (z, fn) { var q = mala ? 1 : plyn(kl(f, z, z + .4)); if (!q) return; x.save(); x.globalAlpha = q; x.translate(0, (1 - q) * 26); fn(); x.restore() };
    if (mala) { napis(x, d.imie, cx, 866, 104, 900, T0, 700); napis(x, s.tyt, cx, 976, 80, 800, T1, 710); x.fillStyle = metal(x, o.p, f, KW, 300); ramka(x, 130, 1034, 560, 108, 54); x.fill(); napis(x, POZ[o.p], cx, 1108, 62, 900, INK, 500); return c }
    we(.2, function () { poziom(x, o.p, f, 688) });
    we(0, function () { napis(x, d.imie, cx, 805, 46, 700, T0, 700) }); we(.12, function () { napis(x, s.tyt, cx, 886, 84, 900, T1, 712) }); we(.3, function () { lamany(x, d.fakt, cx, 938, 34, 42, 690, T0) });
    we(.42, function () { var naj = o.p ? -1 : o.l.indexOf(Math.max.apply(null, o.l)); /* karta kolekcjonerska pokazuje tylko najmocniejszą liczbę */ ['szybkość', 'trafność', 'końcówka'].forEach(function (t, i) { if (naj >= 0 && (i !== naj || !o.l[naj])) return; var X = naj >= 0 ? cx : cx + (i - 1) * 236; napis(x, String(Math.round(o.l[i] * (mala ? 1 : plyn(kl(f, .5, 1.3))))), X, 1076, 72, 900, T0); napis(x, t, X, 1108, 27, 600, CI ? '#c5c3d6' : '#55525f', 0, T) }); if (naj >= 0) return; x.fillStyle = CI ? '#3a3b63' : '#dccba4'; x.fillRect(cx - 119, 1020, 3, 88); x.fillRect(cx + 117, 1020, 3, 88) });
    we(.55, function () { x.fillStyle = CI ? '#3a3b63' : '#dccba4'; x.fillRect(70, 1130, 680, 3); napis(x, o[Z], cx, 1171, 25, 600, CI ? '#c5c3d6' : '#55525f', 700, T) });
    return c;
  }
  // Tył karty: łuski, ramka i litera o w środku
  function tyl(imie) {
    var k = 'tyl' + Z + imie, c = buf[k], n = Z === 'a' ? 'art' : 'smart'; if (c) return c; c = plotno(k, KW, KH); var x = c.getContext('2d');
    // Art: odwrocie obrazu z lakową pieczęcią i nalepką; Smart: parkietaż płaszczyzny hiperbolicznej, dolna połowa to negatyw górnej
    if (Z === 'a') { x.save(); ramka(x, 0, 0, KW, KH, 26); x.clip(); x.imageSmoothingQuality = 'high'; x.drawImage(ob['tyl-art'], 0, 0, KW, KH); x.restore(); if (imie) napis(x, imie, KW / 2, 924, 92, 400, '#2b1a12', 390, '"Old Standard TT",Onest,serif'); return c }
    if (Z === 's') { x.fillStyle = metal(x, 1, 0, KW, KH); ramka(x, 0, 0, KW, KH, 58); x.fill(); x.save(); ramka(x, 26, 26, KW - 52, KH - 52, 38); x.clip(); x.drawImage(ob['tyl-smart'], 18, 18); x.restore(); if (imie) { x.font = '800 62px ' + D; var m = Math.min(560, x.measureText(imie).width) + 90; x.fillStyle = '#fff6e0'; ramka(x, KW / 2 - m / 2, KH / 2 - 56, m, 112, 56); x.fill(); napis(x, imie, KW / 2, KH / 2 + 22, 62, 800, INK, 560) } return c }
    if (Z !== 'z') { x.fillStyle = metal(x, 1, 0, KW, KH); ramka(x, 0, 0, KW, KH, 58); x.fill(); x.save(); ramka(x, 32, 32, 756, 1166, 34); x.clip(); x.drawImage(ob['tyl-' + n], 18, 18); x.restore(); x.strokeStyle = INK; x.lineWidth = 5; ramka(x, 32, 32, 756, 1166, 34); x.stroke() } else {
    x.fillStyle = '#fff'; ramka(x, 0, 0, KW, KH, 58); x.fill(); x.save(); ramka(x, 18, 18, KW - 36, KH - 36, 42); x.clip(); x.fillStyle = TYL2; x.fillRect(0, 0, KW, KH);
    for (var r = 0; r < 24; r++) for (var i = -1; i < 11; i++) { var a = i * 82 + (r & 1 ? 41 : 0), b = r * 54; [[41, TYL2], [36, '#ff7a3d'], [27, TYL], [18, '#ffcf33'], [9, TYL2]].forEach(function (z) { x.fillStyle = z[1]; x.beginPath(); x.arc(a, b, z[0], 0, TAU); x.fill() }) }
    x.restore();
    x.strokeStyle = '#ffcf33'; x.lineWidth = 7; ramka(x, 44, 44, KW - 88, KH - 88, 26); x.stroke() }
    x.fillStyle = TYL2; x.beginPath(); for (var i = 0; i < 48; i++) { var q = i & 1 ? 292 : 262, u = i * TAU / 48; x[i ? 'lineTo' : 'moveTo'](KW / 2 + q * Math.cos(u), KH / 2 + q * Math.sin(u)) } x.closePath(); x.fill();
    [[250, '#ffcf33'], [236, TYL]].forEach(function (z) { x.fillStyle = z[1]; x.beginPath(); x.arc(KW / 2, KH / 2, z[0], 0, TAU); x.fill() });
    napis(x, 'o', KW / 2, KH / 2 + 118, 430, 900, '#fff');
    if (imie) { x.font = '800 62px ' + D; var m = Math.min(560, x.measureText(imie).width) + 90; x.fillStyle = '#fff'; ramka(x, KW / 2 - m / 2, 1000, m, 104, 52); x.fill(); napis(x, imie, KW / 2, 1073, 62, 800, INK, 560) }
    return c;
  }

  function tylZ(imie, q) { if (q >= 1) return tyl(imie); var c = plotno('przejscie', KW, KH), x = c.getContext('2d'); x.globalAlpha = 1; x.clearRect(0, 0, KW, KH); x.drawImage(tyl(''), 0, 0); x.globalAlpha = q; x.drawImage(tyl(imie), 0, 0); return c }

  function pasek(x, y, h, kol) { x.fillStyle = kol[0]; x.fillRect(0, y, KW, h); for (var i = 0; i < 17; i++) { var a = i * 51.25, m = y + h / 2; x.fillStyle = kol[1 + (i & 1)]; x.beginPath(); x.moveTo(a - 21, m); x.lineTo(a, m - h * .36); x.lineTo(a + 21, m); x.lineTo(a, m + h * .36); x.fill() } }

  // Przód karty; f = czas od odsłonięcia (ruch ilustracji i wejście napisów)
  function przod(d, f, mala) {
    if (Z !== 'z') return okaz(d, f, mala);
    var s = TYT[d.id], p = OK[d.id].p, c = plotno(mala ? 'm' + d.id : 'przod', KW, KH), x = c.getContext('2d'), cx = KW / 2, cy = 400;
    x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, KW, KH); x.fillStyle = metal(x, p, f, KW, KH); ramka(x, 0, 0, KW, KH, 58); x.fill();
    x.save(); ramka(x, 18, 18, KW - 36, KH - 36, 42); x.clip(); x.fillStyle = s.bg; x.fillRect(0, 0, KW, 830);
    promienie(x, cx, cy, 760, 18, f * .12, s.ray);
    x.fillStyle = s.halo; x.beginPath(); x.arc(cx, cy, 318 + 5 * Math.sin(f * 2.4), 0, TAU); x.fill();
    if (d.id === 'kot') { // tarcza zegara: ostatnia sekunda
      x.lineCap = 'round'; for (var i = 0; i < 60; i++) { var a = i * TAU / 60, g = i % 5 === 0; x.strokeStyle = INK; x.lineWidth = g ? 11 : 4; x.beginPath(); x.moveTo(cx + 298 * Math.cos(a), cy + 298 * Math.sin(a)); x.lineTo(cx + (g ? 262 : 280) * Math.cos(a), cy + (g ? 262 : 280) * Math.sin(a)); x.stroke() }
      x.fillStyle = '#ffb0a6'; x.beginPath(); x.moveTo(cx, cy); x.arc(cx, cy, 300, -TAU / 4 - TAU / 12, -TAU / 4); x.fill();
      var w = -TAU / 4 - TAU / 60 * Math.max(1, 5 - Math.floor(f * 1.6)); x.strokeStyle = s.bg; x.lineWidth = 16; x.beginPath(); x.moveTo(cx, cy); x.lineTo(cx + 304 * Math.cos(w), cy + 304 * Math.sin(w)); x.stroke();
    }
    if (d.id === 'sowa') for (i = 0; i < 26; i++) { x.fillStyle = '#ffe59a'; x.globalAlpha = .45 + .55 * Math.abs(Math.sin(f * 2 + i)); var gx = 40 + los(i) * 740, gy = 40 + los(i + 50) * 620; if (Math.hypot(gx - cx, gy - cy) > 345) { x.beginPath(); x.arc(gx, gy, 3 + los(i + 9) * 4, 0, TAU); x.fill() } x.globalAlpha = 1 }
    var dy = 7 * Math.sin(f * 2.1), kat = d.id === 'jerzyk' ? .035 * Math.sin(f * 2.6) : d.id === 'wieloryb' ? .03 * Math.sin(f * 1.7) : 0;
    var stoi = d.id === 'kot' || d.id === 'lis' || d.id === 'sowa' || d.id === 'paw';
    x.save(); x.translate(cx, 420 + (stoi ? 0 : dy) + (d.id === 'lis' ? 60 : d.id === 'kot' ? 60 : d.id === 'paw' ? 50 : 8)); x.rotate(kat); if (stoi) { x.translate(0, 410); x.scale(1, 1 + .008 * Math.sin(f * 2.1)); x.translate(0, -410) }
    x.drawImage(ob[d.id], -410, -410, 820, 820);
    var m = f % 2.6; if (ob[d.id + '-oczy'] && m > 1.5 && m < 1.64) x.drawImage(ob[d.id + '-oczy'], -410, -410, 820, 820); x.restore();
    if (d.id === 'wieloryb') for (var r = 0; r < 3; r++) for (i = -1; i < 9; i++) { var X = i * 108 + (r & 1 ? 54 : 0) + ((f * (26 + r * 10)) % 108), Y = 730 + r * 36; [[54, '#0f3f9c'], [44, '#2fd0c0'], [32, '#0f6fc4'], [20, '#eaf6ff'], [9, '#0f3f9c']].forEach(function (z) { x.fillStyle = z[1]; x.beginPath(); x.arc(X, Y + 20, z[0], 0, TAU); x.fill() }) }
    pasek(x, 800, 40, s.pas); x.fillStyle = '#fff'; x.fillRect(0, 840, KW, 400);
    var we = function (o, fn) { var q = mala ? 1 : plyn(kl(f, o, o + .4)); if (!q) return; x.save(); x.globalAlpha = q; x.translate(0, (1 - q) * 26); fn(); x.restore() };
    if (mala) { napis(x, d.imie, cx, 942, 92, 900, INK, 720); napis(x, s.tyt, cx, 1044, 78, 800, s.ak, 730); x.fillStyle = metal(x, p, f, KW, 300); ramka(x, 150, 1084, 520, 96, 48); x.fill(); napis(x, POZ[p], cx, 1151, 56, 900, INK, 470) }
    else {
      we(.2, function () { poziom(x, p, f, 790) });
      we(0, function () { napis(x, d.imie, cx, 910, 50, 700, INK, 700) });
      we(.12, function () { napis(x, s.tyt, cx, 1003, 92, 900, s.ak, 724) });
      we(.3, function () { lamany(x, d.fakt, cx, 1072, 37, 47, 690, INK) });
      we(.45, function () { napis(x, 'Dziadkowie kontra wnuki · ' + d.data, cx, 1184, 27, 600, '#5a5d6b', 700, T) });
    }
    x.restore(); return c;
  }

  // Karta w perspektywie: kolumna po kolumnie, więc wystarcza zwykłe płótno 2D
  function karta(x, c, cx, cy, sk, kat, blysk) {
    var co = Math.cos(kat), si = Math.sin(kat), w = KW * sk, h = KH * sk, f = 2700 * sk;
    var cien = buf.cien; if (!cien) { cien = plotno('cien', 1020, 1430); var q = cien.getContext('2d'); q.shadowColor = 'rgba(0,0,0,.6)'; q.shadowBlur = 80; q.shadowOffsetX = 3000; q.fillStyle = '#000'; ramka(q, 100 - 3000, 100, KW, KH, 58); q.fill() }
    var cw = Math.max(.06, Math.abs(co)); x.drawImage(cien, cx - 510 * sk * cw, cy - 715 * sk + 34 * sk, 1020 * sk * cw, 1430 * sk);
    var src = c, ciemno = Math.abs(si) * .38;
    if (ciemno > .01 || (blysk > 0 && blysk < 1)) {
      src = plotno('blysk', KW, KH); var y = src.getContext('2d'); y.globalCompositeOperation = 'source-over'; y.clearRect(0, 0, KW, KH); y.drawImage(c, 0, 0); y.globalCompositeOperation = 'source-atop';
      if (ciemno > .01) { y.fillStyle = 'rgba(10,8,30,' + ciemno + ')'; y.fillRect(0, 0, KW, KH) }
      if (blysk > 0 && blysk < 1) { var p = -500 + blysk * 1900, g = y.createLinearGradient(p, 0, p + 300, 120); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(.5, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)'); y.fillStyle = g; y.fillRect(0, 0, KW, KH) }
    }
    if (Math.abs(si) < .0015 && co > 0) { x.drawImage(src, cx - w / 2, cy - h / 2, w, h); return }
    if (Math.abs(co) < .012) return;
    var a = -w / 2, b = w / 2, xa = a * co * f / (f + a * si), xb = b * co * f / (f + b * si), lo = Math.min(xa, xb), hi = Math.max(xa, xb), st = 2;
    for (var X = lo; X < hi; X += st) {
      var X2 = Math.min(hi, X + st), u = X * f / (co * f - X * si), v = X2 * f / (co * f - X2 * si), s = f / (f + (u + v) / 2 * si), l = Math.min(u, v), d = Math.abs(v - u);
      var sx = (l + w / 2) / sk; if (co < 0) sx = KW - sx - d / sk; // odwrotna strona widziana od tyłu, bez lustra
      sx = Math.max(0, Math.min(KW - .5, sx)); x.drawImage(src, sx, 0, Math.max(.5, Math.min(d / sk, KW - sx)), KH, cx + X, cy - h * s / 2, X2 - X + .7, h * s);
    }
  }

  function konfetti(x, f, cy, ile) {
    if (f < 0 || f > 4.5) return; var K = ['#ffcf33', '#ff5a36', '#1d4ed8', '#8b2fc9', '#13b8a6', '#ff8cc6', '#fff'];
    for (var i = 0; i < ile; i++) {
      var a = -TAU / 4 + (los(i) - .5) * 3.6, v = 900 + los(i + 200) * 1700, o = 1.9, z = (1 - Math.exp(-o * f)) / o, X = W / 2 + v * Math.cos(a) * z, Y = cy + v * Math.sin(a) * z * 1.15 + 330 * f * f * .8 * (.6 + los(i + 5)), r = 13 + los(i + 77) * 17;
      if (Y > H + 40 || X < -40 || X > W + 40) continue; x.save(); x.translate(X, Y); x.rotate(los(i + 3) * 6 + f * (los(i + 8) - .5) * 9); x.scale(1, Math.cos(f * (3 + los(i + 4) * 6))); x.fillStyle = K[i % 7]; x.beginPath();
      if (i % 4 === 0) x.arc(0, 0, r * .8, 0, TAU); else if (i % 4 === 1) { x.moveTo(-r, r * .8); x.lineTo(0, -r); x.lineTo(r, r * .8) } else if (i % 4 === 2) x.rect(-r, -r * .55, 2 * r, r * 1.1); else { x.arc(0, 0, r, 0, TAU); x.arc(0, 0, r * .55, TAU, 0, true) }
      x.fill(); x.restore();
    }
  }

  function tlo(x, t) { x.setTransform(1, 0, 0, 1, 0, 0); x.fillStyle = '#0e110f'; x.fillRect(0, 0, W, H); promienie(x, W / 2, 905, 1500, 16, t * .1, '#1a1f1c') }

  // Początek: „quiz” zamienia się w „quoz”, a kafelek z literą o rośnie w kartę. Zwraca true, gdy na scenie jest już karta.
  function wstep(x, t, imie) {
    var B = 226, y = 905, od = 1.35, z = plyn(kl(t, od, od + .6)), kat = Math.PI * plyn(kl(t, .66, 1.02));
    for (var i = 0; i < 4; i++) if (i !== 2) { var k = KAF[i], sk = 1 + .13 * Math.sin(Math.PI * kl(t, i * KARTA.krok, i * KARTA.krok + .26)); kafelek(x, W / 2 + (i - 1.5) * 250 + (i < 2 ? -1 : 1) * z * z * 900, y, B, k[0], k[1], k[2], 0, sk) }
    if (t < od) { var u = kat > Math.PI / 2; kafelek(x, W / 2 + 125, y - 60 * Math.sin(kat), B, u ? 'o' : 'i', u ? TYL : KAF[2][1], u ? '#fff' : INK, kat, 1 + .13 * Math.sin(Math.PI * kl(t, 2 * KARTA.krok, 2 * KARTA.krok + .26)) + .18 * Math.sin(kat) + .1 * Math.sin(Math.PI * kl(t, 1, 1.2))); return false }
    if (z < 1) { // kafelek rośnie: prostokąt od 226 x 226 do pełnej karty, litera o zostaje w środku
      var w = B + (KW - B) * z, h = B + (KH - B) * z, cx = W / 2 + 125 * (1 - z), c = tyl(''); x.save(); ramka(x, cx - w / 2, y - h / 2, w, h, B * .23 + (58 - B * .23) * z); x.clip(); x.fillStyle = TYL; x.fillRect(0, 0, W, H);
      var s = B / 500 + (1 - B / 500) * z; x.globalAlpha = kl(z, .05, .5); x.drawImage(c, cx - KW / 2 * s, y - KH / 2 * s, KW * s, KH * s); x.globalAlpha = 1 - kl(z, .3, .6); napis(x, 'o', cx, y + B * .235 * (1 + z * 1.2), B * .86 * (1 + z * 1.2), 900, '#fff'); x.restore(); return false }
    return true;
  }

  function koncowka(x, f) { // logo z kafelków, kod QR i zaproszenie; wszystko nad dolnym pasem relacji
    var B = 128, y = 1235; for (var i = 0; i < 4; i++) { var o = odbij(kl(f, .28 + i * KARTA.krok, .6 + i * KARTA.krok)); if (o) kafelek(x, 262 + i * 140, y, B, 'quoz'[i], i === 2 ? TYL : KAF[i][1], '#fff', 0, o) }
    var q = plyn(kl(f, .85, 1.2)); if (q) { x.save(); x.globalAlpha = q; napis(x, '.pl', 760, y + 32, 122, 900, '#fff', 0, D, 'left'); x.translate(0, (1 - q) * 40);
      var a = 236, X = 198, Y = 1326; x.fillStyle = '#fff'; ramka(x, X, Y, a, a, 26); x.fill(); if (qr) { var n = qr.n, m = (a - 36) / n; x.fillStyle = INK; for (var r = 0; r < n; r++) for (var c = 0; c < n; c++) if (qr.d(r, c)) x.fillRect(X + 18 + c * m, Y + 18 + r * m, m + .4, m + .4) }
      napis(x, 'Zagraj', 480, Y + 104, 104, 900, '#fff', 0, D, 'left'); napis(x, 'u siebie', 480, Y + 208, 104, 900, '#fff', 0, D, 'left'); x.restore() }
  }

  function rysuj(x, t, d) {
    var s = TYT[d.id], F0 = 3, F1 = 4, E0 = 7.4; tlo(x, t);
    var r = plyn(kl(t, 3.7, 4.25)); if (r) { x.save(); x.beginPath(); x.arc(W / 2, 905, r * 1300, 0, TAU); x.clip(); x.fillStyle = s.bg; x.fillRect(0, 0, W, H); promienie(x, W / 2, 905, 1500, 16, t * .1, s.ray); x.restore() }
    if (!wstep(x, t, d.imie)) return;
    var nap = kl(t, 1.95, 2.3) * (1 - kl(t, 3, 3.2)); if (nap) { x.globalAlpha = nap; napis(x, 'Moja karta z gry', W / 2, 232, 84, 900, '#fff', 960); x.globalAlpha = 1 }
    var z = plyn(kl(t, F0, F1)), e = plyn(kl(t, E0, E0 + .6)), kat = 3 * Math.PI * z, cz = t - F1;
    if (t < F0) kat = .13 * Math.sin((t - 1.95) * 5.2) * kl(t, 1.95, 2.2) * (1 - kl(t, 2.75, 3)) - .22 * plyn(kl(t, 2.75, 3)); else if (z < 1) kat -= .22 * (1 - z);
    else kat += .15 * Math.sin(cz * 1.5) * (1 - e) * kl(cz, 0, .8) + .1 * Math.sin((t - E0) * 1.4) * e;
    var sk = (1 + .1 * Math.sin(Math.PI * z) + .05 * Math.sin(Math.PI * kl(t, F1, F1 + .3))) * (1 - .3 * e), y = 905 - 50 * Math.sin(Math.PI * z) - 218 * e, przodem = Math.cos(kat) < 0;
    if (!d.stoi) konfetti(x, t - 3.85, 905, 60);
    karta(x, przodem ? przod(d, Math.max(0, t - 3.85)) : tylZ(d.imie, kl(t, 1.95, 2.2)), W / 2, y, sk, kat, przodem ? kl(t, 4.9, 5.7) || kl(t, 8.7, 9.5) : 0);
    if (t > E0 + .2) koncowka(x, t - E0 - .2);
  }

  // z: zestaw obrazów; pobiera tylko to, czego jeszcze nie ma
  function wczytaj(baza, adres, z, ids) {
    var KT = ids || KOLEJ;
    var L = [], n = z === 'a' ? 'art' : z === 's' ? 'smart' : '', gdy = function () { Z = z || 'z' }; if (n) { ['tyl-' + n].concat(KT.map(function (k) { return 'c-' + n + '-' + k + '-t' }), KT.map(function (k) { return 'c-' + n + '-' + k + '-f' })).forEach(function (k) { if (!ob[k]) L.push(new Promise(function (ok, nie) { var i = new Image(); i.onload = function () { ob[k] = i; ok() }; i.onerror = nie; i.src = baza + 'ob/' + k + '.webp' })) }) } else KT.forEach(function (k) { [k].concat(k === 'jerzyk' ? [] : [k + '-oczy']).forEach(function (n) { L.push(new Promise(function (ok, nie) { var i = new Image(); i.onload = function () { ob[n] = i; ok() }; i.onerror = nie; i.src = baza + 'ob/' + n + '.webp' })) }) });
    ['900 40px ' + D, '800 40px ' + D, '700 40px ' + D, '500 40px ' + T, '600 40px ' + T].forEach(function (f) { L.push(document.fonts.load(f, 'aąłż')) });
    var q = new QRCode(document.createElement('div'), { text: adres, correctLevel: QRCode.CorrectLevel.M })._oQRCode; qr = { n: q.getModuleCount(), d: function (r, c) { return q.isDark(r, c) } };
    return Promise.all(L).then(gdy);
  }
  window.KARTA = { krok: 1 / 6, W: W, H: H, CZAS: CZAS, TYT: TYT, rysuj: rysuj, wczytaj: wczytaj, miniatura: function (d) { return przod(d, 1, true) } };
})();
