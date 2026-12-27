// Q Regaty: test API na lokalnym Postgresie (serwer tests/supabase/serwer_qregaty.ts). Osoby i wyniki są zmyślone.
// Użycie: node tests/supabase/qregaty_test.js http://localhost:8802
const BASE = process.argv[2] || 'http://localhost:8802', PIN = '1213';
let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('  BŁĄD: ' + m); } };
const post = async (o) => (await fetch(BASE + '/exec', { method: 'POST', headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify(o) })).json();
const adm = (op, o = {}) => post({ type: 'admin', pin: PIN, op, ...o });
const S = { data_od: '2024-06-08', data_do: '2024-06-09', nazwa: 'Regaty Próbne', miejscowosc: 'Giżycko', ranga: 'PP', sternik: 'Ewa Próbna', zaloga: 'Jan Testowy,  Ola Wzorcowa, Jan Testowy', miejsce: '2', liczba_zalog: '9', wyscigi: '1,(7), dnf', punkty_pp: '88,5' };

(async () => {
  await fetch(BASE + '/__reset');
  // dostęp
  ok((await post({ type: 'admin', op: 'load' })).error === 'pin', 'bez PIN-u');
  ok((await post({ type: 'admin', op: 'load', pin: '99999999' })).error === 'pin', 'błędny PIN');
  for (const op of ['zapisz', 'usun', 'notatka', 'usunNotatke', 'miejsce', 'osoba', 'wczytaj']) ok((await post({ type: 'admin', op, pin: '88888888' })).error === 'pin' || op === 'wczytaj', 'PIN przy ' + op);
  await fetch(BASE + '/__reset');
  ok((await post({ type: 'gosc', op: 'load', pin: PIN })).error === 'unknown type', 'nie ma innych ról');
  const g = await (await fetch(BASE + '/exec?action=load')).json(); ok(!g.ok && !g.starty, 'GET nie oddaje danych');
  // start
  let r = await adm('zapisz', { start: S }), h = r.starty[0];
  ok(r.ok && h.klucz === '2024-01' && h.zaloga.length === 2 && h.wyscigi === '1, (7), DNF' && h.punkty_pp === 88.5 && h.miejsce === 2, 'zapis startu: ' + JSON.stringify(r).slice(0, 300));
  const id = r.id;
  for (const [z, w] of [[{ nazwa: ' ' }, 'nazwę'], [{ data_od: '2024-02-30' }, 'datę'], [{ data_do: '2024-06-01' }, 'wcześniejsza'], [{ miejsce: '10' }, 'większe'], [{ miejsce: '0' }, 'całkowite'], [{ miejsce: '2.5' }, 'całkowite'],
    [{ wyscigi: '1, dwa trzy cztery' }, 'Wyścigi'], [{ zrodlo: 'javascript:alert(1)' }, 'https'], [{ punkty_pp: 'dużo' }, 'Punkty']]) { const x = await adm('zapisz', { start: { ...S, ...z } }); ok(!x.ok && x.error.includes(w), 'odmowa ' + JSON.stringify(z) + ': ' + x.error); }
  r = await adm('zapisz', { id, start: { ...S, miejsce: '1' } }); ok(r.starty.length === 1 && r.starty[0].miejsce === 1 && r.starty[0].klucz === '2024-01', 'poprawka zachowuje klucz');
  r = await adm('zapisz', { id: 99999, start: S }); ok(!r.ok, 'nieistniejący start');
  // notatki
  r = await adm('notatka', { start: id, data: '2024-06-09', tresc: 'Prąd przy brzegu.\nŻagiel nr 2.', poziom: 'zaloga' }); ok(r.notatki.length === 1 && r.notatki[0].poziom === 'zaloga' && r.notatki[0].tresc.includes('\n'), 'notatka przy starcie');
  r = await adm('notatka', { data: '2024-07-01', tresc: 'Laminowanie steru.', poziom: 'wszyscy' }); ok(r.notatki.length === 2 && r.notatki[1].poziom === 'ja' && r.notatki[1].start === null, 'wpis samodzielny, nieznany poziom staje się najwęższym');
  ok(!(await adm('notatka', { data: '2024-07-01', tresc: ' ' })).ok && !(await adm('notatka', { data: '', tresc: 'x' })).ok && !(await adm('notatka', { data: '2024-07-01', tresc: 'x', start: 4444 })).ok, 'błędne notatki');
  r = await adm('notatka', { id: r.notatki[1].id, data: '2024-07-02', tresc: 'Laminowanie steru i miecza.' }); ok(r.notatki[1].data === '2024-07-02', 'poprawka notatki');
  // wczytanie pliku
  const W = [{ klucz: '2024-01', data_od: '2024-06-08', data_do: '2024-06-09', nazwa: 'Inna nazwa', akwen: 'Niegocin', zaloga: '' }, { klucz: '2023-05', data_od: '2023-08-01', nazwa: 'Regaty Dawne', zaloga: 'Jan Testowy', klasa: 'Omega Sport' }];
  r = await adm('wczytaj', { wiersze: W, proba: 1 }); ok(r.proba && r.proba.nowe === 1 && r.proba.zmienione.length === 1 && r.proba.rozne === 1, 'próba: ' + JSON.stringify(r));
  ok((await adm('load')).starty.length === 1, 'próba niczego nie zapisuje');
  r = await adm('wczytaj', { wiersze: W }); h = r.starty.find((x) => x.klucz === '2024-01');
  ok(r.starty.length === 2 && h.nazwa === 'Regaty Próbne' && h.akwen === 'Niegocin' && h.zaloga.length === 2 && h.miejsce === 1, 'uzupełnia puste, nie zmienia wpisanych');
  r = await adm('wczytaj', { wiersze: W }); ok(r.wczytano.nowe === 0 && r.wczytano.zmienione.length === 0 && r.wczytano.bez_zmian === 2, 'ponowne wczytanie nic nie zmienia');
  r = await adm('wczytaj', { wiersze: W, zastap: 1 }); h = r.starty.find((x) => x.klucz === '2024-01'); ok(h.nazwa === 'Inna nazwa' && h.zaloga.length === 2 && h.rola === 'sternik', 'zastąpienie; puste pole pliku nie kasuje');
  r = await adm('wczytaj', { wiersze: [...W.map((x) => ({ ...x, akwen: 'Nowy' })), { klucz: 'x y', data_od: '2023-01-01', nazwa: 'a' }], zastap: 1 }); ok(!r.ok && r.error.includes('wiersz 4') && (await adm('load')).starty.every((x) => x.akwen !== 'Nowy'), 'błąd w wierszu wstrzymuje całość');
  r = await adm('wczytaj', { wiersze: [{ klucz: 'n-1', data_od: '2023-01-01', nazwa: 'Cofnięta' }, { ...W[0], liczba_zalog: '0' + '1', miejsce: '1' }, { klucz: '2023-05', data_od: '2024-01-01', data_do: '2024-01-01', nazwa: 'Regaty Dawne' }], proba: 1 }); ok(r.ok, 'próba mieszana');
  ok(!(await adm('wczytaj', { wiersze: [W[1], W[1]] })).ok && !(await adm('wczytaj', { wiersze: [] })).ok, 'powtórzony klucz i pusty plik');
  const duzy = Array.from({ length: 900 }, (_, i) => ({ klucz: 'd-' + i, data_od: '2022-05-01', nazwa: 'Regaty ' + i, uwagi: 'u'.repeat(300) }));
  r = await adm('wczytaj', { wiersze: duzy, proba: 1 }); ok(r.ok && r.proba.nowe === 900, 'duży plik (ponad 250 KB)');
  // osoby
  r = await adm('osoba', { z: 'Jan Testowy', na: 'Jan Tęstowy' }); ok(r.starty.every((x) => !x.zaloga.includes('Jan Testowy') && x.zaloga.includes('Jan Tęstowy')), 'poprawa pisowni wszędzie');
  ok(!(await adm('osoba', { z: 'Jan Tęstowy', na: '' })).ok, 'pusta nazwa bez usuwania');
  r = await adm('osoba', { z: 'Jan Tęstowy', usun: 1 }); ok(!JSON.stringify(r).includes('Tęstowy'), 'usunięcie osoby');
  r = await adm('osoba', { z: 'Ewa Próbna', usun: 1 }); ok(r.starty.every((x) => x.sternik !== 'Ewa Próbna'), 'usunięcie sternika');
  // miejsca
  r = await adm('miejsce', { nazwa: 'Zatoczka', la: 53.5, lo: 20.1 }); ok(r.miejsca.length === 1 && r.miejsca[0].la === 53.5, 'miejsce');
  ok(!(await adm('miejsce', { nazwa: 'Daleko', la: 40, lo: 20 })).ok && !(await adm('miejsce', { nazwa: 'X' })).ok, 'miejsce poza mapą');
  // usuwanie i klucze przy zapisach naraz
  r = await adm('usun', { id }); ok(r.starty.length === 1 && r.notatki.length === 1, 'usunięcie startu z notatkami');
  const p = await Promise.all(Array.from({ length: 5 }, () => adm('zapisz', { start: S }))), k = (await adm('load')).starty.map((x) => x.klucz);
  ok(p.every((x) => x.ok) && new Set(k).size === k.length && k.length === 6, 'pięć zapisów naraz: ' + k + ' ' + p.map((x) => x.error || ''));
  console.log(`Q Regaty API: ${n - fails}/${n} zaliczone.`); process.exit(fails ? 1 : 0);
})();
