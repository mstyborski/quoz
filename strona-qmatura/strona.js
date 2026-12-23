// Q Matura – strona sprzedażowa: wstawia cenę, termin i adresy z konfiguracja.js, liczy dni do matury
// i prowadzi napis w kręgu Minuty oddechu. Bez bibliotek i bez połączeń z serwerem.
(function () {
  var C = window.QM_STRONA || {}, d = document;
  function all(sel, f) { Array.prototype.forEach.call(d.querySelectorAll(sel), f); }
  function zl(n) { return String(n).replace('.', ',') + ' zł'; }

  // przeprowadzka: stary adres na GitHub Pages przenosi pod nowy, z zachowaniem podstrony, parametrów (?od=…) i kotwicy
  if (C.nowyAdres && /\.github\.io$/.test(location.hostname)) { location.replace(C.nowyAdres + location.pathname.replace(/^.*\//, '').replace(/^index\.html$/, '') + location.search + location.hash); return; }

  if (!C.robocza) d.documentElement.classList.remove('tryb-roboczy');

  // skórka strony: ?skora=… (podgląd) albo QM_STRONA.skora; logo i ekran startowy w hero w tej samej skórce
  var SK = ['daltonizm', 'stokrotki', 'japonia', 'misa', 'alhambra', 'nokturn'];
  var sk = d.documentElement.getAttribute('data-skora');
  if (SK.indexOf(sk) < 0) { sk = 'daltonizm'; d.documentElement.setAttribute('data-skora', sk); }
  all('img[data-logo]', function (e) { e.src = 'obrazy/logo-' + sk + '.svg'; });
  all('link[data-logo]', function (e) { e.href = 'obrazy/logo-' + sk + '.svg'; });
  var TC = { misa: '#5a3d55', nokturn: '#141f33', daltonizm: '#005a8c', stokrotki: '#f4efe4', japonia: '#7a6584', alhambra: '#22344e' };
  var mt = d.querySelector('meta[name=theme-color]'); if (mt) mt.content = TC[sk];
  all('[data-sk]', function (e) { if (e.getAttribute('data-sk') === sk) { e.classList.add('on'); e.setAttribute('aria-current', 'true'); } });
  // linki do dokumentów zachowują wybraną skórkę
  if (/[?&]skora=/.test(location.search)) all('a[href]', function (e) { var h = e.getAttribute('href'), m = h.match(/^([\w-]+\.html)(#.*)?$/); if (m) e.href = m[1] + '?skora=' + sk + (m[2] || ''); });

  // polecenie z aplikacji: ?od=<losowy znacznik> zostaje tylko w tej przeglądarce (bez wysyłania gdziekolwiek),
  // żeby po uruchomieniu zakupów dało się przypisać zakup do polecającego; pierwsze polecenie wygrywa, ważne 60 dni
  var od = (location.search.match(/[?&]od=([a-z0-9]{4,12})(?:&|$)/) || [])[1];
  try {
    var bylo = JSON.parse(localStorage.getItem('qm_polecil') || 'null');
    if (od && (!bylo || Date.now() - bylo.t > 60 * 864e5)) localStorage.setItem('qm_polecil', JSON.stringify({ od: od, t: Date.now() }));
  } catch (e) {}

  // termin dostępu i adres aplikacji
  if (C.dostepDo) all('[data-dostep]', function (e) { e.textContent = C.dostepDo; });
  if (C.aplikacjaUrl) all('[data-aplikacja]', function (e) { e.href = C.aplikacjaUrl; });
  if (C.kontakt) all('[data-kontakt-btn]', function (e) { e.href = 'mailto:' + C.kontakt + '?subject=' + encodeURIComponent('Q Matura dla nauczycieli'); });
  if (C.kontakt) all('[data-kontakt]', function (e) {
    e.innerHTML = ''; var a = d.createElement('a'); a.href = 'mailto:' + C.kontakt; a.textContent = C.kontakt; e.appendChild(a);
  });

  // cena: promocja obowiązuje do końca dnia promoDo (czas polski)
  var teraz = new Date();
  var promo = C.cena && C.cenaPromo && C.promoDo && teraz <= new Date(C.promoDo + 'T23:59:59+01:00');
  if (C.cena) {
    var biez = promo ? C.cenaPromo : C.cena;
    all('[data-kwota]', function (e) { e.innerHTML = '<b>' + zl(biez) + '</b>' + (promo ? '<s>' + zl(C.cena) + '</s>' : ''); });
    all('[data-cena-krotka]', function (e) { e.textContent = zl(biez); });
    if (promo) {
      var dz = new Date(C.promoDo + 'T12:00:00');
      var txt = 'Cena promocyjna do ' + dz.toLocaleDateString('pl-PL', { day: 'numeric', month: 'long' });
      all('[data-promo-etykieta]', function (e) { e.textContent = txt; e.hidden = false; });
    }
  }
  if (C.cenaKod) all('[data-cena-kod]', function (e) { e.textContent = zl(C.cenaKod); });
  if (C.cenaMiejsce) all('[data-cena-miejsce]', function (e) { e.textContent = zl(C.cenaMiejsce); });
  if (C.zakupUrl) all('[data-kup]', function (e) { e.href = C.zakupUrl; e.removeAttribute('aria-disabled'); e.textContent = 'Kup dostęp'; });
  else all('[data-kup]', function (e) { e.addEventListener('click', function (ev) { ev.preventDefault(); }); });

  // dni do matury z polską odmianą (1 dzień, 2 dni, 5 dni)
  if (C.matura) {
    var dni = Math.ceil((new Date(C.matura) - teraz) / 864e5);
    if (dni > 0) all('[data-odliczanie]', function (e) {
      e.querySelector('[data-dni]').textContent = dni;
      e.querySelector('[data-dni-slowo]').textContent = dni === 1 ? 'dzień' : 'dni';
      e.hidden = false;
    });
  }

  // nagrania z aplikacji: wersja w skórce strony; odtwarzane tylko wtedy, gdy są na ekranie
  var spokoj = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  all('video[data-anim]', function (v) {
    var n = v.getAttribute('data-anim');
    // Nokturn nie ma jeszcze własnych nagrań: pokazuje nagrania ze skórki Niebieskiej
    var vs = sk === 'nokturn' ? 'daltonizm' : sk;
    v.poster = 'animacje/' + n + '-' + vs + '.jpg';
    v.querySelector('source').src = 'animacje/' + n + '-' + vs + '.mp4';
    v.load();
  });
  all('video:not([data-klip])', function (v) {
    if (spokoj) { v.controls = true; return; }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause(); });
      }, { threshold: 0.35 }).observe(v);
    } else v.play();
  });

  // suwak z klipami w nagłówku: odtwarza tylko widoczny klip, po jego końcu przechodzi do następnego;
  // przesunięcie palcem, strzałki i kropki; przy ograniczeniu ruchu klipy czekają na odtworzenie przez użytkownika
  all('[data-pokaz]', function (pk) {
    var tor = pk.querySelector('.pokaz-tor'), vs = pk.querySelectorAll('video[data-klip]'), kr = pk.querySelectorAll('[data-pkn]');
    var cur = 0, widac = false;
    // wersja klipów: podnieść po każdym nowym nagraniu, żeby przeglądarki nie pokazywały starych plików z pamięci
    var KV = '?v=2';
    // na szerokim ekranie klipy 16:9 (prośba właściciela z 2026-12-16), na telefonie 4:5
    var mq = window.matchMedia ? matchMedia('(min-width: 861px)') : null;
    function format() {
      var sz = mq && mq.matches ? '-szeroki' : '';
      Array.prototype.forEach.call(vs, function (v) {
        var u = 'animacje/klip-' + v.getAttribute('data-klip') + sz, s = v.querySelector('source');
        if (s.getAttribute('src') === u + '.mp4' + KV) return;
        v.poster = u + '.jpg' + KV; v.width = sz ? 1280 : 720; v.height = sz ? 720 : 900;
        s.src = u + '.mp4' + KV; v.load();
      });
    }
    format();
    if (mq) { var zm = function () { format(); ustaw(cur); }; if (mq.addEventListener) mq.addEventListener('change', zm); else if (mq.addListener) mq.addListener(zm); }
    function ustaw(i) {
      cur = i;
      Array.prototype.forEach.call(kr, function (k, j) { if (j === i) k.setAttribute('aria-current', 'true'); else k.removeAttribute('aria-current'); });
      Array.prototype.forEach.call(vs, function (v, j) {
        if (j !== i) { v.pause(); return; }
        if (!widac) { v.pause(); return; }
        if (spokoj) return;
        if (v.preload === 'none') v.preload = 'auto';
        if (v.ended) v.currentTime = 0;
        var p = v.play(); if (p && p.catch) p.catch(function () {});
      });
    }
    function idz(i) { i = (i + vs.length) % vs.length; tor.scrollTo({ left: i * tor.clientWidth, behavior: spokoj ? 'auto' : 'smooth' }); ustaw(i); }
    var t;
    tor.addEventListener('scroll', function () { clearTimeout(t); t = setTimeout(function () { var i = Math.round(tor.scrollLeft / tor.clientWidth); if (i !== cur) { vs[i].currentTime = 0; ustaw(i); } }, 120); });
    Array.prototype.forEach.call(vs, function (v, j) {
      if (spokoj) v.controls = true;
      v.addEventListener('ended', function () { if (j === cur && !spokoj) { var n = (j + 1) % vs.length; vs[n].currentTime = 0; idz(n); } });
    });
    Array.prototype.forEach.call(pk.querySelectorAll('[data-pk]'), function (b) { b.addEventListener('click', function () { var n = (cur + +b.getAttribute('data-pk') + vs.length) % vs.length; vs[n].currentTime = 0; idz(n); }); });
    Array.prototype.forEach.call(kr, function (b) { b.addEventListener('click', function () { var n = +b.getAttribute('data-pkn'); vs[n].currentTime = 0; idz(n); }); });
    tor.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); var n = cur + (e.key === 'ArrowRight' ? 1 : -1); vs[(n + vs.length) % vs.length].currentTime = 0; idz(n); } });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { es.forEach(function (e) { widac = e.isIntersecting; ustaw(cur); }); }, { threshold: 0.35 }).observe(tor);
    else { widac = true; ustaw(0); }
  });

  // Minuta oddechu: wdech 4 s, wydech 6 s, zgodnie z animacją kręgu w styl.css
  var napis = d.querySelector('[data-oddech]');
  if (napis && !(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) {
    var t0 = Date.now();
    setInterval(function () { napis.textContent = ((Date.now() - t0) % 10000) < 4000 ? 'Wdech' : 'Wydech'; }, 250);
  } else if (napis) napis.textContent = 'Oddech';
})();
