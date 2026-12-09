#!/usr/bin/env python3
"""Arkusz PR maj 2026, formuła 2015 → matura/data/arkusze/PR-2026-05S.json.
Treść: CKE. Zasady oceniania CKE do tego arkusza nie były dostępne – odpowiedzi, rozwiązania i schematy
punktowania opracowano w Q Matura (każdy wynik sprawdzony rachunkiem). Wymagania przypisane do podstawy z 2023 r."""
import math
from wspolne import Arkusz, luka
from rysunki import Svg

A = Arkusz('PR-2026-05S', 'Matura PR formuła 2015, maj 2026', 'CKE, egzamin maturalny z matematyki (formuła 2015), poziom rozszerzony, maj 2026 (klucz i schemat: Q Matura), zad. ', poziom='PR', kolejnosc=6.5)
t = A.task


def fig8():
    s = Svg(260, 250); o, a = (30, 220), 190
    P = lambda x, y: (o[0] + x * a, o[1] - y * a)
    A_, B, C, D = P(0, 0), P(1, 0), P(1, 1), P(0, 1); K, L, M = P(.5, 0), P(1, .5), P(1, .25)
    Pp, Q = P(.4, .2), P(.8, .4)
    s.poly([A_, B, C, D]); s.line(D, K); s.line(K, M); s.line(D, M); s.line(A_, L)
    s.dot(Pp, r=2.2); s.dot(Q, r=2.2)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B, 'B', 10, 14), (C, 'C', 10, -4), (D, 'D', -10, -4), (K, 'K', 0, 16), (L, 'L', 12, 4), (M, 'M', 12, 6), (Pp, 'P', -4, 18), (Q, 'Q', -6, -8)):
        s.text((p[0] + dx, p[1] + dy), n_)
    s.text((o[0] - 12, o[1] - a / 2), 'a')
    return s.svg()


def fig14():
    k = 22; o = (40, 232)
    P = lambda x, y: (o[0] + x * k, o[1] - y * k)
    Ar, Br, Dr = (0, 0), (9, 0), (5, 5 * math.sqrt(3))
    # C: |BC| = 5, |CD| = 6, po drugiej stronie prostej BD niż A
    d = math.dist(Br, Dr); aa = (25 - 36 + d * d) / (2 * d); h = math.sqrt(25 - aa * aa)
    ex = ((Dr[0] - Br[0]) / d, (Dr[1] - Br[1]) / d); Cr = (Br[0] + aa * ex[0] + h * ex[1], Br[1] + aa * ex[1] - h * ex[0])
    # okrąg opisany (przez A, B, D) i wpisany (środek (6, 2√3), r = 2√3)
    ux = 4.5; uy = (25 + 75 - 2 * 5 * ux) / (2 * 5 * math.sqrt(3)); R = math.hypot(ux, uy)
    s = Svg(340, 300)
    s.circle(P(ux, uy), R * k); s.circle(P(6, 2 * math.sqrt(3)), 2 * math.sqrt(3) * k)
    s.poly([P(*Ar), P(*Br), P(*Cr), P(*Dr)]); s.angle(P(*Ar), P(*Br), P(*Dr), r=26, label='60°', lr=40)
    for p, n_, dx, dy in ((Ar, 'A', -10, 14), (Br, 'B', 8, 16), (Cr, 'C', 12, 2), (Dr, 'D', -4, -8)):
        q = P(*p); s.text((q[0] + dx, q[1] + dy), n_)
    q1, q2 = P(*Ar), P(*Dr); s.text(((q1[0] + q2[0]) / 2 - 12, (q1[1] + q2[1]) / 2), '10', italic=False)
    q2 = P(*Br); s.text(((q1[0] + q2[0]) / 2, q1[1] + 18), '9', italic=False)
    return s.svg()


def fig15():
    s = Svg(300, 240); k = 26; x, h = 7, 4 * 49 / 33; o = (150, 215)
    P = lambda a, b: (o[0] + a * k, o[1] - b * k)
    s.poly([P(-x / 2, 0), P(x / 2, 0), P(0, h)]); s.circle(P(0, 2), 2 * k, fill='#e6e6e6')
    s.line(P(0, 2), P(2, 2), dash=True, w=1); s.text(P(1, 2.2), '2', italic=False)
    s.text((o[0], o[1] + 18), 'x')
    return s.svg()


t('1', 'wybor', 1, 'III', 'XIII.R3 XIII.R4', 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=x^2+4$. W układzie współrzędnych $(x,y)$ styczna do wykresu tej funkcji w punkcie $(2,8)$ przecina oś $Ox$ w punkcie',
  opcje={'A': '$(-1,0)$', 'B': '$(0,0)$', 'C': '$(1,0)$', 'D': '$(2,0)$'}, poprawna='B',
  bledy={'A': 'Współczynnik kierunkowy stycznej to $f\'(2)=4$, nie $2$.', 'C': 'Styczna: $y=4(x-2)+8=4x$ – przechodzi przez początek układu.', 'D': 'To rzut punktu styczności, a nie punkt przecięcia stycznej z osią $Ox$.'},
  hint=['Współczynnik kierunkowy stycznej w $x_0$ to $f\'(x_0)$.', '$f\'(x)=2x$; styczna: $y=f\'(2)(x-2)+8$.'],
  rozwiazanie='$f\'(2)=4$, styczna $y=4(x-2)+8=4x$; dla $y=0$: $x=0$, więc punkt $(0,0)$.')

t('2', 'wybor', 1, 'I', 'VI.R1 VI.6', 'Ciąg geometryczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Iloraz tego ciągu jest równy $\\frac23$, a suma wszystkich wyrazów tego ciągu jest równa $\\frac94$.\n\nPierwszy wyraz tego ciągu jest równy',
  opcje={'A': '$\\tfrac34$', 'B': '$\\tfrac43$', 'C': '$\\tfrac32$', 'D': '$\\tfrac{27}{4}$'}, poprawna='A',
  bledy={'C': 'Pomnożono przez $q$ zamiast przez $1-q$: $a_1=S(1-q)=\\tfrac94\\cdot\\tfrac13$.', 'D': 'Pomnożono przez $3$ zamiast podzielić: $a_1=\\tfrac{9}{4}\\cdot\\tfrac13$.', 'B': '$S=\\tfrac{a_1}{1-q}=3a_1$, więc $a_1=\\tfrac34$.'},
  hint=['Suma szeregu geometrycznego ($|q|<1$): $S=\\dfrac{a_1}{1-q}$.', '$1-q=\\tfrac13$.'],
  rozwiazanie='$\\tfrac94=\\dfrac{a_1}{1/3}=3a_1\\Rightarrow a_1=\\tfrac34$.')

t('3', 'wybor', 1, 'I', 'III.R4 II.4', 'Najmniejszą liczbą naturalną $n$ spełniającą nierówność\n$$\\left|\\frac{2n-5}{3n+2}-\\frac23\\right|<\\frac{1}{20}$$\njest',
  opcje={'A': '$41$', 'B': '$42$', 'C': '$82$', 'D': '$84$'}, poprawna='B',
  bledy={'A': 'Dla $n=41$: $9n+6=375<380$ – nierówność nie zachodzi.', 'C': 'Wartość bezwzględna: $\\tfrac{19}{3(3n+2)}$ – zgubiony czynnik $3$ w mianowniku.', 'D': 'Sprowadź do wspólnego mianownika: różnica to $-\\tfrac{19}{3(3n+2)}$.'},
  hint=['Sprowadź różnicę do wspólnego mianownika: wyjdzie $-\\dfrac{19}{3(3n+2)}$.', '$\\dfrac{19}{9n+6}<\\dfrac1{20}\\Leftrightarrow9n+6>380$.'],
  rozwiazanie='$\\left|\\dfrac{3(2n-5)-2(3n+2)}{3(3n+2)}\\right|=\\dfrac{19}{9n+6}<\\dfrac1{20}\\Leftrightarrow9n>374\\Leftrightarrow n>41{,}5\\ldots$ Najmniejsza: $n=42$.')

t('4', 'wybor', 1, 'IV', 'I.9', 'Liczby $x$ oraz $y$ są takimi dodatnimi liczbami rzeczywistymi, że $x\\cdot y\\ne1$ i $y\\ne1$ oraz $\\log_{x\\cdot y}x=2026$.\n\nLiczba $\\log_y(x\\cdot y)$ jest równa',
  opcje={'A': '$\\left(-\\tfrac1{2025}\\right)$', 'B': '$(-2025)$', 'C': '$\\tfrac1{2025}$', 'D': '$2025$'}, poprawna='A',
  bledy={'B': 'Odwrócony wynik: $\\log_y(xy)=\\tfrac{1}{\\log_{xy}y}$, a $\\log_{xy}y=1-2026$.', 'C': 'Znak: $\\log_{xy}y=1-2026=-2025<0$.', 'D': '$\\log_{xy}x+\\log_{xy}y=1$, więc $\\log_{xy}y=-2025$, a szukana liczba to odwrotność.'},
  hint=['$\\log_{xy}x+\\log_{xy}y=\\log_{xy}(xy)=1$.', '$\\log_y(xy)=\\dfrac{1}{\\log_{xy}y}$.'],
  rozwiazanie='$\\log_{xy}y=1-2026=-2025$, więc $\\log_y(xy)=\\dfrac{1}{-2025}$.')

t('5', 'krotka', 2, 'I', 'VI.2', 'Ciąg $(a_n)$ jest określony wzorem rekurencyjnym\n$$\\begin{cases}a_1=\\sqrt2\\\\ a_{n+1}=\\dfrac{4}{a_n}\\end{cases}\\quad\\text{dla każdej liczby naturalnej } n\\ge1.$$\n**Oblicz dziesiąty wyraz tego ciągu.** Wpisz kolejno pierwszą, drugą oraz trzecią cyfrę po przecinku nieskończonego rozwinięcia dziesiętnego otrzymanego wyniku.',
  luki=[luka('Trzy cyfry po przecinku:', '828', '828', '2,828')],
  bledy_luk={'1': {'414': 'To $\\sqrt2\\approx1{,}414$ – wyrazy nieparzyste; $a_{10}$ ma numer parzysty.', '2,414': 'Sprawdź: wyrazy parzyste są równe $2\\sqrt2$.'}},
  schemat=[{'pkt': 2, 'kryterium': 'Poprawne cyfry: $8$, $2$, $8$ ($a_{10}=2\\sqrt2\\approx2{,}828$).'}],
  hint=['Oblicz kilka pierwszych wyrazów: $a_2=\\tfrac{4}{\\sqrt2}=2\\sqrt2$, $a_3=\\ldots$', 'Ciąg jest okresowy: nieparzyste $\\sqrt2$, parzyste $2\\sqrt2$.'],
  rozwiazanie='$a_1=\\sqrt2$, $a_2=2\\sqrt2$, $a_3=\\sqrt2$, … – wyrazy o numerach parzystych są równe $2\\sqrt2\\approx2{,}8284$. Cyfry: $8$, $2$, $8$.')

t('6', 'otwarte', 3, 'III', 'XII.1 XI.2', 'Ze zbioru ośmiu liczb $\\{1,2,3,4,5,6,7,8\\}$ losujemy bez zwracania osiem razy po jednej liczbie. Wylosowane liczby ustawiamy w ciąg zgodnie z kolejnością losowania.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że wylosowane liczby utworzą ciąg, w którym iloczyn każdych trzech kolejnych wyrazów będzie liczbą podzielną przez $3$. Wynik podaj w postaci nieskracalnego ułamka zwykłego.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $P(A)=\\tfrac{1}{28}$.'},
           {'pkt': 2, 'kryterium': 'Uzasadnienie, że liczby $3$ i $6$ muszą stać na miejscach $3.$ i $6.$, oraz $|\\Omega|=8!$.'},
           {'pkt': 1, 'kryterium': 'Zapis $|\\Omega|=8!$ albo stwierdzenie, że każda trójka kolejnych wyrazów musi zawierać $3$ lub $6$.'}],
  hint=['Iloczyn jest podzielny przez $3$ tylko wtedy, gdy wśród trzech liczb jest $3$ lub $6$.', 'Pierwsza trójka (miejsca $1$–$3$) i ostatnia (miejsca $6$–$8$) muszą mieć po takiej liczbie, a środkowe trójki też.'],
  rozwiazanie='$|\\Omega|=8!$. Wielokrotności $3$ to tylko $3$ i $6$; każda z sześciu trójek kolejnych miejsc musi zawierać jedną z nich. Jeśli stoją na miejscach $p<q$, to $p\\le3$, $q\\ge6$ i $q-p\\le3$, więc $p=3$, $q=6$. $|A|=2\\cdot6!$, $P(A)=\\dfrac{2\\cdot6!}{8!}=\\dfrac{2}{56}=\\dfrac{1}{28}$.')

t('7', 'otwarte', 3, 'IV', 'II.1 II.2', '**Wykaż, że dla każdej dodatniej liczby rzeczywistej $x$ i dla każdej dodatniej liczby rzeczywistej $y$ prawdziwa jest nierówność**\n$$\\frac1x+\\frac1y\\le\\frac{x}{y^2}+\\frac{y}{x^2}$$',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie, np. doprowadzenie do $(x+y)(x-y)^2\\ge0$ z uzasadnieniem.'},
           {'pkt': 2, 'kryterium': 'Doprowadzenie do postaci $x^3+y^3-x^2y-xy^2\\ge0$ i rozkład na czynniki (bez pełnego uzasadnienia).'},
           {'pkt': 1, 'kryterium': 'Pomnożenie przez $x^2y^2>0$: $xy^2+x^2y\\le x^3+y^3$.'}],
  hint=['Pomnóż obie strony przez $x^2y^2>0$.', '$x^3+y^3-x^2y-xy^2=(x+y)(x^2-xy+y^2)-xy(x+y)$.'],
  rozwiazanie='Mnożąc przez $x^2y^2>0$: $xy^2+x^2y\\le x^3+y^3\\Leftrightarrow x^3+y^3-x^2y-xy^2\\ge0\\Leftrightarrow(x+y)(x-y)^2\\ge0$, co jest prawdą, bo $x+y>0$ i $(x-y)^2\\ge0$.')

t('8', 'otwarte', 3, 'IV', 'VIII.11 IX.1', 'Punkty $K$ i $L$ są środkami – odpowiednio – boków $AB$ i $BC$ kwadratu $ABCD$ o boku długości $a$. Punkt $M$ jest takim punktem na boku $BC$, że odcinki $DK$ i $KM$ są prostopadłe. Odcinek $AL$ przecina odcinki $DK$ oraz $DM$ w punktach – odpowiednio – $P$ oraz $Q$ (zobacz rysunek).\n\n**Wykaż, że $|PQ|=\\dfrac{\\sqrt5}{5}a$.**', rysunek=fig8(),
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie (np. w układzie współrzędnych: $P=\\left(\\tfrac25a,\\tfrac15a\\right)$, $Q=\\left(\\tfrac45a,\\tfrac25a\\right)$ i obliczenie $|PQ|$).'},
           {'pkt': 2, 'kryterium': 'Wyznaczenie położenia $M$ ($|BM|=\\tfrac a4$) i jednego z punktów $P$, $Q$.'},
           {'pkt': 1, 'kryterium': 'Wyznaczenie $|BM|=\\tfrac a4$ (np. z podobieństwa trójkątów $DAK$ i $KBM$).'}],
  hint=['Umieść kwadrat w układzie: $A=(0,0)$, $B=(a,0)$, $C=(a,a)$, $D=(0,a)$.', 'Z $DK\\perp KM$ wyznacz $M=\\left(a,\\tfrac a4\\right)$; potem przecięcia prostych.'],
  rozwiazanie='$K=\\left(\\tfrac a2,0\\right)$, $M=(a,m)$: $\\overrightarrow{KD}\\cdot\\overrightarrow{KM}=\\left(-\\tfrac a2\\right)\\cdot\\tfrac a2+a\\cdot m=0\\Rightarrow m=\\tfrac a4$. $AL:\\ y=\\tfrac x2$, $DK:\\ y=a-2x$, $DM:\\ y=a-\\tfrac34x$. Stąd $P=\\left(\\tfrac25a,\\tfrac15a\\right)$, $Q=\\left(\\tfrac45a,\\tfrac25a\\right)$, $|PQ|=\\sqrt{\\tfrac4{25}a^2+\\tfrac1{25}a^2}=\\tfrac{\\sqrt5}{5}a$.')

t('9', 'otwarte', 4, 'III', 'VI.5 VI.7', 'Dany jest ciąg arytmetyczny $(a_n)$ o skończonej liczbie wyrazów. Liczba wyrazów tego ciągu jest większa od $6$. Pierwszy wyraz tego ciągu jest równy $1$, a ostatni wyraz tego ciągu jest równy $(-2025)$. Drugi, trzeci i szósty wyraz tego ciągu tworzą – w podanej kolejności – ciąg geometryczny.\n\n**Oblicz sumę wszystkich wyrazów ciągu $(a_n)$.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $S=-1\\,026\\,168$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie $r=-2$ i liczby wyrazów $n=1014$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie $r=-2$ (z odrzuceniem $r=0$).'},
           {'pkt': 1, 'kryterium': 'Równanie $(1+2r)^2=(1+r)(1+5r)$.'}],
  hint=['$a_2=1+r$, $a_3=1+2r$, $a_6=1+5r$; warunek ciągu geometrycznego: $a_3^2=a_2a_6$.', 'Odrzuć $r=0$; z $1+(n-1)r=-2025$ wyznacz $n$.'],
  rozwiazanie='$(1+2r)^2=(1+r)(1+5r)\\Rightarrow r^2+2r=0$. $r=0$ odpada (ostatni wyraz $\\ne1$), więc $r=-2$. $1-2(n-1)=-2025\\Rightarrow n=1014>6$. $S=\\tfrac{1-2025}{2}\\cdot1014=-1012\\cdot1014=-1\\,026\\,168$.')

t('10', 'otwarte', 4, 'III', 'VII.R6', '**Rozwiąż równanie**\n$$\\sin(6x)-2\\sin(2x)=0$$',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawne rozwiązanie: $x=\\tfrac{k\\pi}{2}$ lub $x=\\tfrac{\\pi}{12}+\\tfrac{k\\pi}{2}$ lub $x=-\\tfrac{\\pi}{12}+\\tfrac{k\\pi}{2}$, $k\\in\\mathbb Z$.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie równań $\\sin2x=0$ i $\\sin2x=\\pm\\tfrac12$ z jednym błędem (np. niepełny zbiór).'},
           {'pkt': 2, 'kryterium': 'Doprowadzenie do $\\sin2x\\,(1-4\\sin^22x)=0$.'},
           {'pkt': 1, 'kryterium': 'Zastosowanie wzoru $\\sin3t=3\\sin t-4\\sin^3t$ (dla $t=2x$).'}],
  hint=['Podstaw $t=2x$: $\\sin3t-2\\sin t=0$.', '$\\sin3t=3\\sin t-4\\sin^3t$.'],
  rozwiazanie='Dla $t=2x$: $3\\sin t-4\\sin^3t-2\\sin t=\\sin t(1-4\\sin^2t)=0$. $\\sin t=0\\Rightarrow x=\\tfrac{k\\pi}{2}$; $\\sin t=\\pm\\tfrac12\\Rightarrow t=\\pm\\tfrac\\pi6+k\\pi\\Rightarrow x=\\pm\\tfrac{\\pi}{12}+\\tfrac{k\\pi}{2}$, $k\\in\\mathbb Z$.')

t('11', 'otwarte', 4, 'III', 'X.3 VII.3 VIII.10', 'W ostrosłupie prawidłowym trójkątnym $ABCS$ podstawa $ABC$ jest trójkątem równobocznym. Długość okręgu opisanego na podstawie $ABC$ jest równa $6\\sqrt2\\pi$, a cosinus kąta między krawędziami bocznymi $SB$ i $SC$ jest równy $\\frac59$.\n\n**Oblicz długość krawędzi podstawy $ABC$ oraz cosinus kąta między ścianami bocznymi $SAC$ i $SBC$ tego ostrosłupa.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawne wyniki: $|AB|=3\\sqrt6$, $\\cos\\varphi=\\tfrac{5}{14}$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie wysokości ścian bocznych poprowadzonych na krawędź $SC$: $\\sqrt{42}$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie krawędzi bocznej $|SC|=\\tfrac{9\\sqrt3}{2}$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie krawędzi podstawy $a=3\\sqrt6$.'}],
  hint=['$R=3\\sqrt2$, $a=R\\sqrt3$; krawędź boczną $b$ daje twierdzenie cosinusów w trójkącie $SBC$.', 'Kąt między ścianami to kąt $AEB$, gdzie $E$ – spodek wysokości z $A$ (i z $B$) na $SC$.'],
  rozwiazanie='$2\\pi R=6\\sqrt2\\pi\\Rightarrow R=3\\sqrt2$, $a=R\\sqrt3=3\\sqrt6$. W $\\triangle SBC$: $a^2=2b^2\\left(1-\\tfrac59\\right)\\Rightarrow54=\\tfrac89b^2\\Rightarrow b=\\tfrac{9\\sqrt3}{2}$. Pole ściany: wysokość z $S$ na $AC$ to $\\sqrt{b^2-\\tfrac{a^2}{4}}=\\tfrac{3\\sqrt{21}}{2}$, $P=\\tfrac{27\\sqrt{14}}{4}$, więc $|AE|=|BE|=\\tfrac{2P}{b}=\\sqrt{42}$. $\\cos\\sphericalangle AEB=\\dfrac{42+42-54}{2\\cdot42}=\\dfrac{5}{14}$.')

t('12', 'otwarte', 5, 'III', 'IX.2 IX.4 IX.3', 'W układzie współrzędnych $(x,y)$ punkty $A=(1,-1)$ oraz $B=(4,0)$ są wierzchołkami trójkąta $ABC$, w którym $|CA|=|CB|$. Jedno z ramion trójkąta $ABC$ zawiera się w prostej o równaniu $x+2y-4=0$. Na boku $AC$ tego trójkąta obrano taki punkt $M$, że $|AM|:|MC|=1:4$.\n\n**Wyznacz równanie okręgu, który ma środek w punkcie $M$ i przechodzi przez punkt $C$.**',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $\\left(x-\\tfrac65\\right)^2+\\left(y+\\tfrac35\\right)^2=\\tfrac{16}{5}$.'},
           {'pkt': 4, 'kryterium': 'Wyznaczenie $M=\\left(\\tfrac65,-\\tfrac35\\right)$ (lub promienia $|MC|=\\tfrac{4\\sqrt5}{5}$) przy poprawnym $C$.'},
           {'pkt': 3, 'kryterium': 'Wyznaczenie $C=(2,1)$.'},
           {'pkt': 2, 'kryterium': 'Równanie symetralnej $AB$: $3x+y-7=0$ i stwierdzenie, że ramię $BC$ leży na danej prostej.'},
           {'pkt': 1, 'kryterium': 'Stwierdzenie, że $B$ leży na prostej $x+2y-4=0$ (a $A$ nie), albo równanie symetralnej $AB$.'}],
  hint=['Sprawdź, który z punktów $A$, $B$ leży na prostej $x+2y-4=0$ – to wskazuje ramię.', '$C$ leży na symetralnej odcinka $AB$; $M=A+\\tfrac15\\overrightarrow{AC}$.'],
  rozwiazanie='$B$ spełnia równanie prostej, $A$ nie – więc ramię $BC$ leży na $x+2y-4=0$. Symetralna $AB$: $3x+y-7=0$. Przecięcie: $C=(2,1)$. $M=A+\\tfrac15\\overrightarrow{AC}=\\left(\\tfrac65,-\\tfrac35\\right)$, $r=|MC|=\\tfrac45|AC|=\\tfrac{4\\sqrt5}{5}$. Okrąg: $\\left(x-\\tfrac65\\right)^2+\\left(y+\\tfrac35\\right)^2=\\tfrac{16}{5}$.')

t('13', 'otwarte', 5, 'IV', 'III.R5', '**Wyznacz wszystkie rzeczywiste wartości parametru $m$, gdzie $m\\ne0$, dla których funkcja kwadratowa $f$ określona wzorem**\n$$f(x)=m^2x^2-2mx-m+1$$\n**ma dwa różne miejsca zerowe $x_1$ oraz $x_2$ należące do przedziału $(-2,2)$.**',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in(1,+\\infty)$.'},
           {'pkt': 4, 'kryterium': 'Rozwiązanie wszystkich warunków z jednym błędem rachunkowym lub bez wyznaczenia części wspólnej.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie warunków $\\Delta>0$ ($m>0$) oraz $f(2)>0$ ($m<\\tfrac14$ lub $m>1$).'},
           {'pkt': 2, 'kryterium': 'Zapis wszystkich warunków: $\\Delta>0$, $-2<x_w<2$, $f(-2)>0$, $f(2)>0$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $\\Delta=4m^3$ i rozwiązanie $\\Delta>0$.'}],
  hint=['Warunki: $\\Delta>0$, wierzchołek w $(-2,2)$, $f(-2)>0$ i $f(2)>0$ (bo $a=m^2>0$).', '$\\Delta=4m^3$, $x_w=\\tfrac1m$, $f(2)=4m^2-5m+1$, $f(-2)=4m^2+3m+1$.'],
  rozwiazanie='$\\Delta=4m^2-4m^2(1-m)=4m^3>0\\Rightarrow m>0$. $x_w=\\tfrac1m\\in(-2,2)\\Rightarrow m>\\tfrac12$. $f(2)=4m^2-5m+1>0\\Rightarrow m<\\tfrac14$ lub $m>1$. $f(-2)=4m^2+3m+1>0$ zawsze. Część wspólna: $m\\in(1,+\\infty)$.')

t('14', 'otwarte', 6, 'IV', 'VIII.R1 VII.3', 'W czworokącie $ABCD$ są dane: $|AB|=9$, $|AD|=10$ oraz $|\\sphericalangle BAD|=60^\\circ$. W ten czworokąt wpisano okrąg oraz na tym czworokącie opisano okrąg (zobacz rysunek).\n\n**Oblicz długości boków $BC$ i $CD$ oraz pole czworokąta $ABCD$.**', rysunek=fig14(),
  schemat=[{'pkt': 6, 'kryterium': 'Poprawne wyniki: $|BC|=5$, $|CD|=6$, $P=30\\sqrt3$.'},
           {'pkt': 5, 'kryterium': 'Obliczenie $|BC|=5$ i $|CD|=6$.'},
           {'pkt': 4, 'kryterium': 'Równanie z jedną niewiadomą, np. $3x^2+3x+1=91$.'},
           {'pkt': 3, 'kryterium': 'Zapis $|BD|^2=91$, $|\\sphericalangle BCD|=120^\\circ$ i $|CD|=|BC|+1$.'},
           {'pkt': 2, 'kryterium': 'Dwa z warunków: $|BD|^2=91$, $|\\sphericalangle BCD|=120^\\circ$, $|AB|+|CD|=|AD|+|BC|$.'},
           {'pkt': 1, 'kryterium': 'Jeden z tych warunków.'}],
  hint=['Czworokąt wpisany w okrąg: $|\\sphericalangle BCD|=180^\\circ-60^\\circ$; opisany na okręgu: $|AB|+|CD|=|AD|+|BC|$.', 'Policz $|BD|^2$ z twierdzenia cosinusów w obu trójkątach $ABD$ i $BCD$.'],
  rozwiazanie='$|BD|^2=81+100-90=91$. $|\\sphericalangle C|=120^\\circ$, $|CD|=|BC|+1=x+1$: $91=x^2+(x+1)^2+x(x+1)=3x^2+3x+1\\Rightarrow x=5$. $|BC|=5$, $|CD|=6$. $P=\\tfrac12\\cdot9\\cdot10\\cdot\\tfrac{\\sqrt3}{2}+\\tfrac12\\cdot5\\cdot6\\cdot\\tfrac{\\sqrt3}{2}=30\\sqrt3$.')

W15 = 'W projekcie ogrodu zaplanowano kwietnik w kształcie trójkąta równoramiennego o podstawie długości $x$ metrów nieprzekraczającej $10$ metrów. Na tym kwietniku ma znajdować się fontanna w kształcie koła o średnicy $4$ metrów, które ma być styczne do każdego z boków trójkątnego kwietnika (zobacz rysunek). Projektantowi zależy, aby przy tak ustalonej wielkości fontanny pole tego kwietnika było najmniejsze.'
F15 = fig15()
t('15.1', 'otwarte', 3, 'IV', 'XIII.R6 VIII.10', '**a) Wykaż, że pole $P$ (wyrażone w metrach kwadratowych) trójkątnego kwietnika o podstawie długości $x$ metrów jest określone wzorem**\n$$P(x)=\\frac{2x^3}{x^2-16}$$', wstep=W15, rysunek=F15,
  schemat=[{'pkt': 3, 'kryterium': 'Pełne wyprowadzenie wzoru.'},
           {'pkt': 2, 'kryterium': 'Wyznaczenie wysokości $h=\\dfrac{4x^2}{x^2-16}$.'},
           {'pkt': 1, 'kryterium': 'Zapis zależności, np. $\\tfrac12xh=2\\left(\\tfrac x2+c\\right)$ i $c^2=h^2+\\tfrac{x^2}{4}$ ($c$ – ramię).'}],
  hint=['Pole trójkąta $=r\\cdot p$ ($p$ – połowa obwodu, $r=2$) oraz $P=\\tfrac12xh$.', 'Ramię $c$: z $\\tfrac12xh=x+2c$ wyznacz $c$ i wstaw do $c^2=h^2+\\tfrac{x^2}4$.'],
  rozwiazanie='$\\tfrac12xh=2\\left(\\tfrac x2+c\\right)\\Rightarrow c=\\tfrac{x(h-2)}{4}$. Z $c^2=h^2+\\tfrac{x^2}{4}$: $x^2(h-2)^2=16h^2+4x^2\\Rightarrow x^2h^2-4x^2h=16h^2\\Rightarrow h(x^2-16)=4x^2$, $h=\\dfrac{4x^2}{x^2-16}$. $P=\\tfrac12xh=\\dfrac{2x^3}{x^2-16}$.')

t('15.2', 'otwarte', 4, 'IV', 'XIII.R4 XIII.R5 XIII.R6', '**b) Pole $P$ trójkątnego kwietnika o podstawie długości $x$ metrów jest określone wzorem $P(x)=\\dfrac{2x^3}{x^2-16}$ dla każdego $x\\in(4,10\\rangle$. Wyznacz długość $x$ podstawy trójkątnego kwietnika, dla której pole tego kwietnika jest najmniejsze. Oblicz to najmniejsze pole.**', wstep=W15, rysunek=F15,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawne wyniki: $x=4\\sqrt3$ m, $P_{\\min}=12\\sqrt3$ m².'},
           {'pkt': 3, 'kryterium': 'Uzasadnienie minimum (znak pochodnej) dla $x=4\\sqrt3$.'},
           {'pkt': 2, 'kryterium': 'Wyznaczenie miejsca zerowego pochodnej $x=4\\sqrt3$ w dziedzinie.'},
           {'pkt': 1, 'kryterium': 'Obliczenie pochodnej $P\'(x)=\\dfrac{2x^2(x^2-48)}{(x^2-16)^2}$.'}],
  hint=['Pochodna ilorazu: $\\left(\\tfrac uv\\right)\'=\\tfrac{u\'v-uv\'}{v^2}$.', '$P\'(x)=\\dfrac{2x^2(x^2-48)}{(x^2-16)^2}$ – zbadaj znak w $(4,10\\rangle$.'],
  rozwiazanie='$P\'(x)=\\dfrac{6x^2(x^2-16)-4x^4}{(x^2-16)^2}=\\dfrac{2x^2(x^2-48)}{(x^2-16)^2}$. W $(4,10\\rangle$: $P\'<0$ dla $x<4\\sqrt3$, $P\'>0$ dla $x>4\\sqrt3$ – minimum w $x=4\\sqrt3$. $P(4\\sqrt3)=\\dfrac{2\\cdot192\\sqrt3}{32}=12\\sqrt3$ m².')

A.zapisz()
