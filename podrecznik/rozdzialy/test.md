# 7. Q Test

Sprawdzian, kolokwium albo wejściówka na telefonie. W odróżnieniu od Wyzwania w quizie telefon nie dostaje poprawnych odpowiedzi, a punkty liczy serwer dopiero po zakończeniu testu.

## Pytania

Pytania leżą w karcie **Pytania** arkusza testu: Nr, Wersja, Rodzaj (A–D albo Liczba), Treść, A–D, Poprawna, Pola liczbowe, Wartości, Tolerancja, Punkty, Czas (s), Aktywne, Źródło. Wiersze z tym samym numerem to **wersje jednej pozycji**: każdy uczestnik dostaje losową wersję każdej pozycji i, jeśli ustawiono, losową kolejność odpowiedzi A–D. Wersje jednej pozycji powinny mieć ten sam czas i te same punkty. Rysunek wstawia znacznik `[rys:nazwa]` (plik `test/rysunki/nazwa.svg`).

**Zadanie z krokami** (Rodzaj „Liczba – kroki”): treść wspólna w kolumnie Treść, polecenia kroków w kolumnie Pola liczbowe, oddzielone wierszem `---` (albo średnikiem), wartości kroków w kolumnie Wartości. Uczestnik widzi tylko bieżący krok, zatwierdza go po potwierdzeniu i nie może już zmienić odpowiedzi; dopiero wtedy pojawia się następny krok. Kolumna **Po zatwierdzeniu** (Q) podaje tekst pokazywany po zatwierdzeniu danego kroku, w tej samej kolejności i z tym samym separatorem; pusty fragment nic nie pokazuje. Telefon dostaje ten tekst i treść kolejnego kroku dopiero z serwera, po zatwierdzeniu. Punkty pozycji dzielą się po równo między kroki, a w karcie Odpowiedzi każdy krok ma swój wpis i punkt, np. `a) 3 [1] ; b) 0,8 [0]`.

Arkusz sam wysyła zmiany do bazy w ciągu minuty od edycji („Opublikuj zmiany teraz” robi to od razu) i pobiera wyniki. Menu „Sprawdź pytania” podaje liczbę pozycji, łączny czas, maksimum punktów i wiersze pomijane mimo treści. „Uzupełnij Sterowanie i listy wyboru” dopisuje brakujące ustawienia i listy rozwijane. „Podgląd testu” w panelu losuje zestaw tak jak dla uczestnika i pokazuje go w widoku telefonu, bez zapisu.

## Punktacja

Pozycja A–D: pełne punkty za poprawną odpowiedź, inaczej 0. Pozycja liczbowa może mieć kilka pól; punkty dzielą się po równo między pola, a pole jest poprawne, gdy $|x-v|\le\delta$, gdzie $\delta$ to tolerancja pozycji (domyślnie 0,0006, czyli trzy miejsca po przecinku). Uczestnik wpisuje liczbę całkowitą, ułamek zwykły (`27/256`) albo dziesiętny, z kropką lub przecinkiem, a także wyrażenie z $\pi$ i pierwiastkiem (`3π/2`, `11/6*pi`, `1-pi/2`, `2√3`; przycisk π obok pola); tak samo można zapisać wartość w kolumnie Wartości; pod polem widzi, jak aplikacja odczytała wpis, bez informacji o poprawności. Nie ma punktów za szybkość ani informacji „dobrze/źle” w trakcie.

## Czas

Czas na cały test to suma kolumny Czas wylosowanych pozycji albo liczba minut z ustawienia „Czas na cały test” (Sterowanie albo panel → Więcej). Zegar biegnie na serwerze od startu, więc odświeżenie strony ani zamknięcie telefonu go nie zatrzymuje. Ostrzeżenia pojawiają się 5 minut i minutę przed końcem. Po upływie czasu test kończy się sam z zapisanymi odpowiedziami; zmiany wysłane później niż 8 s po terminie nie są przyjmowane.

## Uczestnik

Podaje numer albumu, imię i nazwisko (i kod dostępu, jeśli jest). Przy „Lista uczestników: Wymagana” podaje sam numer albumu, a nazwisko bierze się z karty Uczestnicy. Testy kółka nie pytają o numer albumu. Przechodzi swobodnie między pytaniami, może oznaczyć pytanie „Wrócę do tego” i zmieniać odpowiedzi do końca czasu. Każda zmiana zapisuje się na serwerze; bez sieci czeka w telefonie i jest ponawiana. Test oddaje się w przeglądzie, który pokazuje pytania bez odpowiedzi.

Na numer albumu przypada **jedna próba w terminie**; drugi telefon z tym samym numerem jest odrzucany. Telefon zapisuje **wyjścia ze strony** (inna karta, inny program, wygaszony ekran): ich liczbę i łączny czas. Zrzutu ekranu strona nie może zablokować.

## Na sali

W `test/#host`: „Otwórz start na … min” i ewentualnie „Włącz kod”. „Pokaż na rzutniku” otwiera ekran z nazwą testu, adresem, kodem i kodem QR (QR sam wpisuje kod). Gdy wszyscy zaczną, „Zamknij start” (albo „Przedłuż o 5 min”); trwające próby kończą się normalnie.

Lista uczestników ma filtry (w trakcie, zakończeni, z wyjściami) i wyszukiwanie. Przy osobie: „Zezwól na ponowny start” (np. po awarii telefonu) i „Zakończ test za uczestnika”, gdy ktoś wyszedł bez oddania testu; zapisane odpowiedzi są oceniane jak zwykle, a raport podaje stan „przez prowadzącego”. Próbę porzuconą po terminie kończy panel przy najbliższym odświeżeniu.

**Analiza pytań** („Pokaż punkty i analizę pytań”): dla każdej pozycji odsetek osób, które zdobyły w niej punkty, i średnia punktów z zakończonych prób. Niski odsetek przy pozycji, którą grupa powinna umieć, to sygnał do omówienia albo do sprawdzenia klucza.

Wyniki: „Pobierz CSV” w panelu albo karta **Wyniki** w arkuszu (uczestnik × pozycja: P1, P2, …), a do tego karty Próby (start, koniec, punkty, wyjścia, sposób zakończenia) i Odpowiedzi (wersja, odpowiedź, punkty, czas ostatniej zmiany). „Nowy termin” (menu Więcej) czyści listę prób w panelu przed kolejnym kolokwium; dane zostają w arkuszu.

## Tryb ćwiczeń

Ustawienie „Tryb ćwiczeń (bez prowadzącego)” służy do samodzielnej nauki, np. przed sprawdzianem w szkole. Start jest wtedy otwarty bez przerwy, a po zestawie uczestnik widzi wynik i kafelki zadań (dobrze, częściowo, jeszcze nie) i może od razu zacząć nowy, wylosowany od początku zestaw. Wyjścia ze strony nie są liczone.

Panel pokazuje osoby (dziś, 7 dni, wszystkie): liczbę zestawów, wyniki, najlepszy wynik i **„W czym pomóc”**, czyli umiejętności, które osoba rozwiązała w całości w mniej niż 70% zestawów, od najsłabszych. Umiejętnością jest wartość kolumny Źródło (najczęstsza wśród wersji pozycji). Pod spodem są umiejętności całej grupy. „Wydrukuj kod QR” drukuje stronę A4 z czterema kartkami do rozcięcia.

## Wiele testów

Kolejne kolokwium z tego samego przedmiotu: ten sam arkusz, stare pytania Aktywne = NIE, „Nowy termin”. Nowy przedmiot: kopia arkusza, w niej „Połączenie z bazą” z nowym skrótem i wpis w `test/testy.js`. Link dla uczestników `test/?t=SKRÓT`, panel `test/?t=SKRÓT#host`. Instrukcja krok po kroku jest w panelu: Więcej → „Testy i nowy przedmiot”.

Link ogólny `test/` (bez `?t=`) domyślnie nie prowadzi do żadnego testu: uczestnik widzi zdanie „W tej chwili nie ma żadnego testu”. Prowadzący może pod nim pokazać swój test: panel testu → Więcej → „Pokaż pod linkiem ogólnym”. Naraz można tak pokazać tylko jeden test; wskazanie nowego zastępuje poprzedni, a „Zdejmij z linku ogólnego” przywraca stan bez testu. Link `test/?t=SKRÓT` działa niezależnie od tego ustawienia.

W testach kółka (`pary: true`) pozycje idą parami: wynik i uzasadnienie. Uzasadnienie otwiera się po wpisaniu wyniku, a wynik zostaje wtedy zablokowany. Wyniki tych testów wczytuje panel Q Koła.
