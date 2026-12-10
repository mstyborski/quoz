// Wspólne części serwerów małych modułów QUOZ (Q Impo, Q Pytania, Q Fiszki): ustawienia z karty Sterowanie,
// PIN prowadzącego, token arkusza, publikacja zmian z arkusza i znacznik zmian do raportu.
// Każdy z tych modułów ma w swoim schemacie tabelę kv (klucz, v jsonb, zmiana).
import { bump, checkPin, hashPin, json, log, peek, safeEq, type Sql } from './wspolne.ts';

// deno-lint-ignore no-explicit-any
export type O = Record<string, any>;
export type Def = { label: string; def: string | number; opts?: string[]; hidden?: boolean };
export const PIN_LABEL = 'PIN prowadzącego';
export const PALS = ['Morska', 'Jasna', 'Grafit i limonka', 'Bordo i złoto', 'Zielony las', 'Fiolet', 'Granat i czerwień'];

// Skrót djb2 jak w Apps Script (hash_): skróty urządzeń w Q Pytaniach i dawne skróty PIN-ów w Q Fiszkach muszą się zgadzać.
export function djb(s: string): string {
  let h = 5381; s = String(s);
  for (let i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0;
  return h.toString(36);
}
export const nkey = (n: unknown) => String(n ?? '').trim().toLowerCase().replace(/\s+/g, ' ');
// Komórka z arkusza: apostrof chroniący przed formułą nie jest częścią treści.
export const cell = (v: unknown) => v === null || v === undefined ? '' : String(v).replace(/^'/, '');
export const yes = (v: unknown) => cell(v).trim().toUpperCase() === 'TAK';
export const tn = (b: boolean) => b ? 'TAK' : 'NIE';
export function time(v: unknown): Date | null {
  if (v === null || v === undefined || v === '') return null;
  const t = v instanceof Date ? v : new Date(typeof v === 'number' ? v : String(v));
  return isNaN(t.getTime()) ? null : t;
}

export class Kv {
  constructor(public sql: Sql, public schema: string) {}
  async all(): Promise<O> {
    const m: O = {};
    (await this.sql`select klucz, v from ${this.sql(this.schema)}.kv`).forEach((r) => { m[r.klucz] = r.v; });
    return m;
  }
  async put(k: string, v: unknown) {
    await this.sql`insert into ${this.sql(this.schema)}.kv (klucz, v, zmiana) values (${k}, ${this.sql.json(v as never)}, now())
      on conflict (klucz) do update set v = excluded.v, zmiana = now()`;
  }
}

// Ustawienia: etykieta → wartość (tekst). Brak wartości = domyślna z listy SETDEF modułu.
export function setting(defs: Def[], raw: O, label: string): string {
  const d = defs.find((o) => o.label === label);
  const v = raw[label];
  return v !== undefined && v !== null && String(v) !== '' ? String(v) : (d ? String(d.def) : '');
}
export function panelSettings(defs: Def[], raw: O) {
  return defs.filter((o) => !o.hidden).map((o) => ({ label: o.label, value: setting(defs, raw, o.label), opts: o.opts || null }));
}

// PIN prowadzącego: skrót PBKDF2 w kv 'pin'. Sprawdzony PIN pamiętamy kilka minut w pamięci instancji, bo panel
// wysyła go przy każdym odświeżeniu (60 000 iteracji to kilkadziesiąt milisekund).
const pinMemo = new Map<string, number>();
export async function pinErr(sql: Sql, pfx: string, pin: O | undefined, given: unknown): Promise<O | null> {
  if (await peek(sql, pfx + '_pinfail') >= 10) return { ok: 0, error: 'Zbyt wiele błędnych PIN-ów. Spróbuj ponownie za 10 minut.' };
  const h = pin && pin.h ? String(pin.h) : '';
  if (!h) return { ok: 0, error: 'Nie ustawiono PIN-u prowadzącego (arkusz, karta Sterowanie).' };
  const g = String(given ?? '').trim(), key = h + '|' + g, t = pinMemo.get(key);
  if (t && t > Date.now()) return null;
  if (!(await checkPin(g, h))) { await bump(sql, pfx + '_pinfail', 600); return { ok: 0, error: 'pin' }; }
  if (pinMemo.size > 200) pinMemo.clear();
  pinMemo.set(key, Date.now() + 5 * 60000);
  return null;
}
export async function pinValue(pin: string) { return pin ? { h: await hashPin(pin), n: pin.length } : {}; }

// Token arkusza (sekret modułu w Supabase); błędny token liczy się do limitu.
export async function tokenErr(sql: Sql, pfx: string, given: unknown, real: string | undefined): Promise<Response | null> {
  const tok = real || '';
  if (await peek(sql, pfx + '_token_blad') >= 20) return json({ ok: 0, error: 'Zbyt wiele błędnych tokenów. Spróbuj za 10 minut.' });
  if (tok.length < 32 || !safeEq(String(given ?? ''), tok)) { await bump(sql, pfx + '_token_blad', 600); return json({ ok: 0, error: 'token' }); }
  return null;
}

// Publikacja z arkusza: zmienione wiersze karty Sterowanie (PIN trafia do bazy tylko jako skrót).
export async function publishCfg(kv: Kv, modul: string, cfg: O | undefined): Promise<{ pin: boolean }> {
  const m = await kv.all(), raw: O = { ...(m.ustawienia || {}) };
  let pinSet = !!(m.pin && m.pin.h);
  if (cfg && typeof cfg === 'object') {
    for (const [k, v] of Object.entries(cfg)) {
      const label = String(k).trim().slice(0, 120); if (!label) continue;
      if (label === PIN_LABEL) {
        const p = cell(v).trim().slice(0, 40);
        if (p && p.indexOf('(w bazie') !== 0) { await kv.put('pin', await pinValue(p)); pinSet = true; await log(kv.sql, modul, 'arkusz', 'pin'); }
        continue;
      }
      raw[label] = cell(v).slice(0, 2000);
    }
    await kv.put('ustawienia', raw);
  }
  return { pin: pinSet };
}

// Znacznik zmian do raportu: najpóźniejsza zmiana w podanych zapytaniach (każde zwraca kolumnę t).
export async function stamp(sql: Sql, schema: string, parts: string[]): Promise<string> {
  const q = parts.concat([`select max(zmiana) as t from ${schema}.kv`]).map((p) => `(${p})`).join(' union all ');
  const [r] = await sql.unsafe(`select max(t) as t from (${q}) x`);
  return r && r.t ? new Date(r.t).toISOString() : '';
}
export const moved = (m: O) => !!m.przeniesiono;
