-- Q Matura: dane do rozbudowanych statystyk właściciela (prośba właściciela, 2026-12-23).
-- Cztery nowe rodzaje zdarzeń w dzienniku ucznia:
--   wejscie – otwarcie aplikacji po co najmniej 30 minutach przerwy (zapisuje serwer przy logowaniu);
--   sesja   – zakończona albo porzucona seria zadań: dane.t rodzaj serii, n zaplanowane zadania, z rozwiązane, got/max punkty,
--             s czas w sekundach, w: k – do końca, p – przerwana przyciskiem, z – porzucona;
--   rozw    – czytanie rozwiązania: dane.s sekundy, dane.src: zadanie (po rozwiązaniu) albo czytanie (przed rozwiązaniem);
--   wzor    – otwarcie wzorów w trakcie zadania.
-- Próba (attempt) dostaje pole dane.o: odpowiedź wybraną w zadaniu zamkniętym albo wpisaną liczbę (bez słów).
--
-- Dane osobowe i uzasadnienie (zasada minimalizacji): to przebieg nauki, ta sama kategoria, którą dziennik już przechowuje.
-- Służy do wyboru zadań na webinary i do sprawdzenia, które części aplikacji pomagają. Bez adresu IP, urządzenia i położenia.
-- Statystyki właściciela nie zawierają kodów ani imion. Zdarzenia znikają razem z kontem ucznia (kaskadowo) i wchodzą
-- do eksportu jego danych.
alter table qmatura.zdarzenia drop constraint if exists zdarzenia_rodzaj_check;
alter table qmatura.zdarzenia add constraint zdarzenia_rodzaj_check
  check (rodzaj in ('attempt', 'feel', 'skip', 'early', 'pom', 'pool', 'settings', 'metoda', 'wejscie', 'sesja', 'rozw', 'wzor'));
create index zdarzenia_rodzaj_dzien on qmatura.zdarzenia (rodzaj, dzien);
