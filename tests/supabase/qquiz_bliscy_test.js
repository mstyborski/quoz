// Quizy bliskich: kilka gier naraz na jednym serwerze, bez wzajemnego wpływu (API, serwer: bash tests/supabase/uruchom.sh qquiz).
// Użycie: node tests/supabase/qquiz_bliscy_test.js http://localhost:8796
const B = process.argv[2] || 'http://localhost:8796';
let bad = 0;
const ok = (n, c, x) => { console.log((c ? 'ok   ' : 'FAIL ') + n + (c ? '' : ' ' + JSON.stringify(x ?? '').slice(0, 400))); if (!c) bad++; };
const get = async (q, kod) => (await fetch(`${B}/exec?${new URLSearchParams({ ...q, ...(kod ? { kod } : {}) })}`)).json();
const post = async (o, kod) => (await fetch(B + '/exec', { method: 'POST', body: JSON.stringify({ ...o, ...(kod ? { kod } : {}) }) })).json();
const adm = (o, pin = '1213', kod) => post({ type: 'admin', pin, ...o }, kod);
const host = (cmd, pin, kod) => post({ type: 'host', cmd, pin }, kod);
const Q = (kat, t, c = 'A') => [kat, t, 'a1', 'b1', 'c1', 'd1', c, 'TAK', 'Tekst', '', '', 'A–D', '', '', '', ''];

(async () => {
  await fetch(B + '/__reset');
  await adm({ op: 'set', changes: [{ label: 'Tryb gry', value: 'Na żywo' }] });
  const wl0 = await adm({ op: 'load' });
  ok('właściciel: znacznik wlasc', wl0.wlasc === 1);
  const l0 = await adm({ op: 'bLista' });
  ok('lista pusta, kategorie z liczbą pytań', l0.ok && l0.bliscy.length === 0 && l0.kategorie.length > 0, l0);
  const kat = l0.kategorie[0];
  const a = await adm({ op: 'bDodaj', nazwa: 'Ania', kat: [kat.n] }), b = await adm({ op: 'bDodaj', nazwa: 'Bartek' });
  ok('dwa quizy, każdy z kodem i 8-cyfrowym PIN-em', [a, b].every((r) => r.ok && /^[a-z0-9]{5}$/.test(r.nowy.kod) && /^\d{8}$/.test(r.nowy.pin)) && a.nowy.kod !== b.nowy.kod, a);
  ok('skopiowane pytania z kategorii', a.n === kat.ile && b.n === 0, [a.n, kat]);
  ok('bez imienia nie ma quizu', !(await adm({ op: 'bDodaj', nazwa: ' ' })).ok);
  const A = a.nowy, C = b.nowy;

  // uprawnienia
  ok('PIN Ani nie otwiera quizu właściciela', (await adm({ op: 'load' }, A.pin)).error === 'pin');
  ok('PIN właściciela nie otwiera quizu Ani', (await adm({ op: 'load' }, '1213', A.kod)).error === 'pin');
  ok('PIN Bartka nie otwiera quizu Ani', (await adm({ op: 'load' }, C.pin, A.kod)).error === 'pin');
  for (const o of ['bLista', 'bDodaj', 'bUsun', 'bPin', 'traffic', 'season']) ok('Ania bez dostępu do: ' + o, /należy do właściciela/.test((await adm({ op: o, kod_b: C.kod, nazwa: 'X' }, A.pin, A.kod)).error || ''));
  ok('nieznany kod', (await get({ action: 'state' }, 'zzzzz')).brak === 1 && (await post({ type: 'join', name: 'x', tok: 'x' }, "a/%'")).brak === 1);

  // ustawienia i treść
  const la = await adm({ op: 'load' }, A.pin, A.kod), et = la.settings.map((s) => s.label || s.section).join('|');
  ok('Ania: panel z własnymi ustawieniami', la.ok && la.wlasc === 0 && la.questions.length === kat.ile && la.settings.find((s) => s.label === 'Nazwa quizu').value === 'Quiz' && la.settings.find((s) => s.label === 'Podtytuł (np. nazwa wydarzenia)').value === '', la);
  ok('Ania: domyślne widoki wyników', ['Ranking w trakcie gry', 'Wyniki na przerwie', 'Wynik końcowy'].map((n) => (la.settings.find((s) => s.label === n) || {}).value).join() === 'Wieżowce,Reflektory,Podium', la.settings);
  ok('Ania: bez Grand Prix, folderu i adresów właściciela', !/GRAND PRIX|Folder|ADRESY|Adres quizu/.test(et), et);
  ok('Ania: kategorie tylko ze skopiowanych pytań', JSON.stringify(la.categories) === JSON.stringify([kat.n]), la.categories);
  await adm({ op: 'set', changes: [{ label: 'Nazwa quizu', value: 'Quiz Ani' }, { label: 'Kategoria do gry', value: kat.n }, { label: 'Liczba pytań w quizie', value: '3' }] }, A.pin, A.kod);
  const im = await adm({ op: 'qimport', rows: [Q('Rodzina', 'Pytanie Bartka 1', 'A'), Q('Rodzina', 'Pytanie Bartka 2', 'B')], mode: 'append' }, C.pin, C.kod);
  ok('Bartek: wczytał własne pytania', im.ok && im.questions.length === 2, im);
  await adm({ op: 'set', changes: [{ label: 'Nazwa quizu', value: 'Quiz Bartka' }, { label: 'Czas na pytanie (s)', value: '30' }] }, C.pin, C.kod);
  const wl1 = await adm({ op: 'load' });
  ok('quiz właściciela bez zmian po edycjach bliskich', JSON.stringify(wl1.settings) === JSON.stringify(wl0.settings) && JSON.stringify(wl1.questions) === JSON.stringify(wl0.questions) && JSON.stringify(wl1.categories) === JSON.stringify(wl0.categories));
  ok('Bartek: „zastąp” czyści tylko jego listę', (await adm({ op: 'qimport', rows: [Q('Rodzina', 'Nowe 1', 'A'), Q('Rodzina', 'Nowe 2', 'B')], mode: 'replace' }, C.pin, C.kod)).questions.length === 2 && (await adm({ op: 'load' }, A.pin, A.kod)).questions.length === kat.ile && (await adm({ op: 'load' })).questions.length === wl0.questions.length);
  const mv = await adm({ op: 'qmove', row: 2, orig: 'Nowe 1', to: 3 }, C.pin, C.kod);
  ok('Bartek: zmiana kolejności', mv.ok && mv.questions[0].v[1] === 'Nowe 2', mv.questions);
  await adm({ op: 'qmove', row: 3, orig: 'Nowe 1', to: 2 }, C.pin, C.kod);

  // trzy gry naraz, ten sam pseudonim w każdej
  const S = [['', '1213'], [A.kod, A.pin], [C.kod, C.pin]];
  const joined = await Promise.all(S.flatMap(([k], i) => ['Ola', 'Gracz' + i].map((name) => post({ type: 'join', name, tok: 'tok' + i + name }, k))));
  ok('ten sam pseudonim w trzech quizach naraz', joined.every((r) => r.ok), joined);
  const st = await Promise.all(S.map(([k, pin]) => host('start', pin, k)));
  ok('trzy gry wystartowały równocześnie', st.every((r) => r.ok && r.phase === 'question'), st);
  let s = await Promise.all(S.map(([k]) => get({ action: 'state', full: 1 }, k)));
  ok('różne gry, tytuły i pytania', new Set(s.map((x) => x.game)).size === 3 && s[1].title === 'Quiz Ani' && s[2].title === 'Quiz Bartka' && s[2].q.q === 'Nowe 1' && s[0].title !== 'Quiz Ani' && s[2].time === 30, s.map((x) => [x.game, x.title]));
  await Promise.all(S.map(([k], i) => post({ type: 'answer', name: 'Ola', game: s[i].game, i: 0, choice: i === 2 ? 0 : 1, ms: 500, round: 1 }, k)));
  await host('reveal', C.pin, C.kod); await host('next', C.pin, C.kod);
  s = await Promise.all(S.map(([k]) => get({ action: 'state', full: 1, name: 'Ola' }, k)));
  ok('krok Bartka nie przesuwa innych gier', s[0].i === 0 && s[0].phase === 'question' && s[1].i === 0 && s[1].phase === 'question' && s[2].i === 1, s.map((x) => [x.i, x.phase]));
  ok('punkty Oli liczone osobno', s[2].me.pts > 0 && s.every((x) => x.joined === 2), s.map((x) => x.me));
  ok('PIN Bartka nie steruje grą Ani', (await host('final', C.pin, A.kod)).error === 'pin');
  const lista = await adm({ op: 'bLista' });
  ok('właściciel widzi, kto gra', lista.bliscy.length === 2 && lista.bliscy.every((x) => x.trwa === 1 && x.gier === 1), lista.bliscy);
  ok('lista bez treści, PIN-ów i pseudonimów', !/Nowe 1|Ola|pin/i.test(JSON.stringify(lista.bliscy)));
  await host('final', C.pin, C.kod);

  // wyniki
  const [w0, wa, wb] = await Promise.all(S.map(([k, pin]) => adm({ op: 'wyniki' }, pin, k)));
  ok('każdy widzi tylko swoje gry', [w0, wa, wb].every((w, i) => w.live.length >= 1 && w.live.some((g) => g.klucz === s[i].game) && !w.live.some((g) => S.some((_, j) => j !== i && g.klucz === s[j].game))), [w0.live, wa.live, wb.live]);
  ok('wynik cudzej gry niedostępny po identyfikatorze', !(await adm({ op: 'wynik', rodzaj: 'live', klucz: s[2].game }, A.pin, A.kod)).ok && !(await adm({ op: 'wynik', rodzaj: 'live', klucz: s[2].game })).ok);
  const wd = await adm({ op: 'wynik', rodzaj: 'live', klucz: s[2].game }, C.pin, C.kod);
  ok('Bartek: szczegóły własnej gry', wd.ok && wd.rank.length === 2 && wd.pytania[0].q === 'Nowe 1', wd);
  ok('Bartek: użyte pytania oznaczone u niego', (await adm({ op: 'load' }, C.pin, C.kod)).questions.filter((q) => q.u).length === 2);
  const uk = await adm({ op: 'wukryj', rodzaj: 'live', klucz: s[2].game }, C.pin, C.kod);
  ok('Bartek: gra usunięta z jego panelu', uk.ok && uk.live.length === 0, uk);

  // Wyzwanie i głosowania
  await adm({ op: 'set', changes: [{ label: 'Tryb gry', value: 'Wyzwanie' }] }, A.pin, A.kod);
  ok('Wyzwanie Ani: wynik zapisany', (await post({ type: 'result', name: 'Ola', tok: 'w1', pts: 700, good: 1, att: 'x1' }, A.kod)).ok);
  const fr = await get({ action: 'freerank', name: 'Ola' }, A.kod), fr0 = await get({ action: 'claim', scope: 'free', name: 'Ola', tok: 'inny' });
  ok('ranking Wyzwania osobny, pseudonim wolny u właściciela', fr.top.length === 1 && fr.top[0].pts === 700 && fr0.ok === 1, [fr, fr0]);
  ok('pseudonim zajęty w quizie Ani', (await get({ action: 'claim', scope: 'free', name: 'Ola', tok: 'inny' }, A.kod)).taken === 1);
  await adm({ op: 'psave', v: ['Rodzina', 'Głosowanie', 'Dokąd jedziemy?', 'Morze', 'Góry'] }, C.pin, C.kod);
  await host('pstart', C.pin, C.kod);
  const ps = await get({ action: 'pstate', full: 1 }, C.kod);
  await post({ type: 'pvote', sid: ps.sid, i: 0, tok: 'q1', choice: 1 }, C.kod);
  const ph = await adm({ op: 'phist' }, C.pin, C.kod), ph0 = await adm({ op: 'phist' });
  ok('głosowanie Bartka tylko w jego historii', ph.sessions.length === 1 && ph.sessions[0].topics[0].voters === 1 && !ph0.sessions.some((x) => x.sid === ps.sid), [ph, ph0.sessions.length]);

  // błędne PIN-y blokują tylko jeden quiz
  for (let i = 0; i < 11; i++) await adm({ op: 'load' }, '00000000', A.kod);
  ok('blokada PIN-u tylko w quizie Ani', /Zbyt wiele/.test((await adm({ op: 'load' }, A.pin, A.kod)).error || '') && (await adm({ op: 'load' })).ok && (await adm({ op: 'load' }, C.pin, C.kod)).ok);
  const np = await adm({ op: 'bPin', kod_b: A.kod });
  ok('nowy PIN zdejmuje blokadę, stary nie działa', np.ok && (await adm({ op: 'load' }, np.nowy.pin, A.kod)).ok && (await adm({ op: 'load' }, A.pin, A.kod)).error === 'pin');

  // arkusz właściciela nie widzi danych bliskich
  const rep = await post({ type: 'report', token: 'test-qquiz-token-0123456789abcdef0123' });
  ok('raport arkusza bez danych bliskich', rep.ok && !JSON.stringify(rep).includes('Gracz1') && !JSON.stringify(rep).includes('Nowe 1') && !JSON.stringify(rep).includes('_' + C.kod) && JSON.stringify(rep).includes('Gracz0'));

  // kopia, wyłączenie, usunięcie
  const k2 = await adm({ op: 'bKopia', kod_b: A.kod, kat: [kat.n] });
  ok('ponowna kopia nie dubluje pytań', k2.ok && k2.n === 0, k2.n);
  await adm({ op: 'bStan', kod_b: C.kod, on: false });
  ok('wyłączony quiz nie odpowiada', (await get({ action: 'state' }, C.kod)).brak === 1 && (await adm({ op: 'load' }, C.pin, C.kod)).brak === 1);
  await adm({ op: 'bStan', kod_b: C.kod, on: true });
  ok('włączony ponownie z zachowanymi pytaniami', (await adm({ op: 'load' }, C.pin, C.kod)).questions.length === 2);
  const us = await adm({ op: 'bUsun', kod_b: C.kod });
  ok('usunięcie quizu Bartka', us.ok && us.bliscy.length === 1 && (await get({ action: 'state' }, C.kod)).brak === 1);
  const g0 = await get({ action: 'state', full: 1 }), g1 = (await adm({ op: 'load' }, np.nowy.pin, A.kod));
  ok('gra właściciela trwa dalej, quiz Ani nietknięty', g0.phase === 'question' && g0.game === s[0].game && g0.joined === 2 && g1.questions.length === kat.ile, g0);
  await fetch(B + '/__reset');
  console.log(bad ? `Quizy bliskich: ${bad} błędów` : 'Quizy bliskich: wszystkie testy zaliczone'); process.exit(bad ? 1 : 0);
})();
