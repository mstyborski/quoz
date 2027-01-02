// Gra dla bliskich: jeden ekran telefonu dla prowadzącego i graczy oraz ekran sali (&ekran=1).
// Stan, czas i punkty pochodzą z serwera (supabase/functions/qgra); strona tylko je rysuje. Opis: podrecznik/rozdzialy/gra.md.
(() => {
'use strict';
const API = (window.QUOZ_API || {}).gra, $ = (q) => document.querySelector(q), ek = $('#ek'), H = document.documentElement;
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const spoj = (s) => esc(s).replace(/(^|[\s(„])([aiouwzAIOUWZ]) /g, '$1$2\u00a0'), tys = (n) => String(n).replace(/\B(?=(\d{3})+$)/g, '\u00a0');
const odm = (n, a, b, c) => n === 1 ? a : n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 12 || n % 100 > 14) ? b : c, osob = (n) => `${n} ${odm(n, 'osoba', 'osoby', 'osób')}`;
const pam = { get: (k) => { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } }, set: (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* tryb prywatny: gra działa do zamknięcia strony */ } }, del: (k) => { try { localStorage.removeItem(k); } catch { /* jw. */ } } };
const U = new URLSearchParams(location.search), SALA = U.has('ekran');
let KOD = (U.get('g') || '').toUpperCase().replace(/[^A-Z0-9]/g, ''), ja = KOD && pam.get('qg_' + KOD), S = null, off = 0, rtt = 1e9, wid = '', blad = '', zajete = 0, okno = '', wybor = null, styl = /^[asz]$/.test(pam.get('qg_styl')) ? pam.get('qg_styl') : 's', brak = '', nrS = 0;
const teraz = () => Date.now() + off, L = 'ABCD', adres = (x = '') => location.origin + location.pathname.replace(/index\.html$/, '') + x, link = () => adres('?g=' + KOD);
const d0 = new Date().getHours(); let pora = ''; try { pora = sessionStorage.quoz_pora || ''; } catch { /* bez pamięci karty */ } if (pora ? pora === 'dzien' : d0 >= 7 && d0 < 19) H.classList.add('dz');
const ZB = () => S ? S.styl : styl, LOGO = `../strona/ob/logo-${H.classList.contains('dz') ? 'dzien' : 'noc'}.svg`, OBR = (z) => `../strona/ob/${z}-dziadkowie-m.${z === 'z' ? 'svg' : 'webp'}`;
const host = () => S && S.gracze.find((g) => g.g), jestem = () => S && S.ja, prowadze = () => S && S.ja && S.ja.g;

// ---------- serwer ----------
async function api(o) {
  const t = Date.now(), c = new AbortController(), z = setTimeout(() => c.abort(), 8000);
  try {
    const r = await (await fetch(API, { method: 'POST', headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify(o), signal: c.signal })).json(), d = Date.now() - t;
    if (r.teraz && (d < rtt || Math.abs(r.teraz + d / 2 - teraz()) > d)) { rtt = d; off = r.teraz + d / 2 - Date.now(); }   // zegar serwera z najkrótszego zapytania
    return r;
  } finally { clearTimeout(z); }
}
const moje = () => ja ? { ja: ja.ja, klucz: ja.klucz } : {};
function przyjmij(r) {
  if (r.obcy) { ja = null; pam.del('qg_' + KOD); if (!r.faza) { blad = r.error; return odswiez(); } }
  if (r.brak) { brak = r.error; S = null; pam.del('qg_' + KOD); if (pam.get('qg_ost') === KOD) pam.del('qg_ost'); return; }
  if (!r.faza) return;
  if (!S || S.faza !== r.faza || S.nr !== r.nr || S.czesc !== r.czesc) { wybor = null; if (S) okno = ''; }
  S = r; if (r.moja) wybor = r.moja.o;
}
let bieg = 0, zeg = 0;
async function odswiez() {   // stan co sekundę; przy pytaniu odpowiedzi innych, w przerwach zmiana ekranu
  clearTimeout(zeg); if (!KOD || brak) return rysuj();
  if (bieg) return; bieg = 1; const n = nrS;
  try { const r = await api({ type: 'stan', kod: KOD, ...moje() }); $('#lacze').hidden = true; if (n === nrS) przyjmij(r); } catch { $('#lacze').hidden = false; }
  bieg = 0; rysuj(); if (!brak && !(S && S.faza === 'kon')) zeg = setTimeout(odswiez, S && /kar|pod/.test(S.faza) ? 2000 : 1000);   // po końcu gry telefon już nie pyta
}
async function wyslij(o, po) {   // polecenie; odpowiedź jest od razu nowym stanem
  if (zajete) return; zajete = 1; blad = ''; nrS++; rysuj();
  try { const r = await api({ kod: KOD, ...moje(), ...o }); $('#lacze').hidden = true; if (!r.ok) blad = r.error; if (po && r.ok) po(r); przyjmij(r); } catch { blad = 'Nie udało się połączyć. Spróbuj ponownie.'; }
  nrS++; zajete = 0; rysuj();
}
const prow = (op, x) => wyslij({ type: 'prow', op, ...x });
function wszedl(r) { KOD = r.kod; ja = { ja: r.ja, klucz: r.klucz }; brak = ''; pam.set('qg_' + KOD, ja); pam.set('qg_ost', KOD); history.replaceState(null, '', '?g=' + KOD); clearTimeout(zeg); setTimeout(odswiez, 0); }

// ---------- części ekranów ----------
const FIG = ['<rect x="-42" y="-42" width="84" height="84" rx="17" fill="F"/>', '<circle r="46" fill="F"/>', '<path d="M0 -45L43 0L0 45L-43 0Z" fill="F" stroke="F" stroke-width="14" stroke-linejoin="round"/>', '<path d="M-25 -43H25L50 0L25 43H-25L-50 0Z" fill="F" stroke="F" stroke-width="6" stroke-linejoin="round"/>'], BA = [['#2f63ea', '#fff'], ['#9a45d6', '#fff'], ['#0f8577', '#fff'], ['#ffb02e', '#1a1405']];
const fig = (i, sam) => { const [a, b] = sam ? BA[i] : [BA[i][1], BA[i][0]]; return `<svg class="rys" viewBox="-58 -58 116 116" aria-hidden="true">${FIG[i].replace(/F"/g, a + '"')}<text y="18" font-size="50" fill="${b}" text-anchor="middle" font-family="Red Hat Display" font-weight="800">${L[i]}</text></svg>`; };
const czas = () => { const n = teraz(); return S.nr === 1 && n < S.od - 5000 ? 'odl' : n < S.od ? 'czyt' : 'odp'; };
const gora = (t) => `<div class="gora"><img src="${LOGO}" alt="QUOZ"><span>${t}</span></div>`, err = () => blad ? `<p class="err" role="alert">${esc(blad)}</p>` : '';
const wybS = () => `<div class="sty" role="group" aria-label="Styl gry">${[['a', 'Art'], ['s', 'Smart'], ['z', 'Żart']].map(([k, n]) => `<button data-a="styl" data-x="${k}" aria-pressed="${ZB() === k}"><img src="${OBR(k)}" alt="">${n}</button>`).join('')}</div>`;
const dis = () => zajete ? ' disabled' : '', gdzie = () => `Pytanie ${S.nr} z ${S.ile}`, MED = ['#ffcf33', '#cfd6de', '#e39a5c'];
// kolejność na podium: miejsce wspólne przy równych punktach
const trzy = () => S.rank.slice(0, 3), wyg = () => S.rank.filter((x) => x.m === 1).map((x) => x.i), wygT = () => { const w = wyg(); return w.length > 1 ? `Remis! Wygrywają ${w.slice(0, -1).map(esc).join(', ')} i ${esc(w.at(-1))}` : `Wygrywa ${esc(w[0])}!`; };

// ---------- telefon ----------
function telefon() {
  if (!KOD || brak) return start();
  if (!S) return gora('') + '<div class="srodek"><p>Łączę z grą…</p></div>';
  if (!jestem()) return wejscie();
  const h = prowadze(), im = esc(S.ja.i), p = S.p;
  if (S.faza === 'wej') return h ? poczekalnia() : gora(im) + `<img class="obr" src="${OBR(ZB())}" alt=""><h2>Jesteś w grze</h2><p class="op">Zostaw telefon włączony. Pytania pojawią się na nim same.</p>${zasada()}${lista()}<p class="cz">${esc(host().i)} zaraz rozpocznie grę.</p>`;
  if (S.faza === 'pyt') {
    const c = czas(), dl = p.t.length > 90 ? ' dlu' : '';
    if (c === 'odl') return gora(im) + `<p class="stz sgo">Zaczynamy za</p><div id="sta" data-tv="0"></div><p class="stz sdo">Im szybciej odpowiesz, tym więcej punktów.</p>`;
    if (c === 'czyt') return gora(gdzie()) + `<h2 class="pytl sam">${spoj(p.t)}</h2><p class="cz">Za chwilę pojawią się odpowiedzi.</p>`;
    return gora(gdzie()) + `<div class="pas" id="zeg"></div><h2 class="pytl${dl}">${spoj(p.t)}</h2><p class="co">${wybor === null ? 'Wybierz odpowiedź.' : `Odpowiedź ${L[wybor]} jest zapisana. ${czekamy()}`}</p>${err()}<div class="tos">${p.o.map((o, i) => `<button class="to o${i}${wybor === i ? ' wyb' : wybor !== null ? ' nie' : ''}" data-a="odp" data-x="${i}"${wybor !== null ? ' disabled' : ''}>${fig(i)}${spoj(o)}</button>`).join('')}</div>${h && wybor !== null ? '<button class="tx" data-a="dalej">Nie czekaj na pozostałych</button>' : ''}`;
  }
  if (S.faza === 'odp') {
    const m = S.moja, ost = S.nr === S.ile;
    return gora(gdzie()) + `<div class="srodek">${fig(p.d, 1)}<h2>${!m ? 'Czas minął' : m.ok ? 'Dobrze!' : 'Tym razem nie'}</h2>${m && m.ok ? `<div class="pkt">+${m.pkt}</div>` : ''}<div class="wyj"><b>${L[p.d]}. ${spoj(p.o[p.d])}</b>${p.w ? '<br>' + spoj(p.w) : ''}</div></div>${err()}${h ? `<button class="wys" data-a="dalej"${dis()}>${ost ? 'Pokaż podium' : 'Następne pytanie'}</button>${ost ? '' : okno === 'koniec' ? `<button class="wys dr" data-a="koncz"${dis()}>Tak, kończymy po tym pytaniu</button>` : '<button class="tx" data-a="okno" data-x="koniec">Zakończ wcześniej</button>'}` : `<p class="cz">${esc(host().i)} zaraz przejdzie dalej.</p>`}`;
  }
  const moj = S.rank.find((x) => x.id === S.ja.id);
  if (S.faza === 'pod') return gora(im) + `<img class="obr" style="height:clamp(110px,18dvh,150px)" src="${ZB() === 'a' ? 'ob/pod-art-m.webp' : ZB() === 's' ? `ob/pod-smart${H.classList.contains('dz') ? '-d' : ''}-m.webp` : '../strona/ob/z-quiz2.webp'}" alt=""><h2 class="po" style="--d:3.2s">${wygT()}</h2><ol class="pdt">${trzy().map((x, i) => `<li style="--d:${[2.6, 1.5, .4][i]}s;--m:${MED[Math.min(2, x.m - 1)]}"><u>${x.m}</u><span>${esc(x.i)}</span><i>${tys(x.p)} pkt</i></li>`).join('')}</ol><p class="op po" style="--d:3.2s">Twoje punkty: ${tys(moj ? moj.p : 0)}</p>${err()}${h ? `<div class="dol_"><button class="wys" data-a="karty"${dis()}>Rozdaj karty</button></div>` : '<p class="cz">To jeszcze nie koniec. Zaraz dostaniesz kartę.</p>'}`;
  // karty i „Gramy dalej?”
  const kon = S.faza === 'kon';
  return gora(im) + `<canvas class="kan" id="karta" width="1080" height="1920" role="img" aria-label="${karta() ? esc(`Karta po grze: ${KARTA.TYT[karta().id].tyt}. ${karta().fakt}`) : 'Karta po grze'}"></canvas>${err()}${kon ? `<button class="wys" data-a="pokaz">Pokaż kartę innym</button><a class="wys dr" href="${adres('?z=po-grze')}">Zaproś bliskich do własnej gry</a><p class="cz" style="padding-top:12px">Dziękujemy za wspólną grę.</p>`
    : h ? S.zostalo ? `<h2 style="text-align:center;margin-top:12px">Gramy dalej?</h2><button class="wys" style="margin-top:12px" data-a="jeszcze"${dis()}>Tak, jeszcze ${S.zostalo} ${odm(S.zostalo, 'pytanie', 'pytania', 'pytań')}</button><div class="dwa"><button class="wys dr" data-a="pokaz">Pokaż kartę</button><button class="wys dr" data-a="zamknij"${dis()}>Kończymy</button></div>` : `<p class="cz">To były już wszystkie pytania z tego quizu.</p><div class="dwa"><button class="wys" data-a="pokaz">Pokaż kartę</button><button class="wys dr" data-a="zamknij"${dis()}>Kończymy</button></div>`
    : `<button class="wys" data-a="pokaz">Pokaż kartę innym</button><p class="cz" style="padding-top:12px">Gramy dalej? ${esc(host().i)} zaraz zdecyduje.</p>`}`;
}
const czekamy = () => { const c = S.gracze.filter((g) => !g.nie && g.id !== S.ja.id && !S.jest.includes(g.id)); return !c.length ? '' : c.length > 3 ? `Czekamy na ${osob(c.length).replace('osoba', 'osobę')}.` : `Czekamy na: ${c.map((x) => esc(x.i)).join(', ')}.`; };
const zasada = () => Sta.zasada(), lista = () => `<ul class="gr" aria-label="Gracze">${S.gracze.map((g) => `<li class="${g.nie ? 'nie' : ''}">${esc(g.i)}</li>`).join('')}</ul>`;
function start() {
  const o = pam.get('qg_ost');
  if (okno === 'kod') return gora('') + `<h1>Mam kod gry</h1><p class="op">Kod widać na telefonie osoby, która zaprasza, i na dużym ekranie.</p><label>Kod<input class="kod" id="kod" maxlength="6" autocomplete="off" autocapitalize="characters" spellcheck="false"></label>${err()}<button class="wys" data-a="kodG">Dołączam</button><button class="wys dr" data-a="kodE">To jest duży ekran</button><button class="tx" data-a="okno" data-x="">Wróć</button>`;
  return gora('') + `<img class="obr" src="${OBR(styl)}" alt=""><h1>Dziadkowie kontra wnuki</h1><p class="op">${brak ? esc(brak) : 'Quiz dla całej rodziny na około 20 minut. Zapraszasz linkiem, a każdy gra na swoim telefonie.'}</p>${o && !brak ? `<a class="wys dr" href="?g=${esc(o)}">Wróć do ostatniej gry</a>` : ''}<label>Twoje imię<input id="imie" maxlength="14" autocomplete="given-name" enterkeyhint="go"></label><label>Styl gry</label>${wybS()}${err()}<button class="wys" data-a="nowa"${dis()}>Zaproś do gry</button><button class="tx" data-a="okno" data-x="kod">Mam kod gry</button><p class="male">Bez konta i bez opłat. Gra razem z imionami wygasa po dobie.</p><p class="male">© 2026–2027 QUOZ · MSt</p>`;
}
function wejscie() {
  if (S.faza === 'kon') return gora('') + `<div class="srodek"><h2>Ta gra już się skończyła</h2></div><a class="wys" href="${adres('?z=po-grze')}">Zaproś bliskich do własnej gry</a>`;
  return gora('') + `<img class="obr" src="${OBR(ZB())}" alt=""><h1>${esc(host().i)} zaprasza do gry</h1><p class="op">Quiz „${esc(S.tytul)}”. Niczego nie instalujesz.${S.faza === 'wej' ? '' : ' Gra już trwa, ale możesz jeszcze dołączyć.'}</p><label>Twoje imię<input id="imie" maxlength="14" autocomplete="given-name" enterkeyhint="go"></label>${err()}<button class="wys" data-a="wejdz"${dis()}>Wchodzę</button>${lista()}`;
}
function poczekalnia() {
  const n = S.gracze.length;
  if (okno === 'ekran') return gora('') + `<h2>Duży ekran</h2><p class="op">Telewizor, komputer albo tablet pokaże pytania wszystkim naraz. Można też grać tylko na telefonach.</p><div class="wyj" style="margin-top:16px">Otwórz na nim stronę<br><b>${esc(adres().replace(/^https?:\/\//, ''))}</b><br>wybierz „Mam kod gry”, wpisz <b>${KOD}</b> i dotknij „To jest duży ekran”.</div><p class="male">Jeśli telefon umie przesłać obraz na telewizor, otwórz duży ekran tutaj i włącz przesyłanie w ustawieniach telefonu.</p><a class="wys dr" target="_blank" rel="noopener" href="?g=${KOD}&ekran=1">Otwórz duży ekran na tym urządzeniu</a><div class="dol_"><button class="wys" data-a="okno" data-x="">Wróć</button></div>`;
  const u = okno.startsWith('u') && S.gracze.find((g) => 'u' + g.id === okno);
  if (u) return gora('') + `<div class="srodek"><h2>Usunąć z gry: ${esc(u.i)}?</h2><p>Ta osoba może potem dołączyć jeszcze raz.</p></div>${err()}<button class="wys" data-a="usun" data-x="${u.id}"${dis()}>Usuń</button><button class="wys dr" data-a="okno" data-x="">Zostaw</button>`;
  return gora(`Kod ${KOD}`) + `<h2>Zaproś graczy</h2><button class="wys" style="margin-top:14px" data-a="link">${okno === 'skop' ? 'Link jest skopiowany' : 'Wyślij link na grupę'}</button><p class="kodt">albo pokaż kod osobom obok</p><div class="qr" data-qr="${esc(link())}"></div>${wybS()}<ul class="gr" aria-label="Gracze">${S.gracze.map((g) => g.g ? `<li>${esc(g.i)}</li>` : `<li class="${g.nie ? 'nie' : ''}"><button data-a="okno" data-x="u${g.id}" aria-label="${esc(g.i)}, usuń z gry">${esc(g.i)}</button></li>`).join('')}</ul><button class="tx" data-a="okno" data-x="ekran">Duży ekran dla wszystkich</button>${err()}<div class="dol_"><button class="wys" style="margin-top:6px" data-a="start"${dis()}>${n > 1 ? `Zaczynamy, ${odm(n, '', 'są', 'jest')} ${osob(n)}` : 'Zaczynam bez innych'}</button></div>`;
}

// ---------- ekran sali ----------
const SR = [960, 440, 1480];
function sala() {
  const z = `<img class="znak" src="${LOGO}" alt="QUOZ">`;
  if (!S || brak) return `<div class="scena">${z}<div class="dol" style="top:380px"><h2>${brak ? 'Nie ma takiej gry' : 'Łączę z grą…'}</h2><p style="margin-top:20px">${esc(brak)}</p></div></div>`;
  const s = (t, zb = ZB()) => `<div class="scena" data-zb="${zb}">${t}</div>`, p = S.p;
  if (S.faza === 'wej') return s(z + `<img class="obok" src="${OBR(ZB())}" alt=""><div class="dol"><h2>Dołącz do gry</h2><div class="kod_"><div class="qr" data-qr="${esc(link())}"></div><div><p>Zeskanuj kod aparatem w telefonie i wpisz imię.</p><div class="k">${KOD}</div></div></div></div><div class="gracze">${S.gracze.map((g) => `<span>${esc(g.i)}</span>`).join('')}</div>`);
  if (S.faza === 'pyt') {
    const c = czas(), od = S.gracze.filter((g) => !g.nie || S.jest.includes(g.id)).length;
    if (c === 'odl') return s(`<div id="sta" data-tv="1"></div>${z}<div class="stz">Zaczynamy za</div><div class="stz sdo">Im szybciej odpowiesz, tym więcej punktów.</div>`);
    if (c === 'czyt') return s(z + `<div class="gdzie lewo">${gdzie()}</div><div class="pyt sam"><h3>${spoj(p.t)}</h3></div>`);
    return s(z + `<div class="gdzie lewo">${gdzie()}</div><div class="gdzie">Odpowiedzi: ${S.jest.length} z ${od}</div><div class="pyt${p.t.length > 80 ? ' dl' : ''}"><h3>${spoj(p.t)}</h3></div><div id="zeg"></div>${odps(0)}`);
  }
  if (S.faza === 'odp') return s(z + `<div class="gdzie lewo">${gdzie()}</div><div class="pyt odk dl"><h3>${spoj(p.t)}</h3>${p.w ? `<p>${spoj(p.w)}</p>` : ''}</div>${S.nr < S.ile && S.rank[0].p ? `<ul class="prw"><small>Prowadzą</small>${trzy().filter((x) => x.p).map((x) => `<li><span>${esc(x.i)}</span><b>${tys(x.p)}</b></li>`).join('')}</ul>` : ''}${odps(1)}`);
  if (S.faza === 'pod') {
    const D = [2.6, 1.5, .4], T = trzy();
    if (ZB() === 'a') return s(`<div class="gal">${T.map((g, j) => `<div class="gl${j + 1} po" style="--d:${D[j]}s"><div><img src="ob/pod-art-${j + 1}.webp" alt=""><p><u>${g.m}</u><b>${esc(g.i)}</b><i>${tys(g.p)} pkt</i></p></div></div>`).join('')}</div>` + z);
    if (ZB() === 's') return s('<div class="bry"></div>' + T.map((g, j) => `<div class="pod po" style="--d:${D[j]}s;left:${SR[j]}px;top:${[172, 322, 397][j]}px"><span><b>${g.m}. ${esc(g.i)}</b><i>${tys(g.p)} pkt</i></span></div>`).join('') + z);
    return s(`<div style="position:absolute;inset:0;background:#c43a1d repeating-conic-gradient(from 0deg at 50% 62%,#ffb02e22 0 9deg,#0000 9deg 18deg)"></div>` + T.map((g, j) => `<div class="cokol" style="left:${SR[j]}px;height:${[560, 430, 330][j]}px;background:${BA[j][0]};color:#fff">${g.m}</div><div class="pod po" style="--d:${D[j]}s;left:${SR[j]}px;bottom:${[578, 448, 348][j]}px"><span><b>${esc(g.i)}</b><i>${tys(g.p)} pkt</i></span></div>`).join('') + z);
  }
  return s(z + `<div class="ktn"><h2>${S.faza === 'kon' ? 'Dziękujemy za wspólną grę' : 'Karty całej ekipy'}</h2><p>${S.faza === 'kon' ? 'Karty zostają na telefonach.' : 'Każdy ma swoją kartę na telefonie.'}</p></div><div class="kts" id="kts"></div>`);
}
const odps = (od) => `<div class="odps">${S.p.o.map((o, i) => `<div class="od o${i}${o.length > 26 ? ' dl' : ''}${od ? i === S.p.d ? ' dobra' : ' cien' : ''}">${fig(i)}<span>${spoj(o)}</span>${od ? `<span class="ile">${osob(S.licz[i])}</span>` : ''}</div>`).join('')}</div>`;

// ---------- rysowanie ----------
function rysuj() {
  const t = SALA && KOD ? sala() + (S && S.faza === 'wej' ? '<button class="zam" data-a="pelny">Cały ekran</button>' : '') : `<div class="tel" data-zb="${ZB()}">${telefon()}</div>`;
  if (t !== wid) {
    const akt = document.activeElement, kl = akt && akt.dataset ? akt.dataset.a + '|' + (akt.dataset.x || '') : '', wart = [...ek.querySelectorAll('input')].map((i) => [i.id, i.value, i === akt]);
    wid = t; ek.innerHTML = t;
    for (const [id, v, f] of wart) { const i = document.getElementById(id); if (i) { i.value = v; if (f) i.focus(); } }
    if (kl && kl !== 'undefined|') [...ek.querySelectorAll('[data-a]')].find((b) => b.dataset.a + '|' + (b.dataset.x || '') === kl)?.focus({ preventScroll: true });
    ek.querySelectorAll('[data-qr]').forEach((e) => new QRCode(e, { text: e.dataset.qr, width: 400, height: 400, correctLevel: QRCode.CorrectLevel.M }));
    if ($('#kts')) kartySali(); skala();
  }
  H.dataset.styl = ZB();
}
function skala() { const s = $('.scena'); if (s) s.style.transform = `scale(${Math.min(innerWidth / 1920, innerHeight / 1080)})`; }
addEventListener('resize', skala);
// zegar, odliczanie i karta ruszają się w każdej klatce; treść ekranu zmienia się tylko wtedy, gdy jest inna
let fk = '';
function klatka(t) {
  if (S && S.faza === 'pyt') {
    const c = czas(); if (c !== fk) { fk = c; rysuj(); }
    const z = $('#zeg'); if (z) { const tv = SALA; if (z.dataset.z !== ZB()) { z.dataset.z = ZB(); z.innerHTML = Zeg.html(ZB(), tv); } Zeg.rusz(z, Math.max(0, Math.min(20, (S.do - teraz()) / 1000)), t, H.classList.contains('dz')); }
    const a = $('#sta'); if (a) { if (!a.firstChild) a.innerHTML = Sta.svg(ZB(), a.dataset.tv === '1', 2); Sta.rusz(a.firstChild, Math.min(5, (S.od - 5000 - teraz()) / 1000), 5, t, 2, 6, 'Gramy!'); }
  } else fk = '';
  const k = $('#karta'); if (k && gotK === kluczK()) { if (!k.t0) k.t0 = t; const u = (t - k.t0) / 1000, d = karta(), sp = matchMedia('(prefers-reduced-motion:reduce)').matches; KARTA.rysuj(k.getContext('2d'), sp ? 7.2 : u < 7.2 ? u : 6.3 + .9 * Math.cos((u - 7.2) * .8), u < 7.2 && !sp ? d : { ...d, stoi: 1 }); }
  requestAnimationFrame(klatka);
}
// ---------- karty ----------
let gotK = '', lad = '';
const DATA = new Date().toLocaleDateString('pl-PL', { day: 'numeric', month: 'long', year: 'numeric' }), daneK = (id) => { const k = S.karty && S.karty[id], g = S.gracze.find((x) => x.id === id); return k && g ? { ...k, imie: g.i, data: DATA } : null; }, karta = () => S && S.ja && daneK(S.ja.id);
const kluczK = () => { const k = karta(); return k ? ZB() + k.id : ''; };
function ladujK() { const k = kluczK(); if (!k || k === gotK || k === lad) return; lad = k; KARTA.wczytaj('', adres('?z=karta'), ZB(), [karta().id]).then(() => { gotK = k; lad = ''; }, () => { lad = ''; }); }
setInterval(() => { if ($('#karta')) ladujK(); }, 300);
function kartySali() {
  const zb = ZB(), L_ = S.rank.map((x) => daneK(x.id)).filter(Boolean), n = L_.length, rz = n <= 7 ? 1 : n <= 16 ? 2 : 3, kol = Math.ceil(n / rz), h = Math.min((720 - (rz - 1) * 18) / rz, (1800 - (kol - 1) * 18) / kol * 1.5, 640);
  KARTA.wczytaj('', adres('?z=karta'), zb, [...new Set(L_.map((k) => k.id))]).then(() => { const e = $('#kts'); if (!e || ZB() !== zb) return; e.innerHTML = ''; L_.forEach((d, i) => { const c = document.createElement('canvas'); c.height = Math.round(h); c.width = Math.round(h / 1.5); c.style.setProperty('--d', i * .25 + 's'); c.setAttribute('role', 'img'); c.setAttribute('aria-label', d.imie + ': ' + KARTA.TYT[d.id].tyt); const x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(KARTA.miniatura(d), 0, 0, c.width, c.height); e.append(c); }); }, () => setTimeout(() => { if ($('#kts')) kartySali(); }, 3000));
}
async function pokaz() {
  const d = karta(); if (!d || gotK !== kluczK()) return;
  const c = document.createElement('canvas'); c.width = 1080; c.height = 1920; KARTA.rysuj(c.getContext('2d'), KARTA.CZAS - .3, { ...d, stoi: 1 });
  const b = await new Promise((ok) => c.toBlob(ok, 'image/png')), f = new File([b], 'karta-quoz.png', { type: 'image/png' });
  if (navigator.canShare && navigator.canShare({ files: [f] })) { try { await navigator.share({ files: [f] }); return; } catch (e) { if (e.name === 'AbortError') return; } }
  const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = f.name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
}

// ---------- działania ----------
const im = () => $('#imie').value.trim(), A = {
  styl: (x) => { pam.set('qg_styl', x); styl = x; if (S) prow('styl', { styl: x }); else rysuj(); },
  okno: (x) => { okno = x; blad = ''; rysuj(); window.scrollTo(0, 0); },
  nowa: () => { if (!im()) { blad = 'Wpisz swoje imię.'; rysuj(); return $('#imie').focus(); } brak = ''; wyslij({ type: 'nowa', imie: im(), styl, z: window.QZrodla ? QZrodla.z : '' }, wszedl); },
  wejdz: () => { if (!im()) { blad = 'Wpisz swoje imię.'; rysuj(); return $('#imie').focus(); } wyslij({ type: 'wejdz', imie: im() }, wszedl); },
  kodG: () => kod(''), kodE: () => kod('&ekran=1'),
  link: async () => { const t = { title: 'Gramy?', text: `Gramy? Quiz „${S.tytul}”. Dotknij, wpisz imię i grasz.`, url: link() }; if (navigator.share) { try { await navigator.share(t); return; } catch (e) { if (e.name === 'AbortError') return; } } try { await navigator.clipboard.writeText(t.text + ' ' + t.url); okno = 'skop'; } catch { blad = 'Nie udało się skopiować linku. Pokaż kod QR.'; } rysuj(); },
  start: () => prow('start'), dalej: () => prow('dalej', { nr: S.nr }), koncz: () => prow('koncz'), karty: () => prow('karty'), jeszcze: () => prow('jeszcze'), zamknij: () => prow('zamknij'),
  usun: (x) => { okno = ''; prow('usun', { id: +x }); }, pokaz,
  odp: (x) => { if (wybor !== null) return; wybor = +x; const w = wybor; wyslij({ type: 'odp', czesc: S.czesc, nr: S.nr, o: w }).then(() => { if (S && S.faza === 'pyt' && !S.moja && wybor === w) { wybor = null; rysuj(); } }); },
  pelny: () => { H.requestFullscreen?.().catch(() => {}); ekranOn(); },
};
function kod(x) { const k = $('#kod').value.trim().toUpperCase().replace(/[^A-Z0-9]/g, ''); if (k.length !== 6) { blad = 'Kod ma sześć znaków.'; rysuj(); return; } location.search = '?g=' + k + x; }
document.addEventListener('click', (e) => { const b = e.target.closest('[data-a]'); if (b && !b.disabled) { ekranOn(); A[b.dataset.a](b.dataset.x); } });
document.addEventListener('keydown', (e) => { if (e.key === 'Enter' && e.target.matches('input')) { const b = ek.querySelector('.wys[data-a]'); if (b) b.click(); } });
// telefon nie gaśnie w czasie gry; po powrocie do strony od razu świeży stan
let blok = null;
async function ekranOn() { try { if (KOD && !blok && navigator.wakeLock) { blok = await navigator.wakeLock.request('screen'); blok.addEventListener('release', () => { blok = null; }); } } catch { /* przeglądarka nie pozwala */ } }
document.addEventListener('visibilitychange', () => { if (!document.hidden) { ekranOn(); odswiez(); } });
if (SALA && KOD) document.body.classList.add('sala');
if (!API) { brak = 'Gra nie ma jeszcze serwera.'; }
if (!KOD && window.QZrodla && performance.getEntriesByType('navigation')[0]?.type === 'navigate') QZrodla.krok('quiz');
odswiez(); requestAnimationFrame(klatka);
})();
