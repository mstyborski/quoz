// Gra dla bliskich: test API (supabase/functions/qgra). node tests/supabase/qgra_test.js http://localhost:8803
const B = process.argv[2] || 'http://localhost:8803'; let zle = 0;
const ok = (w, n, x = '') => { console.log((w ? 'ok   ' : 'BŁĄD ') + n + (w ? '' : ' ' + JSON.stringify(x))); if (!w) zle++; };
const api = async (o, ip = '10.0.0.1') => (await fetch(B + '/exec', { method: 'POST', headers: { 'x-test-ip': ip }, body: JSON.stringify(o) })).json(), get = async (p) => (await fetch(B + p)).json();
(async () => {
  await get('/__reset');
  ok((await api({ type: 'nowa', imie: '  ' })).error === 'Wpisz swoje imię.', 'bez imienia gry nie ma');
  const a = await api({ type: 'nowa', imie: 'Kuba <b>', styl: 'x' }), K = a.kod, H = { kod: K, ja: a.ja, klucz: a.klucz };
  ok(/^[A-Z2-9]{6}$/.test(K) && a.klucz.length === 32, 'założenie gry bez PIN-u', a);
  let s = await api({ type: 'stan', kod: K }); ok(s.styl === 's' && s.gracze[0].i === 'Kuba b' && !s.ja && !JSON.stringify(s).includes(a.klucz), 'domyślnie Smart, stan bez kluczy', s);
  const b = await api({ type: 'wejdz', kod: K.toLowerCase(), imie: 'Ania' }), c = await api({ type: 'wejdz', kod: K, imie: 'Babcia Ela' }), G = { kod: K, ja: b.ja, klucz: b.klucz }, C = { kod: K, ja: c.ja, klucz: c.klucz };
  ok(b.ok && c.ok, 'dołączenie z kodem, także małymi literami');
  ok(/zajęte/.test((await api({ type: 'wejdz', kod: K, imie: 'ania' })).error), 'to samo imię odrzucone');
  ok(/prowadzi/.test((await api({ type: 'prow', op: 'start', ...G })).error), 'gracz nie może prowadzić');
  ok((await api({ type: 'prow', op: 'start', kod: K, ja: a.ja, klucz: b.klucz })).obcy === 1, 'cudzy klucz odrzucony');
  s = await api({ type: 'prow', op: 'start', ...H }); ok(s.faza === 'pyt' && s.nr === 1 && s.ile === 15, 'start: 15 pytań', s);
  ok(s.p.d === undefined && s.p.w === undefined && !s.licz, 'w czasie pytania serwer nie zdradza odpowiedzi', s.p);
  ok((await api({ type: 'odp', ...G, czesc: 1, nr: 1, o: 1 })).error === 'Jeszcze chwila.', 'odpowiedź przed odsłonięciem odrzucona');
  await get('/__czas?s=12');
  s = await api({ type: 'odp', ...G, czesc: 1, nr: 1, o: 1 }); ok(s.faza === 'pyt' && s.moja.o === 1 && s.moja.ok === undefined, 'odpowiedź zapisana, wynik dopiero na koniec', s);
  await api({ type: 'odp', ...G, czesc: 1, nr: 1, o: 0 }); s = await api({ type: 'stan', ...G }); ok(s.moja.o === 1, 'odpowiedzi nie da się zmienić');
  await api({ type: 'odp', ...C, czesc: 1, nr: 1, o: 0 }); s = await api({ type: 'odp', ...H, czesc: 1, nr: 1, o: 1 });
  ok(s.faza === 'odp' && s.p.d === 1 && s.licz.join() === '1,2,0,0', 'po ostatniej odpowiedzi od razu wynik', s);
  ok(s.moja.pkt > 900 && s.moja.pkt <= 1000, 'punkty zależą od czasu', s.moja); s = await api({ type: 'stan', ...C }); ok(s.moja.ok === 0 && s.moja.pkt === 0, 'błędna odpowiedź bez punktów');
  await Promise.all([1, 2, 3].map(() => api({ type: 'prow', op: 'dalej', nr: 1, ...H }))); s = await api({ type: 'stan', ...H }); ok(s.nr === 2, 'podwójne dotknięcie nie przeskakuje pytania', s.nr);
  await get('/__czas?s=40'); ok((await api({ type: 'odp', ...G, czesc: 1, nr: 2, o: 1 })).po === 1, 'po czasie odpowiedź się nie liczy'); s = await api({ type: 'stan', ...G }); ok(s.faza === 'odp' && !s.moja, 'pytanie kończy się samo');
  const wid = new Set([s.p.t]);
  for (let n = 3; n <= 15; n++) { s = await api({ type: 'prow', op: 'dalej', nr: n - 1, ...H }); wid.add(s.p.t); await get('/__czas?s=6'); await api({ type: 'odp', ...G, czesc: 1, nr: n, o: 1 }); if (n > 9) await api({ type: 'odp', ...C, czesc: 1, nr: n, o: 1 }); else await api({ type: 'odp', ...C, czesc: 1, nr: n, o: 2 }); s = await api({ type: 'odp', ...H, czesc: 1, nr: n, o: n % 2 }); }
  ok(s.faza === 'odp' && s.nr === 15 && wid.size === 14, 'pytania się nie powtarzają', wid.size);
  ok(![...wid].some((t) => /Wyłączone|Liczbowe|Inna/.test(t)), 'bez pytań wyłączonych, liczbowych i z innych kategorii');
  s = await api({ type: 'prow', op: 'dalej', nr: 15, ...H }); ok(s.faza === 'pod' && s.rank[0].i === 'Ania' && s.rank[0].m === 1 && s.zostalo === 3, 'podium', s.rank);
  s = await api({ type: 'prow', op: 'karty', ...H }); const k = Object.values(s.karty); ok(k.length === 3 && new Set(k.map((x) => x.id)).size === 3 && k.every((x) => x.fakt && x.l.every((v) => v >= 0 && v <= 99)), 'trzy różne karty z faktami', k); console.log('     ' + k.map((x) => x.id + ': ' + x.fakt).join('\n     '));
  s = await api({ type: 'prow', op: 'jeszcze', ...H }); ok(s.czesc === 2 && s.ile === 3 && !wid.has(s.p.t), '„Gramy dalej”: nowe pytania', s);
  await get('/__czas?s=40'); await api({ type: 'stan', ...H }); s = await api({ type: 'prow', op: 'koncz', ...H }); ok(s.faza === 'pod' && s.ile === 1 && s.rank.every((x) => !x.p), 'wcześniejszy koniec, punkty od zera', s);
  await api({ type: 'prow', op: 'karty', ...H }); s = await api({ type: 'prow', op: 'zamknij', ...H }); ok(s.faza === 'kon', 'koniec gry'); ok(/skończyła/.test((await api({ type: 'wejdz', kod: K, imie: 'Ola' })).error), 'po końcu nie można dołączyć');
  // pełna gra i limit osób; usuwanie gracza
  const g = await api({ type: 'nowa', imie: 'Ela' }), GH = { kod: g.kod, ja: g.ja, klucz: g.klucz }, w = await Promise.all([...Array(25)].map((_, i) => api({ type: 'wejdz', kod: g.kod, imie: 'Gracz ' + i })));
  ok(w.filter((x) => x.ok).length === 19, 'najwyżej 20 osób, także przy wejściu naraz', w.filter((x) => x.ok).length);
  s = await api({ type: 'prow', op: 'usun', id: w.find((x) => x.ok).ja, ...GH }); ok(s.gracze.length === 19, 'usunięcie gracza'); s = await api({ type: 'prow', op: 'usun', id: g.ja, ...GH }); ok(s.gracze.length === 19, 'prowadzącego usunąć nie można');
  // limity i wygasanie
  let r; for (let i = 0; i < 32; i++) r = await api({ type: 'stan', kod: 'ZZZZ' + 'ABCDEFGH'[i >> 3] + 'ABCDEFGH'[i & 7] }, '10.0.0.9'); ok(/Zbyt wiele/.test(r.error), 'zgadywanie kodów zatrzymane', r); ok((await api({ type: 'stan', kod: K }, '10.0.0.9')).ok === 1, 'dobry kod działa mimo limitu');
  for (let i = 0; i < 21; i++) r = await api({ type: 'nowa', imie: 'X' }, '10.0.0.8'); ok(/zbyt wiele gier/i.test(r.error), 'limit zakładania gier', r);
  await get('/__stare'); ok((await api({ type: 'stan', ...H })).brak === 1, 'po dobie gra jest niedostępna'); await api({ type: 'nowa', imie: 'Ola' }); const n = await get('/__ile'); ok(n.gry === 1 && n.gracze === 1, 'stare gry i imiona są usunięte', n);
  // źródła wejść, limit czynnych gier i przerwa
  await get('/__reset');
  const A = (o, ip) => api({ type: 'admin', pin: '1213', ...o }, ip), ZR = async () => Object.fromEntries((await A({ op: 'zrodla', dni: 7 })).zrodla.map((x) => [x.z, x]));
  for (const [k, z] of [['strona', 'uczelnia'], ['strona', 'uczelnia'], ['wybor', 'uczelnia'], ['quiz', 'karta'], ['strona', ''], ['strona', '<b>zły</b>']]) await api({ type: 'krok', k, z });
  ok((await api({ type: 'krok', k: 'start', z: 'uczelnia' })).ok === 0, 'etapów gry nie da się wpisać z przeglądarki');
  const zg = await api({ type: 'nowa', imie: 'Ola', z: 'uczelnia' }), ZH = { kod: zg.kod, ja: zg.ja, klucz: zg.klucz };
  await api({ type: 'prow', op: 'start', ...ZH }); await api({ type: 'prow', op: 'start', ...ZH }); await get('/__czas?s=40'); await api({ type: 'stan', ...ZH });
  await Promise.all([1, 2].map(() => api({ type: 'prow', op: 'koncz', ...ZH }))); await api({ type: 'prow', op: 'jeszcze', ...ZH }); await get('/__czas?s=40'); await api({ type: 'stan', ...ZH }); await api({ type: 'prow', op: 'koncz', ...ZH });
  let z = await ZR(); ok(JSON.stringify(z.uczelnia, Object.keys(z.uczelnia).sort()) === '{"gra":1,"koniec":1,"start":1,"strona":2,"wybor":1,"z":"uczelnia"}', 'etapy źródła, gra liczona raz', z.uczelnia);
  ok(z.inne.strona === 2 && z.karta.quiz === 1, 'brak dopisku i zły dopisek to „inne”', z);
  for (let i = 0; i < 220; i++) await api({ type: 'krok', k: 'strona', z: 'nazwa-' + i }, '10.0.2.' + i); ok(Object.keys(await ZR()).length <= 201, 'liczba różnych źródeł jest ograniczona');
  ok((await A({ op: 'ustaw', limit: 1 })).ust.limit === 1 && /miejsca są teraz zajęte/.test((await api({ type: 'nowa', imie: 'Ela' })).error), 'limit czynnych gier');
  ok((await api({ type: 'stan', ...ZH })).ok === 1, 'trwająca gra działa mimo limitu');
  const za = (h) => new Date(Date.now() + h * 36e5).toISOString(); await A({ op: 'ustaw', limit: 9, od: za(-1), do: za(1) }); r = await api({ type: 'nowa', imie: 'Ela' }); ok(/przerwę.*od \d\d\.\d\d, \d\d:\d\d/.test(r.error), 'przerwa z godziną końca', r);
  ok((await A({ op: 'ustaw', limit: 9, od: za(1), do: za(-1) })).ok === 0 && (await A({ op: 'ustaw', limit: 9, od: za(1) })).ok === 0 && (await A({ op: 'ustaw', limit: '' })).ok === 0, 'złe ustawienia odrzucone');
  await A({ op: 'ustaw', limit: 9, od: za(1), do: za(2) }); ok((await api({ type: 'nowa', imie: 'Ela' })).ok === 1, 'przed przerwą gry można zakładać');
  for (let i = 0; i < 12; i++) r = await A({ op: 'zrodla', pin: '9' + i }, '10.0.0.7'); ok(r.error !== 'pin' && !r.zrodla, 'limit prób PIN-u', r); ok((await api({ type: 'admin', op: 'zrodla' }, '10.0.0.6')).error === 'pin', 'bez PIN-u nie ma zestawienia');
  for (const z of [null, 5, [], { type: 'stan', kod: {} }, { type: 'nowa', imie: { a: 1 }, zestaw: '__proto__' }, { type: 'odp', ...G, o: 7 }]) { const x = await api(z); ok(x.ok === 0 || x.ok === 1, 'dziwne żądanie bez awarii', x); }
  await get('/__reset'); console.log(zle ? `RAZEM: ${zle} błędów` : 'RAZEM: OK'); process.exit(zle ? 1 : 0);
})();
