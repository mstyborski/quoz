// Nowa strona główna QUOZ według makiety „Połączyć gry w jeden wieczór”. Style Art, Smart (domyślny) i Żart (klucz quoz_styl),
// dzień i noc według zegara urządzenia, slider ze scenami, „Dołączam do gry”. Strona nie ma pól tekstowych:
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
    $$('[data-o]').forEach((e) => { const o = e.dataset.o; ust(e, `ob/${s}-${o}${d && s !== 'z' && (o === 'glos' || o === 'impo') ? '-d' : ''}.webp`); });
    $$('[data-t]').forEach((e) => ust(e, `ob/${s}-${e.dataset.t}-m.${s === 'z' ? 'svg' : 'webp'}`));
    $$('[data-k]').forEach((e) => ust(e, `ob/${s}-karta${e.dataset.k}.webp`));
    $$('[data-styl]').forEach((e) => e !== H && e.setAttribute('aria-pressed', e.dataset.styl === s));
    ust($('#logo'), `ob/logo-${d ? 'dzien' : 'noc'}.svg`);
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

  // ---------- slider: scena ma jedno albo dwa ujęcia; dotknięcie zatrzymuje samoczynną zmianę ----------
  const D = [['W domu', 'Pytania na telewizorze, odpowiedzi w telefonach.', [['salon', 16, 100], ['rodzina', 30, 30]]],
    ['W pokoju', 'Wystarczy tablet oparty na łóżku albo same telefony.', [['tablet', 92, 82], ['mlodziez', 46, 30]]],
    ['Na weselu', 'Goście głosują przy stolikach, a wyniki widzi cała sala.', [['sala', 34, 40], ['goscie', 52, 40]]],
    ['W barze', 'Pytania są na ekranie, odpowiedzi przy stolikach.', [['bar', 46, 0]]]];
  const Uj = []; D.forEach((d, i) => d[2].forEach((u, j) => Uj.push([i, j, ...u])));
  const S = $('.sce'), CZAS = 5200; let n = 0, stoi = spokoj, t0 = 0, uply = 0, x0 = null, y0 = 0, zeg = 0;
  $('.scz').innerHTML = Uj.map(([, , f, x, y], k) => `<img ${k ? 'data-src' : 'src'}="sc/${f}.webp" alt="" class="s-${f}" style="--x:${x}%;--y:${y}%">`).join('');
  $('.scn').innerHTML = `<div role="group" aria-label="Sceny">${D.map((d, i) => `<button data-sc="${i}">${d[0]}<i><b></b></i></button>`).join('')}</div><button class="scu"></button>`;
  const im = $$('.scz img'), pas = $$('.scn i b'), wez = (k) => { const e = im[k % im.length]; if (e.dataset.src) { e.src = e.dataset.src; delete e.dataset.src; } return e; };
  const paski = () => { const i = Uj[n][0], p = stoi ? 1 : Math.min(1, (Uj[n][1] + uply / CZAS) / D[i][2].length); pas.forEach((b, k) => { b.style.transform = `scaleX(${k === i ? p.toFixed(3) : 0})`; }); };
  const rys = () => {
    const i = Uj[n][0]; wez(n); im.forEach((e, k) => e.classList.toggle('on', k === n)); $('.scp').textContent = D[i][1];
    $$('[data-sc]').forEach((b) => b.setAttribute('aria-pressed', +b.dataset.sc === i));
    const u = $('.scu'); u.setAttribute('aria-label', stoi ? 'Włącz zmianę zdjęć' : 'Zatrzymaj zmianę zdjęć');
    u.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="${stoi ? 'M8 5v14l11-7z' : 'M7 5h3.5v14H7zM13.5 5H17v14h-3.5z'}"/></svg>`; paski();
  };
  const idz = (k) => { n = (k + Uj.length) % Uj.length; uply = 0; rys(); }, scena = (i) => idz(Uj.findIndex((u) => u[0] === (i + D.length) % D.length));
  // klatki tylko wtedy, gdy slider widać i zmienia się sam
  const krok = (t) => {
    const d = Math.min(200, t - t0); t0 = t; uply += d;
    if (uply > 1500) wez(n + 1);
    if (uply >= CZAS && wez(n + 1).complete) idz(n + 1); else paski();
    zeg = requestAnimationFrame(krok);
  };
  let widac = true; const ruch = () => { cancelAnimationFrame(zeg); zeg = 0; if (!stoi && widac && !document.hidden && !$('#dk').open) { t0 = performance.now(); zeg = requestAnimationFrame(krok); } };
  new IntersectionObserver((e) => { widac = e[e.length - 1].isIntersecting; ruch(); }, { threshold: 0.1 }).observe(S);
  document.addEventListener('visibilitychange', ruch);
  $('.scu').onclick = () => { stoi = !stoi; uply = 0; rys(); ruch(); };
  $$('[data-sc]').forEach((b) => { b.onclick = () => { const i = +b.dataset.sc; stoi = true; if (Uj[n][0] === i && D[i][2].length > 1) idz(Uj[n][1] ? n - 1 : n + 1); else scena(i); ruch(); }; });
  S.addEventListener('touchstart', (e) => { x0 = e.target.closest('button,a') ? null : e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
  S.addEventListener('touchend', (e) => { if (x0 === null) return; const c = e.changedTouches[0], dx = c.clientX - x0; if (Math.abs(dx) > 44 && Math.abs(dx) > 1.4 * Math.abs(c.clientY - y0)) { stoi = true; scena(Uj[n][0] + (dx < 0 ? 1 : -1)); ruch(); } x0 = null; });

  // ---------- „Dołączam do gry” ----------
  // 4 znaki: Impostor, pytania z sali albo sprawdzian z kodem; 5: quiz prowadzony przez kogoś bliskiego; 8: zaproszenie. Quiz i Głosowanie kodu nie mają.
  const M = '../../', A = window.QUOZ_API || {}, dk = $('#dk');
  const get = (a, q) => fetch(a + '?' + q, { cache: 'no-store' }).then((r) => r.json());
  const testy = () => window.QTESTY ? Promise.resolve(QTESTY) : new Promise((ok, zle) => { const s = document.createElement('script'); s.src = M + 'test/testy.js'; s.onload = () => ok(window.QTESTY || {}); s.onerror = zle; document.head.appendChild(s); });
  function okno() {
    dk.innerHTML = `<button class="x" aria-label="Zamknij">×</button><h2 id="dkt">Dołącz do gry</h2>
     <form><label for="kodp">Kod z ekranu</label><input id="kodp" maxlength="8" autocomplete="off" autocapitalize="characters" autocorrect="off" spellcheck="false" enterkeyhint="go" aria-describedby="kerr"><p id="kerr" role="status"></p><button class="wys">Dołącz</button></form>
     <p>Quiz i Głosowanie nie mają kodu.</p><div class="bez"><a href="${M}v2/">Quiz</a><a href="${M}v2/?glosowanie">Głosowanie</a></div><p class="maleo">Kod QR zeskanuj aparatem telefonu.</p>`;
    dk.querySelector('.x').onclick = () => dk.close(); dk.querySelector('form').onsubmit = (e) => { e.preventDefault(); dolacz(); };
    dk.showModal(); $('#kodp').focus(); ruch();
  }
  dk.addEventListener('close', () => { dk.innerHTML = ''; ruch(); });
  dk.addEventListener('click', (e) => { if (e.target === dk) dk.close(); });
  let proba = 0;
  async function dolacz() {
    const k = $('#kodp').value.toUpperCase().replace(/[^A-Z0-9]/g, ''), nr = ++proba, akt = () => dk.open && nr === proba, pisz = (t, z) => { const e = $('#kerr'); if (akt() && e) { e.textContent = t; e.className = z ? 'err' : ''; } }, idzDo = (a) => { if (akt()) location.href = M + a; };
    if (![4, 5, 8].includes(k.length)) return pisz('Kod ma cztery znaki, kod czyjegoś quizu pięć, a zaproszenia osiem.', 1);
    if (k.length === 5) return idzDo('v2/?q=' + k.toLowerCase());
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
  $$('[data-a=kod]').forEach((b) => { b.onclick = () => { if (window.QZrodla) QZrodla.krok('wybor'); okno(); }; });
  $$('[data-a=panel]').forEach((b) => { b.onclick = () => window.QNav && QNav.open(); });
  maluj(); rys(); ruch();
})();
