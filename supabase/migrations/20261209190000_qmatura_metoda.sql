-- Q Matura: tryb „Rozpoznaj metodę”. Uczeń przy treści zadania wybiera pierwszy krok rozwiązania spośród czterech.
-- Każdy wybór to jedno zdarzenie w dzienniku (rodzaj 'metoda'): zadanie, para zadań mylonych (dane.p), trafność (dane.ok),
-- numer wybranego błędnego kroku (dane.w, 0 = trafny) i czas namysłu w sekundach (dane.dt).
-- Nie są to dane osobowe ponad te, które dziennik już przechowuje; usunięcie ucznia kasuje je kaskadowo.
alter table qmatura.zdarzenia drop constraint if exists zdarzenia_rodzaj_check;
alter table qmatura.zdarzenia add constraint zdarzenia_rodzaj_check
  check (rodzaj in ('attempt', 'feel', 'skip', 'early', 'pom', 'pool', 'settings', 'metoda'));
