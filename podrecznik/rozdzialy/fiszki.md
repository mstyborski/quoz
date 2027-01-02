# 8. Q Fiszki

Nauka z fiszek z powtórkami rozłożonymi w czasie. Dostęp mają tylko osoby dopuszczone przez prowadzącego: z kodem zaproszenia grupy albo z numerem albumu z listy przedmiotu. Postęp zapisuje się na serwerze, więc działa na każdym urządzeniu.

## Konto i dostęp

Uczestnik zakłada konto w karcie „Pierwsze wejście”: pseudonim, PIN i kod zaproszenia grupy (link `fiszki/?k=KOD` i kod QR wpisują kod same). Gdy grupa ma **listę numerów albumu**, konto zakłada tylko osoba z listy, jej pseudonimem jest numer albumu, a kodu nie trzeba; osoba usunięta z listy traci dostęp. Numer może być na listach kilku grup: student zapisany na dwa przedmioty ma wtedy jedno konto i jeden PIN, widzi karty obu przedmiotów z osobnymi terminami kolokwiów, a w panelu jest liczony w obu grupach. Później wchodzi się w karcie „Mam konto”.

**Zapomniany PIN.** Serwer przechowuje tylko skrót PIN-u, więc nikt nie może go odczytać. W panelu → Dostęp → Uczestnicy przycisk „Nowy PIN” losuje sześć cyfr i pokazuje je raz. Stary PIN przestaje działać, a konto i postępy zostają. Przed podaniem nowego PIN-u upewnij się, że prośba pochodzi od właściciela konta, na przykład z jego poczty uczelnianej.

Grupa widzi tylko swoje talie. Talie nazwane „Przedmiot / część” (np. „Analiza rzeczywista i zespolona / KP5”) tworzą u uczestnika jeden **blok przedmiotu** z wyborem części. Wpis „Przedmiot / *” w grupie daje cały przedmiot, także części dodane później.

## Sesja nauki

**Powtórka na dziś**: karty, których termin minął, i nowe karty do limitu ze Sterowania („Nowe karty w jednej sesji”, domyślnie 20), w losowej kolejności. **Cała talia**: wszystkie karty, bez przesuwania terminów. **Przeplatane** (w bloku przedmiotu z co najmniej dwiema zaznaczonymi częściami): seria 20 kart, części na przemian, najpierw karty do powtórki. Przeplatanie uczy rozpoznawać, z której części materiału jest pytanie.

Przy karcie rachunkowej (z krokami, wariantami albo wierszem `@wynik: tak`) uczestnik może najpierw **wpisać wynik** (krótkie pole, zwykły tekst, np. 3/5; nieobowiązkowe), a przy pozostałych kartach odpowiada w myślach albo na kartce. Potem **ocenia pewność**: „Zgaduję”, „Chyba wiem”, „Wiem na pewno”. Następnie odsłania odpowiedź (wpisany wynik jest nad odpowiedzią z karty) i ocenia: „Nie wiem”, „Prawie”, „Wiem”. Treść wpisu zostaje w telefonie; serwer zapisuje tylko, że wynik był wpisany. Oba dodatki wyłącza się pod taliami. Ostatnią ocenę można cofnąć. Karta „Nie wiem” wraca jeszcze w tej samej sesji, ale do postępów liczy się tylko pierwsza ocena.

Koniec sesji pokazuje, kiedy wrócą karty, zestawia pewność z ocenami i wymienia karty, przy których pewność była większa niż wynik, z przyciskiem „Powtórz te karty teraz”.

## Plan powtórek

System Leitnera z pięcioma pudełkami. Odstępy pudełek 1–5 ustawia Sterowanie (domyślnie 1, 2, 4, 8 i 16 dni).

| Ocena | Pudełko | Następna powtórka |
| --- | --- | --- |
| Wiem | o jedno wyżej (najwyżej 5) | po odstępie nowego pudełka |
| Prawie | bez zmian | jutro |
| Nie wiem | 1 | po odstępie pudełka 1 |
| Zgaduję, a potem Wiem | jak „Prawie” | jutro |

W „Całej talii”, w „Powtórz te karty teraz” na koniec sesji, a także w kartach spoza powtórki w serii przeplatanej i w kartach pojęć pokazanych po błędzie plan zmienia tylko „Nie wiem”, żeby nauka tuż po powtórce nie zawyżała opanowania. Karta jest **opanowana** w pudełku 4 lub 5.

**Terminy kolokwiów** (panel → Dostęp): nazwa, dzień i zakres (talie albo cały przedmiot). Karta z zakresu, której powtórka wypadałaby po kolokwium, a nie była powtarzana w ostatnich dniach, wraca w jednym z trzech dni przed kolokwium; karty rozkładają się na te trzy dni. Zmienia się tylko termin pokazywany uczestnikowi, nie zapis w bazie. Uczestnik widzi termin przy talii, np. „Kolokwium 2 · 20.01, za 5 dni”.

## Karty rachunkowe

Kartę pisze się w arkuszu albo w panelu (zakładka Talie). W arkuszu karty przedmiotu (talie „Przedmiot / część”) leżą w osobnej zakładce „Karty – przedmiot”, a talie bez przedmiotu w zakładce „Karty”. Nazwę zakładki przedmiotu można zmienić. Karty nowego przedmiotu, dodane w panelu, trafiają do nowej zakładki. Karty wklejone do zakładki „Karty” przenosi do zakładek przedmiotów polecenie z menu „QUOZ: rozdziel karty na zakładki przedmiotów”. Trzy dodatkowe znaczniki służą kartom z rachunkami:

**Kroki rozwiązania**: wiersz `---` na tyle karty dzieli rozwiązanie na kroki (pierwszy fragment to odpowiedź). Po ocenie innej niż „Wiem” karta z co najmniej dwoma krokami wraca jako **przykład z luką**: najpierw z zasłoniętym ostatnim krokiem, potem z dwoma, potem w całości. Postęp w luce zapisuje się na urządzeniu, więc po zmianie telefonu karta wraca w całości.

**Warianty liczbowe**: wiersz `===` dzieli przód i tył na tyle samo wariantów. Sesja bierze inny wariant niż ostatnio, a postęp jest wspólny dla karty, więc uczestnik ćwiczy metodę i nie może po prostu zapamiętać wyniku.

**Pole na wynik**: karty z krokami albo wariantami mają je zawsze; inną kartę oznacza wiersz `@wynik: tak`.

**Wyniki kroków**: wiersz `@liczby: 4; -1/4; 3π/2` na tyle karty (w każdym wariancie osobno) daje pola na wyniki kroków (a), (b), …; inne etykiety podaje wiersz `@pola: …; …`. Odpowiedź odsłania się dopiero po wypełnieniu wszystkich pól. Potem aplikacja porównuje wpisy z liczbami z karty (tolerancja 0,01 albo `@tol: …`) i pokazuje przy każdym ✓ albo ✗. Wpisy zostają w telefonie.

**Karty pojęć**: wiersz `@pojecia: id, id` wskazuje karty z pojęciami, na których karta się opiera. Po błędzie pojawiają się one zaraz po karcie, także z innych talii.

Wzory w LaTeX-u działają na obu stronach karty i w podpowiedzi.

**Wygląd karty.** Tekst karty i podpowiedzi jest złożony krojem CMU Serif, czyli tym samym rysunkiem Computer Modern co wzory, więc tekst i wzory tworzą jedną całość jak w wykładzie z LaTeX-a. Tekst dłuższy niż jeden wiersz jest justowany, a przeglądarka przenosi wyrazy według polskich reguł (jeśli zna je dany telefon). Krótki wzór w tekście nie łamie się nigdy, a dłuższy tylko po znaku relacji ($=$, $<$, $\le$, $\in$), nigdy po plusie czy minusie. Przecinek albo kropka po wzorze i nawias przed nim nie odrywają się od wzoru, a jednoliterowe spójniki i przyimki („i”, „w”, „z”, „o”) nie zostają na końcu wiersza. Wzór wyświetlany (`$$…$$`) stoi na środku, a gdy jest szerszy niż karta, zmniejsza się do jej szerokości. Osoba, która w profilu wybrała krój ułatwiający czytanie, widzi tekst w tym kroju.

## Nowy wygląd (na próbę)

Pod adresem `nowy/fiszki/` działa nowa wersja strony uczestnika: te same konta, karty, postępy i plan powtórek. Można używać obu stron na zmianę. Do nowej wersji prowadzi kafelek Fiszki na nowej stronie startowej (`nowy/`), a znak QUOZ u góry wraca na tę stronę. Panel zostaje pod dawnym adresem; na nowej stronie otwiera się go z zakładek Treści i Wyniki.

**Podgląd prowadzącego.** Na urządzeniu w trybie prowadzącego nowe Fiszki proszą tylko o PIN panelu, bez pseudonimu. Prowadzący widzi wszystkie włączone karty i może wypróbować naukę. Odpowiedzi nie są zapisywane, więc podgląd nie zmienia postępów ani statystyk, a po odświeżeniu strony zaczyna się od nowa. Uczestnicy tego wejścia nie widzą.

**Mozaika.** Każda karta przedmiotu to jeden kafelek. Barwa kafelka staje się wyraźniejsza z każdym pudełkiem, a pełna jest w pudełkach 4 i 5. Kropka oznacza powtórkę na dziś. Dotknięcie kafelka otwiera jego kartę. Kafelki, których jest więcej niż kart, świecą zawsze i dopełniają wzór. Uczestnik widzi tylko własną mozaikę, rankingu nie ma.

**Budynek QUOZ.** Pod częściami przedmiotu jest przycisk „Pokój w budynku QUOZ”. Obraz się oddala, a mozaika okazuje się oknem budynku, w którym każde inne okno prowadzi do innego modułu. To samo robi znak QUOZ u góry ekranu. Cen ani odnośników do paneli tam nie ma. Na urządzeniu prowadzącego znak QUOZ prowadzi na stronę startową.

**Linia pudełek.** Uczestnik widzi, gdzie w planie leżą jego karty: pod mozaiką i w Postępach liczbę kart w każdym pudełku, po ocenie ruch ostatniej karty (np. „Z pudełka 2 do 3”), po serii liczbę kart, które weszły do planu, przesunęły się dalej, zostały albo wróciły do pierwszego pudełka. Przed odpowiedzią numeru pudełka nie widać, bo podpowiadałby, czy karta jest łatwa. Linię przy kartach uczestnik może wyłączyć w Postępach. Przy terminie kolokwium stoi liczba kart z zakresu, które są już w planie.

**Jak działa plan.** Strona ze schematem planu powtórek, otwierana odnośnikiem „Jak to działa”. Uczestnik może na niej wypróbować, jak ocena przesuwa kartę. Dzień i zakres kolokwium wpisuje prowadzący (panel → Dostęp → Terminy kolokwiów), uczestnik niczego nie ustawia.

**Wygląd.** Okrągły przycisk w prawym górnym rogu otwiera wybór: Smart (domyślna), Smart jasna, Galeria, Galeria jasna i Morska. Wybór zostaje na urządzeniu. W skórce Smart kafelek w pełnej barwie (pudełko 4–5) ma w środku mniejszą figurę.

**Wybór części.** Wybrane części mają grubą ramkę i znak ✓, pozostałe są przygaszone. Pasek nad częściami wymienia wybrane. Przycisk „Wszystkie” zaznacza każdą część, a „Wyczyść” usuwa zaznaczenia; bez zaznaczeń nauka obejmuje cały przedmiot.

**Czwórki.** Szesnaście kafelków trzeba podzielić na cztery grupy po cztery, na przykład według wartości całki albo promienia zbieżności. Liczba prób jest dowolna, a po znalezieniu grupy pojawia się krótkie wyjaśnienie. Zagadki nie zmieniają planu powtórek i nie trafiają do panelu. Jest ich sześć: po trzy do AM3 i do ARiZ; widzi je osoba, która ma dostęp do kart przedmiotu.

## Panel

`fiszki/#admin` (PIN) ma zakładki:

**Postępy**: osoby (widziane i opanowane karty, do powtórki, trafne odpowiedzi, „Na pewno” potwierdzone, ostatnia nauka, pudełka), **Najtrudniejsze karty** i **Pewność a wynik** w talii. **Aktywność**: wejścia każdej osoby (dziś, 7 i 30 dni, od początku), dni z wejściem, ostatnie wejście, wykres 30 dni, filtr grupy, numery z listy bez konta, sposób nauki i CSV. **Talie**: dodawanie, edycja, włączanie i usuwanie kart, zmiana nazwy talii. **Import z quizu**: pytania z kategorii quizu jako karty (pytanie na przód, poprawna odpowiedź i wyjaśnienie na tył; powtórzenia są pomijane). **Dostęp**: grupy z kodami, linkami i kodami QR zaproszeń, talie grupy, listy numerów albumu, terminy kolokwiów, uczestnicy (wyłączenie, nowy PIN, usunięcie). Nowy kod unieważnia stary bez wylogowania zarejestrowanych. Usunięcie grupy przenosi uczestników do wskazanej grupy albo zostawia ich bez grupy z zablokowanym dostępem; konta i postępy zostają.

## Metryki

| Metryka | Definicja |
| --- | --- |
| opanowane | karty w pudełku 4–5 |
| trafne odpowiedzi | (odpowiedzi − „Nie wiem”) / odpowiedzi, w procentach |
| błędy karty | odsetek odpowiedzi „Nie wiem” na kartę |
| w pudełku 1 | ile osób ma kartę w pudełku 1 / ile osób ją widziało |
| średnie pudełko | średnia z pudełek osób, które widziały kartę |
| pewność a wynik | tabela: deklaracja pewności × ocena; u uczestnika z ostatnich 30 dni, w panelu od początku dziennika (15.12.2026); „Wiem na pewno” potwierdzone = ocena „Wiem” |
| karty z pewnością bez pokrycia | „Wiem na pewno”, a potem „Prawie” lub „Nie wiem” |
| wejście | logowanie po co najmniej 30 minutach bez aktywności |
| z zapisaną odpowiedzią | liczba odpowiedzi z wpisem w aplikacji i odsetek ocen „Wiem” wśród nich, obok tego samego dla odpowiedzi bez wpisu (Aktywność, CSV); wpisu na kartce aplikacja nie widzi |

Najtrudniejsze karty są uporządkowane według odsetka błędów, a przy remisie według liczby osób w pudełku 1. Dziennik odpowiedzi zapisuje pierwszą ocenę karty w sesji z pewnością, trybem nauki (powtórka, cała talia, przeplatane, ponowna powtórka, karta pojęcia), znacznikiem wpisu, luką i wariantem.

## Dane

Pseudonim albo numer albumu, skrót PIN-u, postępy, dziennik odpowiedzi i wejść. Usunięcie uczestnika w panelu kasuje konto razem z postępami, dziennikiem i wejściami; osoba może potem założyć konto od nowa. Konta studentów ARiZ i AM3 z semestru zimowego 2026/27 trzeba usunąć najpóźniej 30 września 2027 roku; tę datę student widzi przy zakładaniu konta. Arkusz Q Fiszek pobiera raport co 5 minut (karty Uczestnicy, Postępy i zakładki kart), a karty Sterowanie i wszystkie zakładki kart publikuje co minutę.
