# 15. Wdrożenia, kopie i kłopoty

## Jak zmiany trafiają do użytkowników

**Strony** (HTML, JavaScript, dane zadań) publikuje GitHub Pages po każdym zapisie na gałęzi `main`, zwykle w ciągu jednej do dwóch minut. Telefony mogą pokazywać starszą wersję do odświeżenia strony.

**Serwery** (katalog `supabase/`) wdraża GitHub Actions po każdym zapisie zmieniającym ten katalog: najpierw sprawdza migracje na czystej bazie i typy serwerów, potem wysyła migracje i funkcje do projektu Supabase. Klucze leżą w sekretach repozytorium, nigdy w kodzie ani w rozmowie. Ten sam mechanizm wgrywa do bazy arkusze Q Matury po każdej ich zmianie; serwer wydaje je tylko uczniom z czynnym dostępem i prowadzącym. Wynik wdrożenia widać w zakładce Actions repozytorium. Raz wdrożonej migracji się nie zmienia; zmiana bazy to zawsze nowy plik migracji.

**Arkusze Google** mają własny kod Apps Script (`*/apps_script.gs`), który wdraża się ręcznie: w edytorze skryptu wkleić nowy kod i zapisać. Wersje opisuje się w postaci `vX.Y · RRRR-MM-DD · opis · skrót commita`; każdy moduł ma własną numerację. Większość zmian w aplikacjach nie wymaga nowej wersji Apps Script, bo arkusze są już tylko raportem.

## Arkusze jako raport

Arkusz łączy się z bazą przez menu „QUOZ: połącz z bazą” (adres serwera i token) i pobiera raport co 5 minut. W Q Impo, Q Pytaniach i Q Fiszkach karta Sterowanie publikuje się co minutę (w Fiszkach także karta Karty), w Q Teście zmiany pytań i ustawień idą do bazy w ciągu minuty. Gdy okno menu arkusza nie chce się otworzyć (zdarza się przy kilku kontach Google w jednej przeglądarce), te same polecenia można uruchomić w edytorze skryptu: `quozPolaczZEdytora`, `quozPrzeniesZEdytora`.

## Kopie zapasowe

W menu każdego arkusza jest „Kopia zapasowa: włącz co tydzień”. W każdą niedzielę około 3:00 kopia całego arkusza trafia do podfolderu Kopie obok arkusza; zostaje 8 najnowszych. „Zrób teraz” wykonuje kopię od razu. Baza Supabase (plan Pro) ma własne codzienne kopie.

## Testy

Przed każdym wdrożeniem uruchamia się testy modułu: serwery Supabase na lokalnym Postgresie (`bash tests/supabase/uruchom.sh <tryb>`, tryby: domyślny dla Q Matury, `qquiz`, `qtest`, `moduly` dla Impo, Pytań i Fiszek, `qkolo`, `logowanie`), a strony w przeglądarce sterowanej przez Playwright. Wszystko naraz: `bash tests/wszystkie.sh` (kilkanaście minut). Testy nigdy nie łączą się z prawdziwą bazą.

## Typowe kłopoty

**„Brak połączenia z serwerem”.** Najpierw odświeżyć stronę. Jeśli trwa dłużej, sprawdzić, czy ostatnie wdrożenie w zakładce Actions zakończyło się powodzeniem.

**„Zbyt wiele błędnych PIN-ów”.** Odczekać 10 minut albo użyć urządzenia, na którym panel był już otwierany, lub innej sieci (np. danych komórkowych). Blokada dotyczy jednego modułu, a w Quizie i Q Teście jednego quizu lub testu.

**Uczestnik nie może wejść do testu drugi raz.** To zasada jednej próby. W panelu: „Zezwól na ponowny start”.

**Zmiana w arkuszu nie pojawia się w aplikacji.** Treść większości modułów redaguje się teraz w panelu. W modułach, w których arkusz publikuje kartę Sterowanie (albo Karty), trzeba odczekać minutę albo użyć w menu arkusza „QUOZ: wyślij zmiany z arkusza teraz” (w Q Teście „Opublikuj zmiany teraz”).

**Uczeń Q Matury ma niezapisane wyniki.** Wyniki czekają w kolejce w telefonie i wysyłają się same po odzyskaniu sieci; ponowne wysłanie niczego nie dubluje. Nie należy wtedy czyścić danych przeglądarki.

**Komputer w sali.** Po zajęciach „Wyloguj z paneli” w menu QUOZ.
