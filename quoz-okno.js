// QUOZ: okna potwierdzeń i pytań w stylu aplikacji (zamiast systemowych confirm i prompt) oraz udostępnianie linku.
// Kolory biorą się ze zmiennych CSS modułu (--card, --text, --btn, --bad…), więc okno pasuje do palety i skórki.
//   QOkno.pytaj({ tytul, tekst, ok: 'Usuń', grozne: true })        → Promise<boolean>
//   QOkno.wpisz({ tytul, tekst, wartosc, ok: 'Zapisz' })           → Promise<string|null>
//   QOkno.udostepnij(url, tytul, gdzie)                            → telefon: systemowe „Udostępnij”; komputer: kopiowanie
// Przyciski mają stałe identyfikatory #qo-ok i #qo-no, pole tekstowe #qo-in (testy).
(function () {
  if (window.QOkno) return;
  var css = '.qo-ov{position:fixed;inset:0;z-index:90;background:rgba(0,0,0,.55);display:flex;align-items:flex-end;justify-content:center;padding:12px;animation:qof .15s}' +
    '@media(min-width:600px){.qo-ov{align-items:center}}' +
    '.qo-box{background:var(--card,#17395A);color:var(--text,#F4F1EA);border-radius:18px;padding:20px 20px 16px;width:min(460px,100%);box-shadow:0 20px 60px rgba(0,0,0,.45);font-family:Inter,Arial,sans-serif;animation:qou .18s ease-out}' +
    '.qo-box h2{font-family:"Space Grotesk",Arial,sans-serif;font-size:21px;line-height:1.25;margin:0 0 8px}' +
    '.qo-box p{margin:0 0 6px;font-size:16px;line-height:1.45;color:var(--muted,#C9D6E2)}' +
    '.qo-box input{width:100%;box-sizing:border-box;margin:10px 0 4px;padding:12px;border-radius:10px;border:2px solid var(--border,#4A6A8A);background:var(--bg,#0F2A43);color:var(--text,#F4F1EA);font:inherit;font-size:17px}' +
    '.qo-box input:focus{outline:none;border-color:var(--accent,#F09A5E)}' +
    '.qo-link{word-break:break-all;font-size:15px;background:var(--bg,#0F2A43);border-radius:10px;padding:10px 12px;margin:10px 0 4px;user-select:all;-webkit-user-select:all}' +
    '.qo-row{display:flex;gap:10px;justify-content:flex-end;margin-top:16px;flex-wrap:wrap}' +
    '.qo-row button{border:0;border-radius:12px;padding:13px 20px;font:inherit;font-size:17px;font-weight:700;cursor:pointer;min-height:48px;touch-action:manipulation}' +
    '.qo-no{background:transparent;color:var(--text,#F4F1EA);box-shadow:inset 0 0 0 2px var(--border,#4A6A8A)}' +
    '.qo-ok{background:var(--btn,#E8742B);color:var(--btntext,#0F2A43)}' +
    '.qo-ok.bad{background:var(--bad,#FF9A8A);color:var(--bg,#0F2A43)}' +
    '@media(max-width:599px){.qo-row button{flex:1}}' +
    '.qo-toast{position:fixed;left:50%;bottom:90px;transform:translateX(-50%);background:var(--ok,#6FD08C);color:var(--bg,#0F2A43);padding:12px 20px;border-radius:12px;font-weight:700;z-index:95;font-family:Inter,Arial,sans-serif;max-width:90vw;transition:opacity .3s}' +
    '@keyframes qof{from{opacity:0}}@keyframes qou{from{transform:translateY(16px);opacity:0}}';
  var st = null;
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function open(o, withInput) {
    if (!st) { st = document.createElement('style'); st.textContent = css; document.head.appendChild(st); }
    var old = document.querySelector('.qo-ov'); if (old) old.remove();
    return new Promise(function (res) {
      var d = document.createElement('div'); d.className = 'qo-ov'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true');
      d.innerHTML = '<div class="qo-box">' + (o.tytul ? '<h2>' + esc(o.tytul) + '</h2>' : '') + (o.tekst ? '<p>' + esc(o.tekst) + '</p>' : '') + (o.html || '') +
        (withInput ? '<input id="qo-in" maxlength="' + (o.max || 80) + '" value="' + esc(o.wartosc || '') + '" autocomplete="off">' : '') +
        '<div class="qo-row">' + (o.bezAnuluj ? '' : '<button class="qo-no" id="qo-no">' + esc(o.anuluj || 'Anuluj') + '</button>') +
        '<button class="qo-ok' + (o.grozne ? ' bad' : '') + '" id="qo-ok">' + esc(o.ok || 'OK') + '</button></div></div>';
      document.body.appendChild(d);
      var inp = d.querySelector('#qo-in'), done = false;
      function end(v) { if (done) return; done = true; d.remove(); document.removeEventListener('keydown', key, true); res(v); }
      function okv() { return withInput ? (inp.value.trim() || null) : true; }
      function key(e) { if (e.key === 'Escape') { e.preventDefault(); end(withInput ? null : false); } else if (e.key === 'Enter' && (withInput || !o.grozne)) { e.preventDefault(); end(okv()); } }
      document.addEventListener('keydown', key, true);
      d.querySelector('#qo-ok').onclick = function () { end(okv()); };
      var no = d.querySelector('#qo-no'); if (no) no.onclick = function () { end(withInput ? null : false); };
      d.onclick = function (e) { if (e.target === d) end(withInput ? null : false); };
      if (inp) { inp.focus(); inp.select(); } else d.querySelector(o.grozne && no ? '#qo-no' : '#qo-ok').focus();
    });
  }
  function toast(t) {
    var e = document.createElement('div'); e.className = 'qo-toast'; e.textContent = t;
    if (!st) { st = document.createElement('style'); st.textContent = css; document.head.appendChild(st); }
    document.body.appendChild(e); setTimeout(function () { e.style.opacity = 0; }, 2200); setTimeout(function () { e.remove(); }, 2600);
  }
  var touch = function () { return window.matchMedia && matchMedia('(pointer:coarse)').matches; };
  window.QOkno = {
    pytaj: function (o) { return open(o || {}, false); },
    wpisz: function (o) { return open(o || {}, true); },
    // Telefon: systemowe okno „Udostępnij” (komunikator, poczta). Komputer albo brak tej funkcji: kopiowanie do schowka,
    // a gdy i to zawiedzie – okno z linkiem do zaznaczenia.
    udostepnij: function (url, tytul) {
      if (navigator.share && touch()) return navigator.share({ title: tytul || document.title, url: url }).catch(function () {});
      var show = function () { return open({ tytul: tytul || 'Link', tekst: 'Zaznacz link i skopiuj go.', html: '<div class="qo-link">' + esc(url) + '</div>', ok: 'Gotowe', bezAnuluj: true }, false); };
      if (navigator.clipboard && window.isSecureContext !== false) return navigator.clipboard.writeText(url).then(function () { toast('Link skopiowany.'); }).catch(show);
      return show();
    }
  };
})();
