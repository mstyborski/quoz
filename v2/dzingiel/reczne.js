(() => {
  "use strict";
  // Dżingle „Kredka” i „Wycinanka” (3 s) do gier towarzyskich, wybrane przez właściciela 2026-12-27. Mają to samo wywołanie co pozostałe:
  // QuozDzingiel.play("start", { audio }). Dźwięk: reczne.py. Własne barwy, bez skórki. Wszystko, co kosztowne (faktura papieru, cienie,
  // tysiące śladów kredki), powstaje raz przy wczytaniu; w trakcie ruchu przerysowuje się tylko to, co się zmieniło.
  const RODZAJ = document.body.dataset.dzingiel, W = 1280, H = 720, TAU = 2 * Math.PI, KONIEC = 3;
  const P = new URLSearchParams(location.search), CZYSTO = P.get("czysto") === "1";
  if (CZYSTO) document.body.classList.add("czysto");
  const SPOKOJ = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = id => document.getElementById(id), cv = $("rysunek"), ctx = cv.getContext("2d");

  const lin = (t, a, d) => Math.min(1, Math.max(0, (t - a) / d));
  const zwolnij = x => 1 - (1 - x) ** 3, gladko = x => x * x * (3 - 2 * x);
  // stałe losowanie: rysunek jest za każdym razem taki sam
  const losy = s => () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const plotno = (w, h) => { const c = document.createElement("canvas"); c.width = Math.ceil(w); c.height = Math.ceil(h); return c; };

  // papier: ziarno i włókna
  function papier(kolor, sila, ziarno) {
    const c = plotno(W, H), x = c.getContext("2d"), r = losy(ziarno); x.fillStyle = kolor; x.fillRect(0, 0, W, H);
    const d = x.getImageData(0, 0, W, H), p = d.data; let q = 0;
    for (let i = 0; i < p.length; i += 4) { q = q * .55 + (r() - .5) * sila; p[i] += q; p[i + 1] += q; p[i + 2] += q; }
    x.putImageData(d, 0, 0);
    for (let i = 0; i < 260; i++) {
      const a = r() * W, b = r() * H, k = r() * TAU; x.strokeStyle = r() < .5 ? "rgba(255,255,255,.16)" : "rgba(90,60,40,.07)";
      x.beginPath(); x.moveTo(a, b); x.quadraticCurveTo(a + 12 * Math.cos(k), b + 12 * Math.sin(k), a + 26 * Math.cos(k + .6), b + 26 * Math.sin(k + .6)); x.stroke();
    }
    return c;
  }

  // linie prowadzone ręką: łuk nieco niedomknięty i lekko wygięte odcinki
  const luk = (cx, cy, rx, ry, a, b, dr = 0, n = 70) => Array.from({ length: n + 1 }, (_, i) => { const u = i / n, k = a + (b - a) * u, m = 1 + dr * u + .018 * Math.sin(3 * k + cx); return [cx + rx * m * Math.cos(k), cy + ry * m * Math.sin(k)]; });
  const odcinki = (...p) => {
    const o = [];
    for (let i = 1; i < p.length; i++) for (let j = 0; j < 24; j++) { const u = j / 24, [a, b] = p[i - 1], [c, d] = p[i], s = Math.sin(u * Math.PI) * 5 * (i % 2 ? 1 : -1); o.push([a + (c - a) * u + s * .3, b + (d - b) * u + s]); }
    o.push(p.at(-1)); return o;
  };
  function wzdluz(p, krok, f) {
    const d = [0]; for (let i = 1; i < p.length; i++) d.push(d[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]));
    const L = d.at(-1);
    for (let s = 0, i = 0; s <= L; s += krok) { while (i < d.length - 2 && d[i + 1] < s) i++; const u = (s - d[i]) / (d[i + 1] - d[i] || 1); f(p[i][0] + (p[i + 1][0] - p[i][0]) * u, p[i][1] + (p[i + 1][1] - p[i][1]) * u, s / L); }
  }

  /* ---------- Kredka: litery i bazgroły powstają kreska po kresce ---------- */
  function kredka(K) {
    const r = losy(11), C = ["#e0301e", "#1553b8", "#f59a00", "#0f8a4b", "#c81e78"], CUE = [.05, .38, .70, 1.02], T = 1.66, kreski = [];
    // kreska = ślady wosku; x, y, bok, krycie, chwila (0–1) w jednej tablicy
    const kresa = (p, kolor, gr, t0, czas) => {
      const s = [];
      wzdluz(p, 1.5, (x, y, u) => {
        for (let i = 0; i < gr * .42; i++) { const q = gr * .5 * Math.sqrt(r()) * (.86 + .2 * r()), b = r() * TAU; s.push(x + q * Math.cos(b), y + q * Math.sin(b), 2 + r() * 3.4, .45 + .5 * r(), u); }
      });
      kreski.push({ s: new Float32Array(s), kolor, t0, czas, n: 0 });
    };
    const LITERY = [
      [luk(262, 292, 112, 120, -1.15, -1.15 - TAU * 1.05, .05), odcinki([286, 356], [322, 398], [384, 432])],
      [[...odcinki([474, 176], [470, 300]), ...luk(562, 304, 92, 104, Math.PI, .04, 0, 46), ...odcinki([654, 300], [662, 170])]],
      [luk(808, 296, 108, 116, -1.9, -1.9 - TAU * 1.04, -.05)],
      [odcinki([974, 188], [1124, 180], [978, 408], [1136, 400])]];
    LITERY.forEach((l, i) => l.forEach((p, j) => {
      const m = p.map(([x, y]) => [x * .96 + 3 + [-14, -16, 8, 22][i], y * .92 + 18]), czas = i ? .27 : j ? .09 : .22;
      kresa(m, C[i], 50, CUE[i] + (j ? .2 : 0), czas); kresa(m.map(([x, y]) => [x + 5, y - 4]), C[i], 26, CUE[i] + (j ? .21 : .03), czas);
    }));
    const gwiazda = (x, y, s, a) => odcinki(...[0, 2, 4, 1, 3, .08].map(i => [x + s * Math.cos(a + i * TAU / 5), y + s * Math.sin(a + i * TAU / 5)]));
    const spirala = (x, y, s, k) => Array.from({ length: 60 }, (_, i) => [x + s * i / 60 * Math.cos(k * i / 7), y + s * i / 60 * Math.sin(k * i / 7)]);
    const wezyk = (x, y, l, a) => Array.from({ length: 44 }, (_, i) => { const u = i / 43, b = l * u, c = 15 * Math.sin(u * TAU * 2.4); return [x + b * Math.cos(a) - c * Math.sin(a), y + b * Math.sin(a) + c * Math.cos(a)]; });
    [[gwiazda(120, 110, 46, .2), 2], [gwiazda(1168, 520, 52, -.3), 0], [gwiazda(690, 82, 34, .5), 4], [spirala(1186, 104, 44, 1), 1], [spirala(96, 560, 46, -1), 3],
      [wezyk(230, 70, 170, .12), 1], [wezyk(860, 72, 190, -.1), 3], [wezyk(150, 652, 190, .05), 4], [wezyk(930, 650, 190, -.08), 2]]
      .forEach(([p, k], i) => kresa(p, C[k], 17, T + .028 * i, .26));
    for (let i = 0; i < 46; i++) { const x = 40 + r() * 1200, y = r() < .5 ? 30 + r() * 110 : 590 + r() * 110; kresa(odcinki([x, y], [x + 12 * r() - 6, y + 10]), C[i % 5], 15, T + .02 + r() * .5, .05); }

    // faktura kartki: wosk nie dociera do zagłębień
    const w = W * K, h = H * K, faktura = plotno(W, H); {
      const x = faktura.getContext("2d"), d = x.createImageData(W, H), p = d.data, q = losy(77); let o = 0;
      for (let i = 3; i < p.length; i += 4) { o = o * .5 + q() * .5; const v = o * .75 + (i / 4 >= W ? p[i - W * 4] / 255 : .7) * .3; p[i] = v < .43 ? 95 : v < .52 ? 190 : 255; }
      x.putImageData(d, 0, 0);
    }
    const maska = plotno(w, h); maska.getContext("2d").drawImage(faktura, 0, 0, maska.width, maska.height);
    const wosk = plotno(w, h), wx = wosk.getContext("2d"); wx.scale(K, K); cv.width = wosk.width; cv.height = wosk.height;
    // na ekran trafia tylko zmieniony prostokąt: wosk przycięty fakturą
    const pokaz = (x0, y0, x1, y1) => {
      const a = Math.max(0, Math.floor(x0 * K)), b = Math.max(0, Math.floor(y0 * K)), sz = Math.min(cv.width, Math.ceil(x1 * K)) - a, wy = Math.min(cv.height, Math.ceil(y1 * K)) - b;
      if (sz <= 0 || wy <= 0) return;
      ctx.clearRect(a, b, sz, wy); ctx.drawImage(wosk, a, b, sz, wy, a, b, sz, wy);
      ctx.globalCompositeOperation = "destination-in"; ctx.save(); ctx.beginPath(); ctx.rect(a, b, sz, wy); ctx.clip(); ctx.drawImage(maska, a, b, sz, wy, a, b, sz, wy); ctx.restore(); ctx.globalCompositeOperation = "source-over";
    };
    let ost = 99, napis = 0;
    return t0 => {
      const t = Math.floor(t0 * 30 + 1e-6) / 30; if (t === ost) return;   // równe 30 klatek na sekundę, także na słabszym komputerze
      if (t < ost) { wx.clearRect(0, 0, W, H); ctx.clearRect(0, 0, cv.width, cv.height); napis = 0; for (const k of kreski) k.n = 0; }
      ost = t;
      for (const k of kreski) {
        const e = gladko(lin(t, k.t0, k.czas)), s = k.s; if (!e || k.n >= s.length) continue;
        let x0 = 1e9, y0 = 1e9, x1 = -1, y1 = -1; wx.fillStyle = k.kolor;
        for (; k.n < s.length && s[k.n + 4] <= e + 1e-6; k.n += 5) {
          const x = s[k.n], y = s[k.n + 1], b = s[k.n + 2]; wx.globalAlpha = s[k.n + 3]; wx.fillRect(x, y, b, b);
          if (x < x0) x0 = x; if (y < y0) y0 = y; if (x + b > x1) x1 = x + b; if (y + b > y1) y1 = y + b;
        }
        if (x1 > 0) pokaz(x0 - 1, y0 - 1, x1 + 1, y1 + 1);
      }
      const a = lin(t, T, .4);
      if (a > napis) {
        const x0 = 340 + 620 * napis, x1 = 340 + 620 * a; napis = a; wx.save(); wx.globalAlpha = 1; wx.beginPath(); wx.rect(x0, 440, x1 - x0, 260); wx.clip();
        wx.font = "124px Kredka"; wx.textAlign = "center"; wx.fillStyle = wx.strokeStyle = "#2b2440"; wx.lineWidth = 5; wx.lineJoin = "round";
        wx.translate(640, 588); wx.rotate(-.025); wx.fillText("Zaczynamy!", 0, 0); wx.strokeText("Zaczynamy!", 0, 0); wx.restore(); pokaz(x0 - 1, 440, x1 + 1, 700);
      }
      // kartka drży jak w filmie rysunkowym; przesuwa ją przeglądarka, bez ponownego rysowania
      const f = SPOKOJ ? 0 : Math.floor(t * 8) % 3, z = 1 + .018 * Math.sin(Math.PI * lin(t, T, .3));
      cv.style.transform = `translate(${[0, .1, -.08][f]}%, ${[0, -.14, .15][f]}%) rotate(${[0, .0018, -.0016][f]}rad) scale(${z.toFixed(4)})`;
    };
  }

  /* ---------- Wycinanka: papiery cięte nożyczkami, ruch poklatkowy (15 klatek na sekundę) ---------- */
  function wycinanka(K) {
    const r = losy(21), arkusze = {}, arkusz = k => arkusze[k] ??= papier(k, 20, k.charCodeAt(3) + 9), M = 40, CUE = [.08, .42, .76, 1.10], T = 1.64;
    // kawałek papieru z cieniem, gotowy obrazek; px, py – punkt, wokół którego się obraca
    function kawalek(kolor, ...obrysy) {
      const xs = obrysy[0].map(q => q[0]), ys = obrysy[0].map(q => q[1]), x0 = Math.min(...xs), y0 = Math.min(...ys), w = Math.max(...xs) - x0 + 2 * M, h = Math.max(...ys) - y0 + 2 * M;
      const m = plotno(w * K, h * K), y = m.getContext("2d"), c = plotno(w * K, h * K), x = c.getContext("2d");
      y.scale(K, K); y.translate(M - x0, M - y0); y.beginPath(); for (const o of obrysy) { o.forEach((q, i) => i ? y.lineTo(...q) : y.moveTo(...q)); y.closePath(); } y.fill("evenodd");
      y.setTransform(1, 0, 0, 1, 0, 0); y.globalCompositeOperation = "source-in"; y.drawImage(arkusz(kolor), (x0 * 7 + 7000) % 200, (y0 * 3 + 3000) % 100, w, h, 0, 0, m.width, m.height);
      x.shadowColor = "rgba(40,20,30,.42)"; x.shadowBlur = 9 * K; x.shadowOffsetX = 4 * K; x.shadowOffsetY = 7 * K; x.drawImage(m, 0, 0);
      return { c, w, h, x: x0 - M + w / 2, y: y0 - M + h / 2 };
    }
    const elipsa = (cx, cy, rx, ry, n, j, f = 0) => Array.from({ length: n }, (_, i) => { const a = f + TAU * (i + .35 * (r() - .5)) / n, m = 1 + (r() - .5) * j; return [cx + rx * m * Math.cos(a), cy + ry * m * Math.sin(a)]; });
    const POLA = [["#f4b233", [[86, 88], [438, 70], [452, 496], [70, 480]]], ["#1f5fa8", [[412, 112], [706, 96], [694, 512], [430, 498]]], ["#e8623d", [[668, 78], [964, 98], [950, 486], [680, 504]]], ["#2d8a68", [[924, 104], [1204, 84], [1216, 500], [938, 486]]]].map(([k, p]) => kawalek(k, p));
    const LITERY = [
      kawalek("#c9304e", elipsa(258, 278, 128, 140, 17, .05), elipsa(256, 274, 62, 74, 11, .08)),
      kawalek("#fbe9d0", [[462, 160], [530, 152], [532, 300], [546, 350], [572, 368], [600, 350], [610, 300], [606, 158], [672, 164], [670, 312], [652, 382], [614, 426], [566, 436], [512, 420], [476, 378], [464, 316]]),
      kawalek("#29235c", elipsa(816, 288, 120, 138, 16, .05, .2), elipsa(818, 290, 54, 72, 10, .08)),
      kawalek("#f9c9c4", [[968, 158], [1160, 150], [1166, 206], [1064, 362], [1172, 356], [1168, 420], [966, 428], [962, 372], [1070, 218], [970, 222]])];
    const OGONEK = kawalek("#c9304e", [[262, 330], [302, 304], [412, 424], [374, 460]]);
    const lisc = (kolor, x, y, s, a) => {
      const p = [], pt = (u, v) => p.push([x + s * (u * Math.cos(a) - v * Math.sin(a)), y + s * (u * Math.sin(a) + v * Math.cos(a))]); pt(0, -.07);
      for (let i = 0; i < 5; i++) { const u = .18 + i * .36, g = .62 - .1 * Math.abs(i - 1.6); pt(u, -.13); pt(u + .14, -g * .8); pt(u + .3, -g); pt(u + .38, -g * .82); pt(u + .27, -.2); }
      pt(2.25, -.06); pt(2.3, .06);
      for (let i = 4; i >= 0; i--) { const u = .1 + i * .36, g = .6 - .1 * Math.abs(i - 1.6); pt(u + .3, .2); pt(u + .42, g * .82); pt(u + .33, g); pt(u + .16, g * .8); pt(u, .13); }
      pt(0, .07); return Object.assign(kawalek(kolor, p), { px: x, py: y });
    };
    const LISCIE = [["#2d8a68", 60, 700, 92, -1], ["#c9304e", 1222, 706, 92, -2.1], ["#1f5fa8", 14, 300, 66, -1.05], ["#f4b233", 1276, 330, 66, -2.05], ["#e8623d", 330, 716, 62, -1.95], ["#29235c", 960, 716, 62, -1.2], ["#f4b233", 600, 8, 40, .45], ["#2d8a68", 820, 4, 40, 2.6]].map(a => lisc(...a));
    const napis = [..."Zaczynamy!"].map(z => ({ z, a: (r() - .5) * .16, y: (r() - .5) * 12 })); {
      const x = plotno(9, 9).getContext("2d"); x.font = "116px Kredka"; let s = 0; for (const g of napis) { const w = x.measureText(g.z).width + 5; g.x = s + w / 2; s += w; } for (const g of napis) g.x += 640 - s / 2;
    }
    const obraz = (q, x, y) => ctx.drawImage(q.c, x - q.w / 2, y - q.h / 2, q.w, q.h);
    const poloz = (q, u, dx, dy, a) => {   // kartka spada na swoje miejsce, lekko się obracając
      if (u <= 0) return; const e = 1 - zwolnij(u), s = 1 + .22 * e; ctx.save(); ctx.globalAlpha = Math.min(1, u * 5); ctx.translate(q.x + dx * e, q.y + dy * e); ctx.rotate(a * e); ctx.scale(s, s); obraz(q, 0, 0); ctx.restore();
    };
    let ost = -1;
    const rys = t0 => {
      const kl = Math.floor(t0 * 15); if (kl === ost) return; ost = kl; const t = kl / 15 + .02;
      const d = cv.width / innerWidth, s = Math.min(innerWidth / W, innerHeight / H) * d;
      ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, cv.width, cv.height); ctx.setTransform(s, 0, 0, s, (cv.width - W * s) / 2, (cv.height - H * s) / 2);
      LISCIE.forEach((q, i) => { const u = lin(t, T + .035 * i, .34); if (!u) return; const e = zwolnij(u), k = e * (1 + .12 * Math.sin(Math.PI * u)); ctx.save(); ctx.translate(q.px, q.py); ctx.rotate((i % 2 ? -1 : 1) * (.9 * (1 - e) + .022 * Math.sin(7 * t + i))); ctx.scale(k, k); obraz(q, q.x - q.px, q.y - q.py); ctx.restore(); });
      POLA.forEach((q, i) => poloz(q, lin(t, CUE[i] - .1, .24), [-300, 0, 0, 300][i], [0, -260, 260, 0][i], [.2, -.12, .12, -.2][i]));
      const klask = t > 1.34 && t < 1.44 ? .055 : t > 1.5 && t < 1.6 ? -.055 : 0;   // litery podskakują przy klaśnięciach
      LITERY.forEach((q, i) => {
        ctx.save(); ctx.translate(q.x, q.y); ctx.rotate((i % 2 ? -klask : klask) + [-.02, .015, -.015, .025][i]); ctx.translate(-q.x, -q.y);
        poloz(q, lin(t, CUE[i], .24), [-60, 50, -40, 60][i], -150, [.5, -.4, .45, -.5][i]); if (!i) poloz(OGONEK, lin(t, .24, .18), 130, 90, -.8); ctx.restore();
      });
      ctx.font = "116px Kredka"; ctx.textAlign = "center"; ctx.fillStyle = "#29235c";
      napis.forEach((g, i) => { const u = lin(t, T + .02 + .026 * i, .18); if (!u) return; ctx.save(); ctx.globalAlpha = Math.min(1, u * 4); ctx.translate(g.x, 618 + g.y - 46 * (1 - zwolnij(u))); ctx.rotate(g.a); ctx.fillText(g.z, 0, 0); ctx.restore(); });
    };
    rys.odNowa = () => { ost = -1; };
    return rys;
  }

  let rys = null, t0 = null, raf = 0;
  const teraz = () => t0 === null ? 0 : (performance.now() - t0) / 1000;
  const gestosc = () => Math.min(devicePixelRatio || 1, 2, Math.sqrt(2.3e6 / Math.max(1, innerWidth * innerHeight)));   // najwyżej ok. 1920 × 1080 punktów
  function rozmiar() {
    const s = Math.min(innerWidth / W, innerHeight / H);
    if (RODZAJ === "kredka") Object.assign(cv.style, { width: W * s + "px", height: H * s + "px", left: (innerWidth - W * s) / 2 + "px", top: (innerHeight - H * s) / 2 + "px" });
    else { const d = gestosc(); cv.width = innerWidth * d; cv.height = innerHeight * d; cv.style.width = innerWidth + "px"; cv.style.height = innerHeight + "px"; rys?.odNowa(); }
  }
  const gotowe = document.fonts.load("116px Kredka", "Zaczynamy!").catch(() => {}).then(() => {
    const k = papier(RODZAJ === "kredka" ? "#fbf6ea" : "#fdf3e1", RODZAJ === "kredka" ? 26 : 20, 5), t = $("papier"); t.width = W; t.height = H; t.getContext("2d").drawImage(k, 0, 0);
    const K = Math.min(1.5, Math.max(.75, Math.min(innerWidth / W, innerHeight / H) * gestosc()));
    rozmiar(); rys = (RODZAJ === "kredka" ? kredka : wycinanka)(K); rys(CZYSTO ? 0 : KONIEC);
    addEventListener("resize", () => { rozmiar(); if (!raf) rys(t0 === null && CZYSTO ? 0 : KONIEC); });
  });

  const wlasne = new Audio(RODZAJ + ".mp3"); wlasne.preload = "auto";
  function petla() { const t = teraz(); rys(SPOKOJ ? KONIEC : t); raf = t < KONIEC && !SPOKOJ ? requestAnimationFrame(petla) : 0; }
  function play(_, opcje = {}) {
    $("pomoc").style.display = "none";
    return gotowe.then(() => {
      const au = opcje.audio || wlasne, ruszaj = () => { t0 = performance.now() - au.currentTime * 1000; cancelAnimationFrame(raf); petla(); };
      cancelAnimationFrame(raf); raf = 0; t0 = null; rys(0); au.currentTime = 0; au.onplaying = ruszaj;
      return au.play().catch(() => { au.onplaying = null; ruszaj(); });   // dźwięk zablokowany: sama animacja
    });
  }
  function stop() { cancelAnimationFrame(raf); raf = 0; }
  // powrót: w aplikacji z ekranu początkowego telefonu nie ma przycisku „wstecz”
  $("wroc").addEventListener("click", e => { e.stopPropagation(); if (history.length > 1 && document.referrer.startsWith(location.origin + "/")) { e.preventDefault(); history.back(); } });
  addEventListener("click", () => play());
  addEventListener("keydown", e => { if (e.key === " " || e.key === "Enter") { e.preventDefault(); play(); } });
  window.QuozDzingiel = { play, stop, gotowe, klatka: t => rys(t) };
})();
