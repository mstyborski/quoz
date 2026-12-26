/* Q Quiz: reakcje graczy w grze na żywo (prośba właściciela z 2026-12-26). Gracz dotyka ikonki na telefonie, a na ekranie sali
   ta ikonka leci w górę z jego pseudonimem. Limitu jednej reakcji na 10 sekund pilnuje serwer, telefon tylko go pokazuje.
   Treści nic nie zasłania: gdy na ekranie jest pytanie, dyskusja albo odpowiedź, ikonki lecą wyłącznie wolnym pasem po prawej
   stronie, pod kodem QR; w lobby, rankingu, na przerwie i po grze całą szerokością ekranu, ale obok kodu QR.
   Nazwy ikonek muszą być zgodne z REA_IK w supabase/functions/qquiz/app.ts. */
(function () {
  'use strict';
  var IK = { serce: ['❤️', 'Serce'], brawo: ['👏', 'Brawo'], smiech: ['😂', 'Śmiech'], zdziwienie: ['😮', 'Zdziwienie'], radosc: ['🎉', 'Radość'] };
  var css = document.createElement('style'); css.textContent = `
#rbar{position:fixed;left:74px;right:12px;bottom:calc(10px + env(safe-area-inset-bottom));z-index:35;max-width:420px;margin:0 auto;background:var(--card);border:1px solid var(--border);border-radius:18px;overflow:hidden;box-shadow:0 4px 14px rgba(0,0,0,.25)}
#rbar div{display:flex}#rbar button{flex:1;color:var(--text);min-width:0;height:54px;padding:0;border:0;background:none;font-size:28px;line-height:1;cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent;transition:opacity .2s,transform .2s}
#rbar button:disabled{opacity:.35;cursor:default}#rbar button.on:disabled{opacity:1;transform:translateY(-3px) scale(1.12)}#rbar button:focus-visible{outline:3px solid var(--accent);outline-offset:-4px}
#rbar i{position:absolute;left:0;bottom:0;height:4px;width:100%;background:var(--accent);transform:scaleX(0);transform-origin:0 0}
html.qn-has #rbar{left:12px;bottom:calc(74px + env(safe-area-inset-bottom))}
body:has(#app input:focus) #rbar{display:none}
#rea{position:fixed;overflow:hidden;pointer-events:none;z-index:30}
#rea div{position:absolute;bottom:0;display:flex;flex-direction:column;align-items:center;text-align:center;opacity:0;will-change:transform,opacity}
#rea b{font-size:var(--e);line-height:1.15;font-weight:400}
#rea span{max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font:600 var(--p)/1.3 Inter,Arial,sans-serif;color:var(--text);background:var(--bg);border-radius:99px;padding:2px 12px}`;
  document.head.appendChild(css);

  /* ---------- telefon ---------- */
  var bar = null, send = null, busy = false, until = 0, timer = 0;
  function lock(ms, on) {
    clearTimeout(timer); until = Date.now() + ms;
    Array.prototype.forEach.call(bar.querySelectorAll('button'), function (b) { b.disabled = ms > 0; b.classList.toggle('on', ms > 0 && b === on); });
    var i = bar.querySelector('i'); if (bar._a) bar._a.cancel();
    if (ms > 0) { bar._a = i.animate([{ transform: 'scaleX(1)' }, { transform: 'scaleX(0)' }], { duration: ms }); timer = setTimeout(function () { lock(0); }, ms); }
  }
  function tap(b) {
    if (busy || Date.now() < until) return;
    busy = true; lock(10000, b); if (window.qHaptic) window.qHaptic('ok');
    // odpowiedź serwera poprawia czas do następnej reakcji; bez połączenia ikonki wracają od razu
    send(b.getAttribute('data-r')).then(function (r) { busy = false; lock(r.za !== undefined ? r.za : 1000, r.ok ? b : null); })
      .catch(function () { busy = false; lock(0); });
  }
  function telefon(on, f) {
    send = f;
    if (!on) { if (bar) bar.hidden = true; return; }
    if (!bar) {
      bar = document.createElement('div'); bar.id = 'rbar'; bar.setAttribute('role', 'group'); bar.setAttribute('aria-label', 'Reakcje widoczne na ekranie sali, najwyżej jedna na 10 sekund');
      bar.innerHTML = '<div>' + Object.keys(IK).map(function (k) { return '<button type="button" data-r="' + k + '" aria-label="' + IK[k][1] + '">' + IK[k][0] + '</button>'; }).join('') + '</div><i></i>';
      Array.prototype.forEach.call(bar.querySelectorAll('button'), function (b) { b.onclick = function () { tap(b); }; });
      document.body.appendChild(bar);
    }
    bar.hidden = false;
  }

  /* ---------- ekran sali ---------- */
  var box = null, seen = null, queue = [], mode = '', loop = 0, slot = 0, busyAt = [];
  function calm() { return document.documentElement.classList.contains('q-calm') || (window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches); }
  // Prostokąt, w którym wolno latać; null, gdy nie ma miejsca (np. ekran sali otwarty na telefonie).
  function area() {
    var w = innerWidth, h = innerHeight, r;
    if (mode === 'pas') {
      var x = 0, wr = document.querySelector('.wrap'), c = document.querySelector('.corner'), top = 0;
      if (!wr) return null;
      Array.prototype.forEach.call(wr.children, function (e) { if (!e.classList.contains('corner')) x = Math.max(x, e.getBoundingClientRect().right); });
      if (c && c.offsetWidth) top = c.getBoundingClientRect().bottom + 8;
      r = { l: x + 12, t: top, w: w - x - 18, h: h - top };
      return r.w >= 110 && r.h >= 200 ? r : null;
    }
    var q = document.querySelector('.qrb,.corner,#qr'), b = q && q.offsetWidth ? q.getBoundingClientRect() : null;
    r = !b ? { l: 0, w: w } : b.left > w - b.right ? { l: 0, w: b.left - 12 } : { l: b.right + 12, w: w - b.right - 12 };
    r.t = 0; r.h = h; return r.w >= 200 ? r : null;
  }
  function launch() {
    loop = 0; if (!queue.length) return;
    var a = document.hidden ? null : area(); if (!a) { queue = []; return; }
    var pas = mode === 'pas', lanes = pas ? (a.w >= 260 ? 2 : 1) : Math.max(2, Math.floor(a.w / 210)), lw = a.w / lanes, ms = pas ? 5200 : 5600;
    // gdy kolejka trwałaby zbyt długo (dużo graczy, wąski pas), te same ikonki lecą razem, podpisane kilkoma pseudonimami
    var it = queue.shift(), who = [it.n];
    if (queue.length > lanes * 6) queue = queue.filter(function (o) { if (o.k !== it.k) return true; who.push(o.n); return false; });
    var e = document.createElement('div'), s = Math.min(1.5, Math.max(.7, innerHeight / 1080));
    box.style.cssText = 'left:' + a.l + 'px;top:' + a.t + 'px;width:' + a.w + 'px;height:' + a.h + 'px;--e:' + (pas ? 64 : 84) * s + 'px;--p:' + (pas ? 22 : 26) * s + 'px';
    e.style.width = lw - 6 + 'px'; e.innerHTML = '<b></b>'; e.firstChild.textContent = IK[it.k][0];
    who.slice(0, who.length > 4 ? 3 : 4).concat(who.length > 4 ? ['+' + (who.length - 3)] : []).forEach(function (n) { var t = document.createElement('span'); t.textContent = n; e.appendChild(t); });
    box.appendChild(e);
    // tor, który zwolni się najwcześniej: następna ikonka rusza dopiero wtedy, gdy zmieści się pod poprzednią
    // (wszystkie lecą z tą samą prędkością, więc wyższa z kilkoma podpisami nie zostaje w tyle)
    var H = e.offsetHeight, up = a.h - 90 * s, f = Math.max(.4, Math.min(.85, 1 - H / up)), need = (H + 10) * ms / up, now = Date.now(), first = pas ? 0 : Math.floor((slot * 0.618 % 1) * lanes), ln = 0, w = Infinity;
    for (var i = 0; i < lanes; i++) { var j = (first + i) % lanes, t = Math.max(0, (busyAt[j] || 0) + need - now); if (t < w) { w = t; ln = j; } }
    slot++; busyAt[ln] = now + w; e.style.left = ln * lw + 'px';
    var d = pas ? 0 : 24 * (slot % 2 ? 1 : -1);
    if (calm()) { w = 0; ms = 3000; e.style.bottom = (slot % 4) * up / 4 + 'px'; e.style.opacity = 1; }
    else e.animate([{ transform: 'translate(0,0)', opacity: 0 }, { transform: 'translate(' + d + 'px,' + -up * .1 + 'px)', opacity: 1, offset: .1 }, { transform: 'translate(' + -d + 'px,' + -up * f + 'px)', opacity: 1, offset: f }, { transform: 'translate(0,' + -up + 'px)', opacity: 0 }], { duration: ms, delay: w, fill: 'both' });
    setTimeout(function () { e.remove(); }, w + ms);
    loop = setTimeout(launch, w + 240);
  }
  function sala(st) {
    if (!box) { box = document.createElement('div'); box.id = 'rea'; box.setAttribute('aria-hidden', 'true'); document.body.appendChild(box); addEventListener('resize', function () { box.textContent = ''; busyAt = []; }); }
    var on = st.mode === 'live' && st.phase !== 'intro', m = !on ? '' : ['question', 'discuss', 'reveal'].indexOf(st.phase) >= 0 ? 'pas' : 'ekran';
    // zmiana układu (np. ranking → pytanie) od razu usuwa ikonki, które leciały przez środek ekranu
    if (m !== mode) { mode = m; box.textContent = ''; busyAt = []; clearTimeout(loop); loop = 0; }
    var L = st.rea || [], now = {};
    L.forEach(function (o) { now[o.nr] = 1; if (seen && !seen[o.nr] && m && IK[o.k]) queue.push(o); }); seen = now;
    if (!m) queue = [];
    if (queue.length && !loop) launch();
  }
  window.QRea = { telefon: telefon, sala: sala, IK: IK };
})();
