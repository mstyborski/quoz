// Q Koło: test kontraktu API na lokalnym serwerze (tests/supabase/serwer_qkolo.ts).
// Sprawdza: konta i logowanie kodem, wygaśnięcie i usunięcie po okresie przechowywania, zadania i import z tekstu,
// sprawdzanie odpowiedzi, pytanie na tablicy (ocena dopiero po zamknięciu), wskazówki, rozwiązania odsłaniane przez
// prowadzącego, tablicę bez imion i kluczy, slajdy jako obrazy odsłaniane stopniowo, wykład do czytania, zadania ukryte do odsłonięcia, eksport i usunięcie danych ucznia.
// Użycie: node tests/supabase/qkolo_test.js http://localhost:8800
const BASE = process.argv[2] || 'http://localhost:8800';
const PIN = '1213';
let fails = 0, n = 0;
function ok(c, m) { n++; if (!c) { fails++; console.log('  BŁĄD: ' + m); } }
async function post(o) { const r = await fetch(BASE + '/exec', { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(o) }); return r.json(); }
async function get(q) { const r = await fetch(BASE + '/exec?' + q); return r.json(); }
const adm = (op, o = {}) => post({ type: 'admin', pin: PIN, op, ...o });
let uidN = 0; const uid = () => 'u' + Date.now().toString(36) + (uidN++);
const day = (d) => new Date(Date.now() + d * 864e5).toISOString().slice(0, 10);

(async () => {
  await fetch(BASE + '/__reset');
  ok((await adm('load', { pin: '0000' })).error === 'pin', 'błędny PIN odrzucony');
  ok((await adm('group', { id: 'sp', nazwa: 'Szkoła podstawowa', wygasa: day(100) })).ok, 'grupa SP');
  ok((await adm('group', { id: 'SPP', nazwa: 'Szkoła ponadpodstawowa' })).ok, 'grupa SPP');
  const cfg = await get('action=config');
  ok(cfg.groups.map((g) => g.id).join() === 'SP,SPP', 'config: grupy ' + JSON.stringify(cfg.groups));

  const add = await adm('addStudents', { grupa: 'SP', names: ['Ala Kowalska', 'Bartek Nowak', 'Celina'] });
  ok(add.ok && add.added.length === 3 && /^[A-Z2-9]{3}-[A-Z2-9]{3}$/.test(add.added[0].code), 'dodanie uczniów');
  const [A, B, C] = add.added.map((x) => x.code);
  const addP = await adm('addStudents', { grupa: 'SPP', names: ['Dawid'] });
  const D = addP.added[0].code;

  // wejście z listy: kod grupy, wybór z listy, PIN ustawiany przy pierwszym wejściu
  let G = (await adm('load')).groups.find((g) => g.id === 'SP');
  ok(/^[A-Z2-9]{6}$/.test(G.wejscie), 'grupa dostaje kod wejścia');
  ok((await post({ type: 'lista', grupa: 'SP', wejscie: 'ZZZZZZ' })).ok === 0, 'lista bez kodu grupy niedostępna');
  ok((await post({ type: 'lista', grupa: 'SPP', wejscie: G.wejscie })).ok === 0, 'kod innej grupy nie działa');
  let li = await post({ type: 'lista', grupa: 'sp', wejscie: G.wejscie.slice(0, 3) + '-' + G.wejscie.slice(3) });
  ok(li.ok && li.students.map((x) => x.n).join() === 'Ala K.,Bartek N.,Celina' && li.students.every((x) => !x.pin), 'lista: imię i inicjał ' + JSON.stringify(li.students));
  ok(!JSON.stringify(li).includes(A) && !JSON.stringify(li).includes('Kowalska'), 'lista bez kodów i nazwisk');
  const ia = li.students[0].id;
  ok((await post({ type: 'wejdz', grupa: 'SP', wejscie: G.wejscie, id: ia, pin: '12' })).ok === 0, 'za krótki PIN');
  const w1 = await post({ type: 'wejdz', grupa: 'SP', wejscie: G.wejscie, id: ia, pin: '4821' });
  ok(w1.ok && w1.nowy && w1.code === A, 'pierwsze wejście ustawia PIN i daje kod');
  ok((await post({ type: 'lista', grupa: 'SP', wejscie: G.wejscie })).students[0].pin, 'lista wie, że PIN jest ustawiony');
  ok((await post({ type: 'wejdz', grupa: 'SP', wejscie: G.wejscie, id: ia, pin: '1111' })).error === 'Błędny PIN.', 'zły PIN');
  ok((await post({ type: 'wejdz', grupa: 'SP', wejscie: G.wejscie, id: ia, pin: '4821' })).code === A, 'ponowne wejście PIN-em');
  ok((await post({ type: 'wejdz', grupa: 'SPP', wejscie: (await adm('load')).groups.find((g) => g.id === 'SPP').wejscie, id: ia, pin: '4821' })).ok === 0, 'uczeń spoza grupy');
  let Lp = await adm('load');
  ok(Lp.students.find((x) => x.code === A).pin && !Lp.students.find((x) => x.code === B).pin, 'panel widzi, kto ustawił PIN');
  await adm('setStudent', { code: A, resetPin: 1 });
  ok(!(await post({ type: 'lista', grupa: 'SP', wejscie: G.wejscie })).students[0].pin, 'zerowanie PIN-u');
  ok((await post({ type: 'wejdz', grupa: 'SP', wejscie: G.wejscie, id: ia, pin: '7777' })).nowy, 'nowy PIN po wyzerowaniu');
  await adm('group', { id: 'SP', nazwa: 'Szkoła podstawowa', wygasa: day(100), wejscie: 'nowy' });
  ok((await post({ type: 'lista', grupa: 'SP', wejscie: G.wejscie })).ok === 0, 'stary kod grupy po zmianie nie działa');
  G = (await adm('load')).groups.find((g) => g.id === 'SP');

  // spotkanie i zadania
  const m = await adm('meeting', { grupa: 'SP', nr: 2, dzien: day(1), temat: 'Podzielność' });
  ok(m.ok && m.id, 'spotkanie');
  const t1 = await adm('task', { spotkanie: m.id, tytul: 'Suma cyfr', tresc: 'Ile cyfr ma najmniejsza liczba o sumie cyfr $2026$?', typ: 'liczba', klucz: '226',
    wskazowki: ['Ile wnosi jedna cyfra?', 'Podziel przez 9.'], rozwiazanie: 'Potrzeba $226$ cyfr.' });
  const t2 = await adm('task', { spotkanie: m.id, tytul: 'Reszta', tresc: 'Jaką resztę daje $2026$ przy dzieleniu przez $9$?', typ: 'wybor', opcje: ['0', '1', '2'], klucz: 'b' });
  ok(t1.ok && t2.ok, 'zadania ' + JSON.stringify([t1, t2]));
  ok((await adm('task', { spotkanie: m.id, tresc: 'x', typ: 'wybor', opcje: ['a', 'b'], klucz: 'C' })).ok === 0, 'klucz spoza opcji odrzucony');
  const imp = await adm('import', { spotkanie: m.id, text: '## Kwadraty\nCzy liczba z $300$ jedynek i zer może być kwadratem?\nWskazówka: Policz sumę cyfr.\nciąg dalszy wskazówki\nPoziom: 3\nRozwiązanie: Nie, bo $3\\mid m^2$, ale $9\\nmid m^2$.\n\n## Ułamek\nIle to $\\frac{1}{2}+\\frac14$?\nOdpowiedź: 3/4; 0,75\n' });
  ok(imp.ok && imp.n === 2, 'import z tekstu ' + JSON.stringify(imp));
  const bad = await adm('import', { spotkanie: m.id, text: 'wstęp\n## A\nA) x\nB) y\nOdpowiedź: D\n' });
  ok(bad.ok === 0 && bad.errors.length === 3, 'import z błędami odrzucony ' + JSON.stringify(bad.errors));

  let L = await adm('load');
  const tasks = L.meetings[0].tasks;
  ok(tasks.length === 4 && tasks[2].tytul === 'Kwadraty' && tasks[2].poziom === 3 && tasks[2].wskazowki[0] === 'Policz sumę cyfr.\nciąg dalszy wskazówki' && tasks[3].typ === 'liczba', 'zadania po imporcie');
  ok(tasks[1].klucz === 'B', 'klucz wyboru wielkimi literami');

  // logowanie ucznia
  ok((await post({ type: 'login', code: 'ZZZ-ZZZ' })).ok === 0, 'nieznany kod');
  let s = await post({ type: 'login', code: A.toLowerCase().replace('-', '') });
  ok(s.ok && s.name === 'Ala Kowalska' && s.meetings.length === 0, 'logowanie; zamknięte spotkanie niewidoczne');
  ok(!JSON.stringify(s).includes('226'), 'uczeń nie widzi klucza');

  // odsłonięte spotkanie bez pracy własnej: nowe zadania są ukryte
  ok(tasks.every((t) => t.ukryte), 'nowe zadania ukryte');
  await adm('meeting', { id: m.id, nr: 2, dzien: day(1), temat: 'Podzielność', otwarte: true });
  s = await post({ type: 'stan', code: A, full: 1 });
  ok(s.meetings.length === 1 && s.meetings[0].tasks.length === 0 && !JSON.stringify(s).includes('Suma cyfr'), 'spotkanie widoczne, zadania jeszcze nie');
  // kalendarz: godziny, miejsce i uwagi; przełącznik widoczności ich nie kasuje; ukryte spotkanie bez tematu
  ok((await adm('meeting', { id: m.id, nr: 2, dzien: day(1), temat: 'Podzielność', otwarte: true, od: '12:00', do: '10:00' })).ok === 0, 'koniec przed początkiem');
  await adm('meeting', { id: m.id, nr: 2, dzien: day(1), temat: 'Podzielność', otwarte: true, od: '10:00', do: '12:30', miejsce: 'sala 209', uwagi: 'Wyjątkowo w sali 209' });
  await adm('meeting', { id: m.id, nr: 2, dzien: day(1), temat: 'Podzielność', otwarte: true });
  const m3 = await adm('meeting', { grupa: 'SP', nr: 3, dzien: day(8), temat: 'Tajny temat', od: '9:30', do: '12:00' });
  s = await post({ type: 'stan', code: A, full: 1 });
  const k2 = s.kalendarz.find((k) => k.nr === 2), k3 = s.kalendarz.find((k) => k.nr === 3);
  ok(k2 && k2.od === '10:00' && k2.do === '12:30' && k2.miejsce === 'sala 209' && k2.uwagi.includes('209') && k2.temat === 'Podzielność', 'kalendarz: spotkanie z godzinami ' + JSON.stringify(s.kalendarz));
  ok(k3 && k3.od === '09:30' && k3.temat === '' && !JSON.stringify(s).includes('Tajny'), 'kalendarz: ukryte spotkanie bez tematu');
  ok((await adm('load')).meetings.find((x) => x.id === m.id).miejsce === 'sala 209', 'panel: pola kalendarza');
  await adm('delMeeting', { id: m3.id });
  // praca własna: otwiera spotkanie i odsłania zadania
  ok((await adm('live', { grupa: 'SP', tryb: 'praca', spotkanie: m.id })).ok, 'praca własna');
  s = await post({ type: 'stan', code: A, v: 0 });
  ok(s.meetings.length === 1 && s.meetings[0].tasks.length === 4 && s.live.tryb === 'praca', 'spotkanie widoczne w pracy własnej');
  const txt = JSON.stringify(s);
  ok(!txt.includes('"klucz"') && !txt.includes('Potrzeba'), 'bez klucza i nieodsłoniętego rozwiązania');
  ok((await post({ type: 'stan', code: A, v: s.v })).same === 1, 'odpytywanie bez zmian jest tanie');
  const sD = await post({ type: 'login', code: D });
  ok(sD.meetings.length === 0, 'uczeń innej grupy nie widzi spotkania');
  ok((await post({ type: 'odp', code: D, task: t1.id, a: '226', uid: uid() })).ok === 0, 'uczeń innej grupy nie odpowie');

  let r = await post({ type: 'odp', code: A, task: t1.id, a: ' 226 ', uid: uid() });
  ok(r.ok && r.wynik === true, 'odpowiedź poprawna w pracy własnej');
  r = await post({ type: 'odp', code: B, task: t1.id, a: '225', uid: uid() });
  ok(r.ok && r.wynik === false, 'odpowiedź błędna');
  r = await post({ type: 'odp', code: B, task: tasks[3].id, a: '0,75', uid: uid() });
  ok(r.wynik === true, 'ułamek dziesiętny z przecinkiem');
  r = await post({ type: 'odp', code: C, task: tasks[3].id, a: '6/8', uid: uid() });
  ok(r.wynik === true, 'ułamek zwykły');
  ok((await post({ type: 'odp', code: A, task: t2.id, a: 'D', uid: uid() })).ok === 0, 'litera spoza opcji');
  const u1 = uid();
  r = await post({ type: 'wsk', code: B, task: t1.id, uid: u1 });
  ok(r.ok && r.n === 1 && r.hint === 'Ile wnosi jedna cyfra?', 'pierwsza wskazówka');
  await post({ type: 'wsk', code: B, task: t1.id, uid: u1 });   // ponowne wysłanie niczego nie dubluje
  r = await post({ type: 'wsk', code: B, task: t1.id, uid: uid() });
  ok(r.n === 2, 'druga wskazówka');
  ok((await post({ type: 'wsk', code: B, task: t1.id, uid: uid() })).ok === 0, 'nie ma trzeciej wskazówki');
  await post({ type: 'gotowe', code: A, task: t1.id, uid: uid() });
  await post({ type: 'pomoc', code: B, task: t1.id, on: true, uid: uid() });
  s = await post({ type: 'stan', code: B, full: 1 });
  ok(s.me[t1.id].h === 2 && s.me[t1.id].hints.length === 2 && s.me[t1.id].help === true && s.me[t1.id].ok === false, 'postęp ucznia ' + JSON.stringify(s.me[t1.id]));

  // tablica w pracy własnej: liczby bez imion
  let b = await get('action=board&g=SP');
  ok(b.ok && b.tryb === 'praca' && b.zadania[0].gotowe === 1 && b.zadania[0].pomoc === 1, 'tablica: postęp pracy własnej ' + JSON.stringify(b.zadania));
  ok(!JSON.stringify(b).match(/Ala|Bartek|Celina|226|"kod"/), 'tablica bez imion, kodów i kluczy');

  // panel: postępy z imionami
  const P = await adm('postepy', { grupa: 'SP', spotkanie: m.id });
  const pa = P.students.find((x) => x.code === A), pb = P.students.find((x) => x.code === B);
  ok(P.ok && pa.name === 'Ala Kowalska' && pa.cells[0].done && pa.cells[0].ok === true && pb.cells[0].h === 2 && pb.cells[0].help, 'postępy w panelu');

  // pytanie na tablicy: ocena po zamknięciu
  ok((await adm('live', { grupa: 'SP', tryb: 'pytanie', zadanie: t2.id })).ok, 'pytanie na tablicy');
  r = await post({ type: 'odp', code: A, task: t2.id, a: 'B', uid: uid() });
  ok(r.wynik === 'czeka', 'ocena czeka na zamknięcie');
  await post({ type: 'odp', code: B, task: t2.id, a: 'A', uid: uid() });
  await post({ type: 'odp', code: C, task: t2.id, a: 'B', uid: uid() });
  s = await post({ type: 'stan', code: A, full: 1 });
  ok(s.me[t2.id].ok === 'czeka' && s.liveTask && s.liveTask.id === t2.id, 'stan: ocena ukryta');
  b = await get('action=board&g=SP');
  ok(b.zadanie && b.stat.n === 3 && b.stat.rozklad === undefined && !('klucz' in b.zadanie), 'tablica: tylko liczba odpowiedzi przed zamknięciem');
  await adm('live', { grupa: 'SP', tryb: 'pytanie', zadanie: t2.id, otwarte: false, wyniki: true });
  ok((await post({ type: 'odp', code: A, task: t2.id, a: 'A', uid: uid() })).ok === 0, 'zamknięte pytanie nie przyjmuje odpowiedzi');
  b = await get('action=board&g=SP');
  ok(b.stat.dobrze === 2 && b.stat.rozklad.join() === '1,2,0' && b.stat.klucz === 'B', 'tablica: rozkład po zamknięciu ' + JSON.stringify(b.stat));
  s = await post({ type: 'stan', code: A, full: 1 });
  ok(s.me[t2.id].ok === true, 'uczeń widzi ocenę po zamknięciu');

  // rozwiązania odsłania prowadzący
  ok((await post({ type: 'rozw', code: A, task: t1.id, uid: uid() })).ok === 0, 'ukryte rozwiązanie nie otwiera się');
  await adm('reveal', { id: t1.id, on: true });
  s = await post({ type: 'stan', code: A, full: 1 });
  ok(s.meetings[0].tasks[0].rz === 1 && s.meetings[0].tasks[0].rozw === '', 'odsłonięte rozwiązanie czeka na otwarcie');
  r = await post({ type: 'rozw', code: A, task: t1.id, uid: uid() });
  ok(r.ok && r.rozw === 'Potrzeba $226$ cyfr.', 'uczeń otwiera rozwiązanie');
  s = await post({ type: 'stan', code: A, full: 1 });
  ok(s.meetings[0].tasks[0].rozw === 'Potrzeba $226$ cyfr.', 'otwarte rozwiązanie zostaje widoczne');
  await adm('reveal', { spotkanie: m.id, on: false });
  s = await post({ type: 'stan', code: A, full: 1 });
  ok(s.meetings[0].tasks.every((t) => !t.rozw && !t.rz), 'rozwiązania znów ukryte');

  // rozwiązanie na żądanie i sposób rozwiązania w panelu (samodzielnie / ze wskazówkami / po rozwiązaniu)
  await adm('reveal', { id: t1.id, on: 'z' });
  b = await get('action=board&g=SP');
  ok(!JSON.stringify(b).includes('Potrzeba'), 'rozwiązanie na żądanie nie trafia na tablicę');
  ok((await post({ type: 'rozw', code: C, task: t1.id, uid: uid() })).ok, 'rozwiązanie na żądanie');
  await post({ type: 'rozw', code: C, task: t1.id, uid: uid() });   // drugie otwarcie nie dubluje zapisu
  await post({ type: 'odp', code: C, task: t1.id, a: '226', uid: uid() });
  await post({ type: 'odp', code: B, task: t1.id, a: '226', uid: uid() });
  const Q = await adm('postepy', { grupa: 'SP', spotkanie: m.id });
  const j = (k) => Q.students.find((x) => x.code === k).cells[0].j;
  ok(j(A).s === 'sam' && j(A).w === 'dom' && j(B).s === 'wsk' && j(B).hs === 2 && j(C).s === 'rozw' && j(C).r === true && j(A).r === true, 'sposób rozwiązania ' + JSON.stringify([j(A), j(B), j(C)]));
  const Z = await adm('zestawienie', { grupa: 'SP' });
  const zr = (n) => Z.rows.find((x) => x.name === n);
  ok(Z.ok && zr('Ala Kowalska').sam >= 1 && zr('Celina').rozw === 1 && zr('Celina').otw === 1, 'zestawienie postępów ' + JSON.stringify(Z.rows.slice(0, 3)));

  // slajdy: obrazy, odsłaniane stopniowo; bez pliku do pobrania
  const png = Buffer.from('89504e470d0a1a0a0000000d4948445200000001000000010806000000', 'hex');
  const pz = await adm('prez', { spotkanie: m.id, nazwa: 'Podzielność – slajdy' });
  ok(pz.ok, 'prezentacja');
  ok((await adm('slajd', { prezentacja: pz.id, nr: 1, b64: Buffer.from('nie obraz').toString('base64') })).ok === 0, 'tylko obrazy');
  for (const nr of [1, 2, 3]) ok((await adm('slajd', { prezentacja: pz.id, nr, b64: png.toString('base64'), szer: 1600, wys: 900 })).ok, 'slajd ' + nr);
  s = await post({ type: 'stan', code: A, full: 1 });
  ok(s.meetings[0].slides.length === 0, 'nieodsłonięta prezentacja niewidoczna');
  ok((await post({ type: 'slajdy', code: A, id: pz.id })).ok === 0, 'brak przepustki do nieodsłoniętych slajdów');
  await adm('prezSet', { id: pz.id, widoczne: 2 });
  s = await post({ type: 'stan', code: A, full: 1 });
  ok(s.meetings[0].slides[0].n === 2 && s.meetings[0].slides[0].z === 3, 'odsłonięte 2 z 3 slajdów');
  ok((await post({ type: 'slajdy', code: D, id: pz.id })).ok === 0, 'uczeń innej grupy nie dostanie slajdów');
  const st = await post({ type: 'slajdy', code: A, id: pz.id });
  let fr = await fetch(BASE + '/exec?action=slajd&t=' + st.t + '&n=2');
  ok(fr.status === 200 && fr.headers.get('content-type') === 'image/png' && Buffer.from(await fr.arrayBuffer()).equals(png), 'obraz slajdu 2');
  ok((await fetch(BASE + '/exec?action=slajd&t=' + st.t + '&n=3')).status === 404, 'slajd 3 jeszcze ukryty');
  const at = await adm('prezToken', { id: pz.id });
  ok((await fetch(BASE + '/exec?action=slajd&t=' + at.t + '&n=3')).status === 200, 'prowadzący widzi wszystkie slajdy');
  ok((await fetch(BASE + '/exec?action=slajd&t=' + 'a'.repeat(48) + '&n=1')).status === 404, 'zła przepustka');
  await adm('prezSet', { id: pz.id, widoczne: 99 });
  ok((await fetch(BASE + '/exec?action=slajd&t=' + st.t + '&n=3')).status === 200, 'odsłonięcie wszystkich (najwyżej liczba slajdów)');
  // wykład do czytania: ukryty po wgraniu, odsłaniany przez prowadzącego, treść tylko na żądanie i tylko po zmianie
  const big = '# Wykład\n\n## Akt 1 {#akt-1}\n\n' + 'Tekst $a\\equiv b\\pmod m$. '.repeat(12000);   // ok. 350 kB, więcej niż zwykłe żądanie
  ok((await adm('wyklad', { spotkanie: m.id, tytul: 'Wykład', tresc: '  ' })).ok === 0, 'pusty wykład odrzucony');
  const wk = await adm('wyklad', { spotkanie: m.id, tytul: 'Wykład i zadania', tresc: big });
  ok(wk.ok, 'wgranie dużego wykładu ' + JSON.stringify(wk).slice(0, 120));
  ok((await adm('wyklad', { spotkanie: m.id, tytul: 'x', tresc: 'y'.repeat(4 * 1024 * 1024 + 1) })).ok === 0, 'wykład ponad 4 MB odrzucony');
  L = await adm('load');
  const lw = L.meetings.find((x) => x.id === m.id).wyklady;
  ok(lw.length === 1 && lw[0].widoczny === false && lw[0].dl === big.length && !('tresc' in lw[0]), 'panel: lista wykładów bez treści ' + JSON.stringify(lw));
  s = await post({ type: 'stan', code: A, full: 1 });
  ok(s.meetings[0].wyklady.length === 0, 'ukryty wykład niewidoczny');
  ok((await post({ type: 'wyklad', code: A, id: wk.id })).ok === 0, 'ukryty wykład niedostępny');
  ok((await adm('wyklad', { id: wk.id, widoczny: true })).ok, 'odsłonięcie wykładu');
  s = await post({ type: 'stan', code: A, full: 1 });
  const sw = s.meetings[0].wyklady;
  ok(sw.length === 1 && sw[0].tytul === 'Wykład i zadania' && sw[0].z > 0 && !('tresc' in sw[0]), 'uczeń widzi wykład na liście ' + JSON.stringify(sw));
  let rw = await post({ type: 'wyklad', code: A, id: wk.id });
  ok(rw.ok && rw.tresc === big && rw.z === sw[0].z, 'uczeń pobiera treść');
  rw = await post({ type: 'wyklad', code: A, id: wk.id, z: sw[0].z });
  ok(rw.ok && rw.same && !rw.tresc, 'ta sama wersja: bez treści');
  ok((await post({ type: 'wyklad', code: D, id: wk.id })).ok === 0, 'uczeń innej grupy nie dostanie wykładu');
  ok((await adm('wyklad', { id: wk.id, tresc: '# Nowa wersja' })).ok, 'zamiana treści');
  rw = await post({ type: 'wyklad', code: A, id: wk.id, z: sw[0].z });
  ok(rw.ok && rw.tresc === '# Nowa wersja' && rw.z !== sw[0].z, 'nowa wersja po zmianie');
  ok((await adm('wykladGet', { id: wk.id })).tresc === '# Nowa wersja', 'podgląd prowadzącego');
  const pvw = await adm('podglad', { grupa: 'SP', s: { type: 'wyklad', id: wk.id } });
  ok(pvw.ok && pvw.tresc === '# Nowa wersja', 'widok ucznia w panelu: wykład');
  ok((await adm('wyklad', { id: wk.id, widoczny: false })).ok && (await post({ type: 'wyklad', code: A, id: wk.id })).ok === 0, 'ponowne ukrycie');
  ok((await adm('delWyklad', { id: wk.id })).ok && (await adm('delWyklad', { id: wk.id })).ok === 0, 'usunięcie wykładu');
  ok((await post({ type: 'wyklad', code: A, id: 0 })).ok === 0, 'nieistniejący wykład');
  ok((await adm('wyklad', { pin: '0000', spotkanie: m.id, tresc: 'x' })).error === 'pin', 'wykład tylko z PIN-em');

  // zadanie ukryte do odsłonięcia
  await adm('hide', { id: tasks[3].id, on: true });
  s = await post({ type: 'stan', code: A, full: 1 });
  ok(s.meetings[0].tasks.length === 3 && !s.meetings[0].tasks.some((t) => t.id === tasks[3].id), 'ukryte zadanie niewidoczne');
  ok((await post({ type: 'odp', code: A, task: tasks[3].id, a: '3/4', uid: uid() })).ok === 0, 'ukryte zadanie nie przyjmuje odpowiedzi');
  await adm('hide', { id: tasks[3].id, on: false });

  // podgląd prowadzącego: widok ucznia grupy bez konta i bez zapisu
  const evBefore = (await (await fetch(BASE + '/__sql?q=' + encodeURIComponent('select count(*)::int as n from qkolo.zdarzenia'))).json());
  const pv = await adm('podglad', { grupa: 'SP', s: { type: 'login' } });
  ok(pv.ok && pv.podglad && pv.meetings.length >= 1 && Object.keys(pv.me).length === 0, 'podgląd: widok ucznia bez postępów');
  const pvt = pv.meetings[0].tasks[0];
  const po = await adm('podglad', { grupa: 'SP', s: { type: 'odp', task: pvt.id, a: '226', uid: uid() } });
  ok(po.ok && 'wynik' in po, 'podgląd: odpowiedź sprawdzona ' + JSON.stringify(po));
  const pw = await adm('podglad', { grupa: 'SP', s: { type: 'wsk', task: t1.id, n: 1, uid: uid() } });
  ok(pw.ok === 1 && pw.n === 2 || pw.ok === 0, 'podgląd: wskazówka liczona z przeglądarki ' + JSON.stringify(pw));
  const evAfter = (await (await fetch(BASE + '/__sql?q=' + encodeURIComponent('select count(*)::int as n from qkolo.zdarzenia'))).json());
  ok(JSON.stringify(evBefore) === JSON.stringify(evAfter), 'podgląd niczego nie zapisuje ' + JSON.stringify([evBefore, evAfter]));
  ok((await adm('podglad', { grupa: 'SP', pin: '0000', s: { type: 'login' } })).error === 'pin', 'podgląd tylko z PIN-em');
  ok((await adm('podglad', { grupa: 'SP', s: { type: 'admin' } })).ok === 0, 'podgląd tylko dla żądań ucznia');

  // wyniki testu: z pliku i wprost z Q Testu; uczeń widzi tylko swój wynik po odsłonięciu, bez poprawnych odpowiedzi
  const q = (x) => fetch(BASE + '/__sql?q=' + encodeURIComponent(x)).then((r) => r.json());
  let ti = await adm('testImport', { spotkanie: m.id, nazwa: 'Test wejścia', rows: [
    { alb: 'ALAKOWALSKA', name: 'Ala Kowalska', pkt: 3, maks: 4, p: [1, 1, 0, 1] },
    { alb: 'BARTN', name: 'Bartłomiej N.', pkt: 2, maks: 4, p: [1, 0, 1, null] }] });
  ok(ti.ok && ti.n === 1 && ti.miss.length === 1 && ti.miss[0].name === 'Bartłomiej N.', 'wyniki z pliku, nieznane nazwisko do przypisania ' + JSON.stringify(ti));
  ti = await adm('testImport', { spotkanie: m.id, nazwa: 'Test wejścia', rows: [{ alb: 'BARTN', name: 'Bartłomiej N.', pkt: 2, maks: 4, p: [1, 0, 1, null] }], przypisz: { BARTN: B } });
  ok(ti.ok && ti.n === 1 && !ti.miss.length, 'ręczne przypisanie');
  s = await post({ type: 'stan', code: A, full: 1 });
  ok(!JSON.stringify(s).includes('Test wejścia'), 'wyniki ukryte do odsłonięcia');
  await adm('testShow', { id: ti.id, on: true });
  s = await post({ type: 'stan', code: A, full: 1 });
  const wA = s.meetings[0].wyniki;
  ok(wA.length === 1 && wA[0].pkt === 3 && wA[0].poz.join() === '1,1,0,1' && !JSON.stringify(s).includes('Bartłomiej'), 'uczeń widzi tylko swój wynik ' + JSON.stringify(wA));
  L = await adm('load');
  ok(L.meetings[0].testy[0].ile === 2 && L.meetings[0].testy[0].sr === 2.5, 'panel: liczba wyników i średnia ' + JSON.stringify(L.meetings[0].testy));
  await q("insert into qtest.testy (skrot, sesja) values ('kolosp', 's1') on conflict do nothing");
  await q("insert into qtest.proby (id, test, sesja, alb, imie, tok, start, total, pos, pts, max, stan) values ('x1', 'kolosp', 's1', 'ALAKOWALSKA', 'Ala Kowalska', 't', now(), 60, '[{\"got\":1},{\"got\":0}]', 1, 2, 'done')");
  ti = await adm('testImport', { spotkanie: m.id, nazwa: 'Test z bazy', skrot: 'kolosp' });
  ok(ti.ok && ti.n === 1, 'wyniki wprost z Q Testu ' + JSON.stringify(ti));
  ok((await adm('testImport', { spotkanie: m.id, skrot: 'brak' })).ok === 0, 'nieznany test Q Testu');
  ok((await adm('testDel', { id: ti.id })).ok, 'usunięcie wyników testu');

  // ogłoszenia: dla jednej lub wszystkich grup, z datą ważności, usuwanie
  ok((await adm('ogloszenie', { grupy: ['SP'], tresc: '  ' })).ok === 0, 'ogłoszenie bez treści');
  ok((await adm('ogloszenie', { grupy: ['XX'], tresc: 'a' })).ok === 0, 'ogłoszenie dla nieznanej grupy');
  ok((await adm('ogloszenie', { grupy: ['SP'], tresc: 'a', wygasa: day(-1) })).ok === 0, 'data ważności w przeszłości');
  const v0 = (await post({ type: 'stan', code: A, full: 1 })).v;
  let og = await adm('ogloszenie', { grupy: ['SP', 'SPP'], tresc: 'Jutro zaczynamy **15 minut** później.', wygasa: day(1) });
  ok(og.ok && og.n === 2, 'ogłoszenie dla obu grup ' + JSON.stringify(og));
  await adm('ogloszenie', { grupa: 'SPP', tresc: 'Tylko SPP' });
  s = await post({ type: 'stan', code: A, v: v0 });
  ok(s.ok && !s.same && s.ogloszenia.length === 1 && s.ogloszenia[0].tresc.includes('15 minut') && s.ogloszenia[0].wygasa === day(1), 'uczeń widzi ogłoszenie swojej grupy ' + JSON.stringify(s.ogloszenia));
  L = await adm('load');
  ok(L.ogloszenia.length === 3 && L.ogloszenia.every((o) => o.aktywne), 'panel: lista ogłoszeń');
  await q("update qkolo.ogloszenia set wygasa = current_date - 1 where grupa = 'SP'");
  ok((await post({ type: 'stan', code: A, full: 1 })).ogloszenia.length === 0, 'wygasłe ogłoszenie znika u ucznia');
  ok((await adm('load')).ogloszenia.some((o) => !o.aktywne), 'panel: wygasłe oznaczone');
  const osp = (await adm('load')).ogloszenia.find((o) => o.grupa === 'SP');
  ok((await adm('delOgloszenie', { id: osp.id })).ok && (await adm('load')).ogloszenia.length === 2, 'usunięcie ogłoszenia');
  ok((await adm('delOgloszenie', { id: osp.id })).ok === 0, 'ponowne usunięcie');

  // ruch (anonimowo) i obecność z danych aplikacji
  const T0 = (await adm('load')).today;
  let R = await adm('ruch', { grupa: 'SP' });
  const wej = R.rows.reduce((a, r) => a + r.n, 0);
  ok(R.ok && wej >= 1 && R.rows.every((r) => !('kod' in r) && !('imie' in r)), 'ruch: wejścia bez danych uczniów ' + JSON.stringify(R.rows));
  await adm('podglad', { grupa: 'SP', s: { type: 'login' } });
  await post({ type: 'login', code: A });
  R = await adm('ruch', { grupa: 'SP' });
  ok(R.rows.reduce((a, r) => a + r.n, 0) === wej + 1, 'ruch: podgląd prowadzącego się nie liczy');
  const mo = await adm('meeting', { grupa: 'SP', nr: 9, dzien: T0, temat: 'Dziś' });
  let O = await adm('obecnosc', { spotkanie: mo.id });
  const oA = O.rows.find((x) => x.code === A);
  ok(O.ok && oA.obecny && oA.auto && oA.wej && oA.reczne === null, 'obecność z aplikacji ' + JSON.stringify(oA));
  ok((await adm('obecnoscSet', { spotkanie: mo.id, code: A, obecny: false })).ok, 'poprawka ręczna');
  O = await adm('obecnosc', { spotkanie: mo.id });
  ok(O.rows.find((x) => x.code === A).obecny === false && O.rows.find((x) => x.code === A).reczne === false, 'poprawka ma pierwszeństwo');
  let F = await adm('frekwencja', { grupa: 'SP' });
  const fo = F.meetings.find((x) => x.id === mo.id);
  ok(F.ok && fo && fo.wszyscy === O.rows.length && fo.obecni === O.rows.filter((x) => x.obecny).length, 'frekwencja ' + JSON.stringify(F.meetings));
  await adm('obecnoscSet', { spotkanie: mo.id, code: A, obecny: null });
  ok((await adm('obecnosc', { spotkanie: mo.id })).rows.find((x) => x.code === A).obecny === true, 'przywrócenie z aplikacji');
  ok((await adm('obecnoscSet', { spotkanie: mo.id, code: 'XXX-999', obecny: true })).ok === 0, 'obecność: obcy kod');
  ok((await adm('ruch', { grupa: 'SP', pin: '0000' })).error === 'pin', 'ruch tylko z PIN-em');
  await adm('delMeeting', { id: mo.id });

  // eksport, wygaśnięcie i usunięcie
  const ex = await adm('exportStudent', { code: B });
  ok(ex.ok && ex.data.imie === 'Bartek Nowak' && ex.data.zdarzenia.length >= 5, 'eksport danych ucznia');
  await adm('setStudent', { code: C, wygasa: day(-1) });
  ok(/wygasło/.test((await post({ type: 'login', code: C })).error), 'wygasłe konto nie loguje się');
  await adm('setStudent', { code: C, wygasa: day(-31) });
  ok((await (await fetch(BASE + '/__cleanup')).json()).n === 1, 'usunięcie po 30 dniach');
  L = await adm('load');
  ok(L.students.length === 3 && !L.students.find((x) => x.code === C), 'uczeń usunięty');
  await adm('setStudent', { code: B, on: false });
  ok((await post({ type: 'login', code: B })).ok === 0, 'wyłączony uczeń');
  ok((await adm('delStudent', { code: B })).ok && (await adm('load')).students.length === 2, 'usunięcie ucznia');
  ok((await adm('delGroup', { id: 'SPP' })).ok === 0, 'grupa z uczniami zostaje');
  ok((await adm('moveTask', { id: t2.id, dir: -1 })).ok && (await adm('load')).meetings[0].tasks[0].id === t2.id, 'przestawienie zadania');

  console.log(`Q Koło API: ${n - fails}/${n} sprawdzeń`);
  process.exit(fails ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
