// Q Impreza: test kontraktu API na lokalnym serwerze (tests/supabase/serwer_qimpreza.ts).
// Sprawdza: zakładanie wydarzenia (tylko właściciel), PIN gospodarza tylko do jego wydarzenia, 20 gości z osobistymi kodami,
// zaproszenie bez imion gości, odpowiedź i jej zmianę przed terminem oraz blokadę po terminie, ten sam błąd dla złego
// i nieistniejącego kodu, limit miejsc w zadaniu przy jednoczesnych zapisach, pytania i ciekawostki jako osobne wpisy (limit = liczba osób),
// moderację, eksport CSV i pliku do Quizu (zgodność z normQ Quizu), logo, ekran sali, usunięcie danych gościa,
// ręczne i automatyczne usunięcie wydarzenia z gośćmi, przydziałami, pytaniami i logo.
// Użycie: node tests/supabase/qimpreza_test.js http://localhost:8801
const BASE = process.argv[2] || 'http://localhost:8801';
const PIN = '1213';
let fails = 0, n = 0;
function ok(c, m) { n++; if (!c) { fails++; console.log('  BŁĄD: ' + m); } }
async function post(o) { const r = await fetch(BASE + '/exec', { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(o) }); return r.json(); }
async function get(q) { const r = await fetch(BASE + '/exec?' + q); return r.json(); }
async function sql(q) { return (await fetch(BASE + '/__sql?q=' + encodeURIComponent(q))).json(); }
const adm = (op, o = {}) => post({ type: 'admin', pin: PIN, op, ...o });
const local = (ms) => { const t = new Date(Date.now() + ms + 3600e3); return t.toISOString().slice(0, 16); };   // przybliżony czas warszawski zimą

(async () => {
  await fetch(BASE + '/__reset');
  ok((await adm('wydarzenia', { pin: '0000' })).error === 'pin', 'błędny PIN odrzucony');
  const E = { nazwa: 'Sylwester testowy', termin: local(10 * 864e5), miejsce: 'Sala testowa, ul. Próbna 1', program: '20:00 kolacja\n24:00 toast', dress: 'elegancko', motyw: 'nokturn' };
  let P = await adm('zapiszWydarzenie', { ev: { ...E, pin: '12131213' } });
  ok(P.ok && /^[A-Z2-9]{8}$/.test(P.ev.kod), 'nowe wydarzenie z kodem ' + JSON.stringify(P).slice(0, 200));
  const W = P.ev.kod;
  ok(P.ev.ma_pin && P.ev.usun_po === new Date(Date.parse(E.termin.slice(0, 10)) + 30 * 864e5).toISOString().slice(0, 10), 'data usunięcia: termin + 30 dni: ' + P.ev.usun_po);
  ok((await adm('zapiszWydarzenie', { ev: { ...E, pin: '1234' }, w: W })).error.includes('8'), 'PIN gospodarza: co najmniej 8 cyfr');
  // gospodarz: tylko swoje wydarzenie, bez zakładania nowych
  const host = (op, o = {}) => post({ type: 'admin', pin: '12131213', w: W, op, ...o });
  ok((await host('zestawienie')).ok, 'gospodarz wchodzi PIN-em wydarzenia');
  ok((await post({ type: 'admin', pin: '12131213', op: 'zapiszWydarzenie', ev: E })).error === 'pin', 'PIN gospodarza bez kodu wydarzenia nie działa');
  const W2 = (await adm('zapiszWydarzenie', { ev: { ...E, nazwa: 'Inne' } })).ev.kod;
  ok((await post({ type: 'admin', pin: '12131213', w: W2, op: 'zestawienie' })).error === 'pin', 'PIN gospodarza nie otwiera cudzego wydarzenia');
  ok((await host('wydarzenia')).wydarzenia.length === 1 && (await adm('wydarzenia')).wydarzenia.length === 2, 'lista wydarzeń: gospodarz tylko swoje');

  // 20 gości
  const names = Array.from({ length: 20 }, (_, i) => ['Ania K.', 'Bartek N.', 'Celina W.', 'Darek P.'][i % 4] + (i >= 4 ? ' ' + i : ''));
  P = await host('dodajGoscia', { imiona: names });
  ok(P.ok && P.goscie.length === 20 && P.goscie.every((g) => /^[A-Z2-9]{12}$/.test(g.kod)), '20 gości z kodami 12 znaków');
  ok(new Set(P.goscie.map((g) => g.kod)).size === 20, 'kody gości różne');
  const [A, B, C, D] = P.goscie;
  const gs = (g, op, o = {}) => post({ type: 'gosc', w: W, g: g.kod, op, ...o });

  // zaproszenie publiczne: bez gości
  const inv = await get('action=wydarzenie&w=' + W.toLowerCase());
  ok(inv.ok && inv.ev.nazwa === E.nazwa && inv.ev.miejsce === E.miejsce && inv.ev.termin_l === E.termin, 'zaproszenie po kodzie wydarzenia');
  ok(!JSON.stringify(inv).includes('Ania') && !JSON.stringify(inv).includes('pin'), 'zaproszenie bez imion gości i PIN-u');
  ok((await get('action=wydarzenie&w=ZZZZZZZZ')).ok === 0, 'nieznany kod wydarzenia');

  // gość: ten sam błąd dla złego i nieistniejącego kodu
  const e1 = await post({ type: 'gosc', w: W, g: 'AAAAAAAAAAAA', op: 'ja' }), e2 = await post({ type: 'gosc', w: 'ZZZZZZZZ', g: A.kod, op: 'ja' });
  const e3 = await post({ type: 'gosc', w: W2, g: A.kod, op: 'ja' });
  ok(e1.ok === 0 && e1.error === e2.error && e2.error === e3.error, 'ten sam błąd dla złych kodów: ' + e1.error);
  let J = await gs(A, 'ja');
  ok(J.ok && J.me.imie === 'Ania K.' && J.me.odp === '' && J.mozna.odp, 'gość widzi swoje imię');
  J = await gs(A, 'odpowiedz', { odp: 'tak', osoby: 2, uwaga: 'wegetariańskie' });
  ok(J.ok && J.me.odp === 'tak' && J.me.osoby === 2 && J.razem.osoby === 2, 'odpowiedź „Będę” na 2 osoby');
  J = await gs(A, 'odpowiedz', { odp: 'moze', osoby: 9 });
  ok(J.ok && J.me.odp === 'moze' && J.me.osoby === 5, 'zmiana odpowiedzi, liczba osób najwyżej 5');
  await gs(A, 'odpowiedz', { odp: 'tak', osoby: 2, uwaga: 'wegetariańskie' });
  await gs(B, 'odpowiedz', { odp: 'nie' });
  await gs(C, 'odpowiedz', { odp: 'tak', osoby: 1 });
  ok(!JSON.stringify(await gs(C, 'ja')).includes('wegetariańskie'), 'uwaga innego gościa niewidoczna');

  // termin odpowiedzi minął
  await host('zapiszWydarzenie', { ev: { ...E, termin_odp: local(-864e5) } });
  J = await gs(D, 'odpowiedz', { odp: 'tak' });
  ok(J.ok === 0 && /Termin/.test(J.error), 'po terminie odpowiedź zablokowana');
  ok((await gs(D, 'ja')).mozna.odp === false, 'po terminie: mozna.odp = false');
  await host('zapiszWydarzenie', { ev: { ...E } });

  // jedzenie przy odpowiedzi i powiadomienie gospodarza e-mailem
  await fetch(BASE + '/__maile');
  ok(((await host('zapiszWydarzenie', { ev: { ...E, powiadom: 'zly-adres' } })).error || '').includes('e-mail'), 'zły adres powiadomień odrzucony');
  Object.assign(E, { jedzenie_pyt: true, jedzenie_podp: 'sałatka\nciasto\n\n' + 'x'.repeat(80), powiadom: 'gospodarz@example.com; drugi@example.com' });
  P = await host('zapiszWydarzenie', { ev: E });
  ok(P.ok && P.ev.jedzenie.pyt && P.ev.jedzenie.podp.length === 3 && P.ev.jedzenie.podp[2].length === 60 && P.ev.powiadom === 'gospodarz@example.com, drugi@example.com' && P.ev.mail === true,
    'ustawienia: pytanie o jedzenie, podpowiedzi, adresy ' + JSON.stringify(P.ev && P.ev.jedzenie));
  const pubE = await get('action=wydarzenie&w=' + W);
  ok(pubE.ev.jedzenie.pyt && pubE.ev.jedzenie.podp[0] === 'sałatka' && !JSON.stringify(pubE).includes('example.com'), 'podpowiedzi w zaproszeniu, adres powiadomień niewidoczny');
  J = await gs(A, 'odpowiedz', { odp: 'tak', osoby: 2, uwaga: 'wegetariańskie', jedzenie: 'Sernik' });
  ok(J.ok && J.me.jedzenie === 'Sernik', 'gość zapisuje, co przyniesie');
  await gs(C, 'odpowiedz', { odp: 'tak', osoby: 1, jedzenie: 'sernik' });
  J = await gs(D, 'ja');
  ok(J.zgloszone.length === 1 && J.zgloszone[0].n === 2 && !JSON.stringify(J.zgloszone).includes('Ania'), 'zgłoszone jedzenie bez imion, bez względu na wielkość liter: ' + JSON.stringify(J.zgloszone));
  ok((await gs(A, 'ja')).zgloszone[0].n === 1, 'własne jedzenie nie liczy się w zgłoszonych');
  J = await gs(B, 'odpowiedz', { odp: 'nie', jedzenie: 'Tort' });
  ok(J.ok && J.me.jedzenie === '', 'przy „Nie będę” jedzenie się nie zapisuje');
  await gs(A, 'odpowiedz', { odp: 'tak', osoby: 2, uwaga: 'wegetariańskie', jedzenie: 'Sernik' });
  let M = await (await fetch(BASE + '/__maile')).json();
  ok(M.length === 2, 'dwie wiadomości: zmiany Ani i Celiny (bez zmian nie ma wiadomości): ' + M.length);
  const m0 = M[0] || {};
  ok(JSON.stringify(m0.to) === '["gospodarz@example.com","drugi@example.com"]' && m0.subject === 'Sylwester testowy: zmiana odpowiedzi – Ania K. (Będę)', 'adresaci i temat: ' + m0.subject);
  ok(/Ania K\.: Będę \(2 osoby\)\./.test(m0.text) && m0.text.includes('Przyniesie: Sernik.') && m0.text.includes('Uwaga: wegetariańskie.') && m0.text.includes('Razem potwierdzonych osób: 3.'), 'treść wiadomości: ' + JSON.stringify(m0.text));
  await gs(D, 'odpowiedz', { odp: 'moze', osoby: 1 });
  M = await (await fetch(BASE + '/__maile')).json();
  ok(M.length === 1 && M[0].subject.includes('nowa odpowiedź – Darek P. (Może)') && !M[0].text.includes('Wcześniej'), 'nowa odpowiedź: ' + (M[0] || {}).subject);
  await fetch(BASE + '/__maile?klucz=0');
  await gs(D, 'odpowiedz', { odp: 'tak', osoby: 1 });
  M = await (await fetch(BASE + '/__maile?klucz=1')).json();
  ok(M.length === 0, 'bez klucza Resend nie ma wysyłki, a odpowiedź się zapisuje');
  // WhatsApp (CallMeBot): numer i klucz, klucz nie wraca do przeglądarki
  ok(((await host('zapiszWydarzenie', { ev: { ...E, whatsapp: [{ tel: '600 100 200', klucz: '123456' }] } })).error || '').includes('kierunkowym'), 'WhatsApp: numer bez kierunkowego odrzucony');
  ok(((await host('zapiszWydarzenie', { ev: { ...E, whatsapp: [{ tel: '+48 600 100 200', klucz: '' }] } })).error || '').includes('klucz'), 'WhatsApp: nowy numer bez klucza odrzucony');
  P = await host('zapiszWydarzenie', { ev: { ...E, whatsapp: [{ tel: '+48 600 100 200', klucz: '7654321' }, { tel: '0048 601 200 300', klucz: 'ab12' }] } });
  ok(P.ok && JSON.stringify(P.ev.whatsapp) === '[{"tel":"+48600100200"},{"tel":"+48601200300"}]' && !JSON.stringify(P).includes('7654321'), 'WhatsApp: dwa numery, klucz niewidoczny w panelu: ' + JSON.stringify(P.ev && P.ev.whatsapp));
  ok(!JSON.stringify(await get('action=wydarzenie&w=' + W)).includes('600100200'), 'numer WhatsApp niewidoczny publicznie');
  await host('zapiszWydarzenie', { ev: { ...E, whatsapp: [{ tel: '+48600100200', klucz: '' }] } });   // puste pole: klucz zostaje, drugi numer znika
  await host('zapiszWydarzenie', { ev: { ...E } });   // bez pola whatsapp: bez zmian
  await fetch(BASE + '/__maile');
  await gs(D, 'odpowiedz', { odp: 'moze', osoby: 2 });
  M = await (await fetch(BASE + '/__maile')).json();
  const wa = M.filter((x) => x.wa);
  ok(wa.length === 1 && wa[0].phone === '+48600100200' && wa[0].apikey === '7654321' && wa[0].text.startsWith('*Sylwester testowy: zmiana odpowiedzi – Darek P. (Może)*\n') && wa[0].text.includes('Darek P.: Może (2 osoby).'),
    'wiadomość WhatsApp: ' + JSON.stringify(wa));
  ok(M.filter((x) => !x.wa).length === 1, 'e-mail wysłany obok WhatsAppa');
  await fetch(BASE + '/__maile?klucz=0');
  await gs(D, 'odpowiedz', { odp: 'tak', osoby: 1 });
  M = await (await fetch(BASE + '/__maile?klucz=1')).json();
  ok(M.length === 1 && M[0].wa, 'WhatsApp działa także bez klucza Resend');
  // „Kto to?”: ciekawostki gości i runda do Quizu
  ok((await gs(A, 'zapiszKto', { kto: [{ tekst: 'Raz' }] })).error.includes('nie zbiera'), 'Kto to?: wyłączone w wydarzeniu');
  E.kto_pyt = true; P = await host('zapiszWydarzenie', { ev: E });
  ok(P.ev.kto === true && (await get('action=wydarzenie&w=' + W)).ev.kto === true, 'Kto to?: włączone');
  ok((await gs(B, 'zapiszKto', { kto: [{ tekst: 'Coś' }] })).error.includes('Najpierw'), 'Kto to?: tylko po odpowiedzi „Będę” albo „Może”');
  J = await gs(A, 'zapiszKto', { kto: [{ tekst: 'W liceum zdobyłam medal w szermierce.' }] });
  ok(J.ok && J.me.kto.length === 1 && J.me.kto[0].imie === 'Ania K.' && J.me.kto[0].id && J.mozna.wpisy === 2, 'jedna ciekawostka: imię z zaproszenia, limit 2 przy 2 osobach');
  // ten sam link na drugim telefonie (dawna strona wysyła całą listę): wpis dopisany, pierwszy zostaje
  J = await gs(A, 'zapiszKto', { kto: [{ imie: 'Bartek', tekst: 'Jako dziecko wystąpiłem w reklamie.' }] });
  ok(J.ok && J.me.kto.length === 2 && J.me.kto[0].tekst.includes('szermierce'), 'druga osoba z tego samego linku nie nadpisuje ciekawostki');
  ok(((await gs(A, 'dodajKto', { tekst: 'Bez imienia' })).error || '').includes('imię'), 'przy kilku osobach imię jest wymagane');
  ok(((await gs(A, 'dodajKto', { imie: 'Ktoś', tekst: 'Trzecia' })).error || '').includes('już'), 'limit ciekawostek = liczba osób');
  const kb = J.me.kto[1].id;
  J = await gs(A, 'zmienKto', { id: kb, imie: 'Bartek', tekst: 'Przepłynąłem kajakiem z Helu do Gdyni.' });
  ok(J.ok && J.me.kto.length === 2 && J.me.kto[1].tekst.includes('kajakiem') && J.me.kto[0].tekst.includes('szermierce'), 'poprawa jednej ciekawostki zostawia drugą');
  ok(((await gs(A, 'usunKto', { id: 'ZZZZZZ' })).error || '').includes('Odśwież'), 'usunięcie nieistniejącej ciekawostki');
  J = await gs(C, 'dodajKto', { tekst: 'Raz zgubiłam się w Wenecji na całą noc.' });
  ok(J.ok && J.me.kto.length === 1 && J.mozna.wpisy === 1, 'pojedynczy gość: jedna ciekawostka z imieniem z zaproszenia');
  ok(((await gs(C, 'dodajKto', { tekst: 'Druga' })).error || '').includes('już'), 'pojedynczy gość: druga ciekawostka odrzucona');
  ok(!JSON.stringify(await gs(D, 'ja')).includes('szermierce'), 'cudza ciekawostka niewidoczna dla gościa');
  ok(((await host('eksportKto')).error || '').includes('co najmniej 4'), 'runda wymaga 4 osób');
  await gs(D, 'dodajKto', { tekst: 'Mam kolekcję stu kubków.' });
  const KX = await host('eksportKto');
  ok(KX.ok && KX.rows.length === 5 && KX.rows.slice(1).every((r) => r[1].startsWith('Kto to? ') && r[11] === 'A–D' && r[15] === 'Kto to?' && r[12].replace(/\.$/, '') === 'Historię opowie: ' + r[2 + 'ABCD'.indexOf(r[6])].replace(/\.$/, '') && !r[12].endsWith('..') && new Set(r.slice(2, 6)).size === 4),
    'runda „Kto to?” do Quizu ' + JSON.stringify(KX.rows && KX.rows[1]));
  require('fs').writeFileSync('/tmp/qimpreza_kto.json', JSON.stringify(KX.rows || []));
  ok((await host('zestawienie')).goscie.find((g) => g.id === A.id).kto[0].tekst.includes('szermierce'), 'gospodarz widzi ciekawostkę z imieniem');
  ok((await host('edytujGoscia', { id: D.id, imie: D.imie, odp: 'tak', osoby: 1, uwaga: '', jedzenie: 'Owoce' })).goscie.find((g) => g.id === D.id).jedzenie === 'Owoce', 'gospodarz poprawia jedzenie gościa');

  // podgląd współgospodarza
  const pv = (k) => post({ type: 'podglad', w: W, k });
  ok((await pv('AAAAAAAAAAAAAAAA')).ok === 0, 'podgląd: wyłączony bez linku');
  let PV = await host('podglad', { wlacz: true });
  const K1 = PV.ev.podglad;
  ok(PV.ok && /^[A-Z0-9]{16}$/.test(K1), 'podgląd: gospodarz tworzy link');
  let V = await pv(K1), VS = JSON.stringify(V);
  ok(V.ok && V.goscie.length >= 4 && V.goscie.some((g) => g.jedzenie === 'Owoce') && Array.isArray(V.zadania), 'podgląd: goście, jedzenie, zadania');
  ok(!VS.includes('szermierce') && !VS.includes(A.kod) && !/"pytania"|"kod":"[A-Z0-9]{12}"|pin|powiadom|whatsapp/.test(VS), 'podgląd: bez ciekawostek, pytań, kodów gości i ustawień');
  ok((await pv(K1.slice(0, 15) + (K1[15] === 'A' ? 'B' : 'A'))).ok === 0, 'podgląd: zły kod odrzucony');
  PV = await host('podglad', { wlacz: true });
  ok(PV.ev.podglad !== K1 && (await pv(K1)).ok === 0 && (await pv(PV.ev.podglad)).ok === 1, 'podgląd: nowy link unieważnia dawny');
  PV = await host('podglad', { wlacz: false });
  ok(PV.ev.podglad === '' && (await pv(K1)).ok === 0, 'podgląd: wyłączenie');
  await host('podglad', { wlacz: true });

  // zadania i limit przy jednoczesnych zapisach
  P = await host('zapiszZadanie', { nazwa: 'Sałatka', kategoria: 'jedzenie', limit: 1 });
  P = await host('zapiszZadanie', { nazwa: 'Szampan', kategoria: 'inne', limit: 0, gospodarz: true });
  P = await host('zapiszZadanie', { nazwa: 'Muzyka', limit: 3 });
  const [sal, szam, muz] = P.zadania;
  ok(P.zadania.length === 3 && sal.limit === 1 && szam.gospodarz, 'zadania zapisane');
  for (const g of P.goscie.slice(4, 12)) await gs(g, 'odpowiedz', { odp: 'tak' });
  const race = await Promise.all(P.goscie.slice(4, 12).map((g) => gs(g, 'wezZadanie', { id: sal.id })));
  ok(race.filter((r) => r.ok).length === 1, 'jednoczesne zapisy na ostatnie miejsce: wygrywa jedna osoba (' + race.filter((r) => r.ok).length + ')');
  ok(race.filter((r) => !r.ok).every((r) => /zajęte/.test(r.error)), 'pozostali dostają komunikat o zajętych miejscach');
  const race3 = await Promise.all(P.goscie.slice(4, 12).map((g) => gs(g, 'wezZadanie', { id: muz.id })));
  ok(race3.filter((r) => r.ok).length === 3, 'limit 3: dokładnie trzy zapisy (' + race3.filter((r) => r.ok).length + ')');
  ok((await sql('select count(*)::int as n from qimpreza.przydzialy where zadanie = ' + muz.id))[0].n === 3, 'w bazie 3 przydziały');
  ok((await gs(A, 'wezZadanie', { id: szam.id })).ok === 0, 'na zadanie gospodarza nie można się zapisać');
  ok((await gs(B, 'wezZadanie', { id: muz.id })).ok === 0, 'gość z odpowiedzią „Nie będę” nie bierze zadań');
  const winner = P.goscie.slice(4, 12)[race3.findIndex((r) => r.ok)];
  J = await gs(winner, 'oddajZadanie', { id: muz.id });
  ok(J.ok && J.zadania.find((z) => z.id === muz.id).zajete === 2, 'rezygnacja zwalnia miejsce');
  ok((await gs(A, 'wezZadanie', { id: W2 })).ok === 0, 'nieistniejące zadanie');

  // pytania: każdy typ, jedno na gościa
  J = await gs(A, 'zapiszPytanie', { typ: 'abcd', tresc: 'Gdzie byliśmy latem?', warianty: ['Hel', 'Sopot', 'Mazury', 'Tatry'], poprawna: 'C', ciekawostka: 'Padało przez tydzień.' });
  ok(J.ok && J.pytanie && J.pytanie.status === 'nowe' && J.pytanie.pokaz_autora === true, 'pytanie A–D zapisane ' + JSON.stringify(J.error || ''));
  // A ma 2 osoby: druga osoba z tego samego linku dodaje własne pytanie z podpisem, trzecie jest odrzucone
  let J2 = await gs(A, 'zapiszPytanie', { typ: 'pf', tresc: 'Drugie', poprawna: 'P', podpis: 'Bartek' });
  ok(J2.ok && J2.pytania.length === 2 && J2.pytania[1].podpis === 'Bartek' && J2.pytania[0].tresc === 'Gdzie byliśmy latem?', 'drugie pytanie z tego samego linku jako osobny wpis');
  const dup = await gs(A, 'zapiszPytanie', { typ: 'pf', tresc: 'Trzecie', poprawna: 'P' });
  ok(dup.ok === 0 && /już/.test(dup.error), 'pytań najwyżej tyle, ile osób');
  ok((await host('zestawienie')).pytania.find((q) => q.id === J2.pytania[1].id).autor_imie === 'Bartek', 'gospodarz widzi podpis osoby z pary');
  J2 = await gs(A, 'usunPytanie', { id: J2.pytania[1].id });
  ok(J2.ok && J2.pytania.length === 1, 'usunięcie jednego pytania zostawia drugie');
  ok((await gs(C, 'zapiszPytanie', { typ: 'pf', tresc: 'X', poprawna: 'P' })).ok, 'pojedynczy gość: pierwsze pytanie');
  ok(/już/.test((await gs(C, 'zapiszPytanie', { typ: 'pf', tresc: 'Y', poprawna: 'P' })).error || ''), 'pojedynczy gość: drugie pytanie odrzucone');
  await gs(C, 'usunPytanie', { id: (await gs(C, 'ja')).pytania[0].id });
  J = await gs(A, 'zapiszPytanie', { id: J.pytanie.id, typ: 'abcd', tresc: 'Gdzie byliśmy w lipcu?', warianty: ['Hel', 'Sopot', 'Mazury', 'Tatry'], poprawna: 'C', ciekawostka: 'Padało przez tydzień.' });
  ok(J.ok && J.pytanie.tresc === 'Gdzie byliśmy w lipcu?', 'poprawa pytania');
  ok((await gs(C, 'zapiszPytanie', { typ: 'abcd', tresc: 'X', warianty: ['a', 'a', 'b', 'c'], poprawna: 'A' })).ok === 0, 'powtórzone odpowiedzi A–D odrzucone');
  ok((await gs(C, 'zapiszPytanie', { typ: 'pf', tresc: 'Ziemia jest płaska.', poprawna: 'X' })).ok === 0, 'P/F bez odpowiedzi odrzucone');
  J = await gs(C, 'zapiszPytanie', { typ: 'pf', tresc: 'W tym roku spadł śnieg w Gdańsku.', poprawna: 'P', pokaz_autora: false });
  ok(J.ok && J.pytanie.typ === 'pf' && J.pytanie.pokaz_autora === false, 'pytanie Prawda/Fałsz');
  ok((await gs(D, 'zapiszPytanie', { typ: 'liczba', tresc: 'Ile?', poprawna: 'dużo' })).ok === 0, 'liczba nie liczbowa odrzucona');
  J = await gs(D, 'zapiszPytanie', { typ: 'liczba', tresc: 'Ile kilometrów przepłynęliśmy?', poprawna: '412,5', tolerancja: '20' });
  ok(J.ok && J.pytanie.poprawna === '412.5' && J.pytanie.tolerancja === 20, 'pytanie liczbowe z tolerancją');
  ok((await gs(A, 'zapiszPytanie', { typ: 'abcd', tresc: 'x'.repeat(201), warianty: ['a', 'b', 'c', 'd'], poprawna: 'A' })).ok === 0, 'treść ponad 200 znaków odrzucona');

  // moderacja
  P = await host('zestawienie');
  const qA = P.pytania.find((q) => q.autor === A.id), qC = P.pytania.find((q) => q.autor === C.id), qD = P.pytania.find((q) => q.autor === D.id);
  ok(P.pytania.length === 3 && qA.autor_imie === 'Ania K.', 'panel widzi pytania z autorami');
  P = await host('moderujPytanie', { id: qC.id, status: 'do_poprawy', uwaga: 'Doprecyzuj, o który miesiąc chodzi.' });
  J = await gs(C, 'ja');
  ok(J.pytanie.status === 'do_poprawy' && /miesiąc/.test(J.pytanie.uwaga), 'gość widzi status i uwagę moderatora');
  J = await gs(C, 'zapiszPytanie', { id: J.pytanie.id, typ: 'pf', tresc: 'W styczniu spadł śnieg w Gdańsku.', poprawna: 'P', pokaz_autora: false });
  ok(J.pytanie.status === 'nowe', 'poprawione pytanie wraca do „nowe”');
  await host('moderujPytanie', { id: qA.id, status: 'zatwierdzone', runda: 1 });
  await host('moderujPytanie', { id: qC.id, status: 'zatwierdzone', runda: 2 });
  P = await host('moderujPytanie', { id: qD.id, status: 'zatwierdzone', runda: 2, typ: 'liczba', tresc: 'Ile mil morskich przepłynęliśmy?', poprawna: '222', tolerancja: '10', ciekawostka: '', pokaz_autora: true });
  ok(P.pytania.find((q) => q.id === qD.id).tresc.includes('mil'), 'gospodarz poprawia treść');
  ok((await gs(A, 'zapiszPytanie', { id: qA.id, typ: 'pf', tresc: 'Zmiana', poprawna: 'P' })).ok === 0, 'zatwierdzonego pytania gość nie zmienia');
  P = await host('kolejnosc', { co: 'pytania', ids: [qD.id, qC.id, qA.id] });

  // eksport do Quizu: wiersze zgodne z normQ Quizu
  const X = await host('eksportQuiz');
  ok(X.ok && X.rows.length === 4 && X.rows[0][1] === 'Pytanie' && X.rows[0].length === 16, 'eksport: nagłówek A–P i 3 pytania');
  const rA = X.rows.find((r) => r[1].includes('lipcu')), rC = X.rows.find((r) => r[1].includes('śnieg')), rD = X.rows.find((r) => r[1].includes('mil'));
  ok(rA[6] === 'C' && rA[11] === 'A–D' && rA[12] === 'Pytanie od: Ania K. Padało przez tydzień.' && rA[15] === 'Runda 1', 'eksport A–D z autorem i ciekawostką ' + JSON.stringify(rA));
  ok(rC[2] === 'Prawda' && rC[3] === 'Fałsz' && rC[6] === 'A' && rC[11] === 'Prawda/Fałsz' && rC[12] === '' && rC[15] === 'Runda 2', 'eksport P/F bez autora ' + JSON.stringify(rC));
  ok(rD[11] === 'Liczba' && rD[13] === '222' && rD[14] === '10' && /Darek/.test(rD[12]), 'eksport liczby z tolerancją ' + JSON.stringify(rD));
  ok(X.rows.indexOf(rD) < X.rows.indexOf(rC), 'kolejność w rundzie według panelu');
  ok((await host('eksportQuiz', { runda: 2 })).rows.length === 3, 'eksport tylko rundy 2');
  // wiersze sprawdza potem normQ z serwera Quizu (uruchom.sh, deno): plik /tmp/qimpreza_quiz.json
  require('fs').writeFileSync('/tmp/qimpreza_quiz.json', JSON.stringify(X.rows));

  // zestawienie CSV
  const csv = await host('eksportCsv');
  ok(csv.ok && csv.csv.split('\r\n').length === 21 && csv.csv.includes('Ania K.;będzie;2;wegetariańskie;Sernik;') && csv.csv.includes('Bartek N.;nie będzie'), 'CSV z odpowiedziami ' + (csv.csv || '').split('\r\n')[1]);

  // logo
  const svg = 'data:image/svg+xml;base64,' + Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><circle r="4" cx="5" cy="5"/></svg>').toString('base64');
  ok((await host('zapiszLogo', { dane: 'data:image/svg+xml;base64,' + Buffer.from('<svg onload="alert(1)"></svg>').toString('base64') })).ok === 0, 'SVG ze zdarzeniem odrzucone');
  ok((await host('zapiszLogo', { dane: 'data:image/png;base64,' + Buffer.alloc(210 * 1024).toString('base64') })).ok === 0, 'logo ponad 200 KB odrzucone');
  P = await host('zapiszLogo', { dane: svg });
  ok(P.ok && P.ev.logo > 0, 'logo zapisane');
  const lr = await fetch(BASE + '/exec?action=logo&w=' + W);
  ok(lr.status === 200 && lr.headers.get('content-type') === 'image/svg+xml' && /sandbox/.test(lr.headers.get('content-security-policy') || ''), 'logo z nagłówkiem CSP');

  // ekran sali: bez imion
  P = await host('trybSali', { tryb: 'odliczanie', zyczenia: 'Szczęśliwego Nowego Roku!' });
  let S = await get('action=sala&w=' + W);
  ok(S.ok && S.sala.tryb === 'odliczanie' && S.sala.cel && !JSON.stringify(S).includes('Ania'), 'ekran sali: odliczanie, bez imion');
  const cel = new Date(S.sala.cel);
  ok(new Intl.DateTimeFormat('pl', { timeZone: 'Europe/Warsaw', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).format(cel) === '00:00', 'domyślnie północ czasu polskiego: ' + S.sala.cel);
  ok((await host('ogloszenie', { tresc: 'Parking od strony ogrodu.' })).ev.ogloszenie.includes('Parking') && (await gs(A, 'ja')).ev.ogloszenie.includes('Parking'), 'ogłoszenie u gościa');

  // gość usuwa swoje dane
  J = await gs(D, 'usunMojeDane');
  ok(J.ok && (await gs(D, 'ja')).ok === 0, 'gość usunął swoje dane');
  ok((await sql('select count(*)::int as n from qimpreza.pytania where autor = ' + D.id))[0].n === 0, 'pytanie gościa usunięte razem z nim');

  // usunięcie wydarzenia ręcznie
  ok((await host('usunWydarzenie', { potwierdz: 'XXX' })).ok === 0, 'usunięcie wymaga przepisania kodu');
  ok((await host('usunWydarzenie', { potwierdz: W })).ok, 'gospodarz usuwa wydarzenie');
  const left = await sql(`select (select count(*) from qimpreza.goscie)::int g, (select count(*) from qimpreza.przydzialy)::int p, (select count(*) from qimpreza.pytania)::int q, (select count(*) from qimpreza.loga)::int l, (select count(*) from qimpreza.zadania)::int z`);
  ok(left[0].g === 0 && left[0].p === 0 && left[0].q === 0 && left[0].l === 0 && left[0].z === 0, 'nic nie zostało: ' + JSON.stringify(left[0]));
  ok((await gs(A, 'ja')).ok === 0, 'link gościa przestał działać');

  // usunięcie automatyczne po dacie usunięcia
  const old = (await adm('zapiszWydarzenie', { ev: { ...E, nazwa: 'Dawne', termin: local(-40 * 864e5) } })).ev.kod;
  await post({ type: 'admin', pin: PIN, w: old, op: 'dodajGoscia', imiona: ['Ewa'] });
  await fetch(BASE + '/__cleanup');
  ok((await get('action=wydarzenie&w=' + old)).ok === 0, 'wydarzenie po dacie usunięcia znika samo');
  ok((await sql(`select count(*)::int as n from qimpreza.goscie g join qimpreza.wydarzenia w on w.id = g.wydarzenie where w.nazwa = 'Dawne'`))[0].n === 0, 'goście dawnego wydarzenia usunięci');

  // limit błędnych kodów
  await fetch(BASE + '/__reset');
  for (let i = 0; i < 31; i++) await post({ type: 'gosc', w: 'ZZZZZZZZ', g: 'AAAAAAAAAAAA', op: 'ja' });
  ok(/Zbyt wiele/.test((await post({ type: 'gosc', w: 'ZZZZZZZZ', g: 'AAAAAAAAAAAA', op: 'ja' })).error), 'limit błędnych prób kodu');

  console.log(fails ? `Q Impreza API: ${fails} z ${n} sprawdzeń nie przeszło.` : `Q Impreza API: wszystkie ${n} sprawdzeń zaliczone.`);
  process.exit(fails ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
