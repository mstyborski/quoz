# Klipy na stronę sprzedażową (telefon i tablet)

Dwa klipy w nagłówku `strona-qmatura/index.html`: na telefonie `animacje/klip-telefon.mp4` i `animacje/klip-tablet.mp4` (720×900, 4:5), na ekranie szerszym niż 860 px `klip-telefon-szeroki.mp4` i `klip-tablet-szeroki.mp4` (1280×720, 16:9; urządzenie z boku, podpis obok).
Telefon nadlatuje z lewej z dołu, tablet z prawej z góry; na ekranie po kolei rośnie prognoza wyniku, porusza się
animacja „Funkcja kwadratowa” i na kartce z `matura/mowione/pisz.html` powstaje rozwiązanie (telefon obraca się wtedy
do poziomu). Na końcu hasło „Myśl. Nazywaj. Licz.”

Skrypty pracują w katalogu `/tmp/kd` (skopiuj tam `scene.html`, `rec.js`, `film.js` i `strona-qmatura/obrazy/logo-daltonizm.svg` jako `logo.svg`):

1. Mock Q Matury: `GS=matura/apps_script.gs FIX=tests/matura_fixture.json node tests/server.js 8791` oraz serwer plików w katalogu repozytorium na 8800 (`python3 -m http.server 8800`).
2. Ekrany (klatki 30/s): `node rec.js tel` i `node rec.js tab` (odcinki `ring`, `anim`, `kartka`; kartka jest wspólna).
3. Scena: `node film.js tel 660` i `node film.js tab 650` (klatki JPG w `out_tel/`, `out_tab/`); wersja szeroka z `SZEROKI=1` przed poleceniem (klatki 1920×1080 w `out_tel_szer/`, `out_tab_szer/`).
4. Film: `ffmpeg -framerate 30 -i out_tel/%04d.jpg -c:v libx264 -crf 20 -pix_fmt yuv420p full_tel.mp4`, potem wersja na stronę `-vf scale=720:900 -crf 25 -movflags +faststart`; kadr startowy to klatka 130. Wersja szeroka: pełna jakość 1920×1080, na stronę `-vf scale=1280:720 -crf 25 -movflags +faststart` jako `klip-<urządzenie>-szeroki.mp4` i `.jpg`.

Tło (2026-12-16, prośba właściciela): jednolity kolor nagłówka strony `#04253f` i jedna poświata za urządzeniem, gasnąca przed krawędziami kadru. Na stronie w skórce Niebieskiej klip nie ma ramki, a jego krawędzie przechodzą w nagłówek (maska w `styl.css`), więc telefon i tablet wyjeżdżają ze strony. Przy zmianie koloru nagłówka trzeba zmienić kolor w `scene.html` i nagrać klipy ponownie. Po nowym nagraniu podnieś `KV` w `strona.js` i `?v=` w `index.html` i `ostra.html`.

W kontenerze bez Chromium z Playwrighta dopisz w `rec.js` i `film.js` `chromium.launch({executablePath:'/usr/bin/google-chrome'})`.

## Film „Q Matura na ekranie”

`python3 matura/narzedzia/klipy/ekran.py wynik.mp4 [iphone ipad android]` nagrywa z `matura/ekran.js` film 1080×1350 z krokami dodawania aplikacji do ekranu. Po zmianie kroków w `ekran.js` nagraj go od nowa.
