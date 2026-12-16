# Klipy na stronę sprzedażową (telefon i tablet)

Dwa klipy w nagłówku `strona-qmatura/index.html` (`animacje/klip-telefon.mp4`, `animacje/klip-tablet.mp4`, 720×900, 4:5).
Telefon nadlatuje z lewej z dołu, tablet z prawej z góry; na ekranie po kolei rośnie prognoza wyniku, porusza się
animacja „Funkcja kwadratowa” i na kartce z `matura/mowione/pisz.html` powstaje rozwiązanie (telefon obraca się wtedy
do poziomu). Na końcu hasło „Myśl na kartce. Mów pięknie. Licz na nas.”

Skrypty pracują w katalogu `/tmp/kd` (skopiuj tam `scene.html`, `rec.js`, `film.js` i `strona-qmatura/obrazy/logo-daltonizm.svg` jako `logo.svg`):

1. Mock Q Matury: `GS=matura/apps_script.gs FIX=tests/matura_fixture.json node tests/server.js 8791` oraz serwer plików w katalogu repozytorium na 8800 (`python3 -m http.server 8800`).
2. Ekrany (klatki 30/s): `node rec.js tel` i `node rec.js tab` (odcinki `ring`, `anim`, `kartka`; kartka jest wspólna).
3. Scena: `node film.js tel 660` i `node film.js tab 650` (klatki JPG w `out_tel/`, `out_tab/`).
4. Film: `ffmpeg -framerate 30 -i out_tel/%04d.jpg -c:v libx264 -crf 20 -pix_fmt yuv420p full_tel.mp4`, potem wersja na stronę `-vf scale=720:900 -crf 25 -movflags +faststart`; kadr startowy to klatka 130.
