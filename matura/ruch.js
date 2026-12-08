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
