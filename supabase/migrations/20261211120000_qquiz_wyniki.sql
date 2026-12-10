-- Q Quiz: zakładka „Wyniki” w panelu prowadzącego.
-- qquiz.gry: migawka pytań każdej gry na żywo (zapisywana przy starcie), żeby analiza pytań działała także po zmianie treści pytań.
-- qquiz.ukryte: gry i sesje ukryte w panelu przez prowadzącego. Dane zostają w bazie, więc raport do arkusza Google ich nie usuwa.
create table qquiz.gry (
  gra    text primary key,
  czas   timestamptz not null default now(),
  quiz   text not null default '',
  pyt    jsonb not null default '[]'
);
create table qquiz.ukryte (
  rodzaj text not null check (rodzaj in ('live', 'wolne')),
  klucz  text not null,
  czas   timestamptz not null default now(),
  primary key (rodzaj, klucz)
);
alter table qquiz.gry enable row level security;
alter table qquiz.ukryte enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qquiz.gry from %I', r);
      execute format('revoke all on qquiz.ukryte from %I', r);
    end if;
  end loop;
end $$;
