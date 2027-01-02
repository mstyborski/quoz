// Lokalny serwer testowy gry dla bliskich na Postgresie: ten sam kod co Edge Function (supabase/functions/qgra/app.ts),
// strony z repozytorium z adresem serwera podmienionym na /exec. /__reset czyści grę i wpisuje zmyślone pytania. Użycie: bash tests/supabase/uruchom.sh qgra
// /__czas?s=N przesuwa bieżące pytanie o N sekund, żeby test nie czekał; /__stare postarza wszystkie gry o dobę.
import postgres from 'npm:postgres@3.4.5';
import { handle } from '../../supabase/functions/qgra/app.ts';
import { hashPin } from '../../supabase/functions/_shared/wspolne.ts';

const ROOT = new URL('../../', import.meta.url).pathname;
const PORT = Number(Deno.args[0]) || 8803;
const sql = postgres(Deno.env.get('DATABASE_URL')!, { prepare: false, max: 6, onnotice: () => {} });

// Zmyślone pytania: 18 w trzech podkategoriach, poprawna zawsze B; do tego wyłączone i liczbowe, których gra nie może pokazać.
async function reset() {
  await sql`truncate qgra.gry, qgra.gracze, qgra.odp, qgra.wejscia`;
  await sql`update qgra.ustawienia set limit_gier = 100, przerwa_od = null, przerwa_do = null`;
  await sql`insert into wspolne.prowadzacy (login, rola, imie, pin_hash) values ('', 'owner', 'właściciel', ${await hashPin('1213')}) on conflict (login) do update set pin_hash = excluded.pin_hash`;
  await sql`delete from wspolne.limity where klucz like 'qgra_%' or klucz like 'ip|qgra|%'`;
  await sql`delete from qquiz.pytania where prow = ''`;
  const q = (n: number, x: Record<number, string> = {}) => { const v = ['Dziadkowie kontra wnuki', `Pytanie testowe numer ${n}: co babcia odpisze wnukowi na wiadomość?`, `Odpowiedź pierwsza ${n}`, `Odpowiedź druga ${n}`, `Odpowiedź trzecia ${n}`, `Odpowiedź czwarta ${n}`, 'B', 'TAK', 'Tekst', '', '', 'A–D', `Wyjaśnienie do pytania ${n}.`, '', '', ['Świat dziadków', 'Świat wnuków', 'Wspólne'][n % 3]]; for (const k in x) v[k] = x[k]; return v; };
  const l = [...Array(18)].map((_, i) => q(i + 1)); l.push(q(90, { 7: 'NIE', 1: 'Wyłączone' }), q(91, { 11: 'Liczba', 1: 'Liczbowe' }), q(92, { 0: 'Inna kategoria', 1: 'Inna kategoria' }));
  for (const [i, v] of l.entries()) await sql`insert into qquiz.pytania (poz, v) values (${i + 1}, ${sql.json(v)})`;
  return { ok: 1 };
}
await reset();

const CT: Record<string, string> = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.ics': 'text/calendar',
  '.css': 'text/css', '.mjs': 'text/javascript', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.webmanifest': 'application/manifest+json' };
Deno.serve({ port: PORT, onListen: () => console.log(`Gra na Postgresie: http://localhost:${PORT}/nowy/gra/`) }, async (req) => {
  const u = new URL(req.url);
  if (u.pathname === '/exec') {
    const r = new Request(req.url, { method: req.method, headers: { 'x-forwarded-for': req.headers.get('x-test-ip') || '127.0.0.1' }, body: req.method === 'POST' ? await req.text() : undefined });
    return await handle(r, sql);
  }
  if (u.pathname === '/__czas') { const s = Number(u.searchParams.get('s')); await sql`update qgra.gry set od = od - make_interval(secs => ${s}), do_ = do_ - make_interval(secs => ${s}) where faza = 'pyt'`; return Response.json({ ok: 1 }); }
  if (u.pathname === '/__stare') { await sql`update qgra.gry set powstala = powstala - interval '25 hours'`; return Response.json({ ok: 1 }); }
  if (u.pathname === '/__ile') return Response.json((await sql`select (select count(*)::int from qgra.gry) as gry, (select count(*)::int from qgra.gracze) as gracze`)[0]);
  if (u.pathname === '/__reset') return Response.json(await reset());
  let f = u.pathname === '/' ? '/nowy/gra/index.html' : decodeURIComponent(u.pathname);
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
