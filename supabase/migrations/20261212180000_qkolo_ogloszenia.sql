-- Q Koło: ogłoszenia prowadzącego dla grupy (prośba właściciela, 2026-12-12), np. o przesunięciu początku spotkania.
-- Uczeń widzi aktywne ogłoszenia swojej grupy na górze strony. Ogłoszenia nie zawierają danych uczniów;
-- po upływie daty „wygasa” znikają z widoku ucznia, a serwer usuwa je 30 dni później.
create table qkolo.ogloszenia (
  id     bigint generated always as identity primary key,
  grupa  text not null references qkolo.grupy (id) on update cascade on delete cascade,
  tresc  text not null,
  wygasa date,
  dodano timestamptz not null default now()
);
create index on qkolo.ogloszenia (grupa, dodano desc);
alter table qkolo.ogloszenia enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qkolo.ogloszenia from %I', r);
    end if;
  end loop;
end $$;
