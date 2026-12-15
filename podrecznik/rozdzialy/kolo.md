# 10. Q Koło

Strona kółka olimpijskiego z matematyki („Zdolni z Pomorza”, grupy SP i SPP). Uczeń widzi slajdy i zadania kolejnych spotkań, pracuje we własnym tempie ze wskazówkami, a prowadzący odsłania treści stopniowo i widzi postępy.

## Logowanie

Uczeń wybiera grupę, wpisuje **kod grupy** podany na sali, wybiera siebie z listy (imię i inicjał nazwiska; bez kodu grupy lista jest niedostępna) i przy pierwszym wejściu ustawia własny **PIN** (4–8 cyfr). Zapasowo działa osobisty kod `XXX-XXX` z kartki. Prowadzący widzi, kto i kiedy ustawił PIN, może go wyzerować i zmienić kod grupy.

Panel: `kolo/#panel` (PIN właściciela). Na ekranie logowania odnośnik do panelu widać tylko na urządzeniu prowadzącego; na każdym urządzeniu działa też trzykrotne stuknięcie w nazwę „Q Koło”. „Widok ucznia” pokazuje stronę tak jak uczeń grupy; odpowiedzi są sprawdzane, ale nic nie trafia do bazy ani do statystyk.

## Spotkanie

Spotkanie ma opis, **slajdy**, **zadania** i opcjonalnie **wykład do czytania**. Wszystko odsłania prowadzący: spotkanie, kolejne slajdy i poszczególne zadania. Nowe zadania są ukryte, dopóki prowadzący ich nie odsłoni albo nie rozpocznie pracy własnej.

**Slajdy**: prowadzący wgrywa PDF, przeglądarka zamienia strony na obrazy. Uczeń dostaje tylko obrazy odsłoniętych slajdów, bez pliku do pobrania; serwer sprawdza to przy każdym pobraniu, a przepustka do obrazu wygasa po 3 godzinach.

**Zadania** są otwarte, liczbowe albo wyboru, z poziomem (● podstawowe, ◆ rozszerzone, ★ z gwiazdką), wskazówkami i rozwiązaniem. Wczytuje się je z tekstu albo z LaTeX-a (`kolo/narzedzia/tex2kolo.py`). Klucz nigdy nie wychodzi poza panel.

**Rozwiązanie** ma trzy stany: ukryte, na żądanie ucznia (otwarcie przyciskiem „Zobacz rozwiązanie” zapisuje się) i dla wszystkich (także na tablicy).

**Wykład do czytania**: rozdział z LaTeX-a (`kolo/narzedzia/tex2wyklad.py`) wgrany przy spotkaniu, ukryty do odsłonięcia. Czytnik ma spis treści, odsyłacze, ramki (definicje, twierdzenia, przykłady, zwinięte rozwiązania), wielkość liter, tło jasne, ciepłe lub ciemne i druk. Raz pobrany wykład działa bez sieci. Przy zadaniu, które jest też zadaniem spotkania, jest przycisk do niego i powrót do tego samego miejsca wykładu.

## Na żywo

Zakładka „Na żywo”: wybór zadania na tablicę, zamknięcie pytania (tablica pokazuje rozkład odpowiedzi), rozwiązania, slajdy, praca własna i macierz postępów (uczeń × zadanie, z imionami). Uczeń może poprosić o pomoc („Potrzebuję pomocy”).

**Tablica** (`kolo/#tablica/SP`, bez PIN-u) pokazuje wyłącznie liczby: ekran powitalny z kodem QR, zadanie z licznikiem odpowiedzi i rozkładem po zamknięciu, w pracy własnej paski „skończone” i liczbę próśb o pomoc. Imion nie pokazuje nigdy.

**Ogłoszenia**: krótki tekst dla bieżącej grupy albo wszystkich grup, z opcjonalną datą „widoczne do”. Uczeń widzi je na górze strony; „Rozumiem” chowa je do „Wcześniejszych ogłoszeń”. Powiadomień push nie ma.

## Postępy

Przy każdej komórce macierzy panel pokazuje **sposób rozwiązania**: samodzielnie, ze wskazówkami (z liczbą użytych przed rozwiązaniem), po otwarciu rozwiązania, oraz „w domu”, gdy rozwiązanie przyszło innego dnia niż data spotkania (czas warszawski). Zestawienie grupy (uczeń × spotkanie) pobiera się jako CSV.

**Wyniki testów** wejścia i wyjścia (Q Test, testy `kolosp`, `kolospp`) wczytuje się w spotkaniu wprost z Q Testu albo z pliku CSV. Wiersze dopasowuje się do uczniów po imieniu i nazwisku, niedopasowane przypisuje się ręcznie. Po włączeniu „Widoczne” uczeń widzi swój wynik i pozycje do poprawy, bez poprawnych odpowiedzi.

## Kalendarz i frekwencja

Spotkanie ma godziny, miejsce i uwagi (nowe spotkanie przejmuje godziny i miejsce poprzedniego). Uczeń widzi kalendarz z najbliższym spotkaniem i pobiera plik `.ics` do kalendarza telefonu.

Zakładka 📊 ma dwie części. **Ruch** to anonimowy licznik wejść: wejście to otwarcie aplikacji albo powrót po co najmniej 15 minutach; wykres dzień po dniu i według pory dnia; podgląd prowadzącego się nie liczy. **Obecność**: uczeń jest obecny, gdy w czasie spotkania (godziny ± 30 minut, bez godzin cały dzień) miał otwartą aplikację, działał przy zadaniu albo ma wynik testu tego spotkania. Ręczna poprawka ma pierwszeństwo. Lista obecności ma druk i CSV.

## Dane

Zapisujemy tylko imię (tak, jak wpisze prowadzący), kod i skrót PIN-u ucznia. Konto wygasa z datą końca programu (ustawienie grupy), a po 30 dniach serwer usuwa ucznia razem z dziennikiem. Ruch i aktywność serwer usuwa po 400 dniach, ogłoszenia 30 dni po dacie ważności. Eksport i usunięcie danych osoby są przy uczniu (menu ⋯); podgląd postępów, listy obecności i zestawienia zapisują się w dzienniku dostępu.
