# Rozwiązania jako matematyczne opowiadanie

Każde zadanie Q Matury ma dwa rozwiązania, które się uzupełniają. **Zapis skrócony** (pole `rozwiazanie` w skrypcie arkusza) to kilka linii jak w klasycznym podręczniku: same przekształcenia, pełna precyzja. **Opowieść** (pole `opowiesc`, ten katalog) prowadzi ucznia przez to samo rozumowanie pełnymi zdaniami, tak jak opowiedziałby je nauczyciel przy tablicy. Opowieść nie zastępuje precyzji, tylko ją objaśnia: każdy wzór z zapisu skróconego pojawia się w niej we właściwym miejscu.

Myśl przewodnia właściciela: rozwiązanie z matematyki powinno się czytać jak opowiadanie. Język jest równie ważny jak matematyka.

## Plik i format

Jeden plik na arkusz: `matura/data/opowiesci/<ID arkusza>.md`. Każde zadanie zaczyna się nagłówkiem `## <id zadania>` (np. `## PR-2025-05-6`, bliźniak `## PR-2025-05-6-B`). Tekst to Markdown ze wzorami KaTeX (`$…$` w tekście, `$$…$$` w osobnym wierszu). Skrypt `buduj.py` dołącza opowieści do plików `data/arkusze/<ID>.json`, sprawdza identyfikatory i wzory. Zadanie bez opowieści pokazuje jak dotąd sam zapis skrócony. Linia z samymi trzema łącznikami `---` (z pustym wierszem przed i po) oddziela kolejne fragmenty opowieści. Aplikacja pokazuje ją jako krótką, bladą kreskę i nieco większy odstęp: czytelnik czuje przejście do następnego etapu, choć nic nie przyciąga uwagi. Bez numerów kroków i bez słów „Krok 1”.

Kreski wyznaczają też kroki w przykładach z luką (wygaszanie kroków, podręcznik 7.1). W powtórce po wyraźnym błędzie aplikacja pokazuje wstęp i początkowe fragmenty opowieści bliźniaka, a ostatni fragment (później dwa ostatnie) zasłania; uczeń pisze go na kartce i dopiero wtedy odsłania. Dlatego kreska powinna stać tam, gdzie kończy się jeden etap rozumowania, a fragment po niej powinien dać się napisać samodzielnie, gdy zna się wszystko, co było przed nim. Krótki fragment końcowy bez wzoru wyświetlanego (odpowiedź, uwaga na koniec) aplikacja dołącza do poprzedniego kroku.

## Budowa opowieści

1. **Wprowadzenie** – kilka zdań: co mamy znaleźć lub wykazać, z czego skorzystamy i jaką drogą do tego dojdziemy (etapy).
2. **Droga** – kolejne kroki w akapitach. Przy każdym kroku słowo o tym, dlaczego go robimy. Ważne obliczenia jako wzory wyświetlane, zawsze wplecione w zdanie, z interpunkcją.
3. **Rozstrzygnięcia** – przypadki odrzucone z uzasadnieniem; uwagi o tym, co egzaminator wymaga zapisać.
4. **Odpowiedź** – pełnym zdaniem, w słowach polecenia.
5. **Na koniec (nieobowiązkowo)** – jedno lub dwa zdania skojarzenia, reguły do zapamiętania albo sprawdzenia sensu wyniku.

## Język

- Narrator mówi w pierwszej osobie liczby mnogiej: „zauważmy”, „mamy”, „policzmy”. Dzięki temu nie trzeba form zależnych od płci ucznia.
- Pełne, proste zdania; spójniki rozumowania („ponieważ”, „zatem”, „stąd”, „wtedy”) w miejsce strzałek i skrótów.
- Bez fabuły i bez ozdobnych metafor. Skojarzenia są mile widziane, gdy pomagają zrozumieć lub zapamiętać (symetria równań, reguła znaku przy potędze nieparzystej).
- Bez sloganów i sztucznych przeciwstawień; komunikat opisuje matematykę, nie ocenia ucznia.
- Odrobina humoru jest mile widziana (decyzja właściciela, 2026-12-09): krótka, życzliwa uwaga, najwyżej jedna lub dwie w opowieści, nigdy kosztem ucznia ani precyzji. Żart dotyczy matematyki lub sytuacji z zadania, np. bakterii, które „znają procent składany”.
- Polska typografia: cudzysłów „…”, półpauza –, przecinek dziesiętny `{,}` we wzorach, wymowa trudnych nazwisk w nawiasie: Viète [czyt. wiet].
- Wzór wyświetlany musi zmieścić się na ekranie telefonu (około 300 px): jedna równość w wierszu, dłuższe przekształcenia w `aligned` z łamaniem `\\`. Sprawdza to skrypt `python3 narzedzia/szerokosc_wzorow.py data/opowiesci/<arkusz>.md` (z katalogu `matura/`); uruchom go przed commitem nowych opowieści.
- Długość: zadanie zamknięte zwykle 80–200 słów, otwarte do około 400.

Ogólne zasady języka Q Matury: `matura/data/podrecznik.md`, rozdział 10.1.

## Zakreślacz

Uczeń może zaznaczyć dowolny fragment opowieści i zakreślić go jednym z trzech kolorów (żółty, zielony, różowy), podkreślić albo zetrzeć gumką; wzór KaTeX zakreśla się zawsze w całości. Zakreślenia zapisują się na urządzeniu ucznia (`localStorage`, klucz `qm_hl_<kod>_<id zadania>`) i wracają przy kolejnym otwarciu rozwiązania. Zapis zawiera skrót treści opowieści: po zmianie tekstu stare zakreślenia są pomijane, żeby nie trafiły w złe miejsce. Kod: `matura/zakreslacz.js`.

## Ruchome rysunki

Wiersz `@ruch <nazwa>` (sam, z pustymi wierszami wokół) wstawia w opowieść ruchomy rysunek z suwakiem, jak w GeoGebrze. Uczeń zaczyna od poruszania rysunkiem i obserwowania, a dopiero potem liczy; tekst przed rysunkiem zachęca do doświadczenia i stawia pytania, a zakończenie wraca do tego, co uczeń zobaczył. Rysunki są w `matura/ruch.js` (rejestr `QRuch.F`), a `buduj.py` sprawdza, czy podana nazwa istnieje. Pierwszy rysunek: `kwadrat-def` (PP-2026-06, zad. 32) – trójkąt w kwadracie i wykres, na którym zostają ślady prób ucznia.

Krańce zmienności (decyzja właściciela, 2026-12-10). Opowieść z ruchomym rysunkiem zachęca, by dosunąć suwak do obu końców, i mówi wprost, co się tam dzieje: figura się spłaszcza, znika albo ucieka poza rysunek, a badana wielkość rośnie bez ograniczeń, maleje do zera lub zbliża się do określonej liczby. Z tej obserwacji wynikają założenia i dziedzina (dlaczego koniec przedziału jest wyłączony, skąd warunek na parametr) oraz pewność, że ekstremum leży wewnątrz: funkcja określona i ciągła w całym przedziale, która przy obu jego krańcach rośnie nieograniczenie, ma gdzieś pomiędzy wartość najmniejszą. Gdy końce należą do dziedziny (przedział domknięty), opowieść przypomina, że wartości na końcach trzeba porównać z wartością w punkcie, w którym zeruje się pochodna. Gdzie to możliwe, wzór funkcji potwierdza obserwację: wskazujemy składnik, który decyduje o zachowaniu na danym krańcu.
