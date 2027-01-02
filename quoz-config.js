// QUOZ: konfiguracja wspólna dla wszystkich stron. Wczytywana jako pierwszy skrypt w <head>.
//
// 1) Adresy serwerów (QUOZ_API). Puste = adres wpisany w module (SCRIPT_URL, obecnie Google Apps Script).
//    Po przeniesieniu modułu na własny serwer wystarczy wpisać tu jego adres, np. v2: 'https://api.quoz.pl/v2',
//    bez zmian w stronach. Nowy serwer musi obsłużyć ten sam kontrakt API (docs/ARCHITEKTURA.md):
//    GET ?action=… oraz POST z treścią JSON (Content-Type: text/plain), odpowiedź JSON, nagłówek CORS.
// 2) Ochrona przed osadzaniem paneli prowadzącego w cudzej stronie (clickjacking). GitHub Pages nie pozwala
//    ustawić nagłówka X-Frame-Options ani frame-ancestors; na własnym hostingu należy je ustawić w serwerze
//    (docs/ARCHITEKTURA.md, sekcja „Nagłówki”), a ten fragment zostaje jako druga linia obrony.
(function () {
  window.QUOZ_API = window.QUOZ_API || {
    v2: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qquiz', // Quiz, Głosowanie i opinie, motyw świąteczny
    impo: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qimpo',      // Q Impo
    pytania: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qpytania',   // Q Pytania
    fiszki: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qfiszki',    // Q Fiszki
    test: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qtest',           // Q Test: adres bazowy; testy w test/testy.js, link bez ?t= pokazuje test wskazany w panelu (od 2026-12-16 domyślnie żaden)
    matura: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qmatura',    // Q Matura (Supabase od 2026-12-09)
    kolo: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qkolo',       // Q Koło – kółko olimpijskie (od 2026-12-11)
    impreza: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qimpreza', // Q Impreza – zaproszenie, odpowiedzi, kto co przynosi (od 2026-12-16)
    regaty: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qregaty',   // Q Regaty – pamiętnik startów i mapa, na razie tylko dla właściciela (od 2026-12-27)
    gra: 'https://gdpleiaywthxlvdpnhml.supabase.co/functions/v1/qgra'         // Gra dla bliskich (nowy/gra/): krótki quiz zakładany linkiem, bez PIN-u (od 2027-01)
  };
  // Strony z opisem modułów (link „Poleć Q Maturę” w aplikacji). Po przejściu na własną domenę wystarczy zmienić adres tutaj.
  window.QUOZ_STRONY = window.QUOZ_STRONY || {
    matura: 'https://mstyborski.github.io/quoz/strona-qmatura/'
  };
  // Prace serwisowe: tekst komunikatu wstrzymuje połączenia modułu z serwerem (wyniki czekają na urządzeniu). Puste = normalna praca.
  window.QUOZ_SERWIS = window.QUOZ_SERWIS || {
    matura: ''
  };
  // Rozpoznawanie urządzenia prowadzącego: do żądań z PIN-em panelu dochodzi losowy identyfikator tej przeglądarki (pole dev).
  // Urządzenie, na którym podano dobry PIN, ma na serwerze własny licznik błędnych prób, więc cudze próby nie zamykają na nim panelu.
  // Uczestnicy, uczniowie i goście identyfikatora nie dostają. „Wyloguj z paneli” w menu QUOZ go usuwa.
  var urz = '';
  window.QUOZ_URZ = function (o) {
    if (!o || !o.pin || !/^(admin|host|foto)$/.test(o.type)) return o;
    try { urz = localStorage.getItem('quoz_urz') || ''; } catch (e) {}
    if (!urz && window.crypto && crypto.getRandomValues) {
      urz = Array.prototype.map.call(crypto.getRandomValues(new Uint8Array(16)), function (b) { return ('0' + b.toString(16)).slice(-2); }).join('');
      try { localStorage.setItem('quoz_urz', urz); } catch (e) {}
    }
    if (urz) o.dev = urz;
    return o;
  };
  // Serwer „centralny” (quiz, v2): motyw świąteczny i licznik wejść.
  window.QUOZ_HUB = QUOZ_API.v2 || 'https://script.google.com/macros/s/AKfycbz4e9oBETSZ1E2W5HgDCMPa7KP2Uzk7VcQupOLNoCw4yFNaVEXits1yqmRA9E-XT5jb/exec';

  // 3) Licznik wejść: jedno zgłoszenie na wczytanie strony (i na przejście do panelu), wysyłane po kilku sekundach,
  //    bez ciasteczek, adresu IP i identyfikatorów. W przeglądarce zostaje tylko data ostatniego wejścia na daną stronę,
  //    żeby serwer mógł policzyć urządzenia dziennie. Pomijane: localhost, przeglądarki sterowane automatycznie i boty.
  var sent = {};
  function hitKey() {
    var seg = location.pathname.replace(/\/index\.html$/, '/').split('/').filter(Boolean), mods = ['profil', 'v2', 'impo', 'pytania', 'fiszki', 'test', 'matura', 'kolo', 'impreza', 'regaty'];
    var m = 'start'; for (var i = seg.length - 1; i >= 0; i--) if (mods.indexOf(seg[i]) >= 0) { m = seg[i]; break; }
    if (m === 'v2' && /[?&]glosowanie/.test(location.search)) m = 'glos';
    var h = location.hash;
    if (/^#(tv|sala)/.test(h) || (/^#host/.test(h) && m !== 'test')) return m + ':ekran';   // ekrany na rzutnik
    if (/^#(admin|historia|host)/.test(h)) return m + ':panel';
    return m;
  }
  function hit() {
    try {
      if (/^(localhost|127\.|\[::1\]|0\.0\.0\.0)/.test(location.hostname) || location.protocol === 'file:' || navigator.webdriver ||
        /bot|crawl|spider|slurp|preview|headless|lighthouse/i.test(navigator.userAgent) || !navigator.sendBeacon) return;
      var k = hitKey(); if (sent[k]) return; sent[k] = 1;
      setTimeout(function () {
        if (document.visibilityState === 'hidden' && !document.hasFocus()) { sent[k] = 0; return; }
        var day = new Date().toISOString().slice(0, 10), u = 1, a = 1;
        try {
          u = localStorage.getItem('quoz_hit_' + k) === day ? 0 : 1; a = localStorage.getItem('quoz_hit_all') === day ? 0 : 1;
          localStorage.setItem('quoz_hit_' + k, day); localStorage.setItem('quoz_hit_all', day);
        } catch (e) {}
        navigator.sendBeacon(window.QUOZ_HUB, JSON.stringify({ type: 'hit', p: k, u: u, a: a }));
      }, 3000 + Math.random() * 9000);
    } catch (e) {}
  }
  hit();
  window.addEventListener('hashchange', hit);

  // 4) Prawa autorskie: skromna linijka na końcu treści każdej strony (strona główna ma własną stopkę).
  //    Ukryta na ekranach na rzutnik (#tv, #host w Q Impo i Q Pytaniach) i przy wydruku.
  function copyright() {
    if (!document.body || document.querySelector('.qcopy') || document.querySelector('footer')) return;
    var st = document.createElement('style');
    st.textContent = '.qcopy{text-align:center;font-size:12px;line-height:1.4;color:var(--muted,var(--mut,#8a8a8a));opacity:.85;padding:22px 12px calc(18px + env(safe-area-inset-bottom));clear:both;width:100%;box-sizing:border-box}' +
      'html.qcopy-off .qcopy{display:none}@media print{.qcopy{display:none}}' +
      'html.qn-has .qcopy:not(.fix){padding-bottom:calc(84px + env(safe-area-inset-bottom))}' +
      '.qcopy.fix{position:fixed;left:0;right:0;bottom:0;pointer-events:none;z-index:0}';
    document.head.appendChild(st);
    var d = document.createElement('div'); d.className = 'qcopy'; var y = new Date().getFullYear(); d.textContent = '© 2026' + (y > 2026 ? '–' + y : '') + ' QUOZ · MSt';
    document.body.appendChild(d);
    // krótka strona: linijka przy dolnej krawędzi ekranu; długa: na końcu treści
    function place() {
      if (!d.isConnected) document.body.appendChild(d);
      d.classList.remove('fix');
      if (document.documentElement.scrollHeight <= innerHeight + 1) {
        var off = 0;   // nad dolnymi paskami (menu QUOZ na telefonie, zakładki Q Matury)
        ['.qn-bar', '#tabbar', '.hostbar', '.hbar'].forEach(function (q) {
          var e = document.querySelector(q); if (!e || getComputedStyle(e).position !== 'fixed' || getComputedStyle(e).display === 'none') return;
          var r = e.getBoundingClientRect(); if (r.height && r.top < innerHeight && r.bottom >= innerHeight - 2) off = Math.max(off, r.height);
        });
        d.style.bottom = off + 'px'; d.classList.add('fix');
      }
    }
    place(); window.addEventListener('resize', place); setInterval(place, 1500);
  }
  function copyVis() { document.documentElement.classList.toggle('qcopy-off', /:ekran$/.test(hitKey())); }
  copyVis(); window.addEventListener('hashchange', copyVis);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', copyright); else copyright();

  function framed() { try { return window.top !== window.self; } catch (e) { return true; } }
  function guard() {
    if (!framed() || !/^#(admin|host|tv|gp|historia)/.test(location.hash)) return;
    document.documentElement.style.display = 'none';
    try { window.top.location.href = window.location.href; } catch (e) {}
  }
  guard();
  window.addEventListener('hashchange', guard);
})();
