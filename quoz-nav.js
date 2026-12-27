// QUOZ: wspólna nawigacja po modułach (menu wysuwane z lewej, na wąskich ekranach pasek na dole).
// Dwa tryby urządzenia:
//  • uczestnik (domyślnie) – menu prowadzi wyłącznie do stron uczestnika; o panelach prowadzącego nie ma w nim ani słowa;
//  • prowadzący – urządzenie, na którym zapisano PIN któregoś panelu albo użyto „Wejścia dla prowadzących” na stronie głównej.
//    Menu prowadzi wtedy do paneli, a w bieżącym module pozwala przejść do widoku uczestnika i z powrotem.
// Tryb decyduje tylko o tym, co widać; uprawnienia sprawdza serwer (PIN), więc ukrycie linków niczego nie zabezpiecza samo.
// Kolory biorą się ze zmiennych modułu (--card, --text, --muted, --accent, --border, --bar), więc pasują do skórki z profilu.
(function () {
  if (window.QNav) return;
  var ROOT = (function () { try { return new URL('.', document.currentScript.src).pathname; } catch (e) { return '/quoz/'; } })();
  // u – strona uczestnika; h – widoki prowadzącego (pierwszy to „wejście” do modułu z menu)
  var MODS = [
    { k: 'v2', n: 'Quiz', u: 'v2/', ic: 'quiz', h: [['Panel', 'v2/#admin'], ['Ekran dla sali', 'v2/#tv'], ['Grand Prix', 'v2/#gp']] },
    { k: 'glos', n: 'Głosowanie i opinie', u: 'v2/?glosowanie', ic: 'glos', h: [['Panel', 'v2/#admin/glosowanie'], ['Ekran dla sali', 'v2/?glosowanie#tv'], ['Historia wyników', 'v2/#historia']] },
    { k: 'impo', n: 'Impostor', u: 'impo/', ic: 'impo', h: [['Prowadzenie gry', 'impo/#host'], ['Gra na jednym telefonie', 'impo/#jeden'], ['Baza haseł', 'impo/#admin']] },
    { k: 'test', n: 'Sprawdzian', u: 'test/', ic: 'test', h: [['Panel', 'test/#host']] },
    { k: 'fiszki', n: 'Fiszki', u: 'fiszki/', ic: 'fisz', h: [['Postępy uczestników', 'fiszki/#admin']] },
    { k: 'pytania', n: 'Pytania z sali', u: 'pytania/', ic: 'pyt', h: [['Panel', 'pytania/#host']] },
    { k: 'matura', n: 'Matura z matematyki', u: 'matura/', ic: 'mat', h: [['Panel', 'matura/#admin']] },
    { k: 'kolo', n: 'Kółko olimpijskie', u: 'kolo/', ic: 'kolo', h: [['Panel', 'kolo/#panel'], ['Tablica SP', 'kolo/#tablica/SP'], ['Tablica SPP', 'kolo/#tablica/SPP']] },
    { k: 'impreza', n: 'Impreza', u: 'impreza/', ic: 'impr', h: [['Panel gospodarza', 'impreza/#admin']] }
  ];
  var I = {
    home: '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>', quiz: '<circle cx="11" cy="11" r="7"/><path d="M16 16l5 5"/>',
    glos: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>', impo: '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/><path d="M9 8h6"/>',
    test: '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 12l2 2 4-4"/>', fisz: '<rect x="3" y="6" width="14" height="12" rx="2"/><path d="M7 3h12a2 2 0 0 1 2 2v10"/>',
    pyt: '<path d="M4 5h16v11H9l-5 4z"/><path d="M10 9a2 2 0 1 1 3 1.7c-.6.4-1 .8-1 1.3"/>', mat: '<path d="M5 19L19 5"/><path d="M5 7h4M7 5v4M15 17h4"/>',
    kolo: '<path d="M12 3l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.4 6.8 19.1l1-5.8L3.5 9.2l5.9-.9z"/>',
    impr: '<path d="M3.5 20.5l5-12.5 7.5 7.5z"/><path d="M6 14.2l3.8 3.8"/><path d="M14 3.5l.5 2M19.5 4.5l-2 2M20.5 10l-2 .5M12 8c1-2 0-3.5-1-4M16 12c2-1 3.5 0 4 1"/>',   // tuba z konfetti (decyzja właściciela 2026-12-21: bez kieliszka)
    look: '<circle cx="12" cy="12" r="9"/><circle cx="8" cy="10" r="1.3"/><circle cx="12" cy="7.5" r="1.3"/><circle cx="16" cy="10" r="1.3"/><path d="M12 21a3 3 0 0 1 0-6h2"/>',
    book: '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M9 7h6M9 11h6"/>',
    menu: '<path d="M4 7h16M4 12h16M4 17h16"/>', out: '<path d="M14 4h5v16h-5"/><path d="M10 8l-4 4 4 4M6 12h10"/>'
  };
  var FLAG = 'quoz_prow';
  // PIN-y paneli prowadzącego (każdy moduł trzyma własny). Nie liczą się dane uczestnika: kod ucznia Q Matury (qm_login)
  // ani PIN uczestnika fiszek (qf_pin) – PIN prowadzącego fiszek to qf_apin.
  function pinKeys() { var out = []; try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (/^(pin|qt_pin|qt_.+_pin|qp_pin|qf_apin|impo_pin|qm_pin|qk_pin|qi_pin|qz_[a-z0-9]{5}_pin)$/.test(k) && localStorage.getItem(k)) out.push(k); } } catch (e) {} return out; }
  function isHost() { try { if (localStorage.getItem(FLAG)) return true; } catch (e) {} return pinKeys().length > 0; }
  // Quiz bliskiej osoby (v2/?q=kod, PIN w kluczu qz_<kod>_pin): na stronach quizu kod z adresu, gdzie indziej ostatni quiz z PIN-em,
  // chyba że to urządzenie właściciela (ma PIN głównego quizu albo tryb prowadzącego).
  function tylkoQuiz() { try { if (localStorage.getItem(FLAG)) return false; } catch (e) {} var k = pinKeys(); return k.length > 0 && k.every(function (x) { return x.indexOf('qz_') === 0; }); }
  function quizKod() {
    if (rel().indexOf('v2/') === 0) { var m = location.search.match(/[?&]q=([a-z0-9]{5})(&|$)/i); if (m) return m[1].toLowerCase(); }
    if (!tylkoQuiz()) return '';
    return pinKeys().pop().split('_')[1];
  }
  function adres(href) {
    var u = new URL(ROOT + href, location.href), q = href.indexOf('v2/') === 0 ? quizKod() : '';
    if (q) u.search = (u.search ? u.search + '&' : '?') + 'q=' + q;
    // ten sam moduł z innym testem (?t=…): link bez parametru zostaje przy bieżącym teście
    else if (u.pathname === location.pathname && !u.search && location.search && !/glosowanie/.test(location.search)) u.search = location.search;
    return u;
  }
  function enterHost() { try { localStorage.setItem(FLAG, '1'); } catch (e) {} refresh(); open(); }
  function logoutAll() { try { localStorage.removeItem('quoz_urz'); } catch (e) {} pinKeys().forEach(function (k) { try { localStorage.removeItem(k); } catch (e) {} }); try { localStorage.removeItem(FLAG); } catch (e) {} location.href = ROOT; }
  function ic(k) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (I[k] || '') + '</svg>'; }
  function rel() { var p = location.pathname; return p.indexOf(ROOT) === 0 ? p.slice(ROOT.length) : p.replace(/^\//, ''); }
  function current() {
    var r = rel(), q = location.search;
    if (r === '' || r === 'index.html') return 'home';
    if (r.indexOf('profil/') === 0) return 'profil';
    if (r.indexOf('podrecznik/') === 0) return 'podr';
    if (r.indexOf('v2/') === 0) return (q.indexOf('glosowanie') >= 0 || location.hash.indexOf('glosowanie') >= 0 || location.hash.indexOf('#historia') === 0) ? 'glos' : 'v2';
    for (var i = 0; i < MODS.length; i++) if (r.indexOf(MODS[i].u.split('?')[0]) === 0) return MODS[i].k;
    return '';
  }
  function hostView() { return /^#(host|admin|tv|sala|gp|historia)/.test(location.hash); }
  // Gdzie pokazać przycisk menu: strona główna i profil – zawsze; widoki prowadzącego – zawsze (bez PIN-u i tak proszą o PIN);
  // widoki uczestnika – tylko na urządzeniu prowadzącego (powrót do panelu). Q Matura ma własne menu, więc tam nic nie dokładamy.
  function wanted() { var c = current(); if (c === 'home' || c === 'profil') return true; if (c === 'podr') return isHost(); if (c === 'matura' || !c) return false; return hostView() || isHost(); }
  function go(href) {
    var u = adres(href);
    // ta sama strona, inna kotwica: adres zmieniamy od razu i przeładowujemy (samo location.href bez kotwicy anulowałby reload)
    if (u.pathname === location.pathname && u.search === location.search) { try { history.pushState(null, '', u.href); } catch (e) { location.href = u.href; return; } location.reload(); }
    else location.href = u.href;
  }
  var css = document.createElement('style');
  css.textContent = [
    '.qn-fab{position:fixed;left:14px;bottom:14px;z-index:60;width:48px;height:48px;border-radius:50%;border:1px solid var(--border,#4A6A8A);background:var(--card,#17395A);color:var(--text,#F4F1EA);display:flex;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.25);transition:opacity .4s}',
    '.qn-fab svg,.qn-bar svg,.qn-pane svg{width:22px;height:22px;flex:none}',
    '.qn-fab.idle{opacity:.18}.qn-fab:hover,.qn-fab:focus{opacity:1}',
    '.qn-bar{display:none}',
    '@media (max-width:759px){html.qn-has .qn-fab{display:none}.qn-bar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:60;background:var(--card,#17395A);border-top:1px solid var(--border,#4A6A8A);padding:4px 4px calc(4px + env(safe-area-inset-bottom));box-shadow:0 -4px 14px rgba(0,0,0,.12)}',
    ' html.qn-has body{padding-bottom:76px!important}',
    ' .qn-bar button{flex:1;background:none;border:0;font:inherit;font-size:11px;color:var(--muted,#C9D6E2);display:flex;flex-direction:column;align-items:center;gap:2px;padding:6px 2px;border-radius:12px;min-height:52px;cursor:pointer}',
    ' .qn-bar button.on{color:var(--accent,#F09A5E);font-weight:700;background:var(--bar,#2C5C8A)}}',
    '.qn-dr{position:fixed;inset:0;z-index:80;display:flex}',
    '.qn-dr .qn-scrim{position:absolute;inset:0;background:rgba(0,0,0,.45);animation:qnf .2s}',
    '.qn-pane{position:relative;width:min(84vw,320px);height:100%;background:var(--card,#17395A);color:var(--text,#F4F1EA);overflow-y:auto;padding:16px 12px calc(16px + env(safe-area-inset-bottom));box-shadow:4px 0 24px rgba(0,0,0,.3);animation:qns .22s ease-out;font-family:Inter,Arial,sans-serif;display:flex;flex-direction:column}',
    '.qn-pane .qn-h{display:flex;align-items:center;justify-content:space-between;padding:4px 8px 10px}.qn-pane .qn-h b{font-size:20px;font-family:"Space Grotesk",Arial,sans-serif}',
    '.qn-pane .qn-h i{font-style:normal;font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--accent,#F09A5E);margin-left:10px}',
    '.qn-pane .qn-x{background:none;border:0;color:inherit;font-size:26px;line-height:1;cursor:pointer;padding:4px 8px}',
    '.qn-it{display:flex;gap:12px;align-items:center;width:100%;background:none;border:0;font:inherit;color:inherit;text-align:left;padding:10px 10px;border-radius:12px;cursor:pointer;font-weight:600;font-size:16px;min-height:44px}',
    '.qn-it:hover{background:var(--bar,#2C5C8A)}.qn-it.on{background:var(--bar,#2C5C8A)}',
    '.qn-g{font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--muted,#C9D6E2);padding:10px 10px 4px}',
    '.qn-sub{display:flex;flex-wrap:wrap;gap:6px;margin:2px 0 8px 44px}',
    '.qn-sub button{background:none;border:1px solid var(--border,#4A6A8A);color:var(--text,#F4F1EA);border-radius:999px;padding:6px 12px;font:inherit;font-size:13px;cursor:pointer;min-height:32px}',
    '.qn-sub button.on{border-color:var(--accent,#F09A5E);color:var(--accent,#F09A5E);font-weight:700}',
    '.qn-pane hr{border:0;border-top:1px solid var(--border,#4A6A8A);margin:8px 6px;width:calc(100% - 12px)}',
    '.qn-sp{flex:1;min-height:8px}',
    '@keyframes qnf{from{opacity:0}}@keyframes qns{from{transform:translateX(-100%)}}',
    '@media print{.qn-fab,.qn-bar{display:none}}'
  ].join('\n');
  function here(href) { var u = adres(href); return u.pathname === location.pathname && u.search === location.search && u.hash === location.hash; }
  function mod(k) { return MODS.filter(function (m) { return m.k === k; })[0]; }
  function item(href, icon, label, on, extra) { return '<button class="qn-it' + (on ? ' on' : '') + '" data-go="' + href + '">' + ic(icon) + '<span>' + label + '</span>' + (extra || '') + '</button>'; }
  function paneHtml() {
    var cur = current(), host = isHost(), tq = host && tylkoQuiz(), h = '';
    h += '<div class="qn-h"><b>QUOZ' + (host ? '<i>prowadzący</i>' : '') + '</b><button class="qn-x" aria-label="Zamknij menu">×</button></div>';
    h += item('', 'home', 'Strona główna', cur === 'home') + '<hr>';
    if (!host) {
      // uczestnik: tylko strony uczestnika, jedna linia na moduł
      h += MODS.map(function (m) { return item(m.u, m.ic, m.n, cur === m.k); }).join('');
    } else {
      // prowadzący: moduł prowadzi do panelu; bieżący moduł rozwija swoje widoki i widok uczestnika
      h += '<div class="qn-g">Prowadzenie</div>';
      h += MODS.filter(function (m) { return !tq || m.k === 'v2' || m.k === 'glos'; }).map(function (m) {
        var on = cur === m.k, s = item(m.h[0][1], m.ic, m.n, on);
        if (on) s += '<div class="qn-sub">' + m.h.filter(function (x) { return x[1] !== 'v2/#gp' || !quizKod(); }).map(function (x) { return '<button data-go="' + x[1] + '"' + (here(x[1]) ? ' class="on"' : '') + '>' + x[0] + '</button>'; }).join('') +
          '<button data-go="' + m.u + '"' + (!hostView() ? ' class="on"' : '') + '>Widok uczestnika</button></div>';
        return s;
      }).join('');
      // prowadzi tylko własny quiz: pozostałe moduły jak dla uczestnika
      if (tq) h += '<div class="qn-g">Pozostałe</div>' + MODS.filter(function (m) { return m.k !== 'v2' && m.k !== 'glos'; }).map(function (m) { return item(m.u, m.ic, m.n, cur === m.k); }).join('');
    }
    h += '<div class="qn-sp"></div><hr>';
    if (host) h += item('podrecznik/', 'book', 'Podręcznik QUOZ', cur === 'podr');
    h += item('profil/', 'look', 'Mój wygląd', cur === 'profil');
    if (host) h += '<button class="qn-it" id="qn-out" title="Usuwa z tego urządzenia zapamiętane PIN-y wszystkich paneli">' + ic('out') + '<span>Wyloguj z paneli</span></button>';
    return h;
  }
  function open() {
    if (document.querySelector('.qn-dr')) return;
    var d = document.createElement('div'); d.className = 'qn-dr';
    d.innerHTML = '<div class="qn-scrim"></div><nav class="qn-pane" role="dialog" aria-label="Menu QUOZ">' + paneHtml() + '</nav>';
    if (!css.parentNode) document.head.appendChild(css);
    document.body.appendChild(d);
    var close = function () { d.remove(); document.removeEventListener('keydown', esc); };
    var esc = function (e) { if (e.key === 'Escape') close(); };
    document.addEventListener('keydown', esc);
    var out = d.querySelector('#qn-out'); if (out) out.onclick = function () { close(); logoutAll(); };
    d.querySelector('.qn-scrim').onclick = close; d.querySelector('.qn-x').onclick = close;
    Array.prototype.forEach.call(d.querySelectorAll('[data-go]'), function (b) { b.onclick = function () { close(); go(b.getAttribute('data-go')); }; });
    var f = d.querySelector('.qn-it.on') || d.querySelector('.qn-x'); if (f) f.focus();
  }
  var fab = null, bar = null, idleT = 0;
  function idle() { if (!fab) return; fab.classList.remove('idle'); clearTimeout(idleT); if (/^#(tv|sala|host)/.test(location.hash) || !hostView() && current() !== 'home' && current() !== 'profil') idleT = setTimeout(function () { fab && fab.classList.add('idle'); }, 3000); }
  // Strona główna: klasa qn-prow pokazuje odnośniki do paneli przy kafelkach; „Wejście dla prowadzących” włącza tryb.
  function homeMarks() {
    var host = isHost(), tq = host && tylkoQuiz(); document.documentElement.classList.toggle('qn-prow', host);
    if (current() === 'home') Array.prototype.forEach.call(document.querySelectorAll('.links'), function (l) {
      var a = l.querySelectorAll('a'), quiz = false;
      Array.prototype.forEach.call(a, function (x) { var h = x.getAttribute('data-h') || x.getAttribute('href'); if (h.indexOf('v2/') !== 0) return; quiz = true; x.setAttribute('data-h', h); x.setAttribute('href', tq ? adres(h).href : h); });
      l.style.display = tq && !quiz ? 'none' : '';
    });
    var door = document.getElementById('qn-door'); if (door && !door.onclick) door.onclick = function (e) { e.preventDefault(); enterHost(); };
  }
  function refresh() { homeMarks(); mount(); }
  function mount() {
    var want = wanted(), host = isHost(), cur = current();
    if (!want) { if (fab) { fab.remove(); fab = null; } if (bar) { bar.remove(); bar = null; } document.documentElement.classList.remove('qn-has'); return; }
    if (!css.parentNode) document.head.appendChild(css);
    if (!fab) {
      fab = document.createElement('button'); fab.className = 'qn-fab'; fab.setAttribute('aria-label', 'Menu QUOZ'); fab.innerHTML = ic('menu'); fab.onclick = open; document.body.appendChild(fab);
      document.addEventListener('mousemove', idle, { passive: true }); document.addEventListener('touchstart', idle, { passive: true });
    }
    if (bar) { bar.remove(); bar = null; }
    // Pasek na dole (telefon) tylko u prowadzącego i nie w widoku uczestnika – tam wystarcza dyskretny przycisk menu.
    if (host && (hostView() || cur === 'home' || cur === 'profil' || cur === 'podr')) {
      var tabs = [['home', 'Start', ''], ['v2', 'Quiz', 'v2/#admin'], ['test', 'Test', 'test/#host'], ['matura', 'Matura', 'matura/#admin']];
      if (tylkoQuiz()) tabs = tabs.slice(0, 2);
      bar = document.createElement('nav'); bar.className = 'qn-bar'; bar.setAttribute('aria-label', 'Nawigacja QUOZ');
      bar.innerHTML = tabs.map(function (t) { var icon = t[0] === 'home' ? 'home' : mod(t[0]).ic; return '<button data-go="' + t[2] + '"' + (cur === t[0] ? ' class="on"' : '') + '>' + ic(icon) + t[1] + '</button>'; }).join('') +
        '<button data-menu>' + ic('menu') + 'Menu</button>';
      Array.prototype.forEach.call(bar.querySelectorAll('[data-go]'), function (b) { b.onclick = function () { go(b.getAttribute('data-go')); }; });
      bar.querySelector('[data-menu]').onclick = open;
      document.body.appendChild(bar); document.documentElement.classList.add('qn-has');
    } else document.documentElement.classList.remove('qn-has');
    idle();
  }
  function start() { refresh(); window.addEventListener('hashchange', refresh); window.addEventListener('storage', refresh); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
  window.QNav = { open: open, mount: mount, isHost: isHost, enter: enterHost };
})();
