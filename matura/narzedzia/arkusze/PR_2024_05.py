#!/usr/bin/env python3
"""Arkusz PR maj 2024 (termin główny, formuła 2023) → matura/data/arkusze/PR-2024-05.json.
Treść i zasady oceniania: CKE (MMAP-R0-100-2405). Łatwości: sprawozdanie CKE 2024 (latwosci_cke.py).
Podpowiedzi, rozwiązania skrócone i rysunki: Q Matura."""
import math
from wspolne import Arkusz
from rysunki import Svg

A = Arkusz('PR-2024-05', 'Matura PR, maj 2024', 'CKE, egzamin maturalny z matematyki, poziom rozszerzony, maj 2024 (termin główny), zad. ', poziom='PR', kolejnosc=8)
t = A.task
Z = 'Zapisz obliczenia.'


def fig9():
    s = Svg(250, 250); k = lambda x, y: (25 + 200 * x, 225 - 200 * y)
    A_, B, C, D, E, F, G = k(0, 0), k(1, 0), k(1, 1), k(0, 1), k(.5, 1), k(1 / 3, 2 / 3), k(.5, .5)
    s.poly([A_, B, C, D]); s.line(B, D); s.line(A_, C); s.line(A_, E)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B, 'B', 10, 14), (C, 'C', 10, -6), (D, 'D', -10, -6), (E, 'E', 0, -9),
                          (F, 'F', -13, 6), (G, 'G', 0, 21), (k(.5, 0), 'a', 0, 16)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


t('1', 'otwarte', 2, 'II', 'V.14',
  'W chwili początkowej ($t=0$) filiżanka z gorącą kawą znajduje się w pokoju, a temperatura tej kawy jest równa $80^\\circ\\text{C}$. Temperatura w pokoju (temperatura otoczenia) jest stała i równa $20^\\circ\\text{C}$. Temperatura $T$ tej kawy zmienia się w czasie zgodnie z zależnością\n$$T(t)=(T_p-T_z)\\cdot k^{-t}+T_z\\quad\\text{dla }t\\ge0,$$\ngdzie:\n\n$T$ – temperatura kawy wyrażona w stopniach Celsjusza,\n\n$t$ – czas wyrażony w minutach, liczony od chwili początkowej,\n\n$T_p$ – temperatura początkowa kawy wyrażona w stopniach Celsjusza,\n\n$T_z$ – temperatura otoczenia wyrażona w stopniach Celsjusza,\n\n$k$ – stała charakterystyczna dla danej cieczy.\n\nPo $10$ minutach, licząc od chwili początkowej, kawa ostygła do temperatury $65^\\circ\\text{C}$.\n\n**Oblicz temperaturę tej kawy po następnych pięciu minutach. Wynik podaj w stopniach Celsjusza, w zaokrągleniu do jedności.** ' + Z,
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $59^\\circ\\text{C}$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $k^{-10}=\\frac{45}{60}$.'}],
  odpowiedz='$59^\\circ\\text{C}$',
  hint=['Podstaw $T_p=80$, $T_z=20$ i $T(10)=65$; oblicz $k^{-10}$.', 'Liczby $k$ nie trzeba wyznaczać: $k^{-15}=\\left(k^{-10}\\right)^{1{,}5}$.'],
  rozwiazanie='$65=60k^{-10}+20$, więc $k^{-10}=\\frac34$. $T(15)=60\\cdot\\left(\\frac34\\right)^{1{,}5}+20=60\\cdot\\frac{3\\sqrt3}{8}+20=\\frac{45\\sqrt3}{2}+20\\approx59$.')

t('2', 'otwarte', 2, 'III', 'XIII.R1',
  '**Oblicz granicę**\n$$\\lim_{x\\to2^-}\\frac{x^3-8}{(x-2)^2}.$$\n' + Z,
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $-\\infty$.'},
           {'pkt': 1, 'kryterium': 'Postać $\\frac{x^2+2x+4}{x-2}$ albo równość granic $\\lim\\limits_{x\\to2^-}\\frac{x^3-8}{(x-2)^2}=\\lim\\limits_{x\\to2^-}\\frac{3x^2}{2x-4}$ (reguła de l’Hospitala).'}],
  odpowiedz='$-\\infty$',
  hint=['Rozłóż licznik ze wzoru na różnicę sześcianów i skróć czynnik $x-2$.', 'Po skróceniu licznik dąży do $12$. Ustal, jaki znak ma mianownik $x-2$, gdy $x$ jest nieco mniejsze od $2$.'],
  rozwiazanie='$\\frac{x^3-8}{(x-2)^2}=\\frac{(x-2)(x^2+2x+4)}{(x-2)^2}=\\frac{x^2+2x+4}{x-2}$ dla $x\\ne2$. Gdy $x\\to2^-$, licznik dąży do $12$, a mianownik do $0$ przez wartości ujemne, więc granica jest równa $-\\infty$.')

t('3', 'otwarte', 3, 'III', 'XII.R2',
  'W pewnym zakładzie mleczarskim śmietana produkowana jest w $200$-gramowych opakowaniach. Prawdopodobieństwo zdarzenia, że w losowo wybranym opakowaniu śmietana zawiera mniej niż $36\\%$ tłuszczu, jest równe $0{,}01$. Kontroli poddajemy $10$ losowo wybranych opakowań ze śmietaną.\n\n**Oblicz prawdopodobieństwo zdarzenia polegającego na tym, że wśród opakowań poddanych tej kontroli będzie co najwyżej jedno opakowanie ze śmietaną, która zawiera mniej niż $36\\%$ tłuszczu. Wynik zapisz w postaci ułamka dziesiętnego w zaokrągleniu do części tysięcznych.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $0{,}996$.'},
           {'pkt': 2, 'kryterium': 'Prawdopodobieństwo zapisane jako suma $(0{,}99)^{10}+10\\cdot0{,}01\\cdot(0{,}99)^9$.'},
           {'pkt': 1, 'kryterium': 'Rozpoznanie schematu Bernoullego: $p=0{,}01$ i $q=0{,}99$, albo prawdopodobieństwo jednego ze składników.'}],
  uwagi=['Przyjęcie $p=0{,}1$ i $q=0{,}9$ i konsekwentne rozwiązanie do końca: 2 pkt.'],
  odpowiedz='$0{,}996$',
  hint=['Badanie jednego opakowania to próba o dwóch wynikach. Mamy $10$ niezależnych prób, w każdej $p=0{,}01$.', '„Co najwyżej jedno” to zero albo jedno. Dodaj oba prawdopodobieństwa.'],
  rozwiazanie='$P=\\binom{10}{0}(0{,}99)^{10}+\\binom{10}{1}\\cdot0{,}01\\cdot(0{,}99)^9=(0{,}99)^9\\cdot(0{,}99+0{,}1)=1{,}09\\cdot(0{,}99)^9\\approx0{,}996$.')

t('4', 'otwarte', 3, 'III', 'XIII.R3 XIII.R4',
  'Funkcja $f$ jest określona wzorem\n$$f(x)=\\frac{x^3-3x+2}{x}$$\ndla każdej liczby rzeczywistej $x$ różnej od zera. W kartezjańskim układzie współrzędnych $(x,y)$ punkt $P$, o pierwszej współrzędnej równej $2$, należy do wykresu funkcji $f$. Prosta o równaniu $y=ax+b$ jest styczna do wykresu funkcji $f$ w punkcie $P$.\n\n**Oblicz współczynniki $a$ oraz $b$ w równaniu tej stycznej.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wyniki: $a=\\frac72$ oraz $b=-5$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie współczynnika kierunkowego stycznej: $a=f\'(2)=\\frac72$.'},
           {'pkt': 1, 'kryterium': 'Wyznaczenie pochodnej funkcji $f$, np. $f\'(x)=\\frac{(3x^2-3)x-(x^3-3x+2)}{x^2}$ albo $f\'(x)=2x-\\frac{2}{x^2}$.'}],
  uwagi=['Zastosowanie błędnego wzoru na pochodną ilorazu i konsekwentne rozwiązanie do końca: co najwyżej 1 pkt.'],
  odpowiedz='$a=\\frac72$, $b=-5$',
  hint=['Podziel licznik przez $x$: $f(x)=x^2-3+\\frac2x$. Taką postać łatwiej zróżniczkować.', 'Współczynnik kierunkowy to $a=f\'(2)$, a styczna przechodzi przez punkt $P=(2,f(2))$.'],
  rozwiazanie='$f(x)=x^2-3+\\frac2x$, $f\'(x)=2x-\\frac2{x^2}$, więc $a=f\'(2)=4-\\frac12=\\frac72$. $f(2)=2$, zatem $2=\\frac72\\cdot2+b$ i $b=-5$.')

t('5', 'otwarte', 3, 'IV', 'I.9 I.R',
  '**Wykaż, że** jeżeli $\\log_54=a$ oraz $\\log_43=b$, to\n$$\\log_{12}80=\\frac{2a+1}{a\\cdot(1+b)}.$$',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 2, 'kryterium': 'Przekształcenie wyrażenia $\\frac{2\\log_54+1}{\\log_54\\cdot(1+\\log_43)}$ lub $\\log_{12}80$ do postaci, z której tezę daje jedno zastosowanie wzoru na logarytm iloczynu, logarytm potęgi albo zamianę podstawy.'},
           {'pkt': 1, 'kryterium': 'Zastosowanie wzoru na zamianę podstawy lub na logarytm iloczynu, np. $\\log_{12}80=\\frac{\\log_480}{\\log_412}$ albo $1+\\log_43=\\log_4(4\\cdot3)$.'}],
  odpowiedz='dowód',
  hint=['Zamień podstawę na $4$: $\\log_{12}80=\\frac{\\log_480}{\\log_412}$.', 'Rozłóż $80=4^2\\cdot5$ i $12=4\\cdot3$ oraz zauważ, że $\\log_45=\\frac{1}{\\log_54}=\\frac1a$.'],
  rozwiazanie='$\\log_{12}80=\\frac{\\log_4(4^2\\cdot5)}{\\log_4(4\\cdot3)}=\\frac{2+\\log_45}{1+\\log_43}=\\frac{2+\\frac1a}{1+b}=\\frac{2a+1}{a(1+b)}$.')

t('6', 'otwarte', 3, 'IV', 'XI.R1',
  'Rozważamy wszystkie liczby naturalne, w których zapisie dziesiętnym nie powtarza się jakakolwiek cyfra oraz dokładnie trzy cyfry są nieparzyste i dokładnie dwie cyfry są parzyste.\n\n**Oblicz, ile jest wszystkich takich liczb.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $11\\,040$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie wszystkich ciągów pięciu cyfr spełniających warunki zadania (także zaczynających się od zera) oraz zapisanie, ile z nich zaczyna się od zera, albo inny pełny podział na przypadki.'},
           {'pkt': 1, 'kryterium': 'Liczba ciągów wraz z tymi, które zaczynają się od zera: $\\binom53\\cdot\\binom52\\cdot5!$, albo liczba ciągów zaczynających się od zera: $\\binom53\\cdot\\binom41\\cdot4!$.'}],
  uwagi=['Rozpatrywanie liczb innych niż pięciocyfrowe: 0 pkt.'],
  odpowiedz='$11\\,040$',
  hint=['Liczba ma pięć cyfr. Najpierw wybierz trzy cyfry nieparzyste i dwie parzyste, potem ustaw je w kolejności.', 'Wśród ustawień są takie, które zaczynają się od zera. Policz je osobno i odejmij.'],
  rozwiazanie='Wszystkich ustawień: $\\binom53\\cdot\\binom52\\cdot5!=10\\cdot10\\cdot120=12\\,000$. Z zerem na początku: $\\binom53\\cdot\\binom41\\cdot4!=10\\cdot4\\cdot24=960$. Liczb jest $12\\,000-960=11\\,040$.')

t('7', 'otwarte', 4, 'III', 'VI.7',
  'Trzywyrazowy ciąg $(x,y,z)$ jest geometryczny i rosnący. Suma wyrazów tego ciągu jest równa $105$. Liczby $x$, $y$ oraz $z$ są – odpowiednio – pierwszym, drugim oraz szóstym wyrazem ciągu arytmetycznego $(a_n)$, określonego dla każdej liczby naturalnej $n\\ge1$.\n\n**Oblicz $x$, $y$ oraz $z$.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $x=5$, $y=20$, $z=80$.'},
           {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą, np. $(35-r)^2=(35-2r)(35+3r)$, albo związek $r=3x$.'},
           {'pkt': 2, 'kryterium': 'Zapisanie trzech wyrazów za pomocą jednej zmiennej, np. $x=35-2r$, $y=35-r$, $z=35+3r$, albo pełny układ równań.'},
           {'pkt': 1, 'kryterium': 'Jedno równanie wynikające z własności ciągu arytmetycznego lub geometrycznego, np. $x+(x+r)+(x+5r)=105$ albo $y^2=xz$.'}],
  uwagi=['Podzielenie równania przez wyrażenie z niewiadomą bez zapisu, że jest ono różne od zera: co najwyżej 3 pkt.'],
  odpowiedz='$x=5$, $y=20$, $z=80$',
  hint=['Oznacz różnicę ciągu arytmetycznego przez $r$. Wtedy $y=x+r$ i $z=x+5r$.', 'Z sumy otrzymasz $x=35-2r$. Drugi warunek to $y^2=xz$.'],
  rozwiazanie='$3x+6r=105$, więc $x=35-2r$, $y=35-r$, $z=35+3r$. Z $y^2=xz$: $(35-r)^2=(35-2r)(35+3r)$, czyli $7r^2-105r=0$, $r=0$ lub $r=15$. Ciąg jest rosnący, więc $r=15$ i $(x,y,z)=(5,20,80)$.')

t('8', 'otwarte', 4, 'IV', 'VIII.11 VIII.8',
  'Dany jest trójkąt $ABC$, który nie jest równoramienny. W tym trójkącie miara kąta $ABC$ jest dwa razy większa od miary kąta $BAC$.\n\n**Wykaż, że** długości boków tego trójkąta spełniają warunek\n$$|AC|^2=|BC|^2+|AB|\\cdot|BC|.$$',
  schemat=[{'pkt': 4, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 3, 'kryterium': 'W sposobie z dwusieczną $BD$: oba związki $\\frac{|AD|}{|CD|}=\\frac{|AB|}{|BC|}$ i $\\frac{|CD|}{|BC|}=\\frac{|BC|}{|AC|}$. W sposobie z punktem $E$: $\\frac{|AC|}{|BC|}=\\frac{|EC|}{|AC|}$.'},
           {'pkt': 2, 'kryterium': 'Jeden z tych związków (sposób z dwusieczną) albo podobieństwo trójkątów $EAC$ i $ABC$ (sposób z punktem $E$).'},
           {'pkt': 1, 'kryterium': 'Podobieństwo trójkątów $CAB$ i $CBD$, gdzie $BD$ jest dwusieczną, albo wyznaczenie na prostej $CB$ punktu $E$, dla którego $B$ leży między $C$ i $E$ oraz $|BE|=|AB|$.'}],
  uwagi=['CKE uznaje także rozumowania z twierdzeniem sinusów, twierdzeniem Pitagorasa, twierdzeniem Ptolemeusza lub własnościami stycznej do okręgu.'],
  odpowiedz='dowód',
  hint=['Przedłuż bok $CB$ poza punkt $B$ i odłóż na nim odcinek $BE$ równy $AB$. Jakie kąty ma trójkąt $ABE$?', 'Trójkąty $ABC$ i $EAC$ mają wspólny kąt przy $C$ i równe kąty $BAC$ oraz $AEC$.'],
  rozwiazanie='Niech $E$ leży na przedłużeniu $CB$ poza $B$, $|BE|=|AB|$, i niech $|\\sphericalangle BAC|=\\alpha$. Kąt zewnętrzny $ABC$ trójkąta równoramiennego $ABE$ ma miarę $2\\alpha$, więc $|\\sphericalangle AEB|=\\alpha$. Trójkąty $ABC$ i $EAC$ są podobne (wspólny kąt przy $C$, kąty $\\alpha$), stąd $\\frac{|AC|}{|BC|}=\\frac{|EC|}{|AC|}$. Ponieważ $|EC|=|BC|+|AB|$, mamy $|AC|^2=|BC|^2+|AB|\\cdot|BC|$.')

t('9', 'otwarte', 4, 'IV', 'VIII.8 VIII.9',
  'Dany jest kwadrat $ABCD$ o boku długości $a$. Punkt $E$ jest środkiem boku $CD$. Przekątna $BD$ dzieli trójkąt $ACE$ na dwie figury: $AGF$ oraz $CEFG$ (zobacz rysunek).\n\n**Oblicz pola figur $AGF$ oraz $CEFG$.** ' + Z,
  rysunek=fig9(),
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wyniki: $P_{AGF}=\\frac{1}{12}a^2$ oraz $P_{CEFG}=\\frac16a^2$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie jednego z tych pól.'},
           {'pkt': 2, 'kryterium': 'Długość jednego z odcinków $FG$, $DF$, $AF$, $FE$, $BF$, np. $|FG|=\\frac{a\\sqrt2}{6}$, albo współrzędne punktów $E$ i $F$, albo układ równań pozwalający obliczyć pole trójkąta $AGF$.'},
           {'pkt': 1, 'kryterium': 'Podobieństwo trójkątów $ABF$ i $EDF$ w skali $2:1$ albo uzasadniony stosunek, np. $|BF|:|FD|=2:1$.'}],
  odpowiedz='$P_{AGF}=\\frac{1}{12}a^2$, $P_{CEFG}=\\frac16a^2$',
  hint=['Trójkąty $ABF$ i $EDF$ są podobne. Jaka jest skala, skoro $|AB|=a$ i $|DE|=\\frac a2$?', 'Odcinek $AG$ jest prostopadły do $BD$, więc jest wysokością trójkąta $AGF$. Pole czworokąta obliczysz przez odejmowanie.'],
  rozwiazanie='$\\triangle ABF\\sim\\triangle EDF$ w skali $2:1$, więc $|DF|=\\frac13|BD|=\\frac{a\\sqrt2}{3}$ i $|FG|=\\frac{a\\sqrt2}2-\\frac{a\\sqrt2}3=\\frac{a\\sqrt2}{6}$. $P_{AGF}=\\frac12\\cdot\\frac{a\\sqrt2}{2}\\cdot\\frac{a\\sqrt2}{6}=\\frac{a^2}{12}$. $P_{ACE}=\\frac12\\cdot\\frac a2\\cdot a=\\frac{a^2}4$, więc $P_{CEFG}=\\frac{a^2}4-\\frac{a^2}{12}=\\frac{a^2}6$.')

t('10', 'otwarte', 5, 'IV', 'VII.R6 VII.R5',
  '**Rozwiąż równanie**\n$$\\sin(4x)-\\sin(2x)=4\\cos^2x-3$$\n**w zbiorze $[0,2\\pi]$.** ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawna metoda i wynik: $\\frac\\pi6,\\ \\frac\\pi4,\\ \\frac{5\\pi}6,\\ \\frac{7\\pi}6,\\ \\frac{5\\pi}4,\\ \\frac{11\\pi}6$.'},
           {'pkt': 4, 'kryterium': 'Alternatywa $\\sin(2x)-1=0$ lub $2\\cos(2x)-1=0$ i rozwiązanie jednego z równań w zbiorze $[0,2\\pi]$ (albo obu w zbiorze liczb rzeczywistych).'},
           {'pkt': 3, 'kryterium': 'Postać iloczynowa, np. $[\\sin(2x)-1]\\cdot[2\\cos(2x)-1]=0$.'},
           {'pkt': 2, 'kryterium': 'Postać $\\sin(2x)\\cdot(2\\cos(2x)-1)=2\\cos(2x)-1$ lub równoważna.'},
           {'pkt': 1, 'kryterium': 'Zastosowanie wzoru na sinus lub cosinus podwojonego kąta albo na różnicę sinusów.'}],
  uwagi=['Podzielenie równania przez wyrażenie z niewiadomą bez rozważenia, kiedy jest ono równe zeru: co najwyżej 3 pkt.'],
  odpowiedz='$x\\in\\left\\{\\frac\\pi6,\\frac\\pi4,\\frac{5\\pi}6,\\frac{7\\pi}6,\\frac{5\\pi}4,\\frac{11\\pi}6\\right\\}$',
  hint=['Zapisz obie strony za pomocą kąta $2x$: $\\sin(4x)=2\\sin(2x)\\cos(2x)$ oraz $2\\cos^2x=1+\\cos(2x)$.', 'Po obu stronach pojawi się czynnik $2\\cos(2x)-1$. Przenieś wszystko na jedną stronę i wyłącz go przed nawias.'],
  rozwiazanie='$2\\sin(2x)\\cos(2x)-\\sin(2x)=2\\cos(2x)-1$, czyli $(\\sin(2x)-1)(2\\cos(2x)-1)=0$. Z $\\sin(2x)=1$: $x=\\frac\\pi4,\\frac{5\\pi}4$. Z $\\cos(2x)=\\frac12$: $x=\\frac\\pi6,\\frac{5\\pi}6,\\frac{7\\pi}6,\\frac{11\\pi}6$.')

t('11', 'otwarte', 5, 'IV', 'IX.3 IX.R4',
  'W kartezjańskim układzie współrzędnych $(x,y)$ środek $S$ okręgu o promieniu $\\sqrt5$ leży na prostej o równaniu $y=x+1$. Przez punkt $A=(1,2)$, którego odległość od punktu $S$ jest większa od $\\sqrt5$, poprowadzono dwie proste styczne do tego okręgu w punktach – odpowiednio – $B$ i $C$. Pole czworokąta $ABSC$ jest równe $15$.\n\n**Oblicz współrzędne punktu $S$. Rozważ wszystkie przypadki.** ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawna metoda i wynik: $S=(6,7)$ oraz $S=(-4,-3)$.'},
           {'pkt': 4, 'kryterium': 'Obie pierwsze współrzędne: $6$ i $-4$, albo obie współrzędne punktu $S$ tylko w jednym przypadku.'},
           {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą, np. $(x_S-1)^2+(x_S+1-2)^2=50$.'},
           {'pkt': 2, 'kryterium': 'Długość odcinka stycznej $|AB|=3\\sqrt5$ albo odległość $|AS|=5\\sqrt2$.'},
           {'pkt': 1, 'kryterium': 'Zapis $S=(x,x+1)$ albo równanie $15=2\\cdot\\frac12\\cdot|AB|\\cdot\\sqrt5$.'}],
  uwagi=['Pominięcie współczynnika $\\frac12$ we wzorze na pole trójkąta lub deltoidu traktuje się jako błąd rachunkowy.', 'Rozwiązanie doprowadzone do końca z więcej niż dwoma punktami $S$: co najwyżej 4 pkt.'],
  odpowiedz='$S=(6,7)$ lub $S=(-4,-3)$',
  hint=['Promień poprowadzony do punktu styczności jest prostopadły do stycznej. Czworokąt $ABSC$ składa się z dwóch przystających trójkątów prostokątnych.', 'Z pola oblicz $|AB|$, potem $|AS|$ z twierdzenia Pitagorasa. Na koniec podstaw $S=(x,x+1)$.'],
  rozwiazanie='$15=2\\cdot\\frac12\\cdot|AB|\\cdot\\sqrt5$, więc $|AB|=3\\sqrt5$ i $|AS|^2=45+5=50$. Dla $S=(x,x+1)$: $(x-1)^2+(x-1)^2=50$, czyli $(x-1)^2=25$, $x=6$ lub $x=-4$. Stąd $S=(6,7)$ lub $S=(-4,-3)$.')

t('12', 'otwarte', 6, 'III', 'III.R5 III.R3',
  '**Wyznacz wszystkie wartości parametru $m$, dla których równanie**\n$$x^2-(3m+1)\\cdot x+2m^2+m+1=0$$\n**ma dwa różne rozwiązania rzeczywiste $x_1$, $x_2$ spełniające warunek**\n$$\\begin{aligned}&x_1^3+x_2^3+3\\cdot x_1\\cdot x_2\\cdot(x_1+x_2-3)\\\\&\\quad\\le3m-7 .\\end{aligned}$$\n' + Z,
  schemat=[{'pkt': 6, 'kryterium': 'Poprawna metoda i wynik: $m\\in(-\\infty,-3)$. Punkty przyznaje się za trzy etapy, opisane w uwagach.'},
           {'pkt': 5, 'kryterium': 'Rozwiązanie obu warunków: $m\\in(-\\infty,-3)\\cup(1,+\\infty)$ oraz $m\\le\\frac13$, bez poprawnej części wspólnej.'},
           {'pkt': 4, 'kryterium': 'Warunek $\\Delta\\gt0$ rozwiązany, a drugi warunek w postaci iloczynowej, np. $(3m-1)(3m+1)^2\\le0$.'},
           {'pkt': 3, 'kryterium': 'Warunek $\\Delta\\gt0$ rozwiązany, a drugi zapisany jako nierówność z jedną niewiadomą: $(3m+1)^3-9(2m^2+m+1)\\le3m-7$.'},
           {'pkt': 2, 'kryterium': 'Warunek $\\Delta\\gt0$ rozwiązany, a drugi przekształcony do postaci $(x_1+x_2)^3-9x_1x_2\\le3m-7$.'},
           {'pkt': 1, 'kryterium': 'Rozwiązanie nierówności $\\Delta\\gt0$ albo przekształcenie drugiego warunku do postaci $(x_1+x_2)^3-9x_1x_2\\le3m-7$.'}],
  uwagi=['Etap I, warunek $\\Delta\\gt0$: 1 pkt. Etap II, drugi warunek: do 4 pkt. Etap III, część wspólna: 1 pkt.', 'Rozwiązywanie warunku $\\Delta\\ge0$ zamiast $\\Delta\\gt0$: 0 pkt za etap I.'],
  odpowiedz='$m\\in(-\\infty,-3)$',
  hint=['Są dwa warunki: $\\Delta\\gt0$ oraz podana nierówność. Zapisz $x_1^3+x_2^3+3x_1x_2(x_1+x_2)$ jako jedną potęgę.', 'Lewa strona to $(x_1+x_2)^3-9x_1x_2$. Po użyciu wzorów Viète’a pogrupuj wyrazy: $27m^3+9m^2-3m-1=9m^2(3m+1)-(3m+1)$.'],
  rozwiazanie='$\\Delta=(3m+1)^2-4(2m^2+m+1)=m^2+2m-3\\gt0$ dla $m\\in(-\\infty,-3)\\cup(1,+\\infty)$. Drugi warunek: $(x_1+x_2)^3-9x_1x_2\\le3m-7$, czyli $(3m+1)^3-9(2m^2+m+1)\\le3m-7$, $27m^3+9m^2-3m-1\\le0$, $(3m-1)(3m+1)^2\\le0$, więc $m\\le\\frac13$. Część wspólna: $m\\in(-\\infty,-3)$.')

W13 = 'Rozważamy wszystkie graniastosłupy prawidłowe trójkątne o objętości $3456$, których krawędź podstawy ma długość nie większą niż $8\\sqrt3$.'
t('13.1', 'otwarte', 2, 'IV', 'X.5',
  '**Wykaż, że** pole $P$ powierzchni całkowitej graniastosłupa w zależności od długości $a$ krawędzi podstawy graniastosłupa jest określone wzorem\n$$P(a)=\\frac{a^2\\cdot\\sqrt3}{2}+\\frac{13824\\sqrt3}{a}.$$',
  wstep=W13,
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 1, 'kryterium': 'Wyznaczenie wysokości graniastosłupa w zależności od $a$, np. $H=\\frac{13824}{a^2\\sqrt3}$.'}],
  uwagi=['Rozważanie innej bryły albo rozumowanie tylko dla $a=8\\sqrt3$: 0 pkt.'],
  odpowiedz='dowód',
  hint=['Podstawą jest trójkąt równoboczny o polu $\\frac{a^2\\sqrt3}{4}$. Z objętości wyznacz wysokość $H$.', 'Pole powierzchni całkowitej to dwie podstawy i trzy prostokąty $a\\times H$.'],
  rozwiazanie='$\\frac{a^2\\sqrt3}{4}\\cdot H=3456$, więc $H=\\frac{13824}{a^2\\sqrt3}$. $P=2\\cdot\\frac{a^2\\sqrt3}4+3aH=\\frac{a^2\\sqrt3}2+\\frac{3\\cdot13824}{a\\sqrt3}=\\frac{a^2\\sqrt3}2+\\frac{13824\\sqrt3}{a}$.')

t('13.2', 'otwarte', 4, 'IV', 'XIII.R6 XIII.R5 XIII.R4',
  'Pole $P$ powierzchni całkowitej graniastosłupa w zależności od długości $a$ krawędzi podstawy graniastosłupa jest określone wzorem\n$$P(a)=\\frac{a^2\\cdot\\sqrt3}{2}+\\frac{13824\\sqrt3}{a}$$\ndla $a\\in\\left(0,8\\sqrt3\\right]$.\n\n**Wyznacz długość krawędzi podstawy tego z rozważanych graniastosłupów, którego pole powierzchni całkowitej jest najmniejsze. Oblicz to najmniejsze pole.** ' + Z,
  wstep=W13,
  schemat=[{'pkt': 4, 'kryterium': 'Uzasadnienie, że $P$ przyjmuje wartość najmniejszą dla $a=8\\sqrt3$, i obliczenie tej wartości: $96\\sqrt3+1728$.'},
           {'pkt': 3, 'kryterium': 'Uzasadnienie (np. monotoniczność), że wartość najmniejsza jest dla $a=8\\sqrt3$, albo zapisanie bez uzasadnienia, że jest ona dla $a=8\\sqrt3$, i obliczenie $P(8\\sqrt3)$.'},
           {'pkt': 2, 'kryterium': 'Rozwiązanie równania $P\'(a)=0$: $a=24$.'},
           {'pkt': 1, 'kryterium': 'Pochodna: $P\'(a)=a\\sqrt3-\\frac{13824\\sqrt3}{a^2}$.'}],
  odpowiedz='$a=8\\sqrt3$, $P=96\\sqrt3+1728$',
  hint=['Oblicz pochodną i jej miejsce zerowe. Sprawdź, czy leży ono w przedziale $\\left(0,8\\sqrt3\\right]$.', 'W całym przedziale pochodna ma jeden znak. Co to mówi o wartości funkcji na prawym końcu przedziału?'],
  rozwiazanie='$P\'(a)=a\\sqrt3-\\frac{13824\\sqrt3}{a^2}=\\frac{\\sqrt3(a^3-13824)}{a^2}$. $P\'(a)=0$ dla $a=24\\gt8\\sqrt3$, więc $P\'(a)\\lt0$ w całym przedziale $\\left(0,8\\sqrt3\\right]$ i $P$ jest w nim malejąca. Najmniejsza wartość: $P(8\\sqrt3)=\\frac{192\\sqrt3}{2}+\\frac{13824}{8}=96\\sqrt3+1728$.')

# ---------- kontrola rachunków ----------
near = lambda a, b, e=1e-9: math.isclose(a, b, rel_tol=e, abs_tol=e)
r3, pi = math.sqrt(3), math.pi
assert near(60 * .75 + 20, 65) and near(60 * .75 ** 1.5 + 20, 45 * r3 / 2 + 20) and round(60 * .75 ** 1.5 + 20) == 59                          # 1
assert all(near((x ** 3 - 8) / (x - 2) ** 2, (x * x + 2 * x + 4) / (x - 2), 1e-6) for x in (1.5, 1.9, 1.99)) and (1.999 ** 3 - 8) / .001 ** 2 < -1e4  # 2
assert round(.99 ** 10 + 10 * .01 * .99 ** 9, 3) == .996 and near(.99 ** 10 + .1 * .99 ** 9, 1.09 * .99 ** 9)                                       # 3
f4 = lambda x: (x ** 3 - 3 * x + 2) / x; assert near((f4(2 + 1e-5) - f4(2 - 1e-5)) / 2e-5, 3.5, 1e-7) and near(f4(2), 3.5 * 2 - 5)                   # 4
la, lb = math.log(4, 5), math.log(3, 4); assert near(math.log(80, 12), (2 * la + 1) / (la * (1 + lb)))                                             # 5
assert sum(len(set(c)) == 5 and sum(int(d) % 2 for d in c) == 3 for c in (str(n) for n in range(10000, 100000))) == 11040                           # 6
R7 = [(x, x + r, x + 5 * r) for r in range(1, 40) for x in (35 - 2 * r,) if (x + r) ** 2 == x * (x + 5 * r)]; assert R7 == [(5, 20, 80)]            # 7
for al in (20, 25, 40, 50):                                                                                                                        # 8
    bc, ac, ab = (math.sin(math.radians(v)) for v in (al, 2 * al, 180 - 3 * al)); assert near(ac ** 2, bc ** 2 + ab * bc)
sh = lambda *p: abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2                           # 9
F_, G_ = (1 / 3, 2 / 3), (.5, .5); assert near(F_[1], 2 * F_[0]) and near(sum(F_), 1)
assert near(sh((0, 0), G_, F_), 1 / 12) and near(sh((1, 1), (.5, 1), F_, G_), 1 / 6)
g10 = lambda x: math.sin(4 * x) - math.sin(2 * x) - 4 * math.cos(x) ** 2 + 3                                                                        # 10
S10 = [pi / 6, pi / 4, 5 * pi / 6, 7 * pi / 6, 5 * pi / 4, 11 * pi / 6]; assert all(near(g10(x), 0) for x in S10)
assert all(near(g10(x), (math.sin(2 * x) - 1) * (2 * math.cos(2 * x) - 1)) for x in (.1, .7, 2, 5))
for S in ((6, 7), (-4, -3)):                                                                                                                       # 11
    d2 = (S[0] - 1) ** 2 + (S[1] - 2) ** 2; assert S[1] == S[0] + 1 and d2 == 50 and near(math.sqrt(d2 - 5) * math.sqrt(5), 15)
for m in [i / 16 for i in range(-160, 161)]:                                                                                                       # 12
    s_, p_ = 3 * m + 1, 2 * m * m + m + 1; D = s_ * s_ - 4 * p_; ok = False
    if D > 0:
        x1, x2 = (s_ - math.sqrt(D)) / 2, (s_ + math.sqrt(D)) / 2; ok = x1 ** 3 + x2 ** 3 + 3 * x1 * x2 * (x1 + x2 - 3) <= 3 * m - 7 + 1e-9
    assert ok == (m < -3), m
P13 = lambda a: a * a * r3 / 2 + 13824 * r3 / a; H13 = lambda a: 13824 / (a * a * r3)                                                              # 13
assert all(near(a * a * r3 / 4 * H13(a), 3456) and near(2 * a * a * r3 / 4 + 3 * a * H13(a), P13(a)) for a in (3, 7, 13))
assert 24 ** 3 == 13824 and 24 > 8 * r3 and near(P13(8 * r3), 96 * r3 + 1728) and all(P13(i / 10) > P13(8 * r3) for i in range(1, 139))
assert sum(z['pkt'] for z in A.T) == 50

A.zapisz()
