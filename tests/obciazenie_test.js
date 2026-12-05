// Q Test: symulacja kolokwium dużej grupy na mocku Apps Script (bez przeglądarki).
// Mock wykonuje żądania po kolei, więc nie mierzy czasu, tylko liczy wywołania usług Google w każdym żądaniu:
// arkusz (SpreadsheetApp), ScriptProperties, CacheService, a osobno te wykonane pod wspólną blokadą skryptu.
// Na końcu sprawdza, że karty Próby i Odpowiedzi mają komplet wierszy bez duplikatów.
// Użycie: node tests/obciazenie_test.js [liczba_osób=65] [plik .gs=test/apps_script.gs]
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const { makeEnv } = require('./server.js');
const ROOT = path.join(__dirname, '..'), N = Number(process.argv[2]) || 65;
const GS = process.argv[3] || 'test/apps_script.gs', PIN = '1213';

const env = makeEnv(JSON.parse(fs.readFileSync(path.join(__dirname, 'test_fixture.json'), 'utf8')));
// ---------- liczniki ----------
let cur = null, inLock = false;
const tick = (kind) => { if (!cur) return; cur[kind]++; if (inLock) cur[kind + 'L']++; };
const ss = env.__ss, Sheet = ss.getSheetByName('Pytania').constructor, Range = ss.getSheetByName('Pytania').getRange(1, 1).constructor;
for (const [C, ms] of [[Sheet, ['getLastRow', 'appendRow', 'getRange']], [Range, ['getValues', 'setValues', 'setValue']]])
  for (const m of ms) { const f = C.prototype[m]; C.prototype[m] = function (...a) { tick('sheet'); return f.apply(this, a); }; }
const wrapAll = (o, kind) => new Proxy(o, { get: (t, k) => typeof t[k] === 'function' ? (...a) => { tick(kind); return t[k](...a); } : t[k] });
const PS = env.PropertiesService.getScriptProperties, CS = env.CacheService.getScriptCache;
env.PropertiesService.getScriptProperties = () => wrapAll(PS(), 'props');
env.CacheService.getScriptCache = () => wrapAll(CS(), 'cache');
const lock = () => ({ waitLock() { inLock = true; }, tryLock() { inLock = true; return true; }, releaseLock() { inLock = false; } });
env.LockService = { getScriptLock: lock, getDocumentLock: () => ({ waitLock() {}, tryLock() { return true; }, releaseLock() {} }) };

vm.createContext(env);
vm.runInContext(fs.readFileSync(path.join(ROOT, GS), 'utf8'), env, { filename: GS });

const stats = {};
function call(kind, fn) {
  for (const k of Object.keys(env.__cache)) if (k.startsWith('qsec_w_')) delete env.__cache[k];   // symulacja trwa ułamek sekundy: bez limitu zapisów na minutę
  cur = { sheet: 0, sheetL: 0, props: 0, propsL: 0, cache: 0, cacheL: 0 };
  const out = JSON.parse(fn().t);
  const s = stats[kind] = stats[kind] || { n: 0, sheet: 0, sheetL: 0, props: 0, propsL: 0, cache: 0, cacheL: 0, maxSheet: 0 };
  s.n++; for (const k of Object.keys(cur)) s[k] += cur[k]; s.maxSheet = Math.max(s.maxSheet, cur.sheet);
  cur = null; return out;
}
const post = (kind, o) => call(kind, () => env.doPost({ postData: { contents: JSON.stringify(o) } }));
const get = (kind, p) => call(kind, () => env.doGet({ parameter: p }));
const host = (cmd) => post('host', { type: 'host', pin: PIN, cmd, min: 90 });

// ---------- kolokwium ----------
host('open');
const people = [];
for (let k = 0; k < N; k++) { get('config', { action: 'config' }); }
for (let k = 0; k < N; k++) {
  const r = post('start', { type: 'start', alb: 'S' + (1000 + k), name: 'Student Testowy ' + k, tok: 'tok' + String(k).padStart(8, '0') });
  if (!r.ok) throw new Error('start ' + k + ': ' + JSON.stringify(r));
  people.push({ att: r.att, tok: 'tok' + String(k).padStart(8, '0'), qs: r.run.qs });
  if (k % 20 === 19) host('state');                                    // panel prowadzącego odpytuje co kilka sekund
}
const Q = people[0].qs.length;
let step = 0;
for (let i = 0; i < Q; i++) for (const p of people) {                   // każdy zapisuje odpowiedź na każde pytanie
  const q = p.qs[i], ans = q.kind === 'num' ? q.labels.map(() => '1') : 0;
  const r = post('save', { type: 'save', att: p.att, tok: p.tok, items: [{ i, ans }] });
  if (!r.ok) throw new Error('save: ' + JSON.stringify(r));
  if (++step % 40 === 0) host('state');
}
for (const [k, p] of people.entries()) {                                // wszyscy kończą prawie jednocześnie
  const r = post('finish', { type: 'save', att: p.att, tok: p.tok, items: [], finish: 1 });
  if (!r.ok || !r.fin) throw new Error('finish: ' + JSON.stringify(r));
  if (k % 20 === 19) host('state');
}
host('state');
if (typeof env.flushWrites_ === 'function') env.flushWrites_(true);   // jak menu „Odśwież kartę Wyniki”
env.refreshResults();

// ---------- raport ----------
const pad = (x, n) => String(x).padStart(n);
console.log('Q Test, ' + N + ' osób, ' + Q + ' pytań (' + GS + '). Średnio na żądanie (w nawiasie: pod blokadą skryptu):');
console.log('żądanie      liczba   arkusz         Properties     Cache     maks. arkusz');
for (const [k, s] of Object.entries(stats)) {
  const f = (a, b) => pad((s[a] / s.n).toFixed(1) + ' (' + (s[b] / s.n).toFixed(1) + ')', 13);
  console.log(k.padEnd(10) + pad(s.n, 8) + '  ' + f('sheet', 'sheetL') + '  ' + f('props', 'propsL') + '  ' + pad((s.cache / s.n).toFixed(1), 8) + pad(s.maxSheet, 12));
}
const stud = ['config', 'start', 'save', 'finish'].reduce((a, k) => a + (stats[k] ? stats[k].sheet : 0), 0);
console.log('Wywołania arkusza w żądaniach uczestników razem: ' + stud + '; w żądaniach panelu: ' + stats.host.sheet + '.');

const att = ss.getSheetByName('Próby').d.slice(1).filter(r => r[1]), ans = ss.getSheetByName('Odpowiedzi').d.slice(1).filter(r => r[2]);
const ids = new Set(att.map(r => r[1])), keys = new Set(ans.map(r => r[2] + '|' + r[5]));
const fail = [];
if (att.length !== N || ids.size !== N) fail.push('Próby: ' + att.length + ' wierszy, ' + ids.size + ' różnych prób (oczekiwano ' + N + ')');
if (!att.every(r => r[10] === 'done')) fail.push('Próby: nie wszystkie mają stan done');
if (ans.length !== N * Q || keys.size !== N * Q) fail.push('Odpowiedzi: ' + ans.length + ' wierszy, ' + keys.size + ' różnych (oczekiwano ' + N * Q + ')');
const res = ss.getSheetByName('Wyniki').d.slice(1).filter(r => r[0]);
if (res.length !== N) fail.push('Wyniki: ' + res.length + ' wierszy (oczekiwano ' + N + ')');
if (fail.length) { console.log('BŁĄD  ' + fail.join('; ')); process.exit(1); }
console.log('ok    karty Próby (' + N + '), Odpowiedzi (' + N * Q + ') i Wyniki kompletne, bez duplikatów');
