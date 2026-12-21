-- Q Matura: opinie osób z dostępem próbnym (prośba właściciela, 2026-12-21).
-- opinie: podpisana opinia ucznia albo nauczyciela (ocena 1–5 i dwa pola własnymi słowami). Czyta ją tylko właściciel.
-- prosby: licznik wejść, od którego zależy, kiedy aplikacja poprosi o opinię.
--
-- Dane osobowe i uzasadnienie (zasada minimalizacji): przy opinii zapisujemy, kto ją napisał, żeby właściciel mógł
-- odpowiedzieć i poprawić zgłoszoną rzecz; formularz o tym mówi. Okres przechowywania: gdy konto znika po końcu dostępu,
-- opinia zostaje bez powiązania z osobą (on delete set null); przy usunięciu ucznia na żądanie serwer usuwa też jego opinie.
-- Licznik wejść znika razem z kontem. Eksport danych ucznia obejmuje obie tabele.
create table qmatura.opinie (
  id      bigint generated always as identity primary key,
  kiedy   timestamptz not null default now(),
  rola    text not null check (rola in ('uczen', 'nauczyciel')),
  kod     text references qmatura.uczniowie (kod) on update cascade on delete set null,
  login   text references wspolne.prowadzacy (login) on update cascade on delete set null,
  ocena   smallint not null check (ocena between 1 and 5),
  pomaga  text not null default '',
  zmienic text not null default '',
  nowa    boolean not null default true               -- właściciel jeszcze jej nie widział
);
create index opinie_kod on qmatura.opinie (kod);
create index opinie_login on qmatura.opinie (login);

create table qmatura.prosby (
  kod      text unique references qmatura.uczniowie (kod) on update cascade on delete cascade,
  login    text unique references wspolne.prowadzacy (login) on update cascade on delete cascade,
  wejscia  integer not null default 1,                -- wejście = otwarcie aplikacji po co najmniej 30 minutach przerwy
  ostatnie timestamptz not null default now(),
  od       integer default 4,                         -- od którego wejścia prosić; null = już nie prosić
  odlozono integer not null default 0,                -- ile razy wybrano „Nie teraz”
  check (num_nonnulls(kod, login) = 1)
);

alter table qmatura.opinie enable row level security;
alter table qmatura.prosby enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qmatura.opinie, qmatura.prosby from %I', r);
    end if;
  end loop;
end $$;
