// Q Impreza: serwer modułu do organizacji spotkania towarzyskiego (zaproszenie, odpowiedzi gości, kto co przynosi,
// pytania gości do Quizu, ekran sali). Kontrakt jak w pozostałych modułach (docs/ARCHITEKTURA.md): GET ?action=…,
// POST z JSON jako text/plain, odpowiedź { ok: 1, … } albo { ok: 0, error }.
// Role: gość (kod wydarzenia + osobisty kod z linku), gospodarz (PIN wydarzenia) i właściciel QUOZ (PIN z wspolne.prowadzacy,
// widzi wszystkie wydarzenia i jako jedyny je zakłada). Odczyty publiczne (zaproszenie, ekran sali) nie zawierają imion gości.
import { bump, checkPin, clean, gate, hashPin, json, log, peek, safeEq, type Sql, today } from '../_shared/wspolne.ts';

const M = 'qimpreza';
// deno-lint-ignore no-explicit-any
type O = Record<string, any>;
type Env = (k: string) => string | undefined;

const ALF = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';   // bez znaków mylących (0/O, 1/I/L)
const MAXLOGO = 200 * 1024;
const MAXGOSCI = 300, MAXZADAN = 100;
const DEF_DNI = 30;   // dane wydarzenia znikają domyślnie 30 dni po terminie
const SKORKI = ['', 'morska', 'daltonizm', 'stokrotki', 'maki', 'japonia', 'misa', 'alhambra', 'nokturn', 'gatsby'];
const TYPY = ['abcd', 'pf', 'liczba'];
const STATUSY = ['nowe', 'zatwierdzone', 'do_poprawy', 'odrzucone'];

function rnd(n: number) { return crypto.getRandomValues(new Uint32Array(1))[0] % n; }
export function newCode(n: number): string { let o = ''; for (let i = 0; i < n; i++) o += ALF.charAt(rnd(ALF.length)); return o; }
export const ckey = (s: unknown) => String(s ?? '').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 20);
const int = (v: unknown) => { const x = Math.round(Number(v)); return isFinite(x) ? x : 0; };
const text = (s: unknown, n: number) => String(s ?? '').replace(/\r\n?/g, '\n').replace(/[ \t]+\n/g, '\n').trim().slice(0, n);
const localDT = (v: unknown) => { const m = /^(\d{4}-\d{2}-\d{2})[T ](\d{2}):(\d{2})$/.exec(String(v ?? '').trim()); return m && +m[2] < 24 && +m[3] < 60 ? `${m[1]} ${m[2]}:${m[3]}` : null; };
const dateOr = (v: unknown) => /^\d{4}-\d{2}-\d{2}$/.test(String(v ?? '')) ? String(v) : null;
function zoneOk(z: string) { try { new Intl.DateTimeFormat('pl', { timeZone: z }); return true; } catch { return false; } }
const iso = (t: unknown) => t ? new Date(t as string).toISOString() : '';
function ipOf(req: Request) { return (req.headers.get('x-forwarded-for') || '').split(',')[0].trim() || 'brak'; }

// Liczba z przecinkiem albo kropką (odpowiedź liczbowa w pytaniu do Quizu).
export function asNum(v: unknown): number | null {
  const t = String(v ?? '').replace(/\s+/g, '').replace(/,/g, '.').replace(/−/g, '-');
  return /^[-+]?\d+(\.\d+)?$/.test(t) ? Number(t) : null;
}

// ---------- porządki: wydarzenia po dacie usunięcia znikają razem z gośćmi, przydziałami, pytaniami i logo ----------
let lastClean = 0;
export async function cleanup(sql: Sql, force = false): Promise<number> {
  if (!force && Date.now() - lastClean < 600000) return 0;
  lastClean = Date.now();
  const del = await sql`delete from qimpreza.wydarzenia where usun_po is not null and usun_po < ${today()}::date returning id`;
  if (del.length) await log(sql, M, 'system', 'usunięcie wydarzeń po dacie usunięcia', String(del.length));
  return del.length;
}

// ---------- wydarzenie ----------
const EVCOLS = `w.id, w.kod, w.nazwa, w.termin, w.koniec, w.strefa, w.miejsce, w.opis, w.program, w.dress_code, w.motyw, w.pin_hash,
  w.termin_odp, w.termin_pytan, w.sala, w.ogloszenie, w.ogloszenie_od, w.usun_po::text as usun_po, w.utworzono, w.jedzenie_pyt, w.jedzenie_podp, w.powiadom, w.whatsapp, w.kto_pyt, w.podglad,
  to_char(w.termin at time zone w.strefa, 'YYYY-MM-DD"T"HH24:MI') as termin_l,
  to_char(w.koniec at time zone w.strefa, 'YYYY-MM-DD"T"HH24:MI') as koniec_l,
  to_char(w.termin_odp at time zone w.strefa, 'YYYY-MM-DD"T"HH24:MI') as odp_l,
  to_char(w.termin_pytan at time zone w.strefa, 'YYYY-MM-DD"T"HH24:MI') as pyt_l,
  ((w.termin at time zone w.strefa)::date + 1)::timestamp at time zone w.strefa as polnoc,
  (select (extract(epoch from l.zmiana) * 1000)::bigint from qimpreza.loga l where l.wydarzenie = w.id) as logo`;
async function evByCode(sql: Sql, kod: string): Promise<O | null> {
  if (kod.length < 6) return null;
  const [w] = await sql.unsafe(`select ${EVCOLS} from qimpreza.wydarzenia w where w.kod = $1`, [kod]);
  return w || null;
}
async function evById(sql: Sql, id: number): Promise<O | null> {
  const [w] = await sql.unsafe(`select ${EVCOLS} from qimpreza.wydarzenia w where w.id = $1`, [id]);
  return w || null;
}
// Chwila, do której gość może zmieniać odpowiedź, zadania i pytanie (puste terminy = do początku spotkania).
const until = (w: O, t: unknown) => t ? new Date(t as string).getTime() : (w.termin ? new Date(w.termin).getTime() : Infinity);
const open = (w: O, t: unknown) => Date.now() < until(w, t);
// Dane zaproszenia: to samo dla każdego, kto zna kod wydarzenia (bez gości, bez PIN-u).
function pub(w: O): O {
  return {
    kod: w.kod, nazwa: w.nazwa, termin: iso(w.termin), termin_l: w.termin_l || '', koniec: iso(w.koniec), koniec_l: w.koniec_l || '',
    strefa: w.strefa, miejsce: w.miejsce, opis: w.opis, program: w.program, dress: w.dress_code, motyw: w.motyw,
    logo: w.logo ? Number(w.logo) : 0, termin_odp: iso(w.termin_odp || w.termin), odp_l: w.odp_l || w.termin_l || '',
    termin_pytan: iso(w.termin_pytan || w.termin), pyt_l: w.pyt_l || w.termin_l || '',
    ogloszenie: w.ogloszenie || '', ogloszenie_od: iso(w.ogloszenie_od),
    jedzenie: { pyt: !!w.jedzenie_pyt, podp: w.jedzenie_podp || [] },
    kto: !!w.kto_pyt,
  };
}
function sala(w: O): O {
  const s = w.sala || {};
  return { kod: w.kod, nazwa: w.nazwa, motyw: w.motyw, logo: w.logo ? Number(w.logo) : 0, tryb: s.tryb === 'odliczanie' ? 'odliczanie' : 'powitanie',
    cel: s.cel ? String(s.cel) : iso(w.polnoc), cel_l: s.cel_l || '', zyczenia: s.zyczenia || '', strefa: w.strefa, termin: iso(w.termin) };
}

// ---------- powiadomienie gospodarza e-mailem (Resend) ----------
// Działa, gdy w sekretach funkcji jest RESEND_API_KEY, a w wydarzeniu adres w polu „powiadom”. Nadawca: QIMPREZA_NADAWCA
// (bez własnej domeny w Resend tylko onboarding@resend.dev i tylko na adres konta Resend). Błąd wysyłki nie psuje odpowiedzi gościa.
export const ODPN: O = { tak: 'Będę', nie: 'Nie będę', moze: 'Może' };
export function mailOf(w: O, g: O, n: O, razem: number): { subject: string; text: string } {
  const zm = g.odp ? 'zmiana odpowiedzi' : 'nowa odpowiedź';
  const lines = [`${n.imie}: ${ODPN[n.odp]}` + (n.odp !== 'nie' ? ` (${n.osoby} ${n.osoby === 1 ? 'osoba' : n.osoby < 5 ? 'osoby' : 'osób'})` : '') + '.'];
  if (g.odp && g.odp !== n.odp) lines.push(`Wcześniej: ${ODPN[g.odp]}.`);
  const kr = (t: string) => /[.!?…]$/.test(t) ? t : t + '.';
  if (n.jedzenie) lines.push(kr(`Przyniesie: ${n.jedzenie}`));
  if (n.uwaga) lines.push(kr(`Uwaga: ${n.uwaga}`));
  lines.push('', `Razem potwierdzonych osób: ${razem}.`, 'Pełne zestawienie jest w panelu gospodarza Q Imprezy.');
  return { subject: `${w.nazwa}: ${zm} – ${n.imie} (${ODPN[n.odp]})`, text: lines.join('\n') };
}
export const adresy = (s: unknown) => String(s ?? '').split(/[,;\s]+/).map((x) => x.trim()).filter(Boolean);
const mailOk = (s: string) => /^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(s) && s.length <= 120;
// WhatsApp przez CallMeBot (bezpłatne, tylko na własny numer): każdy odbiorca sam aktywuje klucz u bota i wpisuje
// numer z kluczem w panelu. Klucz nie wraca do przeglądarki. QIMPREZA_WA_URL podmienia adres w testach.
export const telOk = (s: string) => /^\+\d{8,15}$/.test(s);
export const normTel = (s: unknown) => { const t = String(s ?? '').replace(/[\s()-]/g, ''); return t.startsWith('00') ? '+' + t.slice(2) : t; };
const waList = (w: O): O[] => (Array.isArray(w.whatsapp) ? w.whatsapp : []).filter((x: O) => x && telOk(String(x.tel)) && x.klucz);
async function sendWa(env: Env, wa: O[], m: { subject: string; text: string }) {
  const text = '*' + m.subject + '*\n' + m.text;
  await Promise.all(wa.map(async (x) => {
    try {
      const u = (env('QIMPREZA_WA_URL') || 'https://api.callmebot.com/whatsapp.php') + '?phone=' + encodeURIComponent(x.tel) + '&text=' + encodeURIComponent(text) + '&apikey=' + encodeURIComponent(x.klucz);
      const r = await fetch(u, { signal: AbortSignal.timeout(6000) });
      const b = (await r.text()).slice(0, 300);
      if (!r.ok || (/error|invalid/i.test(b) && !/queued|sent/i.test(b))) console.error('powiadomienie WhatsApp:', r.status, b.replace(/apikey=\w+/gi, 'apikey=…'));
    } catch (e) { console.error('powiadomienie WhatsApp:', e); }
  }));
}
async function notify(sql: Sql, env: Env, w: O, g: O, n: O) {
  const key = env('RESEND_API_KEY'), to = adresy(w.powiadom).filter(mailOk), wa = waList(w);
  if ((!key || !to.length) && !wa.length) return;
  try {
    const [st] = await sql`select coalesce(sum(osoby) filter (where odp = 'tak'), 0)::int as tak from qimpreza.goscie where wydarzenie = ${w.id}`;
    const m = mailOf(w, g, n, st.tak);
    const waP = wa.length ? sendWa(env, wa, m) : Promise.resolve();
    if (!key || !to.length) { await waP; return; }
    const r = await fetch(env('QIMPREZA_MAIL_URL') || 'https://api.resend.com/emails', {
      method: 'POST', signal: AbortSignal.timeout(5000),
      headers: { 'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json' },
      body: JSON.stringify({ from: env('QIMPREZA_NADAWCA') || 'Q Impreza <onboarding@resend.dev>', to, subject: m.subject, text: m.text }),
    });
    if (!r.ok) console.error('powiadomienie e-mail:', r.status, (await r.text()).slice(0, 200));
    await waP;
  } catch (e) { console.error('powiadomienie e-mail:', e); }
}

// ---------- gość ----------
const BLAD_GOSC = 'Nie znaleziono zaproszenia. Sprawdź link od gospodarza.';
async function guest(sql: Sql, d: O, ip: string): Promise<O> {
  if (await peek(sql, 'qi_blad|' + ip) >= 30) return { error: 'Zbyt wiele nieudanych prób. Spróbuj ponownie za 10 minut.' };
  const wk = ckey(d.w), gk = ckey(d.g);
  const w = gk.length >= 10 ? await evByCode(sql, wk) : null;
  const [g] = w ? await sql`select id, imie, kod, odp, osoby, uwaga, jedzenie, kto, odp_czas from qimpreza.goscie where kod = ${gk} and wydarzenie = ${w.id}` : [];
  if (!w || !g || !safeEq(g.kod, gk)) { await bump(sql, 'qi_blad|' + ip, 600); return { error: BLAD_GOSC }; }
  return { w, g };
}
async function guestView(sql: Sql, w: O, g: O): Promise<O> {
  const zs = await sql`select z.id, z.nazwa, z.opis, z.kategoria, z.limit_osob, z.gospodarz,
      (select count(*)::int from qimpreza.przydzialy p where p.zadanie = z.id) as zajete,
      exists (select 1 from qimpreza.przydzialy p where p.zadanie = z.id and p.gosc = ${g.id}) as moje
    from qimpreza.zadania z where z.wydarzenie = ${w.id} order by z.poz, z.id`;
  const qs = await sql`select id, typ, tresc, warianty, poprawna, tolerancja, ciekawostka, pokaz_autora, podpis, status, uwaga from qimpreza.pytania where autor = ${g.id} order by id`;
  // potrawy zgłoszone przez innych gości (bez imion), żeby uniknąć powtórzeń
  const jz = w.jedzenie_pyt ? await sql`select min(jedzenie) as co, count(*)::int as n from qimpreza.goscie
    where wydarzenie = ${w.id} and id <> ${g.id} and jedzenie <> '' and odp in ('tak', 'moze') group by lower(jedzenie) order by min(jedzenie)` : [];
  const [st] = await sql`select coalesce(sum(osoby) filter (where odp = 'tak'), 0)::int as tak, count(*) filter (where odp is not null)::int as odp from qimpreza.goscie where wydarzenie = ${w.id}`;
  const P = qs.map((q: O) => ({ id: Number(q.id), typ: q.typ, tresc: q.tresc, warianty: q.warianty, poprawna: q.poprawna, tolerancja: q.tolerancja, ciekawostka: q.ciekawostka,
    pokaz_autora: q.pokaz_autora, podpis: q.podpis || '', status: q.status, uwaga: q.uwaga }));
  return {
    ok: 1, ev: pub(w),
    me: { imie: g.imie, odp: g.odp || '', osoby: g.osoby, uwaga: g.uwaga, jedzenie: g.jedzenie || '', kto: ktoIds(g.kto), odp_czas: iso(g.odp_czas) },
    zgloszone: jz.map((r: O) => ({ co: r.co, n: r.n })),
    zadania: zs.map((z: O) => ({ id: Number(z.id), nazwa: z.nazwa, opis: z.opis, kategoria: z.kategoria, limit: z.limit_osob, zajete: z.zajete, gospodarz: z.gospodarz, moje: z.moje })),
    pytania: P,
    pytanie: P[0] || null,   // dawny klient
    mozna: { odp: open(w, w.termin_odp), zadania: open(w, null), pytanie: open(w, w.termin_pytan), wpisy: limitWpisow(g) },
    razem: { osoby: st.tak, odpowiedzi: st.odp },
  };
}

// Ile wpisów (ciekawostek i pytań, osobno) może dodać jeden osobisty link: tyle, ile osób w odpowiedzi; wpis pary
// („Ania i Bartek K.”, „A. & B.”) co najmniej 2; najwyżej 5. Każdy wpis jest osobny, więc nic się nie nadpisuje.
export const para = (imie: unknown) => /\s(i|oraz)\s|&|\+/i.test(String(imie || ''));
export function limitWpisow(g: O): number { return Math.min(5, Math.max(1, Number(g.osoby) || 1, para(g.imie) ? 2 : 1)); }
// Ciekawostki mają stałe id (dawne wpisy bez id dostają „s<numer>” według kolejności, która się nie zmienia).
export const ktoIds = (a: unknown): O[] => (Array.isArray(a) ? a : []).map((k: O, i: number) => ({ id: String(k.id || 's' + i), imie: String(k.imie || ''), tekst: String(k.tekst || '') }));
// „Kto to?”: lista { imie, tekst }; przy jednej ciekawostce bez imienia bierzemy imię z zaproszenia.
export function ktoNorm(x: unknown, g: O): { kto?: O[]; error?: string } {
  const a = (Array.isArray(x) ? x : []).slice(0, 2).map((y: O) => ({ imie: clean(y && y.imie, 30), tekst: clean(y && y.tekst, 200) })).filter((y) => y.tekst);
  if (a.length === 1 && !a[0].imie) a[0].imie = clean(g.imie, 30);
  if (a.some((y) => !y.imie)) return { error: 'Przy każdej ciekawostce wpisz imię osoby, której dotyczy.' };
  if (a.length === 2 && a[0].imie.toLowerCase() === a[1].imie.toLowerCase()) return { error: 'Dwie ciekawostki muszą dotyczyć dwóch różnych osób.' };
  return { kto: a };
}
// Runda „Kto to?” w kolumnach karty Pytania Quizu: zdanie jako treść, cztery imiona (autor i trzy inne osoby), wyjaśnienie
// „Historię opowie: …”. Potrzeba co najmniej czterech różnych imion.
export function ktoRows(P: O, rnd: () => number = Math.random): { rows?: string[][]; error?: string } {
  const all: O[] = [];
  P.goscie.filter((g: O) => g.odp === 'tak' || g.odp === 'moze').forEach((g: O) => (g.kto || []).forEach((k: O) => all.push(k)));
  const imiona = [...new Set(all.map((k) => k.imie))];
  if (imiona.length < 4) return { error: 'Do rundy „Kto to?” potrzeba ciekawostek od co najmniej 4 osób (teraz: ' + imiona.length + ').' };
  const kat = clean(P.ev.nazwa, 60) || 'Impreza', out: string[][] = [QHEAD], L = 'ABCD';
  const mix = <T>(t: T[]) => { const a = t.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  mix(all).forEach((k) => {
    const opcje = mix([k.imie, ...mix(imiona.filter((x) => x !== k.imie)).slice(0, 3)]);
    out.push([kat, 'Kto to? ' + k.tekst, opcje[0], opcje[1], opcje[2], opcje[3], L[opcje.indexOf(k.imie)], 'TAK', 'Tekst', '', '', 'A–D',
      'Historię opowie: ' + k.imie + (/[.!?]$/.test(k.imie) ? '' : '.'), '', '', 'Kto to?']);
  });
  return { rows: out };
}

// Pytanie do Quizu: te same zasady dla gościa i dla moderatora.
export function normQ(d: O): { q?: O; error?: string } {
  const typ = String(d.typ || '');
  if (TYPY.indexOf(typ) < 0) return { error: 'Wybierz rodzaj pytania.' };
  const tresc = clean(d.tresc, 400);
  if (!tresc) return { error: 'Wpisz treść pytania.' };
  if (tresc.length > 200) return { error: 'Treść pytania może mieć najwyżej 200 znaków.' };
  const q: O = { typ, tresc, warianty: [], poprawna: '', tolerancja: null, ciekawostka: clean(d.ciekawostka, 400), pokaz_autora: d.pokaz_autora !== false };
  if (q.ciekawostka.length > 200) return { error: 'Ciekawostka może mieć najwyżej 200 znaków.' };
  if (typ === 'abcd') {
    const v = (Array.isArray(d.warianty) ? d.warianty : []).slice(0, 4).map((s: unknown) => clean(s, 200));
    while (v.length < 4) v.push('');
    for (let i = 0; i < 4; i++) {
      if (!v[i]) return { error: 'Uzupełnij odpowiedź ' + 'ABCD'[i] + '.' };
      if (v[i].length > 100) return { error: 'Odpowiedź ' + 'ABCD'[i] + ' może mieć najwyżej 100 znaków.' };
    }
    if (new Set(v.map((s: string) => s.toLowerCase())).size < 4) return { error: 'Odpowiedzi A–D muszą się różnić.' };
    const p = String(d.poprawna || '').toUpperCase();
    if (!/^[ABCD]$/.test(p)) return { error: 'Zaznacz poprawną odpowiedź.' };
    q.warianty = v; q.poprawna = p;
  } else if (typ === 'pf') {
    const p = String(d.poprawna || '').toUpperCase();
    if (p !== 'P' && p !== 'F') return { error: 'Zaznacz, czy zdanie jest prawdziwe, czy fałszywe.' };
    q.poprawna = p;
  } else {
    const x = asNum(d.poprawna);
    if (x === null) return { error: 'Wpisz poprawną odpowiedź jako liczbę.' };
    q.poprawna = String(x);
    const tl = String(d.tolerancja ?? '').trim();
    if (tl !== '') { const t = asNum(tl); if (t === null || t < 0) return { error: 'Tolerancja musi być liczbą nieujemną.' }; q.tolerancja = t; }
  }
  return { q };
}

async function guestOp(sql: Sql, d: O, ip: string, env: Env): Promise<O> {
  const a = await guest(sql, d, ip);
  if (a.error) return { ok: 0, error: a.error };
  const w: O = a.w, g: O = a.g, op = String(d.op || 'ja');
  if (op === 'ja') return await guestView(sql, w, g);
  if (op === 'odpowiedz') {
    if (!open(w, w.termin_odp)) return { ok: 0, error: 'Termin odpowiedzi minął. Jeśli coś się zmieniło, napisz do gospodarza.' };
    const odp = String(d.odp || '');
    if (['tak', 'nie', 'moze'].indexOf(odp) < 0) return { ok: 0, error: 'Wybierz odpowiedź.' };
    const osoby = Math.min(5, Math.max(1, int(d.osoby) || 1));
    const uwaga = clean(d.uwaga, 200);
    const jedzenie = odp === 'nie' || !w.jedzenie_pyt ? '' : clean(d.jedzenie, 120);
    await sql`update qimpreza.goscie set odp = ${odp}, osoby = ${osoby}, uwaga = ${uwaga}, jedzenie = ${jedzenie}, odp_czas = now() where id = ${g.id}`;
    if (odp === 'nie') await sql`delete from qimpreza.przydzialy where gosc = ${g.id}`;   // kto nie przyjdzie, nie przyniesie
    const nowy = { ...g, odp, osoby, uwaga, jedzenie, odp_czas: new Date() };
    if (g.odp !== odp || g.osoby !== osoby || g.uwaga !== uwaga || (g.jedzenie || '') !== jedzenie) await notify(sql, env, w, g, nowy);
    return await guestView(sql, w, nowy);
  }
  if (op === 'wezZadanie' || op === 'oddajZadanie') {
    if (!open(w, null)) return { ok: 0, error: 'Spotkanie już się zaczęło, zapisy na zadania są zamknięte.' };
    const id = int(d.id);
    if (op === 'oddajZadanie') {
      await sql`delete from qimpreza.przydzialy p using qimpreza.zadania z where p.zadanie = z.id and z.wydarzenie = ${w.id} and p.zadanie = ${id} and p.gosc = ${g.id}`;
      return await guestView(sql, w, g);
    }
    if (g.odp === 'nie') return { ok: 0, error: 'Najpierw zmień odpowiedź na „Będę” albo „Może”.' };
    // Limit miejsc sprawdzany w jednej transakcji z blokadą wiersza zadania: dwie osoby naraz nie przekroczą limitu.
    const err = await sql.begin(async (t) => {
      const [z] = await t`select id, limit_osob, gospodarz from qimpreza.zadania where id = ${id} and wydarzenie = ${w.id} for update`;
      if (!z) return 'Nie ma takiego zadania.';
      if (z.gospodarz) return 'To zapewnia gospodarz.';
      const [c] = await t`select count(*)::int as n, bool_or(gosc = ${g.id}) as moje from qimpreza.przydzialy where zadanie = ${id}`;
      if (c.moje) return '';
      if (z.limit_osob > 0 && c.n >= z.limit_osob) return 'Wszystkie miejsca w tym zadaniu są już zajęte.';
      await t`insert into qimpreza.przydzialy (zadanie, gosc) values (${id}, ${g.id})`;
      return '';
    });
    if (err) return { ...(await guestView(sql, w, g)), ok: 0, error: err };
    return await guestView(sql, w, g);
  }
  if (op === 'zapiszKto' || op === 'dodajKto' || op === 'zmienKto' || op === 'usunKto') {
    // „Kto to?”: każda ciekawostka to osobny wpis z imieniem osoby. Dodanie dopisuje na koniec listy, poprawa i usunięcie
    // dotyczą jednego wpisu (po id), więc dwie osoby z tego samego linku nie nadpisują sobie nawzajem.
    if (!w.kto_pyt) return { ok: 0, error: 'Gospodarz nie zbiera ciekawostek.' };
    if (!open(w, w.termin_pytan)) return { ok: 0, error: 'Termin wpisywania ciekawostek minął.' };
    if (g.odp !== 'tak' && g.odp !== 'moze') return { ok: 0, error: 'Najpierw odpowiedz „Będę” albo „Może”.' };
    const lim = limitWpisow(g), wiele = lim > 1;
    // dawny klient wysyłał całą listę (zapiszKto): dopisujemy tylko zdania, których jeszcze nie ma
    const nowe: O[] = op === 'zapiszKto' ? (Array.isArray(d.kto) ? d.kto : []) : op === 'dodajKto' ? [{ imie: d.imie, tekst: d.tekst }] : [];
    const err = await sql.begin(async (t) => {
      const [r] = await t`select kto from qimpreza.goscie where id = ${g.id} for update`;
      const L = ktoIds(r.kto);
      if (op === 'usunKto') {
        const i = L.findIndex((k) => k.id === String(d.id)); if (i < 0) return 'Tej ciekawostki już nie ma. Odśwież stronę.';
        L.splice(i, 1);
      } else if (op === 'zmienKto') {
        const k = L.find((k) => k.id === String(d.id)); if (!k) return 'Tej ciekawostki już nie ma. Odśwież stronę.';
        const tekst = clean(d.tekst, 200), imie = clean(d.imie, 30) || (wiele ? '' : clean(g.imie, 30));
        if (!tekst) return 'Wpisz ciekawostkę.';
        if (!imie) return 'Wpisz imię osoby, której dotyczy ciekawostka.';
        k.tekst = tekst; k.imie = imie;
      } else {
        for (const x of nowe) {
          const tekst = clean(x && x.tekst, 200), imie = clean(x && x.imie, 30) || (wiele && op === 'dodajKto' ? '' : clean(g.imie, 30));
          if (!tekst) { if (op === 'dodajKto') return 'Wpisz ciekawostkę.'; continue; }
          if (!imie) return 'Wpisz imię osoby, której dotyczy ciekawostka.';
          if (L.some((k) => k.tekst.toLowerCase() === tekst.toLowerCase())) continue;
          if (L.length >= lim) return lim === 1 ? 'Ciekawostka jest już zapisana. Możesz ją poprawić.' : 'Z tego zaproszenia zapisano już ' + lim + ' ciekawostki (tyle, ile osób).';
          L.push({ id: newCode(6), imie, tekst });
        }
      }
      await t`update qimpreza.goscie set kto = ${JSON.stringify(L)}::text::jsonb where id = ${g.id}`;
      return '';
    });
    const g2 = (await sql`select * from qimpreza.goscie where id = ${g.id}`)[0];
    if (err) return { ...(await guestView(sql, w, g2)), ok: 0, error: err };
    return await guestView(sql, w, g2);
  }
  if (op === 'zapiszPytanie' || op === 'usunPytanie') {
    // Każde pytanie to osobny wpis; z jednego linku najwyżej limitWpisow(g). Poprawa i usunięcie po id pytania.
    if (!open(w, w.termin_pytan)) return { ok: 0, error: 'Termin dodawania pytań minął.' };
    const id = int(d.id);
    const [cur] = id ? await sql`select id, status from qimpreza.pytania where id = ${id} and autor = ${g.id}` : [];
    if (id && !cur) return { ...(await guestView(sql, w, g)), ok: 0, error: 'Tego pytania już nie ma. Odśwież stronę.' };
    if (cur && cur.status === 'zatwierdzone') return { ok: 0, error: 'Gospodarz zatwierdził już to pytanie, więc nie można go zmienić.' };
    if (op === 'usunPytanie') {
      if (cur) await sql`delete from qimpreza.pytania where id = ${cur.id}`;
      else if (!id) return { ok: 0, error: 'Wskaż pytanie do usunięcia.' };
      return await guestView(sql, w, g);
    }
    const n = normQ(d);
    if (n.error) return { ok: 0, error: n.error };
    const q = n.q!, podpis = clean(d.podpis, 30), lim = limitWpisow(g);
    if (!cur) {
      const err = await sql.begin(async (t) => {
        await t`select id from qimpreza.goscie where id = ${g.id} for update`;   // dwa zapisy z jednego linku naraz nie przekroczą limitu
        const [c] = await t`select count(*)::int as n from qimpreza.pytania where autor = ${g.id}`;
        if (c.n >= lim) return lim === 1 ? 'Masz już jedno pytanie. Możesz je poprawić.' : 'Z tego zaproszenia dodano już ' + lim + ' pytania (tyle, ile osób).';
        await t`insert into qimpreza.pytania (wydarzenie, autor, typ, tresc, warianty, poprawna, tolerancja, ciekawostka, pokaz_autora, podpis, poz)
          values (${w.id}, ${g.id}, ${q.typ}, ${q.tresc}, ${q.warianty}, ${q.poprawna}, ${q.tolerancja}, ${q.ciekawostka}, ${q.pokaz_autora}, ${podpis},
            (select coalesce(max(poz), 0) + 1 from qimpreza.pytania where wydarzenie = ${w.id}))`;
        return '';
      });
      if (err) return { ...(await guestView(sql, w, g)), ok: 0, error: err };
    } else {
      await sql`update qimpreza.pytania set typ = ${q.typ}, tresc = ${q.tresc}, warianty = ${q.warianty}, poprawna = ${q.poprawna}, tolerancja = ${q.tolerancja},
        ciekawostka = ${q.ciekawostka}, pokaz_autora = ${q.pokaz_autora}, podpis = ${podpis}, status = 'nowe', zmiana = now() where id = ${cur.id}`;
    }
    return await guestView(sql, w, g);
  }
  if (op === 'usunMojeDane') {
    await sql`delete from qimpreza.goscie where id = ${g.id}`;
    await log(sql, M, 'gość', 'usunięcie własnych danych', w.kod);
    return { ok: 1, usunieto: 1 };
  }
  return { ok: 0, error: 'unknown op' };
}

// ---------- gospodarz i właściciel ----------
const pinMemo = new Map<string, number>();
async function pinOk(pin: string, h: string): Promise<boolean> {
  const k = h + '|' + pin, t = pinMemo.get(k);
  if (t && t > Date.now()) return true;
  if (!(await checkPin(pin, h))) return false;
  if (pinMemo.size > 200) pinMemo.clear();
  pinMemo.set(k, Date.now() + 5 * 60000);
  return true;
}
// Właściciel (PIN z wspolne.prowadzacy) widzi wszystkie wydarzenia; gospodarz tylko swoje (kod wydarzenia + PIN wydarzenia).
async function hostAuth(sql: Sql, d: O, ip: string): Promise<O> {
  if (await peek(sql, 'qi_pin|' + ip) >= 10 || await peek(sql, 'qi_pin_all') >= 200) return { error: 'Zbyt wiele błędnych PIN-ów. Spróbuj ponownie za 10 minut.' };
  const pin = String(d.pin ?? '').trim();
  const w = d.w ? await evByCode(sql, ckey(d.w)) : null;
  if (pin) {
    const [o] = await sql`select pin_hash from wspolne.prowadzacy where login = '' and rola = 'owner'`;
    if (o && o.pin_hash && await pinOk(pin, o.pin_hash)) {
      if (d.w && !w) return { error: 'Nie ma wydarzenia o tym kodzie.' };
      return { owner: true, w };
    }
    if (w && w.pin_hash && await pinOk(pin, w.pin_hash)) return { owner: false, w };
  }
  await bump(sql, 'qi_pin|' + ip, 600); await bump(sql, 'qi_pin_all', 600);
  return { error: 'pin' };
}

async function panel(sql: Sql, w: O, owner: boolean, env: Env = () => undefined): Promise<O> {
  const gs = await sql`select g.id, g.imie, g.kod, g.odp, g.osoby, g.uwaga, g.jedzenie, g.kto, g.odp_czas,
      coalesce((select array_agg(z.nazwa order by z.poz, z.id) from qimpreza.przydzialy p join qimpreza.zadania z on z.id = p.zadanie where p.gosc = g.id), '{}') as zadania
    from qimpreza.goscie g where g.wydarzenie = ${w.id} order by g.poz, g.id`;
  const zs = await sql`select z.id, z.nazwa, z.opis, z.kategoria, z.limit_osob, z.gospodarz,
      coalesce((select json_agg(json_build_object('id', g.id, 'imie', g.imie) order by p.czas) from qimpreza.przydzialy p join qimpreza.goscie g on g.id = p.gosc where p.zadanie = z.id), '[]') as kto
    from qimpreza.zadania z where z.wydarzenie = ${w.id} order by z.poz, z.id`;
  const qs = await sql`select q.id, q.autor, g.imie as autor_imie, q.typ, q.tresc, q.warianty, q.poprawna, q.tolerancja, q.ciekawostka, q.pokaz_autora, q.podpis,
      q.status, q.uwaga, q.runda, q.zmiana from qimpreza.pytania q join qimpreza.goscie g on g.id = q.autor where q.wydarzenie = ${w.id} order by q.runda, q.poz, q.id`;
  const ev = pub(w);
  return {
    ok: 1, owner, ev: { ...ev, id: Number(w.id), ma_pin: !!w.pin_hash, usun_po: w.usun_po || '', sala: sala(w),
      termin_odp_l: w.odp_l || '', termin_pytan_l: w.pyt_l || '', powiadom: w.powiadom || '', mail: !!env('RESEND_API_KEY'), whatsapp: waList(w).map((x) => ({ tel: x.tel })), podglad: w.podglad || '' },
    goscie: gs.map((g: O) => ({ id: Number(g.id), imie: g.imie, kod: g.kod, odp: g.odp || '', osoby: g.osoby, uwaga: g.uwaga, jedzenie: g.jedzenie || '', kto: g.kto || [], odp_czas: iso(g.odp_czas), zadania: g.zadania })),
    zadania: zs.map((z: O) => ({ id: Number(z.id), nazwa: z.nazwa, opis: z.opis, kategoria: z.kategoria, limit: z.limit_osob, gospodarz: z.gospodarz, kto: z.kto })),
    pytania: qs.map((q: O) => ({ id: Number(q.id), autor: Number(q.autor), autor_imie: q.podpis || q.autor_imie, wpis: q.autor_imie, podpis: q.podpis || '', typ: q.typ, tresc: q.tresc, warianty: q.warianty, poprawna: q.poprawna,
      tolerancja: q.tolerancja, ciekawostka: q.ciekawostka, pokaz_autora: q.pokaz_autora, status: q.status, uwaga: q.uwaga, runda: q.runda, zmiana: iso(q.zmiana) })),
  };
}

// Zestawienie odpowiedzi do CSV (średnik, jak w pozostałych eksportach QUOZ). Komórki tekstowe zaczynające się od =, +, -, @
// dostają apostrof, żeby arkusz nie uznał ich za formułę.
const safeC = (c: unknown) => { const s = String(c ?? ''); return /^[=+\-@]/.test(s) && !/^[-+]?\d+([.,]\d+)?$/.test(s) ? "'" + s : s; };
const csvCell = (c: unknown) => { const s = safeC(c); return /[";\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; };
const ODP: O = { tak: 'będzie', nie: 'nie będzie', moze: 'może', '': 'bez odpowiedzi' };
export function csvOf(P: O): string {
  const rows = [['Gość', 'Odpowiedź', 'Liczba osób', 'Uwaga', 'Jedzenie', 'Kto to?', 'Zadania', 'Pytanie do Quizu', 'Czas odpowiedzi']];
  const st: O = { nowe: 'nowe', zatwierdzone: 'zatwierdzone', do_poprawy: 'do poprawy', odrzucone: 'odrzucone' };
  P.goscie.forEach((g: O) => {
    const q = P.pytania.find((x: O) => x.autor === g.id);
    rows.push([g.imie, ODP[g.odp || ''], g.odp === 'tak' || g.odp === 'moze' ? String(g.osoby) : '', g.uwaga, g.jedzenie || '', (g.kto || []).map((k: O) => k.imie + ': ' + k.tekst).join(' | '), (g.zadania || []).join(', '),
      q ? st[q.status] : '', g.odp_czas ? g.odp_czas.slice(0, 16).replace('T', ' ') + ' UTC' : '']);
  });
  return rows.map((r) => r.map(csvCell).join(';')).join('\r\n');
}
// Pytania zatwierdzone w kolumnach karty Pytania Quizu (A–P, QHEAD w supabase/functions/qquiz/app.ts). Runda trafia do
// kolumny „Podkategoria”, więc w Quizie wystarczy ustawić „Podkategorie do gry: Runda 1”. Autor i ciekawostka idą do
// „Wyjaśnienia po odpowiedzi”, które ekran sali pokazuje po odsłonięciu odpowiedzi.
export const QHEAD = ['Kategoria', 'Pytanie', 'A', 'B', 'C', 'D', 'Poprawna', 'Aktywne', 'Typ (Tekst / Zdjęcie / Muzyka)', 'Źródło', 'Podpis',
  'Rodzaj odpowiedzi (A–D / Prawda/Fałsz / Liczba)', 'Wyjaśnienie po odpowiedzi', 'Wartość poprawna (Liczba)', 'Tolerancja (Liczba)', 'Podkategoria (np. wykład)'];
export function quizRows(P: O, runda: number): string[][] {
  const kat = clean(P.ev.nazwa, 60) || 'Impreza';
  const out: string[][] = [QHEAD];
  P.pytania.filter((q: O) => q.status === 'zatwierdzone' && (!runda || q.runda === runda)).forEach((q: O) => {
    const expl = [q.pokaz_autora ? 'Pytanie od: ' + q.autor_imie + (/[.!?]$/.test(q.autor_imie) ? '' : '.') : '', q.ciekawostka].filter(Boolean).join(' ');
    const r = [kat, q.tresc, '', '', '', '', '', 'TAK', 'Tekst', '', '', '', expl, '', '', 'Runda ' + q.runda];
    if (q.typ === 'abcd') { r[2] = q.warianty[0]; r[3] = q.warianty[1]; r[4] = q.warianty[2]; r[5] = q.warianty[3]; r[6] = q.poprawna; r[11] = 'A–D'; }
    else if (q.typ === 'pf') { r[2] = 'Prawda'; r[3] = 'Fałsz'; r[6] = q.poprawna === 'P' ? 'A' : 'B'; r[11] = 'Prawda/Fałsz'; }
    else { r[11] = 'Liczba'; r[13] = String(q.poprawna); r[14] = q.tolerancja === null || q.tolerancja === undefined ? '' : String(q.tolerancja); }
    out.push(r);
  });
  return out;
}

// Logo: data URL z panelu. SVG bez skryptów; serwowane z nagłówkiem CSP, który i tak blokuje skrypty przy otwarciu wprost.
function parseLogo(s: unknown): { typ?: string; dane?: Uint8Array; error?: string } {
  const m = /^data:(image\/(?:png|jpeg|webp|svg\+xml));base64,([A-Za-z0-9+/=\s]+)$/.exec(String(s ?? ''));
  if (!m) return { error: 'Logo musi być plikiem SVG, PNG, JPEG albo WebP.' };
  let b: Uint8Array;
  try { b = Uint8Array.from(atob(m[2].replace(/\s+/g, '')), (c) => c.charCodeAt(0)); } catch { return { error: 'Nie udało się odczytać pliku logo.' }; }
  if (b.length > MAXLOGO) return { error: 'Logo może mieć najwyżej 200 KB.' };
  if (m[1] === 'image/svg+xml') {
    const t = new TextDecoder().decode(b);
    if (!/<svg[\s>]/i.test(t)) return { error: 'To nie jest poprawny plik SVG.' };
    if (/<script|\son\w+\s*=|javascript:|<foreignObject/i.test(t)) return { error: 'Plik SVG zawiera skrypty albo zdarzenia. Zapisz go bez nich.' };
  }
  return { typ: m[1], dane: b };
}

async function hostOp(sql: Sql, d: O, ip: string, env: Env): Promise<O> {
  const a = await hostAuth(sql, d, ip);
  if (a.error) return { ok: 0, error: a.error };
  await cleanup(sql);
  const owner: boolean = a.owner, op = String(d.op || ''), kto = owner ? 'właściciel' : 'gospodarz';
  if (op === 'wydarzenia') {   // lista wydarzeń (właściciel: wszystkie; gospodarz: tylko swoje)
    const rows = await sql`select w.kod, w.nazwa, to_char(w.termin at time zone w.strefa, 'YYYY-MM-DD"T"HH24:MI') as termin_l, w.usun_po::text as usun_po,
        (select count(*)::int from qimpreza.goscie g where g.wydarzenie = w.id) as goscie,
        (select coalesce(sum(osoby), 0)::int from qimpreza.goscie g where g.wydarzenie = w.id and g.odp = 'tak') as tak
      from qimpreza.wydarzenia w where ${owner} or w.id = ${a.w ? a.w.id : -1} order by w.termin desc nulls last, w.id desc`;
    return { ok: 1, owner, wydarzenia: rows };
  }
  let w: O | null = a.w;
  if (op === 'zapiszWydarzenie') {
    if (!w && !owner) return { ok: 0, error: 'Nowe wydarzenie zakłada właściciel QUOZ.' };
    const e = d.ev || {};
    const strefa = zoneOk(String(e.strefa || '')) ? String(e.strefa) : (w ? w.strefa : 'Europe/Warsaw');
    const nazwa = clean(e.nazwa, 120);
    if (!nazwa) return { ok: 0, error: 'Podaj nazwę wydarzenia.' };
    const termin = localDT(e.termin), koniec = localDT(e.koniec), todp = localDT(e.termin_odp), tpyt = localDT(e.termin_pytan);
    if (!termin) return { ok: 0, error: 'Podaj datę i godzinę rozpoczęcia.' };
    if (e.koniec && !koniec) return { ok: 0, error: 'Godzina zakończenia w formacie RRRR-MM-DD GG:MM.' };
    const motyw = SKORKI.indexOf(String(e.motyw || '')) >= 0 ? String(e.motyw || '') : '';
    let usun = dateOr(e.usun_po);
    if (usun) {
      const max = new Date(Date.now() + 400 * 864e5).toISOString().slice(0, 10);
      if (usun > max) return { ok: 0, error: 'Datę usunięcia danych można ustawić najwyżej na 400 dni naprzód.' };
    }
    let pinH: string | null | undefined;
    if (e.pin !== undefined && String(e.pin).trim() !== '') {
      const p = String(e.pin).trim();
      if (!/^\d{8,20}$/.test(p)) return { ok: 0, error: 'PIN gospodarza: od 8 do 20 cyfr.' };
      pinH = await hashPin(p);
    }
    const podp = (Array.isArray(e.jedzenie_podp) ? e.jedzenie_podp : String(e.jedzenie_podp || '').split('\n')).map((x: unknown) => clean(x, 60)).filter(Boolean).slice(0, 30);
    const pow = adresy(e.powiadom);
    if (pow.length > 3) return { ok: 0, error: 'Powiadomienia: najwyżej 3 adresy e-mail.' };
    if (pow.some((a) => !mailOk(a))) return { ok: 0, error: 'Sprawdź adres e-mail do powiadomień.' };
    const jpyt = !!e.jedzenie_pyt, powS = pow.join(', '), ktoP = e.kto_pyt === undefined ? null : !!e.kto_pyt;
    // WhatsApp: [{ tel, klucz }]; puste pole klucza przy znanym numerze zostawia zapisany klucz
    let waJ: string | null = null;
    if (e.whatsapp !== undefined) {
      const stare = w ? waList(w) : [], nowe: O[] = [];
      for (const x of (Array.isArray(e.whatsapp) ? e.whatsapp : []).slice(0, 5)) {
        const tel = normTel(x && x.tel); if (!tel) continue;
        if (!telOk(tel)) return { ok: 0, error: 'WhatsApp: numer z kierunkowym kraju, np. +48 600 100 200.' };
        const kl = String(x.klucz ?? '').trim(), dawny = stare.find((y) => y.tel === tel);
        if (kl && !/^[A-Za-z0-9]{3,40}$/.test(kl)) return { ok: 0, error: 'WhatsApp: klucz CallMeBot to same cyfry i litery.' };
        if (!kl && !dawny) return { ok: 0, error: 'WhatsApp: podaj klucz CallMeBot dla numeru ' + tel + '.' };
        if (!nowe.some((y) => y.tel === tel)) nowe.push({ tel, klucz: kl || dawny!.klucz });
      }
      if (nowe.length > 3) return { ok: 0, error: 'WhatsApp: najwyżej 3 numery.' };
      waJ = JSON.stringify(nowe);
    }
    const f = { nazwa, strefa, miejsce: clean(e.miejsce, 200), opis: text(e.opis, 2000), program: text(e.program, 2000), dress: clean(e.dress, 200), motyw };
    if (!w) {
      let kod = '';
      for (let i = 0; i < 20 && !kod; i++) { const k = newCode(8); const [x] = await sql`select 1 from qimpreza.wydarzenia where kod = ${k}`; if (!x) kod = k; }
      const [r] = await sql`insert into qimpreza.wydarzenia (kod, nazwa, strefa, termin, koniec, miejsce, opis, program, dress_code, motyw, termin_odp, termin_pytan, pin_hash, usun_po)
        values (${kod}, ${f.nazwa}, ${strefa}, ${termin}::timestamp at time zone ${strefa}, ${koniec}::timestamp at time zone ${strefa}, ${f.miejsce}, ${f.opis}, ${f.program}, ${f.dress}, ${f.motyw},
          ${todp}::timestamp at time zone ${strefa}, ${tpyt}::timestamp at time zone ${strefa}, ${pinH ?? null},
          coalesce(${usun}::date, (${termin}::timestamp)::date + ${DEF_DNI}::int)) returning id`;
      await sql`update qimpreza.wydarzenia set jedzenie_pyt = ${jpyt}, jedzenie_podp = ${podp}, powiadom = ${powS}, whatsapp = coalesce(${waJ}::text::jsonb, whatsapp), kto_pyt = coalesce(${ktoP}::boolean, kto_pyt) where id = ${r.id}`;
      await log(sql, M, kto, 'nowe wydarzenie', kod);
      w = await evById(sql, Number(r.id));
    } else {
      await sql`update qimpreza.wydarzenia set nazwa = ${f.nazwa}, strefa = ${strefa}, termin = ${termin}::timestamp at time zone ${strefa},
          koniec = ${koniec}::timestamp at time zone ${strefa}, miejsce = ${f.miejsce}, opis = ${f.opis}, program = ${f.program}, dress_code = ${f.dress}, motyw = ${f.motyw},
          termin_odp = ${todp}::timestamp at time zone ${strefa}, termin_pytan = ${tpyt}::timestamp at time zone ${strefa},
          pin_hash = coalesce(${pinH ?? null}, pin_hash), jedzenie_pyt = ${jpyt}, jedzenie_podp = ${podp}, powiadom = ${powS}, whatsapp = coalesce(${waJ}::text::jsonb, whatsapp), kto_pyt = coalesce(${ktoP}::boolean, kto_pyt), usun_po = coalesce(${usun}::date, (${termin}::timestamp)::date + ${DEF_DNI}::int), zmiana = now()
        where id = ${w.id}`;
      if (pinH) await log(sql, M, kto, 'zmiana PIN-u gospodarza', w.kod);
      w = await evById(sql, Number(w.id));
    }
    return await panel(sql, w!, owner, env);
  }
  if (!w) return { ok: 0, error: 'Wybierz wydarzenie.' };
  const wid = Number(w.id);
  const again = async () => await panel(sql, (await evById(sql, wid))!, owner, env);
  switch (op) {
    case 'zestawienie': return await panel(sql, w, owner, env);
    case 'zapiszLogo': {
      if (!d.dane) { await sql`delete from qimpreza.loga where wydarzenie = ${wid}`; return await again(); }
      const l = parseLogo(d.dane);
      if (l.error) return { ok: 0, error: l.error };
      await sql`insert into qimpreza.loga (wydarzenie, typ, dane) values (${wid}, ${l.typ!}, ${l.dane!})
        on conflict (wydarzenie) do update set typ = excluded.typ, dane = excluded.dane, zmiana = now()`;
      return await again();
    }
    case 'dodajGoscia': {
      const names = (Array.isArray(d.imiona) ? d.imiona : [d.imie]).map((s: unknown) => clean(s, 40)).filter(Boolean);
      if (!names.length) return { ok: 0, error: 'Wpisz imię z inicjałem albo pseudonim.' };
      const [c] = await sql`select count(*)::int as n, coalesce(max(poz), 0) as p from qimpreza.goscie where wydarzenie = ${wid}`;
      if (c.n + names.length > MAXGOSCI) return { ok: 0, error: `Wydarzenie może mieć najwyżej ${MAXGOSCI} gości.` };
      let p = Number(c.p);
      for (const n of names) await sql`insert into qimpreza.goscie (wydarzenie, imie, kod, poz) values (${wid}, ${n}, ${newCode(12)}, ${++p})`;
      return await again();
    }
    case 'edytujGoscia': {
      const [g] = await sql`select id, imie, odp, osoby, uwaga, jedzenie from qimpreza.goscie where id = ${int(d.id)} and wydarzenie = ${wid}`;
      if (!g) return { ok: 0, error: 'Nie ma takiego gościa.' };
      const imie = d.imie !== undefined ? clean(d.imie, 40) : g.imie;
      if (!imie) return { ok: 0, error: 'Wpisz imię z inicjałem albo pseudonim.' };
      const odp = d.odp !== undefined ? (['tak', 'nie', 'moze'].indexOf(String(d.odp)) >= 0 ? String(d.odp) : null) : g.odp;
      const osoby = d.osoby !== undefined ? Math.min(5, Math.max(1, int(d.osoby) || 1)) : g.osoby;
      const uwaga = d.uwaga !== undefined ? clean(d.uwaga, 200) : g.uwaga;
      const jedz = d.jedzenie !== undefined ? clean(d.jedzenie, 120) : g.jedzenie;
      const odpZm = odp !== g.odp || osoby !== g.osoby;
      await sql`update qimpreza.goscie set imie = ${imie}, odp = ${odp}, osoby = ${osoby}, uwaga = ${uwaga}, jedzenie = ${jedz},
        odp_czas = case when ${odpZm} then now() else odp_czas end, kod = case when ${!!d.nowyKod} then ${newCode(12)} else kod end where id = ${g.id}`;
      return await again();
    }
    case 'usunGoscia': {
      const r = await sql`delete from qimpreza.goscie where id = ${int(d.id)} and wydarzenie = ${wid} returning id`;
      if (r.length) await log(sql, M, kto, 'usunięcie gościa', w.kod);
      return await again();
    }
    case 'zapiszZadanie': {
      const nazwa = clean(d.nazwa, 120);
      if (!nazwa) return { ok: 0, error: 'Podaj nazwę zadania.' };
      const kat = d.kategoria === 'jedzenie' ? 'jedzenie' : 'inne', lim = Math.min(50, Math.max(0, int(d.limit))), gosp = !!d.gospodarz, opis = clean(d.opis, 300);
      if (d.id) {
        const r = await sql`update qimpreza.zadania set nazwa = ${nazwa}, opis = ${opis}, kategoria = ${kat}, limit_osob = ${lim}, gospodarz = ${gosp}
          where id = ${int(d.id)} and wydarzenie = ${wid} returning id`;
        if (!r.length) return { ok: 0, error: 'Nie ma takiego zadania.' };
      } else {
        const [c] = await sql`select count(*)::int as n, coalesce(max(poz), 0) as p from qimpreza.zadania where wydarzenie = ${wid}`;
        if (c.n >= MAXZADAN) return { ok: 0, error: `Wydarzenie może mieć najwyżej ${MAXZADAN} zadań.` };
        await sql`insert into qimpreza.zadania (wydarzenie, nazwa, opis, kategoria, limit_osob, gospodarz, poz) values (${wid}, ${nazwa}, ${opis}, ${kat}, ${lim}, ${gosp}, ${Number(c.p) + 1})`;
      }
      return await again();
    }
    case 'usunZadanie': await sql`delete from qimpreza.zadania where id = ${int(d.id)} and wydarzenie = ${wid}`; return await again();
    case 'usunPrzydzial':
      await sql`delete from qimpreza.przydzialy p using qimpreza.zadania z where p.zadanie = z.id and z.wydarzenie = ${wid} and p.zadanie = ${int(d.zadanie)} and p.gosc = ${int(d.gosc)}`;
      return await again();
    case 'kolejnosc': {   // nowa kolejność zadań albo pytań (lista identyfikatorów)
      const ids = (Array.isArray(d.ids) ? d.ids : []).map(int).slice(0, 400);
      const tab = d.co === 'pytania' ? 'pytania' : 'zadania';
      for (let i = 0; i < ids.length; i++) await sql`update ${sql('qimpreza.' + tab)} set poz = ${i + 1} where id = ${ids[i]} and wydarzenie = ${wid}`;
      return await again();
    }
    case 'moderujPytanie': {
      const [q] = await sql`select id from qimpreza.pytania where id = ${int(d.id)} and wydarzenie = ${wid}`;
      if (!q) return { ok: 0, error: 'Nie ma takiego pytania.' };
      if (d.tresc !== undefined) {   // poprawa treści przez gospodarza
        const n = normQ(d);
        if (n.error) return { ok: 0, error: n.error };
        const x = n.q!;
        await sql`update qimpreza.pytania set typ = ${x.typ}, tresc = ${x.tresc}, warianty = ${x.warianty}, poprawna = ${x.poprawna}, tolerancja = ${x.tolerancja},
          ciekawostka = ${x.ciekawostka}, pokaz_autora = ${x.pokaz_autora}, zmiana = now() where id = ${q.id}`;
      }
      if (d.status !== undefined) {
        if (STATUSY.indexOf(String(d.status)) < 0) return { ok: 0, error: 'Nieznany status.' };
        await sql`update qimpreza.pytania set status = ${String(d.status)}, zmiana = now() where id = ${q.id}`;
      }
      if (d.uwaga !== undefined) await sql`update qimpreza.pytania set uwaga = ${clean(d.uwaga, 300)}, zmiana = now() where id = ${q.id}`;
      if (d.runda !== undefined) await sql`update qimpreza.pytania set runda = ${int(d.runda) === 2 ? 2 : 1} where id = ${q.id}`;
      return await again();
    }
    case 'podglad': {   // link podglądu dla współgospodarza: nowy kod (dawny przestaje działać) albo wyłączenie
      const k = d.wlacz ? newCode(16) : null;
      await sql`update qimpreza.wydarzenia set podglad = ${k}, zmiana = now() where id = ${wid}`;
      await log(sql, M, kto, k ? 'nowy link podglądu' : 'wyłączenie linku podglądu', w.kod);
      return await again();
    }
    case 'eksportCsv': {
      const P = await panel(sql, w, owner, env);
      await log(sql, M, kto, 'eksport odpowiedzi', w.kod);
      return { ok: 1, csv: csvOf(P), nazwa: w.nazwa };
    }
    case 'eksportKto': {
      const r = ktoRows(await panel(sql, w, owner, env));
      if (r.error) return { ok: 0, error: r.error };
      await log(sql, M, kto, 'eksport rundy Kto to', w.kod);
      return { ok: 1, rows: r.rows, nazwa: w.nazwa };
    }
    case 'eksportQuiz': {
      const P = await panel(sql, w, owner, env);
      return { ok: 1, rows: quizRows(P, int(d.runda)), nazwa: w.nazwa };
    }
    case 'trybSali': {
      const s = { ...(w.sala || {}) };
      if (d.tryb !== undefined) s.tryb = d.tryb === 'odliczanie' ? 'odliczanie' : 'powitanie';
      if (d.cel !== undefined) {
        const c = localDT(d.cel);
        if (d.cel && !c) return { ok: 0, error: 'Moment odliczania w formacie RRRR-MM-DD GG:MM.' };
        if (c) {
          const [r] = await sql`select (${c}::timestamp at time zone ${w.strefa}) as t`;
          s.cel = iso(r.t); s.cel_l = c.replace(' ', 'T');
        } else { delete s.cel; delete s.cel_l; }
      }
      if (d.zyczenia !== undefined) s.zyczenia = clean(d.zyczenia, 120);
      await sql`update qimpreza.wydarzenia set sala = ${sql.json(s)}, zmiana = now() where id = ${wid}`;
      return await again();
    }
    case 'ogloszenie': {
      const t = text(d.tresc, 500);
      await sql`update qimpreza.wydarzenia set ogloszenie = ${t}, ogloszenie_od = case when ${t} = '' then null else now() end, zmiana = now() where id = ${wid}`;
      return await again();
    }
    case 'usunWydarzenie': {
      if (ckey(d.potwierdz) !== w.kod) return { ok: 0, error: 'Przepisz kod wydarzenia, aby potwierdzić usunięcie.' };
      await sql`delete from qimpreza.wydarzenia where id = ${wid}`;
      await log(sql, M, kto, 'usunięcie wydarzenia', w.kod);
      return { ok: 1, usunieto: 1 };
    }
  }
  return { ok: 0, error: 'unknown op' };
}

// ---------- wejście ----------
// Podgląd współgospodarza (kod wydarzenia + kod podglądu): goście, odpowiedzi, jedzenie i zadania, tylko do odczytu.
// Bez osobistych kodów gości, pytań do Quizu, ciekawostek „Kto to?”, PIN-u i ustawień powiadomień.
export async function podglad(sql: Sql, d: O, ip: string): Promise<O> {
  if (await peek(sql, 'qi_blad|' + ip) >= 30) return { ok: 0, error: 'Zbyt wiele nieudanych prób. Spróbuj ponownie za 10 minut.' };
  await cleanup(sql);
  const w = await evByCode(sql, ckey(d.w)), k = ckey(d.k);
  if (!w || !w.podglad || k.length < 12 || !safeEq(w.podglad, k)) { await bump(sql, 'qi_blad|' + ip, 600); return { ok: 0, error: 'Ten link podglądu nie działa. Poproś gospodarza o nowy.' }; }
  const P = await panel(sql, w, false);
  return {
    ok: 1, ev: pub(w), teraz: new Date().toISOString(),
    goscie: P.goscie.map((g: O) => ({ imie: g.imie, odp: g.odp, osoby: g.osoby, uwaga: g.uwaga, jedzenie: g.jedzenie, zadania: g.zadania, odp_czas: g.odp_czas })),
    zadania: P.zadania.map((z: O) => ({ nazwa: z.nazwa, opis: z.opis, kategoria: z.kategoria, limit: z.limit, gospodarz: z.gospodarz, kto: (z.kto || []).map((x: O) => x.imie) })),
  };
}

export async function handle(req: Request, sql: Sql, env: Env): Promise<Response> {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST', 'Access-Control-Allow-Headers': 'content-type' } });
  const ip = ipOf(req);
  try {
    if (req.method === 'GET') {
      const p = new URL(req.url).searchParams, a = p.get('action');
      if (a === 'config') return json({ ok: 1, title: 'Q Impreza' });
      if (a === 'wydarzenie' || a === 'sala' || a === 'logo') {
        await cleanup(sql);
        if (await peek(sql, 'qi_blad|' + ip) >= 30) return json({ ok: 0, error: 'Zbyt wiele nieudanych prób. Spróbuj ponownie za 10 minut.' });
        const w = await evByCode(sql, ckey(p.get('w')));
        if (!w) { await bump(sql, 'qi_blad|' + ip, 600); return a === 'logo' ? new Response(null, { status: 404 }) : json({ ok: 0, error: 'Nie znaleziono wydarzenia. Sprawdź link.' }); }
        if (a === 'wydarzenie') return json({ ok: 1, ev: pub(w) });
        if (a === 'sala') return json({ ok: 1, sala: sala(w), teraz: new Date().toISOString() });   // czas serwera: ekran poprawia zegar urządzenia
        const [l] = await sql`select typ, dane from qimpreza.loga where wydarzenie = ${w.id}`;
        if (!l) return new Response(null, { status: 404 });
        return new Response(l.dane, { headers: { 'Access-Control-Allow-Origin': '*', 'Content-Type': l.typ, 'Cache-Control': 'public, max-age=300',
          'Content-Security-Policy': "default-src 'none'; style-src 'unsafe-inline'; img-src data:; sandbox", 'X-Content-Type-Options': 'nosniff' } });
      }
      return json({ ok: 0, error: 'unknown action' });
    }
    const body = await req.text();
    if (body.length > 400000) return json({ ok: 0, error: 'Żądanie jest zbyt duże.' });
    let d: O; try { d = JSON.parse(body); } catch { return json({ ok: 0, error: 'json' }); }
    if (!d || typeof d !== 'object') return json({ ok: 0, error: 'json' });
    const big = d.type === 'admin' && d.op === 'zapiszLogo';   // logo do 200 KB (w base64 około 270 KB)
    const g = await gate(sql, req, big ? '' : body, M); if (g) return json(g);
    if (d.type === 'admin') return json(await hostOp(sql, d, ip, env));
    if (d.type === 'gosc') return json(await guestOp(sql, d, ip, env));
    if (d.type === 'podglad') return json(await podglad(sql, d, ip));
    return json({ ok: 0, error: 'unknown type' });
  } catch (err) {
    console.error(err);
    return json({ ok: 0, error: 'Błąd serwera. Spróbuj ponownie za chwilę.' });
  }
}
