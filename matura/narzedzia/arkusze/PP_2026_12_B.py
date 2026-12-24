#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do próbnego arkusza PP z grudnia 2026 → dopisywane do matura/data/arkusze/PP-2026-12.json
(sufiks -B, pole blizniak_od). Ta sama struktura i wymagania co oryginał, inne liczby lub kontekst.
Każdy wynik sprawdzony rachunkiem (asercje na końcu pliku). Uruchamiać po PP_2026_12.py."""
import math
from fractions import Fraction as Fr
from itertools import product
from statistics import median
from wspolne import Blizniaki, luka, WYB, PF, UZ, UZP
from rysunki import Svg, Graph, SHADE, INK, arrow_defs, bar_chart

A = Blizniaki('PP-2026-12', 'próbna matura PP, grudzień 2026')
tw = A.tw
OCENY = [2, 4, 7, 6, 5, 1]


# ---------- rysunki ----------
def fig7():
    g = Graph(-5, 5, -5, 5, u=24); g.seg((-3.3, 5.3), (5.3, -3.3)); g.seg((-5.3, -2), (5.3, -2))
    return g.svg()


def fig21():
    s = Svg(230, 190); cx, rx, ry, yt, yb = 115, 90, 15, 34, 146
    A_, B, S_ = (47, yb + 9.8), (47, yt + 9.8), (cx, yb)
    s.poly([A_, B, S_], fill=SHADE); s.angle(S_, A_, B, r=36, fill='white', label='45°', lr=23)
    s.ellipse((cx, yt), rx, ry); s.ellipse((cx, yb), rx, ry, dash_back=True)
    s.line((cx - rx, yt), (cx - rx, yb)); s.line((cx + rx, yt), (cx + rx, yb)); s.dot(S_, r=2.2)
    s.text((A_[0], A_[1] + 17), 'A'); s.text((B[0] + 9, B[1] - 6), 'B'); s.text((S_[0] + 11, S_[1] + 5), 'S'); s.text((92, 92), 'd')
    return s.svg()


def fig28():
    g = Graph(-5, 5, -5, 5, u=24)
    g.seg((-4, -5), (2, 5)); g.seg((2, 5), (4, 0)); g.pt((-4, -5)); g.pt((4, 0), True); g.text(g.P(-1.6, 3.4), 'y = f(x)')
    return g.svg()


def fig31():
    s = Svg(330, 176); u = 15.2; P = lambda x, y: (26 + x * u, 148 - y * u); s.add(arrow_defs())
    s.poly([P(18, 0), P(0, 9), P(0, 3), P(6, 0)], fill=SHADE)
    s.add(f'<line x1="8" y1="148" x2="324" y2="148" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/><line x1="26" y1="172" x2="26" y2="0" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/>')
    s.line(P(1, -.2), P(1, .2)); s.line((22.5, P(0, 1)[1]), (29.5, P(0, 1)[1]))
    for p, n, dx, dy, it in ((P(18, 0), 'A', 0, 17, 1), (P(0, 9), 'B', -12, 6, 1), (P(0, 3), 'C', -12, 2, 1), (P(6, 0), 'D', 0, 17, 1), (P(1, 0), '1', 2, 17, 0), (P(0, 1), '1', -11, 5, 0), (P(0, 0), '0', -9, 16, 0)):
        s.text((p[0] + dx, p[1] + dy), n, italic=bool(it))
    s.text((318, 166), 'x'); s.text((40, 10), 'y')
    return s.svg()


def fig34():
    s = Svg(230, 225); k = 17; P = lambda x, y: (30 + x * k, 196 - y * k); x = 1.7
    K, L, M = P(0, x), P(10, 10 - 4 * x), P(2 * x, 10)
    s.poly([K, L, M], fill=SHADE); s.poly([P(0, 0), P(10, 0), P(10, 10), P(0, 10)])
    for p, n, dx, dy in ((P(0, 0), 'A', -10, 14), (P(10, 0), 'B', 10, 14), (P(10, 10), 'C', 10, -5), (P(0, 10), 'D', -10, -5), (K, 'K', -13, 5), (L, 'L', 12, 5), (M, 'M', 0, -8), (P(0, x / 2), 'x', -11, 5)):
        s.text((p[0] + dx, p[1] + dy), n)
    s.text((P(5, 0)[0], P(0, 0)[1] + 18), '10', italic=False)
    return s.svg()


# ---------- zadania ----------
tw('1', 1, WYB + '\n\nLiczba $\\sqrt{\\dfrac1{36}+\\dfrac1{64}}$ jest równa',
   opcje={'A': '$\\dfrac7{24}$', 'B': '$\\dfrac5{24}$', 'C': '$\\dfrac1{10}$', 'D': '$\\dfrac1{14}$'}, poprawna='B',
   bledy={'A': 'To $\\frac16+\\frac18$, czyli suma pierwiastków. Pierwiastek z sumy nie jest sumą pierwiastków.', 'C': 'Ułamków nie dodaje się przez dodanie mianowników: $\\frac1{36}+\\frac1{64}\\ne\\frac1{100}$.', 'D': 'Suma $6+8$ w mianowniku nie wynika z żadnego działania na tych ułamkach. Trzeba je sprowadzić do wspólnego mianownika.'},
   hint=['Najpierw wykonaj dodawanie pod pierwiastkiem.', 'Wspólnym mianownikiem jest $24^2=576$: $36\\cdot16=576$ i $64\\cdot9=576$.'],
   rozwiazanie='$\\frac1{36}+\\frac1{64}=\\frac{16+9}{576}=\\frac{25}{576}$, więc $\\sqrt{\\frac{25}{576}}=\\frac5{24}$.')

tw('2', 1, WYB + '\n\nLiczba $\\left|4-|2-11|\\right|$ jest równa',
   opcje={'A': '$17$', 'B': '$13$', 'C': '$9$', 'D': '$5$'}, poprawna='D',
   bledy={'A': 'To $4+13$. Tymczasem $|2-11|=9$, a tę liczbę odejmujemy.', 'B': 'To $4+9$, a w wyrażeniu jest odejmowanie: $4-9$.', 'C': 'To wartość $|2-11|$. Trzeba ją jeszcze odjąć od $4$.'},
   hint=['Zacznij od wewnętrznej wartości bezwzględnej.', '$|2-11|=9$, więc zostaje $|4-9|$.'],
   rozwiazanie='$|2-11|=|-9|=9$, zatem $|4-9|=|-5|=5$.')

tw('3', 1, WYB + '\n\nLiczba $\\dfrac{6^8\\cdot10^8\\cdot5^7}{12^8}$ jest równa',
   opcje={'A': '$5^{15}$', 'B': '$5^{16}$', 'C': '$5^{56}$', 'D': '$5^{112}$'}, poprawna='A',
   bledy={'B': 'Czynnik $5^7$ ma wykładnik $7$, więc suma wykładników to $8+7$.', 'C': 'Przy mnożeniu potęg wykładniki dodajemy: $8+7$, zamiast mnożyć $8\\cdot7$.', 'D': 'Przy mnożeniu potęg o tej samej podstawie wykładniki dodajemy.'},
   hint=['Potęgi o wykładniku $8$ zbierz razem: $\\left(\\frac{6\\cdot10}{12}\\right)^8$.', '$\\frac{6\\cdot10}{12}=5$.'],
   rozwiazanie='$\\frac{6^8\\cdot10^8}{12^8}=\\left(\\frac{60}{12}\\right)^8=5^8$, więc cała liczba to $5^8\\cdot5^7=5^{15}$.')

tw('4', 1, WYB + '\n\nJeżeli $\\log_35=m$, to liczba $\\log_345$ jest równa',
   opcje={'A': '$m+9$', 'B': '$m+2$', 'C': '$9m$', 'D': '$2m$'}, poprawna='B',
   bledy={'A': 'Składnikiem jest $\\log_39=2$, a nie sama liczba $9$.', 'C': '$9m=\\log_35^9$. Logarytm iloczynu jest sumą logarytmów.', 'D': '$2m=\\log_35^2=\\log_325$.'},
   hint=['Rozłóż $45=5\\cdot9$.', 'Logarytm iloczynu jest sumą logarytmów, a $\\log_39=2$.'],
   rozwiazanie='$\\log_345=\\log_3(5\\cdot9)=\\log_35+\\log_39=m+2$.')

tw('5', 1, WYB + '\n\nDla każdej liczby rzeczywistej $x$ wartość wyrażenia $16x^2-(x-2)^2$ jest równa wartości wyrażenia',
   opcje={'A': '$(3x-2)(5x-2)$', 'B': '$(3x+2)(5x-2)$', 'C': '$(3x-2)(5x+2)$', 'D': '$(3x+2)(5x+2)$'}, poprawna='B',
   bledy={'A': 'W pierwszym czynniku $4x-(x-2)=3x+2$: minus przed nawiasem zmienia znak dwójki.', 'C': 'Znaki dwójek są zamienione. $4x-(x-2)=3x+2$, a $4x+(x-2)=5x-2$.', 'D': 'W drugim czynniku $4x+(x-2)=5x-2$.'},
   hint=['To różnica kwadratów: $(4x)^2-(x-2)^2$.', 'Skorzystaj ze wzoru $a^2-b^2=(a-b)(a+b)$, gdzie $a=4x$, $b=x-2$.'],
   rozwiazanie='$(4x)^2-(x-2)^2=\\left(4x-(x-2)\\right)\\left(4x+(x-2)\\right)=(3x+2)(5x-2)$.')

tw('6', 1, WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od $(-2)$, $0$ oraz $5$ wartość wyrażenia\n$$\\frac{x^2-10x+25}{x^2+2x}:\\frac{3x-15}{x}$$\njest równa wartości wyrażenia',
   opcje={'A': '$\\dfrac{x-5}{3x+6}$', 'B': '$\\dfrac1{3x+6}$', 'C': '$\\dfrac{(x-5)^2}{3x+6}$', 'D': '$\\dfrac{x-5}{x+2}$'}, poprawna='A',
   bledy={'B': 'W liczniku jest $(x-5)^2$, a skraca się tylko jeden czynnik $x-5$.', 'C': 'Wyrażenie $3x-15=3(x-5)$ trafia do mianownika, więc jeden czynnik $x-5$ się skraca.', 'D': 'W mianowniku została jeszcze liczba $3$, bo $3x-15=3(x-5)$.'},
   hint=['Dzielenie zamień na mnożenie przez odwrotność i rozłóż wyrażenia na czynniki.', '$x^2-10x+25=(x-5)^2$, $x^2+2x=x(x+2)$, $3x-15=3(x-5)$.'],
   rozwiazanie='$\\frac{(x-5)^2}{x(x+2)}\\cdot\\frac{x}{3(x-5)}=\\frac{x-5}{3(x+2)}=\\frac{x-5}{3x+6}$.')

uk = lambda a, b: '$\\begin{cases}' + a + '\\\\ ' + b + '\\end{cases}$'
tw('7', 1, 'Na rysunku, w kartezjańskim układzie współrzędnych $(x,y)$, przedstawiono interpretację geometryczną jednego z poniższych układów równań A–D.\n\n' + WYB + '\n\nUkładem równań, którego interpretację geometryczną przedstawiono na rysunku, jest', rysunek=fig7(),
   opcje={'A': uk('x-y=2', 'x=-2'), 'B': uk('x-y=2', 'y=-2'), 'C': uk('x+y=2', 'y=-2'), 'D': uk('x+y=2', 'x=-2')}, poprawna='C',
   bledy={'A': 'Prosta $x=-2$ jest pionowa, a na rysunku druga prosta jest pozioma. Ponadto $x-y=2$ to $y=x-2$.', 'B': 'Równanie $x-y=2$ to prosta $y=x-2$, która przecina oś $Oy$ w punkcie $(0,-2)$.', 'D': 'Prosta $x=-2$ jest pionowa, a na rysunku druga prosta jest pozioma.'},
   hint=['Pozioma prosta przecina oś $Oy$ w punkcie $(0,-2)$. Jakie ma równanie?', 'Prosta ukośna przechodzi przez punkty $(0,2)$ i $(2,0)$. Podstaw je do równań.'],
   rozwiazanie='Prosta pozioma ma równanie $y=-2$. Prosta ukośna przechodzi przez $(0,2)$ i $(2,0)$, więc ma równanie $y=-x+2$, czyli $x+y=2$.')

tw('8', 1, PF, wstep='Funkcja $f$ zmiennej $x$ jest określona za pomocą tabeli.\n\n| $x$ | $0$ | $1$ | $2$ | $3$ | $5$ | $7$ | $9$ |\n|---|---|---|---|---|---|---|---|\n| $f(x)$ | $9$ | $6$ | $2$ | $-1$ | $-4$ | $0$ | $3$ |',
   stwierdzenia=['Funkcja $f$ ma dokładnie jedno miejsce zerowe.', 'Funkcja $f$ jest malejąca.'], poprawna='PF',
   bledy_pf={'1': 'Miejsce zerowe to argument, dla którego $f(x)=0$. Taki jest tylko $x=7$. Liczba $f(0)=9$ jest różna od zera.', '2': 'Od argumentu $5$ wartości rosną: $f(5)=-4$, a $f(7)=0$.'},
   hint=['Szukaj zera w dolnym wierszu tabeli.', 'Porównaj kolejne wartości w dolnym wierszu, aż do ostatniej.'],
   rozwiazanie='$f(x)=0$ tylko dla $x=7$, więc jest jedno miejsce zerowe (P). Mamy $5\\lt7$, ale $f(5)=-4\\lt0=f(7)$, więc funkcja nie jest malejąca (F).')

tw('9', 1, 'Funkcja liniowa $f$ jest określona wzorem $f(x)=3x-13$. W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $f$ przechodzi przez punkt $P=(2k+1,\\ k)$, gdzie $k$ jest pewną liczbą rzeczywistą.\n\n' + WYB + '\n\nLiczba $k$ jest równa',
   opcje={'A': '$\\left(-\\dfrac{10}7\\right)$', 'B': '$2$', 'C': '$\\dfrac{12}5$', 'D': '$14$'}, poprawna='B',
   bledy={'A': 'To rozwiązanie równania $k=-6k-10$. Znak przy $6k$ powinien być dodatni.', 'C': 'To rozwiązanie równania $k=6k+1-13$. Liczbę $3$ trzeba pomnożyć przez oba składniki sumy $2k+1$.', 'D': 'To wynik po zamianie współrzędnych: $2k+1=3k-13$. Argumentem jest pierwsza współrzędna.'},
   hint=['Punkt leży na wykresie, gdy jego druga współrzędna jest wartością funkcji dla pierwszej.', 'Rozwiąż równanie $k=3(2k+1)-13$.'],
   rozwiazanie='$k=3(2k+1)-13=6k-10$, więc $5k=10$ i $k=2$. Punkt $P=(5,2)$ leży na wykresie, bo $3\\cdot5-13=2$.')

tw('10', 1, 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=3(x+5)^2-2$.\n\n' + WYB + '\n\nZbiorem wartości funkcji $f$ jest przedział',
   opcje={'A': '$(-\\infty,-5]$', 'B': '$(-\\infty,-2]$', 'C': '$[-5,+\\infty)$', 'D': '$[-2,+\\infty)$'}, poprawna='D',
   bledy={'A': 'Liczba $-5$ to pierwsza współrzędna wierzchołka, a ramiona paraboli są skierowane w górę.', 'B': 'Współczynnik $3$ jest dodatni, więc ramiona paraboli są skierowane w górę, a $-2$ jest wartością najmniejszą.', 'C': 'Liczba $-5$ to pierwsza współrzędna wierzchołka. O zbiorze wartości decyduje druga, czyli $-2$.'},
   hint=['Odczytaj współrzędne wierzchołka z postaci kanonicznej.', 'Sprawdź znak współczynnika przed kwadratem.'],
   rozwiazanie='Wierzchołek paraboli to $(-5,-2)$, a $a=3\\gt0$, więc $-2$ jest najmniejszą wartością. Zbiór wartości: $[-2,+\\infty)$.')

tw('11', 1, 'Temperatura $T$ herbaty stygnącej w pokoju zmienia się w czasie zgodnie z zależnością\n$$T(t)=20+60\\cdot2^{-0{,}05t}\\quad\\text{dla }t\\ge0,$$\ngdzie:\n\n$t$ – czas (w minutach), liczony od chwili $t=0$,\n\n$T$ – temperatura herbaty (w stopniach Celsjusza) w chwili $t$.\n\n' + WYB + '\n\nTemperatura tej herbaty (w stopniach Celsjusza) w chwili $t=40$ minut jest równa',
   opcje={'A': '$35$', 'B': '$50$', 'C': '$65$', 'D': '$80$'}, poprawna='A',
   bledy={'B': 'To temperatura w chwili $t=20$ minut, gdy wykładnik jest równy $-1$.', 'C': 'Dodajemy $60\\cdot2^{-2}=15$, a nie $45$.', 'D': 'To temperatura w chwili $t=0$.'},
   hint=['Podstaw $t=40$ i oblicz wykładnik.', '$2^{-2}=\\frac14$.'],
   rozwiazanie='$T(40)=20+60\\cdot2^{-2}=20+60\\cdot\\frac14=35$.')

tw('12', 1, WYB + '\n\nTrzywyrazowy ciąg $(3m,\\ m,\\ 5)$ jest geometryczny, gdy liczba $m$ jest równa',
   opcje={'A': '$15$', 'B': '$5$', 'C': '$\\dfrac13$', 'D': '$0$'}, poprawna='A',
   bledy={'B': 'Dla $m=5$ ciąg to $(15,5,5)$. Pierwszy iloraz jest równy $\\frac13$, a drugi $1$.', 'C': 'Dla $m=\\frac13$ ciąg to $\\left(1,\\frac13,5\\right)$. Pierwszy iloraz jest równy $\\frac13$, a drugi $15$.', 'D': 'Ciąg $(0,0,5)$ nie jest geometryczny: mnożąc $0$ przez dowolny iloraz, nie otrzymamy $5$.'},
   hint=['Drugi wyraz jest trzy razy mniejszy od pierwszego. Jaki jest iloraz ciągu?', 'Trzeci wyraz to $m\\cdot\\frac13=5$.'],
   rozwiazanie='Dla $m\\ne0$ iloraz jest równy $\\frac m{3m}=\\frac13$, więc $5=\\frac13m$ i $m=15$. Ciąg $(45,15,5)$ jest geometryczny. Dla $m=0$ ciąg $(0,0,5)$ nie jest geometryczny.')

tw('13', 1, 'Ciąg $(a_n)$ jest określony następująco:\n$$\\begin{cases}a_1=3\\\\ a_2=2\\\\ a_{n+2}=n\\cdot a_n+a_{n+1}\\end{cases}$$\ndla każdej liczby naturalnej $n\\ge1$.\n\n' + WYB + '\n\nCzwarty wyraz ciągu $(a_n)$ jest równy',
   opcje={'A': '$5$', 'B': '$7$', 'C': '$9$', 'D': '$19$'}, poprawna='C',
   bledy={'A': 'To trzeci wyraz: $a_3=1\\cdot3+2$. Czwarty obliczamy w następnym kroku.', 'B': 'To $a_2+a_3$. We wzorze wyraz $a_n$ jest jeszcze pomnożony przez $n$, a dla czwartego wyrazu $n=2$.', 'D': 'Tak wychodzi, gdy za $n$ podstawi się numer obliczanego wyrazu. Dla $a_3$ mamy $n=1$, a dla $a_4$ mamy $n=2$.'},
   hint=['Trzeci wyraz otrzymasz dla $n=1$: $a_3=1\\cdot a_1+a_2$.', 'Czwarty wyraz otrzymasz dla $n=2$.'],
   rozwiazanie='$a_3=1\\cdot3+2=5$, $a_4=2\\cdot a_2+a_3=2\\cdot2+5=9$.')

tw('14', 1, 'Kąt $\\alpha$ jest ostry i spełnia warunek $6\\sin^2\\alpha+6\\cos^2\\alpha=\\dfrac{3\\sin\\alpha}{\\cos\\alpha}$.\n\n' + WYB + '\n\nTangens kąta $\\alpha$ jest równy',
   opcje={'A': '$\\dfrac13$', 'B': '$\\dfrac12$', 'C': '$2$', 'D': '$18$'}, poprawna='C',
   bledy={'A': 'Lewa strona jest równa $6$, a nie $1$, bo oba składniki są pomnożone przez $6$.', 'B': 'Z równania $6=3\\operatorname{tg}\\alpha$ wynika $\\operatorname{tg}\\alpha=\\frac63$, a nie $\\frac36$.', 'D': 'Obie strony równania $6=3\\operatorname{tg}\\alpha$ trzeba podzielić przez $3$, a nie pomnożyć.'},
   hint=['Wyłącz $6$ przed nawias i skorzystaj z jedynki trygonometrycznej.', 'Prawa strona to $3\\operatorname{tg}\\alpha$.'],
   rozwiazanie='$6(\\sin^2\\alpha+\\cos^2\\alpha)=6$, a $\\frac{3\\sin\\alpha}{\\cos\\alpha}=3\\operatorname{tg}\\alpha$. Stąd $\\operatorname{tg}\\alpha=2$.')

tw('15', 1, PF, wstep='W okręgu $\\mathcal{O}$ kąt środkowy $\\alpha$ oraz kąt wpisany $\\beta$ są oparte na tym samym łuku. Suma miar kątów $\\alpha$ oraz $\\beta$ jest równa $108^\\circ$.',
   stwierdzenia=['Kąt $\\alpha$ jest prosty.', 'Kąt $\\beta$ ma miarę $36^\\circ$.'], poprawna='FP',
   bledy_pf={'1': 'Z $\\alpha=2\\beta$ i $\\alpha+\\beta=108^\\circ$ wynika $\\alpha=72^\\circ$.', '2': '$3\\beta=108^\\circ$, więc $\\beta=36^\\circ$.'},
   hint=['Kąt środkowy jest dwa razy większy od kąta wpisanego opartego na tym samym łuku.', 'Podstaw $\\alpha=2\\beta$ do sumy.'],
   rozwiazanie='$\\alpha=2\\beta$, więc $3\\beta=108^\\circ$. Stąd $\\beta=36^\\circ$ (P) i $\\alpha=72^\\circ$ (F).')

tw('16', 1, 'Pole trójkąta równoramiennego jest równe $25$. Kąt między ramionami tego trójkąta ma miarę $150^\\circ$.\n\n' + WYB + '\n\nDługość ramienia tego trójkąta jest równa',
   opcje={'A': '$10\\sqrt2$', 'B': '$10$', 'C': '$5\\sqrt2$', 'D': '$5$'}, poprawna='B',
   bledy={'A': 'Tak wychodzi z równania $\\frac18a^2=25$. We wzorze są tylko dwa czynniki równe $\\frac12$.', 'C': 'Tak wychodzi z równania $\\frac12a^2=25$. Pominięto jeden z czynników: $\\frac12$ albo $\\sin150^\\circ=\\frac12$.', 'D': 'To rozwiązanie równania $a^2=25$. We wzorze na pole są jeszcze czynniki $\\frac12$ oraz $\\sin150^\\circ$.'},
   hint=['Skorzystaj ze wzoru $P=\\frac12ab\\sin\\gamma$, gdzie oba boki to ramiona.', '$\\sin150^\\circ=\\sin30^\\circ=\\frac12$.'],
   rozwiazanie='$\\frac12a^2\\sin150^\\circ=\\frac14a^2=25$, więc $a^2=100$ i $a=10$.')

tw('17', 1, 'Trapez $\\mathcal{T}_1$, o polu równym $12$ i obwodzie równym $16$, jest podobny do trapezu $\\mathcal{T}_2$. Pole trapezu $\\mathcal{T}_2$ jest równe $192$.\n\n' + WYB + '\n\nObwód trapezu $\\mathcal{T}_2$ jest równy',
   opcje={'A': '$4096$', 'B': '$256$', 'C': '$196$', 'D': '$64$'}, poprawna='D',
   bledy={'A': 'Stosunek pól to $16=k^2$, więc obwód mnożymy przez $k=4$, a nie przez $16^2$.', 'B': 'Pole wzrosło $16$ razy, ale obwód zmienia się w skali $k=\\sqrt{16}=4$.', 'C': 'Obwód zwiększono o tyle, o ile wzrosło pole. W figurach podobnych stały jest stosunek długości, a nie różnica.'},
   hint=['Stosunek pól figur podobnych jest równy $k^2$.', '$k^2=\\frac{192}{12}=16$, a obwody mają się do siebie jak $k$.'],
   rozwiazanie='$k^2=\\frac{192}{12}=16$, więc $k=4$. Obwód $\\mathcal{T}_2$: $4\\cdot16=64$.')

W18 = 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest okrąg $\\mathcal{O}$ o równaniu\n$$(x+2)^2+y^2=20.$$'
tw('18.1', 1, WYB + '\n\nDługość okręgu $\\mathcal{O}$ jest równa', wstep=W18,
   opcje={'A': '$400\\pi$', 'B': '$40\\pi$', 'C': '$20\\pi$', 'D': '$4\\sqrt5\\pi$'}, poprawna='D',
   bledy={'A': 'To pole koła o promieniu $20$. Tutaj $r^2=20$, a pytamy o długość okręgu.', 'B': 'Liczba $20$ jest kwadratem promienia. Promień jest równy $\\sqrt{20}=2\\sqrt5$.', 'C': 'To pole koła: $\\pi r^2=20\\pi$. Długość okręgu to $2\\pi r$.'},
   hint=['Po prawej stronie równania okręgu stoi $r^2$.', '$r=\\sqrt{20}=2\\sqrt5$, a długość okręgu to $2\\pi r$.'],
   rozwiazanie='$r^2=20$, więc $r=2\\sqrt5$. Długość okręgu: $2\\pi\\cdot2\\sqrt5=4\\sqrt5\\pi$.')

tw('18.2', 1, 'Okrąg $\\mathcal{K}$ jest obrazem okręgu $\\mathcal{O}$ w symetrii osiowej względem osi $Oy$ układu współrzędnych.\n\n' + WYB + '\n\nOkrąg $\\mathcal{K}$ jest określony równaniem', wstep=W18,
   opcje={'A': '$(x+2)^2+y^2=20$', 'B': '$x^2+(y-2)^2=20$', 'C': '$(x-2)^2+y^2=20$', 'D': '$x^2+(y+2)^2=20$'}, poprawna='C',
   bledy={'A': 'To okrąg $\\mathcal{O}$. Byłby on swoim obrazem w symetrii względem osi $Ox$, bo jego środek na niej leży.', 'B': 'To okrąg o środku $(0,2)$. Symetria względem osi $Oy$ nie zamienia współrzędnych miejscami.', 'D': 'To okrąg o środku $(0,-2)$. Symetria względem osi $Oy$ zmienia tylko znak pierwszej współrzędnej.'},
   hint=['Symetria nie zmienia promienia. Wystarczy znaleźć obraz środka.', 'Środek $(-2,0)$ przechodzi na $(2,0)$.'],
   rozwiazanie='Środek $(-2,0)$ przechodzi w symetrii względem osi $Oy$ na $(2,0)$, a promień się nie zmienia. Równanie: $(x-2)^2+y^2=20$.')

tw('19', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ punkty $A=(-3,5)$ oraz $B=(4,\\ y_B)$ leżą na prostej $l$.\n\n' + WYB + '\n\nWspółczynnik kierunkowy prostej $l$ jest równy $(-2)$, gdy',
   opcje={'A': '$y_B=-9$', 'B': '$y_B=-8$', 'C': '$y_B=-2$', 'D': '$y_B=19$'}, poprawna='A',
   bledy={'B': 'To $-2\\cdot4$. Prosta $y=-2x$ nie przechodzi przez punkt $A$.', 'C': 'Dla $y_B=-2$ współczynnik jest równy $\\frac{-2-5}{7}=-1$.', 'D': 'Dla $y_B=19$ prosta się wznosi, a współczynnik kierunkowy jest równy $2$.'},
   hint=['Współczynnik kierunkowy to $\\frac{y_B-y_A}{x_B-x_A}$.', '$\\frac{y_B-5}{4+3}=-2$.'],
   rozwiazanie='$\\frac{y_B-5}{4-(-3)}=\\frac{y_B-5}{7}=-2$, więc $y_B-5=-14$ i $y_B=-9$.')

tw('20', 1, 'Tworząca stożka o promieniu podstawy $1$ ma długość $3$.\n\n' + WYB + '\n\nPowierzchnia boczna tego stożka po rozłożeniu na płaszczyźnie jest wycinkiem koła o kącie środkowym o mierze',
   opcje={'A': '$60^\\circ$', 'B': '$90^\\circ$', 'C': '$120^\\circ$', 'D': '$180^\\circ$'}, poprawna='C',
   bledy={'A': 'Łuk wycinka o kącie $60^\\circ$ i promieniu $3$ ma długość $\\pi$, a obwód podstawy to $2\\pi$.', 'B': 'Łuk wycinka o kącie $90^\\circ$ i promieniu $3$ ma długość $\\frac32\\pi$, a obwód podstawy to $2\\pi$.', 'D': 'Łuk wycinka o kącie $180^\\circ$ i promieniu $3$ ma długość $3\\pi$, a obwód podstawy to $2\\pi$.'},
   hint=['Promieniem wycinka jest tworząca, a jego łuk ma długość obwodu podstawy.', 'Porównaj $2\\pi\\cdot1$ z obwodem koła o promieniu $3$.'],
   rozwiazanie='Łuk wycinka ma długość $2\\pi\\cdot1=2\\pi$. Okrąg o promieniu $3$ ma długość $6\\pi$, więc wycinek jest trzecią częścią koła i ma kąt $120^\\circ$.')

tw('21', 1, 'Odcinek $AB$ jest wysokością walca, a odcinek $AS$ jest promieniem podstawy walca. Odcinek $SB$ ma długość $d$, a miara kąta $ASB$ jest równa $45^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nPole powierzchni całkowitej tego walca jest równe', rysunek=fig21(),
   opcje={'A': '$4\\pi d^3$', 'B': '$4\\pi d^2$', 'C': '$2\\pi d^3$', 'D': '$2\\pi d^2$'}, poprawna='D',
   bledy={'A': 'Pole powierzchni zależy od kwadratu długości, a promień podstawy jest krótszy od $d$.', 'B': 'Długość $d$ ma odcinek $SB$. Promień podstawy i wysokość są równe $\\frac d{\\sqrt2}$.', 'C': 'Pole powierzchni zależy od kwadratu długości. Sześcian długości pojawia się we wzorach na objętość.'},
   hint=['Trójkąt $SAB$ jest prostokątny i ma kąt $45^\\circ$. Oznacz $|AS|=|AB|=r$ i zapisz twierdzenie Pitagorasa.', '$2r^2=d^2$, a pole całkowite walca to $2\\pi r(r+h)$, gdzie $h=r$.'],
   rozwiazanie='Trójkąt $SAB$ ma kąt prosty przy $A$ i kąt $45^\\circ$ przy $S$, więc $|AS|=|AB|=r$ i $2r^2=d^2$. $P=2\\pi r(r+r)=4\\pi r^2=2\\pi d^2$.')

tw('22', 1, WYB + '\n\nWszystkich liczb naturalnych trzycyfrowych nieparzystych, w których zapisie dziesiętnym cyfry setek i dziesiątek są równe, jest',
   opcje={'A': '$45$', 'B': '$50$', 'C': '$90$', 'D': '$450$'}, poprawna='A',
   bledy={'B': 'Cyfra setek nie może być zerem, więc ma $9$ możliwości, a nie $10$.', 'C': 'Tyle jest wszystkich liczb trzycyfrowych o równych cyfrach setek i dziesiątek. Liczba ma być jeszcze nieparzysta.', 'D': 'Cyfry setek i dziesiątek nie wybieramy osobno. Wybór jednej wyznacza drugą.'},
   hint=['Dwie pierwsze cyfry są równe, więc wybierasz jedną. Czy może być zerem?', 'Cyfrę jedności wybierasz spośród $1,3,5,7,9$.'],
   rozwiazanie='Cyfra setek, równa cyfrze dziesiątek, jest różna od $0$: $9$ możliwości. Cyfra jedności jest nieparzysta: $5$ możliwości. Razem $9\\cdot5=45$.')

tw('23', 1, 'Doświadczenie losowe polega na trzykrotnym rzucie symetryczną sześcienną kostką do gry, która na każdej ściance ma inną liczbę oczek – od jednego do sześciu oczek. Zdarzenie $A$ polega na tym, że w pierwszym rzucie otrzymamy liczbę oczek podzielną przez $3$.\n\n' + WYB + '\n\nPrawdopodobieństwo zdarzenia $A$ jest równe',
   opcje={'A': '$\\dfrac16$', 'B': '$\\dfrac13$', 'C': '$\\dfrac1{18}$', 'D': '$\\dfrac1{108}$'}, poprawna='B',
   bledy={'A': 'To prawdopodobieństwo jednego konkretnego wyniku w pierwszym rzucie. Sprzyjają dwa wyniki: $3$ i $6$.', 'C': 'Wyniki pozostałych dwóch rzutów są dowolne, więc nie zmniejszają prawdopodobieństwa.', 'D': 'To $\\frac2{6^3}$. W liczniku zabrakło wszystkich możliwości dla dwóch ostatnich rzutów: $2\\cdot6\\cdot6$.'},
   hint=['Czy wyniki dwóch ostatnich rzutów mają wpływ na zdarzenie $A$?', '$|\\Omega|=6^3$, $|A|=2\\cdot6\\cdot6$.'],
   rozwiazanie='$|\\Omega|=6^3=216$, $|A|=2\\cdot6\\cdot6=72$, więc $P(A)=\\frac{72}{216}=\\frac13$.')

tw('24', 1, PF, wstep='Na diagramie przedstawiono wyniki sprawdzianu z fizyki w pewnej klasie maturalnej. Na osi poziomej podano oceny, które uzyskali uczniowie tej klasy, a na osi pionowej podano liczbę uczniów, którzy otrzymali daną ocenę.',
   rysunek=bar_chart(OCENY, list('123456'), 8, 'ocena', 'liczba|uczniów'),
   stwierdzenia=['Dominanta ocen uzyskanych z tego sprawdzianu przez uczniów tej klasy jest równa $3$.', 'Prawdopodobieństwo zdarzenia polegającego na tym, że wybrany losowo uczeń z tej klasy otrzymał z tego sprawdzianu piątkę, jest równe $\\dfrac15$.'], poprawna='PP',
   bledy_pf={'1': 'Dominanta to ocena, która wystąpiła najczęściej. Najwyższy słupek stoi nad oceną $3$, a $7$ to liczba osób.', '2': 'Uczniów jest $2+4+7+6+5+1=25$, a piątkę otrzymało $5$ z nich: $\\frac5{25}=\\frac15$.'},
   hint=['Dominanta to ocena pod najwyższym słupkiem.', 'Dodaj wysokości wszystkich słupków, aby obliczyć liczbę uczniów.'],
   rozwiazanie='Najwyższy słupek ma ocena $3$, więc dominanta to $3$ (P). Uczniów jest $25$, piątek $5$, prawdopodobieństwo: $\\frac5{25}=\\frac15$ (P).')

tw('25', 2, '**Wykaż, że dla każdej liczby całkowitej $k$, która przy dzieleniu przez $5$ daje resztę $3$, liczba $2k^2+2$ jest podzielna przez $10$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawne przekształcenia i pełne rozumowanie.'},
            {'pkt': 1, 'kryterium': 'Postać $2(5n+3)^2+2$ albo $2(5n-2)^2+2$, albo zapisanie, że liczba $k^2$ przy dzieleniu przez $5$ daje resztę $4$.'}],
   uwagi=['Sprawdzenie tezy tylko dla wybranych wartości $k$: $0$ pkt.'], odpowiedz='dowód',
   hint=['Zapisz $k$ w postaci $5n+3$, gdzie $n$ jest liczbą całkowitą.', 'Podstaw, podnieś do kwadratu i wyłącz $10$ przed nawias.'],
   rozwiazanie='$k=5n+3$, $n\\in\\mathbb{Z}$. $2(5n+3)^2+2=50n^2+60n+20=10(5n^2+6n+2)$. Liczba $5n^2+6n+2$ jest całkowita, więc $2k^2+2$ dzieli się przez $10$.')

tw('26', 2, '**Rozwiąż równanie**\n$$2(x^2-7)(9x^2-12x+4)=0.$$\n**Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i rozwiązania: $x=-\\sqrt7$, $x=\\sqrt7$, $x=\\frac23$.'},
            {'pkt': 1, 'kryterium': 'Zapisanie dwóch równań $x^2-7=0$ oraz $9x^2-12x+4=0$ albo postaci $2(x-\\sqrt7)(x+\\sqrt7)(3x-2)^2=0$, albo rozwiązanie jednego z tych równań.'}],
   uwagi=['Trzy poprawne rozwiązania zapisane w postaci przedziału lub sumy przedziałów, jak dla nierówności: $1$ pkt.'],
   odpowiedz='$x=-\\sqrt7$, $x=\\sqrt7$, $x=\\frac23$',
   hint=['Iloczyn jest równy zeru, gdy co najmniej jeden z czynników jest równy zeru.', '$9x^2-12x+4=(3x-2)^2$.'],
   rozwiazanie='$x^2-7=0$ lub $9x^2-12x+4=0$. Z pierwszego: $x=-\\sqrt7$ lub $x=\\sqrt7$. Drugie to $(3x-2)^2=0$, więc $x=\\frac23$.')

INF1 = [f'({m}1,{i})' for m in '-−' for i in ('+∞', '∞', '+oo', 'oo', '+inf', 'inf')]
tw('27', 2, UZP + '\n\n1. Zbiorem wszystkich rozwiązań nierówności $\\dfrac{2-x}{3}\\lt\\dfrac{x+3}{2}$ jest przedział … .\n\n2. Zbiorem wszystkich rozwiązań nierówności $x^2\\le16$ jest przedział … .',
   luki=[luka('1. Przedział (nieskończoność możesz wpisać jako oo):', '(-1,+∞)', *INF1), luka('2. Przedział:', '[-4,4]', '[-4,4]', '<-4,4>')],
   bledy_luk={'1': {'(-∞,-1)': 'Przy dzieleniu nierówności przez liczbę ujemną zmienia się jej zwrot.', '[-1,+∞)': 'Nierówność jest ostra, więc liczba $-1$ do niej nie należy.', '[-1,∞)': 'Nierówność jest ostra, więc liczba $-1$ do niej nie należy.'},
              '2': {'(-4,4)': 'Nierówność jest nieostra: $(-4)^2=4^2=16$, więc końce należą do zbioru.', '(-∞,4]': 'Liczby mniejsze od $-4$ nie spełniają nierówności, na przykład $(-5)^2=25$.'}},
   uwagi=['Przedział z zamienionymi końcami, np. $[4,-4]$, CKE uznaje tylko przy dostosowaniu kryteriów do specyficznych trudności w uczeniu się matematyki.'],
   hint=['Pomnóż obie strony pierwszej nierówności przez $6$.', 'Druga nierówność mówi, że $|x|\\le4$.'],
   rozwiazanie='1. $2(2-x)\\lt3(x+3)$, $4-2x\\lt3x+9$, $-5x\\lt5$, $x\\gt-1$: przedział $(-1,+\\infty)$. 2. $(x-4)(x+4)\\le0$: przedział $[-4,4]$.')

tw('28', 3, 'Funkcje $f$ oraz $h$ są określone następująco:\n$$f(x)=\\begin{cases}\\frac53x+\\frac53&\\text{dla }x\\in[-4,2]\\\\[4pt] -\\frac52x+10&\\text{dla }x\\in(2,4)\\end{cases}$$\n$$h(x)=f(x+2)\\quad\\text{dla }x\\in[-6,2)$$\nWykres funkcji $f$ przedstawiono w kartezjańskim układzie współrzędnych $(x,y)$ na rysunku.\n\n' + UZ + '\n\n1. Najmniejsza wartość funkcji $f$ jest równa … .\n\n2. Funkcja $f$ przyjmuje wartość $(-4)$ dla argumentu … .\n\n3. Miejscem zerowym funkcji $h$ jest liczba … .', rysunek=fig28(),
   luki=[luka('1. Najmniejsza wartość funkcji $f$:', '-5'), luka('2. Argument, dla którego $f(x)=-4$:', '-17/5', '-17/5', '-3,4', '-3 2/5', '-3i2/5', '(-17/5)', '(-3,4)'), luka('3. Miejsce zerowe funkcji $h$:', '-3')],
   bledy_luk={'1': {'5': 'To największa wartość funkcji. Najmniejszą odczytasz w najniższym punkcie wykresu.', '-4': 'To argument. Wartość odczytujemy z osi $Oy$.'}, '2': {'-3,5': 'Odczyt z rysunku jest tu za mało dokładny. Rozwiąż równanie $\\frac53x+\\frac53=-4$.', '-5': 'To wartość $f(-4)$. Szukamy argumentu, dla którego wartość jest równa $-4$.'},
              '3': {'1': 'Wykres $y=f(x+2)$ powstaje przez przesunięcie wykresu $f$ o $2$ jednostki w lewo.', '-1': 'To miejsce zerowe funkcji $f$. Wykres funkcji $h$ jest przesunięty o $2$ jednostki w lewo.', '2': 'Punkt $(4,0)$ nie należy do wykresu $f$, więc $2$ nie należy do dziedziny funkcji $h$.'}},
   hint=['Najmniejsza wartość to druga współrzędna najniższego punktu wykresu. Argument, dla którego $f(x)=-4$, oblicz z pierwszego wzoru.', 'Wykres funkcji $h$ to wykres funkcji $f$ przesunięty o $2$ jednostki w lewo.'],
   rozwiazanie='1. $f(-4)=-5$. 2. $\\frac53x+\\frac53=-4$, więc $5x=-17$ i $x=-\\frac{17}5$. 3. $f(x)=0$ tylko dla $x=-1$ (liczba $4$ nie należy do dziedziny), więc $h(x)=0$ dla $x+2=-1$, czyli $x=-3$.')

tw('29', 2, 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=-3x^2+bx+c$, gdzie $b$ oraz $c$ są pewnymi liczbami rzeczywistymi. Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości dodatnie, jest przedział $(-4,2)$.\n\n**Oblicz współczynniki $b$ oraz $c$. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wyniki: $b=-6$ oraz $c=24$.'},
            {'pkt': 1, 'kryterium': 'Postać iloczynowa $f(x)=-3(x+4)(x-2)$ albo układ dwóch niezależnych równań z niewiadomymi $b$ i $c$, albo obliczenie jednego ze współczynników.'}],
   odpowiedz='$b=-6$, $c=24$',
   hint=['Końce przedziału $(-4,2)$ są miejscami zerowymi funkcji $f$.', 'Zapisz wzór w postaci iloczynowej $f(x)=-3(x+4)(x-2)$ i wymnóż nawiasy.'],
   rozwiazanie='Miejsca zerowe to $-4$ i $2$, więc $f(x)=-3(x+4)(x-2)=-3(x^2+2x-8)=-3x^2-6x+24$. Stąd $b=-6$, $c=24$.')

tw('30', 2, 'Pewien ciąg arytmetyczny ma dokładnie $60$ wyrazów, a suma wszystkich jego wyrazów jest równa $6300$. Ostatni wyraz tego ciągu jest $13$ razy większy od pierwszego wyrazu tego ciągu.\n\n**Oblicz pierwszy wyraz tego ciągu. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $a_1=15$.'},
            {'pkt': 1, 'kryterium': 'Równanie z niewiadomą $a_1$, np. $\\frac{a_1+13a_1}{2}\\cdot60=6300$, albo układ równań pozwalający obliczyć $a_1$.'}],
   uwagi=['Pomylenie ciągu arytmetycznego z geometrycznym, uznanie $6300$ za sześćdziesiąty wyraz albo zapis $a_{60}=a_1+13$: $0$ pkt.', 'Sam wynik $a_1=15$ bez obliczeń: $0$ pkt.'],
   odpowiedz='$a_1=15$',
   hint=['Zapisz ostatni wyraz za pomocą pierwszego: $a_{60}=13a_1$.', 'Skorzystaj ze wzoru $S_n=\\frac{a_1+a_n}{2}\\cdot n$ dla $n=60$.'],
   rozwiazanie='$a_{60}=13a_1$, więc $\\frac{a_1+13a_1}{2}\\cdot60=6300$, $420a_1=6300$ i $a_1=15$.')

tw('31', 4, 'Wierzchołki trapezu $ABCD$ o polu równym $72$ leżą na dodatnich półosiach kartezjańskiego układu współrzędnych $(x,y)$ (zobacz rysunek). Końce krótszej podstawy $CD$ trapezu leżą na prostej o równaniu $y=-\\frac12x+3$.\n\n**Oblicz współrzędne wierzchołków trapezu $ABCD$ oraz wysokość tego trapezu. Zapisz obliczenia.**', rysunek=fig31(),
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wyniki: $A=(18,0)$, $B=(0,9)$, $C=(0,3)$, $D=(6,0)$ oraz $h=\\frac{12\\sqrt5}5$.'},
            {'pkt': 3, 'kryterium': 'Współrzędne wszystkich wierzchołków albo wysokość trapezu, albo równanie z jedną niewiadomą, z którego bezpośrednio wynikają współrzędne punktów $A$ i $B$ oraz wysokość.'},
            {'pkt': 2, 'kryterium': 'Skala podobieństwa trójkątów $OAB$ i $ODC$: $k=3$, albo $A=(2b,0)$, $B=(0,b)$ i pole trójkąta $OAB$ równe $81$, albo $A=(2b,0)$, $B=(0,b)$ i wysokość trapezu zapisana za pomocą $b$.'},
            {'pkt': 1, 'kryterium': 'Współrzędne $C=(0,3)$ i $D=(6,0)$ albo podobieństwo trójkątów $OAB$ i $ODC$, albo zapis $A=(2b,0)$ i $B=(0,b)$.'}],
   uwagi=['Jeden błąd (np. zły związek współczynników prostych równoległych albo błędny wzór na odległość) i rozwiązanie doprowadzone konsekwentnie do końca: $2$ pkt.'],
   odpowiedz='$A=(18,0)$, $B=(0,9)$, $C=(0,3)$, $D=(6,0)$, $h=\\frac{12\\sqrt5}5$',
   hint=['Punkty $C$ i $D$ to przecięcia danej prostej z osiami. Prosta $AB$ jest do niej równoległa, więc $A=(2b,0)$ i $B=(0,b)$.', 'Pole trapezu to różnica pól trójkątów $OAB$ i $ODC$. Z tego obliczysz $b$, a potem wysokość ze wzoru na pole trapezu.'],
   rozwiazanie='$C=(0,3)$, $D=(6,0)$. $AB\\parallel CD$, więc $A=(2b,0)$, $B=(0,b)$. $\\frac12\\cdot2b\\cdot b-\\frac12\\cdot6\\cdot3=72$, $b^2=81$, $b=9$: $A=(18,0)$, $B=(0,9)$. $|CD|=3\\sqrt5$, $|AB|=9\\sqrt5$, więc $\\frac{12\\sqrt5}2\\cdot h=72$ i $h=\\frac{12}{\\sqrt5}=\\frac{12\\sqrt5}5$.')

tw('32', 3, 'Wysokość ostrosłupa prawidłowego czworokątnego jest równa $15$. Ściana boczna tego ostrosłupa jest nachylona do płaszczyzny podstawy pod takim kątem $\\alpha$, że $\\cos\\alpha=\\dfrac{\\sqrt{11}}6$.\n\n**Oblicz objętość tego ostrosłupa. Zapisz obliczenia.**',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $V=1980$.'},
            {'pkt': 2, 'kryterium': 'Obliczenie połowy krawędzi podstawy ($3\\sqrt{11}$), krawędzi podstawy ($6\\sqrt{11}$) albo jej kwadratu ($396$).'},
            {'pkt': 1, 'kryterium': 'Równanie z jedną niewiadomą, np. $(\\sqrt{11}x)^2+15^2=(6x)^2$, albo równoważny układ dwóch równań, albo $\\operatorname{tg}\\alpha=\\frac5{\\sqrt{11}}$.'}],
   odpowiedz='$V=1980$',
   hint=['Kąt $\\alpha$ leży w trójkącie prostokątnym, którego bokami są wysokość ostrosłupa, połowa krawędzi podstawy i wysokość ściany bocznej.', 'Oznacz połowę krawędzi podstawy przez $\\sqrt{11}x$, a wysokość ściany bocznej przez $6x$.'],
   rozwiazanie='Połowa krawędzi podstawy to $\\sqrt{11}x$, wysokość ściany bocznej $6x$. $11x^2+225=36x^2$, więc $x=3$. Krawędź podstawy $a=2\\cdot3\\sqrt{11}=6\\sqrt{11}$, $a^2=396$. $V=\\frac13\\cdot396\\cdot15=1980$.')

tw('33', 2, 'Sześciowyrazowy ciąg $(-20,\\ 1,\\ x,\\ 2x+2,\\ 3x,\\ 65)$ jest rosnący. Mediana wyrazów tego ciągu jest równa $7$.\n\n**Oblicz liczbę $x$ oraz średnią arytmetyczną wszystkich wyrazów tego ciągu. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wyniki: $x=4$, średnia $12$.'},
            {'pkt': 1, 'kryterium': 'Obliczenie $x=4$ albo zapisanie średniej w postaci $x+8$.'}],
   odpowiedz='$x=4$, średnia $12$',
   hint=['Ciąg jest rosnący, więc wyrazy są już uporządkowane. Mediana to średnia trzeciego i czwartego.', 'Rozwiąż równanie $\\frac{x+(2x+2)}2=7$.'],
   rozwiazanie='$\\frac{x+2x+2}2=7$, więc $3x=12$ i $x=4$. Ciąg $(-20,1,4,10,12,65)$ jest rosnący. Średnia: $\\frac{-20+1+4+10+12+65}6=\\frac{72}6=12$.')

tw('34', 3, 'Dany jest kwadrat $ABCD$ o boku długości $10$. Rozważamy wszystkie trójkąty $KLM$ spełniające jednocześnie następujące warunki:\n\n- punkty $K$, $L$ oraz $M$ leżą na bokach – odpowiednio – $AD$, $BC$ oraz $CD$ kwadratu $ABCD$,\n- $|DM|=2\\cdot|AK|$ oraz $|CL|=4\\cdot|AK|$ (zobacz rysunek).\n\nOznaczmy długość odcinka $AK$ przez $x$, gdzie $x\\in\\left(0,\\frac52\\right)$. Niech $P(x)$ oznacza pole trójkąta $KLM$ w zależności od $x$.\n\n**Wyznacz wzór funkcji $P$ zmiennej $x$, gdzie $x\\in\\left(0,\\frac52\\right)$. Oblicz długość $x$ odcinka $AK$, dla której pole trójkąta $KLM$ jest najmniejsze. Zapisz obliczenia.**', rysunek=fig34(),
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wyniki: $P(x)=5x^2-15x+50$ oraz $x=\\frac32$.'},
            {'pkt': 2, 'kryterium': 'Wyznaczenie wzoru na pole trójkąta $KLM$ w zależności od $x$ albo suma pól pozostałych figur $-5x^2+15x+50$ wraz z argumentem $x=\\frac32$, dla którego jest ona największa.'},
            {'pkt': 1, 'kryterium': 'Pola co najmniej dwóch spośród figur $KMD$, $LCM$, $ABLK$ w zależności od $x$ albo współrzędne punktów $K$, $L$, $M$.'}],
   uwagi=['Sam zapis $x=\\frac32$ albo obliczenie pola tylko dla wybranych wartości $x$: $0$ pkt.', 'Rozwiązanie z pochodną bez uzasadnienia, że w jej miejscu zerowym pole jest najmniejsze: co najwyżej $2$ pkt.'],
   odpowiedz='$P(x)=5x^2-15x+50$, $x=\\frac32$',
   hint=['Od pola kwadratu odejmij pola trójkątów $KDM$ i $MCL$ oraz trapezu $ABLK$.', '$|DK|=10-x$, $|DM|=2x$, $|CM|=10-2x$, $|CL|=4x$, $|BL|=10-4x$.'],
   rozwiazanie='$P_{KDM}=\\frac12\\cdot2x(10-x)=10x-x^2$, $P_{MCL}=\\frac12\\cdot4x(10-2x)=20x-4x^2$, $P_{ABLK}=\\frac{x+10-4x}2\\cdot10=50-15x$. $P(x)=100-(50+15x-5x^2)=5x^2-15x+50$. Ramiona paraboli są skierowane w górę, a jej wierzchołek ma pierwszą współrzędną $\\frac{15}{10}=\\frac32\\in\\left(0,\\frac52\\right)$, więc pole jest najmniejsze dla $x=\\frac32$.')


# ---------- sprawdzenie wyników ----------
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(z['pkt'] == A.orig[n]['pkt'] for n, z in B.items())
near = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
assert Fr(1, 36) + Fr(1, 64) == Fr(5, 24) ** 2 and abs(4 - abs(2 - 11)) == 5 and 6 ** 8 * 10 ** 8 * 5 ** 7 == 5 ** 15 * 12 ** 8 and near(math.log(45, 3), math.log(5, 3) + 2)
for x in (Fr(6), Fr(-7, 3), Fr(2, 9)):
    assert 16 * x ** 2 - (x - 2) ** 2 == (3 * x + 2) * (5 * x - 2) and (x * x - 10 * x + 25) / (x * x + 2 * x) / ((3 * x - 15) / x) == (x - 5) / (3 * x + 6)
T8 = [9, 6, 2, -1, -4, 0, 3]; assert T8.count(0) == 1 and T8 != sorted(T8, reverse=True)
assert [k for k in range(-20, 20) if k == 3 * (2 * k + 1) - 13] == [2] and 2 * 14 + 1 == 3 * 14 - 13 and Fr(12, 5) == 6 * Fr(12, 5) - 12 and Fr(-10, 7) == -6 * Fr(-10, 7) - 10
assert min(3 * (x / 10 + 5) ** 2 - 2 for x in range(-200, 200)) == -2 and [20 + 60 * 2 ** (-.05 * t) for t in (40, 20, 0)] == [35, 50, 80]
assert 15 ** 2 == 3 * 15 * 5
a13 = [3, 2]; [a13.append(n * a13[n - 1] + a13[n]) for n in (1, 2)]; assert a13 == [3, 2, 5, 9] and 4 * 2 + (3 * 3 + 2) == 19
al = math.atan(2); assert near(6, 3 * math.sin(al) / math.cos(al)) and 36 + 72 == 108 and near(.5 * 100 * math.sin(math.radians(150)), 25)
assert 4 ** 2 * 12 == 192 and 4 * 16 == 64 and 16 + 180 == 196 and near(2 * math.sqrt(20), 4 * math.sqrt(5)) and Fr(-9 - 5, 7) == -2 and Fr(360, 3) == 120
assert near(2 * math.pi * (1 / 2 ** .5) * (2 / 2 ** .5), 2 * math.pi)
assert sum(n % 2 == 1 and str(n)[0] == str(n)[1] for n in range(100, 1000)) == 45 and Fr(sum(r[0] % 3 == 0 for r in product(range(1, 7), repeat=3)), 216) == Fr(1, 3)
assert sum(OCENY) == 25 and Fr(OCENY[4], 25) == Fr(1, 5) and OCENY.index(max(OCENY)) + 1 == 3
assert all((2 * k * k + 2) % 10 == 0 and k % 5 == 3 for k in range(-97, 100, 5))
assert all(near(2 * (x * x - 7) * (9 * x * x - 12 * x + 4), 0) for x in (7 ** .5, -7 ** .5, 2 / 3))
assert all((Fr(2 - x) / 3 < Fr(x + 3) / 2) == (x > -1) for x in [Fr(i, 4) for i in range(-20, 20)]) and all((x * x <= 16) == (-4 <= x <= 4) for x in range(-9, 9))
f28 = lambda x: Fr(5, 3) * x + Fr(5, 3) if x <= 2 else -Fr(5, 2) * x + 10
assert f28(-4) == -5 and f28(2) == 5 == -Fr(5, 2) * 2 + 10 and f28(4) == 0 and f28(Fr(-17, 5)) == -4 and f28(-3 + 2) == 0
assert all(-3 * x * x - 6 * x + 24 == -3 * (x + 4) * (x - 2) for x in range(5)) and Fr(15 + 13 * 15, 2) * 60 == 6300
assert 18 * 9 / 2 - 6 * 3 / 2 == 72 and near((3 + 9) * math.sqrt(5) / 2 * 12 * math.sqrt(5) / 5, 72) and near(math.dist((18, 0), (0, 9)), 9 * math.sqrt(5)) and near(math.dist((6, 0), (0, 3)), 3 * math.sqrt(5))
assert near(3 * math.sqrt(11) / math.hypot(3 * math.sqrt(11), 15), math.sqrt(11) / 6) and near((6 * math.sqrt(11)) ** 2 * 15 / 3, 1980)
D33 = [-20, 1, 4, 10, 12, 65]; assert D33 == sorted(D33) and median(D33) == 7 and Fr(sum(D33), 6) == 12
sh = lambda a, b, c: abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) / Fr(2)
P34 = lambda x: 5 * x * x - 15 * x + 50; assert all(sh((0, x), (10, 10 - 4 * x), (2 * x, 10)) == P34(x) for x in (Fr(1, 2), Fr(3, 2), Fr(7, 3)))
assert min(P34(Fr(i, 100)) for i in range(1, 250)) == P34(Fr(3, 2)) == Fr(155, 4) and P34(0) == 50 and P34(Fr(5, 2)) == Fr(175, 4)

A.zapisz()
