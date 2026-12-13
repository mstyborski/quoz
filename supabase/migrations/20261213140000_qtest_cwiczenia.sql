-- Q Test: tryb ćwiczeń (ustawienie testu „Tryb ćwiczeń (bez prowadzącego)” w karcie Sterowanie albo w panelu).
-- W trybie ćwiczeń ta sama osoba może w jednym terminie rozwiązać wiele zestawów, jeden po drugim, bez udziału prowadzącego.
-- Każda próba dostaje kolejny numer (nr); w zwykłym teście nr = 1, więc nadal obowiązuje jedna próba na osobę w terminie.
-- Dane osobowe bez zmian (imię i nazwisko albo numer albumu, odpowiedzi, punkty); okres przechowywania jak dla prób testu.

alter table qtest.proby add column nr integer not null default 1 check (nr >= 1);
drop index qtest.proby_jedna_na_termin;
create unique index proby_jedna_na_termin on qtest.proby (test, sesja, alb, nr) where stan <> 'void';
