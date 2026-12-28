# 2. Elementy wspólne

## Uczestnik i prowadzący

Każde urządzenie jest w jednym z dwóch trybów. **Uczestnik** (domyślnie) nie widzi nigdzie odnośników do paneli: ani w menu, ani przy kafelkach strony głównej, ani na ekranach modułów. **Prowadzący** to urządzenie, na którym zapisano PIN któregoś panelu albo użyto „Wejścia dla prowadzących” w stopce strony głównej. Menu prowadzi wtedy do paneli, a w bieżącym module przełącza między widokami prowadzącego i widokiem uczestnika. Ten podręcznik też otwiera się tylko w trybie prowadzącego.

„Wyloguj z paneli” w menu usuwa z urządzenia zapamiętane PIN-y wszystkich modułów i wraca do trybu uczestnika. Warto z tego korzystać na komputerze w sali.

Na stronie głównej nie wpisuje się kodów. Kod gry Q Impo i kod sesji Q Pytań podaje się po wejściu do modułu przyciskiem na kafelku, a kod QR i link z kodem prowadzą od razu do gry lub sesji.

## PIN-y paneli

Każdy panel ma własny PIN. Serwer przechowuje tylko jego skrót (PBKDF2 z losową solą), nigdy sam PIN. Po 10 błędnych PIN-ach w ciągu 10 minut serwer odrzuca dalsze próby z tego adresu internetowego do końca tych 10 minut; próby wysłane jednocześnie też się liczą. Urządzenie, na którym w ostatnich 90 dniach podano dobry PIN, ma własny licznik, więc błędne próby uczestników, także w tej samej sieci Wi-Fi, nie zamykają na nim panelu. Dlatego przed zajęciami i grą warto otworzyć panel na urządzeniu, z którego będzie się prowadzić. Panelu na nowym urządzeniu można w czasie blokady użyć przez inną sieć, np. dane komórkowe. „Wyloguj z paneli” i zmiana PIN-u kasują to rozpoznanie. Prawdziwy PIN ma co najmniej 8 cyfr. PIN 1213 występuje wyłącznie w danych testowych w repozytorium.

Q Matura, Q Koło, Q Impreza i Q Regaty korzystają z PIN-u właściciela; w Q Imprezie gospodarz wydarzenia ma dodatkowo własny PIN tylko do swojego wydarzenia. Nauczyciele w Q Maturze mają własne PIN-y i widzą tylko swoich uczniów. Zapomniany PIN właściciela ustawia się na nowo stroną `podrecznik/nowy-pin.html`: przeglądarka liczy skrót nowego PIN-u (PIN nie opuszcza urządzenia), a gotowe polecenie wkleja się w Supabase → SQL Editor. Polecenie zdejmuje też blokadę po błędnych próbach i wypisuje kody wydarzeń Q Imprezy.

## Menu QUOZ

Na komputerze menu otwiera okrągły przycisk w lewym dolnym rogu, na telefonie pasek na dole ekranu (u prowadzącego) albo dyskretny przycisk (w widoku uczestnika). Na ekranach uczestnika w trakcie gry, testu czy fiszek menu nie ma, żeby nie zasłaniało odpowiedzi. Q Matura ma własne menu z szufladą.

## Nowy QUOZ (w budowie)

Pod adresem `nowy/` powstaje nowa strona główna. Działa obok obecnej, na tych samych PIN-ach i danych. **Start** pokazuje wszystkie moduły na jednym ekranie: „Na żywo” (Quiz, Głosowanie, Pytania z sali, Kolokwium, Impostor, Impreza) i „Nauka” (Matura, Fiszki, Kółko). Na górze jest to, co trwa, z powrotem do prowadzenia. Gdy nic nie trwa, widać najbliższe zaplanowane kolokwium albo ostatnio używany moduł.

Dotknięcie modułu otwiera okno z ustawieniami z ostatniego razu. Sesję pytań, grę Impostor i start kolokwium (moduł Q Test) uruchamia się od razu z tego okna, Quiz i Głosowanie otwierają na razie dotychczasowy panel. Zielona kropka oznacza moduł, który trwa: gra rozpoczęta w ostatnich 6 godzinach, otwarta sesja pytań z ostatniej doby, otwarty start kolokwium. Stan odświeża się co minutę i po powrocie na stronę. Sesje pytań widać po zalogowaniu do ich panelu, a grę Impostor na urządzeniu, na którym powstała.

Uczestnik ma przycisk **Mam kod**: wpisuje kod z ekranu sali, a QUOZ otwiera właściwy moduł. Skórki nowej strony (domyślna Galeria; do wyboru także Galeria jasna, Galeria japońska, Galeria – plaża, Morska, Plaża, Dzienna, Hygge, Notatki, Tablica i skórki z profilu) nie zmieniają jeszcze wyglądu modułów; wyjątkiem są karty Impostora, które przy skórkach Galeria i Galeria jasna mają na tym samym urządzeniu własne rysunki. W Galerii japońskiej na każdym rysunku jest czerwona pieczęć z dwoma znakami, które nazywają aktywność, na przykład 問答 (pytania i odpowiedzi) w Quizie i 暗記 (zapamiętywanie) w Fiszkach. W skórce Plaża kafelki na Starcie nie mają opisów, tylko rysunek i nazwę. We wszystkich skórkach z rodziny Galerii każdy moduł ma własną ilustrację, u góry jest pasek tego, co trwa (przy Quizie i Głosowaniu z postępem), a menu unosi się nad treścią na dole ekranu; na telefonie opisy modułów są ukryte. Większość skórek ma w nagłówku Startu własny obraz, na przykład górę Fudżi z gałęzią wiśni albo misę na tle Himalajów; gdy coś trwa, liczba na obrazie to liczba osób, przy Pytaniach z sali liczba pytań, a przy Głosowaniu numer tematu.

## Mój wygląd

Strona `profil/` pozwala uczestnikowi wybrać skórkę: domyślną Morską (pierwsze kolory QUOZ) albo jedną z tych samych co w Q Maturze (Bezpieczne dla daltonistów, Stokrotki, Maki, Japonia, Misa tybetańska, Alhambra, ciemny Nokturn), a także ciemną skórkę Gatsby (czerń, złoto, art déco; przygotowaną dla Q Imprezy, nieobecną w Q Maturze), czytelną czcionkę Atkinson Hyperlegible, wielkość tekstu (100, 115 lub 130%), spokojny tryb bez animacji, wyczuwalne kliknięcia (wibracja) i ozdoby świąteczne. Ustawienia zostają tylko w przeglądarce, bez konta. Skórka zawsze ma pierwszeństwo przed paletą z ustawień modułu, dlatego panele Quizu i Impo nie pokazują już pola „Paleta kolorów”. Q Matura ma te same skórki we własnych Ustawieniach. Kto miał zapisaną dawną skórkę Nocną, dostaje Nokturn, a pozostałe dawne skórki (Jasna, Morska, Brazylia, Wysoki kontrast) i dawne „Jak ustawił prowadzący” przechodzą do Morskiej.

## Motyw świąteczny

Przełącznik jest w panelu Quizu (Ustawienia, karta „Motyw świąteczny całego QUOZ”). Włączony dodaje we wszystkich modułach ozdoby rysowane kredką: wioskę, choinkę, girlandę i śnieg. Kolory modułów i skórek pozostają bez zmian. Telefony sprawdzają przełącznik najwyżej co 30 minut i tylko od listopada do stycznia. Podgląd bez włączania: dopisek `?swieta=1` w adresie dowolnej strony. Uczestnik może wyłączyć ozdoby w „Mój wygląd”.

## Wzory i rysunki

Wzory wpisuje się w LaTeX-u: `$…$` w tekście, `$$…$$` jako wzór wyświetlany. Rysuje je KaTeX we wszystkich modułach, także w odpowiedziach, wyjaśnieniach, kartach fiszek i pytaniach z sali. Rysunki w Q Teście wstawia znacznik `[rys:nazwa]`.

## Licznik wejść

Zakładka **Ruch** w panelu Quizu pokazuje wejścia na strony całego QUOZ: dziś, w ostatnich 7, 30 i 90 dniach (wykres do 400 dni wstecz), w podziale na moduły i osobno dla stron uczestników, paneli i ekranów dla sali.

Metoda: strona wysyła jedno zgłoszenie kilka sekund po wczytaniu, więc szybkie odbicia się nie liczą. Licznik nie używa ciasteczek i nie zapisuje adresu IP. W przeglądarce zostaje tylko data ostatniego wejścia na daną stronę, dzięki czemu serwer liczy **urządzenia dziennie**: to samo urządzenie na tej samej stronie liczy się raz na dzień, a każde wczytanie strony to jedno **wejście**. Boty i przeglądarki sterowane automatycznie są pomijane. Q Koło i Q Fiszki mają dodatkowo własne liczniki z podziałem na grupy (rozdziały 8 i 10).

## Okna i udostępnianie

Q Impo, Q Pytania i Q Fiszki używają wspólnych okien potwierdzeń zamiast systemowych okienek przeglądarki. Działania nieodwracalne (usunięcie sesji, grupy, ucznia) mają w oknie czerwony przycisk i wymagają potwierdzenia. Przycisk udostępniania korzysta z udostępniania telefonu, a na komputerze kopiuje link.

## Prace serwisowe

Na czas prac przy serwerze Q Matury wpisuje się komunikat w `QUOZ_SERWIS` w `quoz-config.js`. Aplikacja ucznia wyświetla go i wstrzymuje połączenia, a wyniki czekają w telefonie i wysyłają się po zakończeniu prac.

## Ochrona przed nadużyciami

Serwer przyjmuje z jednego adresu najwyżej 1200 żądań na minutę na moduł i odrzuca żądania większe niż 250 kB. To z dużym zapasem wystarcza na zajęcia, także gdy cała sala jest za jednym routerem. Teksty od uczestników są neutralizowane na stronach, a w arkuszach zapisywane jako zwykły tekst, nawet gdy zaczynają się od „=”. Strony nie są indeksowane przez wyszukiwarki, a biblioteki ładują się z repozytorium (`vendor/`), nie z cudzych serwerów.

## Dane osobowe

Dane osobowe (imiona, numery albumów, wyniki) są wyłącznie na serwerze, nigdy w repozytorium ani w adresach stron. Zbieramy tylko to, czego wymaga funkcja. Moduły z kontami (Q Matura, Q Koło, Q Fiszki) pozwalają w panelu usunąć dane osoby, a Q Matura i Q Koło także pobrać je w pliku. W tych dwóch modułach serwer zapisuje w dzienniku dostępu (`wspolne.dziennik_dostepu`), kto i kiedy oglądał, pobierał albo usuwał dane ucznia. Okresy przechowywania podają rozdziały modułów.
