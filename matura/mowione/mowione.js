/* Q Matura – rozwiązanie mówione (prototyp).
   Wspólne części odtwarzacza (index.html) i narzędzia do nagrywania (nagraj.html).

   Format pliku „qm-mowione/1”:
   { format, id, zastepcze, autor, strona:{w,h}, zadanie:{zrodlo,tresc},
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
      this.c = canvas; this.ctx = canvas.getContext('2d'); this.w = w; this.h = h;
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

  /* rysuje ślady do chwili t (Infinity = całość); alfa < 1 przygasza */
  QM.rysuj = (strona, slady, t, opcje) => {
    const ctx = strona.ctx, s = strona.s;
    opcje = opcje || {};
    ctx.save();
    ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    if (opcje.alfa != null) ctx.globalAlpha = opcje.alfa;
    for (const sl of slady) {
      if (sl.u != null && sl.u <= t) continue;
      const p = sl.p;
      if (!p.length || p[2] > t) continue;
      const kol = opcje.kolor || QM.KOLORY[sl.k] || QM.KOLORY[0];
      const w0 = (sl.w || 3.4) * s;
      ctx.strokeStyle = kol; ctx.fillStyle = kol;
      if (p.length === 3 || p[5] > t) {           // pojedyncza kropka
        ctx.beginPath(); ctx.arc(p[0] * s, p[1] * s, w0 / 2, 0, 7); ctx.fill(); continue;
      }
      if (sl.q) {                                  // grubość z nacisku rysika
        for (let i = 3; i < p.length && p[i + 2] <= t; i += 3) {
          ctx.lineWidth = w0 * (0.45 + sl.q[i / 3] / 9 * 0.9);
          ctx.beginPath(); ctx.moveTo(p[i - 3] * s, p[i - 2] * s); ctx.lineTo(p[i] * s, p[i + 1] * s); ctx.stroke();
        }
        continue;
      }
      ctx.lineWidth = w0;
      ctx.beginPath(); ctx.moveTo(p[0] * s, p[1] * s);
      for (let i = 3; i < p.length && p[i + 2] <= t; i += 3) ctx.lineTo(p[i] * s, p[i + 1] * s);
      ctx.stroke();
    }
    ctx.restore();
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
    // cfg: { aktywne(), czas(), kolor(), grubosc(), tylkoRysik(), gotowy(slad), rysujNaBiezaco(slad) }
    let sl = null, id = null;
    const c = strona.c;
    const dodaj = e => {
      const [x, y] = strona.punkt(e);
      const p = sl.p;
      if (p.length && Math.abs(p[p.length - 3] - x) + Math.abs(p[p.length - 2] - y) < 2) return;
      p.push(x, y, Math.round(cfg.czas()));
      if (sl.q) sl.q.push(Math.max(1, Math.min(9, Math.round((e.pressure || 0.5) * 9))));
    };
    c.addEventListener('pointerdown', e => {
      if (cfg.tylkoRysik && cfg.tylkoRysik() && e.pointerType === 'touch') return;
      if (!cfg.aktywne()) { cfg.nieaktywne && cfg.nieaktywne(); return; }
      if (e.pointerType === 'pen') cfg.wykrytoRysik && cfg.wykrytoRysik();
      e.preventDefault();
      c.setPointerCapture(e.pointerId); id = e.pointerId;
      sl = { k: cfg.kolor(), p: [] };
      const g = cfg.grubosc ? cfg.grubosc() : 3.4; if (g !== 3.4) sl.w = g;
      if (e.pointerType === 'pen' && e.pressure > 0) sl.q = [];
      dodaj(e); cfg.rysujNaBiezaco(sl);
    });
    c.addEventListener('pointermove', e => {
      if (!sl || e.pointerId !== id) return;
      const lista = e.getCoalescedEvents ? e.getCoalescedEvents() : [e];
      for (const ev of (lista.length ? lista : [e])) dodaj(ev);
      cfg.rysujNaBiezaco(sl);
    });
    const koniec = e => {
      if (!sl || e.pointerId !== id) return;
      const gotowy = sl; sl = null; id = null;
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

  QM.wczytajPlik = async id => {
    const r = await fetch('dane/' + encodeURIComponent(id) + '.json', { cache: 'no-cache' });
    if (!r.ok) throw new Error('Brak pliku nagrania dla zadania ' + id + '.');
    return r.json();
  };

  QM.maNagranie = n => !!(n && (n.audio || (n.slady && n.slady.length)));
  QM.czyZastepczy = krok => !(krok.nagranie && krok.nagranie.audio);

  window.QM = QM;
})();
