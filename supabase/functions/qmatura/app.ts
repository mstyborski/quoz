// Q Matura na Supabase: ten sam kontrakt API co matura/apps_script.gs (login, sync, admin, survey, meet, GET config),
// dane w Postgresie (schemat qmatura). Treści arkuszy (qmatura.arkusze) wydaje tylko uczniom z czynnym dostępem i prowadzącym.
// Uprawnienia sprawdza serwer: uczeń widzi tylko siebie, nauczyciel swoich uczniów, właściciel wszystkich.
// Dodatkowo: import z arkusza Google (jednorazowe przeniesienie) i eksport do arkusza (raporty właściciela), oba na token.
import { bump, clean, day, gate, hashPin, hhmm, ipOf, json, kodLimit, kodZly, log, peek, probaPin, safeEq, type Sql, stamp, today, ZA_DUZO } from '../_shared/wspolne.ts';

const M = 'qmatura';
type O = Record<string, any>;

// ---------- stałe zgodne z arkuszem ----------
export const HEAD: Record<string, string[]> = {
  Sterowanie: ['Ustawienie', 'Wartość'],
  Uczniowie: ['Kod', 'Imię i nazwisko', 'Poziom', 'Tryb', 'Aktywny', 'E-mail Google (na później)', 'Utworzono', 'Ostatnia aktywność', 'Data lekcji (puste = domyślna)', 'Pula (nie edytuj)', 'Pula od', 'Ustawienia (nie edytuj)', 'Uwagi', 'Nauczyciel (login; puste = właściciel)', 'Widzi spotkania (TAK/NIE)', 'Oznaczenie', 'Dostęp do (puste = bez terminu)'],
  Nauczyciele: ['Login', 'Imię i nazwisko', 'PIN', 'Aktywny', 'E-mail', 'Utworzono', 'Ostatnie logowanie', 'Data lekcji (domyślna)', 'Liczba zadań w puli', 'Uwagi', 'Oznaczenie', 'Szkoła lub miasto', 'Dostęp do (puste = bez terminu)', 'Limit uczniów (puste = bez limitu)'],
  'Próby': ['Kod', 'Zadanie', 'Data', 'Znacznik czasu', 'Punkty', 'Maks.', 'Czas rozwiązywania (s)', 'Podpowiedzi', 'Wykryty błąd', 'Id (nie zmieniaj)', 'Pewność (1–3)', 'Tryb'],
  'Zgłoszenia': ['Kod', 'Zadanie', 'Data', 'Odczucie', 'Powody', 'Notatka ucznia', 'Punkty', 'Maks.', 'Wykryty błąd', 'Omówione', 'Id (nie zmieniaj)'],
  Zdarzenia: ['Kod', 'Rodzaj', 'Zadanie', 'Data', 'Typ zadania', 'Id (nie zmieniaj)'],
  Pomoce: ['Kod', 'Data', 'Narzędzie', 'Czas (s)', 'Skąd', 'Zadanie', 'Id (nie zmieniaj)'],
  Spotkania: ['Kod ucznia', 'Data', 'Godzina', 'Czas (min)', 'Rodzaj', 'Opłacone', 'Notatka', 'Nauczyciel (login)', 'Utworzono', 'Id (nie zmieniaj)', 'Status', 'Terminy', 'Uwaga ucznia', 'Odpowiedź ucznia'],
  Ankieta: ['Miesiąc', 'Wersja ankiety', 'S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8', 'S9', 'S10', 'W1', 'W2', 'W3', 'Co pomaga', 'Co zmienić', 'Id (nie zmieniaj)'],
  'Opowieści': ['Zadanie', 'Skrót opowieści (nie zmieniaj)', 'Sprawdzono'],
};
const TRYB: Record<string, string> = { a: 'arkusz po kolei', w: 'wybór ucznia', r: 'po opowieści', g: 'przykład z luką' };
const FEELS: Record<string, string> = { ok: 'Rozumiem', doubt: 'Mam wątpliwość', talk: 'Chcę omówić', slip: 'Rozumiem, pomyłka' };
const PSRC: Record<string, 1> = { zadanie: 1, menu: 1, ciekawostka: 1 };
// rodzaje serii zadań (zdarzenie sesja); nazwy dla prowadzącego ma SEST w index.html
const SEST = ['proba', 'sciezka', 'tydzien', 'powtorki', 'dobrane', 'dzial', 'wybor', 'szybka', 'krok', 'wyzwania', 'przeszlosc'];
const MST: Record<string, 1> = { 'pasuje': 1, 'nie pasuje': 1, 'do wyboru': 1, 'prośba': 1 };
const DURS = [15, 30, 45, 60, 90];
const ANKN = 13;
const DEF = { nazwa: 'Q Matura', lekcja: '', pulaN: 8, google: false };
const quiet = (f: string) => f === 'ok' || f === 'slip';

export const ckey = (s: unknown) => String(s ?? '').toUpperCase().replace(/[^A-Z0-9]/g, '');
// sufiksy arkuszy: S – formuła 2015, X – dawny arkusz II, P w miejscu miesiąca – arkusz przykładowy, Q<n> – zestaw autorski
export const tid = (s: unknown) => /^(P[PR]-\d{4}-(?:\d{2}[SX]?|P|Q\d{1,2})|ZB-P[PR])-\d+(\.\d+)?(-B\d?)?$/.test(String(s)) ? String(s) : '';
const oid = (s: unknown) => /^[A-Z]{2}-\d{4}-[0-9P]{1,2}[SX]?-\d+(\.\d+)?(-B\d?)?$/.test(String(s)) ? String(s) : '';
const num = (v: unknown, d = 0) => { const x = Number(v); return isFinite(x) ? x : d; };
const clamp = (x: number, a: number, b: number) => Math.max(a, Math.min(b, x));
function newCode(): string { const a = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'; let o = ''; for (let i = 0; i < 6; i++) o += a.charAt(rnd(a.length)); return o.slice(0, 3) + '-' + o.slice(3); }
function newPin(): string { let p = ''; for (let i = 0; i < 6; i++) p += rnd(10); return p; }
function rnd(n: number) { return crypto.getRandomValues(new Uint32Array(1))[0] % n; }
function mid(): string { return 'M' + Date.now().toString(36) + rnd(1e4).toString(36); }
function slug(s: string): string {
  const m: Record<string, string> = { 'ą': 'a', 'ć': 'c', 'ę': 'e', 'ł': 'l', 'ń': 'n', 'ó': 'o', 'ś': 's', 'ź': 'z', 'ż': 'z' };
  const w = String(s).toLowerCase().replace(/[ąćęłńóśźż]/g, (x) => m[x]).replace(/[^a-z ]/g, '').trim().split(/\s+/);
  return (w.length > 1 ? w[0].charAt(0) + w[w.length - 1] : w[0] || 'nauczyciel').slice(0, 20);
}
const mst = (v: unknown) => { const s = String(v ?? '').trim().toLowerCase(); return MST[s] ? s : ''; };
function slot(x: any): string {
  const t = String(x ?? '').trim(), o = typeof x === 'object' && x ? x : { date: t.slice(0, 10), time: t.slice(11) };
  const d = day(o.date), h = hhmm(o.time); return d ? d + (h ? ' ' + h : '') : '';
}
function opts(v: unknown): string[] {
  const seen: Record<string, 1> = {};
  return (Array.isArray(v) ? v : String(v ?? '').split(';')).map(slot).filter((x) => { if (!x || seen[x]) return false; seen[x] = 1; return true; }).slice(0, 3);
}

// ---------- konfiguracja ----------
type Cfg = { title: string; lesson: string; poolN: number; google: boolean; providers: string[] };
async function cfg(sql: Sql): Promise<Cfg> {
  const rows = await sql`select klucz, wartosc from wspolne.ustawienia where modul = ${M}`;
  const c: O = { ...DEF }; rows.forEach((r: O) => { c[r.klucz] = r.wartosc; });
  return { title: String(c.nazwa || DEF.nazwa), lesson: day(c.lekcja), poolN: clamp(num(c.pulaN, 8) || 8, 3, 20), google: !!c.google,
    providers: (Array.isArray(c.logowanie) ? c.logowanie : []).filter((x: string) => PROV.includes(x)) };
}
async function setCfg(sql: Sql, k: string, v: unknown) {
  await sql`insert into wspolne.ustawienia (modul, klucz, wartosc) values (${M}, ${k}, ${sql.json(v as any)})
    on conflict (modul, klucz) do update set wartosc = excluded.wartosc`;
}
async function tcfg(sql: Sql, login: string | null, c: Cfg): Promise<Cfg> {
  if (!login) return c;
  const [t] = await sql`select ustawienia from wspolne.prowadzacy where login = ${login} and rola = 'teacher'`;
  const q = t?.ustawienia?.[M] || {}, o = { ...c };
  if (day(q.lekcja)) o.lesson = day(q.lekcja);
  if (num(q.pulaN)) o.poolN = clamp(num(q.pulaN), 3, 20);
  return o;
}

// ---------- uczniowie ----------
const UCOLS = 'kod, klucz, imie, poziom, tryb, aktywny, email, utworzono, ostatnio, data_lekcji::text as data_lekcji, pula, pula_od::text as pula_od, ustawienia, uwagi, nauczyciel, widzi_spotkania, etykieta, dostep_do::text as dostep_do, pakiet';
async function userByKey(sql: Sql, key: string): Promise<O | undefined> {
  const [u] = await sql.unsafe(`select ${UCOLS} from qmatura.uczniowie where klucz = $1`, [key]);
  return u;
}
async function auth(sql: Sql, d: O): Promise<O> {
  const key = ckey(d.code);
  if (key.length < 6) return { error: 'Wpisz swój kod (6 znaków, np. ABC-123).' };
  if (await kodLimit(sql, 'qm_kod', String(d._ip))) return { error: 'Zbyt wiele błędnych kodów. Spróbuj za 10 minut.' };
  const u = await userByKey(sql, key);
  if (!u) { await kodZly(sql, 'qm_kod', String(d._ip)); return { error: 'Nie znam tego kodu. Sprawdź go albo zapytaj prowadzącego.' }; }
  if (!u.aktywny) return { error: 'Twój dostęp jest wyłączony. Skontaktuj się z prowadzącym.' };
  if (ended(u)) return { error: ENDED(u) };
  return u;
}
// Termin dostępu (np. dostęp próbny do 31 stycznia): ostatni dzień działa w całości, od następnego serwer odmawia jak przy wyłączonym uczniu.
const MIES = ['stycznia', 'lutego', 'marca', 'kwietnia', 'maja', 'czerwca', 'lipca', 'sierpnia', 'września', 'października', 'listopada', 'grudnia'];
const plDay = (d: string) => +d.slice(8, 10) + ' ' + MIES[+d.slice(5, 7) - 1] + ' ' + d.slice(0, 4) + ' r.';
const ended = (u: O) => !!u.dostep_do && today() > u.dostep_do;
// Dane ucznia z dostępem czasowym serwer usuwa KEEP dni po ostatnim dniu dostępu (decyzja właściciela z 2026-12-21);
// uczeń wie o tym z ekranu logowania, z karty na Starcie i z wiadomości z kodem. Przedłużenie dostępu przesuwa datę.
const KEEP = 30;
const delDay = (d: string) => d ? new Date(Date.parse(d + 'T12:00:00Z') + KEEP * 864e5).toISOString().slice(0, 10) : '';
const ENDED = (u: O) => `Twój dostęp do Q Matury był ważny do ${plDay(u.dostep_do)} Konto i zapisane rozwiązania zostaną usunięte ${plDay(delDay(u.dostep_do))}, chyba że dostęp zostanie przedłużony. Jeśli chcesz ćwiczyć dalej, napisz do prowadzącego.`;
// Usuwa uczniów KEEP dni po końcu dostępu (razem z dziennikiem, spotkaniami i połączonymi kontami). Najwyżej co 10 minut na instancję.
let lastClean = 0;
export async function cleanup(sql: Sql, env: Env, force = false): Promise<number> {
  if (!force && Date.now() - lastClean < 600000) return 0;
  lastClean = Date.now();
  const old = await sql`select kod from qmatura.uczniowie where dostep_do is not null and dostep_do + ${KEEP}::int < ${today()}::date`;
  // konta nauczycieli z terminem (np. dostęp próbny) znikają tego samego dnia co ich uczniowie; uczeń z dłuższym terminem przechodzi do właściciela
  const tch = (await sql`select login, ustawienia->${M}->>'do' as do from wspolne.prowadzacy where rola = 'teacher'`)
    .filter((t: O) => day(t.do) && delDay(day(t.do)) < today()).map((t: O) => t.login);
  if (tch.length) {
    await sql`delete from wspolne.prowadzacy where rola = 'teacher' and login = any(${tch})`;
    await log(sql, M, 'system', 'usunięcie kont nauczycieli po końcu dostępu', String(tch.length));
  }
  // prośby o dostęp, które nie zakończyły się założeniem konta; przyjęte znikają razem z uczniem
  await sql`delete from qmatura.nabor where stan <> 'przyjeta' and coalesce(rozpatrzono, utworzono) < now() - make_interval(days => ${KEEP})`;
  await dropOrphans(sql, env, force);
  if (!old.length) return tch.length;
  const kody = old.map((r: O) => r.kod);
  const acc = (await sql`select auth_id::text as id from qmatura.konta where kod = any(${kody})`).map((r: O) => r.id);
  await sql`delete from qmatura.uczniowie where kod = any(${kody})`;
  await log(sql, M, 'system', 'usunięcie po końcu dostępu', String(kody.length));
  await dropAuth(env, acc);
  return kody.length + tch.length;
}
const tag = (v: unknown) => clean(v, 30);

// Najnowsza samoocena każdego zadania (jak jeden wiersz na zadanie w karcie Zgłoszenia) z informacją o omówieniu.
async function feels(sql: Sql, kod: string | null) {
  return await sql`
    select f.kod, f.zadanie, f.dzien::text as dzien, f.dane, f.uid, f.pierwszy,
      exists (select 1 from qmatura.omowienia o where o.kod = f.kod and o.zadanie = f.zadanie and o.kiedy >= f.przyjeto) as omowione
    from (select distinct on (kod, zadanie) kod, zadanie, dzien, dane, uid, przyjeto,
            min(id) over (partition by kod, zadanie) as pierwszy
          from qmatura.zdarzenia where rodzaj = 'feel' and (${kod}::text is null or kod = ${kod})
          order by kod, zadanie, id desc) f
    order by f.pierwszy`;
}

async function state(sql: Sql, u: O, c0: Cfg): Promise<O> {
  const c = await tcfg(sql, u.nauczyciel, c0);
  const ev = await sql`select rodzaj, zadanie, dzien::text as dzien, ts, dane from qmatura.zdarzenia
    where kod = ${u.kod} and rodzaj in ('attempt', 'skip', 'early', 'metoda') order by ts nulls first, id`;
  const attempts: O = {}, days: O = {}, skips: O[] = [], met: O[] = []; let early = 0;
  for (const e of ev) {
    const x = e.dane || {};
    if (e.rodzaj === 'attempt') {
      days[e.dzien] = 1;
      (attempts[e.zadanie] = attempts[e.zadanie] || []).push({ p: num(x.p), d: e.dzien, ts: num(e.ts), dt: num(x.dt) || null, h: num(x.h), diag: x.diag || null, c: num(x.c), tr: TRYB[x.tr] ? x.tr : null, ...(x.rv ? { rv: x.rv } : {}), ...(x.wg ? { wg: x.wg, wo: x.wo || '' } : {}) });
    } else if (e.rodzaj === 'metoda') met.push({ id: e.zadanie, p: x.p || '', ok: x.ok ? 1 : 0, w: num(x.w), d: e.dzien });
    else if (e.rodzaj === 'skip') skips.push({ id: e.zadanie || '', d: e.dzien, typ: String(x.typ || '') });
    else early++;
  }
  const feel: O = {};
  for (const f of await feels(sql, u.kod)) {
    const x = f.dane || {};
    feel[f.zadanie] = { f: FEELS[x.f] ? x.f : 'doubt', r: x.r || [], note: x.note || '', p: num(x.p), pkt: num(x.pkt) || 1, diag: x.diag || null, done: f.omowione, d: f.dzien };
  }
  const lesson = u.data_lekcji || c.lesson;
  return {
    name: u.imie, code: u.kod, level: u.poziom, mode: u.tryb, attempts, feel, skips, early, met: met.slice(-1000), days: Object.keys(days).filter(String),
    lesson, poolN: c.poolN, pool: u.pula.length ? { ids: u.pula, since: u.pula_od || '', lesson } : null, settings: u.ustawienia || {},
    last: stamp(u.ostatnio), mv: u.widzi_spotkania, ...(u.dostep_do ? { until: u.dostep_do, del: delDay(u.dostep_do) } : {}), ...(u.pakiet ? { pak: u.pakiet } : {}), meet: u.widzi_spotkania ? await smeets(sql, u) : [],
  };
}

async function login(sql: Sql, d: O, c: Cfg, env: Env) {
  await cleanup(sql, env);
  const r: O = d.auth ? await loginAuth(sql, d, c, env) : await loginCode(sql, d, c);
  if (r.ok) r.state.opn = await visit(sql, 'kod', r.state.code);
  return r;
}
async function loginCode(sql: Sql, d: O, c: Cfg) {
  const u = await auth(sql, d); if (u.error) return { ok: 0, error: u.error };
  return { ok: 1, today: today(), state: await state(sql, u, c) };
}

// ---------- treści arkuszy ----------
// Zadania, rozwiązania i opowieści wydajemy uczniowi z czynnym dostępem, a prowadzącemu przez op „arkusz” (admin).
// pakiet: null – bez ograniczeń, PP – tylko poziom podstawowy, PR – oba poziomy.
// odm: 1 – odmowa, której strona nie obchodzi innym źródłem; brak: 1 – arkusza nie ma w bazie.
const ARK_DZIEN = 300;   // pobrań na ucznia dziennie; strona pamięta arkusze, więc zwykłej pracy limit nie dotyka
async function dajArkusz(sql: Sql, d: O, pakiet: string | null): Promise<O> {
  const id = /^P[PR]-[0-9A-Z-]{4,12}$/.test(String(d.id)) ? String(d.id) : '';
  const [a] = id ? await sql`select poziom, skrot, dane from qmatura.arkusze where id = ${id}` : [];
  if (!a) return { ok: 0, brak: 1, error: 'Nie ma takiego arkusza.' };
  if (pakiet === 'PP' && a.poziom === 'PR') return { ok: 0, odm: 1, error: 'Ten arkusz należy do pakietu z poziomem rozszerzonym.' };
  return { ok: 1, h: a.skrot, ark: a.dane };
}
async function arkuszUcznia(sql: Sql, d: O): Promise<O> {
  const u = await auth(sql, d); if (u.error) return { ok: 0, odm: 1, error: u.error };
  if (await bump(sql, 'qm_ark|' + await hsh('ark|' + u.klucz), 86400) > ARK_DZIEN) return { ok: 0, odm: 1, error: 'Pobrano dziś bardzo dużo arkuszy. Spróbuj ponownie jutro.' };
  return await dajArkusz(sql, d, u.pakiet);
}

// ---------- opinie osób z dostępem próbnym ----------
// Wejście = otwarcie aplikacji po co najmniej 30 minutach przerwy. Opinie czyta tylko właściciel; napisać z menu może każdy.
// Nauczyciel: od czwartego wejścia prośba o ocenę i dwa zdania. „Nie teraz” odkłada ją o trzy wejścia, drugie „Nie teraz” ją kończy.
// Uczeń z terminem dostępu albo oznaczeniem: trzy krótkie pytania, po jednym naraz (pytanieDla). „Nie teraz” zamyka pytanie.
type Kto = 'kod' | 'login';
const OPN_MAX = 20;   // tyle opinii może wysłać jedna osoba
const PYT: Record<number, string[]> = { 1: ['start', 'trudne', 'latwe', 'rozw', 'blad', 'nic'], 2: ['rozw', 'podp', 'anim', 'powt', 'naucz', 'nic'], 3: ['tak', 'niewiem', 'nie'] };
const dniMiedzy = (a: string, b: string) => Math.round((Date.parse(b + 'T12:00:00Z') - Date.parse(a + 'T12:00:00Z')) / 864e5);
// 1: od czwartego wejścia; 2: 14 dni po zamknięciu pierwszego; 3: w ostatnim tygodniu dostępu (bez terminu: 14 dni po drugim).
// Gdy do końca dostępu zostały najwyżej dwa tygodnie, pytań 1 i 2 już nie zadajemy, żeby trzecie nie przyszło zaraz po nich.
export function pytanieDla(wejscia: number, P: Record<string, string>, koniec: string, dzis: string): number {
  const zostalo = koniec ? dniMiedzy(dzis, koniec) : null, minelo = (n: number) => !!P[n] && dniMiedzy(P[n], dzis) >= 14;
  if (zostalo !== null && zostalo <= 6) return !P[3] && wejscia >= 2 ? 3 : 0;
  if (zostalo !== null && zostalo <= 14) return 0;
  if (!P[1]) return wejscia >= 4 ? 1 : 0;
  if (!P[2]) return minelo(1) ? 2 : 0;
  return zostalo === null && !P[3] && minelo(2) ? 3 : 0;
}
async function visit(sql: Sql, col: Kto, id: string): Promise<number> {
  try {
    const [v] = await sql`insert into qmatura.prosby (${sql(col)}) values (${id}) on conflict (${sql(col)}) do update set
      wejscia = prosby.wejscia + case when prosby.ostatnie < now() - interval '30 minutes' then 1 else 0 end, ostatnie = now() returning wejscia, od, pytania`;
    if (col === 'kod') {
      // każde wejście to także jedno zdarzenie w dzienniku; uid z numerem wejścia nie pozwala zapisać go dwa razy
      await sql`insert into qmatura.zdarzenia (uid, kod, rodzaj, dzien, ts) values (${'w' + v.wejscia}, ${id}, 'wejscie', ${today()}, ${Date.now()}) on conflict (kod, uid) do nothing`;
      const [u] = await sql`select dostep_do::text as koniec, etykieta from qmatura.uczniowie where kod = ${id}`;
      return u && (u.koniec || u.etykieta) ? pytanieDla(v.wejscia, v.pytania || {}, u.koniec || '', today()) : 0;
    }
    if (v.od === null || v.wejscia < v.od) return 0;
    const [q] = await sql`select exists (select 1 from qmatura.opinie where login = ${id}) as jest`;
    return q.jest ? 0 : 1;
  } catch (e) { console.error('opinie', e); return 0; }   // prośba o opinię nigdy nie blokuje logowania
}
const otekst = (v: unknown) => String(v ?? '').trim().slice(0, 1000);
async function zamknij(sql: Sql, kod: string, q: number) {
  await sql`insert into qmatura.prosby (kod, pytania) values (${kod}, ${sql.json({ [q]: today() })}) on conflict (kod) do update set pytania = excluded.pytania || prosby.pytania`;
}
async function opiniaUcznia(sql: Sql, kod: string, d: O) {
  const q = Number(d.q ?? (d.later ? 1 : 0));
  if (q && !PYT[q]) return { ok: 0, error: 'Nie ma takiego pytania.' };
  if (d.later) { await zamknij(sql, kod, q); return { ok: 1 }; }
  if (q) {
    if (!PYT[q].includes(String(d.a))) return { ok: 0, error: 'Wybierz jedną z odpowiedzi.' };
    await sql`insert into qmatura.opinie (rola, kod, pytanie, odp, uwaga) values ('uczen', ${kod}, ${q}, ${String(d.a)}, ${otekst(d.t)})
      on conflict (kod, pytanie) where pytanie is not null do update set odp = excluded.odp, uwaga = excluded.uwaga, kiedy = now(), nowa = true`;
    await zamknij(sql, kod, q); return { ok: 1 };
  }
  if (!otekst(d.t)) return { ok: 0, error: 'Napisz choć jedno zdanie.' };
  if (await zaDuzo(sql, 'kod', kod)) return { ok: 0, error: OPN_ERR };
  await sql`insert into qmatura.opinie (rola, kod, uwaga) values ('uczen', ${kod}, ${otekst(d.t)})`;
  return { ok: 1 };
}
const OPN_ERR = 'Mamy już od Ciebie bardzo dużo opinii. Dziękujemy!';
async function zaDuzo(sql: Sql, col: Kto, id: string) { return (await sql`select count(*)::int as n from qmatura.opinie where ${sql(col)} = ${id} and pytanie is null`)[0].n >= OPN_MAX; }
async function opiniaNauczyciela(sql: Sql, login: string, d: O) {
  if (d.later) {
    await sql`update qmatura.prosby set odlozono = odlozono + 1, od = case when odlozono = 0 then wejscia + 3 end where login = ${login}`;
    return { ok: 1 };
  }
  const r = Number(d.r);
  if (!(Number.isInteger(r) && r >= 1 && r <= 5)) return { ok: 0, error: 'Zaznacz ocenę od 1 do 5.' };
  if (await zaDuzo(sql, 'login', login)) return { ok: 0, error: OPN_ERR };
  await sql`insert into qmatura.opinie (rola, login, ocena, pomaga, zmienic) values ('nauczyciel', ${login}, ${r}, ${otekst(d.t1)}, ${otekst(d.t2)})`;
  return { ok: 1 };
}
async function opinie(sql: Sql) {
  const L = (await sql`select o.id::text as id, o.kiedy, o.rola, o.ocena, o.pomaga, o.zmienic, o.pytanie, o.odp, o.uwaga, o.nowa, o.kod, o.login, u.imie as uimie, u.poziom, u.etykieta, u.nauczyciel, p.imie as pimie, p.ustawienia
    from qmatura.opinie o left join qmatura.uczniowie u on u.kod = o.kod left join wspolne.prowadzacy p on p.login = o.login order by o.kiedy desc, o.id desc limit 1000`)
    .map((o: O) => ({ id: o.id, d: stamp(o.kiedy), role: o.rola, r: o.ocena, t1: o.pomaga, t2: o.zmienic, q: o.pytanie || 0, a: o.odp, t: o.uwaga, isNew: o.nowa, code: o.kod || '', login: o.login || '',
      name: o.uimie || o.pimie || '', level: o.poziom || '', tag: o.etykieta || String(tq(o).tag || ''), teacher: o.nauczyciel || '' }));
  // „Nie teraz”: uczniowie, którzy zamknęli pytanie bez odpowiedzi
  const skip: O = { 1: 0, 2: 0, 3: 0 };
  (await sql`select k.q, count(*)::int as n from qmatura.prosby p, jsonb_object_keys(p.pytania) as k(q)
    where p.kod is not null and not exists (select 1 from qmatura.opinie o where o.kod = p.kod and o.pytanie = k.q::int) group by k.q`).forEach((r: O) => { skip[r.q] = r.n; });
  return { list: L, skip };
}

// ---------- kalendarz z linią czasu (tylko właściciel) ----------
// Nazwy kategorii i stanów dla właściciela ma KLK (vKal) w index.html – trzymaj zgodne.
const KKAT = ['aplikacja', 'tresci', 'post', 'dostep', 'webinar', 'matura'], KSTAN = ['propozycja', 'plan', 'zrobione'];
function kalWpis(x: O): O | string {
  const real = (v: unknown) => { const s = day(v), t = new Date(s + 'T12:00:00Z'); return s && !isNaN(t.getTime()) && t.toISOString().slice(0, 10) === s ? s : ''; };
  const data = real(x?.data), koniec = x?.koniec ? real(x.koniec) : null, tytul = clean(x?.tytul, 160), link = clean(x?.link, 500);
  if (!data || koniec === '') return 'Podaj poprawną datę.';
  if (koniec && koniec < data) return 'Ostatni dzień nie może być wcześniejszy niż pierwszy.';
  if (!tytul) return 'Wpisz nazwę zdarzenia.';
  if (!KKAT.includes(x.kat)) return 'Wybierz rodzaj zdarzenia.';
  if (link && !/^https:\/\/\S+$/.test(link)) return 'Odnośnik musi zaczynać się od https://';
  return { data, koniec: koniec === data ? null : koniec, godz: hhmm(x.godz), tytul, opis: String(x.opis ?? '').trim().slice(0, 1000), kat: x.kat,
    stan: KSTAN.includes(x.stan) ? x.stan : 'plan', wazne: !!x.wazne, link };
}
async function kalendarz(sql: Sql, d: O, who: string): Promise<O> {
  let id = '', n = 0;
  if (d.del) {
    await sql`delete from qmatura.kalendarz where id::text = ${String(d.del)}`; await log(sql, M, who, 'usunięcie zdarzenia z kalendarza', String(d.del).slice(0, 20));
  } else if (d.set) {
    const w = kalWpis(d.set); if (typeof w === 'string') return { ok: 0, error: w };
    const [r] = d.set.id ? await sql`update qmatura.kalendarz set ${sql(w)} where id::text = ${String(d.set.id)} returning id::text as id` : await sql`insert into qmatura.kalendarz ${sql(w)} returning id::text as id`;
    if (!r) return { ok: 0, error: 'Tego zdarzenia nie ma już w kalendarzu.' };
    id = r.id;
  } else if (d.wczytaj) {   // plik ze zdarzeniami: wszystko albo nic; wpis o znanym kluczu zostaje poprawiony, nie powielony
    const L = Array.isArray(d.wczytaj) ? d.wczytaj : [];
    if (!L.length || L.length > 500) return { ok: 0, error: 'Plik powinien zawierać od 1 do 500 zdarzeń.' };
    const W: O[] = [], seen = new Set<string>();
    for (const x of L) {
      const w = kalWpis(x), klucz = clean(x?.klucz, 60);
      if (typeof w === 'string') return { ok: 0, error: `Zdarzenie ${W.length + 1}: ${w}` };
      if (!klucz || seen.has(klucz)) return { ok: 0, error: `Zdarzenie ${W.length + 1}: brakuje klucza albo się powtarza.` };
      seen.add(klucz); W.push({ klucz, ...w });
    }
    await sql.begin(async (tx: Sql) => { for (const w of W) { const { klucz: _, ...u } = w; await tx`insert into qmatura.kalendarz ${tx(w)} on conflict (klucz) do update set ${tx(u)}`; } });
    n = W.length; await log(sql, M, who, 'wczytanie zdarzeń do kalendarza', String(n));
  }
  const list = await sql`select id::text as id, data::text as data, coalesce(koniec::text, '') as koniec, godz, tytul, opis, kat, stan, wazne, link from qmatura.kalendarz order by kalendarz.data, lpad(godz, 5, '0'), kalendarz.id`;
  return { ok: 1, list, id, n };
}

// ---------- prośby o dostęp próbny (formularz matura/proba/) ----------
// Formularz jest publiczny, więc chronią go: podpisane zadanie obliczeniowe dla przeglądarki (jednorazowe, ważne 2 godziny,
// niewidoczne dla ucznia), najkrótszy czas wypełniania, pole-pułapka oraz limity na adres i łącznie. Konto powstaje dopiero po decyzji
// właściciela. Uczeń ma losowy klucz (w linku, po znaku #); serwer zna tylko jego skrót i na tej podstawie pokazuje stan prośby i kod.
export const NAB = { bits: 15, minSec: 3, maxSec: 7200, perIp: 30, perHour: 400, pending: 2000 };
type Nab = { on: boolean; do: string; until: string; tag: string };
const NABDEF: Nab = { on: true, do: '2026-12-30', until: '2027-01-31', tag: 'Próba FB' };
async function nabCfg(sql: Sql): Promise<Nab> {
  const [r] = await sql`select wartosc from wspolne.ustawienia where modul = ${M} and klucz = 'nabor'`;
  return { ...NABDEF, ...(r?.wartosc || {}) };
}
const nabOpen = (n: Nab) => n.on && (!n.do || today() <= n.do) && (!n.until || today() <= n.until);
const hex = (b: ArrayBuffer) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, '0')).join('');
const sha256 = (s: string) => crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
async function nabSign(sql: Sql, txt: string): Promise<string> {
  const get = async () => (await sql`select wartosc from wspolne.ustawienia where modul = ${M} and klucz = 'naborKlucz'`)[0]?.wartosc;
  let k = await get();
  if (!k) {
    await sql`insert into wspolne.ustawienia (modul, klucz, wartosc) values (${M}, 'naborKlucz', ${sql.json(hex(crypto.getRandomValues(new Uint8Array(32)).buffer))}) on conflict do nothing`;
    k = await get();
  }
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(String(k)), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(txt))).slice(0, 32);
}
async function nabInfo(sql: Sql) {
  const n = await nabCfg(sql), t = Date.now().toString(36) + '.' + hex(crypto.getRandomValues(new Uint8Array(9)).buffer);
  return { ok: 1, open: nabOpen(n) ? 1 : 0, do: n.do, until: n.until, del: delDay(n.until), ...(nabOpen(n) ? { ch: t + '.' + await nabSign(sql, t), bits: NAB.bits, min: NAB.minSec } : {}) };
}
// again: strona pobiera nowe zadanie i sama ponawia wysłanie
async function nabCheck(sql: Sql, d: O): Promise<O | null> {
  const ch = String(d.ch ?? ''), [t, r, sig] = ch.split('.'), again = (error: string) => ({ ok: 0, again: 1, error });
  if (ch.length > 100 || !t || !r || !sig || !safeEq(sig, await nabSign(sql, t + '.' + r))) return again('Odśwież stronę i spróbuj ponownie.');
  const age = (Date.now() - parseInt(t, 36)) / 1000;
  if (age > NAB.maxSec) return again('Formularz był otwarty zbyt długo. Odśwież stronę i spróbuj ponownie.');
  if (age < NAB.minSec) return { ok: 0, error: 'Odczekaj kilka sekund i spróbuj ponownie.' };
  const h = new DataView(await sha256(ch + ':' + String(d.pow ?? '').slice(0, 20))).getUint32(0);
  if (h >>> (32 - NAB.bits)) return again('Nie udało się sprawdzić formularza. Odśwież stronę i spróbuj ponownie.');
  if (await bump(sql, 'qm_nab|' + r, NAB.maxSec + 60) > 1) return again('Ten formularz już wysłano. Odśwież stronę i spróbuj ponownie.');
  return null;
}
const nabKey = async (k: unknown) => /^[A-Za-z0-9_-]{22,64}$/.test(String(k ?? '')) ? hex(await sha256('nabor|' + k)) : '';
async function nabState(sql: Sql, key: string): Promise<O> {
  const [r] = key ? await sql`select n.id, n.imie, n.poziom, n.stan, n.kod, n.odebrano, u.dostep_do::text as do from qmatura.nabor n left join qmatura.uczniowie u using (kod) where n.klucz = ${key}` : [];
  if (!r) return { ok: 0, none: 1, error: 'Nie ma takiej prośby.' };
  if (r.kod && !r.odebrano) await sql`update qmatura.nabor set odebrano = now() where id = ${r.id}`;
  return { ok: 1, st: r.stan, name: r.imie, level: r.poziom, ...(r.kod ? { code: r.kod, until: r.do || '', del: delDay(r.do || '') } : {}) };
}
async function nabor(sql: Sql, d: O, req: Request): Promise<O> {
  const key = await nabKey(d.key); if (!key) return { ok: 0, error: 'Odśwież stronę i spróbuj ponownie.' };
  if (d.op === 'stan') return await nabState(sql, key);
  if (d.op === 'wycofaj') { await sql`delete from qmatura.nabor where klucz = ${key} and stan <> 'przyjeta'`; return { ok: 1 }; }
  if (d.op !== 'wyslij') return { ok: 0, error: 'Nieznana operacja.' };
  const was = await nabState(sql, key); if (was.ok) return was;   // ponowne wysłanie po zerwanym połączeniu
  if (!nabOpen(await nabCfg(sql))) return { ok: 0, closed: 1, error: 'Zgłoszenia do bezpłatnej próby są już zamknięte.' };
  if (String(d.www ?? '')) return { ok: 0, error: 'Formularz wypełnił automat. Odśwież stronę i wpisz dane ręcznie.' };
  const name = clean(d.name, 60);
  if (!/^\p{L}[\p{L}\p{M}'’.-]*( [\p{L}\p{M}'’.()-]+)+$/u.test(name) || name.length < 5) return { ok: 0, error: 'Wpisz imię i nazwisko.' };
  if (d.level !== 'PP' && d.level !== 'PR') return { ok: 0, error: 'Wybierz poziom matury.' };
  const bad = await nabCheck(sql, d); if (bad) return bad;
  const ip = (req.headers.get('x-forwarded-for') || '').split(',')[0].trim() || 'brak', busy = { ok: 0, error: 'Teraz wpływa bardzo dużo zgłoszeń. Spróbuj ponownie za godzinę.' };
  if (await bump(sql, 'qm_nab_ip|' + await hsh('nab|' + ip), 3600) > NAB.perIp) return busy;
  if (await bump(sql, 'qm_nab_h', 3600) > NAB.perHour) return busy;
  if ((await sql`select count(*)::int as n from qmatura.nabor where stan = 'czeka'`)[0].n >= NAB.pending) return busy;
  await sql`insert into qmatura.nabor (klucz, imie, poziom) values (${key}, ${name}, ${d.level}) on conflict (klucz) do nothing`;
  return await nabState(sql, key);
}
// Lista dla właściciela. in – uczeń już się zalogował; same – inne konto albo inna prośba na to samo nazwisko.
async function nabList(sql: Sql) {
  const list = (await sql`select n.id::text as id, n.imie, n.poziom, n.stan, n.kod, n.utworzono, n.rozpatrzono, n.odebrano,
      exists (select 1 from qmatura.prosby p where p.kod = n.kod) as weszlo,
      (select u.kod from qmatura.uczniowie u where lower(u.imie) = lower(n.imie) and u.kod is distinct from n.kod limit 1) as konto,
      (select count(*)::int from qmatura.nabor m where m.id <> n.id and m.stan = 'czeka' and lower(m.imie) = lower(n.imie)) as inne
    from qmatura.nabor n order by n.utworzono desc, n.id desc limit 3000`)
    .map((r: O) => ({ id: r.id, name: r.imie, level: r.poziom, st: r.stan, code: r.kod || '', d: stamp(r.utworzono), dec: stamp(r.rozpatrzono), got: stamp(r.odebrano), in: r.weszlo ? 1 : 0, acc: r.konto || '', same: r.inne }));
  const n = await nabCfg(sql); return { list, cfg: { ...n, open: nabOpen(n) ? 1 : 0 } };
}
async function nabAdmin(sql: Sql, d: O, c: Cfg, me: Me): Promise<O> {
  if (d.set && typeof d.set === 'object') {
    const n: Nab = { on: !!d.set.on, do: day(d.set.do), until: day(d.set.until), tag: tag(d.set.tag) };
    if (n.until && n.until < today()) return { ok: 0, error: 'Ostatni dzień dostępu już minął. Wybierz późniejszą datę.' };
    if (n.do && n.until && n.do > n.until) return { ok: 0, error: 'Zgłoszenia nie mogą trwać dłużej niż dostęp.' };
    await setCfg(sql, 'nabor', n); await log(sql, M, me.login, 'ustawienia formularza próby');
  }
  const ids = (Array.isArray(d.ids) ? d.ids : []).map(String).filter((x: string) => /^\d{1,15}$/.test(x)).slice(0, 500), codes: string[] = [];
  if (d.no && ids.length) {
    await sql`update qmatura.nabor set stan = 'odrzucona', rozpatrzono = now() where id::text = any(${ids}) and stan = 'czeka'`;
    await log(sql, M, me.login, 'odrzucenie próśb o dostęp', String(ids.length));
  }
  if (d.yes && ids.length) {
    const n = await nabCfg(sql);
    if (n.until && n.until < today()) return { ok: 0, error: 'Ostatni dzień dostępu w ustawieniach formularza już minął. Zmień go przed zatwierdzeniem próśb.' };
    for (const id of ids) {   // każda prośba w osobnej transakcji; blokada wiersza sprawia, że dwa kliknięcia nie założą dwóch kont
      const code = await sql.begin(async (tx: any) => {
        const [r] = await tx`select imie, poziom from qmatura.nabor where id::text = ${id} and stan <> 'przyjeta' for update`; if (!r) return '';
        const k = await newStudent(tx, { name: r.imie, level: r.poziom, mode: 'kurs', teacher: null, tag: n.tag, until: n.until });
        if (!k) throw new Error('nabór: brak wolnego kodu');
        await tx`update qmatura.nabor set stan = 'przyjeta', kod = ${k}, rozpatrzono = now() where id::text = ${id}`; return k;
      });
      if (code) { codes.push(code); await log(sql, M, me.login, 'dodanie ucznia z formularza', code); }
    }
  }
  return { ok: 1, ...await nabList(sql), codes, ...(codes.length ? { students: await roster(sql, c, me) } : {}) };
}
// Zakłada konto ucznia z nowym kodem; '' = nie udało się znaleźć wolnego kodu.
async function newStudent(tx: any, o: { name: string; level: string; mode: string; teacher: string | null; tag: string; until: string }): Promise<string> {
  for (let i = 0; i < 20; i++) {
    const code = newCode();
    const ins = await tx`insert into qmatura.uczniowie (kod, klucz, imie, poziom, tryb, nauczyciel, etykieta, dostep_do)
      select ${code}, ${ckey(code)}, ${o.name}, ${o.level === 'PR' ? 'PR' : 'PP'}, ${o.mode === 'konsultacje' ? 'konsultacje' : 'kurs'},
        (select login from wspolne.prowadzacy where login = ${o.teacher} and rola = 'teacher'), ${o.tag}, ${o.until || null}
      on conflict do nothing returning kod`;
    if (ins.length) return code;
  }
  return '';
}

// ---------- konta zewnętrzne: Google, Apple, link z e-maila (Supabase Auth) ----------
// Strona loguje ucznia w Supabase Auth i przysyła jednorazowo token dostępu (d.auth). Serwer sprawdza go w Supabase Auth
// (GET /auth/v1/user), odczytuje identyfikator konta i szuka połączonego ucznia. Po zalogowaniu strona pracuje jak dotąd
// z kodem ucznia, a token odrzuca. Kod od prowadzącego działa zawsze, także gdy logowanie przez konta jest wyłączone.
// Połączenie konta z uczniem: (1) uczeń zalogowany kodem łączy konto w Ustawieniach, (2) przy pierwszym logowaniu kontem
// uczeń raz wpisuje kod, (3) prowadzący wpisał uczniowi adres e-mail, a konto ma ten sam, potwierdzony adres.
type Env = (k: string) => string | undefined;
const PROV = ['google', 'apple', 'email'];
type AU = { id: string; email: string; prov: string };
export function authBase(env: Env): string { return String(env('QMATURA_AUTH_URL') || env('SUPABASE_URL') || '').replace(/\/+$/, ''); }
function keyFrom(env: Env, dict: string, legacy: string): string {
  try { const o = JSON.parse(env(dict) || '{}'); const k = o.default || Object.values(o)[0]; if (k) return String(k); } catch { /* klucze w starym formacie */ }
  return String(env(legacy) || '');
}
export const authKey = (env: Env) => keyFrom(env, 'SUPABASE_PUBLISHABLE_KEYS', 'SUPABASE_ANON_KEY');   // klucz publiczny, ten sam co w przeglądarce
const adminKey = (env: Env) => keyFrom(env, 'SUPABASE_SECRET_KEYS', 'SUPABASE_SERVICE_ROLE_KEY');
async function authUser(env: Env, token: unknown, via: unknown): Promise<AU | null> {
  const base = authBase(env), key = authKey(env), t = String(token ?? '');
  if (!base || !key || t.length < 20 || t.length > 8000) return null;
  try {
    const r = await fetch(base + '/auth/v1/user', { headers: { apikey: key, Authorization: 'Bearer ' + t } });
    if (!r.ok) return null;
    const u = await r.json();
    if (!u || !/^[0-9a-f-]{36}$/i.test(String(u.id))) return null;
    const ids = (Array.isArray(u.identities) ? u.identities : []).map((i: O) => String(i.provider));
    const v = String(via ?? ''), first = String(u.app_metadata?.provider || '');
    const prov = PROV.includes(v) && ids.includes(v) ? v : PROV.includes(first) ? first : '';
    const email = u.email_confirmed_at || u.confirmed_at ? clean(u.email, 200).toLowerCase() : '';
    return { id: String(u.id).toLowerCase(), email, prov };
  } catch (e) { console.error('auth', e); return null; }
}
// Usuwa konta z Supabase Auth po odłączeniu albo usunięciu ucznia (adres e-mail nie zostaje w Supabase bez potrzeby).
async function dropAuth(env: Env, ids: string[]) {
  const base = authBase(env), key = adminKey(env); if (!base || !key) return;
  for (const id of ids) {
    try { await fetch(base + '/auth/v1/admin/users/' + id, { method: 'DELETE', headers: { apikey: key, Authorization: 'Bearer ' + key } }); }
    catch (e) { console.error('auth delete', e); }
  }
}
// Konta w Supabase Auth, których nikt nie połączył z uczniem (osoba nie podała kodu albo nie potwierdziła adresu), znikają
// KEEP dni po ostatnim logowaniu. Raz na dobę. Supabase Auth w tym projekcie służy tylko Q Maturze; konta o innym
// pochodzeniu niż Google, Apple i e-mail oraz konta połączone zostają nietknięte.
async function dropOrphans(sql: Sql, env: Env, force = false) {
  const base = authBase(env), key = adminKey(env); if (!base || !key) return;
  try {
    const run = await sql`insert into wspolne.ustawienia (modul, klucz, wartosc) values (${M}, 'kontaPorzadki', ${sql.json(today())})
      on conflict (modul, klucz) do update set wartosc = excluded.wartosc where wspolne.ustawienia.wartosc is distinct from excluded.wartosc returning klucz`;
    if (!run.length && !force) return;
    const edge = Date.now() - KEEP * 864e5, old: string[] = [];
    for (let p = 1; p <= 20; p++) {
      const r = await fetch(`${base}/auth/v1/admin/users?page=${p}&per_page=100`, { headers: { apikey: key, Authorization: 'Bearer ' + key }, signal: AbortSignal.timeout(5000) });
      if (!r.ok) { console.error('auth list', r.status); return; }
      const L: O[] = (await r.json()).users || [];
      for (const u of L) {
        const t = Date.parse(u.last_sign_in_at || u.created_at || '');
        if (t < edge && PROV.includes(String(u.app_metadata?.provider)) && /^[0-9a-f-]{36}$/i.test(String(u.id))) old.push(String(u.id).toLowerCase());
      }
      if (L.length < 100) break;
    }
    if (!old.length) return;
    const has = new Set((await sql`select auth_id::text as id from qmatura.konta where auth_id::text = any(${old})`).map((r: O) => r.id));
    const del = old.filter((id) => !has.has(id)).slice(0, 50); if (!del.length) return;
    await dropAuth(env, del);
    await log(sql, M, 'system', 'usunięcie niepołączonych kont logowania', String(del.length));
  } catch (e) { console.error('auth orphans', e); }
}
async function linkAcc(sql: Sql, u: O, a: AU, actor = 'uczeń'): Promise<string> {
  const [n] = await sql`select count(*)::int as n from qmatura.konta where kod = ${u.kod}`;
  const ins = n.n >= 5 ? [] : await sql`insert into qmatura.konta (auth_id, kod, dostawca, email) values (${a.id}, ${u.kod}, ${a.prov}, ${a.email})
    on conflict (auth_id) do nothing returning kod`;
  if (!ins.length) {
    const [o] = await sql`select kod from qmatura.konta where auth_id = ${a.id}`;
    if (o && o.kod === u.kod) return '';
    if (o) return 'To konto jest już połączone z innym uczniem. Jeśli to pomyłka, napisz do prowadzącego.';
    return 'Z jednym uczniem można połączyć najwyżej 5 kont. Odłącz w Ustawieniach konto, którego już nie używasz.';
  }
  await log(sql, M, actor, 'połączenie konta', u.kod + ': ' + (a.prov || 'konto'));
  return '';
}
async function accounts(sql: Sql, kod: string) {
  return (await sql`select auth_id::text as id, dostawca, email, polaczono, ostatnio from qmatura.konta where kod = ${kod} order by polaczono`)
    .map((r: O) => ({ id: r.id, p: r.dostawca, email: r.email, since: stamp(r.polaczono), last: stamp(r.ostatnio) }));
}
const AUTH_OFF = 'Logowanie przez Google, Apple i e-mail jest wyłączone. Zaloguj się kodem od prowadzącego.';
const AUTH_BAD = 'Nie udało się potwierdzić logowania. Spróbuj jeszcze raz albo zaloguj się kodem.';
async function loginAuth(sql: Sql, d: O, c: Cfg, env: Env) {
  if (!c.providers.length) return { ok: 0, error: AUTH_OFF };
  if (await kodLimit(sql, 'qm_kod', String(d._ip))) return { ok: 0, error: 'Zbyt wiele nieudanych prób. Spróbuj za 10 minut.' };
  const a = await authUser(env, d.auth, d.via);
  if (!a) { await kodZly(sql, 'qm_kod', String(d._ip)); return { ok: 0, error: AUTH_BAD }; }
  const [k] = await sql`select kod from qmatura.konta where auth_id = ${a.id}`;
  let u: O | undefined = k ? await userByKey(sql, ckey(k.kod)) : undefined;
  if (!u && d.code) {
    const x = await auth(sql, d); if (x.error) return { ok: 0, unknown: 1, email: a.email, error: x.error };
    const e = await linkAcc(sql, x, a); if (e) return { ok: 0, error: e };
    u = x;
  }
  if (!u && a.email) {
    const m = await sql`select kod from qmatura.uczniowie where lower(email) = ${a.email} and aktywny limit 2`;
    if (m.length === 1) { const x = await userByKey(sql, ckey(m[0].kod)); if (x && !(await linkAcc(sql, x, a, 'e-mail od prowadzącego'))) u = x; }
  }
  if (!u) return { ok: 0, unknown: 1, email: a.email, error: '' };
  if (!u.aktywny) return { ok: 0, error: 'Twój dostęp jest wyłączony. Skontaktuj się z prowadzącym.' };
  if (ended(u)) return { ok: 0, error: ENDED(u) };
  await sql`update qmatura.konta set ostatnio = now() where auth_id = ${a.id}`;
  return { ok: 1, today: today(), state: await state(sql, u, c) };
}
// Uczeń zalogowany kodem: lista połączonych kont, połączenie nowego (token z Supabase Auth), odłączenie.
async function konta(sql: Sql, d: O, c: Cfg, env: Env) {
  const u = await auth(sql, d); if (u.error) return { ok: 0, error: u.error, relogin: 1 };
  if (d.op === 'link') {
    if (!c.providers.length) return { ok: 0, error: AUTH_OFF };
    const a = await authUser(env, d.auth, d.via); if (!a) return { ok: 0, error: AUTH_BAD };
    const e = await linkAcc(sql, u, a); if (e) return { ok: 0, error: e };
  } else if (d.op === 'unlink') {
    const del = await sql`delete from qmatura.konta where kod = ${u.kod} and auth_id::text = ${String(d.id ?? '').toLowerCase()} returning auth_id::text as id`;
    if (del.length) { await log(sql, M, 'uczeń', 'odłączenie konta', u.kod); await dropAuth(env, del.map((r: O) => r.id)); }
  }
  return { ok: 1, accounts: await accounts(sql, u.kod), providers: c.providers };
}

// Zapis zdarzeń z kolejki przeglądarki do dziennika. Każde ma własny uid, więc ponowne wysłanie paczki niczego nie dubluje.
async function sync(sql: Sql, d: O) {
  const u = await auth(sql, d); if (u.error) return { ok: 0, error: u.error, relogin: 1 };
  const now = Date.now(), t0 = today(), rows: O[] = [];
  for (const it of (Array.isArray(d.items) ? d.items : []).slice(0, 300)) {
    if (!it || typeof it !== 'object') continue;
    const uid = clean(it.uid, 40), id = tid(it.id), dz = day(it.d) || t0;
    if (!uid) continue;
    const row = (rodzaj: string, zadanie: string | null, dane: O, ts: number | null = null) => rows.push({ uid, kod: u.kod, rodzaj, zadanie, dzien: dz, ts, dane });
    if (it.k === 'attempt' && id) {
      row('attempt', id, { p: Math.max(0, num(it.p)), pkt: Math.max(1, num(it.pkt) || 1), dt: num(it.dt) || null, h: clamp(num(it.h), 0, 3), diag: clean(it.diag, 300) || null,
        c: clamp(Math.round(num(it.c)), 0, 3) || null, tr: TRYB[String(it.tr)] ? String(it.tr) : null,
        // o – wybrana odpowiedź (A–D, P/F) albo wpisane liczby; wpis ze słowami pomijamy, żeby nie trafił tu przypadkowy tekst
        ...(/^[-+−0-9A-Za-z.,;:/*^√π∞∪()<>⟨⟩=\[\]{} ]{1,60}$/.test(String(it.o ?? '')) && !/[A-Za-z]{4}/.test(String(it.o)) ? { o: String(it.o) } : {}),
        ...(tid(it.rv) ? { rv: tid(it.rv) } : {}),   // rv – rodzina zadania, której dotyczy powtórka (zadanie podane w zastępstwie)
        // wg – liczba kroków zasłoniętych w przykładzie z luką, wo – ocena każdego z nich przez ucznia (s: to samo, d: inną drogą, n: nie wyszło)
        ...(it.tr === 'g' && clamp(Math.round(num(it.wg)), 0, 5) ? { wg: clamp(Math.round(num(it.wg)), 1, 5), wo: /^[sdn]{1,5}$/.test(String(it.wo)) ? String(it.wo) : '' } : {}) }, num(it.ts) || now);
    } else if (it.k === 'feel' && id && FEELS[it.f]) {
      row('feel', id, { f: it.f, r: (Array.isArray(it.r) ? it.r : []).map((x: unknown) => clean(x, 20)).filter(String), note: clean(it.note, 300), p: num(it.p), pkt: Math.max(1, num(it.pkt) || 1), diag: clean(it.diag, 300) || null });
    } else if (it.k === 'skip' && id) row('skip', id, { typ: clean(it.typ, 20) });
    else if (it.k === 'metoda' && id && /^[a-z]{2,20}$/.test(String(it.p))) {   // „Rozpoznaj metodę”: wybór pierwszego kroku
      row('metoda', id, { p: String(it.p), ok: it.ok ? 1 : 0, w: it.ok ? 0 : clamp(Math.round(num(it.w)), 1, 3), dt: clamp(Math.round(num(it.dt)), 0, 600) || null }, num(it.ts) || now);
    }
    else if (it.k === 'sesja' && SEST.includes(String(it.t))) row('sesja', null, { t: String(it.t), n: clamp(Math.round(num(it.n)), 1, 200), z: clamp(Math.round(num(it.z)), 0, 200),
      got: Math.max(0, num(it.got)), max: Math.max(0, num(it.max)), s: clamp(Math.round(num(it.s)), 0, 14400), w: ['k', 'p', 'z'].includes(it.w) ? it.w : 'z' }, num(it.ts) || now);
    else if (it.k === 'rozw' && id) row('rozw', id, { s: clamp(Math.round(num(it.s)), 1, 1800), src: it.src === 'czytanie' ? 'czytanie' : 'zadanie' }, num(it.ts) || now);
    else if (it.k === 'wzor' && id) row('wzor', id, {}, num(it.ts) || now);
    else if (it.k === 'early') row('early', null, {});
    else if (it.k === 'pom' && /^[a-z]{2,20}$/.test(String(it.t))) row('pom', id || null, { t: String(it.t), s: clamp(Math.round(num(it.s)), 1, 3600), src: PSRC[it.src] ? it.src : 'menu' });
    else if (it.k === 'pool') row('pool', null, { ids: (Array.isArray(it.ids) ? it.ids : []).map(tid).filter(String).slice(0, 20), lesson: day(it.lesson) });
    else if (it.k === 'settings') { const v = it.v && typeof it.v === 'object' ? it.v : {}; if (JSON.stringify(v).length <= 4000) row('settings', null, { v }); }
  }
  if (!rows.length) return { ok: 1, saved: 0 };
  return await sql.begin(async (tx: any) => {
    const ins = await tx`insert into qmatura.zdarzenia ${tx(rows.map((r) => ({ ...r, dane: tx.json(r.dane) })), 'uid', 'kod', 'rodzaj', 'zadanie', 'dzien', 'ts', 'dane')}
      on conflict (kod, uid) do nothing returning id, rodzaj, dzien::text as dzien, dane`;
    for (const r of [...ins].sort((a: O, b: O) => Number(a.id) - Number(b.id))) {
      if (r.rodzaj === 'pool' && r.dane.ids.length) await tx`update qmatura.uczniowie set pula = ${tx.array(r.dane.ids)}::text[], pula_od = ${r.dzien}::date,
        data_lekcji = coalesce(${r.dane.lesson || null}::date, data_lekcji) where kod = ${u.kod}`;
      if (r.rodzaj === 'settings') await tx`update qmatura.uczniowie set ustawienia = ${tx.json(r.dane.v)} where kod = ${u.kod}`;
    }
    if (ins.length) await tx`update qmatura.uczniowie set ostatnio = now() where kod = ${u.kod}`;
    return { ok: 1, saved: ins.length };
  });
}

// ---------- prowadzący ----------
type Me = { role: 'owner' | 'teacher'; login: string; name: string; tag?: string; until?: string; del?: string };
async function who(sql: Sql, d: O): Promise<Me | { error: string }> {
  const login = String(d.login ?? '').trim().toLowerCase(), pin = String(d.pin ?? '').trim();
  const [t] = await sql`select login, rola, imie, pin_hash, aktywny, ustawienia from wspolne.prowadzacy where login = ${login}`;
  if (!login && (!t || !t.pin_hash)) return { error: 'Nie ustawiono PIN-u prowadzącego.' };
  // limit łączny osobno dla każdego loginu, limit na adres wspólny dla wszystkich loginów
  const r = await probaPin(sql, { mod: 'qm_pin', ip: String(d._ip), dev: d.dev, pin, konta: [{ konto: login.slice(0, 40), h: t && t.pin_hash || '' }] });
  if (r === 'limit') return { error: ZA_DUZO };
  if (t && r) {
    if (t.rola === 'owner') return { role: 'owner', login: '', name: 'właściciel' };
    if (!t.aktywny) return { error: 'Twoje konto jest wyłączone. Skontaktuj się z właścicielem Q Matury.' };
    const tu = tuntil(t);
    if (tu && today() > tu) return { error: `Dostęp Twojego konta nauczyciela był ważny do ${plDay(tu)} Twoje konto i konta Twoich uczniów zostaną usunięte ${plDay(delDay(tu))}, chyba że dostęp zostanie przedłużony. Jeśli chcesz pracować dalej, napisz do właściciela Q Matury.` };
    await sql`update wspolne.prowadzacy set ostatnio = now() where login = ${login}`;
    return { role: 'teacher', login: t.login, name: t.imie, tag: tq(t).tag || '', ...(tu ? { until: tu, del: delDay(tu) } : {}) };
  }
  return { error: 'pin' };
}
const mine = (me: Me, u: O) => me.role === 'owner' || u.nauczyciel === me.login;
async function myUser(sql: Sql, me: Me, code: unknown): Promise<O | null> {
  const u = await userByKey(sql, ckey(code)); return u && mine(me, u) ? u : null;
}
async function roster(sql: Sql, c: Cfg, me: Me) {
  const us = await sql.unsafe(`select ${UCOLS} from qmatura.uczniowie where $1::text is null or nauczyciel = $1 order by utworzono, kod`, [me.role === 'owner' ? null : me.login]);
  const n: O = {}, f: O = {};
  (await sql`select kod, count(*)::int as n from qmatura.zdarzenia where rodzaj = 'attempt' group by kod`).forEach((r: O) => { n[r.kod] = r.n; });
  (await feels(sql, null)).forEach((r: O) => { if (!quiet(r.dane?.f) && !r.omowione) f[r.kod] = (f[r.kod] || 0) + 1; });
  const tc: O = {}, na: O = {};
  (await sql`select kod, count(*)::int as n from qmatura.konta group by kod`).forEach((r: O) => { na[r.kod] = r.n; });
  const out = [];
  for (const u of us) {
    const k = u.nauczyciel || ''; if (!(k in tc)) tc[k] = await tcfg(sql, u.nauczyciel, c);
    out.push({ code: u.kod, name: u.imie, level: u.poziom, mode: u.tryb, on: u.aktywny, last: stamp(u.ostatnio), attempts: n[u.kod] || 0, open: f[u.kod] || 0,
      lesson: u.data_lekcji || tc[k].lesson, note: u.uwagi, teacher: u.nauczyciel || '', mv: u.widzi_spotkania, email: u.email, acc: na[u.kod] || 0,
      tag: u.etykieta, until: u.dostep_do || '', ended: ended(u) ? 1 : 0, del: delDay(u.dostep_do || '') });
  }
  return out;
}
// Limit uczniów nauczyciela (ustawia tylko właściciel): ustawienia.qmatura.limit, 0 lub brak = bez ograniczeń.
// Nauczyciel nie zmienia go sam (op `defaults` dopisuje tylko lekcję i pulę). Liczą się wszyscy uczniowie przypisani do nauczyciela,
// także wyłączeni; obniżenie limitu poniżej obecnej liczby nikogo nie usuwa, blokuje tylko dodawanie.
const tlimit = (t: O | undefined) => { const n = Math.floor(num(t?.ustawienia?.[M]?.limit)); return n > 0 ? n : 0; };
// Dane konta nauczyciela w Q Maturze (ustawienia.qmatura): oznaczenie `tag` (np. „Próba FB”), ostatni dzień dostępu `do`
// i szkoła lub miasto `szkola`. Uczniowie nauczyciela z terminem dziedziczą oznaczenie i termin (najwyżej do dnia nauczyciela).
const LIMERR = 'Limit uczniów musi być liczbą całkowitą od 1 do 10000. Puste pole oznacza brak limitu.';
const limitOf = (v: unknown): number | null => { const raw = String(v ?? '').trim(), n = raw === '' ? 0 : Number(raw); return Number.isInteger(n) && n >= 0 && n <= 10000 ? n : null; };
const tq = (t: O | undefined): O => t?.ustawienia?.[M] || {};
const tuntil = (t: O | undefined) => day(tq(t).do);
async function tinfo(sql: Sql, login: string | null): Promise<O> {
  if (!login) return {};
  const [t] = await sql`select ustawienia from wspolne.prowadzacy where login = ${login} and rola = 'teacher'`;
  return { tag: String(tq(t).tag || ''), until: tuntil(t) };
}
const capDay = (d: string, max: string) => !max ? d : !d || d > max ? max : d;
async function tset(sql: Sql, login: string, q: O) {
  await sql`update wspolne.prowadzacy set ustawienia = jsonb_set(ustawienia, '{qmatura}', coalesce(ustawienia->'qmatura', '{}'::jsonb) || ${sql.json(q)}) where login = ${login}`;
}
// Sprawdza limit w transakcji z blokadą wiersza nauczyciela, żeby dwa równoczesne dodania nie przekroczyły limitu.
async function underLimit(tx: Sql, login: string, me: Me): Promise<string> {
  const [t] = await tx`select imie, ustawienia from wspolne.prowadzacy where login = ${login} and rola = 'teacher' for update`;
  const lim = tlimit(t); if (!t || !lim) return '';
  const [n] = await tx`select count(*)::int as n from qmatura.uczniowie where nauczyciel = ${login}`;
  if (n.n < lim) return '';
  return me.role === 'owner'
    ? `Na koncie nauczyciela ${t.imie} limit uczniów (${lim}) jest już wykorzystany. Zwiększ limit w zakładce „Nauczyciele” albo przypisz ucznia innemu nauczycielowi.`
    : `Limit uczniów na Twoim koncie (${lim}) jest już wykorzystany. Aby dodać kolejnego ucznia, usuń konto ucznia, który już nie korzysta z Q Matury, albo poproś o zwiększenie limitu.`;
}
async function tlist(sql: Sql) {
  return (await sql`select login, imie, aktywny, email, utworzono, ostatnio, uwagi, ustawienia from wspolne.prowadzacy where rola = 'teacher' order by utworzono, login`)
    .map((t: O) => { const tu = tuntil(t); return { login: t.login, name: t.imie, on: t.aktywny, email: t.email, created: stamp(t.utworzono), last: stamp(t.ostatnio), limit: tlimit(t),
      tag: String(tq(t).tag || ''), school: String(tq(t).szkola || ''), note: t.uwagi, until: tu, ended: tu && today() > tu ? 1 : 0, del: delDay(tu) }; });
}

// Statystyki dla właściciela. Serwer oddaje dane bez kodów i imion: uczeń to numer w tablicy `u`. Zestawienia i filtry
// (poziom, nauczyciel, oznaczenie) liczy panel, bo tylko on zna katalog zadań; `dni` zawęża okres (0 = od początku).
//   u    [nauczyciel, poziom, oznaczenie, dzień założenia, dzień ostatniej aktywności, wejścia łącznie]
//   akt  [uczeń, dzień, próby, punkty, maks., czas (s), próby z podpowiedzią, wejścia]        – od początku, do trendów
//   zad  [uczeń, zadanie, próby, punkty, maks., podpowiedzi, czas, pewność, tryb, błąd (numer w `diag`), odpowiedź] – pierwsza próba w okresie
//   zgl  [uczeń, zadanie, samoocena, powody, omówione, dzień]   – najnowsza samoocena zadania
//   pom  [uczeń, zadanie] pominięcia; rozw [uczeń, zadanie, otwarcia, sekundy, przed rozwiązaniem]; wzor [uczeń, zadanie, otwarcia]
//   ses  [uczeń, rodzaj, zaplanowane, rozwiązane, czas, zakończenie]; met [uczeń, para, wybory, trafne]
//   anim [uczeń, animacja, skąd, otwarcia, sekundy]; godz [uczeń, dzień tygodnia 1–7, godzina, próby]
async function stats(sql: Sql, dni: number) {
  const td = today(), od = dni ? new Date(Date.parse(td + 'T12:00:00Z') - (dni - 1) * 864e5).toISOString().slice(0, 10) : '2000-01-01';
  const nr: Record<string, number> = {}, u: unknown[][] = [];
  for (const r of await sql`select u.kod, u.poziom, u.nauczyciel, u.etykieta, u.utworzono, u.ostatnio, p.wejscia
      from qmatura.uczniowie u left join qmatura.prosby p on p.kod = u.kod order by u.utworzono, u.kod`) {
    nr[r.kod] = u.length;
    u.push([r.nauczyciel || '', r.poziom, r.etykieta, stamp(r.utworzono).slice(0, 10), stamp(r.ostatnio).slice(0, 10), r.wejscia || 0]);
  }
  const akt = (await sql`select kod, dzien::text as dzien, count(*) filter (where rodzaj = 'attempt')::int as n,
      coalesce(sum((dane->>'p')::numeric) filter (where rodzaj = 'attempt'), 0)::float as p,
      coalesce(sum((dane->>'pkt')::numeric) filter (where rodzaj = 'attempt'), 0)::float as m,
      coalesce(sum(least((dane->>'dt')::numeric, 3600)) filter (where rodzaj = 'attempt'), 0)::float as s,
      count(*) filter (where rodzaj = 'attempt' and (dane->>'h')::numeric > 0)::int as h, count(*) filter (where rodzaj = 'wejscie')::int as w
    from qmatura.zdarzenia where rodzaj in ('attempt', 'wejscie') group by kod, dzien order by dzien`)
    .map((r: O) => [nr[r.kod], r.dzien, r.n, r.p, r.m, Math.round(r.s), r.h, r.w]);
  const Z: Record<string, any[]> = {}, zad: any[][] = [], diag: string[] = [], dn: Record<string, number> = {};
  for (const r of await sql`select kod, zadanie, dane from qmatura.zdarzenia where rodzaj = 'attempt' and dzien >= ${od} order by ts nulls first, id`) {
    const k = r.kod + '|' + r.zadanie, x = r.dane || {}; if (Z[k]) { Z[k][2]++; continue; }
    let e = -1; if (x.diag) { if (!(x.diag in dn)) { dn[x.diag] = diag.length; diag.push(x.diag); } e = dn[x.diag]; }
    zad.push(Z[k] = [nr[r.kod], r.zadanie, 1, num(x.p), Math.max(1, num(x.pkt) || 1), num(x.h), num(x.dt), num(x.c), x.tr || '', e, x.o || '']);
  }
  const zgl = (await feels(sql, null)).map((f: O) => [nr[f.kod], f.zadanie, f.dane.f, f.dane.r || [], f.omowione ? 1 : 0, f.dzien]);
  const pom = (await sql`select distinct kod, zadanie from qmatura.zdarzenia where rodzaj = 'skip' and zadanie is not null and dzien >= ${od}`).map((r: O) => [nr[r.kod], r.zadanie]);
  const rozw = (await sql`select kod, zadanie, count(*)::int as n, sum((dane->>'s')::int)::int as s, max((dane->>'src' = 'czytanie')::int) as c
    from qmatura.zdarzenia where rodzaj = 'rozw' and dzien >= ${od} group by kod, zadanie`).map((r: O) => [nr[r.kod], r.zadanie, r.n, r.s, r.c]);
  const wzor = (await sql`select kod, zadanie, count(*)::int as n from qmatura.zdarzenia where rodzaj = 'wzor' and dzien >= ${od} group by kod, zadanie`)
    .map((r: O) => [nr[r.kod], r.zadanie, r.n]);
  const ses = (await sql`select kod, dane from qmatura.zdarzenia where rodzaj = 'sesja' and dzien >= ${od} order by id`)
    .map((r: O) => [nr[r.kod], r.dane.t, num(r.dane.n), num(r.dane.z), num(r.dane.s), r.dane.w]);
  const met = (await sql`select kod, dane->>'p' as p, count(*)::int as n, count(*) filter (where dane->>'ok' = '1')::int as ok
    from qmatura.zdarzenia where rodzaj = 'metoda' and dzien >= ${od} group by 1, 2`).map((r: O) => [nr[r.kod], r.p, r.n, r.ok]);
  const anim = (await sql`select kod, dane->>'t' as t, dane->>'src' as src, count(*)::int as n, sum((dane->>'s')::numeric)::float as s
    from qmatura.zdarzenia where rodzaj = 'pom' and dzien >= ${od} group by 1, 2, 3`).map((r: O) => [nr[r.kod], r.t, PSRC[r.src] ? r.src : 'menu', r.n, r.s]);
  const godz = (await sql`select kod, extract(isodow from t)::int as d, extract(hour from t)::int as h, count(*)::int as n
    from (select kod, to_timestamp(ts / 1000.0) at time zone 'Europe/Warsaw' as t from qmatura.zdarzenia where rodzaj = 'attempt' and ts > 0 and dzien >= ${od}) x
    group by 1, 2, 3`).map((r: O) => [nr[r.kod], r.d, r.h, r.n]);
  return { u, akt, zad, diag, zgl, pom, rozw, wzor, ses, met, anim, godz, names: await tlist(sql), today: td, dni, od: dni ? od : '' };
}

// ---------- spotkania ----------
const MCOLS = `id, kod, dzien::text as dzien, godzina, minuty, rodzaj, oplacone, notatka, nauczyciel, status, terminy, uwaga, odpowiedz`;
const byTime = (a: O, b: O) => (a.date + a.time) < (b.date + b.time) ? -1 : 1;
async function meets(sql: Sql, me: Me) {
  const rows = await sql.unsafe(`select ${MCOLS.split(', ').map((c) => 's.' + c).join(', ')}, u.imie from qmatura.spotkania s join qmatura.uczniowie u using (kod)
    where $1::text is null or u.nauczyciel = $1`, [me.role === 'owner' ? null : me.login]);
  return rows.map((r: O) => ({ id: r.id, code: r.kod, name: r.imie, date: r.dzien, time: r.godzina, dur: r.minuty, kind: r.rodzaj, paid: r.oplacone, note: r.notatka,
    teacher: r.nauczyciel, st: r.status, opts: r.terminy, snote: r.uwaga, sat: stamp(r.odpowiedz) })).sort(byTime);
}
// spotkania widoczne dla ucznia: od dziś w przód oraz otwarte prośby; bez płatności i notatek prowadzącego
async function smeets(sql: Sql, u: O) {
  const rows = await sql.unsafe(`select ${MCOLS} from qmatura.spotkania where kod = $1 and (dzien >= $2::date or status in ('prośba', 'nie pasuje'))`, [u.kod, today()]);
  return rows.map((r: O) => ({ id: r.id, date: r.dzien, time: r.godzina, dur: r.minuty, kind: r.rodzaj, st: r.status, opts: r.terminy, snote: r.uwaga })).sort(byTime);
}
async function smeet(sql: Sql, d: O) {
  const u = await auth(sql, d); if (u.error) return { ok: 0, error: u.error };
  if (!u.widzi_spotkania) return { ok: 0, error: 'Spotkania ustala z Tobą prowadzący.' };
  const op = String(d.op || ''), note = clean(d.note, 300);
  if (op === 'ask') {
    const o = opts(d.opts); if (!o.length) return { ok: 0, error: 'Podaj przynajmniej jeden termin.' };
    if ((await smeets(sql, u)).filter((m: O) => m.st === 'prośba').length >= 2) return { ok: 0, error: 'Masz już dwie prośby czekające na odpowiedź.' };
    const [prev] = await sql`select minuty from qmatura.spotkania where kod = ${u.kod} order by utworzono desc limit 1`;
    await sql`insert into qmatura.spotkania (id, kod, dzien, godzina, minuty, rodzaj, nauczyciel, status, terminy, uwaga, odpowiedz)
      values (${mid()}, ${u.kod}, ${o[0].slice(0, 10)}, ${o[0].slice(11)}, ${prev ? prev.minuty : 60}, ${u.tryb === 'konsultacje' ? 'konsultacje' : 'spotkanie'},
        ${u.nauczyciel || ''}, 'prośba', ${sql.array(o)}::text[], ${note}, now())`;
    return { ok: 1, meet: await smeets(sql, u) };
  }
  const [r] = await sql.unsafe(`select ${MCOLS} from qmatura.spotkania where kod = $1 and id = $2`, [u.kod, String(d.id ?? '')]);
  if (!r) return { ok: 0, error: 'Nie ma takiego spotkania.' };
  if (op === 'ok') await sql`update qmatura.spotkania set status = 'pasuje', terminy = '{}', uwaga = ${note}, odpowiedz = now() where id = ${r.id}`;
  else if (op === 'pick') {
    const all = [slot({ date: r.dzien, time: r.godzina })].concat(r.status === 'do wyboru' ? r.terminy : []), p = slot(d.slot);
    if (all.indexOf(p) < 0) return { ok: 0, error: 'Tego terminu nie ma na liście.' };
    await sql`update qmatura.spotkania set dzien = ${p.slice(0, 10)}, godzina = ${p.slice(11)}, status = 'pasuje', terminy = '{}', uwaga = ${note}, odpowiedz = now() where id = ${r.id}`;
  } else if (op === 'no') {
    const o2 = opts(d.opts); if (!o2.length && !note) return { ok: 0, error: 'Podaj termin, który Ci pasuje, albo napisz kilka słów.' };
    await sql`update qmatura.spotkania set status = 'nie pasuje', terminy = ${sql.array(o2)}::text[], uwaga = ${note}, odpowiedz = now() where id = ${r.id}`;
  } else if (op === 'cancel' && r.status === 'prośba') await sql`delete from qmatura.spotkania where id = ${r.id}`;
  else return { ok: 0, error: 'Nieznana operacja.' };
  return { ok: 1, meet: await smeets(sql, u) };
}

// ---------- panel prowadzącego ----------
async function admin(sql: Sql, d: O, c: Cfg, env: Env) {
  const me0 = await who(sql, d); if ('error' in me0) return { ok: 0, error: me0.error };
  const me = me0, op = String(d.op || ''), owner = me.role === 'owner';
  if (op === 'load') { await cleanup(sql, env); const cc = await tcfg(sql, me.login || null, c); return { ok: 1, title: c.title, lesson: cc.lesson, poolN: cc.poolN, students: await roster(sql, c, me), me, teachers: owner ? await tlist(sql) : [], meetings: await meets(sql, me),
    limit: owner ? 0 : tlimit((await sql`select ustawienia from wspolne.prowadzacy where login = ${me.login} and rola = 'teacher'`)[0]),
    auth: { p: c.providers, ready: !!(authBase(env) && authKey(env)) },
    ...(owner ? { opnew: (await sql`select count(*)::int as n from qmatura.opinie where nowa`)[0].n, nabn: (await sql`select count(*)::int as n from qmatura.nabor where stan = 'czeka'`)[0].n } : { opn: await visit(sql, 'login', me.login) }) }; }
  if (op === 'opinia') return owner ? { ok: 0, error: 'Opinie wysyłają uczniowie i nauczyciele.' } : await opiniaNauczyciela(sql, me.login, d);
  if (op === 'opinie') {   // lista dla właściciela; po wyświetleniu opinie przestają być nowe
    if (!owner) return { ok: 0, error: 'Opinie widzi tylko właściciel.' };
    if (d.del) { await sql`delete from qmatura.opinie where id::text = ${String(d.del)}`; await log(sql, M, me.login, 'usunięcie opinii', String(d.del).slice(0, 20)); }
    const o = await opinie(sql); await sql`update qmatura.opinie set nowa = false where nowa and id::text = any(${o.list.map((x: O) => x.id)})`;
    return { ok: 1, ...o };
  }
  if (op === 'arkusz') return await dajArkusz(sql, d, null);
  if (op === 'kalendarz') return owner ? await kalendarz(sql, d, me.login) : { ok: 0, error: 'Kalendarz widzi tylko właściciel.' };
  if (op === 'nabor') return owner ? await nabAdmin(sql, d, c, me) : { ok: 0, error: 'Prośby o dostęp rozpatruje tylko właściciel.' };
  // Logowanie przez konta zewnętrzne: które sposoby widzą uczniowie (włącza właściciel po skonfigurowaniu dostawców w Supabase).
  if (op === 'logowanie') {
    if (!owner) return { ok: 0, error: 'Sposoby logowania ustawia właściciel.' };
    const p = PROV.filter((x) => Array.isArray(d.providers) && d.providers.includes(x));
    await setCfg(sql, 'logowanie', p); await log(sql, M, me.login, 'sposoby logowania', p.join(',') || 'tylko kod');
    return { ok: 1, auth: { p, ready: !!(authBase(env) && authKey(env)) } };
  }
  if (op === 'accounts') {
    const u = await myUser(sql, me, d.code); if (!u) return { ok: 0, error: 'Nie ma ucznia o tym kodzie.' };
    if (d.unlink) {
      const del = await sql`delete from qmatura.konta where kod = ${u.kod} and auth_id::text = ${String(d.unlink).toLowerCase()} returning auth_id::text as id`;
      if (del.length) { await log(sql, M, me.login, 'odłączenie konta ucznia', u.kod); await dropAuth(env, del.map((r: O) => r.id)); }
    }
    return { ok: 1, accounts: await accounts(sql, u.kod), students: d.unlink ? await roster(sql, c, me) : undefined };
  }
  if (op === 'meetings') return { ok: 1, meetings: await meets(sql, me) };
  if (op === 'student') {
    const u = await myUser(sql, me, d.code); if (!u) return { ok: 0, error: 'Nie ma ucznia o tym kodzie.' };
    await log(sql, M, me.login, 'raport ucznia', u.kod);
    const pom = (await sql`select dzien::text as dzien, zadanie, dane from qmatura.zdarzenia where kod = ${u.kod} and rodzaj = 'pom' order by id`)
      .map((r: O) => ({ t: r.dane.t, d: r.dzien, s: num(r.dane.s), src: r.dane.src, id: r.zadanie || '' }));
    return { ok: 1, today: today(), state: await state(sql, u, c), pom };
  }
  if (op === 'stats') return owner ? { ok: 1, stats: await stats(sql, clamp(Math.round(num(d.dni)), 0, 366)) } : { ok: 0, error: 'Statystyki zbiorcze widzi tylko właściciel.' };
  if (op === 'survey') return owner ? { ok: 1, survey: await surveyStats(sql) } : { ok: 0, error: 'Wyniki ankiety widzi tylko właściciel.' };
  if (op === 'opowLoad') {
    if (!owner) return { ok: 0, error: 'Korektę opowieści prowadzi tylko właściciel.' };
    const rev: O = {}; (await sql`select zadanie, skrot, sprawdzono::text as d from qmatura.opowiesci_korekta`).forEach((r: O) => { rev[r.zadanie] = { h: r.skrot, d: r.d }; });
    return { ok: 1, rev };
  }
  if (op === 'opowSet') {
    if (!owner) return { ok: 0, error: 'Korektę opowieści prowadzi tylko właściciel.' };
    const id = oid(d.id), hh = String(d.h || '').replace(/[^a-z0-9]/g, '').slice(0, 12);
    if (!id || (d.on && !hh)) return { ok: 0, error: 'Nieprawidłowe zadanie.' };
    if (d.on) await sql`insert into qmatura.opowiesci_korekta values (${id}, ${hh}, ${today()}) on conflict (zadanie) do update set skrot = excluded.skrot, sprawdzono = excluded.sprawdzono`;
    else await sql`delete from qmatura.opowiesci_korekta where zadanie = ${id}`;
    return { ok: 1, id, on: d.on ? 1 : 0, h: d.on ? hh : '', d: d.on ? today() : '' };
  }
  if (op === 'add') {
    const name = clean(d.name, 60); if (name.length < 2) return { ok: 0, error: 'Podaj imię ucznia.' };
    const t = owner ? clean(d.teacher, 40).toLowerCase() || null : me.login;
    const ti = await tinfo(sql, t), utag = tag(d.tag) || ti.tag || '', uday = capDay(day(d.until), ti.until || '');
    const r = await sql.begin(async (tx: any) => {
      const full = t ? await underLimit(tx, t, me) : ''; if (full) return { error: full, full: 1 };
      const code = await newStudent(tx, { name, level: d.level, mode: d.mode, teacher: t, tag: utag, until: uday });
      if (code) return { code };
      return { error: 'Nie udało się nadać kodu. Spróbuj ponownie.' };
    });
    if (r.error) return { ok: 0, error: r.error, ...(r.full ? { full: 1 } : {}) };
    await log(sql, M, me.login, 'dodanie ucznia', r.code); return { ok: 1, code: r.code, students: await roster(sql, c, me) };
  }
  if (op === 'set') {
    const u = await myUser(sql, me, d.code); if (!u) return { ok: 0, error: 'Nie ma ucznia o tym kodzie.' };
    const s: O = {};
    if (d.name !== undefined) {   // zmiana imienia i nazwiska; dziennik zapisuje tylko fakt zmiany, bez dawnego i nowego brzmienia
      s.imie = clean(d.name, 60); if (s.imie.length < 2) return { ok: 0, error: 'Podaj imię ucznia (co najmniej 2 znaki).' };
    }
    if (d.level !== undefined) s.poziom = d.level === 'PR' ? 'PR' : 'PP';
    if (d.mode !== undefined) s.tryb = d.mode === 'konsultacje' ? 'konsultacje' : 'kurs';
    if (d.on !== undefined) s.aktywny = !!d.on;
    if (d.lesson !== undefined) s.data_lekcji = day(d.lesson) || null;
    if (d.pool !== undefined) { s.pula = (Array.isArray(d.pool) ? d.pool : []).map(tid).filter(String).slice(0, 20); s.pula_od = today(); }
    if (d.note !== undefined) s.uwagi = String(d.note).slice(0, 1000);
    if (d.mv !== undefined) s.widzi_spotkania = !!d.mv;
    if (d.tag !== undefined) s.etykieta = tag(d.tag);
    if (d.until !== undefined) s.dostep_do = (owner ? day(d.until) : capDay(day(d.until), me.until || '')) || null;
    if (d.email !== undefined) {   // adres do połączenia konta przy pierwszym logowaniu (Google, Apple, e-mail)
      const e = clean(d.email, 200).toLowerCase();
      if (e && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e)) return { ok: 0, error: 'Nieprawidłowy adres e-mail.' };
      s.email = e;
    }
    if (d.teacher !== undefined && owner) {
      const t = clean(d.teacher, 40).toLowerCase();
      const [x] = t ? await sql`select login from wspolne.prowadzacy where login = ${t} and rola = 'teacher'` : [];
      s.nauczyciel = x ? x.login : null;
      if (x && x.login !== u.nauczyciel) {   // uczeń przechodzi do nauczyciela z terminem: dostaje jego termin (krótszy własny zostaje) i oznaczenie, jeśli nie miał
        const ti = await tinfo(sql, x.login), cur = s.dostep_do !== undefined ? s.dostep_do || '' : u.dostep_do || '';
        if (ti.until && capDay(cur, ti.until) !== cur) s.dostep_do = ti.until;
        if (ti.tag && !(s.etykieta ?? u.etykieta)) s.etykieta = ti.tag;
      }
    }
    if (Object.keys(s).length) {
      // przeniesienie ucznia do innego nauczyciela też podlega limitowi
      const err = await sql.begin(async (tx: any) => {
        if (s.nauczyciel && s.nauczyciel !== u.nauczyciel) { const full = await underLimit(tx, s.nauczyciel, me); if (full) return full; }
        await tx`update qmatura.uczniowie set ${tx(s)} where kod = ${u.kod}`; return '';
      });
      if (err) return { ok: 0, error: err, full: 1 };
      await log(sql, M, me.login, 'zmiana ucznia', u.kod + ': ' + Object.keys(s).join(','));
    }
    return { ok: 1, students: await roster(sql, c, me) };
  }
  if (op === 'defaults') {
    if (!owner) {
      const q: O = {};
      if (d.lesson !== undefined) q.lekcja = day(d.lesson);
      if (d.poolN !== undefined) q.pulaN = clamp(num(d.poolN) || 8, 3, 20);
      await sql`update wspolne.prowadzacy set ustawienia = jsonb_set(ustawienia, '{qmatura}', coalesce(ustawienia->'qmatura', '{}'::jsonb) || ${sql.json(q)}) where login = ${me.login}`;
      const ct = await tcfg(sql, me.login, c); return { ok: 1, lesson: ct.lesson, poolN: ct.poolN, students: await roster(sql, c, me) };
    }
    if (d.lesson !== undefined) await setCfg(sql, 'lekcja', day(d.lesson));
    if (d.poolN !== undefined) await setCfg(sql, 'pulaN', clamp(num(d.poolN) || 8, 3, 20));
    const c2 = await cfg(sql); return { ok: 1, lesson: c2.lesson, poolN: c2.poolN, students: await roster(sql, c2, me) };
  }
  if (op === 'addTeacher' && owner) {   // konto z limitem, oznaczeniem i terminem od razu (np. „Próba FB”, 10 uczniów, do 31 I)
    const nm = clean(d.name, 60); if (nm.length < 3) return { ok: 0, error: 'Podaj imię i nazwisko nauczyciela.' };
    const have: O = {}; (await sql`select login from wspolne.prowadzacy`).forEach((x: O) => { have[x.login] = 1; });
    const base = slug(nm); let lg = base, i = 2; while (have[lg]) lg = base + (i++);
    const pin = newPin(), lim = limitOf(d.limit); if (lim === null) return { ok: 0, error: LIMERR };
    const em = clean(d.email, 120); if (em && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)) return { ok: 0, error: 'Nieprawidłowy adres e-mail.' };
    await sql`insert into wspolne.prowadzacy (login, rola, imie, pin_hash, email, uwagi, ustawienia) values (${lg}, 'teacher', ${nm}, ${await hashPin(pin)}, ${em},
      ${String(d.note ?? '').slice(0, 1000)}, ${sql.json({ [M]: { limit: lim || null, tag: tag(d.tag), do: day(d.until) || null, szkola: clean(d.school, 80) } })})`;
    await log(sql, M, me.login, 'nowe konto nauczyciela', lg);
    return { ok: 1, login: lg, pin, teachers: await tlist(sql) };
  }
  if (op === 'setTeacher' && owner) {
    const tl = String(d.tlogin || '').toLowerCase();
    const [tt] = await sql`select login from wspolne.prowadzacy where login = ${tl} and rola = 'teacher'`; if (!tt) return { ok: 0, error: 'Nie ma takiego nauczyciela.' };
    const res: O = { ok: 1 };
    if (d.on !== undefined) await sql`update wspolne.prowadzacy set aktywny = ${!!d.on} where login = ${tl}`;
    if (d.limit !== undefined) {   // limit uczniów: liczba całkowita 1–10000, pusto lub 0 = bez ograniczeń
      const n = limitOf(d.limit); if (n === null) return { ok: 0, error: LIMERR };
      await tset(sql, tl, { limit: n || null });
      await log(sql, M, me.login, 'limit uczniów nauczyciela', tl + ': ' + (n || 'bez limitu'));
    }
    if (d.name !== undefined) { const nm = clean(d.name, 60); if (nm.length < 3) return { ok: 0, error: 'Podaj imię i nazwisko nauczyciela.' }; await sql`update wspolne.prowadzacy set imie = ${nm} where login = ${tl}`; }
    if (d.email !== undefined) {
      const em = clean(d.email, 120); if (em && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)) return { ok: 0, error: 'Nieprawidłowy adres e-mail.' };
      await sql`update wspolne.prowadzacy set email = ${em} where login = ${tl}`;
    }
    if (d.note !== undefined) await sql`update wspolne.prowadzacy set uwagi = ${String(d.note).slice(0, 1000)} where login = ${tl}`;
    if (d.school !== undefined) await tset(sql, tl, { szkola: clean(d.school, 80) });
    if (d.tag !== undefined || d.until !== undefined) {
      // uczniowie dziedziczą zmianę: nowe oznaczenie dostają uczniowie bez oznaczenia albo z dawnym oznaczeniem nauczyciela,
      // nowy termin – uczniowie z dawnym terminem nauczyciela, bez terminu albo z terminem późniejszym niż nowy
      const old = await tinfo(sql, tl);
      if (d.tag !== undefined) {
        const nt = tag(d.tag); await tset(sql, tl, { tag: nt });
        if (nt !== old.tag) await sql`update qmatura.uczniowie set etykieta = ${nt} where nauczyciel = ${tl} and (etykieta = '' or etykieta = ${old.tag})`;
      }
      if (d.until !== undefined) {
        const nu = day(d.until); await tset(sql, tl, { do: nu || null });
        if (nu) await sql`update qmatura.uczniowie set dostep_do = ${nu} where nauczyciel = ${tl} and (dostep_do is null or dostep_do > ${nu} or dostep_do = ${old.until || null})`;
        else if (old.until) await sql`update qmatura.uczniowie set dostep_do = null where nauczyciel = ${tl} and dostep_do = ${old.until}`;
        await log(sql, M, me.login, 'termin konta nauczyciela', tl + ': ' + (nu || 'bez terminu'));
      }
      res.students = await roster(sql, c, me);
    }
    if (d.newPin) { res.pin = newPin(); await sql`update wspolne.prowadzacy set pin_hash = ${await hashPin(res.pin)} where login = ${tl}`; }
    await log(sql, M, me.login, 'zmiana konta nauczyciela', tl);
    res.teachers = await tlist(sql); return res;
  }
  if (op === 'setPin' && owner) {   // zmiana PIN-u właściciela (nowy: co najmniej 8 cyfr)
    const np = String(d.newPin ?? '').trim(); if (!/^\d{8,20}$/.test(np)) return { ok: 0, error: 'Nowy PIN: od 8 do 20 cyfr.' };
    await sql`update wspolne.prowadzacy set pin_hash = ${await hashPin(np)} where rola = 'owner'`;
    await log(sql, M, '', 'zmiana PIN-u właściciela'); return { ok: 1 };
  }
  if (op === 'meetAdd') {
    const um = await myUser(sql, me, d.code); if (!um) return { ok: 0, error: 'Nie ma ucznia o tym kodzie.' };
    const md = day(d.date); if (!md) return { ok: 0, error: 'Podaj datę spotkania.' };
    const dur = Number(d.dur); if (DURS.indexOf(dur) < 0) return { ok: 0, error: 'Czas spotkania: 15, 30, 45, 60 albo 90 minut.' };
    const id = mid(), mo = opts(d.opts).filter((x) => x !== slot({ date: md, time: d.time }));
    await sql`insert into qmatura.spotkania (id, kod, dzien, godzina, minuty, rodzaj, oplacone, notatka, nauczyciel, status, terminy)
      values (${id}, ${um.kod}, ${md}, ${hhmm(d.time)}, ${dur}, ${d.kind === 'konsultacje' ? 'konsultacje' : 'spotkanie'}, ${!!d.paid}, ${clean(d.note, 300)},
        ${um.nauczyciel || ''}, ${mo.length ? 'do wyboru' : ''}, ${sql.array(mo)}::text[])`;
    return { ok: 1, id, meetings: await meets(sql, me) };
  }
  if (op === 'meetSet') {
    const [r] = await sql.unsafe(`select ${MCOLS} from qmatura.spotkania where id = $1`, [String(d.id ?? '')]);
    const uo = r && await userByKey(sql, ckey(r.kod));
    if (!r || !uo || !mine(me, uo)) return { ok: 0, error: 'Nie ma takiego spotkania.' };
    if (d.del) await sql`delete from qmatura.spotkania where id = ${r.id}`;
    else {
      const s: O = {};
      if (d.paid !== undefined) s.oplacone = !!d.paid;
      if (d.date !== undefined && day(d.date)) s.dzien = day(d.date);
      if (d.time !== undefined) s.godzina = hhmm(d.time);
      if (d.dur !== undefined && DURS.indexOf(Number(d.dur)) >= 0) s.minuty = Number(d.dur);
      if (d.note !== undefined) s.notatka = clean(d.note, 300);
      let clear = !!d.clearSt;
      if (d.accept !== undefined) { const ac = slot(d.accept); if (ac) { s.dzien = ac.slice(0, 10); s.godzina = ac.slice(11); clear = true; } }
      if (clear || (d.date !== undefined && r.status !== 'do wyboru')) { s.status = ''; s.terminy = sql.array([]); }
      if (Object.keys(s).length) await sql`update qmatura.spotkania set ${sql(s)} where id = ${r.id}`;
    }
    return { ok: 1, meetings: await meets(sql, me) };
  }
  if (op === 'discussed') {
    const ud = await myUser(sql, me, d.code); if (!ud) return { ok: 0, error: 'Nie ma ucznia o tym kodzie.' };
    const ids = (Array.isArray(d.ids) ? d.ids : []).map(tid).filter(String);
    const have = (await feels(sql, ud.kod)).filter((f: O) => ids.indexOf(f.zadanie) >= 0);
    for (const f of have) await sql`insert into qmatura.omowienia (kod, zadanie) values (${ud.kod}, ${f.zadanie}) on conflict (kod, zadanie) do update set kiedy = now()`;
    return { ok: 1, marked: have.length };
  }
  // Usunięcie ucznia (prawo do usunięcia danych): uczeń i cały jego dziennik zdarzeń, omówienia i spotkania (kaskadowo).
  // Ankieta jest anonimowa i zostaje. Dane znikają też z kopii zapasowych Supabase po upływie ich okresu (7 dni).
  if (op === 'delStudent') {
    const ux = await myUser(sql, me, d.code); if (!ux) return { ok: 0, error: 'Nie ma ucznia o tym kodzie.' };
    if (ckey(d.confirm) !== ux.klucz) return { ok: 0, error: 'Aby usunąć ucznia, wpisz jego kod.' };
    const [n] = await sql`select
      count(*) filter (where rodzaj = 'attempt')::int as a, count(distinct zadanie) filter (where rodzaj = 'feel')::int as f,
      count(*) filter (where rodzaj in ('skip', 'early'))::int as e, count(*) filter (where rodzaj = 'pom')::int as p
      from qmatura.zdarzenia where kod = ${ux.kod}`;
    const [m] = await sql`select count(*)::int as n from qmatura.spotkania where kod = ${ux.kod}`;
    const acc = (await sql`select auth_id::text as id from qmatura.konta where kod = ${ux.kod}`).map((r: O) => r.id);
    await sql`delete from qmatura.opinie where kod = ${ux.kod}`;   // na żądanie usuwamy też opinie; po końcu dostępu zostają bez nazwiska
    await sql`delete from qmatura.uczniowie where kod = ${ux.kod}`;
    await log(sql, M, me.login, 'usunięcie ucznia', ux.kod);
    await dropAuth(env, acc);
    return { ok: 1, removed: { 'Próby': n.a, 'Zgłoszenia': n.f, Zdarzenia: n.e, Pomoce: n.p, Spotkania: m.n, 'Połączone konta': acc.length }, students: await roster(sql, c, me), meetings: await meets(sql, me) };
  }
  // Eksport danych jednego ucznia (prawo dostępu do danych): wszystko, co serwer o nim wie.
  if (op === 'exportStudent') {
    const ux = await myUser(sql, me, d.code); if (!ux) return { ok: 0, error: 'Nie ma ucznia o tym kodzie.' };
    await log(sql, M, me.login, 'eksport danych ucznia', ux.kod);
    const ev = await sql`select rodzaj, zadanie, dzien::text as dzien, ts, dane, przyjeto from qmatura.zdarzenia where kod = ${ux.kod} order by id`;
    const sp = await sql.unsafe(`select ${MCOLS} from qmatura.spotkania where kod = $1`, [ux.kod]);
    // opinia trafia tylko do właściciela, więc nauczyciel nie dostaje jej w eksporcie
    const op_ = owner ? await sql`select kiedy, pytanie, odp, uwaga, ocena, pomaga, zmienic from qmatura.opinie where kod = ${ux.kod} order by id` : [];
    const [ws] = await sql`select wejscia, ostatnie, pytania from qmatura.prosby where kod = ${ux.kod}`;
    const [nb] = await sql`select imie, poziom, stan, utworzono, rozpatrzono, odebrano from qmatura.nabor where kod = ${ux.kod}`;
    return { ok: 1, student: ux, events: ev, meetings: sp, accounts: await accounts(sql, ux.kod), opinions: op_, visits: ws || null, request: nb || null };
  }
  return { ok: 0, error: 'Nieznana operacja' };
}

// ---------- ankieta ----------
async function hsh(s: string) { return btoa(String.fromCharCode(...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s))))).slice(0, 16); }
async function survey(sql: Sql, d: O) {
  const u = await auth(sql, d); if (u.error) return { ok: 0, error: u.error };
  const a = (Array.isArray(d.a) ? d.a : []).slice(0, ANKN).map((x: unknown) => Math.round(Number(x)));
  if (a.length !== ANKN || a.some((x: number) => !(x >= 1 && x <= 5))) return { ok: 0, error: 'Zaznacz odpowiedź przy każdym stwierdzeniu.' };
  if (await peek(sql, 'qm_ankieta_' + Math.floor(Date.now() / 3600000)) >= 40) return { ok: 0, error: 'Teraz wpływa wiele ankiet. Spróbuj za godzinę.' };
  const m = today().slice(0, 7), me = await hsh('ank|' + u.klucz + '|' + m);
  return await sql.begin(async (tx: any) => {
    const ins = await tx`insert into qmatura.ankieta_skroty values (${me}, ${m}) on conflict do nothing returning skrot`;
    if (!ins.length) return { ok: 1, again: 1 };
    await tx`insert into qmatura.ankieta (miesiac, wersja, odp, co_pomaga, co_zmienic) values (${m}, ${clean(d.v, 5)}, ${tx.array(a)}::smallint[], ${clean(d.t1, 500)}, ${clean(d.t2, 500)})`;
    await bump(tx, 'qm_ankieta_' + Math.floor(Date.now() / 3600000), 3600);
    return { ok: 1 };
  });
}
async function surveyStats(sql: Sql) {
  const rows = await sql`select miesiac, odp, co_pomaga, co_zmienic from qmatura.ankieta order by random()`, n = rows.length;
  if (n < 3) return { n };
  const mean: number[] = [], sus: number[] = [], plus: string[] = [], minus: string[] = [], months: O = {};
  for (let j = 0; j < ANKN; j++) mean.push(rows.reduce((t: number, r: O) => t + (Number(r.odp[j]) || 0), 0) / n);
  for (const r of rows) {
    let x = 0; for (let j = 0; j < 10; j++) { const v = Number(r.odp[j]) || 3; x += j % 2 === 0 ? v - 1 : 5 - v; } sus.push(x * 2.5);
    months[r.miesiac] = (months[r.miesiac] || 0) + 1;
    if (r.co_pomaga.trim()) plus.push(r.co_pomaga.trim()); if (r.co_zmienic.trim()) minus.push(r.co_zmienic.trim());
  }
  return { n, mean, sus: sus.sort((a, b) => a - b), months, plus, minus };
}

// ---------- import z arkusza i eksport do arkusza ----------
// Import przyjmuje karty arkusza Q Matury (wiersze z nagłówkiem) i wpisuje je do pustej bazy. Daty z Apps Script
// przychodzą jako tekst w strefie Warszawy („RRRR-MM-DD GG:MM:SS”), PIN-y są od razu haszowane.
const ts = (v: unknown) => { const s = String(v ?? '').replace(/^'/, '').trim(); return /^\d{4}-\d{2}-\d{2}/.test(s) ? s.replace('T', ' ').slice(0, 19) : null; };
const yes = (v: unknown) => String(v ?? '').toUpperCase() === 'TAK';
export async function importSheets(sql: Sql, sh: O, force = false) {
  const rows = (n: string) => (Array.isArray(sh[n]) ? sh[n].slice(1) : []) as unknown[][];
  return await sql.begin(async (tx: any) => {
    const [cnt] = await tx`select count(*)::int as n from qmatura.uczniowie`;
    if (cnt.n && !force) return { ok: 0, error: 'Baza Q Matury nie jest pusta. Import przerwany.' };
    if (force) await tx`truncate qmatura.zdarzenia, qmatura.omowienia, qmatura.spotkania, qmatura.ankieta, qmatura.ankieta_skroty, qmatura.opowiesci_korekta, qmatura.uczniowie, wspolne.prowadzacy cascade`;
    const set: O = {}; rows('Sterowanie').forEach((r) => { if (r[0] !== '' && r[0] != null) set[String(r[0]).trim()] = r[1]; });
    await setCfg(tx, 'nazwa', String(set['Nazwa'] || DEF.nazwa));
    await setCfg(tx, 'lekcja', day(set['Data najbliższej lekcji (domyślna)']));
    await setCfg(tx, 'pulaN', clamp(num(set['Liczba zadań w puli tygodnia'], 8) || 8, 3, 20));
    await setCfg(tx, 'google', String(set['Logowanie Google']) === 'Włączone');
    const opin = String(set['PIN prowadzącego'] ?? '').replace(/^'/, '').trim();
    await tx`insert into wspolne.prowadzacy (login, rola, imie, pin_hash) values ('', 'owner', 'właściciel', ${opin ? await hashPin(opin) : ''})
      on conflict (login) do update set pin_hash = excluded.pin_hash`;
    const n: O = {};
    for (const r of rows('Nauczyciele')) {
      const lg = String(r[0] ?? '').trim().toLowerCase(); if (!lg) continue;
      const pin = String(r[2] ?? '').replace(/^'/, '').trim();
      await tx`insert into wspolne.prowadzacy (login, rola, imie, pin_hash, aktywny, email, utworzono, ostatnio, uwagi, ustawienia)
        values (${lg}, 'teacher', ${clean(r[1], 60)}, ${pin ? await hashPin(pin) : ''}, ${String(r[3]).toUpperCase() !== 'NIE'}, ${clean(r[4], 120)},
          coalesce(${ts(r[5])}::timestamp at time zone 'Europe/Warsaw', now()), ${ts(r[6])}::timestamp at time zone 'Europe/Warsaw', ${String(r[9] ?? '')},
          ${tx.json({ [M]: { lekcja: day(r[7]), pulaN: num(r[8]) || null, tag: tag(r[10]), szkola: clean(r[11], 80), do: day(r[12]) || null, limit: limitOf(r[13]) || null } })})`;
      n.Nauczyciele = (n.Nauczyciele || 0) + 1;
    }
    const kody: O = {};
    for (const r of rows('Uczniowie')) {
      const key = ckey(r[0]); if (!key) continue;
      let st = {}; try { st = JSON.parse(String(r[11] || '{}')); } catch { st = {}; }
      const t = String(r[13] ?? '').trim().toLowerCase();
      const ins = await tx`insert into qmatura.uczniowie (kod, klucz, imie, poziom, tryb, aktywny, email, utworzono, ostatnio, data_lekcji, pula, pula_od, ustawienia, uwagi, nauczyciel, widzi_spotkania, etykieta, dostep_do)
        values (${String(r[0]).trim()}, ${key}, ${clean(r[1], 60)}, ${String(r[2]).toUpperCase() === 'PR' ? 'PR' : 'PP'}, ${String(r[3]).toLowerCase().startsWith('konsult') ? 'konsultacje' : 'kurs'},
          ${String(r[4]).toUpperCase() !== 'NIE'}, ${clean(r[5], 120)}, coalesce(${ts(r[6])}::timestamp at time zone 'Europe/Warsaw', now()),
          ${ts(r[7])}::timestamp at time zone 'Europe/Warsaw', ${day(r[8]) || null}, ${tx.array(String(r[9] ?? '').split(/[;,\s]+/).filter(tid))}::text[], ${day(r[10]) || null},
          ${tx.json(st)}, ${String(r[12] ?? '')}, (select login from wspolne.prowadzacy where login = ${t} and rola = 'teacher'), ${yes(r[14])}, ${tag(r[15])}, ${day(r[16]) || null})
        on conflict do nothing returning kod`;
      if (ins.length) { kody[key] = ins[0].kod; n.Uczniowie = (n.Uczniowie || 0) + 1; }
    }
    const ev: O[] = [], disc: O[] = [];
    const uidOf = (v: unknown, s: string, i: number) => clean(v, 40) || `imp-${s}-${i}`;
    rows('Próby').forEach((r, i) => {
      const k = kody[ckey(r[0])], id = tid(r[1]); if (!k || !id) return;
      const tr = Object.keys(TRYB).find((x) => TRYB[x] === r[11]) || null;
      ev.push({ uid: uidOf(r[9], 'a', i), kod: k, rodzaj: 'attempt', zadanie: id, dzien: day(r[2]) || today(), ts: num(r[3]) || null,
        dane: { p: num(r[4]), pkt: Math.max(1, num(r[5]) || 1), dt: num(r[6]) || null, h: num(r[7]), diag: String(r[8] || '') || null, c: num(r[10]) || null, tr } });
    });
    rows('Zgłoszenia').forEach((r, i) => {
      const k = kody[ckey(r[0])], id = tid(r[1]); if (!k || !id) return;
      const f = Object.keys(FEELS).find((x) => FEELS[x] === r[3]) || 'doubt';
      ev.push({ uid: uidOf(r[10], 'f', i), kod: k, rodzaj: 'feel', zadanie: id, dzien: day(r[2]) || today(), ts: null,
        dane: { f, r: String(r[4] || '').split(';').map((x) => x.trim()).filter(String), note: String(r[5] || ''), p: num(r[6]), pkt: num(r[7]) || 1, diag: String(r[8] || '') || null } });
      if (yes(r[9])) disc.push({ kod: k, zadanie: id });
    });
    rows('Zdarzenia').forEach((r, i) => {
      const k = kody[ckey(r[0])]; if (!k) return;
      if (r[1] === 'pominięcie' && tid(r[2])) ev.push({ uid: uidOf(r[5], 'e', i), kod: k, rodzaj: 'skip', zadanie: tid(r[2]), dzien: day(r[3]) || today(), ts: null, dane: { typ: String(r[4] || '') } });
      else if (r[1] === 'przerwana sesja') ev.push({ uid: uidOf(r[5], 'e', i), kod: k, rodzaj: 'early', zadanie: null, dzien: day(r[3]) || today(), ts: null, dane: {} });
    });
    rows('Pomoce').forEach((r, i) => {
      const k = kody[ckey(r[0])]; if (!k || !/^[a-z]{2,20}$/.test(String(r[2]))) return;
      ev.push({ uid: uidOf(r[6], 'p', i), kod: k, rodzaj: 'pom', zadanie: tid(r[5]) || null, dzien: day(r[1]) || today(), ts: null,
        dane: { t: String(r[2]), s: num(r[3]), src: PSRC[String(r[4])] ? String(r[4]) : 'menu' } });
    });
    for (let i = 0; i < ev.length; i += 500) {
      const part = ev.slice(i, i + 500).map((r) => ({ ...r, dane: tx.json(r.dane) }));
      await tx`insert into qmatura.zdarzenia ${tx(part, 'uid', 'kod', 'rodzaj', 'zadanie', 'dzien', 'ts', 'dane')} on conflict (kod, uid) do nothing`;
    }
    n.zdarzenia = ev.length;
    for (const x of disc) await tx`insert into qmatura.omowienia (kod, zadanie) values (${x.kod}, ${x.zadanie}) on conflict do nothing`;
    for (const r of rows('Spotkania')) {
      const k = kody[ckey(r[0])], dz = day(r[1]); if (!k || !r[9] || !dz) continue;
      await tx`insert into qmatura.spotkania (id, kod, dzien, godzina, minuty, rodzaj, oplacone, notatka, nauczyciel, utworzono, status, terminy, uwaga, odpowiedz)
        values (${String(r[9])}, ${k}, ${dz}, ${hhmm(r[2])}, ${DURS.indexOf(num(r[3])) >= 0 ? num(r[3]) : 60}, ${r[4] === 'konsultacje' ? 'konsultacje' : 'spotkanie'}, ${yes(r[5])},
          ${String(r[6] ?? '')}, ${String(r[7] ?? '')}, coalesce(${ts(r[8])}::timestamp at time zone 'Europe/Warsaw', now()), ${mst(r[10])}, ${tx.array(opts(r[11]))}::text[],
          ${String(r[12] ?? '')}, ${ts(r[13])}::timestamp at time zone 'Europe/Warsaw') on conflict do nothing`;
      n.Spotkania = (n.Spotkania || 0) + 1;
    }
    for (const r of rows('Ankieta')) {
      const odp = r.slice(2, 2 + ANKN).map((x) => Math.round(Number(x)));
      if (odp.length !== ANKN || odp.some((x) => !(x >= 1 && x <= 5))) continue;
      await tx`insert into qmatura.ankieta (miesiac, wersja, odp, co_pomaga, co_zmienic) values (${String(r[0] ?? '').replace(/^'/, '').slice(0, 7)}, ${String(r[1] ?? '')},
        ${tx.array(odp)}::smallint[], ${String(r[15] ?? '')}, ${String(r[16] ?? '')})`;
      n.Ankieta = (n.Ankieta || 0) + 1;
    }
    for (const r of rows('Opowieści')) {
      const id = oid(r[0]); if (!id || !day(r[2])) continue;
      await tx`insert into qmatura.opowiesci_korekta values (${id}, ${String(r[1] ?? '')}, ${day(r[2])}) on conflict do nothing`;
    }
    await log(tx, M, 'import', 'import z arkusza Google', JSON.stringify(n));
    return { ok: 1, imported: n };
  });
}

// Eksport do arkusza: te same karty i nagłówki co w Apps Script (bez PIN-ów). Służy raportom właściciela w Google
// (wysyłka wyników, wykresy) i testom, które porównują zapis z dotychczasowym arkuszem.
export async function exportSheets(sql: Sql): Promise<Record<string, unknown[][]>> {
  const c = await cfg(sql);
  const out: Record<string, unknown[][]> = {};
  const [own] = await sql`select pin_hash from wspolne.prowadzacy where rola = 'owner'`;
  out.Sterowanie = [HEAD.Sterowanie, ['Nazwa', c.title], ['PIN prowadzącego', own?.pin_hash ? '(ustawiony w bazie)' : ''], ['Data najbliższej lekcji (domyślna)', c.lesson],
    ['Liczba zadań w puli tygodnia', c.poolN], ['Logowanie Google', c.providers.includes('google') ? 'Włączone' : 'Wyłączone']];
  out.Uczniowie = [HEAD.Uczniowie, ...(await sql.unsafe(`select ${UCOLS} from qmatura.uczniowie order by utworzono, kod`)).map((u: O) => [u.kod, u.imie, u.poziom, u.tryb,
    u.aktywny ? 'TAK' : 'NIE', u.email, stamp(u.utworzono), stamp(u.ostatnio), u.data_lekcji || '', u.pula.join('; '), u.pula_od || '',
    Object.keys(u.ustawienia || {}).length ? JSON.stringify(u.ustawienia) : '', u.uwagi, u.nauczyciel || '', u.widzi_spotkania ? 'TAK' : 'NIE', u.etykieta, u.dostep_do || ''])];
  out.Nauczyciele = [HEAD.Nauczyciele, ...(await sql`select * from wspolne.prowadzacy where rola = 'teacher' order by utworzono, login`).map((t: O) => [t.login, t.imie, '',
    t.aktywny ? 'TAK' : 'NIE', t.email, stamp(t.utworzono), stamp(t.ostatnio), t.ustawienia?.[M]?.lekcja || '', t.ustawienia?.[M]?.pulaN || '', t.uwagi,
    tq(t).tag || '', tq(t).szkola || '', tuntil(t), tlimit(t) || ''])];
  const ev = await sql`select kod, rodzaj, zadanie, dzien::text as dzien, ts, dane, uid from qmatura.zdarzenia order by id`;
  out['Próby'] = [HEAD['Próby'], ...ev.filter((e: O) => e.rodzaj === 'attempt').map((e: O) => [e.kod, e.zadanie, e.dzien, num(e.ts), num(e.dane.p), num(e.dane.pkt),
    e.dane.dt ?? '', num(e.dane.h), e.dane.diag || '', e.uid, e.dane.c || '', TRYB[e.dane.tr] || ''])];
  out['Zgłoszenia'] = [HEAD['Zgłoszenia'], ...(await feels(sql, null)).map((f: O) => [f.kod, f.zadanie, f.dzien, FEELS[f.dane.f] || FEELS.doubt, (f.dane.r || []).join('; '),
    f.dane.note || '', num(f.dane.p), num(f.dane.pkt) || 1, f.dane.diag || '', f.omowione ? 'TAK' : 'NIE', f.uid])];
  out.Zdarzenia = [HEAD.Zdarzenia, ...ev.filter((e: O) => e.rodzaj === 'skip' || e.rodzaj === 'early').map((e: O) => [e.kod, e.rodzaj === 'skip' ? 'pominięcie' : 'przerwana sesja',
    e.zadanie || '', e.dzien, e.dane.typ || '', e.uid])];
  out.Pomoce = [HEAD.Pomoce, ...ev.filter((e: O) => e.rodzaj === 'pom').map((e: O) => [e.kod, e.dzien, e.dane.t, num(e.dane.s), e.dane.src, e.zadanie || '', e.uid])];
  out.Spotkania = [HEAD.Spotkania, ...(await sql.unsafe(`select ${MCOLS}, utworzono from qmatura.spotkania order by utworzono, id`)).map((r: O) => [r.kod, r.dzien, r.godzina,
    r.minuty, r.rodzaj, r.oplacone ? 'TAK' : 'NIE', r.notatka, r.nauczyciel, stamp(r.utworzono), r.id, r.status, r.terminy.join('; '), r.uwaga, stamp(r.odpowiedz)])];
  out.Ankieta = [HEAD.Ankieta, ...(await sql`select * from qmatura.ankieta order by random()`).map((r: O) => ["'" + r.miesiac, r.wersja, ...r.odp, r.co_pomaga, r.co_zmienic, r.id])];
  out['Opowieści'] = [HEAD['Opowieści'], ...(await sql`select zadanie, skrot, sprawdzono::text as d from qmatura.opowiesci_korekta order by zadanie`).map((r: O) => [r.zadanie, r.skrot, r.d])];
  return out;
}

// ---------- wejście ----------
// env: QUOZ_IMPORT_TOKEN i QUOZ_EXPORT_TOKEN (sekrety funkcji w Supabase). Bez ustawionego tokenu operacja jest wyłączona.
export async function handle(req: Request, sql: Sql, env: (k: string) => string | undefined): Promise<Response> {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST', 'Access-Control-Allow-Headers': 'content-type' } });
  try {
    if (req.method === 'GET') {
      const p = new URL(req.url).searchParams;
      if (p.get('action') === 'config') {
        const c = await cfg(sql), base = authBase(env), key = authKey(env);
        // auth: adres Supabase Auth i klucz publiczny (przeznaczony dla przeglądarki) oraz włączone sposoby logowania
        return json({ ok: 1, title: c.title, google: c.providers.includes('google'), auth: c.providers.length && base && key ? { url: base, key, p: c.providers } : null });
      }
      if (p.get('action') === 'nabor') return json(await nabInfo(sql));
      return json({ ok: 0, error: 'unknown action' });
    }
    const body = await req.text();
    const big = body.startsWith('{"type":"import"') && body.length <= 20e6;   // import całego arkusza może być większy niż zwykłe żądanie
    const g = await gate(sql, req, big ? '' : body, M); if (g) return json(g);
    let d: O; try { d = JSON.parse(body); } catch { return json({ ok: 0, error: 'json' }); }
    if (!d || typeof d !== 'object') return json({ ok: 0, error: 'json' });
    d._ip = ipOf(req);   // adres do limitów prób
    const c = await cfg(sql);
    if (d.type === 'login') return json(await login(sql, d, c, env));
    if (d.type === 'konta') return json(await konta(sql, d, c, env));
    if (d.type === 'sync') return json(await sync(sql, d));
    if (d.type === 'admin') return json(await admin(sql, d, c, env));
    if (d.type === 'arkusz') return json(await arkuszUcznia(sql, d));
    if (d.type === 'survey') return json(await survey(sql, d));
    if (d.type === 'opinia') { const u = await auth(sql, d); return json(u.error ? { ok: 0, error: u.error } : await opiniaUcznia(sql, u.kod, d)); }
    if (d.type === 'nabor') return json(await nabor(sql, d, req));
    if (d.type === 'meet') return json(await smeet(sql, d));
    if (d.type === 'import' || d.type === 'export') {
      const tok = env(d.type === 'import' ? 'QUOZ_IMPORT_TOKEN' : 'QUOZ_EXPORT_TOKEN') || '';
      if (tok.length < 32 || !safeEq(String(d.token ?? ''), tok)) { await bump(sql, 'qm_token_blad', 600); return json({ ok: 0, error: 'token' }); }
      if (d.type === 'import') return json(await importSheets(sql, d.sheets || {}, false));
      await log(sql, M, 'eksport', 'eksport do arkusza Google'); return json({ ok: 1, sheets: await exportSheets(sql) });
    }
    return json({ ok: 0, error: 'unknown type' });
  } catch (err) {
    console.error(err);
    return json({ ok: 0, error: 'Błąd serwera. Spróbuj ponownie za chwilę.' });
  }
}
