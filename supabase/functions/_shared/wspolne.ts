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

// Cofnięcie zarezerwowanej próby (tylko w trwającym oknie).
async function unbump(sql: Sql, keys: string[]) {
  await sql`update wspolne.limity set licznik = greatest(licznik - 1, 0) where klucz = any(${keys}) and do_kiedy >= now()`;
}

// Adres, z którego przyszło żądanie, do liczenia błędnych prób. Cloudflare przed Supabase nadpisuje cf-connecting-ip, a pierwszy
// element x-forwarded-for może podać sam klient, dlatego oprócz limitu na adres jest zawsze limit łączny. IPv6 liczymy całą siecią /64.
export function ipOf(req: Request): string {
  const ip = (req.headers.get('cf-connecting-ip') || (req.headers.get('x-forwarded-for') || '').split(',')[0]).trim().slice(0, 60);
  if (ip.indexOf(':') < 0 || ip.indexOf('.') > 0) return ip || 'brak';
  const [a, b] = ip.toLowerCase().split('::'), l = a ? a.split(':') : [], r = b ? b.split(':') : [];
  const full = b === undefined ? l : [...l, ...Array(Math.max(0, 8 - l.length - r.length)).fill('0'), ...r];
  return full.slice(0, 4).map((x) => x.replace(/^0+(?=.)/, '')).join(':') + '::/64';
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
// Sprawdzony PIN pamiętamy kilka minut w pamięci instancji (60 000 iteracji to kilkadziesiąt milisekund).
const pinMemo = new Map<string, number>();
const memoOk = (k: string) => (pinMemo.get(k) || 0) > Date.now();
function memoSet(k: string) { if (pinMemo.size > 2000) pinMemo.clear(); pinMemo.set(k, Date.now() + 5 * 60000); }
export async function pinOk(pin: string, h: string): Promise<boolean> {
  const k = h + '|' + pin;
  if (memoOk(k)) return true;
  if (!(await checkPin(pin, h))) return false;
  memoSet(k); return true;
}

// ---------- limit prób PIN-u ----------
// Próba jest zliczana przed sprawdzeniem PIN-u (jedną instrukcją SQL), a po trafieniu zwracana, więc wysłanie wielu PIN-ów naraz
// nie omija limitu. Liczniki: adres (na) i łącznie (lacz). Urządzenie, na którym wcześniej podano dobry PIN, ma własny licznik,
// dlatego cudze błędne próby, także z tej samej sieci w sali, nie zamykają panelu prowadzącemu.
// Urządzenie to losowy identyfikator z przeglądarki (pole dev, quoz-config.js); w bazie jest tylko jego skrót związany z kontem
// i skrótem PIN-u, więc zmiana PIN-u kasuje zaufanie. mod: przedrostek kluczy, np. 'qm_pin'.
export type Konto = { konto: string; h: string; ok?: () => Promise<boolean> };
export type Proba = { mod: string; ip: string; dev?: unknown; pin: string; konta: Konto[]; na?: number; lacz?: number; pula?: string };
const OKNO = 600, ZNANE_DNI = 90;
async function skrot(s: string) { return b64(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s))).slice(0, 32); }
// Wynik: konto, do którego pasuje PIN, null (błędny PIN) albo 'limit'.
export async function probaPin(sql: Sql, p: Proba): Promise<Konto | null | 'limit'> {
  const dev = /^[A-Za-z0-9_-]{20,64}$/.test(String(p.dev ?? '')) ? String(p.dev) : '', na = p.na ?? 10, lacz = p.lacz ?? 50;
  const dobry = (k: Konto) => k.ok ? k.ok() : pinOk(p.pin, k.h);
  const mk = (k: Konto) => [p.mod, k.konto, dev, k.h, p.pin].join('|');
  if (dev) for (const k of p.konta) if (memoOk(mk(k))) return k;
  // rezerwacja próby we wszystkich podanych licznikach; nadmiar w pierwszym nie obciąża następnych
  const proba = async (limity: [string, number][], konta: Konto[]): Promise<Konto | null | 'limit'> => {
    const wziete: string[] = [];
    try {
      for (const [k, max] of limity) {
        if (await bump(sql, k, OKNO) > max) { if (wziete.length) await unbump(sql, wziete); return 'limit'; }
        wziete.push(k);
      }
      for (const k of konta) if (await dobry(k)) { await unbump(sql, wziete); return k; }
      return null;
    } catch (e) { if (wziete.length) await unbump(sql, wziete).catch(() => {}); throw e; }
  };
  const klucze = new Map<Konto, string>(), nieznane: Konto[] = [];
  let limit = false;
  if (dev) for (const k of p.konta) klucze.set(k, `${p.mod}|zn|${await skrot([k.konto, dev, k.h].join('|'))}`);
  const znane = dev ? new Set((await sql`select klucz from wspolne.limity where klucz = any(${[...klucze.values()]}) and do_kiedy >= now()`).map((r) => r.klucz)) : new Set();
  const trafione = async (k: Konto) => {
    if (dev) {
      await sql`insert into wspolne.limity (klucz, licznik, do_kiedy) values (${klucze.get(k)!}, 0, now() + make_interval(days => ${ZNANE_DNI}))
        on conflict (klucz) do update set do_kiedy = excluded.do_kiedy`;
      memoSet(mk(k));
      // przy okazji porządek: adresy i dawne liczniki nie zostają w bazie dłużej niż dobę po końcu okna
      if (Math.random() < 0.05) await sql`delete from wspolne.limity where do_kiedy < now() - interval '1 day'`;
    }
    return k;
  };
  for (const k of p.konta) {
    if (!znane.has(klucze.get(k))) { nieznane.push(k); continue; }
    const r = await proba([[klucze.get(k)!.replace('|zn|', '|ur|'), na]], [k]);
    if (r === 'limit') limit = true; else if (r) return await trafione(r);
  }
  if (nieznane.length) {
    const pula = p.pula ?? nieznane[0].konto;
    const r = await proba([[`${p.mod}|ip|${p.ip}`, na], [`${p.mod}|all|${pula}`, lacz]], nieznane);
    if (r === 'limit') limit = true; else if (r) return await trafione(r);
  }
  return limit ? 'limit' : null;
}
export const ZA_DUZO = 'Zbyt wiele błędnych PIN-ów. Spróbuj ponownie za 10 minut.';

// Kody losowe (6 i więcej znaków): zliczamy tylko nietrafione, żeby cała klasa mogła wejść jednocześnie. Limit na adres i łączny.
export async function kodLimit(sql: Sql, mod: string, ip: string, na = 30, lacz = 300): Promise<boolean> {
  return await peek(sql, `${mod}|ip|${ip}`) >= na || await peek(sql, `${mod}|all`) >= lacz;
}
export async function kodZly(sql: Sql, mod: string, ip: string, na = 30) {
  if (await bump(sql, `${mod}|ip|${ip}`, OKNO) <= na) await bump(sql, `${mod}|all`, OKNO);
}

export function safeEq(a: string, b: string): boolean {
  if (a.length !== b.length) return false;
  let x = 0; for (let i = 0; i < a.length; i++) x |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return x === 0;
}

export async function log(sql: Sql, modul: string, aktor: string, operacja: string, obiekt = '') {
  await sql`insert into wspolne.dziennik_dostepu (modul, aktor, operacja, obiekt) values (${modul}, ${aktor}, ${operacja}, ${obiekt})`;
}
