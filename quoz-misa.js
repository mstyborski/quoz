// QUOZ: skórka „Misa tybetańska”: ciepłe kolory piasku i mosiądzu, Himalaje o zmierzchu, misa na poduszce,
// z której powoli rozchodzą się kręgi dźwięku, i sznur kolorowych chorągiewek. Skórka ma pomagać stresującym się
// uczniom: QMisa.breathe() otwiera „Minutę oddechu” (wdech 4 s, wydech 6 s, sześć oddechów) z cichym dźwiękiem misy.
// Tę samą Minutę oddechu mają skórki „Alhambra” (kropla spadająca na taflę na początku każdego wdechu, zieleń zellige)
// i „Japonia” (rin, świątynna czarka, na początku i na końcu); kolory i dźwięk dobiera profil PROF według skórki strony.
// Działa sama: pojawia się, gdy strona ma skórkę misa (QUOZ: html[data-qskin=misa], Q Matura: html[data-theme=misa]),
// i znika po zmianie skórki. Spokojny tryb zatrzymuje ruch. Paletę ustawia CSS modułu; ten plik dodaje grafikę.
(function () {
  if (window.QMisa) return;
  var MAROON = '#8c3b33', BRASS = '#c9973e', BRASS2 = '#9a6a2c', CREAM = '#fbf3e4';
  function on() {
    var h = document.documentElement;
    return h.getAttribute('data-qskin') === 'misa' || h.getAttribute('data-theme') === 'misa';
  }
  function calm() {
    var h = document.documentElement, b = document.body;
    if (h.classList.contains('q-calm') || (b && b.classList.contains('calm'))) return true;
    try { if ((JSON.parse(localStorage.getItem('quoz_profil') || '{}') || {}).calm === true && h.hasAttribute('data-qskin')) return true; } catch (e) {}
    return !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  }
  // misa: obręcz (elipsa), korpus z mosiężnym połyskiem, grawerowane pasy
  function bowl(cx, rim, w, d) {
    var x0 = cx - w / 2, x1 = cx + w / 2, ry = w * .13;
    return '<g>' +
      '<path d="M' + x0 + ' ' + rim + 'C' + (x0 + 4) + ' ' + (rim + d * .9) + ' ' + (cx - w * .26) + ' ' + (rim + d) + ' ' + cx + ' ' + (rim + d) + 'C' + (cx + w * .26) + ' ' + (rim + d) + ' ' + (x1 - 4) + ' ' + (rim + d * .9) + ' ' + x1 + ' ' + rim + 'Z" fill="url(#qm-brass)"/>' +
      '<path d="M' + (x0 + 6) + ' ' + (rim + d * .3) + 'Q' + cx + ' ' + (rim + d * .46) + ' ' + (x1 - 6) + ' ' + (rim + d * .3) + '" fill="none" stroke="#7d5424" stroke-width="1.4" opacity=".55"/>' +
      '<path d="M' + (x0 + 10) + ' ' + (rim + d * .4) + 'Q' + cx + ' ' + (rim + d * .56) + ' ' + (x1 - 10) + ' ' + (rim + d * .4) + '" fill="none" stroke="#f3d79a" stroke-width="1" opacity=".55"/>' +
      '<path d="M' + (x0 + 18) + ' ' + (rim + d * .15) + 'Q' + (x0 + 26) + ' ' + (rim + d * .75) + ' ' + (cx - w * .12) + ' ' + (rim + d * .9) + '" fill="none" stroke="#fbe6b4" stroke-width="5" stroke-linecap="round" opacity=".35"/>' +
      '<ellipse cx="' + cx + '" cy="' + rim + '" rx="' + (w / 2) + '" ry="' + ry + '" fill="#e7bf73"/>' +
      '<ellipse cx="' + cx + '" cy="' + (rim + 1.5) + '" rx="' + (w / 2 - 5) + '" ry="' + (ry - 3) + '" fill="#6e4a22"/>' +
      '<ellipse cx="' + cx + '" cy="' + (rim + 4) + '" rx="' + (w / 2 - 14) + '" ry="' + (ry - 7) + '" fill="#8a5e2c" opacity=".7"/>' +
      '</g>';
  }
  function scene() {
    var s = '<svg viewBox="0 0 400 330" xmlns="http://www.w3.org/2000/svg"><defs>' +
      '<radialGradient id="qm-sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#f7d08a" stop-opacity=".95"/><stop offset=".55" stop-color="#f2b56b" stop-opacity=".45"/><stop offset="1" stop-color="#f2b56b" stop-opacity="0"/></radialGradient>' +
      '<linearGradient id="qm-far" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fb0c9"/><stop offset="1" stop-color="#d6dce6" stop-opacity=".9"/></linearGradient>' +
      '<linearGradient id="qm-near" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f7f9e"/><stop offset="1" stop-color="#aeb8cb"/></linearGradient>' +
      '<linearGradient id="qm-brass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e9c47d"/><stop offset=".55" stop-color="' + BRASS + '"/><stop offset="1" stop-color="' + BRASS2 + '"/></linearGradient>' +
      '<linearGradient id="qm-mist" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".4" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>' +
      '</defs>';
    s += '<circle cx="268" cy="132" r="92" fill="url(#qm-sun)"/>';
    // daleki łańcuch gór i bliższy szczyt ze śniegiem
    s += '<path d="M40 330L118 196L146 214L188 150L214 172L246 126L282 176L304 160L360 230L400 250V330Z" fill="url(#qm-far)"/>';
    s += '<path d="M188 150L200 162L192 170L206 168L214 172L208 160ZM246 126L262 148L254 154L268 156L276 168L282 176L270 150Z" fill="' + CREAM + '" opacity=".95"/>';
    s += '<path d="M96 330L196 206L222 224L262 176L300 214L330 198L400 262V330Z" fill="url(#qm-near)"/>';
    s += '<path d="M262 176L278 196L270 200L284 204L290 206L300 214L284 192Z" fill="' + CREAM + '"/>';
    s += '<rect x="120" y="232" width="200" height="8" rx="4" fill="url(#qm-mist)" opacity=".8"/><rect x="200" y="214" width="150" height="6" rx="3" fill="url(#qm-mist)" opacity=".7"/>';
    s += '<path d="M0 330Q90 270 190 288T400 280V330Z" fill="#e9dcc6"/>';
    // kręgi dźwięku nad misą
    s += '<g class="qm-rings" fill="none" stroke="' + BRASS2 + '" stroke-width="1.6"><ellipse cx="254" cy="262" rx="62" ry="13"/><ellipse cx="254" cy="262" rx="62" ry="13"/><ellipse cx="254" cy="262" rx="62" ry="13"/></g>';
    // poduszka, misa, pałeczka
    s += '<ellipse cx="254" cy="306" rx="86" ry="17" fill="' + MAROON + '"/><ellipse cx="254" cy="301" rx="80" ry="13" fill="#a5473e"/><path d="M178 302Q254 318 330 302" fill="none" stroke="#e3b23c" stroke-width="1.6" opacity=".8"/>';
    s += bowl(254, 262, 132, 38);
    s += '<g transform="rotate(-24 344 284)"><rect x="338" y="226" width="11" height="72" rx="5.5" fill="#8a5a35"/><rect x="338" y="226" width="11" height="20" rx="5.5" fill="#5e3b2a"/><rect x="340" y="250" width="2" height="44" rx="1" fill="#b07a4c" opacity=".7"/></g>';
    return s + '</svg>';
  }
  // sznur chorągiewek: błękit, biel, czerwień, zieleń, żółć
  function flags() {
    var C = ['#3a6ea5', '#f7f3ea', '#b8433a', '#3f8a5a', '#e3b23c'], s = '<svg viewBox="0 0 520 70" xmlns="http://www.w3.org/2000/svg">';
    s += '<path d="M-4 8Q260 64 524 12" fill="none" stroke="#8a6a4a" stroke-width="1.4"/>';
    for (var i = 0; i < 15; i++) {
      var t = (i + .5) / 15, x = -4 + 528 * t, y = (1 - t) * (1 - t) * 8 + 2 * (1 - t) * t * 64 + t * t * 12;
      s += '<g class="qm-flag" style="--i:' + i + '"><path d="M' + (x - 11).toFixed(1) + ' ' + y.toFixed(1) + 'h22v19q-11 3 -22 0Z" fill="' + C[i % 5] + '"' + (i % 5 === 1 ? ' stroke="#d9cdb8" stroke-width=".8"' : '') + ' opacity=".92"/></g>';
    }
    return s + '</svg>';
  }
  var RIPPLE = 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120"><g fill="none" stroke="#8c3b33" stroke-opacity=".05" stroke-width="1"><circle cx="60" cy="60" r="14"/><circle cx="60" cy="60" r="28"/><circle cx="60" cy="60" r="42"/><circle cx="0" cy="0" r="14"/><circle cx="120" cy="0" r="14"/><circle cx="0" cy="120" r="14"/><circle cx="120" cy="120" r="14"/></g></svg>');
  var CSS = [
    '.qm-scene,.qm-flags{position:fixed;pointer-events:none;z-index:-1}',
    '.qm-scene{right:0;bottom:var(--qm-off,0px);width:clamp(210px,30vw,430px);aspect-ratio:400/330;opacity:.96}',
    '.qm-flags{left:0;top:var(--qm-top,0px);width:clamp(220px,42vw,560px);aspect-ratio:520/70;opacity:.85}',
    '.qm-scene svg,.qm-flags svg{display:block;width:100%;height:100%;overflow:visible}',
    '@media (max-width:640px){.qm-flags{opacity:.6}.qm-scene{opacity:.92}}',
    '.qm-rings ellipse{transform-box:fill-box;transform-origin:center;opacity:0;animation:qmring 9s ease-out infinite}',
    '.qm-rings ellipse:nth-child(2){animation-delay:3s}.qm-rings ellipse:nth-child(3){animation-delay:6s}',
    '@keyframes qmring{0%{transform:scale(1);opacity:.55}100%{transform:scale(2.3,2.9);opacity:0}}',
    '.qm-flag{transform-box:fill-box;transform-origin:50% 0;animation:qmsway 6s ease-in-out calc(var(--i) * -.45s) infinite}',
    '@keyframes qmsway{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}',
    'html.qm-calm .qm-rings ellipse{animation:none;opacity:.25}html.qm-calm .qm-rings ellipse:nth-child(n+2){display:none}html.qm-calm .qm-flag{animation:none}',
    'html:is([data-qskin=misa],[data-theme=misa]) body{background-image:url("' + RIPPLE + '");background-size:120px 120px}',
    '@media print{.qm-scene,.qm-flags,.qm-br{display:none}}',
    // Minuta oddechu
    '.qm-br{position:fixed;inset:0;z-index:200;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(47,42,38,.55)}',
    '.qm-br .bx{background:#fffbf4;color:#2f2a26;border-radius:22px;max-width:400px;width:100%;padding:20px 18px 16px;text-align:center;box-shadow:0 12px 40px rgba(60,40,20,.3)}',
    '.qm-br h2{margin:0 0 6px;font-size:1.25em}.qm-br p{margin:6px 0;color:#6e645b;font-size:.95em;line-height:1.45}',
    '.qm-br .st{position:relative;width:220px;height:220px;margin:10px auto 6px}',
    '.qm-br .ci{position:absolute;inset:0;border-radius:50%;background:var(--qc);transform:scale(.55);will-change:transform;box-shadow:0 0 0 10px var(--qh),0 0 0 22px var(--qh2)}',
    // cała minuta to jedna animacja samego przekształcenia: prowadzi ją układ graficzny, więc praca strony jej nie zatrzymuje
    '.qm-br.ru .ci{animation:qmodd 10s 6}.qm-br.ru .pg i{animation:qmpg 60s linear forwards}',
    '@keyframes qmodd{0%{transform:scale(.55);animation-timing-function:ease-in-out}40%{transform:scale(1);animation-timing-function:ease-in-out}100%{transform:scale(.55)}}',
    '@keyframes qmpg{from{transform:scaleX(0)}to{transform:scaleX(1)}}',
    '.qm-br .lb{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:700;font-size:1.3em;color:var(--qt)}',
    '.qm-br .lb small{font-weight:400;font-size:.62em;margin-top:2px}',
    '.qm-br .pg{height:6px;border-radius:3px;background:#efe5d6;overflow:hidden;margin:8px 0 2px}.qm-br .pg i{display:block;height:100%;transform:scaleX(0);transform-origin:0 50%;will-change:transform;background:var(--qa)}',
    '.qm-br .rw{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:12px}',
    '.qm-br button{font:inherit;min-height:44px;border-radius:999px;padding:10px 18px;cursor:pointer;border:1.5px solid var(--qa);background:#fff;color:var(--qa)}',
    '.qm-br button.pr{background:var(--qa);color:#fff}',
    '.qm-br input{accent-color:var(--qa);width:20px;height:20px}.qm-br label{display:flex;gap:8px;align-items:center;justify-content:center;font-size:.9em;color:#6e645b;margin-top:8px}'
  ].join('\n');

  // dźwięk misy: kilka niesharmonicznych tonów z długim wygasaniem i lekkim dudnieniem (Web Audio, tylko po dotknięciu)
  // iOS Safari: kontekst po zablokowaniu ekranu, rozmowie lub powrocie do aplikacji z ekranu głównego bywa w stanie
  // „interrupted” albo „suspended” i sam nie wraca. Przy dotknięciu wznawiamy go, a gdy nie działa, tworzymy nowy;
  // krótki cichy bufor odtworzony w geście odblokowuje wyjście dźwięku.
  var AC = null;
  function res(a) { try { var p = a.resume(); if (p && p.then) { p.catch(function () {}); return p; } } catch (e) {} return null; }
  function ctx(gest) {
    var C = window.AudioContext || window.webkitAudioContext; if (!C) return null;
    if (AC && (AC.state === 'closed' || (gest && AC.state !== 'running'))) { try { AC.close(); } catch (e) {} AC = null; }
    if (!AC) AC = new C();
    if (AC.state !== 'running') res(AC);
    if (gest) try { var s = AC.createBufferSource(); s.buffer = AC.createBuffer(1, 1, 22050); s.connect(AC.destination); s.start(0); } catch (e) {}
    return AC;
  }
  // wspólny łagodny pogłos (kropla i rin): szum o wykładniczo gasnącej obwiedni jako odpowiedź impulsowa
  function bus() {
    if (AC.qBus) return AC.qBus;
    var b = AC.createGain(), hp = AC.createBiquadFilter(), lp = AC.createBiquadFilter(), cv = AC.createConvolver(), wet = AC.createGain();
    hp.type = 'highpass'; hp.frequency.value = 180; lp.type = 'lowpass'; lp.frequency.value = 5200;
    var sr = AC.sampleRate, n = Math.round(sr * 2.6), ir = AC.createBuffer(2, n, sr);
    for (var ch = 0; ch < 2; ch++) { var d = ir.getChannelData(ch), v = 0; for (var i = 0; i < n; i++) { v = .82 * v + .18 * (Math.random() * 2 - 1); d[i] = v * Math.exp(-i / (sr * .55)); } }
    cv.buffer = ir; wet.gain.value = .9;
    b.connect(hp); hp.connect(lp); lp.connect(AC.destination); lp.connect(cv); cv.connect(wet); wet.connect(AC.destination);
    return (AC.qBus = b);
  }
  // kropla spadająca na taflę: krótki ton, którego wysokość szybko rośnie (rezonans pęcherzyka powietrza)
  function drop(vol) {
    var t = AC.currentTime + .03, o = AC.createOscillator(), g = AC.createGain(), tau = .03;
    o.type = 'sine'; o.frequency.setValueAtTime(900, t); o.frequency.exponentialRampToValueAtTime(900 * 1.65, t + tau * 3);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + .003); g.gain.setTargetAtTime(0, t + .003, tau);
    o.connect(g); g.connect(bus()); o.start(t); o.stop(t + tau * 10 + .05);
  }
  // rin: czysty ton czarki z kilkoma wyższymi tonami; pary lekko rozstrojone dają falowanie
  function rin(vol) {
    var t = AC.currentTime + .03, out = AC.createGain(); out.gain.value = vol; out.connect(bus());
    [[1, 1, 9], [2.71, .42, 5], [5.18, .16, 2.4], [8.4, .05, 1.1]].forEach(function (p) {
      [0, 1.3].forEach(function (db) {
        var o = AC.createOscillator(), g = AC.createGain();
        o.type = 'sine'; o.frequency.value = 740 * p[0] + db;
        g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(p[1] / 2, t + .004); g.gain.setTargetAtTime(0, t + .004, p[2] / 4);
        o.connect(g); g.connect(out); o.start(t); o.stop(t + p[2] * 1.6 + .1);
      });
    });
  }
  function play(vol, kind) {
    if (kind === 'kropla') { try { drop(vol || .16); } catch (e) {} return; }
    if (kind === 'rin') { try { rin(vol || .16); } catch (e) {} return; }
    try {
      var t = AC.currentTime + .03, out = AC.createGain(); out.gain.value = vol || .14; out.connect(AC.destination);
      [[1, 1, 7], [2.76, .45, 5], [5.4, .18, 3.2], [8.9, .07, 2]].forEach(function (p) {
        [-.6, .6].forEach(function (det) {
          var o = AC.createOscillator(), g = AC.createGain();
          o.type = 'sine'; o.frequency.value = 196 * p[0] + det * p[0];
          g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(p[1] / 2, t + .02); g.gain.exponentialRampToValueAtTime(.0001, t + p[2]);
          o.connect(g); g.connect(out); o.start(t); o.stop(t + p[2] + .1);
        });
      });
    } catch (e) {}
  }
  // gest: true, gdy wywołanie pochodzi bezpośrednio z dotknięcia (wtedy wolno utworzyć kontekst od nowa)
  function ring(vol, gest, kind) {
    try {
      if (!ctx(gest)) return;
      if (AC.state === 'running') return play(vol, kind);
      var a = AC, done = false;
      var go = function () { if (!done && a === AC && a.state === 'running') { done = true; play(vol, kind); } };
      var pr = res(a); if (pr) pr.then(go, function () {});
      setTimeout(go, 150); setTimeout(go, 500);
    } catch (e) {}
  }
  // każde dotknięcie przywraca uśpiony kontekst, żeby dźwięk na końcu „Minuty oddechu” (bez gestu) też zabrzmiał
  document.addEventListener('click', function () { if (AC && AC.state !== 'running' && AC.state !== 'closed') res(AC); }, true);
  // profile „Minuty oddechu”: kolory koła i przycisków, dźwięk i chwila, w której brzmi (start, wdech, koniec)
  var PROF = {
    misa: { k: 'quoz_misa_dzwiek', snd: 'misa', at: { start: .14, end: .12 }, lab: 'Dźwięk misy na początku i na końcu', ring: 'kręgiem',
      css: '--qa:#8c3b33;--qt:#3d2a14;--qc:radial-gradient(circle at 40% 35%,#f3d79a,#c9973e 60%,#9a6a2c);--qh:rgba(201,151,62,.15);--qh2:rgba(201,151,62,.08)' },
    alhambra: { k: 'quoz_alhambra_dzwiek', snd: 'kropla', at: { inhale: .16 }, lab: 'Dźwięk kropli na początku wdechu', ring: 'kręgiem na wodzie',
      css: '--qa:#2e6b65;--qt:#14302d;--qc:radial-gradient(circle at 40% 35%,#e9f2ee,#8fc3b6 55%,#2e6b65);--qh:rgba(46,107,101,.14);--qh2:rgba(195,154,79,.12)' },
    japonia: { k: 'quoz_japonia_dzwiek', snd: 'rin', at: { start: .16, end: .14 }, lab: 'Dźwięk rin na początku i na końcu', ring: 'kręgiem',
      css: '--qa:#a9485a;--qt:#4a2430;--qc:radial-gradient(circle at 40% 35%,#fdeef0,#eba3ae 58%,#b5627a);--qh:rgba(181,98,122,.14);--qh2:rgba(181,98,122,.07)' }
  };
  function prof() { var h = document.documentElement, k = h.getAttribute('data-qskin') || h.getAttribute('data-theme'); return PROF[k] || PROF.misa; }
  var SKEY = PROF.misa.k;
  function soundOn() { try { return localStorage.getItem(SKEY) !== '0'; } catch (e) { return true; } }

  var brEl = null, brT = 0;
  // w czasie oddechu ozdoby w tle (płatki, śnieg, chorągiewki) stoją; osobny arkusz stylu, bo zmiana klasy strony
  // uruchamia obserwatory skórek, a te zamykają okno
  function tlo(stop) {
    var st = document.getElementById('qm-stop');
    if (!stop) { if (st) st.remove(); return; }
    if (st) return;
    st = document.createElement('style'); st.id = 'qm-stop';
    st.textContent = 'body>:not(.qm-br),body>:not(.qm-br) *{animation-play-state:paused!important}';
    document.head.appendChild(st);
  }
  function closeBr() { clearTimeout(brT); if (brEl) { brEl.remove(); brEl = null; } tlo(false); document.removeEventListener('keydown', esc); }
  function esc(e) { if (e.key === 'Escape') closeBr(); }
  function breathe() {
    closeBr(); style();
    var IN = 4000, ALL = 10000, N = 6, still = calm(), P = prof();
    SKEY = P.k;
    var snd = function (when, gest) { if (cb.checked && P.at[when]) ring(P.at[when], gest, P.snd); };
    brEl = document.createElement('div'); brEl.className = 'qm-br'; brEl.style.cssText = P.css;
    brEl.innerHTML = '<div class="bx" role="dialog" aria-modal="true" aria-labelledby="qm-bt"><h2 id="qm-bt">Minuta oddechu</h2>' +
      '<p>Wolniejszy wydech pomaga ciału się uspokoić. Oddychaj razem z ' + P.ring + ': wdech przez 4 sekundy, wydech przez 6. Sześć oddechów trwa około minuty.</p>' +
      '<div class="st"><div class="ci"></div><div class="lb" aria-live="polite"><span>Gotowe?</span><small></small></div></div><div class="pg"><i></i></div>' +
      '<label><input type="checkbox" ' + (soundOn() ? 'checked' : '') + '> ' + P.lab + '</label>' +
      '<div class="rw"><button class="pr" data-a="go">Zaczynam</button><button data-a="x">Zamknij</button></div></div>';
    document.body.appendChild(brEl);
    var ci = brEl.querySelector('.ci'), lb = brEl.querySelector('.lb span'), sm = brEl.querySelector('.lb small'), pg = brEl.querySelector('.pg i'), cb = brEl.querySelector('input'), go = brEl.querySelector('[data-a=go]');
    cb.onchange = function () { try { localStorage.setItem(SKEY, cb.checked ? '1' : '0'); } catch (e) {} };
    brEl.querySelector('[data-a=x]').onclick = closeBr;
    brEl.onclick = function (e) { if (e.target === brEl) closeBr(); };
    document.addEventListener('keydown', esc);
    go.focus();
    // napisy i dźwięk idą za zegarem animacji, więc nie rozchodzą się z kołem; tekst zmieniamy w istniejącym węźle,
    // żeby nie budzić obserwatorów strony (napisy japońskie, logo)
    var an = null, t0 = 0, last = -1;
    function txt(el, v) { if (el.firstChild) el.firstChild.data = v; else el.textContent = v; }
    function tick() {
      if (!brEl) return;
      var t = an && an.currentTime != null ? +an.currentTime : performance.now() - t0;
      if (t >= N * ALL - 5) {
        snd('end');
        brEl.classList.remove('ru'); pg.style.transform = 'scaleX(1)'; ci.style.opacity = '';
        tlo(false);
        txt(lb, 'Gotowe'); txt(sm, 'Możesz zacząć od jednego zadania.');
        go.textContent = 'Jeszcze raz'; go.hidden = false; return;
      }
      var i = Math.floor(t / ALL), u = t - i * ALL, inhale = u < IN, k = i * 2 + (inhale ? 0 : 1);
      if (k !== last) {
        last = k;
        if (inhale && u < 600) snd('inhale');   // po powrocie z innej aplikacji w środku wdechu bez spóźnionego dźwięku
        txt(lb, inhale ? 'Wdech' : 'Wydech'); txt(sm, 'oddech ' + (i + 1) + ' z ' + N);
        if (still) { ci.style.opacity = inhale ? '1' : '.7'; pg.style.transform = 'scaleX(' + ((k + 1) / (N * 2)).toFixed(3) + ')'; }
      }
      brT = setTimeout(tick, Math.max(16, (inhale ? IN : ALL) - u + 4));
    }
    go.onclick = function () {
      go.hidden = true; pg.style.transform = '';
      tlo(true);
      snd('start', true);
      // pogłos kropli liczymy tutaj, przed pierwszym wdechem
      if (P.at.inhale && cb.checked && ctx(true)) try { bus(); } catch (e) {}
      brT = setTimeout(function () {
        if (!still) { brEl.classList.add('ru'); an = ci.getAnimations ? ci.getAnimations()[0] || null : null; }
        t0 = performance.now(); last = -1; tick();
      }, 600);
    };
  }

  function style() { if (!document.getElementById('qm-css')) { var st = document.createElement('style'); st.id = 'qm-css'; st.textContent = CSS; document.head.appendChild(st); } }
  var els = null;
  function build() {
    if (els || !document.body) return;
    style();
    var sc = document.createElement('div'); sc.className = 'qm-scene'; sc.innerHTML = scene();
    var fl = document.createElement('div'); fl.className = 'qm-flags'; fl.innerHTML = flags();
    els = [fl, sc];
    els.forEach(function (e) { e.setAttribute('aria-hidden', 'true'); document.body.appendChild(e); });
    offset();
  }
  function remove() { if (els) els.forEach(function (e) { e.remove(); }); els = null; }
  // dolne paski i górny pasek nawigacji: scena stoi nad dolnym paskiem, chorągiewki pod górnym
  function offset() {
    var off = 0, top = 0;
    ['.qn-bar', '.hostbar', '.hbar', '#tabbar'].forEach(function (q) {
      var e = document.querySelector(q); if (!e) return;
      var cs = getComputedStyle(e); if (cs.position !== 'fixed' || cs.display === 'none') return;
      var r = e.getBoundingClientRect(); if (r.height && r.top < innerHeight && r.bottom >= innerHeight - 2) off = Math.max(off, r.height);
    });
    ['nav', '.qn-top', 'header'].forEach(function (q) {
      var e = document.querySelector(q); if (!e) return;
      var cs = getComputedStyle(e); if ((cs.position !== 'fixed' && cs.position !== 'sticky') || cs.display === 'none') return;
      var r = e.getBoundingClientRect(); if (r.height && r.top <= 1) top = Math.max(top, r.bottom);
    });
    document.documentElement.style.setProperty('--qm-off', off + 'px');
    document.documentElement.style.setProperty('--qm-top', top + 'px');
  }
  function sync() {
    if (!document.body) return;
    document.documentElement.classList.toggle('qm-calm', calm());
    if (on()) { if (els && !els[0].isConnected) els = null; build(); offset(); } else { remove(); closeBr(); }
  }
  window.QMisa = { sync: sync, breathe: breathe, ring: ring };
  function start() {
    sync();
    new MutationObserver(sync).observe(document.documentElement, { attributes: true, attributeFilter: ['data-qskin', 'data-theme', 'class'] });
    new MutationObserver(function () { if (on()) sync(); }).observe(document.body, { attributes: true, attributeFilter: ['class'] });
    window.addEventListener('resize', offset);
    setInterval(function () { if (on()) sync(); }, 2500);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
