# 3. Quiz

Quiz ma trzy tryby, wybierane w ustawieniu **Tryb gry**: Na żywo, Wyzwanie (każdy gra sam, w dowolnej chwili) oraz Głosowanie i opinie (rozdział 4). Osobno działa Grand Prix, czyli cykl rund Wyzwania z sumowaną punktacją.

## Pytania

Pytanie ma cztery odpowiedzi A–D, odpowiedź Prawda/Fałsz albo odpowiedź liczbową z tolerancją. Może mieć wyjaśnienie, które pojawia się po odsłonięciu odpowiedzi, oraz zdjęcie albo nagranie z folderu na Dysku (ustawienie „Folder ze zdjęciami i nagraniami”). Nagranie bez pliku aplikacja wyszukuje w iTunes i odtwarza jego krótki fragment.

Pytania należą do **kategorii** (np. przedmiot „Analiza matematyczna 3”) i mogą mieć **podkategorię** (kolumna P, np. W8, W9 dla wykładów). Do gry trafiają aktywne pytania z kategorii z ustawienia „Kategoria do gry”, a gdy zaznaczono „Podkategorie do gry”, tylko z nich. „Liczba pytań w quizie” ogranicza ich liczbę. **Runda quizu** dzieli kategorię na kolejne paczki: runda 2 przy 10 pytaniach to pytania 11–20.

Pytania, tematy i ustawienia redaguje się w panelu (zakładki Pytania, Głosowania i opinie, Ustawienia). Zakładka Pytania ma wyszukiwanie, filtry, włączanie i wyłączanie, zmianę kolejności i edycję. „Wczytaj z pliku” przyjmuje XLSX albo CSV w układzie karty Pytania (kolumny A–P) i dopisuje pytania albo zastępuje całą listę. „Eksport” zapisuje listę (całą albo po filtrze) jako XLSX, CSV albo kopię do nowego arkusza Google. Arkusz quizu dostaje kopię pytań i tematów co około 5 minut. Pytania z karty arkusza można wysłać do bazy z menu „Quiz” → „QUOZ: …”.

**Pytania użyte w grach.** Pytanie pokazane w grze na żywo dostaje na liście datę ostatniej gry. Gra Wyzwania i Grand Prix nie oznacza pytań. Po grze i w lobby zakładka Prowadzenie podaje, ile pytań z bieżącej kategorii już użyto, a przycisk **Wyłącz użyte** wyłącza je wszystkie naraz. Ten sam przycisk jest w zakładce Pytania i działa tam na pytania wybrane filtrem kategorii, podkategorii i wyszukiwaniem. Filtr „Użyte w grach” pokazuje same użyte pytania, a **Włącz użyte** przywraca je do gry. Próbna gra też oznacza pytania.

„Przejrzyj quiz” pokazuje pytania w kolejności i wyglądzie z gry, bez uruchamiania jej. Tak najłatwiej sprawdzić wzory przed zajęciami.

## Punktacja

Za poprawną odpowiedź gracz dostaje od 500 do 1000 punktów, tym więcej, im szybciej odpowie:

$$\text{punkty}=\operatorname{round}\big(f\cdot(500+500\,s)\big),\qquad s=\max\Big(0,\ 1-\frac{t}{T}\Big),$$

gdzie $t$ to czas odpowiedzi, a $T$ to „Czas na pytanie”. Dla pytań A–D i Prawda/Fałsz $f=1$. Dla pytania liczbowego z tolerancją $\delta$ i błędem $e\le\delta$ mamy $f=1-\frac{e}{2\delta}$: odpowiedź dokładna dostaje pełną pulę, a odpowiedź na granicy tolerancji połowę. Przykład: poprawna odpowiedź po 5 s przy czasie 20 s daje $500+500\cdot0{,}75=875$ punktów.

**Bonus za serię** (opcjonalny) dodaje +100 za drugą poprawną odpowiedź z rzędu, +200 za trzecią i tak dalej, najwyżej +500 za pytanie. Pytanie bez odpowiedzi przerywa serię.

## Gra na żywo

Prowadzący otwiera **Ekran dla sali** (`v2/#tv`) na rzutniku. Uczestnicy skanują kod QR, podają pseudonim (niepowtarzalny w grze) i, jeśli prowadzący włączył „Dane uczestnika”, np. numer indeksu. Dane uczestnika nie pojawiają się na ekranie. Kod QR jest w rogu ekranu przez całą grę, więc spóźnieni mogą dołączyć w każdej chwili.

W trakcie gry telefon uczestnika pokazuje po każdym pytaniu poprawną odpowiedź, punkty za to pytanie, serię i wyjaśnienie. Suma punktów oraz miejsce gracza i drużyny pojawiają się na telefonie dopiero po zakończeniu gry.

Grę prowadzi się z zakładki **▶ Prowadzenie**, także na telefonie. Jeden duży przycisk wykonuje następny krok: start, odsłonięcie, następne pytanie, wynik końcowy. Obok są ranking, przerwa i dyskusja. Prowadzący widzi tam poprawną odpowiedź, liczbę odpowiedzi i treść następnego pytania. Na komputerze z zalogowanym panelem ekran dla sali ma własny pasek, który chowa się po 3 sekundach. Skróty: spacja albo strzałka w prawo (także pilot do prezentacji) to następny krok, R to ranking, P przerwa. „Zakończ grę i zacznij od nowa” przenosi grę do wyników; odpowiedzi nie są kasowane.

**Pytania w skórce Gatsby** mają grubszy krój Josefin Sans i są półtora raza większe niż w pozostałych skórkach, na ekranie dla sali i na telefonie. Długie pytanie zmniejsza się samo, żeby odpowiedzi zmieściły się na ekranie.

**Dżingiel przed pierwszym pytaniem** wybiera się w lobby (zakładka Prowadzenie) albo w Ustawieniach: krótki w barwach skórki, „Kredka” (litery rysowane na kartce, gwizd i gitara), „Wycinanka” (kolorowe papiery, marimba i klaśnięcia) albo sylwestrowy, czarno-złoty. Po „Start gry” ekran dla sali odtwarza animację z muzyką (sylwestrowy 8 sekund, pozostałe 3 sekundy), a pierwsze pytanie pojawia się samo po 9,5 sekundy przy sylwestrowym i po 4,5 sekundy przy pozostałych; czas na odpowiedź liczy się dopiero od tej chwili. „Podgląd” odtwarza wybrany dżingiel w oknie panelu, a „Wróć do panelu” zamyka go w każdej chwili. „Pomiń dżingiel” od razu przechodzi do pytania. Przeglądarka odtworzy dźwięk dopiero po jednym kliknięciu na ekranie dla sali, o czym przypomina napis w lobby. Dżingiel krótki i sylwestrowy pokazują też nazwę i podtytuł quizu.

Ustawienia przebiegu: czas na pytanie, zmiana odpowiedzi w czasie pytania, losowa kolejność pytań (ta sama dla wszystkich w danej grze), co pokazuje telefon (same przyciski A–D albo pytanie z odpowiedziami), gra z przerwami z tekstem planszy przerwy. **Drużyny** (nazwy po przecinku, do 12) każą wybrać drużynę przy dołączaniu, a ranking drużyn liczy średnią albo sumę punktów członków.

**Wyniki na ekranie dla sali.** W ustawieniach, w sekcji „Wyniki na ekranie sali”, wybiera się osobno widok rankingu w trakcie gry, wyników na przerwie i wyniku końcowego. Domyślnie są to Wieżowce, Reflektory i Podium, a w każdym z tych miejsc można wybrać inny widok albo zwykłą listę. Zmiana działa od razu, także w trakcie gry. Widoki pokazują do 20 najlepszych graczy i biorą kolory ze skórki ustawionej w przeglądarce ekranu dla sali. Kończą się nad paskiem prowadzenia, więc pasek niczego nie zasłania.

- **Wieżowce**: każdy gracz ma swój wieżowiec, stale w tym samym miejscu, w kolejności alfabetycznej. Wysokość odpowiada punktom, a okna świecą po dobrej odpowiedzi na ostatnie pytanie.
- **Piramida szampana**: im wyższe miejsce, tym wyższe piętro. Strzałka pokazuje, o ile miejsc gracz przesunął się po ostatnim pytaniu.
- **Wyścig**: pierwsza dziesiątka na torach, następna dziesiątka pod nimi. Płomień oznacza liczbę dobrych odpowiedzi z rzędu.
- **Reflektory** (ranking i przerwa): największy awans po ostatnim pytaniu, najdłuższa trwająca seria dobrych odpowiedzi i prowadzący w rankingu. Awans i serię wybiera się spośród 20 najlepszych.
- **Podium** (wynik końcowy): od razu widać miejsca od czwartego, a trzecie, drugie i pierwsze prowadzący odsłania po kolei tym samym przyciskiem co następne pytanie. Do odsłonięcia pierwszego miejsca telefony nie pokazują wyniku.

Gracz bez zdjęcia ma w kółku inicjały. Na telefonie i w oknie węższym niż 900 pikseli ekran dla sali pokazuje listę.

**Zdjęcia graczy.** Ustawienie „Zdjęcia graczy (gra na żywo)” (sekcja Uczestnicy) jest domyślnie wyłączone. Po włączeniu gracz może przed dołączeniem albo w lobby zrobić sobie zdjęcie lub wybrać je z galerii. Zdjęcie jest nieobowiązkowe; kto go nie doda, ma w kółku pierwszą literę pseudonimu. Kółka widać w lobby (z pseudonimem pod spodem), w czołówce po odsłonięciu odpowiedzi, w rankingu, na przerwie i w wyniku końcowym. Dopóki nikt nie doda zdjęcia, ekran wygląda jak dotąd.

Zdjęcia pokazują tylko ekran dla sali i panel, w przeglądarce zalogowanej PIN-em prowadzącego. Bez zalogowania ekran dla sali pokazuje litery. Gracz usuwa swoje zdjęcie w lobby, na przerwie, w rankingu albo po grze. Prowadzący usuwa je w zakładce Prowadzenie, a gracz nie doda wtedy kolejnego w tej grze. Zdjęcia nie trafiają do wyników ani do arkusza. Serwer kasuje je, gdy zaczyna się nowa gra albo gdy wyłączysz ustawienie. Zdjęcia starszego niż 24 godziny nie pokazuje, a kasuje je przy najbliższym wejściu na dowolną stronę QUOZ. Kopie zapasowe bazy znikają po 7 dniach.

**Reakcje graczy.** W grze na żywo gracz ma na dole telefonu pięć ikonek: serce, brawa, śmiech, zdziwienie i konfetti. Dotknięta ikonka po chwili leci przez ekran dla sali, podpisana pseudonimem. Każdy może wysłać jedną na 10 sekund; pasek pod ikonkami pokazuje, ile zostało do następnej. Gdy na ekranie jest pytanie, dyskusja albo odpowiedź, ikonki lecą tylko pasem po prawej stronie, pod kodem QR, i nie zasłaniają treści. W lobby, w rankingu, na przerwie i po grze korzystają z całego ekranu. Jeśli wiele osób wyśle to samo naraz, jedna ikonka leci z kilkoma podpisami. Reakcje nie wpływają na punkty i nie trafiają do wyników ani do arkusza.

Reakcje są domyślnie włączone. Wyłącza je przełącznik w zakładce Prowadzenie, także w trakcie gry, albo ustawienie „Reakcje graczy (gra na żywo)” w sekcji Uczestnicy. Na ekranie dla sali otwartym na telefonie podczas pytania ich nie widać, bo nie ma tam wolnego miejsca.

**Ponowne głosowanie** (peer instruction, metoda Mazura): po pierwszym głosowaniu ekran pokazuje rozkład odpowiedzi bez wskazania poprawnej, uczestnicy dyskutują w parach i głosują drugi raz, a dopiero potem następuje odsłonięcie. Wyniki pokazują oba rozkłady. Duża zmiana między turami wskazuje pytania warte omówienia.

## Wyzwanie

Quiz jest otwarty w oknie „otwarty od–do”, a każdy rozwiązuje go sam, w dowolnej chwili. Punktacja jak na żywo. Prowadzący ustala **limit prób** i **zasadę punktów**: najlepsza próba albo tylko pierwsza. „Odblokowane pytania” udostępniają pytania stopniowo. Po grze uczestnik widzi swoje miejsce, odsetek graczy z niższym wynikiem i pierwszą dziesiątkę; ranking po grze można wyłączyć. Pseudonim jest zarezerwowany dla urządzenia, które użyło go pierwsze.

**Powrót do przerwanej gry.** Po odświeżeniu albo zamknięciu strony gra wraca na tym samym urządzeniu do tego samego pytania, z zachowanym wynikiem i serią. Czas pytania biegnie także wtedy, gdy strona jest zamknięta, a na rozstrzygnięte pytanie nie można odpowiedzieć ponownie. Po powrocie pod odpowiedzią i na ekranie przerwy jest przycisk „Zakończ tę grę”: zapisuje dotychczasowy wynik jako podejście i zwalnia telefon dla kolejnej osoby. Zapis gry znika po tygodniu albo po zmianie zestawu pytań; jeśli nie ustawiono „otwarty od”, zestaw zmienia się codziennie.

## Grand Prix

Cykl rund Wyzwania z sumą punktów. Rundy, ich daty i pule pytań (kategorie) wpisuje się w karcie **Terminarz GP** arkusza, a arkusz przesyła terminarz do bazy. Runda jest otwarta według dat albo ręcznego wpisu Otwarta/Zamknięta. Ustawienia: nazwa sezonu, liczba pytań w rundzie, limit prób w rundzie i zasada punktów. Klasyfikacja jest pod `v2/#gp` i w karcie Klasyfikacja GP.

## Wyniki

Zakładka **Wyniki** zbiera gry na żywo, dni Wyzwania i klasyfikację Grand Prix. Dla gry widać ranking z danymi uczestników, odsetek dobrych odpowiedzi i, przy każdym pytaniu, liczbę odpowiedzi, odsetek dobrych, średni czas i rozkład wyborów. Odsetek poniżej 50% jest wyróżniony. Poprawna odpowiedź jest zielona, a **częsty błąd** czerwony: najczęstsza zła odpowiedź, którą wybrało co najmniej 25% odpowiadających i co najmniej 2 osoby. Pytania można ułożyć w kolejności gry albo od najtrudniejszych. W Wyzwaniu ranking liczy najlepszą próbę i pokazuje też wynik pierwszej oraz liczbę prób.

Treść pytań zapisuje się w chwili startu gry, więc późniejsza poprawka pytania nie zmienia analizy. „Pobierz XLSX” zapisuje ranking i analizę. „Usuń z panelu” chowa grę tylko z tej listy; odpowiedzi zostają w bazie i w arkuszu (karty Odpowiedzi i Historia wyników). Trwającej gry nie można usunąć.

## Quizy bliskich

Zakładka **Bliscy** (tylko w panelu właściciela) pozwala oddać Quiz innym osobom, najwyżej 30. Każda dostaje własny link (`v2/?q=kod#admin`), ośmiocyfrowy PIN, pytania, tematy głosowań, ustawienia i wyniki. Gry toczą się równocześnie i nie wpływają na siebie; ten sam pseudonim może wystąpić w kilku z nich.

Wpisz imię, zaznacz kategorie do skopiowania (nieobowiązkowo) i naciśnij „Utwórz quiz”. Pojawi się gotowa wiadomość z linkiem i PIN-em. PIN widać tylko wtedy; w razie zgubienia „Nowy PIN” zastępuje poprzedni. Skopiowane pytania są włączone, a ich późniejsze zmiany u jednej osoby nie przechodzą do drugiej. „Dołóż pytania” dodaje kolejne kategorie i pomija te, które już tam są.

Osoba zaproszona ma w panelu to samo co Ty, oprócz Grand Prix, arkusza Google, folderu na Dysku, ruchu na stronach i motywu świątecznego. Zdjęcia i nagrania podaje pełnym adresem, a wyniki pobiera jako XLSX. Goście dołączają kodem QR z jej ekranu dla sali; sam adres `v2/` prowadzi do Twojego quizu.

Na liście widzisz liczbę pytań i gier, ostatnie otwarcie panelu i to, czy trwa gra. Panel nie pokazuje cudzych pytań ani wyników. „Wyłącz” zamyka link i panel, a dane zostają. „Usuń” kasuje quiz razem z wynikami, bez możliwości przywrócenia.

## Arkusz quizu

Po przeniesieniu do bazy arkusz jest raportem: co 5 minut pobiera odpowiedzi, historię wyników, klasyfikację GP oraz kopię pytań i tematów. Treść redaguje się w panelu. Z arkusza wysyła się tylko Terminarz GP, mapę plików z folderu multimediów oraz, na życzenie, pytania albo tematy z bieżącej karty.
