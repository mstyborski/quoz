// Nowy QUOZ: rysunki modułów i sceny skórek. Rysunek modułu jest jeden dla wszystkich skórek, wycięty z kilku kształtów;
// barwy (--s1…--s3, --sw, --sp) i podkład (makieta gór, gwiazda ośmioramienna, krąg) nadaje skorki.css.
// Scena to prawa część nagłówka Startu: ma 420 × 210, z lewej zanika pod tekstem. Liczba osób stoi w słońcu, w medalionie albo w kwiecie.
(function () {
  const p = (d, c, x) => `<path d="${d}" fill="${c}"${x || ''}/>`;
  const l = (d, c, w, x) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"${x || ''}/>`;
  const k = (x, y, r, c, e) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"${e || ''}/>`;
  const r = (x, y, w, h, q, c, e) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${q}" fill="${c}"${e || ''}/>`;
  const g = (s, e) => `<g${e || ' class="pp"'}>${s}</g>`;
  const A = 'var(--s1)', B = 'var(--s2)', C = 'var(--s3)', W = 'var(--sw)', P = 'var(--sp)';

  // ---------- moduły (pole 64 × 64) ----------
  const SYM = {
    quiz: g(r(9, 9, 21, 21, 5, A)) + g(r(34, 9, 21, 21, 5, C)) + g(r(9, 34, 21, 21, 5, C)) + g(r(32, 32, 25, 25, 6, B)) + l('M38 45l5 5l9-10', W, 4),
    glos: g(r(21, 6, 23, 29, 3, W, ' transform="rotate(8 32 20)"')) + l('M27 17l4.5 4.5l8-9', B, 4) + g(p('M12 30H52L56 38V54a3 3 0 0 1-3 3H11a3 3 0 0 1-3-3V38Z', A)) + r(18, 35, 28, 4.5, 2.2, P),
    pyt: g(p('M26 24H52a6 6 0 0 1 6 6V44a6 6 0 0 1-6 6H51V58L42 50H26a6 6 0 0 1-6-6V30a6 6 0 0 1 6-6Z', C)) + g(p('M12 7H42a6 6 0 0 1 6 6V32a6 6 0 0 1-6 6H24L14 47V38H12a6 6 0 0 1-6-6V13a6 6 0 0 1 6-6Z', A)) + l('M22.5 18.5a4.8 4.8 0 1 1 7 4.3c-1.7.9-2.4 1.8-2.4 3.2', W, 3.6) + k(27.1, 31.5, 2.3, W),
    test: g(r(11, 6, 35, 51, 4, W)) + l('M25 18H39M25 29H37M25 40H33', P, 3, ' opacity=".55"') + l('M16.5 17.5l1.8 1.8l3.2-3.8M16.5 28.5l1.8 1.8l3.2-3.8', A, 2.6) + g(p('M50 18L58 26L37 47L27 50L30 39Z', B) + p('M30 39L37 47L27 50Z', P)),
    impo: g(p('M17 25L21 9q11-5 22 0L47 25Z', A) + p('M7 25q25-7 50 0q0 5-3 5.5q-22-5-44 0q-3-.5-3-5.5Z', A)) + p('M18.3 20q13.7-4.5 27.4 0l1 4.2q-14.7-3.5-29.4 0Z', B) + g(p('M9 37q12-5 23 1q11-6 23-1q1 13-9 16q-8 2-11-5q-3-3-6 0q-3 7-11 5q-10-3-9-16Z', C)) + p('M15 42q7-3 12 2q-5 6-12-2ZM49 42q-7-3-12 2q5 6 12-2Z', W),
    impr: l('M22 36Q24 46 31 57M43 34Q41 46 32 57M33 26Q31 42 32 57', 'currentColor', 1.6) + g(p('M22 13c8 0 13 6 13 13s-7 14-13 14S9 33 9 26s5-13 13-13Z', A)) + g(p('M44 13c7 0 12 5 12 12s-6 13-12 13s-12-6-12-13s5-12 12-12Z', C)) + g(p('M32 5c6 0 10 4.5 10 10.5S37 27 32 27S22 21.5 22 15.5S26 5 32 5Z', B)) + l('M15 22q2-4 6-4.5M50 20q-1.5-2.5-5-3', W, 2.6, ' opacity=".75"'),
    mat: g(p('M18 31V45q14 9 28 0V31Z', C)) + g(p('M32 11L60 25L32 39L4 25Z', A)) + l('M32 25L51 30V43', B, 3) + g(p('M48 43H54L56 53H46Z', B)),
    fisz: g(r(19, 8, 33, 42, 5, C, ' transform="rotate(14 35 29)"')) + g(r(16, 10, 33, 42, 5, B, ' transform="rotate(2 32 31)"')) + g(r(11, 13, 33, 42, 5, W, ' transform="rotate(-9 28 34)"')) + g(l('M20 36q3-13 7-1.5t9-5', A, 3.6), ' transform="rotate(-9 28 34)"') + g(l('M19 46H34', P, 2.6, ' opacity=".45"'), ' transform="rotate(-9 28 34)"'),
    kolo: g(p('M17 5H29L38 27L28 32Z', A) + p('M47 5H35L26 27L36 32Z', C)) + g(k(32, 41, 17, B)) + p('M32 29.5l3.5 7.2l7.9 1.1l-5.7 5.5l1.4 7.8L32 47.4l-7.1 3.7l1.4-7.8l-5.7-5.5l7.9-1.1Z', W),
    pomoc: g(r(29, 8, 6, 50, 3, C)) + g(p('M12 12H46L55 20L46 28H12Z', A)) + g(p('M52 32H22L13 39L22 46H52Z', B))
  };
  function defs() {
    if (document.getElementById('qg-defs')) return;
    const d = document.createElement('div'); d.id = 'qg-defs'; d.setAttribute('aria-hidden', 'true'); d.style.cssText = 'position:absolute;width:0;height:0;overflow:hidden';
    d.innerHTML = '<svg width="0" height="0"><defs><filter id="qg-pap" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="1.3" stdDeviation="1.1" flood-color="#2b1a12" flood-opacity=".38"/></filter>' +
      '<filter id="qg-kre" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".32" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2" result="d"/>' +
      '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -6 4.9" result="z"/><feComposite in="d" in2="z" operator="in"/></filter></defs></svg>';
    document.body.appendChild(d);
  }
  const RYS = ['quiz', 'glos', 'pyt', 'test', 'impo', 'impr', 'mat', 'fisz', 'kolo'];   // skórka „Plaża”: rysunki ołówkiem (rys/, narzedzia/rysunki.py)
  const gal = (s) => /galeria/.test(s);   // skórki „Galeria” (ciemna, jasna i japońska): ilustracje z ilu/ (narzedzia/ilustracje.js)
  const ILUV = { jp: 1, pl: 1 };
  const sym = (id, c) => { if (gal(document.documentElement.dataset.sk) && RYS.includes(id)) { const wl = { 'japonia-galeria': 'jp', 'plaza-galeria': 'pl' }[document.documentElement.dataset.sk]; if (wl) return `<img class="sy ilu ${c || ''}" src="ilu/${wl}/${id}.webp?v=${ILUV[wl]}" alt="" width="400" height="450">`; const i = `<img class="sy ilu ${c || ''}" src="ilu/${id}.webp?v=7" alt="" width="400" height="${id === 'kolo' ? 392 : 450}">`; return id === 'kolo' ? `<picture><source media="(min-width:900px)" srcset="ilu/kolo-wys.webp?v=7">${i}</picture>` : i; } if (document.documentElement.dataset.sk === 'plaza' && RYS.includes(id)) return `<img class="sy ${c || ''}" src="rys/${id}.webp?v=1" alt="" width="64" height="64">`; defs(); return `<svg class="sy ${c || ''}" viewBox="0 0 64 64" aria-hidden="true">${SYM[id] || ''}</svg>`; };

  // ---------- sceny ----------
  const licz = (x, y, t, c, s) => t ? `<text x="${x}" y="${y + (s || 26) * .35}" text-anchor="middle" fill="${c}" font-size="${s || 26}">${t}</text>` : '';
  const lin = (id, a, b, e) => `<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"${e || ''}/></linearGradient>`;
  function gwiazda(x, y, R, q) {   // gwiazda ośmioramienna z dwóch kwadratów
    let d = ''; for (let i = 0; i < 16; i++) { const a = (i * 22.5 - 90) * Math.PI / 180, z = i % 2 ? R * (q || .765) : R; d += (i ? 'L' : 'M') + (x + z * Math.cos(a)).toFixed(1) + ' ' + (y + z * Math.sin(a)).toFixed(1); }
    return d + 'Z';
  }
  function wisnia(x, y, R, o, c) {
    const f = (n) => +(n * R).toFixed(1), d = `M0 0C${f(-.62)} ${f(-.3)} ${f(-.66)} ${f(-.98)} ${f(-.2)} ${f(-1.02)}L0 ${f(-.84)}L${f(.2)} ${f(-1.02)}C${f(.66)} ${f(-.98)} ${f(.62)} ${f(-.3)} 0 0Z`;
    return `<g transform="translate(${x} ${y}) rotate(${o})">${[0, 1, 2, 3, 4].map((i) => p(d, c || '#f6c8d1', ` transform="rotate(${i * 72})"`)).join('')}${k(0, 0, f(.26), '#de7f93')}</g>`;
  }
  const kwiat = (x, y, R, n, c, s) => `<g transform="translate(${x} ${y})">${Array.from({ length: n }, (_, i) => `<ellipse cx="0" cy="${(-R * .66).toFixed(1)}" rx="${(R * .17).toFixed(1)}" ry="${(R * .36).toFixed(1)}" fill="${i % 2 ? '#fff' : c}" transform="rotate(${(i * 360 / n).toFixed(1)})"/>`).join('')}${k(0, 0, (R * (s || .38)).toFixed(1), '#f2c230')}</g>`;
  function mak(x, y, R, t) {
    return `<g transform="translate(${x} ${y})">${p(`M${-R} ${-R * .1}C${-R * 1.1} ${-R} ${-R * .2} ${-R * 1.15} 0 ${-R * .7}C${R * .2} ${-R * 1.15} ${R * 1.1} ${-R} ${R} ${-R * .1}C${R * .9} ${R * .5} ${-R * .9} ${R * .5} ${-R} ${-R * .1}Z`, '#d9432c')}${p(`M${-R * .92} ${R * .05}C${-R * .7} ${-R * .5} ${-R * .2} ${-R * .3} 0 ${-R * .05}C${R * .2} ${-R * .3} ${R * .7} ${-R * .5} ${R * .92} ${R * .05}C${R * .8} ${R * .75} ${-R * .8} ${R * .75} ${-R * .92} ${R * .05}Z`, '#b92f1d')}${t ? '' : k(0, R * .12, R * .2, '#3a2a24')}</g>`;
  }
  const morze = (noc) => (n) => `<defs>${lin('sg1', noc ? '#1d4468' : 'var(--w1)', noc ? '#0d2740' : 'var(--w2)')}</defs>` +
    k(300, 104, 58, 'var(--bt)', ' opacity=".14"') + k(300, 104, 45, 'var(--bt)', ' opacity=".2"') + k(300, 104, 34, noc ? '#f3dfb4' : 'var(--sl)') + licz(300, 104, n, 'var(--btx)') +
    p('M0 150Q60 142 120 149T240 148T360 149T480 148V210H0Z', 'url(#sg1)') + l('M276 158H324M284 165H318M270 172H306M290 179H322', noc ? '#f3dfb4' : 'var(--sl)', 2.6, ' opacity=".7"') +
    `<g class="lodz">${p('M352 104V146H330Q346 128 352 104Z', '#fff')}${p('M356 96Q378 122 380 146H356Z', '#f4f1ea')}${p('M356 118Q372 130 378 141L379.5 146H356Z', 'var(--bt)')}${l('M354 92V152', '#d5dde4', 2)}${p('M326 150H384Q380 164 370 165H340Q330 163 326 150Z', noc ? '#e8742b' : '#fff')}</g>` +
    p('M0 172Q50 162 105 170T210 170T315 170T420 168V210H0Z', noc ? '#143352' : 'var(--w3)') + p('M0 190Q45 181 100 189T210 188T320 189T420 186V210H0Z', noc ? '#0b2034' : 'var(--w4)') + l('M236 176q8-5 16 0M388 178q8-5 16 0M330 196q8-5 16 0', '#fff', 1.8, ' opacity=".45"');
  const SC = {
    dzienna: morze(0), szmaragd: morze(0), sliwka: morze(0), petrol: morze(0), indygo: morze(0), grafit: morze(0), kasztan: morze(0), morska: morze(1),
    nokturn: (n) => [[180, 40], [214, 74], [236, 30], [262, 58], [352, 78], [386, 104], [232, 108], [404, 74], [330, 40], [196, 112]].map((a, i) => `<path class="gw" style="--i:${i}" d="M${a[0]} ${a[1] - 4}l1.1 2.9l2.9 1.1l-2.9 1.1l-1.1 2.9l-1.1-2.9l-2.9-1.1l2.9-1.1Z" fill="#dce7f5"/>`).join('') +
      k(300, 100, 50, '#8ab8e6', ' opacity=".12"') + k(300, 100, 34, '#e9e6d8') + (n ? '' : k(290, 90, 6, '#cfccbd') + k(312, 104, 8, '#d5d2c4') + k(296, 117, 4, '#cfccbd')) + licz(300, 100, n, '#1d2533') +
      p('M120 210Q180 146 238 158T340 138T420 150V210Z', '#2f4364') + p('M150 210Q210 176 282 180T420 164V210Z', '#1c2b45') +
      p('M358 160L374 148L390 160V178H358Z', '#111c30') + r(370, 163, 8, 9, 1, '#f3c86b') + [[232, 184, 15], [246, 188, 11], [336, 180, 14], [404, 172, 17]].map((a) => p(`M${a[0]} ${a[1] - a[2] * 2}l${a[2] * .55} ${a[2] * 2.1}h${-a[2] * 1.1}Z`, '#111c30')).join('') + p('M130 210Q250 188 420 190V210Z', '#111c30'),
    daltonizm: (n) => l('M150 60H420M150 90H420M150 120H420M150 150H420M150 180H420M180 40V210M210 40V210M240 40V210M270 40V210M300 40V210M330 40V210M360 40V210M390 40V210', '#fff', 1, ' opacity=".16"') + l('M150 180H420M210 40V210', '#fff', 2, ' opacity=".55"') +
      p('M210 178C250 174 262 84 300 84S350 174 390 178V180H210Z', '#56b4e9', ' opacity=".28"') + l('M160 179C250 178 262 84 300 84S350 178 420 179', '#9ad4f5', 4) + l('M300 84V180', '#fff', 2, ' stroke-dasharray="5 6" opacity=".7"') + k(300, 84, n ? 25 : 10, '#e69f00') + licz(300, 84, n, '#1c2526', 21),
    stokrotki: (n) => l('M300 118Q296 170 304 214M362 140Q360 180 352 214M246 158Q250 190 256 214M394 172Q396 194 392 214', '#6f9f4a', 5) + p('M302 176q-26-2-34 14q24 6 35-4ZM357 184q20-4 28 8q-16 8-29 2Z', '#6f9f4a') + kwiat(246, 154, 22, 13, '#eef1f8') + kwiat(394, 168, 19, 12, '#eef1f8') + kwiat(362, 134, 27, 15, '#eef1f8') + kwiat(300, 106, n ? 50 : 44, 18, '#eef1f8', n ? .46 : .38) + licz(300, 106, n, '#24304a', 24) + p('M150 212Q250 192 420 198V212Z', '#4f7f35'),
    maki: (n) => k(300, 100, 44, '#f3b64a', ' opacity=".55"') + k(300, 100, 33, '#f3b64a') + licz(300, 100, n, '#3a2a24') + p('M130 210Q200 150 280 160T420 146V212H130Z', '#cdbf7c') + p('M130 212Q250 172 420 178V212Z', '#8ba35a') +
      l('M356 142Q360 180 352 212M250 166Q246 190 252 212M396 168Q392 190 396 212M308 182Q304 198 308 212M222 188V212', '#4f7f35', 3.5) + mak(356, 138, 25) + mak(250, 162, 19) + mak(396, 164, 16) + mak(308, 180, 15) + mak(222, 186, 10) + l('M336 212Q332 196 338 182', '#4f7f35', 2.6) + `<ellipse cx="338" cy="178" rx="4.5" ry="6.5" fill="#4f7f35"/>`,
    japonia: (n) => `<defs>${lin('sg1', '#8592b8', '#c9cfe4')}<linearGradient id="sg2"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".4" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><radialGradient id="sg3" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#ef8f8c"/><stop offset="1" stop-color="#d95f6c"/></radialGradient></defs>` +
      k(300, 88, 42, 'url(#sg3)') + (n ? `<text x="300" y="86" text-anchor="middle" fill="#fff" font-size="25">${n}</text>` : '') +
      p('M150 212L268 116Q276 109 284 112L316 111Q324 109 332 117L446 212Z', 'url(#sg1)') + p('M268 116Q276 109 284 112L316 111Q324 109 332 117L346 129L338 127L331 135L322 127L312 138L303 128L293 136L285 127L275 133L252 130Z', '#fbf8f6') +
      r(196, 146, 170, 7, 3.5, 'url(#sg2)') + r(260, 160, 160, 6, 3, 'url(#sg2)') + p('M120 212Q210 168 290 186T430 176V212Z', '#d3dfc8') + p('M190 212Q300 184 430 194V212Z', '#b7cbab') +
      `<g transform="translate(382 197)">${l('M0-68V-50', '#b8615c', 1.8)}${[[0, 26, 13], [-18, 21, 11], [-34, 16, 9]].map((t) => r(-t[1] * .42, t[0] - t[2], t[1] * .84, t[2], 0, '#f3e2d2') + p(`M${-t[1] * .82} ${t[0] - t[2] + 1}Q${-t[1] * .5} ${t[0] - t[2] - 2} ${-t[1] * .36} ${t[0] - t[2] - 7}H${t[1] * .36}Q${t[1] * .5} ${t[0] - t[2] - 2} ${t[1] * .82} ${t[0] - t[2] + 1}Z`, '#c05a56')).join('')}</g>` +
      l('M424 72C396 80 372 78 350 70C334 64 322 60 306 62', '#77595a', 4.5) + l('M372 77C366 90 358 98 350 106M336 65C330 56 324 50 314 46', '#77595a', 2.2) +
      [[402, 78, 10, 10], [380, 74, 12, 30, '#f1b3c1'], [350, 106, 9, 5], [358, 92, 8, 50, '#f1b3c1'], [348, 70, 12, 18], [314, 46, 9, 50, '#f1b3c1'], [326, 62, 9, 12], [306, 62, 8, 34, '#f1b3c1']].map((b) => wisnia(...b)).join('') +
      [[250, 9], [290, 13], [330, 11], [214, 15], [370, 12]].map((a, i) => `<g class="platek" style="--i:${i};--d:${a[1]}s"><path d="M${a[0]} 7c-6-4-7-9-2-13l2 2l2-2c5 4 4 9-2 13Z" fill="#eba3b3"/></g>`).join(''),
    misa: (n) => `<defs>${lin('sg1', '#8f86a8', '#6a5674')}${lin('sg2', '#5d4c6d', '#4a3550')}<radialGradient id="sg3"><stop offset="0" stop-color="#f9d58f"/><stop offset=".45" stop-color="#f2b56b" stop-opacity=".75"/><stop offset="1" stop-color="#f2b56b" stop-opacity="0"/></radialGradient><linearGradient id="sg4" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f0cf8b"/><stop offset=".5" stop-color="#c9973e"/><stop offset="1" stop-color="#8d5f27"/></linearGradient></defs>` +
      k(300, 84, 66, 'url(#sg3)') + k(300, 84, 27, '#f9d99a') + licz(300, 82, n, '#4a2a26', 23) +
      p('M120 212L196 126L216 142L250 98L274 122L292 110L322 140L356 96L390 134L430 112V212Z', 'url(#sg1)') + p('M250 98L262 110L255 116L266 116L274 122L268 112ZM356 96L371 113L363 118L376 121L384 128L376 114ZM196 126L205 133L199 138L210 138L216 142L208 133ZM250 98L238 113L246 111ZM356 96L342 114L351 111Z', '#fbf3e4') +
      p('M140 212L228 146L256 166L292 142L330 170L374 144L430 172V212Z', 'url(#sg2)') +
      `<g class="kregi" fill="none" stroke="#f3d79a" stroke-width="1.5">${[0, 1, 2].map((i) => `<ellipse style="--i:${i}" cx="300" cy="153" rx="42" ry="8"/>`).join('')}</g>` +
      p('M130 212Q240 184 430 192V212Z', '#7d3a34') + `<ellipse cx="300" cy="193" rx="66" ry="12" fill="#a5473e"/>` + l('M238 194Q300 208 362 194', '#e3b23c', 1.6) +
      p('M253 153C256 180 276 191 300 191S344 180 347 153Z', 'url(#sg4)') + l('M258 166Q300 178 342 166', '#7d5424', 1.4, ' opacity=".6"') + l('M264 160Q268 178 284 184', '#fbe6b4', 4, ' opacity=".45"') + '<ellipse cx="300" cy="153" rx="47" ry="8.5" fill="#edc87f"/><ellipse cx="300" cy="154" rx="42" ry="6" fill="#6e4a22"/>' +
      `<g transform="rotate(-28 372 172)">${r(368, 136, 8, 54, 4, '#b07a4c')}${r(368, 136, 8, 16, 4, '#6b4430')}</g>`,
    alhambra: (n) => `<defs>${lin('sg1', '#17283f', '#2c6b67')}<pattern id="sg2" width="24" height="24" patternUnits="userSpaceOnUse" x="288" y="6"><path d="${gwiazda(12, 12, 12)}" fill="none" stroke="#f1d79e" stroke-width="1"/><path d="${gwiazda(12, 12, 4.5)}" fill="#f1d79e" opacity=".6"/></pattern><clipPath id="sg3"><path d="M253 180V84Q253 44 300 20Q347 44 347 84V180Z"/></clipPath></defs>` +
      p('M110 212V168H136V158H150V168H168V138H172V133H178V138H184V133H190V138H196V133H202V138H206V164H226V150H232V145H238V150H246V212ZM354 212V150H360V145H366V150H372V145H378V150H384V128H388V123H394V128H400V123H406V128H412V123H424V212Z', '#8d5a3f') + r(182, 146, 5, 10, 2.5, '#f1d79e') + r(396, 137, 5, 10, 2.5, '#f1d79e') + r(238, 160, 4, 8, 2, '#f1d79e') +
      [[222, 182, 9, 46], [374, 184, 9, 50], [210, 184, 7, 32]].map((a) => p(`M${a[0]} ${a[1] - a[3]}q${a[2]} ${a[3] * .55} ${a[2] * .8} ${a[3]}h${-a[2] * 1.6}q${-a[2] * .2} ${-a[3] * .45} ${a[2] * .8} ${-a[3]}Z`, '#1d4a44')).join('') +
      '<g transform="translate(30 19) scale(.9)">' + r(240, 6, 120, 182, 3, '#7a4a35') + r(244, 10, 112, 178, 2, 'none', ' stroke="#f1d79e" stroke-width="1.6"') + p('M253 188V84Q253 44 300 20Q347 44 347 84V188Z', 'url(#sg1)', ' stroke="#f1d79e" stroke-width="2.4"') +
      `<g clip-path="url(#sg3)">${r(250, 14, 100, 78, 0, 'url(#sg2)', ' opacity=".6"')}</g>` + p(gwiazda(300, 104, 34), '#e7bd68') + l(gwiazda(300, 104, 28), '#8d5a3f', 1.4) + (n ? licz(300, 104, n, '#22344e', 22) : p(gwiazda(300, 104, 15), '#2e6b65') + k(300, 104, 4, '#f6e7c2')) + '</g>' +
      p('M100 188Q160 182 220 187T340 186T430 187V212H100Z', '#3f8f8b') + `<g class="kregi woda" fill="none" stroke="#f1e3bd" stroke-width="1.3">${[0, 1, 2].map((i) => `<ellipse style="--i:${i}" cx="300" cy="198" rx="24" ry="4"/>`).join('')}</g>`
  };
  const FLAGI = (() => {
    const c = ['#3a6ea5', '#f7f3ea', '#b8433a', '#3f8a5a', '#e3b23c']; let s = l('M-4 6Q150 34 304 4', '#8a6a4a', 1.4);
    for (let i = 0; i < 13; i++) { const t = (i + .5) / 13, x = -4 + 308 * t, y = (1 - t) * (1 - t) * 6 + 2 * (1 - t) * t * 34 + t * t * 4; s += `<g class="flaga" style="--i:${i}"><path d="M${(x - 8).toFixed(1)} ${y.toFixed(1)}h16v14q-8 2.5-16 0Z" fill="${c[i % 5]}"${i % 5 === 1 ? ' stroke="#d9cdb8" stroke-width=".8"' : ''}/></g>`; }
    return `<svg class="flagi" viewBox="0 0 300 42" aria-hidden="true">${s}</svg>`;
  })();
  // scena nagłówka i ozdoba pod nim; n – liczba osób albo pusty napis
  const scena = (sk, n) => sk === 'hygge' || sk === 'plaza' ? `<div class="scena ${sk === 'plaza' ? 'plaza' : 'foto'}" aria-hidden="true">${n ? `<b>${n}</b>` : ''}</div>` : SC[sk] ? `<div class="scena" aria-hidden="true"><svg viewBox="0 0 420 210" preserveAspectRatio="xMaxYMax meet">${SC[sk](n || '')}</svg></div>${sk === 'misa' ? FLAGI : ''}` : '';
  const JP = { quiz: 'クイズ', glos: '投票', pyt: '質問', test: '試験', impo: '偽者', impr: '宴', mat: '数学', fisz: '単語カード', kolo: '数学部' };
  window.QGraf = { sym, gal, scena, JP, ma: (sk) => sk === 'hygge' || sk === 'plaza' || !!SC[sk] };
})();
