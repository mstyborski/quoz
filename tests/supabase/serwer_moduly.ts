// Lokalny serwer testowy Q Impo, Q Pytań i Q Fiszek na Postgresie: ten sam kod co Edge Functions
// (supabase/functions/<moduł>/app.ts), strony z repozytorium z podmienionym SCRIPT_URL i pomocnicze adresy jak w tests/server.js,
// żeby te same testy e2e działały bez zmian: /__reset (przeniesienie z pliku tests/<moduł>_fixture.json tak, jak robi to arkusz),
// /__sheet?n=<karta> (karta z raportu do arkusza; Karty prosto z bazy), /__created (zawsze pusta lista), /__wipe (zgoda na ponowne przeniesienie).
// Użycie: deno run -A tests/supabase/serwer_moduly.ts impo|pytania|fiszki <port>   (zwykle przez bash tests/supabase/uruchom.sh moduly)
import postgres from 'npm:postgres@3.4.5';
import * as impo from '../../supabase/functions/qimpo/app.ts';
import * as pytania from '../../supabase/functions/qpytania/app.ts';
import * as fiszki from '../../supabase/functions/qfiszki/app.ts';

const ROOT = new URL('../../', import.meta.url).pathname;
const MOD = Deno.args[0] || 'impo', PORT = Number(Deno.args[1]) || 8797;
const APP = ({ impo, pytania, fiszki } as Record<string, typeof impo | typeof pytania | typeof fiszki>)[MOD];
const SCHEMA = 'q' + MOD;
const sql = postgres(Deno.env.get('DATABASE_URL')!, { prepare: false, max: 8, onnotice: () => {} });
export const TOKENS: Record<string, string> = { QIMPO_TOKEN: 'test-qimpo-token-0123456789abcdef01234', QPYTANIA_TOKEN: 'test-qpytania-token-0123456789abcdef0123', QFISZKI_TOKEN: 'test-qfiszki-token-0123456789abcdef01234' };
type Fx = { sheets: Record<string, { data: unknown[][] }> };

// Treść startowa z Apps Script modułu (starter_), gdy fikstura nie ma karty z hasłami albo kartami.
async function starter(): Promise<unknown[][]> {
  const src = await Deno.readTextFile(ROOT + MOD + '/apps_script.gs');
  return new Function(src + '\nreturn starter_();')();
}
// To, co wysyła arkusz przy „QUOZ: przenieś dane do bazy” (quozImportCore_ w <moduł>/apps_script.gs).
async function payload(fx: Fx) {
  const cfg: Record<string, unknown> = {};
  (fx.sheets['Sterowanie']?.data || []).slice(1).forEach((r) => { if (r[0] !== '' && r[0] !== undefined) cfg[String(r[0]).trim()] = r[1]; });
  const card = (n: string) => fx.sheets[n]?.data || [];
  if (MOD === 'impo') return { cfg, words: card('Hasła').length ? card('Hasła') : [['h'], ...await starter()], hist: card('Historia rund') };
  if (MOD === 'pytania') return { cfg, sesje: card('Sesje'), pytania: card('Pytania') };
  return { cfg, karty: card('Karty').length ? card('Karty') : [['h'], ...await starter()], grupy: card('Grupy'), uczestnicy: card('Uczestnicy'), postepy: card('Postępy') };
}
const qsec = (v: unknown) => (typeof v === 'string' && /^[=+\-@\t\r]/.test(v) && !/^[+\-]?\d[\d\s.,]*$/.test(v)) ? "'" + v : v;
const iso = /^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?Z$/;

async function reset() {
  const fx: Fx = JSON.parse(await Deno.readTextFile(ROOT + 'tests/' + MOD + '_fixture.json'));
  await sql`delete from wspolne.limity where klucz like ${'q' + MOD.charAt(0) + '_%'} or klucz like ${'ip|' + SCHEMA + '|%'}`;
  await sql.unsafe(`delete from ${SCHEMA}.kv`);
  if (MOD === 'fiszki') {   // import z quizu czyta pytania Q Quizu z bazy
    await sql`delete from qquiz.pytania`;
    const qs = (fx.sheets['Pytania']?.data || []).slice(1);
    if (qs.length) await sql`insert into qquiz.pytania ${sql(qs.map((r, i) => ({ poz: i + 1, v: sql.json(r.map((x) => x === null ? '' : x) as never) })))}`;
  }
  return await APP.importAll(sql, await payload(fx), true);
}
console.log(JSON.stringify(await reset()));

const CT: Record<string, string> = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png',
  '.css': 'text/css', '.woff2': 'font/woff2', '.md': 'text/markdown; charset=utf-8', '.webmanifest': 'application/manifest+json' };
Deno.serve({ port: PORT, onListen: () => console.log(`Q ${MOD} na Postgresie: http://localhost:${PORT}/${MOD}/`) }, async (req) => {
  const u = new URL(req.url);
  if (u.pathname === '/exec') {
    const body = req.method === 'POST' ? await req.text() : undefined;
    const r = new Request(req.url, { method: req.method, headers: { 'x-forwarded-for': req.headers.get('x-test-ip') || '127.0.0.1' }, body });
    return await APP.handle(r, sql, (k) => TOKENS[k]);
  }
  if (u.pathname === '/__reset') return Response.json(await reset());
  if (u.pathname === '/__created') return Response.json([]);
  if (u.pathname === '/__wipe') { await sql.unsafe(`delete from ${SCHEMA}.kv where klucz = 'przeniesiono'`); return Response.json({ ok: 1 }); }   // arkusz może przenieść dane jeszcze raz
  if (u.pathname === '/__sheet') {
    const n = u.searchParams.get('n') || '';
    let rows: unknown[][] | null = null;
    if (n === 'Karty' && MOD === 'fiszki') {
      rows = [fiszki.CHEAD, ...(await sql`select * from qfiszki.karty order by poz`).map((c) => [c.talia, c.przod, c.tyl, c.podp, c.aktywne ? 'TAK' : 'NIE', c.id])];
    } else {
      const r = await APP.report(sql, {}) as { sheets?: Record<string, unknown[][]> };
      rows = r.sheets?.[n] ?? null;
    }
    // Daty jak w arkuszu: tekst ISO (mock zwraca Date jako ISO); liczby zostają liczbami.
    return Response.json(rows ? rows.map((row) => row.map((v) => typeof v === 'string' && iso.test(v) ? v : qsec(v))) : null);
  }
  let f = u.pathname === '/' ? `/${MOD}/index.html` : decodeURIComponent(u.pathname);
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
