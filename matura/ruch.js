/* Q Matura: ruchome rysunki w opowieściach (jak w GeoGebrze: suwak zmienia rysunek, uczeń najpierw doświadcza, potem liczy).
   W pliku opowieści wiersz „@ruch <nazwa>” (sam w akapicie) zamienia się w rysunek z rejestru QRuch.F.
   Rysunek jest pomijany przez zakreślacz (klasa .ruch), bo jego teksty zmieniają się przy ruchu.
   Nowy rysunek: QRuch.F['nazwa'] = el => { …buduje SVG i suwak w el… }. Nazwy sprawdza buduj.py. */
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const pl = (v, d) => v.toFixed(d).replace('.', ',');
  const F = {};

  // PP-2026-06-32: kwadrat ABCD o boku 4, |CF| = x, |EB| = 2x; pole trójkąta DEF i ślady prób na wykresie P(x)
  F['kwadrat-def'] = el => {
    const S = 56, O = 26, W = 4 * S + 2 * O;                    // 1 jednostka = 56 px
    const X = u => O + u * S, Y = v => O + (4 - v) * S;
    el.innerHTML = `<svg class="rfig" viewBox="0 0 ${W} ${W}" role="img" aria-label="Kwadrat ABCD i trójkąt DEF zależny od x">
      <polygon class="r-t" points=""/><g class="r-c"></g>
      <rect x="${X(0)}" y="${Y(4)}" width="${4 * S}" height="${4 * S}" class="r-sq"/>
      <polygon class="r-o" points=""/>
      <g class="r-l"><text x="${X(0) - 14}" y="${Y(0) + 16}">A</text><text x="${X(4) + 5}" y="${Y(0) + 16}">B</text>
      <text x="${X(4) + 5}" y="${Y(4) - 6}">C</text><text x="${X(0) - 14}" y="${Y(4) - 6}">D</text>
      <text class="r-E"></text><text class="r-F"></text><text class="r-x i"></text><text class="r-2x i"></text></g>
      <circle class="r-pE" r="7"/><circle class="r-pF" r="7"/></svg>
      <label class="rsl"><span>Przesuń suwak: <i>x</i> = <b class="r-xv"></b></span>
      <input type="range" min="0.05" max="1.95" step="0.05" value="0.5" aria-label="długość x odcinka CF"></label>
      <div class="rout">Pole trójkąta <i>DEF</i>: <b class="r-pv"></b></div>
      <svg class="rgr" viewBox="0 0 300 120" role="img" aria-label="Ślady prób: pole w zależności od x">
      <line x1="34" y1="100" x2="290" y2="100" class="r-ax"/><line x1="34" y1="8" x2="34" y2="100" class="r-ax"/>
      <text x="291" y="104" class="i">x</text><text x="30" y="114">0</text><text x="156" y="114">1</text><text x="280" y="114">2</text><path d="M159 100v4M284 100v4M30 86h4M30 17h4" class="r-ax"/>
      <text x="40" y="14">pole</text><text x="16" y="90">7</text><text x="16" y="21">8</text>
      <g class="r-tr"></g><circle class="r-now" r="5"/></svg>
      <div class="mut rnote">Na wykresie zostają ślady Twoich prób.</div>`;
    const q = s => el.querySelector(s), gx = x => 34 + x / 2 * 250, gy = p => 100 - (p - 6.8) / 1.3 * 90;
    const seen = new Set(), inp = q('input');
    const draw = () => {
      const x = +inp.value, E = [4 - 2 * x, 0], Fp = [4, 4 - x], D = [0, 4];
      const P = 16 - x * (4 - x) - 2 * x - (8 - 4 * x);         // pole kwadratu bez trzech rogów
      const pt = a => a.map(p => X(p[0]) + ',' + Y(p[1])).join(' ');
      q('.r-t').setAttribute('points', pt([D, E, Fp])); q('.r-o').setAttribute('points', pt([D, E, Fp]));
      q('.r-c').innerHTML = [[E, [4, 0], Fp], [Fp, [4, 4], D], [D, [0, 0], E]].map(t => `<polygon points="${pt(t)}"/>`).join('');
      q('.r-pE').setAttribute('cx', X(E[0])); q('.r-pE').setAttribute('cy', Y(0));
      q('.r-pF').setAttribute('cx', X(4)); q('.r-pF').setAttribute('cy', Y(Fp[1]));
      const t = (c, x0, y0, s) => { const e = q(c); e.setAttribute('x', x0); e.setAttribute('y', y0); e.textContent = s };
      t('.r-E', X(E[0]) - 5, Y(0) + 18, 'E'); t('.r-F', X(4) + 8, Y(Fp[1]) + 5, 'F');
      t('.r-x', X(4) + 8, Y(4 - x / 2) + 5, 'x'); t('.r-2x', X(4 - x) - 8, Y(0) + 18, '2x');
      q('.r-xv').textContent = pl(x, 2); q('.r-pv').textContent = pl(P, 2);
      const k = x.toFixed(2);
      if (!seen.has(k)) { seen.add(k); const c = document.createElementNS(NS, 'circle'); c.setAttribute('cx', gx(x)); c.setAttribute('cy', gy(P)); c.setAttribute('r', 3); q('.r-tr').appendChild(c) }
      q('.r-now').setAttribute('cx', gx(x)); q('.r-now').setAttribute('cy', gy(P));
    };
    inp.addEventListener('input', draw); draw();
  };

  // wspólny układ współrzędnych: okno [x0,x1]×[y0,y1], siatka co 1, osie, podpisy co krok k
  function uklad(el, o) {
    const W = 300, H = o.H || Math.round(W * (o.y1 - o.y0) / (o.x1 - o.x0)), gy = o.gy || 1, ky = o.ky || o.k, X = x => (x - o.x0) / (o.x1 - o.x0) * W, Y = y => (o.y1 - y) / (o.y1 - o.y0) * H;
    let g = '';
    for (let x = Math.ceil(o.x0); x <= o.x1; x++) g += `<line x1="${X(x)}" y1="0" x2="${X(x)}" y2="${H}" class="r-gd"/>`;
    for (let y = Math.ceil(o.y0 / gy) * gy; y <= o.y1; y += gy) g += `<line x1="0" y1="${Y(y)}" x2="${W}" y2="${Y(y)}" class="r-gd"/>`;
    let l = '';
    for (let x = Math.ceil(o.x0 / o.k) * o.k; x < o.x1; x += o.k) if (x && X(x) > 12 && X(x) < W - 22) l += `<text x="${X(x) - 4}" y="${Y(0) + 14}">${x < 0 ? '−' + -x : x}</text>`;
    for (let y = Math.ceil(o.y0 / ky) * ky; y < o.y1; y += ky) if (y && Y(y) > 16 && Y(y) < H - 8) l += `<text x="${X(0) + 4}" y="${Y(y) + 4}">${y < 0 ? '−' + -y : y}</text>`;
    el.innerHTML = `<svg class="rfig rk" viewBox="0 0 ${W} ${H}" role="img" aria-label="${o.aria}">${g}
      <line x1="0" y1="${Y(0)}" x2="${W}" y2="${Y(0)}" class="r-axs"/><line x1="${X(0)}" y1="0" x2="${X(0)}" y2="${H}" class="r-axs"/>
      <text x="${W - 10}" y="${Y(0) - 6}" class="i">x</text><text x="${X(0) + 6}" y="12" class="i">y</text><g class="r-lb">${l}</g>
      <g class="r-pl"></g></svg>
      <label class="rsl"><span>Przesuń suwak: <i>m</i> = <b class="r-mv"></b></span>
      <input type="range" min="${o.m0}" max="${o.m1}" step="${o.st}" value="${o.mv}" aria-label="wartość parametru m"></label>
      <div class="rout"></div>`;
    const path = f => { let d = ''; for (let i = 0; i <= 150; i++) { const x = o.x0 + (o.x1 - o.x0) * i / 150, y = Math.max(o.y0 - 5, Math.min(o.y1 + 5, f(x))); d += (i ? 'L' : 'M') + X(x).toFixed(1) + ',' + Y(y).toFixed(1) } return d };
    return { X, Y, path, pl: el.querySelector('.r-pl'), inp: el.querySelector('input'), out: el.querySelector('.rout'), mv: el.querySelector('.r-mv') };
  }
  const mm = v => (v < 0 ? '−' : '') + pl(Math.abs(v), 2).replace(/,00$/, '').replace(/(,\d)0$/, '$1');

  // PP-2026-08-12: prosta y = 5x + m² + 6m; punkt przecięcia z osią Oy nigdy nie schodzi poniżej −9
  F['prosta-m'] = el => {
    const U = uklad(el, { x0: -3, x1: 3, y0: -12, y1: 6, k: 1, H: 330, gy: 3, ky: 3, m0: -7, m1: 1, st: 0.25, mv: 0, aria: 'Prosta y = 5x + m² + 6m zależna od m' });
    const draw = () => {
      const m = +U.inp.value, b = m * m + 6 * m;
      U.pl.innerHTML = `<circle cx="${U.X(0)}" cy="${U.Y(-9)}" r="6" class="r-cel"/><path d="${U.path(x => 5 * x + b)}" class="r-cv"/><circle cx="${U.X(0)}" cy="${U.Y(Math.max(-12, Math.min(6, b)))}" r="5" class="r-pt"/>`;
      U.mv.textContent = mm(m);
      U.out.innerHTML = `Wykres przecina oś <i>Oy</i> w punkcie (0, <b>${mm(b)}</b>)${Math.abs(b + 9) < 1e-9 ? ' – to szukany punkt' : ''}.`;
    };
    U.inp.addEventListener('input', draw); draw();
  };

  // PR-2025-06-5: parabola y = x² + 2mx + 2m − 1; zawsze przechodzi przez (−1, 0); obie strony warunku z treści
  F['parabola-m'] = el => {
    const U = uklad(el, { x0: -7, x1: 4, y0: -6, y1: 6, k: 2, m0: -1.5, m1: 3.5, st: 0.1, mv: 0, aria: 'Parabola y = x² + 2mx + 2m − 1 zależna od m' });
    const draw = () => {
      const m = Math.round(+U.inp.value * 10) / 10, r = [-1, 1 - 2 * m], two = Math.abs(r[1] + 1) > 1e-9;
      U.pl.innerHTML = `<path d="${U.path(x => x * x + 2 * m * x + 2 * m - 1)}" class="r-cv"/>` + r.map(x => x >= -7 && x <= 4 ? `<circle cx="${U.X(x)}" cy="${U.Y(0)}" r="5" class="r-pt"/>` : '').join('');
      U.mv.textContent = mm(m);
      const L = m * (r[0] * r[0] + r[1] * r[1]), R = 3 * m * r[0] * r[1] + 2;
      U.out.innerHTML = two ? `Rozwiązania: <b>${mm(r[0])}</b> i <b>${mm(r[1])}</b>.<br>Warunek: lewa strona <b>${mm(L)}</b>, prawa strona <b>${mm(R)}</b>${Math.abs(L - R) < 1e-9 ? ' – <b>są równe</b>' : ''}.`
        : 'Jedno rozwiązanie: <b>−1</b>. Parabola tylko dotyka osi <i>Ox</i>.';
    };
    U.inp.addEventListener('input', draw); draw();
  };

  // PR-2024-12-5: społeczność 1000 osób jako siatka 25 × 40 kosteczek; przyciski podświetlają zbiory z zadania
  // B – wyższe wykształcenie (350 osób, pierwsze 14 wierszy), A – dobrze zna niemiecki (245 w B i 260 poza B)
  F['spolecznosc-1000'] = el => {
    const C = 25, R = 40, s = 12, W = C * s, H = R * s;
    let cells = '';
    for (let i = 0; i < 1000; i++) {
      const b = i < 350, a = b ? i < 245 : i - 350 < 260;
      cells += `<rect x="${(i % C) * s + 1}" y="${Math.floor(i / C) * s + 1}" width="${s - 2}" height="${s - 2}" rx="2" class="${b ? 'qB' : 'qN'} ${a ? 'qA' : 'qX'}"/>`;
    }
    const M = [
      ['all', 'Wszyscy', 'Każda kosteczka to jedna osoba ze społeczności liczącej <b>1000</b> osób.'],
      ['B', 'Wyższe wykształcenie', 'Wyższe wykształcenie ma <b>350</b> osób, czyli $P(B)=0{,}35$.'],
      ['A', 'Zna niemiecki', 'Niemiecki zna <b>245 + 260 = 505</b> osób, czyli $P(A)=0{,}505$.'],
      ['AB', 'Jedno i drugie', 'Wyższe wykształcenie i znajomość niemieckiego ma <b>245</b> osób, czyli $P(A\\cap B)=0{,}245$.'],
      ['war', 'Wiemy, że zna niemiecki', 'Losujemy tylko spośród <b>505</b> osób znających niemiecki. Wyższe wykształcenie ma <b>245</b> z nich: $P(B\\,|\\,A)=\\frac{245}{505}\\approx0{,}49$.']
    ];
    el.innerHTML = `<div class="rchips">${M.map(([k, n]) => `<button type="button" class="chip" data-m="${k}">${n}</button>`).join('')}</div>
      <svg class="rfig rgrid" viewBox="0 0 ${W} ${H}" role="img" aria-label="Społeczność 1000 osób: siatka 25 na 40">${cells}
      <line x1="0" y1="${14 * s}" x2="${W}" y2="${14 * s}" class="r-sep"/></svg>
      <div class="rout"></div><div class="mut rnote">Górne 14 wierszy to osoby z wyższym wykształceniem, dolne 26 – bez niego.</div>`;
    const svg = el.querySelector('svg'), out = el.querySelector('.rout');
    const set = k => {
      svg.setAttribute('data-m', k);
      el.querySelectorAll('[data-m]').forEach(b => b.tagName === 'BUTTON' && b.classList.toggle('on', b.dataset.m === k));
      out.innerHTML = M.find(m => m[0] === k)[2];
      if (window.renderMathInElement) renderMathInElement(out, { delimiters: [{ left: '$', right: '$', display: false }], throwOnError: false });
    };
    el.querySelectorAll('button[data-m]').forEach(b => b.onclick = () => set(b.dataset.m));
    set('all');
  };

  window.QRuch = {
    F,
    // „@ruch nazwa” → miejsce na rysunek (przed parsowaniem Markdown)
    prep(s) { return s.replace(/^@ruch\s+([\w-]+)\s*$/gm, (_, n) => `<div class="ruch" data-ruch="${n}"></div>`) },
    mount(root) {
      (root || document).querySelectorAll('.ruch[data-ruch]:not([data-ok])').forEach(el => {
        const f = F[el.dataset.ruch]; el.dataset.ok = 1;
        if (f) f(el); else el.textContent = '';
      });
    }
  };
})();
