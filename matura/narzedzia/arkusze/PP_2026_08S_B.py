#!/usr/bin/env python3
"""Bliźniaki do arkusza PP-2026-08S. Treść autorska Q Matury; dopisuje zadania do matura/data/arkusze/PP-2026-08S.json."""
import itertools, math
from fractions import Fraction as Fr
from statistics import mean, median
from wspolne import Blizniaki
from rysunki import Svg, Graph

A = Blizniaki('PP-2026-08S', 'matura PP formuła 2015, sierpień 2026', dop='matury PP formuła 2015, sierpień 2026')
tw = A.tw


# ---------- rysunki ----------
def fig7():
    g = Graph(-5, 5, -4, 4, u=22)
    g.seg((-5, -2), (-1, 2)); g.seg((-1, 2), (3, -2)); g.seg((3, -2), (5, -2))
    g.pt((-5, -2), True); g.pt((5, -2), True)
    g.text(g.P(2.6, 2.4), 'y = f(x)')
    return g.svg()


def fig16():
    s = Svg(290, 280); c, r = (145, 140), 112
    P = lambda deg: (c[0] + r * math.cos(math.radians(deg)), c[1] - r * math.sin(math.radians(deg)))
    A_, C, D, B = P(188), P(8), P(72), P(256)
    s.circle(c, r); s.angle(A_, C, D, r=30, label='γ', lr=20); s.angle(B, D, A_, r=30, label='β', lr=20)
    s.line(A_, C); s.line(B, D); s.line(A_, D); s.line(D, C); s.line(A_, B); s.dot(c, r=2.4)
    s.text((A_[0] - 12, A_[1] + 5), 'A'); s.text((C[0] + 12, C[1] + 5), 'C'); s.text((D[0] + 4, D[1] - 8), 'D'); s.text((B[0] - 2, B[1] + 18), 'B'); s.text((c[0] + 14, c[1] + 14), 'S')
    return s.svg()


def fig33():
    s = Svg(300, 230); A_, B, C, D = (34, 205), (200, 205), (268, 154), (102, 154); S = (151, 26)
    for p, q in ((A_, B), (B, C), (A_, S), (B, S), (C, S)): s.line(p, q)
    for p, q in ((A_, D), (D, C), (D, S)): s.line(p, q, dash=True, w=1.1)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B, 'B', 6, 16), (C, 'C', 12, 4), (D, 'D', -12, -4), (S, 'S', 0, -8)): s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


# ---------- zadania ----------
tw('1', 1, 'Liczba $\\sqrt[3]{-64}+\\sqrt[5]{-243}$ jest równa',
   opcje={'A': '$7$', 'B': '$1$', 'C': '$(-1)$', 'D': '$(-7)$'}, poprawna='D',
   bledy={'A': 'Oba pierwiastki są ujemne: $-4$ i $-3$.', 'B': 'Pierwiastki nieparzystego stopnia z liczb ujemnych są ujemne, więc oba składniki mają ten sam znak.', 'C': '$\\sqrt[5]{-243}=-3$, a nie $3$.'},
   hint=['Pierwiastek nieparzystego stopnia z liczby ujemnej jest ujemny.', '$\\sqrt[3]{-64}=-4$, $\\sqrt[5]{-243}=-3$.'], rozwiazanie='$-4+(-3)=-7$.')

tw('2', 1, 'Liczba $\\dfrac{2^{-1}\\cdot9^{0{,}5}}{2^{-3}\\cdot3^{-1}}$ jest równa',
   opcje={'A': '$36$', 'B': '$12$', 'C': '$\\tfrac1{24}$', 'D': '$\\tfrac1{36}$'}, poprawna='A',
   bledy={'B': 'Pominięto czynnik $9^{0{,}5}=3$.', 'C': 'To sam mianownik ($\\tfrac18\\cdot\\tfrac13$).', 'D': 'Odwrócony iloraz: $\\tfrac32:\\tfrac1{24}=36$.'},
   hint=['$9^{0{,}5}=\\sqrt9=3$, $a^{-n}=\\tfrac1{a^n}$.', 'Licznik to $\\tfrac32$, a mianownik $\\tfrac1{24}$.'], rozwiazanie='$\\dfrac{\\tfrac12\\cdot3}{\\tfrac18\\cdot\\tfrac13}=\\tfrac32\\cdot24=36$.')

tw('3', 1, 'Liczba $\\log_6 4+\\log_6 27-\\log_6 3$ jest równa',
   opcje={'A': '$6$', 'B': '$3$', 'C': '$2$', 'D': '$\\log_6 28$'}, poprawna='C',
   bledy={'A': '$\\log_6 36$ to wykładnik, do którego podnosimy $6$, żeby otrzymać $36$, a nie iloraz $36:6$.', 'B': '$\\tfrac{4\\cdot27}3=36=6^2$, a nie $6^3$.', 'D': 'Suma logarytmów to logarytm iloczynu: $\\log_6\\tfrac{4\\cdot27}3$.'},
   hint=['$\\log_a x+\\log_a y-\\log_a z=\\log_a\\tfrac{xy}z$.', '$\\tfrac{4\\cdot27}3=36$.'], rozwiazanie='$\\log_6\\tfrac{4\\cdot27}3=\\log_6 36=2$.')

tw('4', 1, 'Liczba $(\\pi+2)^2-(\\pi-2)^2$ jest równa',
   opcje={'A': '$0$', 'B': '$8$', 'C': '$8\\pi$', 'D': '$8\\pi+8$'}, poprawna='C',
   bledy={'A': 'Kwadrat sumy to nie suma kwadratów: pominięto wyrazy $4\\pi$ i $-4\\pi$.', 'B': 'Czwórki się redukują, a zostaje $4\\pi+4\\pi$.', 'D': 'Czwórki się redukują: $4-4=0$.'},
   hint=['Użyj wzoru $a^2-b^2=(a-b)(a+b)$.', '$a-b=4$, $a+b=2\\pi$.'], rozwiazanie='$(\\pi+2-\\pi+2)(\\pi+2+\\pi-2)=4\\cdot2\\pi=8\\pi$.')

tw('5', 1, 'Dana jest nierówność\n$$\\frac{9-2x}3\\ge\\frac56$$\nNajwiększą liczbą całkowitą, która spełnia tę nierówność, jest',
   opcje={'A': '$2$', 'B': '$3$', 'C': '$4$', 'D': '$5$'}, poprawna='B',
   bledy={'A': 'Liczba $3$ też spełnia nierówność i jest większa.', 'C': '$x\\le\\tfrac{13}4=3{,}25$, więc $4$ nie spełnia nierówności.', 'D': 'Dla $x=5$ lewa strona jest ujemna.'},
   hint=['Pomnóż obie strony przez $6$.', '$18-4x\\ge5$; przy dzieleniu przez liczbę ujemną zmień zwrot nierówności.'], rozwiazanie='$2(9-2x)\\ge5\\Rightarrow-4x\\ge-13\\Rightarrow x\\le\\tfrac{13}4=3{,}25$. Największa liczba całkowita: $3$.')

tw('6', 1, 'Suma wszystkich rozwiązań równania $(x^2-25)(x-3)=0$ jest równa',
   opcje={'A': '$3$', 'B': '$8$', 'C': '$25$', 'D': '$28$'}, poprawna='A',
   bledy={'B': 'Równanie $x^2=25$ ma dwa rozwiązania: $5$ i $-5$.', 'C': 'Rozwiązaniami równania $x^2=25$ są $5$ i $-5$, a nie $25$; trzeba też uwzględnić $x=3$.', 'D': 'Z równania $x^2-25=0$ wynika $x=5$ lub $x=-5$, a nie $x=25$.'},
   hint=['$x^2=25$ ma dwa rozwiązania.', 'Rozwiązania: $-5,3,5$.'], rozwiazanie='Rozwiązania: $-5$, $5$ i $3$; suma $3$.')

W7 = 'Na rysunku, w układzie współrzędnych $(x,y)$, przedstawiono wykres funkcji $f$.'
tw('7', 1, 'Zbiorem wartości funkcji $f$ jest przedział', wstep=W7, rysunek=fig7(),
   opcje={'A': '$\\langle-2,2\\rangle$', 'B': '$(-2,2\\rangle$', 'C': '$(-5,5)$', 'D': '$\\langle-5,5\\rangle$'}, poprawna='A',
   bledy={'B': 'Wartość $-2$ jest osiągana, np. $f(3)=-2$.', 'C': 'To dziedzina, odczytana z osi $Ox$.', 'D': 'Zbiór wartości odczytuje się z osi $Oy$.'},
   hint=['Zbiór wartości to rzut wykresu na oś $Oy$.', 'Czy wartość $-2$ jest osiągana w punkcie, który należy do wykresu?'], rozwiazanie='Największa wartość to $2$ (dla $x=-1$), a najmniejsza $-2$, osiągana np. dla $x=3$. Zbiór wartości: $\\langle-2,2\\rangle$.')

tw('8', 1, 'Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości dodatnie, jest przedział', wstep=W7, rysunek=fig7(),
   opcje={'A': '$(0,2\\rangle$', 'B': '$\\langle-3,1\\rangle$', 'C': '$(-3,-1)$', 'D': '$(-3,1)$'}, poprawna='D',
   bledy={'A': 'To dodatnie wartości, odczytane z osi $Oy$. Pytanie dotyczy argumentów.', 'B': 'W miejscach zerowych $f(x)=0$, a zero nie jest liczbą dodatnią.', 'C': 'Dla $x\\in\\langle-1,1)$ wartości też są dodatnie.'},
   hint=['Szukaj części wykresu nad osią $Ox$.', 'Miejsca zerowe to $-3$ i $1$.'], rozwiazanie='Wykres leży nad osią $Ox$ między miejscami zerowymi: $x\\in(-3,1)$.')

tw('9', 1, 'Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje najmniejszą wartość, jest przedział', wstep=W7, rysunek=fig7(),
   opcje={'A': '$\\langle3,5\\rangle$', 'B': '$\\langle3,5)$', 'C': '$(3,5\\rangle$', 'D': '$(3,5)$'}, poprawna='B',
   bledy={'A': 'Punkt $(5,-2)$ jest niezamalowany, więc $5$ nie należy do dziedziny.', 'C': 'Zamienione końce: $3$ należy do zbioru, a $5$ nie.', 'D': 'Dla $x=3$ wartość też jest równa $-2$.'},
   hint=['Najmniejsza wartość to $-2$.', 'Gdzie wykres jest na wysokości $-2$? Sprawdź oba końce tego odcinka.'], rozwiazanie='$f(x)=-2$ na odcinku od $3$ (włącznie) do $5$ (puste kółko): $\\langle3,5)$. Punkt $(-5,-2)$ do wykresu nie należy.')

W10 = 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=3(x+1)^2-5$.'
tw('10', 1, 'W układzie współrzędnych $(x,y)$ osią symetrii wykresu funkcji $f$ jest prosta o równaniu', wstep=W10,
   opcje={'A': '$x=5$', 'B': '$x=1$', 'C': '$x=-1$', 'D': '$x=-5$'}, poprawna='C',
   bledy={'A': 'Liczba $-5$ to druga współrzędna wierzchołka; oś symetrii wyznacza pierwsza.', 'B': 'W postaci $a(x-p)^2+q$ mamy $x-p=x+1$, więc $p=-1$.', 'D': 'To druga współrzędna wierzchołka, czyli $q$.'},
   hint=['Postać kanoniczna $a(x-p)^2+q$: wierzchołek $(p,q)$.', 'Oś symetrii przechodzi przez wierzchołek: $x=p$.'], rozwiazanie='$W=(-1,-5)$, oś symetrii: $x=-1$.')

tw('11', 1, 'Wzorem funkcji $f$ zapisanym w postaci ogólnej jest', wstep=W10,
   opcje={'A': '$f(x)=3x^2+6x-2$', 'B': '$f(x)=3x^2+2x-2$', 'C': '$f(x)=3x^2-2$', 'D': '$f(x)=3x^2+6x-4$'}, poprawna='A',
   bledy={'B': 'Mnożymy cały nawias przez $3$: $3\\cdot2x=6x$.', 'C': '$(x+1)^2=x^2+2x+1$, a nie $x^2+1$.', 'D': 'Przez $3$ trzeba pomnożyć także jedynkę: $3-5=-2$.'},
   hint=['$(x+1)^2=x^2+2x+1$.', 'Pomnóż przez $3$ i odejmij $5$.'], rozwiazanie='$3(x^2+2x+1)-5=3x^2+6x-2$.')

W12 = 'Ciąg $(a_n)$ jest określony wzorem $a_n=54\\cdot\\left(\\frac13\\right)^{n-4}$ dla każdej liczby naturalnej $n\\ge1$.'
tw('12', 1, 'Drugi wyraz ciągu $(a_n)$ jest równy', wstep=W12,
   opcje={'A': '$6$', 'B': '$162$', 'C': '$486$', 'D': '$1458$'}, poprawna='C',
   bledy={'A': '$\\left(\\tfrac13\\right)^{-2}=9$, a nie $\\tfrac19$.', 'B': '$\\left(\\tfrac13\\right)^{-2}=9$, a nie $3$.', 'D': 'Wykładnik to $2-4=-2$, a nie $-3$.'},
   hint=['Podstaw $n=2$: wykładnik $-2$.', '$\\left(\\tfrac13\\right)^{-2}=3^2=9$.'], rozwiazanie='$a_2=54\\cdot\\left(\\tfrac13\\right)^{-2}=54\\cdot9=486$.')

tw('13', 1, 'Ciąg $(a_n)$ jest', wstep=W12,
   opcje={'A': 'geometryczny i iloraz tego ciągu jest równy $3$.', 'B': 'geometryczny i iloraz tego ciągu jest równy $\\tfrac13$.', 'C': 'arytmetyczny i różnica tego ciągu jest równa $3$.', 'D': 'arytmetyczny i różnica tego ciągu jest równa $\\tfrac13$.'}, poprawna='B',
   bledy={'A': 'Każdy kolejny wyraz to poprzedni pomnożony przez $\\tfrac13$, więc wyrazy maleją.', 'C': 'Stały jest iloraz kolejnych wyrazów, a nie ich różnica.', 'D': 'Stały jest iloraz kolejnych wyrazów, a nie ich różnica.'},
   hint=['Oblicz $\\tfrac{a_{n+1}}{a_n}$.', '$\\tfrac{a_{n+1}}{a_n}=\\left(\\tfrac13\\right)^{(n-3)-(n-4)}$.'], rozwiazanie='$\\dfrac{a_{n+1}}{a_n}=\\left(\\tfrac13\\right)^1=\\tfrac13$, więc ciąg jest geometryczny o ilorazie $\\tfrac13$.')

tw('14', 1, 'Trzywyrazowy ciąg $(x,\\ x+6,\\ 4x+24)$, o wszystkich wyrazach dodatnich, jest geometryczny.\n\nIloraz tego ciągu jest równy',
   opcje={'A': '$(-4)$', 'B': '$2$', 'C': '$4$', 'D': '$6$'}, poprawna='C',
   bledy={'A': 'Wyrazy są dodatnie, więc iloraz jest dodatni.', 'B': 'To wartość $x$, czyli pierwszy wyraz, a nie iloraz.', 'D': 'To różnica dwóch pierwszych wyrazów, a nie ich iloraz.'},
   hint=['Zauważ, że $4x+24=4(x+6)$.', 'Warunek: $(x+6)^2=x(4x+24)$.'], rozwiazanie='$(x+6)^2=4x(x+6)\\Rightarrow x+6=4x\\Rightarrow x=2$. Ciąg $(2,8,32)$, iloraz $4$.')

tw('15', 1, 'Kąt $\\alpha$ jest ostry i spełnia warunek $2\\sin\\alpha+\\sin^2\\alpha=\\cos\\alpha-\\cos^2\\alpha+1$.\n\nTangens kąta $\\alpha$ jest równy',
   opcje={'A': '$\\tfrac12$', 'B': '$\\tfrac{\\sqrt5}5$', 'C': '$1$', 'D': '$2$'}, poprawna='A',
   bledy={'B': 'To $\\sin\\alpha$, a nie $\\operatorname{tg}\\alpha$.', 'C': 'Z równania wynika $2\\sin\\alpha=\\cos\\alpha$, a nie $\\sin\\alpha=\\cos\\alpha$.', 'D': 'Odwrócony iloraz: z $2\\sin\\alpha=\\cos\\alpha$ wynika $\\tfrac{\\sin\\alpha}{\\cos\\alpha}=\\tfrac12$.'},
   hint=['Użyj jedynki trygonometrycznej: $1-\\cos^2\\alpha=\\sin^2\\alpha$.', 'Po redukcji: $2\\sin\\alpha=\\cos\\alpha$.'], rozwiazanie='Prawa strona to $\\cos\\alpha+\\sin^2\\alpha$, więc $2\\sin\\alpha=\\cos\\alpha$ i $\\operatorname{tg}\\alpha=\\tfrac12$.')

tw('16', 1, 'Cztery różne punkty: $A$, $B$, $C$ oraz $D$, leżą na okręgu o środku w punkcie $S$. Odcinek $AC$ jest średnicą tego okręgu. Cięciwa $BD$ przecina tę średnicę. Oznaczmy przez $\\beta$ miarę kąta wpisanego $ABD$, natomiast przez $\\gamma$ – miarę kąta wpisanego $CAD$ (zobacz rysunek).\n\nSuma $\\beta+\\gamma$ jest równa', rysunek=fig16(),
   opcje={'A': '$45^\\circ$', 'B': '$60^\\circ$', 'C': '$90^\\circ$', 'D': '$120^\\circ$'}, poprawna='C',
   bledy={'A': 'Kąt $ADC$ jest prosty, więc dwa pozostałe kąty trójkąta $ADC$ mają razem $90^\\circ$.', 'B': 'Kąty $ABD$ i $ACD$ są równe, a w trójkącie $ADC$ kąt przy $D$ jest prosty.', 'D': 'Kąt $ADC$ jest oparty na średnicy: $\\beta+\\gamma=180^\\circ-90^\\circ$.'},
   hint=['Kąt $ABD$ jest oparty na tym samym łuku co kąt $ACD$.', 'Kąt $ADC$ jest oparty na średnicy.'], rozwiazanie='$|\\sphericalangle ACD|=\\beta$ (ten sam łuk $AD$), $|\\sphericalangle ADC|=90^\\circ$. W trójkącie $ADC$: $\\beta+\\gamma=90^\\circ$.')

tw('17', 1, 'W prostokątnym trójkącie równoramiennym przeciwprostokątna ma długość $6$.\n\nObwód tego trójkąta jest równy',
   opcje={'A': '$3(\\sqrt2+2)$', 'B': '$6(\\sqrt2+1)$', 'C': '$6(\\sqrt2+2)$', 'D': '$18$'}, poprawna='B',
   bledy={'A': 'Przyprostokątne są dwie: $2\\cdot3\\sqrt2+6$.', 'C': 'Przyprostokątna to $\\tfrac6{\\sqrt2}=3\\sqrt2$. Długość $6$ ma przeciwprostokątna.', 'D': 'Trójkąt prostokątny nie jest równoboczny; przyprostokątne są krótsze od przeciwprostokątnej.'},
   hint=['Jeśli przyprostokątna ma długość $a$, to przeciwprostokątna ma długość $a\\sqrt2$.', '$a=3\\sqrt2$; obwód $=2a+6$.'], rozwiazanie='$a\\sqrt2=6\\Rightarrow a=3\\sqrt2$. Obwód $6\\sqrt2+6=6(\\sqrt2+1)$.')

tw('18', 1, 'Trójkąt $ABC$ o bokach długości $|AB|=8$, $|AC|=10$ i $|BC|=14$ jest podobny do trójkąta $KLM$ o obwodzie $48$.\n\nNajdłuższy bok trójkąta $KLM$ ma długość',
   opcje={'A': '$30$', 'B': '$21$', 'C': '$15$', 'D': '$\\tfrac{28}3$'}, poprawna='B',
   bledy={'A': 'Do boku dodano różnicę obwodów, a boki trójkątów podobnych są proporcjonalne.', 'C': 'To długość boku odpowiadającego bokowi $AC$, a nie najdłuższego.', 'D': 'Skala to $\\tfrac{48}{32}=\\tfrac32$, a nie $\\tfrac23$.'},
   hint=['Obwód trójkąta $ABC$ to $32$; skala podobieństwa $k=\\tfrac{48}{32}$.', 'Najdłuższy bok: $14\\cdot k$.'], rozwiazanie='$k=\\tfrac{48}{32}=\\tfrac32$, najdłuższy bok $14\\cdot\\tfrac32=21$.')

tw('19', 1, 'W układzie współrzędnych $(x,y)$ dany jest okrąg $\\mathcal O$ o środku w punkcie $S=(5,-4)$. Odcinek $AB$, gdzie $A=(-2,-9)$ i $B=(12,y_B)$, jest średnicą okręgu $\\mathcal O$.\n\nWspółrzędna $y_B$ punktu $B$ jest równa',
   opcje={'A': '$17$', 'B': '$1$', 'C': '$(-1)$', 'D': '$\\left(-\\tfrac{13}2\\right)$'}, poprawna='B',
   bledy={'A': 'Błąd znaku: $y_B=-8+9$, a nie $8+9$.', 'C': 'Błąd znaku: z $-9+y_B=-8$ wynika $y_B=9-8$.', 'D': 'To druga współrzędna środka odcinka $AS$. Środkiem odcinka $AB$ jest $S$.'},
   hint=['Środek okręgu jest środkiem średnicy.', '$\\tfrac{-9+y_B}2=-4$.'], rozwiazanie='$\\tfrac{-9+y_B}2=-4\\Rightarrow y_B=1$.')

W20 = 'W układzie współrzędnych $(x,y)$ punkty $A=(0,5)$, $B=(6,2)$ oraz $C=(0,-10)$ są wierzchołkami trójkąta prostokątnego.'
tw('20', 1, 'Bok $AB$ tego trójkąta zawiera się w prostej o równaniu', wstep=W20,
   opcje={'A': '$y=-\\tfrac12x+5$', 'B': '$y=\\tfrac12x+5$', 'C': '$y=-2x+5$', 'D': '$y=-\\tfrac12x-10$'}, poprawna='A',
   bledy={'B': 'Od $A$ do $B$ druga współrzędna maleje, więc współczynnik kierunkowy jest ujemny.', 'C': 'Odwrócony iloraz przyrostów: $\\tfrac{2-5}{6-0}=-\\tfrac12$.', 'D': 'Ta prosta przechodzi przez punkt $C$, a nie przez $A$.'},
   hint=['$a=\\dfrac{y_B-y_A}{x_B-x_A}$.', 'Punkt $A$ leży na osi $Oy$, więc $b=5$.'], rozwiazanie='$a=\\tfrac{-3}6=-\\tfrac12$, $b=5$: $y=-\\tfrac12x+5$.')

tw('21', 1, 'Tangens kąta ostrego $CAB$ jest równy', wstep=W20,
   opcje={'A': '$\\tfrac12$', 'B': '$\\tfrac{\\sqrt5}5$', 'C': '$\\tfrac{2\\sqrt5}5$', 'D': '$2$'}, poprawna='D',
   bledy={'A': 'Odwrócony iloraz: to tangens kąta $ACB$.', 'B': 'To $\\cos\\sphericalangle CAB$.', 'C': 'To $\\sin\\sphericalangle CAB$.'},
   hint=['Oblicz długości boków i sprawdź, przy którym wierzchołku leży kąt prosty.', 'Kąt prosty leży przy $B$: $\\operatorname{tg}\\sphericalangle CAB=\\tfrac{|BC|}{|AB|}$.'], rozwiazanie='$|AB|=\\sqrt{45}=3\\sqrt5$, $|BC|=\\sqrt{180}=6\\sqrt5$, $|AC|=15$; $45+180=225$, więc kąt prosty leży przy $B$. $\\operatorname{tg}\\sphericalangle CAB=\\tfrac{6\\sqrt5}{3\\sqrt5}=2$.')

tw('22', 1, 'W układzie współrzędnych $(x,y)$ proste $k$ oraz $l$ są określone równaniami\n$$k:\\ y=(2m+1)x+(m-2)\\qquad l:\\ y=7x+4$$\nProste $k$ oraz $l$ są równoległe, gdy liczba $m$ jest równa',
   opcje={'A': '$3$', 'B': '$4$', 'C': '$6$', 'D': '$7$'}, poprawna='A',
   bledy={'B': 'Błąd znaku: z $2m+1=7$ wynika $2m=6$, a nie $2m=8$.', 'C': 'Porównano wyrazy wolne zamiast współczynników kierunkowych.', 'D': 'Z liczbą $7$ porównuje się cały współczynnik $2m+1$.'},
   hint=['Proste równoległe mają równe współczynniki kierunkowe.', '$2m+1=7$.'], rozwiazanie='$2m+1=7\\Rightarrow m=3$ (wyrazy wolne $1$ i $4$ są różne, więc proste się nie pokrywają).')

tw('23', 1, 'Każda z krawędzi graniastosłupa prawidłowego sześciokątnego ma długość $4$.\n\nObjętość tego graniastosłupa jest równa',
   opcje={'A': '$16\\sqrt3$', 'B': '$24\\sqrt3$', 'C': '$64$', 'D': '$96\\sqrt3$'}, poprawna='D',
   bledy={'A': 'Podstawa składa się z sześciu trójkątów równobocznych, a uwzględniono tylko jeden.', 'B': 'To pole podstawy; trzeba je jeszcze pomnożyć przez wysokość $4$.', 'C': 'To objętość sześcianu o krawędzi $4$, a podstawą graniastosłupa jest sześciokąt.'},
   hint=['Pole podstawy: $6\\cdot\\tfrac{a^2\\sqrt3}4$.', 'Objętość: pole podstawy razy wysokość $4$.'], rozwiazanie='$P=6\\cdot\\tfrac{16\\sqrt3}4=24\\sqrt3$, $V=4P=96\\sqrt3$.')

tw('24', 1, 'Tworząca stożka ma długość $14$ i jest nachylona do płaszczyzny podstawy pod kątem $30^\\circ$.\n\nWysokość tego stożka jest równa',
   opcje={'A': '$7$', 'B': '$7\\sqrt2$', 'C': '$7\\sqrt3$', 'D': '$\\tfrac{14\\sqrt3}3$'}, poprawna='A',
   bledy={'B': 'Tak byłoby przy kącie $45^\\circ$.', 'C': 'To promień podstawy ($14\\cos30^\\circ$).', 'D': 'Tworząca jest przeciwprostokątną, więc potrzebny jest sinus, a nie tangens.'},
   hint=['Wysokość leży naprzeciw kąta $30^\\circ$, a tworząca jest przeciwprostokątną.', '$H=14\\sin30^\\circ$.'], rozwiazanie='$H=14\\cdot\\tfrac12=7$.')

tw('25', 1, 'W pewnym ostrosłupie prawidłowym liczba wszystkich krawędzi jest o $7$ większa od liczby wszystkich wierzchołków.\n\nPodstawą tego ostrosłupa jest',
   opcje={'A': 'sześciokąt foremny.', 'B': 'siedmiokąt foremny.', 'C': 'ośmiokąt foremny.', 'D': 'dziewięciokąt foremny.'}, poprawna='C',
   bledy={'A': 'Ostrosłup sześciokątny ma $12$ krawędzi i $7$ wierzchołków, a $12-7=5$.', 'B': 'Ostrosłup o $n$-kątnej podstawie ma $n+1$ wierzchołków; pominięto wierzchołek poza podstawą.', 'D': 'Ostrosłup dziewięciokątny ma $18$ krawędzi i $10$ wierzchołków, a $18-10=8$.'},
   hint=['Ostrosłup o podstawie $n$-kąta ma $2n$ krawędzi i $n+1$ wierzchołków.', '$2n-(n+1)=7$.'], rozwiazanie='$2n-(n+1)=7\\Rightarrow n=8$, czyli podstawą jest ośmiokąt foremny.')

tw('26', 2, '**Rozwiąż nierówność**\n$$x(2x+5)>3$$',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $x\\in(-\\infty,-3)\\cup\\left(\\tfrac12,+\\infty\\right)$.'}, {'pkt': 1, 'kryterium': 'Obliczenie pierwiastków trójmianu $2x^2+5x-3$: $-3$ i $\\tfrac12$.'}],
   hint=['Po prawej stronie stoi $3$, więc nie porównuj czynników z zerem. Przenieś: $2x^2+5x-3>0$.', '$\\Delta=49$.'], rozwiazanie='$2x^2+5x-3>0$, $\\Delta=49$, $x_1=-3$, $x_2=\\tfrac12$. Ramiona w górę: $x\\in(-\\infty,-3)\\cup\\left(\\tfrac12,+\\infty\\right)$.')

tw('27', 2, '**Wykaż, że dla każdej liczby rzeczywistej $x\\ne2$ i dla każdej liczby rzeczywistej $y$ prawdziwa jest nierówność**\n$$x^2+(y-2)(y+2)>4(x-2)$$',
   schemat=[{'pkt': 2, 'kryterium': 'Przekształcenie do $(x-2)^2+y^2>0$ i uzasadnienie z założeniem $x\\ne2$.'}, {'pkt': 1, 'kryterium': 'Przekształcenie do postaci $(x-2)^2+y^2>0$ (bez pełnego uzasadnienia).'}],
   hint=['Wymnóż i przenieś wszystko na lewą stronę: $x^2-4x+4+y^2>0$.', 'Rozpoznaj $(x-2)^2$ i wykorzystaj założenie $x\\ne2$.'], rozwiazanie='$x^2+y^2-4>4x-8\\Leftrightarrow(x-2)^2+y^2>0$. Dla $x\\ne2$ mamy $(x-2)^2>0$, a $y^2\\ge0$, więc suma jest dodatnia.')

tw('28', 2, 'W pewnym sklepie papierniczym zeszyt $\\mathcal Z$ kosztuje $x$ złotych, a długopis $\\mathcal D$ kosztuje $y$ złotych. Ola kupiła w tym sklepie $7$ zeszytów $\\mathcal Z$ oraz $4$ długopisy $\\mathcal D$ i zapłaciła za te zakupy $49$ złotych. Igor kupił w tym sklepie $3$ zeszyty $\\mathcal Z$ oraz $6$ długopisów $\\mathcal D$ i zapłacił za te zakupy $33$ złote.\n\n**Oblicz cenę $x$ zeszytu $\\mathcal Z$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $5{,}40$ zł.'}, {'pkt': 1, 'kryterium': 'Układ równań $7x+4y=49$, $3x+6y=33$ albo równanie z jedną niewiadomą.'}],
   hint=['Ułóż układ: $7x+4y=49$, $3x+6y=33$.', 'Z drugiego równania: $y=5{,}5-0{,}5x$.'], rozwiazanie='$y=5{,}5-0{,}5x$; $7x+4(5{,}5-0{,}5x)=49\\Rightarrow5x=27\\Rightarrow x=5{,}4$. Zeszyt kosztuje $5{,}40$ zł.')

tw('29', 2, 'Funkcja liniowa $f$ jest określona wzorem $f(x)=-3x+m^2-10m$, gdzie $m$ jest pewną liczbą rzeczywistą. W układzie współrzędnych $(x,y)$ wykres funkcji $f$ przecina oś $Oy$ w punkcie o współrzędnych $(0,-25)$.\n\n**Oblicz $m$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $m=5$ (z uzasadnieniem, że to jedyne rozwiązanie).'}, {'pkt': 1, 'kryterium': 'Zapis równania $m^2-10m=-25$.'}],
   hint=['Punkt przecięcia z osią $Oy$: $f(0)=m^2-10m$.', '$m^2-10m+25=0$ – kwadrat różnicy.'], rozwiazanie='$f(0)=m^2-10m=-25\\Rightarrow(m-5)^2=0\\Rightarrow m=5$.')

KS = {1: 5, 2: 20, 3: 12, 4: 8, 5: 5}
tw('30', 2, 'Wśród $50$ osób przeprowadzono ankietę z pytaniem: *Ile książek udało Ci się przeczytać w czasie wakacji?* Każdy z ankietowanych zaznaczył dokładnie jedną odpowiedź. Wyniki:\n\n| Deklarowana liczba książek | $1$ | $2$ | $3$ | $4$ | $5$ |\n|---|---|---|---|---|---|\n| Liczba osób | $5$ | $20$ | $12$ | $8$ | $5$ |\n\n**Oblicz średnią arytmetyczną oraz medianę deklarowanej liczby książek przeczytanych przez ankietowanych.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawne wyniki: średnia $2{,}76$, mediana $2{,}5$.'}, {'pkt': 1, 'kryterium': 'Obliczenie średniej $2{,}76$ albo mediany $2{,}5$.'}],
   hint=['Średnia: pomnóż każdą liczbę książek przez liczbę osób, dodaj iloczyny i podziel sumę przez $50$.', 'Mediana przy $50$ odpowiedziach to średnia $25.$ i $26.$ wyniku.'], rozwiazanie='Średnia: $\\tfrac{5+40+36+32+25}{50}=\\tfrac{138}{50}=2{,}76$. Narastająco: $5,25,37,45,50$. Wynik $25.$ to $2$, a $26.$ to $3$, więc mediana jest równa $2{,}5$.')

tw('31', 2, 'Doświadczenie losowe polega na dwukrotnym rzucie symetryczną sześcienną kostką do gry. Zdarzenie $A$ polega na tym, że suma liczb wyrzuconych oczek będzie liczbą nieparzystą mniejszą od $8$.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $P(A)=\\tfrac{12}{36}=\\tfrac13$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $|\\Omega|=36$ albo wypisanie wszystkich $12$ zdarzeń sprzyjających.'}],
   hint=['$|\\Omega|=6\\cdot6=36$.', 'Możliwe sumy to $3$, $5$ i $7$. Policz pary dla każdej z nich.'], rozwiazanie='Suma $3$: $2$ pary, $5$: $4$ pary, $7$: $6$ par. $|A|=12$, $P(A)=\\tfrac{12}{36}=\\tfrac13$.')

tw('32', 4, 'W trapezie równoramiennym $ABCD$ przekątna $BD$ ma długość $34$ i tworzy z dłuższą podstawą $AB$ taki kąt ostry $\\alpha$, że $\\cos\\alpha=\\frac{15}{17}$. Różnica długości podstaw $AB$ i $CD$ tego trapezu jest równa $24$.\n\n**Oblicz długość ramienia $AD$ tego trapezu.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $|AD|=20$.'}, {'pkt': 3, 'kryterium': 'Obliczenie wysokości $h=16$ oraz $|AE|=12$ ($E$ – spodek wysokości z $D$).'}, {'pkt': 2, 'kryterium': 'Obliczenie wysokości $h=16$ albo $|BE|=30$.'}, {'pkt': 1, 'kryterium': 'Zapis $\\sin\\alpha=\\tfrac8{17}$ albo $|AE|=12$.'}],
   hint=['Poprowadź wysokość $DE$: trójkąt $BED$ jest prostokątny.', 'W trapezie równoramiennym $|AE|=\\tfrac{|AB|-|CD|}2=12$.'], rozwiazanie='$\\sin\\alpha=\\tfrac8{17}$, $h=34\\cdot\\tfrac8{17}=16$. $|AE|=\\tfrac{24}2=12$, więc $|AD|=\\sqrt{12^2+16^2}=20$.')

tw('33', 4, 'Dany jest ostrosłup prawidłowy czworokątny $ABCDS$ (zobacz rysunek). Pole powierzchni całkowitej tego ostrosłupa jest równe $144$ i jest $4$ razy większe od pola jego podstawy.\n\n**Oblicz wysokość tego ostrosłupa.**', rysunek=fig33(),
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $H=6\\sqrt2$.'}, {'pkt': 3, 'kryterium': 'Obliczenie wysokości ściany bocznej $h=9$.'}, {'pkt': 2, 'kryterium': 'Obliczenie krawędzi podstawy $a=6$.'}, {'pkt': 1, 'kryterium': 'Obliczenie pola podstawy $36$ albo pola powierzchni bocznej $108$.'}],
   hint=['Pole podstawy to $\\tfrac{144}4=36$, więc $a=6$; pole boczne $108$.', 'Jedna ściana ma pole $27=\\tfrac12\\cdot6\\cdot h$; potem użyj twierdzenia Pitagorasa z połową krawędzi podstawy.'], rozwiazanie='$P_p=36$, $a=6$, $P_b=108$, ściana: $\\tfrac12\\cdot6\\cdot h=27\\Rightarrow h=9$. $H=\\sqrt{9^2-3^2}=\\sqrt{72}=6\\sqrt2$.')

tw('34', 5, 'Ciąg arytmetyczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Suma $S_{12}$ dwunastu początkowych kolejnych wyrazów tego ciągu jest równa $114$. Średnia arytmetyczna drugiego, piątego i jedenastego wyrazu tego ciągu jest równa $8$.\n\n**a) Oblicz pierwszy wyraz i różnicę ciągu $(a_n)$.**\n\n**b) Oblicz liczbę $k$, dla której $a_k=1100$.**',
   schemat=[{'pkt': 5, 'kryterium': 'Poprawne wyniki: $a_1=-7$, $r=3$, $k=370$.'}, {'pkt': 4, 'kryterium': 'Obliczenie $a_1=-7$, $r=3$ i zapis równania $-7+(k-1)\\cdot3=1100$.'}, {'pkt': 3, 'kryterium': 'Obliczenie $a_1=-7$ i $r=3$.'}, {'pkt': 2, 'kryterium': 'Układ równań $2a_1+11r=19$, $a_1+5r=8$.'}, {'pkt': 1, 'kryterium': 'Jedno z równań układu.'}],
   hint=['$S_{12}=\\tfrac{2a_1+11r}2\\cdot12=114$ oraz $a_2+a_5+a_{11}=24$.', 'Układ: $2a_1+11r=19$, $a_1+5r=8$.'], rozwiazanie='$2a_1+11r=19$, $a_1+5r=8\\Rightarrow r=3$, $a_1=-7$. $-7+3(k-1)=1100\\Rightarrow k-1=369\\Rightarrow k=370$.')


# ---------- sprawdzenie wyników ----------
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(B[n]['pkt'] == A.orig[n]['pkt'] and B[n]['typ'] == A.orig[n]['typ'] for n in B)
assert ''.join(B[str(n)]['poprawna'] for n in range(1, 26)) == 'DACCBAADBCACBCACBBBADADAC'
near = lambda a, b: abs(a - b) < 1e-9; s = math.sqrt; Q = [Fr(i, 4) for i in range(-60, 61)]
assert (-4) ** 3 == -64 and (-3) ** 5 == -243 and Fr(3, 2) * 24 == 36 and 4 * 27 == 3 * 6 ** 2 and near((math.pi + 2) ** 2 - (math.pi - 2) ** 2, 8 * math.pi)
assert max(x for x in range(-20, 21) if Fr(9 - 2 * x, 3) >= Fr(5, 6)) == 3 and sum(x for x in range(-30, 31) if (x * x - 25) * (x - 3) == 0) == 3
f7 = lambda x: x + 3 if -5 < x <= -1 else -x + 1 if -1 < x <= 3 else -2 if 3 < x < 5 else None
D7 = [x for x in Q if f7(x) is not None]; assert (min(map(f7, D7)), max(map(f7, D7))) == (-2, 2) and all((f7(x) > 0) == (-3 < x < 1) and (f7(x) == -2) == (3 <= x < 5) for x in D7)
assert all(3 * (x + 1) ** 2 - 5 == 3 * x * x + 6 * x - 2 for x in Q) and 54 * Fr(1, 3) ** -2 == 486 and Fr(8, 2) == Fr(4 * 2 + 24, 8) == 4
sa, ca = 1 / s(5), 2 / s(5); assert near(2 * sa + sa ** 2, ca - ca ** 2 + 1) and near(sa, s(5) / 5)
assert near(2 * 6 / s(2) + 6, 6 * (s(2) + 1)) and 8 + 10 + 14 == 32 and 14 * Fr(48, 32) == 21 and 14 * Fr(2, 3) == Fr(28, 3) and ((-2 + 12) / 2, (-9 + 1) / 2) == (5, -4)
AB, BC, AC = math.dist((0, 5), (6, 2)), math.dist((6, 2), (0, -10)), math.dist((0, 5), (0, -10)); assert near(AB ** 2 + BC ** 2, AC ** 2) and near(BC / AB, 2) and near(AB / AC, s(5) / 5) and near(BC / AC, 2 * s(5) / 5) and Fr(-1, 2) * 6 + 5 == 2
assert 2 * 3 + 1 == 7 and 3 - 2 != 4 and near(6 * 16 * s(3) / 4 * 4, 96 * s(3)) and 14 / 2 == 7 and [n for n in range(3, 20) if 2 * n - (n + 1) == 7] == [8]
assert all((x * (2 * x + 5) > 3) == (x < -3 or x > Fr(1, 2)) for x in Q) and all(x * x + (y - 2) * (y + 2) - 4 * (x - 2) == (x - 2) ** 2 + y * y for x in range(-5, 6) for y in range(-5, 6))
x, y = Fr(54, 10), Fr(28, 10); assert 7 * x + 4 * y == 49 and 3 * x + 6 * y == 33 and [m for m in Q if m * m - 10 * m == -25] == [5]
L30 = [k for k, n in KS.items() for _ in range(n)]; assert len(L30) == 50 and mean(L30) == 2.76 and median(L30) == 2.5
assert sum((a + b) % 2 == 1 and a + b < 8 for a, b in itertools.product(range(1, 7), repeat=2)) == 12
assert 15 ** 2 + 8 ** 2 == 17 ** 2 and 34 * Fr(8, 17) == 16 and 12 ** 2 + 16 ** 2 == 20 ** 2 and 34 * Fr(15, 17) - 12 == 18
assert 36 + 4 * Fr(1, 2) * 6 * 9 == 144 == 4 * 36 and 81 - 9 == 72
a34 = lambda n: -7 + 3 * (n - 1); assert sum(map(a34, range(1, 13))) == 114 and a34(2) + a34(5) + a34(11) == 24 and a34(370) == 1100

A.zapisz()
