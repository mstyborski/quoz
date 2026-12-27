// Q Regaty, etap 1: pamiętnik startów i mapa, na razie tylko dla właściciela (PIN sprawdza serwer).
// Układ i skórki wspólne z nowym QUOZ (nowy/nowy.css, nowy/skorki.css), mapa w mapa.js, serwer: supabase/functions/qregaty.
(function () {
  const $ = (i) => document.getElementById(i), API = (window.QUOZ_API || {}).regaty, MAPA = window.QRMAPA;
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const nz = (s) => String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ł/g, 'l');
  const ls = (k, v) => { try { if (v === undefined) return localStorage.getItem(k) || ''; if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) {} return ''; };
  const ile = (n, a, b, c) => n + ' ' + odm(n, a, b, c), odm = (n, a, b, c) => n === 1 ? a : n % 10 > 1 && n % 10 < 5 && (n % 100 < 10 || n % 100 > 20) ? b : c;
  // PIN jest też w pamięci strony: gdy przeglądarka nie zapisuje danych (pełna pamięć witryny, blokada), logowanie i tak działa.
  let pinS = ls('qr_pin');
  const ustawPin = (p) => { pinS = p || ''; ls(PIN, p || null); };
  const PIN = 'qr_pin', KOPIA = 'qr_dane', SZKIC = 'qr_szkic';

  // ---------- daty ----------
  const MS = ['stycznia', 'lutego', 'marca', 'kwietnia', 'maja', 'czerwca', 'lipca', 'sierpnia', 'września', 'października', 'listopada', 'grudnia'];
  const D = (s) => { const [a, b, c] = s.split('-').map(Number); return new Date(a, b - 1, c); };
  const iso = (d) => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  const dzis = () => iso(new Date()), za = (s) => Math.round((D(s) - D(dzis())) / 864e5);
  const dzien = (s) => D(s).getDate() + ' ' + MS[D(s).getMonth()];
  function zakres(h) {
    const x = D(h.data_od), y = D(h.data_do), r = ' ' + y.getFullYear();
    if (h.data_od === h.data_do) return dzien(h.data_od) + r;
    return (x.getMonth() === y.getMonth() ? x.getDate() + '–' + y.getDate() + ' ' + MS[y.getMonth()] : dzien(h.data_od) + ' – ' + dzien(h.data_do)) + r;
  }
  const lb = (n) => String(n).replace('.', ',');

  // ---------- znaki ----------
  const I = { start: '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>', mapa: '<path d="M12 21c-4-5-6-8-6-11a6 6 0 0 1 12 0c0 3-2 6-6 11z"/><circle cx="12" cy="10" r="2"/>',
    pamietnik: '<path d="M6 4h12v16H6z"/><path d="M9.5 9h5M9.5 13h5"/>', wst: '<path d="M15 5l-7 7 7 7"/>', dal: '<path d="M9 5l7 7-7 7"/>', x: '<path d="M6 6l12 12M18 6L6 18"/>',
    menu: '<path d="M4 7h16M4 12h16M4 17h16"/>', plus: '<path d="M12 5v14M5 12h14"/>' };
  const ic = (k) => `<svg class="ik" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I[k]}</svg>`;
  const Q = '<svg class="qi" viewBox="4 4 40 40" fill="none" aria-hidden="true"><path d="M25 5v26H8z" fill="currentColor"/><path d="M28 11c8 6 11 13 11 20H28z" fill="var(--bt)"/><path d="M5 34h38l-6 8H12z" fill="currentColor"/></svg>';
  const LODKA = '<svg class="lodka" viewBox="0 0 142 126" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.6" aria-hidden="true"><g filter="url(#kr)"><path d="M78 8L74 92" stroke="currentColor"/><path d="M78 10C104 34 116 62 120 88L75 88" stroke="var(--bt)" fill="var(--bt)" fill-opacity=".35"/><path d="M76 20C60 44 44 68 34 86L72 88" stroke="currentColor" fill="#fff" fill-opacity=".25"/><path d="M90 24l-13 4M103 45l-27 5M113 66l-38 4" stroke="var(--bt)" stroke-width="1.6"/><path d="M20 94C44 100 96 100 126 92L116 108C92 113 52 113 34 108Z" stroke="currentColor" fill="currentColor" fill-opacity=".14"/><path d="M4 114c10-6 16 6 26 0s16 6 26 0 16 6 26 0 16 6 26 0 16 6 26 0M22 122c10-5 16 5 26 0s16 5 26 0 16 5 26 0" stroke="currentColor" opacity=".5"/></g></svg>';

  // ---------- dane ----------
  let S = [], N = [], MJ = {}, wczytane = false, bezSieci = '', rok = 'wszystkie', pin = '', zoom = 0, szuk = '', wszyscy = 0;
  function przyjmij(r) {
    S = r.starty; N = r.notatki; MJ = Object.assign({}, MAPA.miejsca); r.miejsca.forEach((m) => { MJ[m.nazwa] = [m.la, m.lo]; });
    wczytane = true;
  }
  // Kopia na urządzeniu pozwala czytać pamiętnik nad wodą bez zasięgu; znika przy wylogowaniu i po odmowie PIN-u.
  function zapamietaj(r) { bezSieci = ''; przyjmij(r); ls(KOPIA, JSON.stringify({ starty: r.starty, notatki: r.notatki, miejsca: r.miejsca, czas: Date.now() })); }
  async function post(o) {
    let r;
    try {
      const q = window.QUOZ_URZ ? QUOZ_URZ(Object.assign({ type: 'admin', pin: pinS }, o)) : o;
      r = await (await fetch(API, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(q) })).json();
    } catch (e) { return { ok: 0, siec: 1, error: 'Brak połączenia z serwerem. Spróbuj ponownie, gdy wróci zasięg.' }; }
    if (!r.ok && !r.error) r.error = 'Serwer Regat nie odpowiada prawidłowo' + (r.code ? ' (' + r.code + ')' : '') + '. Spróbuj ponownie za chwilę.';
    if (r.ok && r.starty) zapamietaj(r);
    if (!r.ok && r.error === 'pin') { wyczysc(); zamknij(true); rysuj('PIN jest błędny albo został zmieniony.'); }
    return r;
  }
  function wyczysc() { pinS = ''; [PIN, KOPIA, SZKIC].forEach((k) => ls(k, null)); S = []; N = []; wczytane = false; bezSieci = ''; }
  async function odswiez() {
    const r = await post({ op: 'load' });
    if (r.ok) return rysuj();
    if (r.error === 'pin') return;
    if (!wczytane) { try { const k = JSON.parse(ls(KOPIA)); przyjmij(k); bezSieci = new Date(k.czas).toLocaleString('pl-PL', { day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' }); } catch (e) {} }
    rysuj(wczytane ? '' : r.error);
  }

  const byl = (h) => h.data_do < dzis() || !!h.miejsce, pp = (h) => !!h.ranga;   // Mistrzostwa Polski też liczą się do Pucharu
  const kl = (m) => !m ? '' : m === 1 ? 'p1' : m <= 3 ? 'p3' : '';
  const ja = () => { const c = {}; S.forEach((h) => { if (h.rola === 'sternik' && h.sternik) c[h.sternik] = (c[h.sternik] || 0) + 1; }); return Object.keys(c).sort((a, b) => c[b] - c[a])[0] || ''; };
  const sklad = (h) => [h.sternik, ...h.zaloga].filter(Boolean);
  const ludzie = () => { const c = {}, m = ja(); S.forEach((h) => new Set(sklad(h)).forEach((n) => { if (n !== m) c[n] = (c[n] || 0) + 1; })); return Object.entries(c).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0], 'pl')); };
  const lata = () => [...new Set(S.map((h) => h.data_od.slice(0, 4)))].sort().reverse();

  // ---------- wspólne fragmenty ----------
  const naglowek = (t, wst) => `<div class="top">${wst ? `<button class="wst" data-a="wstecz" aria-label="Wróć">${ic('wst')}</button>` : Q}<h2>${t}</h2><button class="wst pr" data-a="menu" aria-label="Więcej">${ic('menu')}</button></div>`;
  const wS = (h, i) => `<a class="w ${i ? '' : 'p'}" href="#start/${h.id}"><span class="mce ${byl(h) ? kl(h.miejsce) : 'pl'}">${byl(h) ? h.miejsce || '?' : D(h.data_od).getDate()}</span><span class="g"><b>${esc(h.nazwa)}</b><small>${esc([h.miejscowosc, zakres(h)].filter(Boolean).join(', '))}${!byl(h) ? ' · w planie' : h.miejsce ? h.liczba_zalog ? ' · ' + ile(h.liczba_zalog, 'załoga', 'załogi', 'załóg') : '' : ' · wynik do uzupełnienia'}</small></span>${ic('dal')}</a>`;
  const POZ = { ja: 'tylko dla mnie', zaloga: 'dla załogi', sekcja: 'dla sekcji' };
  function wN(n, ze) {
    const h = ze && n.start && S.find((x) => x.id === n.start);
    return `<button class="nt" data-a="notatka:${n.id}"><small>${dzien(n.data)} ${n.data.slice(0, 4)}${h ? ', ' + esc(h.nazwa) : ''} · ${POZ[n.poziom]}</small>${esc(n.tresc)}</button>`;
  }

  // ---------- ekrany ----------
  const E = {
    start() {
      const plan = S.filter((h) => !byl(h)), x = plan[0], P = S.filter((h) => byl(h) && pp(h)), ost = S.filter(byl).pop();
      const brak = S.filter((h) => byl(h) && (!h.miejsce || !h.zaloga.length)).reverse(), nt = N.slice(-3).reverse();
      let g;
      if (x) {
        const n = za(x.data_od);
        g = `<div class="licz">${n > 0 ? `<strong>${n}</strong><span>${odm(n, 'dzień', 'dni', 'dni')}<br>do startu</span>` : `<strong style="font-size:54px">${n ? 'Trwają' : 'Dziś'}</strong>`}</div><p class="naz">${esc(x.nazwa)}</p><small>${esc([zakres(x), x.miejscowosc].filter(Boolean).join(', '))}</small><a class="go" href="#start/${x.id}">Zobacz szczegóły</a>`;
      } else {
        g = `<div class="licz"><strong>${P.length}</strong><span>${odm(P.length, 'start', 'starty', 'startów')}<br>w Pucharze<br>Polski</span></div><p class="naz">${S.length ? 'Nie wpisano jeszcze następnych regat.' : 'Pamiętnik jest pusty.'}</p><button class="go" data-a="${S.length ? 'nowy:plan' : 'plik'}">${S.length ? 'Dodaj następne regaty' : 'Wczytaj starty z pliku'}</button>${S.length ? '' : '<button class="go dr" data-a="nowy">Dodaj pierwszy start</button>'}`;
      }
      return `<header class="hero">${LODKA}${naglowek('Regaty')}${g}</header><div class="dwie"><div>
        ${plan.length > 1 ? `<section class="sec"><h3>Dalej w planie</h3>${plan.slice(1, 5).map(wS).join('')}</section>` : ''}
        ${ost ? `<section class="sec"><h3>Ostatni start</h3>${wS(ost)}</section>` : ''}
        ${S.length ? `<section class="sec"><button class="go dr" data-a="nowy">Dodaj start</button><button class="go dr" data-a="notatka">Zapisz notatkę</button></section>` : ''}</div><div>
        ${nt.length ? `<section class="sec"><h3>Ostatnie notatki</h3>${nt.map((n) => wN(n, 1)).join('')}</section>` : ''}
        ${brak.length ? `<section class="sec"><h3>Do uzupełnienia</h3>${brak.slice(0, 5).map((h, i) => `<button class="w ${i ? '' : 'p'}" data-a="popraw:${h.id}"><span class="g"><b>${esc(h.nazwa)}</b><small>${zakres(h)} · brakuje: ${[h.miejsce ? '' : 'wyniku', h.zaloga.length ? '' : 'załogi'].filter(Boolean).join(' i ')}</small></span>${ic('dal')}</button>`).join('')}${brak.length > 5 ? `<small>Oraz ${ile(brak.length - 5, 'inny start', 'inne starty', 'innych startów')}.</small>` : ''}</section>` : ''}</div></div>`;
    },
    mapa() {
      const L = rok === 'wszystkie' ? S : S.filter((h) => h.data_od.startsWith(rok)), G = {}, bez = new Set();
      L.forEach((h) => { if (!h.miejscowosc) return; if (!MJ[h.miejscowosc]) { bez.add(h.miejscowosc); return; } (G[h.miejscowosc] = G[h.miejscowosc] || []).push(h); });
      if (!G[pin]) { pin = ''; zoom = 0; }
      const ks = Object.keys(G).sort((a, b) => G[b].length - G[a].length || a.localeCompare(b, 'pl')), LL = pin ? G[pin].slice().reverse() : [], ns = ks.reduce((a, k) => a + G[k].length, 0);
      return `<header class="hero" style="border-radius:0">${naglowek('Mapa startów')}</header><div class="ch" role="group" aria-label="Sezon">${['wszystkie', ...lata()].map((r) => `<button data-a="rok:${r}" aria-pressed="${r === rok}">${r === 'wszystkie' ? 'Wszystkie' : r}</button>`).join('')}</div>
        <div class="dwie"><div class="mapw">${mapa(G)}${pin ? `<button class="zoom" data-a="zoom">${zoom ? 'Cała Polska' : 'Przybliż'}</button>` : ''}</div>
        <section class="sec">${pin ? `<h3 id="mt">${esc(pin)}: ${ile(LL.length, 'start', 'starty', 'startów')}</h3>${LL.map(wS).join('')}<button class="go dr" data-a="punkt:">Pokaż wszystkie miejsca</button>`
          : `<h3>${ile(ns, 'start', 'starty', 'startów')} w ${ks.length} ${ks.length === 1 ? 'miejscu' : 'miejscach'}</h3>${ks.length ? '<small>Dotknij punktu na mapie albo wybierz miejsce z listy. Większy punkt oznacza więcej startów, a wyróżniony kolorem co najmniej jedno zwycięstwo.</small>' : ''}
          ${bez.size ? `<h3 style="margin-top:16px">Miejsca bez położenia</h3>${[...bez].map((k, i) => `<button class="w ${i ? '' : 'p'}" data-a="wskaz:${esc(k)}"><span class="g"><b>${esc(k)}</b><small>wskaż punkt na mapie</small></span>${ic('dal')}</button>`).join('')}<h3 style="margin-top:16px">Na mapie</h3>` : ''}
          ${ks.map((k, i) => { const m = G[k].filter((h) => h.miejsce).map((h) => h.miejsce); return `<button class="w ${i ? '' : 'p'}" data-a="punkt:${esc(k)}"><span class="g"><b>${esc(k)}</b><small>${m.length ? 'najlepszy wynik: ' + Math.min(...m) + '. miejsce' : 'bez wyniku'}</small></span><small>${ile(G[k].length, 'start', 'starty', 'startów')}</small></button>`; }).join('')}`}</section></div>`;
    },
    pamietnik() {
      const P = S.filter((h) => byl(h) && pp(h)), w = P.filter((h) => h.miejsce === 1).length, p = P.filter((h) => h.miejsce && h.miejsce <= 3).length, W = P.filter((h) => h.miejsce && h.liczba_zalog), Y = [...new Set(W.map((h) => h.data_od.slice(0, 4)))];
      return `<header class="hero">${naglowek('Pamiętnik startów')}<input class="sf" id="sf" type="search" placeholder="Regaty, miejsce, osoba, treść notatki" aria-label="Szukaj w pamiętniku" autocomplete="off" value="${esc(szuk)}"></header>
        <div id="wyn">${szuk ? znalezione() : `<section class="sec"><div class="kk" style="padding-top:0"><div><b>${P.length}</b><small>${odm(P.length, 'start', 'starty', 'startów')} w Pucharze Polski</small></div><div><b>${w}</b><small>${odm(w, 'zwycięstwo', 'zwycięstwa', 'zwycięstw')}</small></div><div><b>${p}</b><small>razy na podium</small></div></div>
        ${W.length > 2 ? `<div class="pas" role="img" aria-label="Miejsca w kolejnych startach: im wyższy słupek, tym lepsze miejsce w stosunku do liczby załóg">${W.map((h) => `<i class="${kl(h.miejsce)}" style="height:${(100 * (h.liczba_zalog - h.miejsce + 1) / h.liczba_zalog).toFixed(1)}%" title="${esc(h.nazwa)} ${h.data_od.slice(0, 4)}: ${h.miejsce}. z ${h.liczba_zalog}"></i>`).join('')}</div><div class="lata" aria-hidden="true">${Y.map((y) => `<span style="flex:${W.filter((h) => h.data_od.startsWith(y)).length} 1 0">’${y.slice(2)}</span>`).join('')}</div><small>Starty w Pucharze Polski i mistrzostwach. Im wyższy słupek, tym lepsze miejsce w stosunku do liczby załóg. Wyróżnione kolorem to zwycięstwa.</small>` : ''}
        <button class="go dr" data-a="nowy">Dodaj start</button></section><div class="dwie"><div>${sezony(S, N.filter((n) => !n.start))}</div><div>${zaloga()}</div></div>`}</div>`;
    },
    karta(id) {
      const h = S.find((x) => x.id === +id); if (!h) return `<header class="hero">${naglowek('Start', 1)}</header><section class="sec"><p>Tego startu nie ma w pamiętniku.</p></section>`;
      const nt = N.filter((n) => n.start === h.id), inne = S.filter((x) => x.miejscowosc && x.miejscowosc === h.miejscowosc && x !== h && x.data_od < h.data_od).reverse(), sn = inne.flatMap((x) => N.filter((n) => n.start === x.id));
      const n = za(h.data_od), wy = h.wyscigi ? h.wyscigi.split(', ') : [], URL_ = /^https?:\/\//.test(h.zrodlo) ? h.zrodlo : '';
      const inf = [['Klasa', h.klasa], ['Akwen', h.akwen], ['Przystań', h.przystan], ['Numer na żaglu', h.nr_zagla], ['Punkty do Pucharu', h.punkty_pp == null ? '' : lb(h.punkty_pp) + (h.odrzucone === 'tak' ? ', wynik odrzucony' : '')], ['Skład według', h.zrodlo_zalogi]].filter((x) => x[1]);
      return `<header class="hero">${naglowek((byl(h) ? 'Start ' : 'Plan ') + h.data_od.slice(0, 4), 1)}</header><div class="dwie"><div>
        <section class="sec"><div style="display:flex;gap:16px;align-items:center"><span class="mce d ${byl(h) ? kl(h.miejsce) : 'pl'}">${byl(h) ? h.miejsce ? h.miejsce + '.' : '?' : Math.max(n, 0)}</span><span><b style="font-size:19px;line-height:1.25;display:block">${esc(h.nazwa)}</b><small>${esc([h.miejscowosc, zakres(h)].filter(Boolean).join(', '))}<br>${!byl(h) ? n > 0 ? 'za ' + ile(n, 'dzień', 'dni', 'dni') : 'regaty trwają' : h.miejsce ? h.liczba_zalog ? 'na ' + ile(h.liczba_zalog, 'załogę', 'załogi', 'załóg') : '' : 'wynik do uzupełnienia'}${h.ranga === 'MP' ? '<br>Mistrzostwa Polski' : ''}</small></span></div></section>
        ${wy.length ? `<section class="sec"><h3>Wyścigi</h3><div class="wys">${wy.map((x) => { const o = x[0] === '(', t = x.replace(/[()]/g, ''); return `<span class="${o ? 'od' : t === '1' ? 'p1' : ''}"${o ? ' title="wynik odrzucony"' : ''}>${t}</span>`; }).join('')}</div>${/\(/.test(h.wyscigi) ? '<small>Przekreślone wyniki odrzucono.</small>' : ''}</section>` : ''}
        <section class="sec"><h3>Załoga</h3>${sklad(h).length ? `<div class="lista">${sklad(h).map((o, i) => `<button data-a="osoba:${esc(o)}">${esc(o)}${h.sternik && !i ? ' <small style="display:inline">ster</small>' : ''}</button>`).join('')}</div>` : '<p>Skład nie jest wpisany.</p>'}</section>
        ${inf.length || h.uwagi || URL_ ? `<section class="sec"><h3>Szczegóły</h3><dl class="info">${inf.map((x) => `<dt>${x[0]}</dt><dd>${esc(x[1])}</dd>`).join('')}</dl>${h.uwagi ? `<p style="margin-top:10px;white-space:pre-line">${esc(h.uwagi)}</p>` : ''}${URL_ ? `<p style="margin-top:10px"><a href="${esc(URL_)}" target="_blank" rel="noopener noreferrer">Protokół wyników</a></p>` : ''}</section>` : ''}</div><div>
        <section class="sec"><h3>Notatki</h3>${nt.map((x) => wN(x)).join('')}<button class="go" data-a="notatka::${h.id}">${nt.length ? 'Dodaj notatkę' : 'Zapisz pierwszą notatkę'}</button></section>
        ${inne.length ? `<section class="sec"><h3>Wcześniej w tym miejscu</h3>${sn.map((x) => wN(x, 1)).join('')}${inne.map(wS).join('')}</section>` : ''}
        <section class="sec">${h.miejscowosc ? `<button class="go dr" data-a="namapie:${esc(h.miejscowosc)}">Pokaż na mapie</button>` : ''}<button class="go dr" data-a="popraw:${h.id}">Popraw dane startu</button></section></div></div>`;
    }
  };
  function sezony(L, W) {
    const Y = [...new Set([...L.map((h) => h.data_od.slice(0, 4)), ...W.map((n) => n.data.slice(0, 4))])].sort().reverse();
    return Y.map((y) => {
      const w = [...L.filter((h) => h.data_od.startsWith(y)).map((h) => [h.data_od, h]), ...W.filter((n) => n.data.startsWith(y)).map((n) => [n.data, 0, n])].sort((a, b) => a[0] < b[0] ? 1 : -1);
      return `<section class="sec"><h3>${y}</h3>${w.map((x, i) => x[1] ? wS(x[1], i) : wN(x[2])).join('')}</section>`;
    }).join('');
  }
  function zaloga() {
    const L = ludzie(); if (!L.length) return '';
    return `<section class="sec"><h3>Najczęściej w załodze</h3>${(wszyscy ? L : L.slice(0, 6)).map(([n, k], i) => `<button class="w ${i ? '' : 'p'}" style="min-height:48px" data-a="osoba:${esc(n)}"><span class="g"><b>${esc(n)}</b></span><small>${ile(k, 'start', 'starty', 'startów')}</small></button>`).join('')}${L.length > 6 ? `<button class="go dr" data-a="wszyscy">${wszyscy ? 'Pokaż tylko najczęstszych' : `Pokaż wszystkich (${L.length})`}</button>` : ''}</section>`;
  }
  function znalezione() {
    const w = nz(szuk).split(/\s+/).filter(Boolean), t = (x) => { const s = nz(x); return w.every((k) => s.includes(k)); };
    const L = S.filter((h) => t([h.nazwa, h.miejscowosc, h.akwen, h.przystan, h.klasa, h.sternik, h.zaloga.join(' '), h.uwagi, h.data_od.slice(0, 4), h.nr_zagla].join(' '))), W = N.filter((n) => t(n.tresc));
    return L.length || W.length ? `<section class="sec"><small>${[L.length ? ile(L.length, 'start', 'starty', 'startów') : '', W.length ? ile(W.length, 'notatka', 'notatki', 'notatek') : ''].filter(Boolean).join(', ')}</small></section>${W.length ? `<section class="sec"><h3>Notatki</h3>${W.slice().reverse().map((n) => wN(n, 1)).join('')}</section>` : ''}${sezony(L, [])}` : '<section class="sec"><p>Nic nie pasuje do wpisanych słów.</p></section>';
  }

  // ---------- mapa ----------
  function mapa(G) {
    const xy = (k) => MAPA.xy(MJ[k][0], MJ[k][1]), c = pin ? xy(pin) : null, s = zoom && c ? .45 : 1, vb = zoom && c ? `${c[0] - 75} ${c[1] - 68} 150 137` : '0 8 434 396';
    const pk = Object.keys(G).sort((a, b) => (a === pin) - (b === pin) || G[b].length - G[a].length).map((k) => {
      const [x, y] = xy(k), r = (5 + 2.2 * Math.sqrt(G[k].length)) * s, z = G[k].some((h) => h.miejsce === 1), p = G[k].every((h) => !byl(h));
      return `<g data-a="punkt:${esc(k)}" role="button" tabindex="0" aria-label="${esc(k)}, ${ile(G[k].length, 'start', 'starty', 'startów')}"><circle cx="${x}" cy="${y}" r="${14 * s}" fill="transparent"/><circle cx="${x}" cy="${y}" r="${r}" fill="${p ? 'var(--lad)' : z ? 'var(--bt)' : 'var(--mu)'}" stroke="${k === pin ? 'var(--tx)' : p ? 'var(--bt)' : 'var(--lad)'}" stroke-width="${(k === pin || p ? 3 : 1.5) * s}"/></g>`;
    }).join('');
    const et = c ? `<text x="${c[0]}" y="${c[1] - 15 * s}" text-anchor="${c[0] < 50 ? 'start' : c[0] > 385 ? 'end' : 'middle'}" style="font-size:${15 * s}px;stroke-width:${4 * s}px">${esc(pin)}</text>` : '';
    return `<svg class="map" viewBox="${vb}" role="group" aria-label="Mapa Polski ze startami"><path class="ob" d="${MAPA.ob}"/><path class="pl" d="${MAPA.pl}"/>${pk}${et}</svg>`;
  }

  // ---------- okna ----------
  // Okno z niezapisanymi zmianami nie zamyka się od przypadkowego dotknięcia: najpierw pyta.
  let brudne = false;
  const okno = (h) => { const d = $('dlg'); d.innerHTML = h; brudne = false; if (!d.open) d.showModal(); d.scrollTop = 0; };
  const hd = (t) => `<div class="hd"><h2>${t}</h2><button class="x" data-a="zamknij" aria-label="Zamknij">${ic('x')}</button></div>`;
  function zamknij(na) {
    const d = $('dlg'); if (!d.open) return;
    if (brudne && !na) { const e = d.querySelector('.err'); if (e) { e.hidden = false; e.innerHTML = 'Zmiany nie są zapisane. <button type="button" class="go dr" data-a="odrzuc" style="width:100%;margin-top:8px">Zamknij bez zapisywania</button>'; e.scrollIntoView({ block: 'nearest' }); } return; }
    brudne = false; d.close(); d.innerHTML = '';
  }
  let tz; const toast = (t) => { const e = $('toast'); e.textContent = t; e.hidden = false; clearTimeout(tz); tz = setTimeout(() => { e.hidden = true; }, 3500); };
  const blad = (t) => { const e = $('dlg').querySelector('.err'); if (e) { e.hidden = false; e.textContent = t; e.scrollIntoView({ block: 'nearest' }); } };
  const pole = (id, n, v, at, pod) => `<label>${n}<input id="${id}" name="${id}" value="${esc(v)}" autocomplete="off" ${at || ''}>${pod ? `<small>${pod}</small>` : ''}</label>`;
  const wybor = (id, n, v, o) => `<label>${n}<select id="${id}" name="${id}">${o.map((x) => `<option value="${x[0]}"${x[0] === v ? ' selected' : ''}>${x[1]}</option>`).join('')}</select></label>`;
  const dl = (id, l) => `<datalist id="${id}">${[...new Set(l.filter(Boolean))].sort((a, b) => a.localeCompare(b, 'pl')).map((x) => `<option value="${esc(x)}">`).join('')}</datalist>`;

  function oStart(id, plan) {
    const ost = S.filter((x) => pp(x)).pop(), h = id ? S.find((x) => x.id === id) : { data_od: '', data_do: '', nazwa: '', miejscowosc: '', klasa: ost ? ost.klasa : 'Omega Sport', ranga: 'PP', rola: 'sternik', sternik: ja(), zaloga: [], miejsce: '', liczba_zalog: '', wyscigi: '', akwen: '', przystan: '', nr_zagla: ost ? ost.nr_zagla : '', punkty_pp: '', odrzucone: '', zrodlo: '', zrodlo_zalogi: '', uwagi: '' };
    if (!h) return;
    okno(hd(id ? 'Popraw start' : plan ? 'Następne regaty' : 'Nowy start') + `<form data-f="start" data-id="${id || ''}" novalidate>
      <div class="f col">${pole('nazwa', 'Nazwa regat', h.nazwa, 'maxlength="160"')}</div>
      <div class="f dwa">${pole('data_od', 'Od', h.data_od, 'type="date"')}${pole('data_do', 'Do', h.data_do, 'type="date"')}</div>
      <div class="f col">${pole('miejscowosc', 'Miejscowość', h.miejscowosc, 'maxlength="80" list="l_m"')}</div>
      <div class="f dwa">${pole('miejsce', 'Zajęte miejsce', h.miejsce, 'inputmode="numeric"')}${pole('liczba_zalog', 'Liczba załóg', h.liczba_zalog, 'inputmode="numeric"')}</div>
      <div class="f col">${pole('wyscigi', 'Miejsca w wyścigach', h.wyscigi, 'autocapitalize="characters"', 'Po przecinku, odrzucone w nawiasach: 1, (7), DNF')}</div>
      <div class="f dwa">${wybor('rola', 'Moja rola', h.rola, [['sternik', 'sternik'], ['załogant', 'załogant']])}${pole('sternik', 'Sternik', h.sternik, 'maxlength="60" list="l_o"')}</div>
      <div class="f col">${pole('zaloga', 'Załoga', h.zaloga.join(', '), '', 'Imiona i nazwiska po przecinku, bez sternika')}</div>
      <details ${id && (h.akwen || h.przystan || h.zrodlo) ? 'open' : ''}><summary>Więcej szczegółów</summary>
      <div class="f dwa">${pole('klasa', 'Klasa', h.klasa, 'maxlength="60" list="l_k"')}${wybor('ranga', 'Rodzaj regat', h.ranga, [['PP', 'Puchar Polski'], ['MP', 'Mistrzostwa Polski'], ['', 'inne']])}</div>
      <div class="f dwa">${pole('akwen', 'Akwen', h.akwen, 'maxlength="80"')}${pole('przystan', 'Przystań', h.przystan, 'maxlength="120"')}</div>
      <div class="f dwa">${pole('nr_zagla', 'Numer na żaglu', h.nr_zagla, 'maxlength="20"')}${pole('punkty_pp', 'Punkty do Pucharu', h.punkty_pp == null ? '' : lb(h.punkty_pp), 'inputmode="decimal"')}</div>
      <div class="f dwa">${wybor('odrzucone', 'Wynik w Pucharze', h.odrzucone, [['', 'nie wiadomo'], ['nie', 'zaliczony'], ['tak', 'odrzucony']])}${pole('zrodlo_zalogi', 'Źródło składu', h.zrodlo_zalogi, 'maxlength="80"')}</div>
      <div class="f col">${pole('zrodlo', 'Adres protokołu wyników', h.zrodlo, 'type="url" inputmode="url"')}</div>
      <div class="f col"><label>Uwagi<textarea id="uwagi" name="uwagi" rows="2" maxlength="1000">${esc(h.uwagi)}</textarea></label></div></details>
      ${dl('l_m', [...Object.keys(MJ), ...S.map((x) => x.miejscowosc)])}${dl('l_o', S.flatMap(sklad))}${dl('l_k', S.map((x) => x.klasa))}
      <div class="stopka"><div class="err" hidden role="alert"></div><button class="go wide">Zapisz</button></div>${id ? `<button type="button" class="gr" data-a="usun:${id}">Usuń start z pamiętnika</button>` : ''}</form>`);
  }
  function oNotatka(id, st) {
    let n = id ? N.find((x) => x.id === id) : null;
    if (id && !n) return;
    const h = S.find((x) => x.id === (n ? n.start : st)); let sz = null;
    if (!n) { try { sz = JSON.parse(ls(SZKIC)); } catch (e) {} if (sz && (sz.start || 0) !== (st || 0)) sz = null; }
    n = n || { data: h && byl(h) ? h.data_do : dzis(), tresc: sz ? sz.tresc : '', poziom: 'ja', start: st || null };
    okno(hd(id ? 'Notatka' : 'Nowa notatka') + `<form data-f="notatka" data-id="${id || ''}" data-start="${n.start || ''}" novalidate>${h ? `<p style="margin:4px 0 0">${esc(h.nazwa)}, ${zakres(h)}</p>` : ''}
      <div class="f col"><label>Treść<textarea id="tresc" name="tresc" rows="7" maxlength="5000" placeholder="Wiatr, prąd, ustawienia, wnioski na następny raz">${esc(n.tresc)}</textarea></label>${sz ? '<small>Przywrócono niezapisaną treść.</small>' : ''}</div>
      <div class="f dwa">${pole('data', 'Dzień', n.data, 'type="date"')}${wybor('poziom', 'Dla kogo', n.poziom, [['ja', 'tylko dla mnie'], ['zaloga', 'dla załogi'], ['sekcja', 'dla sekcji']])}</div>
      <small>Dziś cały pamiętnik widzi tylko właściciel. Wybór zacznie działać, gdy dostęp dostanie załoga i sekcja.</small>
      <div class="stopka"><div class="err" hidden role="alert"></div><button class="go wide">Zapisz notatkę</button></div>${id ? `<button type="button" class="gr" data-a="usunN:${id}">Usuń notatkę</button>` : ''}</form>`);
    if (!id) $('tresc').focus();
  }
  function oOsoba(o) {
    const L = S.filter((h) => sklad(h).includes(o)).reverse(); if (!L.length) return;
    okno(hd(esc(o)) + `<small>${ile(L.length, 'wspólny start', 'wspólne starty', 'wspólnych startów')}</small><div style="margin-top:8px">${L.map(wS).join('')}</div>
      <details><summary>Popraw pisownię albo usuń</summary><form data-f="osoba" data-id="${esc(o)}" novalidate><div class="f col">${pole('na', 'Imię i nazwisko', o, 'maxlength="60"', 'Zmiana obejmie wszystkie starty tej osoby.')}</div><div class="err" hidden role="alert"></div><button class="go wide">Zapisz</button>
      <button type="button" class="go dr wide" data-a="csvO:${esc(o)}">Pobierz starty tej osoby</button><button type="button" class="gr" data-a="usunO:${esc(o)}">Usuń osobę ze wszystkich startów</button></form></details>`);
  }
  function oWskaz(k) {
    let p = MJ[k] ? MAPA.xy(MJ[k][0], MJ[k][1]) : null, bl = null;
    const rys = () => {
      const s = bl ? .4 : 1, vb = bl ? `${bl[0] - 70} ${bl[1] - 64} 140 128` : '0 8 434 396';
      const zn = Object.keys(MJ).map((n) => [n, MAPA.xy(MJ[n][0], MJ[n][1])]).filter((x) => bl && Math.abs(x[1][0] - bl[0]) < 70 && Math.abs(x[1][1] - bl[1]) < 64);
      const nap = [], wolne = (x) => { const r = [x[1][0], x[1][1] - 3, x[1][0] + 4 + x[0].length * 3, x[1][1] + 3]; if (r[2] > bl[0] + 69 || nap.some((q) => r[0] < q[2] && r[2] > q[0] && r[1] < q[3] && r[3] > q[1])) return false; nap.push(r); return true; };   // bez nakładających się napisów
      $('wm').innerHTML = `<svg class="map" id="wsvg" viewBox="${vb}" aria-label="Mapa do wskazania miejsca"><path class="ob" d="${MAPA.ob}"/><path class="pl" d="${MAPA.pl}"/>${zn.map((x) => `<circle cx="${x[1][0]}" cy="${x[1][1]}" r="1.4" fill="var(--mu)"/>${!wolne(x) ? '' : `<text x="${x[1][0] + 2.5}" y="${x[1][1] + 2}" style="font-size:5.5px;stroke-width:1.5px;font-weight:500">${esc(x[0])}</text>`}`).join('')}${p ? `<circle cx="${p[0]}" cy="${p[1]}" r="${7 * s}" fill="var(--bt)" stroke="var(--tx)" stroke-width="${2 * s}"/>` : ''}</svg>${bl ? '<button class="zoom" type="button" id="wod">Cała Polska</button>' : ''}`;
      $('wsvg').onclick = (e) => {
        const v = $('wsvg'), m = v.getScreenCTM().inverse(), q = new DOMPoint(e.clientX, e.clientY).matrixTransform(m); p = [q.x, q.y]; brudne = true;
        if (!bl) bl = p.slice();
        rys();
      };
      if ($('wod')) $('wod').onclick = (e) => { e.stopPropagation(); bl = null; rys(); };
    };
    okno(hd(esc(k)) + `<p style="margin:4px 0 0">Dotknij mapy w pobliżu tej miejscowości, a po przybliżeniu wskaż dokładniejsze miejsce.</p><div class="mapw" id="wm"></div><div class="err" hidden role="alert"></div><button class="go wide" id="wz">Zapisz położenie</button>`);
    rys();
    $('wz').onclick = async () => {
      if (!p) return blad('Najpierw dotknij mapy.');
      const g = MAPA.geo(p[0], p[1]); await wyslij($('wz'), { op: 'miejsce', nazwa: k, la: +g[0].toFixed(4), lo: +g[1].toFixed(4) }, 'Zapisano położenie.');
    };
  }
  const SK = { dzienna: 'Dzienna', notatki: 'Notatki', tablica: 'Tablica', morska: 'Morska', nokturn: 'Nokturn', daltonizm: 'Bezpieczna dla daltonistów', stokrotki: 'Stokrotki', maki: 'Maki', japonia: 'Japonia', misa: 'Misa tybetańska', alhambra: 'Alhambra' };
  const oMenu = () => { const s = document.documentElement.dataset.sk; okno(hd('Więcej') + `<div class="menu" style="margin-top:8px"><button data-a="nowy">Dodaj start</button><button data-a="notatka">Zapisz notatkę</button><button data-a="plik">Wczytaj starty z pliku</button>${S.length ? '<button data-a="csvS">Pobierz starty (CSV)</button>' : ''}${N.length ? '<button data-a="csvN">Pobierz notatki (CSV)</button>' : ''}<a href="../nowy/">Przejdź do QUOZ</a></div>
      <div class="f col"><span>Skórka</span><div class="chips">${Object.keys(SK).map((k) => `<button data-a="skin:${k}" class="${s === k ? 'on' : ''}" aria-pressed="${s === k}">${SK[k]}</button>`).join('')}</div></div><button class="gr" data-a="wyloguj">Wyloguj na tym urządzeniu</button><small style="text-align:center">Wylogowanie usuwa z urządzenia PIN i kopię pamiętnika.</small>`); };

  // ---------- pliki ----------
  const KOL = ['klucz', 'data_od', 'data_do', 'nazwa', 'miejscowosc', 'akwen', 'przystan', 'klasa', 'ranga', 'rola', 'sternik', 'zaloga', 'zrodlo_zalogi', 'miejsce', 'liczba_zalog', 'wyscigi', 'nr_zagla', 'punkty_pp', 'odrzucone', 'zrodlo', 'uwagi'];
  const kom = (v) => { const s = Array.isArray(v) ? v.join(', ') : v == null ? '' : String(v); return /[;"\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; };
  function pobierz(nazwa, kol, w) {
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + [kol.join(';'), ...w.map((x) => kol.map((k) => kom(x[k])).join(';'))].join('\r\n') + '\r\n'], { type: 'text/csv;charset=utf-8' }));
    a.download = nazwa; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
  }
  function csv(t) {   // średnik, przecinek albo tabulator; pola w cudzysłowach mogą zawierać separator i nowy wiersz
    t = t.replace(/^\ufeff/, ''); const l1 = t.split(/\r?\n/, 1)[0], sep = [';', '\t', ','].sort((a, b) => l1.split(b).length - l1.split(a).length)[0];
    const R = []; let r = [], p = '', c = false;
    for (let i = 0; i < t.length; i++) {
      const z = t[i];
      if (c) { if (z !== '"') p += z; else if (t[i + 1] === '"') { p += '"'; i++; } else c = false; } else if (z === '"' && !p) c = true;
      else if (z === sep) { r.push(p); p = ''; } else if (z === '\n') { r.push(p.replace(/\r$/, '')); R.push(r); r = []; p = ''; } else p += z;
    }
    if (p || r.length) { r.push(p.replace(/\r$/, '')); R.push(r); }
    const g = (R.shift() || []).map((x) => x.trim().toLowerCase());
    return { g, w: R.filter((x) => x.some((y) => y.trim())).map((x) => Object.fromEntries(g.map((k, i) => [k, (x[i] || '').trim()]))) };
  }
  // Nazwy kolumn z pliku; „flota” i „zrodlo_wyscigow” występują w plikach z historią klasy Omega.
  function wiersze(t) {
    const { g, w } = csv(t), b = ['klucz', 'data_od', 'nazwa'].filter((k) => !g.includes(k));
    if (b.length) return { error: 'W pierwszym wierszu pliku brakuje nazw kolumn: ' + b.join(', ') + '.' };
    return { w: w.map((x) => {
      const o = {}; KOL.forEach((k) => { if (x[k]) o[k] = x[k]; });
      if (!o.klasa && x.flota) o.klasa = 'Omega ' + x.flota; if (!o.zrodlo && /^https?:/.test(x.zrodlo_wyscigow || '')) o.zrodlo = x.zrodlo_wyscigow; if (!o.data_do) o.data_do = o.data_od;
      return o;
    }) };
  }
  let plik = null;
  function oPlik() {
    plik = null;
    okno(hd('Wczytaj starty') + `<p style="margin:6px 0 0">Plik CSV z nazwami kolumn w pierwszym wierszu. Starty rozpoznaje kolumna „klucz”: nowe zostaną dopisane, a w istniejących uzupełnią się puste pola.</p>
      <div class="f col"><input type="file" id="pl" accept=".csv,text/csv,text/plain" aria-label="Plik CSV" style="padding:10px"></div><div class="f"><label class="sl" for="zast">Zastąp też pola, które już są wypełnione</label><input type="checkbox" class="sw" id="zast"></div><div id="pw"></div><div class="err" hidden role="alert"></div><button class="go wide" id="pz" disabled>Wczytaj</button>`);
    const spr = async () => {
      if (!plik) return; const e = $('dlg').querySelector('.err'), moj = plik; e.hidden = true; $('pz').disabled = true; $('pw').innerHTML = '<p>Sprawdzam plik…</p>';
      const r = await post({ op: 'wczytaj', proba: 1, wiersze: plik, zastap: $('zast').checked ? 1 : 0 });
      if (!$('pw') || moj !== plik) return;
      if (!r.ok) { $('pw').innerHTML = ''; return blad(r.error); }
      const p = r.proba, z = p.zmienione.length;
      $('pw').innerHTML = `<p><b>Nowe: ${p.nowe}, zmienione: ${z}, bez zmian: ${p.bez_zmian}.</b>${z ? '<br>Zmieni się: ' + esc(p.zmienione.slice(0, 6).join(', ')) + (z > 6 ? ' i inne.' : '.') : ''}${p.rozne ? `<br>${p.rozne === 1 ? 'W jednym starcie' : 'W ' + p.rozne + ' startach'} plik różni się od pamiętnika. Zostaną dane z pamiętnika.` : ''}</p>`;
      $('pz').disabled = !(p.nowe + z);
    };
    $('pl').onchange = async (e) => {
      const f = e.target.files[0]; if (!f) return; $('dlg').querySelector('.err').hidden = true; plik = null; $('pz').disabled = true; $('pw').innerHTML = '';
      const b = await f.arrayBuffer(); let t; try { t = new TextDecoder('utf-8', { fatal: true }).decode(b); } catch (x) { t = new TextDecoder('windows-1250').decode(b); }
      const w = wiersze(t); if (w.error) return blad(w.error); plik = w.w; spr();
    };
    $('zast').onchange = spr;
    $('pz').onclick = async () => { const r = await wyslij($('pz'), { op: 'wczytaj', wiersze: plik, zastap: $('zast').checked ? 1 : 0 }); if (r.ok) toast('Wczytano plik. Nowe: ' + r.wczytano.nowe + ', zmienione: ' + r.wczytano.zmienione.length + '.'); };
  }

  // ---------- działania ----------
  async function wyslij(b, o, t) {
    if (b.disabled) return { ok: 0 };
    b.disabled = true; const r = await post(o); b.disabled = false;
    if (!r.ok) { if (r.error !== 'pin') blad(r.error); return r; }
    zamknij(true); rysuj(); if (t) toast(t); return r;
  }
  // Usuwanie: pierwsze dotknięcie zmienia napis przycisku, drugie wykonuje.
  const naPewno = (b, t) => { if (b.dataset.pewny) return true; b.dataset.pewny = 1; b.textContent = t; return false; };
  const A = {
    zamknij: () => zamknij(), odrzuc: () => { ls(SZKIC, null); zamknij(true); }, menu: oMenu, plik: oPlik, wstecz: () => { if (skad) history.back(); else location.hash = '#pamietnik'; },
    nowy: (p) => oStart(0, p === 'plan'), popraw: (i) => oStart(+i), notatka: (i, s) => oNotatka(+i || 0, +s || 0), osoba: oOsoba, wskaz: oWskaz,
    rok: (r) => { rok = r; rysuj(); }, zoom: () => { zoom = !zoom; rysuj(); }, wszyscy: () => { wszyscy = !wszyscy; rysuj(); },
    punkt: (k) => { pin = k === pin ? '' : k; if (!pin) zoom = 0; rysuj(); if (pin && innerWidth < 900) { const e = $('mt'); if (e && e.getBoundingClientRect().top > innerHeight - 160) e.scrollIntoView({ block: 'center' }); else if (e && e.getBoundingClientRect().top < 0) scrollTo(0, 0); } },
    namapie: (k) => { if (!MJ[k]) return oWskaz(k); rok = 'wszystkie'; pin = k; zoom = 0; location.hash = '#mapa'; },
    usun: async (i, _, b) => { if (!naPewno(b, 'Usuń start razem z notatkami')) return; const r = await wyslij(b, { op: 'usun', id: +i }, 'Start usunięty.'); if (r.ok) location.hash = '#pamietnik'; },
    usunN: (i, _, b) => { if (naPewno(b, 'Na pewno usuń notatkę')) wyslij(b, { op: 'usunNotatke', id: +i }, 'Notatka usunięta.'); },
    usunO: (o, _, b) => { if (naPewno(b, 'Na pewno usuń osobę')) wyslij(b, { op: 'osoba', z: o, usun: 1 }, 'Osoba usunięta z pamiętnika.'); },
    csvS: () => pobierz('regaty-starty.csv', KOL, S), csvN: () => pobierz('regaty-notatki.csv', ['data', 'regaty', 'dla_kogo', 'tresc'], N.map((n) => ({ data: n.data, tresc: n.tresc, dla_kogo: POZ[n.poziom], regaty: (S.find((h) => h.id === n.start) || {}).nazwa || '' }))),
    csvO: (o) => pobierz('regaty-osoba.csv', ['data_od', 'data_do', 'nazwa', 'miejscowosc', 'klasa', 'rola_osoby', 'miejsce', 'liczba_zalog'], S.filter((h) => sklad(h).includes(o)).map((h) => Object.assign({}, h, { rola_osoby: h.sternik === o ? 'sternik' : 'załoga' }))),
    skin: (k) => { document.documentElement.dataset.sk = k; ls('quoz_nowy_sk', k); oMenu(); barwa(); }, wyloguj: () => { wyczysc(); zamknij(true); location.hash = ''; rysuj(); }
  };
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-a]');
    if (!b) { if (e.target === $('dlg') && !brudne) { const r = $('dlg').getBoundingClientRect(); if (e.clientY < r.top || e.clientY > r.bottom || e.clientX < r.left || e.clientX > r.right) zamknij(); } if (e.target.closest('#dlg a[href^="#"]')) zamknij(true); return; }
    const v = b.dataset.a, i = v.indexOf(':'), k = i < 0 ? v : v.slice(0, i), a = i < 0 ? '' : v.slice(i + 1);
    if (k === 'notatka') { const p = a.split(':'); A.notatka(p[0], p[1]); } else A[k](a, null, b);
  });
  document.addEventListener('keydown', (e) => { if ((e.key === 'Enter' || e.key === ' ') && e.target.matches && e.target.matches('svg g[data-a]')) { e.preventDefault(); const a = e.target.dataset.a.slice(6); A.punkt(a); } });
  $('dlg').addEventListener('cancel', (e) => { e.preventDefault(); zamknij(); });
  $('dlg').addEventListener('input', (e) => {
    if (e.target.id === 'pl' || e.target.id === 'zast') return; brudne = true;
    const f = e.target.closest('form');
    if (e.target.id === 'tresc' && !f.dataset.id) ls(SZKIC, e.target.value.trim() ? JSON.stringify({ start: +f.dataset.start || 0, tresc: e.target.value }) : null);
    if (e.target.id === 'data_od' && e.target.value) { const d = $('data_do'); if (!d.value || d.value < e.target.value) d.value = e.target.value; }
    if (e.target.id === 'rola') { const s = $('sternik'), m = ja(); if (e.target.value === 'załogant' && s.value === m) s.value = ''; else if (e.target.value === 'sternik' && !s.value) s.value = m; }
  });
  document.addEventListener('submit', async (e) => {
    e.preventDefault(); const f = e.target, b = f.querySelector('.go'), v = Object.fromEntries(new FormData(f)), id = f.dataset.id;
    if (f.dataset.f === 'pin') {
      if (!v.pin.trim()) return; b.disabled = true; ustawPin(v.pin.trim());
      const r = await post({ op: 'load' }); if (r.ok) return rysuj(); if (r.error !== 'pin') { ustawPin(''); rysuj(r.error); }
    } else if (f.dataset.f === 'start') {
      const r = await wyslij(b, { op: 'zapisz', id: +id || 0, start: v }, 'Start zapisany.');
      if (r.ok) { if (!id) location.hash = '#start/' + r.id; if (v.miejscowosc.trim() && !MJ[v.miejscowosc.trim().replace(/\s+/g, ' ')]) toast('Start zapisany. Położenie miejscowości wskażesz na mapie.'); }
    } else if (f.dataset.f === 'notatka') { const r = await wyslij(b, { op: 'notatka', id: +id || 0, start: +f.dataset.start || 0, data: v.data, tresc: v.tresc, poziom: v.poziom }, 'Notatka zapisana.'); if (r.ok && !id) ls(SZKIC, null); }
    else if (f.dataset.f === 'osoba') wyslij(b, { op: 'osoba', z: id, na: v.na }, 'Zmieniono we wszystkich startach.');
  });

  // ---------- rysowanie ----------
  let skad = false, ost = null;
  const barwa = () => { const m = document.querySelector('meta[name=theme-color]'); m.content = getComputedStyle(document.documentElement).getPropertyValue('--hero').trim() || '#12304f'; };
  function rysuj(b) {
    const bar = $('bar');
    if (!wczytane) {
      bar.hidden = true; document.body.classList.add('ucz');
      if (pinS && !b) { $('scr').innerHTML = `<header class="hero"><div class="top">${Q}<h2>Regaty</h2></div></header><section class="sec"><p>Wczytuję pamiętnik…</p></section>`; return; }
      if (pinS) { $('scr').innerHTML = `<header class="hero"><div class="top">${Q}<h2>Regaty</h2></div></header><section class="sec"><p class="err">${esc(b)}</p><button class="go" id="pon">Spróbuj ponownie</button></section>`; $('pon').onclick = () => { rysuj(); odswiez(); }; return; }
      $('scr').innerHTML = `<header class="hero" style="min-height:176px">${LODKA}<div class="top">${Q}<h2>Regaty</h2></div><p style="max-width:62%">Pamiętnik startów i mapa. Na razie tylko dla właściciela.</p></header><section class="sec log"><form data-f="pin"><label>PIN właściciela<input name="pin" id="pin" type="password" inputmode="numeric" autocomplete="off"></label><small style="margin-top:8px">Ten sam, którym właściciel otwiera panele Q Matury, Q Koła i Q Imprezy. PIN-y Quizu i pozostałych modułów są osobne. <a href="../podrecznik/nowy-pin.html">Ustaw nowy PIN</a></small><p class="err" ${b ? '' : 'hidden'} role="alert">${esc(b || '')}</p><button class="go">Otwórz pamiętnik</button></form></section>`;
      return;
    }
    bar.hidden = false; document.body.classList.remove('ucz');
    const [v, a] = location.hash.slice(1).split('/'), w = v === 'start' && a ? 'karta' : E[v] && v !== 'karta' ? v : 'start', kl_ = w + '/' + (a || '');
    const y = kl_ === ost ? scrollY : 0;
    $('scr').innerHTML = (bezSieci ? `<div class="siec">Brak połączenia. Dane z ${bezSieci}.</div>` : '') + E[w](a);
    if (kl_ !== ost) { skad = ost !== null; ost = kl_; } scrollTo(0, y);
    const on = w === 'karta' ? 'pamietnik' : w;
    bar.innerHTML = [['start', 'Start'], ['mapa', 'Mapa'], ['pamietnik', 'Pamiętnik']].map((x) => `<a href="#${x[0]}" class="${on === x[0] ? 'on' : ''}"${on === x[0] ? ' aria-current="page"' : ''}>${ic(x[0])}${x[1]}</a>`).join('');
    const c = $('scr').querySelector('.ch [aria-pressed=true]'); if (c) { const l = c.parentNode; l.scrollLeft = c.offsetLeft - l.offsetLeft - (l.clientWidth - c.offsetWidth) / 2; }
    const s = $('sf'); if (s) s.oninput = () => { const pusty = !szuk; szuk = s.value.trim(); if (szuk) $('wyn').innerHTML = znalezione(); else if (!pusty) { rysuj(); $('sf').focus(); } };
  }
  window.addEventListener('hashchange', () => { zamknij(true); rysuj(); });
  window.addEventListener('online', () => { if (bezSieci) odswiez(); });
  window.addEventListener('beforeunload', (e) => { if (brudne) e.preventDefault(); });
  document.addEventListener('visibilitychange', () => { if (!document.hidden && wczytane && pinS && !$('dlg').open) odswiez(); });
  barwa(); rysuj(); if (pinS) odswiez();
})();
