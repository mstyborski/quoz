# Rozwiązanie mówione (prototyp)

Nagranie rozwiązania, które nie jest filmem: wektorowe ślady pióra autora i jego głos, podzielone na kroki.
Uczeń przed każdym krokiem najpierw próbuje sam (może pisać na wolnym miejscu kartki), potem ogląda krok autora.
Kliknięcie linijki gotowego rozwiązania odtwarza komentarz tylko do niej. Przy krokach z typowym błędem jest
odgałęzienie, które pokazuje się na żądanie i znika po odtworzeniu. Wzory gotowego rozwiązania są tekstem (KaTeX).

- `index.html?n=<ID>` – odtwarzacz dla ucznia; `&lokalne=1` odtwarza wersję zapisaną na urządzeniu w narzędziu do nagrywania.
- `nagraj.html?n=<ID>` – narzędzie do nagrywania (mysz, palec albo rysik i mikrofon); zapis w IndexedDB, eksport do pliku JSON.
- `pisz.html` – kartka z pisaniem (narzędzie tymczasowe do nagrań lekcji): tekst i wzory z pola edycji pojawiają się na kartce w kratkę krok po kroku, a autor opowiada. Znaki układa KaTeX, kolejność rysowania kreski w znaku wyznacza jego szkielet. Panel ma dwie zakładki: „Przygotuj tekst” (edycja, kroki, ustawienia) i „Nagrywaj” (tylko duży tekst do czytania z wierszy `%`, zapowiedź następnego kroku i przyciski). Spacja lub strzałka w prawo pisze następny krok, strzałka w lewo go cofa, P wstrzymuje pisanie, F pokazuje samą kartkę. „Zacznij nagranie” po odliczaniu 3, 2, 1 (Esc przerywa; odliczania nie ma w filmie) nagrywa obraz kartki z mikrofonem; po zatrzymaniu nagranie można obejrzeć, a potem „Zapisz plik” (MP4 lub WebM do pobranych plików) albo „Odrzuć”. „Wczytaj zadanie” buduje szkic z opowieści zadania: wzory trafiają na kartkę, zdania do ściągi (wiersze `%`). W linijce `[x]` stawia czerwony krzyżyk, a `[v]` zielony znak ✓. Wzorcowy tekst dla PP-2025-05-15 jest przykładem startowym strony.
- `mowione.js`, `mowione.css` – wspólny silnik i wygląd; opis formatu `qm-mowione/1` na początku `mowione.js`.
- `dane/<ID>.json` – opublikowane nagrania. `PP-2025-05-15.json` to na razie **nagranie zastępcze**
  (`"zastepcze": true`): pismo wygenerowane z glifów skryptem `matura/narzedzia/mowione_zastepcze.py`,
  głos z syntezatora mowy przeglądarki na podstawie pola `napis`. Odtwarzacz wyraźnie to oznacza.

Ochrona przed utratą: usuwanie i ponowne nagrywanie wymaga potwierdzenia w oknie, a stan przed taką zmianą i po każdym nagraniu trafia do „Wcześniejszych wersji” (15 ostatnich kopii w IndexedDB). Kształt kreski liczy perfect-freehand (`vendor/perfect-freehand.js`): wygładzanie w trzech stopniach (pole `wygladzanie` pliku) i grubość z nacisku rysika albo z prędkości. Bieżąca kreska powstaje na osobnej warstwie nad kartką, z punktami przewidywanymi tam, gdzie przeglądarka je podaje; na iPadzie płótno wyłącza Scribble.

Publikacja nagrania autora: „Pobierz plik” w `nagraj.html`, plik zapisać jako `dane/<ID>.json` (pole `zastepcze` ma wartość `false`).
Prototyp nie jest połączony z aplikacją Q Matura ani z serwerem; strony mają `noindex`.
