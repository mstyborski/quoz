/* Q Quiz: widoki wyników na ekranie sali (prośba właściciela z 2026-12-26, wybór w panelu: Ustawienia → Wyniki na ekranie sali).
   Wieżowce, Piramida szampana, Wyścig, Reflektory i Podium na scenie 1920 × 1080 skalowanej do okna. Kolory bierze ze skórki QUOZ.
   Dane: st.rank z serwera (do 20 osób; pts – punkty, pp i pr – punkty i miejsce przed ostatnim pytaniem, ok – dobra odpowiedź
   na ostatnie pytanie, seria – dobre odpowiedzi z rzędu). Na telefonie i wąskim oknie zostaje zwykła lista. */
(function () {
  'use strict';
  var CSS = `
.qw{position:fixed;inset:0;overflow:hidden;background:var(--bg);--ac:var(--accent);--ac2:color-mix(in srgb,var(--accent) 65%,var(--text));--b1:color-mix(in srgb,var(--bar) 82%,var(--accent));--b2:color-mix(in srgb,var(--bar) 90%,#000);--win:#ffdf87;--sky:color-mix(in srgb,var(--bg) 86%,#4b3a7a)}
.qw.jasna{--b1:color-mix(in srgb,var(--accent) 72%,#10141c);--b2:color-mix(in srgb,var(--accent) 52%,#10141c);--win:#ffe9a8;--sky:color-mix(in srgb,var(--bg) 84%,var(--accent))}
.qw .st{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;overflow:visible;border-radius:0;background:none;clip-path:inset(0 -3000px);font-family:Inter,Arial,sans-serif;color:var(--text);line-height:1.3}
.qw .st::before{content:'';position:absolute;inset:0 -3000px;background:linear-gradient(var(--bg),var(--sky))}
.qw .st *{position:absolute;box-sizing:border-box}.qw .st .in,.qw .st .in *{position:static}
.qw .e{left:80px;top:36px;font-size:28px;color:var(--muted);white-space:nowrap}
.qw h1.big{left:80px;top:74px;margin:0;font-size:64px;line-height:76px;color:var(--ac);white-space:nowrap;overflow:hidden}
.qw .big{margin:0;color:var(--ac)}
.qw .dr{right:210px;top:44px;width:560px;text-align:right;font-size:26px;line-height:34px;max-height:102px;overflow:hidden}
.qw img.lg{right:210px;top:28px;max-width:420px;max-height:104px}
.qw .qrb{right:30px;top:14px;width:124px;height:138px;background:#fff;border-radius:10px;color:#0f2a43}
.qw .qrb div{left:12px;top:12px;width:100px;height:100px}.qw .qrb div *{position:static}.qw .qrb small{left:0;right:0;bottom:3px;text-align:center;font-size:14px;line-height:18px}
.qw .mv{transition:transform 1.5s cubic-bezier(.5,0,.15,1),opacity .8s}.qw.still *{transition:none!important}
.qw .av{width:var(--d);height:var(--d);border-radius:50%;overflow:hidden;background:var(--card);border:calc(var(--d)*.045) solid var(--ac);box-shadow:0 6px 18px rgba(0,0,0,.35)}
.qw .av img{left:0;top:0;width:100%;height:100%;object-fit:cover}
.qw .av span{inset:0;display:grid;place-items:center;font:700 calc(var(--d)*.38)/1 "Space Grotesk",Arial,sans-serif;color:var(--ac2);background:radial-gradient(circle at 50% 30%,var(--bar),var(--card))}
.qw .nm{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-align:center;font-weight:600}
.qw .pt{font-variant-numeric:tabular-nums;text-align:center;white-space:nowrap;font-weight:700}
.qw .m{display:grid;place-items:center;border-radius:50%;background:var(--btn);color:var(--btntext);font-weight:700}
.qw .up{color:var(--ok)}.qw .dn{color:var(--bad)}
.qw .bw{left:0;right:0;top:0;height:960px;overflow:hidden}
.qw .bd{left:7%;right:7%;height:900px;top:960px;clip-path:polygon(0 60px,14% 60px,14% 32px,30% 32px,30% 0,70% 0,70% 32px,86% 32px,86% 60px,100% 60px,100% 100%,0 100%);background:linear-gradient(90deg,var(--b1),var(--b2) 70%,rgba(0,0,0,.6))}
.qw .wn{inset:78px 10% 0;opacity:.16;transition:opacity 1.2s .9s;background:repeating-linear-gradient(0deg,var(--b2) 0 14px,transparent 14px 38px),repeating-linear-gradient(90deg,var(--b2) 0 6px,var(--win) 6px 18px)}
.qw .lit .wn{opacity:.95}
.qw .street{left:-3000px;right:-3000px;top:958px;bottom:0;background:var(--bg);border-top:4px solid var(--ac)}
.qw .beam{bottom:0;width:360px;height:1300px;margin-left:-180px;transform-origin:50% 100%;clip-path:polygon(47% 100%,53% 100%,100% 0,0 0);background:linear-gradient(0deg,var(--ac2),transparent 92%);opacity:.17}
.qw .b1{animation:qwa 9s ease-in-out infinite alternate}.qw .b2{animation:qwb 11s ease-in-out infinite alternate}
@keyframes qwa{from{transform:rotate(-24deg)}to{transform:rotate(4deg)}}@keyframes qwb{from{transform:rotate(24deg)}to{transform:rotate(-6deg)}}
.qw .star{width:4px;height:4px;border-radius:50%;background:var(--text)}
.qw .bb{width:7px;height:7px;border-radius:50%;background:var(--ac2);animation:qwc 4s linear infinite}@keyframes qwc{from{transform:translateY(0);opacity:0}20%{opacity:.8}to{transform:translateY(-190px);opacity:0}}
.qw .lane{left:150px;right:80px;height:68px;background:var(--card);border-radius:36px;opacity:.75}
.qw .trk{left:0;height:68px;width:1690px;border-radius:36px;overflow:hidden}.qw .trk i{inset:0;border-radius:36px;background:linear-gradient(90deg,transparent,var(--bar) 25%,var(--ac));transition:transform 1.5s cubic-bezier(.5,0,.15,1)}
.qw .cone{top:-60px;height:1010px;width:620px;clip-path:polygon(44% 0,56% 0,100% 100%,0 100%);background:linear-gradient(var(--ac2),transparent 96%);opacity:.24;transition:opacity .9s}
.qw .pool{top:905px;width:620px;height:110px;border-radius:50%;background:var(--ac2);opacity:.16;transition:opacity .9s}
.qw .spot{top:230px;width:600px;height:800px;transition:opacity .9s,transform .9s}.qw .off{opacity:0!important}.qw .spot.off{transform:translateY(40px)}
.qw .stp{left:0;width:260px;top:0;background:linear-gradient(var(--card),var(--bar));border:3px solid var(--ac);border-bottom:0}
.qw .cf{width:12px;height:22px;top:-40px;animation:qwd 5s linear infinite}@keyframes qwd{to{transform:translateY(1160px) rotate(900deg)}}
html.q-calm .qw :is(.cf,.bb){display:none}
@media(prefers-reduced-motion:reduce){.qw *{transition:none!important;animation:none!important}.qw :is(.cf,.bb){display:none}}`;
  var S = null, LAST = '';   // S: bieżąca scena, LAST: gra|pytanie|widok pokazane ostatnio (bez powtarzania ruchu)
  var KOD = { 'Wieżowce': 'wiezowce', 'Piramida szampana': 'piramida', 'Wyścig': 'wyscig', 'Reflektory': 'reflektory', 'Podium': 'podium' };
  var TYT = { wiezowce: 'Kto góruje nad miastem?', piramida: 'Piramida szampana', wyscig: 'Wyścig', reflektory: 'W świetle reflektorów' };
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  function fmt(n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g, '\u00a0'); }
  function pl(n, a, b, c) { return n === 1 ? a : n % 10 > 1 && n % 10 < 5 && (n % 100 < 12 || n % 100 > 14) ? b : c; }
  function calm() { return document.documentElement.classList.contains('q-calm') || (window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches); }
  function rnd(s) { return function () { s = (s * 16807) % 2147483647; return s / 2147483647; }; }
  function ini(n) { var w = String(n).trim().split(/\s+/).filter(function (x) { return x.length > 1; }), f = function (x) { return Array.from(x)[0] || ''; }; return (w.length > 1 ? f(w[0]) + f(w[w.length - 1]) : f(String(n).trim()) || '?').toUpperCase(); }
  function face(n) { var u = S.d.img(n); return u ? '<img src="' + esc(u) + '" alt="">' : '<span aria-hidden="true">' + esc(ini(n)) + '</span>'; }
  function av(n, d, s) { return '<div class="av" data-av="' + esc(n) + '" style="--d:' + d + 'px;' + (s || '') + '">' + face(n) + '</div>'; }
  function T(e, x, y) { e.style.transform = 'translate(' + x + 'px,' + y + 'px)'; }
  function later(f, ms) { var s = S; s.t.push(setTimeout(function () { if (S === s) f(); }, ms)); }
  function all(q) { return Array.prototype.slice.call(S.el.querySelectorAll(q)); }
  // dłuższy pseudonim dostaje mniejszą czcionkę
  function shrink() { all('.nm,h1').forEach(function (e) { if (e.scrollWidth <= e.clientWidth) return; var f = parseFloat(getComputedStyle(e).fontSize), m = f * .6; while (e.scrollWidth > e.clientWidth && f > m) e.style.fontSize = --f + 'px'; e.style.fontSize = f - 1 + 'px'; }); }
  function count(el, v, suf) {
    var a = el._v === undefined ? v : el._v, s = S; suf = suf || ''; el._v = v;
    if (a === v || S.el.classList.contains('still') || calm()) { el.textContent = fmt(v) + suf; return; }
    var t0 = performance.now(); (function f() { if (S !== s || el._v !== v) return; var x = Math.min(1, (performance.now() - t0) / 1400); el.textContent = fmt(a + (v - a) * x) + suf; if (x < 1) requestAnimationFrame(f); })();
  }
  function chg(e, m) { e.textContent = m ? (m > 0 ? '↑' : '↓') + Math.abs(m) : ''; e.className = 'ch ' + (m > 0 ? 'up' : 'dn'); }
  // Gracz w ujęciu przed ostatnim pytaniem (prev) albo po nim: p – punkty, r – miejsce, m – zmiana miejsca.
  function rows(prev) {
    var R = S.d.rank;
    if (!prev) return R.map(function (x, k) { return { n: x.name, p: x.pts, r: k + 1, m: x.pr ? x.pr - k - 1 : 0, ok: x.ok, s: x.seria || 0 }; });
    var o = R.map(function (x, k) { return { k: k, p: x.pp || 0 }; }).sort(function (a, b) { return b.p - a.p || a.k - b.k; }), out = [];
    o.forEach(function (x, j) { out[x.k] = { n: R[x.k].name, p: x.p, r: j + 1, m: 0, ok: 0, s: 0 }; }); return out;
  }
  function each(f) { var by = {}; S.rows.forEach(function (r) { by['#' + r.n] = r; }); all('[data-p]').forEach(function (e, j) { var r = by['#' + e.getAttribute('data-p')]; if (r) f(e, r, j); }); }

  var W = {
    wiezowce: {
      build: function () {
        // stałe miejsce na ekranie: kolejność alfabetyczna
        var o = S.d.rank.map(function (r) { return r.name; }).sort(function (a, b) { return a.localeCompare(b, 'pl'); }), N = o.length, w = Math.min(1800 / N, 190), x0 = 960 - w * N / 2, d = Math.min(w - 8, 130), q = rnd(7), h = '', i, two = N > 10;
        S.w = w; S.x0 = x0;
        for (i = 0; i < 60; i++) h += '<div class="star" style="left:' + q() * 1920 + 'px;top:' + (150 + q() * 470) + 'px;opacity:' + (.15 + q() * .4) + '"></div>';
        h += '<div class="mv bm" style="left:0;top:960px;width:0;height:0"><div class="beam b1"></div><div class="beam b2"></div></div>';
        h += o.map(function (n, j) {
          return '<div data-p="' + esc(n) + '" style="top:0;height:1080px;left:' + (x0 + j * w) + 'px;width:' + w + 'px"><div class="bw"><div class="bd mv"><div class="wn"></div></div></div><div class="tp mv" style="left:0;top:960px;width:' + w + 'px;height:0">' +
            av(n, d, 'left:' + (w - d) / 2 + 'px;top:' + (-d - 6) + 'px') + '<div class="m" style="width:44px;height:44px;font-size:26px;left:' + (w / 2 + d / 2 - 34) + 'px;top:-46px"></div><div class="pt" style="left:-30px;right:-30px;top:' + (-d - 50) + 'px;font-size:26px"></div></div></div>';
        }).join('') + '<div class="street"></div>';
        return h + o.map(function (n, j) { var x = two ? w * 2 - 8 : w - 8; return '<div class="nm" style="left:' + (x0 + j * w + w / 2 - x / 2) + 'px;width:' + x + 'px;top:' + (two && j % 2 ? 1022 : 972) + 'px;font-size:' + (two ? 28 : 32) + 'px;line-height:46px">' + esc(n) + '</div>'; }).join('');
      },
      draw: function (prev) {
        var mx = 1, q = S.d.i + (prev ? 0 : 1), top = 90 + 450 * Math.min(1, (q + 2) / (S.d.n + 2)); S.rows.forEach(function (r) { mx = Math.max(mx, r.p); });
        each(function (e, r, j) {
          var y = 70 + Math.max(0, r.p / mx) * top, m = e.querySelector('.m'); e.classList.toggle('lit', !!r.ok); T(e.querySelector('.bd'), 0, -y); T(e.querySelector('.tp'), 0, -y);
          count(e.querySelector('.pt'), r.p); m.textContent = r.r; m.style.opacity = r.p > 0 && r.r < 4 ? 1 : 0; if (r.r === 1) T(S.el.querySelector('.bm'), S.x0 + j * S.w + S.w / 2, 0);
        });
      }
    },
    piramida: {
      build: function () {
        var N = S.d.rank.length, big = N > 10, R = big ? [1, 3, 4, 5, 7] : [1, 2, 3, 4], rh = big ? 188 : 226, D = big ? 108 : 136, cw = big ? 232 : 290, y = 138, left = N, q = rnd(5), h = ''; S.c = [];
        R.forEach(function (c, ri) { var w = big ? [300, 300, 290, 280, 258][ri] : 330, k; c = Math.min(c, left); left -= c; for (k = 0; k < c; k++) S.c.push({ x: 960 + (k - (c - 1) / 2) * w, y: y }); y += rh; });
        S.c.forEach(function (c, j) {
          var by = c.y + D - 26;
          h += '<svg style="left:' + (c.x - cw / 2) + 'px;top:' + by + 'px;width:' + cw + 'px;height:' + (rh - D + 28) + 'px" viewBox="0 0 232 108" preserveAspectRatio="none"><path d="M4 10H228C230 62 204 87 160 88H122V99H156V104H76V99H110V88H72C28 87 2 62 4 10Z" fill="var(--card)" stroke="var(--ac)" stroke-width="2.5"/><path d="M10 20H222C220 62 196 81 158 82H74C36 81 12 62 10 20Z" fill="var(--btn)" opacity="' + (j ? .22 : .42) + '"/></svg>';
          if (j % 2 === 0) h += '<div class="bb" style="left:' + (c.x - 80 + q() * 160) + 'px;top:' + by + 'px;animation-delay:' + -q() * 4 + 's"></div>';
        });
        return h + S.d.rank.map(function (r) {
          return '<div class="mv" data-p="' + esc(r.name) + '" style="left:0;top:0;width:0;height:0">' + av(r.name, D, 'left:' + -D / 2 + 'px;top:0') + '<div class="m" style="width:42px;height:42px;font-size:24px;left:' + (-D / 2 - 12) + 'px;top:2px"></div><div class="nm" style="left:' + (-cw / 2 + 10) + 'px;width:' + (cw - 20) + 'px;top:' + (D - 3) + 'px;font-size:28px;line-height:34px">' + esc(r.name) + '</div><div class="in" style="position:absolute;left:' + -cw / 2 + 'px;width:' + cw + 'px;top:' + (D + 28) + 'px;text-align:center;font-size:24px;line-height:28px;white-space:nowrap"><b class="pt"></b> <b class="ch"></b></div></div>';
        }).join('');
      },
      draw: function () { each(function (e, r) { var c = S.c[r.r - 1]; T(e, c.x, c.y); e.style.zIndex = r.m > 0 ? 4 : 3; e.querySelector('.m').textContent = r.r; count(e.querySelector('.pt'), r.p); chg(e.querySelector('.ch'), r.m); }); }
    },
    wyscig: {
      build: function () {
        var N = S.d.rank.length, M = Math.min(N, 10), h = '', j; S.lh = N > 10 ? 74 : 84;
        for (j = 0; j < M; j++) h += '<div class="lane" style="top:' + (158 + j * S.lh) + 'px"></div><div class="pt" style="left:60px;width:74px;top:' + (158 + j * S.lh) + 'px;line-height:68px;font-size:38px;color:var(--ac)">' + (j + 1) + '</div>';
        return h + S.d.rank.map(function (r) {
          return '<div class="mv" data-p="' + esc(r.name) + '" style="left:150px;top:0;width:0;height:0"><div class="trk mv"><i></i></div><div class="hd mv" style="left:0;top:-4px;width:0;height:0">' + av(r.name, 76, 'left:-76px;top:0') + '<div class="rt in mv" style="position:absolute;left:18px;top:0;line-height:76px;white-space:nowrap;font-size:32px"><b>' + esc(r.name) + '</b>&ensp;<span class="pt" style="font-weight:600"></span>&ensp;<b class="ch"></b>&ensp;<span class="sr" style="font-size:28px"></span></div><div class="nm sm mv" style="left:-122px;width:168px;top:76px;font-size:26px">' + esc(r.name) + '</div></div></div>';
        }).join('');
      },
      draw: function () {
        var M = Math.min(S.rows.length, 10), mx = 1, mn = 0; S.rows.forEach(function (r) { mx = Math.max(mx, r.p); if (r.r === M) mn = Math.max(0, r.p) * .75; });
        each(function (e, r) {
          var top = r.r < 11, x = mx > mn ? 180 + 820 * Math.max(0, (r.p - mn) / (mx - mn)) : 180, t = e.querySelector('.trk'); if (r.p <= 0) x = 120;
          T(e, 0, top ? 158 + (r.r - 1) * S.lh : 916); e.style.zIndex = r.m > 0 ? 3 : 2; t.style.opacity = top ? 1 : 0; t.querySelector('i').style.transform = 'translateX(' + (x - 1690) + 'px)'; T(e.querySelector('.hd'), top ? x : 60 + (r.r - 11) * 172, 0);
          e.querySelector('.rt').style.opacity = top ? 1 : 0; e.querySelector('.sm').style.opacity = top ? 0 : 1; count(e.querySelector('.pt'), r.p, ' pkt'); chg(e.querySelector('.ch'), r.m); e.querySelector('.sr').textContent = r.s > 1 ? '🔥 ' + r.s : '';
        });
      }
    },
    reflektory: {
      build: function () { return '<div class="sp"></div>'; },
      draw: function (prev) {
        if (prev) return;
        var R = S.rows, L = R[0], up = null, sr = null, D = [], sig, box = S.el.querySelector('.sp');
        if (!L || L.p <= 0) return;
        R.slice(1).forEach(function (r) { if (r.m > 0 && (!up || r.m > up.m)) up = r; });
        R.slice(1).forEach(function (r) { if (r !== up && r.s > 1 && (!sr || r.s > sr.s)) sr = r; });
        if (up) D.push([up.n, 'Największy awans', 'z ' + (up.r + up.m) + '. na ' + up.r + '. miejsce']);
        if (sr) D.push([sr.n, 'Najdłuższa seria', sr.s + ' ' + pl(sr.s, 'dobra odpowiedź', 'dobre odpowiedzi', 'dobrych odpowiedzi') + ' z rzędu']);
        var g = R[1] ? L.p - R[1].p : 0; D.push([L.n, 'Prowadzi', fmt(L.p) + ' pkt' + (g > 0 && R[1] ? ', przewaga ' + fmt(g) : '')]);
        sig = JSON.stringify(D); if (S.sig === sig) return; var again = !!S.sig; S.sig = sig;
        box.innerHTML = D.map(function (d, j) {
          var x = 960 + (j - (D.length - 1) / 2) * 640, z = d[1] === 'Prowadzi' ? 340 : 290;
          return '<div class="cone off" style="left:' + (x - 310) + 'px"></div><div class="pool off" style="left:' + (x - 310) + 'px"></div><div class="spot off" style="left:' + (x - 300) + 'px"><div class="nm big" style="left:0;right:0;top:0;font-size:46px;line-height:60px">' + d[1] + '</div>' + av(d[0], z, 'left:' + (300 - z / 2) + 'px;top:' + (430 - z) + 'px') + '<div class="nm" style="left:20px;right:20px;top:452px;font-size:52px;line-height:64px">' + esc(d[0]) + '</div><div class="nm" style="left:0;right:0;top:524px;font-size:32px;line-height:44px">' + d[2] + '</div></div>';
        }).join(''); shrink();
        D.forEach(function (d, j) { var f = function () { ['.cone', '.pool', '.spot'].forEach(function (q) { all(q)[j].classList.remove('off'); }); }; if (S.quiet || again || calm()) f(); else later(f, 400 + j * 1500); });
      }
    },
    podium: {
      build: function () {
        var R = S.rows = rows(), X = [960, 690, 1230], Y = [430, 330, 250], rest = R.slice(3), L = Math.ceil(rest.length / 2), h = '';
        rest.forEach(function (r, j) {
          var right = j >= L, k = right ? j - L : j, x = (right ? 1405 : 65) + (k % 3) * 158, y = 270 + Math.floor(k / 3) * 245;
          h += '<div data-p="' + esc(r.n) + '" style="left:' + x + 'px;top:' + y + 'px;width:150px;height:220px">' + av(r.n, 112, 'left:19px;top:0') + '<div class="m" style="width:44px;height:44px;font-size:24px;left:6px;top:-4px">' + r.r + '</div><div class="nm" style="left:0;width:150px;top:118px;font-size:26px;line-height:34px">' + esc(r.n) + '</div><div class="pt" style="left:0;width:150px;top:152px;font-size:24px;color:var(--muted)">' + fmt(r.p) + '</div></div>';
        });
        R.slice(0, 3).forEach(function (r, k) {
          var z = k ? 180 : 230;
          h += '<div class="mv stg" data-k="' + k + '" data-y="' + (Y[k] + 380) + '" style="left:' + (X[k] - 130) + 'px;top:' + (1080 - Y[k]) + 'px;width:260px;height:0"></div>';
        });
        S.stg = function (k) { var r = R[k], z = k ? 180 : 230; return '<div class="stp" style="height:' + (Y[k] + 20) + 'px"><div class="big" style="left:0;right:0;top:24px;text-align:center;font-size:140px;line-height:150px">' + (k + 1) + '</div><div class="pt" style="left:0;right:0;top:182px;font-size:32px">' + fmt(r.p) + ' pkt</div></div>' + av(r.n, z, 'left:' + (130 - z / 2) + 'px;top:' + (-z - 66) + 'px') + '<div class="nm" style="left:0;width:260px;top:-60px;font-size:40px;line-height:52px">' + esc(r.n) + '</div>'; };
        return h + '<div class="cfs"></div>';
      },
      draw: function () {
        var P = S.d.podium || { o: 3, z: 3 }, open = P.z - P.o, fresh = false;   // open: ile miejsc z podium jest jeszcze zakrytych
        all('.stg').forEach(function (e) { var k = +e.getAttribute('data-k'); if (k < open) { T(e, 0, +e.getAttribute('data-y')); return; } if (!e.firstChild) { e.innerHTML = S.stg(k); if (!S.quiet) { T(e, 0, +e.getAttribute('data-y')); e.offsetWidth; fresh = true; } } T(e, 0, 0); });
        shrink();
        if (open <= 0 && !S.cf) { S.cf = 1; later(function () { var r = rnd(9), h = '', i; for (i = 0; i < 70; i++) h += '<div class="cf" style="left:' + r() * 1920 + 'px;background:' + ['var(--ac)', 'var(--ac2)', 'var(--text)'][r() * 3 | 0] + ';animation-delay:' + r() * 5 + 's;animation-duration:' + (3.5 + r() * 3) + 's"></div>'; S.el.querySelector('.cfs').innerHTML = h; }, fresh ? 1200 : 100); }
      }
    }
  };

  // Scena kończy się nad paskiem prowadzenia (pasek chowa się przesunięciem, więc offsetTop się nie zmienia i scena nie skacze).
  function fit() { if (!S) return; var b = document.querySelector('.hostbar'), w = innerWidth, h = b && b.offsetTop > innerHeight / 2 ? b.offsetTop : innerHeight, s = Math.min(w / 1920, h / 1080); S.el.querySelector('.st').style.transform = 'translate(' + (w - 1920 * s) / 2 + 'px,' + (h - 1080 * s) / 2 + 'px) scale(' + s + ')'; }
  addEventListener('resize', fit);
  function light() { var m = getComputedStyle(document.body).backgroundColor.match(/[\d.]+/g) || [0, 0, 0]; return .3 * m[0] + .59 * m[1] + .11 * m[2] > 140; }
  function stop() { if (S) S.t.forEach(clearTimeout); S = null; }

  window.QWyn = {
    // Kod widoku dla etapu gry albo '' (zwykła lista).
    widok: function (st) {
      var w = st && st.widok, k = w && { ranking: w.r, 'break': w.p, final: w.k }[st.phase];
      return st && st.mode === 'live' && st.rank && st.rank.length && innerWidth >= 900 && innerWidth > innerHeight && KOD[k] || '';
    },
    // d: { i, n, game, phase, rank, podium, trank, brk, logo, img(pseudonim), qr(element) }
    show: function (app, v, d) {
      if (!document.getElementById('qwcss')) { var c = document.createElement('style'); c.id = 'qwcss'; c.textContent = CSS; document.head.appendChild(c); }
      var key = [d.game, d.i, d.phase, v, d.rank.map(function (r) { return r.name; }).sort().join('\n')].join('|'), seen = [d.game, d.i, v].join('|'), prev = d.rank.some(function (r) { return r.pr !== undefined; });
      if (S && S.key === key && S.el.isConnected) {   // ta sama scena: tylko poprawki (zdjęcia, punkty, kolejne miejsce podium)
        S.d = d; S.quiet = 0; S.rows = rows(); all('[data-av]').forEach(function (e) { var u = d.img(e.getAttribute('data-av')), i = e.querySelector('img'); if ((u || '') !== (i ? i.getAttribute('src') : '')) e.innerHTML = face(e.getAttribute('data-av')); });
        if (!S.wait) W[v].draw(false); return;
      }
      stop(); app.innerHTML = '<div class="qw still' + (light() ? ' jasna' : '') + '" data-widok="' + v + '"><div class="st"></div></div>';
      S = { key: key, el: app.firstChild, d: d, t: [], v: v, quiet: LAST === seen || calm() }; LAST = seen;
      var fin = d.phase === 'final', br = d.phase === 'break', t = br ? d.brk : fin ? 'Wyniki końcowe' : TYT[v], e = fin ? 'Koniec quizu' : (br ? 'Przerwa · po pytaniu ' : 'Ranking po pytaniu ') + (d.i + 1) + ' z ' + d.n, w = W[v];
      var ty = d.trank && d.trank.length ? '<div class="dr">Drużyny: ' + d.trank.slice(0, 6).map(function (x, k) { return '<b class="in">' + (k + 1) + '. ' + esc(x.team) + '</b> ' + fmt(x.pts); }).join(' · ') + '</div>' : d.logo ? '<img class="lg" src="' + esc(d.logo) + '" alt="">' : '';
      S.el.querySelector('.st').innerHTML = w.build() + '<div class="e">' + esc(e) + '</div><h1 class="big" style="width:' + (v === 'piramida' ? 740 : 1040) + 'px">' + esc(t) + '</h1>' + ty + (fin ? '' : '<div class="qrb"><div></div><small>dołącz</small></div>');
      if (!fin) d.qr(S.el.querySelector('.qrb div'));
      fit(); shrink(); if (document.fonts && document.fonts.ready) { var me = S; document.fonts.ready.then(function () { if (S === me) shrink(); }); }
      if (v === 'podium' || S.quiet || !prev) { S.rows = rows(); if (v === 'podium' && d.podium && d.podium.o === 0) S.quiet = 0; w.draw(false); S.el.offsetWidth; S.el.classList.remove('still'); return; }
      S.wait = 1; S.rows = rows(true); w.draw(true); S.el.offsetWidth;
      later(function () { S.wait = 0; S.el.classList.remove('still'); S.rows = rows(); w.draw(false); }, 600);
    },
    fit: fit,
    stop: stop
  };
})();
