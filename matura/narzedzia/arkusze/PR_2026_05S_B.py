#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza PR maj 2026 (formuła 2015) → dopisywane do matura/data/arkusze/PR-2026-05S.json
(sufiks -B). Ta sama struktura i wymagania co oryginał, inne liczby lub konfiguracja. Zadania wspólne z arkuszem PR-2026-05
mają tu inne bliźniaki niż w PR_2026_05_B.py, żeby uczeń nie dostał dwa razy tego samego. Wyniki sprawdzone rachunkiem (asercje;
prawdopodobieństwo z zad. 6 – przeglądem wszystkich permutacji)."""
import itertools, math
from fractions import Fraction as Fr
from wspolne import Blizniaki, luka
from rysunki import Svg

B = Blizniaki('PR-2026-05S', 'matura PR formuła 2015, maj 2026')
tw = B.tw


def fig8():
    s = Svg(260, 250); o, a = (30, 220), 190
    P = lambda x, y: (o[0] + x * a, o[1] - y * a)
    A_, B_, C, D = P(0, 0), P(1, 0), P(1, 1), P(0, 1); K, L, M = P(.5, 0), P(1, .5), P(1, .25)
    Pp, Q = P(.4, .2), P(.8, .4)
    s.poly([A_, B_, C, D]); s.line(D, K); s.line(K, M); s.line(D, M); s.line(A_, L)
    s.dot(Pp, r=2.2); s.dot(Q, r=2.2)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B_, 'B', 10, 14), (C, 'C', 10, -4), (D, 'D', -10, -4), (K, 'K', 0, 16), (L, 'L', 12, 4), (M, 'M', 12, 6), (Pp, 'P', -4, 18), (Q, 'Q', -6, -8)):
        s.text((p[0] + dx, p[1] + dy), n_)
    s.text((o[0] - 12, o[1] - a / 2), 'a')
    return s.svg()


def quad14():
    """Czworokąt dwuśrodkowy: |AB| = 10, |AD| = 12, kąt BAD = 120°, |BC| = 18, |CD| = 20."""
    Ar, Br = (0.0, 0.0), (10.0, 0.0); Dr = (12 * math.cos(2 * math.pi / 3), 12 * math.sin(2 * math.pi / 3))
    d = math.dist(Br, Dr); aa = (18 ** 2 - 20 ** 2 + d * d) / (2 * d); h = math.sqrt(18 ** 2 - aa * aa)
    ex = ((Dr[0] - Br[0]) / d, (Dr[1] - Br[1]) / d); Cr = (Br[0] + aa * ex[0] + h * ex[1], Br[1] + aa * ex[1] - h * ex[0])
    return Ar, Br, Cr, Dr


def circum(p, q, r):
    ax, ay, bx, by, cx, cy = *p, *q, *r
    dd = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax ** 2 + ay ** 2) * (by - cy) + (bx ** 2 + by ** 2) * (cy - ay) + (cx ** 2 + cy ** 2) * (ay - by)) / dd
    uy = ((ax ** 2 + ay ** 2) * (cx - bx) + (bx ** 2 + by ** 2) * (ax - cx) + (cx ** 2 + cy ** 2) * (bx - ax)) / dd
    return (ux, uy), math.dist((ux, uy), p)


def fig14():
    Ar, Br, Cr, Dr = quad14(); U, R = circum(Ar, Br, Dr)
    r = 4 * math.sqrt(3); I = (8 * math.cos(math.pi / 3), 8 * math.sin(math.pi / 3))
    k = 9.5; o = (150, 268)
    P = lambda p: (o[0] + p[0] * k, o[1] - p[1] * k)
    s = Svg(330, 300)
    s.circle(P(U), R * k); s.circle(P(I), r * k); s.poly([P(Ar), P(Br), P(Cr), P(Dr)])
    s.angle(P(Ar), P(Br), P(Dr), r=20, label='120°', lr=34)
    for p, n_, dx, dy in ((Ar, 'A', -14, 14), (Br, 'B', 8, 16), (Cr, 'C', 12, 0), (Dr, 'D', -12, -2)):
        q = P(p); s.text((q[0] + dx, q[1] + dy), n_)
    q1, q2 = P(Ar), P(Br); s.text(((q1[0] + q2[0]) / 2, q1[1] + 16), '10', italic=False)
    q2 = P(Dr); s.text(((q1[0] + q2[0]) / 2 - 14, (q1[1] + q2[1]) / 2 + 4), '12', italic=False)
    return s.svg()


def fig15():
    s = Svg(300, 230); k = 50; x, h = 2 * math.sqrt(3), 3; o = (150, 200)
    P = lambda a, b: (o[0] + a * k, o[1] - b * k)
    s.poly([P(-x / 2, 0), P(x / 2, 0), P(0, h)]); s.circle(P(0, 1), k, fill='#e6e6e6')
    s.line(P(-1, 1), P(1, 1), dash=True, w=1); s.text((o[0], P(0, 1)[1] - 6), '2 m', italic=False, size=12)
    s.text((o[0], o[1] + 18), 'x')
    return s.svg()


tw('1', 1, 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=x^2-3$. W układzie współrzędnych $(x,y)$ styczna do wykresu tej funkcji w punkcie $(1,-2)$ przecina oś $Ox$ w punkcie',
   opcje={'A': '$(-2,0)$', 'B': '$(1,0)$', 'C': '$(2,0)$', 'D': '$(3,0)$'}, poprawna='C',
   bledy={'A': 'Styczna ma równanie $y=2x-4$; wynik $-2$ to błąd znaku przy rozwiązywaniu równania $2x-4=0$.', 'B': 'To rzut punktu styczności na oś $Ox$, a nie punkt przecięcia stycznej z tą osią.',
          'D': 'Współczynnik kierunkowy stycznej to $f\'(1)=2$, a nie $1$.'},
   hint=['Współczynnik kierunkowy stycznej w $x_0$ to $f\'(x_0)$.', '$f\'(x)=2x$; styczna: $y=f\'(1)(x-1)-2$.'],
   rozwiazanie='$f\'(1)=2$, styczna $y=2(x-1)-2=2x-4$; dla $y=0$: $x=2$, więc punkt $(2,0)$.')

tw('2', 1, 'Ciąg geometryczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Iloraz tego ciągu jest równy $\\left(-\\frac12\\right)$, a suma wszystkich wyrazów tego ciągu jest równa $4$.\n\nPierwszy wyraz tego ciągu jest równy',
   opcje={'A': '$2$', 'B': '$\\tfrac83$', 'C': '$6$', 'D': '$(-2)$'}, poprawna='C',
   bledy={'A': 'Przyjęto $1-q=\\tfrac12$, a tymczasem $1-\\left(-\\tfrac12\\right)=\\tfrac32$.', 'B': 'Podzielono przez $1-q$ zamiast pomnożyć: $a_1=S(1-q)$.',
          'D': 'Pomnożono sumę przez iloraz $q$ zamiast przez $1-q$.'},
   hint=['Suma szeregu geometrycznego ($|q|<1$): $S=\\dfrac{a_1}{1-q}$.', '$1-q=1+\\tfrac12=\\tfrac32$.'],
   rozwiazanie='$4=\\dfrac{a_1}{3/2}\\Rightarrow a_1=4\\cdot\\tfrac32=6$.')

tw('3', 1, 'Najmniejszą liczbą naturalną $n$ spełniającą nierówność\n$$\\left|\\frac{3n+1}{2n-1}-\\frac32\\right|<\\frac{1}{50}$$\njest',
   opcje={'A': '$14$', 'B': '$63$', 'C': '$64$', 'D': '$126$'}, poprawna='C',
   bledy={'A': 'Zgubiono licznik: różnica jest równa $\\tfrac{5}{2(2n-1)}$, a nie $\\tfrac{1}{2(2n-1)}$.', 'B': 'Dla $n=63$: $4n-2=250$, a nierówność jest ostra, więc nie zachodzi.',
          'D': 'Zgubiono czynnik $2$ w mianowniku: różnica to $\\tfrac{5}{2(2n-1)}$.'},
   hint=['Sprowadź różnicę do wspólnego mianownika: wyjdzie $\\dfrac{5}{2(2n-1)}$.', '$\\dfrac{5}{4n-2}<\\dfrac1{50}\\Leftrightarrow4n-2>250$.'],
   rozwiazanie='$\\left|\\dfrac{2(3n+1)-3(2n-1)}{2(2n-1)}\\right|=\\dfrac{5}{4n-2}<\\dfrac1{50}\\Leftrightarrow4n>252\\Leftrightarrow n>63$. Najmniejsza: $n=64$.')

tw('4', 1, 'Liczby $x$ oraz $y$ są takimi dodatnimi liczbami rzeczywistymi, że $x\\cdot y\\ne1$ i $x\\ne1$ oraz $\\log_{x\\cdot y}y=2027$.\n\nLiczba $\\log_x(x\\cdot y)$ jest równa',
   opcje={'A': '$(-2026)$', 'B': '$\\tfrac1{2026}$', 'C': '$\\left(-\\tfrac1{2026}\\right)$', 'D': '$2026$'}, poprawna='C',
   bledy={'A': 'Odwrócony wynik: $\\log_x(xy)=\\tfrac{1}{\\log_{xy}x}$, a $\\log_{xy}x=1-2027$.', 'B': 'Znak: $\\log_{xy}x=1-2027=-2026<0$.',
          'D': '$\\log_{xy}x+\\log_{xy}y=1$, więc $\\log_{xy}x=-2026$, a szukana liczba to odwrotność tej wartości.'},
   hint=['$\\log_{xy}x+\\log_{xy}y=\\log_{xy}(xy)=1$.', '$\\log_x(xy)=\\dfrac{1}{\\log_{xy}x}$.'],
   rozwiazanie='$\\log_{xy}x=1-2027=-2026$, więc $\\log_x(xy)=\\dfrac{1}{-2026}$.')

tw('5', 2, 'Ciąg $(a_n)$ jest określony wzorem rekurencyjnym\n$$\\begin{cases}a_1=\\sqrt3\\\\ a_{n+1}=\\dfrac{6}{a_n}\\end{cases}\\quad\\text{dla każdej liczby naturalnej } n\\ge1.$$\n**Oblicz piętnasty wyraz tego ciągu.** Wpisz kolejno pierwszą, drugą oraz trzecią cyfrę po przecinku nieskończonego rozwinięcia dziesiętnego otrzymanego wyniku.',
   luki=[luka('Trzy cyfry po przecinku:', '732', '732', '1,732')],
   bledy_luk={'1': {'464': 'To cyfry liczby $2\\sqrt3\\approx3{,}464$, czyli wyrazów o numerach parzystych; $a_{15}$ ma numer nieparzysty.', '3,464': 'Sprawdź: wyrazy o numerach nieparzystych są równe $\\sqrt3$.'}},
   schemat=[{'pkt': 2, 'kryterium': 'Poprawne cyfry: $7$, $3$, $2$ ($a_{15}=\\sqrt3\\approx1{,}732$).'}],
   hint=['Oblicz kilka pierwszych wyrazów: $a_2=\\tfrac{6}{\\sqrt3}=2\\sqrt3$, $a_3=\\ldots$', 'Ciąg jest okresowy: wyrazy o numerach nieparzystych są równe $\\sqrt3$, o parzystych $2\\sqrt3$.'],
   rozwiazanie='$a_1=\\sqrt3$, $a_2=2\\sqrt3$, $a_3=\\sqrt3$, … – wyrazy o numerach nieparzystych są równe $\\sqrt3\\approx1{,}7320$. Cyfry: $7$, $3$, $2$.')

tw('6', 3, 'Ze zbioru siedmiu liczb $\\{1,2,3,4,5,6,7\\}$ losujemy bez zwracania siedem razy po jednej liczbie. Wylosowane liczby ustawiamy w ciąg zgodnie z kolejnością losowania.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że wylosowane liczby utworzą ciąg, w którym iloczyn każdych trzech kolejnych wyrazów będzie liczbą podzielną przez $3$. Wynik podaj w postaci nieskracalnego ułamka zwykłego.**',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $P(A)=\\tfrac{1}{7}$.'},
            {'pkt': 2, 'kryterium': 'Wyznaczenie trzech możliwych par miejsc dla liczb $3$ i $6$: $\\{2,5\\}$, $\\{3,5\\}$, $\\{3,6\\}$, oraz $|\\Omega|=7!$.'},
            {'pkt': 1, 'kryterium': 'Zapis $|\\Omega|=7!$ albo stwierdzenie, że każda trójka kolejnych wyrazów musi zawierać $3$ lub $6$.'}],
   odpowiedz='$\\frac17$', hint=['Iloczyn jest podzielny przez $3$ tylko wtedy, gdy wśród trzech liczb jest $3$ lub $6$.', 'Jeśli $3$ i $6$ stoją na miejscach $p<q$, to $p\\le3$, $q\\ge5$ i $q-p\\le3$. Wypisz takie pary.'],
   rozwiazanie='$|\\Omega|=7!$. Wielokrotności $3$ to tylko $3$ i $6$; każda z pięciu trójek kolejnych miejsc musi zawierać jedną z nich. Dla miejsc $p<q$: $p\\le3$, $q\\ge5$, $q-p\\le3$, więc $\\{p,q\\}\\in\\{\\{2,5\\},\\{3,5\\},\\{3,6\\}\\}$. $|A|=3\\cdot2\\cdot5!=720$, $P(A)=\\dfrac{720}{5040}=\\dfrac17$.')

tw('7', 3, '**Wykaż, że dla każdej dodatniej liczby rzeczywistej $x$ i dla każdej dodatniej liczby rzeczywistej $y$ prawdziwa jest nierówność**\n$$\\frac xy+\\frac yx\\le\\frac{x^2}{y^2}+\\frac{y^2}{x^2}$$',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie, np. doprowadzenie do $(x-y)^2(x^2+xy+y^2)\\ge0$ z uzasadnieniem.'},
            {'pkt': 2, 'kryterium': 'Doprowadzenie do postaci $x^4+y^4-x^3y-xy^3\\ge0$ i rozkład na czynniki (bez pełnego uzasadnienia).'},
            {'pkt': 1, 'kryterium': 'Pomnożenie przez $x^2y^2>0$: $x^3y+xy^3\\le x^4+y^4$.'}],
   odpowiedz='dowód', hint=['Pomnóż obie strony przez $x^2y^2>0$.', '$x^4-x^3y+y^4-xy^3=x^3(x-y)-y^3(x-y)$.'],
   rozwiazanie='Mnożąc przez $x^2y^2>0$: $x^3y+xy^3\\le x^4+y^4\\Leftrightarrow(x-y)(x^3-y^3)\\ge0\\Leftrightarrow(x-y)^2(x^2+xy+y^2)\\ge0$, co jest prawdą, bo $(x-y)^2\\ge0$ i $x^2+xy+y^2>0$.')

tw('8', 3, 'Punkty $K$ i $L$ są środkami – odpowiednio – boków $AB$ i $BC$ kwadratu $ABCD$ o boku długości $a$. Punkt $M$ jest takim punktem na boku $BC$, że odcinki $DK$ i $KM$ są prostopadłe. Odcinek $AL$ przecina odcinki $DK$ oraz $DM$ w punktach – odpowiednio – $P$ oraz $Q$ (zobacz rysunek).\n\n**Wykaż, że $|DQ|=a$.**', rysunek=fig8(),
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie (np. w układzie współrzędnych: $M=\\left(a,\\tfrac a4\\right)$, $Q=\\left(\\tfrac45a,\\tfrac25a\\right)$ i obliczenie $|DQ|$).'},
            {'pkt': 2, 'kryterium': 'Wyznaczenie położenia $M$ ($|BM|=\\tfrac a4$) i równań prostych $AL$ oraz $DM$.'},
            {'pkt': 1, 'kryterium': 'Wyznaczenie $|BM|=\\tfrac a4$ (np. z podobieństwa trójkątów $DAK$ i $KBM$).'}],
   odpowiedz='dowód', hint=['Umieść kwadrat w układzie: $A=(0,0)$, $B=(a,0)$, $C=(a,a)$, $D=(0,a)$.', 'Z $DK\\perp KM$ wyznacz $M=\\left(a,\\tfrac a4\\right)$; potem punkt przecięcia prostych $AL$ i $DM$.'],
   rozwiazanie='$K=\\left(\\tfrac a2,0\\right)$, $M=(a,m)$: $\\overrightarrow{KD}\\cdot\\overrightarrow{KM}=-\\tfrac{a^2}4+am=0\\Rightarrow m=\\tfrac a4$. $AL:\\ y=\\tfrac x2$, $DM:\\ y=a-\\tfrac34x$, stąd $Q=\\left(\\tfrac45a,\\tfrac25a\\right)$ i $|DQ|=\\sqrt{\\tfrac{16}{25}a^2+\\tfrac9{25}a^2}=a$.')

tw('9', 4, 'Dany jest ciąg arytmetyczny $(a_n)$ o skończonej liczbie wyrazów. Liczba wyrazów tego ciągu jest większa od $6$. Pierwszy wyraz tego ciągu jest równy $3$, a ostatni wyraz tego ciągu jest równy $(-2019)$. Drugi, trzeci i szósty wyraz tego ciągu tworzą – w podanej kolejności – ciąg geometryczny.\n\n**Oblicz sumę wszystkich wyrazów ciągu $(a_n)$.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $S=-340\\,704$.'},
            {'pkt': 3, 'kryterium': 'Obliczenie $r=-6$ i liczby wyrazów $n=338$.'},
            {'pkt': 2, 'kryterium': 'Obliczenie $r=-6$ (z odrzuceniem $r=0$).'},
            {'pkt': 1, 'kryterium': 'Równanie $(3+2r)^2=(3+r)(3+5r)$.'}],
   odpowiedz='$-340\\,704$', hint=['$a_2=3+r$, $a_3=3+2r$, $a_6=3+5r$; warunek ciągu geometrycznego: $a_3^2=a_2a_6$.', 'Odrzuć $r=0$; z $3+(n-1)r=-2019$ wyznacz $n$.'],
   rozwiazanie='$(3+2r)^2=(3+r)(3+5r)\\Rightarrow r^2+6r=0$. $r=0$ odpada (ostatni wyraz byłby równy $3$), więc $r=-6$. $3-6(n-1)=-2019\\Rightarrow n=338>6$. $S=\\tfrac{3-2019}{2}\\cdot338=-1008\\cdot338=-340\\,704$.')

tw('10', 4, '**Rozwiąż równanie**\n$$\\cos(6x)+2\\cos(2x)=0$$',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawne rozwiązanie: $x=\\tfrac{\\pi}{4}+\\tfrac{k\\pi}{2}$ lub $x=\\tfrac{\\pi}{6}+\\tfrac{k\\pi}{2}$ lub $x=-\\tfrac{\\pi}{6}+\\tfrac{k\\pi}{2}$, $k\\in\\mathbb Z$.'},
            {'pkt': 3, 'kryterium': 'Rozwiązanie równań $\\cos2x=0$ i $\\cos2x=\\pm\\tfrac12$ z jednym błędem (np. niepełny zbiór).'},
            {'pkt': 2, 'kryterium': 'Doprowadzenie do $\\cos2x\\,(4\\cos^22x-1)=0$.'},
            {'pkt': 1, 'kryterium': 'Zastosowanie wzoru $\\cos3t=4\\cos^3t-3\\cos t$ (dla $t=2x$).'}],
   odpowiedz='$x=\\frac\\pi4+\\frac{k\\pi}2$ lub $x=\\pm\\frac\\pi6+\\frac{k\\pi}2$', hint=['Podstaw $t=2x$: $\\cos3t+2\\cos t=0$.', '$\\cos3t=4\\cos^3t-3\\cos t$.'],
   rozwiazanie='Dla $t=2x$: $4\\cos^3t-3\\cos t+2\\cos t=\\cos t(4\\cos^2t-1)=0$. $\\cos t=0\\Rightarrow x=\\tfrac\\pi4+\\tfrac{k\\pi}{2}$; $\\cos t=\\pm\\tfrac12\\Rightarrow t=\\pm\\tfrac\\pi3+k\\pi\\Rightarrow x=\\pm\\tfrac{\\pi}{6}+\\tfrac{k\\pi}{2}$, $k\\in\\mathbb Z$.')

tw('11', 4, 'W ostrosłupie prawidłowym trójkątnym $ABCS$ podstawa $ABC$ jest trójkątem równobocznym. Długość okręgu opisanego na podstawie $ABC$ jest równa $8\\pi$, a cosinus kąta między krawędziami bocznymi $SB$ i $SC$ jest równy $\\frac35$.\n\n**Oblicz długość krawędzi podstawy $ABC$ oraz cosinus kąta między ścianami bocznymi $SAC$ i $SBC$ tego ostrosłupa.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawne wyniki: $|AB|=4\\sqrt3$, $\\cos\\varphi=\\tfrac{3}{8}$.'},
            {'pkt': 3, 'kryterium': 'Obliczenie wysokości ścian bocznych poprowadzonych na krawędź $SC$: $\\tfrac{24}{\\sqrt{15}}=\\tfrac{8\\sqrt{15}}{5}$.'},
            {'pkt': 2, 'kryterium': 'Obliczenie krawędzi bocznej $|SC|=2\\sqrt{15}$.'},
            {'pkt': 1, 'kryterium': 'Obliczenie krawędzi podstawy $a=4\\sqrt3$.'}],
   odpowiedz='$a=4\\sqrt3$, $\\cos\\varphi=\\frac38$', hint=['$R=4$, $a=R\\sqrt3$; krawędź boczną $b$ daje twierdzenie cosinusów w trójkącie $SBC$.', 'Kąt między ścianami to kąt $AEB$, gdzie $E$ – spodek wysokości z $A$ (i z $B$) na $SC$.'],
   rozwiazanie='$2\\pi R=8\\pi\\Rightarrow R=4$, $a=R\\sqrt3=4\\sqrt3$. W $\\triangle SBC$: $a^2=2b^2\\left(1-\\tfrac35\\right)\\Rightarrow48=\\tfrac45b^2\\Rightarrow b=2\\sqrt{15}$. Wysokość ściany z $S$ na $AC$: $\\sqrt{b^2-\\tfrac{a^2}{4}}=4\\sqrt3$, pole ściany $24$, więc $|AE|=|BE|=\\tfrac{2\\cdot24}{b}=\\tfrac{24}{\\sqrt{15}}$, $|AE|^2=\\tfrac{192}{5}$. $\\cos\\sphericalangle AEB=\\dfrac{2\\cdot\\frac{192}5-48}{2\\cdot\\frac{192}5}=\\dfrac{3}{8}$.')

tw('12', 5, 'W układzie współrzędnych $(x,y)$ punkty $A=(2,-3)$ oraz $B=(6,-1)$ są wierzchołkami trójkąta $ABC$, w którym $|CA|=|CB|$. Jedno z ramion trójkąta $ABC$ zawiera się w prostej o równaniu $7x+y-11=0$. Na boku $AC$ tego trójkąta obrano taki punkt $M$, że $|AM|:|MC|=2:3$.\n\n**Wyznacz równanie okręgu, który ma środek w punkcie $M$ i przechodzi przez punkt $C$.**',
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $\\left(x-\\tfrac85\\right)^2+\\left(y+\\tfrac15\\right)^2=18$.'},
            {'pkt': 4, 'kryterium': 'Wyznaczenie $M=\\left(\\tfrac85,-\\tfrac15\\right)$ (lub promienia $|MC|=3\\sqrt2$) przy poprawnym $C$.'},
            {'pkt': 3, 'kryterium': 'Wyznaczenie $C=(1,4)$.'},
            {'pkt': 2, 'kryterium': 'Równanie symetralnej $AB$: $2x+y-6=0$ i stwierdzenie, że ramię $AC$ leży na danej prostej.'},
            {'pkt': 1, 'kryterium': 'Stwierdzenie, że $A$ leży na prostej $7x+y-11=0$ (a $B$ nie), albo równanie symetralnej $AB$.'}],
   odpowiedz='$\\left(x-\\frac85\\right)^2+\\left(y+\\frac15\\right)^2=18$', hint=['Sprawdź, który z punktów $A$, $B$ leży na prostej $7x+y-11=0$ – to wskazuje ramię.', '$C$ leży na symetralnej odcinka $AB$; $M=A+\\tfrac25\\overrightarrow{AC}$.'],
   rozwiazanie='$A$ spełnia równanie prostej, $B$ nie – więc ramię $AC$ leży na $7x+y-11=0$. Symetralna $AB$: $2x+y-6=0$. Przecięcie: $C=(1,4)$. $M=A+\\tfrac25\\overrightarrow{AC}=\\left(\\tfrac85,-\\tfrac15\\right)$, $r=|MC|=\\tfrac35|AC|=\\tfrac35\\cdot5\\sqrt2=3\\sqrt2$. Okrąg: $\\left(x-\\tfrac85\\right)^2+\\left(y+\\tfrac15\\right)^2=18$.')

tw('13', 5, '**Wyznacz wszystkie rzeczywiste wartości parametru $m$, gdzie $m\\ne0$, dla których funkcja kwadratowa $f$ określona wzorem**\n$$f(x)=m^2x^2-4mx-m+4$$\n**ma dwa różne miejsca zerowe $x_1$ oraz $x_2$ należące do przedziału $(0,3)$.**',
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in(1,4)$.'},
            {'pkt': 4, 'kryterium': 'Rozwiązanie wszystkich warunków z jednym błędem rachunkowym lub bez wyznaczenia części wspólnej.'},
            {'pkt': 3, 'kryterium': 'Rozwiązanie warunków $\\Delta>0$ ($m>0$) oraz $f(3)>0$ ($m<\\tfrac49$ lub $m>1$).'},
            {'pkt': 2, 'kryterium': 'Zapis wszystkich warunków: $\\Delta>0$, $0<x_w<3$, $f(0)>0$, $f(3)>0$.'},
            {'pkt': 1, 'kryterium': 'Obliczenie $\\Delta=4m^3$ i rozwiązanie $\\Delta>0$.'}],
   odpowiedz='$m\\in(1,4)$', hint=['Warunki: $\\Delta>0$, wierzchołek w $(0,3)$, $f(0)>0$ i $f(3)>0$ (bo $a=m^2>0$).', '$\\Delta=4m^3$, $x_w=\\tfrac2m$, $f(0)=4-m$, $f(3)=9m^2-13m+4$.'],
   rozwiazanie='$\\Delta=16m^2-4m^2(4-m)=4m^3>0\\Rightarrow m>0$. $x_w=\\tfrac2m\\in(0,3)\\Rightarrow m>\\tfrac23$. $f(0)=4-m>0\\Rightarrow m<4$. $f(3)=9m^2-13m+4=(9m-4)(m-1)>0\\Rightarrow m<\\tfrac49$ lub $m>1$. Część wspólna: $m\\in(1,4)$.')

tw('14', 6, 'W czworokącie $ABCD$ są dane: $|AB|=10$, $|AD|=12$ oraz $|\\sphericalangle BAD|=120^\\circ$. W ten czworokąt wpisano okrąg oraz na tym czworokącie opisano okrąg (zobacz rysunek).\n\n**Oblicz długości boków $BC$ i $CD$ oraz pole czworokąta $ABCD$.**', rysunek=fig14(),
   schemat=[{'pkt': 6, 'kryterium': 'Poprawne wyniki: $|BC|=18$, $|CD|=20$, $P=120\\sqrt3$.'},
            {'pkt': 5, 'kryterium': 'Obliczenie $|BC|=18$ i $|CD|=20$.'},
            {'pkt': 4, 'kryterium': 'Równanie z jedną niewiadomą, np. $x^2+2x+4=364$.'},
            {'pkt': 3, 'kryterium': 'Zapis $|BD|^2=364$, $|\\sphericalangle BCD|=60^\\circ$ i $|CD|=|BC|+2$.'},
            {'pkt': 2, 'kryterium': 'Dwa z warunków: $|BD|^2=364$, $|\\sphericalangle BCD|=60^\\circ$, $|AB|+|CD|=|AD|+|BC|$.'},
            {'pkt': 1, 'kryterium': 'Jeden z tych warunków.'}],
   odpowiedz='$|BC|=18$, $|CD|=20$, $P=120\\sqrt3$', hint=['Czworokąt wpisany w okrąg: $|\\sphericalangle BCD|=180^\\circ-120^\\circ$; opisany na okręgu: $|AB|+|CD|=|AD|+|BC|$.', 'Policz $|BD|^2$ z twierdzenia cosinusów w obu trójkątach $ABD$ i $BCD$.'],
   rozwiazanie='$|BD|^2=100+144+120=364$. $|\\sphericalangle C|=60^\\circ$, $|CD|=|BC|+2=x+2$: $364=x^2+(x+2)^2-x(x+2)=x^2+2x+4\\Rightarrow x=18$. $|BC|=18$, $|CD|=20$. $P=\\tfrac12\\cdot10\\cdot12\\cdot\\tfrac{\\sqrt3}{2}+\\tfrac12\\cdot18\\cdot20\\cdot\\tfrac{\\sqrt3}{2}=30\\sqrt3+90\\sqrt3=120\\sqrt3$.')

W15 = 'W projekcie parku zaplanowano klomb w kształcie trójkąta równoramiennego o podstawie długości $x$ metrów nieprzekraczającej $5$ metrów. Na tym klombie ma się znaleźć oczko wodne w kształcie koła o średnicy $2$ metrów, które ma być styczne do każdego z boków trójkątnego klombu (zobacz rysunek). Projektantowi zależy, aby przy tak ustalonej wielkości oczka wodnego pole klombu było najmniejsze.'
F15 = fig15()
tw('15.1', 3, '**a) Wykaż, że pole $P$ (wyrażone w metrach kwadratowych) trójkątnego klombu o podstawie długości $x$ metrów jest określone wzorem**\n$$P(x)=\\frac{x^3}{x^2-4}$$', wstep=W15, rysunek=F15,
   schemat=[{'pkt': 3, 'kryterium': 'Pełne wyprowadzenie wzoru.'},
            {'pkt': 2, 'kryterium': 'Wyznaczenie wysokości $h=\\dfrac{2x^2}{x^2-4}$.'},
            {'pkt': 1, 'kryterium': 'Zapis zależności, np. $\\tfrac12xh=1\\cdot\\left(\\tfrac x2+c\\right)$ i $c^2=h^2+\\tfrac{x^2}{4}$ ($c$ – ramię).'}],
   odpowiedz='dowód', hint=['Pole trójkąta $=r\\cdot p$ ($p$ – połowa obwodu, $r=1$) oraz $P=\\tfrac12xh$.', 'Ramię $c$: z $\\tfrac12xh=\\tfrac x2+c$ wyznacz $c$ i wstaw do $c^2=h^2+\\tfrac{x^2}4$.'],
   rozwiazanie='$\\tfrac12xh=\\tfrac x2+c\\Rightarrow c=\\tfrac{x(h-1)}{2}$. Z $c^2=h^2+\\tfrac{x^2}{4}$: $x^2(h-1)^2=4h^2+x^2\\Rightarrow x^2h^2-2x^2h=4h^2\\Rightarrow h(x^2-4)=2x^2$, $h=\\dfrac{2x^2}{x^2-4}$. $P=\\tfrac12xh=\\dfrac{x^3}{x^2-4}$.')

tw('15.2', 4, '**b) Pole $P$ trójkątnego klombu o podstawie długości $x$ metrów jest określone wzorem $P(x)=\\dfrac{x^3}{x^2-4}$ dla każdego $x\\in(2,5\\rangle$. Wyznacz długość $x$ podstawy trójkątnego klombu, dla której pole tego klombu jest najmniejsze. Oblicz to najmniejsze pole.**', wstep=W15, rysunek=F15,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawne wyniki: $x=2\\sqrt3$ m, $P_{\\min}=3\\sqrt3$ m².'},
            {'pkt': 3, 'kryterium': 'Uzasadnienie minimum (znak pochodnej) dla $x=2\\sqrt3$.'},
            {'pkt': 2, 'kryterium': 'Wyznaczenie miejsca zerowego pochodnej $x=2\\sqrt3$ w dziedzinie.'},
            {'pkt': 1, 'kryterium': 'Obliczenie pochodnej $P\'(x)=\\dfrac{x^2(x^2-12)}{(x^2-4)^2}$.'}],
   odpowiedz='$x=2\\sqrt3$ m, $P=3\\sqrt3$ m²', hint=['Pochodna ilorazu: $\\left(\\tfrac uv\\right)\'=\\tfrac{u\'v-uv\'}{v^2}$.', '$P\'(x)=\\dfrac{x^2(x^2-12)}{(x^2-4)^2}$ – zbadaj znak w $(2,5\\rangle$.'],
   rozwiazanie='$P\'(x)=\\dfrac{3x^2(x^2-4)-2x^4}{(x^2-4)^2}=\\dfrac{x^2(x^2-12)}{(x^2-4)^2}$. W $(2,5\\rangle$: $P\'<0$ dla $x<2\\sqrt3$, $P\'>0$ dla $x>2\\sqrt3$ – minimum w $x=2\\sqrt3$. $P(2\\sqrt3)=\\dfrac{24\\sqrt3}{8}=3\\sqrt3$ m².')

# ---------- kontrola rachunków ----------
f1 = lambda x: x * x - 3; s1 = 2 * 1; assert f1(1) == -2 and -f1(1) / s1 + 1 == 2
assert Fr(4) * (1 - Fr(-1, 2)) == 6
g = lambda n: abs(Fr(3 * n + 1, 2 * n - 1) - Fr(3, 2)); assert min(n for n in range(1, 500) if g(n) < Fr(1, 50)) == 64 and g(63) == Fr(1, 50)
assert min(n for n in range(1, 500) if Fr(1, 4 * n - 2) < Fr(1, 50)) == 14 and min(n for n in range(1, 500) if Fr(5, 2 * n - 1) < Fr(1, 50)) == 126
x, y = 1.7, 1.7 ** (-2027 / 2026); assert math.isclose(math.log(y, x * y), 2027) and math.isclose(math.log(x * y, x), -1 / 2026)
a = [math.sqrt(3)]
for _ in range(14): a.append(6 / a[-1])
assert str(a[14]).split('.')[1][:3] == '732' and str(a[13]).split('.')[1][:3] == '464'
cnt = sum(1 for p in itertools.permutations(range(1, 8)) if all((p[i] * p[i + 1] * p[i + 2]) % 3 == 0 for i in range(5)))
assert Fr(cnt, math.factorial(7)) == Fr(1, 7) and cnt == 3 * 2 * math.factorial(5)
import random
for _ in range(2000):
    x, y = random.uniform(.01, 9), random.uniform(.01, 9)
    assert x / y + y / x <= x * x / (y * y) + y * y / (x * x) + 1e-9
    assert math.isclose(x ** 4 + y ** 4 - x ** 3 * y - x * y ** 3, (x - y) ** 2 * (x * x + x * y + y * y), rel_tol=1e-9, abs_tol=1e-9)
aa = 1; M = (aa, aa / 4); assert (-aa / 2) * (M[0] - aa / 2) + aa * M[1] == 0
Q = (Fr(4, 5), Fr(2, 5)); assert Q[1] == Q[0] / 2 and Q[1] == 1 - Fr(3, 4) * Q[0] and Q[0] ** 2 + (1 - Q[1]) ** 2 == 1
r = -6; n = 338; assert (3 + 2 * r) ** 2 == (3 + r) * (3 + 5 * r) and 3 + (n - 1) * r == -2019 and (3 - 2019) * n // 2 == -340704
f10 = lambda x: math.cos(6 * x) + 2 * math.cos(2 * x)
assert all(abs(f10(x0 + k * math.pi / 2)) < 1e-9 for x0 in (math.pi / 4, math.pi / 6, -math.pi / 6) for k in range(-3, 4))
a = 4 * math.sqrt(3); b2 = a * a / (2 * (1 - .6)); assert math.isclose(2 * math.pi * a / math.sqrt(3), 8 * math.pi) and math.isclose(b2, 60)
h = math.sqrt(b2 - a * a / 4); AE2 = (a * h / math.sqrt(b2)) ** 2; assert math.isclose(AE2, 192 / 5) and math.isclose((2 * AE2 - a * a) / (2 * AE2), 3 / 8)
A_, B_, C_ = (2, -3), (6, -1), (1, 4)
assert 7 * A_[0] + A_[1] - 11 == 0 and 7 * B_[0] + B_[1] - 11 != 0 and 7 * C_[0] + C_[1] - 11 == 0 and 2 * C_[0] + C_[1] - 6 == 0
assert (C_[0] - A_[0]) ** 2 + (C_[1] - A_[1]) ** 2 == (C_[0] - B_[0]) ** 2 + (C_[1] - B_[1]) ** 2
M = (A_[0] + Fr(2, 5) * (C_[0] - A_[0]), A_[1] + Fr(2, 5) * (C_[1] - A_[1])); assert M == (Fr(8, 5), Fr(-1, 5)) and (C_[0] - M[0]) ** 2 + (C_[1] - M[1]) ** 2 == 18


def ok13(m):
    A2, B1, C0 = m * m, -4 * m, 4 - m; D = B1 * B1 - 4 * A2 * C0
    if D <= 0: return False
    r1, r2 = (-B1 - math.sqrt(D)) / (2 * A2), (-B1 + math.sqrt(D)) / (2 * A2); return 0 < r1 < 3 and 0 < r2 < 3


assert all(ok13(m / 100) == (100 < m < 400) for m in range(-600, 800) if m not in (0, 100, 400))
Ar, Br, Cr, Dr = quad14()
assert math.isclose(math.dist(Br, Cr), 18) and math.isclose(math.dist(Cr, Dr), 20) and math.isclose(math.dist(Ar, Dr), 12)
U, R = circum(Ar, Br, Dr); assert math.isclose(math.dist(U, Cr), R)
I = (4, 4 * math.sqrt(3)); ri = 4 * math.sqrt(3)
for p, q in ((Ar, Br), (Br, Cr), (Cr, Dr), (Dr, Ar)):
    assert math.isclose(abs((q[0] - p[0]) * (p[1] - I[1]) - (p[0] - I[0]) * (q[1] - p[1])) / math.dist(p, q), ri)
area = .5 * abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in ((Ar, Br), (Br, Cr), (Cr, Dr), (Dr, Ar)))); assert math.isclose(area, 120 * math.sqrt(3))
P15 = lambda x: x ** 3 / (x * x - 4); x0 = 2 * math.sqrt(3); assert math.isclose(P15(x0), 3 * math.sqrt(3)) and min(P15(2 + i / 1000) for i in range(1, 3001)) >= P15(x0) - 1e-9
hh = 2 * x0 ** 2 / (x0 ** 2 - 4); c = math.hypot(hh, x0 / 2); assert math.isclose(.5 * x0 * hh, 1 * (x0 / 2 + c)) and math.isclose(hh, 3)

B.zapisz()
