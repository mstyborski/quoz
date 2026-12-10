# Q Pytania

Pytania z sali z głosowaniem (w stylu Slido) z platformy QUOZ. Osobny adres (`/pytania/`), osobny projekt Apps Script i osobny arkusz, więc wdrożenia nie dotykają quizu.

Adresy: `pytania/` (uczestnik, link z kodem `?s=ABCD`), `pytania/#host` (prowadzący: lista sesji, nowa sesja), `pytania/#host/ABCD` (prowadzenie sesji), `pytania/#sala/ABCD` (ekran dla sali na rzutnik: wyróżnione pytanie i najpopularniejsze; bez PIN-u, nigdy nie pokazuje pytań czekających na zatwierdzenie ani ukrytych).

Uczestnik widzi podczas pisania podobne pytania z listy (przycisk „Też pytam”); wzory między znakami dolara rysuje KaTeX. Po zakończeniu sesji podsumowanie pozwala przenieść pytania bez odpowiedzi, razem z głosami, do nowej sesji (`create` z polem `from`, serwer Supabase).

## Uruchomienie (jednorazowo)

1. Utwórz nowy arkusz Google, np. „Q Pytania – zajęcia”.
2. Rozszerzenia → Apps Script, wklej całość `pytania/apps_script.gs`, zapisz.
3. Wróć do arkusza i odśwież stronę; w menu „Q Pytania” wybierz „Przygotuj arkusz i ustaw PIN…”. Powstaną karty Sterowanie, Sesje i Pytania.
4. Apps Script → Wdróż → Nowe wdrożenie → Aplikacja internetowa; wykonuj jako: ja; dostęp: każdy.
5. Adres wdrożenia wpisz w `pytania/index.html` w `var SCRIPT_URL=""`.

## Jak działa

Uczestnik wchodzi kodem lub QR, bez logowania i pseudonimu. Zadaje pytanie (domyślnie anonimowo; z włączonymi podpisami może się podpisać) i głosuje „▲” na pytania innych; głos można cofnąć, na własne pytanie głosować nie można. Lista ma zakładki Popularne, Najnowsze i Odpowiedziane.

Prowadzący widzi listę z liczbą głosów i dla każdego pytania ma: ★ Pokaż (wyróżnienie na ekranie i u uczestników), ✓ Odpowiedziane, Ukryj (pytanie znika z listy, zostaje w arkuszu). Przełączniki sesji: przyjmowanie pytań (wyłączone: można tylko głosować), moderacja (nowe pytania czekają na akceptację, widzi je tylko autor), podpisy. Zakończoną sesję można usunąć z listy sesji albo z jej ekranu („Usuń sesję”): znika wiersz z karty Sesje i wszystkie jej pytania z karty Pytania; operacja jest nieodwracalna, więc przed usunięciem warto pobrać dane, jeśli będą potrzebne. Tryb prezentacji pokazuje na rzutniku wyróżnione pytanie, sześć najczęściej wybieranych i mały kod QR.

Ochrona przed nadużyciami: odstęp między pytaniami jednej osoby (Sterowanie), najwyżej 15 pytań z urządzenia i 250 w sesji, odrzucanie identycznych pytań (z prośbą o zagłosowanie na istniejące).

## Arkusz

**Sterowanie**: nazwa, PIN, paleta kolorów, maksymalna długość pytania, odstęp między pytaniami, domyślna moderacja i podpisy dla nowych sesji.

**Sesje**: Kod | Nazwa | Utworzona | Przyjmuje pytania | Moderacja | Podpisy | Wyróżnione (Id) | Zakończona.

**Pytania**: Czas | Sesja | Id | Pytanie | Podpis | Status (Opublikowane, Do akceptacji, Odpowiedziane, Ukryte, Wycofane) | Głosy | Autor | Głosujący.
Autor i głosujący są zapisani jako skróty urządzeń, nie tokeny: pozwalają policzyć osoby, ale nie ustalić, kto pytał.

Eksport: na liście sesji „XLSX” przy sesji, „Wszystkie do XLSX” i „Wszystkie do arkusza Google” (nowy arkusz w tym samym folderze co arkusz Q Pytania, z linkiem do pobrania jako XLSX); w widoku sesji „Pobierz XLSX”. Arkusz Pytania (sesja, pytanie, głosy, status, podpis, czas; bez wycofanych, posortowane wg głosów) i Sesje (podsumowanie). Warto pobrać dane przed usunięciem sesji.

Menu „Odśwież kartę Podsumowanie” tworzy tabelę sesji z liczbą pytań, odpowiedzianych, głosów, autorów i pięcioma najwyżej ocenionymi pytaniami.
Ręczne poprawki w kartach Sesje i Pytania trafiają do aplikacji po użyciu menu „Wczytaj ponownie zmiany z arkusza” (stan sesji jest trzymany w pamięci podręcznej do szybkiego odczytu).

## Kopia zapasowa

Menu arkusza → „Kopia zapasowa: włącz co tydzień” (jednorazowo; Google poprosi o zgodę na Dysk i wyzwalacze). W każdą niedzielę ok. 3:00 kopia całego arkusza trafia do podfolderu „Kopie” w folderze arkusza (np. Q/Kopie); zostaje 8 najnowszych kopii, starsze idą do kosza Dysku. „Zrób teraz” wykonuje kopię od razu, „wyłącz” usuwa wyzwalacz. Kopia działa z menu arkusza, więc nie wymaga nowego wdrożenia aplikacji internetowej.
