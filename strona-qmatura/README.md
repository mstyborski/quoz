# Q Matura – strona sprzedażowa (wersja robocza)

Samodzielny katalog ze statyczną stroną Q Matury. Nie korzysta z Apps Script, z plików spoza katalogu ani z zewnętrznych bibliotek i fontów, więc można go skopiować na dowolny serwer statyczny lub pod własną domenę bez zmian w kodzie.

Podgląd: https://mstyborski.github.io/quoz/strona-qmatura/

## Pliki

- `index.html` – strona główna, `regulamin.html` i `prywatnosc.html` – miejsca na dokumenty prawne.
- `konfiguracja.js` – jedyne miejsce do zmian przed publikacją: cena, cena promocyjna i jej termin, adres płatności, adres aplikacji, kontakt, przełącznik wersji roboczej.
- `strona.js` – wstawia wartości z konfiguracji, odlicza dni do matury, prowadzi napis w Minucie oddechu.
- `styl.css` – paleta skórki Misa tybetańska, tryb nocny według ustawień systemu.
- `obrazy/` – logo i zrzuty ekranu (WebP, 560 px szerokości).

## Przed publikacją

1. W `konfiguracja.js` ustawić `cena`, `cenaPromo`, `promoDo`, `zakupUrl`, `kontakt` i `robocza: false`.
2. Usunąć `<meta name="robots" content="noindex,nofollow">` z trzech plików HTML.
3. Wstawić treść regulaminu, polityki prywatności, dane sprzedawcy i odpowiedzi na pytania oznaczone jako do uzupełnienia.
4. Zaktualizować liczby zadań w sekcji „Q Matura w liczbach”.
5. Na nowej domenie zmienić `aplikacjaUrl` na adres aplikacji.
