// Q Matura – strona sprzedażowa: wstawia cenę, termin i adresy z konfiguracja.js, liczy dni do matury
// i prowadzi napis w kręgu Minuty oddechu. Bez bibliotek i bez połączeń z serwerem.
(function () {
  var C = window.QM_STRONA || {}, d = document;
  function all(sel, f) { Array.prototype.forEach.call(d.querySelectorAll(sel), f); }
  function zl(n) { return String(n).replace('.', ',') + ' zł'; }

  if (!C.robocza) d.documentElement.classList.remove('tryb-roboczy');

  // termin dostępu i adres aplikacji
  if (C.dostepDo) all('[data-dostep]', function (e) { e.textContent = C.dostepDo; });
  if (C.aplikacjaUrl) all('[data-aplikacja]', function (e) { e.href = C.aplikacjaUrl; });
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

  // Minuta oddechu: wdech 4 s, wydech 6 s, zgodnie z animacją kręgu w styl.css
  var napis = d.querySelector('[data-oddech]');
  if (napis && !(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) {
    var t0 = Date.now();
    setInterval(function () { napis.textContent = ((Date.now() - t0) % 10000) < 4000 ? 'Wdech' : 'Wydech'; }, 250);
  } else if (napis) napis.textContent = 'Oddech';
})();
