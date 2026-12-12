-- Q Koło: wyniki testów (np. testu wejścia z Q Testu) przy spotkaniu, widoczne dla ucznia dopiero po odsłonięciu
-- (prośba właściciela, 2026-12-12). Uczeń widzi tylko swój wynik i to, które pozycje były błędne, bez poprawnych odpowiedzi.
-- Dane ucznia znikają razem z kontem (on delete cascade), więc obowiązuje ten sam okres przechowywania co dla kont.
create table qkolo.testy (
  id        bigint generated always as identity primary key,
  spotkanie bigint not null references qkolo.spotkania (id) on delete cascade,
  nazwa     text not null default 'Test',
  maks      numeric not null default 0,
  n         integer not null default 0,              -- liczba pozycji
  pary      boolean not null default true,           -- pozycje parami: wynik, uzasadnienie
  widoczne  boolean not null default false,
  dodano    timestamptz not null default now(),
  unique (spotkanie, nazwa)
);
create table qkolo.wyniki (
  test bigint not null references qkolo.testy (id) on delete cascade,
  kod  text not null references qkolo.uczniowie (kod) on update cascade on delete cascade,
  pkt  numeric not null default 0,
  poz  jsonb not null default '[]'::jsonb,           -- punkty za kolejne pozycje (null = bez odpowiedzi)
  primary key (test, kod)
);
alter table qkolo.testy enable row level security;
alter table qkolo.wyniki enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qkolo.testy, qkolo.wyniki from %I', r);
    end if;
  end loop;
end $$;
