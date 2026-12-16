# Q Test

Sprawdzian na telefonie z platformy QUOZ. Osobny adres (`/test/`), osobny projekt Apps Script i osobny arkusz, więc wdrożenia nie dotykają quizu.

Adresy: `test/` (uczestnik: numer albumu, imię i nazwisko, ewentualnie kod dostępu), `test/#host` (prowadzący: PIN).

## Czym różni się od trybu „Wyzwanie” w quizie

- Telefon nie dostaje poprawnych odpowiedzi; punkty liczy serwer dopiero po zakończeniu testu.
- Czas na cały test to suma kolumny Czas wylosowanych pytań albo liczba minut z ustawienia „Czas na cały test (min; puste = suma czasów pytań)” (karta Sterowanie albo panel → Więcej → „Czas na cały test…”; zmiana obejmuje próby rozpoczęte później). Serwer liczy go od startu (odświeżenie strony ani zamknięcie telefonu nie zatrzymuje zegara). Przy każdym pytaniu widać sugerowany czas.
- Uczestnik swobodnie przechodzi między pytaniami (nawigator z numerami, „Poprzednie/Następne”) i zmienia odpowiedzi do końca czasu. Każda zmiana zapisuje się na serwerze; bez sieci czeka w przeglądarce i jest ponawiana, także po odświeżeniu strony.
- „Zakończ test” pokazuje pytania bez odpowiedzi i prosi o potwierdzenie. Po upływie czasu test kończy się sam z zapisanymi odpowiedziami.
- Nie ma punktów za szybkość ani informacji „dobrze/źle”; na końcu (opcjonalnie) tylko suma punktów.
- Pozycja testu (kolumna Nr) może mieć kilka wersji; każdy uczestnik dostaje losową wersję każdej pozycji i losową kolejność odpowiedzi A–D.
- Jedna próba na numer albumu w danym terminie. Drugi telefon z tym samym numerem jest odrzucany; prowadzący może zezwolić na ponowny start (np. po awarii telefonu).
- Telefon rejestruje wyjścia ze strony (inna karta, inny program, wygaszenie ekranu): ich liczba i łączny czas trafiają do panelu i do wyników. Zrzutu ekranu strona internetowa nie może zablokować; licznik wyjść i limit czasu na pytanie są tu jedyną realną przeszkodą.

## Uruchomienie (jednorazowo)

1. Utwórz nowy arkusz Google, np. „Q Test – sprawdziany” (w folderze Q), albo prześlij gotowy plik z bankiem pytań i otwórz go jako arkusz Google.
2. Rozszerzenia → Apps Script, wklej całość `test/apps_script.gs`, zapisz.
3. Wróć do arkusza i odśwież stronę; w menu „Q Test” wybierz „Przygotuj arkusz i ustaw PIN…”. Brakujące karty (Sterowanie, Pytania, Uczestnicy, Próby, Odpowiedzi) powstaną same.
4. Apps Script → Wdróż → Nowe wdrożenie → Aplikacja internetowa; wykonuj jako: ja; dostęp: każdy.
5. Adres wdrożenia wpisz w `test/index.html` w `var SCRIPT_URL=""`.
6. Plik → Ustawienia → Strefa czasowa: ustaw strefę arkusza na (GMT+01:00) Warszawa; tak samo w Apps Script → Ustawienia projektu. Godziny wpisywane ręcznie w Sterowaniu arkusz odczytuje w swojej strefie.
7. Menu „Q Test” → „Sprawdź pytania” pokazuje liczbę pozycji, łączny czas i maksimum punktów.

## Arkusz

**Sterowanie**: nazwa i podtytuł testu, PIN, paleta, okno startu (od–do; puste = test zamknięty), kod dostępu, lista uczestników (Dowolna / Wymagana), wynik po zakończeniu (Pokaż punkty / Nie pokazuj), losowa kolejność odpowiedzi, tolerancja domyślna odpowiedzi liczbowych, sesja (nadaje panel), kartka z obliczeniami (Tak / Nie: prośba o podpisaną kartkę w zasadach i na końcu), komunikat na koniec (puste: „Poprawne odpowiedzi omówimy po zakończeniu testu przez wszystkich.”). Menu „Uzupełnij Sterowanie i listy wyboru” (od v1.7) dopisuje brakujące pola, ustawia listy rozwijane w Sterowaniu i w kolumnach Rodzaj, Poprawna i Aktywne karty Pytania oraz objaśnienia w nagłówkach. „Sprawdź pytania” podaje numery wierszy pomijanych mimo treści.

Po przeniesieniu do bazy menu „Q Test” zaczyna się od poleceń codziennych (sprawdzanie pytań, publikacja, wyniki, kopie). „Połączenie z bazą” z nowym skrótem w kopii skoroszytu zakłada nowy test i od razu proponuje przeniesienie.

**Pytania**: Nr | Wersja | Rodzaj (A–D / Liczba) | Treść | A | B | C | D | Poprawna (A–D) | Pola liczbowe | Wartości | Tolerancja | Punkty | Czas (s) | Aktywne | Źródło.
- Wzory: `$…$` w tekście, `$$…$$` jako wzór wyświetlany (KaTeX), także w odpowiedziach i etykietach pól.
- Rysunek: `[rys:nazwa]` w treści lub odpowiedzi wstawia plik `test/rysunki/nazwa.svg` (nazwa z małych liter, cyfr i łączników).
- Wiersze z tym samym Nr to wersje jednej pozycji; powinny mieć ten sam czas i punkty („Sprawdź pytania” ostrzega).
- Liczba: do kilku pól w jednym pytaniu (etykiety i wartości oddzielone średnikiem); punkty dzielą się po równo między pola. Wartość może być ułamkiem (`27/256`) albo wyrażeniem z π i pierwiastkiem (`11/6*pi`, `1-pi/2`, `2√3`). Uczestnik wpisuje liczbę całkowitą, ułamek zwykły, dziesiętny (kropka lub przecinek) albo takie wyrażenie; odpowiedź jest poprawna, gdy błąd ≤ tolerancja (domyślnie 0,0006, czyli trzy miejsca po przecinku).
- Liczba – kroki: kroki zadania w kolumnie Pola liczbowe, oddzielone wierszem `---` (albo średnikiem), wartości kroków w kolumnie Wartości. Kroki pokazują się po kolei, zatwierdzony krok jest zablokowany (serwer odrzuca zmianę), punkty dzielą się po równo między kroki. Kolumna Q „Po zatwierdzeniu” podaje teksty pokazywane po zatwierdzeniu kolejnych kroków (ten sam separator; pusty fragment nic nie pokazuje). Telefon dostaje treść kroku i tekst po zatwierdzeniu dopiero od serwera. W karcie Odpowiedzi: `a) 3 [1] ; b) 0,8 [0] ; c) (brak) [0]`. „Sprawdź pytania” w arkuszu (do v1.7) nie zna π w kolumnie Wartości i wymienia takie wiersze jako pomijane; baza je przyjmuje.

**Uczestnicy**: Nr albumu | Imię i nazwisko. Potrzebne tylko przy „Lista uczestników: Wymagana”; wtedy uczestnik podaje sam numer albumu, a nazwisko bierze się z listy.

**Próby**: jeden wiersz na próbę (punkty, wyjścia z aplikacji, stan, liczba odpowiedzi, sposób zakończenia). **Odpowiedzi**: po zakończeniu jeden wiersz na pozycję (wersja pytania, ostateczna odpowiedź, punkty, moment ostatniej zmiany). **Wyniki**: tabela uczestnik × pozycja (P1, P2, …), odświeżana po każdym zakończonym teście, z panelu albo z menu.

## Na sali

1. Panel `#host`: w karcie startu „Otwórz start na … min” i ewentualnie „włącz kod”. „Pokaż na rzutniku” otwiera ekran dla sali: nazwa testu, adres, kod dostępu i kod QR, stan startu i liczba osób, bez nazwisk i numerów albumów (Esc zamyka). Kod QR prowadzi do `test/?k=KOD` (z `?t=` przy innych testach) i sam wpisuje kod w formularz; parametr znika z paska adresu.
2. Uczestnicy otwierają `…/quoz/test/` albo skanują kod QR, wpisują numer albumu, imię i nazwisko (i kod) i zaczynają.
3. Gdy start jest otwarty, karta startu pokazuje „Zamknij start” i „Przedłuż o 5 min”. Trwające próby kończą się normalnie.
4. Lista uczestników ma filtry (w trakcie, zakończeni, z wyjściami) i wyszukiwanie; dotknięcie wiersza pokazuje szczegóły, „Zakończ test za uczestnika” (gdy ktoś wyszedł, nie kończąc testu w telefonie: zapisane odpowiedzi są oceniane tak samo jak po zakończeniu w telefonie, a w raporcie stan „przez prowadzącego”) i „Zezwól na ponowny start”. „Pokaż punkty i analizę pytań” dodaje punkty oraz dla każdej pozycji odsetek osób z punktami i średnią z zakończonych prób.
5. Wyniki: „Pobierz CSV” w panelu albo karta Wyniki w arkuszu. „Nowy termin” (menu „Więcej”) czyści listę prób w panelu (dane zostają w arkuszu).

Uczestnik może oznaczyć pytanie „Wrócę do tego pytania” (tylko na swoim telefonie). „Przejrzyj odpowiedzi i zakończ test” (oraz „Przegląd” na ostatnim pytaniu) pokazuje siatkę pytań z odpowiedziami i oznaczeniami; test oddaje się dopiero tam. Na 5 minut i na minutę przed końcem pojawia się ostrzeżenie. Pole liczbowe pokazuje pod spodem, jak aplikacja odczytała wpis (bez informacji o poprawności).

Zmiany wysłane później niż 8 s po terminie nie są przyjmowane. Próbę porzuconą po terminie (zamknięty telefon) kończy panel prowadzącego przy najbliższym odświeżeniu, z odpowiedziami zapisanymi wcześniej. Karta Próby pokazuje, czy test zakończył uczestnik, czy upływ czasu.

## Tryb ćwiczeń (bez prowadzącego)

Ustawienie testu „Tryb ćwiczeń (bez prowadzącego)” (Tak / Nie) w karcie Sterowanie albo w panelu („Więcej → Włącz tryb ćwiczeń”). Służy do samodzielnych ćwiczeń, np. przed sprawdzianem w szkole; kolokwia i sprawdziany zostają w zwykłym trybie.

- Start jest otwarty bez przerwy (pola „Test otwarty od/do” nie mają znaczenia). Kod dostępu działa jak zwykle; kod QR wpisuje go sam.
- Po zakończeniu zestawu uczestnik widzi wynik i kafelki zadań (dobrze, częściowo, jeszcze nie), a przyciskiem „Rozwiąż nowy zestaw” od razu zaczyna kolejny, wylosowany od początku. Imię zostaje w przeglądarce. Przy „Wynik po zakończeniu: Nie pokazuj” kafelków i punktów nie ma.
- Zestaw porzucony na jednym urządzeniu kończy się z zapisanymi odpowiedziami, gdy ta sama osoba zacznie na innym („przerwana”). Wyjścia ze strony nie są rejestrowane.
- Panel pokazuje osoby (dziś, ostatnie 7 dni, wszystkie): liczbę zestawów, wynik każdego, najlepszy wynik, „W czym pomóc” (umiejętności rozwiązane w całości w mniej niż 70% zestawów, najsłabsze najpierw) i tabelę zadań w każdym zestawie, a pod spodem umiejętności całej grupy. Nazwą umiejętności jest kolumna Źródło karty Pytania (najczęstsza wśród wersji pozycji).
- „Wydrukuj kod QR” drukuje stronę A4 z czterema kartkami do rozcięcia: nazwa testu, kod QR, krótka instrukcja i adres.
- Karta Wyniki ma wtedy wiersz na każdy zestaw (kolumna „Próba”), a nagłówki P1, P2, … zawierają nazwy umiejętności. Wartość ustawienia zmieniona w panelu wraca do karty Sterowanie (bez nowej wersji Apps Script).

Test: `python3 tests/supabase/qtest_cwiczenia.py` (uruchamia go `bash tests/supabase/uruchom.sh qtest`).

## Wiele testów i przedmiotów

Kolejne kolokwium z tego samego przedmiotu: ten sam skoroszyt (zabezpieczyć kartę Wyniki, stare pytania Aktywne = NIE, „Nowy termin”). Nowy przedmiot: kopia skoroszytu, w niej „Połączenie z bazą” z adresem `…/functions/v1/qtest/<nowy skrót>` (arkusz zapyta, czy to nowy test, i przeniesie go do bazy) oraz wpis w `test/testy.js` (skrót, nazwa, adres); link dla uczestników `test/?t=SKRÓT`, panel `test/?t=SKRÓT#host`. Link bez `?t=` (link ogólny) domyślnie nie prowadzi do żadnego testu (uczestnik widzi „W tej chwili nie ma żadnego testu”); prowadzący może pokazać pod nim swój test w panelu: „Więcej → Pokaż pod linkiem ogólnym” (najwyżej jeden test naraz, kolumna `ogolny` w `qtest.testy`). Pełna instrukcja krok po kroku jest w panelu prowadzącego w menu „Więcej → Testy i nowy przedmiot”. Dane w przeglądarce (próba, PIN) są zapisywane osobno dla każdego testu.

„Podgląd testu” w panelu losuje zestaw pytań tak jak dla uczestnika (polecenie `preview`, bez kluczy) i pokazuje go w widoku telefonu; nic nie jest zapisywane, a próba nie powstaje. Panel pokazuje też, czy test zakończył uczestnik, czy upływ czasu (pole `why`).

## Duża grupa (wydajność)

Aplikacja Apps Script działa w imieniu właściciela, więc wszystkie telefony korzystają z jednego limitu jednoczesnych wykonań (30 na użytkownika). Dlatego serwer trzyma ustawienia i pytania w pamięci podręcznej (ustawienia 30 s, pytania 2 min; ręczna edycja arkusza i zmiany z panelu od razu ją czyszczą), blokada obejmuje tylko stan próby, a zapisy do arkusza dzieją się po jej zwolnieniu. Karta Próby dostaje wiersz przy starcie i przy zakończeniu (postęp na żywo jest w panelu), karta Wyniki odświeża się najwyżej co 45 s; zaległe odświeżenie robi panel prowadzącego albo menu „Odśwież kartę Wyniki”. Telefon wysyła zmiany paczkami (2 s po ostatniej zmianie), a po błędzie ponawia z rosnącym, losowo rozrzuconym odstępem; panel odpytuje serwer co 8 s.

## Wygląd uczestnika

Na ekranie startowym (także przed otwarciem testu) jest odnośnik „Mój wygląd”, prowadzący do wspólnego profilu QUOZ (`/profil/`): skórka (np. Stokrotki, Maki, Nocna, Wysoki kontrast), czytelna czcionka, wielkość tekstu, spokojny tryb, haptyka. Profil zapisuje się tylko w przeglądarce telefonu, bez konta i danych osobowych. Własna skórka uczestnika ma pierwszeństwo przed paletą z Sterowania; „Jak ustawił prowadzący” przywraca paletę prowadzącego.

## Kopia zapasowa

Menu arkusza → „Kopia zapasowa: włącz co tydzień”, jak w pozostałych modułach (podfolder Kopie, 8 najnowszych kopii).
