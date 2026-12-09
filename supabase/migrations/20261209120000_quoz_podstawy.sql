-- QUOZ na Supabase: schematy, tabele Q Matury, dziennik zdarzeń ucznia, dziennik dostępu.
-- Zasada: do bazy łączą się wyłącznie funkcje serwera (Edge Functions, rola postgres). Klucze publiczne Supabase
-- (anon, authenticated) nie mają dostępu do żadnej tabeli: RLS włączone bez polityk i odebrane uprawnienia.
-- Dane osobowe: imię ucznia, kod, e-mail (pole na później), notatki prowadzącego, terminy spotkań. Nic więcej.

create schema if not exists wspolne;
create schema if not exists qmatura;
create schema if not exists qtest;

comment on schema wspolne is 'QUOZ: konta prowadzących, ustawienia modułów, limity żądań, dziennik dostępu';
comment on schema qmatura is 'Q Matura: uczniowie, dziennik zdarzeń, spotkania, ankieta';
comment on schema qtest is 'Q Test (kolejny etap migracji)';

-- ---------- wspólne ----------
create table wspolne.prowadzacy (
  login        text primary key,                     -- '' = właściciel
  rola         text not null check (rola in ('owner', 'teacher')),
  imie         text not null default '',
  pin_hash     text not null default '',             -- PBKDF2-SHA256: iteracje$sól$skrót (base64)
  aktywny      boolean not null default true,
  email        text not null default '',
  utworzono    timestamptz not null default now(),
  ostatnio     timestamptz,
  uwagi        text not null default '',
  ustawienia   jsonb not null default '{}'::jsonb      -- per moduł, np. {"qmatura": {"lekcja": "2026-12-10", "pulaN": 6}}
);
create unique index prowadzacy_jeden_wlasciciel on wspolne.prowadzacy (rola) where rola = 'owner';

create table wspolne.ustawienia (
  modul   text not null,
  klucz   text not null,
  wartosc jsonb,
  primary key (modul, klucz)
);

-- Liczniki okienkowe: błędne kody, błędne PIN-y, liczba żądań z jednego adresu.
create table wspolne.limity (
  klucz   text primary key,
  licznik integer not null,
  do_kiedy timestamptz not null
);

-- Dziennik dostępu do danych osobowych (kto, kiedy, co oglądał lub zmieniał). Okres przechowywania: 2 lata.
create table wspolne.dziennik_dostepu (
  id       bigint generated always as identity primary key,
  kiedy    timestamptz not null default now(),
  modul    text not null,
  aktor    text not null,          -- login prowadzącego ('' = właściciel) albo 'import' / 'eksport'
  operacja text not null,
  obiekt   text not null default ''
);
create index dziennik_dostepu_kiedy on wspolne.dziennik_dostepu (kiedy);

-- ---------- Q Matura ----------
create table qmatura.uczniowie (
  kod          text primary key,                      -- XXX-XXX, jak w arkuszu
  klucz        text not null unique,                  -- kod bez myślnika, wielkie litery (logowanie)
  imie         text not null,
  poziom       text not null default 'PP' check (poziom in ('PP', 'PR')),
  tryb         text not null default 'kurs' check (tryb in ('kurs', 'konsultacje')),
  aktywny      boolean not null default true,
  email        text not null default '',
  utworzono    timestamptz not null default now(),
  ostatnio     timestamptz,
  data_lekcji  date,
  pula         text[] not null default '{}',
  pula_od      date,
  ustawienia   jsonb not null default '{}'::jsonb,
  uwagi        text not null default '',
  nauczyciel   text references wspolne.prowadzacy (login) on update cascade on delete set null,   -- null = właściciel
  widzi_spotkania boolean not null default false
);
create index uczniowie_nauczyciel on qmatura.uczniowie (nauczyciel);

-- Dziennik zdarzeń ucznia: jedyne źródło prób, samooceny, pominięć, przerwanych sesji, korzystania z animacji,
-- zmian puli i ustawień. Wiersze tylko się dopisuje. uid nadaje przeglądarka: ponowne wysłanie paczki niczego nie dubluje
-- (unikalność w obrębie ucznia).
-- Z tego dziennika liczy się stan ucznia, odstępy powtórek i opanowanie wymagań.
create table qmatura.zdarzenia (
  id       bigint generated always as identity primary key,
  uid      text not null,
  kod      text not null references qmatura.uczniowie (kod) on update cascade on delete cascade,
  rodzaj   text not null check (rodzaj in ('attempt', 'feel', 'skip', 'early', 'pom', 'pool', 'settings')),
  zadanie  text,
  dzien    date not null,
  ts       bigint,                                   -- znacznik czasu z urządzenia (ms), do kolejności prób
  dane     jsonb not null default '{}'::jsonb,
  przyjeto timestamptz not null default now()
);
create unique index zdarzenia_kod_uid on qmatura.zdarzenia (kod, uid);
create index zdarzenia_kod_rodzaj on qmatura.zdarzenia (kod, rodzaj, id);
create index zdarzenia_zadanie on qmatura.zdarzenia (zadanie) where zadanie is not null;

-- Omówienie zgłoszenia przez prowadzącego. Nowsza samoocena ucznia (zdarzenie feel po tej chwili) otwiera je ponownie.
create table qmatura.omowienia (
  kod     text not null references qmatura.uczniowie (kod) on update cascade on delete cascade,
  zadanie text not null,
  kiedy   timestamptz not null default now(),
  primary key (kod, zadanie)
);

create table qmatura.spotkania (
  id         text primary key,
  kod        text not null references qmatura.uczniowie (kod) on update cascade on delete cascade,
  dzien      date not null,
  godzina    text not null default '',               -- GG:MM albo puste
  minuty     integer not null check (minuty in (15, 30, 45, 60, 90)),
  rodzaj     text not null default 'spotkanie' check (rodzaj in ('spotkanie', 'konsultacje')),
  oplacone   boolean not null default false,
  notatka    text not null default '',
  nauczyciel text not null default '',
  utworzono  timestamptz not null default now(),
  status     text not null default '' check (status in ('', 'pasuje', 'nie pasuje', 'do wyboru', 'prośba')),
  terminy    text[] not null default '{}',
  uwaga      text not null default '',
  odpowiedz  timestamptz
);
create index spotkania_kod on qmatura.spotkania (kod);

-- Anonimowa ankieta: bez kodu, imienia, nauczyciela i daty (tylko miesiąc).
create table qmatura.ankieta (
  id       uuid primary key default gen_random_uuid(),
  miesiac  text not null,
  wersja   text not null default '',
  odp      smallint[] not null,
  co_pomaga text not null default '',
  co_zmienic text not null default ''
);
-- Jedna ankieta na ucznia w miesiącu: skrót (kod + miesiąc), niepowiązany z odpowiedziami.
create table qmatura.ankieta_skroty (skrot text primary key, miesiac text not null);

create table qmatura.opowiesci_korekta (
  zadanie    text primary key,
  skrot      text not null,
  sprawdzono date not null
);

-- ---------- dostęp ----------
do $$
declare t record;
begin
  for t in select schemaname, tablename from pg_tables where schemaname in ('wspolne', 'qmatura', 'qtest') loop
    execute format('alter table %I.%I enable row level security', t.schemaname, t.tablename);
  end loop;
end $$;
revoke all on schema wspolne, qmatura, qtest from public;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on schema wspolne, qmatura, qtest from %I', r);
      execute format('revoke all on all tables in schema wspolne, qmatura, qtest from %I', r);
    end if;
  end loop;
end $$;
