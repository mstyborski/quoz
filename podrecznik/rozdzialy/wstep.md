# 1. QUOZ w skrócie

QUOZ to rodzina narzędzi do zajęć i nauki, które działają w przeglądarce telefonu albo komputera. Uczestnik niczego nie instaluje i w większości modułów nie zakłada konta. Strona główna: `mstyborski.github.io/quoz/`.

## Moduły

| Moduł | Uczestnik | Prowadzący | Do czego służy |
| --- | --- | --- | --- |
| Quiz | `v2/` | `v2/#admin`, ekran `v2/#tv`, `v2/#gp` | quiz na żywo, Wyzwanie w dowolnej chwili, Grand Prix |
| Głosowanie i opinie | `v2/?glosowanie` | `v2/#admin/glosowanie`, `v2/#historia` | głosowania tajne i jawne, chmura opinii, bilet wyjścia |
| Q Impo | `impo/` (kod gry) | `impo/#host`, `impo/#admin`, ekran `impo/#sala/KOD` | gra towarzyska w ukryte hasło |
| Q Pytania | `pytania/` (kod sesji) | `pytania/#host`, ekran `pytania/#sala/KOD` | pytania z sali z głosowaniem |
| Q Test | `test/` | `test/#host` | sprawdzian na telefonie, punkty liczy serwer |
| Q Fiszki | `fiszki/` | `fiszki/#admin` | nauka z powtórkami rozłożonymi w czasie |
| Q Matura | `matura/` (kod ucznia) | `matura/#admin` | kurs maturalny z prognozą wyniku i raportem przed spotkaniem |
| Q Koło | `kolo/` (kod grupy) | `kolo/#panel`, tablica `kolo/#tablica/SP` | kółko olimpijskie: slajdy, zadania, praca własna |
| Q Impreza | `impreza/?w=KOD` (osobisty link) | `impreza/#admin`, ekran `impreza/#sala/KOD` | zaproszenie, odpowiedzi gości, kto co przynosi, pytania do Quizu |
| Q Regaty | – (na razie tylko właściciel) | `regaty/` | pamiętnik startów w regatach, mapa, notatki |

Moduły są od siebie niezależne. Każdy ma własny serwer, własny PIN panelu i własne dane, więc zmiana w jednym nie dotyka pozostałych.

## Jak to jest zbudowane

Strony leżą w publicznym repozytorium na GitHubie i są publikowane przez GitHub Pages. Same strony nie przechowują danych. Dane trzyma serwer modułu: od grudnia 2026 r. wszystkie moduły działają na Supabase (baza Postgres we Frankfurcie, funkcje serwera w TypeScripcie). Adresy serwerów są w jednym pliku, `quoz-config.js`.

Arkusze Google zostały przy modułach jako raport i wygodny edytor treści: arkusz pobiera wyniki z bazy co kilka minut, a w niektórych modułach wysyła do bazy treść (karta Sterowanie, karty, pytania). Każdy moduł ma osobny arkusz w folderze **Q** na Dysku. Q Koło i Q Impreza nie mają arkusza.

O dostępie decyduje wyłącznie serwer. Panel bez właściwego PIN-u nic nie pokaże, nawet jeśli ktoś zna jego adres. Ukrycie odnośników przed uczestnikami tylko porządkuje ich ekrany i niczego nie zabezpiecza.

## Jak czytać ten podręcznik

Rozdziały 2–12 opisują moduły: co widzi uczestnik, co robi prowadzący i jak liczone są liczby w panelu. Rozdział 13 zbiera wszystkie metryki w jednym miejscu, rozdział 14 podsuwa scenariusze zajęć, a rozdział 15 opisuje wdrożenia, kopie zapasowe i typowe kłopoty. Pole „Szukaj” u góry zawęża podręcznik do fragmentów z danym słowem. Przycisk „Drukuj” zapisuje całość jako PDF.

Metodologię Q Matury (model pomiaru, kalibracja, sygnały, bibliografia) opisuje szczegółowo osobny podręcznik metodologiczny w panelu Q Matury. Tu jest jego streszczenie.
