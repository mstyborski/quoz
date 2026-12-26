-- Q Quiz: reakcje graczy w grze na żywo (prośba właściciela, 2026-12-26): ikonka z pseudonimem przelatuje przez ekran sali.
-- Jeden wiersz na gracza w grze, z ostatnią reakcją: klucz główny i warunek na czas pilnują limitu jednej ikonki na 10 sekund.
-- Dane osobowe: tylko pseudonim, który ekran sali i tak pokazuje. Okres przechowywania: do rozpoczęcia nowej gry, a po
-- godzinie przy najbliższym wejściu do QUOZ (kasuje je to samo sprzątanie co zdjęcia graczy); nie trafiają do historii, raportu ani arkusza.
create sequence qquiz.reakcje_nr;
create table qquiz.reakcje (
  prow  text not null default '',
  gra   text not null,
  klucz text not null,                 -- znormalizowany pseudonim, jak w qquiz.pseudonimy
  gracz text not null,
  nr    bigint not null default nextval('qquiz.reakcje_nr'),   -- nowy przy każdej reakcji, po nim ekran sali rozpoznaje nowe
  ikona text not null,
  czas  timestamptz not null default now(),
  primary key (gra, klucz)
);
alter table qquiz.reakcje enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qquiz.reakcje from %I', r);
      execute format('revoke all on sequence qquiz.reakcje_nr from %I', r);
    end if;
  end loop;
end $$;
