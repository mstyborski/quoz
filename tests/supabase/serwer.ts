// Lokalny serwer testowy Q Matury na Postgresie: ten sam kod co Edge Function (supabase/functions/qmatura/app.ts),
// strony z repozytorium z podmienionym SCRIPT_URL i pomocnicze adresy testów jak w tests/server.js:
// /__reset (pusta baza + dane z tests/matura_fixture.json przez import z arkusza), /__sheet?n=<karta> (eksport do arkusza).
// Użycie: bash tests/supabase/uruchom.sh   (zakłada lokalny Postgres i uruchamia ten serwer na porcie 8794)
import postgres from 'npm:postgres@3.4.5';
import { exportSheets, handle, importSheets } from '../../supabase/functions/qmatura/app.ts';

const ROOT = new URL('../../', import.meta.url).pathname;
const PORT = Number(Deno.args[0]) || 8794;
const FIX = Deno.env.get('FIX') || ROOT + 'tests/matura_fixture.json';
const sql = postgres(Deno.env.get('DATABASE_URL')!, { prepare: false, max: 4, onnotice: () => {} });
const env: Record<string, string> = { QUOZ_IMPORT_TOKEN: 'test-import-token-0123456789abcdef0123', QUOZ_EXPORT_TOKEN: 'test-export-token-0123456789abcdef0123' };

async function reset() {
  await sql`truncate wspolne.limity, wspolne.dziennik_dostepu, wspolne.ustawienia`;
  const fx = JSON.parse(await Deno.readTextFile(FIX));
  const sheets: Record<string, unknown[][]> = {};
  for (const [n, s] of Object.entries(fx.sheets as Record<string, { data: unknown[][] }>)) sheets[n] = s.data;
  return await importSheets(sql, sheets, true);
}
await reset();

const CT: Record<string, string> = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png',
  '.css': 'text/css', '.woff2': 'font/woff2', '.md': 'text/markdown; charset=utf-8', '.csv': 'text/csv', '.webmanifest': 'application/manifest+json', '.mp4': 'video/mp4' };
Deno.serve({ port: PORT, onListen: () => console.log(`Q Matura na Postgresie: http://localhost:${PORT}/matura/`) }, async (req) => {
  const u = new URL(req.url);
  if (u.pathname === '/exec') {
    // jak Apps Script: ten sam adres dla GET i POST; nagłówek x-forwarded-for z lokalnego adresu
    const r = new Request(req.url, { method: req.method, headers: { 'x-forwarded-for': '127.0.0.1' }, body: req.method === 'POST' ? await req.text() : undefined });
    return await handle(r, sql, (k) => env[k]);
  }
  if (u.pathname === '/__reset') return Response.json(await reset());
  if (u.pathname === '/__sheet') return Response.json((await exportSheets(sql))[u.searchParams.get('n') || ''] ?? null);
  let f = u.pathname === '/' ? '/matura/index.html' : decodeURIComponent(u.pathname);
  if (f.endsWith('/')) f += 'index.html';
  const fp = ROOT + f.replace(/^\/+/, '');
  if (f.includes('..')) return new Response(null, { status: 404 });
  try {
    let data: BodyInit = await Deno.readFile(fp) as Uint8Array<ArrayBuffer>;
    const ext = fp.slice(fp.lastIndexOf('.'));
    if (ext === '.html') data = new TextDecoder().decode(data as Uint8Array).replace(/var SCRIPT_URL="[^"]*"/, 'var SCRIPT_URL="/exec"');
    // adresy serwerów z quoz-config.js (QUOZ_API) zastępują SCRIPT_URL na stronach, więc w testach też kierujemy je na /exec
    if (f.endsWith('/quoz-config.js')) data = new TextDecoder().decode(data as Uint8Array).replace(/'https:\/\/[^']+'/g, "'/exec'");
    return new Response(data, { headers: CT[ext] ? { 'Content-Type': CT[ext] } : {} });
  } catch {
    return new Response(null, { status: 404 });
  }
});
