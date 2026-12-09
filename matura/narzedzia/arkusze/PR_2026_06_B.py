#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza PR czerwiec 2026 → dopisywane do matura/data/arkusze/PR-2026-06.json
(sufiks -B). Ta sama struktura i wymagania co oryginał, inne liczby lub konfiguracja. Wyniki sprawdzone rachunkiem (asercje)."""
import math
from fractions import Fraction as Fr
from wspolne import Blizniaki
from rysunki import Svg

B = Blizniaki('PR-2026-06', 'matura PR, czerwiec 2026')
tw = B.tw
Z = 'Zapisz obliczenia.'


def fig5():
    s = Svg(280, 240); A_, B_, C, D = (30, 210), (250, 210), (140, 25), (140, 210)
    ca = (A_[0] - C[0], A_[1] - C[1]); n = math.hypot(*ca); u = (ca[0] / n, ca[1] / n)
    K = (140, 95); tl = (K[0] - C[0]) * u[0] + (K[1] - C[1]) * u[1]; M = (C[0] + tl * u[0], C[1] + tl * u[1])
    s.poly([A_, B_, C]); s.line(C, D, dash=True); s.line(B_, K, w=1); s.line(D, M, w=1); s.line(K, M)
    far = (K[0] - 1.1 * (M[0] - K[0]), K[1] - 1.1 * (M[1] - K[1])); s.line(K, far, w=1)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B_, 'B', 10, 14), (C, 'C', 0, -8), (D, 'D', 0, 16), (K, "K", -12, 10), (M, "M", -12, -2), (far, "p", 8, -4)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


def fig12():
    s = Svg(300, 260)
    A_, B_, C, D, S = (40, 215), (200, 215), (260, 160), (100, 160), (150, 25)
    K, L = ((A_[0] + D[0]) / 2, (A_[1] + D[1]) / 2), ((B_[0] + C[0]) / 2, (B_[1] + C[1]) / 2)
    M = (C[0] + .75 * (S[0] - C[0]), C[1] + .75 * (S[1] - C[1])); N = (D[0] + .75 * (S[0] - D[0]), D[1] + .75 * (S[1] - D[1]))
    s.poly([A_, B_, C], close=False); s.line(A_, D, dash=True); s.line(D, C, dash=True)
    for p in (A_, B_, C): s.line(p, S)
    s.line(D, S, dash=True); s.poly([K, L, M, N], fill='#e6e6e6')
    for p in (A_, B_): s.line(p, S)  # krawędzie przednie nad przekrojem
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B_, 'B', 8, 14), (C, 'C', 12, 4), (D, 'D', -12, 0), (S, 'S', 0, -8), (K, 'K', -12, 2), (L, 'L', 12, 6), (M, 'M', 12, 0), (N, 'N', -12, -2)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


tw('1', 2, 'Dane są liczby rzeczywiste $a$ oraz $b$:\n$$a=25^{\\frac12\\log_5 48-2\\log_5 2},\\qquad b=\\log_3 4\\cdot\\log_2 7\\cdot\\log_7 27 .$$\n**Oblicz wartość ilorazu** $\\dfrac{a}{2b}$. Wynik zapisz w postaci $2^k$, gdzie $k\\in\\mathbb Z$. ' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $2^{-2}$.'},
            {'pkt': 1, 'kryterium': 'Obliczenie $a=\\frac{48}{16}=3$ (wzory na logarytm potęgi i różnicę logarytmów) albo obliczenie $b=6$ (zamiana podstawy logarytmu).'}],
   odpowiedz='$2^{-2}$', hint=['$25^{x}=5^{2x}$, więc $a=5^{\\log_5 48-4\\log_5 2}=5^{\\log_5\\frac{48}{16}}$.', 'Zamień podstawy w $b$ na $2$: $\\log_3 4=\\frac{2}{\\log_2 3}$, $\\log_7 27=\\frac{\\log_2 27}{\\log_2 7}$.'],
   rozwiazanie='$a=5^{\\log_5 3}=3$, $b=\\frac{2}{\\log_2 3}\\cdot3\\log_2 3=6$, $\\frac{a}{2b}=\\frac{3}{12}=\\frac14=2^{-2}$.')

tw('2', 3, 'Rozważamy wszystkie dziewięciocyfrowe kody, które spełniają jednocześnie następujące warunki:\n\n- na pierwszym miejscu kodu znajduje się cyfra $4$,\n- cyfra $0$ występuje w kodzie dokładnie dwa razy,\n- cyfra $6$ występuje dokładnie dwa razy,\n- pozostałe cyfry kodu są parami różnymi liczbami nieparzystymi.\n\n**Oblicz liczbę wszystkich takich kodów.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $50\\,400$.'},
            {'pkt': 2, 'kryterium': 'Zapis liczby kodów, np. $\\binom82\\cdot\\binom62\\cdot5\\cdot4\\cdot3\\cdot2$.'},
            {'pkt': 1, 'kryterium': 'Liczba ustawień zer i szóstek: $\\binom82\\cdot\\binom62$ albo liczba ustawień cyfr nieparzystych: $5\\cdot4\\cdot3\\cdot2$.'}],
   odpowiedz='$50\\,400$', hint=['Pierwsza pozycja jest zajęta przez $4$; zostaje $8$ pozycji: $2$ zera, $2$ szóstki i $4$ różne cyfry nieparzyste.', 'Wybierz miejsca dla zer ($\\binom82$), potem dla szóstek ($\\binom62$), a pozostałe cztery obsadź wariacją $5\\cdot4\\cdot3\\cdot2$.'],
   rozwiazanie='$\\binom82\\cdot\\binom62\\cdot5\\cdot4\\cdot3\\cdot2=28\\cdot15\\cdot120=50\\,400$.')

tw('3', 3, 'Funkcja $f$ jest określona wzorem $f(x)=\\dfrac{ax^2+x}{x+1}$ dla każdej liczby rzeczywistej $x\\ne-1$.\n\n**Wyznacz wszystkie wartości $a$, dla których pochodna funkcji $f$ w punkcie $x=a$ jest równa $\\left(-\\frac12a\\right)$.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $a=-2$.'},
            {'pkt': 2, 'kryterium': 'Równanie z niewiadomą $a$, np. $\\frac{(2a^2+1)(a+1)-(a^3+a)}{(a+1)^2}=-\\frac12a$.'},
            {'pkt': 1, 'kryterium': 'Pochodna: $f\'(x)=\\frac{(2ax+1)(x+1)-(ax^2+x)}{(x+1)^2}$.'}],
   odpowiedz='$a=-2$', hint=['Pochodna ilorazu: $f\'(x)=\\frac{ax^2+2ax+1}{(x+1)^2}$.', 'Podstaw $x=a$, pomnóż przez $2(a+1)^2$ i rozłóż wielomian $3a^3+6a^2+a+2$ przez grupowanie.'],
   rozwiazanie='$\\frac{a^3+2a^2+1}{(a+1)^2}=-\\frac a2\\iff3a^3+6a^2+a+2=0\\iff(3a^2+1)(a+2)=0$, $a\\ne-1$, więc $a=-2$.')

tw('4', 3, '**Wykaż, że** dla każdej liczby rzeczywistej $x$ i dla każdej liczby rzeczywistej $y$ prawdziwa jest nierówność\n$$xy+2x+2y\\le x^2+y^2+4 .$$',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawne przekształcenia i pełne rozumowanie.'},
            {'pkt': 2, 'kryterium': 'Postać, z której wynika teza, np. $0\\le(x-y)^2+(x-2)^2+(y-2)^2$, albo analiza znaku wyróżnika $\\Delta=-3(y-2)^2$.'},
            {'pkt': 1, 'kryterium': 'Pomnożenie przez $2$ i postać z co najmniej jednym z kwadratów $(x-y)^2$, $(x-2)^2$, $(y-2)^2$, albo trójmian względem $x$ z wyróżnikiem $\\Delta=-3y^2+12y-12$.'}],
   odpowiedz='dowód', hint=['Pomnóż obie strony przez $2$ i przenieś wszystko na jedną stronę.', 'Szukaj sumy trzech kwadratów: $(x-y)^2+(x-2)^2+(y-2)^2$.'],
   rozwiazanie='$2x^2+2y^2+8-2xy-4x-4y=(x-y)^2+(x-2)^2+(y-2)^2\\ge0$, co kończy dowód.')

tw('5', 3, 'Odcinek $CD$ jest wysokością trójkąta równoramiennego $ABC$, w którym $|AC|=|BC|$. Prosta $p$ jest prostopadła do boku $AC$ i przecina ten bok w punkcie $M$. Ta prosta przecina wysokość $CD$ w punkcie $K$ różnym od $D$ (zobacz rysunek).\n\n**Wykaż, że** $|\\sphericalangle CBK|=|\\sphericalangle KDM|$.', rysunek=fig5(),
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'},
            {'pkt': 2, 'kryterium': '$|\\sphericalangle KBC|=|\\sphericalangle KAC|$ oraz uzasadnienie, że na czworokącie $ADKM$ można opisać okrąg, albo okrąg na $ADKM$ i $|\\sphericalangle KAM|=|\\sphericalangle KDM|$.'},
            {'pkt': 1, 'kryterium': '$|\\sphericalangle KBC|=|\\sphericalangle KAC|$ albo uzasadnienie, że na czworokącie $ADKM$ można opisać okrąg.'}],
   odpowiedz='dowód', hint=['$CD$ jest osią symetrii trójkąta, a $K$ leży na niej: $|\\sphericalangle KBC|=|\\sphericalangle KAC|$.', 'Kąty $ADK$ i $AMK$ są proste, więc na czworokącie $ADKM$ można opisać okrąg; porównaj kąty wpisane oparte na łuku $KM$.'],
   rozwiazanie='Z symetrii $|\\sphericalangle KBC|=|\\sphericalangle KAM|$. Kąty $ADK$ i $AMK$ są proste, więc $ADKM$ jest wpisany w okrąg o średnicy $AK$, a kąty $KDM$ i $KAM$ są oparte na tym samym łuku. Stąd $|\\sphericalangle CBK|=|\\sphericalangle KAM|=|\\sphericalangle KDM|$.')

tw('6', 4, 'Żarówki sprzedawane w pewnym sklepie pochodzą z trzech fabryk: $\\mathcal F_1$, $\\mathcal F_2$, $\\mathcal F_3$. Stosunek liczby żarówek dostarczonych przez fabryki $\\mathcal F_1$, $\\mathcal F_2$ oraz $\\mathcal F_3$ jest – odpowiednio – równy $1:3:4$. Wadliwych jest $6\\%$ żarówek z fabryki $\\mathcal F_1$, $4\\%$ – z fabryki $\\mathcal F_2$ i $3\\%$ – z fabryki $\\mathcal F_3$.\n\n**Oblicz prawdopodobieństwo zdarzenia polegającego na tym, że żarówka losowo wybrana w tym sklepie pochodzi z fabryki $\\mathcal F_1$, jeśli wiadomo, że jest wadliwa.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac15$.'},
            {'pkt': 3, 'kryterium': 'Obliczenie $P(B)=\\frac{0{,}30}{8}=0{,}0375$ (prawdopodobieństwo całkowite).'},
            {'pkt': 2, 'kryterium': '$P(A_i)=\\frac18,\\frac38,\\frac48$ oraz $P(B|A_i)=0{,}06;\\ 0{,}04;\\ 0{,}03$.'},
            {'pkt': 1, 'kryterium': 'Prawdopodobieństwa $P(A_1),P(A_2),P(A_3)$ albo $P(B|A_1),P(B|A_2),P(B|A_3)$.'}],
   odpowiedz='$\\frac15$', hint=['$P(A_1)=\\frac18$, $P(A_2)=\\frac38$, $P(A_3)=\\frac48$; $B$ – żarówka wadliwa.', 'Prawdopodobieństwo całkowite daje $P(B)$, a wzór Bayesa: $P(A_1|B)=\\frac{P(A_1)P(B|A_1)}{P(B)}$.'],
   rozwiazanie='$P(B)=\\frac18\\cdot0{,}06+\\frac38\\cdot0{,}04+\\frac48\\cdot0{,}03=\\frac{0{,}30}{8}$, $P(A_1|B)=\\frac{0{,}06/8}{0{,}30/8}=\\frac15$.')

tw('7', 4, 'Nieskończony ciąg geometryczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Suma wszystkich wyrazów tego ciągu jest równa $2$. Suma sześcianów wszystkich wyrazów ciągu $(a_n)$ jest równa $24$.\n\n**Wyznacz wzór ogólny na $n$-ty wyraz ciągu $(a_n)$.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $a_n=3\\cdot\\left(-\\frac12\\right)^{n-1}$.'},
            {'pkt': 3, 'kryterium': 'Rozwiązanie równania z jedną niewiadomą $q$ (lub $a_1$).'},
            {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą, np. $\\frac{[2(1-q)]^3}{1-q^3}=24$.'},
            {'pkt': 1, 'kryterium': '$a_1=2(1-q)$ albo układ $\\frac{a_1}{1-q}=2$, $\\frac{a_1^3}{1-q^3}=24$.'}],
   uwagi=['Rozwiązanie oparte na sumie $n$ początkowych wyrazów zamiast sumy szeregu: 0 pkt.'],
   odpowiedz='$a_n=3\\cdot\\left(-\\frac12\\right)^{n-1}$', hint=['Sześciany wyrazów tworzą ciąg geometryczny o ilorazie $q^3$; obie sumy istnieją, bo $|q|<1$.', 'Podstaw $a_1=2(1-q)$ i skróć $1-q^3=(1-q)(1+q+q^2)$.'],
   rozwiazanie='$\\frac{8(1-q)^3}{1-q^3}=24\\Rightarrow(1-q)^2=3(1+q+q^2)\\Rightarrow2q^2+5q+2=0$, $q=-\\frac12$ ($q=-2$ odpada), $a_1=3$.')

tw('8', 4, 'Trzywyrazowy ciąg $(x,y,z)$ jest geometryczny. Jeżeli w tym ciągu pomniejszymy trzeci wyraz o $12$, a pozostałe wyrazy pozostawimy bez zmian, to otrzymamy ciąg arytmetyczny. Jeżeli drugi i trzeci wyraz tak otrzymanego ciągu arytmetycznego pomniejszymy o $3$, to otrzymamy nowy ciąg geometryczny.\n\n**Oblicz $x$, $y$ oraz $z$.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $(3,9,27)$ oraz $\\left(\\frac13,\\frac73,\\frac{49}{3}\\right)$.'},
            {'pkt': 3, 'kryterium': 'Obliczenie $q=3$ i $q=7$ albo równanie z jedną niewiadomą $x$ (lub $y$, $z$) i jego rozwiązanie z jednym błędem.'},
            {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą, np. $3x^2-10x+3=0$, albo układ dwóch niezależnych równań z dwiema niewiadomymi.'},
            {'pkt': 1, 'kryterium': 'Układ równań wynikający z warunków zadania.'}],
   uwagi=['Przyjęcie $y=\\sqrt{xz}$: co najwyżej 3 pkt.', 'Pomylenie ciągu geometrycznego z arytmetycznym: 0 pkt.'],
   odpowiedz='$(3,9,27)$ lub $\\left(\\frac13,\\frac73,\\frac{49}3\\right)$', hint=['Zapisz trzy warunki: $y^2=xz$, $2y=x+z-12$, $(y-3)^2=x(z-15)$.', 'Odejmij pierwsze równanie od trzeciego: $-6y+9=-15x$, czyli $y=\\frac{5x+3}{2}$; potem $z=4x+15$.'],
   rozwiazanie='$y=\\frac{5x+3}2$, $z=4x+15$, $\\left(\\frac{5x+3}2\\right)^2=x(4x+15)\\iff9x^2-30x+9=0\\iff3x^2-10x+3=0$, $x=3$ lub $x=\\frac13$. Oba ciągi spełniają warunki: $(3,9,27)$ i $\\left(\\frac13,\\frac73,\\frac{49}3\\right)$.')

tw('9', 4, 'Pole czworokąta $ABCD$ wpisanego w okrąg jest równe $44$. Boki $AB$ i $BC$ są prostopadłe, a ponadto $|AB|=5$ oraz $|BC|=12$.\n\n**Oblicz obwód tego czworokąta.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $32$.'},
            {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą, np. $c^2+\\left(\\frac{28}c\\right)^2=169$, albo $(c+d)^2=225$.'},
            {'pkt': 2, 'kryterium': 'Układ $\\frac12cd=14$ oraz $c^2+d^2=169$.'},
            {'pkt': 1, 'kryterium': 'Pole trójkąta $ACD$ równe $14$ i zauważenie, że trójkąt $ACD$ jest prostokątny.'}],
   odpowiedz='$32$', hint=['Kąt $ABC$ jest prosty i wpisany, więc $AC$ jest średnicą; kąt $ADC$ też jest prosty.', '$P_{ABC}=30$, więc $P_{ACD}=14$: $cd=28$ i $c^2+d^2=|AC|^2=169$. Policz $(c+d)^2$.'],
   rozwiazanie='$|AC|=13$, $cd=28$, $(c+d)^2=169+56=225$, $c+d=15$. Obwód: $5+12+15=32$.')

tw('10', 4, '**Rozwiąż równanie**\n$$\\sin(2x)+\\cos x-\\sin x=\\frac12 .$$\n' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x=\\frac\\pi3+2k\\pi$, $x=-\\frac\\pi3+2k\\pi$, $x=-\\frac\\pi6+2k\\pi$, $x=\\frac{7\\pi}6+2k\\pi$, $k\\in\\mathbb Z$.'},
            {'pkt': 3, 'kryterium': 'Rozwiązanie w $\\mathbb R$ jednego z równań: $\\cos x=\\frac12$ albo $\\sin x=-\\frac12$.'},
            {'pkt': 2, 'kryterium': 'Alternatywa: $\\cos x=\\frac12$ lub $\\sin x=-\\frac12$.'},
            {'pkt': 1, 'kryterium': 'Zastosowanie wzoru na $\\sin2x$: $2\\sin x\\cos x+\\cos x-\\sin x=\\frac12$.'}],
   odpowiedz='$x=\\pm\\frac\\pi3+2k\\pi\\ \\vee\\ x=-\\frac\\pi6+2k\\pi\\ \\vee\\ x=\\frac{7\\pi}6+2k\\pi$', hint=['Rozpisz $\\sin2x=2\\sin x\\cos x$ i przenieś $\\frac12$ na lewą stronę.', 'Grupuj: $\\cos x(2\\sin x+1)-\\frac12(2\\sin x+1)=0$.'],
   rozwiazanie='$\\left(\\cos x-\\frac12\\right)(2\\sin x+1)=0$, więc $\\cos x=\\frac12$ albo $\\sin x=-\\frac12$.')

tw('11', 5, '**Wyznacz wszystkie wartości parametru $m$, dla których równanie** $$x^2+mx-m=0$$ **ma dwa różne rozwiązania rzeczywiste $x_1$ oraz $x_2$ spełniające warunek**\n$$x_1^4+x_2^4+4\\cdot x_1^3\\cdot x_2^3\\ge8 .$$\n' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in(-\\infty,-4)\\cup\\left[\\sqrt2,+\\infty\\right)$.'},
            {'pkt': 4, 'kryterium': 'Rozwiązanie nierówności $m^4+2m^2-8\\ge0$: $m\\in\\left(-\\infty,-\\sqrt2\\right]\\cup\\left[\\sqrt2,+\\infty\\right)$ oraz warunku $\\Delta>0$.'},
            {'pkt': 3, 'kryterium': 'Nierówność z niewiadomą $m$, np. $[m^2+2m]^2-2m^2-4m^3\\ge8$, oraz $\\Delta>0$.'},
            {'pkt': 2, 'kryterium': 'Postać do wzorów Viète’a: $[(x_1+x_2)^2-2x_1x_2]^2-2(x_1x_2)^2+4(x_1x_2)^3\\ge8$ oraz $\\Delta>0$.'},
            {'pkt': 1, 'kryterium': 'Rozwiązanie warunku $\\Delta>0$: $m\\in(-\\infty,-4)\\cup(0,+\\infty)$.'}],
   uwagi=['Trzy etapy jak w schemacie CKE do oryginału: $\\Delta>0$ (1 pkt), warunek z pierwiastkami (3 pkt), część wspólna (1 pkt). Warunek $\\Delta\\ge0$ zamiast $\\Delta>0$: 0 pkt za I etap.'],
   odpowiedz='$m\\in(-\\infty,-4)\\cup\\left[\\sqrt2,+\\infty\\right)$', hint=['Dwa różne pierwiastki: $\\Delta=m^2+4m>0$.', '$x_1^4+x_2^4=\\big((x_1+x_2)^2-2x_1x_2\\big)^2-2(x_1x_2)^2$; podstaw $x_1+x_2=-m$, $x_1x_2=-m$.'],
   rozwiazanie='$\\Delta>0\\iff m\\in(-\\infty,-4)\\cup(0,\\infty)$. Warunek: $(m^2+2m)^2-2m^2-4m^3\\ge8\\iff m^4+2m^2-8\\ge0\\iff(m^2-2)(m^2+4)\\ge0\\iff|m|\\ge\\sqrt2$. Część wspólna: $(-\\infty,-4)\\cup\\left[\\sqrt2,\\infty\\right)$.')

tw('12', 5, 'Ostrosłup prawidłowy czworokątny $ABCDS$ o podstawie $ABCD$ ma objętość równą $12\\sqrt3$. Ten ostrosłup przecięto płaszczyzną $\\pi$, która:\n\n- jest prostopadła do ściany bocznej $CDS$,\n- przechodzi przez środek $K$ krawędzi $AD$ oraz środek $L$ krawędzi $BC$,\n- przecina krawędź $CS$ w punkcie $M$ oraz krawędź $DS$ w punkcie $N$,\n- tworzy z płaszczyzną podstawy kąt o mierze $60^\\circ$.\n\nPrzekrój $KLMN$ jest trapezem równoramiennym.\n\n**Oblicz pole trapezu $KLMN$.** ' + Z, rysunek=fig12(),
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $\\frac{45}{8}$.'},
            {'pkt': 4, 'kryterium': 'Obliczenie $a=6$ oraz $|MN|=\\frac14a=\\frac32$ i wysokości trapezu $\\frac a4=\\frac32$.'},
            {'pkt': 3, 'kryterium': 'Obliczenie $a=6$ oraz jednej z wielkości: $|MN|$ albo wysokości trapezu.'},
            {'pkt': 2, 'kryterium': 'Obliczenie krawędzi podstawy $a=6$ (albo $|MN|$ i wysokości trapezu w zależności od $a$).'},
            {'pkt': 1, 'kryterium': 'Wysokość ostrosłupa w zależności od krawędzi podstawy: $H=\\frac{a\\sqrt3}{6}$.'}],
   odpowiedz='$\\frac{45}{8}$', hint=['Narysuj przekrój przez $S$, środek $P$ odcinka $KL$ i środek $Q$ krawędzi $CD$: płaszczyzna $\\pi$ to prosta $PR\\perp SQ$, nachylona pod kątem $60^\\circ$.', 'W trójkącie $PQR$ kąt przy $Q$ ma $30^\\circ$, więc ściana boczna jest nachylona pod kątem $30^\\circ$: $H=\\frac a2\\operatorname{tg}30^\\circ=\\frac{a\\sqrt3}6$.'],
   rozwiazanie='$V=\\frac13a^2\\cdot\\frac{a\\sqrt3}6=12\\sqrt3\\Rightarrow a=6$. $|PR|=\\frac a2\\sin30^\\circ=\\frac32$, $|QR|=\\frac a2\\cos30^\\circ$, $|QS|=\\frac{a}{2\\cos30^\\circ}$, więc $\\frac{|SR|}{|SQ|}=1-\\cos^230^\\circ=\\frac14$ i $|MN|=\\frac32$. $P=\\frac12\\left(6+\\frac32\\right)\\cdot\\frac32=\\frac{45}8$.')

W13 = 'W kartezjańskim układzie współrzędnych $(x,y)$ rozważamy wszystkie trójkąty prostokątne $ABC$, w których $C=(0,0)$, wierzchołek $B$ leży na dodatniej półosi $Oy$, wierzchołek $A$ leży na dodatniej półosi $Ox$, natomiast bok $AB$ jest zawarty w prostej przechodzącej przez punkt $K=(2,3)$.'

tw('13.1', 2, '**Wykaż, że** pole $P$ trójkąta $ABC$ w zależności od współczynnika kierunkowego $a$ prostej $AB$ jest określone wzorem $$P(a)=\\frac{-4a^2+12a-9}{2a}.$$', wstep=W13,
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'},
            {'pkt': 1, 'kryterium': 'Wyznaczenie $x_A=\\frac{2a-3}{a}$ oraz $y_B=3-2a$.'}],
   odpowiedz='dowód', hint=['Prosta przez $K$: $y=a(x-2)+3$. Znajdź jej punkty przecięcia z osiami.', '$B=(0,\\,3-2a)$, $A=\\left(\\frac{2a-3}{a},\\,0\\right)$; pole to połowa iloczynu przyprostokątnych.'],
   rozwiazanie='$P=\\frac12\\cdot\\frac{2a-3}{a}\\cdot(3-2a)=\\frac{-(2a-3)^2}{2a}=\\frac{-4a^2+12a-9}{2a}$ (przy czym $a<0$).')

tw('13.2', 4, 'Funkcja $P$ jest określona wzorem $P(a)=\\dfrac{-4a^2+12a-9}{2a}$ dla $a\\in(-\\infty,0)$.\n\n**Wyznacz równanie prostej zawierającej przeciwprostokątną $AB$ tego z rozważanych trójkątów, który ma najmniejsze pole.** ' + Z, wstep=W13,
   schemat=[{'pkt': 4, 'kryterium': 'Uzasadnienie minimum dla $a=-\\frac32$ i równanie prostej: $y=-\\frac32x+6$.'},
            {'pkt': 3, 'kryterium': 'Uzasadnienie (np. badanie monotoniczności), że $P$ przyjmuje wartość najmniejszą dla $a=-\\frac32$, albo nierówność między średnimi z warunkiem równości.'},
            {'pkt': 2, 'kryterium': 'Obliczenie miejsca zerowego pochodnej: $a=-\\frac32$.'},
            {'pkt': 1, 'kryterium': 'Pochodna funkcji $P$, np. $P\'(a)=\\frac{-8a^2+18}{4a^2}$, albo zapis nierówności między średnimi liczb $-2a$ i $-\\frac9{2a}$.'}],
   uwagi=['Pochodna ilorazu liczona jako iloraz pochodnych: 0 pkt.', 'Brak uzasadnienia, że w $a=-\\frac32$ jest wartość najmniejsza: co najwyżej 2 pkt.'],
   odpowiedz='$y=-\\frac32x+6$', hint=['$P(a)=-2a+6-\\frac9{2a}$; licz pochodną albo użyj nierówności między średnimi dla dodatnich $-2a$ i $-\\frac9{2a}$.', '$P\'(a)=-2+\\frac9{2a^2}$; zbadaj znak w $(-\\infty,0)$.'],
   rozwiazanie='$P\'(a)=\\frac{9-4a^2}{2a^2}<0$ dla $a<-\\frac32$ i $>0$ dla $-\\frac32<a<0$, więc minimum w $a=-\\frac32$ ($P=12$). Prosta: $y=-\\frac32(x-2)+3=-\\frac32x+6$.')

# ---------- kontrola rachunków ----------
assert math.isclose(25 ** (.5 * math.log(48, 5) - 2 * math.log(2, 5)), 3)
b = math.log(4, 3) * math.log(7, 2) * math.log(27, 7); assert math.isclose(b, 6) and math.isclose(3 / (2 * b), 2 ** -2)
assert math.comb(8, 2) * math.comb(6, 2) * 5 * 4 * 3 * 2 == 50400 == math.comb(5, 4) * math.factorial(8) // 4
fp = lambda a, x: ((2 * a * x + 1) * (x + 1) - (a * x * x + x)) / (x + 1) ** 2
assert math.isclose(fp(-2, -2), 1) and all(abs(fp(a / 10, a / 10) + a / 20) > 1e-9 for a in range(-60, 60) if a not in (-20, -10))
import random
for _ in range(2000):
    x, y = random.uniform(-9, 9), random.uniform(-9, 9)
    assert math.isclose(2 * (x * x + y * y + 4 - x * y - 2 * x - 2 * y), (x - y) ** 2 + (x - 2) ** 2 + (y - 2) ** 2, abs_tol=1e-9)
# zad. 5: współrzędne, sprawdzenie równości kątów
A_, B_, C_, D_ = (-3.0, 0.0), (3.0, 0.0), (0.0, 5.0), (0.0, 0.0)
for ky in (0.5, 1.5, 3.0):
    K = (0.0, ky); u = ((A_[0] - C_[0]) / math.dist(A_, C_), (A_[1] - C_[1]) / math.dist(A_, C_))
    t = (K[0] - C_[0]) * u[0] + (K[1] - C_[1]) * u[1]; M = (C_[0] + t * u[0], C_[1] + t * u[1])
    ang = lambda v, p, q: math.acos(((p[0] - v[0]) * (q[0] - v[0]) + (p[1] - v[1]) * (q[1] - v[1])) / (math.dist(v, p) * math.dist(v, q)))
    assert math.isclose(ang(B_, C_, K), ang(D_, K, M))
P = Fr(1, 8) * Fr(6, 100) + Fr(3, 8) * Fr(4, 100) + Fr(4, 8) * Fr(3, 100); assert Fr(1, 8) * Fr(6, 100) / P == Fr(1, 5)
q = Fr(-1, 2); a1 = 2 * (1 - q); assert a1 == 3 and a1 / (1 - q) == 2 and a1 ** 3 / (1 - q ** 3) == 24 and 2 * 4 - 10 + 2 == 0
for x, y, z in ((Fr(3), Fr(9), Fr(27)), (Fr(1, 3), Fr(7, 3), Fr(49, 3))):
    assert y * y == x * z and 2 * y == x + z - 12 and (y - 3) ** 2 == x * (z - 15)
assert 3 * 9 - 30 + 3 == 0
c_, d_ = (15 + math.sqrt(113)) / 2, (15 - math.sqrt(113)) / 2; assert math.isclose(c_ * d_ / 2, 14) and math.isclose(c_ * c_ + d_ * d_, 169) and 30 + 14 == 44
f10 = lambda x: math.sin(2 * x) + math.cos(x) - math.sin(x) - .5
assert all(abs(f10(x)) < 1e-12 for x in (math.pi / 3, -math.pi / 3, -math.pi / 6, 7 * math.pi / 6))
for m in (-6, -4.5, 1.5, 2, 5):
    r = sorted(((-m + s * math.sqrt(m * m + 4 * m)) / 2) for s in (1, -1)); assert (r[0] ** 4 + r[1] ** 4 + 4 * (r[0] * r[1]) ** 3 >= 8 - 1e-9)
for m in (0.5, 1, 1.4):
    r = [(-m + s * math.sqrt(m * m + 4 * m)) / 2 for s in (1, -1)]; assert r[0] ** 4 + r[1] ** 4 + 4 * (r[0] * r[1]) ** 3 < 8
a = 6; H = a * math.sqrt(3) / 6; assert math.isclose(a * a * H / 3, 12 * math.sqrt(3))
SQ = math.hypot(a / 2, H); QR = (a / 2) * (a / 2) / SQ; MN = a * (1 - QR / SQ); PR = (a / 2) * H / SQ
assert math.isclose(MN, 1.5) and math.isclose(PR, 1.5) and math.isclose((a + MN) / 2 * PR, 45 / 8) and math.isclose(math.degrees(math.atan2(H, a / 2)), 30)
Pa = lambda a: (-4 * a * a + 12 * a - 9) / (2 * a); assert all(math.isclose(Pa(a), .5 * (2 - 3 / a) * (3 - 2 * a)) for a in (-5, -1, -.3))
assert Pa(-1.5) == 12 and min(Pa(-i / 1000) for i in range(1, 20000)) >= 12 - 1e-9

B.zapisz()
