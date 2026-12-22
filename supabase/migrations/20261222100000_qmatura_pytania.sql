-- Q Matura: uczniowie zamiast formularza z oceną dostają trzy krótkie pytania w różnych terminach (decyzja właściciela,
-- 2026-12-22). Odpowiedź to jedno dotknięcie i nieobowiązkowe zdanie. Nauczyciele zostają przy ocenie i dwóch polach.
-- Bez nowych danych osobowych: odpowiedź jest podpisana tak jak dotychczasowa opinia, z tym samym okresem przechowywania.
alter table qmatura.opinie
  alter column ocena drop not null,
  add column pytanie smallint check (pytanie between 1 and 3),   -- null = opinia nauczyciela albo wpis z menu
  add column odp     text not null default '',                   -- wybrana odpowiedź (słownik PYT w qmatura/app.ts)
  add column uwaga   text not null default '';                   -- dopisane zdanie albo wpis z menu
-- Jedna odpowiedź ucznia na każde pytanie: zmiana odpowiedzi zastępuje poprzednią.
create unique index opinie_kod_pytanie on qmatura.opinie (kod, pytanie) where pytanie is not null;

-- Kiedy uczeń odpowiedział na pytanie albo wybrał „Nie teraz”: {"1": "2026-12-28", …}. Zamknięte pytanie nie wraca.
alter table qmatura.prosby add column pytania jsonb not null default '{}'::jsonb;
