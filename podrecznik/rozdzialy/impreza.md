# 11. Q Impreza

Organizacja spotkania towarzyskiego: strona z zaproszeniem, potwierdzanie obecności, „kto co przynosi” i pytania gości do wspólnego Quizu. Moduł jest uniwersalny: nazwa, data, miejsce i logo każdego wydarzenia leżą w bazie, nie w kodzie.

## Wejścia

| Kto | Adres | Co widzi |
| --- | --- | --- |
| gość z osobistym linkiem | `impreza/?w=KOD#g=OSOBISTY_KOD` | zaproszenie ze swoim imieniem, odpowiedź, zadania, swoje pytanie |
| ktoś z samym kodem wydarzenia | `impreza/?w=KOD` | tylko zaproszenie, bez możliwości odpowiedzi |
| gospodarz | `impreza/#admin` | panel wydarzenia (kod wydarzenia i PIN gospodarza) |
| współgospodarz | `impreza/#podglad/KOD/KOD_PODGLĄDU` | podgląd tylko do odczytu: liczby, goście z odpowiedziami i uwagami, jedzenie, zadania; bez Quizu |
| sala | `impreza/#sala/KOD` | powitanie z kodem QR albo odliczanie; bez imion i bez PIN-u |

Osobisty kod (12 znaków) jest we fragmencie adresu po `#`, więc nie trafia do logów serwera WWW. Strona zapamiętuje go na telefonie gościa i usuwa z paska adresu; kolejne wejście z samym `?w=KOD` rozpoznaje gościa. Kod wydarzenia ma 8 znaków bez liter i cyfr mylących (0/O, 1/I/L).

## Uprawnienia

Nowe wydarzenie zakłada właściciel QUOZ swoim PIN-em (ten sam co w Q Maturze i Q Kole); właściciel widzi też listę wszystkich wydarzeń. W danych wydarzenia ustawia **PIN gospodarza** (8–20 cyfr): z kodem wydarzenia otwiera on panel tylko tego jednego wydarzenia. Po 10 błędnych PIN-ach z jednego adresu panel blokuje się na 10 minut. Błędny i nieistniejący kod gościa dają ten sam komunikat, a po 30 nieudanych próbach z jednego adresu serwer odmawia na 10 minut.

## Gość

**Zaproszenie**: logo (jeśli jest), nazwa, powitanie („Witajcie”, gdy w imieniu jest „i”, „oraz”, „&” albo „+”), słowo od gospodarza, a pod nim karta z: dzień i godzina w strefie wydarzenia, miejsce z odnośnikiem do mapy, dress code, program i przycisk „Dodaj do kalendarza” (plik `.ics`). Ogłoszenie gospodarza wyświetla się na górze strony.

**Odpowiedź**: „Będę”, „Nie będę” albo „Może”, liczba osób 1–5 i krótka uwaga (do 200 znaków, np. „wegetariańskie”). Uwagę widzi tylko gospodarz. Odpowiedź można zmieniać do terminu odpowiedzi; puste pole terminu oznacza początek spotkania. Odpowiedź „Nie będę” wypisuje gościa z zadań.

**Co przyniesiesz do jedzenia**: gdy gospodarz włączy to w zakładce Wydarzenie, przy odpowiedzi „Będę” albo „Może” pojawia się pole (do 120 znaków). Pod nim są podpowiedzi gospodarza (dotknięcie wpisuje podpowiedź do pola, a przy wpisanym już tekście dopisuje ją po przecinku) i lista „Już zgłoszone przez gości”: same potrawy, bez imion, z liczbą zgłoszeń (np. „sernik ×2”; wielkość liter się nie liczy, własne zgłoszenie gościa nie wchodzi do listy). Przy „Nie będę” pole znika, a zapisana potrawa się kasuje.

**Słowo od gospodarza** (od 2026-12-20): pierwszy akapit pola (do pierwszego pustego wiersza) stoi w nagłówku zaproszenia pod powitaniem, reszta w osobnej karcie „Słowo od gospodarza” pod terminem, miejscem i programem. Krótki wiersz (do 40 znaków) bez kropki na końcu, np. „Sprawy organizacyjne”, rozpoczynający akapit, staje się śródtytułem.

**Kolejność na stronie gościa** (od 2026-12-20): najpierw sprawy organizacyjne (odpowiedź z jedzeniem, „Kto co przynosi”), potem osobna sekcja „Wspólna zabawa” w złotej ramce z ciekawostką do „Kto to?” i pytaniem do Quizu. Przed odpowiedzią gość widzi tam tylko pytanie do Quizu i zdanie, że ciekawostkę wpisze po potwierdzeniu obecności. Podpowiedzi potraw są opisane jako przykłady: gość może wpisać cokolwiek innego.

**Kto to? Ciekawostka o Tobie** (od 2026-12-20): gdy gospodarz włączy zabawę w zakładce Wydarzenie, gość z odpowiedzią „Będę” albo „Może” wpisuje jedno prawdziwe zdanie o sobie, o którym większość gości nie wie (do 200 znaków). Karta wyjaśnia zabawę, podaje cztery przykłady i przypomina, by nie wpisywać niczego, o czym nie chce się opowiadać przy wszystkich. Każda ciekawostka to osobny wpis z imieniem osoby (od 2026-12-26): dodanie dopisuje nowy wpis, a poprawa i usunięcie dotyczą tylko jednego, więc dwie osoby z jednego zaproszenia mogą wpisywać ciekawostki niezależnie, każda ze swojego telefonu. Z jednego linku można dodać tyle wpisów, ile osób podano w odpowiedzi; wpis pary (w imieniu „i”, „oraz”, „&” albo „+”) co najmniej dwa, najwyżej pięć. Pojedynczy gość nie podaje imienia: jest nim imię z zaproszenia. Wpisy można zmieniać do terminu pytań. Inni goście nie widzą ciekawostek przed zabawą.

**Kto co przynosi**: lista zadań z wolnymi miejscami, „Biorę” i „Rezygnuję”. Pozycje „zapewnia gospodarz” są widoczne bez przycisku. Gość widzi tylko liczby zapisanych, bez imion. Zapisy trwają do początku spotkania.

**Pytanie do Quizu**: jedno na osobę, typu A–D, Prawda/Fałsz albo liczba z tolerancją; treść do 200 znaków i nieobowiązkowa ciekawostka (jedno zdanie). Od 2026-12-26 z jednego linku można dodać tyle pytań, ile osób podano w odpowiedzi (para co najmniej dwa, najwyżej pięć); każde to osobny wpis z nieobowiązkowym imieniem osoby, które zastępuje nazwę wpisu w podpisie „Pytanie od: …”. Pole „Pokaż moje imię jako autora” jest domyślnie zaznaczone. Pod formularzem jest podgląd „Tak to zobaczą goście po odsłonięciu odpowiedzi”. Pytanie można poprawiać do terminu pytań albo do zatwierdzenia; poprawka po uwadze gospodarza wraca do stanu „nowe”. Gość widzi status i uwagę gospodarza.

**Usuń moje dane**: znika odpowiedź, zapisy, pytanie, a link przestaje działać.

## Panel gospodarza

**Goście**: zestawienie (osoby potwierdzone, „może”, odmowy, bez odpowiedzi), dodawanie wielu gości naraz (imię z inicjałem albo pseudonim, każdy w osobnym wierszu), przy każdym gościu „Wyślij”: na telefonie otwiera wybór komunikatora, na komputerze kopiuje do schowka krótki tekst z osobistym linkiem. Tekst zaproszenia można zmienić (wstawki `{imie}`, `{nazwa}`, `{termin}`, `{link}`; zostaje na urządzeniu gospodarza). „✎” zmienia imię, wpisuje odpowiedź przekazaną telefonicznie (także to, co gość przyniesie) albo nadaje nowy link (dawny przestaje działać). Zestawienie pobiera się w CSV (kolumny: gość, odpowiedź, liczba osób, uwaga, jedzenie, zadania, pytanie, czas). Gdy goście zgłaszają jedzenie, karta „Jedzenie od gości” zbiera potrawy z imionami, a przy gościu na liście widać „🍽️ …”.

**Podgląd dla współgospodarza** (od 2026-12-20, karta w zakładce Goście): „Utwórz link podglądu” daje link tylko do odczytu, np. dla drugiej osoby organizującej. Pokazuje zestawienie odpowiedzi, kto co przynosi do jedzenia, obsadę zadań i listę gości z odpowiedzią, liczbą osób, uwagą i zadaniami; odświeża się co minutę. Nie pokazuje pytań do Quizu, ciekawostek „Kto to?”, osobistych linków gości ani ustawień. „Wyślij link” otwiera wybór komunikatora, „Nowy link” unieważnia dawny, „Wyłącz” zamyka podgląd. Kod podglądu (16 znaków) jest we fragmencie adresu, więc nie trafia do logów serwera WWW; utworzenie i wyłączenie trafiają do dziennika dostępu.

**Zadania**: nazwa, opis, kategoria (jedzenie, inne), limit osób (0 = bez limitu), „zapewnia gospodarz”, kolejność. Panel pokazuje obsadę z imionami i braki; „×” przy imieniu wypisuje gościa.

**Pytania**: licznik „Pytanie dodało X z Y gości”, filtr statusu, zmiana statusu (nowe, zatwierdzone, do poprawy, odrzucone), uwaga dla autora, poprawa tekstu, runda 1 albo 2 i kolejność w rundzie.

**Plik do Quizu**: „Pobierz plik do Quizu” zapisuje pytania **zatwierdzone** w kolumnach karty Pytania Quizu (A–P), w kolejności z panelu. Kategoria to nazwa wydarzenia, runda trafia do kolumny „Podkategoria” („Runda 1”, „Runda 2”), a autor („Pytanie od: Ania K.”) i ciekawostka do „Wyjaśnienia po odpowiedzi”, które Quiz pokazuje po odsłonięciu odpowiedzi. W Quizie: Panel → Pytania → „Wczytaj z pliku”, a w ustawieniach „Podkategorie do gry: Runda 1”. Zdjęcia do pytań gospodarz dodaje w Quizie ręcznie.

**Kto to?**: pod listą pytań lista ciekawostek z imionami (w nawiasie wpis gościa, gdy ciekawostka dotyczy drugiej osoby z pary) i przycisk „Pobierz rundę „Kto to?” do Quizu” (XLSX albo CSV). Potrzeba ciekawostek od co najmniej 4 różnych osób. Każda ciekawostka staje się pytaniem A–D: treść „Kto to? …”, cztery imiona do wyboru (autor i trzy losowe osoby z listy), po odsłonięciu „Historię opowie: …”, podkategoria „Kto to?”. Kolejność pytań i imion losuje się przy każdym pobraniu. W Quizie: „Wczytaj z pliku”, w ustawieniach „Podkategorie do gry: Kto to?”. Ciekawostka trafia też do kolumny „Kto to?” w zestawieniu CSV gości.

**Wydarzenie**: nazwa, początek i koniec, miejsce, dress code, słowo od gospodarza, program, termin odpowiedzi, termin pytań, motyw (skórka QUOZ), strefa czasowa, data usunięcia danych, PIN gospodarza, zabawa „Kto to?”, „Pytaj gości, co przyniosą do jedzenia” z listą podpowiedzi (każda w osobnym wierszu, do 30), adresy do powiadomień (do trzech), logo (SVG, PNG, JPEG, WebP do 200 KB; SVG bez skryptów). Szerokie logo stoi w zaproszeniu nad nazwą, wąskie obok niej. Logo z przezroczystym tłem dostaje kontrastową plakietkę tylko wtedy, gdy jego jasność jest zbliżona do tła skórki (np. białe logo na jasnej skórce).

**Sala i ogłoszenie**: tryb ekranu sali, moment odliczania, życzenia po zerze, ogłoszenie dla gości oraz skróty do paneli Quizu, Głosowań, Q Impo i Q Pytań.

## Powiadomienia e-mailem

Po każdej nowej albo zmienionej odpowiedzi gościa (odpowiedź, liczba osób, uwaga, jedzenie) serwer wysyła na adresy z zakładki Wydarzenie krótką wiadomość, np. temat „Sylwester 2026: nowa odpowiedź – Ania K. (Będę)”, w treści liczba osób, co przyniesie, uwaga i „Razem potwierdzonych osób”. Ponowne zapisanie tej samej odpowiedzi nie wysyła nic. Błąd wysyłki nie przeszkadza gościowi; widać go tylko w dziennikach funkcji w Supabase.

Wysyłkę obsługuje Resend (dostawca poczty transakcyjnej). Włączenie, jednorazowo: konto na resend.com, klucz API (uprawnienie „Sending access”), w Supabase: Edge Functions → Secrets → `RESEND_API_KEY`. Bez zweryfikowanej domeny Resend wysyła tylko z adresu `onboarding@resend.dev` i tylko na adres, na który założono konto. Po weryfikacji własnej domeny można ustawić nadawcę w sekrecie `QIMPREZA_NADAWCA` (np. `Q Impreza <impreza@twojadomena.pl>`) i wysyłać na dowolne adresy. Panel pisze przy polu adresu, czy klucz jest ustawiony („Wysyłka działa.”).

**WhatsApp** (od 2026-12-20): te same wiadomości mogą przychodzić na WhatsApp przez bezpłatnego bota CallMeBot, obok e-maila albo zamiast niego. Każdy odbiorca (do 3 numerów, w panelu są dwa pola) robi to raz ze swojego telefonu: dodaje do kontaktów numer bota podany na stronie callmebot.com, wysyła mu „I allow callmebot to send me messages” i wpisuje w zakładce Wydarzenie swój numer z kierunkowym (+48…) oraz klucz z odpowiedzi bota. Klucz nie wraca do przeglądarki: po zapisie pole jest puste, a puste pole przy tym samym numerze zostawia zapisany klucz. Wyczyszczenie numeru wyłącza wysyłkę. Bot jest przeznaczony do użytku osobistego i bywa chwilowo „pełny”; wtedy trzeba spróbować za kilka dni, a e-mail działa dalej. Wiadomość z imieniem gościa przechodzi przez serwer CallMeBot.

## Ekran sali

Tryb „Powitanie” pokazuje logo, nazwę i duży kod QR do zaproszenia. Tryb „Odliczanie” pokazuje zegar do wybranego momentu; domyślnie to północ po dniu wydarzenia w strefie wydarzenia. Po zerze pojawiają się życzenia (domyślnie „Szczęśliwego Nowego Roku!”, gdy cel wypada 1 stycznia). Ekran co 15 sekund pobiera tryb i czas serwera, więc zegar urządzenia nie musi być dokładny. Ekran ma motyw wydarzenia; w skórce Gatsby zegar ma krój Poiret One.

## Skórka

Strona gościa ma motyw wydarzenia, dopóki gość nie wybierze własnej skórki w profilu QUOZ; wtedy jego wybór ma pierwszeństwo.

Skórka **Gatsby** (od 2026-12-18) powstała z myślą o przyjęciach: czerń i złoto, w tle wachlarze art déco, karty z podwójną złotą linią, nagłówki krojem Poiret One, złote przyciski z napisami wersalikami. Jest wybieralna w profilu w całym QUOZ (Quiz, Głosowania, Q Impo i pozostałe moduły), ale nie w Q Maturze.

## Dane i ich usuwanie

Zbieramy tylko imię z inicjałem albo pseudonim, odpowiedź, liczbę osób, krótką uwagę, to, co gość przyniesie do jedzenia (gdy gospodarz o to pyta), wybrane zadania, jedno pytanie i ciekawostkę do zabawy „Kto to?” (gdy gospodarz ją włączy; gość sam decyduje, co napisze). Bez nazwisk, telefonów i adresów gości. Jedyny adres e-mail to adres gospodarza do powiadomień; wiadomość z imieniem gościa i jego odpowiedzią przechodzi przez Resend (przetwarzający w imieniu właściciela). Całe wydarzenie (goście, zadania, przydziały, pytania, logo) serwer usuwa sam po dacie usunięcia, domyślnie 30 dni po terminie. Gospodarz może wcześniej usunąć gościa albo całe wydarzenie (trzeba przepisać kod wydarzenia). Eksport CSV, usunięcia gości i wydarzeń trafiają do dziennika dostępu.

## Liczby w panelu

| Liczba | Definicja |
| --- | --- |
| potwierdzone osoby | suma „liczby osób” w odpowiedziach „Będę” |
| „może” | suma liczby osób w odpowiedziach „Może” |
| obsada zadania | zapisani / limit; brak = limit − zapisani, gdy limit > 0 |
| pytania gości | goście z pytaniem / wszyscy goście |
| już zgłoszone (u gościa) | potrawy innych gości z odpowiedzią „Będę” lub „Może”, zgrupowane bez względu na wielkość liter, z liczbą zgłoszeń |
| ciekawostki „Kto to?” | wpisy gości z odpowiedzią „Będę” lub „Może”; osoby = różne imiona w tych wpisach (do eksportu co najmniej 4) |
