# Q Fiszki

Nauka z fiszek z platformy QUOZ. Osobny adres (`/fiszki/`), osobny projekt Apps Script i osobny arkusz, więc wdrożenia nie dotykają quizu.

Adresy: `fiszki/` (uczestnik: karty „Mam konto” i „Pierwsze wejście”; link `?k=KOD` otwiera drugą z wpisanym kodem), `fiszki/#admin` (prowadzący: postępy, talie, import z quizu, dostęp z kodami QR zaproszeń).

Nauka: „Powtórka na dziś” (zaległe i nowe karty do limitu) albo „Cała talia” (plan zmienia tylko „Nie wiem”). Przyciski ocen mówią, kiedy karta wróci; ostatnią ocenę można cofnąć (czeka w kolejce, dopóki widać „Cofnij”). Podsumowanie pokazuje terminy powtórek i pozwala od razu powtórzyć trudne karty.

Talie w panelu (od 2026-12-10, serwer Supabase): dodawanie, edycja, włączanie, usuwanie kart i zmiana nazwy talii. Zmienione karty wracają do karty Karty w arkuszu z raportem (Apps Script v2.1 zastępuje kartę Karty, v2.0 tylko dopisuje nowe); publikacja z arkusza zachowuje karty zmienione w panelu, których arkusz jeszcze nie dostał (kolumna `panel`, znacznik `ksince`).

## Uruchomienie (jednorazowo)

1. Utwórz nowy arkusz Google, np. „Q Fiszki – talie”.
2. Rozszerzenia → Apps Script, wklej całość `fiszki/apps_script.gs`, zapisz.
3. Wróć do arkusza i odśwież stronę; w menu „Q Fiszki” wybierz „Przygotuj arkusz i ustaw PIN…”. Powstaną karty Sterowanie, Karty (z przykładową talią RR2), Uczestnicy i Postępy.
4. Apps Script → Wdróż → Nowe wdrożenie → Aplikacja internetowa; wykonuj jako: ja; dostęp: każdy.
5. Adres wdrożenia wpisz w `fiszki/index.html` w `var SCRIPT_URL=""`.
6. Import z quizu: w karcie Sterowanie wklej link do arkusza quizu („Arkusz quizu do importu”). Przy pierwszym imporcie Apps Script poprosi o zgodę na odczyt innych arkuszy.

## Arkusz

**Karty**: Talia | Przód | Tył | Podpowiedź | Aktywne (TAK/NIE) | Id. Id nadaje skrypt; poprawianie treści karty nie kasuje postępów, usunięcie Id tak. Talie nazwane „Przedmiot / część” (np. „Analiza matematyczna 3 / W8”) uczestnik widzi jako jeden blok przedmiotu z przełącznikami części; wybór części zapamiętuje urządzenie.
Wzory: `$…$` w tekście, `$$…$$` jako wzór wyświetlany (KaTeX). Nowa linia w komórce (Ctrl+Enter) jest zachowana.

**Grupy**: Grupa | Kod zaproszenia | Talie (puste = wszystkie; oddziel średnikiem) | Aktywna.
Nowe konto można założyć tylko z kodem aktywnej grupy; link zaproszenia `fiszki/?k=KOD` wpisuje kod sam. Grupa widzi tylko swoje talie.
Nowy kod (panel `#admin` → Dostęp) unieważnia stary bez wylogowania zarejestrowanych. Wyłączenie grupy blokuje wszystkich jej członków.

**Uczestnicy**: konto zakłada się przy pierwszym wejściu (z kodem zaproszenia); kolumna Grupa (puste = wszystkie talie, np. konto prowadzącego) i Aktywny (NIE = blokada od razu, także w trwającej sesji); PIN zapisany jako skrót. Uczestnika (konto i postępy) usuwa się w panelu, zakładka Dostęp, przyciskiem „Usuń”; ta osoba może potem założyć konto od nowa z kodem grupy, co służy też do resetu PIN-u. Dawniej: usuń wiersz uczestnika (postępy w karcie Postępy zostają i wrócą po ponownej rejestracji tym samym pseudonimem).

**Postępy**: wiersz na uczestnika i kartę (pudełko 1–5, data następnej powtórki, liczba odpowiedzi i pomyłek).
Menu „Odśwież kartę Statystyki” tworzy tabelę uczestnik × talia do wydruku lub dalszej analizy.

## Powtórki (system Leitnera)

„Wiem” przenosi kartę pudełko wyżej, „Nie wiem” do pudełka 1, „Prawie” zostawia w pudełku z powtórką jutro.
Odstępy pudełek 1–5 ustawia się w Sterowaniu (domyślnie 1, 2, 4, 8, 16 dni). Sesja: zaległe powtórki i losowo wybrane nowe karty (do limitu), wymieszane w losowej kolejności.
Karta oceniona „Nie wiem” wraca jeszcze w tej samej sesji, ale do postępów liczy się tylko pierwsza ocena. Opanowana = pudełko 4–5.
Przycisk „Ucz się teraz” daje naukę dowolną w każdej chwili: cała talia w losowej kolejności. Tu tylko „Nie wiem” zmienia plan (pudełko 1), a „Wiem” i „Prawie” nie przesuwają karty ani terminu, żeby nauka tuż po powtórce nie zawyżała opanowania; odpowiedzi liczą się do statystyk.
Odpowiedzi czekają w kolejce w przeglądarce i są wysyłane paczkami, więc brak zasięgu niczego nie gubi.

## Kopia zapasowa

Menu arkusza → „Kopia zapasowa: włącz co tydzień” (jednorazowo; Google poprosi o zgodę na Dysk i wyzwalacze). W każdą niedzielę ok. 3:00 kopia całego arkusza trafia do podfolderu „Kopie” w folderze arkusza (np. Q/Kopie); zostaje 8 najnowszych kopii, starsze idą do kosza Dysku. „Zrób teraz” wykonuje kopię od razu, „wyłącz” usuwa wyzwalacz. Kopia działa z menu arkusza, więc nie wymaga nowego wdrożenia aplikacji internetowej.
