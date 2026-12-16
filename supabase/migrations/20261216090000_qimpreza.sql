-- Q Impreza: zaproszenie na spotkanie towarzyskie, potwierdzanie obecności, kto co przynosi, pytania gości do Quizu (2026-12-16).
-- Moduł jest uniwersalny: nazwa, miejsce, logo i daty każdego wydarzenia leżą w bazie, nie w kodzie.
--
-- Dane osobowe i uzasadnienie (minimalizacja): imię z inicjałem albo pseudonim gościa (gospodarz musi wiedzieć, kto przyjdzie),
-- odpowiedź, liczba osób, krótka uwaga (np. dieta), wybrane zadania i jedno pytanie do Quizu. Bez nazwisk, telefonów i adresów:
-- moduł nie wysyła wiadomości, osobisty link gospodarz przekazuje sam. Uwagę widzi tylko gospodarz.
-- Okres przechowywania: do daty usunięcia wydarzenia (domyślnie termin + 30 dni), potem serwer usuwa wydarzenie kaskadowo
-- z gośćmi, przydziałami, pytaniami i logo. Gość może usunąć swoje dane sam, gospodarz – dane gościa albo całe wydarzenie.
-- Wszystkie tabele mają RLS bez polityk: dostęp ma tylko serwer (rola postgres w Edge Functions).
create schema if not exists qimpreza;
comment on schema qimpreza is 'Q Impreza: zaproszenie, odpowiedzi gości, kto co przynosi, pytania do Quizu';

create table qimpreza.wydarzenia (
  id           bigint generated always as identity primary key,
  kod          text not null unique,                 -- kod wydarzenia w adresie strony (8 znaków bez mylących)
  nazwa        text not null default '',
  termin       timestamptz,                          -- początek spotkania
  koniec       timestamptz,                          -- koniec (nieobowiązkowy; do pliku .ics)
  strefa       text not null default 'Europe/Warsaw',
  miejsce      text not null default '',
  opis         text not null default '',
  program      text not null default '',
  dress_code   text not null default '',
  motyw        text not null default '',             -- skórka QUOZ dla strony gościa i ekranu sali (puste = Morska)
  pin_hash     text,                                 -- PIN gospodarza tego wydarzenia (PBKDF2); właściciel QUOZ wchodzi swoim PIN-em
  termin_odp   timestamptz,                          -- do kiedy można zmieniać odpowiedź (puste = do początku spotkania)
  termin_pytan timestamptz,                          -- do kiedy można dodawać i poprawiać pytania (puste = do początku spotkania)
  sala         jsonb not null default '{"tryb":"powitanie"}',  -- tryb ekranu sali i moment docelowy odliczania
  ogloszenie   text not null default '',
  ogloszenie_od timestamptz,
  usun_po      date,                                 -- po tej dacie serwer usuwa wydarzenie (domyślnie termin + 30 dni)
  utworzono    timestamptz not null default now(),
  zmiana       timestamptz not null default now()
);

-- Logo osobno, żeby odczyt zaproszenia nie wczytywał obrazu. SVG albo PNG/JPEG/WebP do 200 KB.
create table qimpreza.loga (
  wydarzenie bigint primary key references qimpreza.wydarzenia (id) on delete cascade,
  typ        text not null,
  dane       bytea not null,
  zmiana     timestamptz not null default now()
);

create table qimpreza.goscie (
  id         bigint generated always as identity primary key,
  wydarzenie bigint not null references qimpreza.wydarzenia (id) on delete cascade,
  imie       text not null,                          -- imię z inicjałem albo pseudonim
  kod        text not null unique,                   -- osobisty kod (12 znaków), tylko we fragmencie adresu (#g=…)
  odp        text check (odp in ('tak', 'nie', 'moze')),
  osoby      smallint not null default 1 check (osoby between 1 and 5),
  uwaga      text not null default '',
  odp_czas   timestamptz,
  utworzono  timestamptz not null default now(),
  poz        double precision not null default 0
);
create index goscie_wydarzenie on qimpreza.goscie (wydarzenie, poz, id);

create table qimpreza.zadania (
  id         bigint generated always as identity primary key,
  wydarzenie bigint not null references qimpreza.wydarzenia (id) on delete cascade,
  nazwa      text not null,
  opis       text not null default '',
  kategoria  text not null default 'inne' check (kategoria in ('jedzenie', 'inne')),
  limit_osob smallint not null default 1 check (limit_osob between 0 and 50),   -- 0 = bez limitu
  gospodarz  boolean not null default false,         -- zapewnia gospodarz: widoczne, bez zapisów
  poz        double precision not null default 0
);
create index zadania_wydarzenie on qimpreza.zadania (wydarzenie, poz, id);

create table qimpreza.przydzialy (
  zadanie bigint not null references qimpreza.zadania (id) on delete cascade,
  gosc    bigint not null references qimpreza.goscie (id) on delete cascade,
  czas    timestamptz not null default now(),
  primary key (zadanie, gosc)
);
create index przydzialy_gosc on qimpreza.przydzialy (gosc);

create table qimpreza.pytania (
  id           bigint generated always as identity primary key,
  wydarzenie   bigint not null references qimpreza.wydarzenia (id) on delete cascade,
  autor        bigint not null unique references qimpreza.goscie (id) on delete cascade,   -- jedno pytanie na gościa
  typ          text not null check (typ in ('abcd', 'pf', 'liczba')),
  tresc        text not null,
  warianty     text[] not null default '{}',         -- A–D (abcd)
  poprawna     text not null default '',             -- A–D, 'P'/'F' albo liczba
  tolerancja   double precision,
  ciekawostka  text not null default '',
  pokaz_autora boolean not null default true,
  status       text not null default 'nowe' check (status in ('nowe', 'zatwierdzone', 'do_poprawy', 'odrzucone')),
  uwaga        text not null default '',             -- uwaga moderatora dla autora
  runda        smallint not null default 1 check (runda in (1, 2)),
  poz          double precision not null default 0,
  zmiana       timestamptz not null default now()
);
create index pytania_wydarzenie on qimpreza.pytania (wydarzenie, runda, poz, id);

do $$
declare t record;
begin
  for t in select tablename from pg_tables where schemaname = 'qimpreza' loop
    execute format('alter table qimpreza.%I enable row level security', t.tablename);
  end loop;
end $$;
revoke all on schema qimpreza from public;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on schema qimpreza from %I', r);
      execute format('revoke all on all tables in schema qimpreza from %I', r);
    end if;
  end loop;
end $$;
