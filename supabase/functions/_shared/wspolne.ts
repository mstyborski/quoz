// QUOZ na Supabase: wspólne narzędzia serwerów modułów (czas w strefie Warszawy, limity, PIN-y, odpowiedzi JSON).
// Kontrakt API jak w Apps Script (docs/ARCHITEKTURA.md): GET ?action=…, POST z JSON w treści wysłanej jako text/plain
// (bez zapytania wstępnego CORS), odpowiedź JSON { ok: 1, … } albo { ok: 0, error }.
import postgres from 'npm:postgres@3.4.5';

export type Sql = ReturnType<typeof postgres>;
export const TZ = 'Europe/Warsaw';

// Połączenie z bazą: w Supabase zmienna SUPABASE_DB_URL (rola postgres, omija RLS), lokalnie DATABASE_URL.
let _sql: Sql | null = null;
export function db(): Sql {
  if (_sql) return _sql;
  const url = Deno.env.get('DATABASE_URL') || Deno.env.get('SUPABASE_DB_URL');
  if (!url) throw new Error('Brak adresu bazy (SUPABASE_DB_URL).');
  _sql = postgres(url, { prepare: false, max: 3, idle_timeout: 20, onnotice: () => {} });
  return _sql;
}

export const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST, OPTIONS', 'Access-Control-Allow-Headers': 'content-type' };
export function json(o: unknown, status = 200): Response {
  return new Response(JSON.stringify(o), { status, headers: { ...CORS, 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });
}

// ---------- czas ----------
const fmt = (opts: Intl.DateTimeFormatOptions) => new Intl.DateTimeFormat('sv-SE', { timeZone: TZ, ...opts });
const FD = fmt({ year: 'numeric', month: '2-digit', day: '2-digit' });
const FS = fmt({ year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hour12: false });
export function today(): string { return FD.format(new Date()); }
export function dayOf(t: Date): string { return FD.format(t); }
export function stamp(v: unknown): string {
  if (!v) return '';
  const t = v instanceof Date ? v : new Date(String(v));
  return isNaN(t.getTime()) ? String(v) : FS.format(t).replace(',', '');
}
export function day(v: unknown): string {
  if (v instanceof Date) return dayOf(v);
  const s = String(v ?? '').replace(/^'/, '');
  return /^\d{4}-\d{2}-\d{2}/.test(s) ? s.slice(0, 10) : '';
}
export function hhmm(v: unknown): string {
  const m = String(v ?? '').replace(/^'/, '').match(/^(\d{1,2}):(\d{2})/);
  return m && +m[1] < 24 && +m[2] < 60 ? ('0' + m[1]).slice(-2) + ':' + m[2] : '';
}
export function clean(s: unknown, n: number): string { return String(s ?? '').replace(/\s+/g, ' ').trim().slice(0, n); }

// ---------- limity ----------
// Licznik w oknie czasowym (sekundy). bump zwiększa i zwraca nową wartość, peek tylko odczytuje.
export async function bump(sql: Sql, key: string, sec: number): Promise<number> {
  const [r] = await sql`
    insert into wspolne.limity as l (klucz, licznik, do_kiedy) values (${key}, 1, now() + make_interval(secs => ${sec}))
    on conflict (klucz) do update set
      licznik = case when l.do_kiedy < now() then 1 else l.licznik + 1 end,
      do_kiedy = case when l.do_kiedy < now() then now() + make_interval(secs => ${sec}) else l.do_kiedy end
    returning licznik`;
  return r.licznik;
}
export async function peek(sql: Sql, key: string): Promise<number> {
  const [r] = await sql`select licznik from wspolne.limity where klucz = ${key} and do_kiedy >= now()`;
  return r ? r.licznik : 0;
}

// Brama każdego POST-a: rozmiar treści i liczba żądań z jednego adresu na minutę (klasa za jednym NAT-em mieści się z zapasem).
export const LIMIT = { maxBody: 250000, perIpPerMin: 1200 };
export async function gate(sql: Sql, req: Request, body: string, modul: string): Promise<Record<string, unknown> | null> {
  if (body.length > LIMIT.maxBody) return { ok: 0, error: 'Żądanie jest zbyt duże.' };
  const ip = (req.headers.get('x-forwarded-for') || '').split(',')[0].trim() || 'brak';
  const n = await bump(sql, `ip|${modul}|${ip}|${Math.floor(Date.now() / 60000)}`, 120);
  if (n > LIMIT.perIpPerMin) return { ok: 0, busy: 1, error: 'Serwer jest chwilowo przeciążony. Spróbuj ponownie za minutę.' };
  return null;
}

// ---------- PIN-y ----------
// PBKDF2-SHA256 z losową solą. Zapis: iteracje$sól$skrót (base64). PIN nigdy nie leży w bazie jawnym tekstem.
const ITER = 60000;
const b64 = (a: ArrayBuffer | Uint8Array) => btoa(String.fromCharCode(...new Uint8Array(a)));
const unb64 = (s: string) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0)) as Uint8Array<ArrayBuffer>;
async function derive(pin: string, salt: Uint8Array<ArrayBuffer>, iter: number): Promise<string> {
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(pin), 'PBKDF2', false, ['deriveBits']);
  return b64(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt, iterations: iter }, key, 256));
}
export async function hashPin(pin: string): Promise<string> {
  const salt = crypto.getRandomValues(new Uint8Array(16));
  return `${ITER}$${b64(salt)}$${await derive(pin, salt, ITER)}`;
}
export async function checkPin(pin: string, stored: string): Promise<boolean> {
  const [it, salt, h] = String(stored || '').split('$');
  if (!it || !salt || !h || !pin) return false;
  return safeEq(await derive(pin, unb64(salt), Number(it)), h);
}
export function safeEq(a: string, b: string): boolean {
  if (a.length !== b.length) return false;
  let x = 0; for (let i = 0; i < a.length; i++) x |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return x === 0;
}

export async function log(sql: Sql, modul: string, aktor: string, operacja: string, obiekt = '') {
  await sql`insert into wspolne.dziennik_dostepu (modul, aktor, operacja, obiekt) values (${modul}, ${aktor}, ${operacja}, ${obiekt})`;
}
