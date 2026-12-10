-- Q Impo, Q Pytania i Q Fiszki na Supabase (2026-12-10).
-- Arkusz Google każdego modułu przenosi dane raz (typ 'import'), potem publikuje zmiany w karcie Sterowanie
-- (a w Q Fiszkach także w karcie Karty) i co kilka minut pobiera raport. Szczegóły: docs/ARCHITEKTURA.md (4a).
-- Wszystkie tabele mają włączone RLS bez polityk: dostęp ma tylko serwer (rola postgres w Edge Functions).

-- ========== Q Impo (gra „Impostor”) ==========
-- Dane osobowe: brak (pseudonimy graczy żyją w stanie gry do 48 godzin i w historii rund).
create schema if not exists qimpo;
comment on schema qimpo is 'Q Impo: gra Impostor – hasła, pokoje gier, historia rund';

-- 'ustawienia' (karta Sterowanie: etykieta → wartość), 'pin' (skrót PBKDF2 i długość), 'usuniete' (chwila ostatniego usunięcia).
create table qimpo.kv (klucz text primary key, v jsonb not null, zmiana timestamptz not null default now());

create table qimpo.hasla (
  id       bigint generated always as identity primary key,
  poz      double precision not null,
  kategoria text not null,
  haslo    text not null,
  podobne  text not null default '',          -- „podobne hasła” oddzielone średnikiem
  aktywne  boolean not null default true,
  zmiana   timestamptz not null default now()
);
create index hasla_poz on qimpo.hasla (poz, id);

-- Pokój gry: cały stan w JSON (gracze, rozdanie, głosy, wpisane słowa), blokowany wierszem przy każdej zmianie.
create table qimpo.gry (
  kod    text primary key,
  v      jsonb not null,
  zmiana timestamptz not null default now()
);

create table qimpo.historia (
  id         bigint generated always as identity primary key,
  czas       timestamptz not null default now(),
  gra        text not null default '',
  runda      integer not null default 0,
  kategoria  text not null default '',
  haslo      text not null default '',
  podobne    text not null default '',
  impostorzy text not null default '',
  gracze     text not null default ''
);
create index historia_czas on qimpo.historia (czas);

-- ========== Q Pytania (pytania z sali) ==========
-- Dane osobowe: opcjonalny podpis pod pytaniem; autor i głosujący to skróty urządzeń (bez tokenów).
-- Okres przechowywania: do usunięcia sesji przez prowadzącego.
create schema if not exists qpytania;
comment on schema qpytania is 'Q Pytania: sesje pytań z sali z głosowaniem';

create table qpytania.kv (klucz text primary key, v jsonb not null, zmiana timestamptz not null default now());

create table qpytania.sesje (
  kod        text primary key,
  nazwa      text not null,
  utworzona  timestamptz not null default now(),
  otwarta    boolean not null default true,
  moderacja  boolean not null default false,
  podpisy    boolean not null default false,
  wyroznione text not null default '',
  zakonczona boolean not null default false,
  n          integer not null default 0,          -- ostatni numer pytania w sesji
  ver        bigint not null default 0,
  zmiana     timestamptz not null default now()
);

create table qpytania.pytania (
  id      text primary key,                       -- KOD-numer
  sesja   text not null references qpytania.sesje (kod) on delete cascade,
  czas    timestamptz not null default now(),
  tresc   text not null,
  podpis  text not null default '',
  status  text not null default 'pub',            -- pub, pend, ans, hid, del
  autor   text not null default '',
  glosy   text[] not null default '{}',
  cid     text unique,                            -- identyfikator wysyłki (ponowienie po zerwanym połączeniu)
  zmiana  timestamptz not null default now()
);
create index pytania_sesja on qpytania.pytania (sesja, czas);

-- ========== Q Fiszki ==========
-- Dane osobowe: pseudonim, opcjonalne „dane uczestnika” (np. nr indeksu), grupa; PIN tylko jako skrót.
-- Okres przechowywania: do końca kursu; usuwa prowadzący (konto w panelu albo cały arkusz).
create schema if not exists qfiszki;
comment on schema qfiszki is 'Q Fiszki: talie, grupy z kodami zaproszeń, uczestnicy i postępy (Leitner)';

create table qfiszki.kv (klucz text primary key, v jsonb not null, zmiana timestamptz not null default now());

create table qfiszki.karty (
  id      text primary key,
  poz     integer not null,
  talia   text not null,
  przod   text not null,
  tyl     text not null default '',
  podp    text not null default '',
  aktywne boolean not null default true
);
create index karty_poz on qfiszki.karty (poz);

create table qfiszki.grupy (
  id      bigint generated always as identity primary key,
  nazwa   text not null,
  kod     text not null default '',
  talie   text[] not null default '{}',
  aktywna boolean not null default true,
  zmiana  timestamptz not null default now()
);

create table qfiszki.uczestnicy (
  klucz     text primary key,                     -- pseudonim małymi literami
  pseudonim text not null,
  pin       text not null,                        -- PBKDF2 (iteracje$sól$skrót) albo dawny skrót z arkusza do pierwszego logowania
  utworzono timestamptz not null default now(),
  ostatnio  timestamptz,
  dane      text not null default '',
  grupa     text not null default '',
  aktywny   boolean not null default true,
  zmiana    timestamptz not null default now()
);

create table qfiszki.postepy (
  klucz     text not null references qfiszki.uczestnicy (klucz) on delete cascade on update cascade,
  karta     text not null,
  talia     text not null default '',
  pudelko   integer not null default 1,
  nastepna  text not null default '',             -- RRRR-MM-DD
  odp       integer not null default 0,
  pomylki   integer not null default 0,
  ostatnio  timestamptz not null default now(),
  sesja     text not null default '',
  primary key (klucz, karta)
);
create index postepy_ostatnio on qfiszki.postepy (ostatnio);

-- RLS bez polityk i odebrane uprawnienia ról API: tabele widzi tylko serwer.
do $$
declare t record; r text;
begin
  for t in select schemaname, tablename from pg_tables where schemaname in ('qimpo', 'qpytania', 'qfiszki') loop
    execute format('alter table %I.%I enable row level security', t.schemaname, t.tablename);
  end loop;
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on schema qimpo, qpytania, qfiszki from %I', r);
      execute format('revoke all on all tables in schema qimpo, qpytania, qfiszki from %I', r);
    end if;
  end loop;
end $$;
revoke all on schema qimpo, qpytania, qfiszki from public;
