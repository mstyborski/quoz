# Q Koło – strona kółka olimpijskiego w QUOZ (projekt do akceptacji)

Stan: **projekt, czeka na akceptację właściciela** (2026-12-11). Kod jeszcze nie powstał. Gałąź robocza:
`claude/project-thread-otkz9i`, zmiany przez PR.

## Cel

Kółko olimpijskie z matematyki w programie „Zdolni z Pomorza” (PG), dwie grupy: SP (klasy 7–8) i SPP (szkoła
ponadpodstawowa), po 10 spotkań do czerwca 2027. Każdy uczeń ma konto na czas programu. Treść zadania jest
jednocześnie na tablicy i w telefonie, uczeń pracuje we własnym tempie, prowadzący widzi, kto na jakim etapie
się znajduje. Na tablicy wyłącznie anonimowe statystyki. Po programie konta wygasają.

## Architektura

Nowy moduł na wzór pozostałych: strona `kolo/` (GitHub Pages), serwer `supabase/functions/qkolo/app.ts`
(kontrakt GET/POST `text/plain` jak w `ARCHITEKTURA.md`), schemat `qkolo` w nowej migracji, adres w
`QUOZ_API.kolo`. Logowanie ucznia kodem `XXX-XXX` jak w Q Matura (bez kont zewnętrznych na start), panel na PIN
właściciela z `wspolne.prowadzacy`. Bez arkusza Google; ewentualny raport do arkusza później.

**Treść zadań i rozwiązań leży w bazie, nie w repozytorium**, bo repozytorium jest publiczne, a rozwiązania nie
powinny być dostępne przed zajęciami. Wprowadzanie: edytor w panelu (markdown + KaTeX) i import z pliku
(CSV/XLSX albo prosty format tekstowy z LaTeX-em).

**Materiały PDF** (slajdy, karty zadań) w prywatnym kubełku Supabase Storage `qkolo`. Prowadzący wgrywa plik
z panelu (serwer wystawia jednorazowy adres wysyłki), uczeń po zalogowaniu dostaje adres podpisany ważny
kilka minut. Bez zalogowania pliku nie da się pobrać.

## Model danych (schemat `qkolo`)

| Tabela | Najważniejsze pola | Uwagi |
|---|---|---|
| `grupy` | `id` (`SP`, `SPP`), `nazwa`, `wygasa` (data) | data wygaśnięcia kont całej grupy |
| `uczniowie` | `kod` PK, `klucz` unikalny, `imie`, `grupa`, `wygasa` (puste = jak grupa), `aktywny`, `utworzono`, `ostatnio` | `imie` = imię i nazwisko albo pseudonim, jak wpisze prowadzący |
| `spotkania` | `id`, `grupa`, `nr`, `dzien`, `temat`, `opis` | |
| `zadania` | `id`, `spotkanie`, `poz`, `tytul`, `tresc`, `typ` (`otwarte`, `liczba`, `wybor`), `opcje`, `klucz`, `wskazowki[]`, `rozwiazanie`, `poziom` (1–3) | `klucz` i `rozwiazanie` nigdy nie trafiają do telefonu przed odsłonięciem |
| `materialy` | `id`, `spotkanie`, `nazwa`, `plik` (ścieżka w Storage), `widoczny_od` | |
| `zdarzenia` | `id`, `uid`, `kod`, `zadanie`, `rodzaj` (`start`, `odp`, `wsk`, `gotowe`, `pomoc`), `dane` jsonb, `przyjeto` | tylko dopisywane, jak `qmatura.zdarzenia`; postęp liczy się z dziennika |
| `kv` | `grupa`, `stan` jsonb | stan zajęć na żywo: zadanie na tablicy, tryb, czy pytanie otwarte, odsłonięte wskazówki i rozwiązania |

Tabele z RLS bez polityk, dostęp tylko z funkcji serwera, jak w pozostałych schematach.

## Ekrany

**Uczeń** (`kolo/`): logowanie kodem; lista spotkań z materiałami PDF; w czasie zajęć ekran bieżącego zadania
(treść, pole odpowiedzi albo „Mam rozwiązanie”, wskazówki odsłaniane po kolei, „Potrzebuję pomocy”, „Następne
zadanie”); po zamknięciu pytania przez prowadzącego informacja, czy odpowiedź była poprawna; po zajęciach
rozwiązania (jeśli prowadzący je odsłoni).

**Tablica** (`kolo/#tablica/SP`, bez PIN-u, tylko publiczne odczyty): duża treść zadania z KaTeX, kod QR do
logowania; przy pytaniu z odpowiedzią licznik odpowiedzi i po zamknięciu anonimowy rozkład; przy pracy własnej
anonimowy pasek „ile osób przy którym zadaniu”. Żadnych imion.

**Panel prowadzącego** (`kolo/#panel`, PIN): Uczniowie (dodawanie listą, kartki z kodami do wydruku, wygaśnięcie,
eksport i usunięcie danych osoby); Spotkania i zadania (edytor, import, podgląd jak na tablicy); Materiały
(wgrywanie PDF); Na żywo (wybór zadania na tablicę, otwieranie i zamykanie pytania, odsłanianie wskazówek
i rozwiązań, tabela uczeń × zadanie z imionami: stan, odpowiedź, użyte wskazówki, prośby o pomoc).

## Dane osobowe

Zbieramy wyłącznie `imie` (imię i nazwisko lub pseudonim; właściciel chce widzieć nazwisko, żeby wiedzieć, komu
pomóc) i kod. Imię widzi tylko prowadzący i sam uczeń, nigdy tablica. Po dacie wygaśnięcia logowanie jest
zablokowane, a po okresie przechowywania (propozycja: 30 dni) serwer usuwa uczniów kaskadowo; zostają tylko
zbiorcze, anonimowe statystyki zadań. Eksport i usunięcie danych osoby od pierwszej wersji, wpisy w
`wspolne.dziennik_dostepu`. Wymagania formalne dla niepełnoletnich jak w CLAUDE.md, rozdział „Dane osobowe”.

## Decyzje właściciela (otwarte)

1. Akceptacja modelu danych i nowego schematu `qkolo`.
2. Okres przechowywania po wygaśnięciu kont (propozycja 30 dni).
3. Czy rozwiązania mają być widoczne dla uczniów po zajęciach, czy tylko po odsłonięciu przez prowadzącego.
4. Format importu zadań z istniejących plików LaTeX.

## Kolejność prac

1. Migracja `qkolo` + serwer z testami (`tests/supabase/uruchom.sh qkolo`).
2. Strona ucznia i tablica, potem panel. 3. Materiały w Storage. 4. Kafelek na stronie głównej i wpis w `quoz-nav.js`.
