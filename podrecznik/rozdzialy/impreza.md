# 11. Q Impreza

Organizacja spotkania towarzyskiego: strona z zaproszeniem, potwierdzanie obecności, „kto co przynosi” i pytania gości do wspólnego Quizu. Moduł jest uniwersalny: nazwa, data, miejsce i logo każdego wydarzenia leżą w bazie, nie w kodzie.

## Wejścia

| Kto | Adres | Co widzi |
| --- | --- | --- |
| gość z osobistym linkiem | `impreza/?w=KOD#g=OSOBISTY_KOD` | zaproszenie ze swoim imieniem, odpowiedź, zadania, swoje pytanie |
| ktoś z samym kodem wydarzenia | `impreza/?w=KOD` | tylko zaproszenie, bez możliwości odpowiedzi |
| gospodarz | `impreza/#admin` | panel wydarzenia (kod wydarzenia i PIN gospodarza) |
| sala | `impreza/#sala/KOD` | powitanie z kodem QR albo odliczanie; bez imion i bez PIN-u |

Osobisty kod (12 znaków) jest we fragmencie adresu po `#`, więc nie trafia do logów serwera WWW. Strona zapamiętuje go na telefonie gościa i usuwa z paska adresu; kolejne wejście z samym `?w=KOD` rozpoznaje gościa. Kod wydarzenia ma 8 znaków bez liter i cyfr mylących (0/O, 1/I/L).

## Uprawnienia

Nowe wydarzenie zakłada właściciel QUOZ swoim PIN-em (ten sam co w Q Maturze i Q Kole); właściciel widzi też listę wszystkich wydarzeń. W danych wydarzenia ustawia **PIN gospodarza** (8–20 cyfr): z kodem wydarzenia otwiera on panel tylko tego jednego wydarzenia. Po 10 błędnych PIN-ach z jednego adresu panel blokuje się na 10 minut. Błędny i nieistniejący kod gościa dają ten sam komunikat, a po 30 nieudanych próbach z jednego adresu serwer odmawia na 10 minut.

## Gość

**Zaproszenie**: logo (jeśli jest), nazwa, dzień i godzina w strefie wydarzenia, miejsce z odnośnikiem do mapy, dress code, słowo od gospodarza, program i przycisk „Dodaj do kalendarza” (plik `.ics`). Ogłoszenie gospodarza wyświetla się na górze strony.

**Odpowiedź**: „Będę”, „Nie będę” albo „Może”, liczba osób 1–5 i krótka uwaga (do 200 znaków, np. „wegetariańskie”). Uwagę widzi tylko gospodarz. Odpowiedź można zmieniać do terminu odpowiedzi; puste pole terminu oznacza początek spotkania. Odpowiedź „Nie będę” wypisuje gościa z zadań.

**Kto co przynosi**: lista zadań z wolnymi miejscami, „Biorę” i „Rezygnuję”. Pozycje „zapewnia gospodarz” są widoczne bez przycisku. Gość widzi tylko liczby zapisanych, bez imion. Zapisy trwają do początku spotkania.

**Pytanie do Quizu**: jedno na gościa, typu A–D, Prawda/Fałsz albo liczba z tolerancją; treść do 200 znaków i nieobowiązkowa ciekawostka (jedno zdanie). Pole „Pokaż moje imię jako autora” jest domyślnie zaznaczone. Pod formularzem jest podgląd „Tak to zobaczą goście po odsłonięciu odpowiedzi”. Pytanie można poprawiać do terminu pytań albo do zatwierdzenia; poprawka po uwadze gospodarza wraca do stanu „nowe”. Gość widzi status i uwagę gospodarza.

**Usuń moje dane**: znika odpowiedź, zapisy, pytanie, a link przestaje działać.

## Panel gospodarza

**Goście**: zestawienie (osoby potwierdzone, „może”, odmowy, bez odpowiedzi), dodawanie wielu gości naraz (imię z inicjałem albo pseudonim, każdy w osobnym wierszu), przy każdym gościu „Wyślij”: na telefonie otwiera wybór komunikatora, na komputerze kopiuje do schowka krótki tekst z osobistym linkiem. Tekst zaproszenia można zmienić (wstawki `{imie}`, `{nazwa}`, `{termin}`, `{link}`; zostaje na urządzeniu gospodarza). „✎” zmienia imię, wpisuje odpowiedź przekazaną telefonicznie albo nadaje nowy link (dawny przestaje działać). Zestawienie pobiera się w CSV.

**Zadania**: nazwa, opis, kategoria (jedzenie, inne), limit osób (0 = bez limitu), „zapewnia gospodarz”, kolejność. Panel pokazuje obsadę z imionami i braki; „×” przy imieniu wypisuje gościa.

**Pytania**: licznik „Pytanie dodało X z Y gości”, filtr statusu, zmiana statusu (nowe, zatwierdzone, do poprawy, odrzucone), uwaga dla autora, poprawa tekstu, runda 1 albo 2 i kolejność w rundzie.

**Plik do Quizu**: „Pobierz plik do Quizu” zapisuje pytania **zatwierdzone** w kolumnach karty Pytania Quizu (A–P), w kolejności z panelu. Kategoria to nazwa wydarzenia, runda trafia do kolumny „Podkategoria” („Runda 1”, „Runda 2”), a autor („Pytanie od: Ania K.”) i ciekawostka do „Wyjaśnienia po odpowiedzi”, które Quiz pokazuje po odsłonięciu odpowiedzi. W Quizie: Panel → Pytania → „Wczytaj z pliku”, a w ustawieniach „Podkategorie do gry: Runda 1”. Zdjęcia do pytań gospodarz dodaje w Quizie ręcznie.

**Wydarzenie**: nazwa, początek i koniec, miejsce, dress code, słowo od gospodarza, program, termin odpowiedzi, termin pytań, motyw (skórka QUOZ), strefa czasowa, data usunięcia danych, PIN gospodarza, logo (SVG, PNG, JPEG, WebP do 200 KB; SVG bez skryptów).

**Sala i ogłoszenie**: tryb ekranu sali, moment odliczania, życzenia po zerze, ogłoszenie dla gości oraz skróty do paneli Quizu, Głosowań, Q Impo i Q Pytań.

## Ekran sali

Tryb „Powitanie” pokazuje logo, nazwę i duży kod QR do zaproszenia. Tryb „Odliczanie” pokazuje zegar do wybranego momentu; domyślnie to północ po dniu wydarzenia w strefie wydarzenia. Po zerze pojawiają się życzenia (domyślnie „Szczęśliwego Nowego Roku!”, gdy cel wypada 1 stycznia). Ekran co 15 sekund pobiera tryb i czas serwera, więc zegar urządzenia nie musi być dokładny. Ekran ma motyw wydarzenia.

## Skórka

Strona gościa ma motyw wydarzenia, dopóki gość nie wybierze własnej skórki w profilu QUOZ; wtedy jego wybór ma pierwszeństwo.

## Dane i ich usuwanie

Zbieramy tylko imię z inicjałem albo pseudonim, odpowiedź, liczbę osób, krótką uwagę, wybrane zadania i jedno pytanie. Bez nazwisk, telefonów i adresów: moduł nie wysyła wiadomości. Całe wydarzenie (goście, zadania, przydziały, pytania, logo) serwer usuwa sam po dacie usunięcia, domyślnie 30 dni po terminie. Gospodarz może wcześniej usunąć gościa albo całe wydarzenie (trzeba przepisać kod wydarzenia). Eksport CSV, usunięcia gości i wydarzeń trafiają do dziennika dostępu.

## Liczby w panelu

| Liczba | Definicja |
| --- | --- |
| potwierdzone osoby | suma „liczby osób” w odpowiedziach „Będę” |
| „może” | suma liczby osób w odpowiedziach „Może” |
| obsada zadania | zapisani / limit; brak = limit − zapisani, gdy limit > 0 |
| pytania gości | goście z pytaniem / wszyscy goście |
