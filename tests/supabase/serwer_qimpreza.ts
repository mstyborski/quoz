// Lokalny serwer testowy Q Imprezy na Postgresie: ten sam kod co Edge Function (supabase/functions/qimpreza/app.ts),
// strony z repozytorium z adresem serwera podmienionym na /exec. /__reset czyści schemat qimpreza i ustawia PIN właściciela 1213
// (wyłącznie dane testowe). /__cleanup wymusza usunięcie wydarzeń po dacie usunięcia. Powiadomienia e-mail i WhatsApp trafiają
// zamiast do Resend na /__mail (klucz testowy); GET /__maile oddaje i czyści zebrane wiadomości, ?klucz=0 wyłącza klucz.
// Użycie: bash tests/supabase/uruchom.sh qimpreza
import postgres from 'npm:postgres@3.4.5';
import { cleanup, handle } from '../../supabase/functions/qimpreza/app.ts';
import { hashPin } from '../../supabase/functions/_shared/wspolne.ts';

const ROOT = new URL('../../', import.meta.url).pathname;
const PORT = Number(Deno.args[0]) || 8801;
const sql = postgres(Deno.env.get('DATABASE_URL')!, { prepare: false, max: 6, onnotice: () => {} });

async function reset() {
  await sql`truncate qimpreza.wydarzenia cascade`;
  await sql`delete from wspolne.limity where klucz like 'qi_%' or klucz like 'ip|qimpreza|%'`;
  await sql`insert into wspolne.prowadzacy (login, rola, imie, pin_hash) values ('', 'owner', 'właściciel', ${await hashPin('1213')})
    on conflict (login) do update set pin_hash = excluded.pin_hash`;
  return { ok: 1 };
}
await reset();

let klucz = true;
const maile: unknown[] = [];
const ENV: Record<string, string> = { RESEND_API_KEY: 'test-bez-wysylki', QIMPREZA_MAIL_URL: `http://localhost:${PORT}/__mail`, QIMPREZA_WA_URL: `http://localhost:${PORT}/__wa` };
const env = (k: string) => (k === 'RESEND_API_KEY' && !klucz ? undefined : ENV[k]);

const CT: Record<string, string> = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.ics': 'text/calendar',
  '.css': 'text/css', '.mjs': 'text/javascript', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.webmanifest': 'application/manifest+json' };
Deno.serve({ port: PORT, onListen: () => console.log(`Q Impreza na Postgresie: http://localhost:${PORT}/impreza/`) }, async (req) => {
  const u = new URL(req.url);
  if (u.pathname === '/exec') {
    const r = new Request(req.url, { method: req.method, headers: { 'x-forwarded-for': req.headers.get('x-test-ip') || '127.0.0.1' }, body: req.method === 'POST' ? await req.text() : undefined });
    return await handle(r, sql, env);
  }
  if (u.pathname === '/__reset') { klucz = true; maile.length = 0; return Response.json(await reset()); }
  if (u.pathname === '/__wa') {   // jak CallMeBot: GET z phone, text, apikey
    maile.push({ wa: 1, phone: u.searchParams.get('phone'), text: u.searchParams.get('text'), apikey: u.searchParams.get('apikey') });
    return new Response('Message queued. You will receive it in a few seconds.');
  }
  if (u.pathname === '/__mail') {
    if (req.headers.get('authorization') !== 'Bearer ' + ENV.RESEND_API_KEY) return new Response('{}', { status: 401 });
    maile.push(await req.json()); return Response.json({ id: 'test' });
  }
  if (u.pathname === '/__maile') {
    if (u.searchParams.has('klucz')) klucz = u.searchParams.get('klucz') !== '0';
    return Response.json(maile.splice(0));
  }
  if (u.pathname === '/__cleanup') return Response.json({ ok: 1, n: await cleanup(sql, true) });
  if (u.pathname === '/__sql') return Response.json(await sql.unsafe(u.searchParams.get('q') || 'select 1'));
  let f = u.pathname === '/' ? '/impreza/index.html' : decodeURIComponent(u.pathname);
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
