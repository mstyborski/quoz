-- Q Quiz (moduł v2: Quiz, Głosowanie i opinie, Grand Prix) na Supabase.
-- Treść (ustawienia, pytania, kategorie, tematy głosowań) redaguje się w panelu aplikacji (#admin); arkusz Google
-- przenosi dane raz, może dosyłać pytania i tematy (menu „QUOZ”) i co kilka minut pobiera raport z wynikami.
-- Pytania i tematy mają stały identyfikator (id) i pozycję na liście (poz); panel nadal mówi o „wierszach”
-- (wiersz = miejsce na liście + 1, jak w karcie arkusza), a gra używa id, więc zmiana kolejności nie psuje gry.
-- Dane osobowe: pseudonimy i opcjonalne „dane uczestnika” (np. imię i nazwisko do nagród), nazwiska w głosowaniach
-- jawnych. Okres przechowywania: do końca sezonu (archiwizacja GP) albo roku akademickiego; usuwa właściciel.

create schema if not exists qquiz;
comment on schema qquiz is 'Q Quiz: quiz na żywo i w trybie dowolnym, Grand Prix, głosowania i opinie';

-- Stan i ustawienia: 'ustawienia' (karta Sterowanie jako lista pól), 'pin' (skrót PBKDF2 i długość),
-- 'kategorie', 'stan' (gra na żywo), 'pstan' (sesja głosowania), 'folder' (pliki z folderu na Dysku: nazwa → id),
-- 'terminarz' (karta Terminarz GP), 'tresc' (chwila ostatniej zmiany treści – raport do arkusza).
create table qquiz.kv (
  klucz  text primary key,
  v      jsonb not null,
  zmiana timestamptz not null default now()
);

-- Karta Pytania: v = 15 kolumn A–O jako tekst (Kategoria, Pytanie, A–D, Poprawna, Aktywne, Typ, Źródło, Podpis,
-- Rodzaj odpowiedzi, Wyjaśnienie, Wartość poprawna, Tolerancja).
create table qquiz.pytania (
  id  bigint generated always as identity primary key,
  poz double precision not null,
  v   jsonb not null
);
create index pytania_poz on qquiz.pytania (poz, id);

-- Karta Ankiety: v = 10 kolumn A–J (Zestaw, Rodzaj, Temat, Opcje 1–6, Aktywne).
create table qquiz.ankiety (
  id  bigint generated always as identity primary key,
  poz double precision not null,
  v   jsonb not null
);
create index ankiety_poz on qquiz.ankiety (poz, id);

-- Rezerwacje pseudonimów: zakres 'free', 'gp' albo identyfikator gry na żywo.
create table qquiz.pseudonimy (
  zakres    text not null,
  klucz     text not null,
  pseudonim text not null,
  tok       text not null,
  czas      timestamptz not null default now(),
  uid       text not null default '',          -- dane uczestnika (niewidoczne na ekranie)
  primary key (zakres, klucz)
);

-- Odpowiedzi gry na żywo (i = -1: dołączenie do gry z drużyną).
create table qquiz.live (
  id      bigint generated always as identity primary key,
  czas    timestamptz not null default now(),
  gra     text not null,
  gracz   text not null,
  i       integer not null,
  wybor   double precision not null default -1,
  ok      integer not null default 0,
  pkt     integer not null default 0,
  ms      integer not null default 0,
  runda   integer not null default 1,
  druzyna text not null default ''
);
create index live_gra on qquiz.live (gra, id);

-- Wyniki trybu dowolnego (karta Odpowiedzi).
create table qquiz.wolne (
  id        bigint generated always as identity primary key,
  czas      timestamptz not null default now(),
  pseudonim text not null,
  pkt       double precision not null default 0,
  dobre     integer not null default 0,
  uid       text not null default '',
  quiz      text not null default '',
  proba     text not null default ''
);
create index wolne_czas on qquiz.wolne (czas);

-- Grand Prix: odpowiedzi (karta Odpowiedzi GP).
create table qquiz.gp_odp (
  id        bigint generated always as identity primary key,
  czas      timestamptz not null default now(),
  runda     integer not null,
  klucz     text not null,
  pseudonim text not null,
  proba     integer not null,
  pkt       integer not null default 0,
  dobre     integer not null default 0
);
create index gp_odp_runda on qquiz.gp_odp (runda, klucz);

-- Głosowania i opinie: odpowiedzi (karta Odpowiedzi ankiet) i spis tematów każdej sesji (karta Historia głosowań).
create table qquiz.ankiety_odp (
  id      bigint generated always as identity primary key,
  czas    timestamptz not null default now(),
  sesja   text not null,
  i       integer not null,
  tok     text not null,
  rodzaj  text not null check (rodzaj in ('G', 'O')),
  wartosc text not null,
  cid     text not null default '',
  ukryta  boolean not null default false,
  kto     text not null default ''              -- imię i nazwisko w głosowaniu jawnym
);
create index ankiety_odp_sesja on qquiz.ankiety_odp (sesja, i, id);
create index ankiety_odp_cid on qquiz.ankiety_odp (cid) where cid <> '';

create table qquiz.historia_glos (
  id      bigint generated always as identity primary key,
  sesja   text not null,
  czas    timestamptz,
  nazwa   text not null default '',
  zestaw  text not null default '',
  nr      integer not null,
  rodzaj  text not null,
  temat   text not null,
  opcje   text not null default ''
);
create index historia_glos_sesja on qquiz.historia_glos (sesja, nr);

-- Zakończone gry na żywo (karta Historia wyników).
create table qquiz.historia (
  id        bigint generated always as identity primary key,
  czas_gry  timestamptz,
  tryb      text not null default 'Na żywo',
  gra       text not null default '',
  quiz      text not null default '',
  miejsce   integer,
  pseudonim text not null default '',
  dane      text not null default '',
  pkt       double precision,
  dobre     integer,
  lpytan    text not null default ''
);
create index historia_gra on qquiz.historia (gra);

-- Pamięć wyszukiwań zdjęć i muzyki (iTunes) dla pytań.
create table qquiz.media (
  klucz    text primary key,
  v        jsonb not null,
  do_kiedy timestamptz not null
);

-- Licznik wejść całego QUOZ (dzień, strona): wejścia i urządzenia; bez adresów IP i identyfikatorów.
create table wspolne.ruch (
  dzien      date not null,
  strona     text not null,
  wejscia    integer not null default 0,
  urzadzenia integer not null default 0,
  primary key (dzien, strona)
);

do $$
declare t record;
begin
  for t in select schemaname, tablename from pg_tables where schemaname = 'qquiz' or (schemaname = 'wspolne' and tablename = 'ruch') loop
    execute format('alter table %I.%I enable row level security', t.schemaname, t.tablename);
  end loop;
end $$;
revoke all on schema qquiz from public;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on schema qquiz from %I', r);
      execute format('revoke all on all tables in schema qquiz from %I', r);
      execute format('revoke all on wspolne.ruch from %I', r);
    end if;
  end loop;
end $$;
