// QUOZ: skórka „Japonia”: miękkie kolory papieru washi, czerwone słońce, Fuji we mgle, pagoda i gałązka wiśni,
// powoli opadające płatki sakury. Działa sama: pojawia się, gdy strona ma skórkę japonia (QUOZ: html[data-qskin=japonia],
// Q Matura: html[data-theme=japonia]), i znika po zmianie skórki. Spokojny tryb zatrzymuje płatki.
// Paletę kolorów ustawia quoz-profil.js (QUOZ) albo CSS Q Matury; ten plik dodaje tylko grafikę i czcionkę nagłówków.
(function () {
  if (window.QJaponia) return;
  var BASE = (function () { var s = document.currentScript && document.currentScript.src; return s ? s.replace(/[^\/]*$/, '') : ''; })();
  var PINK = '#f6c8d1', PINK2 = '#f1b3c1', CORE = '#de7f93', BARK = '#77595a';
  function f(n) { return Math.round(n * 10) / 10; }
  function on() {
    var h = document.documentElement;
    return h.getAttribute('data-qskin') === 'japonia' || h.getAttribute('data-theme') === 'japonia';
  }
  function calm() {
    var h = document.documentElement, b = document.body;
    if (h.classList.contains('q-calm') || (b && b.classList.contains('calm'))) return true;
    try { if ((JSON.parse(localStorage.getItem('quoz_profil') || '{}') || {}).calm === true && h.hasAttribute('data-qskin')) return true; } catch (e) {}
    return !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  }
  // kwiat wiśni: pięć płatków z wcięciem na końcu
  function blossom(cx, cy, r, rot, fill) {
    var p = 'M0 0C' + f(-r * .62) + ' ' + f(-r * .3) + ' ' + f(-r * .66) + ' ' + f(-r * .98) + ' ' + f(-r * .2) + ' ' + f(-r * 1.02) + 'L0 ' + f(-r * .84) + 'L' + f(r * .2) + ' ' + f(-r * 1.02) + 'C' + f(r * .66) + ' ' + f(-r * .98) + ' ' + f(r * .62) + ' ' + f(-r * .3) + ' 0 0Z';
    var s = '<g transform="translate(' + f(cx) + ' ' + f(cy) + ') rotate(' + rot + ')">';
    for (var i = 0; i < 5; i++) s += '<path d="' + p + '" transform="rotate(' + i * 72 + ')" fill="' + (fill || PINK) + '"/>';
    s += '<circle r="' + f(r * .26) + '" fill="' + CORE + '" opacity=".85"/>';
    for (var j = 0; j < 5; j++) { var a = (j * 72 + 36) * Math.PI / 180; s += '<circle cx="' + f(Math.cos(a) * r * .45) + '" cy="' + f(Math.sin(a) * r * .45) + '" r="' + f(r * .07) + '" fill="#c9667b"/>'; }
    return s + '</g>';
  }
  function bud(cx, cy, r) { return '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + f(r * .7) + '" ry="' + r + '" fill="' + PINK2 + '" transform="rotate(-30 ' + cx + ' ' + cy + ')"/>'; }
  var SOFT = '<filter id="qj-soft" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="n"/>' +
    '<feDisplacementMap in="SourceGraphic" in2="n" scale="1.6" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation=".35"/></filter>';
  function pagoda(x, b) {
    var s = '<g>', tiers = [[b, 30, 15], [b - 22, 24, 12], [b - 40, 18, 10]];
    s += '<path d="M' + x + ' ' + (b - 74) + 'V' + (b - 52) + '" stroke="#b8615c" stroke-width="1.6"/><circle cx="' + x + '" cy="' + (b - 66) + '" r="1.6" fill="#b8615c"/><circle cx="' + x + '" cy="' + (b - 61) + '" r="1.6" fill="#b8615c"/>';
    tiers.forEach(function (t) {
      var y = t[0], w = t[1], h = t[2];
      s += '<rect x="' + f(x - w * .42) + '" y="' + (y - h) + '" width="' + f(w * .84) + '" height="' + h + '" fill="#efdccb"/>';
      s += '<rect x="' + f(x - w * .42) + '" y="' + (y - h) + '" width="2.2" height="' + h + '" fill="#cf7a6f"/><rect x="' + f(x + w * .42 - 2.2) + '" y="' + (y - h) + '" width="2.2" height="' + h + '" fill="#cf7a6f"/>';
      var ry = y - h;
      s += '<path d="M' + f(x - w * .78) + ' ' + f(ry + 1) + 'Q' + f(x - w * .55) + ' ' + f(ry - 2) + ' ' + f(x - w * .38) + ' ' + f(ry - 7) + 'H' + f(x + w * .38) + 'Q' + f(x + w * .55) + ' ' + f(ry - 2) + ' ' + f(x + w * .78) + ' ' + f(ry + 1) + 'Q' + x + ' ' + f(ry - 2) + ' ' + f(x - w * .78) + ' ' + f(ry + 1) + 'Z" fill="#c8635d"/>';
    });
    return s + '</g>';
  }
  function scene() {
    var s = '<svg viewBox="0 0 400 330" xmlns="http://www.w3.org/2000/svg"><defs>' + SOFT +
      '<radialGradient id="qj-sun" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#f29a96"/><stop offset="1" stop-color="#e2717a"/></radialGradient>' +
      '<linearGradient id="qj-fuji" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8592b8"/><stop offset="1" stop-color="#c3cbe2" stop-opacity=".9"/></linearGradient>' +
      '<linearGradient id="qj-fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".35" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity=".95"/></linearGradient>' +
      '</defs><g filter="url(#qj-soft)">';
    s += '<circle cx="262" cy="122" r="66" fill="url(#qj-sun)" opacity=".88"/>';
    s += '<path d="M64 330L186 178Q197 168 208 172L232 170Q243 167 252 178L392 330Z" fill="url(#qj-fuji)"/>';
    s += '<path d="M186 178Q197 168 208 172L232 170Q243 167 252 178L270 200L259 195L251 206L241 197L231 210L221 197L209 207L201 195L190 202L170 199Z" fill="#fbf8f6"/>';
    s += '<rect x="132" y="214" width="190" height="9" rx="4.5" fill="url(#qj-fade)" opacity=".85"/><rect x="196" y="231" width="170" height="7" rx="3.5" fill="url(#qj-fade)" opacity=".75"/><rect x="150" y="150" width="104" height="6" rx="3" fill="url(#qj-fade)" opacity=".6"/>';
    s += '<path d="M0 330Q80 268 170 296T400 284V330Z" fill="#d6e2cc"/><path d="M110 330Q230 290 400 306V330Z" fill="#bfd2b5"/>';
    s += pagoda(336, 304);
    s += '<g fill="none" stroke="' + BARK + '" stroke-linecap="round"><path d="M406 22C352 34 302 50 252 47C220 45 196 58 168 76" stroke-width="5.5"/><path d="M302 49C292 68 282 80 268 94" stroke-width="2.6"/><path d="M240 47C232 33 224 25 212 18" stroke-width="2.4"/><path d="M196 60C188 70 182 84 176 98" stroke-width="2"/></g>';
    [[374, 32, 11, 10], [340, 42, 13, 30, PINK2], [288, 64, 12, 5], [270, 94, 10, 40, PINK2], [252, 48, 13, 18], [224, 36, 10, 50, PINK2], [210, 19, 9, 12], [194, 60, 11, 32], [176, 98, 9, 8, PINK2], [168, 76, 10, 24]].forEach(function (b) { s += blossom(b[0], b[1], b[2], b[3], b[4]); });
    s += bud(316, 40, 4) + bud(232, 56, 3.6) + bud(184, 86, 3.4) + bud(296, 76, 3.6);
    // pieczęć 和 (harmonia)
    s += '<g transform="translate(24 290)"><rect width="26" height="26" rx="5" fill="#c8545f" opacity=".86"/><text x="13" y="19.5" text-anchor="middle" font-size="17" fill="#fff8f4" font-family="\'Hiragino Mincho ProN\',\'Yu Mincho\',\'Noto Serif CJK JP\',serif">和</text></g>';
    return s + '</g></svg>';
  }
  function branchTL() {
    var s = '<svg viewBox="0 0 260 130" xmlns="http://www.w3.org/2000/svg"><defs>' + SOFT.replace('qj-soft', 'qj-soft2') + '</defs><g filter="url(#qj-soft2)">' +
      '<g fill="none" stroke="' + BARK + '" stroke-linecap="round"><path d="M-6 16C60 28 110 22 160 38C190 48 212 60 238 68" stroke-width="4"/><path d="M92 26C102 48 108 62 120 76" stroke-width="2"/><path d="M168 42C176 30 186 24 198 20" stroke-width="1.8"/></g>';
    [[40, 24, 9, 12], [78, 26, 10, 40, PINK2], [120, 76, 8, 20], [132, 32, 10, 5], [198, 20, 7, 30, PINK2], [214, 58, 9, 16], [240, 68, 8, 44, PINK2]].forEach(function (b) { s += blossom(b[0], b[1], b[2], b[3], b[4]); });
    return s + bud(104, 48, 3) + bud(178, 46, 3) + '</g></svg>';
  }
  var PETAL = 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -12 20 22"><path d="M0 9C-7 4-8-5-2-10L0-7.5L2-10C8-5 7 4 0 9Z" fill="' + PINK + '"/><path d="M0 7C-3 3-3-3 0-6" fill="none" stroke="' + PINK2 + '" stroke-width="1.2"/></svg>');
  // delikatny wzór fal seigaiha na tle, widoczny także tam, gdzie scenę zasłaniają karty
  var WAVE = 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="56" height="28" viewBox="0 0 56 28"><g fill="none" stroke="#a9485a" stroke-opacity=".07" stroke-width="1.1"><path d="M0 28a28 28 0 0 1 56 0M8 28a20 20 0 0 1 40 0M16 28a12 12 0 0 1 24 0M-28 14a28 28 0 0 1 56 0M-20 14a20 20 0 0 1 40 0M-12 14a12 12 0 0 1 24 0M28 14a28 28 0 0 1 56 0M36 14a20 20 0 0 1 40 0M44 14a12 12 0 0 1 24 0"/></g></svg>');
  var CSS = [
    '.qj-scene,.qj-branch,.qj-petals{position:fixed;pointer-events:none;z-index:-1}',
    '.qj-scene{right:0;bottom:var(--qj-off,0px);width:clamp(210px,30vw,430px);aspect-ratio:400/330;opacity:.95}',
    '.qj-branch{left:0;top:0;width:clamp(140px,18vw,250px);aspect-ratio:2;opacity:.82}',
    '.qj-scene svg,.qj-branch svg{display:block;width:100%;height:100%}',
    '@media (max-width:640px){.qj-branch{width:118px;opacity:.55}.qj-scene{opacity:.9}}',
    '.qj-petals{inset:0;overflow:hidden}',
    '.qj-petals i{position:absolute;top:-24px;left:var(--x);width:var(--s);height:calc(var(--s) * 1.1);background:url("' + PETAL + '") center/contain no-repeat;opacity:.85;animation:qjfall var(--d) linear var(--dl) infinite}',
    '@keyframes qjfall{0%{transform:translate(0,0) rotate(0)}25%{transform:translate(var(--w),26vh) rotate(90deg)}50%{transform:translate(0,52vh) rotate(170deg)}75%{transform:translate(var(--w),78vh) rotate(260deg)}100%{transform:translate(0,106vh) rotate(350deg)}}',
    'html:is([data-qskin=japonia],[data-theme=japonia]) body{background-image:url("' + WAVE + '");background-size:56px 28px}',
    'html.qj-calm .qj-petals{display:none}',
    '@media print{.qj-scene,.qj-branch,.qj-petals{display:none}}',
    // nagłówki: miękka, zaokrąglona czcionka (wyłącza ją „Czytelna czcionka”)
    'html[data-qskin=japonia]:not(.q-read) :is(h1,h2,h3,.ttl),html[data-theme=japonia] body:not(.font-a) :is(h1,h2,.v){font-family:"Zen Maru Gothic","Inter",system-ui,sans-serif;font-weight:700;letter-spacing:.01em}'
  ].join('\n');
  var els = null;
  function build() {
    if (els || !document.body) return;
    if (!document.getElementById('qj-css')) {
      var st = document.createElement('style'); st.id = 'qj-css'; st.textContent = CSS; document.head.appendChild(st);
      var lk = document.createElement('link'); lk.rel = 'stylesheet'; lk.href = BASE + 'vendor/fonts/zen-maru-gothic/zen-maru-gothic.css'; document.head.appendChild(lk);
    }
    var sc = document.createElement('div'); sc.className = 'qj-scene'; sc.innerHTML = scene();
    var br = document.createElement('div'); br.className = 'qj-branch'; br.innerHTML = branchTL();
    var pe = document.createElement('div'); pe.className = 'qj-petals';
    var h = ''; for (var i = 0; i < 12; i++) {
      h += '<i style="--x:' + (Math.random() * 100).toFixed(1) + '%;--s:' + (9 + Math.random() * 8).toFixed(1) + 'px;--d:' + (17 + Math.random() * 13).toFixed(1) + 's;--dl:-' + (Math.random() * 30).toFixed(1) + 's;--w:' + (Math.random() * 90 - 30).toFixed(0) + 'px"></i>';
    }
    pe.innerHTML = h;
    els = [br, pe, sc];
    els.forEach(function (e) { e.setAttribute('aria-hidden', 'true'); document.body.appendChild(e); });
    offset();
  }
  function remove() { if (els) els.forEach(function (e) { e.remove(); }); els = null; }
  // dolne paski (menu QUOZ na telefonie, pasek prowadzącego, zakładki Q Matury): scena stoi nad nimi
  function offset() {
    var off = 0;
    ['.qn-bar', '.hostbar', '.hbar', '#tabbar'].forEach(function (q) {
      var e = document.querySelector(q); if (!e) return;
      var cs = getComputedStyle(e); if (cs.position !== 'fixed' || cs.display === 'none') return;
      var r = e.getBoundingClientRect(); if (r.height && r.top < innerHeight && r.bottom >= innerHeight - 2) off = Math.max(off, r.height);
    });
    document.documentElement.style.setProperty('--qj-off', off + 'px');
  }

  // małe japońskie podpisy pod polskimi tytułami (tylko w skórce Japonia)
  var JP = {
    'QUOZ': 'クオズ', 'Narzędzia dla grup i do celów dydaktycznych.': 'グループと教育のためのツール',
    'Quiz': 'クイズ', 'Impostor': 'インポスター', 'Głosowanie i opinie': '投票と意見', 'Fiszki': '単語カード',
    'Matura z matematyki': '数学の高校卒業試験', 'Pytania z sali': '会場からの質問', 'Sprawdzian': '小テスト',
    'Q Matura': 'Q マトゥラ', 'Ćwicz': '練習', 'Czego chcesz poćwiczyć?': '何を練習しますか', 'Wybierz dział': '分野を選ぶ',
    'Spis działów': '分野一覧', 'Mapa umiejętności': 'スキルマップ', 'Opanowanie działów': '分野の習熟度',
    'Animacje': '動く図', 'Wybrane wzory matematyczne': '数学の公式', 'Czy wiesz, że…': 'ご存じですか',
    'Nowość: ciekawostki matematyczne': '新着：数学の豆知識', 'Trochę historii': '少し歴史を', 'Profil': 'プロフィール',
    'Wygląd': '外観', 'Dostępność i komfort': 'アクセシビリティと快適さ', 'Jak to działa': '使い方',
    'O maturze z matematyki': '数学の卒業試験について', 'Terminy 2027': '2027年の日程', 'Masz chwilę?': '少しお時間ありますか',
    'Matura podstawowa 2026 w liczbach': '2026年基礎レベル試験の数字', 'Matura rozszerzona 2026': '2026年発展レベル試験',
    'Zmierz się z poziomem rozszerzonym': '発展レベルに挑戦', 'Zadania na ten tydzień': '今週の問題', 'Sesja zakończona': 'セッション終了',
    'Rozumiesz, tylko się pomyliłeś?': '分かっていたのに、うっかり？', 'Spotkania': '面談', 'Spotkania i konsultacje': '面談と相談',
    'Statystyki zbiorcze': '統計', 'Aktywność tygodniowa': '週間の活動', 'Najtrudniejsze zadania': '最も難しい問題',
    'Czego uczniowie potrzebują': '生徒に必要なこと', 'Agenda (wg priorytetu)': '議題（優先順）', 'Baza zadań CKE': 'CKE問題集', 'Baza zadań': '問題集', 'Jak to działa': '使い方',
    'Błędy bez zgłoszenia': '未報告のミス', 'Dodaj ucznia': '生徒を追加', 'Nauczyciele': '先生', 'Grupy nauczycieli': '先生のグループ',
    'Załóż konto nauczyciela': '先生のアカウントを作成', 'Tryb konsultacji': '相談モード', 'Ustawienia domyślne': '初期設定',
    'Ustawienia zadań na tydzień': '今週の問題の設定', 'Sygnały diagnostyczne': '診断シグナル',
    'Q Matura · prowadzący': 'Q マトゥラ・講師', 'Q Matura · uczniowie': 'Q マトゥラ・生徒',
    'Przedziały na osi liczbowej': '数直線上の区間', 'Schemat Hornera': 'ホーナー法', 'Twierdzenie Bézouta': '剰余の定理', 'Trójkąt Pascala': 'パスカルの三角形',
    'Dwumian Newtona': '二項定理', 'Układ współrzędnych': '座標平面', 'Funkcja liniowa': '一次関数', 'Funkcja kwadratowa': '二次関数',
    'Twierdzenie sinusów': '正弦定理', 'Twierdzenie cosinusów': '余弦定理', 'Pochodna': '導関数', 'Prawdopodobieństwo klasyczne': '確率',
    'Wartość oczekiwana': '期待値', 'Ciąg arytmetyczny i geometryczny': '等差数列と等比数列', 'Średnie': '平均', 'Równanie okręgu': '円の方程式'
  };
  function jkey(t) { return (t || '').replace(/[\u{1F000}-\u{1FFFF}☀-➿️]/gu, '').replace(/\s+/g, ' ').trim(); }
  function jpOn() {
    document.querySelectorAll('h1, h2, h1 + p').forEach(function (h) {
      if (h.closest('.qj-scene, svg, #pomFrame')) return;
      var c = h.querySelector(':scope > .qj-jp'), txt = jkey(Array.prototype.filter.call(h.childNodes, function (n) { return n !== c; }).map(function (n) { return n.textContent; }).join(''));
      var j = JP[txt];
      if (!j && /· uczniowie$/.test(txt)) j = JP['Q Matura · uczniowie'];
      if (!j && /^Cześć, /.test(txt)) j = 'こんにちは';
      if (!j) { if (c) c.remove(); return; }
      if (c) { if (c.textContent !== j) c.textContent = j; return; }
      c = document.createElement('span'); c.className = 'qj-jp'; c.lang = 'ja'; c.setAttribute('aria-hidden', 'true'); c.textContent = j; h.appendChild(c);
    });
  }
  function jpOff() { document.querySelectorAll('.qj-jp').forEach(function (e) { e.remove(); }); }
  var jpCss = null, jpMo = null, jpT = 0;
  function jpStyle() {
    if (jpCss && jpCss.isConnected) return;
    jpCss = document.createElement('style'); jpCss.id = 'qj-jp-css';
    jpCss.textContent = '.qj-jp{display:block;font-size:.5em;font-weight:400;letter-spacing:.18em;line-height:1.5;margin-top:.15em;opacity:.62;' +
      'font-family:"Noto Serif JP","Hiragino Mincho ProN","Yu Mincho",serif;text-transform:none;font-style:normal}' +
      'h1 + p > .qj-jp{font-size:.82em;margin-top:.1em}h2 .qj-jp{font-size:max(11px,.5em)}';
    document.head.appendChild(jpCss);
  }
  function jpSync() {
    if (!on()) { jpOff(); if (jpMo) { jpMo.disconnect(); jpMo = null; } return; }
    jpStyle(); jpOn();
    if (!jpMo && document.body) {
      jpMo = new MutationObserver(function (m) {
        if (m.every(function (r) { return r.target.classList && r.target.classList.contains('qj-jp'); })) return;
        clearTimeout(jpT); jpT = setTimeout(jpOn, 60);
      });
      jpMo.observe(document.body, { childList: true, subtree: true });
    }
  }
  function sync() {
    if (!document.body) return;
    document.documentElement.classList.toggle('qj-calm', calm());
    if (on()) { if (els && !els[0].isConnected) els = null; build(); offset(); } else remove();
    jpSync();
  }
  window.QJaponia = { sync: sync };
  function start() {
    sync();
    new MutationObserver(sync).observe(document.documentElement, { attributes: true, attributeFilter: ['data-qskin', 'data-theme', 'class'] });
    new MutationObserver(function () { if (on()) sync(); }).observe(document.body, { attributes: true, attributeFilter: ['class'] });
    window.addEventListener('resize', offset);
    setInterval(function () { if (on()) sync(); }, 2500);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
