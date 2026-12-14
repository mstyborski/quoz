# Q Koło – strona kółka olimpijskiego w QUOZ

Kółko olimpijskie z matematyki w programie „Zdolni z Pomorza” (PG), dwie grupy: SP (klasy 7–8) i SPP (szkoła
ponadpodstawowa), po 10 spotkań do czerwca 2027. Projekt zaakceptowany przez właściciela 2026-12-11.

## Zasada

Każdy uczeń ma konto na czas programu. Wchodzi tak (prośba właściciela, 2026-12-11): wybiera grupę, wpisuje kod grupy
podany przez prowadzącego na sali, wybiera siebie z listy (imię i inicjał nazwiska; bez kodu grupy lista jest niedostępna)
i przy pierwszym wejściu ustawia własny PIN (4–8 cyfr). Prowadzący widzi w panelu, kto i kiedy ustawił PIN, może go wyzerować
i zmienić kod grupy. Zapasowo działa osobisty kod `XXX-XXX` z kartki.
Prowadzący wchodzi do panelu przez `kolo/#panel`; na ekranie logowania odnośnik „Panel prowadzącego” widać tylko na urządzeniu
prowadzącego (tryb prowadzącego QUOZ albo zapisany PIN), a na każdym urządzeniu działa trzykrotne stuknięcie w nazwę „Q Koło”
(także w aplikacji na ekranie głównym, bez paska adresu). Przycisk „Widok ucznia” w panelu (`#podglad/<grupa>`, op `podglad`)
pokazuje stronę tak jak uczeń grupy: odpowiedzi są sprawdzane, ale nic nie trafia do bazy ani do statystyk. Spotkanie widzi jako stronę www: slajdy (obrazy,
bez pliku do pobrania) i zadania z wzorami w KaTeX-u. Prowadzący odsłania stopniowo spotkania, kolejne slajdy
i poszczególne zadania, a rozwiązania włącza ręcznie (decyzja właściciela, 2026-12-11). Treść zadania jest jednocześnie
na tablicy i w telefonie. W pracy własnej uczeń przechodzi do kolejnego zadania we własnym tempie, a prowadzący widzi
w panelu, kto na jakim etapie jest (imię i nazwisko). Tablica pokazuje wyłącznie liczby.

Rozwiązanie zadania ma trzy stany (decyzja właściciela, 2026-12-12): ukryte, na żądanie ucznia i dla wszystkich (także na tablicy).
Uczeń zawsze otwiera rozwiązanie przyciskiem „Zobacz rozwiązanie”, a otwarcie zapisuje się jako zdarzenie `rozw`. Panel przy każdej
komórce postępów pokazuje sposób rozwiązania (`jak()` w `app.ts`): samodzielnie, ze wskazówkami (liczba przed rozwiązaniem),
po otwarciu rozwiązania, oraz „w domu”, gdy rozwiązanie przyszło w innym dniu niż data spotkania (czas Europe/Warsaw).
Zestawienie postępów grupy (uczeń × spotkanie) pobiera się jako CSV z zakładki „Na żywo” (op `zestawienie`).
Porównanie testu wejścia i wyjścia jest w Q Teście (`kolosp`, `kolospp`, bez numeru albumu).
Wyniki testów (2026-12-12): w spotkaniu sekcja „Wyniki testów” wczytuje zakończone próby wprost z Q Testu (skrót, bieżący termin)
albo z pliku CSV eksportu Q Testu (tabele `qkolo.testy`, `qkolo.wyniki`). Wiersze dopasowuje się do uczniów po imieniu i nazwisku,
niedopasowane prowadzący przypisuje ręcznie. Po przełączeniu na „Widoczne” uczeń widzi swój wynik i pozycje do poprawy
(parami: wynik, uzasadnienie), bez poprawnych odpowiedzi. Q Test w testach kółka (`pary: true` w `test/testy.js`) otwiera
uzasadnienie dopiero po wpisaniu wyniku, a potem wynik blokuje.

Ogłoszenia (2026-12-12): panel „Na żywo” → „📣 Ogłoszenia” wysyła krótki tekst (markdown) do bieżącej grupy albo wszystkich grup,
z opcjonalną datą „widoczne do” (tabela `qkolo.ogloszenia`, operacje `ogloszenie`, `delOgloszenie`). Uczeń widzi nowe ogłoszenia
na górze strony (z otwartą aplikacją od razu, przez zmianę wersji grupy), „Rozumiem” chowa je na urządzeniu do „Wcześniejszych
ogłoszeń”. Bez powiadomień push. Ogłoszenia nie zawierają danych uczniów; serwer usuwa je 30 dni po dacie ważności.

Kalendarz (2026-12-13): spotkanie ma godziny `godz_od`, `godz_do`, `miejsce` i `uwagi` (migracja `20261213230000_qkolo_kalendarz.sql`,
pola Od/Do/Miejsce/Uwagi w „Dane i opis spotkania”; nowe spotkanie przejmuje godziny i miejsce poprzedniego). Uczeń widzi
„Kalendarz” nad listą spotkań: najbliższe wyróżnione, kolejne, minione po rozwinięciu, uwagi na czerwono; w kalendarzu są wszystkie
spotkania grupy z datą, ukryte bez tematu. Przycisk pobiera plik `.ics` z przyszłymi spotkaniami do kalendarza telefonu.
Opis spotkania zostaje bez godzin (zasada właściciela); godziny są tylko w kalendarzu.

Ergonomia panelu (2026-12-14, prośba właściciela): opcje włącz/wyłącz to przełączniki-pigułki (`sw()`, `bindSw()`; włączony
granatowy z białą kulką, stan pośredni dla „Wszystkie zadania widoczne”): widoczność spotkania (w nagłówku karty), zadań, wyników
testów, wykładu, konto ucznia. Dodawanie (spotkanie, uczniowie, grupa) przyciskiem ＋ w prawym dolnym rogu (`fab()`), formularz
w arkuszu od dołu (`sheet()`). Rzadsze działania przy uczniu, wykładzie i zadaniu są w menu ⋯. Kartki z kodami tylko w druku
albo po rozwinięciu podglądu. Wybór rozwiązań (ukryte / na żądanie / dla wszystkich) zostaje przełącznikiem segmentowym.

Frekwencja i ruch (2026-12-14, prośba właściciela), zakładka panelu 📊. Ruch: anonimowy licznik wejść `qkolo.ruch` (grupa, dzień,
godzina; wejście = typ `login`, czyli otwarcie aplikacji, także powrót po ≥ 15 min; podgląd prowadzącego się nie liczy), wykres
na dzień i według pory dnia (op `ruch`). Obecność (op `obecnosc`, `obecnoscSet`, `frekwencja`): uczeń jest obecny, gdy w czasie
spotkania (godziny ± 30 min, bez godzin cały dzień) miał otwartą aplikację (`qkolo.aktywnosc`: kod, dzień, godzina; zapis najwyżej
raz na godzinę), działał przy zadaniu (`zdarzenia`) albo ma wynik testu spotkania; ręczna poprawka (`qkolo.obecnosc`) ma
pierwszeństwo. Lista obecności z drukiem i CSV. Aktywność i poprawki znikają z kontem ucznia, są w eksporcie danych; ruch
i aktywność serwer usuwa po 400 dniach.

## Adresy

- `kolo/` – uczeń (logowanie kodem, spotkania, slajdy, zadania, wskazówki, „Potrzebuję pomocy”).
- `kolo/#tablica/SP` – tablica grupy (bez PIN-u, publiczne odczyty bez imion): ekran powitalny z kodem QR, zadanie
  z licznikiem odpowiedzi i rozkładem po zamknięciu, w pracy własnej paski „skończone” i liczba próśb o pomoc.
- `kolo/#panel` – panel (PIN właściciela, ten sam co w Q Maturze): Na żywo (zadanie na tablicę, zamknięcie pytania,
  rozwiązania, slajdy, praca własna, macierz postępów), Spotkania i zadania (edytor z podglądem, import z tekstu,
  wgrywanie PDF slajdów), Uczniowie (dodawanie listą, kartki z kodami do wydruku, eksport i usunięcie danych osoby),
  Grupy i ustawienia (data końca programu, okres przechowywania).

## Serwer i dane

Serwer `supabase/functions/qkolo/app.ts`, adres `QUOZ_API.kolo`, schemat `qkolo` (migracja `20261211210000_qkolo.sql`):
`grupy` (data końca programu), `uczniowie` (kod, imię, grupa, własna data wygaśnięcia), `spotkania` (`otwarte`),
`zadania` (`typ`: otwarte, liczba, wybor; `klucz` nigdy nie wychodzi poza panel; `ukryte`, `rozw_widoczne`),
`prezentacje` (`widoczne_do` – liczba odsłoniętych slajdów) i `slajdy` (obrazy WebP/JPEG/PNG), `odnosniki`
(przepustki do obrazów slajdów na 3 godziny), `zdarzenia` (dziennik ucznia: odp, wsk, gotowe, pomoc; tylko dopisywany),
`zajecia` (stan tablicy grupy i wersja do taniego odpytywania).

Slajdy: prowadzący wgrywa PDF w panelu, przeglądarka zamienia strony na obrazy (pdf.js z `vendor/pdfjs`,
`isEvalSupported: false`) i wysyła je po jednym. Uczeń dostaje obraz tylko odsłoniętego slajdu (sprawdza serwer przy
każdym pobraniu). Zrzutu ekranu nie da się zablokować; pliku PDF uczeń nie dostaje.

Zadania z plików LaTeX: `python3 kolo/narzedzia/tex2kolo.py plik.tex > zadania.txt` (środowiska `zadanie`,
`rozwiazanie`, `\podpowiedz`, opcjonalnie `\odpowiedz{…}` i `\opcje{…}{…}`; TikZ jako SVG, gdy jest pdflatex),
potem w panelu „Wczytaj zadania z tekstu”. Ten sam format można pisać ręcznie (`## Tytuł`, `Odpowiedź:`,
`Wskazówka:`, `Poziom:`, `Rozwiązanie:`).

Wykład do czytania (2026-12-13, prośba właściciela): rozdział spotkania z LaTeX-a (wykład i zadania, w zakresie wersji
dla ucznia, bez ramek dla prowadzącego) jako strona w aplikacji. `python3 kolo/narzedzia/tex2wyklad.py --repo <repo kółka>
tematy/<temat>.tex > wyklad.md` (numer spotkania z `plan_spotkan.tex`, rysunki TikZ jako SVG ze stylami z `styl/`),
potem w panelu przy spotkaniu „Wykład do czytania” → wybór pliku. Tabela `qkolo.wyklady` (migracja
`20261213120000_qkolo_wyklady.sql`: `tresc` – markdown do 4 MB, `widoczny`, `zmiana`). Nowy wykład jest ukryty; uczeń
widzi go tylko w otwartym spotkaniu swojej grupy, a treść pobiera na żądanie (`type: 'wyklad'`, z wersją `z`, więc
ponowne otwarcie nie pobiera treści, gdy się nie zmieniła) i trzyma w pamięci telefonu (czytanie bez sieci). Czytnik:
spis treści, odsyłacze wewnętrzne (`[tekst](#kotwica)`), ramki `:::rodzaj Nagłówek … :::` (definicje, zasady, dowody,
przykłady, zadania, zwinięte rozwiązania), wielkość liter, tło jasne, ciepłe lub ciemne, powiększanie rysunków, druk
(także do PDF). Przy zadaniu, które jest też zadaniem spotkania w Q Kole (ten sam numer w tytule), jest przycisk do
niego; po odpowiedzi „Wróć” prowadzi z powrotem do tego samego miejsca wykładu. Podpowiedzi zostają tylko przy
zadaniach w Q Kole, bo tam liczą się do postępów. Rozwiązania zadań ilustrujących są w wykładzie zwinięte, rozwiązań
zadań do pracy w nim nie ma.

## Dane osobowe

Tylko imię (imię i nazwisko albo pseudonim, jak wpisze prowadzący), kod i skrót PIN-u ustawionego przez ucznia. Imię widzi prowadzący i sam uczeń, nigdy
tablica. Po dacie końca programu logowanie jest zablokowane, a po 30 dniach (decyzja właściciela, 2026-12-11; ustawienie
w panelu) serwer usuwa ucznia kaskadowo z dziennikiem. Eksport i usunięcie danych osoby w panelu, wpisy w
`wspolne.dziennik_dostepu`. Wymagania formalne dla niepełnoletnich jak w CLAUDE.md („Dane osobowe”).

## Testy

`bash tests/supabase/uruchom.sh qkolo` – test API (`tests/supabase/qkolo_test.js`) i e2e ucznia, tablicy i panelu
(`tests/e2e_kolo.py`, także wgranie PDF i oglądanie slajdów), wykład do czytania (`tests/e2e_kolo_wyklad.py`; z trzecim
argumentem – plikiem z `tex2wyklad.py` – zrzuty prawdziwego wykładu). `python3 kolo/narzedzia/tex2kolo.py --test`,
`python3 kolo/narzedzia/tex2wyklad.py --test`.
