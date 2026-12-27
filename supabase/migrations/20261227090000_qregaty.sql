-- Q Regaty: pamiętnik startów i mapa (2026-12-27, etap 1: tylko właściciel, PIN z wspolne.prowadzacy).
--
-- Dane osobowe i uzasadnienie (minimalizacja): imię i nazwisko sternika i załogi przy starcie (pamiętnik ma mówić, kto z kim płynął;
-- właściciel wpisuje je sam albo z opublikowanych protokołów regat). Bez telefonów, adresów i numerów PESEL.
-- Osobę można usunąć ze wszystkich startów jednym poleceniem (op „osoba”), a jej starty pobrać do pliku.
-- Notatki mają poziom widoczności na przyszłe etapy; dziś całość czyta tylko właściciel.
-- Wszystkie tabele mają RLS bez polityk: dostęp ma tylko serwer (rola postgres w Edge Functions).
create schema if not exists qregaty;
comment on schema qregaty is 'Q Regaty: pamiętnik startów w regatach, notatki i mapa miejsc';

create table qregaty.starty (
  id            bigint generated always as identity primary key,
  klucz         text not null unique,                 -- stały klucz wiersza (RRRR-NN); ponowne wczytanie pliku trafia w ten sam start
  data_od       date not null,
  data_do       date not null,
  nazwa         text not null,
  miejscowosc   text not null default '',             -- miejsce rozegrania; położenie na mapie w tabeli miejsca
  akwen         text not null default '',
  przystan      text not null default '',
  klasa         text not null default '',             -- np. Omega Sport, Star
  ranga         text not null default '' check (ranga in ('PP', 'MP', '')),   -- Puchar Polski, Mistrzostwa Polski (liczone do Pucharu), inne
  rola          text not null default 'sternik' check (rola in ('sternik', 'załogant')),
  sternik       text not null default '',
  zaloga        text[] not null default '{}',
  zrodlo_zalogi text not null default '',
  miejsce       integer check (miejsce between 1 and 999),
  liczba_zalog  integer check (liczba_zalog between 1 and 999),   -- wszystkie załogi z tabeli wyników
  wyscigi       text not null default '',             -- miejsca w wyścigach po przecinku, odrzucone w nawiasach: 1, (7), DNF
  nr_zagla      text not null default '',
  punkty_pp     numeric(6, 2),
  odrzucone     text not null default '' check (odrzucone in ('tak', 'nie', '')),  -- czy wynik odpadł z klasyfikacji Pucharu
  zrodlo        text not null default '',             -- adres protokołu wyników
  uwagi         text not null default '',
  zmiana        timestamptz not null default now(),
  check (data_do >= data_od)
);
create index starty_data on qregaty.starty (data_od);

create table qregaty.notatki (
  id     bigint generated always as identity primary key,
  start  bigint references qregaty.starty (id) on delete cascade,   -- puste = wpis samodzielny (trening, praca przy łodzi)
  data   date not null,
  tresc  text not null,
  poziom text not null default 'ja' check (poziom in ('ja', 'zaloga', 'sekcja')),
  zmiana timestamptz not null default now()
);
create index notatki_start on qregaty.notatki (start);

create table qregaty.miejsca (
  nazwa text primary key,                             -- jak w starty.miejscowosc
  la    double precision not null check (la between 48.5 and 55.3),
  lo    double precision not null check (lo between 13.7 and 24.6)
);

do $$
declare t record;
begin
  for t in select tablename from pg_tables where schemaname = 'qregaty' loop
    execute format('alter table qregaty.%I enable row level security', t.tablename);
  end loop;
end $$;
revoke all on schema qregaty from public;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on schema qregaty from %I', r);
      execute format('revoke all on all tables in schema qregaty from %I', r);
    end if;
  end loop;
end $$;
