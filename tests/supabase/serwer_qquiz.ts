// Lokalny serwer testowy Q Quizu (v2) na Postgresie: ten sam kod co Edge Function (supabase/functions/qquiz/app.ts),
// strony z repozytorium z podmienionym SCRIPT_URL i pomocnicze adresy jak w tests/server.js, żeby te same testy e2e
// działały bez zmian: /__reset (przeniesienie z pliku FIX tak, jak robi to arkusz), /__set?label&value (zmiana ustawienia),
// /__sheet?n=<karta> (karta z raportu do arkusza, tekst z = + - @ jak w arkuszu z apostrofem), /__stats, /__fail?n,
// /__reakcje (koniec 10 sekund przerwy między reakcjami u wszystkich graczy).
// Użycie: bash tests/supabase/uruchom.sh qquiz
import postgres from 'npm:postgres@3.4.5';
import { handle, importAll, report, setSetting } from '../../supabase/functions/qquiz/app.ts';

const ROOT = new URL('../../', import.meta.url).pathname;
const PORT = Number(Deno.args[0]) || 8796;
const FIX = Deno.env.get('FIX') || ROOT + 'tests/fixture.json';
const sql = postgres(Deno.env.get('DATABASE_URL')!, { prepare: false, max: 8, onnotice: () => {} });
export const TOKEN = 'test-qquiz-token-0123456789abcdef0123';
const env: Record<string, string> = { QQUIZ_TOKEN: TOKEN };
const stats = { answerPosts: 0, failNext: 0 };
type Fx = { sheets: Record<string, { data: unknown[][]; dv?: Record<string, { list?: string[]; range?: string; strict?: boolean }> }> };

// To, co wysyła arkusz przy „QUOZ: przenieś dane” (v2/apps_script.gs, quozImport_).
export function payload(fx: Fx) {
  const st = fx.sheets['Sterowanie'], settings: Record<string, unknown>[] = [];
  let sec = '', pin = '';
  st.data.slice(1).forEach((r, k) => {
    const label = String(r[0] ?? '').trim(), row = k + 2;
    if (!label) return;
    if (label.indexOf('▸') === 0) { sec = label.replace(/^▸\s*/, ''); settings.push({ section: sec }); return; }
    const o: Record<string, unknown> = { label, value: r[1] ?? '', row }, dv = st.dv?.[row + ':2'];
    if (dv?.list) { o.opts = dv.list.map(String); o.strict = !!dv.strict; }
    if (dv?.range) { if (/^Kategorie!/.test(dv.range)) { o.cats = 1; o.strict = !!dv.strict; } }
    if (/otwarty (od|do)/.test(label)) o.kind = 'datetime';
    if (/^ADRESY/.test(sec)) o.readonly = true;
    if (label === 'PIN prowadzącego') pin = String(r[1] ?? '');
    settings.push(o);
  });
  const cards: Record<string, unknown[][]> = {};
  for (const [n, s] of Object.entries(fx.sheets)) cards[n] = s.data;
  const kat = (fx.sheets['Kategorie']?.data || []).slice(1).map((r) => String(r[0] ?? '')).filter((x) => x && x !== 'Wszystkie');
  return { type: 'import', settings, pin, kategorie: kat, folder: {}, terminarz: (fx.sheets['Terminarz GP']?.data || []).slice(1), cards };
}
const qsec = (v: unknown) => (typeof v === 'string' && /^[=+\-@\t\r]/.test(v) && !/^[+\-]?\d[\d\s.,]*$/.test(v)) ? "'" + v : v;

async function reset() {
  stats.answerPosts = 0; stats.failNext = 0;
  const fx: Fx = JSON.parse(await Deno.readTextFile(FIX));
  await sql`delete from wspolne.limity where klucz like ${'qq_%'} or klucz like ${'ip|qquiz|%'}`;
  for (const t of ['pytania', 'ankiety', 'pseudonimy', 'live', 'wolne', 'gp_odp', 'ankiety_odp', 'historia_glos', 'historia', 'gry', 'ukryte', 'reakcje']) await sql.unsafe(`delete from qquiz.${t} where prow <> ''`);
  await sql`delete from qquiz.prowadzacy`;
  await sql`delete from qquiz.kv`; await sql`delete from qquiz.media`;
  await sql`delete from wspolne.ustawienia where modul = 'quoz' and klucz = 'swieta'`;
  return await importAll(sql, payload(fx), true);
}
console.log(JSON.stringify(await reset()));

const CT: Record<string, string> = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.mp3': 'audio/mpeg',
  '.css': 'text/css', '.woff2': 'font/woff2', '.md': 'text/markdown; charset=utf-8', '.webmanifest': 'application/manifest+json' };
Deno.serve({ port: PORT, onListen: () => console.log(`Q Quiz na Postgresie: http://localhost:${PORT}/v2/`) }, async (req) => {
  const u = new URL(req.url);
  if (u.pathname === '/exec') {
    const body = req.method === 'POST' ? await req.text() : undefined;
    if (body && body.includes('"type":"answer"')) {
      stats.answerPosts++;
      if (stats.failNext > 0) { stats.failNext--; return new Response('symulowana awaria', { status: 500 }); }
    }
    const r = new Request(req.url, { method: req.method, headers: { 'x-forwarded-for': req.headers.get('x-test-ip') || '127.0.0.1' }, body });
    return await handle(r, sql, (k) => env[k]);
  }
  if (u.pathname === '/__reset') return Response.json(await reset());
  if (u.pathname === '/__stats') return Response.json(stats);
  if (u.pathname === '/__fail') { stats.failNext = Number(u.searchParams.get('n')) || 1; return Response.json({ ok: 1 }); }
  if (u.pathname === '/__reakcje') { await sql`update qquiz.reakcje set czas = czas - interval '30 seconds'`; return Response.json({ ok: 1 }); }
  if (u.pathname === '/__created') return Response.json([]);
  if (u.pathname === '/__set') { await setSetting(sql, u.searchParams.get('label') || '', u.searchParams.get('value') || ''); return Response.json({ ok: 1 }); }
  if (u.pathname === '/__sheet') {
    const n = u.searchParams.get('n') || '', r = await report(sql, {});
    let rows: unknown[][] | null = null;
    if (n === 'Sterowanie') {
      const [k] = await sql`select v from qquiz.kv where klucz = 'ustawienia'`;
      rows = [['Ustawienie', 'Wartość'], ...((k?.v || []) as Record<string, unknown>[]).map((o) => o.section !== undefined ? ['▸  ' + o.section] : [o.label, o.value])];
    } else rows = r.tresc?.[n] ?? r.sheets?.[n] ?? null;
    return Response.json(rows ? rows.map((row) => row.map(qsec)) : null);
  }
  let f = u.pathname === '/' ? '/v2/index.html' : decodeURIComponent(u.pathname);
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
