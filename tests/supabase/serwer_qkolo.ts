// Lokalny serwer testowy Q Koła na Postgresie: ten sam kod co Edge Function (supabase/functions/qkolo/app.ts),
// strony z repozytorium z adresem serwera podmienionym na /exec. /__reset czyści schemat qkolo i ustawia PIN właściciela 1213
// (wyłącznie dane testowe). /__cleanup wymusza usunięcie wygasłych kont.
// Użycie: bash tests/supabase/uruchom.sh qkolo
import postgres from 'npm:postgres@3.4.5';
import { cleanup, handle } from '../../supabase/functions/qkolo/app.ts';
import { hashPin } from '../../supabase/functions/_shared/wspolne.ts';

const ROOT = new URL('../../', import.meta.url).pathname;
const PORT = Number(Deno.args[0]) || 8800;
const sql = postgres(Deno.env.get('DATABASE_URL')!, { prepare: false, max: 6, onnotice: () => {} });

async function reset() {
  await sql`truncate qkolo.grupy, qkolo.uczniowie, qkolo.spotkania, qkolo.zadania, qkolo.prezentacje, qkolo.slajdy, qkolo.odnosniki, qkolo.zdarzenia, qkolo.zajecia cascade`;
  await sql`delete from wspolne.limity where klucz like 'qk_%' or klucz like 'ip|qkolo|%'`;
  await sql`delete from wspolne.ustawienia where modul = 'qkolo'`;
  await sql`insert into wspolne.prowadzacy (login, rola, imie, pin_hash) values ('', 'owner', 'właściciel', ${await hashPin('1213')})
    on conflict (login) do update set pin_hash = excluded.pin_hash`;
  return { ok: 1 };
}
await reset();

const CT: Record<string, string> = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png',
  '.css': 'text/css', '.mjs': 'text/javascript', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.webmanifest': 'application/manifest+json' };
Deno.serve({ port: PORT, onListen: () => console.log(`Q Koło na Postgresie: http://localhost:${PORT}/kolo/`) }, async (req) => {
  const u = new URL(req.url);
  if (u.pathname === '/exec') {
    const r = new Request(req.url, { method: req.method, headers: { 'x-forwarded-for': req.headers.get('x-test-ip') || '127.0.0.1' }, body: req.method === 'POST' ? await req.text() : undefined });
    return await handle(r, sql, () => undefined);
  }
  if (u.pathname === '/__reset') return Response.json(await reset());
  if (u.pathname === '/__cleanup') return Response.json({ ok: 1, n: await cleanup(sql, true) });
  if (u.pathname === '/__sql') return Response.json(await sql.unsafe(u.searchParams.get('q') || 'select 1'));
  let f = u.pathname === '/' ? '/kolo/index.html' : decodeURIComponent(u.pathname);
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
