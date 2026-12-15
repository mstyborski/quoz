-- Q Fiszki: lista numerów albumu uprawnionych do grupy (np. studenci zapisani na przedmiot).
-- Pusta lista: jak dotąd wystarczy kod zaproszenia. Niepusta: konto zakłada tylko osoba z listy, a pseudonimem jest numer albumu.
alter table qfiszki.grupy add column albumy text[] not null default '{}';
