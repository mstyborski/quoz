// QUOZ: wspólny profil wyglądu uczestnika (skórka, czcionka, wielkość tekstu, spokojny tryb, haptyka).
// Zapis tylko w tej przeglądarce (localStorage „quoz_profil”), bez konta i bez danych osobowych; wszystkie moduły
// QUOZ działają pod jednym adresem, więc profil ustawiony raz (np. dzień przed kolokwium) obowiązuje wszędzie.
// Skórki (decyzja właściciela, 2026-12-15): domyślna Morska (pierwsze kolory QUOZ) i te same co w Q Maturze:
// „Bezpieczne dla daltonistów”, Stokrotki, Maki, Japonia, Misa tybetańska, Alhambra i ciemna Nokturn.
// Skórka zawsze ma pierwszeństwo przed paletą ustawioną przez prowadzącego w module (pozycję „Jak ustawił prowadzący” usunięto 2026-12-15).
// Każdy moduł QUOZ (poza Q Matura, która ma własne skórki w CSS) wczytuje ten plik w <head> i woła QProfil.apply() po ustawieniu swojej palety.
// Moduł mapuje paletę na swoje zmienne CSS: QProfil.apply({ map: { bg: '--bg', ... } }). Klucze palety:
// bg card text muted accent btn btntext border bar ok bad mid. Ustawienia: /profil/.
(function () {
  if (window.QProfil) return;
  var K = 'quoz_profil', ROOT = (function () { try { return new URL('.', document.currentScript.src).pathname; } catch (e) { return '/quoz/'; } })();
  var SKINS = {
    morska: { n: 'Morska', d: 'Granat i pomarańcz, pierwsze kolory QUOZ', p: { bg: '#0F2A43', card: '#17395A', text: '#F4F1EA', muted: '#C9D6E2', accent: '#F09A5E', btn: '#E8742B', btntext: '#0F2A43', border: '#4A6A8A', bar: '#2C5C8A', ok: '#6FD08C', bad: '#FF9A8A', mid: '#F2C94C' } },
    daltonizm: { n: 'Bezpieczne dla daltonistów', d: 'Błękit i pomarańcz, czytelne także przy zaburzeniach widzenia barw', p: { bg: '#F3F6F6', card: '#FFFFFF', text: '#1C2526', muted: '#5D6B6D', accent: '#0072B2', btn: '#0072B2', btntext: '#FFFFFF', border: '#D6E2E4', bar: '#E6F1F8', ok: '#007A5A', bad: '#B84A00', mid: '#8F5F00' } },
    stokrotki: { n: 'Stokrotki', d: 'Papier, żółcie i zielenie', deco: 1, p: { bg: '#F4EFE4', card: '#FFFDF8', text: '#24304A', muted: '#5F6472', accent: '#24468F', btn: '#24468F', btntext: '#FFFFFF', border: '#E3DAC8', bar: '#FBF3D8', ok: '#5B8F2E', bad: '#C2452D', mid: '#B7791F' } },
    maki: { n: 'Maki', d: 'Papier, czerwień i zieleń', deco: 1, p: { bg: '#F4EFE4', card: '#FFFDF8', text: '#3A2A24', muted: '#6A5A52', accent: '#A8321F', btn: '#A8321F', btntext: '#FFFFFF', border: '#E6D6C6', bar: '#FBE4DD', ok: '#4F7F35', bad: '#A8321F', mid: '#B7791F' } },
    japonia: { n: 'Japonia', d: 'Miękkie kolory, czerwone słońce, Fuji i kwiaty wiśni', p: { bg: '#F8F2EC', card: '#FFFCF9', text: '#3B3236', muted: '#76686C', accent: '#A9485A', btn: '#B5525F', btntext: '#FFFFFF', border: '#ECDFD7', bar: '#F9E6EA', ok: '#4F7A4B', bad: '#B5525F', mid: '#B7832F' } },
    misa: { n: 'Misa tybetańska', d: 'Piasek i mosiądz, Himalaje o zmierzchu', p: { bg: '#F6F0E6', card: '#FFFBF4', text: '#2F2A26', muted: '#6E645B', accent: '#8C3B33', btn: '#8C3B33', btntext: '#FFFFFF', border: '#E9DFD0', bar: '#F6E6DF', ok: '#3A7553', bad: '#A8443B', mid: '#8F621D' } },
    alhambra: { n: 'Alhambra', d: 'Zieleń zellige i ornament z cyrkla i linijki', p: { bg: '#F4EEE3', card: '#FFFAF1', text: '#2B2A2E', muted: '#67615A', accent: '#2E6B65', btn: '#2E6B65', btntext: '#FFFFFF', border: '#E6DCCB', bar: '#E2EEE9', ok: '#3A7553', bad: '#A8443B', mid: '#8F621D' } },
    nokturn: { n: 'Nokturn', d: 'Ciemna: granat, przygaszony błękit i złoto', p: { bg: '#151B26', card: '#1D2533', text: '#E2E6ED', muted: '#A6B0C0', accent: '#8AB8E6', btn: '#8AB8E6', btntext: '#101A28', border: '#313C4F', bar: '#23324A', ok: '#4CC5A0', bad: '#F0A35E', mid: '#E3C06F' } },
    // Gatsby (2026-12-18, do Q Imprezy, wybieralna w całym QUOZ; poza Q Maturą): czerń, złoto i ornament art déco
    gatsby: { n: 'Gatsby', d: 'Ciemna: czerń, złoto i wachlarze art déco', fnt: 'Poiret+One', p: { bg: '#0D0D0F', card: '#17161A', text: '#F3E9D2', muted: '#BFB29A', accent: '#D9B654', btn: '#D4AF37', btntext: '#111111', border: '#5A4B2A', bar: '#2A2416', ok: '#7FC8A9', bad: '#E89A7F', mid: '#E3C06F' } }
  };
  var DEF = { skin: 'morska', font: '', size: 1, calm: false, xmas: true };
  function season() { return !!(window.QSwieta && QSwieta.on()); }
  // dawne skórki (do 2026-12-15): Nocna przechodzi do Nokturnu, pozostałe (i dawne „Jak ustawił prowadzący”) do Morskiej
  function get() { var o = {}; try { o = JSON.parse(localStorage.getItem(K) || '{}') || {}; } catch (e) {} for (var k in DEF) if (!(k in o)) o[k] = DEF[k]; if (o.skin === 'noc') o.skin = 'nokturn'; if (!SKINS[o.skin]) o.skin = 'morska'; return o; }
  // skórka faktycznie użyta (motyw świąteczny dodaje tylko ozdoby, bez własnej palety, jak w Q Maturze)
  function eff(pr) { return SKINS[pr.skin] ? pr.skin : 'morska'; }
  function set(o) { var c = get(); for (var k in o) c[k] = o[k]; try { localStorage.setItem(K, JSON.stringify(c)); } catch (e) {} return c; }
  var last = null;
  // opt.map: { klucz palety: zmienna CSS modułu }; opt.base: paleta modułu (gdy skórka = „jak ustawił prowadzący”)
  var DEFMAP = {}; ['bg', 'card', 'text', 'muted', 'accent', 'btn', 'btntext', 'border', 'bar', 'ok', 'bad', 'mid'].forEach(function (k) { DEFMAP[k] = '--' + k; });
  // krój ozdobny skórki (Stokrotki i Maki: Caveat Brush, Gatsby: Poiret One); woła go też moduł, który sam ustawia motyw
  function fonts(key) {
    var sk = SKINS[key], f = sk && (sk.fnt || (sk.deco ? 'Caveat+Brush' : ''));
    if (!f || document.getElementById('q-font-' + f)) return;
    var h = document.createElement('link'); h.id = 'q-font-' + f; h.rel = 'stylesheet';
    h.href = 'https://fonts.googleapis.com/css2?family=' + f + '&display=swap'; (document.head || document.documentElement).appendChild(h);
  }
  function apply(opt) {
    opt = opt || last || { map: DEFMAP }; last = opt;
    var pr = get(), ek = eff(pr), sk = SKINS[ek], root = document.documentElement, map = opt.map || {};
    var pal = sk.p || opt.base || null;
    if (pal) for (var k in map) if (pal[k]) root.style.setProperty(map[k], pal[k]);
    root.setAttribute('data-qskin', ek || 'mod');
    root.classList.toggle('q-calm', !!pr.calm);
    root.classList.toggle('q-read', pr.font === 'a');
    root.style.setProperty('--qsize', String(pr.size || 1));
    fonts(ek);
    if (pr.font === 'a' && !document.getElementById('q-font-a')) {
      var l = document.createElement('link'); l.id = 'q-font-a'; l.rel = 'stylesheet';
      l.href = 'https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap'; (document.head || document.documentElement).appendChild(l);
    }
    if (window.QSwieta) QSwieta.sync();
    return pr;
  }
  // Czy uczestnik wybrał własną skórkę (wtedy moduł nie nadpisuje jej paletą prowadzącego).
  function own() { return !!eff(get()); }
  var css = document.createElement('style'); css.id = 'q-profil-css';
  css.textContent = [
    'body{zoom:var(--qsize,1)}',
    'html.q-read body,html.q-read body *:not(.katex):not(.katex *){font-family:"Atkinson Hyperlegible",Arial,sans-serif!important;letter-spacing:.01em}',
    'html.q-calm *,html.q-calm *::before,html.q-calm *::after{animation:none!important;transition:none!important}',
    'html:is([data-qskin=stokrotki],[data-qskin=maki]) body{background-image:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'220\' height=\'220\'%3E%3Cfilter id=\'n\'%3E%3CfeTurbulence type=\'fractalNoise\' baseFrequency=\'.9\' numOctaves=\'3\' stitchTiles=\'stitch\'/%3E%3CfeColorMatrix values=\'0 0 0 0 .45 0 0 0 0 .38 0 0 0 0 .25 0 0 0 .07 0\'/%3E%3C/filter%3E%3Crect width=\'100%25\' height=\'100%25\' filter=\'url(%23n)\'/%3E%3C/svg%3E")!important}',
    'html:is([data-qskin=stokrotki],[data-qskin=maki]) body::after{content:"";position:fixed;right:-14px;bottom:-14px;width:110px;height:110px;background:var(--qflower) center/contain no-repeat;pointer-events:none;opacity:.9;z-index:-1}',
    'html[data-qskin=stokrotki]{--qflower:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'-50 -50 100 100\'%3E%3Cg fill=\'%23fff\' stroke=\'%233b4256\' stroke-width=\'1.6\' stroke-linejoin=\'round\'%3E%3Cpath d=\'M0 0C-6.7 -11.7 -5 -33.2 0.3 -39.1C6.3 -31.3 5.5 -13.7 0 0Z\' transform=\'rotate%283.4%29\'/%3E%3Cpath d=\'M0 0C-8.7 -9.2 -8.8 -26.2 -3.5 -30.8C5.4 -24.6 7.2 -10.8 0 0Z\' transform=\'rotate%2835%29\'/%3E%3Cpath d=\'M0 0C-6.7 -9.3 -5.6 -26.3 -0.6 -31C5.7 -24.8 5.6 -10.8 0 0Z\' transform=\'rotate%2863.9%29\'/%3E%3Cpath d=\'M0 0C-7.4 -9.5 -5.2 -27 1 -31.7C7.4 -25.4 6.1 -11.1 0 0Z\' transform=\'rotate%2898.7%29\'/%3E%3Cpath d=\'M0 0C-8.1 -11.4 -3.8 -32.4 4.4 -38.1C10.6 -30.5 6.7 -13.3 0 0Z\' transform=\'rotate%28128.5%29\'/%3E%3Cpath d=\'M0 0C-7.7 -12.6 -8.1 -35.7 -3.7 -42C4.4 -33.6 6.3 -14.7 0 0Z\' transform=\'rotate%28140%29\'/%3E%3Cpath d=\'M0 0C-10.1 -10.3 -9.4 -29.2 -2.7 -34.3C7.3 -27.5 8.3 -12 0 0Z\' transform=\'rotate%28169%29\'/%3E%3Cpath d=\'M0 0C-8 -11.7 -6 -33.1 0.5 -38.9C7.7 -31.2 6.6 -13.6 0 0Z\' transform=\'rotate%28205%29\'/%3E%3Cpath d=\'M0 0C-7.3 -9.3 -4.9 -26.2 1.4 -30.8C7.6 -24.7 6 -10.8 0 0Z\' transform=\'rotate%28223.4%29\'/%3E%3Cpath d=\'M0 0C-9 -10.3 -7.3 -29.2 -0.4 -34.4C8 -27.5 7.5 -12 0 0Z\' transform=\'rotate%28257.6%29\'/%3E%3Cpath d=\'M0 0C-9.5 -12.3 -8.9 -35 -2.6 -41.1C6.9 -32.9 7.9 -14.4 0 0Z\' transform=\'rotate%28283%29\'/%3E%3Cpath d=\'M0 0C-10.4 -11.2 -6.9 -31.7 2.1 -37.4C11 -29.9 8.6 -13.1 0 0Z\' transform=\'rotate%28315.7%29\'/%3E%3Cpath d=\'M0 0C-6.9 -13.1 -5.9 -37.2 -0.9 -43.7C5.6 -35 5.7 -15.3 0 0Z\' transform=\'rotate%28338.2%29\'/%3E%3C/g%3E%3Cpath d=\'M11.2 2.5Q10.2 6.3 6.5 7.4Q2.8 8.5 -0.9 8.5Q-4.7 8.5 -6.8 5.3Q-8.8 2.2 -8.8 -1.4Q-8.7 -4.9 -6.4 -7.6Q-4.1 -10.2 -0.4 -11.9Q3.2 -13.5 6.1 -10.8Q9 -8.1 10.6 -4.7Q12.2 -1.4 11.2 2.5Z\' fill=\'%23f1c232\' stroke=\'%23c98f0c\' stroke-width=\'1.6\'/%3E%3Cg fill=\'%23c98f0c\'%3E%3Ccircle cx=\'0.9\' cy=\'-6.9\' r=\'1.4\'/%3E%3Ccircle cx=\'4.2\' cy=\'-0.5\' r=\'1.5\'/%3E%3Ccircle cx=\'-1.2\' cy=\'1\' r=\'1.3\'/%3E%3Ccircle cx=\'2\' cy=\'-1.9\' r=\'1.5\'/%3E%3Ccircle cx=\'6.4\' cy=\'-1.7\' r=\'1.4\'/%3E%3Ccircle cx=\'-4.2\' cy=\'1\' r=\'1.4\'/%3E%3Ccircle cx=\'6.9\' cy=\'2.5\' r=\'1.1\'/%3E%3C/g%3E%3C/svg%3E")}\', \'html[data-qskin=maki]{--qflower:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'-50 -50 100 100\'%3E%3Cg stroke=\'%238f2a1a\' stroke-width=\'1.6\' stroke-linejoin=\'round\'%3E%3Cg transform=\'rotate%2824%29\'%3E%3Cpath d=\'M0 0L-15 -13.2Q-27.4 -24 -25.3 -28.8Q-23.3 -33.5 -18.6 -34.9Q-13.9 -36.4 -9.4 -38Q-4.8 -39.7 0 -40Q4.9 -40.2 9 -37.4Q13.2 -34.6 17.4 -32.9Q21.7 -31.2 24.7 -27.8Q27.7 -24.3 15.2 -13.4Z\' fill=\'%23d9432c\' stroke=\'%23b33520\' stroke-width=\'.8\'/%3E%3Cpath d=\'M-21.9 -19.2Q-27.4 -24 -25.3 -28.8Q-23.3 -33.5 -18.6 -34.9Q-13.9 -36.4 -9.4 -38Q-4.8 -39.7 0 -40Q4.9 -40.2 9 -37.4Q13.2 -34.6 17.4 -32.9Q21.7 -31.2 24.7 -27.8Q27.7 -24.3 22.2 -19.5\' fill=\'none\'/%3E%3C/g%3E%3Cg transform=\'rotate%28116.2%29\'%3E%3Cpath d=\'M0 0L-11.8 -12Q-21.4 -21.8 -19.4 -25Q-17.4 -28.2 -14.1 -29.6Q-10.7 -31 -7.4 -34.4Q-4.2 -37.7 -0 -37.3Q4.1 -37 7.4 -33.8Q10.6 -30.7 15.1 -31.3Q19.7 -31.8 22.3 -28.7Q25 -25.5 13.8 -14Z\' fill=\'%23d9432c\' stroke=\'%23b33520\' stroke-width=\'.8\'/%3E%3Cpath d=\'M-17.1 -17.5Q-21.4 -21.8 -19.4 -25Q-17.4 -28.2 -14.1 -29.6Q-10.7 -31 -7.4 -34.4Q-4.2 -37.7 -0 -37.3Q4.1 -37 7.4 -33.8Q10.6 -30.7 15.1 -31.3Q19.7 -31.8 22.3 -28.7Q25 -25.5 20 -20.4\' fill=\'none\'/%3E%3C/g%3E%3Cg transform=\'rotate%28202.4%29\'%3E%3Cpath d=\'M0 0L-16.2 -13.5Q-29.5 -24.6 -25.6 -27.4Q-21.8 -30.2 -17.8 -32.5Q-13.7 -34.9 -9.5 -38.4Q-5.3 -41.8 -0.2 -40Q4.8 -38.3 9.5 -37.2Q14.2 -36.1 18.2 -33.4Q22.1 -30.7 24.3 -26.4Q26.4 -22.1 14.5 -12.1Z\' fill=\'%23d9432c\' stroke=\'%23b33520\' stroke-width=\'.8\'/%3E%3Cpath d=\'M-23.6 -19.7Q-29.5 -24.6 -25.6 -27.4Q-21.8 -30.2 -17.8 -32.5Q-13.7 -34.9 -9.5 -38.4Q-5.3 -41.8 -0.2 -40Q4.8 -38.3 9.5 -37.2Q14.2 -36.1 18.2 -33.4Q22.1 -30.7 24.3 -26.4Q26.4 -22.1 21.1 -17.7\' fill=\'none\'/%3E%3C/g%3E%3Cg transform=\'rotate%28300%29\'%3E%3Cpath d=\'M0 0L-12 -12.8Q-21.7 -23.3 -20 -27Q-18.2 -30.6 -14.5 -31.7Q-10.9 -32.8 -7.4 -34.2Q-3.8 -35.6 -0 -35.2Q3.7 -34.7 7.5 -34.2Q11.2 -33.6 14.1 -31.1Q17 -28.6 19 -25.6Q21.1 -22.6 11.6 -12.5Z\' fill=\'%23d9432c\' stroke=\'%23b33520\' stroke-width=\'.8\'/%3E%3Cpath d=\'M-17.4 -18.7Q-21.7 -23.3 -20 -27Q-18.2 -30.6 -14.5 -31.7Q-10.9 -32.8 -7.4 -34.2Q-3.8 -35.6 -0 -35.2Q3.7 -34.7 7.5 -34.2Q11.2 -33.6 14.1 -31.1Q17 -28.6 19 -25.6Q21.1 -22.6 16.9 -18.1\' fill=\'none\'/%3E%3C/g%3E%3C/g%3E%3Cg fill=\'%23ef6a4c\' opacity=\'.75\'%3E%3Cpath d=\'M0 0L-9 -11.9Q-16.4 -21.6 -14.3 -22.9Q-12.2 -24.3 -9.6 -24.5Q-7.1 -24.7 -4.7 -25Q-2.4 -25.4 0 -25.5Q2.4 -25.7 4.5 -24.6Q6.7 -23.4 9.5 -24Q12.3 -24.6 13.7 -22.2Q15 -19.8 8.3 -10.9Z\' transform=\'rotate%2873.5%29\'/%3E%3Cpath d=\'M0 0L-8.2 -10.7Q-14.9 -19.5 -13 -20.8Q-11.1 -22.2 -8.5 -21.3Q-5.9 -20.5 -4 -21.4Q-2.1 -22.4 0.2 -24.1Q2.4 -25.8 4.4 -24.2Q6.5 -22.6 8.9 -22.7Q11.4 -22.7 12.4 -20.1Q13.3 -17.5 7.3 -9.6Z\' transform=\'rotate%28165.3%29\'/%3E%3Cpath d=\'M0 0L-8.3 -10.9Q-15.1 -19.9 -12.7 -20.3Q-10.4 -20.8 -8.3 -21.3Q-6.3 -21.9 -4.3 -23Q-2.3 -24.2 0.1 -25.7Q2.5 -27.3 4.9 -26.2Q7.2 -25.1 8.6 -22.6Q10.1 -20.1 11.8 -19Q13.6 -17.9 7.5 -9.8Z\' transform=\'rotate%28256.1%29\'/%3E%3C/g%3E%3Cg stroke=\'%232b2622\' stroke-width=\'1.3\' stroke-linecap=\'round\'%3E%3Cline x1=\'-1.8\' y1=\'1.2\' x2=\'4.5\' y2=\'14\'/%3E%3Cline x1=\'-1.8\' y1=\'1.2\' x2=\'-13.8\' y2=\'5.3\'/%3E%3Cline x1=\'-1.8\' y1=\'1.2\' x2=\'-3.2\' y2=\'-11.3\'/%3E%3Cline x1=\'-1.8\' y1=\'1.2\' x2=\'-9.5\' y2=\'-8.6\'/%3E%3Cline x1=\'-1.8\' y1=\'1.2\' x2=\'-13\' y2=\'7.3\'/%3E%3Cline x1=\'-1.8\' y1=\'1.2\' x2=\'-3.7\' y2=\'17\'/%3E%3Cline x1=\'-1.8\' y1=\'1.2\' x2=\'2.6\' y2=\'-11.3\'/%3E%3Cline x1=\'-1.8\' y1=\'1.2\' x2=\'7.8\' y2=\'-7.3\'/%3E%3Cline x1=\'-1.8\' y1=\'1.2\' x2=\'-13.9\' y2=\'10.7\'/%3E%3Cline x1=\'-1.8\' y1=\'1.2\' x2=\'-9.6\' y2=\'-8.4\'/%3E%3Cline x1=\'-1.8\' y1=\'1.2\' x2=\'11.1\' y2=\'0.3\'/%3E%3C/g%3E%3Cpath d=\'M5 4.8Q4.1 8.5 0.3 8.7Q-3.5 9 -6.2 6.8Q-8.9 4.6 -8.5 1.3Q-8.2 -1.9 -5.8 -3.9Q-3.4 -5.9 0.2 -5.8Q3.7 -5.7 4.8 -2.2Q6 1.2 5 4.8Z\' fill=\'%232b2622\'/%3E%3C/svg%3E")}',
    'html:is([data-qskin=stokrotki],[data-qskin=maki]):not(.q-read) :is(h1,h2,.big){font-family:"Caveat Brush","Comic Sans MS",cursive!important;font-weight:400!important;letter-spacing:.01em;color:var(--accent)}',
    'html:is([data-qskin=stokrotki],[data-qskin=maki]):not(.q-read) h1{font-size:clamp(34px,8vw,48px)}',
    'html:is([data-qskin=stokrotki],[data-qskin=maki]) :is(.msg,.card,.tile,.facts>div,.cards>div,.qn-pane){border:0!important;border-radius:14px!important;box-shadow:0 0 0 4px #fff,0 6px 16px rgba(80,60,20,.15)!important}',
    'html:is([data-qskin=stokrotki],[data-qskin=maki]):not(.q-calm) :is(.tile,.msg):nth-of-type(odd){transform:rotate(-.4deg)}',
    'html:is([data-qskin=stokrotki],[data-qskin=maki]):not(.q-calm) :is(.tile,.msg):nth-of-type(even){transform:rotate(.35deg)}',
    'html:is([data-qskin=stokrotki],[data-qskin=maki]) :is(.btn,.qn-sub button){border-radius:999px!important}',
    'html:is([data-qskin=stokrotki],[data-qskin=maki]) :is(.opt,.in){border-radius:14px}',
    'html:is([data-qskin=stokrotki],[data-qskin=maki]) :is(.qn-fab,.qn-bar){background:#fffdf8}',
    '@media print{html:is([data-qskin=stokrotki],[data-qskin=maki]) body::after{display:none}}',
    // Misa i Alhambra jak w Q Maturze: zaokrąglone karty bez ramki, okrągłe przyciski, szeryfowe nagłówki
    'html:is([data-qskin=misa],[data-qskin=alhambra]) :is(.card,.msg,.tile,.qn-pane){border-color:transparent!important;border-radius:20px!important;box-shadow:0 4px 18px rgba(80,55,25,.09)}',
    'html:is([data-qskin=misa],[data-qskin=alhambra]) :is(.btn,.qn-sub button){border-radius:999px!important}',
    'html:is([data-qskin=misa],[data-qskin=alhambra]):not(.q-read) :is(h1,h2){font-family:"Iowan Old Style","Palatino Linotype",Palatino,"Book Antiqua",Georgia,serif!important;font-weight:700;letter-spacing:.005em}',
    'html[data-qskin=misa] body{accent-color:#8c3b33}',
    // Alhambra: gwiazda ośmioramienna w kratce 56 px (ten sam ornament co w tle Q Matury)
    'html[data-qskin=alhambra] body{accent-color:#2e6b65;background-image:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'56\' height=\'56\'%3E%3Cpath d=\'M56 28L47.8 36.2L47.8 47.8L36.2 47.8L28 56L19.8 47.8L8.2 47.8L8.2 36.2L0 28L8.2 19.8L8.2 8.2L19.8 8.2L28 0L36.2 8.2L47.8 8.2L47.8 19.8Z\' fill=\'%23ebe2d1\' fill-opacity=\'.55\'/%3E%3C/svg%3E");background-size:56px 56px}',
    // Nokturn: ciemna skórka, przeglądarka dobiera ciemne pola formularzy i paski przewijania
    'html[data-qskin=nokturn]{color-scheme:dark}',
    'html[data-qskin=nokturn] body{accent-color:#8ab8e6}',
    // Gatsby: wachlarze art déco w tle, podwójna złota linia na kartach, nagłówki Poiret One, przyciski ze złota
    'html[data-qskin=gatsby]{color-scheme:dark}',
    'html[data-qskin=gatsby] body{accent-color:#d4af37;background-image:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'64\' height=\'64\'%3E%3Cg fill=\'%230d0d0f\' stroke=\'%23d4af37\' stroke-opacity=\'.16\' stroke-width=\'1\'%3E%3Cpath d=\'M-32 64a32 32 0 0 1 64 0zM32 64a32 32 0 0 1 64 0z\'/%3E%3Cpath d=\'M-24 64a24 24 0 0 1 48 0M-16 64a16 16 0 0 1 32 0M40 64a24 24 0 0 1 48 0M48 64a16 16 0 0 1 32 0M0 64V32M0 64L22.6 41.4M0 64L32 64M64 64V32M64 64L41.4 41.4\' fill=\'none\'/%3E%3Cpath d=\'M0 32a32 32 0 0 1 64 0z\'/%3E%3Cpath d=\'M8 32a24 24 0 0 1 48 0M16 32a16 16 0 0 1 32 0M32 32V0M32 32L9.4 9.4M32 32L54.6 9.4\' fill=\'none\'/%3E%3C/g%3E%3C/svg%3E");background-size:64px 64px;background-attachment:fixed}',
    'html[data-qskin=gatsby] :is(.card,.msg,.tile,.qn-pane){border:1px solid rgba(212,175,55,.55)!important;border-radius:3px!important;box-shadow:inset 0 0 0 4px var(--card),inset 0 0 0 5px rgba(212,175,55,.28),0 10px 28px rgba(0,0,0,.45)!important}',
    'html[data-qskin=gatsby]:not(.q-read) :is(h1,.big){font-family:"Poiret One","Futura","Century Gothic",sans-serif!important;font-weight:400!important;letter-spacing:.06em;color:var(--accent)}',
    'html[data-qskin=gatsby]:not(.q-read) h2{text-transform:uppercase;letter-spacing:.16em;font-size:.95em;color:var(--accent)}',
    'html[data-qskin=gatsby] :is(.btn,.qn-sub button):not(.ghost):not(.danger){background:linear-gradient(180deg,#ecd07a,#c49a2c)!important;color:#111!important;border-color:#8a6d1f!important}',
    'html[data-qskin=gatsby] .btn{border-radius:3px!important;text-transform:uppercase;letter-spacing:.1em;font-size:.92em}',
    'html[data-qskin=gatsby] .btn.ghost{border-color:rgba(212,175,55,.6)!important;color:var(--accent)!important}'
  ].join('\n');
  (document.head || document.documentElement).appendChild(css);
  window.addEventListener('storage', function (e) { if (e.key === K) apply(); });   // zmiana w innej karcie
  // Od razu przy wczytaniu (przed paletą modułu i w ekranach bez niej, np. panel prowadzącego);
  // moduł po ustawieniu swojej palety woła QProfil.apply() ponownie, żeby skórka uczestnika miała pierwszeństwo.
  window.QProfil = { get: get, set: set, apply: apply, own: own, fonts: fonts, eff: function () { return eff(get()); }, season: season, SKINS: SKINS, url: function (back) { return ROOT + 'profil/' + (back ? '?wroc=' + encodeURIComponent(back) : ''); } };
  apply();
})();
