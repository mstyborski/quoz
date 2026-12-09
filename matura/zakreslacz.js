/* Q Matura: zakreślacz w opowieściach (rozwiązaniach opowiedzianych zdaniami).
   Uczeń zaznacza fragment tekstu i wybiera kolor jak zakreślaczem na papierze albo podkreślenie.
   Zakreślenia zapisują się na urządzeniu (localStorage) osobno dla każdego zadania i wracają przy następnym otwarciu.
   Pozycje liczone są w „jednostkach”: znak tekstu = 1, cały wzór KaTeX = 1 (wzoru nie da się przeciąć).
   Gdy treść opowieści się zmieni (inny skrót data-h), stare zakreślenia są pomijane, żeby nie trafiły w złe miejsce.
   Użycie: element <div class="opow" data-hl="<id zadania>" data-h="<skrót treści>">, potem QHL.mount(kontener). */
(function () {
  const COL = [['1', 'żółty'], ['2', 'zielony'], ['3', 'różowy'], ['4', 'podkreślenie'], ['0', 'gumka']];
  let user = '', bar = null, cur = null, saved = null, used = 0, hideT = 0;

  function key(el) { return 'qm_hl_' + (user || 'anon') + '_' + el.dataset.hl }
  function load(el) {
    try { const d = JSON.parse(localStorage.getItem(key(el)) || 'null'); return d && d.h === el.dataset.h ? d.r : [] } catch (e) { return [] }
  }
  function save(el, runs) {
    try { if (runs.length) localStorage.setItem(key(el), JSON.stringify({ h: el.dataset.h, r: runs })); else localStorage.removeItem(key(el)) } catch (e) {}
  }

  // zdejmij znaczniki zakreśleń, przywracając pierwotne węzły tekstu
  function unwrap(el) {
    el.querySelectorAll('mark.qhl').forEach(m => { const p = m.parentNode; while (m.firstChild) p.insertBefore(m.firstChild, m); p.removeChild(m) });
    el.normalize();
  }
  // lista jednostek w kolejności dokumentu: węzły tekstu poza wzorami i całe wzory
  function units(el) {
    const out = []; let b = 0;
    (function walk(n) {
      for (let c = n.firstChild; c; c = c.nextSibling) {
        if (c.nodeType === 3) { if (c.data.length) { out.push({ n: c, b, len: c.data.length }); b += c.data.length } }
        else if (c.nodeType === 1) {
          if (c.classList.contains('katex')) { out.push({ n: c, b, len: 1, atom: 1 }); b += 1 }
          else if (!c.classList.contains('hlhint') && !c.classList.contains('ruch')) walk(c);
        }
      }
    })(el);
    return { list: out, total: b };
  }
  function colors(total, runs) {
    const a = new Uint8Array(total);
    for (const [s, e, c] of runs) for (let i = Math.max(0, s); i < Math.min(total, e); i++) a[i] = c;
    return a;
  }
  function compress(a) {
    const r = []; let i = 0;
    while (i < a.length) { if (!a[i]) { i++; continue } let j = i; while (j < a.length && a[j] === a[i]) j++; r.push([i, j, a[i]]); i = j }
    return r;
  }
  function wrap(node, c) { const m = document.createElement('mark'); m.className = 'qhl c' + c; node.parentNode.insertBefore(m, node); m.appendChild(node) }
  function paint(el, runs) {
    unwrap(el);
    const U = units(el), a = colors(U.total, runs);
    for (const u of U.list) {
      if (u.atom) { if (a[u.b]) wrap(u.n, a[u.b]); continue }
      // podział węzła tekstu na odcinki jednego koloru (od końca, by nie przesuwać przesunięć)
      const segs = []; let i = 0;
      while (i < u.len) { let j = i; while (j < u.len && a[u.b + j] === a[u.b + i]) j++; segs.push([i, j, a[u.b + i]]); i = j }
      for (let k = segs.length - 1; k >= 0; k--) {
        const [s, e, c] = segs[k]; if (!c) continue;
        let t = u.n; if (e < t.data.length) t.splitText(e); if (s > 0) t = t.splitText(s); wrap(t, c);
      }
    }
    const hint = el.querySelector('.hlhint');
    if (hint) hint.querySelector('.hlclr').style.display = runs.length ? '' : 'none';
  }
  // zaznaczenie → zakres jednostek [s, e)
  function rangeUnits(el, rg) {
    const U = units(el); let s = Infinity, e = -1;
    for (const u of U.list) {
      if (!rg.intersectsNode(u.n)) continue;
      let a = u.b, z = u.b + u.len;
      if (!u.atom) { if (u.n === rg.startContainer) a = u.b + rg.startOffset; if (u.n === rg.endContainer) z = u.b + rg.endOffset }
      if (z > a) { s = Math.min(s, a); e = Math.max(e, z) }
    }
    return e > s ? [s, e, U.total] : null;
  }
  function apply(c) {
    if (!cur || !saved) return;
    // zakres zużywamy raz: kolejne zdarzenia tego samego dotknięcia (pointerdown, click) nic już nie zmieniają
    const el = cur, r = rangeUnits(el, saved); saved = null; hide();
    try { getSelection().removeAllRanges() } catch (e) {}
    if (!r) return;
    unwrap(el);
    const a = colors(r[2], load(el)); for (let i = r[0]; i < r[1]; i++) a[i] = c;
    const runs = compress(a); save(el, runs); paint(el, runs);
    if (window.qHaptic) qHaptic('tap');
  }
  function show() {
    if (!bar) {
      bar = document.createElement('div'); bar.className = 'hlbar'; bar.setAttribute('role', 'toolbar'); bar.setAttribute('aria-label', 'Zakreślacz');
      bar.innerHTML = COL.map(([c, n]) => `<button type="button" class="hlb c${c}" data-c="${c}" title="${n}" aria-label="${n}">${c === '0' ? '⌫' : c === '4' ? 'A' : ''}</button>`).join('');
      // Przycisk nie może zabrać zaznaczenia. iOS Safari czyści zaznaczenie już przy dotknięciu przycisku,
      // dlatego reagujemy na pierwsze z trzech zdarzeń (touchstart, pointerdown, click) i blokujemy domyślne działanie;
      // kolor nakładamy raz na zakres zapamiętany przy ostatnim zaznaczeniu.
      const tap = ev => { const b = ev.target.closest('.hlb'); if (!b) return; if (ev.cancelable) ev.preventDefault(); used = Date.now(); apply(+b.dataset.c) };
      bar.addEventListener('touchstart', tap, { passive: false });
      bar.addEventListener('pointerdown', tap);
      bar.addEventListener('click', tap);
      bar.addEventListener('mousedown', ev => ev.preventDefault());
      document.body.appendChild(bar);
    }
    bar.classList.add('on');
  }
  function hide() { if (bar) bar.classList.remove('on') }

  document.addEventListener('selectionchange', () => {
    const sel = getSelection();
    // Zaznaczenie zniknęło: pasek chowamy z opóźnieniem, bo na telefonie znika ono także w chwili dotknięcia paska.
    if (!sel || sel.isCollapsed || !sel.rangeCount) {
      clearTimeout(hideT);
      hideT = setTimeout(() => { const s = getSelection(); if ((!s || s.isCollapsed) && Date.now() - used > 600) { cur = null; hide() } }, 700);
      return;
    }
    clearTimeout(hideT);
    const rg = sel.getRangeAt(0), n = rg.commonAncestorContainer, el = (n.nodeType === 1 ? n : n.parentNode).closest('.opow[data-hl]');
    if (!el) { cur = null; hide(); return }
    cur = el; saved = rg.cloneRange(); show();
  });

  window.QHL = {
    user(u) { user = u || '' },
    mount(root) {
      (root || document).querySelectorAll('.opow[data-hl]').forEach(el => {
        if (!el.querySelector('.hlhint')) {
          const h = document.createElement('div'); h.className = 'hlhint';
          h.innerHTML = '🖍️ Zaznacz fragment, aby go zakreślić lub podkreślić. <button type="button" class="lnk hlclr">Usuń zakreślenia</button>';
          h.querySelector('.hlclr').onclick = () => { save(el, []); paint(el, []) };
          el.appendChild(h);
        }
        paint(el, load(el));
      });
    }
  };
})();
