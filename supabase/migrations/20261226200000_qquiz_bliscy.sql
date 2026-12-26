-- Q Quiz: osobne quizy dla bliskich (prośba właściciela, 2026-12-26) – kilka osób prowadzi równocześnie różne quizy.
-- Każda osoba ma własne pytania, tematy, ustawienia, PIN, gry i wyniki. Kolumna prow = kod jej quizu ('' = quiz właściciela).
-- Klucze, które muszą być niepowtarzalne, zawierają kod: kv.klucz i pseudonimy.zakres „kod/klucz”, ukryte.klucz „kod/…”,
-- identyfikator gry „g<czas>_<kod>” i sesji głosowania „p<czas>_<kod>”. Dzięki temu migracja niczego nie przebudowuje
-- i poprzednia wersja serwera działa na tej samej bazie bez zmian.
-- Dane osobowe: nazwa wpisana przez właściciela (wystarczy imię). Okres przechowywania: do usunięcia quizu przez właściciela;
-- usunięcie kasuje wszystkie dane tego quizu.
create table qquiz.prowadzacy (
  kod       text primary key check (kod ~ '^[a-z0-9]{5}$'),
  nazwa     text not null,
  aktywny   boolean not null default true,
  utworzono timestamptz not null default now(),
  ostatnio  timestamptz
);
alter table qquiz.prowadzacy enable row level security;
do $$
declare r text; t text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qquiz.prowadzacy from %I', r);
    end if;
  end loop;
  foreach t in array array['pytania', 'ankiety', 'pseudonimy', 'live', 'wolne', 'gp_odp', 'ankiety_odp', 'historia_glos', 'historia', 'gry', 'ukryte'] loop
    execute format('alter table qquiz.%I add column prow text not null default ''''', t);
  end loop;
end $$;
create index pytania_prow on qquiz.pytania (prow, poz, id);
create index ankiety_prow on qquiz.ankiety (prow, poz, id);
create index live_prow on qquiz.live (prow, gra);
create index wolne_prow on qquiz.wolne (prow, czas);
