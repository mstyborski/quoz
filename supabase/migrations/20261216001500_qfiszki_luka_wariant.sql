-- Q Fiszki: przykład z luką i warianty liczbowe w dzienniku odpowiedzi (prośba właściciela, 2026-12-15).
-- luka: liczba zasłoniętych kroków rozwiązania (0 – cała karta); wariant: numer wariantu liczbowego karty (null – karta bez wariantów).
-- Tryb „k” w kolumnie tryb oznacza kartę pojęcia pokazaną po błędzie.
alter table qfiszki.odpowiedzi add column luka smallint not null default 0;
alter table qfiszki.odpowiedzi add column wariant smallint;
