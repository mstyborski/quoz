#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza CKE PR maj 2024 → dopisywane do PR-2024-05.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from fractions import Fraction as Fr
from wspolne import Blizniaki
from rysunki import Svg

A = Blizniaki('PR-2024-05', 'matura PR, maj 2024', dop='matury PR, maj 2024')
tw = A.tw
Z = '**Zapisz obliczenia.**'


def fig9():
    s = Svg(250, 250); k = lambda x, y: (25 + 200 * x, 225 - 200 * y)
    A_, B, C, D, E, F, G = k(0, 0), k(1, 0), k(1, 1), k(0, 1), k(1 / 3, 1), k(.25, .75), k(.5, .5)
    s.poly([A_, B, C, D]); s.line(B, D); s.line(A_, C); s.line(A_, E)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B, 'B', 10, 14), (C, 'C', 10, -6), (D, 'D', -10, -6), (E, 'E', 0, -9), (F, 'F', -13, 5), (G, 'G', 0, 21), (k(.5, 0), 'a', 0, 16)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


# ---------- zadania ----------
tw('1', 2, 'W chwili początkowej ($t=0$) szklanka ze świeżo zaparzoną herbatą znajduje się w pokoju, a temperatura tej herbaty jest równa $100^\\circ\\text{C}$. Temperatura w pokoju (temperatura otoczenia) jest stała i równa $20^\\circ\\text{C}$. Temperatura $T$ tej herbaty zmienia się w czasie zgodnie z zależnością\n$$T(t)=(T_p-T_z)\\cdot k^{-t}+T_z\\quad\\text{dla }t\\ge0,$$\ngdzie:\n\n$T$ – temperatura herbaty wyrażona w stopniach Celsjusza,\n\n$t$ – czas wyrażony w minutach, liczony od chwili początkowej,\n\n$T_p$ – temperatura początkowa herbaty wyrażona w stopniach Celsjusza,\n\n$T_z$ – temperatura otoczenia wyrażona w stopniach Celsjusza,\n\n$k$ – stała charakterystyczna dla danej cieczy.\n\nPo $12$ minutach, licząc od chwili początkowej, herbata ostygła do temperatury $65^\\circ\\text{C}$.\n\n**Oblicz temperaturę tej herbaty po następnych sześciu minutach. Wynik podaj w stopniach Celsjusza, w zaokrągleniu do jedności.** ' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $54^\\circ\\text{C}$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $k^{-12}=\\frac{45}{80}$.'}], odpowiedz='$54^\\circ\\text{C}$',
   hint=['Zapisz wzór dla $t=12$. Która potęga liczby $k$ da się z niego od razu obliczyć?', 'Szukasz temperatury w chwili $t=18$, a $18$ to półtora raza $12$. Zapisz $k^{-18}$ za pomocą $k^{-12}$.'],
   rozwiazanie='$65=80k^{-12}+20$, więc $k^{-12}=\\frac9{16}$. $T(18)=80\\cdot\\left(\\frac9{16}\\right)^{1{,}5}+20=80\\cdot\\frac{27}{64}+20=53{,}75\\approx54$.')

tw('2', 2, '**Oblicz granicę**\n$$\\lim_{x\\to3^-}\\frac{27-x^3}{(x-3)^2}.$$\n' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $+\\infty$.'}, {'pkt': 1, 'kryterium': 'Postać $\\frac{x^2+3x+9}{3-x}$ albo równość granic $\\lim\\limits_{x\\to3^-}\\frac{27-x^3}{(x-3)^2}=\\lim\\limits_{x\\to3^-}\\frac{-3x^2}{2x-6}$ (reguła de l’Hospitala).'}],
   odpowiedz='$+\\infty$', hint=['Licznik i mianownik dążą do zera. Który czynnik jest wspólny? Pamiętaj, że $(x-3)^2=(3-x)^2$.', 'Po skróceniu zostaje jeden czynnik $3-x$ w mianowniku. Jaki ma znak na lewo od $3$?'],
   rozwiazanie='$\\frac{27-x^3}{(x-3)^2}=\\frac{(3-x)(x^2+3x+9)}{(3-x)^2}=\\frac{x^2+3x+9}{3-x}$ dla $x\\ne3$. Gdy $x\\to3^-$, licznik dąży do $27$, a mianownik do $0$ przez wartości dodatnie, więc granica jest równa $+\\infty$.')

tw('3', 3, 'Fabryka produkuje żarówki. Prawdopodobieństwo zdarzenia, że losowo wybrana żarówka jest wadliwa, jest równe $0{,}02$. Kontroli poddajemy $12$ losowo wybranych żarówek.\n\n**Oblicz prawdopodobieństwo zdarzenia polegającego na tym, że wśród żarówek poddanych tej kontroli będzie co najwyżej jedna wadliwa. Wynik zapisz w postaci ułamka dziesiętnego w zaokrągleniu do części tysięcznych.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $0{,}977$.'}, {'pkt': 2, 'kryterium': 'Prawdopodobieństwo zapisane jako suma $(0{,}98)^{12}+12\\cdot0{,}02\\cdot(0{,}98)^{11}$.'},
            {'pkt': 1, 'kryterium': 'Rozpoznanie schematu Bernoullego: $p=0{,}02$ i $q=0{,}98$, albo prawdopodobieństwo jednego ze składników.'}],
   uwagi=['Przyjęcie $p=0{,}2$ i $q=0{,}8$ i konsekwentne rozwiązanie do końca: 2 pkt.'], odpowiedz='$0{,}977$',
   hint=['Ile jest prób i jakie jest prawdopodobieństwo, że pojedyncza żarówka okaże się wadliwa?', 'Rozważ osobno dwa przypadki: ani jednej wadliwej żarówki i dokładnie jedna. W drugim uwzględnij, która to żarówka.'],
   rozwiazanie='$P=\\binom{12}0(0{,}98)^{12}+\\binom{12}1\\cdot0{,}02\\cdot(0{,}98)^{11}=(0{,}98)^{11}\\cdot(0{,}98+0{,}24)=1{,}22\\cdot(0{,}98)^{11}\\approx0{,}977$.')

tw('4', 3, 'Funkcja $f$ jest określona wzorem\n$$f(x)=\\frac{x^3+2x^2-4}{x}$$\ndla każdej liczby rzeczywistej $x$ różnej od zera. W kartezjańskim układzie współrzędnych $(x,y)$ punkt $P$, o pierwszej współrzędnej równej $2$, należy do wykresu funkcji $f$. Prosta o równaniu $y=ax+b$ jest styczna do wykresu funkcji $f$ w punkcie $P$.\n\n**Oblicz współczynniki $a$ oraz $b$ w równaniu tej stycznej.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wyniki: $a=7$ oraz $b=-8$.'}, {'pkt': 2, 'kryterium': 'Obliczenie współczynnika kierunkowego stycznej: $a=f\'(2)=7$.'},
            {'pkt': 1, 'kryterium': 'Wyznaczenie pochodnej funkcji $f$, np. $f\'(x)=\\frac{(3x^2+4x)x-(x^3+2x^2-4)}{x^2}$ albo $f\'(x)=2x+2+\\frac4{x^2}$.'}],
   uwagi=['Zastosowanie błędnego wzoru na pochodną ilorazu i konsekwentne rozwiązanie do końca: co najwyżej 1 pkt.'], odpowiedz='$a=7$, $b=-8$',
   hint=['Zanim zaczniesz różniczkować, zapisz ułamek jako sumę trzech prostszych składników.', 'Pochodna w punkcie $2$ daje współczynnik $a$. Do obliczenia $b$ potrzebna jest jeszcze wartość $f(2)$.'],
   rozwiazanie='$f(x)=x^2+2x-\\frac4x$, $f\'(x)=2x+2+\\frac4{x^2}$, więc $a=f\'(2)=4+2+1=7$. $f(2)=6$, zatem $6=7\\cdot2+b$ i $b=-8$.')

tw('5', 3, '**Wykaż, że** jeżeli $\\log_32=a$ oraz $\\log_25=b$, to\n$$\\log_{20}24=\\frac{3a+1}{a\\cdot(2+b)}.$$',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Przekształcenie wyrażenia $\\frac{3\\log_32+1}{\\log_32\\cdot(2+\\log_25)}$ lub $\\log_{20}24$ do postaci, z której tezę daje jedno zastosowanie wzoru na logarytm iloczynu, logarytm potęgi albo zamianę podstawy.'},
            {'pkt': 1, 'kryterium': 'Zastosowanie wzoru na zamianę podstawy lub na logarytm iloczynu, np. $\\log_{20}24=\\frac{\\log_224}{\\log_220}$ albo $2+\\log_25=\\log_2(4\\cdot5)$.'}],
   odpowiedz='dowód', hint=['Jaka podstawa logarytmu łączy oba dane? Przejdź do niej w wyrażeniu $\\log_{20}24$.', 'Zapisz $24$ i $20$ jako iloczyny z potęgami dwójki. Liczbę $\\log_23$ wyrazisz przez $a$.'],
   rozwiazanie='$\\log_{20}24=\\frac{\\log_2(2^3\\cdot3)}{\\log_2(2^2\\cdot5)}=\\frac{3+\\log_23}{2+\\log_25}=\\frac{3+\\frac1a}{2+b}=\\frac{3a+1}{a(2+b)}$.')

tw('6', 3, 'Rozważamy wszystkie liczby naturalne, w których zapisie dziesiętnym nie powtarza się jakakolwiek cyfra oraz dokładnie dwie cyfry są nieparzyste i dokładnie trzy cyfry są parzyste.\n\n**Oblicz, ile jest wszystkich takich liczb.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $10\\,560$.'}, {'pkt': 2, 'kryterium': 'Obliczenie wszystkich ciągów pięciu cyfr spełniających warunki zadania (także zaczynających się od zera) oraz zapisanie, ile z nich zaczyna się od zera, albo inny pełny podział na przypadki.'},
            {'pkt': 1, 'kryterium': 'Liczba ciągów wraz z tymi, które zaczynają się od zera: $\\binom52\\cdot\\binom53\\cdot5!$, albo liczba ciągów zaczynających się od zera: $\\binom52\\cdot\\binom42\\cdot4!$.'}],
   uwagi=['Rozpatrywanie liczb innych niż pięciocyfrowe: 0 pkt.'], odpowiedz='$10\\,560$',
   hint=['Ile cyfr ma każda z tych liczb? Rozdziel zadanie na wybór cyfr i ustawienie ich w kolejności.', 'Od wszystkich ustawień odejmij te, w których zero stoi na pierwszym miejscu. Ile cyfr parzystych trzeba wtedy jeszcze dobrać?'],
   rozwiazanie='Wszystkich ustawień: $\\binom52\\cdot\\binom53\\cdot5!=10\\cdot10\\cdot120=12\\,000$. Z zerem na początku: $\\binom52\\cdot\\binom42\\cdot4!=10\\cdot6\\cdot24=1440$. Liczb jest $12\\,000-1440=10\\,560$.')

tw('7', 4, 'Trzywyrazowy ciąg $(x,y,z)$ jest geometryczny i rosnący. Suma wyrazów tego ciągu jest równa $114$. Liczby $x$, $y$ oraz $z$ są – odpowiednio – pierwszym, drugim oraz dziewiątym wyrazem ciągu arytmetycznego $(a_n)$, określonego dla każdej liczby naturalnej $n\\ge1$.\n\n**Oblicz $x$, $y$ oraz $z$.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $x=2$, $y=14$, $z=98$.'}, {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą, np. $(38-2r)^2=(38-3r)(38+5r)$, albo związek $r=6x$.'},
            {'pkt': 2, 'kryterium': 'Zapisanie trzech wyrazów za pomocą jednej zmiennej, np. $x=38-3r$, $y=38-2r$, $z=38+5r$, albo pełny układ równań.'},
            {'pkt': 1, 'kryterium': 'Jedno równanie wynikające z własności ciągu arytmetycznego lub geometrycznego, np. $x+(x+r)+(x+8r)=114$ albo $y^2=xz$.'}],
   uwagi=['Podzielenie równania przez wyrażenie z niewiadomą bez zapisu, że jest ono różne od zera: co najwyżej 3 pkt.'], odpowiedz='$x=2$, $y=14$, $z=98$',
   hint=['Zapisz $y$ i $z$ za pomocą $x$ oraz różnicy $r$ ciągu arytmetycznego. Ile różnic dzieli pierwszy wyraz od dziewiątego?', 'Suma pozwala wyznaczyć $x$ za pomocą $r$. Potem wykorzystaj związek między wyrazami ciągu geometrycznego.'],
   rozwiazanie='$3x+9r=114$, więc $x=38-3r$, $y=38-2r$, $z=38+5r$. Z $y^2=xz$: $(38-2r)^2=(38-3r)(38+5r)$, czyli $19r^2-228r=0$, $r=0$ lub $r=12$. Ciąg jest rosnący, więc $r=12$ i $(x,y,z)=(2,14,98)$.')

tw('8', 4, 'Dany jest trójkąt $ABC$, który nie jest równoramienny. W tym trójkącie miara kąta $BAC$ jest dwa razy większa od miary kąta $ACB$.\n\n**Wykaż, że** długości boków tego trójkąta spełniają warunek\n$$|BC|^2=|AB|^2+|AB|\\cdot|AC|.$$',
   schemat=[{'pkt': 4, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 3, 'kryterium': 'W sposobie z dwusieczną $AD$: długości $|BD|=\\frac{|AB|^2}{|BC|}$ oraz $|CD|=\\frac{|AB|\\cdot|AC|}{|BC|}$ albo równoważne związki. W sposobie z punktem $E$: $\\frac{|BC|}{|AB|}=\\frac{|EB|}{|BC|}$.'},
            {'pkt': 2, 'kryterium': 'Jeden z tych związków (sposób z dwusieczną) albo podobieństwo trójkątów $EBC$ i $CBA$ (sposób z punktem $E$).'},
            {'pkt': 1, 'kryterium': 'Podobieństwo trójkątów $ABD$ i $CBA$, gdzie $AD$ jest dwusieczną, albo wyznaczenie na prostej $BA$ punktu $E$, dla którego $A$ leży między $B$ i $E$ oraz $|AE|=|AC|$.'}],
   uwagi=['Pełną liczbę punktów można otrzymać także za rozumowanie z twierdzeniem sinusów lub inną poprawną metodą.'], odpowiedz='dowód',
   hint=['Podziel większy kąt na połowy dwusieczną $AD$. Które kąty na rysunku są teraz równe?', 'Trójkąt $ADC$ jest równoramienny, a trójkąty $ABD$ i $CBA$ są podobne. Wyraź $|BD|$ i $|DC|$ przez boki trójkąta $ABC$ i dodaj.'],
   rozwiazanie='Niech $|\\sphericalangle ACB|=\\gamma$, a $AD$ będzie dwusieczną kąta $BAC$. Wtedy $|\\sphericalangle BAD|=|\\sphericalangle DAC|=\\gamma$, więc $|AD|=|DC|$. Trójkąty $ABD$ i $CBA$ są podobne (wspólny kąt przy $B$, kąty $\\gamma$), stąd $\\frac{|BD|}{|AB|}=\\frac{|AB|}{|BC|}$ i $\\frac{|AD|}{|AC|}=\\frac{|AB|}{|BC|}$. Zatem $|BC|=|BD|+|DC|=\\frac{|AB|^2+|AB|\\cdot|AC|}{|BC|}$, czyli $|BC|^2=|AB|^2+|AB|\\cdot|AC|$.')

tw('9', 4, 'Dany jest kwadrat $ABCD$ o boku długości $a$. Punkt $E$ leży na boku $CD$ i $|CE|=2\\cdot|DE|$. Przekątna $BD$ dzieli trójkąt $ACE$ na dwie figury: $AGF$ oraz $CEFG$ (zobacz rysunek).\n\n**Oblicz pola figur $AGF$ oraz $CEFG$.** ' + Z, rysunek=fig9(),
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wyniki: $P_{AGF}=\\frac18a^2$ oraz $P_{CEFG}=\\frac5{24}a^2$.'}, {'pkt': 3, 'kryterium': 'Obliczenie jednego z tych pól.'},
            {'pkt': 2, 'kryterium': 'Długość jednego z odcinków $FG$, $DF$, $AF$, $FE$, $BF$, np. $|FG|=\\frac{a\\sqrt2}4$, albo współrzędne punktów $E$ i $F$, albo układ równań pozwalający obliczyć pole trójkąta $AGF$.'},
            {'pkt': 1, 'kryterium': 'Podobieństwo trójkątów $ABF$ i $EDF$ w skali $3:1$ albo uzasadniony stosunek, np. $|BF|:|FD|=3:1$.'}],
   odpowiedz='$P_{AGF}=\\frac18a^2$, $P_{CEFG}=\\frac5{24}a^2$',
   hint=['W jakim stosunku punkt $F$ dzieli przekątną $BD$? Poszukaj pary trójkątów podobnych z wierzchołkiem $F$.', 'Przekątne kwadratu są prostopadłe, więc łatwo obliczysz pole trójkąta $AGF$. Potem porównaj je z polem całego trójkąta $ACE$.'],
   rozwiazanie='$|DE|=\\frac a3$, $\\triangle ABF\\sim\\triangle EDF$ w skali $3:1$, więc $|DF|=\\frac14|BD|=\\frac{a\\sqrt2}4$ i $|FG|=\\frac{a\\sqrt2}2-\\frac{a\\sqrt2}4=\\frac{a\\sqrt2}4$. $P_{AGF}=\\frac12\\cdot\\frac{a\\sqrt2}2\\cdot\\frac{a\\sqrt2}4=\\frac{a^2}8$. $P_{ACE}=\\frac12\\cdot\\frac{2a}3\\cdot a=\\frac{a^2}3$, więc $P_{CEFG}=\\frac{a^2}3-\\frac{a^2}8=\\frac{5a^2}{24}$.')

tw('10', 5, '**Rozwiąż równanie**\n$$\\sin(4x)+\\sin(2x)=1-4\\cos^2x$$\n**w zbiorze $[0,2\\pi]$.** ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawna metoda i wynik: $\\frac\\pi3,\\ \\frac{2\\pi}3,\\ \\frac{3\\pi}4,\\ \\frac{4\\pi}3,\\ \\frac{5\\pi}3,\\ \\frac{7\\pi}4$.'},
            {'pkt': 4, 'kryterium': 'Alternatywa $\\sin(2x)+1=0$ lub $2\\cos(2x)+1=0$ i rozwiązanie jednego z równań w zbiorze $[0,2\\pi]$ (albo obu w zbiorze liczb rzeczywistych).'},
            {'pkt': 3, 'kryterium': 'Postać iloczynowa, np. $[\\sin(2x)+1]\\cdot[2\\cos(2x)+1]=0$.'}, {'pkt': 2, 'kryterium': 'Postać $\\sin(2x)\\cdot(2\\cos(2x)+1)=-(2\\cos(2x)+1)$ lub równoważna.'},
            {'pkt': 1, 'kryterium': 'Zastosowanie wzoru na sinus lub cosinus podwojonego kąta albo na sumę sinusów.'}],
   uwagi=['Podzielenie równania przez wyrażenie z niewiadomą bez rozważenia, kiedy jest ono równe zeru: co najwyżej 3 pkt.'],
   odpowiedz='$x\\in\\left\\{\\frac\\pi3,\\frac{2\\pi}3,\\frac{3\\pi}4,\\frac{4\\pi}3,\\frac{5\\pi}3,\\frac{7\\pi}4\\right\\}$',
   hint=['Po lewej stronie wyłącz $\\sin(2x)$ przed nawias, gdy rozpiszesz $\\sin(4x)$. Prawą stronę zapisz za pomocą $\\cos(2x)$.', 'Prawa strona jest równa $-(2\\cos(2x)+1)$. Przenieś ją na lewą i zapisz równanie w postaci iloczynu.'],
   rozwiazanie='$2\\sin(2x)\\cos(2x)+\\sin(2x)=1-2(1+\\cos(2x))$, czyli $(\\sin(2x)+1)(2\\cos(2x)+1)=0$. Z $\\sin(2x)=-1$: $x=\\frac{3\\pi}4,\\frac{7\\pi}4$. Z $\\cos(2x)=-\\frac12$: $x=\\frac\\pi3,\\frac{2\\pi}3,\\frac{4\\pi}3,\\frac{5\\pi}3$.')

tw('11', 5, 'W kartezjańskim układzie współrzędnych $(x,y)$ środek $S$ okręgu o promieniu $3$ leży na prostej o równaniu $y=2x-1$. Przez punkt $A=(1,1)$, którego odległość od punktu $S$ jest większa od $3$, poprowadzono dwie proste styczne do tego okręgu w punktach – odpowiednio – $B$ i $C$. Pole czworokąta $ABSC$ jest równe $18$.\n\n**Oblicz współrzędne punktu $S$. Rozważ wszystkie przypadki.** ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawna metoda i wynik: $S=(4,7)$ oraz $S=(-2,-5)$.'}, {'pkt': 4, 'kryterium': 'Obie pierwsze współrzędne: $4$ i $-2$, albo obie współrzędne punktu $S$ tylko w jednym przypadku.'},
            {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą, np. $(x_S-1)^2+(2x_S-1-1)^2=45$.'}, {'pkt': 2, 'kryterium': 'Długość odcinka stycznej $|AB|=6$ albo odległość $|AS|=3\\sqrt5$.'},
            {'pkt': 1, 'kryterium': 'Zapis $S=(x,2x-1)$ albo równanie $18=2\\cdot\\frac12\\cdot|AB|\\cdot3$.'}],
   uwagi=['Pominięcie współczynnika $\\frac12$ we wzorze na pole trójkąta lub deltoidu traktuje się jako błąd rachunkowy.', 'Rozwiązanie doprowadzone do końca z więcej niż dwoma punktami $S$: co najwyżej 4 pkt.'], odpowiedz='$S=(4,7)$ lub $S=(-2,-5)$',
   hint=['Narysuj odcinek $AS$. Na jakie dwa trójkąty dzieli on czworokąt i gdzie są w nich kąty proste?', 'Połowa pola czworokąta to pole trójkąta $ABS$ o przyprostokątnych $|AB|$ i $3$. Stąd obliczysz $|AS|$, a potem współrzędne punktu $S$ na danej prostej.'],
   rozwiazanie='$18=2\\cdot\\frac12\\cdot|AB|\\cdot3$, więc $|AB|=6$ i $|AS|^2=36+9=45$. Dla $S=(x,2x-1)$: $(x-1)^2+(2x-2)^2=45$, czyli $5(x-1)^2=45$, $x=4$ lub $x=-2$. Stąd $S=(4,7)$ lub $S=(-2,-5)$.')

tw('12', 6, '**Wyznacz wszystkie wartości parametru $m$, dla których równanie**\n$$x^2-(2m+1)\\cdot x+2m^2-m-1=0$$\n**ma dwa różne rozwiązania rzeczywiste $x_1$, $x_2$ spełniające warunek**\n$$\\begin{aligned}&x_1^3+x_2^3+x_1\\cdot x_2\\cdot(3x_1+3x_2-4)\\\\&\\quad\\le12m+6 .\\end{aligned}$$\n' + Z,
   schemat=[{'pkt': 6, 'kryterium': 'Poprawna metoda i wynik: $m\\in\\left(-\\frac12,\\frac12\\right]$. Punkty przyznaje się za trzy etapy, opisane w uwagach.'},
            {'pkt': 5, 'kryterium': 'Rozwiązanie obu warunków: $m\\in\\left(-\\frac12,\\frac52\\right)$ oraz $m\\le\\frac12$, bez poprawnej części wspólnej.'},
            {'pkt': 4, 'kryterium': 'Warunek $\\Delta\\gt0$ rozwiązany, a drugi warunek w postaci iloczynowej, np. $(2m-1)(2m+1)^2\\le0$.'},
            {'pkt': 3, 'kryterium': 'Warunek $\\Delta\\gt0$ rozwiązany, a drugi zapisany jako nierówność z jedną niewiadomą: $(2m+1)^3-4(2m^2-m-1)\\le12m+6$.'},
            {'pkt': 2, 'kryterium': 'Warunek $\\Delta\\gt0$ rozwiązany, a drugi przekształcony do postaci $(x_1+x_2)^3-4x_1x_2\\le12m+6$.'},
            {'pkt': 1, 'kryterium': 'Rozwiązanie nierówności $\\Delta\\gt0$ albo przekształcenie drugiego warunku do postaci $(x_1+x_2)^3-4x_1x_2\\le12m+6$.'}],
   uwagi=['Etap I, warunek $\\Delta\\gt0$: 1 pkt. Etap II, drugi warunek: do 4 pkt. Etap III, część wspólna: 1 pkt.', 'Rozwiązywanie warunku $\\Delta\\ge0$ zamiast $\\Delta\\gt0$: 0 pkt za etap I.'], odpowiedz='$m\\in\\left(-\\frac12,\\frac12\\right]$',
   hint=['Zacznij od warunku na dwa różne rozwiązania. W drugiej nierówności wymnóż nawias i poszukaj wzoru na sześcian sumy.', 'Wyraź lewą stronę przez $x_1+x_2$ oraz $x_1x_2$ i zastosuj wzory Viète’a. Otrzymany wielomian trzeciego stopnia rozłożysz przez grupowanie.'],
   rozwiazanie='$\\Delta=(2m+1)^2-4(2m^2-m-1)=-4m^2+8m+5=-(2m+1)(2m-5)\\gt0$ dla $m\\in\\left(-\\frac12,\\frac52\\right)$. Drugi warunek: $(x_1+x_2)^3-4x_1x_2\\le12m+6$, czyli $(2m+1)^3-4(2m^2-m-1)\\le12m+6$, $8m^3+4m^2-2m-1\\le0$, $(2m-1)(2m+1)^2\\le0$, więc $m\\le\\frac12$. Część wspólna: $m\\in\\left(-\\frac12,\\frac12\\right]$.')

W13 = 'Rozważamy wszystkie graniastosłupy prawidłowe czworokątne o objętości $1728$, których krawędź podstawy ma długość nie większą niż $9$.'
tw('13.1', 2, '**Wykaż, że** pole $P$ powierzchni całkowitej graniastosłupa w zależności od długości $a$ krawędzi podstawy graniastosłupa jest określone wzorem\n$$P(a)=2a^2+\\frac{6912}a.$$', wstep=W13,
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 1, 'kryterium': 'Wyznaczenie wysokości graniastosłupa w zależności od $a$: $H=\\frac{1728}{a^2}$.'}],
   uwagi=['Rozważanie innej bryły albo rozumowanie tylko dla $a=9$: 0 pkt.'], odpowiedz='dowód',
   hint=['We wzorze na pole nie ma wysokości. Z jakiej danej można ją wyrazić przez $a$?', 'Zsumuj pola wszystkich ścian: dwóch kwadratów i czterech prostokątów. Wstaw wyznaczoną wysokość.'],
   rozwiazanie='$a^2\\cdot H=1728$, więc $H=\\frac{1728}{a^2}$. $P=2a^2+4aH=2a^2+4a\\cdot\\frac{1728}{a^2}=2a^2+\\frac{6912}a$.')
tw('13.2', 4, 'Pole $P$ powierzchni całkowitej graniastosłupa w zależności od długości $a$ krawędzi podstawy graniastosłupa jest określone wzorem\n$$P(a)=2a^2+\\frac{6912}a$$\ndla $a\\in(0,9]$.\n\n**Wyznacz długość krawędzi podstawy tego z rozważanych graniastosłupów, którego pole powierzchni całkowitej jest najmniejsze. Oblicz to najmniejsze pole.** ' + Z, wstep=W13,
   schemat=[{'pkt': 4, 'kryterium': 'Uzasadnienie, że $P$ przyjmuje wartość najmniejszą dla $a=9$, i obliczenie tej wartości: $930$.'},
            {'pkt': 3, 'kryterium': 'Uzasadnienie (np. monotoniczność), że wartość najmniejsza jest dla $a=9$, albo zapisanie bez uzasadnienia, że jest ona dla $a=9$, i obliczenie $P(9)$.'},
            {'pkt': 2, 'kryterium': 'Rozwiązanie równania $P\'(a)=0$: $a=12$.'}, {'pkt': 1, 'kryterium': 'Pochodna: $P\'(a)=4a-\\frac{6912}{a^2}$.'}], odpowiedz='$a=9$, $P=930$',
   hint=['Wyznacz miejsce zerowe pochodnej i porównaj je z dziedziną funkcji $P$.', 'Określ znak pochodnej w przedziale $(0,9]$. Czy funkcja jest w nim rosnąca, czy malejąca?'],
   rozwiazanie='$P\'(a)=4a-\\frac{6912}{a^2}=\\frac{4(a^3-1728)}{a^2}$. $P\'(a)=0$ dla $a=12\\gt9$, więc $P\'(a)\\lt0$ w całym przedziale $(0,9]$ i $P$ jest w nim malejąca. Najmniejsza wartość: $P(9)=2\\cdot81+\\frac{6912}9=162+768=930$.')

# ---------- kontrola rachunków ----------
near = lambda a, b, e=1e-9: math.isclose(a, b, rel_tol=e, abs_tol=e)
pi = math.pi
assert 80 * Fr(9, 16) + 20 == 65 and near(80 * (9 / 16) ** 1.5 + 20, 53.75) and round(53.75) == 54
assert all(near((27 - x ** 3) / (x - 3) ** 2, (x * x + 3 * x + 9) / (3 - x), 1e-6) for x in (2.5, 2.9, 2.99)) and (27 - 2.999 ** 3) / .001 ** 2 > 1e4
assert round(.98 ** 12 + 12 * .02 * .98 ** 11, 3) == .977 and near(.98 ** 12 + .24 * .98 ** 11, 1.22 * .98 ** 11)
f4 = lambda x: (x ** 3 + 2 * x * x - 4) / x; assert near((f4(2 + 1e-5) - f4(2 - 1e-5)) / 2e-5, 7, 1e-7) and f4(2) == 6 == 7 * 2 - 8
la, lb = math.log(2, 3), math.log(5, 2); assert near(math.log(24, 20), (3 * la + 1) / (la * (2 + lb)))
assert sum(len(set(c)) == 5 and sum(int(d) % 2 for d in c) == 2 for c in (str(n) for n in range(10000, 100000))) == 10560
assert [(x, x + r, x + 8 * r) for r in range(1, 60) for x in (38 - 3 * r,) if (x + r) ** 2 == x * (x + 8 * r)] == [(2, 14, 98)]
for g in (20, 25, 40, 50):
    ab, bc, ac = (math.sin(math.radians(v)) for v in (g, 2 * g, 180 - 3 * g)); assert near(bc ** 2, ab ** 2 + ab * ac)
sh = lambda *p: abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2
F_, G_ = (Fr(1, 4), Fr(3, 4)), (Fr(1, 2), Fr(1, 2)); assert F_[1] == 3 * F_[0] and sum(F_) == 1 and sh((0, 0), G_, F_) == Fr(1, 8) and sh((1, 1), (Fr(1, 3), 1), F_, G_) == Fr(5, 24)
g10 = lambda x: math.sin(4 * x) + math.sin(2 * x) - 1 + 4 * math.cos(x) ** 2
S10 = [pi / 3, 2 * pi / 3, 3 * pi / 4, 4 * pi / 3, 5 * pi / 3, 7 * pi / 4]; assert all(near(g10(x), 0) for x in S10)
assert all(near(g10(x), (math.sin(2 * x) + 1) * (2 * math.cos(2 * x) + 1)) for x in (.1, .7, 2, 5))
for S in ((4, 7), (-2, -5)): d2 = (S[0] - 1) ** 2 + (S[1] - 1) ** 2; assert S[1] == 2 * S[0] - 1 and d2 == 45 and near(math.sqrt(d2 - 9) * 3, 18)
for i in range(-160, 161):
    m = i / 16; s_, p_ = 2 * m + 1, 2 * m * m - m - 1; D = s_ * s_ - 4 * p_; ok = False
    if D > 0:
        x1, x2 = (s_ - math.sqrt(D)) / 2, (s_ + math.sqrt(D)) / 2; ok = x1 ** 3 + x2 ** 3 + x1 * x2 * (3 * x1 + 3 * x2 - 4) <= 12 * m + 6 + 1e-9
    assert ok == (-.5 < m <= .5), m
P13 = lambda a: 2 * a * a + Fr(6912) / a
assert all(2 * a * a + 4 * a * Fr(1728, a * a) == P13(a) for a in (3, 7, 9)) and 12 ** 3 == 1728 and P13(9) == 930 and all(P13(Fr(i, 10)) > 930 for i in range(1, 90))
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(z['pkt'] == A.orig[n]['pkt'] for n, z in B.items()) and sum(z['pkt'] for z in A.B) == 50

A.zapisz()
