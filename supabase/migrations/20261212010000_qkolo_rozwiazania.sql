-- Q Koło: rozwiązanie na żądanie ucznia (z zapisem, kto i kiedy je otworzył).
-- rozw_na_zadanie: uczeń może sam otworzyć rozwiązanie; rozw_widoczne zostaje odsłonięciem dla wszystkich.
-- Nowy rodzaj zdarzenia 'rozw' (uczeń otworzył rozwiązanie). Bez nowych danych osobowych.
alter table qkolo.zadania add column if not exists rozw_na_zadanie boolean not null default false;
alter table qkolo.zdarzenia drop constraint if exists zdarzenia_rodzaj_check;
alter table qkolo.zdarzenia add constraint zdarzenia_rodzaj_check check (rodzaj in ('odp', 'wsk', 'gotowe', 'pomoc', 'rozw'));
