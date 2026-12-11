// Q Matura: odświeżanie przeciągnięciem w dół, tylko w aplikacji zainstalowanej na ekranie głównym.
// W zwykłej karcie przeglądarki ten gest daje sama przeglądarka, więc tam nic nie robimy.
// Zabezpieczenia: strona przewinięta na samą górę, jeden palec (nigdy rysik), żadnych otwartych okien,
// pól tekstowych, suwaków, rysunków ani animacji pod palcem, żadnego zaznaczenia tekstu i żadnego zadania w toku
// (warunek ok() z index.html). Przed przeładowaniem wywołujemy przed(): zapis stanu ucznia i wysyłkę kolejki.
(function () {
  'use strict';
  var PROG = 70;          // ile pikseli (po oporze) trzeba przeciągnąć, żeby odświeżyć
  var MAXD = 100;         // największe wysunięcie wskaźnika
  var ZAKAZ = 'canvas,svg,input,textarea,select,[contenteditable=""],[contenteditable="true"],iframe,video,audio,' +
    '.modal,.sheet,.drawer,.celebrate,.hold,.hlbar,.tabbar,[data-bez-odswiezania]';
  var OKNA = '.modal,.sheet,.drawer,.celebrate,iframe';

  function zainstalowana() {
    try {
      if (navigator.standalone === true) return true;
      return ['standalone', 'fullscreen', 'minimal-ui'].some(function (m) {
        return window.matchMedia && window.matchMedia('(display-mode: ' + m + ')').matches;
      });
    } catch (e) { return false; }
  }

  function naGorze() {
    var s = document.scrollingElement || document.documentElement;
    return (window.scrollY || s.scrollTop || 0) <= 0;
  }

  // czy pod palcem jest przewinięty element (lista, tabela) – wtedy ruch w dół przewija go, nie stronę
  function przewiniety(el) {
    for (; el && el !== document.body && el !== document.documentElement; el = el.parentElement) {
      if (el.scrollTop > 0) return true;
    }
    return false;
  }

  function zaznaczenie() {
    try { var s = window.getSelection(); return !!(s && !s.isCollapsed && String(s).trim()); } catch (e) { return false; }
  }

  window.qmOdswiez = function (o) {
    o = o || {};
    if (window.qmOdswiez.wlaczone) return;
    window.qmOdswiez.wlaczone = true;
    var ok = o.ok || function () { return true; };
    var przed = o.przed || function () {};

    var w = null, y0 = 0, x0 = 0, d = 0, gra = false, gotowe = false, trwa = false, pioro = false;
    // Android i Windows zgłaszają rysik jako pointerType 'pen' (pointerdown przychodzi przed touchstart), iOS jako touchType 'stylus'
    document.addEventListener('pointerdown', function (ev) { pioro = ev.pointerType === 'pen'; }, { capture: true, passive: true });

    function wskaznik() {
      if (w) return w;
      var st = document.createElement('style');
      st.textContent =
        '.qptr{position:fixed;left:50%;top:0;z-index:80;width:40px;height:40px;margin-left:-20px;border-radius:50%;' +
        'background:var(--card,#fff);border:1px solid var(--line,#ccd);color:var(--acc,#2b6cb0);box-shadow:0 2px 10px rgba(0,0,0,.22);display:flex;' +
        'align-items:center;justify-content:center;pointer-events:none;opacity:0;transform:translateY(-48px);' +
        'transition:opacity .15s}' +
        '.qptr svg{width:22px;height:22px;transition:transform .15s}' +
        '.qptr.ok svg{transform:rotate(180deg)}' +
        '.qptr.kreci svg{animation:qptrk .8s linear infinite}' +
        '@keyframes qptrk{to{transform:rotate(360deg)}}' +
        '.qptr-t{position:fixed;left:50%;top:0;z-index:80;width:max-content;padding:5px 12px;border-radius:999px;' +
        'background:var(--card,#fff);border:1px solid var(--line,#ccd);box-shadow:0 2px 10px rgba(0,0,0,.18);font:600 13px/1.2 system-ui,sans-serif;' +
        'color:var(--ink,#223);pointer-events:none;opacity:0}' +
        '@media (prefers-reduced-motion:reduce){.qptr.kreci svg{animation:none}}';
      document.head.appendChild(st);
      w = document.createElement('div');
      w.className = 'qptr';
      w.setAttribute('aria-hidden', 'true');
      w.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">' +
        '<path d="M12 5v14M6 13l6 6 6-6"/></svg>';
      w.t = document.createElement('div');
      w.t.className = 'qptr-t';
      w.t.setAttribute('role', 'status');
      document.body.appendChild(w);
      document.body.appendChild(w.t);
      return w;
    }

    function pokaz(dd) {
      var e = wskaznik();
      var top = 'env(safe-area-inset-top, 0px)';
      e.style.transition = 'opacity .15s';
      e.style.opacity = String(Math.min(1, dd / 30));
      e.style.transform = 'translateY(calc(' + top + ' + ' + (dd - 40) + 'px))';
      e.classList.toggle('ok', dd >= PROG);
      e.t.style.opacity = dd >= PROG ? '1' : '0';
      e.t.style.transform = 'translate(-50%, calc(' + top + ' + ' + (dd + 8) + 'px))';
      e.t.textContent = dd >= PROG ? 'Puść, aby odświeżyć' : '';
    }

    function schowaj() {
      if (!w) return;
      w.style.transition = 'opacity .2s, transform .2s';
      w.style.opacity = '0';
      w.style.transform = 'translateY(-48px)';
      w.classList.remove('ok', 'kreci');
      w.t.style.opacity = '0';
      w.t.textContent = '';
    }

    function wolno(ev) {
      if (trwa || !zainstalowana() || !naGorze() || zaznaczenie()) return false;
      if (ev.touches.length !== 1) return false;
      var t = ev.touches[0];
      if (pioro || t.touchType === 'stylus') return false;   // rysik służy do pisania, nie do odświeżania
      var el = ev.target && ev.target.nodeType === 1 ? ev.target : ev.target && ev.target.parentElement;
      if (!el || (el.closest && el.closest(ZAKAZ))) return false;
      if (document.querySelector(OKNA)) return false;        // otwarte okno, animacja albo arkusz u dołu
      var a = document.activeElement;
      if (a && a !== document.body && a.matches && a.matches('input,textarea,select,[contenteditable]')) return false;
      if (przewiniety(el)) return false;
      try { if (!ok()) return false; } catch (e) { return false; }
      return true;
    }

    document.addEventListener('touchstart', function (ev) {
      gra = false; gotowe = false; d = 0;
      if (!wolno(ev)) return;
      gra = true; y0 = ev.touches[0].clientY; x0 = ev.touches[0].clientX;
    }, { passive: true });

    document.addEventListener('touchmove', function (ev) {
      if (!gra) return;
      if (ev.touches.length !== 1 || !naGorze() || zaznaczenie()) { gra = false; schowaj(); return; }
      var t = ev.touches[0], dy = t.clientY - y0, dx = Math.abs(t.clientX - x0);
      if (dy <= 0) { d = 0; schowaj(); return; }
      if (dx > dy && d < 10) { gra = false; schowaj(); return; }  // ruch w bok: przewijanie poziome, nie odświeżanie
      d = Math.min(MAXD, dy * 0.5);                                // opór: wskaźnik jedzie wolniej niż palec
      var bylo = gotowe;
      gotowe = d >= PROG;
      if (gotowe && !bylo && window.qHaptic) try { window.qHaptic(); } catch (e) {}
      pokaz(d);
    }, { passive: true });

    function koniec() {
      if (!gra) return;
      gra = false;
      if (!gotowe) { schowaj(); return; }
      trwa = true;
      pokaz(PROG);
      w.classList.remove('ok');
      w.classList.add('kreci');
      w.t.textContent = 'Odświeżam…';
      w.t.style.opacity = '1';
      try { przed(); } catch (e) {}
      setTimeout(function () { location.reload(); }, 250);
    }
    document.addEventListener('touchend', koniec, { passive: true });
    document.addEventListener('touchcancel', function () { gra = false; schowaj(); }, { passive: true });
  };
})();
