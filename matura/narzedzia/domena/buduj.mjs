// Q Matura pod własną domeną: składa z repozytorium dwie gotowe strony dla Cloudflare Workers (same pliki statyczne).
//   dist/aplikacja  → app.qmatura.pl  (katalog matura/ w katalogu głównym domeny, obok wspólne pliki QUOZ i vendor/)
//   dist/strona     → qmatura.pl      (katalog strona-qmatura/)
// Użycie: node matura/narzedzia/domena/buduj.mjs            (bez zależności, Node 18+)
// Pliki źródłowe się nie zmieniają: stare adresy na GitHub Pages działają dalej, a adresy podmieniamy tylko w kopii.
// Każda podmiana musi trafić dokładnie tyle razy, ile podano; w przeciwnym razie budowanie się nie udaje i zostaje poprzednia wersja.
import { cpSync, rmSync, mkdirSync, readFileSync, writeFileSync, readdirSync, existsSync } from 'node:fs';
import { dirname, join, resolve, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const REPO = resolve(dirname(fileURLToPath(import.meta.url)), '../../..'), DIST = join(REPO, 'dist');
const APP = 'https://app.qmatura.pl/', STRONA = 'https://qmatura.pl/', QUOZ = 'https://mstyborski.github.io/quoz/';
const A = join(DIST, 'aplikacja'), S = join(DIST, 'strona');

function podmien(plik, pary) {
  let t = readFileSync(plik, 'utf8');
  for (const [z, na, ile] of pary) {
    const n = t.split(z).length - 1;
    if (n !== ile) throw new Error(`${relative(REPO, plik)}: „${z}” występuje ${n} razy, oczekiwano ${ile}`);
    t = t.split(z).join(na);
  }
  writeFileSync(plik, t);
}
const pliki = (d) => readdirSync(d, { withFileTypes: true }).flatMap((e) => e.isDirectory() ? pliki(join(d, e.name)) : [join(d, e.name)]);

rmSync(DIST, { recursive: true, force: true }); mkdirSync(DIST);

// ---- aplikacja ----
const POMIN = ['narzedzia', 'apps_script.gs', 'README.md', join('mowione', 'README.md'), join('mowione', 'ipad'),
  join('data', 'arkusze'), join('data', 'opowiesci')];     // płatne treści wydaje tylko serwer (docs/ARCHITEKTURA.md 5a)
const M = join(REPO, 'matura');
cpSync(M, A, { recursive: true, filter: (z) => !POMIN.includes(relative(M, z)) });
for (const f of readdirSync(REPO)) if (/^(quoz-[\w-]+|haptyka)\.js$/.test(f)) cpSync(join(REPO, f), join(A, f));
cpSync(join(REPO, 'vendor'), join(A, 'vendor'), { recursive: true });

podmien(join(A, 'quoz-config.js'), [
  [QUOZ + 'strona-qmatura/', STRONA, 1],
  ["var m = 'start';", "var m = 'matura';", 1]          // licznik wejść: w adresie nie ma już członu „matura”
]);
podmien(join(A, 'index.html'), [
  [QUOZ + 'strona-qmatura/', STRONA, 1],
  ['href="../" ', `href="${QUOZ}" `, 1],                 // „Wszystkie moduły QUOZ”
  ['href="../podrecznik/#matura"', `href="${QUOZ}podrecznik/#matura"`, 1]
]);
podmien(join(A, 'proba', 'index.html'), [[QUOZ + 'matura/', APP, 2]]);
podmien(join(A, 'ekran.js'), [['mstyborski.github.io', 'app.qmatura.pl', 5]]);

writeFileSync(join(A, '_redirects'), '/panel /#admin 302\n/panel/ /#admin 302\n/matura/* /:splat 301\n');

// ---- strona sprzedażowa ----
const W = join(REPO, 'strona-qmatura');
cpSync(W, S, { recursive: true, filter: (z) => relative(W, z) !== 'README.md' });
for (const f of pliki(S).filter((f) => /\.(html|js)$/.test(f))) {
  const t = readFileSync(f, 'utf8'), n = t.replaceAll('../matura/', APP);
  if (n !== t) writeFileSync(f, n);
}

// ---- nagłówki: panel i aplikacji nie wolno osadzać w cudzej stronie (docs/ARCHITEKTURA.md, „Nagłówki”) ----
const NAGL = '/*\n  X-Frame-Options: SAMEORIGIN\n  Content-Security-Policy: frame-ancestors \'self\'\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n';
// adresy *.workers.dev nie powinny trafiać do wyszukiwarek
const PODGLAD = 'https://:projekt.:konto.workers.dev/*\n  X-Robots-Tag: noindex\n';
writeFileSync(join(A, '_headers'), NAGL + '  X-Robots-Tag: noindex, nofollow\n');   // bez robots.txt: Facebook musi móc odczytać podgląd linku do formularza
writeFileSync(join(S, '_headers'), NAGL + PODGLAD);

// ---- kontrola: żadnych odwołań wychodzących poza katalog i żadnych starych adresów ----
const zle = [];
for (const d of [A, S]) for (const f of pliki(d).filter((f) => /\.(html|js|css|webmanifest)$/.test(f) && !f.includes(join('aplikacja', 'vendor')))) {
  const t = readFileSync(f, 'utf8'), kat = dirname(f), n = relative(DIST, f);
  if (n !== join('aplikacja', 'przenosiny.js')) for (const m of t.matchAll(/mstyborski\.github\.io[^"'`<\s)]*/g)) if (!/^mstyborski\.github\.io\/quoz\/(podrecznik\/#matura)?$/.test(m[0])) zle.push(`${n}: stary adres ${m[0]}`);
  for (const m of t.matchAll(/(?:src|href)="((?!https?:|data:|mailto:|sms:|tel:|#|\/\/)[^"$?#{}'+]+)/g)) {
    if (!/(\.\w+|\/)$/.test(m[1])) continue;                             // fragment szablonu w kodzie strony, nie adres pliku
    let c = resolve('/', relative(d, kat), m[1]);                       // przeglądarka nie wychodzi ponad katalog główny
    if (m[1].endsWith('/')) c = join(c, 'index.html');
    if (!existsSync(join(d, c))) zle.push(`${n}: brak pliku ${m[1]}`);
  }
}
if (zle.length) { console.error(zle.join('\n')); process.exit(1); }
for (const d of [A, S]) console.log(`${relative(REPO, d)}: ${pliki(d).length} plików`);
