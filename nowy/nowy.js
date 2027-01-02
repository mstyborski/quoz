// Nowy QUOZ, etap 1: Start prowadzącego i uczestnika, okna uruchomienia, „Trwa teraz”, „Mam kod”, Treści, Wyniki, Szukaj.
// Strona działa obok obecnej strony głównej i niczego w modułach nie zmienia: korzysta z ich kontraktów API (docs/ARCHITEKTURA.md)
// i z tych samych PIN-ów zapisanych na urządzeniu. Uprawnienia sprawdza serwer; tryb prowadzącego decyduje tylko o tym, co widać.
(function () {
  const $ = (i) => document.getElementById(i), API = window.QUOZ_API || {}, TESTY = window.QTESTY || {};
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const nz = (s) => String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ł/g, 'l');
  const ls = (k, v) => { try { if (v === undefined) return localStorage.getItem(k) || ''; if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) {} return ''; };
  const ile = (n, a, b, c) => n + ' ' + (n === 1 ? a : n % 10 > 1 && n % 10 < 5 && (n % 100 < 10 || n % 100 > 20) ? b : c);

  // ---------- znaki ----------
  const IC = {
    start: '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>', tresci: '<path d="M4 20l1-5L16 4l4 4L9 19z"/><path d="M13.5 6.5l4 4"/>',
    wyniki: '<path d="M4 20V11M12 20V4M20 20v-6"/>', szukaj: '<circle cx="11" cy="11" r="7"/><path d="M16 16l5 5"/>',
    chev: '<path d="M9 5l7 7-7 7"/>', x: '<path d="M6 6l12 12M18 6L6 18"/>', konto: '<circle cx="12" cy="8" r="4"/><path d="M4.5 20c1-4 4-5.5 7.5-5.500s6.5 1.5 7.5 5.5"/>' };
  const ic = (k, c) => `<svg class="${c || ''}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${IC[k]}</svg>`;
  // znak Q tylko w nazwie serwisu; moduły mają własne rysunki (grafika.js)
  const Q = '<svg class="qi" viewBox="6 5 52 52" fill="none" stroke-linecap="round" aria-hidden="true"><circle cx="31" cy="30" r="19" stroke="currentColor" stroke-width="7"/><path d="M42.5 42.5l9.5 9.5" stroke="var(--bt)" stroke-width="8"/></svg>';
  const G = window.QGraf, sk = () => document.documentElement.dataset.sk;
  // skórki bez sceny: liczba w krążku albo rysunek modułu obok tekstu
  const znak = (t, k, m) => G.gal(sk()) ? G.sym(k || m, 'q') : G.ma(sk()) ? '' : k ? G.sym(k, 'q') : `<span class="q krag">${esc(t)}</span>`;

  // ---------- moduły ----------
  // u – strona uczestnika, d – podpis uczestnika, p – podpis prowadzącego, pin – klucz PIN-u panelu na urządzeniu,
  // m – odnośniki prowadzącego [nazwa, adres, dodatkowe słowa dla wyszukiwarki]; pierwszy to prowadzenie
  const M = {
    quiz: { n: 'Quiz', u: 'v2/', d: 'Gra na żywo i wyzwania', p: 'Pytania i ranking', pin: 'pin', m: [['Prowadzenie quizu', 'v2/#admin/prowadzenie', 'gra start pytania'], ['Ekran dla sali', 'v2/#tv', 'rzutnik telewizor'], ['Wyniki quizów', 'v2/#admin/wyniki', 'historia raport'], ['Grand Prix', 'v2/#gp', 'rundy klasyfikacja'], ['Quizy bliskich', 'v2/#admin/bliscy', 'rodzina znajomi osobny quiz']] },
    glos: { n: 'Głosowanie', u: 'v2/?glosowanie', d: 'Oddaj głos albo opinię', p: 'Głosy i opinie sali', pin: 'pin', m: [['Prowadzenie głosowania', 'v2/#admin/glosowanie', 'tematy ankieta opinie'], ['Ekran dla sali', 'v2/?glosowanie#tv', 'rzutnik telewizor'], ['Historia głosowań', 'v2/#historia', 'wyniki raport']] },
    pyt: { n: 'Pytania z sali', u: 'pytania/', d: 'Zapytaj bez podpisu', p: 'Pytania bez podpisu', pin: 'qp_pin', m: [['Wszystkie sesje', 'pytania/#host', 'pytania zajęcia wykład xlsx']] },
    test: { n: 'Kolokwium', u: 'test/', d: 'Test na telefonie', p: 'Test na telefonie', m: [] },
    impo: { n: 'Impostor', u: 'impo/', d: 'Kto nie zna hasła?', p: 'Gra z hasłem', pin: 'impo_pin', m: [['Prowadzenie gry', 'impo/#host', 'impostor gra'], ['Gra na jednym telefonie', 'impo/#jeden', 'bez sieci podawanie'], ['Baza haseł', 'impo/#admin', 'słowa kategorie']] },
    impr: { n: 'Impreza', u: 'impreza/', d: 'Zaproszenie i odpowiedzi', p: 'Goście i zadania', pin: 'qi_pin', m: [['Panel gospodarza', 'impreza/#admin', 'goście zaproszenie wydarzenie jedzenie']] },
    mat: { n: 'Matura', u: 'matura/', d: 'Zadania z arkuszy CKE, krok po kroku', p: 'Uczniowie, spotkania, raporty', pin: 'qm_pin', m: [['Panel Matury', 'matura/#admin', 'uczniowie raport spotkania konta nauczyciele statystyki kalendarz']] },
    fisz: { n: 'Fiszki', u: 'nowy/fiszki/', d: 'Powtórki rozłożone w czasie', p: 'Mozaika kart, powtórki i Czwórki', pin: 'qf_apin', m: [['Panel Fiszek', 'fiszki/#admin', 'talie karty postępy aktywność dostęp grupy albumy']] },
    kolo: { n: 'Kółko olimpijskie', u: 'kolo/', d: 'Slajdy i zadania spotkań', p: 'Spotkania, zadania, obecność', pin: 'qk_pin', m: [['Panel kółka', 'kolo/#panel', 'spotkania zadania obecność ogłoszenia frekwencja'], ['Tablica SP', 'kolo/#tablica/SP', 'rzutnik'], ['Tablica SPP', 'kolo/#tablica/SPP', 'rzutnik']] }
  };
  const LIVE = ['quiz', 'glos', 'pyt', 'test', 'impo', 'impr'], NAUKA = ['mat', 'fisz', 'kolo'];
  const TRESCI = [
    ['quiz', 'Pytania quizu', 'Pytania, ustawienia i wczytywanie z pliku', 'v2/#admin'], ['glos', 'Tematy głosowań', 'Pytania do sali i opinie', 'v2/#admin/glosowanie'],
    ['test', 'Kolokwia', 'Zadania redaguje się w arkuszu testu, podgląd jest w panelu', '#okno/test'], ['impo', 'Hasła Impostora', 'Kategorie i własne hasła', 'impo/#admin'],
    ['fisz', 'Talie fiszek', 'Karty, części przedmiotów i dostęp grup', 'fiszki/#admin'], ['mat', 'Baza zadań maturalnych', 'Arkusze, animacje, opowieści', 'matura/#admin'],
    ['kolo', 'Materiały kółka', 'Slajdy, zadania i wykłady spotkań', 'kolo/#panel'], ['impr', 'Zaproszenia', 'Wydarzenie, zadania gości i pytania do quizu', 'impreza/#admin']];
  const SK = { galeria: 'Galeria', 'galeria-jasna': 'Galeria jasna', 'japonia-galeria': 'Galeria japońska', 'plaza-galeria': 'Galeria – plaża', morska: 'Morska', plaza: 'Plaża', dzienna: 'Dzienna', hygge: 'Hygge', notatki: 'Notatki', tablica: 'Tablica', nokturn: 'Nokturn', daltonizm: 'Bezpieczna dla daltonistów', stokrotki: 'Stokrotki', maki: 'Maki', japonia: 'Japonia', misa: 'Misa tybetańska', alhambra: 'Alhambra' };
  // palety na próbę: główna, akcent i szczegóły (barwy w skorki.css); po wyborze właściciela zostaną wybrane, reszta zniknie
  const PAL = { szmaragd: 'Szmaragd i koral', sliwka: 'Śliwka i złoto', petrol: 'Morska zieleń i słonecznik', indygo: 'Indygo i łosoś', grafit: 'Grafit i limonka', kasztan: 'Kasztan i turkus' };
  const PODR = [['quiz', 'Quiz'], ['glosowanie', 'Głosowanie i opinie'], ['impo', 'Impostor'], ['pytania', 'Pytania z sali'], ['test', 'Kolokwium'], ['fiszki', 'Fiszki'], ['matura', 'Matura'], ['kolo', 'Kółko olimpijskie'], ['impreza', 'Impreza'], ['regaty', 'Regaty'], ['metryki', 'Metryki'], ['scenariusze', 'Scenariusze zajęć'], ['serwis', 'Wdrożenia, kopie i kłopoty']];

  // ---------- urządzenie ----------
  // PIN-y paneli: ta sama lista co w quoz-nav.js (zgodność sprawdza tests/e2e_nowy.py)
  const PINY = /^(pin|qt_pin|qt_.+_pin|qp_pin|qf_apin|impo_pin|qm_pin|qk_pin|qi_pin|qz_[a-z0-9]{5}_pin)$/;
  const klucze = () => { try { return Object.keys(localStorage).filter((k) => PINY.test(k) && localStorage.getItem(k)); } catch (e) { return []; } };
  const prow = () => !!ls('quoz_prow') || klucze().length > 0;
  // Osoba, która prowadzi tylko własny quiz (v2/?q=kod): na Starcie ma wyłącznie Quiz i Głosowanie, a odnośniki dostają jej kod.
  const bliski = () => { const k = klucze(); return !ls('quoz_prow') && k.length && k.every((x) => x.startsWith('qz_')) ? k[k.length - 1].split('_')[1] : ''; };
  let widokUcz = false;   // prowadzący ogląda QUOZ oczami uczestnika
  const host = () => prow() && !widokUcz;
  function adr(h) {
    if (h.startsWith('#')) return h;
    const b = host() ? bliski() : '';
    if (b && h.startsWith('v2/')) h = h.includes('?') ? h.replace('?', '?q=' + b + '&') : h.replace('v2/', 'v2/?q=' + b);
    return '../' + h;
  }

  // ---------- serwer ----------
  const net = (p) => p.then((r) => r.json());
  const get = (a, q) => net(fetch(a + '?' + q, { cache: 'no-store' }));
  const post = (a, o) => net(fetch(a, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(window.QUOZ_URZ ? QUOZ_URZ(o) : o) }));
  const tUrl = (k) => (TESTY[k] && TESTY[k].url) || API.test + '/' + k;
  // Panel z zapisanym PIN-em; przy odmowie PIN znika z urządzenia i drugi raz nie jest wysyłany (limit prób na serwerze).
  async function panel(url, klucz, o) {
    const pin = ls(klucz); if (!pin) return { ok: 0, error: 'pin' };
    const r = await post(url, Object.assign({ type: 'host', pin }, o));
    if (!r.ok && r.error === 'pin') ls(klucz, null);
    return r;
  }

  // ---------- co trwa ----------
  const H = 3600e3;
  let trwa = [], plan = null, sesje = [], testy = {}, sprawdzone = 0;
  const czas = (s) => { const d = new Date(String(s).replace(' ', 'T')); return isNaN(d) ? null : d; };
  const dzien = (d) => { const x = Math.round((new Date(d).setHours(0, 0, 0, 0) - new Date().setHours(0, 0, 0, 0)) / 864e5), g = d.toLocaleTimeString('pl-PL', { hour: '2-digit', minute: '2-digit' }); return (x === 0 ? 'dziś' : x === 1 ? 'jutro' : d.toLocaleDateString('pl-PL', { day: 'numeric', month: 'long' })) + ' ' + g; };
  async function sprawdz() {
    const b = bliski(), out = [], kod = b ? '&kod=' + b : '';
    const cicho = (f) => f().catch(() => {});   // brak odpowiedzi jednego modułu nie wstrzymuje pozostałych
    const zad = [cicho(async () => {
      const s = await get(API.v2, 'action=state&full=1' + kod);
      if (s.mode === 'live') {
        const n = s.joined || 0, swiezy = s.startedAt && s.now - s.startedAt < 6 * H;
        if (/^(intro|question|discuss|reveal|ranking)$/.test(s.phase) && swiezy) out.push({ k: 'quiz', t: 'Pytanie ' + (s.i + 1) + ' z ' + s.n + ', ' + ile(n, 'gracz', 'graczy', 'graczy'), n, p: (s.i + 1) / s.n, h: 'v2/#admin/prowadzenie' });
        else if (s.phase === 'lobby' && n) out.push({ k: 'quiz', t: ile(n, 'gracz czeka', 'graczy czeka', 'graczy czeka') + ' na rozpoczęcie', n, h: 'v2/#admin/prowadzenie' });
      } else if (s.mode === 'poll') {
        const p = await get(API.v2, 'action=pstate' + kod);
        if (p.phase === 'topic') out.push({ k: 'glos', t: 'Temat ' + (p.i + 1) + ' z ' + p.n + ' na ekranie', n: p.i + 1, p: (p.i + 1) / p.n, h: 'v2/#admin/glosowanie' });
      }
    })];
    if (!b) {
      const g = ls('impo_hostg');
      if (g) zad.push(cicho(async () => { const s = await get(API.impo, 'action=state&g=' + encodeURIComponent(g)); if (s.ok) out.push({ k: 'impo', t: 'Gra ' + s.code + ', ' + ile(s.names.length, 'gracz', 'graczy', 'graczy'), n: s.names.length, h: 'impo/#host/' + s.code }); }));
      if (ls('qp_pin')) zad.push(cicho(async () => {
        const s = await panel(API.pytania, 'qp_pin', { cmd: 'list' }); if (!s.ok) return;
        sesje = s.sessions;
        sesje.filter((x) => !x.ended && x.open && Date.now() - x.created < 24 * H).forEach((x) => out.push({ k: 'pyt', t: x.name + ', ' + ile(x.n, 'pytanie', 'pytania', 'pytań'), n: x.n, h: 'pytania/#host/' + x.code }));
      }));
      const przyszle = [];
      Object.keys(TESTY).forEach((k) => zad.push(cicho(async () => {
        const c = await get(tUrl(k), 'action=config'); if (!c.ok) return;
        testy[k] = c; const w = c.win || {};
        if (w.status === 'open' && !w.practice) { const d = czas(w.to); out.push({ k: 'test', t: TESTY[k].n + (d ? ', start otwarty do ' + d.toLocaleTimeString('pl-PL', { hour: '2-digit', minute: '2-digit' }) : ''), n: '✓', h: 'test/?t=' + k + '#host' }); }
        if (w.status === 'before' && czas(w.from)) przyszle.push({ k, d: czas(w.from) });
      })));
      await Promise.all(zad);
      plan = przyszle.sort((a, c) => a.d - c.d)[0] || null;
    } else await Promise.all(zad);
    trwa = out.sort((a, c) => LIVE.indexOf(a.k) - LIVE.indexOf(c.k)); sprawdzone = Date.now();
    if (host() && widok() !== 'szukaj') rysuj();
  }

  // ---------- widoki ----------
  const jp = (k) => sk() === 'japonia' ? `<i class="jp" lang="ja" aria-hidden="true">${G.JP[k] || ''}</i>` : '';
  const wiersz = (h, k, b, s, c) => `<a href="${esc(adr(h))}" class="${c || ''}">${k ? G.sym(k) : ''}<span class="g">${k ? jp(k) : ''}<b>${esc(b)}</b>${s ? `<small>${esc(s)}</small>` : ''}</span>${ic('chev', 'chev')}</a>`;
  const konto = () => `<a class="av" href="#okno/konto" aria-label="${host() ? 'Konto, wygląd i widok uczestnika' : 'Wygląd'}">${ic('konto')}</a>`;
  const top = (t) => `<div class="top"><a class="mk" href="#start" aria-label="QUOZ, Start">${Q}</a><h2>${t}</h2>${konto()}</div>`;
  const marka = () => `<div class="top"><span class="wm">${Q}QUOZ</span>${konto()}</div>`;
  const kafel = (k) => {
    const m = M[k];
    if (!host()) return `<a href="${adr(m.u)}">${G.sym(k)}${jp(k)}<span><b>${m.n}</b><small>${m.d}</small></span></a>`;
    const t = trwa.find((x) => x.k === k);
    return `<a href="${k === 'impr' ? adr(m.m[0][1]) : '#okno/' + k}">${G.sym(k)}${jp(k)}<span class="${t ? 'trwa' : ''}"><b>${m.n}</b><small>${t ? 'Trwa teraz' : m.p}</small></span></a>`;
  };
  const V = {
    start() {
      if (!host()) return ucz();
      const b = bliski(), t = trwa[0], ost = M[ls('quoz_nowy_ost')] ? ls('quoz_nowy_ost') : '';
      let g;
      if (t) g = `<a class="nx" href="${esc(adr(t.h))}">${znak(t.n, '', t.k)}<span><h3>Trwa: ${M[t.k].n}</h3><p>${esc(t.t)}</p>${t.p ? `<i class="pas" style="--p:${Math.round(t.p * 100)}%"></i>` : ''}<span class="go">Wróć do prowadzenia</span></span></a>`;
      else if (plan) g = `<a class="nx" href="${esc(adr('test/?t=' + plan.k + '#host'))}">${znak('✓', '', 'test')}<span><h3>Kolokwium: ${dzien(plan.d)}</h3><p>${esc(TESTY[plan.k].n)}</p><span class="go">Przejdź do panelu</span></span></a>`;
      else if (ost && !b) g = `<a class="nx" href="#okno/${ost}">${znak('', ost)}<span><h3>${M[ost].n}</h3><p>Ostatnio używany moduł</p><span class="go">Zacznij ponownie</span></span></a>`;
      else g = `<a class="nx" href="#okno/pomoc">${znak('', 'pomoc')}<span><h3>Od czego zacząć?</h3><p>Dobierz moduł do celu</p><span class="go">Pomóż mi wybrać</span></span></a>`;
      return `<div class="hero gl">${G.scena(sk(), t ? esc(t.n) : '')}${marka()}${g}</div><div class="two"><section class="sec">${trwa.length > 1 ? `<h3>Trwa także</h3><div class="rows">${trwa.slice(1).map((x) => wiersz(x.h, x.k, M[x.k].n, x.t, 'trwa')).join('')}</div><h3 style="margin-top:14px">Na żywo</h3>` : '<h3>Na żywo</h3>'}<div class="live">${(b ? ['quiz', 'glos'] : LIVE).map(kafel).join('')}</div></section>` +
        (b ? '' : `<section class="sec"><h3>Nauka</h3><div class="rows">${NAUKA.map((k) => wiersz(k === 'fisz' ? M[k].u : M[k].m[0][1], k, M[k].n, M[k].p)).join('')}</div></section>`) + '</div>';
    },
    tresci() { const b = bliski(); return `<div class="hero">${top('Treści')}<p>Pytania, zadania, karty i hasła</p></div><section class="sec"><div class="rows">${TRESCI.filter((x) => !b || /^(quiz|glos)$/.test(x[0])).map((x) => wiersz(x[3], x[0], x[1], x[2])).join('')}</div></section>`; },
    wyniki() {
      const b = bliski(), r = [['v2/#admin/wyniki', 'quiz', 'Quizy', 'Gry, miejsca i trudność pytań'], ['v2/#historia', 'glos', 'Głosowania i opinie', 'Wyniki wcześniejszych tematów']];
      if (!b) r.push(['#okno/test', 'test', 'Kolokwia', 'Punkty, odpowiedzi i lista osób'], ['fiszki/#admin', 'fisz', 'Fiszki', 'Postępy i aktywność uczestników'], ['matura/#admin', 'mat', 'Matura', 'Raporty uczniów i prognozy'], ['kolo/#panel', 'kolo', 'Kółko olimpijskie', 'Rozwiązane zadania i obecność']);
      return `<div class="hero">${top('Wyniki')}<p>Co było na zajęciach i jak poszło</p></div><div class="two"><section class="sec"><h3>Według modułu</h3><div class="rows">${r.map((x) => wiersz(...x)).join('')}</div></section>` +
        (b ? '' : `<section class="sec"><h3>Ostatnie pytania z sali</h3><div class="rows">${sesje.slice(0, 6).map((s) => wiersz('pytania/#host/' + s.code, 'pyt', s.name, new Date(s.created).toLocaleDateString('pl-PL', { day: 'numeric', month: 'long' }) + ', ' + ile(s.n, 'pytanie', 'pytania', 'pytań') + (s.n > s.a ? ', bez odpowiedzi: ' + (s.n - s.a) : ''))).join('') || wiersz('pytania/#host', 'pyt', 'Pytania z sali', ls('qp_pin') ? 'Nie ma jeszcze żadnej sesji' : 'Lista pojawi się po zalogowaniu do panelu')}</div></section>`) + '</div>';
    },
    szukaj() { return `<div class="hero">${top('Szukaj')}<input class="sf" id="sf" type="search" placeholder="Moduł, kolokwium, sesja, ustawienie" aria-label="Szukaj w QUOZ" autocomplete="off"></div><section class="sec"><div class="rows" id="sr">${wyszukaj('')}</div></section>`; },
    kod() { return `<div class="hero">${marka()}<h1 style="font-size:28px;margin-top:10px">Wpisz kod</h1><form id="fk"><input class="code" id="kodp" maxlength="8" autocomplete="off" autocapitalize="characters" autocorrect="off" spellcheck="false" enterkeyhint="go" aria-label="Kod z ekranu sali" aria-describedby="kerr"><p id="kerr" role="status">Kod widać na ekranie sali, ma zwykle cztery znaki.</p><button class="go wide" style="max-width:420px">Dołącz</button></form></div><section class="sec"><a href="#start">Wróć do listy modułów</a></section>`; }
  };
  function ucz() {
    return `<div class="hero gl uc">${G.scena(sk())}${marka()}<a class="go wide" href="#kod">Mam kod</a><p>Kod jest na ekranie sali. Kod QR zeskanuj aparatem telefonu.</p></div>
     <div class="two"><section class="sec"><h3>Na żywo</h3><div class="live">${LIVE.filter((k) => k !== 'impr').map(kafel).join('')}</div></section>
     <section class="sec"><h3>Nauka</h3><div class="rows">${NAUKA.map((k) => wiersz(M[k].u, k, M[k].n, M[k].d)).join('')}${widokUcz ? '' : `<button data-a="wejdz"><span class="g"><b>Wejście dla prowadzących</b></span>${ic('chev', 'chev')}</button>`}</div></section></div>` +
     (widokUcz ? '<section class="sec"><button class="go wide" data-a="powrot">Wróć do widoku prowadzącego</button></section>' : '');
  }

  // ---------- szukaj ----------
  function indeks() {
    const b = bliski(), o = [];
    Object.keys(M).filter((k) => !b || k === 'quiz' || k === 'glos').forEach((k) => {
      if (LIVE.includes(k) && k !== 'impr') o.push(['#okno/' + k, k, M[k].n, M[k].p, 'uruchom zacznij']);
      if (k === 'fisz') o.push([M[k].u, k, M[k].n, M[k].p, 'nauka karty']);
      M[k].m.filter((x) => !b || !x[1].includes('bliscy')).forEach((x) => o.push([x[1], k, x[0], M[k].n, x[2]]));
    });
    TRESCI.filter((x) => !b || /^(quiz|glos)$/.test(x[0])).forEach((x) => o.push([x[3], x[0], x[1], x[2], 'treści edycja']));
    if (!b) {
      Object.keys(TESTY).forEach((k) => o.push(['test/?t=' + k + '#host', 'test', TESTY[k].n, 'Panel kolokwium', 'test sprawdzian wyniki ' + k]));
      sesje.forEach((s) => o.push(['pytania/#host/' + s.code, 'pyt', s.name, 'Pytania z sali, kod ' + s.code, 'sesja']));
    }
    PODR.forEach((p) => o.push(['podrecznik/#' + p[0], '', p[1], 'Podręcznik', 'pomoc instrukcja jak']));
    o.push(['#okno/konto', '', 'Skórka i wygląd', 'Konto', 'kolory motyw ciemny'], ['#okno/pomoc', '', 'Od czego zacząć?', 'Pomoc w wyborze modułu', 'nowy instrukcja']);
    return o;
  }
  function wyszukaj(q) {
    const w = nz(q).split(/\s+/).filter(Boolean);
    if (!w.length) return '<p class="pusto">Wpisz kilka liter, na przykład „kolokwium” albo „skórka”.</p>';
    const h = indeks().map((x) => ({ x, n: nz(x[2]), c: nz(x.slice(2).join(' ')) })).filter((y) => w.every((s) => y.c.includes(s)))
      .sort((a, b) => (b.n.startsWith(w[0]) - a.n.startsWith(w[0])) || (b.n.includes(w[0]) - a.n.includes(w[0]))).slice(0, 10);
    return h.map((y) => wiersz(y.x[0], y.x[1], y.x[2], y.x[3])).join('') || '<p class="pusto">Nic nie pasuje. Spróbuj krótszego słowa.</p>';
  }

  // ---------- okna ----------
  let blad = '';
  const nagl = (k, t) => `<div class="hd">${k ? G.sym(k) : ''}<h2>${t}</h2><button class="x" data-a="zam" aria-label="Zamknij">${ic('x')}</button></div>`;
  const pole = (id, t, w, a) => `<div class="f col"><label for="${id}">${t}</label><input id="${id}" value="${esc(w)}" ${a || ''}></div>`;
  const pin = (klucz) => ls(klucz) ? '' : pole('opin', 'PIN prowadzącego', '', 'type="password" inputmode="numeric" autocomplete="off" required');
  const wl = (id, t, on) => `<div class="f"><label class="sl" for="${id}">${t}</label><input type="checkbox" role="switch" class="sw" id="${id}"${on ? ' checked' : ''}></div>`;
  const linki = (l) => `<div class="lk">${l.map((x) => `<a href="${esc(adr(x[1]))}">${x[0]}</a>`).join('')}</div>`;
  const okTrwa = (k) => { const t = trwa.filter((x) => x.k === k); return t.length ? `<div class="rows">${t.map((x) => wiersz(x.h, '', 'Wróć do prowadzenia', x.t, 'trwa')).join('')}</div>` : ''; };
  const err = () => blad ? `<p class="err" role="alert">${esc(blad)}</p>` : '';
  const zap = (k) => { try { return JSON.parse(ls('quoz_nowy_' + k) || '{}') || {}; } catch (e) { return {}; } };
  const dzis = () => 'Zajęcia ' + new Date().toLocaleDateString('pl-PL', { day: 'numeric', month: 'numeric' });
  let tw = '', tmin = 0;
  const O = {
    quiz: () => nagl('quiz', 'Quiz') + okTrwa('quiz') + `<a class="go wide" data-ost="quiz" href="${adr('v2/#admin/prowadzenie')}">Przejdź do prowadzenia</a>` + linki([['Ekran sali', 'v2/#tv'], ['Wyniki', 'v2/#admin/wyniki'], ['Pytania', 'v2/#admin']]),
    glos: () => nagl('glos', 'Głosowanie') + okTrwa('glos') + `<a class="go wide" data-ost="glos" href="${adr('v2/#admin/glosowanie')}">Przejdź do prowadzenia</a>` + linki([['Ekran sali', 'v2/?glosowanie#tv'], ['Historia', 'v2/#historia']]),
    pyt: () => { const z = zap('pyt'); return nagl('pyt', 'Pytania z sali') + okTrwa('pyt') + `<form data-f="pyt">${pole('onaz', 'Nazwa sesji', dzis(), 'maxlength="80"')}${wl('omod', 'Zatwierdzam pytania przed pokazaniem', z.mod)}${wl('osig', 'Można się podpisać', z.sig)}${pin('qp_pin')}${err()}<button class="go wide">Utwórz sesję i pokaż kod</button></form>` + linki([['Wszystkie sesje', 'pytania/#host']]); },
    impo: () => nagl('impo', 'Impostor') + okTrwa('impo') + `<form data-f="impo">${pin('impo_pin')}${err()}<button class="go wide">Utwórz grę i pokaż kod</button></form>` + linki([['Gra na jednym telefonie', 'impo/#jeden'], ['Baza haseł', 'impo/#admin']]),
    test: () => {
      const z = zap('test'); if (!TESTY[tw]) tw = TESTY[z.t] ? z.t : Object.keys(TESTY)[0]; if (!tmin) tmin = z.min || 15;
      const c = testy[tw], w = (c && c.win) || {}, otw = w.status === 'open';
      const stan = !c ? '' : w.practice ? 'Tryb ćwiczeń: start jest zawsze otwarty' : otw ? 'Start jest otwarty' + (w.to && czas(w.to) ? ' do ' + czas(w.to).toLocaleTimeString('pl-PL', { hour: '2-digit', minute: '2-digit' }) : '') : w.status === 'before' && czas(w.from) ? 'Zaplanowany: ' + dzien(czas(w.from)) : 'Start jest zamknięty';
      return nagl('test', 'Kolokwium') + `<form data-f="test"><div class="f col"><label for="otst">Test</label><select id="otst">${Object.keys(TESTY).map((k) => `<option value="${k}"${k === tw ? ' selected' : ''}>${esc(TESTY[k].n)}</option>`).join('')}</select><small style="margin-top:6px">${c ? ile(c.n, 'pytanie', 'pytania', 'pytań') + ', ' + Math.round(c.time / 60) + ' min. ' : ''}${stan}</small></div>` +
        (otw ? '' : `<div class="f"><span>Można zacząć przez</span><div class="st"><button type="button" data-a="min:-5" aria-label="Krócej">−</button><b>${tmin} min</b><button type="button" data-a="min:5" aria-label="Dłużej">+</button></div></div>${wl('okod', 'Wejście z kodem z ekranu', z.kod !== false)}${pin('qt_' + tw + '_pin')}`) + err() +
        (otw ? `<a class="go wide" data-ost="test" href="${adr('test/?t=' + tw + '#host')}">Przejdź do panelu</a>` : '<button class="go wide">Otwórz start</button>') + '</form>' + linki([['Panel i wyniki', 'test/?t=' + tw + '#host'], ['Strona uczestnika', 'test/?t=' + tw]]);
    },
    pomoc: () => nagl('', 'Co chcesz zrobić?') + `<div class="rows">${[
      ['#okno/quiz', 'quiz', 'Ożywić zajęcia grą', 'Quiz: pytania na czas i ranking'], ['#okno/pyt', 'pyt', 'Zebrać pytania od grupy', 'Pytania z sali: bez podpisu, z głosowaniem'],
      ['#okno/glos', 'glos', 'Poznać zdanie grupy', 'Głosowanie i krótkie opinie na ekranie'], ['#okno/test', 'test', 'Sprawdzić wiedzę', 'Kolokwium: każdy pisze na telefonie, punkty liczy serwer'],
      ['fiszki/#admin', 'fisz', 'Dać materiał do powtórek', 'Fiszki: talie i postępy uczestników'], ['#okno/impo', 'impo', 'Zagrać towarzysko', 'Impostor: jedna osoba nie zna hasła']].filter((x) => !bliski() || /quiz|glos/.test(x[1])).map((x) => wiersz(...x)).join('')}</div><p style="margin:12px 0 0"><small>Za każdym razem jest tak samo: Ty uruchamiasz moduł, na ekranie sali pojawia się kod, a uczestnicy dołączają telefonem, bez zakładania konta. Wyjątkiem są Fiszki, w których każdy ma własny pseudonim i PIN.</small></p>`,
    konto: () => {
      const s = document.documentElement.dataset.sk;
      return nagl('', host() ? 'Konto' : 'Wygląd') + `<div class="f col"><span>Skórka</span><div class="chips">${Object.keys(SK).map((k) => `<button data-a="skin:${k}" class="${s === k ? 'on' : ''}" aria-pressed="${s === k}">${SK[k]}</button>`).join('')}</div></div><div class="f col"><span>Palety na próbę</span><div class="chips">${Object.keys(PAL).map((k) => `<button data-a="skin:${k}" class="${s === k ? 'on' : ''}" aria-pressed="${s === k}">${PAL[k]}</button>`).join('')}</div></div><div class="f col"><span>Na wyjątkową okazję</span><div class="chips"><button data-a="skin:gatsby" class="${s === 'gatsby' ? 'on' : ''}" aria-pressed="${s === 'gatsby'}">Gatsby</button></div></div><small>Na razie skórka zmienia tylko tę stronę. W modułach obowiązuje skórka z profilu.</small>` +
        (host() ? `<div class="rows" style="margin-top:12px;border-top:1px solid var(--bd)"><button data-a="uczestnik"><span class="g"><b>Widok uczestnika</b><small>Tak widzi QUOZ osoba na sali</small></span>${ic('chev', 'chev')}</button>${wiersz('#okno/pomoc', '', 'Od czego zacząć?', 'Pomoc w wyborze modułu')}${wiersz('podrecznik/', '', 'Podręcznik QUOZ', '')}${wiersz('profil/', '', 'Profil', 'Skórka modułów, wielkość liter')}<button data-a="wyloguj"><span class="g"><b>Wyloguj z paneli</b><small>Usuwa z tego urządzenia zapisane PIN-y</small></span></button></div>` : '');
    }
  };

  // uruchomienia: zapis PIN-u dopiero po przyjęciu go przez serwer
  async function uruchom(k, f) {
    const g = f.querySelector('button.go'), v = (i) => $(i) ? ($(i).type === 'checkbox' ? $(i).checked : $(i).value.trim()) : '';
    const naz = v('onaz'), mod = !!v('omod'), sig = !!v('osig'), kod = !!v('okod'), nowy = v('opin'), klucz = k === 'test' ? 'qt_' + tw + '_pin' : M[k].pin;
    const p = nowy || ls(klucz), t = tw, m = tmin; if (!p) return;
    g.disabled = true; blad = '';
    const wyslij = async (url, o) => { const r = await post(url, Object.assign({ type: 'host', pin: p }, o)); if (r.ok) { ls(klucz, p); ls('quoz_prow', '1'); return r; } if (r.error === 'pin') ls(klucz, null); throw r; };
    try {
      let cel;
      if (k === 'pyt') { const r = await wyslij(API.pytania, { cmd: 'create', name: naz, mod, sig }); ls('quoz_nowy_pyt', JSON.stringify({ mod, sig })); cel = 'pytania/#host/' + r.code; }
      if (k === 'impo') { const r = await wyslij(API.impo, { cmd: 'create' }); ls('impo_hostg', r.code); cel = 'impo/#host/' + r.code; }
      if (k === 'test') {
        const u = tUrl(t), s = await wyslij(u, { cmd: 'state' });
        if (kod !== !!s.code) await wyslij(u, kod ? { cmd: 'code' } : { cmd: 'code', off: 1 });   // kod ustawiony przed otwarciem startu
        await wyslij(u, { cmd: 'open', min: m }); ls('quoz_nowy_test', JSON.stringify({ t, min: m, kod })); cel = 'test/?t=' + t + '#host';
      }
      ls('quoz_nowy_ost', k); location.href = adr(cel);
    } catch (e) {
      blad = e && e.error === 'pin' ? 'Nieprawidłowy PIN. Wpisz go ponownie.' : e && typeof e.error === 'string' ? e.error : 'Brak połączenia z serwerem. Spróbuj jeszcze raz.';
      if (okno() === k) { okna(); ['onaz', 'omod', 'osig', 'okod'].forEach((i) => { const x = $(i); if (x) x.type === 'checkbox' ? x.checked = { omod: mod, osig: sig, okod: kod }[i] : x.value = naz; }); if ($('opin')) $('opin').focus(); }
    }
  }

  // ---------- „Mam kod” ----------
  // 4 znaki: gra Impostora, sesja pytań albo sprawdzian z kodem; 5: quiz prowadzony przez kogoś bliskiego; 8: zaproszenie
  async function dolacz() {
    const k = $('kodp').value.toUpperCase().replace(/[^A-Z0-9]/g, ''), e = $('kerr'), pisz = (t, z) => { if (!$('kerr')) return; e.textContent = t; e.className = z ? 'err' : ''; };
    if (![4, 5, 6, 8].includes(k.length)) return pisz('Kod ma cztery, pięć, sześć albo osiem znaków. Sprawdź, czy jest cały.', 1);
    if (k.length === 5) { location.href = '../v2/?q=' + k.toLowerCase(); return; }
    if (k.length === 6) { location.href = 'gra/?g=' + k; return; }   // gra dla bliskich
    if (k.length === 8) { location.href = '../impreza/?w=' + k; return; }
    pisz('Szukam…');
    let siec = 0; const pr = (p) => p.catch(() => { siec++; return {}; });
    const [i, p] = await Promise.all([pr(get(API.impo, 'action=state&g=' + k)), pr(get(API.pytania, 'action=state&s=' + k))]);
    if (i.ok) { location.href = '../impo/?g=' + k; return; }
    if (p.ok) { location.href = '../pytania/?s=' + k; return; }
    // kod sprawdzianu zna tylko serwer testu; strona testu sprawdza go przy starcie
    const t = (await Promise.all(Object.keys(TESTY).map((x) => pr(get(tUrl(x), 'action=config')).then((c) => c.ok && c.needCode && c.win && /^(open|before)$/.test(c.win.status) ? x : '')))).filter(Boolean);
    if (t.length === 1) { location.href = '../test/?t=' + t[0] + '&k=' + k; return; }
    if (t.length) {
      pisz('Wybierz swoje kolokwium.'); $('scr').querySelector('.sec').innerHTML = `<h3>Które kolokwium?</h3><div class="rows">${t.map((x) => wiersz('test/?t=' + x + '&k=' + k, 'test', TESTY[x].n, '')).join('')}</div>`; return;
    }
    pisz(siec ? 'Brak połączenia z serwerem. Spróbuj jeszcze raz.' : 'Nie znaleziono trwającej gry ani sesji z tym kodem. Sprawdź znaki na ekranie sali.', 1);
  }

  // ---------- adres, rysowanie, zdarzenia ----------
  const D = $('dlg'); let ost = 'start', otw = 0;   // otw: okno otwarte z tej strony, więc zamyka je krok wstecz
  const okno = () => (location.hash.match(/^#okno\/([a-z]+)$/) || [])[1] || '';
  const widok = () => { if (okno()) return ost; const v = location.hash.slice(1); return host() ? (/^(tresci|wyniki|szukaj)$/.test(v) ? v : 'start') : v === 'kod' ? 'kod' : 'start'; };
  function rysuj() {
    const v = widok(); document.body.classList.toggle('ucz', !host()); document.body.dataset.w = v;
    $('scr').innerHTML = V[v]();
    $('bar').hidden = !host();
    $('bar').innerHTML = [['start', 'Start'], ['tresci', 'Treści'], ['wyniki', 'Wyniki'], ['szukaj', 'Szukaj']].map((x) => `<a href="#${x[0]}" class="${v === x[0] ? 'on' : ''}"${v === x[0] ? ' aria-current="page"' : ''}>${ic(x[0])}${x[1]}</a>`).join('');
    const s = $('sf'); if (s) s.oninput = () => { $('sr').innerHTML = wyszukaj(s.value); };
    const f = $('fk'); if (f) { f.onsubmit = (e) => { e.preventDefault(); dolacz(); }; $('kodp').focus(); }
  }
  function okna() {
    const k = okno();
    if (!O[k] || (!host() && k !== 'konto')) { if (D.open) D.close(); return; }
    D.innerHTML = O[k](); if (!D.open) D.showModal();
  }
  let bylo = okno();
  // Galeria: ilustracja z kafelka powiększa się w okno modułu i wraca na swoje miejsce
  const spokoj = matchMedia('(prefers-reduced-motion:reduce)');
  function plynnie(k, zmien) {
    const kaf = () => document.querySelector(`.live a[href="#okno/${k}"] .ilu`), a = D.open ? D.querySelector('.hd .ilu') : kaf();
    if (!G.gal(sk()) || !document.startViewTransition || spokoj.matches || !a) return zmien();
    const nazwa = (e, n) => { if (e) e.style.viewTransitionName = n; };
    nazwa(a, 'ilu');
    const t = document.startViewTransition(() => { nazwa(a, ''); zmien(); nazwa(D.open ? D.querySelector('.hd .ilu') : kaf(), 'ilu'); });
    t.finished.catch(() => {}).then(() => { nazwa(kaf(), ''); nazwa(D.querySelector('.hd .ilu'), ''); });
  }
  function trasa() {
    const k = okno(), v = widok();
    if (k) { if (!bylo) otw = 1; blad = ''; if (D.open) okna(); else plynnie(k, okna); }
    else { if (D.open) plynnie(bylo, () => { if (!okno()) D.close(); }); otw = 0; if (v !== ost || !bylo) { ost = v; rysuj(); scrollTo(0, 0); } }
    bylo = k;
  }
  const zamknij = () => { if (otw) history.back(); else location.replace('#' + ost); };
  const A = {
    zam: zamknij,
    skin(k) { document.documentElement.dataset.sk = k; ls('quoz_nowy_sk', k); rysuj(); okna(); kolor(); },
    min(d) { tmin = Math.min(120, Math.max(5, tmin + Number(d))); const kod = $('okod').checked, p = $('opin') ? $('opin').value : ''; okna(); $('okod').checked = kod; if ($('opin')) $('opin').value = p; },
    wejdz() { ls('quoz_prow', '1'); rysuj(); scrollTo(0, 0); sprawdz(); },
    uczestnik() { widokUcz = true; ost = 'start'; location.replace('#start'); rysuj(); scrollTo(0, 0); },
    powrot() { widokUcz = false; location.replace('#start'); rysuj(); scrollTo(0, 0); },
    wyloguj() { klucze().forEach((k) => ls(k, null)); ls('quoz_urz', null); ls('quoz_prow', null); ls('quoz_nowy_ost', null); trwa = []; sesje = []; plan = null; ost = 'start'; location.replace('#start'); rysuj(); info('Wylogowano ze wszystkich paneli na tym urządzeniu.'); }
  };
  let tm; function info(t) { const e = $('toast'); e.textContent = t; e.hidden = false; clearTimeout(tm); tm = setTimeout(() => { e.hidden = true; }, 5000); }
  function kolor() { document.querySelector('meta[name=theme-color]').content = getComputedStyle(document.documentElement).getPropertyValue('--hero').trim(); }
  document.addEventListener('click', (e) => {
    if (e.target === D) return zamknij();
    const o = e.target.closest('[data-ost]'); if (o) ls('quoz_nowy_ost', o.dataset.ost);
    const b = e.target.closest('[data-a]'); if (!b) return;
    const [a, x] = b.dataset.a.split(':'); A[a](x);
  });
  D.addEventListener('cancel', (e) => { e.preventDefault(); zamknij(); });
  D.addEventListener('submit', (e) => { e.preventDefault(); uruchom(e.target.dataset.f, e.target); });
  D.addEventListener('change', (e) => { if (e.target.id === 'otst') { tw = e.target.value; blad = ''; okna(); } });
  addEventListener('hashchange', trasa);
  addEventListener('pageshow', (e) => { if (e.persisted) { rysuj(); if (host()) sprawdz(); } });
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible' && host() && Date.now() - sprawdzone > 15000) sprawdz(); });
  setInterval(() => { if (document.visibilityState === 'visible' && host() && !D.open) sprawdz(); }, 60000);
  ost = okno() ? 'start' : widok(); rysuj(); okna(); kolor(); if (host()) sprawdz();
})();
