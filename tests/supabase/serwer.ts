// Lokalny serwer testowy Q Matury na Postgresie: ten sam kod co Edge Function (supabase/functions/qmatura/app.ts),
// strony z repozytorium z podmienionym SCRIPT_URL i pomocnicze adresy testów jak w tests/server.js:
// /__reset (pusta baza + dane z tests/matura_fixture.json przez import z arkusza), /__sheet?n=<karta> (eksport do arkusza),
// /__cleanup (wymuszone usunięcie uczniów 30 dni po końcu dostępu),
// /__przerwa (31 minut bez aktywności: następne otwarcie aplikacji liczy się jako nowe wejście), /__dni?n=14 (pytania o opinię zamknięte n dni wcześniej),
// /__nabor?n=29 (prośby o dostęp wysłane n dni wcześniej).
// Użycie: bash tests/supabase/uruchom.sh   (zakłada lokalny Postgres i uruchamia ten serwer na porcie 8794)
import postgres from 'npm:postgres@3.4.5';
import { cleanup, exportSheets, handle, importSheets } from '../../supabase/functions/qmatura/app.ts';

const ROOT = new URL('../../', import.meta.url).pathname;
const PORT = Number(Deno.args[0]) || 8794;
const FIX = Deno.env.get('FIX') || ROOT + 'tests/matura_fixture.json';
const sql = postgres(Deno.env.get('DATABASE_URL')!, { prepare: false, max: 4, onnotice: () => {} });
const env: Record<string, string> = { QUOZ_IMPORT_TOKEN: 'test-import-token-0123456789abcdef0123', QUOZ_EXPORT_TOKEN: 'test-export-token-0123456789abcdef0123',
  // Supabase Auth zastępuje tu atrapa pod /auth/v1 na tym samym porcie (logowanie Google, Apple i e-mailem w tests/e2e_matura_logowanie.py)
  SUPABASE_URL: `http://localhost:${PORT}`, SUPABASE_ANON_KEY: 'test-anon-key', SUPABASE_SERVICE_ROLE_KEY: 'test-service-key' };

// ---------- atrapa Supabase Auth (PKCE, wiadomość z linkiem i kodem, /user, /logout, usuwanie kont) ----------
// /__auth?email=…&prov=google  ustala, kim „jest” uczeń w Google lub Apple przy następnym logowaniu
// /__auth/mail?email=…         ostatnia „wysłana” wiadomość: {otp, link}
// /__auth/deleted              identyfikatory kont usuniętych przez serwer Q Matury
type AUser = { id: string; email: string; prov: string; at?: string };
const A = { next: { email: 'ola.google@example.com', prov: 'google' }, users: new Map<string, AUser>(), codes: new Map<string, { ch: string; u: AUser; to: string }>(),
  tokens: new Map<string, AUser>(), mail: new Map<string, { otp: string; link: string; ch: string }>(), deleted: [] as string[] };
const b64u = (b: ArrayBuffer) => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const sha = async (v: string) => b64u(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(v)));
function auser(email: string, prov: string): AUser {
  const k = prov + ':' + email; let u = A.users.get(k);
  if (!u) { u = { id: crypto.randomUUID(), email, prov, at: new Date().toISOString() }; A.users.set(k, u); }
  return u;
}
function session(u: AUser) { const t = 'tok-' + crypto.randomUUID() + '-' + 'x'.repeat(20); A.tokens.set(t, u); return { access_token: t, token_type: 'bearer', expires_in: 3600, refresh_token: 'r', user: { id: u.id } }; }
async function authMock(req: Request, u: URL): Promise<Response> {
  const p = u.pathname.slice('/auth/v1/'.length), cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': '*', 'Access-Control-Allow-Methods': '*' };
  const J = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json', ...cors } });
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (p !== 'authorize' && req.headers.get('apikey') !== env.SUPABASE_ANON_KEY && req.headers.get('apikey') !== env.SUPABASE_SERVICE_ROLE_KEY) return J({ msg: 'No API key found in request' }, 401);
  if (p === 'authorize') {
    const to = u.searchParams.get('redirect_to') || '', prov = u.searchParams.get('provider') || '';
    if (u.searchParams.get('code_challenge_method') !== 's256' || !u.searchParams.get('code_challenge')) return J({ error: 'pkce' }, 400);
    if (A.next.prov === 'cancel') return Response.redirect(to + '?error=access_denied&error_description=User+cancelled', 302);
    const code = crypto.randomUUID(); A.codes.set(code, { ch: u.searchParams.get('code_challenge')!, u: auser(A.next.email, prov), to });
    return Response.redirect(to + '?code=' + code, 302);
  }
  const body = req.method === 'POST' ? await req.json().catch(() => ({})) : {};
  if (p.startsWith('token')) {
    const c = A.codes.get(body.auth_code); A.codes.delete(body.auth_code);
    if (!c || c.ch !== await sha(String(body.code_verifier))) return J({ error: 'invalid_grant', error_description: 'invalid flow state' }, 400);
    return J(session(c.u));
  }
  if (p.startsWith('otp')) {
    const email = String(body.email || ''), code = crypto.randomUUID(), otp = String(100000 + Math.floor(Math.random() * 899999));
    const to = u.searchParams.get('redirect_to') || '';
    A.mail.set(email, { otp, link: to + '?code=' + code, ch: body.code_challenge });
    A.codes.set(code, { ch: body.code_challenge, u: auser(email, 'email'), to });
    return J({});
  }
  if (p === 'verify') {
    const m = A.mail.get(body.email);
    if (!m || m.otp !== String(body.token)) return J({ error_description: 'Token has expired or is invalid' }, 403);
    A.mail.delete(body.email); return J(session(auser(body.email, 'email')));
  }
  if (p === 'user') {
    const t = (req.headers.get('authorization') || '').replace(/^Bearer /, ''), x = A.tokens.get(t);
    if (!x) return J({ msg: 'invalid JWT' }, 401);
    return J({ id: x.id, email: x.email, email_confirmed_at: '2026-12-10T10:00:00Z', app_metadata: { provider: x.prov }, identities: [{ provider: x.prov }] });
  }
  if (p.startsWith('logout')) { A.tokens.delete((req.headers.get('authorization') || '').replace(/^Bearer /, '')); return new Response(null, { status: 204, headers: cors }); }
  if (p === 'admin/users' && req.method === 'GET') {
    if (req.headers.get('apikey') !== env.SUPABASE_SERVICE_ROLE_KEY) return J({ msg: 'User not allowed' }, 403);
    const n = Number(u.searchParams.get('per_page')) || 50, i = (Number(u.searchParams.get('page')) || 1) - 1;
    return J({ users: [...A.users.values()].slice(i * n, i * n + n).map((x) => ({ id: x.id, email: x.email, created_at: x.at, last_sign_in_at: x.at, app_metadata: { provider: x.prov } })) });
  }
  if (p.startsWith('admin/users/') && req.method === 'DELETE') { for (const [k, x] of A.users) if (x.id === p.slice('admin/users/'.length)) A.users.delete(k); A.deleted.push(p.slice('admin/users/'.length)); return J({}); }
  return J({ error: 'not found' }, 404);
}

async function reset() {
  await sql`truncate wspolne.limity, wspolne.dziennik_dostepu, wspolne.ustawienia, qmatura.konta`;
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
    const r = new Request(req.url, { method: req.method, headers: { 'x-forwarded-for': req.headers.get('x-test-ip') || '127.0.0.1' }, body: req.method === 'POST' ? await req.text() : undefined });
    return await handle(r, sql, (k) => env[k]);
  }
  if (u.pathname.startsWith('/auth/v1/')) return await authMock(req, u);
  if (u.pathname === '/__auth') { A.next = { email: u.searchParams.get('email') || '', prov: u.searchParams.get('prov') || 'google' }; return Response.json(A.next); }
  if (u.pathname === '/__auth/mail') return Response.json(A.mail.get(u.searchParams.get('email') || '') ?? null);
  if (u.pathname === '/__auth/deleted') return Response.json(A.deleted);
  if (u.pathname === '/__auth/cofnij') { const x = auser(u.searchParams.get('email') || '', u.searchParams.get('prov') || 'google'); x.at = new Date(Date.now() - (Number(u.searchParams.get('dni')) || 0) * 864e5).toISOString(); return Response.json(x); }   // ostatnie logowanie n dni temu
  if (u.pathname === '/__auth/token') { const x = auser(u.searchParams.get('email') || '', u.searchParams.get('prov') || 'google'); return Response.json(session(x)); }
  if (u.pathname === '/__reset') { A.users.clear(); A.tokens.clear(); A.deleted.length = 0; return Response.json(await reset()); }
  if (u.pathname === '/__cleanup') return Response.json({ ok: 1, n: await cleanup(sql, (k) => env[k], true) });
  if (u.pathname === '/__przerwa') { await sql`update qmatura.prosby set ostatnie = now() - interval '31 minutes'`; return Response.json({ ok: 1 }); }
  if (u.pathname === '/__dni') {   // cofa daty zamknięcia pytań o n dni
    await sql`update qmatura.prosby set pytania = (select jsonb_object_agg(key, (value::date - ${Number(u.searchParams.get('n')) || 0}::int)::text) from jsonb_each_text(pytania)) where pytania <> '{}'`;
    return Response.json({ ok: 1 });
  }
  if (u.pathname === '/__nabor') {   // cofa prośby o dostęp o n dni
    const n = Number(u.searchParams.get('n')) || 0;
    await sql`update qmatura.nabor set utworzono = utworzono - make_interval(days => ${n}), rozpatrzono = rozpatrzono - make_interval(days => ${n})`; return Response.json({ ok: 1 });
  }
  if (u.pathname === '/__pakiet') {   // wykupiony pakiet ucznia (?kod=ABC-234&p=PP; puste p = bez ograniczeń)
    await sql`update qmatura.uczniowie set pakiet = ${u.searchParams.get('p') || null} where kod = ${u.searchParams.get('kod')}`; return Response.json({ ok: 1 });
  }
  if (u.pathname === '/__sheet') return Response.json((await exportSheets(sql))[u.searchParams.get('n') || ''] ?? null);
  let f = u.pathname === '/' ? '/matura/index.html' : decodeURIComponent(u.pathname);
  if (f.endsWith('/')) f += 'index.html';
  // treści arkuszy wydaje tylko serwer; w testach publicznych plików nie ma, jak po ich usunięciu ze stron
  if (f.startsWith('/matura/data/arkusze/')) return new Response(null, { status: 404 });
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
