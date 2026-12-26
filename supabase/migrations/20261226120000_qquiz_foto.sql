-- Q Quiz: zdjęcia profilowe graczy w grze na żywo (prośba właściciela, 2026-12-26).
-- Dane osobowe: wizerunek, dodawany dobrowolnie przez gracza, tylko gdy prowadzący włączył „Zdjęcia graczy”.
-- Uzasadnienie: kółko ze zdjęciem przy wyniku na ekranie sali. Zdjęcia oddaje się wyłącznie po podaniu PIN-u prowadzącego
-- (ekran sali i panel). Okres przechowywania: do rozpoczęcia nowej gry, najdłużej 24 godziny; nie trafiają do historii,
-- raportu ani arkusza. dane = '' oznacza zdjęcie usunięte przez prowadzącego (gracz nie doda kolejnego w tej grze).
create table qquiz.foto (
  gra   text not null,
  klucz text not null,                 -- znormalizowany pseudonim, jak w qquiz.pseudonimy
  id    text not null,                 -- zmienia się przy każdym nowym zdjęciu
  dane  text not null,                 -- JPEG 320 × 320 w base64
  czas  timestamptz not null default now(),
  primary key (gra, klucz)
);
alter table qquiz.foto enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qquiz.foto from %I', r);
    end if;
  end loop;
end $$;
