-- Gra dla bliskich (nowy/gra/): krótki quiz, który zakłada i prowadzi sam zapraszający, bez konta i bez PIN-u.
--
-- Dane osobowe (minimalizacja): tylko imię wpisane przez gracza, potrzebne do tabeli wyników. Cała gra z imionami i odpowiedziami
-- przestaje być dostępna 24 godziny po założeniu i jest usuwana (cleanup w app.ts). Klucze graczy są w bazie wyłącznie jako skróty SHA-256.
-- Treść pytań bierze się z kategorii w panelu Quizu (qquiz.pytania, quiz właściciela), tylko do odczytu; serwer Quizu się nie zmienia.
-- Wszystkie tabele mają RLS bez polityk: dostęp ma tylko serwer (rola postgres w Edge Functions).
create schema if not exists qgra;
comment on schema qgra is 'Gra dla bliskich: krótki quiz zakładany linkiem, bez PIN-u';

create table qgra.gry (
  id       bigint generated always as identity primary key,
  kod      text not null unique,
  zestaw   text not null,
  zrodlo   text not null default 'inne',         -- skąd przyszła osoba zakładająca (dopisek ?z= w adresie)
  styl     text not null default 's' check (styl in ('a', 's', 'z')),
  faza     text not null default 'wej' check (faza in ('wej', 'pyt', 'odp', 'pod', 'kar', 'kon')),
  czesc    integer not null default 1,
  nr       integer not null default 0,           -- numer pytania w części, od 1
  pytania  jsonb not null default '[]',          -- pytania tej części: [{ id, t, o: [4], d, w }]
  uzyte    bigint[] not null default '{}',       -- pytania z poprzednich części tej gry
  od       timestamptz,                          -- chwila, od której można odpowiadać
  do_      timestamptz,                          -- koniec czasu na odpowiedź
  powstala timestamptz not null default now()
);
create index gry_powstala on qgra.gry (powstala);

create table qgra.gracze (
  id     bigint generated always as identity primary key,
  gra    bigint not null references qgra.gry (id) on delete cascade,
  imie   text not null,
  klucz  text not null,                          -- skrót klucza gracza
  gosp   boolean not null default false,         -- osoba prowadząca
  byl    timestamptz not null default now()      -- ostatni znak z telefonu (gra nie czeka na osoby, które wyszły)
);
create unique index gracze_imie on qgra.gracze (gra, lower(imie));

create table qgra.odp (
  gra    bigint not null references qgra.gry (id) on delete cascade,
  czesc  integer not null,
  nr     integer not null,
  gracz  bigint not null references qgra.gracze (id) on delete cascade,
  o      integer not null check (o between 0 and 3),
  ms     integer not null,                       -- czas od odsłonięcia odpowiedzi
  ok     boolean not null,
  pkt    integer not null,
  primary key (gra, czesc, nr, gracz)
);

-- Pomiar źródeł wejść: wyłącznie dzienne sumy, bez danych osób, urządzeń i adresów.
create table qgra.wejscia (
  dzien  date not null,
  zrodlo text not null,
  krok   text not null,
  ile    integer not null default 0,
  primary key (dzien, zrodlo, krok)
);
comment on table qgra.wejscia is 'Dzienne sumy etapów według źródła wejścia (?z=); bez danych osobowych';

-- Ochrona wspólnej bazy: limit czynnych gier i przerwa (np. na czas kolokwium). Jeden wiersz, zmienia go właściciel na stronie nowy/zrodla/.
create table qgra.ustawienia (
  id        boolean primary key default true check (id),
  limit_gier integer not null default 10 check (limit_gier between 0 and 1000),
  przerwa_od timestamptz,
  przerwa_do timestamptz
);
insert into qgra.ustawienia default values;

alter table qgra.wejscia enable row level security;
alter table qgra.ustawienia enable row level security;
alter table qgra.gry enable row level security;
alter table qgra.gracze enable row level security;
alter table qgra.odp enable row level security;
revoke all on schema qgra from anon, authenticated;
revoke all on all tables in schema qgra from anon, authenticated;
