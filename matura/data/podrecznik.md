# Q Matura – podręcznik metodologiczny

*Dla prowadzących. Wersja 1.1, grudzień 2026. © 2026 QUOZ · MSt*

## 0. Jak korzystać z podręcznika

Podręcznik wyjaśnia, jak działa Q Matura: jakie dane zbiera, co z nich wylicza i jak wykorzystać wyniki na zajęciach. Rozdziały 1–3 opisują ideę i sygnały widoczne w panelu. Rozdziały 4–7 opisują rachunki: pewność ucznia, prognozę wyniku, dobór zadań i powtórki. Rozdziały 8–10 dotyczą pracy z uczniem, a rozdział 11 – dalszych badań nad metodą.

Fragmenty w ramce „👁 Ten fragment uczeń widzi w zakładce »Jak to działa«” uczeń czyta także w swojej aplikacji. Są napisane prościej i zwracają się wprost do ucznia. Uczeń ma prawo wiedzieć, jakie dane zbiera aplikacja i po co zadaje mu dodatkowe pytania. Ta wiedza pomaga mu też świadomie kierować własną nauką.

### 0.1. Oznaczenia przy zadaniu

Nagłówek zadania w aplikacji, w bazie zadań i w zakładce „Korekta opowieści” wygląda na przykład tak: „Zad. 13.1 ◇ · otwarte · 2 pkt · IX.1, IX.2”. Kolejne elementy znaczą:

- **Numer zadania** pochodzi z arkusza CKE. Numer z kropką, np. 13.1 i 13.2, oznacza części jednego zadania ze wspólnym wstępem. Każdą część oceniamy osobno.
- **Arkusz** ma identyfikator `PP-RRRR-MM` (poziom podstawowy) albo `PR-RRRR-MM` (poziom rozszerzony) z rokiem i miesiącem sesji. Uczeń widzi go słownie, np. „czerwiec 2026”. Litera po miesiącu oznacza: `S` – arkusz w formule z 2015 r., `X` – dawny arkusz II (przed 2005 r.), `P` w miejscu miesiąca – arkusz przykładowy.
- **◇** oznacza zadanie bliźniacze. Napisaliśmy je w Q Maturze na wzór zadania CKE o tym samym numerze: ma ten sam typ, punktację i wymagania, ale inne dane. Bliźniak służy do powtórki po błędzie i przejmuje łatwość po oryginale.
- **Typ zadania**: „zamknięte” (wybór jednej odpowiedzi), „prawda/fałsz”, „krótka odpowiedź” (wynik wpisywany w polu), „do uzupełnienia” (kilka luk) i „otwarte” (rozwiązanie na kartce, samoocena według schematu punktowania CKE).
- **Punkty** („2 pkt”, u ucznia „0–2 pkt”) to największa liczba punktów według zasad oceniania CKE.
- **Kody wymagań**, np. IX.1 albo X.R2, to wymagania szczegółowe podstawy programowej z 2024 r. Cyfra rzymska oznacza dział, liczba – numer wymagania w dziale, a litera R – wymaganie tylko z poziomu rozszerzonego. Działy: I – liczby rzeczywiste, II – wyrażenia algebraiczne, III – równania i nierówności, IV – układy równań, V – funkcje, VI – ciągi, VII – trygonometria, VIII – planimetria, IX – geometria analityczna, X – stereometria, XI – kombinatoryka, XII – rachunek prawdopodobieństwa i statystyka, XIII – optymalizacja i rachunek różniczkowy. Pełną treść wymagania pokazuje dymek nad kodem. Na telefonie uczeń dotyka kodu, a treść pojawia się pod nagłówkiem.
- **Łatwość** („Rozwiązało 41% maturzystów w 2026 r.”) to odsetek punktów zdobytych przez zdających według sprawozdania CKE (rozdz. 5.2). Pokazujemy ją tylko przy zadaniach z sesji majowych.
- W zakładce „Korekta opowieści” dochodzą znaczniki korekty: „✓ sprawdzona” z datą oraz „zmieniona po sprawdzeniu”, gdy treść opowieści zmieniła się po korekcie.

:::uczen oznaczenia
### Co oznaczają symbole przy zadaniu

Nad każdym zadaniem widzisz krótki opis, na przykład „Zadanie 13.1 · czerwiec 2026 ◇ (0–2 pkt) IX.1 IX.2”.

- **13.1** to numer zadania w arkuszu maturalnym. Numer z kropką oznacza część większego zadania, które ma wspólny wstęp.
- **Czerwiec 2026** to sesja, z której pochodzi arkusz. Dopisek „f. 2015” oznacza starszą formułę matury, a „arkusz II” – maturę sprzed 2005 roku.
- **◇** oznacza zadanie bliźniacze. Napisaliśmy je na wzór zadania z matury: sprawdza to samo, ale ma inne liczby. Takie zadania wracają w powtórkach i pokazują, czy metoda już się utrwaliła.
- **(0–2 pkt)** to liczba punktów, które można zdobyć za zadanie na maturze.
- **IX.1, X.R2** to wymagania z podstawy programowej, czyli to, co zadanie sprawdza. Cyfra rzymska oznacza dział (na przykład IX to geometria analityczna, a X – stereometria), liczba – konkretną umiejętność w tym dziale, a litera R – umiejętność wymaganą tylko na poziomie rozszerzonym. Dotknij kodu, a pod nagłówkiem pojawi się jego pełna treść.
- **„Rozwiązało 41% maturzystów”** mówi, jak poradzili sobie z tym zadaniem zdający na prawdziwej maturze. Niski odsetek oznacza zadanie trudne. Każdy zdobyty w nim punkt jest szczególnie cenny.
:::

### 0.2. Podstawy: oznaczenia i pojęcia

Zakładka „Wzory” ma dwie karty: „Wzory CKE” (wyszukiwarka w broszurze, którą uczeń dostaje na maturze) i „Podstawy”. Podstawy zbierają oznaczenia i definicje, których broszura nie objaśnia, a na których opierają się zadania. Są tam zbiory liczbowe $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$, przedziały (z oboma zapisami końca domkniętego: $\langle a,b\rangle$ i $[a,b]$), działania na zbiorach, wartość bezwzględna, definicje potęgi, pierwiastka i logarytmu, silnia i symbol Newtona, oznaczenia geometryczne, litery greckie i symbole logiczne. Na końcu są dwie ciekawostki: o tym, że zbiory $\mathbb{N}$, $\mathbb{Z}$ i $\mathbb{Q}$ są równoliczne, i o tym, że $0{,}(9)=1$. Treść leży w pliku `data/podstawy.json`.

Wzór w treści zadania, który zawiera objaśniony symbol, ma kropkowane podkreślenie. Po dotknięciu pod akapitem pojawia się krótkie objaśnienie i odnośnik „Więcej w Podstawach”, który otwiera właściwą kartę. Dymki obejmują tylko treść i wstęp zadania, a nie odpowiedzi ani podpowiedzi. Te same karty są dostępne w oknie „📘 Wzory” przy zadaniu.

## 1. Idea

Zbiór zadań z kluczem mówi, czy uczeń rozwiązał zadanie. Nie mówi, dlaczego mu się nie udało ani co z tym zrobić. Q Matura traktuje każde rozwiązanie jak małe badanie: zapisuje nie tylko wynik, ale i okoliczności. Metodę nazywamy **diagnozą zadanie po zadaniu**. Łączy ona analitykę uczenia się (ang. *learning analytics*), ocenianie kształtujące i pomiar psychometryczny. Ma cztery części:

1. **Sygnały z każdego zadania.** Czas, podpowiedzi, rodzaj błędu i samoocena pokazują, przy którym wymaganiu podstawy programowej uczeń traci punkty i z jakiego powodu (rozdz. 2–3).
2. **Pytanie o pewność.** Uczeń mówi, jak bardzo jest pewny odpowiedzi, *zanim* ją sprawdzi. Widzimy więc także, co wie o własnej wiedzy (rozdz. 4).
3. **Pomiar.** Model Rascha [czyt. rasz] szacuje umiejętność ucznia, a trudności zadań bierze z danych CKE. Prognoza wyniku zawsze ma podany zakres niepewności (rozdz. 5).
4. **Dobór zadań i powtórki.** Aplikacja daje zadania ani za łatwe, ani za trudne, a zadania z błędem wracają w coraz dłuższych odstępach (rozdz. 6–7).

Dzięki temu prowadzący przychodzi na spotkanie z konkretnym przypuszczeniem i sprawdza je w rozmowie. Przykład: w trzech zadaniach z ciągów uczeń deklarował „na pewno” i za każdym razem tracił punkty, a w zadaniach zamkniętych wybierał odpowiedź, którą daje wzór na wyraz ogólny zamiast wzoru na sumę. Na spotkaniu wystarczy wtedy zapytać, skąd ta pewność, i zestawić oba wzory.

:::uczen idea
### Czym Q Matura różni się od zbioru zadań

Zbiór zadań pokazuje, ile punktów zdobyłeś. Q Matura zapisuje przy każdym zadaniu także czas rozwiązywania, użyte podpowiedzi, rodzaj błędu i to, jak pewnie oceniałeś swoją odpowiedź. Na tej podstawie aplikacja:

- dobiera kolejne zadania do Twojego poziomu;
- przywraca umiejętności, przy których pojawił się błąd, po 2, 5 i 12 dniach, a umiejętności opanowane co jakiś czas aż do matury;
- pokazuje prognozę wyniku razem z zakresem, w którym prawdopodobnie się mieści;
- przygotowuje prowadzącemu listę tematów na najbliższą lekcję.

Te metody pochodzą z badań nad uczeniem się oraz z psychometrii, czyli nauki o mierzeniu wiedzy i umiejętności. Od Ciebie wymagają tylko dwóch kliknięć przy zadaniu: oceny pewności i krótkiej samooceny.
:::

### 1.1. Rozwiązanie na kartce

Q Matura zachęca ucznia, by każde zadanie, także zamknięte, rozwiązywał na kartce: w całości, starannie i krok po kroku, tak jak w arkuszu egzaminacyjnym. Powód jest prosty. Egzaminator ocenia wyłącznie to, co zdający zapisał. Wiedza, intuicja i poczucie, że wie się, jak zadanie rozwiązać, przynoszą punkty dopiero wtedy, gdy przyjmą postać czytelnego rozwiązania.

Dobrze to widać na przykładzie nauki języka obcego. Kto tylko czyta i słucha, rozumie coraz więcej, ale nie zaczyna przez to płynnie mówić ani pisać. Umiejętność wypowiedzi rozwija się dopiero wtedy, gdy uczący się sam buduje zdania i zauważa przy tym, czego mu brakuje (hipoteza wypowiedzi, Swain [czyt. słejn], 1985). W matematyce lektura opowieści i śledzenie cudzego rozwiązania odpowiadają czytaniu i słuchaniu, a samodzielny zapis na kartce to mówienie i pisanie. Rozwiązanie „w głowie” łatwo bierze się za umiejętność: gotowy tok rozumowania wydaje się oczywisty, więc uczeń przecenia to, co sam potrafi (Koriat i Bjork, 2005). Zapis ujawnia luki, których w myślach nie widać: brak założenia, pominięty przypadek, błąd rachunkowy, przejście bez uzasadnienia.

W aplikacji służą temu cztery elementy. Na Starcie uczeń raz widzi kartę „Rozwiązuj na kartce” z odnośnikiem do opisu w zakładce „Jak to działa”. Seria, w której jest zadanie otwarte, zaczyna się od prośby o kartkę. Przy zadaniu otwartym aplikacja prosi o pełny zapis, a przy samoocenie według schematu CKE przypomina, że liczy się tylko to, co jest zapisane. Tryb „bez kartki” zostaje na chwile, gdy uczeń ma w ręku tylko telefon, ale nie zastępuje pracy z kartką. Na spotkaniu prowadzący może poprosić o pokazanie kartki. To dobry materiał do rozmowy o zapisie: o kolejności kroków, uzasadnieniach i odpowiedzi sformułowanej zdaniem.

:::uczen kartka
### Dlaczego warto pisać rozwiązania na kartce

Na maturze egzaminator ocenia tylko to, co zapiszesz w arkuszu. Nie widzi, co wiesz, co rozumiesz ani co masz w głowie. Dlatego rozwiązuj zadania na kartce, w całości i starannie, tak jak na egzaminie.

Pomyśl o nauce języka obcego. Kto tylko czyta i słucha, rozumie coraz więcej, ale nie zaczyna przez to swobodnie mówić. Mówienia uczy dopiero mówienie: budując własne zdania, zauważamy, których słów i konstrukcji nam brakuje. Z matematyką jest podobnie. Czytanie rozwiązań i śledzenie cudzego toku myślenia to czytanie i słuchanie. Samodzielny zapis na kartce to mówienie.

Rozwiązanie „w głowie” często tylko wydaje się gotowe. Gdy zaczynasz je pisać, wychodzą na jaw brakujące kroki, pominięte przypadki i drobne błędy rachunkowe. Lepiej znaleźć je teraz niż w maju.

Kilka zasad dobrego zapisu:

- założenia i dziedzinę zapisz na początku;
- każde przekształcenie umieść w osobnym wierszu, a przy ważniejszym kroku dodaj kilka słów o tym, skąd się wziął;
- narysuj rysunek, gdy pomaga zobaczyć zadanie;
- zakończ odpowiedzią sformułowaną pełnym zdaniem.

Licz na kartce także w zadaniach zamkniętych. Rozwiązanie zadania otwartego oceniasz według schematu CKE tylko na podstawie tego, co masz zapisane.
:::

## 2. Analityka uczenia się: źródła danych

Panel prowadzącego opiera się na trzech zasadach.

- **Sygnał jest przypuszczeniem, nie wyrokiem.** Panel podpowiada, co sprawdzić w rozmowie. Rozstrzyga dopiero rozmowa z uczniem.
- **Pomoc dobiera się do rodzaju trudności.** Ten sam błąd w zadaniu z ciągów może mieć różne przyczyny: uczeń nie rozumie pojęcia, nie wie, jak zacząć, albo nie ufa swojemu wynikowi. Każdy z tych przypadków wymaga innej pomocy.
- **Uczeń nie przesyła rozwiązań z kartki.** Zamiast tego wskazuje, czego potrzebuje: wyjaśnienia pojęcia, pomocy przy starcie, pomocy w szczególe, potwierdzenia albo innej metody. Rozmowa zostaje na to, czego aplikacja nie rozstrzygnie.

Przy każdym zadaniu aplikacja zapisuje sześć informacji. Od ucznia wymaga to tylko dwóch kliknięć: deklaracji pewności i samooceny.

| Sygnał | Jak powstaje | Co mówi |
| --- | --- | --- |
| Wynik | automatyczne sprawdzenie albo samoocena według schematu CKE | czy uczeń umie |
| Pewność | „zgaduję” / „raczej tak” / „na pewno” *przed* sprawdzeniem | co uczeń wie o swojej wiedzy (rozdz. 4) |
| Czas | od wyświetlenia zadania do odpowiedzi, w sekundach | jak płynnie umie |
| Podpowiedzi | szczebel drabinki: 1 – kierunek (pojęcie), 2 – pierwszy krok | czego zabrakło do startu |
| Samoocena | „rozumiem” / „mam wątpliwość” / „chcę omówić” + powód + notatka | czego uczeń potrzebuje od prowadzącego |
| Pominięcia | przycisk „Pomiń”, przerwanie sesji przed końcem | czego uczeń unika |

Z historii prób aplikacja wylicza jeszcze trzy rzeczy. Pierwsza to typ błędu: każda błędna odpowiedź w zadaniu zamkniętym ma przypisaną diagnozę, np. „przy mnożeniu nierówności przez liczbę ujemną nie zmieniono zwrotu”. Druga to zmiany wyniku w kolejnych podejściach do zadania. Trzecia to miary z modelu pomiaru (rozdz. 5).

:::uczen sygnaly
### Co aplikacja zapisuje i po co

Przy każdym zadaniu aplikacja zapisuje wynik, czas, użyte podpowiedzi, Twoją pewność przed sprawdzeniem i samoocenę po rozwiązaniu. Zapisuje też odpowiedź, którą wybierasz w zadaniu zamkniętym, wejścia do aplikacji, przebieg serii zadań, czas czytania rozwiązania i to, czy podczas zadania otwierasz wzory. Dzięki temu autor Q Matury widzi, które zadania sprawiają uczniom najwięcej trudności i co warto poprawić. W tych zestawieniach nie ma imion ani kodów.

Informacje o zadaniach pozwalają zauważyć na przykład takie sytuacje:

- **szybko i błędnie** – często pośpiech albo nieuważne czytanie treści;
- **poprawnie, ale bardzo wolno** – umiesz, ale jeszcze nie płynnie, a czas na maturze jest ograniczony;
- **wystarczyła pierwsza podpowiedź** – wiedza jest, ale nie od razu rozpoznajesz, czego dotyczy zadanie;
- **ten sam błąd kilka razy** – prawdopodobnie utrwalone błędne przekonanie, które warto omówić na lekcji.

Gdy sięgasz po podpowiedź, widać, czego zabrakło, i łatwiej dobrać pomoc. Gdy długo siedzisz nad zadaniem bez podpowiedzi albo je pomijasz, przyczynę kłopotu trudniej ustalić.
:::

## 3. Katalog sygnałów

Panel rozpoznaje szesnaście sygnałów w pięciu rodzinach: zgodność samooceny z wynikiem, deklarowana pewność, tempo, drabinka podpowiedzi i historia prób. Progi są robocze i trzeba je sprawdzić na pierwszych uczniach (rozdz. 11).

Pierwsza rodzina zestawia samoocenę po rozwiązaniu z wynikiem:

|  | Pełne punkty | Utrata punktów |
| --- | --- | --- |
| „Rozumiem” albo brak zgłoszenia | wiedza | **luka nieuświadomiona** |
| „Mam wątpliwość” / „Chcę omówić” | **niedoszacowanie siebie** | **luka uświadomiona** |

| Sygnał | Kiedy się zapala | Co może znaczyć | Co zrobić |
| --- | --- | --- | --- |
| Luka nieuświadomiona | utrata punktów bez zgłoszenia | uczeń nie wie, czego nie wie; najważniejsze do wychwycenia przed egzaminem | uczeń rozwiązuje zadanie na głos, prowadzący nie komentuje; potem zadanie bliźniacze |
| Pewny, a błędnie | deklaracja „na pewno”, utrata punktów | najwyraźniejsza postać luki nieuświadomionej: uczeń jest przekonany do błędnej odpowiedzi | konflikt poznawczy; pytanie „co dawało pewność?”; rutyna sprawdzania |
| Zgadywał, a trafił | deklaracja „zgaduję”, pełne punkty (co najmniej 2 razy) | wiedza niepewna albo szczęście; prognoza może ją zawyżać | prośba o uzasadnienie; jeśli jest poprawne – kryterium pewności |
| Niedoszacowanie siebie | pełne punkty, zgłoszona wątpliwość | uczeń umie, ale sobie nie ufa; na egzaminie może porzucać dobre rozwiązania i tracić czas | nie tłumaczyć od nowa; poprosić o uzasadnienie kroków |
| Luka uświadomiona | utrata punktów, zgłoszony problem | dobry punkt wyjścia: uczeń wie, czego nie rozumie, i chce to zmienić | zacząć od powodu wskazanego przez ucznia |
| Deklarowana pomyłka | utrata punktów, „rozumiem, ale pomyliłem się” | raz – przypadek; wiele razy – wzorzec | reagować dopiero wtedy, gdy ten sam rodzaj pomyłki się powtórzy |
| Szybko i błędnie | czas poniżej 25% normy, utrata punktów | zgadywanie, pobieżne czytanie, mylny schemat | przed odpowiedzią jedno zdanie: „o co pytają?” |
| Poprawnie, ale bardzo wolno | czas powyżej 200% normy, pełne punkty | wiedza jeszcze nie jest płynna | 2–3 krótkie powtórki dziennie przez tydzień |
| Długo i błędnie | czas powyżej 200% normy, utrata punktów | brak jednego ogniwa: pojęcia albo pierwszego kroku | pokazać, że po podpowiedź warto sięgać wcześniej |
| Wystarczył kierunek | pełne punkty po podpowiedzi 1 | wiedza nie uruchamia się na widok treści | klasyfikacja: „z jakiego działu, jaką metodą?” bez rozwiązywania |
| Potrzebny pierwszy krok | pełne punkty po podpowiedzi 2 | uczeń wie, o co chodzi, ale nie umie zacząć | repertuar pierwszych ruchów (rozdz. 9) |
| Podpowiedzi nie pomogły | utrata punktów mimo podpowiedzi | luka w pojęciu albo w umiejętności, na której zadanie się opiera | cofnąć się do fundamentów; zadanie o poziom prostsze |
| Ten sam błąd się powtarza | ta sama diagnoza co najmniej 2 razy | utrwalone błędne przekonanie | konflikt poznawczy |
| Umiał, zapomniał | wcześniej pełne punkty, teraz utrata | wiedza nauczona „na raz” | powtórki rozłożone w czasie (rozdz. 7) |
| Rozpoznaje, ale nie konstruuje | w jednym wymaganiu zadania zamknięte dobrze, otwarte źle | uczeń rozpoznaje poprawną odpowiedź, ale nie umie sam zbudować rozumowania | pisemne uzasadnienie zadania zamkniętego |
| Unikanie | co najmniej 2 pominięcia albo 2 przerwane sesje | zwykle lęk albo przeciążenie, rzadziej brak chęci | mniejsza porcja, start od zadania wykonalnego, życzliwa rozmowa |

Normy czasu: zadanie zamknięte 120 s, krótka odpowiedź 150 s, uzupełnianie 60 s i 90 s za każdy punkt, zadanie otwarte 240 s za każdy punkt. Na przykład dla zadania otwartego za 3 punkty norma wynosi 720 s, czyli 12 minut. Czas mierzymy do chwili udzielenia odpowiedzi, bez czasu deklaracji pewności.

## 4. Kalibracja pewności

### 4.1. Podstawy

Kalibracja to zgodność poczucia pewności z rzeczywistą trafnością. Ktoś dobrze skalibrowany, gdy mówi „jestem pewny na 90%”, ma rację mniej więcej w 9 przypadkach na 10. Badania nad kalibracją (Lichtenstein [czyt. lihtensztajn], Fischhoff [czyt. fiszhof] i in., 1982) pokazują typowy wzór: przy zadaniach trudnych ludzie są zbyt pewni siebie, a przy łatwych – za mało. Miarę trafności prognoz podawanych jako prawdopodobieństwo zaproponował meteorolog Brier [czyt. brajer] w 1950 r. Szerszym tłem jest metapoznanie w ujęciu Flavella [czyt. flawela]: wiedza o własnej wiedzy i umiejętność kierowania własnym myśleniem.

Na maturze ma to bezpośrednie skutki. Uczeń zbyt pewny siebie nie sprawdza odpowiedzi, które powinien sprawdzić. Uczeń zbyt niepewny porzuca dobrze rozpoczęte rozwiązania albo traci czas na ponowne sprawdzanie zadań, które już rozwiązał.

### 4.2. Pomiar

Przed sprawdzeniem odpowiedzi uczeń wybiera jedną z trzech deklaracji. Każdej przypisaliśmy prawdopodobieństwo subiektywne $\hat p$:

| Deklaracja | $\hat p$ | Uzasadnienie |
| --- | --- | --- |
| Zgaduję | 0,25 | szansa trafienia na chybił trafił w zadaniu z czterema odpowiedziami |
| Raczej tak | 0,60 | przewaga przekonania, ale z wyraźną wątpliwością |
| Na pewno | 0,90 | wysoka pewność z marginesem na pomyłkę |

Wynik próby $y$ to odsetek zdobytych punktów, liczba od 0 do 1. Na przykład 1 punkt z 2 możliwych daje $y=0{,}5$. Aplikacja liczy trzy miary.

**Krzywa kalibracji.** Dla każdej deklaracji osobno liczymy średni wynik $\bar y$. Przykład: jeśli przy „na pewno” uczeń zdobywa średnio 65% punktów, choć powinien około 90%, jest zbyt pewny siebie. Uczeń widzi tę krzywą na Mapie, a prowadzący w raporcie.

**Miara Briera** to średni kwadrat różnicy między deklaracją a wynikiem:
$$B=\frac1n\sum_{i=1}^{n}\left(\hat p_i-y_i\right)^2 .$$
Im mniejsza, tym lepiej, a $B=0$ oznacza deklaracje idealnie zgodne z wynikami. Przykład: uczeń zawsze mówi „na pewno” ($\hat p=0{,}9$) i ma rację w 8 zadaniach na 10. Osiem składników sumy wynosi $(0{,}9-1)^2=0{,}01$, a dwa $(0{,}9-0)^2=0{,}81$, więc $B=(8\cdot 0{,}01+2\cdot 0{,}81)/10=0{,}17$.

Punktem odniesienia jest $B=0{,}25$. Tyle uzyskuje uczeń, który przed każdym zadaniem mówi „pół na pół” ($\hat p=0{,}5$), jeśli wynik zadania wynosi 0 albo 1: każdy składnik sumy jest wtedy równy $(0{,}5-0)^2=(0{,}5-1)^2=0{,}25$. Takiej deklaracji w aplikacji nie ma, ale dobrze pokazuje ona, ile wynosi miara, gdy deklaracje nic nie mówią o zadaniu. Wynik poniżej 0,25 znaczy, że deklaracje ucznia trafiają lepiej niż stałe „pół na pół”, a wynik powyżej – że gorzej.

Próg 0,25 jest dokładny tylko przy wynikach 0 albo 1. Przy punktach częściowych to samo „pół na pół” daje mniej, bo $(0{,}5-y_i)^2\le 0{,}25$, a gdy uczeń zdobywa zawsze połowę punktów ($y_i=0{,}5$), daje nawet $B=0$. Im więcej zadań otwartych z częściowymi punktami, tym niżej leży więc rzeczywisty punkt odniesienia.

Miara Briera zależy zarówno od trafności odpowiedzi, jak i od kalibracji. Dlatego porównujemy ją u tego samego ucznia w kolejnych tygodniach, a nie między uczniami na różnym poziomie.

**Indeks pewności** to różnica średniej deklaracji i średniego wyniku:
$$O=\bar{\hat p}-\bar y .$$
$O>0$ oznacza nadmierną pewność, a $O<0$ – niedoszacowanie siebie. Przykład: średnia deklaracja 0,75 i średni wynik 0,60 dają $O=0{,}15$. Panel pokazuje to jako +15 punktów procentowych.

Uczeń dostaje komunikat o swojej kalibracji dopiero po czterech deklaracjach tego samego rodzaju: gdy przy „na pewno” zdobywa mniej niż 75% punktów albo gdy przy „zgaduję” zdobywa więcej niż 55%.

### 4.3. Ograniczenia i interpretacja

- Trzy poziomy pewności to kompromis. Skala ciągła dałaby dokładniejszy pomiar, ale wydłużyłaby pracę i zwiększyła przypadkowość deklaracji. Trzy poziomy kosztują jedno kliknięcie.
- Wartości $\hat p$ są umowne. W zadaniach otwartych „zgaduję” znaczy raczej „nie wiem, czy dobrze” niż dosłowne zgadywanie.
- Uczeń może wybierać deklarację z przyzwyczajenia, np. zawsze „raczej tak”. Taki brak zróżnicowania sam jest powodem do rozmowy.
- Efekt Dunninga–Krugera [czyt. daninga–krugera], często przywoływany w tym kontekście, ma w literaturze także wyjaśnienia czysto statystyczne (regresja do średniej). Dlatego w rozmowie z uczniem mówimy o konkretnych odpowiedziach i unikamy etykiet.

:::uczen kalibracja
### Dlaczego pytamy o pewność przed sprawdzeniem

Zanim zobaczysz, czy odpowiedź jest dobra, zaznaczasz: **zgaduję**, **raczej tak** albo **na pewno**. Porównanie tych deklaracji z wynikami pokazuje Twoją **kalibrację**, czyli to, na ile Twoje poczucie pewności zgadza się z rzeczywistością.

Na Mapie widać, ile punktów zdobywasz przy każdej deklaracji. Przy dobrej kalibracji jest to około 25% przy „zgaduję”, 60% przy „raczej tak” i 90% przy „na pewno”.

Co z tego wynika na maturze?

- Jeśli Twoje „na pewno” często okazuje się błędem, przy takich odpowiedziach zrób szybkie sprawdzenie: podstaw wynik, oszacuj go albo sprawdź przypadek szczególny.
- Jeśli przy „zgaduję” często masz rację, umiesz więcej, niż sądzisz. Doprowadzaj wtedy rozwiązanie do końca, zamiast je porzucać.

Wiedzę o własnej wiedzy psychologowie nazywają **metapoznaniem**. Można ją ćwiczyć, a Ty robisz to przy każdym zadaniu. Pytanie o pewność da się wyłączyć w Ustawieniach, ale wtedy kalibracja nie będzie liczona.
:::

## 5. Model pomiaru: Rasch

### 5.1. Model

Model Rascha (Georg Rasch, duński matematyk i statystyk, 1960) to najprostszy model teorii odpowiedzi na zadanie (IRT). Umiejętność ucznia oznaczamy $\theta$, a trudność zadania $b$. Szansa, że uczeń rozwiąże zadanie, zależy tylko od różnicy $\theta-b$:
$$P(X=1\mid\theta,b)=\sigma(\theta-b)=\frac{e^{\theta-b}}{1+e^{\theta-b}} .$$
Gdy umiejętność jest równa trudności, szansa wynosi 50%. Gdy umiejętność przewyższa trudność o 1, szansa rośnie do około 73%, a gdy o 2 – do około 88%. Umiejętność i trudność mierzymy w tych samych jednostkach, logitach (objaśnienie poniżej).

<details class="przypis"><summary>Co to jest skala logitowa?</summary>

**Szanse** zdarzenia o prawdopodobieństwie $p$ to stosunek $\frac{p}{1-p}$, czyli „ile sukcesów na jedną porażkę”. Dla $p=50\%$ szanse wynoszą $1:1$, dla $p=75\%$ – $3:1$, a dla $p=90\%$ – $9:1$. **Logit** to logarytm naturalny szans:
$$\operatorname{logit}p=\ln\frac{p}{1-p}.$$
Jest to funkcja odwrotna do $\sigma$ z modelu Rascha. Przyjmuje dowolne wartości rzeczywiste: $p=50\%$ daje $0$, prawdopodobieństwa większe od $50\%$ dają liczby dodatnie, a mniejsze – ujemne.

Wzrost o $1$ na skali logitowej oznacza, że szanse rosną $e\approx2{,}72$ razy. Skala nie jest procentowa: przejście z $50\%$ do $73\%$ to $1$ logit i przejście z $88\%$ do $95\%$ to również mniej więcej $1$ logit. Dzięki temu różnica $\theta-b$ znaczy to samo dla zadań łatwych i trudnych, a umiejętność ucznia i trudność zadania można mierzyć w tych samych jednostkach. Przykład: zadanie o łatwości CKE $\pi=27\%$ ma trudność $b=\ln\frac{0{,}73}{0{,}27}\approx1$. Uczeń o umiejętności $\theta=1$ rozwiąże je z prawdopodobieństwem $50\%$.
</details>

### 5.2. Trudności zadań

CKE podaje dla każdego zadania współczynnik łatwości $\pi$, czyli średni odsetek punktów zdobytych przez zdających. Z łatwości wyznaczamy trudność:
$$b=\ln\frac{1-\pi}{\pi}, \qquad \pi \in [0{,}03;\ 0{,}97] .$$
Przykład: zadanie, w którym zdający zdobyli 27% punktów, ma trudność $b\approx1$, a zadanie z łatwością 73% – trudność $b\approx-1$. Łatwości spoza przedziału $[0{,}03;\ 0{,}97]$ zastępujemy najbliższym końcem przedziału, bo dla $\pi$ bliskiego 0 albo 1 trudność rosłaby bez ograniczeń. Bliźniak dziedziczy łatwość oryginału. Zadania, dla których CKE nie podaje łatwości, dostają łatwość szacowaną (5.2a).

To przybliżenie. Łatwość jest średnią po wszystkich zdających, a średnia funkcji logistycznej nie jest funkcją logistyczną średniej. Logit łatwości nie jest więc dokładnie trudnością w modelu Rascha i zależy od tego, jak rozłożone są umiejętności w populacji. Przy umiarkowanym rozrzucie umiejętności błąd jest mały, a w zamian trudności opierają się na wynikach wszystkich zdających. Skala jest ustawiona tak, że $\theta=0$ odpowiada przeciętnemu maturzyście z 2026 r.

**Dwa poziomy, dwie skale.** Łatwości zadań z poziomu rozszerzonego CKE mierzy wśród zdających rozszerzenie, a ta grupa jest wyraźnie mocniejsza od ogółu maturzystów. Zadanie PR o łatwości 50% jest więc w rzeczywistości trudniejsze od zadania PP o tej samej łatwości, choć wzór daje obu trudność $b=0$. Dlatego każdy poziom ma osobną skalę i osobny pomiar: na skali PP $\theta=0$ to przeciętny zdający poziom podstawowy, a na skali PR – przeciętny zdający rozszerzenie. Uczeń rozszerzenia ma dwie umiejętności, $\theta_{\text{PP}}$ i $\theta_{\text{PR}}$, liczone tym samym filtrem (5.4) z prób na zadaniach z danego poziomu. Przykład: seria bezbłędnych rozwiązań zadań PP podnosi prognozę z poziomu podstawowego, ale nie zmienia prognozy z rozszerzenia. Wspólna skala z przesunięciem dla zadań PR wykorzystałaby więcej danych, wymaga jednak oszacowania tego przesunięcia; zostawiamy ją na później. Uczeń poziomu podstawowego, który rozwiąże zadanie z rozszerzenia jako wyzwanie, nie zmienia tym swojej prognozy.

### 5.2a. Łatwości szacowane

CKE publikuje łatwości poszczególnych zadań tylko dla sesji majowych. W bazie ma je 147 zadań z arkuszy PP i PR z maja 2024, 2025 i 2026. Dla pozostałych zadań (sesje czerwcowe i sierpniowe, matury próbne, formuła 2015) łatwość szacujemy „przez podobieństwo”: zadanie dostaje łatwość zbliżoną do łatwości zadań CKE o tym samym poziomie, typie, liczbie punktów, dziale i wymaganiach. Robi to narzędzie `latwosc.py` za pomocą modelu liniowego na skali logitowej:
$$\operatorname{logit}\hat\pi=\beta_0+\beta_{\text{PR}}+\beta_{\text{otw}}+\beta_{\text{pkt}}(n-1)+\overline{\delta}_{\text{dział}}+\overline{\rho}_{\text{wymaganie}}.$$
Tu $\beta_{\text{PR}}$ i $\beta_{\text{otw}}$ to poprawki dla poziomu rozszerzonego i dla zadania otwartego, $n$ to liczba punktów za zadanie, a $\overline{\delta}$ i $\overline{\rho}$ to średnie efekty działów i wymagań szczegółowych zadania. Model dopasowujemy do 147 zadań z łatwością CKE metodą najmniejszych kwadratów z karą grzbietową (ridge) na efektach $\delta$ i $\rho$. Kara ściąga te efekty do zera. Wymaganie, z którego nie ma żadnego zadania CKE, nie zmienia więc szacunku, a wymaganie z kilkoma takimi zadaniami przesuwa go w stronę ich łatwości.

Jak dobry jest szacunek? Sprawdziliśmy to, szacując kolejno łatwość każdego ze 147 zadań na podstawie pozostałych 146 (walidacja krzyżowa *leave-one-out*). Model myli się średnio o **10,7 punktu procentowego**. Naiwny szacunek, czyli średnia łatwość na danym poziomie, myli się średnio o **12,2 punktu**. Poprawa jest więc umiarkowana: szacunek dobrze odróżnia zadania wyraźnie łatwe od wyraźnie trudnych, ale nie rozróżnia zadań o podobnej trudności.

Dlatego zadania z łatwością szacowaną wchodzą do oszacowania $\theta$ z wagą $0{,}5$ (mnożnik logarytmu wiarygodności) i biorą udział w doborze zadań (rozdz. 6). Nie wchodzą natomiast do arkusza referencyjnego prognozy i nigdy nie są pokazywane uczniowi jako „odsetek maturzystów, którzy rozwiązali zadanie”. Gdy uczniowie rozwiążą wystarczająco wiele zadań, szacunki zastąpimy trudnościami wyznaczonymi z danych aplikacji (rozdz. 11).

### 5.3. Zadania wielopunktowe i podpowiedzi

Zadanie za $n$ punktów traktujemy jak $n$ niezależnych prób o tej samej trudności (model dwumianowy). Na przykład 2 punkty z 3 to dwie próby udane i jedna nieudana. To uproszczenie modelu wielokategorialnego (*partial credit*), ale przy niewielkiej liczbie danych o jednym uczniu wystarcza.

Wynik uzyskany po podpowiedziach mniej mówi o umiejętności. Punkty zdobyte po $h$ podpowiedziach mnożymy przez $\max(0{,}4;\ 1-0{,}3h)$: po jednej podpowiedzi liczą się w 70%, a po dwóch – w 40%. Do pomiaru trafiają wszystkie próby, w kolejności, w jakiej powstały. Ponowna próba tego samego zadania liczy się z wagą 0,5, bo uczeń może pamiętać jego rozwiązanie. O tym, że dawne próby znaczą mniej niż świeże, decyduje filtr opisany w rozdz. 5.4.

Waga wyniku zależy też od tego, w jaki sposób zadanie trafiło do ucznia:

| Sposób | Waga | Dlaczego |
| --- | --- | --- |
| cały arkusz po kolei (próba generalna albo część ścieżki arkuszy) | 1 | uczeń nie wybiera zadań i dostaje wszystkie działy |
| zadanie wybrane z arkusza samodzielnie | 0,5 | uczniowie wybierają zwykle to, co znają i lubią, więc wynik zawyża umiejętność |
| zadanie rozwiązane po przeczytaniu opowieści | 0,25 | uczeń zna już drogę rozwiązania |

Wagę 0,25 ma też przykład z luką (rozdz. 7.1), a wagę 0,5 – zadanie rozwiązane po serii „Rozpoznaj metodę” (rozdz. 10). Mniejsza waga to mniej informacji (mniejsza informacja Fishera), więc zakres prognozy się poszerza. Uczeń widzi to wprost: w oknie arkusza („z połową wagi”), w nagłówku sesji ćwiczeniowej i na ekranie startowym, gdy co najmniej jedna czwarta punktów w pomiarze pochodzi z wyboru. Sposób rozwiązania zapisuje się na serwerze przy każdej próbie. W raporcie widać go w kolumnie „Tryb” karty „Próby”.

**Ścieżka arkuszy.** Uczeń sam deklaruje, ile pełnych arkuszy rozwiąże do wybranego dnia, czy w częściach po około 45 minut, czy w całości (180 minut), i w które dni tygodnia chce pracować. Aplikacja wybiera arkusze jeszcze nierozwiązane (najpierw formuła 2023, nowsze i z sesji majowych) i rozkłada części równo na dni pracy. Gdy część czeka dłużej niż do swojego dnia, aplikacja nie upomina, tylko proponuje nadrobienie jednej części albo nowy rozkład od jutra. Przycisk „Dziś nie dam rady” przesuwa dzisiejszą część, a uczeń dostaje dobre słowo i jedną praktyczną wskazówkę. Po wykonaniu planu tygodnia aplikacja zachęca do swobodnego ćwiczenia, czytania opowieści i quizu. Ścieżka jest zapisana w ustawieniach ucznia.

**Cel ucznia.** Uczeń może wpisać wynik, do którego dąży, z poziomu podstawowego, a uczeń rozszerzenia także z rozszerzonego. Cel widać jako kreskę na pierścieniu prognozy i przy dniu matury na osi czasu. Pod prognozą aplikacja podaje, ile punktów na arkuszu brakuje do celu (arkusz PP ma 46 punktów, PR – 50). Wskazuje też dział, w którym najłatwiej o punkty. Dla każdego działu mnoży jego udział w punktach arkuszy referencyjnych przez brak opanowania, czyli 1 minus średnie opanowanie jego wymagań. Dział jeszcze nie ćwiczony liczy jako opanowany w 40%. Przykład: dział, który daje 20% punktów arkusza i jest opanowany w 50%, ma iloczyn $0{,}2\cdot0{,}5=0{,}10$, a dział z 10% punktów opanowany w 30% ma $0{,}1\cdot0{,}7=0{,}07$. Aplikacja wskaże pierwszy z nich.

Przy układaniu ścieżki aplikacja proponuje liczbę arkuszy według brakujących punktów: do 4 punktów jeden arkusz, do 10 – dwa, przy większej różnicy – trzy. To prosta reguła na start, a nie wynik modelu. Cel nigdy nie służy do oceniania ucznia.

Gdy prognoza dojdzie do celu, aplikacja nie ogłasza od razu sukcesu, bo pojedynczy dobry wynik bywa przypadkowy. Mówi tylko, że prognoza sięga celu, proponuje powtórki i czeka tydzień. Jeśli prognoza była nad celem także tydzień wcześniej, a uczeń ma za sobą co najmniej 8 zadań, aplikacja docenia jego pracę i proponuje sięgnąć wyżej. Uczeń może podnieść cel: aplikacja zaokrągla prognozę w górę do pełnej piątki i dodaje 5 punktów procentowych, więc przy prognozie 62% proponuje 70%, a przy 60% – 65%. Może też zmierzyć się z zadaniami-wyzwaniami. Są to najtrudniejsze zadania z jego poziomu (łatwość poniżej 0,45), których jeszcze nie rozwiązał w całości. Gdy nad celem jest nawet dolna granica zakresu prognozy, aplikacja mówi o tym wprost. Uczeń może zostać przy swoim celu: propozycja znika, a zostaje zachęta do utrzymania formy. W ostatnich trzech tygodniach przed maturą aplikacja nie proponuje już podnoszenia celu. Gdy prognoza spadnie pod cel, który już się utrzymał, aplikacja nazywa to zwykłym wahaniem i wskazuje dział do ćwiczenia.

### 5.4. Estymacja: umiejętność, która się zmienia

Uczeń, który pracuje, robi postępy, więc jego umiejętność $\theta$ zmienia się z tygodnia na tydzień. Tę zmienność opisujemy najprostszym modelem: **błądzeniem losowym**, czyli procesem Wienera [czyt. winera] w czasie dyskretnym. Jeśli między dwoma zadaniami minęło $\Delta t$ dni, to
$$\theta_{\text{po}}=\theta_{\text{przed}}+\varepsilon, \qquad \varepsilon\sim N(0;\ q\,\Delta t).$$
Model nie zakłada z góry, czy umiejętność rośnie, czy maleje. Zakłada tylko, że po dłuższym czasie może się zmienić bardziej niż po krótkim. Parametr $q$ mówi, jak szybko to się dzieje. Przyjmujemy $q=0{,}0035$ logitu² na dzień (uzasadnienie w rozdz. 5.5a). Odchylenie standardowe zmiany w ciągu miesiąca wynosi wtedy $\sqrt{0{,}0035\cdot30}\approx0{,}32$ logitu, czyli mniej więcej 7 punktów procentowych wyniku na arkuszu.

Wiedzę o $\theta$ opisujemy rozkładem normalnym o średniej $m$ i wariancji $V$. Na początku jest to rozkład a priori $N(0;\ \tau^2)$ z $\tau=1{,}2$, czyli przeciętny maturzysta z 2026 r. z dużą niepewnością. Potem aplikacja przechodzi przez wszystkie próby ucznia z danego poziomu (5.2) w kolejności czasu i dla każdej wykonuje dwa kroki. Taką procedurę nazywa się filtrem Kalmana; w wersji dla modelu nieliniowego – rozszerzonym filtrem Kalmana. W podręczniku i w aplikacji mówimy krótko: **filtr Wienera**.

**Krok 1, upływ czasu.** Średnia się nie zmienia, a niepewność rośnie: $V\leftarrow V+q\,\Delta t$. Im dłuższa przerwa, tym mniej wiemy o dzisiejszej umiejętności.

**Krok 2, nowy wynik.** Zadanie o trudności $b$, za które uczeń zdobył $y$ z $n$ punktów (po uwzględnieniu wag z rozdz. 5.2a i 5.3), zmienia rozkład. Nowa średnia to maksimum funkcji
$$\ell(\theta)=y\ln\sigma(\theta-b)+(n-y)\ln\big(1-\sigma(\theta-b)\big)-\frac{(\theta-m)^2}{2V},$$
które znajdujemy metodą Newtona:
$$\theta\leftarrow\theta+\frac{y-n\,s-(\theta-m)/V}{n\,s(1-s)+1/V}, \qquad s=\sigma(\theta-b),$$
z krokiem ograniczonym do 1 logitu. Nową wariancję daje krzywizna w maksimum: $V\leftarrow\big(n\,s(1-s)+1/V\big)^{-1}$. Rozkład a posteriori przybliżamy więc rozkładem normalnym w jego maksimum (przybliżenie Laplace'a [czyt. laplasa]).

Wzór ma prostą interpretację. Gdy $V$ jest duże, czyli wiemy mało, nowy wynik mocno przesuwa oszacowanie. Gdy $V$ jest małe, przesuwa je słabo. Upływ czasu powiększa $V$, dlatego świeże wyniki ważą więcej niż dawne. Dzisiejsze oszacowanie to średnia $\hat\theta=m$ po ostatnim zadaniu, a jego błąd standardowy to
$$SE=\sqrt{V+q\cdot(\text{liczba dni od ostatniego zadania})}.$$

Ile filtr „pamięta”? Uczeń, który rozwiązuje około 18 zadań tygodniowo, dostarcza mniej więcej $I\approx0{,}7$ jednostki informacji Fishera na dzień. Po kilku tygodniach wariancja ustala się na poziomie $V\approx\sqrt{q/I}\approx0{,}07$, czyli $SE\approx0{,}27$ logitu. Waga dawnego wyniku maleje wtedy mniej więcej jak $e^{-t/20}$, gdzie $t$ to liczba dni od tego wyniku: po trzech tygodniach liczy się w około jednej trzeciej, a po dwóch miesiącach – w kilku procentach. Wynika z tego też, że **zakres prognozy nie zwęża się bez końca**. Przy stałej pracy zatrzymuje się na szerokości około 16 punktów procentowych, bo umiejętność wciąż może się zmieniać.

Przykład: uczeń ze stałą pracą ma $SE=0{,}27$, a potem przez miesiąc nie rozwiązuje zadań. Wtedy $SE=\sqrt{0{,}07+0{,}0035\cdot30}\approx0{,}42$, więc zakres prognozy rozszerza się mniej więcej o połowę. Po powrocie do pracy pierwsze zadania szybko przesuwają oszacowanie, a zakres znów się zwęża.

Dawny model (do grudnia 2026 r.) zakładał, że umiejętność jest stała, i z każdego zadania brał tylko ostatnią próbę. To szczególny przypadek filtru z $q=0$. Rozdział 5.5a pokazuje, dlaczego go zmieniliśmy.

### 5.5. Prognoza i jej zakres

Prognoza procentowa to oczekiwany odsetek punktów na arkuszach referencyjnych, czyli majowych arkuszach CKE z poziomu ucznia, przy dzisiejszej umiejętności $\hat\theta$:
$$E(\theta)=\frac{\sum_j p_j\,\sigma(\theta-b_j)}{\sum_j p_j},$$
gdzie $p_j$ to punkty za zadanie $j$. Zakres 80% to $E\big(\hat\theta-1{,}2816\cdot SE\big)$ – $E\big(\hat\theta+1{,}2816\cdot SE\big)$, bo 1,2816 to kwantyl rzędu 0,9 rozkładu normalnego. Przykład: $\hat\theta=0{,}4$ i $SE=0{,}3$ dają na arkuszu referencyjnym PP prognozę 70% i zakres 62–77%. Zakres nie jest symetryczny, bo funkcja $E$ spłaszcza się przy wysokich wynikach. Prognoza pojawia się, gdy uczeń rozwiązał co najmniej 3 zadania z arkuszy CKE.

Prognoza jest jedną liczbą obliczaną z modelu, więc pierścień na Starcie, cel ucznia, „Twoja droga do matury” w Postępach i raport prowadzącego pokazują to samo. Uczeń rozszerzenia ma dwie prognozy, PR i PP, z dwóch osobnych pomiarów (5.2). Na Starcie i w „Twojej drodze do matury” widzi jedną z nich, domyślnie PR, i przełącza je odnośnikiem pod pierścieniem; przy dniu każdej z dwóch matur na osi czasu widzi prognozę obok celu. Prowadzący widzi w raporcie obie prognozy i oba pomiary. „Twoja droga do matury” to prognoza policzona na koniec każdego tygodnia tylko z prób, które były już wtedy zapisane.

Prowadzący widzi dodatkowo **szansę na wynik co najmniej 30%** z poziomu podstawowego, czyli próg zdania (także u ucznia rozszerzenia):
$$P(\text{zdanie})\approx\Phi\!\left(\frac{\hat\theta-\theta_{30}}{SE}\right), \qquad E(\theta_{30})=0{,}30 .$$
Wartość $\theta_{30}$ wyznaczamy metodą bisekcji. Tej szansy **nie pokazujemy uczniowi**. Przy niskiej wartości mogłaby odebrać mu nadzieję, a informację o niepewności przekazuje już zakres prognozy. W rozmowie warto mówić o niej ostrożnie i zawsze razem z planem, co można poprawić.

### 5.5a. Dlaczego filtr Wienera: symulacja

Zanim zmieniliśmy model, sprawdziliśmy oba na uczniach symulowanych. Symulacja korzysta z prawdziwej aplikacji, prawdziwej bazy zadań i prawdziwych trudności CKE. Zmyślony jest tylko uczeń.

**Założenia.** Uczeń poziomu podstawowego pracuje od 11 grudnia 2026 r. do 4 maja 2027 r. Każdego dnia siada do nauki z prawdopodobieństwem 3/7, czyli średnio trzy razy w tygodniu. W jednej sesji rozwiązuje 6 losowych zadań PP. Jego „prawdziwy poziom” to oczekiwany wynik na arkuszu referencyjnym, przeliczony na $\theta$. Punkt za zadanie zdobywa z prawdopodobieństwem $\sigma(\theta+f-b)$, gdzie $f\sim N(0;\ 0{,}3^2)$ to forma danego dnia. Sprawdziliśmy trzy przebiegi nauki:

- **A. Równy postęp:** poziom rośnie z każdą sesją od 45% do 72%, a przyrosty powoli maleją.
- **B. Szybki start, potem zastój:** w pierwszych tygodniach poziom rośnie do 62%, a później stoi w miejscu.
- **C. Przerwa w lutym i powrót:** do końca stycznia równy postęp, potem trzy tygodnie przerwy i spadek o 4 punkty procentowe, a od końca lutego praca 3,5 razy w tygodniu i dojście do około 68%.

![Dawna prognoza i filtr Wienera na tych samych danych symulowanych](data/rys/prognoza-fw.webp)

*Rysunek. Ten sam uczeń w trzech wariantach. Pomarańczowa linia to założony poziom, niebieska – prognoza w aplikacji, jasny pas – zakres 80%. Na lewych wykresach dawna prognoza, na prawych filtr Wienera. Dane są symulowane.*

Dawna prognoza prawie nie reaguje na postęp. Przy 556 zadaniach PP uczeń rozwiązuje prawie każde zadanie tylko raz, często już w grudniu, a model pamiętał ten wynik do maja. Prognoza była więc w praktyce średnią z całego okresu nauki. W wariancie B, w którym uczeń stoi w miejscu, wyglądała prawie tak samo jak w wariancie A, w którym uczeń naprawdę się rozwija. W wariancie C kończyła się na 46% przy poziomie 68%. Jej zakres był przy tym wąski i zwykle mijał prawdziwy poziom. Filtr Wienera nadąża za uczniem, a w czasie przerwy w wariancie C jego zakres wyraźnie się poszerza.

Jak często zakres 80% obejmuje prawdziwy poziom ucznia (pokrycie) i o ile średnio myli się prognoza (pierwiastek błędu średniokwadratowego)? Liczyliśmy od czwartego tygodnia, w 100 przebiegach losowych dla dawnej prognozy i w 40 dla filtru:

| Wariant | Dawna prognoza: pokrycie, błąd | Filtr Wienera: pokrycie, błąd | Szerokość zakresu: dawniej / filtr |
| --- | --- | --- | --- |
| A. Równy postęp | 27%, 10,0 pp | 84%, 5,6 pp | 9 / 16 pp |
| B. Zastój | 49%, 6,4 pp | 92%, 4,8 pp | 9 / 16 pp |
| C. Przerwa | 43%, 8,6 pp | 84%, 5,6 pp | 10 / 17 pp |

Zakres, który miał obejmować poziom ucznia w 80% przypadków, robił to dawniej w 27–49%. Dawna prognoza nie była więc tylko mniej dokładna. Przede wszystkim była zbyt pewna siebie. Filtr Wienera ma szerszy zakres, ale ten zakres mówi prawdę.

**Wybór $q$.** Sprawdziliśmy sześć wartości:

| $q$ (na dzień) | Pokrycie A / B / C | Błąd A / B / C (pp) | Szerokość zakresu (pp) |
| --- | --- | --- | --- |
| 0,0010 | 51 / 86 / 60% | 6,7 / 4,5 / 6,3 | 12–13 |
| 0,0015 | 62 / 88 / 69% | 6,3 / 4,6 / 6,0 | 13–14 |
| 0,0020 | 73 / 90 / 75% | 6,0 / 4,6 / 5,8 | 14–15 |
| 0,0025 | 77 / 91 / 79% | 5,8 / 4,6 / 5,7 | 15–16 |
| **0,0035** | **84 / 92 / 84%** | **5,6 / 4,8 / 5,6** | **16–17** |
| 0,0050 | 88 / 93 / 89% | 5,5 / 4,9 / 5,6 | 17–18 |

Mniejsze $q$ daje węższy zakres, ale za bardzo przywiązuje się do dawnych wyników i przy postępie mija prawdziwy poziom. Większe $q$ poszerza zakres. Wybraliśmy najmniejsze $q$, przy którym pokrycie we wszystkich trzech wariantach wynosi co najmniej 80%. Prawdziwi uczniowie są mniej przewidywalni niż symulowani, więc wolimy zakres raczej trochę za szeroki niż za wąski.

**Czego symulacja nie pokazuje.** Symulowany uczeń zachowuje się dokładnie tak, jak zakłada model Rascha, a trudności zadań są znane. U prawdziwego ucznia trudności CKE są tylko przybliżeniem (rozdz. 5.2), a do tego dochodzą podpowiedzi, wybór zadań i praca w domu. Wartość $q$ i pokrycie zakresu sprawdzimy więc na danych aplikacji i na wynikach matury w maju 2027 r. (rozdz. 11).

### 5.6. Ograniczenia

- Model zakłada, że wyniki różnych zadań są od siebie niezależne, gdy znamy umiejętność ucznia. Powtórki tego samego zadania i zadania bliźniacze to założenie naruszają. Dlatego ponowna próba tego samego zadania liczy się z połową wagi.
- Filtr nie zakłada, że uczeń robi postępy. Przy równym, stałym wzroście prognoza spóźnia się więc o kilka punktów procentowych za prawdziwym poziomem. Wersja z dryfem usunęłaby to opóźnienie, ale z góry zakładałaby, że każdy uczeń się rozwija.
- Ta sama wartość $q$ obowiązuje wszystkich uczniów. Gdy zbierzemy dane, można ją oszacować, także osobno dla poziomów PP i PR.
- Model zakłada jedną umiejętność na każdym poziomie: „matematyka na maturze” podstawowej albo rozszerzonej. Mocne i słabe działy pokazuje Mapa umiejętności.
- Trudności CKE pochodzą z egzaminu, a uczeń pracuje w domu, bez presji czasu i z dostępem do wzorów. Zwykle zawyża to wyniki, dlatego prognozę warto sprawdzać pełną próbą generalną.
- Filtr Wienera przypomina system Elo, znany z szachów: także poprawia ocenę po każdym zadaniu. W odróżnieniu od Elo podaje jednak niepewność oceny i zwiększa ją, gdy uczeń długo nie ćwiczy, tak jak system Glicko [czyt. glikko] w szachach internetowych (Glickman, 1999).

:::uczen prognoza
### Skąd prognoza i dlaczego ma zakres

Prognoza na ekranie startowym szacuje, jaki wynik prawdopodobnie uzyskasz na maturze przy obecnym stanie wiedzy. Opiera się na wszystkich Twoich rozwiązaniach i na danych CKE o tym, jaki odsetek maturzystów rozwiązał każde zadanie. Rozwiązanie zadania, z którym rocznik miał kłopot, podnosi prognozę bardziej niż rozwiązanie zadania łatwego. Ostatnie tygodnie liczą się bardziej niż dawne, bo to one mówią najwięcej o tym, co umiesz dziś. Dzięki temu prognoza nadąża za Twoją pracą.

Pod prognozą widzisz **prawdopodobny zakres**, np. „52–66%”. Po kilku zadaniach jest szeroki, bo danych jest jeszcze mało. Kolejne zadania go zawężają, ale tylko do pewnej granicy, bo przez cały czas się uczysz i Twój wynik może się jeszcze zmienić. Po dłuższej przerwie zakres znowu się poszerza, a pierwsze zadania po powrocie szybko pokazują, gdzie jesteś. Zakres liczymy za pomocą **modelu Rascha** [czyt. rasz]. Modele z tej samej rodziny stosuje się w badaniach międzynarodowych, takich jak PISA.

Najwięcej o Twoim przygotowaniu mówią arkusze rozwiązywane w całości i po kolei, bo wtedy, tak jak na maturze, nie wybierasz zadań. Zadania wybrane z arkusza samodzielnie liczą się do prognozy z połową wagi, bo wszyscy chętniej sięgamy po to, co już znamy. Zadanie rozwiązane po przeczytaniu opowieści liczy się w jednej czwartej. Takie ćwiczenie jest bardzo cenne dla nauki, tylko mniej mówi o wyniku w maju, dlatego zakres prognozy robi się wtedy szerszy.

Jeśli zdajesz rozszerzenie, masz dwie prognozy: z poziomu rozszerzonego i z podstawowego. Każdą liczymy tylko z zadań z jej poziomu, bo dane CKE dla obu poziomów pochodzą z różnych grup zdających. Między prognozami przełączasz się odnośnikiem pod pierścieniem.

Prognoza opisuje stan na dziś i zmienia się razem z Twoją pracą.
:::

## 6. Dobór zadań

Zadania na ten tydzień i zadania do krótkich sesji aplikacja losuje, ale nie każde z tą samą szansą. Każde zadanie ma wagę. Waga rośnie, gdy zadanie jest nierozwiązane albo rozwiązane słabo, gdy dotyczy słabo opanowanego wymagania i gdy uczeń zgłosił przy nim wątpliwość. Maleje, gdy uczeń rozwiązał je niedawno, a najbardziej, gdy rozwiązał je bezbłędnie. W jednej serii nie ma dwóch zadań z tej samej rodziny (oryginał i bliźniak) ani dwóch zadań o identycznym zestawie wymagań.

**Uczeń rozszerzenia** ćwiczy domyślnie zadania z obu poziomów. Przełącznik „oba poziomy · podstawowy · rozszerzony” w zakładce Ćwicz (ten sam w Quizie ABCD) zawęża do jednego poziomu „Dobrane dla Ciebie”, działy, wyszukiwanie tematów, arkusze, Quiz ABCD i „Rozpoznaj metodę”. Nie zmienia zadań na ten tydzień, powtórek ani ścieżki arkuszy, bo te układa plan pracy, a nie bieżący wybór. Wybór zostaje w ustawieniach ucznia.

Gdy uczeń ma w pomiarze co najmniej 5 zadań, waga uwzględnia też **strefę najbliższego rozwoju** w ujęciu Wygotskiego. Należą do niej zadania, których uczeń jeszcze nie rozwiązuje swobodnie, ale rozwiąże z wysiłkiem albo z niewielką pomocą. Model podaje przewidywaną szansę sukcesu $P=\sigma(\hat\theta-b)$, gdzie $\hat\theta$ pochodzi z pomiaru na poziomie zadania, a wagę zadania mnożymy przez
$$w \leftarrow w\cdot\Big(0{,}5+\exp\!\big(-\big(\tfrac{P-0{,}7}{0{,}2}\big)^2\big)\Big).$$
Mnożnik wynosi 1,5 przy $P=0{,}7$, około 0,87 przy $P=0{,}5$ i spada do 0,5 dla zadań bardzo łatwych i bardzo trudnych. Zadanie z szansą około 70% trafia się więc trzy razy częściej niż zadanie, które uczeń na pewno rozwiąże albo na pewno nie rozwiąże. Żadne zadanie nie jest jednak wykluczone.

Wartość 70% przyjęliśmy sami, bo żadne pojedyncze badanie jej nie wyznacza. Opiera się ona na dwóch obserwacjach. Pierwsza to „pożądane trudności” opisane przez Bjorka: wysiłek włożony w przypomnienie sobie wiedzy lepiej ją utrwala. Druga dotyczy motywacji: seria porażek zniechęca, a same łatwe sukcesy uczą niewiele. Zadania z różnych działów są przemieszane. Takie przeplatanie (Rohrer [czyt. rorer] i Taylor, 2007) uczy rozpoznawać metodę.

:::uczen dobor
### Jak dobierane są zadania

Zadania nie są losowane na ślepo. Częściej trafiasz na:

- tematy, w których masz najsłabsze wyniki albo których jeszcze nie ćwiczyłeś;
- zadania, przy których zgłosiłeś wątpliwość;
- zadania, które według modelu rozwiązujesz z szansą około 70%.

Dlaczego nie łatwiejsze? Zadania wymagające wysiłku uczą trwalej niż te, które rozwiązuje się bez namysłu, a zbyt trudne zniechęcają. Podobną myśl psycholog Lew Wygotski opisał jako **strefę najbliższego rozwoju**: to zadania, których uczeń jeszcze nie rozwiązuje samodzielnie, ale rozwiąże z niewielką pomocą. W Q Maturze tę pomoc dają podpowiedzi. Pomyłki są przy takim doborze czymś zwyczajnym.

Zadania z różnych działów są celowo przemieszane. Na maturze nikt nie podpowiada, z jakiego działu jest zadanie, więc warto ćwiczyć rozpoznawanie metody.
:::

## 7. Powtórki rozłożone w czasie

Najwięcej zapominamy w pierwszych dniach po nauce (krzywa zapominania Ebbinghausa [czyt. ebinghausa], 1885). Wiele późniejszych badań, zebranych w metaanalizie Cepedy [czyt. sepedy] i współpracowników (2006), pokazuje, że ta sama liczba powtórek rozłożona w czasie daje trwalszą wiedzę niż powtórki zebrane w jednym dniu. Drugą podstawą jest efekt testowania (Roediger [czyt. rodiger] i Karpicke [czyt. karpiki], 2006): samodzielne przypomnienie sobie wiedzy utrwala ją silniej niż ponowne czytanie.

Powtórki dotyczą **rodziny zadania**, czyli zadania CKE razem z jego bliźniakami. Reguła ma dwa etapy.

1. **Cykl po błędzie.** Gdy uczeń straci punkty w zadaniu z rodziny, rodzina wraca po **2 dniach**. Po poprawnej powtórce wraca po **5 dniach**, a po kolejnej po **12 dniach**. Odstępy liczymy od ostatniej próby. Trzy poprawne powtórki w różne dni zamykają cykl, a ponowny błąd zaczyna go od początku. Przykład: błąd w poniedziałek 1 lutego, powtórki w środę 3 lutego, w poniedziałek 8 lutego i w sobotę 20 lutego.
2. **Powtórki podtrzymujące.** Po zamknięciu cyklu rodzina wraca aż do matury. Odstęp wynosi 15% liczby dni, które w dniu ostatniej próby zostały do egzaminu, po zaokrągleniu, nie mniej niż 3 i nie więcej niż 21 dni. Dla poziomu podstawowego liczymy do 5 maja 2027 r., a dla zadań z poziomu rozszerzonego do 11 maja 2027 r. Regułę oparliśmy na badaniu Cepedy i współpracowników (2008). Najlepszy odstęp między powtórkami był w nim pewnym ułamkiem czasu, przez jaki wiedza ma przetrwać, a ułamek ten malał, gdy ten czas się wydłużał. Błąd w powtórce podtrzymującej przywraca cykl 2, 5 i 12 dni.

| Dzień ostatniej próby | Dni do 5 maja 2027 r. | Następna powtórka za |
|---|---|---|
| 10 grudnia 2026 r. | 146 | 21 dni |
| 9 stycznia 2027 r. | 116 | 17 dni |
| 15 lutego 2027 r. | 79 | 12 dni |
| 1 kwietnia 2027 r. | 34 | 5 dni |
| 25 kwietnia 2027 r. | 10 | 3 dni |

Powtórka ma sprawdzać umiejętność, a nie pamięć konkretnego zadania. Dlatego w miarę możliwości wraca inne zadanie: najpierw nierozwiązany bliźniak, potem zadanie z tymi samymi wymaganiami z innego arkusza, potem najdawniej rozwiązywany bliźniak, a oryginał tylko wtedy, gdy innego zadania nie ma. Pomijamy zadania z arkuszy, które czekają na ścieżce ucznia, żeby powtórka nie odebrała mu świeżego arkusza. Próba takiego zadania zapisuje się w dzienniku z polem `rv` (rodzina, której dotyczy) i liczy się tylko dla tej rodziny.

W ostatnich 14 dniach przed egzaminem każde wymaganie, w którym uczeń ma co najmniej 70% punktów w ostatnich próbach, a którego w tym czasie nie ćwiczył, wraca co najmniej raz w powtórce podtrzymującej.

Na ekranie startowym pierwszeństwo mają powtórki po błędzie, od najbardziej zaległych. Powtórek podtrzymujących przychodzi najwyżej trzy dziennie: najpierw najbardziej zaległe i te z wymagań najczęściej sprawdzanych w arkuszach CKE. W jednej sesji jest najwyżej 5 powtórek, a w dniu, w którym czeka część ścieżki arkuszy, najwyżej 3. Oś czasu na Starcie pokazuje, kiedy wrócą kolejne. Prowadzący widzi w raporcie liczbę powtórek na dziś w obu etapach.

Ograniczenie: gdy wraca to samo zadanie zamknięte, uczeń może pamiętać poprawną literę. Przy takiej powtórce warto więc prosić o uzasadnienie wyboru.

### 7.1. Przykłady z luką (wygaszanie kroków)

Kto dopiero poznaje nowy typ zadania, więcej się nauczy z przeczytania pełnego rozwiązania niż z samodzielnych prób (efekt przykładu rozwiązanego, Sweller [czyt. słeler] i Cooper, 1985). Gdy w kolejnych przykładach brakuje coraz więcej kroków, uczeń przechodzi stopniowo od czytania do samodzielnego rozwiązywania (Renkl i Atkinson, 2003). Renkl i współpracownicy (2002) uzyskali dobre wyniki, zasłaniając kroki od końca: najpierw ostatni, potem dwa ostatnie. Uczniowi, który już sprawnie rozwiązuje dany typ zadań, gotowy przykład jednak przeszkadza (efekt odwrócenia biegłości, Kalyuga [czyt. kaljuga] i in., 2003). Dlatego Q Matura sięga po tę metodę tylko po wyraźnym błędzie.

Materiałem są opowieści. Kreski `---` dzielą je na fragmenty. Pierwszy fragment, czyli wstęp z planem rozwiązania, jest zawsze widoczny, a kolejne to kroki. Krótki fragment końcowy bez wzoru wyświetlanego (odpowiedź, uwaga na koniec) należy do poprzedniego kroku. Wygaszanie dotyczy zadań otwartych, których opowieść ma co najmniej dwa kroki, bo jeden krok zawsze zostaje widoczny.

Reguła jest wpisana w cykl powtórek po błędzie. Gdy uczeń zdobędzie w zadaniu najwyżej połowę punktów, po samoocenie od razu widzi całą opowieść z zachętą do spokojnej lektury. Przy pierwszej powtórce (po 2 dniach) dostaje bliźniaka z zasłoniętym ostatnim krokiem opowieści. Pisze ten krok na kartce, odsłania go i porównuje, wybierając „Mam to samo”, „Inną drogą, ten sam wynik” albo „Ten krok mi nie wyszedł”. Przy drugiej powtórce (po 5 dniach) zasłonięte są dwa ostatnie kroki, a przy trzeciej (po 12 dniach) uczeń rozwiązuje całe zadanie. Gdy opowieść ma za mało kroków, zadanie do samodzielnego rozwiązania przychodzi wcześniej. Uczeń zawsze może wybrać „Wolę rozwiązać całe zadanie samodzielnie”. Drobna pomyłka (więcej niż połowa punktów), powtórki podtrzymujące i błędy z quizu nie uruchamiają wygaszania.

Przykład z luką jest zaliczony, gdy uczeń oceni każdy zasłonięty krok jako zgodny, także zrobiony inną drogą. Liczy się wtedy jak poprawna powtórka. Do prognozy trafia z wagą 0,25, tak jak zadanie rozwiązane po lekturze opowieści. Próba ma w dzienniku tryb `g` („przykład z luką” w kolumnie „Tryb” raportu), liczbę zasłoniętych kroków `wg` i oceny kroków `wo` (s – to samo, d – inną drogą, n – nie wyszło). Odpowiedzi „inną drogą” warto przeglądać. Wskazują rozwiązania alternatywne, o których opowieść mogłaby wspomnieć, albo miejsca, w których jej droga nie przekonuje.

:::uczen powtorki
### Dlaczego zadania wracają

Gdy w zadaniu pojawi się błąd, ta umiejętność wróci po 2 dniach, potem po 5 i po 12. Zwykle wraca zadanie bliźniacze: ten sam pomysł, inne liczby. Dzięki temu powtórka sprawdza, czy rozumiesz metodę.

Po trzech poprawnych powtórkach w różne dni umiejętność przechodzi do powtórek podtrzymujących. Wraca wtedy rzadko, mniej więcej co trzy tygodnie, a im bliżej matury, tym częściej: w kwietniu co kilka dni. Dziennie przychodzą najwyżej trzy takie zadania. W ostatnich dwóch tygodniach przed maturą wróci każda opanowana umiejętność.

Ten rytm ma uzasadnienie w badaniach. Hermann Ebbinghaus [czyt. ebinghaus] już w XIX wieku zauważył, że najwięcej zapominamy w pierwszych dniach po nauce, a powtórka po przerwie spowalnia zapominanie. Późniejsze badania potwierdziły, że nauka rozłożona na kilka krótszych sesji daje trwalsze efekty niż ta sama ilość nauki w jednym bloku.

Przy powtórce nie zaglądaj od razu do rozwiązania. Najwięcej daje samodzielna próba przypomnienia sobie, nawet nieudana.

Gdy zadanie otwarte sprawi Ci większą trudność, powtórki prowadzą do celu małymi krokami. Najpierw czytasz całą opowieść. Przy pierwszej powtórce początek rozwiązania jest gotowy, a ostatni krok piszesz samodzielnie na kartce, potem odsłaniasz go i porównujesz. Przy drugiej powtórce zasłonięte są dwa kroki, a przy trzeciej rozwiązujesz już całe zadanie. Taki przykład z luką liczy się w prognozie słabiej. Jeśli czujesz się pewnie, możesz od razu rozwiązać całe zadanie.
:::

### 7.2. Opanowanie wymagań i graf zależności

Jednostką nauki jest wymaganie podstawy programowej. Wymagania łączy graf zależności (`matura/data/zaleznosci.csv`, podgląd z edycją w `matura/zaleznosci.html`). Krawędź „wymaganie korzysta z fundamentu” oznacza, że bez fundamentu trudno rozwiązać zadanie z danym wymaganiem. Na przykład nierówności kwadratowe (III.4) korzystają z równoważnych przekształceń (III.1), z przedziałów liczbowych (I.6) i z wykresu funkcji kwadratowej (V.7). Graf ma 165 krawędzi, każde wymaganie ma najwyżej trzy bezpośrednie fundamenty i nie ma w nim pętli. Niektóre krawędzie skracają dłuższą drogę w grafie (np. III.4 ← I.6), bo fundament jest w zadaniach używany wprost.

Stan wymagania wynika z dziennika prób ucznia:

1. **Jeszcze nie ćwiczone** – brak prób.
2. **W nauce** – są próby, ale warunki opanowania nie są spełnione.
3. **Opanowane** – co najmniej 70% punktów w ostatnich próbach zadań z tym wymaganiem (ten sam próg co w powtórkach) oraz samodzielne poprawne rozwiązania w co najmniej trzech różnych dniach, z co najmniej dwóch różnych zadań. Rozwiązanie po lekturze opowieści nie liczy się jako samodzielne.
4. **Utrwalone** – opanowane i potwierdzone poprawnym rozwiązaniem co najmniej 7 dni po opanowaniu, zwykle w powtórce podtrzymującej. Błąd w ostatniej próbie zdejmuje utrwalenie, a spadek poniżej 70% przywraca stan „w nauce”.

**Krok wstecz.** Gdy w dwóch kolejnych zadaniach z tym samym wymaganiem uczeń nie zdobędzie kompletu punktów, aplikacja sprawdza fundamenty tego wymagania. Wybiera najsłabszy fundament z wynikiem poniżej 70% i schodzi od niego dalej w dół grafu, najwyżej o trzy poziomy, aż trafi na fundament, którego własne fundamenty są w porządku. Fundament jeszcze nie ćwiczony bierze pod uwagę tylko wtedy, gdy leży bezpośrednio pod wymaganiem. Przykład: uczeń dwa razy z rzędu traci punkty w nierównościach kwadratowych (III.4). Najsłabszy z ich fundamentów to przedziały liczbowe (I.6) z wynikiem 50%, a fundamenty przedziałów są w porządku. Aplikacja proponuje więc dwa krótkie zadania z I.6.

Propozycja pojawia się pod zadaniem w zwykłej sesji, na koniec sesji (także po próbie generalnej i części ścieżki arkuszy, których nie przerywamy) i na karcie „Teraz”. Znika, gdy uczeń poćwiczy fundament. Po wyborze „Nie teraz” wraca najwcześniej po 7 dniach. Aplikacja niczego nie blokuje.

**Dobór zadań.** Gdy uczeń ma już co najmniej 10 prób, zadania z nowym wymaganiem, którego fundament jest jeszcze nie ćwiczony albo poniżej progu, mają w losowaniu mniejszą wagę (×0,6). Nowe wymagania pojawiają się więc zwykle po swoich fundamentach.

**Prognoza** liczy się tak samo jak dotąd (rozdz. 5). Graf porządkuje naukę, ale nie zmienia pomiaru.

**W raporcie** prowadzący widzi, ile wymagań jest w każdym stanie, i aktualne propozycje kroku wstecz. W agendzie przy każdym wymaganiu widzi jego fundamenty z grafu razem ze stanem ucznia. Na Mapie (zakładka „Postępy”) dotknięcie pola wymagania pokazuje, na czym ono się opiera i które wymagania z niego korzystają. Stan wymagania oznaczają znak i kolor pola: ✓✓ utrwalone, ✓ opanowane, ~ w nauce, ! w nauce poniżej połowy punktów, kropka – jeszcze nie ćwiczone. Pod mapą jest ich objaśnienie.

Ograniczenie: przy wymaganiach z bardzo małą liczbą zadań w bazie (np. V.7, X.6) opanowania nie da się rzetelnie stwierdzić. Warto dopisać do nich bliźniaki.

:::uczen opanowanie
### Kiedy umiejętność jest opanowana

Każde wymaganie z podstawy programowej ma na Mapie swój stan: jeszcze nie ćwiczone, w nauce, opanowane albo utrwalone. Umiejętność jest opanowana, gdy masz w niej co najmniej 70% punktów, a dobre samodzielne rozwiązania pochodzą z trzech różnych dni i z co najmniej dwóch zadań. Jest utrwalona, gdy dobrze rozwiążesz kolejne zadanie z nią co najmniej tydzień później.

Umiejętności opierają się na sobie. Nierówność kwadratową trudno rozwiązać bez sprawnego zapisywania przedziałów, a równanie prostej – bez wyznaczania wzoru funkcji liniowej. Gdy w dwóch kolejnych zadaniach z tej samej umiejętności zabraknie punktów, aplikacja może zaproponować krok wstecz: dwa krótkie zadania z umiejętności, na której ta się opiera. Decyzja należy do Ciebie.

**Jak czytać Mapę.** Pola są pogrupowane w działy. W każdym polu jest numer wymagania i znak: ✓✓ (pole z obwódką) oznacza umiejętność utrwaloną, ✓ – opanowaną, ~ – umiejętność w nauce, ! – umiejętność w nauce poniżej połowy punktów, a kropka – umiejętność jeszcze nie ćwiczoną. Kolor zawsze idzie w parze ze znakiem, a objaśnienie kolorów jest pod mapą. Nad paskiem działu widać, ile wymagań jest już opanowanych i ile ćwiczonych, a pasek pokazuje średni wynik w ćwiczonych wymaganiach.

Na Mapie dotknij pola wymagania, a zobaczysz, na czym się opiera i które umiejętności z niego korzystają. Stamtąd możesz od razu przejść do trzech zadań z tego wymagania.
:::

## 8. Przygotowanie do spotkania

Na przygotowanie wystarcza 10–15 minut przed lekcją, jeśli raport czyta się zawsze w tej samej kolejności:

1. **Zadania na ten tydzień i seria.** Ile zadań uczeń zrobił i czy rozłożył pracę na kilka dni, czy zrobił wszystko jednego wieczoru. Niewykonane zadania tygodnia to temat do spokojnej rozmowy.
2. **Pomiar i kalibracja.** Czy $\hat\theta$ zmieniła się od poprzedniego tygodnia o więcej niż około $2\,SE$? Mniejsza zmiana może być przypadkowa. Do tego indeks pewności i zaległe powtórki.
3. **Luki nieuświadomione i „pewny, a błędnie”.** Wybierz jedno zadanie, które uczeń rozwiąże na głos na początku spotkania.
4. **Agenda zgłoszeń.** Najpierw „nie rozumiem pojęcia” z utratą punktów, potem „nie wiem, jak zacząć”, na końcu wątpliwości przy poprawnych rozwiązaniach.
5. **Karta przygotowania merytorycznego.** Dla każdego wymagania z agendy: sedno, pytanie diagnostyczne, fundamenty z grafu zależności ze stanem ucznia (rozdz. 7.2) i typowe pułapki z bazy.
6. **Pozostałe sygnały.** Tempo, drabinka podpowiedzi, powtarzający się błąd, zapominanie, przejście od zadań zamkniętych do otwartych i unikanie mówią, *jak* prowadzić rozmowę. Agenda mówi, *o czym*.

Na jednym spotkaniu realnie mieszczą się 2–3 wymagania. Resztę przenosimy do zadań na kolejny tydzień jako zadania bliźniacze.

### 8.1 Wspólne ustalanie terminu

Prowadzący może włączyć uczniowi widoczność spotkań (lista uczniów, kolumna „Spotkania”, albo przełącznik w raporcie ucznia). Uczeń widzi wtedy na stronie startowej najbliższe spotkania: datę, godzinę i czas trwania, bez płatności i notatek prowadzącego. Może potwierdzić termin albo napisać, że nie pasuje, i zaproponować do trzech innych. Może też sam poprosić o spotkanie. Prowadzący może od razu dać kilka terminów do wyboru: uczeń wybiera jeden i spotkanie przenosi się na ten termin. Odpowiedzi ucznia widać w zakładce „Spotkania” (filtr „Do odpowiedzi”). Kliknięcie propozycji ucznia przyjmuje ją jako nowy termin.

Widoczności nie trzeba włączać wszystkim. Najlepiej sprawdza się u uczniów, którzy sami pilnują kalendarza. Z pozostałymi termin ustala się jak dotąd, w rozmowie.

## 9. Repertuar interwencji

Każdemu rodzajowi trudności odpowiada inna technika.

- **Głośne myślenie** (luka nieuświadomiona, „pewny, a błędnie”). Uczeń rozwiązuje zadanie i mówi, co robi. Prowadzący nie przerywa aż do pierwszego błędu, potem spokojnie pyta: „skąd ten krok?”. Źródło błędu często widać już po kilku minutach.
- **Konflikt poznawczy** (powtarzający się błąd). Zadanie, w którym błędna reguła prowadzi do widocznej sprzeczności. Na przykład wzór $(a+b)^2=a^2+b^2$ dla $a=b=1$ daje $4=2$. Uczeń sam wyjaśnia, skąd sprzeczność.
- **Rutyna sprawdzania** (nadmierna pewność). Trzy szybkie testy: podstawienie wyniku, oszacowanie rzędu wielkości, przypadek szczególny. Ćwiczymy ją na zadaniach, przy których uczeń deklarował „na pewno”.
- **Pierwsze ruchy** (potrzebny pierwszy krok, za Pólyą [czyt. poją]): oznacz niewiadome; narysuj; zapisz dane wzorem; rozwiąż przypadek szczególny albo zadanie z mniejszymi liczbami; zacznij od końca.
- **Klasyfikacja bez rozwiązywania** (wystarczył kierunek). Pięć treści zadań, przy każdej uczeń podaje tylko dział i metodę.
- **Kryterium pewności** (niedoszacowanie siebie, „zgadywał, a trafił”). Uczeń uzasadnia każdy krok, a prowadzący mówi, które uzasadnienia wystarczają. Cel: uczeń umie powiedzieć „wiem, że dobrze, bo…”.
- **Zadanie bliźniacze** (po każdej omówionej luce). Ta sama budowa, inne liczby albo kontekst, wśród zadań na następny tydzień. Pokazuje, czy omówienie zadziałało.
- **Powtórki rozłożone w czasie** (umiał, zapomniał; poprawnie, ale wolno) – aplikacja prowadzi je sama (rozdz. 7).
- **Most do konstrukcji** (rozpoznaje, ale nie konstruuje). Pełne pisemne uzasadnienie zadania zamkniętego, potem zadanie otwarte z tego samego wymagania.
- **Niższy próg wejścia** (unikanie). Jedno zadanie zamiast zadań na cały tydzień, start od zadania na pewno wykonalnego i rozmowa o tym, co uczeń czuje przy zadaniach otwartych.

## 10. Motywacja, dobrostan i etyka danych

System motywacji ma pomagać w regularnej pracy i budować poczucie, że umie się coraz więcej. Nie stosujemy sztuczek, które przyciągają uwagę kosztem spokoju ucznia.

- **Małe porcje.** 1, 3 albo 5 zadań (ok. 3, 10, 15–20 minut); tryb „bez kartki” na telefon.
- **Zadania na ten tydzień z terminem lekcji.** Konkretny, osiągalny cel zamiast ogólnego „ucz się”.
- **Wyrozumiała seria.** Jeden dzień przerwy w tygodniu nie przerywa serii.
- **Prognoza z progami 30%, 50%, 70% i 90%** i z zakresem niepewności. Przekroczenie progu daje medal; animacje można wyłączyć.
- **Bez publicznego rankingu.** Porównania w grupie częściej zniechęcają słabszych uczniów, niż ich mobilizują. Q Matura mierzy postęp względem wcześniejszych wyników ucznia i względem wszystkich zdających w danych CKE.
- **Dostępność.** Osiem skórek: bazowa, bezpieczna dla daltonistów; ciemny Nokturn, który może się włączać sam, gdy telefon jest w trybie ciemnym; ciemna Morska w pierwszych kolorach QUOZ, granacie i pomarańczu; pogodne Stokrotki i Maki; spokojne Misa tybetańska, Japonia i Alhambra z Minutą oddechu. Do tego czytelna czcionka, większe odstępy, wyłączanie animacji, tryb skupienia oraz możliwość wyłączenia odliczania i pytania o pewność.

### 10.1. Język i emocje

Matura budzi lęk, a komunikat aplikacji pojawia się zwykle wtedy, gdy uczeń właśnie się pomylił. Dlatego o język dbamy szczególnie starannie. Każdy tekst, który widzi uczeń, piszemy według kilku zasad.

1. **Opisujemy zadanie, nie ucznia.** Piszemy „to zadanie sprawiło kłopot połowie rocznika”, a nie „nie umiesz”. Błąd jest informacją o tym, co jeszcze poćwiczyć.
2. **Chwalimy pracę i sposób działania.** Pochwała za wysiłek i strategię lepiej podtrzymuje motywację po porażce niż pochwała za zdolności (Mueller i Dweck [czyt. miuler i dłek], 1998).
3. **Nie porównujemy z innymi uczniami.** Dane o roczniku pokazują najwyżej, że zadanie było trudne dla wielu osób. Nie piszemy „wyprzedziłeś”.
4. **Szanujemy emocje.** Nie piszemy, że stres „bierze się z tego, co sobie opowiadamy”. Piszemy, że jest zrozumiały, i proponujemy mały krok.
5. **Mówimy prawdę bez dramatyzowania.** Bez superlatywów („najcenniejsza informacja”), bez obietnic, których nie umiemy spełnić, i bez presji („każdy procent to przewaga w rekrutacji”).
6. **Zawsze proponujemy następny mały krok:** jedno zadanie, powtórkę, podpowiedź albo rozmowę na lekcji.
7. **Piszemy prosto i po polsku.** Krótkie zdania, zwykłe słowa, formy zgodne z płcią ucznia (aplikacja dobiera je sama). Unikamy sloganów, ozdobnych metafor i efektownych przeciwstawień.

Te same zasady obowiązują prowadzącego w rozmowie. Nazwy sygnałów z panelu, takie jak „luka nieuświadomiona” albo „unikanie”, są robocze i służą prowadzącemu. Z uczniem lepiej mówić o konkretnej sytuacji: „przy tym zadaniu byłeś pewny odpowiedzi – zobaczmy razem, co cię zmyliło”.

**Przerywniki** pojawiają się co trzy zadania. Są to cytaty ze źródłem, dobierane do sytuacji, oraz karty „Metoda, która działa” z wynikami badań nad uczeniem się (Roediger i Karpicke 2006; Cepeda i in. 2006; Rohrer i Taylor 2007; Chi [czyt. czi] i in. 1989; Gollwitzer [czyt. golwicer] i Sheeran [czyt. szirin] 2006; Jamieson [czyt. dżejmison] i in. 2010; Ramirez i Beilock [czyt. bajlok] 2011; Walker [czyt. łoker] i Stickgold 2006).

**Quiz ABCD.** Quiz z zadań zamkniętych (10 pytań, punkty za poprawność i szybkość, seria poprawnych odpowiedzi) służy rozluźnieniu i przypominaniu wiedzy, gdy nic nie jest stawką. Jego wyniki celowo **oddzieliliśmy od pomiaru**. Zapisują się tylko w pamięci urządzenia ucznia, nie trafiają do serwera ani do raportu i nie wpływają na prognozę. Ma to dwa powody. Pierwszy jest metodologiczny: szybkie odpowiedzi „na wyczucie” zaburzyłyby kalibrację pewności, sygnały tempa i oszacowanie $\theta$. Drugi jest dydaktyczny: przypominanie wiedzy działa także wtedy, gdy nic nie jest stawką (efekt testowania), a gdy błąd nic nie kosztuje, uczeń odpowiada odważniej i chętniej wraca po porażce. Uczeń dowiaduje się o tym przy pierwszym uruchomieniu quizu. Pytania z błędną odpowiedzią wracają po dwóch dniach do powtórek na tym urządzeniu, już jako zwykłe zadania liczone w pomiarze. W komunikatach dla ucznia nie używamy słowa „ocenianie”, bo Q Matura nie wystawia ocen.

:::uczen quiz
### Quiz ABCD – dlaczego wyniki zostają na Twoim telefonie

Wyniki quizu **nie trafiają do prowadzącego i nie wpływają na prognozę**. Zostają tylko na Twoim telefonie, więc możesz odpowiadać szybko i ryzykować.

Są dwa powody. Pierwszy: quiz ma być ćwiczeniem bez stresu, a samo przypominanie sobie wiedzy, na przykład przy rozwiązywaniu zadań, utrwala ją lepiej niż ponowne czytanie notatek (Roediger [czyt. rodiger] i Karpicke [czyt. karpiki], 2006). Drugi: szybkie odpowiedzi na wyczucie zniekształciłyby pomiar, na którym opierają się prognoza i przygotowanie lekcji.

Pytania, na które odpowiesz źle, wrócą po dwóch dniach w powtórkach jako zwykłe zadania.
:::

**Rozpoznaj metodę.** Seria dziesięciu decyzji w zakładce „Ćwicz” ćwiczy tylko wybór pierwszego kroku, czyli klasyfikację bez rozwiązywania (rozdz. 3, sygnał „Wystarczył kierunek”). Uczeń widzi samą treść zadania i wybiera jeden z czterech pierwszych kroków. Potem czyta uzasadnienie, diagnozę wybranego błędnego kroku i początek opowieści. Zadania pochodzą z par, które uczniowie mylą, np. ciąg arytmetyczny i geometryczny, twierdzenie sinusów i twierdzenie cosinusów, model klasyczny i schemat Bernoulliego [czyt. bernulego]. Oba zadania pary stoją w serii obok siebie, bo zestawienie podobnych zadań uczy najwięcej (przeplatanie: Rohrer i in., 2020). Pary i treści są w pliku `matura/data/metody.json`.

Wybory trafiają do dziennika zdarzeń i do raportu prowadzącego, ale nie do prognozy. Raport pokazuje trafność w każdej parze i dwa sygnały. Pierwszy: uczeń trafnie wybrał metodę, ale nie rozwiązał w pełni tego samego zadania, czyli wie, od czego zacząć, a gubi się dalej. Drugi: uczeń rozwiązał zadanie w pełni, choć w serii wybrał złą metodę, a więc może rozpoznawać zadania po wyglądzie. Zadania z serii uczeń może potem rozwiązać do końca. Liczą się w prognozie z wagą 0,5, bo pierwszy krok jest już znany.

:::uczen rozpoznaj
### Rozpoznaj metodę – po co ta seria

Na maturze najtrudniejsza bywa pierwsza decyzja: od czego zacząć. W tej serii widzisz treść zadania i wybierasz tylko pierwszy krok, bez liczenia. Zadania przychodzą parami, które łatwo pomylić, bo porównanie podobnych zadań pomaga zauważyć, czym naprawdę się różnią. W badaniach uczniowie, którzy ćwiczyli na zadaniach przemieszanych, po miesiącu rozwiązywali poprawnie 61% zadań, a ćwiczący jednym rodzajem zadań naraz – 38% (Rohrer [czyt. rorer] i in., 2020).

Twoje wybory widzi prowadzący, bo pokazują, które metody warto razem omówić. Nie wpływają na prognozę wyniku. Jeśli po serii rozwiążesz te zadania do końca, policzą się w prognozie z mniejszą wagą, ponieważ znasz już pierwszy krok.
:::

**Dane i przejrzystość.** Serwer przechowuje tylko to, czego potrzebuje praca z uczniem: imię i kod ucznia, próby, samooceny, wybory z serii „Rozpoznaj metodę”, pominięcia, otwarcia animacji, zadania na bieżący tydzień, spotkania i ustawienia ucznia, a jeśli uczeń połączy konto Google, Apple albo adres e-mail – także dane potrzebne do logowania. Treść zadań jest publiczna w repozytorium. Uczeń zna wszystkie zbierane sygnały i ich cel (zakładka „Jak to działa”). Sygnał nie jest oceną szkolną. Dane ucznia widzą tylko jego prowadzący i autor Q Matury.

:::uczen motywacja
### Dlaczego nie ma rankingu

Aplikacja nie porównuje Cię z innymi uczniami. Rankingi w grupie częściej zniechęcają osoby z dalszych miejsc, niż je mobilizują. Postęp mierzymy względem Twoich wcześniejszych wyników i względem wyników wszystkich maturzystów (dane CKE).

Twoje wyniki widzą tylko Twój prowadzący i autor Q Matury. Służą do przygotowania lekcji pod to, czego potrzebujesz. Sygnały z aplikacji nie są ocenami. Są punktem wyjścia do rozmowy.
:::

## 11. Rozwój metody i plan badawczy

Progi i parametry są robocze. Metodę ulepszamy, porównując to, co pokazuje panel, z tym, co wychodzi w rozmowie z uczniem. Tak działa podejście *design-based research*: projekt, wdrożenie, pomiar, poprawka.

- [ ] Po każdym spotkaniu zanotować przy sygnale: potwierdził się / nie potwierdził się / inna przyczyna. Pokaże to, jak trafnie sygnały diagnozują trudności.
- [ ] Po 4–6 tygodniach przejrzeć progi czasu (25% i 200% normy) i normy dla typów zadań.
- [ ] Sprawdzić, czy uczniowie rozwiązują poprawnie zadania bliźniacze po omówieniu. To miara skuteczności interwencji.
- [ ] Sprawdzić, czy miara Briera i indeks pewności maleją w czasie (czy kalibracja się poprawia) i czy deklaracja „na pewno” zapowiada utrzymanie wyniku w powtórkach.
- [ ] Porównać prognozę z wynikami pełnych prób generalnych i z wynikiem matury w maju 2027: czy prognoza jest trafna i czy przedział 80% obejmuje wynik u około 80% uczniów.
- [ ] Po zebraniu danych od kilku nauczycieli: wyznaczyć trudności zadań na danych aplikacji (np. metodą warunkowej największej wiarygodności) i porównać je z trudnościami z łatwości CKE. Różnica pokaże wpływ warunków domowych.
- [ ] Rozważyć model z osobną umiejętnością dla każdego działu, gdy liczba prób na to pozwoli.
- [ ] Uzupełnić diagnozy błędnych odpowiedzi i karty wymagań o błędy obserwowane u własnych uczniów.

Otwarte pytania: czy uczniowie w trybie konsultacji zgłaszają trudności częściej niż uczniowie z zadaniami na ten tydzień; czy samo pytanie o pewność zmienia skuteczność nauki (pomiar może wpływać na to, co mierzy); jaki odstęp pierwszej powtórki jest najlepszy dla zadań maturalnych.

### 11.1 Ankieta uczniów

Ankieta jest schowana na dole Ustawień ucznia. Aplikacja nigdy o nią nie prosi ani nie przypomina. Prowadzący prosi o nią osobiście, gdy uzna to za stosowne. Wypełnienie zajmuje około minuty, a ankieta służy wyłącznie ulepszaniu aplikacji. Nie ocenia ani ucznia, ani prowadzącego.

**Budowa.** Pierwszych dziesięć stwierdzeń to skala SUS (*System Usability Scale*, Brooke [czyt. bruk], 1996), najczęściej stosowana krótka miara użyteczności. Stwierdzenia nieparzyste są sformułowane pozytywnie, a parzyste negatywnie. Zmusza to do czytania każdego zdania i ogranicza odpowiadanie „na jedno kopyto”. Odpowiedzi są na skali od 1 do 5. Przy stwierdzeniach nieparzystych liczy się odpowiedź minus 1, przy parzystych 5 minus odpowiedź, a sumę mnoży się przez 2,5. Wynik leży więc między 0 a 100. Przykład: ktoś, kto przy każdym stwierdzeniu wybrał środek skali (3), dostaje $10\cdot2\cdot2{,}5=50$. Średnia z kilkuset badań wynosi około 68 (Sauro [czyt. sałro] i Lewis [czyt. luis], 2016). Wynik SUS nie jest procentem. Tłumaczenie jest nasze, w formie bezosobowej (bez końcówek rodzajowych), a nie zwalidowana polska adaptacja, więc porównanie z normami jest orientacyjne. Trzy kolejne stwierdzenia są własne: czy aplikacja pomaga się uczyć, czy komunikaty są jasne i życzliwe, czy uczeń czuje się pewniej przed maturą. Dwa pytania otwarte są nieobowiązkowe.

**Anonimowość.** Kod ucznia służy tylko do sprawdzenia, że ankietę wypełnia uczestnik kursu, i nie jest zapisywany przy odpowiedziach. Przy ankiecie baza przechowuje tylko miesiąc (bez dnia i godziny), wersję ankiety i odpowiedzi, a identyfikator wiersza jest losowy. Aby jeden uczeń nie wypełnił ankiety kilka razy w miesiącu, serwer zapisuje w osobnej tabeli skrót kodu i miesiąca. Ta tabela nie jest powiązana z odpowiedziami. Wyniki widzi tylko autor Q Matury, i to dopiero od trzech ankiet. Odpowiedzi wyświetlają się w losowej kolejności, także w raporcie w arkuszu Google.

Granice tej anonimowości trzeba znać i uczciwie o nich mówić. Przy kilku uczniach odpowiedź otwartą da się czasem rozpoznać po stylu albo treści. Arkusz z raportem ma historię wersji, więc po kolejnych pobraniach raportu widać w przybliżeniu, kiedy przybyła nowa ankieta. Podobnie dzienniki techniczne serwera zapisują czas zapytań. Autor zobowiązuje się nie używać tych informacji do ustalania, kto co napisał. Skrót kodu można w zasadzie odtworzyć, znając listę kodów, ale ujawnia on tylko to, kto ankietę wypełnił, a nie to, co odpowiedział.

**Jak czytać wyniki.** Przy kilkunastu odpowiedziach liczy się ogólny kierunek, a dziesiąte części punktu nie mają znaczenia. Najwięcej wnoszą odpowiedzi otwarte i stwierdzenia z wyraźnie słabym wynikiem. Ankietę warto powtarzać co kilka miesięcy i porównywać wyniki po większych zmianach w aplikacji.

:::uczen ankieta
### Ankieta – jak dbamy o anonimowość

Na dole Ustawień znajdziesz krótką ankietę o Q Maturze. Służy wyłącznie do ulepszania aplikacji.

Twój kod jest potrzebny tylko do sprawdzenia, że ankietę wypełnia uczestnik kursu. Nie zapisujemy go przy odpowiedziach, tak samo jak imienia i dokładnej daty. Wyniki widzi tylko autor Q Matury, i to dopiero wtedy, gdy ankiet jest co najmniej trzy. Odpowiedzi otwarte czyta w losowej kolejności.

Przy małej grupie odpowiedź otwartą da się czasem rozpoznać po treści, dlatego nie wpisuj w niej imienia ani szczegółów, po których można Cię rozpoznać. Ankietę możesz wypełnić raz w miesiącu. Nie musisz jej wypełniać wcale.
:::

## 12. Bibliografia

- Bjork, R. A. (1994). Memory and metamemory considerations in the training of human beings. W: J. Metcalfe, A. Shimamura (red.), *Metacognition: Knowing about knowing* (s. 185–205). MIT Press.
- Black, P., Wiliam, D. (1998). Assessment and classroom learning. *Assessment in Education*, 5(1), 7–74.
- Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review*, 78(1), 1–3.
- Brooke, J. (1996). SUS: A „quick and dirty” usability scale. W: P. W. Jordan i in. (red.), *Usability Evaluation in Industry* (s. 189–194). Taylor & Francis.
- Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., Rohrer, D. (2006). Distributed practice in verbal recall tasks: A review and quantitative synthesis. *Psychological Bulletin*, 132(3), 354–380.
- Cepeda, N. J., Vul, E., Rohrer, D., Wixted, J. T., Pashler, H. (2008). Spacing effects in learning: A temporal ridgeline of optimal retention. *Psychological Science*, 19(11), 1095–1102.
- Chi, M. T. H., Bassok, M., Lewis, M. W., Reimann, P., Glaser, R. (1989). Self-explanations: How students study and use examples in learning to solve problems. *Cognitive Science*, 13(2), 145–182.
- Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J., Willingham, D. T. (2013). Improving students' learning with effective learning techniques. *Psychological Science in the Public Interest*, 14(1), 4–58.
- Ebbinghaus, H. (1885). *Über das Gedächtnis*. Leipzig: Duncker & Humblot.
- Embretson, S. E., Reise, S. P. (2000). *Item Response Theory for Psychologists*. Lawrence Erlbaum.
- Flavell, J. H. (1979). Metacognition and cognitive monitoring. *American Psychologist*, 34(10), 906–911.
- Glickman, M. E. (1999). Parameter estimation in large dynamic paired comparison experiments. *Journal of the Royal Statistical Society: Series C (Applied Statistics)*, 48(3), 377–394.
- Gollwitzer, P. M., Sheeran, P. (2006). Implementation intentions and goal achievement: A meta-analysis of effects and processes. *Advances in Experimental Social Psychology*, 38, 69–119.
- Hattie, J., Timperley, H. (2007). The power of feedback. *Review of Educational Research*, 77(1), 81–112.
- Jamieson, J. P., Mendes, W. B., Blackstock, E., Schmader, T. (2010). Turning the knots in your stomach into bows: Reappraising arousal improves performance on the GRE. *Journal of Experimental Social Psychology*, 46(1), 208–212.
- Kalman, R. E. (1960). A new approach to linear filtering and prediction problems. *Journal of Basic Engineering*, 82(1), 35–45.
- Kalyuga, S., Ayres, P., Chandler, P., Sweller, J. (2003). The expertise reversal effect. *Educational Psychologist*, 38(1), 23–31.
- Koriat, A., Bjork, R. A. (2005). Illusions of competence in monitoring one's knowledge during study. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 31(2), 187–194.
- Kruger, J., Dunning, D. (1999). Unskilled and unaware of it. *Journal of Personality and Social Psychology*, 77(6), 1121–1134.
- Lichtenstein, S., Fischhoff, B., Phillips, L. D. (1982). Calibration of probabilities: The state of the art to 1980. W: D. Kahneman, P. Slovic, A. Tversky (red.), *Judgment under Uncertainty: Heuristics and Biases*. Cambridge University Press.
- Mueller, C. M., Dweck, C. S. (1998). Praise for intelligence can undermine children's motivation and performance. *Journal of Personality and Social Psychology*, 75(1), 33–52.
- Pólya, G. (1945). *How to Solve It*. Princeton University Press (wyd. pol. *Jak to rozwiązać?*, PWN).
- Ramirez, G., Beilock, S. L. (2011). Writing about testing worries boosts exam performance in the classroom. *Science*, 331(6014), 211–213.
- Rasch, G. (1960). *Probabilistic Models for Some Intelligence and Attainment Tests*. Copenhagen: Danish Institute for Educational Research.
- Renkl, A., Atkinson, R. K. (2003). Structuring the transition from example study to problem solving in cognitive skill acquisition: A cognitive load perspective. *Educational Psychologist*, 38(1), 15–22.
- Renkl, A., Atkinson, R. K., Maier, U. H., Staley, R. (2002). From example study to problem solving: Smooth transitions help learning. *Journal of Experimental Education*, 70(4), 293–315.
- Roediger, H. L., Karpicke, J. D. (2006). Test-enhanced learning. *Psychological Science*, 17(3), 249–255.
- Rohrer, D., Dedrick, R. F., Hartwig, M. K., Cheung, C.-N. (2020). A randomized controlled trial of interleaved mathematics practice. *Journal of Educational Psychology*, 112(1), 40–52.
- Rohrer, D., Taylor, K. (2007). The shuffling of mathematics problems improves learning. *Instructional Science*, 35, 481–498.
- Sauro, J., Lewis, J. R. (2016). *Quantifying the User Experience: Practical Statistics for User Research* (wyd. 2). Morgan Kaufmann.
- Swain, M. (1985). Communicative competence: Some roles of comprehensible input and comprehensible output in its development. W: S. M. Gass, C. G. Madden (red.), *Input in Second Language Acquisition* (s. 235–253). Newbury House.
- Sweller, J., Cooper, G. A. (1985). The use of worked examples as a substitute for problem solving in learning algebra. *Cognition and Instruction*, 2(1), 59–89.
- Walker, M. P., Stickgold, R. (2006). Sleep, memory, and plasticity. *Annual Review of Psychology*, 57, 139–166.
- Wygotski, L. S. (1978). *Mind in Society: The Development of Higher Psychological Processes*. Harvard University Press.
