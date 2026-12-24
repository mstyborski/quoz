# Q Matura – strona sprzedażowa (wersja robocza)

Samodzielny katalog ze statyczną stroną Q Matury. Nie korzysta z Apps Script, z plików spoza katalogu ani z zewnętrznych bibliotek i fontów, więc można go skopiować na dowolny serwer statyczny lub pod własną domenę bez zmian w kodzie.

Podgląd: https://mstyborski.github.io/quoz/strona-qmatura/

## Pliki

- `poprzednia.html` – poprzednia krótka strona główna, zachowana do porównania (decyzja właściciela 2026-12-09, po pokazaniu strony maturzystce: na pierwszy rzut oka minimum informacji): nagłówek z mottem i przyciskiem, cztery wyróżniki prowadzące do szczegółów, cena, pięć pytań. `jak-to-dziala.html` – wszystko dla chętnych: metoda, nagrania, zasady, skórki, jak zacząć, nauczyciele i szkoły, rodzice. Przy każdej funkcji widać tylko nagłówek, jedno zdanie (`.lead2`) i obraz lub nagranie; dalszy opis i ramka „dlaczego” są w rozwijanym `details.dalej` (decyzja z 2026-12-10: młodzi ludzie nie lubią długich tekstów). Na stronie głównej pod czterema wyróżnikami są krótkie kafelki „A także” z pozostałymi funkcjami. `proba-lektora.html` – niepodlinkowana próbka lektora na syntezatorze przeglądarki (do decyzji właściciela). `regulamin.html` i `prywatnosc.html` – miejsca na dokumenty prawne.
- `ostra.html` i `ostra.css` – wariant strony głównej do oceny (2026-12-16, prośba właściciela: mniej zaokrągleń, „jak w czystej matematyce”): zero zaokrągleń, linie 1 px zamiast kart i cieni, sekcje numerowane jak w artykule (§, 1.1, Rys. 1), dokładne liczby z datą stanu, jeden akcent barwny, ruch tylko w klipach i w rysunku prognozy (zwężający się zakres). Kroje lokalnie w `fonty/`: STIX Two Text, Inter Tight, IBM Plex Mono (OFL) i KaTeX do wzorów (MIT). Bez skórek, jasny i ciemny według systemu. Korzysta z tych samych `konfiguracja.js` i `strona.js`. Liczby w sekcji „w liczbach” policzone z `matura/data/katalog.json` (zadania oryginalne, bliźniaki, arkusze, opowieści) – przy zmianie bazy poprawić je ręcznie.
- `index.html` i `zywa.css` – strona główna od 2026-12-24 (decyzja właściciela; dawny wariant „Żywa”, stary adres `zywa.html` tylko na nią przekierowuje; 2026-12-19, wzór właściciela: manychat.com): nagłówek z dwoma zdjęciami, które przenikają się co 7 s: maturzystka w jasnym pokoju z tabletem i kartką, maturzysta wieczorem z telefonem i kartką (prośby właściciela z 2026-12-19 i 2026-12-20; obrazy wygenerowane w Canvie, osoby fikcyjne, zapisy na kartkach nieczytelne; `obrazy/hero-d.webp`, `hero.webp`, na telefonie kadry `*-telefon.webp` pod tekstem), nad nimi unoszące się fragmenty aplikacji (prognoza, powtórka, podpowiedź); klipy telefonu i tabletu tylko w `poprzednia.html`; bez skórek, zawsze Niebieska; cennik z propozycji z 2026-12-20 (PP i PR, cena na start, regularna, „Ostatnia prosta”, poprawka; bieżący okres zaznacza skrypt w index.html, bez przekreślania ceny), krótkie sekcje z jednym przyciskiem, role, funkcje z fragmentami aplikacji, zestawienie ze zbiorem zadań, nagrania, trzy kroki, cena, pytania. Opinie uczniów dopiero prawdziwe.
- `konfiguracja.js` – jedyne miejsce do zmian przed publikacją: cena, cena promocyjna i jej termin, adres płatności, adres aplikacji, kontakt, przełącznik wersji roboczej.
- `strona.js` – wstawia wartości z konfiguracji, odlicza dni do matury, prowadzi napis w Minucie oddechu.
- `styl.css` – paleta bazowa (Misa tybetańska) i bloki pozostałych skórek, tryb nocny według ustawień systemu.
- `obrazy/` – logo w każdej skórce i zrzuty ekranu (WebP, 560 px szerokości).
- `animacje/klip-telefon.mp4`, `klip-tablet.mp4` (4:5, na telefonie) oraz `klip-telefon-szeroki.mp4`, `klip-tablet-szeroki.mp4` (16:9, na ekranie szerszym niż 860 px; wybiera je `strona.js`) – dwa klipy w suwaku nagłówka strony głównej (2026-12-16): telefon, a potem tablet z drugiej strony, na ekranie prognoza, animacja i kartka z pisanym rozwiązaniem, na końcu hasło „Myśl. Nazywaj. Licz.”. Suwak przewija się palcem, strzałkami i kropkami; po końcu klipu pokazuje następny. Tło klipów ma kolor nagłówka skórki Niebieskiej (`#04253f`), a suwak w tej skórce nie ma ramki i ma wtopione krawędzie, więc urządzenia wyjeżdżają ze strony (2026-12-16); pozostałe skórki pokazują klip w ramce. Jak je odtworzyć: `matura/narzedzia/klipy/README.md`.
- `animacje/` – nagrania z aplikacji (MP4 H.264 bez dźwięku, 560 px, z kadrem startowym JPG): rosnąca prognoza wyniku na ekranie startowym (w nagłówku strony), ruchomy rysunek, zakreślacz i wykres w kratce w każdej skórce, Minuta oddechu w skórkach Misa, Japonia i Alhambra. Strona odtwarza nagranie tylko wtedy, gdy jest na ekranie; przy ograniczeniu ruchu w systemie pokazuje kadr i przyciski odtwarzania.
- `fonty/` – Caveat Brush (Stokrotki) i Zen Maru Gothic (Japonia), licencja OFL.

## Skórki

Niebieska (`daltonizm`, paleta Okabe–Ito; domyślna na stronie i w aplikacji, decyzja właściciela z 2026-12-10), Stokrotki, Japonia, Misa, Alhambra i ciemny Nokturn (od 2026-12-11, jak w aplikacji; Morze usunięte). Nokturn nie ma jeszcze własnych nagrań, więc pokazuje nagrania ze skórki Niebieskiej. Skórkę ustawia `skora` w `konfiguracja.js`; w wersji roboczej można ją podejrzeć adresem `?skora=stokrotki` albo przełącznikiem u dołu strony. Kolory i dekoracje są w `styl.css` (bloki `html[data-skora=…]`, dekoracje `.dek-<skórka>` w `poprzednia.html` i `jak-to-dziala.html`).

Nagrania odtwarza się skryptem Playwright na mocku Q Matury (CDP screencast, potem ffmpeg); przy zmianie wyglądu aplikacji warto je nagrać ponownie.

## Przed publikacją

1. W `konfiguracja.js` ustawić `cena`, `cenaPromo`, `promoDo`, `zakupUrl`, `kontakt` i `robocza: false`.
2. Usunąć `<meta name="robots" content="noindex,nofollow">` z trzech plików HTML.
3. Wstawić treść regulaminu, polityki prywatności, dane sprzedawcy i odpowiedzi na pytania oznaczone jako do uzupełnienia.
4. Zaktualizować liczby zadań w sekcji „Q Matura w liczbach”.
5. Na nowej domenie zmienić `aplikacjaUrl` na adres aplikacji.
