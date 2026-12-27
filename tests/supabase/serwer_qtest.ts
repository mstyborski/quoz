// Lokalny serwer testowy Q Testu na Postgresie: ten sam kod co Edge Function (supabase/functions/qtest/app.ts),
// strony z repozytorium z podmienionym SCRIPT_URL i pomocnicze adresy testów jak w tests/server.js:
// /__reset (pusty test + treść z pliku FIX przez publikację z arkusza), /__sheet?n=<karta> (raport do arkusza; Pytania z pliku).
// Każda instancja obsługuje jeden test (KEY), więc kilka serwerów może dzielić jedną bazę.
// Użycie: bash tests/supabase/uruchom.sh qtest
import postgres from 'npm:postgres@3.4.5';
import { handle, publish, report } from '../../supabase/functions/qtest/app.ts';

const ROOT = new URL('../../', import.meta.url).pathname;
const PORT = Number(Deno.args[0]) || 8795;
const FIX = Deno.env.get('FIX') || ROOT + 'tests/test_fixture.json';
const KEY = Deno.env.get('KEY') || 'test';
const sql = postgres(Deno.env.get('DATABASE_URL')!, { prepare: false, max: 6, onnotice: () => {} });
const env: Record<string, string> = { QTEST_TOKEN: 'test-qtest-token-0123456789abcdef0123' };
let fx: { sheets: Record<string, { data: unknown[][] }> };

async function reset() {
  fx = JSON.parse(await Deno.readTextFile(FIX));
  await sql`delete from qtest.testy where skrot = ${KEY}`;
  await sql`update qtest.testy set ogolny = false where ogolny`;   // link ogólny strony (bez ?t=) prowadzi do testu tego serwera
  await sql`delete from wspolne.limity where klucz like ${'qt_%'} or klucz like ${'ip|qtest|%'}`;
  const cfg: Record<string, unknown> = {};
  fx.sheets['Sterowanie'].data.slice(1).forEach((r) => { if (String(r[0]).trim()) cfg[String(r[0]).trim()] = r[1]; });
  const r = await publish(sql, KEY, { cfg, qs: fx.sheets['Pytania'].data, users: fx.sheets['Uczestnicy'].data });
  await sql`update qtest.testy set ogolny = true where skrot = ${KEY}`;
  return r;
}
await reset();

const CT: Record<string, string> = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png',
  '.css': 'text/css', '.woff2': 'font/woff2', '.md': 'text/markdown; charset=utf-8', '.webmanifest': 'application/manifest+json' };
Deno.serve({ port: PORT, onListen: () => console.log(`Q Test na Postgresie: http://localhost:${PORT}/test/`) }, async (req) => {
  const u = new URL(req.url);
  if (u.pathname === '/exec') {
    const r = new Request(req.url, { method: req.method, headers: { 'x-forwarded-for': req.headers.get('x-test-ip') || '127.0.0.1' }, body: req.method === 'POST' ? await req.text() : undefined });
    return await handle(r, sql, (k) => env[k], KEY);
  }
  if (u.pathname === '/__reset') return Response.json(await reset());
  if (u.pathname === '/__sheet') {
    const n = u.searchParams.get('n') || '';
    if (fx.sheets[n] && !['Próby', 'Odpowiedzi', 'Wyniki'].includes(n)) return Response.json(fx.sheets[n].data);
    const r = await report(sql, KEY);
    return Response.json(r.sheets?.[n] ?? null);
  }
  let f = u.pathname === '/' ? '/test/index.html' : decodeURIComponent(u.pathname);
  if (f.endsWith('/')) f += 'index.html';
  if (f.includes('..')) return new Response(null, { status: 404 });
  const fp = ROOT + f.replace(/^\/+/, '');
  try {
    let data: BodyInit = await Deno.readFile(fp) as Uint8Array<ArrayBuffer>;
    const ext = fp.slice(fp.lastIndexOf('.'));
    if (ext === '.html') data = new TextDecoder().decode(data as Uint8Array).replace(/SCRIPT_URL="https:[^"]*"/, 'SCRIPT_URL="/exec"');
    if (f.endsWith('/quoz-config.js')) data = new TextDecoder().decode(data as Uint8Array).replace(/'https:\/\/[^']+'/g, "'/exec'");
    return new Response(data, { headers: CT[ext] ? { 'Content-Type': CT[ext] } : {} });
  } catch {
    return new Response(null, { status: 404 });
  }
});
