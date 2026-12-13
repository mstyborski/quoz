# Q Matura

Przygotowanie do matury z matematyki z rodziny QUOZ. Osobny adres (`/matura/`), osobny projekt Apps Script i osobny arkusz w folderze **Q/Q Matura** (dane osobowe uczniów, więc udostępnianie niezależne od reszty Q).

Adresy: `matura/` (uczeń: kod od prowadzącego, raz na urządzeniu; link `matura/?k=KOD` wpisuje kod sam), `matura/#admin` (prowadzący: PIN, lista uczniów, raport przed spotkaniem).

## Uruchomienie (jednorazowo)

1. W folderze Q/Q Matura utwórz nowy arkusz Google, np. „Q Matura – uczniowie”.
2. Rozszerzenia → Apps Script, wklej całość `matura/apps_script.gs`, zapisz.
3. Wróć do arkusza i odśwież stronę; w menu „Q Matura” wybierz „Przygotuj arkusz i ustaw PIN…”. Powstaną karty Sterowanie, Uczniowie, Próby, Zgłoszenia i Zdarzenia.
4. Apps Script → Wdróż → Nowe wdrożenie → Aplikacja internetowa; wykonuj jako: ja; dostęp: każdy.
5. Adres wdrożenia wpisz w `matura/index.html` w `var SCRIPT_URL=""`.
6. Uczniów dodajesz w panelu `#admin` (albo z menu arkusza „Dodaj ucznia…”); każdy dostaje kod w postaci XXX-XXX i link do wysłania.

## Treść

Zadania, podpowiedzi, baza wiedzy prowadzącego, cytaty i karty metod nauki leżą w `matura/data/content.json` (publiczne, w repozytorium). Arkusz przechowuje wyłącznie dane uczniów. Obecnie: matura PP z 5 maja 2026 r. (37 pozycji, 50 pkt) z kluczami i schematami punktowania CKE, współczynnikami łatwości ze sprawozdania CKE, diagnozą błędnych odpowiedzi i dwustopniową drabinką podpowiedzi.

Indeks bazy CKE (`indeks` w content.json, 454 pozycje): arkusze 2026 (PP marzec/maj/czerwiec/sierpień, PR maj/czerwiec), 2023 (PP i PR maj, PP próbna grudzień), diagnostyczne i próbne CKE 2022 oraz zbiory zadań CKE 2022 – z wymaganiami, punktacją, kluczem i schematem oceniania; panel prowadzącego podpowiada z nich zadania bliźniacze do każdego wymagania. Zakładka „O maturze” i przerywniki „Czy wiesz, że…” korzystają ze sprawozdania CKE 2026 i raportu CKE EM23. Zadania bliźniacze (do arkuszy PP: maj 2025 – 35, maj 2026 – 37, czerwiec 2026 – 35; PR maj 2026 – 13; skrypty `narzedzia/arkusze/*_B.py`) mają identyfikator z sufiksem `-B`, pole `blizniak_od` i dyskretny znak ◇ przy numerze; nie liczą się do prognozy wyniku jako zadania CKE, ale zasilają opanowanie wymagań. Pliki PDF: Q/Q Matura/Źródła CKE, arkusz zbiorczy: Q/Q Matura/„Q Matura – baza zadań”.

## Łatwości

`latwosc_cke` to współczynnik łatwości ze sprawozdania CKE (sesje majowe 2025 i 2026; `narzedzia/latwosci_cke.py` ze źródłem). Pozostałe zadania mają `latwosc_est` – szacunek z modelu ridge na skali logitowej (`narzedzia/latwosc.py`, walidacja LOO: 10,5 pp wobec 12,3 pp dla naiwnego szacunku). Kolejność po dodaniu arkusza: `latwosci_cke.py` → `latwosc.py` → `buduj.py`. Szacunek wchodzi do modelu Rascha z wagą 0,5, nie trafia do prognozy ani do komunikatów dla ucznia (podręcznik, 5.2a).

## Arkusz

**Sterowanie**: Nazwa, PIN prowadzącego, domyślna data najbliższej lekcji, liczba zadań w puli tygodnia, logowanie Google (przygotowane, domyślnie wyłączone).

**Uczniowie**: Kod | Imię i nazwisko | Poziom (PP/PR) | Tryb (kurs / konsultacje) | Aktywny (NIE = blokada od razu) | E-mail Google (na później) | daty | własna data lekcji | pula tygodnia | ustawienia ucznia (motyw, dostępność) | Uwagi. Reset dostępu: zmień kod w kolumnie Kod (historia ucznia jest przypisana do kodu, więc zmień go też w pozostałych kartach albo dodaj ucznia od nowa).

**Próby**: wiersz na każde rozwiązanie: punkty, czas rozwiązywania (s), liczba podpowiedzi, wykryty typ błędu, pewność zadeklarowana przed sprawdzeniem (1 zgaduję, 2 raczej tak, 3 na pewno; kolumna za Id, starsze arkusze dostają ją automatycznie).

**Zgłoszenia**: samoocena ucznia przy zadaniu (Rozumiem / Mam wątpliwość / Chcę omówić), powody, notatka, kolumna Omówione (prowadzący oznacza w panelu). Nowsza samoocena tego samego zadania zastępuje starszą.

**Zdarzenia**: pominięte zadania i sesje przerwane przed końcem (sygnał unikania).

Zdarzenia czekają w kolejce w przeglądarce i są wysyłane paczkami z identyfikatorami, więc brak zasięgu niczego nie gubi, a ponowne wysłanie niczego nie dubluje.

## Panel prowadzącego

Lista uczniów z liczbą prób i otwartych zgłoszeń, dodawanie uczniów, blokada, domyślna data lekcji i wielkość puli. Raport ucznia: sygnały diagnostyczne (kalibracja, tempo, drabinka podpowiedzi, powtarzający się błąd, retencja, transfer, unikanie) z interpretacją i propozycją interwencji, agenda zgłoszeń według priorytetu z kartą przygotowania merytorycznego dla każdego wymagania, ustawienie daty lekcji i nowej puli, oznaczanie zgłoszeń jako omówione. Karta „Pomiar”: umiejętność θ z modelu Rascha z błędem standardowym, zakres prognozy 80%, szansa na ≥ 30% (tylko dla prowadzącego), zaległe powtórki, kalibracja pewności (krzywa, miara Briera, indeks pewności).

Karta „Dane ucznia” na końcu raportu: zmiana imienia i nazwiska ucznia (kod i historia pozostają bez zmian, serwer nie przyjmie pustego imienia, a dziennik dostępu zapisuje tylko fakt zmiany), zmiana poziomu matury, pobranie wszystkich danych ucznia w pliku JSON (prawo dostępu do danych) i usunięcie ucznia (prawo do usunięcia danych). Usunięcie wymaga wpisania kodu ucznia i kasuje jego wiersze z kart Uczniowie, Próby, Zgłoszenia, Zdarzenia, Pomoce i Spotkania; anonimowa Ankieta zostaje. Nauczyciel usuwa tylko swoich uczniów, co sprawdza serwer. Dane pozostają jeszcze w cotygodniowych kopiach zapasowych, dopóki te nie zostaną zastąpione nowszymi (8 tygodni).

## Metodologia

`matura/data/podrecznik.md` to podręcznik metodologiczny prowadzącego (zakładka „Podręcznik” w panelu): diagnoza zadanie po zadaniu (analityka uczenia się) i katalog sygnałów, kalibracja pewności, model pomiaru Rascha, dobór zadań w strefie najbliższego rozwoju, powtórki rozłożone (2/5/12 dni), interwencje, etyka danych, plan badawczy i bibliografia. Bloki `:::uczen <id>` … `:::` są jednocześnie treścią zakładki ucznia „Metoda” (jedno źródło); prowadzący widzi je w ramce i ma podgląd zakładki ucznia.

## Kopia zapasowa

Jak w pozostałych modułach: menu arkusza → „Kopia zapasowa: włącz co tydzień”. Kopie trafiają do podfolderu „Kopie” obok arkusza (Q/Q Matura/Kopie).
