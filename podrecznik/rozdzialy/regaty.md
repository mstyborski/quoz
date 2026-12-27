# 12. Q Regaty

Pamiętnik startów w regatach z mapą i notatkami. Pierwszy etap jest przeznaczony wyłącznie dla właściciela; plan sezonu, wyjazdy i dostęp dla załogi i sekcji powstaną w następnym.

## Wejście

Adres `regaty/`, PIN właściciela (ten sam co w Q Maturze, Q Kole i Q Imprezie). Strona nie ma jeszcze odnośników w menu QUOZ i nie pojawia się w wyszukiwarkach. Urządzenie zapamiętuje PIN i kopię pamiętnika, dlatego można go czytać nad wodą bez zasięgu; zapis wymaga połączenia. „Wyloguj na tym urządzeniu” (przycisk menu w prawym górnym rogu) usuwa PIN i kopię.

## Ekrany

**Start** odlicza dni do najbliższych wpisanych regat. Pod odliczaniem są dalsze regaty z planu, ostatni start, ostatnie notatki i lista „Do uzupełnienia”, czyli zakończone starty bez wyniku albo bez załogi.

**Mapa** pokazuje miejsca startów. Większy punkt oznacza więcej startów, punkt w kolorze przycisków co najmniej jedno zwycięstwo, a pusty w środku same przyszłe regaty. Nad mapą wybiera się sezon, a po dotknięciu punktu widać wszystkie starty w tym miejscu. Mapa jest rysunkiem zapisanym w aplikacji i nie korzysta z żadnego dostawcy. Położenie miejscowości spoza listy wskazuje się raz, dotykając mapy.

**Pamiętnik** zawiera liczby, wykres miejsc, starty według sezonów i listę osób najczęściej pływających w załodze. Pole u góry przeszukuje nazwy, miejscowości, akweny, osoby, uwagi i treść notatek; polskie znaki można pominąć.

**Karta startu** zbiera wynik, miejsca w wyścigach, załogę, szczegóły i notatki, a niżej wcześniejsze starty w tej samej miejscowości razem z zapisanymi wtedy notatkami.

## Wpisywanie danych

**Start** dodaje się na ekranie Start albo w Pamiętniku. Wystarczą nazwa i daty, resztę można uzupełnić później. Regaty z datą w przyszłości trafiają do planu i do odliczania. Miejsca w wyścigach wpisuje się po przecinku, odrzucone w nawiasach, na przykład `1, (7), DNF`. Rodzaj regat decyduje o statystykach: „Puchar Polski” i „Mistrzostwa Polski” liczą się razem, „inne” są tylko na liście i na mapie.

**Notatka** może należeć do startu albo być samodzielnym wpisem z datą (trening, praca przy łodzi). Niezapisana treść nowej notatki zostaje na urządzeniu. Każda notatka ma odbiorcę: tylko właściciel (domyślnie), załoga albo sekcja. Dziś wszystkie notatki czyta wyłącznie właściciel; wybór zacznie działać, gdy powstaną widoki załogi i sekcji.

**Plik CSV** wczytuje się z menu. Pierwszy wiersz zawiera nazwy kolumn; wymagane są `klucz`, `data_od` i `nazwa`, pozostałe nazwy są w pliku pobranym przyciskiem „Pobierz starty (CSV)”. Przed zapisem aplikacja podaje liczbę startów nowych, zmienionych i pozostawionych bez zmian. Start rozpoznaje po kluczu. Domyślnie dopisuje nowe starty i uzupełnia puste pola, a dane wpisane wcześniej zostawia; przełącznik pozwala je zastąpić. Puste pole w pliku niczego nie kasuje. Błąd w jednym wierszu wstrzymuje zapis całego pliku.

## Dane osób

Przy starcie zapisuje się tylko imię i nazwisko sternika i załogi. Po dotknięciu osoby widać jej starty; można poprawić pisownię we wszystkich startach naraz, pobrać starty tej osoby do pliku albo usunąć ją z całego pamiętnika. Treść notatek i uwag trzeba w takim wypadku sprawdzić osobno. Dane pozostają w pamiętniku do usunięcia przez właściciela.
