-- Q Koło: strona kółka olimpijskiego z matematyki (program „Zdolni z Pomorza”, PG), 2026-12-11. Projekt: docs/Q_KOLO.md.
-- Grupy (SP, SPP), uczniowie z datą wygaśnięcia kont, spotkania z zadaniami i materiałami PDF, dziennik postępów,
-- stan zajęć na żywo (zadanie na tablicy). Treść zadań i rozwiązań leży w bazie, bo repozytorium jest publiczne.
--
-- Dane osobowe i uzasadnienie (minimalizacja): imię ucznia (imię i nazwisko albo pseudonim, jak wpisze prowadzący;
-- prowadzący potrzebuje go, żeby wiedzieć, komu pomóc) i kod logowania. Nic więcej. Imię widzi tylko prowadzący i sam
-- uczeń; tablica pokazuje wyłącznie liczby. Okres przechowywania: do wygaśnięcia konta + 30 dni (decyzja właściciela
-- z 2026-12-11, ustawienie 'przechowywanie' w wspolne.ustawienia), potem serwer usuwa ucznia kaskadowo z dziennikiem.
-- Wszystkie tabele mają RLS bez polityk: dostęp ma tylko serwer (rola postgres w Edge Functions).
create schema if not exists qkolo;
comment on schema qkolo is 'Q Koło: kółko olimpijskie – grupy, uczniowie, spotkania, zadania, materiały, postępy';

create table qkolo.grupy (
  id     text primary key check (id ~ '^[A-Z0-9]{1,8}$'),
  nazwa  text not null default '',
  wygasa date,                                     -- koniec programu: po tej dacie konta grupy nie logują się
  poz    integer not null default 0
);

create table qkolo.uczniowie (
  kod       text primary key,                      -- XXX-XXX
  klucz     text not null unique,                  -- kod bez myślnika (logowanie)
  imie      text not null,
  grupa     text not null references qkolo.grupy (id) on update cascade,
  wygasa    date,                                  -- puste = data grupy
  aktywny   boolean not null default true,
  utworzono timestamptz not null default now(),
  ostatnio  timestamptz
);
create index uczniowie_grupa on qkolo.uczniowie (grupa);

create table qkolo.spotkania (
  id      bigint generated always as identity primary key,
  grupa   text not null references qkolo.grupy (id) on update cascade on delete cascade,
  nr      integer not null default 0,
  dzien   date,
  temat   text not null default '',
  opis    text not null default '',
  otwarte boolean not null default false           -- uczniowie widzą zadania i materiały dopiero po otwarciu
);
create index spotkania_grupa on qkolo.spotkania (grupa, nr);

create table qkolo.zadania (
  id          bigint generated always as identity primary key,
  spotkanie   bigint not null references qkolo.spotkania (id) on delete cascade,
  poz         double precision not null default 0,
  tytul       text not null default '',
  tresc       text not null default '',            -- markdown z LaTeX-em (KaTeX)
  typ         text not null default 'otwarte' check (typ in ('otwarte', 'liczba', 'wybor')),
  opcje       text[] not null default '{}',
  klucz       text not null default '',            -- odpowiedź; nigdy nie trafia do telefonu ani na tablicę
  wskazowki   text[] not null default '{}',
  rozwiazanie text not null default '',
  rozw_widoczne boolean not null default false,    -- rozwiązanie odsłania ręcznie prowadzący
  poziom      smallint not null default 1 check (poziom between 1 and 3),
  zmiana      timestamptz not null default now()
);
create index zadania_spotkanie on qkolo.zadania (spotkanie, poz, id);

-- Materiały (PDF slajdów i kart zadań) w bazie: małe pliki, kopie zapasowe razem z danymi, dostęp tylko przez serwer.
create table qkolo.materialy (
  id        bigint generated always as identity primary key,
  spotkanie bigint not null references qkolo.spotkania (id) on delete cascade,
  nazwa     text not null,
  typ       text not null default 'application/pdf',
  rozmiar   integer not null default 0,
  dane      bytea not null,
  dodano    timestamptz not null default now()
);
create index materialy_spotkanie on qkolo.materialy (spotkanie);

-- Jednorazowe odnośniki do pobrania materiału (ważne kilka minut), wystawiane zalogowanemu uczniowi albo prowadzącemu.
create table qkolo.odnosniki (
  token    text primary key,
  material bigint not null references qkolo.materialy (id) on delete cascade,
  do_kiedy timestamptz not null
);

-- Dziennik postępów ucznia: tylko dopisywany; uid nadaje przeglądarka, ponowne wysłanie niczego nie dubluje.
-- rodzaj: odp (odpowiedź, dane: a, ok), wsk (odsłonięta wskazówka, dane: n), gotowe (uczeń skończył zadanie),
-- pomoc (prośba o pomoc, dane: on).
create table qkolo.zdarzenia (
  id       bigint generated always as identity primary key,
  uid      text not null,
  kod      text not null references qkolo.uczniowie (kod) on update cascade on delete cascade,
  zadanie  bigint not null references qkolo.zadania (id) on delete cascade,
  rodzaj   text not null check (rodzaj in ('odp', 'wsk', 'gotowe', 'pomoc')),
  dane     jsonb not null default '{}'::jsonb,
  przyjeto timestamptz not null default now()
);
create unique index zdarzenia_kod_uid on qkolo.zdarzenia (kod, uid);
create index zdarzenia_zadanie on qkolo.zdarzenia (zadanie, kod);

-- Stan zajęć na żywo, po jednym wierszu na grupę: zadanie na tablicy, tryb, otwarte pytanie, wersja do odpytywania.
create table qkolo.zajecia (
  grupa  text primary key references qkolo.grupy (id) on update cascade on delete cascade,
  stan   jsonb not null default '{}'::jsonb,
  wersja bigint not null default 0,
  zmiana timestamptz not null default now()
);

do $$
declare t record;
begin
  for t in select tablename from pg_tables where schemaname = 'qkolo' loop
    execute format('alter table qkolo.%I enable row level security', t.tablename);
  end loop;
end $$;
revoke all on schema qkolo from public;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on schema qkolo from %I', r);
      execute format('revoke all on all tables in schema qkolo from %I', r);
    end if;
  end loop;
end $$;
