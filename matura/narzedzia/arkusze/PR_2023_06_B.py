#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza CKE PR czerwiec 2023 → dopisywane do PR-2023-06.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from fractions import Fraction as Fr
from wspolne import Blizniaki
from rysunki import Svg

A = Blizniaki('PR-2023-06', 'matura PR, czerwiec 2023', dop='matury PR, czerwiec 2023')
tw = A.tw
Z = '**Zapisz obliczenia.**'


# ---------- rysunki ----------
def fig6():
    s = Svg(290, 238); k = 25; al = math.acos(1 / 4); P = lambda x, y: (28 + x * k, 212 - y * k); u = (math.cos(al), math.sin(al))
    r = 15 ** .5; A_, B, Pp = (0, 0), (4, 0), (5, 0); C, Q = (2 * u[0], 2 * u[1]), (5 * u[0], 5 * u[1]); D = (B[0] + (C[0] - B[0]) / 4, C[1] / 4)
    s.circle(P(5, r), r * k)
    s.line(P(-.6, 0), P(7.6, 0)); s.line(P(-.5 * u[0], -.5 * u[1]), P(7 * u[0], 7 * u[1]))
    e = ((C[0] - B[0]) / 4, C[1] / 4); s.line(P(B[0] - .9 * e[0], -.9 * e[1]), P(C[0] + .9 * e[0], C[1] + .9 * e[1])); s.line(P(*A_), P(*D), w=1)
    for p, n, dx, dy in ((A_, 'A', 11, 17), (B, 'B', -5, 17), (Pp, 'P', 2, 17), (C, 'C', 14, -3), (D, 'D', 11, -5), (Q, 'Q', -12, -2)):
        s.dot(P(*p), r=2.2); q = P(*p); s.text((q[0] + dx, q[1] + dy), n)
    s.text((P(5, r)[0], P(5, r)[1] + 5), 'okrąg O', italic=False)
    return s.svg()


r32 = 32 ** .5
V12 = {'D': (-6, 0), 'B': (6, 0), 'E': (-4, 0), 'A': (-2, -r32), 'C': (-46 / 9, 5 / 9 * r32)}
def fig12():
    s = Svg(230, 216); k = 88 / 6; P = lambda n: (115 + V12[n][0] * k, 106 - V12[n][1] * k)
    s.circle((115, 106), 88); s.poly([P(n) for n in 'ABCD']); s.line(P('A'), P('C')); s.line(P('B'), P('D'))
    for v, a, b in (('A', 'B', 'D'), ('C', 'D', 'B')):
        p = P(v); w = []
        for q in (P(a), P(b)): d = math.dist(p, q); w.append(((q[0] - p[0]) / d * 9, (q[1] - p[1]) / d * 9))
        s.poly([(p[0] + w[0][0], p[1] + w[0][1]), (p[0] + w[0][0] + w[1][0], p[1] + w[0][1] + w[1][1]), (p[0] + w[1][0], p[1] + w[1][1])], close=False, w=1)
    for n, dx, dy in (('A', -2, 17), ('B', 11, 5), ('C', -9, -4), ('D', -11, 5), ('E', 11, -6)): p = P(n); s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


def fig13():
    s = Svg(210, 250); h = 168; A_, B, C = (30, 222), (150, 222), (112, 186)
    D, E, F = ((p[0], p[1] - h) for p in (A_, B, C))
    s.poly([A_, B, E, D]); s.line(D, F); s.line(E, F)
    for u, v in ((A_, C), (B, C), (C, F)): s.line(u, v, dash=True)
    s.line(A_, E)
    for p, n, x, y in ((A_, 'A', -9, 12), (B, 'B', 9, 12), (C, 'C', 11, -3), (D, 'D', -10, 3), (E, 'E', 11, 5), (F, 'F', 3, -6), (((A_[0] + E[0]) / 2, (A_[1] + E[1]) / 2), 'd', -9, -3), ((B[0], B[1] - h / 2), 'h', 9, 4)):
        s.text((p[0] + x, p[1] + y), n)
    return s.svg()


# ---------- zadania ----------
tw('1', 2, 'Dane są liczby\n$$a=27^{\\log_312}\\quad\\text{oraz}\\quad b=\\frac{\\log_22027}{\\log_{16}2027}.$$\n**Oblicz $a-b$.** ' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawne obliczenie: $a-b=1724$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $a=12^3$ albo $b=4$.'}], odpowiedz='$a-b=1724$',
   hint=['Zapisz $27$ jako potęgę trójki i skorzystaj z definicji logarytmu.', 'Zamień logarytm o podstawie $16$ na logarytmy o podstawie $2$. Co się skróci?'],
   rozwiazanie='$a=\\left(3^3\\right)^{\\log_312}=\\left(3^{\\log_312}\\right)^3=12^3=1728$. $\\log_{16}2027=\\frac{\\log_22027}{\\log_216}$, więc $b=\\log_216=4$. $a-b=1724$.')

tw('2', 3, 'Wśród $n$ różnych książek są trzy tomy pewnej powieści. Wszystkie te $n$ książek ustawiamy na półce jedna obok drugiej. Liczba wszystkich takich ustawień jest $22$ razy większa od liczby wszystkich takich ustawień tych $n$ książek, w których trzy tomy powieści zajmują trzy kolejne miejsca (w dowolnej kolejności).\n\n**Oblicz $n$.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $n=12$.'}, {'pkt': 2, 'kryterium': 'Równanie z niewiadomą $n$, np. $n!=22\\cdot(n-2)!\\cdot3!$.'},
            {'pkt': 1, 'kryterium': 'Liczba wszystkich ustawień $n!$ albo liczba $n-2$ sposobów wyboru trzech kolejnych miejsc, albo potraktowanie trzech tomów jak jednej książki i liczba ustawień $(n-2)!$.'}],
   odpowiedz='$n=12$', hint=['Wyobraź sobie, że trzy tomy powieści są sklejone w jeden blok. Ile przedmiotów stoi wtedy na półce?', 'Wewnątrz bloku tomy mogą stać w różnej kolejności. Ułóż równanie, a potem podziel obie strony przez $(n-2)!$.'],
   rozwiazanie='$n!=22\\cdot(n-2)!\\cdot3!$. Po podzieleniu przez $(n-2)!$: $n(n-1)=132$, $n^2-n-132=0$, $(n-12)(n+11)=0$. Ponieważ $n\\ge3$, mamy $n=12$.')

tw('3', 3, 'Prawdopodobieństwo, że pewien autobus odjedzie z przystanku z opóźnieniem pojedynczego dnia, jest równe $0{,}2$. Opóźnienia w różnych dniach są od siebie niezależne.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że w okresie sześciu dni wystąpią co najwyżej dwa takie dni, w których autobus odjedzie z opóźnieniem. Wynik podaj w ułamku dziesiętnym w zaokrągleniu do części setnych.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $0{,}90$.'}, {'pkt': 2, 'kryterium': 'Zapisanie prawdopodobieństwa jako sumy trzech składników ze wzoru Bernoullego dla $k=0$, $k=1$, $k=2$.'},
            {'pkt': 1, 'kryterium': 'Ustalenie danych schematu Bernoullego: $n=6$, $k\\le2$, $p=\\frac15$, $q=\\frac45$.'}],
   uwagi=['Trzy poprawne prawdopodobieństwa, z których nie wynika, że trzeba je dodać: co najwyżej $1$ pkt.'], odpowiedz='$P(A)\\approx0{,}90$',
   hint=['Każdego dnia są dwie możliwości: opóźnienie albo jego brak. Jaki schemat opisuje powtarzanie takiej próby?', 'Które liczby dni z opóźnieniem mieszczą się w zwrocie „co najwyżej dwa”? Dla każdej oblicz prawdopodobieństwo osobno.'],
   rozwiazanie='$n=6$, $p=0{,}2$, $q=0{,}8$. $P(A)=0{,}8^6+6\\cdot0{,}2\\cdot0{,}8^5+15\\cdot0{,}2^2\\cdot0{,}8^4=0{,}8^4(0{,}64+0{,}96+0{,}6)=2{,}2\\cdot0{,}4096\\approx0{,}90$.')

tw('4', 3, 'Funkcja $f$ jest określona wzorem $f(x)=x^3-3x^2+4x$ dla każdego $x\\in\\mathbb R$. Punkt $P=(x_0,12)$ należy do wykresu funkcji $f$.\n\n**Oblicz $x_0$ oraz wyznacz równanie stycznej do wykresu funkcji $f$ w punkcie $P$.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $x_0=3$ oraz $y=13x-27$.'}, {'pkt': 2, 'kryterium': 'Obliczenie $x_0=3$ i wyznaczenie pochodnej $f\'(x)=3x^2-6x+4$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $x_0=3$ albo wyznaczenie pochodnej.'}],
   odpowiedz='$x_0=3$, $y=13x-27$', hint=['Ułóż równanie, z którego obliczysz $x_0$. Cztery wyrazy po jednej stronie można pogrupować w pary.', 'Oblicz pochodną i jej wartość w punkcie $x_0$. Wyraz wolny stycznej wyznaczysz z tego, że przechodzi ona przez $P$.'],
   rozwiazanie='$x_0^3-3x_0^2+4x_0-12=0$, $(x_0-3)(x_0^2+4)=0$, a $x_0^2+4\\gt0$, więc $x_0=3$. $f\'(x)=3x^2-6x+4$, $f\'(3)=13$. $12=13\\cdot3+b$, $b=-27$. Styczna: $y=13x-27$.')

tw('5', 3, '**Wykaż, że dla każdej liczby rzeczywistej dodatniej $a$ prawdziwa jest nierówność**\n$$a^2+\\frac{54}a\\ge27.$$',
   schemat=[{'pkt': 3, 'kryterium': 'Pełny dowód: postać $(a-3)^2(a+6)\\ge0$ (albo równoważna) i uzasadnienie jej prawdziwości z powołaniem się na założenie $a\\gt0$; albo zastosowanie nierówności między średnimi doprowadzone do tezy; albo wykazanie, że $f(a)=a^2+\\frac{54}a$ ma dla $a=3$ wartość najmniejszą równą $27$.'},
            {'pkt': 2, 'kryterium': 'Postać $(a-3)^2(a+6)\\ge0$ albo $\\frac{(a-3)^2(a+6)}a\\ge0$; albo nierówność między średnimi dla dodatnich liczb $a^2$, $\\frac{27}a$, $\\frac{27}a$; albo uzasadnienie, że funkcja $f$ osiąga wartość najmniejszą dla $a=3$.'},
            {'pkt': 1, 'kryterium': 'Istotny postęp, np. nierówność równoważna $a^3-27a+54\\ge0$ (z powołaniem się na $a\\gt0$) albo pochodna $f\'(a)=2a-\\frac{54}{a^2}$ i jej miejsce zerowe.'}],
   odpowiedz='dowód', hint=['Usuń ułamek, mnożąc nierówność przez $a$. Zapisz, dlaczego wolno to zrobić bez zmiany zwrotu.', 'Poszukaj pierwiastka wielomianu $a^3-27a+54$ wśród dzielników liczby $54$ i rozłóż wielomian na czynniki.'],
   rozwiazanie='$a\\gt0$, więc nierówność jest równoważna nierówności $a^3-27a+54\\ge0$. Ponieważ $a^3-27a+54=(a-3)(a^2+3a-18)=(a-3)^2(a+6)$, a dla $a\\gt0$ mamy $(a-3)^2\\ge0$ i $a+6\\gt0$, iloczyn jest nieujemny. Nierówność jest prawdziwa.')

tw('6', 3, 'Dany jest okrąg $\\mathcal{O}$. Przez punkt $A$ poprowadzono dwie proste, które są styczne do tego okręgu w punktach – odpowiednio – $P$ oraz $Q$. Przez punkt $B$ leżący na odcinku $AP$ poprowadzono styczną do tego okręgu w punkcie $D$, która przecięła odcinek $AQ$ w punkcie $C$ (zobacz rysunek).\n\n**Wykaż, że jeżeli $|AP|=5\\cdot|BP|$ oraz $|CD|=3\\cdot|BD|$, to $|AB|=|BC|$ i odcinek $AC$ jest dwa razy krótszy od odcinka $AB$.**', rysunek=fig6(),
   schemat=[{'pkt': 3, 'kryterium': 'Pełny dowód: uzasadnienie, że $|AB|=|BC|$ oraz $|AB|=2\\cdot|AC|$.'}, {'pkt': 2, 'kryterium': 'Wyrażenie długości odcinków $AP$, $AQ$, $BD$, $CD$, $CQ$ za pomocą tej samej zmiennej, np. $5x$, $5x$, $x$, $3x$, $3x$.'},
            {'pkt': 1, 'kryterium': 'Równość wynikająca z twierdzenia o odcinkach stycznych: $|BD|=|BP|$ albo $|AP|=|AQ|$, albo $|CQ|=|CD|$.'}],
   odpowiedz='dowód', hint=['Z każdego z punktów $A$, $B$, $C$ wychodzą dwa odcinki styczne do okręgu. Które odcinki mają równe długości?', 'Przyjmij $|BP|=x$ i zapisz za pomocą $x$ wszystkie odcinki na rysunku. Na końcu oblicz boki trójkąta $ABC$.'],
   rozwiazanie='Niech $|BP|=x$. Z twierdzenia o odcinkach stycznych $|BD|=|BP|=x$, a z założenia $|CD|=3x$, więc $|CQ|=|CD|=3x$. $|AQ|=|AP|=5x$. Zatem $|AB|=5x-x=4x$, $|BC|=x+3x=4x$ i $|AC|=5x-3x=2x$. Stąd $|AB|=|BC|$ oraz $|AB|=2\\cdot|AC|$.')

tw('7', 4, 'Dany jest nieskończony szereg geometryczny\n$$\\begin{aligned}3x&-\\frac{6x}{x+1}+\\frac{12x}{(x+1)^2}\\\\&-\\frac{24x}{(x+1)^3}+\\ldots\\end{aligned}$$\n**Wyznacz wszystkie wartości zmiennej $x$ (różnej od $0$ i od $-1$), dla których suma tego szeregu istnieje i jest równa $6$.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Zbiór wartości $x$, dla których suma istnieje: $(-\\infty,-3)\\cup(1,+\\infty)$, oraz wynik $x=3$.'},
            {'pkt': 3, 'kryterium': 'Wyznaczenie zbioru $(-\\infty,-3)\\cup(1,+\\infty)$ i zapisanie równania na sumę; albo zapisanie warunku $|q|\\lt1$ i rozwiązanie równania: $x=-2$, $x=3$.'},
            {'pkt': 2, 'kryterium': 'Wyznaczenie zbioru $(-\\infty,-3)\\cup(1,+\\infty)$ albo zapisanie warunku $|q|\\lt1$ i równania $\\frac{3x}{1+\\frac2{x+1}}=6$.'}, {'pkt': 1, 'kryterium': 'Zapisanie ilorazu $q=-\\frac2{x+1}$.'}],
   uwagi=['Rozwiązanie równania i sprawdzenie ilorazu dla każdej z otrzymanych liczb: $4$ pkt.', 'Rozwiązanie bez rozważenia warunku $|q|\\lt1$: co najwyżej $2$ pkt.'], odpowiedz='$x=3$',
   hint=['Podziel drugi składnik przez pierwszy. Jaki warunek musi spełniać otrzymany iloraz?', 'Warunek na iloraz oznacza, że $|x+1|\\gt2$. Dopiero potem zapisz wzór na sumę i rozwiąż równanie.'],
   rozwiazanie='$q=-\\frac2{x+1}$. Suma istnieje, gdy $|x+1|\\gt2$, czyli $x\\in(-\\infty,-3)\\cup(1,+\\infty)$. $S=\\frac{3x}{1+\\frac2{x+1}}=\\frac{3x(x+1)}{x+3}=6$, stąd $x^2-x-6=0$, $x=-2$ lub $x=3$. Warunek spełnia tylko $x=3$.')

tw('8', 4, '**Rozwiąż równanie**\n$$\\sin(4x)-\\cos x=0$$\n**w zbiorze $[0,\\pi]$.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $\\frac\\pi{10}$, $\\frac\\pi6$, $\\frac\\pi2$, $\\frac{5\\pi}6$, $\\frac{9\\pi}{10}$.'},
            {'pkt': 3, 'kryterium': 'Rozwiązanie w zbiorze liczb rzeczywistych: $x=\\frac\\pi{10}+\\frac{2k\\pi}5$ lub $x=\\frac\\pi6+\\frac{2k\\pi}3$, albo rozwiązanie jednego z równań alternatywy w podanym przedziale.'},
            {'pkt': 2, 'kryterium': 'Równość sinusów albo cosinusów, np. $\\sin(4x)=\\sin\\left(\\frac\\pi2-x\\right)$, albo iloczyn równy zeru, np. otrzymany ze wzoru na różnicę sinusów.'},
            {'pkt': 1, 'kryterium': 'Przekształcenie do równania z jedną funkcją trygonometryczną, np. $\\sin(4x)-\\sin\\left(\\frac\\pi2-x\\right)=0$.'}],
   odpowiedz='$\\frac\\pi{10}$, $\\frac\\pi6$, $\\frac\\pi2$, $\\frac{5\\pi}6$, $\\frac{9\\pi}{10}$',
   hint=['Zapisz $\\cos x$ jako sinus innego kąta.', 'Równość dwóch sinusów daje dwie serie rozwiązań. Zapisz obie, a potem podstawiaj kolejne liczby całkowite $k$ i wybierz rozwiązania z przedziału $[0,\\pi]$.'],
   rozwiazanie='$\\sin4x=\\cos x=\\sin\\left(\\frac\\pi2-x\\right)$. Zatem $4x=\\frac\\pi2-x+2k\\pi$, czyli $x=\\frac\\pi{10}+\\frac{2k\\pi}5$, lub $4x=\\pi-\\left(\\frac\\pi2-x\\right)+2k\\pi$, czyli $x=\\frac\\pi6+\\frac{2k\\pi}3$. W przedziale leżą: $\\frac\\pi{10}$, $\\frac\\pi2$, $\\frac{9\\pi}{10}$ oraz $\\frac\\pi6$, $\\frac{5\\pi}6$.')

tw('9', 4, 'W okrąg o równaniu $(x-2)^2+(y+1)^2=25$ wpisano trójkąt $ABC$. Bok $AB$ tego trójkąta jest zawarty w prostej o równaniu $3x+4y-2=0$. Wysokość $CD$ tego trójkąta dzieli bok $AB$ tak, że $|AD|=9\\cdot|DB|$.\n\n**Oblicz pole trójkąta $ABC$.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $P=15$.'}, {'pkt': 3, 'kryterium': 'Wysokość $|CD|=3$ albo współrzędne wierzchołka $C$, np. $(7,-1)$.'},
            {'pkt': 2, 'kryterium': 'Długości $|AD|=9$ i $|DB|=1$ albo współrzędne punktu $D$.'}, {'pkt': 1, 'kryterium': 'Zapisanie, że $AB$ jest średnicą okręgu (albo że środek $(2,-1)$ leży na prostej $AB$), albo współrzędne punktów $A$ i $B$.'}],
   uwagi=['Błąd merytoryczny albo błędnie odgadnięte długości odcinków $AD$ i $DB$: co najwyżej $2$ pkt.'], odpowiedz='$P=15$',
   hint=['Odczytaj środek okręgu i sprawdź jego położenie względem prostej $AB$. Ile wynosi wtedy $|AB|$?', 'Jaki jest kąt $ACB$? Wysokość poprowadzona z wierzchołka takiego kąta dzieli trójkąt na dwa trójkąty podobne.'],
   rozwiazanie='Środek $(2,-1)$ spełnia równanie prostej: $6-4-2=0$, więc $AB$ jest średnicą i $|AB|=10$. Stąd $|AD|=9$, $|DB|=1$. Kąt $ACB$ jest prosty, więc $|CD|^2=9\\cdot1=9$, $|CD|=3$. $P=\\frac12\\cdot10\\cdot3=15$.')

tw('10', 5, '**Wyznacz wszystkie wartości parametru $m$, dla których równanie**\n$$mx^2-(m-1)x-m-2=0$$\n**ma dokładnie dwa różne rozwiązania rzeczywiste $x_1$ oraz $x_2$, spełniające warunki:**\n$$x_1\\ne0,\\;\\;x_2\\ne0\\;\\text{ oraz }\\;\\frac1{x_1^2}+\\frac1{x_2^2}\\lt1.$$\n' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Pełne rozwiązanie: $m\\in\\left(-\\frac15,0\\right)\\cup\\left(0,\\frac{1+\\sqrt7}2\\right)$.'},
            {'pkt': 4, 'kryterium': 'Etap I i pełny etap II bez poprawnej części wspólnej.'},
            {'pkt': 3, 'kryterium': 'Suma punktów za etapy równa $3$, np. rozwiązanie nierówności z etapu II: $m\\in\\left(\\frac{1-\\sqrt7}2,0\\right)\\cup\\left(0,\\frac{1+\\sqrt7}2\\right)$.'},
            {'pkt': 2, 'kryterium': 'Suma punktów za etapy równa $2$, np. nierówność z jedną niewiadomą $m$ z etapu II.'},
            {'pkt': 1, 'kryterium': 'Etap I: $\\Delta\\gt0$ dla $m\\in(-\\infty,-1)\\cup\\left(-\\frac15,+\\infty\\right)$ ($1$ pkt); albo początek etapu II: zapis $\\frac{(x_1+x_2)^2-2x_1x_2}{(x_1x_2)^2}\\lt1$ ($1$ pkt).'}],
   uwagi=['Etap I (warunek $\\Delta\\gt0$): $1$ pkt. Etap II (nierówność z odwrotnościami): $3$ pkt. Etap III (część wspólna): $1$ pkt.', 'Warunek $\\Delta\\ge0$ zamiast $\\Delta\\gt0$: $0$ pkt za etap I.', 'Brak warunku $m\\ne0$ albo $m\\ne-2$: co najwyżej $4$ pkt.'],
   odpowiedz='$m\\in\\left(-\\frac15,0\\right)\\cup\\left(0,\\frac{1+\\sqrt7}2\\right)$',
   hint=['Wypisz warunki, które wynikają z treści: równanie kwadratowe, dwa różne rozwiązania, żadne nie jest zerem.', 'Sprowadź sumę odwrotności kwadratów do wspólnego mianownika. W liczniku pojawi się suma kwadratów, którą wyrazisz ze wzorów Viète’a.'],
   rozwiazanie='$m\\ne0$, $\\Delta=(m-1)^2+4m(m+2)=5m^2+6m+1\\gt0$, więc $m\\in(-\\infty,-1)\\cup\\left(-\\frac15,+\\infty\\right)$. $x_1x_2=-\\frac{m+2}m\\ne0$, więc $m\\ne-2$. Warunek: $\\frac{3m^2+2m+1}{(m+2)^2}\\lt1$, czyli $2m^2-2m-3\\lt0$, $m\\in\\left(\\frac{1-\\sqrt7}2,\\frac{1+\\sqrt7}2\\right)$. Ponieważ $-1\\lt\\frac{1-\\sqrt7}2\\lt-\\frac15$, część wspólna to $\\left(-\\frac15,0\\right)\\cup\\left(0,\\frac{1+\\sqrt7}2\\right)$.')

tw('11', 5, 'Ciąg $(a,b,c)$ jest trzywyrazowym ciągiem geometrycznym o wyrazach dodatnich. Ciąg $(2a,2b,c-2)$ jest trzywyrazowym ciągiem arytmetycznym. Ponadto spełniony jest warunek $c-b=12$.\n\n**Oblicz $a$, $b$ oraz $c$.** ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $a=1$, $b=4$, $c=16$.'}, {'pkt': 4, 'kryterium': 'Rozwiązanie równania z jedną niewiadomą, np. $a=1$ oraz $a=-50$ albo $q=4$ oraz $q=\\frac35$.'},
            {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą, np. $\\left(\\frac23a+\\frac{10}3\\right)^2=a\\left(\\frac23a+\\frac{46}3\\right)$.'},
            {'pkt': 2, 'kryterium': 'Układ warunków prowadzący do rozwiązania, np. $b^2=ac$, $2b=\\frac{2a+c-2}2$, $c-b=12$.'}, {'pkt': 1, 'kryterium': 'Zapisanie równania z własności jednego z ciągów: $2b=\\frac{2a+c-2}2$ albo $b^2=ac$.'}],
   odpowiedz='$a=1$, $b=4$, $c=16$', hint=['Jaki związek łączy środkowy wyraz ze skrajnymi w ciągu geometrycznym, a jaki w arytmetycznym?', 'Z warunku $c-b=12$ wyznacz $c$. Potem wyraź $b$ i $c$ za pomocą $a$ i wstaw do równania z ciągu geometrycznego.'],
   rozwiazanie='$c=b+12$, $4b=2a+b+10$, więc $b=\\frac{2a+10}3$, $c=\\frac{2a+46}3$. Z $b^2=ac$: $(2a+10)^2=3a(2a+46)$, $a^2+49a-50=0$, $a=1$ lub $a=-50$. Wyrazy są dodatnie, więc $a=1$, $b=4$, $c=16$.')

tw('12', 5, 'Czworokąt wypukły $ABCD$ jest wpisany w okrąg o promieniu $6$. Kąty $BAD$ i $BCD$ są proste (zobacz rysunek). Przekątne $AC$ i $BD$ tego czworokąta przecinają się w punkcie $E$ tak, że $|BE|=5\\cdot|DE|$ oraz $|BD|=2\\cdot|AE|$.\n\n**Oblicz długości boków czworokąta $ABCD$.** ' + Z, rysunek=fig12(),
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $|AB|=4\\sqrt6$, $|BC|=\\frac{20\\sqrt3}3$, $|CD|=\\frac{4\\sqrt6}3$, $|AD|=4\\sqrt3$.'},
            {'pkt': 4, 'kryterium': 'Obliczenie $|AB|=4\\sqrt6$ i $|AD|=4\\sqrt3$ oraz długości $|CE|=\\frac{10}3$ albo skali podobieństwa $\\frac13$ trójkątów $DEC$ i $AEB$.'}, {'pkt': 3, 'kryterium': 'Obliczenie $|AB|=4\\sqrt6$ i $|AD|=4\\sqrt3$.'},
            {'pkt': 2, 'kryterium': 'Obliczenie wysokości $4\\sqrt2$ trójkąta $ASE$ ($S$ – środek okręgu) albo $|CE|=\\frac{10}3$, albo skali podobieństwa $\\frac13$.'},
            {'pkt': 1, 'kryterium': 'Obliczenie $|DE|=2$, $|BE|=10$, $|AE|=6$ albo zapisanie podobieństwa trójkątów $DEC$ i $AEB$, albo równości $|AE|\\cdot|CE|=|BE|\\cdot|DE|$.'}],
   odpowiedz='$|AB|=4\\sqrt6$, $|BC|=\\frac{20\\sqrt3}3$, $|CD|=\\frac{4\\sqrt6}3$, $|AD|=4\\sqrt3$',
   hint=['Kąt prosty wpisany w okrąg opiera się na średnicy. Oblicz $|BD|$, a potem $|DE|$, $|BE|$ i $|AE|$.', 'Połącz punkt $A$ ze środkiem $S$ okręgu. Trójkąt $ASE$ jest równoramienny, więc łatwo obliczysz jego wysokość. Dla boków $BC$ i $CD$ poszukaj trójkątów podobnych.'],
   rozwiazanie='$BD$ jest średnicą, $|BD|=12$, więc $|DE|=2$, $|BE|=10$, $|AE|=6$. Niech $S$ – środek okręgu: $|SE|=4$, $|SA|=|AE|=6$. Wysokość $AP$ trójkąta $ASE$: $\\sqrt{36-4}=4\\sqrt2$, a $|DP|=4$, $|PB|=8$. $|AD|=\\sqrt{16+32}=4\\sqrt3$, $|AB|=\\sqrt{64+32}=4\\sqrt6$. $\\triangle DEC\\sim\\triangle AEB$ w skali $\\frac26=\\frac13$: $|CD|=\\frac{4\\sqrt6}3$. $|BC|=\\sqrt{144-\\frac{32}3}=\\sqrt{\\frac{400}3}=\\frac{20\\sqrt3}3$.')

tw('13', 6, 'Rozważamy wszystkie graniastosłupy prawidłowe trójkątne $ABCDEF$, w których przekątna ściany bocznej ma długość $d$ (zobacz rysunek).\n\n**a) Wyznacz zależność objętości $V$ graniastosłupa od jego wysokości $h$ i podaj dziedzinę funkcji $V(h)$.**\n\n**b) Wyznacz wysokość tego z rozważanych graniastosłupów, którego objętość jest największa.**\n\n' + Z, rysunek=fig13(),
   schemat=[{'pkt': 6, 'kryterium': 'Wzór $V(h)=\\frac{\\sqrt3}4(d^2-h^2)h$, dziedzina $(0,d)$ i wysokość $h=\\frac{\\sqrt3}3d$ wraz z uzasadnieniem, że objętość jest wtedy największa.'},
            {'pkt': 5, 'kryterium': 'Obliczenie miejsca zerowego pochodnej: $h=\\frac{\\sqrt3}3d$.'}, {'pkt': 4, 'kryterium': 'Wyznaczenie pochodnej, np. $V\'(h)=\\frac{\\sqrt3}4(d^2-3h^2)$.'}, {'pkt': 3, 'kryterium': 'Podanie dziedziny $(0,d)$.'},
            {'pkt': 2, 'kryterium': 'Wzór $V(h)=\\frac{\\sqrt3}4(d^2-h^2)\\cdot h$.'}, {'pkt': 1, 'kryterium': 'Długość krawędzi podstawy: $a=\\sqrt{d^2-h^2}$.'}],
   odpowiedz='a) $V(h)=\\frac{\\sqrt3}4(d^2-h^2)h$ dla $h\\in(0,d)$; b) $h=\\frac{\\sqrt3}3d$',
   hint=['Ściana boczna jest prostokątem. Wyraź kwadrat krawędzi podstawy przez $d$ i $h$.', 'Zapisz pole trójkąta równobocznego i objętość. Przy liczeniu pochodnej pamiętaj, że zmienną jest $h$, a $d$ jest stałą.'],
   rozwiazanie='a) $a^2=d^2-h^2$, pole podstawy: $\\frac{a^2\\sqrt3}4=\\frac{\\sqrt3}4(d^2-h^2)$. $V(h)=\\frac{\\sqrt3}4(d^2-h^2)h$, $h\\in(0,d)$. b) $V\'(h)=\\frac{\\sqrt3}4(d^2-3h^2)=0$ dla $h=\\frac{\\sqrt3}3d\\in(0,d)$. $V\'\\gt0$ w $\\left(0,\\frac{\\sqrt3}3d\\right)$ i $V\'\\lt0$ w $\\left(\\frac{\\sqrt3}3d,d\\right)$, więc dla $h=\\frac{\\sqrt3}3d$ objętość jest największa.')

# ---------- kontrola rachunków ----------
near = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
assert near(27 ** math.log(12, 3) - math.log(2027, 2) / math.log(2027, 16), 1724)
assert [n for n in range(3, 60) if math.factorial(n) == 22 * math.factorial(n - 2) * 6] == [12]
P3 = sum(math.comb(6, k) * Fr(1, 5) ** k * Fr(4, 5) ** (6 - k) for k in range(3)); assert P3 == Fr(90112, 10 ** 5) and round(float(P3), 2) == .9 and near(2.2 * .4096, float(P3))
f = lambda x: x ** 3 - 3 * x * x + 4 * x; assert f(3) == 12 == 13 * 3 - 27 and 3 * 9 - 18 + 4 == 13 and all(f(x) - 12 == (x - 3) * (x * x + 4) for x in range(-5, 6))
for a in (Fr(1, 7), Fr(3), Fr(9)): assert a ** 3 - 27 * a + 54 == (a - 3) ** 2 * (a + 6) == a * (a * a + 54 / a - 27)
# zad. 6: rysunek ma |AP| = |AQ| = 5, |BP| = 1, |CD| = 3; prosta BC styczna do okręgu o środku (5, √15) i promieniu √15
u6 = (1 / 4, 15 ** .5 / 4); C6 = (2 * u6[0], 2 * u6[1]); O6 = (5, 15 ** .5); assert near(math.dist(C6, (4, 0)), 4)
odl = lambda P, X, Y: abs((Y[0] - X[0]) * (P[1] - X[1]) - (Y[1] - X[1]) * (P[0] - X[0])) / math.dist(X, Y)
D6 = (4 + (C6[0] - 4) / 4, C6[1] / 4); assert near(odl(O6, C6, (4, 0)), 15 ** .5) and near(odl(O6, (0, 0), u6), 15 ** .5) and near(math.dist(D6, O6), 15 ** .5)
S7 = lambda x: 3 * x / (1 + Fr(2) / (x + 1)); assert S7(Fr(3)) == 6 == S7(Fr(-2)) and Fr(2, 4) < 1 < Fr(2, 1)
R8 = sorted([math.pi / 10, math.pi / 6, math.pi / 2, 5 * math.pi / 6, 9 * math.pi / 10]); g8 = lambda x: math.sin(4 * x) - math.cos(x)
assert all(near(g8(x), 0) for x in R8); N = 20001; xs = [(i + .37) * math.pi / N for i in range(N)]; assert sum(g8(a) * g8(b) < 0 for a, b in zip(xs, xs[1:])) == 5
D9 = (2 + 16 / 5, -1 - 12 / 5); assert 3 * 2 - 4 - 2 == 0 and near(3 * D9[0] + 4 * D9[1], 2) and near(math.dist(D9, (6, -4)), 1) and near(math.dist(D9, (7, -1)), 3) and near(math.dist((7, -1), (2, -1)), 5) and near(3 * 9 / 5 + 4 * -12 / 5 + 21 / 5, 0) and 3 * 6 - 16 - 2 == 0
def war10(m):
    D = (m - 1) ** 2 + 4 * m * (m + 2)
    if abs(m) < 1e-12 or D <= 1e-12 or abs(m + 2) < 1e-12: return False
    r = [(m - 1 + e * D ** .5) / (2 * m) for e in (-1, 1)]; return 1 / r[0] ** 2 + 1 / r[1] ** 2 < 1
for i in range(-2000, 800):
    m = i / 100 + .0013; assert war10(m) == (-1 / 5 < m < 0 or 0 < m < (1 + 7 ** .5) / 2), m
assert -1 < (1 - 7 ** .5) / 2 < -1 / 5
a, b, c = 1, 4, 16; assert b * b == a * c and 4 * b == 2 * a + c - 2 and c - b == 12 and all((2 * a + 10) ** 2 == 3 * a * (2 * a + 46) for a in (1, -50)) and Fr(2 * -50 + 10, 3) / -50 == Fr(3, 5)
D12 = lambda p, q: math.dist(V12[p], V12[q])
assert all(near(math.hypot(*V12[p]), 6) for p in 'ABCD') and all(near(D12(*k), v) for k, v in (('AB', 4 * 6 ** .5), ('BC', 20 * 3 ** .5 / 3), ('CD', 4 * 6 ** .5 / 3), ('AD', 4 * 3 ** .5), ('AE', 6), ('CE', 10 / 3), ('BE', 10), ('DE', 2)))
V13 = lambda h: 3 ** .5 / 4 * (1 - h * h) * h; assert near(max((V13(i / 3000), i / 3000) for i in range(1, 3000))[1], 1732 / 3000) and near(V13(3 ** -.5), 1 / 6)
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(z['pkt'] == A.orig[n]['pkt'] for n, z in B.items()) and sum(z['pkt'] for z in A.B) == 50

A.zapisz()
