// Nowa strona główna QUOZ według makiety „Połączyć gry w jeden wieczór”. Style Art, Smart (domyślny) i Żart (klucz quoz_styl),
// dzień i noc według zegara urządzenia, nieruchoma scena z trzema kafelkami, „Dołączam do gry”. Strona nie ma pól tekstowych:
// pole na kod powstaje dopiero w oknie otwartym dotknięciem. Odnośniki do paneli widać tylko w trybie prowadzącego (quoz-nav.js).
(() => {
  const H = document.documentElement, $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)], U = window.STRONA;
  const spokoj = matchMedia('(prefers-reduced-motion:reduce)').matches;

  // ---------- styl i pora ----------
  const TEM = [['dziadkowie', 'Dziadkowie kontra wnuki'], ['kuchnia', 'Stół i kuchnia'], ['podroze', 'Podróże po świecie'], ['zagadki', 'Zagadki z haczykiem'], ['piosenki', 'Muzyka'], ['zwierzeta', 'Zwierzęta i przyroda'],
    ['polska', 'Polska z przymrużeniem oka'], ['lata80', 'Lata 80.'], ['pilka', 'Piłka nożna'], ['logika', 'Zagadki logiczne'], ['kaszuby', 'Kaszuby'], ['moto', 'Motoryzacja']];
  const KARTY = ['Szybciej niż błysk', 'Nos do zagadek', 'Dusza zabawy', 'Mądra głowa'];
  $('.tem').innerHTML = TEM.map(([i, n]) => `<figure><img data-t="${i}" alt="" loading="lazy"><figcaption>${n}</figcaption></figure>`).join('');
  $('.kar').innerHTML = KARTY.map((n, i) => `<img data-k="${i + 1}" alt="Karta: ${n}" width="360" height="540" loading="lazy">`).join('');
  const ust = (e, v) => { if (e.getAttribute('src') !== v) e.setAttribute('src', v); };
  function maluj() {
    const s = H.dataset.styl, d = H.dataset.pora === 'dzien';
    $$('[data-o]').forEach((e) => { const o = e.dataset.o; ust(e, `ob/${s}-${o}${d && (s === 'a' && o === 'impo' || s !== 'z' && o === 'glos') ? '-d' : ''}.webp`); });
    $$('[data-t]').forEach((e) => ust(e, `ob/${s}-${e.dataset.t}-m.${s === 'z' ? 'svg' : 'webp'}`));
    $$('[data-k]').forEach((e) => ust(e, `ob/${s}-karta${e.dataset.k}.webp`));
    $$('[data-styl]').forEach((e) => e !== H && e.setAttribute('aria-pressed', e.dataset.styl === s));
    const p = $('#pora'); p.setAttribute('aria-label', d ? 'Ciemny ekran' : 'Jasny ekran');
    p.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true">${d ? '<path d="M20.5 14.6A8.8 8.8 0 0 1 9.4 3.5a8.8 8.8 0 1 0 11.1 11.1Z" fill="currentColor"/>' : '<circle cx="12" cy="12" r="4.8" fill="currentColor"/><path d="M12 1.6v3M12 19.4v3M1.6 12h3M19.4 12h3M4.6 4.6l2.2 2.2M17.2 17.2l2.2 2.2M19.4 4.6l-2.2 2.2M6.8 17.2l-2.2 2.2" stroke="currentColor" stroke-width="2.3" stroke-linecap="round"/>'}</svg>`;
    $('meta[name=theme-color]').content = d ? '#fffaf0' : '#0e110f';
  }
  $('#pora').onclick = () => { H.dataset.pora = H.dataset.pora === 'dzien' ? 'noc' : 'dzien'; try { sessionStorage.quoz_pora = H.dataset.pora; } catch (e) {} maluj(); };
  $$('button[data-styl]').forEach((b) => { b.onclick = () => { H.dataset.styl = b.dataset.styl; try { localStorage.quoz_styl = b.dataset.styl; } catch (e) {} maluj(); }; });

  // ---------- odnośniki z ustawień ----------
  $$('[data-l]').forEach((a) => { a.href = U[a.dataset.l]; });
  $('[data-l=test]').hidden = !U.kolokwium;
  const tryb = () => H.classList.toggle('prowadzi', !!(window.QNav && QNav.isHost()));
  tryb(); addEventListener('pageshow', tryb);
  $('#qn-door').addEventListener('click', () => setTimeout(tryb));

  // ---------- scena: jedno nieruchome zdjęcie, zmienia je wyłącznie dotknięcie kafelka ----------
  const MSC = { dom: ['W domu', 'rodzina', 'Pytania na telewizorze, odpowiedzi w telefonach.'], wesele: ['Na weselu', 'sala', 'Goście głosują przy stolikach, a wyniki widzi cała sala.'], bar: ['W barze', 'bar', 'Pytania są na ekranie, odpowiedzi przy stolikach.'] };
  const KADR = { dziadek: [26, 20], babcia: [88, 40], rodzina: [30, 30], sala: [34, 40], bar: [46, 0] }; // punkt zdjęcia, który zostaje w kadrze
  const dzis = new Date(), md = String(dzis.getMonth() + 1).padStart(2, '0') + '-' + String(dzis.getDate()).padStart(2, '0');
  const kal = (U.kalendarz || []).find((w) => MSC[w.kafelek] && md >= w.od && md <= w.do) || { kafelek: 'dom' };
  if (kal.foto) MSC[kal.kafelek][1] = kal.foto;
  if (kal.opis) MSC[kal.kafelek][2] = kal.opis;
  $('.sck').innerHTML = Object.entries(MSC).map(([k, m]) => `<button data-sc="${k}"><img src="sc/${m[1]}-m.webp" alt="" width="360" height="240"><span>${m[0]}</span></button>`).join('');
  let ktora = 0;
  const scena = (k) => {
    const [, f, opis] = MSC[k], nr = ++ktora, e = new Image();
    $$('[data-sc]').forEach((b) => b.setAttribute('aria-pressed', b.dataset.sc === k)); $('.scp').textContent = opis;
    e.alt = ''; e.sizes = '(max-width:759px) 130vw, 100vw'; e.srcset = `sc/${f}-900.webp 900w, sc/${f}-2000.webp 2000w`; e.style.objectPosition = KADR[f].map((x) => x + '%').join(' ');
    if (nr === 1) { e.fetchPriority = 'high'; e.classList.add('on'); $('.scz').append(e); return; }
    // dawne zdjęcie zostaje, aż nowe będzie gotowe
    const wstaw = () => { if (nr !== ktora) return; $('.scz').append(e); requestAnimationFrame(() => requestAnimationFrame(() => e.classList.add('on'))); setTimeout(() => { if (nr === ktora) $('.scz').replaceChildren(e); }, 700); };
    e.decode().then(wstaw, wstaw);
  };
  $$('[data-sc]').forEach((b) => { b.onclick = () => { if (b.getAttribute('aria-pressed') !== 'true') scena(b.dataset.sc); }; });
  scena(kal.kafelek);

  // ---------- „Dołączam do gry” ----------
  // 4 znaki: Impostor, pytania z sali albo sprawdzian z kodem; 5: quiz prowadzony przez kogoś bliskiego; 8: zaproszenie. Quiz i Głosowanie kodu nie mają.
  const M = '../../', A = window.QUOZ_API || {}, dk = $('#dk');
  const get = (a, q) => fetch(a + '?' + q, { cache: 'no-store' }).then((r) => r.json());
  const testy = () => window.QTESTY ? Promise.resolve(QTESTY) : new Promise((ok, zle) => { const s = document.createElement('script'); s.src = M + 'test/testy.js'; s.onload = () => ok(window.QTESTY || {}); s.onerror = zle; document.head.appendChild(s); });
  // Przycisk zwęża się do kropki, leci łukiem i wskakuje w wycięcie kręgu. Okno i klawiatura otwierają się od razu, bez czekania na ruch.
  const KRAG = 'M55.442 82.576A39 39 0 1 1 82.576 55.442A20 20 0 0 0 63.123 55.609A21 21 0 1 0 55.609 63.123A20 20 0 0 0 55.442 82.576Z';
  async function wskocz(b) {
    const r = b.getBoundingClientRect(), c = dk.querySelector('.znak circle'), cel = c.getBoundingClientRect(), D = cel.width, e = document.createElement('i');
    c.style.opacity = 0; b.style.visibility = 'hidden'; dk.append(e); e.className = 'lot';
    e.style.cssText = `left:${r.left}px;top:${r.top}px;width:${r.width}px;height:${r.height}px;border-radius:${r.height}px`;
    await e.animate([{ clipPath: `inset(0 0 round ${r.height}px)` }, { clipPath: `inset(${(r.height - D) / 2}px ${(r.width - D) / 2}px round ${D}px)` }], { duration: 280, easing: 'ease-in-out' }).finished;
    e.style.cssText = `left:${cel.left}px;top:${cel.top}px;width:${D}px;height:${D}px;border-radius:50%`;
    await skok(e, r.left + r.width / 2 - cel.left - D / 2, r.top + r.height / 2 - cel.top - D / 2, 30, 680, { krag: dk.querySelector('.znak path') });
    await Promise.allSettled(e.getAnimations().map((a) => a.finished)); // miękkie dosiadanie
    c.style.opacity = ''; e.remove();
  }
  function okno(z) {
    const b = z.currentTarget;
    dk.innerHTML = `<button class="x" aria-label="Zamknij">×</button><svg class="znak" viewBox="0 0 93 93" aria-hidden="true"><path fill-rule="evenodd" d="${KRAG}"/><circle cx="73" cy="73" r="14"/></svg><h2 id="dkt">Dołącz do gry</h2>
     <form><label for="kodp">Kod z ekranu</label><input id="kodp" maxlength="8" autocomplete="off" autocapitalize="characters" autocorrect="off" spellcheck="false" enterkeyhint="go" aria-describedby="kerr"><p id="kerr" role="status"></p><button class="wys">Dołącz</button></form>
     <p>Quiz i Głosowanie nie mają kodu.</p><div class="bez"><a href="${M}v2/">Quiz</a><a href="${M}v2/?glosowanie">Głosowanie</a></div><p class="maleo">Kod QR zeskanuj aparatem telefonu.</p>`;
    dk.querySelector('.x').onclick = () => dk.close(); dk.querySelector('form').onsubmit = (e) => { e.preventDefault(); dolacz(); };
    dk.showModal(); $('#kodp').focus({ preventScroll: true }); if (!spokoj) wskocz(b).catch(() => {});
  }
  dk.addEventListener('close', () => { dk.innerHTML = ''; $$('[data-a=kod]').forEach((b) => { b.style.visibility = ''; }); });
  dk.addEventListener('click', (e) => { if (e.target === dk) dk.close(); });
  let proba = 0;
  async function dolacz() {
    const k = $('#kodp').value.toUpperCase().replace(/[^A-Z0-9]/g, ''), nr = ++proba, akt = () => dk.open && nr === proba, pisz = (t, z) => { const e = $('#kerr'); if (akt() && e) { e.textContent = t; e.className = z ? 'err' : ''; } }, idzDo = (a) => { if (akt()) location.href = M + a; };
    if (![4, 5, 6, 8].includes(k.length)) return pisz('Kod ma cztery, pięć, sześć albo osiem znaków. Sprawdź, czy jest cały.', 1);
    if (k.length === 5) return idzDo('v2/?q=' + k.toLowerCase());
    if (k.length === 6) return idzDo('nowy/gra/?g=' + k);   // gra dla bliskich
    if (k.length === 8) return idzDo('impreza/?w=' + k);
    pisz('Szukam…');
    let siec = 0; const pr = (p) => p.catch(() => { siec++; return {}; });
    const [i, p] = await Promise.all([pr(get(A.impo, 'action=state&g=' + k)), pr(get(A.pytania, 'action=state&s=' + k))]);
    if (i.ok) return idzDo('impo/?g=' + k);
    if (p.ok) return idzDo('pytania/?s=' + k);
    const T = await pr(testy());
    const t = (await Promise.all(Object.keys(T).map((x) => pr(get(T[x].url || A.test + '/' + x, 'action=config')).then((c) => c.ok && c.needCode && c.win && /^(open|before)$/.test(c.win.status) ? x : '')))).filter(Boolean);
    if (t.length === 1) return idzDo('test/?t=' + t[0] + '&k=' + k);
    if (t.length && akt()) {
      pisz('Wybierz swój sprawdzian.'); const d = dk.querySelector('.bez'); d.innerHTML = '';
      t.forEach((x) => { const a = document.createElement('a'); a.href = M + 'test/?t=' + x + '&k=' + k; a.textContent = T[x].n; d.append(a); }); return;
    }
    pisz(siec ? 'Brak połączenia z serwerem. Spróbuj jeszcze raz.' : 'Nie ma trwającej gry z tym kodem. Sprawdź znaki na ekranie.', 1);
  }
  $$('[data-a=kod]').forEach((b) => { b.onclick = (e) => { if (window.QZrodla) QZrodla.krok('wybor'); okno(e); }; });
  $$('[data-a=panel]').forEach((b) => { b.onclick = () => window.QNav && QNav.open(); });
  maluj();

  // ---------- znak w nagłówku: po wejściu na stronę kropka raz odbija się po literach i wpada w Q; dotknięcie znaku powtarza ruch ----------
  const logo = $('#logo'); let gra = 0;
  const odbij = () => { if (gra || spokoj) return; gra = 1; poLiterach(logo).then(() => setTimeout(() => { gra = 0; }, 650)); };
  logo.onclick = odbij; setTimeout(odbij, 700);
})();
