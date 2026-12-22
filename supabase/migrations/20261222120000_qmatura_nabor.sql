-- Q Matura: prośby o dostęp próbny z publicznego formularza matura/proba/ (prośba właściciela, 2026-12-22).
-- Uczeń podaje imię i nazwisko oraz poziom matury, właściciel zatwierdza prośbę w panelu, a kod uczeń odbiera na tej samej stronie.
--
-- Dane osobowe i uzasadnienie (zasada minimalizacji): imię i nazwisko, żeby właściciel wiedział, komu daje dostęp i na czyje
-- nazwisko założyć konto; poziom, bo od niego zależy zestaw zadań. Bez adresu e-mail, telefonu i adresu IP.
-- Okres przechowywania: prośba przyjęta znika razem z kontem ucznia (kaskadowo), pozostałe serwer usuwa po 30 dniach,
-- a uczeń może swoją prośbę wycofać wcześniej. Eksport danych ucznia obejmuje prośbę.
create table qmatura.nabor (
  id         bigint generated always as identity primary key,
  klucz      text not null unique,                    -- SHA-256 klucza z linku ucznia; sam klucz zna tylko uczeń
  imie       text not null,
  poziom     text not null check (poziom in ('PP', 'PR')),
  stan       text not null default 'czeka' check (stan in ('czeka', 'przyjeta', 'odrzucona')),
  kod        text unique references qmatura.uczniowie (kod) on update cascade on delete cascade,
  utworzono  timestamptz not null default now(),
  rozpatrzono timestamptz,
  odebrano   timestamptz                              -- kiedy uczeń pierwszy raz zobaczył kod na stronie formularza
);
create index nabor_stan on qmatura.nabor (stan, utworzono);

alter table qmatura.nabor enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qmatura.nabor from %I', r);
    end if;
  end loop;
end $$;
