/* Q Matura – rozwiązanie mówione (prototyp).
   Wspólne części odtwarzacza (index.html) i narzędzia do nagrywania (nagraj.html).

   Format pliku „qm-mowione/1”:
   { format, id, zastepcze, autor, strona:{w,h}, wygladzanie (0–2, domyślnie 1), zadanie:{zrodlo,tresc},
     kroki:[{ pytanie, zapis:[LaTeX…], napis, nagranie, odgalezienie:{tytul,napis,nagranie}|null }] }
   nagranie = { czas (ms), audio (data URL albo null), slady:[{ k (kolor), w (grubość)?, p:[x,y,t, x,y,t, …], q:[nacisk 1–9]?, u (czas cofnięcia)? }] }
   Współrzędne w jednostkach strony (szerokość 1000), czas w milisekundach od początku nagrania kroku. */
(function () {
  const QM = {};
  QM.KOLORY = ['#1b2a4a', '#d55e00', '#0072b2'];
  QM.NAZWY_KOLOROW = ['Atrament', 'Czerwony', 'Niebieski'];
  QM.UCZEN = 'rgba(0,140,100,.85)';

  /* ---------- tekst z wzorami ---------- */
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  QM.esc = esc;
  QM.tex = (s, display) => {
    try { return katex.renderToString(s, { displayMode: !!display, throwOnError: false, strict: false }); }
    catch (e) { return '<code>' + esc(s) + '</code>'; }
  };
  QM.md = s => {
    const wz = [];
    const z = String(s).replace(/\$\$([\s\S]+?)\$\$|\$([^$]+?)\$/g, (m, d, t) => {
      wz.push(d != null ? '<div class="wz">' + QM.tex(d, true) + '</div>' : QM.tex(t, false));
      return '\u0000' + (wz.length - 1) + '\u0000';
    });
    return esc(z).replace(/\*\*([\s\S]+?)\*\*/g, '<b>$1</b>').replace(/\n\n+/g, '<br><br>')
      .replace(/\u0000(\d+)\u0000/g, (m, i) => wz[+i]);
  };

  /* ---------- strona (kartka w kratkę) ---------- */
  QM.Strona = class {
    constructor(canvas, w, h) {
      this.c = canvas; this.w = w; this.h = h;
      // desynchronized: płótno omija część potoku kompozycji (mniejsze opóźnienie pióra tam, gdzie przeglądarka to obsługuje)
      this.ctx = canvas.getContext('2d', { desynchronized: true }) || canvas.getContext('2d');
      // iPadOS: Scribble (pismo odręczne do pól tekstowych) przechwytuje rysik i gubi początki kresek;
      // nieodwołane zdarzenia dotyku na płótnie go wyłączają, a przy okazji blokują przewijanie i odświeżanie gestem
      const stop = e => { if (e.cancelable) e.preventDefault(); };
      canvas.addEventListener('touchstart', stop, { passive: false });
      canvas.addEventListener('touchmove', stop, { passive: false });
      canvas.addEventListener('contextmenu', stop);
      // warstwa dla kreski, która właśnie powstaje
      const wa = document.createElement('canvas');
      wa.className = 'warstwa'; wa.setAttribute('aria-hidden', 'true');
      canvas.insertAdjacentElement('afterend', wa);
      this.warstwa = wa;
      this.wctx = wa.getContext('2d', { desynchronized: true }) || wa.getContext('2d');
      this.ro = new ResizeObserver(() => this.dopasuj()); this.ro.observe(canvas);
      this.narysuj = () => {};
      this.dopasuj();
    }
    ustawWysokosc(h) { this.h = h; this.c.style.aspectRatio = this.w + ' / ' + h; this.dopasuj(); }
    dopasuj() {
      document.documentElement.style.setProperty('--prop', (this.w / this.h).toFixed(4));
      const r = this.c.getBoundingClientRect();
      if (!r.width) return;
      const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
      this.c.style.aspectRatio = this.w + ' / ' + this.h;
      const W = Math.round(r.width * dpr), H = Math.round(r.width * this.h / this.w * dpr);
      if (this.c.width !== W || this.c.height !== H) { this.c.width = W; this.c.height = H; }
      if (this.warstwa.width !== W || this.warstwa.height !== H) { this.warstwa.width = W; this.warstwa.height = H; }
      this.s = W / this.w;
      const kratka = 25 * r.width / this.w;   // kratka 5 mm przy szerokości kartki A4
      this.c.style.backgroundSize = kratka + 'px ' + kratka + 'px';
      this.narysuj();
    }
    wyczysc() { this.ctx.setTransform(1, 0, 0, 1, 0, 0); this.ctx.clearRect(0, 0, this.c.width, this.c.height); }
    punkt(e) {
      const r = this.c.getBoundingClientRect();
      return [Math.round((e.clientX - r.left) / r.width * this.w), Math.round((e.clientY - r.top) / r.width * this.w)];
    }
  };

  /* Kształt kreski: obrys z biblioteki perfect-freehand (ta sama metoda co w tldraw i Excalidraw).
     Grubość zależy od nacisku rysika; bez nacisku (mysz, palec, nagranie zastępcze) – od prędkości ruchu.
     Ten sam kształt powstaje przy pisaniu i przy odtwarzaniu. */
  const PF = () => window.perfectFreehand && window.perfectFreehand.getStroke;
  // wygładzanie: 0 – lekkie, 1 – średnie, 2 – mocne; zapisane w pliku nagrania (pole „wygladzanie”), więc odtwarzacz rysuje tak samo
  const WYG = [{ smoothing: 0.55, streamline: 0.25 }, { smoothing: 0.72, streamline: 0.42 }, { smoothing: 0.86, streamline: 0.58 }];
  QM.NAZWY_WYG = ['lekkie', 'średnie', 'mocne'];
  let wyg = 1;
  QM.ustawWygladzanie = v => { wyg = Math.max(0, Math.min(2, v == null ? 1 : v)); pelne = new WeakMap(); };
  QM.wygladzanie = () => wyg;
  // w trakcie pisania kreska idzie tuż za rysikiem (małe streamline); pełne wygładzanie dostaje po podniesieniu pióra
  const opcjePF = (sl, ostatni, naZywo) => ({
    size: (sl.w || 3.4) * (sl.q ? 1.75 : 1.4), thinning: sl.q ? 0.62 : 0.3, smoothing: WYG[wyg].smoothing, streamline: naZywo ? Math.min(0.08, WYG[wyg].streamline) : WYG[wyg].streamline,
    simulatePressure: !sl.q, last: ostatni,
    start: { cap: true, taper: 0 }, end: { cap: true, taper: 0 },
  });
  const punktyPF = (sl, n, dodatkowe) => {
    const p = sl.p, out = [];
    for (let i = 0; i < n; i++) out.push([p[3 * i], p[3 * i + 1], sl.q ? sl.q[Math.min(i, sl.q.length - 1)] / 9 : 0.5]);
    if (dodatkowe) for (const d of dodatkowe) out.push([d[0], d[1], out.length ? out[out.length - 1][2] : 0.5]);
    return out;
  };
  const sciezka = obrys => {
    const pa = new Path2D();
    const n = obrys.length;
    if (n < 3) return pa;
    pa.moveTo(obrys[0][0], obrys[0][1]);
    for (let i = 1; i < n; i++) {
      const a = obrys[i], b = obrys[(i + 1) % n];
      pa.quadraticCurveTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2);
    }
    pa.closePath();
    return pa;
  };
  let pelne = new WeakMap();   // gotowe obrysy całych kresek (w jednostkach strony)
  const obrysKreski = (sl, n, ostatni, dodatkowe, naZywo) => {
    const caly = n === sl.p.length / 3 && !dodatkowe;
    if (caly && ostatni) { const c = pelne.get(sl); if (c && c.n === n) return c.pa; }
    let pa;
    const g = PF();
    if (g) pa = sciezka(g(punktyPF(sl, n, dodatkowe), opcjePF(sl, ostatni, naZywo)));
    else {                       // awaryjnie, gdyby biblioteka się nie wczytała: zwykła łamana
      pa = new Path2D(); const p = sl.p; pa.moveTo(p[0], p[1]);
      for (let i = 1; i < n; i++) pa.lineTo(p[3 * i], p[3 * i + 1]);
      pa.zwykla = true;
    }
    if (caly && ostatni) pelne.set(sl, { n, pa });
    return pa;
  };
  const wypelnij = (ctx, s, sl, n, opcje, ostatni, dodatkowe, naZywo) => {
    if (n < 1) return;
    const kol = opcje.kolor || QM.KOLORY[sl.k] || QM.KOLORY[0];
    ctx.save();
    ctx.setTransform(s, 0, 0, s, 0, 0);
    if (opcje.alfa != null) ctx.globalAlpha = opcje.alfa;
    if (n === 1 && !(dodatkowe && dodatkowe.length)) {
      ctx.fillStyle = kol; ctx.beginPath(); ctx.arc(sl.p[0], sl.p[1], (sl.w || 3.4) * 0.8, 0, 7); ctx.fill();
    } else {
      const pa = obrysKreski(sl, n, ostatni, dodatkowe, naZywo);
      if (pa.zwykla) { ctx.strokeStyle = kol; ctx.lineWidth = sl.w || 3.4; ctx.lineCap = ctx.lineJoin = 'round'; ctx.stroke(pa); }
      else { ctx.fillStyle = kol; ctx.fill(pa); }
    }
    ctx.restore();
  };

  /* rysuje ślady do chwili t (Infinity = całość); alfa < 1 przygasza */
  QM.rysuj = (strona, slady, t, opcje) => {
    opcje = opcje || {};
    for (const sl of slady) {
      if (sl.u != null && sl.u <= t) continue;
      const p = sl.p;
      if (!p.length || p[2] > t) continue;
      const N = p.length / 3;
      let n = N;
      if (t !== Infinity) { let i = 0; while (i < N && p[3 * i + 2] <= t) i++; n = i; }
      wypelnij(strona.ctx, strona.s, sl, n, opcje, n === N);
    }
  };

  /* pisanie na żywo: bieżąca kreska powstaje na osobnej, przezroczystej warstwie nad kartką,
     więc każda klatka rysuje tylko ją (z punktami przewidywanymi przez przeglądarkę, jeśli je podaje) */
  QM.dorysuj = (strona, sl, opcje, przewidywane) => {
    const w = strona.warstwa, ctx = strona.wctx;
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, w.width, w.height);
    wypelnij(ctx, strona.s, sl, sl.p.length / 3, opcje || {}, false, przewidywane, true);
  };
  /* haczyki: iPad bywa, że pierwszy (i ostatni) punkt kreski leży obok, pod ostrym kątem do reszty;
     usuwamy krótki odcinek na końcu kreski, który zawraca względem dalszego kierunku */
  QM.przytnij = sl => {
    const p = sl.p;
    const usun = (od) => { p.splice(od * 3, 3); if (sl.q) sl.q.splice(od, 1); };
    const haczyk = (a, b, c) => {          // a–b krótki odcinek, b–c dalszy kierunek
      const ux = p[3 * b] - p[3 * a], uy = p[3 * b + 1] - p[3 * a + 1];
      const vx = p[3 * c] - p[3 * b], vy = p[3 * c + 1] - p[3 * b + 1];
      const du = Math.hypot(ux, uy), dv = Math.hypot(vx, vy);
      return du > 0 && du < 7 && dv > du && (ux * vx + uy * vy) / (du * dv) < 0.2;
    };
    for (let k = 0; k < 2 && p.length / 3 >= 6; k++) if (haczyk(0, 1, Math.min(4, p.length / 3 - 1))) usun(0); else break;
    for (let k = 0; k < 2 && p.length / 3 >= 6; k++) { const n = p.length / 3; if (haczyk(n - 1, n - 2, Math.max(0, n - 5))) usun(n - 1); else break; }
  };
  QM.domknij = (strona, sl, opcje) => {   // po podniesieniu pióra: kreska przechodzi na kartkę, warstwa się czyści
    const w = strona.warstwa;
    strona.wctx.setTransform(1, 0, 0, 1, 0, 0); strona.wctx.clearRect(0, 0, w.width, w.height);
    wypelnij(strona.ctx, strona.s, sl, sl.p.length / 3, opcje || {}, true);
  };

  /* ostatni narysowany punkt do chwili t – do „wskaźnika pióra” */
  QM.pioroW = (slady, t) => {
    let best = null, bt = -1;
    for (const sl of slady) {
      const p = sl.p;
      for (let i = 0; i < p.length && p[i + 2] <= t; i += 3) if (p[i + 2] > bt) { bt = p[i + 2]; best = [p[i], p[i + 1]]; }
    }
    return best && t - bt < 400 ? best : null;
  };

  /* ---------- pióro: zbiera ślady z myszy, palca albo rysika ---------- */
  QM.pioro = (strona, cfg) => {
    // cfg: { aktywne(), czas(), kolor(), grubosc(), tylkoRysik(), gotowy(slad), opcjeRysowania(), nieaktywne(), wykrytoRysik() }
    let sl = null, id = null, przew = null, klatka = 0;
    const c = strona.c;
    const opc = () => (cfg.opcjeRysowania && cfg.opcjeRysowania()) || {};
    const dodaj = e => {
      const [x, y] = strona.punkt(e);
      const p = sl.p;
      if (p.length && Math.abs(p[p.length - 3] - x) + Math.abs(p[p.length - 2] - y) < 0.6) return;
      p.push(x, y, Math.round(cfg.czas()));
      if (sl.q) sl.q.push(Math.max(1, Math.min(9, Math.round((e.pressure || 0.5) * 9))));
    };
    const rysujKlatke = () => { klatka = 0; if (sl) QM.dorysuj(strona, sl, opc(), przew); };
    const zaplanuj = () => { if (!klatka) klatka = requestAnimationFrame(rysujKlatke); };
    c.addEventListener('pointerdown', e => {
      if (cfg.tylkoRysik && cfg.tylkoRysik() && e.pointerType === 'touch') return;
      if (!cfg.aktywne()) { cfg.nieaktywne && cfg.nieaktywne(); return; }
      if (e.pointerType === 'pen') cfg.wykrytoRysik && cfg.wykrytoRysik();
      e.preventDefault();
      try { c.setPointerCapture(e.pointerId); } catch (err) {}
      id = e.pointerId; przew = null;
      sl = { k: cfg.kolor(), p: [] };
      const g = cfg.grubosc ? cfg.grubosc() : 3.4; if (g !== 3.4) sl.w = g;
      if (e.pointerType === 'pen' && e.pressure > 0) sl.q = [];
      dodaj(e); rysujKlatke();
    });
    c.addEventListener('pointermove', e => {
      if (!sl || e.pointerId !== id) return;
      const lista = e.getCoalescedEvents ? e.getCoalescedEvents() : [];
      for (const ev of (lista.length ? lista : [e])) dodaj(ev);
      const pr = e.getPredictedEvents ? e.getPredictedEvents() : [];
      przew = pr.length ? pr.map(ev => strona.punkt(ev)) : null;
      zaplanuj();
    });
    const koniec = e => {
      if (!sl || e.pointerId !== id) return;
      if (e.type === 'pointerup') dodaj(e);
      if (klatka) { cancelAnimationFrame(klatka); klatka = 0; }
      const gotowy = sl; sl = null; id = null; przew = null;
      QM.przytnij(gotowy);
      QM.domknij(strona, gotowy, opc());
      cfg.gotowy(gotowy);
    };
    c.addEventListener('pointerup', koniec);
    c.addEventListener('pointercancel', koniec);
  };

  /* ---------- odtwarzanie jednego nagrania (krok albo odgałęzienie) ---------- */
  const audio = new Audio();       // jeden element: na iPhonie raz odblokowany działa dla kolejnych kroków
  audio.preload = 'auto';
  QM.audio = audio;

  let glosy = [];
  const wczytajGlosy = () => { glosy = window.speechSynthesis ? speechSynthesis.getVoices().filter(v => /^pl/i.test(v.lang)) : []; };
  if (window.speechSynthesis) { wczytajGlosy(); speechSynthesis.addEventListener('voiceschanged', wczytajGlosy); }
  QM.maGlosPolski = () => glosy.length > 0;

  QM.Odtwarzacz = class {
    constructor(strona) { this.strona = strona; this.tempo = 1; this.stan = 'stop'; }
    /* baza: [{slady, alfa?, kolor?}] rysowane w całości; nagranie: rysowane w czasie */
    graj(nagranie, baza, opcje) {
      this.stop();
      opcje = opcje || {};
      this.nagranie = nagranie; this.baza = baza || []; this.opcje = opcje;
      this.t = 0; this.stan = 'gra'; this.mowa = null;
      // podkład: wszystko, co już stoi na kartce
      const st = this.strona, bc = document.createElement('canvas');
      bc.width = st.c.width; bc.height = st.c.height;
      this.podklad = bc;
      this.rysujPodklad();
      const czas = nagranie.czas || 1000;
      return new Promise(ok => {
        this.zakoncz = ok;
        if (nagranie.audio) {
          audio.src = nagranie.audio; audio.playbackRate = this.tempo; audio.currentTime = 0;
          audio.play().catch(() => {});
        } else if (opcje.napis && window.speechSynthesis && opcje.syntezator !== false) {
          speechSynthesis.cancel();
          const u = new SpeechSynthesisUtterance(opcje.napis);
          u.lang = 'pl-PL'; if (glosy[0]) u.voice = glosy[0];
          u.rate = this.tempo;
          this.mowa = u; u.konczy = false;
          u.onend = () => { u.konczy = true; };
          u.onerror = () => { u.konczy = true; };
          speechSynthesis.speak(u);
        }
        let ost = performance.now();
        const krok = now => {
          if (this.stan === 'stop') return;
          const dt = now - ost; ost = now;
          if (this.stan === 'gra') {
            if (nagranie.audio && !audio.paused && !audio.ended) this.t = audio.currentTime * 1000;
            else this.t += dt * this.tempo;
          }
          this.klatka();
          opcje.postep && opcje.postep(Math.min(1, this.t / czas));
          const mowaTrwa = this.mowa && !this.mowa.konczy && speechSynthesis.speaking;
          const audioTrwa = nagranie.audio && !audio.ended && !audio.paused;
          if (this.stan === 'gra' && this.t >= czas && !mowaTrwa && !audioTrwa) { this.stan = 'stop'; this.klatka(true); ok(true); return; }
          this.raf = requestAnimationFrame(krok);
        };
        this.raf = requestAnimationFrame(krok);
      });
    }
    rysujPodklad() {
      const st = this.strona, bctx = this.podklad.getContext('2d');
      const zapas = st.ctx; st.ctx = bctx;
      for (const b of this.baza) QM.rysuj(st, b.slady, Infinity, b);
      st.ctx = zapas;
    }
    klatka(koniec) {
      const st = this.strona;
      if (this.podklad.width !== st.c.width) { this.podklad.width = st.c.width; this.podklad.height = st.c.height; this.rysujPodklad(); }
      st.wyczysc();
      st.ctx.drawImage(this.podklad, 0, 0);
      const t = koniec ? Infinity : this.t;
      QM.rysuj(st, this.nagranie.slady, t);
      if (!koniec) {
        const p = QM.pioroW(this.nagranie.slady, t);
        if (p) {
          const ctx = st.ctx, s = st.s;
          ctx.save(); ctx.fillStyle = 'rgba(0,114,178,.18)'; ctx.beginPath(); ctx.arc(p[0] * s, p[1] * s, 14 * s, 0, 7); ctx.fill(); ctx.restore();
        }
      }
    }
    pauza() {
      if (this.stan !== 'gra') return;
      this.stan = 'pauza';
      if (this.nagranie.audio) audio.pause();
      if (this.mowa && window.speechSynthesis) speechSynthesis.pause();
    }
    wznow() {
      if (this.stan !== 'pauza') return;
      this.stan = 'gra';
      if (this.nagranie.audio && !audio.ended) audio.play().catch(() => {});
      if (this.mowa && window.speechSynthesis) speechSynthesis.resume();
    }
    ustawTempo(v) {
      this.tempo = v; audio.playbackRate = v;
      // syntezator nie zmienia tempa w trakcie wypowiedzi; nowe tempo obowiązuje od następnego kroku
    }
    stop() {
      if (this.raf) cancelAnimationFrame(this.raf);
      const bylo = this.stan !== 'stop';
      this.stan = 'stop';
      audio.pause();
      if (window.speechSynthesis) speechSynthesis.cancel();
      if (bylo && this.zakoncz) this.zakoncz(false);
      this.zakoncz = null;
    }
  };

  /* ---------- zapis na urządzeniu (IndexedDB) ---------- */
  const db = () => new Promise((ok, zle) => {
    const r = indexedDB.open('qm-mowione', 1);
    r.onupgradeneeded = () => r.result.createObjectStore('nagrania');
    r.onsuccess = () => ok(r.result); r.onerror = () => zle(r.error);
  });
  QM.zapiszLokalnie = async (id, dane) => {
    const d = await db();
    return new Promise((ok, zle) => { const tx = d.transaction('nagrania', 'readwrite'); tx.objectStore('nagrania').put(dane, id); tx.oncomplete = ok; tx.onerror = () => zle(tx.error); });
  };
  QM.wczytajLokalnie = async id => {
    try {
      const d = await db();
      return await new Promise(ok => { const r = d.transaction('nagrania').objectStore('nagrania').get(id); r.onsuccess = () => ok(r.result || null); r.onerror = () => ok(null); });
    } catch (e) { return null; }
  };
  QM.usunLokalnie = async id => {
    const d = await db();
    return new Promise(ok => { const tx = d.transaction('nagrania', 'readwrite'); tx.objectStore('nagrania').delete(id); tx.oncomplete = ok; });
  };

  /* kopie zapasowe: przed każdą zmianą, której nie da się cofnąć ręcznie, i po każdym nagraniu */
  const KOPII = 15;
  QM.zapiszKopie = async (id, dane, opis) => {
    const d = await db();
    const klucz = 'kopia:' + id + ':' + Date.now();
    await new Promise((ok, zle) => {
      const tx = d.transaction('nagrania', 'readwrite'), st = tx.objectStore('nagrania');
      st.put({ czas: Date.now(), opis, dane: JSON.parse(JSON.stringify(dane)) }, klucz);
      const r = st.getAllKeys();
      r.onsuccess = () => {
        const moje = r.result.filter(k => String(k).startsWith('kopia:' + id + ':')).sort();
        moje.slice(0, Math.max(0, moje.length - KOPII)).forEach(k => st.delete(k));
      };
      tx.oncomplete = ok; tx.onerror = () => zle(tx.error);
    });
  };
  QM.kopie = async id => {
    try {
      const d = await db();
      return await new Promise(ok => {
        const st = d.transaction('nagrania').objectStore('nagrania'), r = st.getAllKeys(), wynik = [];
        r.onsuccess = () => {
          const moje = r.result.filter(k => String(k).startsWith('kopia:' + id + ':')).sort().reverse();
          if (!moje.length) return ok([]);
          let n = 0;
          moje.forEach((k, i) => { const g = st.get(k); g.onsuccess = () => { wynik[i] = Object.assign({ klucz: k }, g.result); if (++n === moje.length) ok(wynik); }; });
        };
        r.onerror = () => ok([]);
      });
    } catch (e) { return []; }
  };

  QM.wczytajPlik = async id => {
    const r = await fetch('dane/' + encodeURIComponent(id) + '.json', { cache: 'no-cache' });
    if (!r.ok) throw new Error('Brak pliku nagrania dla zadania ' + id + '.');
    return r.json();
  };

  QM.maNagranie = n => !!(n && (n.audio || (n.slady && n.slady.length)));
  QM.czyZastepczy = krok => !(krok.nagranie && krok.nagranie.audio);

  window.QM = QM;
})();
