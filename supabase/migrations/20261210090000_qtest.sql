-- Q Test na Supabase: testy (skoroszyty), próby uczestników i archiwum wierszy z arkusza sprzed przeniesienia.
-- Treść testu (ustawienia, pytania, lista uczestników) redaguje się dalej w arkuszu Google; arkusz publikuje ją tutaj
-- (menu „QUOZ”), a wyniki pobiera z powrotem jako raport. Jedna próba na numer albumu w danym terminie (sesji):
-- pilnuje tego częściowy indeks unikalny, a stan próby zmienia się pod blokadą wiersza (select … for update),
-- więc nie ma już jednej globalnej blokady jak w Apps Script.
-- Dane osobowe: numer albumu, imię i nazwisko, odpowiedzi i punkty. Okres przechowywania: do końca roku akademickiego
-- następującego po terminie testu (usuwa właściciel; patrz docs/ARCHITEKTURA.md, 4a).

comment on schema qtest is 'Q Test: testy, próby uczestników, archiwum z arkusza';

create table qtest.testy (
  skrot        text primary key check (skrot ~ '^[a-z0-9]{1,20}$'),   -- ten sam skrót co w adresie ?t= (test/testy.js)
  cfg          jsonb not null default '{}'::jsonb,   -- karta Sterowanie: etykieta → wartość (bez PIN-u i pól panelu)
  pin_hash     text not null default '',             -- PBKDF2-SHA256; pusty = panel prowadzącego zamknięty
  od           timestamptz,                          -- Test otwarty od (panel albo arkusz)
  "do"         timestamptz,                          -- Test otwarty do
  kod          text not null default '',             -- kod dostępu (puste = bez kodu)
  sesja        text not null default 's1',           -- termin; nadaje panel prowadzącego
  pytania      jsonb not null default '[]'::jsonb,   -- poprawne i aktywne pytania z karty Pytania (z numerem wiersza)
  uczestnicy   jsonb not null default '{}'::jsonb,   -- karta Uczestnicy: numer albumu → imię i nazwisko
  opublikowano timestamptz,
  zmiana       timestamptz not null default now()    -- ostatnia zmiana ustawień z panelu (raport do arkusza)
);

create table qtest.proby (
  id      text primary key,
  test    text not null references qtest.testy (skrot) on delete cascade,
  sesja   text not null,
  alb     text not null,
  imie    text not null,
  tok     text not null,                 -- losowy identyfikator telefonu (wznawianie próby)
  start   timestamptz not null,
  koniec  timestamptz,
  total   integer not null,              -- czas na test w sekundach (suma czasów wylosowanych pytań)
  pos     jsonb not null,                -- wylosowane pytania: wiersz, permutacja A–D, odpowiedź, a po zakończeniu ocena
  pts     numeric not null default 0,
  max     numeric not null default 0,
  lv      integer not null default 0,    -- wyjścia z aplikacji
  lms     bigint not null default 0,     -- czas poza aplikacją (ms)
  stan    text not null default 'run' check (stan in ('run', 'done', 'void')),
  why     text not null default '',      -- 'czas' albo 'uczestnik'
  zmiana  timestamptz not null default now()
);
create unique index proby_jedna_na_termin on qtest.proby (test, sesja, alb) where stan <> 'void';
create index proby_test_zmiana on qtest.proby (test, zmiana);

-- Wiersze kart Próby i Odpowiedzi sprzed przeniesienia (raport dokleja je przed wierszami z bazy).
create table qtest.archiwum (
  id     bigint generated always as identity primary key,
  test   text not null references qtest.testy (skrot) on delete cascade,
  karta  text not null check (karta in ('Próby', 'Odpowiedzi')),
  wiersz jsonb not null
);
create index archiwum_test on qtest.archiwum (test, karta, id);

do $$
declare t text;
begin
  foreach t in array array['qtest.testy', 'qtest.proby', 'qtest.archiwum'] loop
    execute format('alter table %s enable row level security', t);
    execute format('revoke all on %s from anon, authenticated', t);
  end loop;
end $$;
revoke all on schema qtest from anon, authenticated;
