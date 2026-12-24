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

  // PP-2024-12-1: |x + 4| = 7 – na osi liczby odległe od −4 o 7 (rysunek bez suwaka)
  F['os-odl-4-7'] = el => {
    const x0 = -12.6, x1 = 4.8, L = 8, R = 292, X = u => L + (u - x0) / (x1 - x0) * (R - L), A = 86;
    let t = '';
    for (let u = -12; u <= 4; u++) t += `<line x1="${X(u)}" y1="${A - 4}" x2="${X(u)}" y2="${A + 4}" class="r-ax"/>`;
    const lab = (u, s, c) => `<text x="${X(u)}" y="${A + 22}" text-anchor="middle"${c ? ` class="${c}"` : ''}>${s}</text>`;
    const luk = (a, b) => `<path d="M${X(a)} ${A - 9}Q${(X(a) + X(b)) / 2} ${A - 62} ${X(b)} ${A - 9}" class="r-lk"/>`;
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 116" role="img" aria-label="Oś liczbowa: liczby −11 i 3 leżą w odległości 7 od liczby −4">
      <line x1="${L}" y1="${A}" x2="${R}" y2="${A}" class="r-axs"/><path d="M${R} ${A}l-8 -4v8z" class="r-ah"/>${t}
      ${luk(-11, -4)}${luk(-4, 3)}
      <text x="${(X(-11) + X(-4)) / 2}" y="${A - 40}" text-anchor="middle" class="r-od">7</text>
      <text x="${(X(-4) + X(3)) / 2}" y="${A - 40}" text-anchor="middle" class="r-od">7</text>
      ${lab(-11, '−11', 'r-wy')}${lab(-4, '−4')}${lab(0, '0', 'r-0')}${lab(3, '3', 'r-wy')}
      <text x="${R - 4}" y="${A - 9}" class="i">x</text>
      <circle cx="${X(-4)}" cy="${A}" r="5.5" class="r-sr"/><circle cx="${X(-11)}" cy="${A}" r="6" class="r-pt"/><circle cx="${X(3)}" cy="${A}" r="6" class="r-pt"/></svg>`;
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

  // wykres „ślady prób”: każda wartość suwaka zostawia kropkę (jak w kwadrat-def); o = {x0,x1,y0,y1,xt:[...],yt:[...],xl,yl}
  function slady(o) {
    const gx = x => 34 + (x - o.x0) / (o.x1 - o.x0) * 250, gy = y => 100 - (y - o.y0) / (o.y1 - o.y0) * 90;
    const t = (v, d) => (o.fmt ? o.fmt(v) : pl(v, d || 0).replace(/,0+$/, ''));
    const html = `<svg class="rgr" viewBox="0 0 300 120" role="img" aria-label="Ślady prób">
      <line x1="34" y1="100" x2="290" y2="100" class="r-ax"/><line x1="34" y1="8" x2="34" y2="100" class="r-ax"/>
      ${o.xt.map(x => `<path d="M${gx(x)} 100v4" class="r-ax"/><text x="${gx(x)}" y="114" text-anchor="middle">${t(x)}</text>`).join('')}
      ${o.yt.map(y => `<path d="M30 ${gy(y)}h4" class="r-ax"/><text x="2" y="${gy(y) + 4}">${t(y)}</text>`).join('')}
      <text x="290" y="96" text-anchor="end" class="${o.rom ? '' : 'i'}">${o.xl}</text><text x="40" y="14" class="${o.rom ? '' : 'i'}">${o.yl}</text>
      <g class="r-tr"></g><circle class="r-now" r="5"/></svg><div class="mut rnote">Na wykresie zostają ślady Twoich prób.</div>`;
    let svg = null; const seen = new Set();
    return {
      html,
      bind(el) { svg = el.querySelector('.rgr') },
      add(x, y) {
        const k = x.toFixed(3);
        if (!seen.has(k)) { seen.add(k); const c = document.createElementNS(NS, 'circle'); c.setAttribute('cx', gx(x)); c.setAttribute('cy', gy(y)); c.setAttribute('r', 3); svg.querySelector('.r-tr').appendChild(c) }
        const n = svg.querySelector('.r-now'); n.setAttribute('cx', gx(x)); n.setAttribute('cy', gy(y));
      }
    };
  }

  // PR-2025-05-12.2: przekrój osiowy stożka; ramiona trójkąta są styczne do półokręgu o promieniu 5 (odległość środka podstawy od tworzącej)
  F['stozek-5'] = el => {
    const S = 11.5, X = x => 150 + x * S, Y = y => 176 - y * S;
    const G = slady({ x0: 5, x1: 14, y0: 300, y1: 900, xt: [5, 8, 11, 14], yt: [300, 600, 900], xl: 'h', yl: 'V' });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 190" role="img" aria-label="Przekrój osiowy stożka i półokrąg o promieniu 5">
      <path d="M${X(-5)},${Y(0)} A${5 * S},${5 * S} 0 0 1 ${X(5)},${Y(0)}" class="r-arc"/>
      <polygon class="r-t" points=""/><polygon class="r-o" points=""/><line class="r-h" x1="${X(0)}" y1="${Y(0)}"/><line class="r-d"/>
      <circle cx="${X(0)}" cy="${Y(0)}" r="3.5" class="r-pt"/><text class="r-lh i"></text><text class="r-l5">5</text><text class="r-lr i"></text></svg>
      <label class="rsl"><span>Przesuń suwak: wysokość <i>h</i> = <b class="r-hv"></b></span>
      <input type="range" min="5.5" max="14" step="0.1" value="7" aria-label="wysokość stożka h"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const h = +inp.value, r = 5 * h / Math.sqrt(h * h - 25), V = Math.PI / 3 * r * r * h, L2 = r * r + h * h;
      const P = [h * h / L2 * r, h - h * h / L2 * h];               // spodek prostopadłej z O na tworzącą
      const pts = [[-r, 0], [r, 0], [0, h]].map(p => X(p[0]) + ',' + Y(p[1])).join(' ');
      q('.r-t').setAttribute('points', pts); q('.r-o').setAttribute('points', pts);
      const ln = (c, a, b) => { const e = q(c); e.setAttribute('x1', X(a[0])); e.setAttribute('y1', Y(a[1])); e.setAttribute('x2', X(b[0])); e.setAttribute('y2', Y(b[1])) };
      ln('.r-h', [0, 0], [0, h]); ln('.r-d', [0, 0], P);
      const tx = (c, x, y, s) => { const e = q(c); e.setAttribute('x', x); e.setAttribute('y', y); e.textContent = s };
      tx('.r-lh', X(0) - 14, Y(h * 0.78), 'h'); tx('.r-l5', X(P[0] / 2) + 2, Y(P[1] / 2) + 14, '5'); tx('.r-lr', X(-r / 2), Y(0) + 13, 'r');
      q('.r-hv').textContent = pl(h, 1);
      q('.rout').innerHTML = `Promień podstawy <i>r</i> ≈ <b>${pl(r, 2)}</b>, objętość <i>V</i> ≈ <b>${pl(V, 1)}</b>`;
      G.add(h, V);
    };
    inp.addEventListener('input', draw); draw();
  };

  // PR-2022-12-7: przeciętny koszt litra oleju K(x) przy produkcji 480 + x litrów dziennie
  F['olejarnia'] = el => {
    const K = x => (22 * x * x - 621.5 * x + 23430) / (480 + x);
    const G = slady({ x0: 480, x1: 530, y0: 30, y1: 90, xt: [480, 505, 530], yt: [30, 60, 90], xl: 'litry', yl: 'zł za litr', rom: 1 });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 150" role="img" aria-label="Zbiornik z dzienną produkcją oleju">
      <rect x="110" y="12" width="80" height="120" rx="10" class="r-sq"/><rect class="r-oil" x="112" width="76" rx="8"/>
      <text class="r-lv" x="200" y="0"></text><text x="20" y="40" class="r-cap">dzienna</text><text x="20" y="56" class="r-cap">produkcja</text></svg>
      <label class="rsl"><span>Przesuń suwak: produkcja = <b class="r-pv"></b> litrów dziennie</span>
      <input type="range" min="480" max="530" step="1" value="500" aria-label="dzienna produkcja w litrach"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const l = +inp.value, x = l - 480, k = K(x), hgt = 20 + (l - 480) / 50 * 96;
      const o = q('.r-oil'); o.setAttribute('y', 130 - hgt); o.setAttribute('height', hgt);
      const t = q('.r-lv'); t.setAttribute('y', 134 - hgt); t.textContent = l + ' l';
      q('.r-pv').textContent = l;
      q('.rout').innerHTML = `Przeciętny koszt jednego litra: <b>${pl(k, 2)}&nbsp;zł</b>`;
      G.add(l, k);
    };
    inp.addEventListener('input', draw); draw();
  };


  // PR-2024-12-13.2: czworokąt OBCD pod wykresem f(x) = (12x − 84)/(x − 8); wierzchołek C wędruje po wykresie
  F['czworokat-f'] = el => {
    const f = x => (12 * x - 84) / (x - 8), P = x => 21 / 4 * (x * x - 56) / (x - 8);
    const S = 26, X = x => 30 + x * S, Y = y => 196 - y * S / 1.6;
    const G = slady({ x0: 0, x1: 7, y0: 30, y1: 60, xt: [0, 3.5, 7], yt: [30, 45, 60], xl: 'x', yl: 'P', fmt: v => pl(v, 1).replace(/,0$/, '') });
    let d = ''; for (let i = 0; i <= 80; i++) { const x = 7.6 * i / 80; d += (i ? 'L' : 'M') + X(x).toFixed(1) + ',' + Y(Math.max(-1.5, f(x))).toFixed(1) }
    el.innerHTML = `<svg class="rfig" viewBox="0 0 270 214" role="img" aria-label="Czworokąt OBCD pod wykresem funkcji f">
      <line x1="${X(0)}" y1="${Y(0)}" x2="${X(8.5)}" y2="${Y(0)}" class="r-axs"/><line x1="${X(0)}" y1="${Y(-1)}" x2="${X(0)}" y2="${Y(14)}" class="r-axs"/>
      <text x="${X(8.5) - 6}" y="${Y(0) - 6}" class="i">x</text><text x="${X(0) + 6}" y="12" class="i">y</text>
      <path d="${d}" class="r-cv"/><polygon class="r-t" points=""/><polygon class="r-o" points=""/>
      <g class="r-lb"><text x="${X(0) - 14}" y="${Y(0) + 14}">O</text><text x="${X(7) - 4}" y="${Y(0) + 15}">B</text><text x="${X(0) - 16}" y="${Y(10.5) + 4}">D</text><text class="r-lC"></text></g>
      <circle class="r-pt" r="6"/></svg>
      <label class="rsl"><span>Przesuń suwak: <i>x</i> = <b class="r-xv"></b></span>
      <input type="range" min="0.2" max="6.8" step="0.1" value="3" aria-label="pierwsza współrzędna punktu C"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const x = +inp.value, y = f(x), pts = [[0, 0], [7, 0], [x, y], [0, 10.5]].map(p => X(p[0]) + ',' + Y(p[1])).join(' ');
      q('.r-t').setAttribute('points', pts); q('.r-o').setAttribute('points', pts);
      const c = q('.r-pt'); c.setAttribute('cx', X(x)); c.setAttribute('cy', Y(y));
      const l = q('.r-lC'); l.setAttribute('x', X(x) + 8); l.setAttribute('y', Y(y) - 8); l.textContent = 'C';
      q('.r-xv').textContent = pl(x, 1);
      q('.rout').innerHTML = `Pole czworokąta <i>OBCD</i> ≈ <b>${pl(P(x), 2)}</b>`;
      G.add(x, P(x));
    };
    inp.addEventListener('input', draw); draw();
  };


  // PR-2025-06-12.2: graniastosłup prawidłowy trójkątny o polu powierzchni całkowitej 24√3; krawędź podstawy a, wysokość H(a)
  F['graniastoslup-24'] = el => {
    const Hf = a => Math.sqrt(3) * (48 - a * a) / (6 * a), V = a => 6 * a - a * a * a / 8;
    const S = 19, P = (x, z, y) => [60 + S * (x + 0.42 * z), 186 - S * (y + 0.3 * z)];
    const G = slady({ x0: 1, x1: 7, y0: 0, y1: 18, xt: [1, 4, 7], yt: [0, 8, 16], xl: 'a', yl: 'V' });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 200" role="img" aria-label="Graniastosłup prawidłowy trójkątny zależny od krawędzi podstawy">
      <polygon class="r-t"/><g class="r-e"></g><text class="r-la i"></text><text class="r-lH i"></text></svg>
      <label class="rsl"><span>Przesuń suwak: krawędź podstawy <i>a</i> = <b class="r-av"></b></span>
      <input type="range" min="1.5" max="6.8" step="0.1" value="2.5" aria-label="krawędź podstawy a"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const a = +inp.value, H = Hf(a), zb = a * Math.sqrt(3) / 2;
      const B = [P(0, 0, 0), P(a, 0, 0), P(a / 2, zb, 0)], T = [P(0, 0, H), P(a, 0, H), P(a / 2, zb, H)];
      const L = (u, v, d) => `<line x1="${u[0]}" y1="${u[1]}" x2="${v[0]}" y2="${v[1]}" class="${d ? 'r-h' : 'r-axs'}"/>`;
      q('.r-t').setAttribute('points', [B[0], B[1], T[1], T[0]].map(p => p.join(',')).join(' '));
      q('.r-e').innerHTML = L(B[0], B[1]) + L(B[0], B[2], 1) + L(B[1], B[2], 1) + L(B[2], T[2], 1) + L(B[0], T[0]) + L(B[1], T[1]) + L(T[0], T[1]) + L(T[1], T[2]) + L(T[2], T[0]);
      const tx = (c, x, y, s) => { const e = q(c); e.setAttribute('x', x); e.setAttribute('y', y); e.textContent = s };
      tx('.r-la', (B[0][0] + B[1][0]) / 2 - 4, B[0][1] + 14, 'a'); tx('.r-lH', B[0][0] - 14, (B[0][1] + T[0][1]) / 2 + 4, 'H');
      q('.r-av').textContent = pl(a, 1);
      q('.rout').innerHTML = `Wysokość <i>H</i> ≈ <b>${pl(H, 2)}</b>, objętość <i>V</i> ≈ <b>${pl(V(a), 2)}</b>`;
      G.add(a, V(a));
    };
    inp.addEventListener('input', draw); draw();
  };


  // PR-2024-05-13.2: graniastosłup prawidłowy trójkątny o objętości 3456; pole P(a), a ∈ (0, 8√3], dalszy ciąg wykresu kreskowany (minimum dla a = 24 poza przedziałem)
  F['graniastoslup-3456'] = el => {
    const R = 8 * Math.sqrt(3), P = a => a * a * Math.sqrt(3) / 2 + 13824 * Math.sqrt(3) / a, Hf = a => 13824 / (a * a * Math.sqrt(3));
    const X = a => 112 + a * 5.4, Y = p => 178 - (p - 1000) / 3000 * 158, S = 1.25;
    const krzywa = (a, b) => { let d = ''; for (let i = 0; i <= 60; i++) { const x = a + (b - a) * i / 60; d += (i ? 'L' : 'M') + X(x).toFixed(1) + ' ' + Y(P(x)).toFixed(1) } return d };
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 206" role="img" aria-label="Graniastosłup o objętości 3456 i wykres jego pola powierzchni całkowitej">
      <polygon class="r-t"/><g class="r-e"></g>
      <path d="M${X(0)} 178H292M${X(0)} 178V12" class="r-ax"/>
      ${[8, 16, 24, 32].map(v => `<path d="M${X(v)} 178v4" class="r-ax"/><text x="${X(v)}" y="195" text-anchor="middle">${v}</text>`).join('')}
      ${[1000, 2000, 3000, 4000].map(v => `<path d="M${X(0) - 4} ${Y(v)}h4" class="r-ax"/><text x="${X(0) - 7}" y="${Y(v) + 4}" text-anchor="end">${v}</text>`).join('')}
      <text x="292" y="172" text-anchor="end" class="i">a</text><text x="${X(0) + 7}" y="18" class="i">P</text>
      <path d="${krzywa(6.1, R)}" class="r-axs" fill="none"/><path d="${krzywa(R, 33)}" class="r-h" fill="none"/>
      <circle r="5" class="r-now"/></svg>
      <label class="rsl"><span>Przesuń suwak: krawędź podstawy <i>a</i> = <b class="r-av"></b></span>
      <input type="range" min="80" max="139" step="1" value="90" aria-label="krawędź podstawy a"></label>
      <div class="rout"></div>`;
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const k = +inp.value, a = k === 139 ? R : k / 10, H = Hf(a), z = a * Math.sqrt(3) / 2;
      const pt = (x, w, y) => [22 + S * (x + 0.42 * w), 178 - S * (y + 0.3 * w)];
      const B = [pt(0, 0, 0), pt(a, 0, 0), pt(a / 2, z, 0)], T = [pt(0, 0, H), pt(a, 0, H), pt(a / 2, z, H)];
      const L = (u, v, d) => `<line x1="${u[0]}" y1="${u[1]}" x2="${v[0]}" y2="${v[1]}" class="${d ? 'r-h' : 'r-axs'}"/>`;
      q('.r-t').setAttribute('points', [B[0], B[1], T[1], T[0]].map(p => p.join(',')).join(' '));
      q('.r-e').innerHTML = L(B[0], B[1]) + L(B[0], B[2], 1) + L(B[1], B[2], 1) + L(B[2], T[2], 1) + L(B[0], T[0]) + L(B[1], T[1]) + L(T[0], T[1]) + L(T[1], T[2]) + L(T[2], T[0]);
      const c = q('.r-now'); c.setAttribute('cx', X(a)); c.setAttribute('cy', Y(P(a)));
      q('.r-av').textContent = k === 139 ? '8√3' : pl(a, 1);
      q('.rout').innerHTML = `Wysokość <i>H</i> ≈ <b>${pl(H, 1)}</b>, pole <i>P</i> ≈ <b>${pl(P(a), 0)}</b>`;
    };
    inp.addEventListener('input', draw); draw();
  };

  // PP-2026-12-34: trójkąt KLM w kwadracie o boku 12; |AK| = x, |DM| = 2x, |CL| = 3x; pole P(x) = 4x² − 18x + 72
  F['trojkat-klm'] = el => {
    const P = x => 4 * x * x - 18 * x + 72, S = 14, X = v => 66 + v * S, Y = v => 188 - v * S;
    const G = slady({ x0: 0, x1: 4, y0: 45, y1: 75, xt: [0, 1, 2, 3, 4], yt: [50, 60, 70], xl: 'x', yl: 'P' });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 212" role="img" aria-label="Trójkąt KLM wpisany w kwadrat ABCD">
      <polygon class="r-t"/><path d="M${X(0)} ${Y(0)}H${X(12)}V${Y(12)}H${X(0)}Z" class="r-axs" fill="none"/><polygon class="r-o"/>
      <g class="r-lb"><text x="${X(0) - 15}" y="${Y(0) + 15}">A</text><text x="${X(12) + 6}" y="${Y(0) + 15}">B</text><text x="${X(12) + 6}" y="${Y(12) - 4}">C</text><text x="${X(0) - 15}" y="${Y(12) - 4}">D</text>
      <text class="r-lK">K</text><text class="r-lL">L</text><text class="r-lM">M</text></g></svg>
      <label class="rsl"><span>Przesuń suwak: <i>x</i> = |<i>AK</i>| = <b class="r-xv"></b></span>
      <input type="range" min="0.1" max="3.9" step="0.05" value="1" aria-label="długość odcinka AK"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const x = +inp.value, K = [0, x], L = [12, 12 - 3 * x], M = [2 * x, 12], pts = [K, L, M].map(p => X(p[0]) + ',' + Y(p[1])).join(' ');
      q('.r-t').setAttribute('points', pts); q('.r-o').setAttribute('points', pts);
      const at = (c, u, v) => { const e = q(c); e.setAttribute('x', u); e.setAttribute('y', v) };
      at('.r-lK', X(0) - 15, Y(Math.max(x, .9)) + 4); at('.r-lL', X(12) + 6, Y(Math.min(L[1], 11.1)) + 4); at('.r-lM', X(M[0]) - 5, Y(12) - 5);
      q('.r-xv').textContent = pl(x, 2);
      q('.rout').innerHTML = `Pole trójkąta <i>KLM</i> ≈ <b>${pl(P(x), 2)}</b>`;
      G.add(x, P(x));
    };
    inp.addEventListener('input', draw); draw();
  };

  // PP-2024-08-30: x + y = 12; pole 2x² + y² jako suma pól dwóch kwadratów o boku x i jednego o boku y
  F['suma-kwadratow'] = el => {
    const f = x => 2 * x * x + (12 - x) * (12 - x), p0 = v => pl(v, 2).replace(/,00$|0$/, ''), S = 11, X0 = 84;
    const G = slady({ x0: 0, x1: 12, y0: 60, y1: 300, xt: [0, 2, 4, 6, 8, 10, 12], yt: [100, 200, 300], xl: 'x', yl: 'f' });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 296" role="img" aria-label="Odcinek długości 12 podzielony na części x i y, na nich dwa kwadraty o boku x i jeden o boku y">
      <g style="stroke:var(--card,#fff);stroke-width:2"><rect class="r-t r-a" style="stroke:inherit"/><rect class="r-t r-b" style="stroke:inherit"/><rect class="r-t r-c" style="stroke:inherit"/></g><path d="M${X0} 148h${12 * S}" class="r-axs" fill="none"/>
      <g class="r-lb"><text class="r-la" text-anchor="middle">x²</text><text class="r-lbb" text-anchor="middle">x²</text><text class="r-lc" text-anchor="middle">y²</text></g></svg>
      <label class="rsl"><span>Przesuń suwak: <i>x</i> = <b class="r-xv"></b>, <i>y</i> = <b class="r-yv"></b></span>
      <input type="range" min="0" max="12" step="0.25" value="9" aria-label="liczba x"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const box = (c, x, y, a) => { const e = q(c); e.setAttribute('x', x); e.setAttribute('y', y); e.setAttribute('width', a); e.setAttribute('height', a) };
    const at = (c, u, v, a) => { const e = q(c); e.setAttribute('x', u); e.setAttribute('y', v); e.style.display = a < 1.8 ? 'none' : '' };
    const draw = () => {
      const x = +inp.value, y = 12 - x, a = x * S, b = y * S;
      box('.r-a', X0, 148 - a, a); box('.r-b', X0, 148, a); box('.r-c', X0 + a, 148 - b, b);
      at('.r-la', X0 + a / 2, 148 - a / 2 + 5, x); at('.r-lbb', X0 + a / 2, 148 + a / 2 + 5, x); at('.r-lc', X0 + a + b / 2, 148 - b / 2 + 5, y);
      q('.r-xv').textContent = p0(x); q('.r-yv').textContent = p0(y);
      q('.rout').innerHTML = `2<i>x</i>² + <i>y</i>² = <b>${p0(f(x))}</b>`;
      G.add(x, f(x));
    };
    inp.addEventListener('input', draw); draw();
  };

  // PR-2023-06-10: y = mx² − (m + 1)x − 2m + 3; warunek 1/x₁² + 1/x₂² < 1
  F['odwrotnosci-m'] = el => {
    const U = uklad(el, { x0: -7, x1: 7, y0: -20, y1: 20, k: 1, kx: 2, gy: 5, ky: 5, H: 300, m0: -10, m1: 2, st: 0.05, mv: -3, aria: 'Parabola y = mx² − (m + 1)x − 2m + 3 zależna od m' });
    const draw = () => {
      const m = Math.round(+U.inp.value * 20) / 20, D = (9 * m - 1) * (m - 1), li = Math.abs(m) < 1e-9;
      const r = li ? [3] : D < -1e-9 ? [] : D < 1e-9 ? [(m + 1) / (2 * m)] : [(m + 1 - Math.sqrt(D)) / (2 * m), (m + 1 + Math.sqrt(D)) / (2 * m)].sort((u, v) => u - v);
      U.pl.innerHTML = `<path d="${U.path(x => m * x * x - (m + 1) * x - 2 * m + 3)}" class="r-cv"/>` + r.map(x => x >= -7 && x <= 7 ? `<circle cx="${U.X(x)}" cy="${U.Y(0)}" r="5" class="r-pt"/>` : '').join('');
      U.mv.textContent = pl(m, 2).replace(/,00$|0$/, '').replace('-', '−');
      const s = r.length === 2 && r.every(x => Math.abs(x) > 1e-9) ? r.reduce((a, x) => a + 1 / (x * x), 0) : NaN;
      U.out.innerHTML = li ? 'Równanie jest liniowe i ma jedno rozwiązanie.' : r.length < 2 ? (r.length ? 'Jedno rozwiązanie.' : 'Brak rozwiązań rzeczywistych.')
        : `Rozwiązania: <b>${mm(r[0])}</b> i <b>${mm(r[1])}</b>.<br>` + (isNaN(s) ? 'Jedno z rozwiązań jest równe zeru.' : `Suma odwrotności kwadratów: <b>${pl(s, 3)}</b>`);
    };
    U.inp.addEventListener('input', draw); draw();
  };

  // PR-2023-06-13: graniastosłup prawidłowy czworokątny, odcinek od środka podstawy do górnego wierzchołka ma długość d; V(h) = 2(d² − h²)h
  F['graniastoslup-d'] = el => {
    const V = h => 2 * (1 - h * h) * h, S = 118;
    const G = slady({ x0: 0, x1: 1, y0: 0, y1: 0.85, xt: [0, 0.2, 0.4, 0.6, 0.8, 1], yt: [0.2, 0.4, 0.6, 0.8], xl: 'h/d', yl: 'V/d³', fmt: v => mm(v) });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 210" role="img" aria-label="Graniastosłup prawidłowy czworokątny, w którym odcinek od środka podstawy do wierzchołka górnej podstawy ma stałą długość d">
      <polygon class="r-t"/><g class="r-e"></g><g class="r-lb"><text class="r-lh">h</text><text class="r-ld">d</text></g></svg>
      <label class="rsl"><span>Przesuń suwak: wysokość <i>h</i> = <b class="r-xv"></b> <i>d</i></span>
      <input type="range" min="0.02" max="0.98" step="0.02" value="0.9" aria-label="wysokość graniastosłupa jako część długości d"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const h = +inp.value, a = Math.sqrt(2 * (1 - h * h)), w = a / 2;
      const P = (x, y, z) => [150 + S * (x + 0.32 * y), 166 - S * (z + 0.3 * y)];
      const A = P(-w, -w, 0), B = P(w, -w, 0), C = P(w, w, 0), D = P(-w, w, 0), E = P(-w, -w, h), F1 = P(w, -w, h), G1 = P(w, w, h), H = P(-w, w, h), O = P(0, 0, 0);
      const L = (u, v, c) => `<line x1="${u[0]}" y1="${u[1]}" x2="${v[0]}" y2="${v[1]}" class="${c || 'r-axs'}"/>`;
      q('.r-t').setAttribute('points', [A, B, C, G1, H, E].map(p => p.join(',')).join(' '));
      q('.r-e').innerHTML = L(A, B) + L(B, C) + L(A, E) + L(B, F1) + L(C, G1) + L(E, F1) + L(F1, G1) + L(G1, H) + L(H, E) + L(A, D, 'r-h') + L(D, C, 'r-h') + L(D, H, 'r-h') + L(O, G1);
      const at = (c, x, y) => { const e = q(c); e.setAttribute('x', x); e.setAttribute('y', y) };
      at('.r-lh', C[0] + 8, (C[1] + G1[1]) / 2 + 5); at('.r-ld', (O[0] + G1[0]) / 2 - 14, (O[1] + G1[1]) / 2);
      q('.r-xv').textContent = pl(h, 2);
      q('.rout').innerHTML = `Krawędź podstawy ≈ <b>${pl(a, 2)}</b> <i>d</i><br>Objętość ≈ <b>${pl(V(h), 3)}</b> <i>d</i>³`;
      G.add(h, V(h));
    };
    inp.addEventListener('input', draw); draw();
  };

  // PP-2023-06-33: prostokąt wpisany w działkę w kształcie trapezu; P(x) = x(400 − 4x)
  F['parking-trapez'] = el => {
    const X = u => 14 + u * 0.68, Y = v => 104 - v * 1.15;
    const G = slady({ x0: 0, x1: 75, y0: 0, y1: 11000, xt: [0, 15, 30, 45, 60, 75], yt: [2500, 5000, 7500, 10000], xl: 'x', yl: 'P [tys. m²]', fmt: v => mm(v > 75 ? v / 1000 : v) });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 124" role="img" aria-label="Działka w kształcie trapezu i wpisany w nią prostokątny plac">
      <polygon class="r-axs" fill="none" points="${X(0)},${Y(0)} ${X(400)},${Y(0)} ${X(150)},${Y(75)} ${X(50)},${Y(75)}"/>
      <rect class="r-t"/><g class="r-lb"><text class="r-ly" text-anchor="middle"></text></g></svg>
      <label class="rsl"><span>Przesuń suwak: <i>x</i> = <b class="r-xv"></b> m</span>
      <input type="range" min="1" max="75" step="1" value="20" aria-label="bok prostokąta prostopadły do podstawy działki"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const x = +inp.value, y = 400 - 4 * x, l = 50 * x / 75, r = q('.r-t'), t = q('.r-ly');
      r.setAttribute('x', X(l)); r.setAttribute('y', Y(x)); r.setAttribute('width', y * 0.68); r.setAttribute('height', x * 1.15);
      t.setAttribute('x', X(l + y / 2)); t.setAttribute('y', 120); t.textContent = `${y} m`;
      q('.r-xv').textContent = x;
      q('.rout').innerHTML = `Drugi bok: <b>${y}</b> m, pole: <b>${String(x * y).replace(/(\d\d)(\d{3})$/, '$1\u00a0$2')}</b> m²`;
      G.add(x, x * y);
    };
    inp.addEventListener('input', draw); draw();
  };

  // PP-2023-08-33: zysk Z(x) = 196x − (4x² + 4x + 240) jako różnica dwóch pasków
  F['zysk-krzesla'] = el => {
    const X0 = 14, S = 272 / 6000;
    const G = slady({ x0: 0, x1: 30, y0: -500, y1: 2300, xt: [0, 5, 10, 15, 20, 25, 30], yt: [0, 1000, 2000], xl: 'x', yl: 'Z' });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 116" role="img" aria-label="Dwa paski: przychód ze sprzedaży krzeseł i koszt ich produkcji">
      <g class="r-lb"><text x="${X0}" y="18">przychód</text><text x="${X0}" y="74">koszt</text></g>
      <rect class="r-t r-p" x="${X0}" y="26" height="24"/><rect class="r-t r-k" x="${X0}" y="82" height="24"/>
      <path class="r-axs r-m" fill="none" stroke-dasharray="4 4"/></svg>
      <label class="rsl"><span>Przesuń suwak: <i>x</i> = <b class="r-xv"></b></span>
      <input type="range" min="0" max="30" step="1" value="4" aria-label="liczba krzeseł"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input'), zn = v => String(v).replace('-', '−');
    const draw = () => {
      const x = +inp.value, p = 196 * x, k = 4 * x * x + 4 * x + 240, m = X0 + Math.min(p, k) * S;
      q('.r-p').setAttribute('width', p * S); q('.r-k').setAttribute('width', k * S);
      q('.r-m').setAttribute('d', `M${m} 22V110`);
      q('.r-xv').textContent = x;
      q('.rout').innerHTML = `Przychód ${p} zł, koszt ${k} zł.<br>Zysk: <b>${zn(p - k)}</b> zł`;
      G.add(x, p - k);
    };
    inp.addEventListener('input', draw); draw();
  };

  // PP-2024-06-32: przychód (70 − x)(20 + x) jako pole prostokąta o stałej sumie boków
  F['przychod-70'] = el => {
    const S = 1.9, X0 = 74, Y0 = 176;
    const G = slady({ x0: 0, x1: 60, y0: 600, y1: 2200, xt: [0, 10, 20, 30, 40, 50, 60], yt: [800, 1400, 2000], xl: 'x', yl: 'P' });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 206" role="img" aria-label="Prostokąt, którego boki to cena zestawu i liczba klientów, a pole to dzienny przychód">
      <rect class="r-t"/><g class="r-lb"><text class="r-la" text-anchor="middle"></text><text class="r-lbb" text-anchor="end"></text></g></svg>
      <label class="rsl"><span>Przesuń suwak: obniżka <i>x</i> = <b class="r-xv"></b> zł</span>
      <input type="range" min="0" max="60" step="1" value="5" aria-label="obniżka ceny w złotych"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const x = +inp.value, c = 70 - x, n = 20 + x, w = n * S, h = c * S, r = q('.r-t');
      r.setAttribute('x', X0); r.setAttribute('y', Y0 - h); r.setAttribute('width', w); r.setAttribute('height', h);
      const a = q('.r-la'), b = q('.r-lbb');
      a.setAttribute('x', X0 + w / 2); a.setAttribute('y', Y0 + 20); a.textContent = `klienci: ${n}`;
      b.setAttribute('x', X0 - 8); b.setAttribute('y', Y0 - h / 2 + 5); b.textContent = `${c} zł`;
      q('.r-xv').textContent = x;
      q('.rout').innerHTML = `Przychód: ${c} · ${n} = <b>${c * n}</b> zł`;
      G.add(x, c * n);
    };
    inp.addEventListener('input', draw); draw();
  };

  // PR-2024-06-12: y = (3 − m)x² + (m + 1)x − (m + 1)²; warunek x₁² + x₂² − x₁x₂ = 7
  F['parabola-3m'] = el => {
    const U = uklad(el, { x0: -7, x1: 7, y0: -20, y1: 10, k: 1, kx: 2, gy: 5, ky: 5, H: 300, m0: -7, m1: 3.5, st: 0.1, mv: -3, aria: 'Parabola y = (3 − m)x² + (m + 1)x − (m + 1)² zależna od m' });
    const draw = () => {
      const m = Math.round(+U.inp.value * 10) / 10, a = 3 - m, b = m + 1, c = -b * b, D = b * b * (13 - 4 * m), li = Math.abs(a) < 1e-9;
      const r = li ? [-c / b] : D < -1e-9 ? [] : D < 1e-9 ? [-b / (2 * a)] : [(-b - Math.sqrt(D)) / (2 * a), (-b + Math.sqrt(D)) / (2 * a)].sort((u, v) => u - v);
      U.pl.innerHTML = `<path d="${U.path(x => a * x * x + b * x + c)}" class="r-cv"/>` + r.map(x => x >= -7 && x <= 7 ? `<circle cx="${U.X(x)}" cy="${U.Y(0)}" r="5" class="r-pt"/>` : '').join('');
      U.mv.textContent = mm(m);
      U.out.innerHTML = li ? 'Równanie jest liniowe i ma jedno rozwiązanie.' : r.length < 2 ? (r.length ? 'Jedno rozwiązanie.' : 'Brak rozwiązań rzeczywistych.')
        : `Rozwiązania: <b>${mm(r[0])}</b> i <b>${mm(r[1])}</b>.<br><i>x</i>₁² + <i>x</i>₂² − <i>x</i>₁<i>x</i>₂ = <b>${mm(r[0] * r[0] + r[1] * r[1] - r[0] * r[1])}</b>`;
    };
    U.inp.addEventListener('input', draw); draw();
  };

  // PR-2024-06-13.2: ostrosłup prawidłowy trójkątny, H + R = 6; objętość V(R) = √3/4 · (6R² − R³)
  F['ostroslup-6'] = el => {
    const V = R => Math.sqrt(3) / 4 * (6 * R * R - R * R * R), S = 21;
    const G = slady({ x0: 0, x1: 6, y0: 0, y1: 15, xt: [0, 1, 2, 3, 4, 5, 6], yt: [5, 10, 15], xl: 'R', yl: 'V' });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 200" role="img" aria-label="Ostrosłup prawidłowy trójkątny, w którym suma wysokości i promienia okręgu opisanego na podstawie jest równa 6">
      <polygon class="r-t"/><g class="r-e"></g><g class="r-lb"><text class="r-lh">H</text><text class="r-lr">R</text></g></svg>
      <label class="rsl"><span>Przesuń suwak: promień <i>R</i> = <b class="r-xv"></b></span>
      <input type="range" min="0.2" max="5.8" step="0.1" value="1.5" aria-label="promień okręgu opisanego na podstawie"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const R = +inp.value, H = 6 - R, O = [150, 158], w = R * Math.sqrt(3) / 2;
      const P = (x, y, z) => [O[0] + S * (x - 0.16 * y), O[1] - S * (z + 0.25 * y)];
      const A = P(-w, R / 2, 0), B = P(0, -R, 0), C = P(w, R / 2, 0), T = P(0, 0, H);
      const L = (u, v, d) => `<line x1="${u[0]}" y1="${u[1]}" x2="${v[0]}" y2="${v[1]}" class="${d ? 'r-h' : 'r-axs'}"/>`;
      q('.r-t').setAttribute('points', [A, B, C, T].map(p => p.join(',')).join(' '));
      q('.r-e').innerHTML = L(A, B) + L(B, C) + L(A, T) + L(B, T) + L(C, T) + L(A, C, H > R / 8) + L(O, T, 1) + L(O, C, 1);
      const at = (c, x, y) => { const e = q(c); e.setAttribute('x', x); e.setAttribute('y', y) };
      at('.r-lh', O[0] - 15, O[1] - S * H / 2 + 5); at('.r-lr', (O[0] + C[0]) / 2 - 3, (O[1] + C[1]) / 2 + 15);
      q('.r-xv').textContent = pl(R, 1);
      q('.rout').innerHTML = `Wysokość <i>H</i> = <b>${pl(H, 1)}</b>, objętość <i>V</i> ≈ <b>${pl(V(R), 2)}</b>`;
      G.add(R, V(R));
    };
    inp.addEventListener('input', draw); draw();
  };

  // PR-2026-05-12.2: kwietnik – trójkąt równoramienny opisany na kole o promieniu 2; podstawa x, pole P(x) = 2x³/(x² − 16)
  F['kwietnik'] = el => {
    const h = x => 4 * x * x / (x * x - 16), P = x => 2 * x * x * x / (x * x - 16);
    const S = 10.5, X = x => 150 + x * S, Y = y => 192 - y * S;
    const G = slady({ x0: 4.5, x1: 10, y0: 15, y1: 40, xt: [5, 6, 7, 8, 9, 10], yt: [20, 30, 40], xl: 'x', yl: 'P' });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 200" role="img" aria-label="Trójkąt równoramienny opisany na kole fontanny">
      <polygon class="r-t"/><polygon class="r-o"/><circle cx="${X(0)}" cy="${Y(2)}" r="${2 * S}" class="r-arc" style="stroke-dasharray:none;fill:var(--acc2)"/></svg>
      <label class="rsl"><span>Przesuń suwak: podstawa <i>x</i> = <b class="r-xv"></b> m</span>
      <input type="range" min="4.6" max="10" step="0.1" value="5.5" aria-label="długość podstawy x"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const x = +inp.value, pts = [[-x / 2, 0], [x / 2, 0], [0, h(x)]].map(p => X(p[0]) + ',' + Y(p[1])).join(' ');
      q('.r-t').setAttribute('points', pts); q('.r-o').setAttribute('points', pts);
      q('.r-xv').textContent = pl(x, 1);
      q('.rout').innerHTML = `Wysokość ≈ <b>${pl(h(x), 2)}&nbsp;m</b>, pole kwietnika ≈ <b>${pl(P(x), 2)}&nbsp;m²</b>`;
      G.add(x, P(x));
    };
    inp.addEventListener('input', draw); draw();
  };


  // PR-2026-06-13.2: prosta przez K = (1, 2) o współczynniku kierunkowym a < 0 odcina od ćwiartki trójkąt ABC
  F['prosta-k'] = el => {
    const P = a => -(a - 2) * (a - 2) / (2 * a), S = 21, X = x => 34 + x * S, Y = y => 196 - y * S;
    const G = slady({ x0: -6, x1: -0.5, y0: 3, y1: 9, xt: [-6, -4, -2], yt: [4, 6, 8], xl: 'a', yl: 'P', fmt: v => String(v).replace('-', '−') });
    let g = ''; for (let i = 1; i <= 11; i++) g += `<line x1="${X(i)}" y1="${Y(0)}" x2="${X(i)}" y2="${Y(9)}" class="r-gd"/>`; for (let j = 1; j <= 9; j++) g += `<line x1="${X(0)}" y1="${Y(j)}" x2="${X(12)}" y2="${Y(j)}" class="r-gd"/>`;
    el.innerHTML = `<svg class="rfig rk" viewBox="0 0 300 210" role="img" aria-label="Trójkąt odcięty przez prostą przechodzącą przez punkt K">${g}
      <line x1="${X(0)}" y1="${Y(0)}" x2="${X(12)}" y2="${Y(0)}" class="r-axs"/><line x1="${X(0)}" y1="${Y(0)}" x2="${X(0)}" y2="${Y(9.2)}" class="r-axs"/>
      <text x="${X(12) - 8}" y="${Y(0) - 6}" class="i">x</text><text x="${X(0) + 6}" y="${Y(9.2) + 10}" class="i">y</text>
      <polygon class="r-t"/><line class="r-cv"/><g class="r-lb"><text x="${X(0) - 14}" y="${Y(0) + 14}">C</text><text class="r-lA">A</text><text class="r-lB">B</text><text x="${X(1) + 6}" y="${Y(2) - 6}">K</text></g>
      <circle cx="${X(1)}" cy="${Y(2)}" r="5" class="r-pt"/></svg>
      <label class="rsl"><span>Przesuń suwak: współczynnik kierunkowy <i>a</i> = <b class="r-av"></b></span>
      <input type="range" min="-6" max="-0.5" step="0.1" value="-1" aria-label="współczynnik kierunkowy a"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const a = +inp.value, xa = (a - 2) / a, yb = 2 - a;
      q('.r-t').setAttribute('points', [[0, 0], [xa, 0], [0, yb]].map(p => X(p[0]) + ',' + Y(p[1])).join(' '));
      const x0 = Math.max(-0.3, (9.2 - 2) / a + 1), x1 = Math.min(12, 1 - 2.5 / a + 0.3);
      const l = q('.r-cv'); l.setAttribute('x1', X(x0)); l.setAttribute('y1', Y(a * (x0 - 1) + 2)); l.setAttribute('x2', X(x1)); l.setAttribute('y2', Y(a * (x1 - 1) + 2));
      const tA = q('.r-lA'); tA.setAttribute('x', X(xa) - 4); tA.setAttribute('y', Y(0) + 15);
      const tB = q('.r-lB'); tB.setAttribute('x', X(0) - 15); tB.setAttribute('y', Y(yb) + 4);
      q('.r-av').textContent = (a < 0 ? '−' : '') + pl(Math.abs(a), 1);
      q('.rout').innerHTML = `Pole trójkąta <i>ABC</i> ≈ <b>${pl(P(a), 2)}</b>`;
      G.add(a, P(a));
    };
    inp.addEventListener('input', draw); draw();
  };


  // PR-2026-06-13.1 (i bliźniak): prosta przez K = (p, q) o współczynniku a; trójkąt w pierwszej ćwiartce istnieje tylko dla a < 0
  let clipN = 0;
  const prostaA = (p, q, amin, xm, ym) => el => {
    const S = Math.min(250 / xm, 176 / ym), X = x => 30 + x * S, Y = y => 192 - y * S, amax = q / p + 1, id = 'rpa' + (++clipN);
    let g = '';
    for (let i = 1; i <= xm; i++) { g += `<line x1="${X(i)}" y1="${Y(0)}" x2="${X(i)}" y2="${Y(ym)}" class="r-gd"/>`; }
    for (let j = 1; j <= ym; j++) { g += `<line x1="${X(0)}" y1="${Y(j)}" x2="${X(xm)}" y2="${Y(j)}" class="r-gd"/>`; }
    el.innerHTML = `<svg class="rfig rk" viewBox="0 0 300 210" role="img" aria-label="Prosta przechodząca przez punkt K i trójkąt odcięty od pierwszej ćwiartki">
      <defs><clipPath id="${id}"><rect x="0" y="0" width="${X(xm)}" height="${Y(-0.6)}"/></clipPath></defs>${g}
      <line x1="${X(-1)}" y1="${Y(0)}" x2="${X(xm)}" y2="${Y(0)}" class="r-axs"/><line x1="${X(0)}" y1="${Y(-0.6)}" x2="${X(0)}" y2="${Y(ym)}" class="r-axs"/>
      <text x="${X(xm) - 8}" y="${Y(0) - 6}" class="i">x</text><text x="${X(0) + 6}" y="${Y(ym) + 10}" class="i">y</text>
      <polygon class="r-t" clip-path="url(#${id})"/><line class="r-cv" clip-path="url(#${id})"/><g class="r-lb"><text x="${X(0) - 13}" y="${Y(0) + 14}">C</text><text class="r-lA">A</text><text class="r-lB">B</text><text x="${X(p) + 7}" y="${Y(q) - 6}">K</text></g>
      <circle cx="${X(p)}" cy="${Y(q)}" r="5" class="r-pt"/></svg>
      <label class="rsl"><span>Przesuń suwak: współczynnik kierunkowy <i>a</i> = <b class="r-av"></b></span>
      <input type="range" min="${amin}" max="${amax}" step="0.1" value="-1" aria-label="współczynnik kierunkowy a"></label>
      <div class="rout"></div>`;
    const qs = s => el.querySelector(s), inp = qs('input'), P = a => -(q - a * p) * (q - a * p) / (2 * a);
    const draw = () => {
      const a = Math.round(+inp.value * 10) / 10, xa = a ? p - q / a : NaN, yb = q - a * p, ok = a < 0;
      const tri = qs('.r-t'), tA = qs('.r-lA'), tB = qs('.r-lB'), l = qs('.r-cv');
      tri.style.display = ok ? '' : 'none';
      if (ok) tri.setAttribute('points', [[0, 0], [xa, 0], [0, yb]].map(t => X(t[0]) + ',' + Y(t[1])).join(' '));
      const x0 = -1, x1 = xm;
      l.setAttribute('x1', X(x0)); l.setAttribute('y1', Y(a * (x0 - p) + q)); l.setAttribute('x2', X(x1)); l.setAttribute('y2', Y(a * (x1 - p) + q));
      l.style.stroke = ok ? '' : 'var(--mut)';
      const showA = a !== 0 && xa > -1 && xa < xm, showB = yb > -0.6 && yb < ym;
      tA.style.display = showA ? '' : 'none'; tB.style.display = showB ? '' : 'none';
      if (showA) { tA.setAttribute('x', X(xa) - 4); tA.setAttribute('y', Y(0) + 15) }
      if (showB) { tB.setAttribute('x', X(0) - 15); tB.setAttribute('y', Y(yb) + 4) }
      qs('.r-av').textContent = (a < 0 ? '−' : '') + pl(Math.abs(a), 1);
      let t;
      if (ok) t = `|<i>CA</i>| ≈ ${pl(xa, 2)}, |<i>CB</i>| ≈ ${pl(yb, 2)}, pole trójkąta <i>ABC</i> ≈ <b>${pl(P(a), 2)}</b>`;
      else if (a === 0) t = 'Prosta jest pozioma i nie przecina osi <i>x</i>, więc trójkąta nie ma.';
      else if (Math.abs(a - q / p) < 1e-9) t = 'Prosta przechodzi przez początek układu, więc trójkąta nie ma.';
      else if (a < q / p) t = 'Prosta rośnie i przecina oś <i>x</i> na lewo od początku układu, więc punkt <i>A</i> wychodzi poza pierwszą ćwiartkę.';
      else t = 'Prosta jest stroma i przecina oś <i>y</i> poniżej początku układu, więc punkt <i>B</i> wychodzi poza pierwszą ćwiartkę.';
      qs('.rout').innerHTML = t;
    };
    inp.addEventListener('input', draw); draw();
  };
  F['prosta-a'] = prostaA(1, 2, -6, 12, 8.6);
  F['prosta-a-b'] = prostaA(2, 3, -4, 12, 11.4);


  // PR-2023-P-6.2: jezioro między parabolami f(x) = x² i g(x) = −½(x − ½)² + 4; tor regatowy z punktu P = (−1, 1) do punktu R na brzegu g
  F['jezioro'] = el => {
    const f = x => x * x, g = x => -0.5 * (x - 0.5) * (x - 0.5) + 4, x1 = (1 - Math.sqrt(94)) / 6, x2 = (1 + Math.sqrt(94)) / 6;
    const S = 50, X = x => 110 + x * S, Y = y => 212 - y * S;
    const G = slady({ x0: -1.5, x1: 1.8, y0: 1, y1: 4, xt: [-1, 0, 1], yt: [1, 2, 3, 4], xl: 'x', yl: '|PR|', rom: 1, fmt: v => String(v).replace('-', '−') });
    let lake = '', up = '', dn = '';
    for (let i = 0; i <= 60; i++) { const x = x1 + (x2 - x1) * i / 60; up += (i ? 'L' : 'M') + X(x).toFixed(1) + ',' + Y(g(x)).toFixed(1); dn = 'L' + X(x).toFixed(1) + ',' + Y(f(x)).toFixed(1) + dn }
    lake = up + dn.replace(/^L/, 'L') + 'Z';
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 226" role="img" aria-label="Jezioro i tor regatowy">
      <line x1="${X(-1.8)}" y1="${Y(0)}" x2="${X(2.6)}" y2="${Y(0)}" class="r-axs"/><line x1="${X(0)}" y1="${Y(0)}" x2="${X(0)}" y2="${Y(4.2)}" class="r-axs"/>
      <text x="${X(2.6) - 8}" y="${Y(0) - 6}" class="i">x</text><text x="${X(0) + 6}" y="${Y(4.2) + 8}" class="i">y</text>
      <path d="${lake}" class="r-t"/><path d="${up}" class="r-cv"/><path d="M${dn.slice(1)}" class="r-cv" style="opacity:.5"/>
      <line class="r-d"/><circle cx="${X(-1)}" cy="${Y(1)}" r="5" class="r-pt"/><circle class="r-pt r-R" r="6"/>
      <g class="r-lb"><text x="${X(-1) - 16}" y="${Y(1) + 5}">P</text><text class="r-lR">R</text></g></svg>
      <label class="rsl"><span>Przesuń suwak: pierwsza współrzędna punktu <i>R</i> = <b class="r-xv"></b></span>
      <input type="range" min="${x1.toFixed(2)}" max="${x2.toFixed(2)}" step="0.05" value="0" aria-label="pierwsza współrzędna punktu R"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const x = +inp.value, y = g(x), d = Math.hypot(x + 1, y - 1);
      const l = q('.r-d'); l.setAttribute('x1', X(-1)); l.setAttribute('y1', Y(1)); l.setAttribute('x2', X(x)); l.setAttribute('y2', Y(y));
      const c = q(".r-R"); c.setAttribute('cx', X(x)); c.setAttribute('cy', Y(y));
      const t = q('.r-lR'); t.setAttribute('x', X(x) + 6); t.setAttribute('y', Y(y) - 8);
      q('.r-xv').textContent = (x < 0 ? '−' : '') + pl(Math.abs(x), 2);
      q('.rout').innerHTML = `Długość toru |<i>PR</i>| ≈ <b>${pl(d, 3)}</b>`;
      G.add(x, d);
    };
    inp.addEventListener('input', draw); draw();
  };


  // PR-2022-05S-15: trójkąty równoramienne o obwodzie 18; ramię b, podstawa 18 − 2b, pole P(b)
  F['trojkat-18'] = el => {
    const h = b => Math.sqrt(Math.max(0, 18 * b - 81)), P = b => (18 - 2 * b) * h(b) / 2;
    const S = 18, X = x => 150 + x * S, Y = y => 172 - y * S;
    const G = slady({ x0: 4.5, x1: 9, y0: 0, y1: 16, xt: [5, 6, 7, 8, 9], yt: [0, 8, 16], xl: 'b', yl: 'P' });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 190" role="img" aria-label="Trójkąt równoramienny o obwodzie 18">
      <polygon class="r-t"/><polygon class="r-o"/><g class="r-lb"><text class="r-l1 i"></text><text class="r-l2 i"></text><text class="r-l3"></text></g></svg>
      <label class="rsl"><span>Przesuń suwak: ramię <i>b</i> = <b class="r-bv"></b></span>
      <input type="range" min="4.6" max="8.9" step="0.1" value="5" aria-label="długość ramienia b"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const b = +inp.value, a = 18 - 2 * b, pts = [[-a / 2, 0], [a / 2, 0], [0, h(b)]].map(p => X(p[0]) + ',' + Y(p[1])).join(' ');
      q('.r-t').setAttribute('points', pts); q('.r-o').setAttribute('points', pts);
      const t = (c, x, y, s) => { const e = q(c); e.setAttribute('x', x); e.setAttribute('y', y); e.textContent = s };
      t('.r-l1', X(-a / 4) - 14, Y(h(b) / 2), 'b'); t('.r-l2', X(a / 4) + 6, Y(h(b) / 2), 'b'); t('.r-l3', X(0) - 20, Y(0) + 15, pl(a, 1).replace(/,0$/, ''));
      q('.r-bv').textContent = pl(b, 1);
      q('.rout').innerHTML = `Podstawa ${pl(a, 1)}, pole trójkąta ≈ <b>${pl(P(b), 2)}</b>`;
      G.add(b, P(b));
    };
    inp.addEventListener('input', draw); draw();
  };


  // PR-2021-05S-15: otwarty zbiornik o pojemności 144 m³ z kwadratowym dnem x × x; koszt 100 zł/m² dna i 75 zł/m² ścian
  F['zbiornik'] = el => {
    const C = x => 100 * x * x + 43200 / x;
    const S = 13, P = (x, z, y) => [70 + S * (x + 0.45 * z), 182 - S * (y + 0.35 * z)];
    const G = slady({ x0: 4, x1: 9, y0: 10000, y1: 13000, xt: [4, 5, 6, 7, 8, 9], yt: [10000, 11500, 13000], xl: 'x', yl: 'koszt (tys. zł)', rom: 1, fmt: v => v >= 1000 ? String(v / 1000).replace('.', ',') : String(v) });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 196" role="img" aria-label="Prostopadłościenny zbiornik otwarty od góry">
      <polygon class="r-t"/><g class="r-e"></g><text class="r-lx i"></text><text class="r-lh i"></text></svg>
      <label class="rsl"><span>Przesuń suwak: bok dna <i>x</i> = <b class="r-xv"></b> m</span>
      <input type="range" min="4" max="9" step="0.1" value="4.5" aria-label="bok dna x"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const x = +inp.value, h = 144 / (x * x);
      const v = [P(0, 0, 0), P(x, 0, 0), P(x, x, 0), P(0, x, 0), P(0, 0, h), P(x, 0, h), P(x, x, h), P(0, x, h)];
      const L = (i, j, d) => `<line x1="${v[i][0]}" y1="${v[i][1]}" x2="${v[j][0]}" y2="${v[j][1]}" class="${d ? 'r-h' : 'r-axs'}"/>`;
      q('.r-t').setAttribute('points', [v[0], v[1], v[5], v[4]].map(p => p.join(',')).join(' '));
      q('.r-e').innerHTML = L(0, 1) + L(1, 2) + L(2, 3, 1) + L(3, 0, 1) + L(3, 7, 1) + L(0, 4) + L(1, 5) + L(2, 6) + L(4, 5) + L(5, 6) + L(6, 7) + L(7, 4);
      const tx = (c, a, b, s) => { const e = q(c); e.setAttribute('x', a); e.setAttribute('y', b); e.textContent = s };
      tx('.r-lx', (v[0][0] + v[1][0]) / 2 - 4, v[0][1] + 14, 'x'); tx('.r-lh', v[0][0] - 14, (v[0][1] + v[4][1]) / 2 + 4, 'h');
      q('.r-xv').textContent = pl(x, 1);
      q('.rout').innerHTML = `Głębokość <i>h</i> ≈ <b>${pl(h, 2)}&nbsp;m</b>, koszt ≈ <b>${Math.round(C(x)).toLocaleString('pl-PL')}&nbsp;zł</b>`;
      G.add(x, C(x));
    };
    inp.addEventListener('input', draw); draw();
  };


  // PR-2021-03S-15: trójkąt ABC, A i B symetrycznie na wykresie f(x) = 9/x⁴, C = (0, −1/3)
  F['trojkat-c'] = el => {
    const f = x => 9 / Math.pow(x, 4), P = a => 9 / (a * a * a) + a / 3;
    const X = x => 140 + x * 20, Y = y => 150 - y * 62;
    const G = slady({ x0: 1.5, x1: 5.5, y0: 1, y1: 3, xt: [2, 3, 4, 5], yt: [1, 2, 3], xl: 'a', yl: 'P' });
    const br = s => { let d = ''; for (let i = 0; i <= 60; i++) { const x = s * (1.43 + 4.7 * i / 60); d += (i ? 'L' : 'M') + X(x).toFixed(1) + ',' + Y(f(x)).toFixed(1) } return d };
    el.innerHTML = `<svg class="rfig" viewBox="0 0 280 186" role="img" aria-label="Trójkąt ABC wpisany pod wykres funkcji 9 przez x do czwartej">
      <line x1="${X(-6.3)}" y1="${Y(0)}" x2="${X(6.3)}" y2="${Y(0)}" class="r-axs"/><line x1="${X(0)}" y1="${Y(-0.55)}" x2="${X(0)}" y2="${Y(2.25)}" class="r-axs"/>
      <text x="${X(6.3) - 6}" y="${Y(0) + 14}" class="i">x</text><text x="${X(0) + 6}" y="${Y(2.25) + 8}" class="i">y</text>
      <path d="${br(1)}" class="r-cv"/><path d="${br(-1)}" class="r-cv"/><polygon class="r-t" points=""/><polygon class="r-o" points=""/>
      <g class="r-lb"><text x="${X(0) + 6}" y="${Y(-1 / 3) + 14}">C</text><text class="r-lA"></text><text class="r-lB"></text></g></svg>
      <label class="rsl"><span>Przesuń suwak: <i>a</i> = <b class="r-av"></b></span>
      <input type="range" min="1.6" max="5.5" step="0.1" value="2" aria-label="pierwsza współrzędna punktu A"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const a = +inp.value, y = f(a), pts = [[a, y], [-a, y], [0, -1 / 3]].map(p => X(p[0]) + ',' + Y(p[1])).join(' ');
      q('.r-t').setAttribute('points', pts); q('.r-o').setAttribute('points', pts);
      const t = (c, x, yy, s) => { const e = q(c); e.setAttribute('x', x); e.setAttribute('y', yy); e.textContent = s };
      t('.r-lA', X(a) + 4, Y(y) - 6, 'A'); t('.r-lB', X(-a) - 14, Y(y) - 6, 'B');
      q('.r-av').textContent = pl(a, 1);
      q('.rout').innerHTML = `Podstawa <i>AB</i> = ${pl(2 * a, 1)}, pole trójkąta ≈ <b>${pl(P(a), 3)}</b>`;
      G.add(a, P(a));
    };
    inp.addEventListener('input', draw); draw();
  };


  // PR-2002-05X-15: walec o objętości 250π cm³; pole powierzchni całkowitej P(r) = 2πr² + 500π/r
  F['walec-250'] = el => {
    const P = r => 2 * Math.PI * r * r + 500 * Math.PI / r;
    const S = 6, cx = 150, y0 = 178, k = 0.3;
    const G = slady({ x0: 3, x1: 9, y0: 450, y1: 700, xt: [3, 5, 7, 9], yt: [450, 575, 700], xl: 'r', yl: 'P' });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 196" role="img" aria-label="Walec o objętości 250 pi centymetrów sześciennych">
      <path class="r-t"/><path class="r-h" fill="none"/><path class="r-o"/><line class="r-d"/><text class="r-lr i"></text><text class="r-lh i"></text></svg>
      <label class="rsl"><span>Przesuń suwak: promień <i>r</i> = <b class="r-rv"></b> cm</span>
      <input type="range" min="3.2" max="9" step="0.1" value="3.5" aria-label="promień podstawy r"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const r = +inp.value, h = 250 / (r * r), a = r * S, b = a * k, yt = y0 - h * S, L = cx - a, R = cx + a;
      q('.r-t').setAttribute('d', `M${L},${yt} L${L},${y0} A${a},${b} 0 0 0 ${R},${y0} L${R},${yt} A${a},${b} 0 0 0 ${L},${yt}Z`);
      q('.r-h').setAttribute('d', `M${L},${y0} A${a},${b} 0 0 1 ${R},${y0}`);
      q('.r-o').setAttribute('d', `M${L},${yt} L${L},${y0} A${a},${b} 0 0 0 ${R},${y0} L${R},${yt} M${L},${yt} A${a},${b} 0 0 1 ${R},${yt} A${a},${b} 0 0 1 ${L},${yt}`);
      const d = q('.r-d'); d.setAttribute('x1', cx); d.setAttribute('y1', y0); d.setAttribute('x2', R); d.setAttribute('y2', y0);
      const tx = (c, x, y, s) => { const e = q(c); e.setAttribute('x', x); e.setAttribute('y', y); e.textContent = s };
      tx('.r-lr', cx + a / 2 - 3, y0 - 5, 'r'); tx('.r-lh', R + 6, (y0 + yt) / 2 + 4, 'h');
      q('.r-rv').textContent = pl(r, 1);
      q('.rout').innerHTML = `Wysokość <i>h</i> ≈ <b>${pl(h, 2)}&nbsp;cm</b>, pole ≈ <b>${pl(P(r), 1)}&nbsp;cm²</b>`;
      G.add(r, P(r));
    };
    inp.addEventListener('input', draw); draw();
  };


  // PR-2003-01X-21: przekrój osiowy stożka opisanego na kuli o promieniu 4; r² = 16H/(H − 8)
  F['stozek-kula'] = el => {
    const S = 5.5, X = x => 150 + x * S, Y = y => 182 - y * S;
    const rr = H => Math.sqrt(16 * H / (H - 8)), V = H => Math.PI / 3 * 16 * H * H / (H - 8);
    const G = slady({ x0: 9, x1: 30, y0: 500, y1: 1400, xt: [9, 16, 23, 30], yt: [500, 950, 1400], xl: 'H', yl: 'V' });
    el.innerHTML = `<svg class="rfig" viewBox="0 0 300 198" role="img" aria-label="Przekrój osiowy stożka opisanego na kuli o promieniu 4">
      <polygon class="r-t" points=""/><circle cx="${X(0)}" cy="${Y(4)}" r="${4 * S}" class="r-arc"/><polygon class="r-o" points=""/>
      <line class="r-h"/><line class="r-d" x1="${X(0)}" y1="${Y(4)}" x2="${X(0)}" y2="${Y(0)}"/><circle cx="${X(0)}" cy="${Y(4)}" r="3" class="r-pt"/>
      <text class="r-l5" x="${X(0) + 4}" y="${Y(2) + 4}">4</text><text class="r-lh i"></text><text class="r-lr i"></text></svg>
      <label class="rsl"><span>Przesuń suwak: wysokość <i>H</i> = <b class="r-hv"></b></span>
      <input type="range" min="9" max="30" step="0.1" value="11" aria-label="wysokość stożka H"></label>
      <div class="rout"></div>${G.html}`;
    G.bind(el);
    const q = s => el.querySelector(s), inp = q('input');
    const draw = () => {
      const H = +inp.value, r = rr(H), pts = [[-r, 0], [r, 0], [0, H]].map(p => X(p[0]) + ',' + Y(p[1])).join(' ');
      q('.r-t').setAttribute('points', pts); q('.r-o').setAttribute('points', pts);
      const h = q('.r-h'); h.setAttribute('x1', X(0)); h.setAttribute('y1', Y(0)); h.setAttribute('x2', X(0)); h.setAttribute('y2', Y(H));
      const tx = (c, x, y, s) => { const e = q(c); e.setAttribute('x', x); e.setAttribute('y', y); e.textContent = s };
      tx('.r-lh', X(0) - 14, Y(H * 0.7) + 4, 'H'); tx('.r-lr', X(-r / 2), Y(0) + 13, 'r');
      q('.r-hv').textContent = pl(H, 1);
      q('.rout').innerHTML = `Promień podstawy <i>r</i> ≈ <b>${pl(r, 2)}</b>, objętość <i>V</i> ≈ <b>${pl(V(H), 1)}</b>`;
      G.add(H, V(H));
    };
    inp.addEventListener('input', draw); draw();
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
