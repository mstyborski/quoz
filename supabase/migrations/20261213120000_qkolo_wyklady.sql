-- Q Koło: wykład spotkania jako tekst do czytania w aplikacji (prośba właściciela, 2026-12-13).
-- Treść to markdown z LaTeX-em (KaTeX) i rysunkami SVG wpisanymi w tekst, zamieniony z plików LaTeX skryptem
-- kolo/narzedzia/tex2wyklad.py. Uczeń widzi wykład dopiero po odsłonięciu (widoczny) i tylko w otwartym spotkaniu swojej grupy.
-- Tabela nie zawiera danych uczniów.
create table qkolo.wyklady (
  id        bigint generated always as identity primary key,
  spotkanie bigint not null references qkolo.spotkania (id) on delete cascade,
  poz       integer not null default 0,
  tytul     text not null default '',
  tresc     text not null default '',
  widoczny  boolean not null default false,
  zmiana    timestamptz not null default now()
);
create index wyklady_spotkanie on qkolo.wyklady (spotkanie, poz, id);
alter table qkolo.wyklady enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qkolo.wyklady from %I', r);
    end if;
  end loop;
end $$;
