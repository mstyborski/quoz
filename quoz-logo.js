// QUOZ: logo Q w jasnych skórkach. W Morskiej i pozostałych skórkach zostają granatowe znaki; w skórkach Jasna, Japonia,
// Brazylia (zielony kafelek, żółty romb, ogonek z błękitnym globem), Stokrotki i Maki ten sam kształt (krąg r17, grubość 8, ogonek 38→50, grubość 9 w siatce 64 px) dostaje kolory i ozdobniki skórki.
// Działa dla każdego znaku rodziny Q (QUOZ, Quiz, Impo, Głosowanie, Fiszki, Matura, Pytania, Test): granatowy kafelek i krąg
// są zastępowane wersją skórki, wnętrze modułu (maska, słupki, karty…) zostaje, tylko w kolorach skórki, a ogonek dostaje ozdobnik.
// Podmienia inline SVG na stronie i ikonę strony (favicon.svg), gdy jest znakiem rodziny Q.
(function () {
  if (window.QLogo) return;
  var S = {
   "jasna": {
    "h": "<rect x=\"1.25\" y=\"1.25\" width=\"61.5\" height=\"61.5\" rx=\"13\" fill=\"#FFFFFF\" stroke=\"#1B2A3A\" stroke-width=\"2.5\"/><circle cx=\"31\" cy=\"30\" r=\"17\" fill=\"none\" stroke=\"#1B2A3A\" stroke-width=\"8\"/>",
    "t": "<path d=\"M38 38L50 50\" stroke=\"#C2571A\" stroke-width=\"9\" stroke-linecap=\"round\"/>",
    "m": {
     "#E8742B": "#C2571A",
     "#F4F1EA": "#1B2A3A",
     "#0F2A43": "#FFFFFF"
    }
   },
   "misa": {
    "h": "<rect width=\"64\" height=\"64\" rx=\"14\" fill=\"#8C3B33\"/><circle cx=\"32\" cy=\"32\" r=\"28.5\" fill=\"none\" stroke=\"#E9C47D\" stroke-width=\"1.1\" opacity=\".7\"/><circle cx=\"31\" cy=\"30\" r=\"17\" fill=\"none\" stroke=\"#FBF3E4\" stroke-width=\"8\"/>",
    "t": "<path d=\"M38 38L50 50\" stroke=\"#E9C47D\" stroke-width=\"9\" stroke-linecap=\"round\"/>",
    "m": {
     "#E8742B": "#E9C47D",
     "#F4F1EA": "#FBF3E4",
     "#0F2A43": "#8C3B33"
    }
   },
   "japonia": {
    "h": "<rect width=\"64\" height=\"64\" rx=\"12\" fill=\"#B5525F\"/><rect x=\"4\" y=\"4\" width=\"56\" height=\"56\" rx=\"9\" fill=\"none\" stroke=\"#FFF8F4\" stroke-width=\"1.1\" opacity=\".7\"/><path d=\"M20.5 43.4A17 17 0 1 1 41.5 43.4\" fill=\"none\" stroke=\"#FFF8F4\" stroke-width=\"8\" stroke-linecap=\"round\"/><path d=\"M39.0 45.0A17 17 0 0 1 22.5 44.7\" fill=\"none\" stroke=\"#FFF8F4\" stroke-width=\"2.6\" stroke-linecap=\"round\" opacity=\".85\"/>",
    "t": "<path d=\"M38 38L50 50\" stroke=\"#FFF8F4\" stroke-width=\"9\" stroke-linecap=\"round\"/>",
    "m": {
     "#E8742B": "#3B3236",
     "#F4F1EA": "#FFF8F4",
     "#0F2A43": "#FFF8F4"
    }
   },
   "brazylia": {
    "h": "<rect width=\"64\" height=\"64\" rx=\"13\" fill=\"#00843D\"/><path d=\"M32 5.5L58.5 32L32 58.5L5.5 32Z\" fill=\"none\" stroke=\"#FFDF00\" stroke-width=\"2\" stroke-linejoin=\"round\" opacity=\".95\"/><circle cx=\"31\" cy=\"30\" r=\"17\" fill=\"none\" stroke=\"#FFFFFF\" stroke-width=\"8\"/>",
    "t": "<path d=\"M38 38L50 50\" stroke=\"#FFDF00\" stroke-width=\"9\" stroke-linecap=\"round\"/><circle cx=\"50.5\" cy=\"50.5\" r=\"4.6\" fill=\"#002776\" stroke=\"#FFFFFF\" stroke-width=\"1.1\"/><path d=\"M46.4 49.6q4.1 -1.3 8.2 0.9\" fill=\"none\" stroke=\"#FFFFFF\" stroke-width=\"1\"/>",
    "m": {
     "#E8742B": "#FFDF00",
     "#F4F1EA": "#FFFFFF",
     "#0F2A43": "#00843D"
    }
   },
   "stokrotki": {
    "h": "<g transform=\"rotate(-5 32 32)\"><rect x=\"3\" y=\"3\" width=\"58\" height=\"58\" rx=\"13\" fill=\"#24468F\" stroke=\"#FFFFFF\" stroke-width=\"3.5\"/></g><circle cx=\"31\" cy=\"30\" r=\"17\" fill=\"none\" stroke=\"#FFFDF8\" stroke-width=\"8\"/>",
    "t": "<path d=\"M38 38L50 50\" stroke=\"#F1C232\" stroke-width=\"9\" stroke-linecap=\"round\"/><g transform=\"translate(50 50) scale(.215)\"><g fill=\"#fff\" stroke=\"#3b4256\" stroke-width=\"3.6\" stroke-linejoin=\"round\"><path d=\"M0 0C-6.7 -11.7 -5 -33.2 0.3 -39.1C6.3 -31.3 5.5 -13.7 0 0Z\" transform=\"rotate(3.4)\"/><path d=\"M0 0C-8.7 -9.2 -8.8 -26.2 -3.5 -30.8C5.4 -24.6 7.2 -10.8 0 0Z\" transform=\"rotate(35)\"/><path d=\"M0 0C-6.7 -9.3 -5.6 -26.3 -0.6 -31C5.7 -24.8 5.6 -10.8 0 0Z\" transform=\"rotate(63.9)\"/><path d=\"M0 0C-7.4 -9.5 -5.2 -27 1 -31.7C7.4 -25.4 6.1 -11.1 0 0Z\" transform=\"rotate(98.7)\"/><path d=\"M0 0C-8.1 -11.4 -3.8 -32.4 4.4 -38.1C10.6 -30.5 6.7 -13.3 0 0Z\" transform=\"rotate(128.5)\"/><path d=\"M0 0C-7.7 -12.6 -8.1 -35.7 -3.7 -42C4.4 -33.6 6.3 -14.7 0 0Z\" transform=\"rotate(140)\"/><path d=\"M0 0C-10.1 -10.3 -9.4 -29.2 -2.7 -34.3C7.3 -27.5 8.3 -12 0 0Z\" transform=\"rotate(169)\"/><path d=\"M0 0C-8 -11.7 -6 -33.1 0.5 -38.9C7.7 -31.2 6.6 -13.6 0 0Z\" transform=\"rotate(205)\"/><path d=\"M0 0C-7.3 -9.3 -4.9 -26.2 1.4 -30.8C7.6 -24.7 6 -10.8 0 0Z\" transform=\"rotate(223.4)\"/><path d=\"M0 0C-9 -10.3 -7.3 -29.2 -0.4 -34.4C8 -27.5 7.5 -12 0 0Z\" transform=\"rotate(257.6)\"/><path d=\"M0 0C-9.5 -12.3 -8.9 -35 -2.6 -41.1C6.9 -32.9 7.9 -14.4 0 0Z\" transform=\"rotate(283)\"/><path d=\"M0 0C-10.4 -11.2 -6.9 -31.7 2.1 -37.4C11 -29.9 8.6 -13.1 0 0Z\" transform=\"rotate(315.7)\"/><path d=\"M0 0C-6.9 -13.1 -5.9 -37.2 -0.9 -43.7C5.6 -35 5.7 -15.3 0 0Z\" transform=\"rotate(338.2)\"/></g><path d=\"M11.2 2.5Q10.2 6.3 6.5 7.4Q2.8 8.5 -0.9 8.5Q-4.7 8.5 -6.8 5.3Q-8.8 2.2 -8.8 -1.4Q-8.7 -4.9 -6.4 -7.6Q-4.1 -10.2 -0.4 -11.9Q3.2 -13.5 6.1 -10.8Q9 -8.1 10.6 -4.7Q12.2 -1.4 11.2 2.5Z\" fill=\"#f1c232\" stroke=\"#c98f0c\" stroke-width=\"3.6\"/><g fill=\"#c98f0c\"><circle cx=\"0.9\" cy=\"-6.9\" r=\"1.4\"/><circle cx=\"4.2\" cy=\"-0.5\" r=\"1.5\"/><circle cx=\"-1.2\" cy=\"1\" r=\"1.3\"/><circle cx=\"2\" cy=\"-1.9\" r=\"1.5\"/><circle cx=\"6.4\" cy=\"-1.7\" r=\"1.4\"/><circle cx=\"-4.2\" cy=\"1\" r=\"1.4\"/><circle cx=\"6.9\" cy=\"2.5\" r=\"1.1\"/></g></g>",
    "m": {
     "#E8742B": "#F1C232",
     "#F4F1EA": "#FFFDF8",
     "#0F2A43": "#24468F"
    }
   },
   "maki": {
    "h": "<g transform=\"rotate(4 32 32)\"><rect x=\"3\" y=\"3\" width=\"58\" height=\"58\" rx=\"13\" fill=\"#A8321F\" stroke=\"#FFFFFF\" stroke-width=\"3.5\"/></g><circle cx=\"31\" cy=\"30\" r=\"17\" fill=\"none\" stroke=\"#FFFDF8\" stroke-width=\"8\"/>",
    "t": "<path d=\"M38 38L50 50\" stroke=\"#8FC163\" stroke-width=\"9\" stroke-linecap=\"round\"/><ellipse cx=\"50.5\" cy=\"50.5\" rx=\"3.6\" ry=\"4.6\" fill=\"#2A1C18\" stroke=\"#FFFDF8\" stroke-width=\"1.1\" transform=\"rotate(-45 50.5 50.5)\"/>",
    "m": {
     "#E8742B": "#2A1C18",
     "#F4F1EA": "#FFFDF8",
     "#0F2A43": "#FFFDF8"
    }
   }
  };
  var RE = /^<rect width="64" height="64" rx="14" fill="#0F2A43"(?:\/>|><\/rect>)<circle cx="31" cy="30" r="17" fill="none" stroke="#F4F1EA" stroke-width="8"(?:\/>|><\/circle>)([\s\S]*?)<path d="M38 38 L50 50" stroke="#E8742B" stroke-width="9" stroke-linecap="round"(?:\/>|><\/path>)$/;
  function skin() { var h = document.documentElement, k = h.getAttribute('data-qskin'); if (!k) { var th = h.getAttribute('data-theme'); if (th === 'japonia' || th === 'brazylia' || th === 'misa') k = th; } return S[k] ? k : ''; }
  // wnętrze znaku (bez kafelka, kręgu i ogonka) albo null, gdy to nie znak rodziny Q
  function glyph(inner) { var m = RE.exec(String(inner).trim()); return m ? m[1] : null; }
  function make(k, g) {
    var s = S[k], m = s.m;
    return s.h + g.replace(/#(E8742B|F4F1EA|0F2A43)/gi, function (c) { return m[c.toUpperCase()] || c; }) + s.t;
  }
  function svgs() {
    var k = skin();
    Array.prototype.forEach.call(document.querySelectorAll('svg[viewBox="0 0 64 64"]'), function (e) {
      if (!e.hasAttribute('data-qlogo')) { var g = glyph(e.innerHTML); if (g === null) return; e.setAttribute('data-qlogo', ''); e.qOrig = e.innerHTML; e.qG = g; }
      if (e.getAttribute('data-qlogo') !== k) { e.innerHTML = k ? make(k, e.qG) : e.qOrig; e.setAttribute('data-qlogo', k); }
    });
  }
  var ico = null, icoOrig = '', icoG = null, icoReq = false;
  function fav() {
    if (!ico) { ico = document.querySelector('link[rel="icon"][href$="favicon.svg"]'); if (!ico) return; icoOrig = ico.getAttribute('href'); }
    if (icoG === null) {
      if (icoReq || !skin()) return; icoReq = true;
      fetch(icoOrig).then(function (r) { return r.text(); }).then(function (t) {
        var m = /<svg[^>]*>([\s\S]*)<\/svg>/.exec(t), g = m ? glyph(m[1]) : null; if (g !== null) { icoG = g; fav(); }
      }).catch(function () {});
      return;
    }
    var k = skin(), h = k ? 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">' + make(k, icoG) + '</svg>') : icoOrig;
    if (ico.getAttribute('href') !== h) { ico.setAttribute('href', h); var png = document.querySelector('link[rel="icon"][type="image/png"]'); if (png) png.disabled = !!k; }
  }
  var t = 0;
  function sync() { svgs(); fav(); }
  window.QLogo = { sync: sync, make: make, glyph: glyph, skins: Object.keys(S) };
  function start() {
    var st = document.createElement('style'); st.textContent = 'svg[data-qlogo]:not([data-qlogo=""]){box-shadow:none!important;border-radius:0!important;overflow:visible}'; document.head.appendChild(st);
    sync();
    new MutationObserver(sync).observe(document.documentElement, { attributes: true, attributeFilter: ['data-qskin', 'data-theme'] });
    new MutationObserver(function () { clearTimeout(t); t = setTimeout(svgs, 50); }).observe(document.body, { childList: true, subtree: true });
  }
  if (typeof document !== 'undefined' && document.documentElement) { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start(); }
})();
