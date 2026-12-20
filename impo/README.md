# Q Impo

Gra „Impostor” z platformy QUOZ. Osobny adres (`/impo/`), osobny projekt Apps Script i osobny arkusz, więc wdrożenia nie dotykają quizu.

Adresy: `impo/` (gracz, link z kodem `?g=ABCD`), `impo/#host` (prowadzenie gry, także na telefonie), `impo/#sala/KOD` (ekran dla sali na rzutnik: kod QR, gracze, zasady, punkty; bez PIN-u i bez przycisków, nigdy nie pokazuje hasła), `impo/#admin` (baza haseł), `impo/#jeden` (gra na jednym telefonie: imiona graczy, telefon podawany z rąk do rąk, losowanie osoby zaczynającej i kolejka zgodnie z ruchem wskazówek zegara; PIN prowadzącego, hasła losowane na urządzeniu z kopii bazy, bez zapisu na serwerze).

Warianty gry: Klasyczny (impostor nie zna hasła), Z podpowiedzią (dostaje podobne słowo i kategorię), Tajniak (dostaje podobne słowo jako swoje hasło). Liczba impostorów jest ograniczona do mniej niż połowy graczy. Punkty (od 2026-12-10, serwer Supabase): udane zgadnięcie hasła albo nieodkryty impostor daje impostorom 2 punkty, odkrycie impostora albo chybione zgadywanie daje pozostałym 1 punkt; punktację wyłącza się w „Więcej ustawień”.

## Uruchomienie (jednorazowo)

1. Utwórz nowy arkusz Google, np. „Q Impo – hasła”.
2. Rozszerzenia → Apps Script, wklej całość `impo/apps_script.gs`, zapisz.
3. Wróć do arkusza i odśwież stronę; w menu „Q Impo” wybierz „Przygotuj arkusz i ustaw PIN…”. Powstaną karty Sterowanie i Hasła z bazą startową (13 kategorii, około 210 haseł).
4. Apps Script → Wdróż → Nowe wdrożenie → Aplikacja internetowa; wykonuj jako: ja; dostęp: każdy.
5. Adres wdrożenia wpisz w `impo/index.html` w `var SCRIPT_URL=""`.

## Arkusz

Karta **Hasła**: Kategoria | Hasło | Podobne hasła (dla impostora, oddzielone średnikiem) | Aktywne (TAK/NIE).
Gdy hasło nie ma podobnych, impostor dostaje inne hasło z tej samej kategorii.
Karta **Historia rund** zapisuje każde rozdanie.

## Kopia zapasowa

Menu arkusza → „Kopia zapasowa: włącz co tydzień” (jednorazowo; Google poprosi o zgodę na Dysk i wyzwalacze). W każdą niedzielę ok. 3:00 kopia całego arkusza trafia do podfolderu „Kopie” w folderze arkusza (np. Q/Kopie); zostaje 8 najnowszych kopii, starsze idą do kosza Dysku. „Zrób teraz” wykonuje kopię od razu, „wyłącz” usuwa wyzwalacz. Kopia działa z menu arkusza, więc nie wymaga nowego wdrożenia aplikacji internetowej.
