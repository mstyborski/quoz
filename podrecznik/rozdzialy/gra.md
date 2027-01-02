# Gra dla bliskich

Krótki quiz „Dziadkowie kontra wnuki”, który każdy może poprowadzić sam, bez konta i bez PIN-u. Adres: `nowy/gra/`.

## Przebieg

Osoba zapraszająca wpisuje imię, wybiera styl (Art, Smart albo Żart; domyślnie Smart) i wysyła link albo pokazuje kod QR. Goście wpisują imię i grają na swoich telefonach. Najwyżej 20 osób. Można dołączyć także w trakcie gry.

Gra ma 15 pytań, czyli około 20 minut. Przed każdym pytaniem jest 5 sekund na przeczytanie, potem 20 sekund na odpowiedź. Pytanie kończy się wcześniej, gdy odpowiedzą wszyscy, których telefony są połączone z grą. Zapraszający sam przechodzi do następnego pytania i może zakończyć grę wcześniej.

Po podium każdy dostaje kartę z tytułem i faktem ze swojej gry. Potem zapraszający wybiera: jeszcze 10 nowych pytań (punkty od zera) albo koniec.

## Punkty

Dobra odpowiedź daje od 1000 punktów (od razu) do 500 (w ostatniej chwili): $1000-25t$, gdzie $t$ to czas w sekundach od pokazania odpowiedzi. Błędna odpowiedź i brak odpowiedzi dają 0. Czas liczy serwer. Telefon nie pokazuje miejsca przed końcem gry, prowadzących widać tylko na dużym ekranie.

## Karty

| Tytuł | Za co |
|---|---|
| Nos do zagadek | dobra odpowiedź na pytanie, które znała tylko jedna osoba albo mniej niż połowa grających |
| Szybciej niż błysk | najszybsza dobra odpowiedź, poniżej 6 sekund |
| Nerwy ze stali | dobra odpowiedź w ostatnich 5 sekundach |
| Mądra głowa | co najmniej 60% dobrych odpowiedzi |
| Drugi oddech | więcej dobrych odpowiedzi w drugiej połowie gry |
| Dusza zabawy | udział w grze |

Tytuły się nie powtarzają, dopóki ktoś spełnia warunek innego. Liczby na karcie są w skali 0–99: szybkość (średni czas dobrych odpowiedzi), trafność (część dobrych odpowiedzi) i końcówka (część dobrych odpowiedzi w drugiej połowie).

## Duży ekran

Na telewizorze lub komputerze otwórz tę samą stronę, wybierz „Mam kod gry”, wpisz kod i dotknij „To jest duży ekran”. Nie jest konieczny: pytania widać też na telefonach.

## Pytania

Gra bierze włączone pytania tekstowe A–D z kategorii „Dziadkowie kontra wnuki” w panelu Quizu. Podkategorie idą na przemian. Poprawka w panelu Quizu działa od następnej gry.

## Dane

Serwer zapisuje tylko imię i odpowiedzi. Gra jest dostępna przez dobę, potem serwer ją usuwa.

## Skąd przychodzą goście

Zestawienie jest pod adresem `nowy/zrodla/` (PIN właściciela). Źródło pochodzi z dopisku w adresie, na przykład `?z=uczelnia`. Na tej samej stronie powstaje adres i kod QR dla nowego miejsca. Bez dopisku wejście trafia do „Inne”.

| Etap | Co liczy |
|---|---|
| otwarcia strony | otwarcia strony głównej, bez odświeżeń |
| wybór gry | dotknięcie Quizu, Głosowania, Impostora lub Pytań albo „Dołączam do gry”, raz na otwarcie strony |
| otwarcia quizu | otwarcia strony `nowy/gra/`, bez gości wchodzących z zaproszenia |
| założone gry | gry założone przez osoby z tego źródła |
| rozpoczęte | gry, w których padło pierwsze pytanie |
| ukończone | gry, które doszły do podium, także zakończone wcześniej |

To liczby zdarzeń, nie osób. Powrotów tej samej osoby nie rozpoznajemy, liczymy tylko wejścia z kodu na karcie po grze („Karta po grze”). Kod mówi, skąd pochodzi link, a nie gdzie jest człowiek. Urządzenia prowadzącego, Fiszki i Kolokwium są poza pomiarem.

## Limit gier i przerwa

Na tej samej stronie ustawia się limit czynnych gier (na początek 10) i przerwę, na przykład na czas kolokwium. Blokują one tylko zakładanie nowych gier, a trwające grają dalej. Czynna gra to taka, w której w ostatniej minucie był połączony co najmniej jeden telefon.
