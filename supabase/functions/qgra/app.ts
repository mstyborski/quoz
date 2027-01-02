// Gra dla bliskich (nowy/gra/): krótki quiz, który zakłada i prowadzi sam zapraszający, bez konta i bez PIN-u.
// Kontrakt jak w pozostałych modułach (docs/ARCHITEKTURA.md): POST z JSON jako text/plain, odpowiedź { ok: 1, … } albo { ok: 0, error }.
//   type 'nowa'   { imie, styl, z? }             → { kod, klucz, ja }          założenie gry
//   type 'wejdz'  { kod, imie }                  → { klucz, ja }               dołączenie gracza
//   type 'stan'   { kod, ja?, klucz? }           → stan gry; poprawna odpowiedź dopiero po zakończeniu pytania
//   type 'odp'    { kod, ja, klucz, czesc, nr, o }                            odpowiedź gracza
//   type 'prow'   { kod, ja, klucz, op, … }      op: start, dalej, koncz, karty, jeszcze, zamknij, styl, usun
//   type 'krok'   { k, z? }                                                  pomiar źródeł wejść: jedynka do dziennej sumy (quoz-zrodla.js)
//   type 'admin'  { pin, op, … }                 op: zrodla { dni }, ustaw { limit, od, do }   zestawienie i ochrona bazy, PIN właściciela
// Prowadzący to gracz z losowym kluczem znanym tylko jego telefonowi; baza zna skrót. Czas i punkty liczy serwer.
import { bump, clean, gate, ipOf, json, kodLimit, kodZly, probaPin, type Sql, ZA_DUZO } from '../_shared/wspolne.ts';

const M = 'qgra';
// deno-lint-ignore no-explicit-any
type O = Record<string, any>;
// Zestawy dostępne w grze: nazwa to kategoria pytań w panelu Quizu właściciela.
export const ZEST: Record<string, string> = { dziadkowie: 'Dziadkowie kontra wnuki' };
export const ILE = 15, ILE_DALEJ = 10, MAX_GRACZY = 20;
const ODL = 5, CZYT = 5, CZAS = 20, ZAPAS = 1.2;   // sekundy: odliczanie przed pierwszym pytaniem, czytanie, odpowiadanie, zapas na łącze
const OBECNY = 20;                                 // po tylu sekundach bez znaku z telefonu gra nie czeka na odpowiedź
const ZLY_KOD = 'Nie ma gry z takim kodem. Sprawdź link albo poproś o nowy.';

const ALF = 'ABCDEFGHJKLMNPRSTUWXYZ23456789';
function losowy(n: number) {
  const r: string[] = [], b = new Uint8Array(n * 2);
  while (r.length < n) { crypto.getRandomValues(b); for (const x of b) if (x < 240 && r.length < n) r.push(ALF[x % 30]); }
  return r.join('');
}
async function skrot(s: string) {
  return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))).map((b) => ('0' + b.toString(16)).slice(-2)).join('');
}
function tasuj<T>(a: T[]): T[] {
  const l = a.slice(), b = new Uint32Array(1);
  for (let i = l.length - 1; i > 0; i--) { crypto.getRandomValues(b); const j = b[0] % (i + 1); [l[i], l[j]] = [l[j], l[i]]; }
  return l;
}
const imieOk = (v: unknown) => clean(String(v ?? '').replace(/[\p{C}<>]/gu, ''), 14);

// Punkty: od 1000 do 500, równo z upływem czasu.
export function punkty(ok: boolean, ms: number) { return ok ? Math.max(500, Math.round(1000 - 25 * ms / 1000)) : 0; }

// Pytania z kategorii: tylko włączone pytania tekstowe z czterema odpowiedziami. Podkategorie (świat dziadków, świat wnuków, wspólne)
// idą na przemian, a odpowiedzi są w kolejności z panelu.
async function wybierz(sql: Sql, zestaw: string, uzyte: number[], ile: number): Promise<O[]> {
  const r = await sql`select id, v from qquiz.pytania where prow = '' and v->>0 = ${ZEST[zestaw]} order by poz, id`;
  const q = r.map((x) => {
    const v = (x.v as unknown[]).map((c) => String(c ?? '').trim()), d = 'ABCD'.indexOf((v[6] || '').toUpperCase().charAt(0) || '?');
    return { id: Number(x.id), t: v[1], o: [v[2], v[3], v[4], v[5]], d, w: v[12] || '', k: v[15] || '', on: (v[7] || 'TAK').toUpperCase() !== 'NIE', typ: v[8] || 'Tekst', rodz: v[11] || 'A–D' };
  }).filter((p) => p.on && p.t && p.d >= 0 && p.o.every(Boolean) && /^tekst$/i.test(p.typ) && /^a/i.test(p.rodz) && !uzyte.includes(p.id));
  const g = new Map<string, O[]>();
  for (const p of tasuj(q)) g.set(p.k, [...(g.get(p.k) || []), p]);
  const grupy = tasuj([...g.values()]), w: O[] = [];
  while (w.length < ile && grupy.some((x) => x.length)) for (const x of grupy) { const p = x.shift(); if (p && w.length < ile) w.push({ id: p.id, t: p.t, o: p.o, d: p.d, w: p.w }); }
  return w;
}

// Gry starsze niż doba są od razu niedostępne (gra()), a z bazy znikają razem z imionami przy najbliższej okazji:
// przy zakładaniu kolejnej gry i co jakiś czas przy odczycie stanu dowolnej gry.
async function cleanup(sql: Sql) { await sql`delete from qgra.gry where powstala < now() - interval '24 hours'`; }

async function gra(sql: Sql, kod: string, ip: string): Promise<O | string> {
  if (!/^[A-Z2-9]{6}$/.test(kod)) return ZLY_KOD;
  const [g] = await sql`select *, (extract(epoch from now()) * 1000)::float8 as teraz, (extract(epoch from od) * 1000)::float8 as od_ms, (extract(epoch from do_) * 1000)::float8 as do_ms
    from qgra.gry where kod = ${kod} and powstala > now() - interval '24 hours'`;
  if (g) return g;
  if (await kodLimit(sql, 'qgra_kod', ip)) return 'Zbyt wiele błędnych kodów. Spróbuj ponownie za 10 minut.';
  await kodZly(sql, 'qgra_kod', ip);
  return ZLY_KOD;
}
async function gracz(sql: Sql, g: O, d: O): Promise<O | null> {
  const id = Number(d.ja); if (!Number.isSafeInteger(id) || id <= 0 || typeof d.klucz !== 'string' || d.klucz.length > 60) return null;
  const [p] = await sql`select id, imie, gosp, byl < now() - interval '5 seconds' as dawno from qgra.gracze where id = ${id} and gra = ${g.id} and klucz = ${await skrot(d.klucz)}`;
  return p ? { ...p, id: Number(p.id) } : null;
}

// Koniec pytania: minął czas albo odpowiedzieli wszyscy, których telefony są w grze.
async function domknij(sql: Sql, g: O): Promise<boolean> {
  const r = await sql`update qgra.gry g set faza = 'odp' where id = ${g.id} and faza = 'pyt' and czesc = ${g.czesc} and nr = ${g.nr} and (
      now() > do_ + make_interval(secs => ${ZAPAS})
      or (now() > od and exists (select 1 from qgra.odp o where o.gra = g.id and o.czesc = g.czesc and o.nr = g.nr)
        and not exists (select 1 from qgra.gracze p where p.gra = g.id and p.byl > now() - make_interval(secs => ${OBECNY})
          and not exists (select 1 from qgra.odp o where o.gra = g.id and o.czesc = g.czesc and o.nr = g.nr and o.gracz = p.id)))
    ) returning id`;
  return r.length > 0;
}

// ---------- karty po grze ----------
// Każdy gracz dostaje tytuł, do którego ma najlepsze prawo; fakt na karcie zawsze wynika z jego odpowiedzi.
const odm = (n: number, a: string, b: string, c: string) => n === 1 ? a : n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 12 || n % 100 > 14) ? b : c;
export function karty(gracze: { id: number }[], odp: { nr: number; gracz: number; ok: boolean; ms: number }[], ile: number): Record<number, O> {
  const n = gracze.length, traf = new Map<number, number>();
  for (let i = 1; i <= ile; i++) traf.set(i, odp.filter((o) => o.nr === i && o.ok).length);
  const S = gracze.map((p) => {
    const m = odp.filter((o) => o.gracz === p.id), dob = m.filter((o) => o.ok), pol = Math.ceil(ile / 2);
    const naj = dob.length ? Math.min(...dob.map((o) => o.ms)) : Infinity, kon = dob.filter((o) => o.ms >= 15000), a = dob.filter((o) => o.nr <= pol).length, b = dob.length - a;
    const trud = dob.slice().sort((x, y) => traf.get(x.nr)! - traf.get(y.nr)! || x.nr - y.nr)[0];
    return { id: p.id, m, dob, naj, kon, a, b, pol, trud, tt: trud ? traf.get(trud.nr)! : 99 };
  });
  const sek = (ms: number) => { const s = Math.max(0.1, Math.round(ms / 100) / 10); return String(s).replace('.', ',') + (Number.isInteger(s) ? ' ' + odm(s, 'sekundzie', 'sekundach', 'sekundach') : ' sekundy'); };
  const tr = (k: number) => `${k} ${odm(k, 'trafna odpowiedź', 'trafne odpowiedzi', 'trafnych odpowiedzi')}`;
  // siła prawa do tytułu (0 = brak prawa) i fakt
  const T: [string, (s: typeof S[0]) => number, (s: typeof S[0]) => string][] = [
    ['lis', (s) => s.tt === 1 && n > 1 ? 3 + s.dob.filter((o) => traf.get(o.nr) === 1).length / 100 : n > 3 && s.tt < n / 2 ? 1 + 1 / s.tt : 0,
      (s) => s.tt === 1 ? 'Jedyna dobra odpowiedź na jedno z pytań.' : `Dobra odpowiedź na pytanie, które znały tylko ${s.tt} ${odm(s.tt, 'osoba', 'osoby', 'osób')}.`],
    ['jerzyk', (s) => s.naj < 6000 ? 2.5 - s.naj / 6000 : 0, (s) => `Dobra odpowiedź już po ${sek(s.naj)}.`],
    ['kot', (s) => s.kon.length ? 1.6 + s.kon.length / 10 : 0, (s) => s.kon.length > 1 ? `${tr(s.kon.length)} w ostatnich pięciu sekundach.` : 'Trafna odpowiedź w ostatnich pięciu sekundach.'],
    ['sowa', (s) => s.dob.length >= ile * .6 ? 1 + 2 * s.dob.length / ile : 0, (s) => `${tr(s.dob.length)} na ${ile} ${odm(ile, 'pytanie', 'pytania', 'pytań')}.`],
    ['wieloryb', (s) => s.b > s.a && s.b >= 2 ? 1 + (s.b - s.a) / 5 : 0, (s) => `W drugiej połowie gry ${tr(s.b)}, w pierwszej ${s.a || 'żadnej'}.`],
    ['paw', (s) => .5 + s.m.length / ile / 2, (s) => s.m.length === ile ? 'Odpowiedź na każde pytanie.' : s.m.length ? `${s.m.length} ${odm(s.m.length, 'odpowiedź', 'odpowiedzi', 'odpowiedzi')} w jednej grze.` : 'Obecność, bez której nie byłoby tej gry.'],
  ];
  const w: Record<number, O> = {}, wolni = new Set(S), uz = new Map<string, number>();
  while (wolni.size) {   // najsilniejsze prawo najpierw; tytuł wraca dopiero wtedy, gdy nowe się skończyły
    let n_: [number, typeof S[0], typeof T[0]] | null = null;
    for (const s of wolni) for (const t of T) { const p = t[1](s); if (!p) continue; const q = p - 10 * (uz.get(t[0]) || 0); if (!n_ || q > n_[0]) n_ = [q, s, t]; }
    const [, s, t] = n_!; wolni.delete(s); uz.set(t[0], (uz.get(t[0]) || 0) + 1);
    const sr = s.dob.length ? s.dob.reduce((a, o) => a + o.ms, 0) / s.dob.length : 20000, d2 = ile - s.pol;
    w[s.id] = { id: t[0], fakt: t[2](s), l: [Math.round(99 * Math.max(0, 1 - sr / 20000)), Math.round(99 * s.dob.length / ile), Math.round(99 * (d2 ? s.b / d2 : 0))] };
  }
  return w;
}

// ---------- źródła wejść ----------
// Etapy z przeglądarki: otwarcie strony głównej, wybór gry, otwarcie strony quizu. Pozostałe liczy serwer z przebiegu gry.
const KROKI = ['strona', 'wybor', 'quiz'], MAX_ZRODEL = 200;
async function zrodloOk(sql: Sql, v: unknown): Promise<string> {
  const z = String(v ?? '').toLowerCase(); if (!/^[a-z0-9][a-z0-9-]{1,29}$/.test(z)) return 'inne';
  // dopisek może wymyślić każdy, więc liczba różnych nazw jest ograniczona; nadmiar trafia do „inne”
  const [r] = await sql`select exists (select 1 from qgra.wejscia where zrodlo = ${z}) as jest, (select count(distinct zrodlo) from qgra.wejscia)::int as n`;
  return r.jest || r.n < MAX_ZRODEL ? z : 'inne';
}
async function licz(sql: Sql, zrodlo: string, krok: string) {
  await sql`insert into qgra.wejscia as w (dzien, zrodlo, krok, ile) values ((now() at time zone 'Europe/Warsaw')::date, ${zrodlo}, ${krok}, 1)
    on conflict (dzien, zrodlo, krok) do update set ile = w.ile + 1`;
}

// Nowej gry nie zakłada się w czasie przerwy ani ponad limit; gry już rozpoczęte trwają dalej.
async function miejsce(sql: Sql): Promise<string> {
  const [u] = await sql`select limit_gier, coalesce(now() >= przerwa_od and now() < przerwa_do, false) as przerwa, to_char(przerwa_do at time zone 'Europe/Warsaw', 'DD.MM, HH24:MI') as do_ from qgra.ustawienia`;
  if (u.przerwa) return `Teraz mamy przerwę. Nową grę będzie można założyć od ${u.do_}.`;
  const [c] = await sql`select count(*)::int as n from qgra.gry g where powstala > now() - interval '24 hours' and faza <> 'kon' and exists (select 1 from qgra.gracze p where p.gra = g.id and p.byl > now() - interval '1 minute')`;
  return c.n >= u.limit_gier ? 'Wszystkie miejsca są teraz zajęte. Za chwilę któreś się zwolni, spróbuj ponownie za kilka minut.' : '';
}

async function admin(sql: Sql, d: O, ip: string): Promise<O> {
  const [t] = await sql`select pin_hash from wspolne.prowadzacy where login = '' and rola = 'owner'`;
  if (!t || !t.pin_hash) return { ok: 0, error: 'Nie ustawiono PIN-u właściciela (panel Q Matury).' };
  const r = await probaPin(sql, { mod: 'qgra_pin', ip, dev: d.dev, pin: String(d.pin ?? '').trim(), konta: [{ konto: '', h: t.pin_hash }] });
  if (r === 'limit') return { ok: 0, error: ZA_DUZO }; if (!r) return { ok: 0, error: 'pin' };
  if (d.op === 'ustaw') {
    const n = Number(d.limit), od = d.od ? new Date(String(d.od)) : null, do_ = d.do ? new Date(String(d.do)) : null;
    if (d.limit === '' || d.limit == null || !Number.isInteger(n) || n < 0 || n > 1000) return { ok: 0, error: 'Limit to liczba od 0 do 1000.' };
    if (!od !== !do_ || od && isNaN(+od) || do_ && isNaN(+do_)) return { ok: 0, error: 'Podaj początek i koniec przerwy albo zostaw oba pola puste.' };
    if (od && do_ && od >= do_) return { ok: 0, error: 'Koniec przerwy musi być później niż początek.' };
    await sql`update qgra.ustawienia set limit_gier = ${n}, przerwa_od = ${od}, przerwa_do = ${do_}`;
  } else if (d.op !== 'zrodla') return { ok: 0, error: 'unknown op' };
  const dni = [7, 30, 90, 365].includes(Number(d.dni)) ? Number(d.dni) : 30;
  const w = await sql`select zrodlo, krok, sum(ile)::int as ile from qgra.wejscia where dzien > (now() at time zone 'Europe/Warsaw')::date - ${dni}::int group by 1, 2`;
  const [u] = await sql`select limit_gier, przerwa_od, przerwa_do from qgra.ustawienia`;
  const Z: Record<string, O> = {}; for (const x of w) (Z[x.zrodlo] ||= {})[x.krok] = x.ile;
  return { ok: 1, dni, zrodla: Object.entries(Z).map(([z, k]) => ({ z, ...k })), ust: { limit: u.limit_gier, od: u.przerwa_od, do: u.przerwa_do } };
}

// ---------- stan gry ----------
async function stan(sql: Sql, g: O, ja: O | null): Promise<O> {
  const gr = await sql`select id, imie, gosp, byl > now() - make_interval(secs => ${OBECNY}) as jest from qgra.gracze where gra = ${g.id} order by id`;
  const P = g.pytania as O[], p = P[g.nr - 1], r: O = {
    ok: 1, kod: g.kod, styl: g.styl, faza: g.faza, czesc: g.czesc, nr: g.nr, ile: P.length, tytul: ZEST[g.zestaw], teraz: g.teraz,
    gracze: gr.map((x) => ({ id: Number(x.id), i: x.imie, ...(x.gosp ? { g: 1 } : {}), ...(x.jest ? {} : { nie: 1 }) })),
  };
  if (ja) r.ja = { id: ja.id, i: ja.imie, g: ja.gosp ? 1 : 0 };
  if (g.faza === 'wej') return r;
  const od = (await sql`select nr, gracz, o, ms, ok, pkt from qgra.odp where gra = ${g.id} and czesc = ${g.czesc}`).map((x) => ({ ...x, gracz: Number(x.gracz) })) as O[];
  const ter = od.filter((x) => x.nr === g.nr);
  if (g.faza === 'pyt' || g.faza === 'odp') {
    r.p = { t: p.t, o: p.o }; r.od = g.od_ms; r.do = g.do_ms; r.jest = ter.map((x) => x.gracz);
    const moja = ja && ter.find((x) => x.gracz === ja.id); if (moja) r.moja = { o: moja.o, ...(g.faza === 'odp' ? { ok: moja.ok ? 1 : 0, pkt: moja.pkt } : {}) };
    if (g.faza === 'pyt') return r;
    r.p.d = p.d; r.p.w = p.w; r.licz = [0, 1, 2, 3].map((i) => ter.filter((x) => x.o === i).length);
  }
  const suma = new Map<number, number>(gr.map((x) => [Number(x.id), 0])); for (const x of od) if (suma.has(x.gracz)) suma.set(x.gracz, suma.get(x.gracz)! + x.pkt);
  const rank = gr.map((x) => ({ id: Number(x.id), i: x.imie, p: suma.get(Number(x.id))! })).sort((a, b) => b.p - a.p || a.id - b.id);
  const zm = rank.map((x) => ({ ...x, m: 1 + rank.filter((y) => y.p > x.p).length }));
  if (g.faza === 'odp') { r.rank = zm.slice(0, 5); return r; }   // telefon gracza nie pokazuje jego miejsca przed końcem gry
  r.rank = zm;
  if (ja?.gosp && g.faza !== 'kon') r.zostalo = (await wybierz(sql, g.zestaw, [...g.uzyte, ...P.map((x) => x.id)].map(Number), ILE_DALEJ)).length;
  if (g.faza === 'kar' || g.faza === 'kon') r.karty = karty(rank, od as never, P.length);
  return r;
}

async function prow(sql: Sql, g: O, ja: O, d: O): Promise<O | null> {
  const teraz = (fazy: string[]) => fazy.includes(g.faza);
  const podium = async (r: ArrayLike<unknown>) => { if (r.length && g.czesc === 1) await licz(sql, g.zrodlo, 'koniec'); };   // gra ukończona: raz, przy pierwszym podium
  switch (d.op) {
    case 'styl':
      if (!['a', 's', 'z'].includes(d.styl)) return { ok: 0, error: 'Nie ma takiego stylu.' };
      if (teraz(['wej', 'pod', 'kar'])) await sql`update qgra.gry set styl = ${d.styl} where id = ${g.id}`;
      return null;
    case 'usun': {   // usunięcie gracza, na przykład po pomyłce w imieniu; prowadzącego usunąć nie można
      const id = Number(d.id); if (!Number.isSafeInteger(id)) return { ok: 0, error: 'Nie ma takiej osoby.' };
      await sql`delete from qgra.gracze where gra = ${g.id} and id = ${id} and not gosp`; return null;
    }
    case 'start': case 'jeszcze': {
      if (d.op === 'start' ? !teraz(['wej']) : !teraz(['pod', 'kar'])) return null;
      const uz = [...g.uzyte, ...(g.pytania as O[]).map((x) => x.id)].map(Number), P = await wybierz(sql, g.zestaw, uz, d.op === 'start' ? ILE : ILE_DALEJ);
      if (P.length < (d.op === 'start' ? 5 : 1)) return { ok: 0, error: d.op === 'start' ? 'Ten quiz nie ma jeszcze pytań. Spróbuj później.' : 'To były już wszystkie pytania z tego quizu.' };
      const zm = await sql`update qgra.gry set faza = 'pyt', nr = 1, czesc = czesc + ${d.op === 'start' ? 0 : 1}, pytania = ${sql.json(P as never)}, uzyte = ${uz}::bigint[],
        od = now() + make_interval(secs => ${ODL + CZYT}), do_ = now() + make_interval(secs => ${ODL + CZYT + CZAS}) where id = ${g.id} and faza = ${g.faza} and czesc = ${g.czesc} returning id`;
      if (d.op === 'start' && zm.length) await licz(sql, g.zrodlo, 'start');
      return null;
    }
    case 'dalej':   // numer z telefonu chroni przed podwójnym dotknięciem
      if (Number(d.nr) !== g.nr) return null;
      if (g.faza === 'pyt') await sql`update qgra.gry set faza = 'odp' where id = ${g.id} and faza = 'pyt' and nr = ${g.nr} and czesc = ${g.czesc} and now() > od`;
      else if (g.faza === 'odp' && g.nr < (g.pytania as O[]).length) {
        await sql`update qgra.gry set faza = 'pyt', nr = nr + 1, od = now() + make_interval(secs => ${CZYT}), do_ = now() + make_interval(secs => ${CZYT + CZAS})
          where id = ${g.id} and faza = 'odp' and nr = ${g.nr} and czesc = ${g.czesc}`;
      } else if (g.faza === 'odp') await podium(await sql`update qgra.gry set faza = 'pod' where id = ${g.id} and faza = 'odp' and nr = ${g.nr} returning id`);
      return null;
    case 'koncz':   // wcześniejszy koniec: liczą się tylko pytania, które już padły
      if (g.faza === 'odp') await podium(await sql`update qgra.gry set faza = 'pod', pytania = ${sql.json((g.pytania as O[]).slice(0, g.nr) as never)} where id = ${g.id} and faza = 'odp' and nr = ${g.nr} and czesc = ${g.czesc} returning id`);
      return null;
    case 'karty': await sql`update qgra.gry set faza = 'kar' where id = ${g.id} and faza = 'pod'`; return null;
    case 'zamknij': await sql`update qgra.gry set faza = 'kon' where id = ${g.id} and faza = 'kar'`; return null;
  }
  return { ok: 0, error: 'unknown op' };
}

// ---------- wejście ----------
async function obsluz(sql: Sql, d: O, ip: string): Promise<O> {
  if (d.type === 'krok') {
    if (!KROKI.includes(d.k)) return { ok: 0, error: 'unknown step' };
    if (await bump(sql, `qgra_krok|ip|${ip}`, 3600) <= 600) await licz(sql, await zrodloOk(sql, d.z), d.k);   // za jednym adresem bywa cała uczelnia
    return { ok: 1 };
  }
  if (d.type === 'admin') return await admin(sql, d, ip);
  if (d.type === 'nowa') {
    const imie = imieOk(d.imie), zestaw = Object.hasOwn(ZEST, String(d.zestaw ?? 'dziadkowie')) ? String(d.zestaw ?? 'dziadkowie') : '';
    if (!imie) return { ok: 0, error: 'Wpisz swoje imię.' };
    if (!zestaw) return { ok: 0, error: 'Nie ma takiego quizu.' };
    if (await bump(sql, `qgra_nowa|ip|${ip}`, 3600) > 20 || await bump(sql, 'qgra_nowa|all', 3600) > 500) return { ok: 0, error: 'Powstało już zbyt wiele gier. Spróbuj ponownie za godzinę.' };
    await cleanup(sql);
    const pelno = await miejsce(sql); if (pelno) return { ok: 0, error: pelno };
    const klucz = losowy(32), h = await skrot(klucz), styl = ['a', 's', 'z'].includes(d.styl) ? d.styl : 's', zr = await zrodloOk(sql, d.z);
    for (let i = 0; i < 5; i++) {
      const kod = losowy(6), [g] = await sql`insert into qgra.gry (kod, zestaw, styl, zrodlo) values (${kod}, ${zestaw}, ${styl}, ${zr}) on conflict (kod) do nothing returning id`;
      if (!g) continue;
      const [p] = await sql`insert into qgra.gracze (gra, imie, klucz, gosp) values (${g.id}, ${imie}, ${h}, true) returning id`;
      await licz(sql, zr, 'gra');
      return { ok: 1, kod, klucz, ja: Number(p.id) };
    }
    return { ok: 0, error: 'Nie udało się założyć gry. Spróbuj ponownie.' };
  }
  const g = await gra(sql, String(d.kod ?? '').trim().toUpperCase(), ip); if (typeof g === 'string') return { ok: 0, error: g, brak: 1 };
  if (d.type === 'wejdz') {
    const imie = imieOk(d.imie); if (!imie) return { ok: 0, error: 'Wpisz swoje imię.' };
    if (g.faza === 'kon') return { ok: 0, error: 'Ta gra już się skończyła.' };
    const klucz = losowy(32), h = await skrot(klucz);
    return await sql.begin(async (tx) => {   // blokada wiersza gry pilnuje limitu osób
      await tx`select 1 from qgra.gry where id = ${g.id} for update`;
      const [c] = await tx`select count(*)::int as n from qgra.gracze where gra = ${g.id}`;
      if (c.n >= MAX_GRACZY) return { ok: 0, error: `W grze jest już ${MAX_GRACZY} osób, czyli komplet.` };
      const [p] = await tx`insert into qgra.gracze (gra, imie, klucz) values (${g.id}, ${imie}, ${h}) on conflict do nothing returning id`;
      return p ? { ok: 1, kod: g.kod, klucz, ja: Number(p.id) } : { ok: 0, error: 'To imię jest już zajęte. Dopisz literę nazwiska albo przezwisko.' };
    }) as O;
  }
  const ja = await gracz(sql, g, d);
  if (d.type === 'stan') {
    if (Math.random() < .002) await cleanup(sql);
    if (ja?.dawno) await sql`update qgra.gracze set byl = now() where id = ${ja.id}`;
    const g2 = g.faza === 'pyt' && await domknij(sql, g) ? await gra(sql, g.kod, ip) as O : g;
    return { ...await stan(sql, g2, ja), ...(d.ja && !ja ? { obcy: 1 } : {}) };
  }
  if (!ja) return { ok: 0, error: 'Nie ma Cię już w tej grze. Dołącz ponownie.', obcy: 1 };
  if (d.type === 'odp') {
    const o = Number(d.o); if (![0, 1, 2, 3].includes(o)) return { ok: 0, error: 'Wybierz jedną z czterech odpowiedzi.' };
    if (g.faza !== 'pyt' || Number(d.nr) !== g.nr || Number(d.czesc) !== g.czesc || g.teraz > g.do_ms + ZAPAS * 1000) return { ok: 0, error: 'Czas na to pytanie już minął.', po: 1 };
    if (g.teraz < g.od_ms) return { ok: 0, error: 'Jeszcze chwila.' };
    const ms = Math.round(Math.min(20000, g.teraz - g.od_ms)), ok = o === (g.pytania as O[])[g.nr - 1].d;
    await sql`insert into qgra.odp (gra, czesc, nr, gracz, o, ms, ok, pkt) values (${g.id}, ${g.czesc}, ${g.nr}, ${ja.id}, ${o}, ${ms}, ${ok}, ${punkty(ok, ms)}) on conflict do nothing`;
    await sql`update qgra.gracze set byl = now() where id = ${ja.id}`;
    await domknij(sql, g);
  } else if (d.type === 'prow') {
    if (!ja.gosp) return { ok: 0, error: 'Grę prowadzi osoba, która ją założyła.' };
    const e = await prow(sql, g, ja, d); if (e) return e;
  } else return { ok: 0, error: 'unknown type' };
  return await stan(sql, await gra(sql, g.kod, ip) as O, ja);
}

export async function handle(req: Request, sql: Sql): Promise<Response> {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST', 'Access-Control-Allow-Headers': 'content-type' } });
  try {
    if (req.method === 'GET') return json(new URL(req.url).searchParams.get('action') === 'config' ? { ok: 1, title: 'QUOZ' } : { ok: 0, error: 'unknown action' });
    const body = await req.text(), g = await gate(sql, req, body, M); if (g) return json(g);
    let d: O; try { d = JSON.parse(body); } catch { return json({ ok: 0, error: 'json' }); }
    if (!d || typeof d !== 'object') return json({ ok: 0, error: 'json' });
    return json(await obsluz(sql, d, ipOf(req)));
  } catch (err) {
    console.error(err);
    return json({ ok: 0, error: 'Błąd serwera. Spróbuj ponownie za chwilę.' });
  }
}
