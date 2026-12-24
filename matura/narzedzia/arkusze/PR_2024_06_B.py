#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza CKE PR czerwiec 2024 → dopisywane do PR-2024-06.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from fractions import Fraction as Fr
from itertools import product
from wspolne import Blizniaki
from rysunki import Svg, INK, arrow_defs

A = Blizniaki('PR-2024-06', 'matura PR, czerwiec 2024', dop='matury PR, czerwiec 2024')
tw = A.tw
Z = '**Zapisz obliczenia.**'


def fig1():
    s = Svg(270, 185); X, Y = (lambda v: 44 + v), (lambda m: 156 - 118 * m); s.add(arrow_defs())
    s.add(f'<line x1="30" y1="156" x2="262" y2="156" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/><line x1="44" y1="168" x2="44" y2="10" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/>')
    s.line((44, Y(1 / 5)), (250, Y(1 / 5)), dash=True, w=1)
    s.poly([(X(v), Y(4 / 5 * 2 ** (-v / 30) + 1 / 5)) for v in range(0, 205, 4)], close=False, w=2)
    s.dot((44, Y(1)), r=2.6); s.text((27, Y(1) + 5), 'p₀'); s.text((22, Y(1 / 5) + 5), 'p₀/5'); s.text((36, 171), '0', italic=False); s.text((256, 173), 't'); s.text((57, 18), 'p')
    return s.svg()


tw('1', 2, 'W zbiorniku znajduje się sprężone powietrze. W chwili $t=0$ otwarto zawór i ciśnienie $p$ w zbiorniku zmieniało się w czasie zgodnie z zależnością\n$$p(t)=a\\cdot2^{-0{,}02\\cdot t}+b\\quad\\text{dla }t\\ge0,$$\ngdzie:\n\n$p$ – ciśnienie wyrażone w barach,\n\n$t$ – czas wyrażony w sekundach (liczony od chwili $t=0$),\n\n$a$, $b$ – współczynniki liczbowe.\n\nCiśnienie początkowe (tj. ciśnienie w chwili $t=0$) było równe $p_0$ barów. Po wyrównaniu ciśnień (tj. gdy $t\\to\\infty$) ciśnienie w zbiorniku było równe $\\frac15$ ciśnienia początkowego (zobacz rysunek).\n\n**Oblicz, po ilu sekundach od otwarcia zaworu ciśnienie w zbiorniku zmalało o $75\\%$ ciśnienia początkowego.** ' + Z, rysunek=fig1(),
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $200$ sekund.'},
            {'pkt': 1, 'kryterium': 'Wyznaczenie współczynnika $b=\\frac15p_0$ albo zapisanie związku $a+b=p_0$.'}],
   odpowiedz='$200$ sekund',
   hint=['Do jakiej liczby zbliża się $p(t)$, gdy $t\\to\\infty$? Porównaj ją z danymi z treści zadania.', 'Ciśnienie zmalało o $75\\%$, więc jest równe $25\\%$, czyli $\\frac14$ ciśnienia początkowego.'],
   rozwiazanie='$b=\\frac15p_0$, $p(0)=a+b=p_0$, więc $a=\\frac45p_0$. $\\frac14p_0=\\frac45p_0\\cdot2^{-0{,}02t}+\\frac15p_0$, stąd $\\frac1{20}=\\frac45\\cdot2^{-0{,}02t}$, $2^{-0{,}02t}=\\frac1{16}=2^{-4}$, $t=200$.')

tw('2', 2, '**Oblicz granicę**\n$$\\lim_{x\\to-4^-}\\frac{|x+4|}{x^2-16}.$$\n' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $\\frac18$.'}, {'pkt': 1, 'kryterium': 'Zapisanie wyrażenia w postaci $\\frac{-1}{x-4}$ dla $x\\lt-4$.'}],
   odpowiedz='$\\frac18$',
   hint=['Jaki znak ma $x+4$, gdy $x$ jest mniejsze od $-4$? Zapisz $|x+4|$ bez wartości bezwzględnej.', 'Rozłóż mianownik: $x^2-16=(x-4)(x+4)$, i skróć.'],
   rozwiazanie='Dla $x\\lt-4$ mamy $|x+4|=-(x+4)$, więc $\\frac{|x+4|}{x^2-16}=\\frac{-(x+4)}{(x-4)(x+4)}=\\frac{-1}{x-4}$. Granica lewostronna w punkcie $-4$ jest równa $\\frac{-1}{-8}=\\frac18$.')

tw('3', 3, 'Funkcja $f$ jest określona wzorem $f(x)=\\dfrac{3x-1}{x+2}$ dla każdej liczby rzeczywistej $x\\ne-2$. W kartezjańskim układzie współrzędnych $(x,y)$ punkt $P=(x_0,-4)$ należy do wykresu funkcji $f$.\n\n**Oblicz $x_0$ oraz wyznacz równanie stycznej do wykresu funkcji $f$ w punkcie $P$.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wyniki: $x_0=-1$ oraz $y=7x+3$.'},
            {'pkt': 2, 'kryterium': 'Obliczenie $x_0=-1$ i wyznaczenie pochodnej $f\'(x)=\\frac{3(x+2)-(3x-1)\\cdot1}{(x+2)^2}$.'},
            {'pkt': 1, 'kryterium': 'Obliczenie $x_0=-1$ albo wyznaczenie pochodnej funkcji $f$.'}],
   uwagi=['Błędne zastosowanie wzoru na pochodną ilorazu: co najwyżej $1$ pkt.'],
   odpowiedz='$x_0=-1$, $y=7x+3$',
   hint=['Rozwiąż równanie $f(x_0)=-4$.', 'Oblicz pochodną ze wzoru na pochodną ilorazu, a potem jej wartość w punkcie $x_0$.'],
   rozwiazanie='$\\frac{3x_0-1}{x_0+2}=-4$, więc $3x_0-1=-4x_0-8$ i $x_0=-1$. $f\'(x)=\\frac{3(x+2)-(3x-1)}{(x+2)^2}=\\frac7{(x+2)^2}$, $f\'(-1)=7$. Styczna: $y=7(x+1)-4=7x+3$.')

tw('4', 3, 'Doświadczenie losowe polega na dziewięciokrotnym rzucie symetryczną monetą.\n\n**Oblicz prawdopodobieństwo zdarzenia polegającego na tym, że w tym doświadczeniu losowym reszka wypadła dokładnie cztery razy z rzędu, jeśli wiadomo, że wypadła dokładnie cztery razy.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $\\frac1{21}$.'},
            {'pkt': 2, 'kryterium': 'Zapisanie $|A\\cap B|=6$ i $|B|=\\binom94$ albo prawdopodobieństw $P(A\\cap B)=\\frac6{2^9}$ i $P(B)=\\binom94:2^9$.'},
            {'pkt': 1, 'kryterium': 'Zapisanie $|A\\cap B|=6$ albo $|B|=\\binom94$, albo jednego z prawdopodobieństw $P(B)$, $P(A\\cap B)$.'}],
   uwagi=['Prawdopodobieństwo zdarzenia $B$ można obliczyć także ze schematu Bernoullego.'],
   odpowiedz='$\\frac1{21}$',
   hint=['Wiemy już, że wypadły dokładnie cztery reszki. Ile jest takich wyników doświadczenia?', 'Cztery reszki z rzędu tworzą blok. W którym rzucie może się on zacząć?'],
   rozwiazanie='$B$ – wypadły dokładnie cztery reszki, $A$ – cztery reszki wypadły z rzędu. $|B|=\\binom94=126$. Blok czterech reszek może zacząć się w rzucie od $1.$ do $6.$, więc $|A\\cap B|=6$. $P(A|B)=\\frac6{126}=\\frac1{21}$.')

tw('5', 3, '**Wykaż, że dla każdej liczby dodatniej $a$ i każdej liczby dodatniej $b$ takich, że $a+b=2$, prawdziwa jest nierówność**\n$$\\frac1{3a+b}+\\frac1{a+3b}\\ge\\frac12.$$',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'},
            {'pkt': 2, 'kryterium': 'Wykorzystanie założenia i przekształcenie nierówności do postaci $a^2-2a+1\\ge0$ albo $b^2-2b+1\\ge0$, albo $a^2-2ab+b^2\\ge0$, albo nierówność między średnimi przekształcona do postaci, z której bezpośrednio wynika teza.'},
            {'pkt': 1, 'kryterium': 'Równoważna nierówność wielomianowa, np. $4\\ge(1+a)(1+b)$, albo nierówność z jedną niewiadomą, np. $\\frac1{2+2a}+\\frac1{6-2a}\\ge\\frac12$, albo nierówność między średnią harmoniczną i arytmetyczną odpowiednich liczb.'}],
   odpowiedz='dowód',
   hint=['Zapisz $3a+b$ jako $2a+(a+b)$ i skorzystaj z założenia. Podobnie postąp z drugim mianownikiem.', 'Podstaw $b=2-a$, dodaj ułamki i pomnóż nierówność przez dodatnie mianowniki.'],
   rozwiazanie='$3a+b=2+2a$, $a+3b=2+2b=6-2a$. $\\frac1{2(1+a)}+\\frac1{2(3-a)}=\\frac{4}{2(1+a)(3-a)}=\\frac2{(1+a)(3-a)}$. Mianownik jest dodatni, więc nierówność $\\frac2{(1+a)(3-a)}\\ge\\frac12$ jest równoważna $4\\ge3+2a-a^2$, czyli $(a-1)^2\\ge0$. Ostatnia nierówność jest prawdziwa, więc prawdziwa jest też teza.')

tw('6', 3, 'Długości podstaw trapezu prostokątnego są równe $a$ oraz $b$, przy czym $a>b$. W ten trapez można wpisać okrąg.\n\n**Wykaż, że pole tego trapezu jest równe $a\\cdot b$.**',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'},
            {'pkt': 2, 'kryterium': 'Wyznaczenie wysokości trapezu w zależności od długości podstaw: $h=\\frac{2ab}{a+b}$.'},
            {'pkt': 1, 'kryterium': 'Równanie, z którego można wyznaczyć wysokość, np. $h^2+(a-b)^2=(a+b-h)^2$, albo zapisanie, że ramię prostopadłe do podstaw i drugie ramię mają w sumie długość $a+b$, wraz z twierdzeniem Pitagorasa.'}],
   odpowiedz='dowód',
   hint=['Krótsze ramię jest zarazem wysokością $h$ trapezu. Z warunku wpisania okręgu wyraź drugie ramię przez $a$, $b$ i $h$.', 'Poprowadź wysokość z końca krótszej podstawy i zastosuj twierdzenie Pitagorasa. Wyrazy $h^2$ się zredukują.'],
   rozwiazanie='Ramię prostopadłe do podstaw ma długość $h$, drugie – $c$. Z warunku wpisania okręgu $c=a+b-h$. Z twierdzenia Pitagorasa $(a+b-h)^2=h^2+(a-b)^2$, więc $(a+b)^2-2(a+b)h=(a-b)^2$, $2(a+b)h=4ab$ i $h=\\frac{2ab}{a+b}$. $P=\\frac{a+b}2\\cdot\\frac{2ab}{a+b}=ab$.')

tw('7', 4, 'Nieskończony ciąg geometryczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Suma wszystkich wyrazów ciągu $(a_n)$ o numerach parzystych jest równa $9$, tj. $a_2+a_4+a_6+\\ldots=9$. Ponadto $a_1+a_3=\\frac{10}3\\cdot a_2$.\n\n**Wyznacz wzór ogólny na $n$-ty wyraz ciągu $(a_n)$.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $a_n=24\\cdot\\left(\\frac13\\right)^{n-1}$ albo $a_n=72\\cdot\\left(\\frac13\\right)^n$.'},
            {'pkt': 3, 'kryterium': 'Odrzucenie $q=3$ i równanie z jedną niewiadomą $a_1$: $\\frac{\\frac13a_1}{1-\\left(\\frac13\\right)^2}=9$.'},
            {'pkt': 2, 'kryterium': 'Równanie z niewiadomą $q$ i jego rozwiązania, np. $3q^2-10q+3=0$, $q=\\frac13$ oraz $q=3$, albo oba równania: $a_1+a_1q^2=\\frac{10}3a_1q$ i $\\frac{a_1q}{1-q^2}=9$.'},
            {'pkt': 1, 'kryterium': 'Jedno z równań: $a_1+a_1q^2=\\frac{10}3a_1q$ albo $\\frac{a_1q}{1-q^2}=9$.'}],
   uwagi=['Zapisanie sumy jako $\\frac{a_1q}{1-q}$ albo $\\frac{a_1}{1-q^2}$ i konsekwentne rozwiązanie do końca: co najwyżej $3$ pkt.', 'Pomylenie ciągu geometrycznego z arytmetycznym: $0$ pkt.'],
   odpowiedz='$a_n=24\\cdot\\left(\\frac13\\right)^{n-1}$',
   hint=['Zapisz $a_2$ i $a_3$ za pomocą $a_1$ i $q$. Z drugiego warunku otrzymasz równanie z samym ilorazem.', 'Szereg $a_2+a_4+a_6+\\ldots$ jest geometryczny. Jaki ma pierwszy wyraz i jaki iloraz?'],
   rozwiazanie='$a_1\\ne0$ (suma jest równa $9$), więc $1+q^2=\\frac{10}3q$, $3q^2-10q+3=0$, $q=\\frac13$ lub $q=3$. Szereg $a_1q+a_1q^3+a_1q^5+\\ldots$ jest zbieżny tylko dla $|q|\\lt1$, zatem $q=\\frac13$. $\\frac{\\frac13a_1}{1-\\frac19}=\\frac38a_1=9$, $a_1=24$. $a_n=24\\cdot\\left(\\frac13\\right)^{n-1}$.')

tw('8', 4, 'W okrąg o promieniu $5\\sqrt2$ wpisano trójkąt $ABC$. Długość boku $AB$ jest równa $6\\sqrt2$. Bok $BC$ ma długość $10$ i jest najdłuższym bokiem tego trójkąta.\n\n**Oblicz długość boku $AC$ trójkąta $ABC$.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $|AC|=2$.'},
            {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą $|AC|$, np. $10^2=|AC|^2+(6\\sqrt2)^2-2\\cdot6\\sqrt2\\cdot|AC|\\cdot\\left(-\\frac{\\sqrt2}2\\right)$.'},
            {'pkt': 2, 'kryterium': 'Obliczenie miary kąta $BAC$: $135^\\circ$, albo cosinusa kąta $ACB$: $\\frac45$.'},
            {'pkt': 1, 'kryterium': 'Równanie, w którym jedyną niewiadomą jest miara kąta $BAC$ albo $ACB$, np. $\\frac{10}{\\sin|\\sphericalangle BAC|}=10\\sqrt2$.'}],
   uwagi=['Rozważenie kątów $45^\\circ$ i $135^\\circ$ bez odrzucenia wyniku $14$: co najwyżej $3$ pkt.'],
   odpowiedz='$|AC|=2$',
   hint=['Który bok leży naprzeciw kąta $BAC$? Oblicz sinus tego kąta z twierdzenia sinusów i pamiętaj, że pasują do niego dwa kąty.', 'Dla każdego z dwóch kątów zastosuj twierdzenie cosinusów. Potem porównaj otrzymany bok $AC$ z bokiem $BC$.'],
   rozwiazanie='$\\frac{10}{\\sin\\alpha}=10\\sqrt2$, więc $\\sin\\alpha=\\frac{\\sqrt2}2$ i $\\alpha=45^\\circ$ lub $\\alpha=135^\\circ$, gdzie $\\alpha=|\\sphericalangle BAC|$. Niech $x=|AC|$. Dla $45^\\circ$: $100=x^2+72-12x$, $x=14\\gt10$, sprzeczność z tym, że $BC$ jest najdłuższy. Dla $135^\\circ$: $100=x^2+72+12x$, $x^2+12x-28=0$, $x=2$.')

tw('9', 4, '**Rozwiąż równanie**\n$$\\cos(5x)-\\sqrt2\\cdot\\cos(4x)+\\cos(3x)=0.$$\n' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $x=\\frac\\pi8+\\frac{k\\pi}4$ oraz $x=-\\frac\\pi4+2k\\pi$, oraz $x=\\frac\\pi4+2k\\pi$, gdzie $k\\in\\mathbb{Z}$.'},
            {'pkt': 3, 'kryterium': 'Rozwiązanie w zbiorze liczb rzeczywistych jednego z równań: $\\cos(4x)=0$ albo $\\cos x=\\frac{\\sqrt2}2$.'},
            {'pkt': 2, 'kryterium': 'Alternatywa równań: $\\cos(4x)=0$ lub $\\cos x=\\frac{\\sqrt2}2$.'},
            {'pkt': 1, 'kryterium': 'Zastosowanie wzoru na sumę cosinusów: $2\\cos(4x)\\cos x-\\sqrt2\\cos(4x)=0$, albo wzorów na cosinus sumy i różnicy kątów.'}],
   odpowiedz='$x=\\frac\\pi8+\\frac{k\\pi}4$ lub $x=-\\frac\\pi4+2k\\pi$, lub $x=\\frac\\pi4+2k\\pi$, gdzie $k\\in\\mathbb{Z}$',
   hint=['Kąt $4x$ leży w środku między $3x$ i $5x$. Do których dwóch składników warto zastosować wzór na sumę cosinusów?', 'Wyłącz $\\cos(4x)$ przed nawias i rozwiąż dwa prostsze równania.'],
   rozwiazanie='$\\cos5x+\\cos3x=2\\cos4x\\cos x$, więc $\\cos4x\\,(2\\cos x-\\sqrt2)=0$. $\\cos4x=0$ daje $4x=\\frac\\pi2+k\\pi$, czyli $x=\\frac\\pi8+\\frac{k\\pi}4$, a $\\cos x=\\frac{\\sqrt2}2$ daje $x=\\pm\\frac\\pi4+2k\\pi$, gdzie $k\\in\\mathbb{Z}$.')

tw('10', 4, 'Długość krawędzi podstawy graniastosłupa prawidłowego czworokątnego jest równa $a$. Sinus kąta między przekątnymi dwóch sąsiednich ścian bocznych, wychodzącymi z jednego wierzchołka graniastosłupa, jest równy $\\dfrac{\\sqrt7}4$.\n\n**Wyznacz pole powierzchni całkowitej tego graniastosłupa.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $2a^2+4\\sqrt3a^2$.'},
            {'pkt': 3, 'kryterium': 'Wyznaczenie wysokości graniastosłupa: $a\\sqrt3$.'},
            {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą (wysokością $H$), np. $(H^2+a^2)+(H^2+a^2)-2(H^2+a^2)\\cdot\\frac34=2a^2$.'},
            {'pkt': 1, 'kryterium': 'Obliczenie cosinusa kąta między przekątnymi: $\\frac34$, albo zastosowanie twierdzenia cosinusów do trójkąta wyznaczonego przez te przekątne i przekątną podstawy.'}],
   odpowiedz='$P=2a^2+4\\sqrt3a^2$',
   hint=['Końce obu przekątnych leżą w jednej podstawie. Jaki odcinek je łączy i jaką ma długość?', 'Kwadrat przekątnej ściany bocznej to $H^2+a^2$. Uzasadnij, że kąt jest ostry, oblicz jego cosinus i zastosuj twierdzenie cosinusów.'],
   rozwiazanie='Końce przekątnych łączy przekątna podstawy o długości $a\\sqrt2$. Dla $d^2=H^2+a^2$ mamy $d^2+d^2=2H^2+2a^2\\gt2a^2$, więc kąt $\\alpha$ między przekątnymi jest ostry i $\\cos\\alpha=\\sqrt{1-\\frac7{16}}=\\frac34$. $2a^2=2d^2-2d^2\\cdot\\frac34=\\frac12d^2$, więc $d^2=4a^2$ i $H=a\\sqrt3$. $P=2a^2+4a\\cdot a\\sqrt3=2a^2+4\\sqrt3a^2$.')

tw('11', 6, 'W kartezjańskim układzie współrzędnych $(x,y)$ prosta o równaniu $2x-y-1=0$ przecina parabolę o równaniu $y=x^2-x-5$ w punktach $A$ oraz $B$, które są kolejnymi wierzchołkami równoległoboku $ABCD$. Wierzchołek $A$ ma pierwszą współrzędną ujemną. Wierzchołek $C$ leży na prostej o równaniu $y=-x+9$ i ma pierwszą współrzędną dodatnią. Odległość punktu $C$ od prostej zawierającej bok $AB$ równoległoboku jest równa $\\dfrac{11\\sqrt5}5$.\n\n**Oblicz długość boku $BC$ tego równoległoboku.** ' + Z,
   schemat=[{'pkt': 6, 'kryterium': 'Pełne rozwiązanie: $A=(-1,-3)$, $B=(4,7)$, $C=(7,2)$ i $|BC|=\\sqrt{34}$. Punkty są sumą trzech etapów: współrzędne $A$ i $B$ (0–2), współrzędne $C$ (0–3), długość $BC$ (0–1).'},
            {'pkt': 5, 'kryterium': 'Pełne wykonanie dwóch pierwszych etapów.'},
            {'pkt': 4, 'kryterium': 'Współrzędne $A$ i $B$ oraz równanie z jedną niewiadomą, z którego można obliczyć współrzędną punktu $C$.'},
            {'pkt': 3, 'kryterium': 'Współrzędne $A$ i $B$ oraz zapis $C=(c,-c+9)$, albo same współrzędne punktu $C$.'},
            {'pkt': 2, 'kryterium': 'Współrzędne $A=(-1,-3)$ i $B=(4,7)$, albo równanie $\\frac{|2c-(-c+9)-1|}{\\sqrt5}=\\frac{11\\sqrt5}5$.'},
            {'pkt': 1, 'kryterium': 'Równanie z jedną niewiadomą prowadzące do współrzędnych $A$ i $B$, np. $x^2-3x-4=0$, albo zapis $C=(c,-c+9)$.'}],
   odpowiedz='$|BC|=\\sqrt{34}$',
   hint=['Zacznij od punktów wspólnych prostej i paraboli. Który z nich jest punktem $A$?', 'Zapisz współrzędne punktu $C$ za pomocą jednej niewiadomej i użyj wzoru na odległość punktu od prostej.'],
   rozwiazanie='$x^2-x-5=2x-1$, $x^2-3x-4=0$, $x=-1$ lub $x=4$: $A=(-1,-3)$, $B=(4,7)$. $C=(c,-c+9)$, $\\frac{|3c-10|}{\\sqrt5}=\\frac{11\\sqrt5}5$, $|3c-10|=11$, $c=7$ lub $c=-\\frac13$. $c\\gt0$, więc $C=(7,2)$. $|BC|=\\sqrt{3^2+(-5)^2}=\\sqrt{34}$.')

tw('12', 6, '**Wyznacz wszystkie wartości parametru $m$, dla których równanie**\n$$(m+1)x^2-(m+3)x+(m+3)^2=0$$\n**ma dwa różne rozwiązania rzeczywiste $x_1$, $x_2$ spełniające warunek**\n$$x_1^2+x_2^2=x_1\\cdot x_2+4.$$\n' + Z,
   schemat=[{'pkt': 6, 'kryterium': 'Pełne rozwiązanie: $m=-2$ oraz $m=\\frac{-9-4\\sqrt3}3$. Punkty są sumą trzech etapów: warunek $\\Delta\\gt0$ (0–1), warunek na rozwiązania (0–4), część wspólna (0–1).'},
            {'pkt': 5, 'kryterium': 'Poprawne wykonanie dwóch etapów wartych razem $5$ pkt.'},
            {'pkt': 4, 'kryterium': 'Etap drugi w całości: $m=-2$, $m=\\frac{-9-4\\sqrt3}3$, $m=\\frac{-9+4\\sqrt3}3$.'},
            {'pkt': 3, 'kryterium': 'W drugim etapie: równanie $3m^3+24m^2+47m+22=0$ i jego rozkład, np. $(m+2)(3m^2+18m+11)=0$.'},
            {'pkt': 2, 'kryterium': 'W drugim etapie: równanie z niewiadomą $m$, np. $\\left(\\frac{m+3}{m+1}\\right)^2-2\\cdot\\frac{(m+3)^2}{m+1}=\\frac{(m+3)^2}{m+1}+4$.'},
            {'pkt': 1, 'kryterium': 'Rozwiązanie warunku $\\Delta\\gt0$: $m\\in(-\\infty,-3)\\cup\\left(-3,-\\frac34\\right)$, albo postać $(x_1+x_2)^2-2x_1x_2=x_1x_2+4$.'}],
   uwagi=['Rozwiązywanie warunku $\\Delta\\ge0$ zamiast $\\Delta\\gt0$: $0$ pkt za pierwszy etap.'],
   odpowiedz='$m=-2$ lub $m=\\frac{-9-4\\sqrt3}3$',
   hint=['Zacznij od warunków, przy których równanie jest kwadratowe i ma dwa rozwiązania. W wyróżniku wyłącz $(m+3)^2$ przed nawias.', 'Zapisz warunek za pomocą sumy i iloczynu rozwiązań, a potem użyj wzorów Viète’a.'],
   rozwiazanie='$m\\ne-1$ i $\\Delta=(m+3)^2-4(m+1)(m+3)^2=(m+3)^2(-4m-3)\\gt0$, więc $m\\lt-\\frac34$, $m\\ne-3$, $m\\ne-1$. Warunek: $(x_1+x_2)^2-3x_1x_2=4$, czyli $\\frac{(m+3)^2}{(m+1)^2}-\\frac{3(m+3)^2}{m+1}=4$. Po pomnożeniu przez $(m+1)^2$: $3m^3+24m^2+47m+22=0$, $(m+2)(3m^2+18m+11)=0$, $m=-2$ lub $m=\\frac{-9\\pm4\\sqrt3}3$. Liczba $\\frac{-9+4\\sqrt3}3\\approx-0{,}69$ jest większa od $-\\frac34$, więc odpada.')

W13 = 'Rozważamy wszystkie graniastosłupy prawidłowe trójkątne, w których suma wysokości $H$ graniastosłupa oraz promienia $r$ okręgu wpisanego w podstawę tego graniastosłupa jest równa $9$.'
tw('13.1', 2, '**Wykaż, że objętość $V$ każdego z takich graniastosłupów w zależności od długości $r$ promienia okręgu wpisanego w podstawę graniastosłupa jest określona wzorem**\n$$V(r)=3\\sqrt3\\cdot(9r^2-r^3).$$', wstep=W13,
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 1, 'kryterium': 'Wyznaczenie pola podstawy w zależności od $r$: $\\frac{(2\\sqrt3r)^2\\cdot\\sqrt3}4$.'}], odpowiedz='dowód',
   hint=['Promień okręgu wpisanego w trójkąt równoboczny to trzecia część jego wysokości. Wyraź bok podstawy przez $r$.', 'Bok ma długość $2\\sqrt3r$. Wysokość graniastosłupa wyznacz z podanej sumy.'],
   rozwiazanie='$r=\\frac{a\\sqrt3}6$, więc $a=2\\sqrt3r$ i $P_p=\\frac{a^2\\sqrt3}4=\\frac{12r^2\\sqrt3}4=3\\sqrt3r^2$. $H=9-r$, zatem $V=3\\sqrt3r^2(9-r)=3\\sqrt3(9r^2-r^3)$.')
tw('13.2', 4, 'Objętość $V$ graniastosłupa w zależności od długości $r$ promienia okręgu wpisanego w podstawę graniastosłupa jest określona wzorem\n$$V(r)=3\\sqrt3\\cdot(9r^2-r^3)$$\ndla $r\\in(0,9)$.\n\n**Wyznacz długość promienia okręgu wpisanego w podstawę tego z rozważanych graniastosłupów, którego objętość jest największa. Oblicz tę największą objętość.** ' + Z, wstep=W13,
   schemat=[{'pkt': 4, 'kryterium': 'Uzasadnienie, że funkcja $V$ przyjmuje wartość największą dla $r=6$, i obliczenie tej wartości: $324\\sqrt3$.'},
            {'pkt': 3, 'kryterium': 'Uzasadnienie (np. przez badanie monotoniczności), że funkcja $V$ przyjmuje wartość największą dla $r=6$.'},
            {'pkt': 2, 'kryterium': 'Obliczenie miejsca zerowego pochodnej: $r=6$.'},
            {'pkt': 1, 'kryterium': 'Wyznaczenie pochodnej: $V\'(r)=3\\sqrt3(18r-3r^2)$, albo nierówność między średnimi liczb $r$, $r$ oraz $18-2r$.'}],
   uwagi=['Uzasadnieniem jest zbadanie znaku pochodnej i opisanie monotoniczności funkcji $V$ (słownie albo strzałkami) albo wskazanie, że jedyne maksimum lokalne jest zarazem wartością największą.'],
   odpowiedz='$r=6$, $V_{max}=324\\sqrt3$',
   hint=['Oblicz pochodną i rozłóż ją na czynniki. Które miejsce zerowe należy do przedziału $(0,9)$?', 'Określ znak pochodnej po obu stronach tego miejsca i opisz monotoniczność funkcji $V$.'],
   rozwiazanie='$V\'(r)=3\\sqrt3(18r-3r^2)=9\\sqrt3\\,r(6-r)$. W przedziale $(0,9)$ pochodna zeruje się dla $r=6$, jest dodatnia dla $r\\in(0,6)$ i ujemna dla $r\\in(6,9)$. Funkcja $V$ rośnie w $(0,6]$ i maleje w $[6,9)$, więc największą wartość przyjmuje dla $r=6$: $V(6)=3\\sqrt3(324-216)=324\\sqrt3$.')

# ---------- kontrola rachunków ----------
near = lambda a, b, e=1e-9: math.isclose(a, b, rel_tol=e, abs_tol=e)
assert near(4 / 5 * 2 ** (-.02 * 200) + 1 / 5, 1 / 4)
g2 = lambda x: abs(x + 4) / (x * x - 16); assert near(g2(-4.000001), 1 / 8, 1e-6) and near(g2(-3.999999), -1 / 8, 1e-6)
f3 = lambda x: (3 * x - 1) / (x + 2); assert f3(-1) == -4 and near((f3(-1 + 1e-6) - f3(-1 - 1e-6)) / 2e-6, 7, 1e-6) and 7 * -1 + 3 == -4
B4 = [r for r in product('or', repeat=9) if r.count('r') == 4]; assert len(B4) == 126 and sum('rrrr' in ''.join(r) for r in B4) == 6 and Fr(6, 126) == Fr(1, 21)
assert all(1 / (3 * a + 2 - a) + 1 / (a + 3 * (2 - a)) >= .5 - 1e-12 for a in (i / 100 for i in range(1, 200))) and 1 / 4 + 1 / 4 == .5
for a, b in ((6, 3), (5, 2), (9, 4)):
    h = 2 * a * b / (a + b); c = math.hypot(h, a - b); assert near(h + c, a + b) and near((a + b) / 2 * h, a * b)
assert near(sum(24 * (1 / 3) ** (n - 1) for n in range(2, 99, 2)), 9) and 24 + Fr(24, 9) == Fr(10, 3) * 8
s2 = math.sqrt(2); assert near(10 / math.sin(math.radians(135)), 10 * s2) and near(4 + 72 - 2 * 2 * 6 * s2 * math.cos(math.radians(135)), 100) and near(14 ** 2 + 72 - 2 * 14 * 6 * s2 * math.cos(math.radians(45)), 100) and 10 > 6 * s2 > 2 and 2 + 6 * s2 > 10
assert near((10 ** 2 + 2 ** 2 - 72) / (2 * 10 * 2), 4 / 5)
g9 = lambda x: math.cos(5 * x) - s2 * math.cos(4 * x) + math.cos(3 * x)
r9 = [math.pi / 8 + k * math.pi / 4 for k in range(8)] + [math.pi / 4, 7 * math.pi / 4]; assert all(near(g9(x), 0, 1e-9) for x in r9)
N9 = 200003; assert sum(g9(2 * math.pi * (i + .3) / N9) * g9(2 * math.pi * (i + 1.3) / N9) < 0 for i in range(N9)) == len(r9) == 10
H10 = math.sqrt(3); u, v = (1, 0, H10), (0, 1, H10); ca = sum(p * q for p, q in zip(u, v)) / (1 + 3); assert near(ca, 3 / 4) and near(math.sqrt(1 - ca * ca), math.sqrt(7) / 4)
assert all(y == x * x - x - 5 and 2 * x - y - 1 == 0 for x, y in ((-1, -3), (4, 7))) and near(abs(2 * 7 - 2 - 1) / math.sqrt(5), 11 * math.sqrt(5) / 5) and -7 + 9 == 2 and near(math.dist((4, 7), (7, 2)), math.sqrt(34)) and abs(3 * Fr(-1, 3) - 10) == 11
def w12(m):
    a, b, c = m + 1, -(m + 3), (m + 3) ** 2; D = b * b - 4 * a * c
    if D <= 0: return None
    p, q = (-b - math.sqrt(D)) / 2 / a, (-b + math.sqrt(D)) / 2 / a; return p * p + q * q - p * q - 4
s3 = math.sqrt(3); assert near(w12(-2), 0) and near(w12((-9 - 4 * s3) / 3), 0) and w12((-9 + 4 * s3) / 3) is None and near((-9 + 4 * s3) / 3, -.69, .01)
assert all(3 * m ** 3 + 24 * m * m + 47 * m + 22 == (m + 2) * (3 * m * m + 18 * m + 11) == 4 * (m + 1) ** 2 - (m + 3) ** 2 * (-3 * m - 2) for m in range(-9, 9))
w = [w12(-40 + i / 997.3) for i in range(1, 39900) if abs(-40 + i / 997.3 + 1) > 1e-3]; assert sum(p is not None and q is not None and p * q < 0 and abs(p - q) < 1 for p, q in zip(w, w[1:])) == 2
V13 = lambda r: 3 * s3 * (9 * r * r - r ** 3); assert near(V13(6), 324 * s3) and max(range(1, 900), key=lambda i: V13(i / 100)) == 600
assert near((2 * s3 * 2.5) ** 2 * s3 / 4 * 6.5, V13(2.5))
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(z['pkt'] == A.orig[n]['pkt'] for n, z in B.items()) and sum(z['pkt'] for z in A.B) == 50

A.zapisz()
