// Q Fiszki: powtórki pod termin kolokwium (examNext, termList) bez bazy danych.
// Użycie: deno run --allow-env --allow-read tests/supabase/qfiszki_terminy_test.ts
import { examNext, termList } from '../../supabase/functions/qfiszki/app.ts';
let bad = 0;
const ok = (c: boolean, m: string) => { console.log((c ? 'ok   ' : 'BŁĄD ') + m); if (!c) bad++; };
const T = termList([{ name: 'Kolokwium 2', date: '2027-01-20', decks: ['ARiZ / *'] }, { name: 'zły', date: '20.01', decks: ['X'] }, { name: 'K1', date: '2027-01-10', decks: ['AM3 / W8'] }]);
ok(T.length === 2 && T[0].name === 'K1', 'termList: odrzuca zły dzień, sortuje po dacie');
const p = (id: string, next: string, last: string) => ({ id, deck: '', box: 4, next, n: 3, bad: 0, last: new Date(last + 'T12:00:00Z'), sid: '' });
const td = '2027-01-12';
const caps = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'].map((id) => examNext(p(id, '2027-02-15', '2027-01-02'), 'ARiZ / KP5', T, td));
ok(caps.every((x) => x >= '2027-01-17' && x <= '2027-01-19') && new Set(caps).size > 1, 'plan po kolokwium: powrót w jednym z trzech dni przed kolokwium, karty rozłożone ' + caps.join(' '));
ok(examNext(p('a', '2027-01-15', '2027-01-02'), 'ARiZ / KP5', T, td) === '2027-01-15', 'plan przed kolokwium bez zmian');
ok(examNext(p('a', '2027-02-15', '2027-01-19'), 'ARiZ / KP5', T, td) === '2027-02-15', 'karta powtórzona w ostatnich dniach nie wraca drugi raz');
ok(examNext(p('a', '2027-02-15', '2027-01-02'), 'AM3 / W9', T, td) === '2027-02-15', 'talia spoza zakresu bez zmian');
ok(examNext(p('a', '2027-02-15', '2027-01-02'), 'ARiZ / KP5', T, '2027-01-20') === '2027-02-15', 'w dniu kolokwium i później termin nie działa');
const first = examNext(p('z', '2027-03-01', '2026-12-20'), 'AM3 / W8', T, '2027-01-08');
ok(first >= '2027-01-07' && first <= '2027-01-09', 'kolokwium za 2 dni: dawno powtarzana karta wraca przed nim (' + first + ')');
if (bad) { console.log('Błędy: ' + bad); Deno.exit(1); }
console.log('Q Fiszki: terminy kolokwiów – wszystkie testy zaliczone');
