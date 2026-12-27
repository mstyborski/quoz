// Lokalny serwer testowy Q Regat na Postgresie: ten sam kod co Edge Function (supabase/functions/qregaty/app.ts),
// strony z repozytorium z adresem serwera podmienionym na /exec. /__reset czyści schemat qregaty i ustawia PIN właściciela 1213
// (wyłącznie dane testowe). Użycie: bash tests/supabase/uruchom.sh qregaty
import postgres from 'npm:postgres@3.4.5';
import { handle } from '../../supabase/functions/qregaty/app.ts';
import { hashPin } from '../../supabase/functions/_shared/wspolne.ts';

const ROOT = new URL('../../', import.meta.url).pathname;
const PORT = Number(Deno.args[0]) || 8802;
const sql = postgres(Deno.env.get('DATABASE_URL')!, { prepare: false, max: 6, onnotice: () => {} });

async function reset() {
  await sql`truncate qregaty.starty, qregaty.notatki, qregaty.miejsca`;
  await sql`delete from wspolne.limity where klucz like '%qr_pin%' or klucz like 'ip|qregaty|%'`;
  await sql`insert into wspolne.prowadzacy (login, rola, imie, pin_hash) values ('', 'owner', 'właściciel', ${await hashPin('1213')})
    on conflict (login) do update set pin_hash = excluded.pin_hash`;
  return { ok: 1 };
}
await reset();

const CT: Record<string, string> = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.ics': 'text/calendar',
  '.css': 'text/css', '.mjs': 'text/javascript', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.webmanifest': 'application/manifest+json' };
Deno.serve({ port: PORT, onListen: () => console.log(`Q Regaty na Postgresie: http://localhost:${PORT}/regaty/`) }, async (req) => {
  const u = new URL(req.url);
  if (u.pathname === '/exec') {
    const r = new Request(req.url, { method: req.method, headers: { 'x-forwarded-for': req.headers.get('x-test-ip') || '127.0.0.1' }, body: req.method === 'POST' ? await req.text() : undefined });
    return await handle(r, sql);
  }
  if (u.pathname === '/__reset') return Response.json(await reset());
  let f = u.pathname === '/' ? '/regaty/index.html' : decodeURIComponent(u.pathname);
  if (f.endsWith('/')) f += 'index.html';
  if (f.includes('..')) return new Response(null, { status: 404 });
  const fp = ROOT + f.replace(/^\/+/, '');
  try {
    let data: BodyInit = await Deno.readFile(fp) as Uint8Array<ArrayBuffer>;
    const ext = fp.slice(fp.lastIndexOf('.'));
    if (f.endsWith('/quoz-config.js')) data = new TextDecoder().decode(data as Uint8Array).replace(/'https:\/\/[^']+'/g, "'/exec'");
    return new Response(data, { headers: CT[ext] ? { 'Content-Type': CT[ext] } : {} });
  } catch {
    return new Response(null, { status: 404 });
  }
});
