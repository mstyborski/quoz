-- Q Matura: kalendarz z linią czasu (prośba właściciela, 2026-12-25). Widzi go i zmienia tylko właściciel, w panelu.
-- Tabela nie zawiera danych osobowych. Repozytorium jest publiczne, więc poniżej są wyłącznie zdarzenia już jawne:
-- historia z gita, posty na publicznych profilach i terminy CKE. Plany właściciel wczytuje w panelu z pliku.
create table qmatura.kalendarz (
  id     bigint generated always as identity primary key,
  klucz  text unique,                                  -- stały identyfikator zdarzenia z pliku; ponowne wczytanie poprawia wpis
  data   date not null,
  koniec date check (koniec >= data),                  -- ostatni dzień okresu, null = jeden dzień
  godz   text not null default '',
  tytul  text not null,
  opis   text not null default '',
  kat    text not null check (kat in ('aplikacja', 'tresci', 'post', 'dostep', 'webinar', 'matura')),
  stan   text not null default 'plan' check (stan in ('propozycja', 'plan', 'zrobione')),
  wazne  boolean not null default false,               -- krok przełomowy
  link   text not null default ''
);
create index kalendarz_data on qmatura.kalendarz (data);

alter table qmatura.kalendarz enable row level security;
do $$
declare r text;
begin
  foreach r in array array['anon', 'authenticated'] loop
    if exists (select 1 from pg_roles where rolname = r) then
      execute format('revoke all on qmatura.kalendarz from %I', r);
    end if;
  end loop;
end $$;

insert into qmatura.kalendarz (klucz, data, koniec, godz, tytul, opis, kat, stan, wazne, link) values
  ('quoz-start', '2026-11-25', null, '', 'Początek QUOZ', 'Powstaje repozytorium, a w nim quiz żeglarski. Z tej rodziny narzędzi wyrosła Q Matura.', 'aplikacja', 'zrobione', true, ''),
  ('quoz-nazwa', '2026-11-30', null, '', 'Platforma dostaje nazwę QUOZ', '', 'aplikacja', 'zrobione', false, ''),
  ('qm-start', '2026-12-01', null, '', 'Pierwsza wersja Q Matury', 'Nowy moduł przygotowania do matury z matematyki. Tego samego dnia dochodzą arkusze CKE z zadaniami bliźniaczymi, prognoza wyniku i konta nauczycieli.', 'aplikacja', 'zrobione', true, ''),
  ('animacje', '2026-12-02', null, '', 'Rozwiązania krok po kroku i pierwsze animacje', '', 'tresci', 'zrobione', false, ''),
  ('rasch', '2026-12-03', null, '', 'Model Rascha, powtórki w odstępach i pytanie o pewność', 'Powstaje też podręcznik metodologiczny.', 'aplikacja', 'zrobione', true, ''),
  ('motto', '2026-12-07', null, '', 'Motto „Nie zadania, a wyzwania!”', '', 'aplikacja', 'zrobione', false, ''),
  ('opowiesci', '2026-12-08', null, '', 'Rozwiązania jako matematyczne opowiadania', 'Każde zadanie ma mieć obok krótkiego zapisu rozwiązanie opowiedziane zdaniami.', 'tresci', 'zrobione', true, ''),
  ('supabase', '2026-12-09', null, '', 'Q Matura przechodzi na własną bazę danych', 'Arkusz Google zostaje tylko raportem.', 'aplikacja', 'zrobione', true, ''),
  ('strona-szkic', '2026-12-09', null, '', 'Pierwsza wersja strony sprzedażowej', '', 'dostep', 'zrobione', false, ''),
  ('graf', '2026-12-10', null, '', 'Opanowanie wymagań oparte na grafie zależności', '', 'aplikacja', 'zrobione', false, ''),
  ('wiener', '2026-12-11', null, '', 'Prognoza z filtrem Wienera', 'Model przyjmuje, że umiejętności ucznia zmieniają się w czasie.', 'aplikacja', 'zrobione', true, ''),
  ('mowione', '2026-12-11', null, '', 'Prototyp rozwiązania mówionego', '', 'aplikacja', 'zrobione', false, ''),
  ('dwa-pomiary', '2026-12-12', null, '', 'Osobne prognozy dla podstawy i rozszerzenia', '', 'aplikacja', 'zrobione', false, ''),
  ('haslo', '2026-12-16', null, '', 'Hasło „Myśl. Nazywaj. Licz.”', '', 'dostep', 'zrobione', false, ''),
  ('znajdz-blad', '2026-12-16', null, '', '„Znajdź błąd” i nowe ciekawostki', '', 'tresci', 'zrobione', false, ''),
  ('formularz', '2026-12-22', '2026-12-30', '', 'Zgłoszenia do dostępu próbnego', 'Prośby przyjmuje publiczny formularz.', 'dostep', 'plan', true, ''),
  ('domena', '2026-12-23', null, '', 'Działają qmatura.pl i app.qmatura.pl', '', 'aplikacja', 'zrobione', true, 'https://qmatura.pl'),
  ('profile', '2026-12-23', null, '', 'Powstają profile Q Matury na Facebooku i Instagramie', '', 'post', 'zrobione', true, ''),
  ('post-01', '2026-12-23', null, '10:00', 'Post 1: rolka z ekranami aplikacji', 'Pierwsza publikacja na nowych profilach.', 'post', 'zrobione', false, ''),
  ('post-02', '2026-12-23', null, '18:00', 'Post 2: bezpłatny dostęp do 31 stycznia', '', 'post', 'plan', false, ''),
  ('statystyki', '2026-12-23', null, '', 'Statystyki w ośmiu panelach', '', 'aplikacja', 'zrobione', false, ''),
  ('autorskie', '2026-12-23', null, '', 'Pierwsze zadania autorskie', 'Dwadzieścia sześć zadań, po jednym z każdego działu na obu poziomach.', 'tresci', 'zrobione', false, ''),
  ('arkusze', '2026-12-24', null, '', 'W bazie jest 39 arkuszy i 971 zadań CKE', 'Każdy arkusz CKE ma także zadania bliźniacze.', 'tresci', 'zrobione', true, ''),
  ('proba-koniec', '2027-01-31', null, '', 'Ostatni dzień dostępu próbnego', '', 'dostep', 'plan', true, ''),
  ('matura-pp', '2027-05-05', null, '9:00', 'Matura z matematyki, poziom podstawowy', '', 'matura', 'plan', true, ''),
  ('matura-pr', '2027-05-11', null, '9:00', 'Matura z matematyki, poziom rozszerzony', '', 'matura', 'plan', true, ''),
  ('matura-dod', '2027-06-01', '2027-06-16', '', 'Egzaminy pisemne w terminie dodatkowym', 'Okres dla wszystkich przedmiotów.', 'matura', 'plan', false, ''),
  ('matura-wyniki', '2027-07-09', null, '', 'Wyniki matury', '', 'matura', 'plan', true, ''),
  ('matura-popr', '2027-08-23', null, '', 'Matura poprawkowa, część pisemna', '', 'matura', 'plan', false, ''),
  ('matura-popr-wyniki', '2027-09-10', null, '', 'Wyniki matury poprawkowej', '', 'matura', 'plan', false, '');
