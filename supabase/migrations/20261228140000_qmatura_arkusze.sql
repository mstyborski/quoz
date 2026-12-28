-- Q Matura: ochrona płatnych treści (zgoda właściciela, 2026-12-28). Pełne treści zadań z rozwiązaniami i opowieściami leżą w bazie,
-- a serwer wydaje je tylko uprawnionym: uczniowi z czynnym dostępem albo prowadzącemu. Repozytorium jest publiczne, dlatego w migracji
-- jest sama tabela; treści wgrywa GitHub Actions skryptem matura/narzedzia/wgraj.py. Tabela nie zawiera danych osobowych.
create table qmatura.arkusze (
  id         text primary key,                                       -- np. PP-2026-05
  poziom     text not null check (poziom in ('PP', 'PR')),
  skrot      text not null,                                          -- skrót pliku, ten sam co w katalog.json (pole pliki)
  dane       json not null,                                          -- cały plik arkusza; json zachowuje kolejność pól
  zmieniono  timestamptz not null default now()
);

alter table qmatura.arkusze enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qmatura.arkusze from %I', r);
    end if;
  end loop;
end $$;

-- Pakiet wykupiony przez ucznia. null = bez ograniczeń: wszyscy dotychczasowi uczniowie i konta zakładane przez prowadzących
-- (uczeń PP ma wtedy także zadania „Zmierz się z poziomem rozszerzonym”). PP = tylko arkusze podstawowe, PR = oba poziomy.
alter table qmatura.uczniowie add column pakiet text check (pakiet in ('PP', 'PR'));
