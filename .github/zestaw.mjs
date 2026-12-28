// QUOZ: zestaw stron dla GitHub Pages bez płatnych treści, serwerów, testów i narzędzi (workflow pages.yml, docs/ARCHITEKTURA.md 5a).
// Użycie: node .github/zestaw.mjs [katalog]     (domyślnie dist/pages; bez zależności, Node 18+)
// Układ katalogów i adresy są takie same jak w repozytorium. Nowy katalog główny albo nieznany rodzaj pliku zatrzymuje budowanie:
// trzeba świadomie dopisać go do PUBLICZNE, NIEPUBLICZNE albo ROZSZERZENIA.
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { dirname, join, posix, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const REPO = resolve(dirname(fileURLToPath(import.meta.url)), '..'), CEL = resolve(process.argv[2] || join(REPO, 'dist', 'pages'));
const PUBLICZNE = ['v2', 'impo', 'fiszki', 'pytania', 'test', 'matura', 'kolo', 'impreza', 'regaty', 'profil', 'nowy', 'podrecznik', 'strona-qmatura', 'vendor'];
const NIEPUBLICZNE = ['.github', 'docs', 'supabase', 'tests'];
const GLOWNE = /^(index\.html|robots\.txt|haptyka\.js|quoz-[\w-]+\.js)$/, GLOWNE_POMIN = /^(\.gitignore|CLAUDE\.md|README\.md)$/;
const POMIN = [/(^|\/)narzedzia\//, /(^|\/)README\.md$/, /\.(gs|py)$/, /^matura\/data\/(arkusze|opowiesci)\//, /^matura\/mowione\/ipad\//];
const ROZSZERZENIA = /\.(html|js|mjs|css|json|csv|md|txt|webmanifest|svg|png|jpg|webp|ico|mp4|mp3|wav|woff2?|ttf)$|(^|[./])LICENSE$/;

const stop = (L) => { console.error(L.join('\n')); process.exit(1); };
const wszystkie = execFileSync('git', ['-C', REPO, 'ls-files', '-z'], { encoding: 'utf8', maxBuffer: 1e8 }).split('\0').filter(Boolean);
const zle = [], pliki = wszystkie.filter((f) => {
  const g = f.split('/')[0];
  if (g === f) { if (GLOWNE.test(f)) return true; if (!GLOWNE_POMIN.test(f)) zle.push(`Nowy plik główny: ${f}`); return false; }
  if (NIEPUBLICZNE.includes(g)) return false;
  if (!PUBLICZNE.includes(g)) { zle.push(`Nowy katalog główny: ${f}`); return false; }
  if (POMIN.some((r) => r.test(f))) return false;
  if (!ROZSZERZENIA.test(f)) zle.push(`Nieznany rodzaj pliku: ${f}`);
  return true;
});
if (zle.length) stop(zle);

// ---- żaden publikowany plik nie może zawierać opowieści ani rozwiązania z arkuszy ----
// Wyjątek: jedno zadanie w prototypie nagrań (matura/mowione/).
const teksty = pliki.filter((f) => /\.(html|js|json|md|csv|txt)$/.test(f) && !f.startsWith('vendor/')).map((f) => [f, readFileSync(join(REPO, f), 'utf8')]);
const A = join(REPO, 'matura', 'data', 'arkusze');
for (const a of existsSync(A) ? readdirSync(A) : []) for (const t of JSON.parse(readFileSync(join(A, a), 'utf8')).tasks) for (const p of ['opowiesc', 'rozwiazanie']) {
  const x = String(t[p] || ''); if (x.length < 60) continue;
  const s = JSON.stringify(x).slice(1, 90).replace(/\\+$/, ''), r = x.slice(0, 80);
  for (const [f, c] of teksty) if (!f.startsWith('matura/mowione/') && (c.includes(s) || c.includes(r))) zle.push(`${f}: zawiera ${p} zadania ${t.id}`);
}
// ---- odnośniki w stronach prowadzą do plików z zestawu ----
const jest = new Set(pliki);
for (const [f, c] of teksty) if (f.endsWith('.html')) for (const m of c.matchAll(/(?<![\w-])(?:src|href)="((?!https?:|data:|mailto:|sms:|tel:|#|\/)[^"$?#{}'+]+)["?#]/g)) {
  let p = posix.normalize(posix.join(posix.dirname(f), m[1])); if (p.endsWith('/')) p += 'index.html'; if (p === './index.html') p = 'index.html';
  if (!jest.has(p)) zle.push(`${f}: brak pliku ${m[1]}`);
}
if (zle.length) stop([...new Set(zle)]);

rmSync(CEL, { recursive: true, force: true }); mkdirSync(CEL, { recursive: true });
for (const f of pliki) cpSync(join(REPO, f), join(CEL, f), { recursive: true });
console.log(`Zestaw: ${pliki.length} z ${wszystkie.length} plików repozytorium.`);
