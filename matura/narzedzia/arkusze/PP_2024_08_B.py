#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza PP z sierpnia 2024 → dopisywane do matura/data/arkusze/PP-2024-08.json
(sufiks -B, pole blizniak_od). Ta sama struktura i wymagania co oryginał, inne liczby lub kontekst.
Każdy wynik sprawdzony rachunkiem (asercje na końcu pliku). Uruchamiać po PP_2024_08.py."""
import math
from fractions import Fraction as Fr
from itertools import product
from statistics import median
from wspolne import Blizniaki, luka, WYB, PF
from rysunki import Svg, Graph, SHADE

A = Blizniaki('PP-2024-08', 'matura poprawkowa PP, sierpień 2024', 'matury poprawkowej PP, sierpień 2024')
tw = A.tw
ND = '**Uzupełnij zdanie. Wybierz dwie właściwe odpowiedzi spośród oznaczonych literami A–F.**'


# ---------- rysunki ----------
def fig8():
    g = Graph(-5, 5, -5, 5, u=24); g.seg((-4.3, -5.3), (5.3, 4.3)); g.seg((-1.15, 5.3), (4.15, -5.3))
    return g.svg()


def fig12():
    g = Graph(-5, 3, -6, 3, u=24); g.fn(lambda x: -.5 * (x + 1) ** 2 + 2, -5, 3); g.pt((-3, 0)); g.pt((1, 0)); g.pt((-1, 2)); g.text(g.P(1.9, 1.4), 'y = f(x)')
    return g.svg()


def fig19():
    s = Svg(210, 205); S, r = (105, 102), 80
    P = lambda a: (S[0] + r * math.cos(math.radians(a)), S[1] - r * math.sin(math.radians(a)))
    M, K, L = P(70), P(210), P(155)
    s.circle(S, r); s.angle(S, M, K, r=24, label='140°', lr=41); s.poly([M, S, K], close=False); s.poly([M, L, K], close=False); s.dot(S, r=2.2)
    for p, n, dx, dy in ((M, 'M', 6, -7), (K, 'K', -10, 12), (L, 'L', -11, 1), (S, 'S', 10, 14)): s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


def fig20():
    s = Svg(180, 236); k = 12.4; P = lambda x, y: (38 + x * k, 216 - y * k)
    A_, B, C, D, E = P(0, 0), P(9, 0), P(3, 16), P(0, 16), P(0, 12)
    for v, a, b, r in ((E, A_, B, 17), (E, A_, B, 21), (E, C, D, 17), (E, C, D, 21)): s.angle(v, a, b, r=r, fill='none')
    s.poly([A_, B, C, D]); s.poly([B, E, C], close=False)
    for c, sy in ((A_, -1), (D, 1)): s.poly([(c[0] + 9, c[1]), (c[0] + 9, c[1] + sy * 9), (c[0], c[1] + sy * 9)], close=False, w=1)
    for p, n, dx, dy in ((A_, 'A', -11, 5), (B, 'B', 11, 5), (C, 'C', 11, 3), (D, 'D', -11, 3), (E, 'E', -11, 5)): s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


def fig26():
    s = Svg(215, 220); w, h, dx, dy = 104, 120, 44, 34
    A_ = (28, 195); B = (A_[0] + w, 195); C = (B[0] + dx, 195 - dy); D = (A_[0] + dx, 195 - dy)
    E, F, G, H = ((p[0], p[1] - h) for p in (A_, B, C, D))
    s.poly([A_, B, F, E]); s.poly([B, C, G, F]); s.poly([E, F, G, H])
    s.line(A_, D, dash=True); s.line(D, C, dash=True); s.line(D, H, dash=True)
    s.angle(H, A_, B, r=52, fill=SHADE); s.line(A_, H); s.line(B, H); s.text((H[0] + 11, H[1] + 66), '30°', italic=False, size=11)
    for p, n, x, y in ((A_, 'A', -11, 8), (B, 'B', 5, 16), (C, 'C', 11, 5), (D, 'D', 10, -5), (E, 'E', -11, 4), (F, 'F', 10, 13), (G, 'G', 10, -2), (H, 'H', -4, -7)): s.text((p[0] + x, p[1] + y), n)
    s.text(((A_[0] + B[0]) / 2, 211), '5', italic=False); s.text((B[0] + dx / 2 + 8, 195 - dy / 2 + 9), '5', italic=False)
    return s.svg()


# ---------- zadania ----------
tw('1', 1, WYB + '\n\nLiczba wszystkich całkowitych rozwiązań nierówności $|x-2|\\lt4$ jest równa',
   opcje={'A': '$9$', 'B': '$7$', 'C': '$6$', 'D': '$4$'}, poprawna='B',
   bledy={'A': 'Końce przedziału $(-2,6)$ nie należą do rozwiązań, bo nierówność jest ostra.', 'C': 'Tyle jest rozwiązań nieujemnych: od $0$ do $5$. Jest jeszcze jedno ujemne.', 'D': 'Liczba $4$ jest granicą odległości od $2$. Pytamy, ile liczb całkowitych leży w przedziale $(-2,6)$.'},
   hint=['$|x-2|\\lt4$ oznacza, że $-4\\lt x-2\\lt4$.', 'Wypisz liczby całkowite z przedziału $(-2,6)$.'],
   rozwiazanie='$-4\\lt x-2\\lt4$, więc $-2\\lt x\\lt6$. Liczby całkowite: $-1,0,1,2,3,4,5$, czyli $7$.')

tw('2', 1, WYB + '\n\nLiczba $\\left(\\dfrac{16}{25}\\right)^{-0{,}5}$ jest równa',
   opcje={'A': '$1{,}25$', 'B': '$0{,}8$', 'C': '$0{,}32$', 'D': '$-0{,}32$'}, poprawna='A',
   bledy={'B': 'To $\\left(\\frac{16}{25}\\right)^{0{,}5}$. Minus w wykładniku oznacza jeszcze odwrotność.', 'C': 'Potęgowanie nie jest mnożeniem przez $0{,}5$. Wykładnik $0{,}5$ oznacza pierwiastek kwadratowy.', 'D': 'Potęgowanie nie jest mnożeniem przez wykładnik, a potęga liczby dodatniej jest zawsze dodatnia.'},
   hint=['Minus w wykładniku oznacza odwrotność podstawy.', '$\\left(\\frac{25}{16}\\right)^{0{,}5}=\\sqrt{\\frac{25}{16}}$.'],
   rozwiazanie='$\\left(\\frac{16}{25}\\right)^{-0{,}5}=\\left(\\frac{25}{16}\\right)^{0{,}5}=\\sqrt{\\frac{25}{16}}=\\frac54=1{,}25$.')

tw('3', 2, '**Wykaż, że dla każdej liczby naturalnej $n\\ge1$ liczba $(2n+3)^2+7$ jest podzielna przez $4$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Postać $4(n^2+3n+4)$ albo $4n^2+12n+16$ z zapisem, że wszystkie składniki są podzielne przez $4$, albo $(2n+2)(2n+4)+8$ z zapisem, że iloczyn dwóch liczb parzystych jest podzielny przez $4$.'},
            {'pkt': 1, 'kryterium': 'Postać $4n^2+12n+9+7$ albo $(2n+2)(2n+4)+8$.'}],
   uwagi=['Sprawdzenie tezy tylko dla wybranych wartości $n$: $0$ pkt.', 'Rozpatrywanie przypadków według reszt: $2$ pkt za pełne rozumowanie we wszystkich przypadkach, $1$ pkt, gdy obejmuje co najmniej połowę z nich.'], odpowiedz='dowód',
   hint=['Podnieś do kwadratu wyrażenie w nawiasie i dodaj $7$.', 'Wyłącz $4$ przed nawias i sprawdź, czy w nawiasie została liczba całkowita.'],
   rozwiazanie='$(2n+3)^2+7=4n^2+12n+9+7=4n^2+12n+16=4(n^2+3n+4)$. Liczba $n^2+3n+4$ jest naturalna, więc dana liczba jest podzielna przez $4$.')

tw('4', 2, ND + '\n\nPrawdziwe są równości: … oraz … .\n\nA. $\\log_39+\\log_316=\\log_3144$\n\nB. $\\log_39+\\log_316=\\log_325$\n\nC. $\\log_39+\\log_316=2\\cdot\\log_912$\n\nD. $\\log_39+\\log_316=2\\cdot\\log_35$\n\nE. $\\log_39+\\log_316=\\log_9144$\n\nF. $\\log_39+\\log_316=2+4\\cdot\\log_32$',
   luki=[luka('Pierwsza litera:', 'A', 'A', 'a', 'F', 'f'), luka('Druga litera:', 'F', 'F', 'f', 'A', 'a')],
   schemat=[{'pkt': 2, 'kryterium': 'Dwie odpowiedzi, obie poprawne: A i F.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
   uwagi=['Kolejność liter nie ma znaczenia; wpisz dwie różne litery.'],
   bledy_luk={str(i): {'B': 'Suma logarytmów jest logarytmem iloczynu, a nie sumy: $9\\cdot16=144$.', 'C': '$2\\log_912=\\log_9144$, a to połowa liczby $\\log_3144$.', 'D': '$2\\log_35=\\log_325$, a suma logarytmów jest równa $\\log_3(9\\cdot16)$.', 'E': 'Podstawa logarytmu nie zmienia się przy dodawaniu. $\\log_9144$ jest dwa razy mniejszy od $\\log_3144$.'} for i in (1, 2)},
   hint=['Suma logarytmów o tej samej podstawie jest logarytmem iloczynu.', 'Oblicz też oba składniki osobno: $\\log_39=2$, a $\\log_316=\\log_32^4$.'],
   rozwiazanie='$\\log_39+\\log_316=\\log_3(9\\cdot16)=\\log_3144$ (A). Osobno: $\\log_39=2$ i $\\log_316=4\\log_32$, więc suma to $2+4\\log_32$ (F).')

tw('5', 1, WYB + '\n\nZbiorem wszystkich rozwiązań nierówności\n$$\\frac{2(5-x)}7\\ge4$$\njest przedział',
   opcje={'A': '$(-\\infty,-9]$', 'B': '$(-\\infty,-9)$', 'C': '$[-9,+\\infty)$', 'D': '$(-9,+\\infty)$'}, poprawna='A',
   bledy={'B': 'Nierówność jest nieostra, więc liczba $-9$ też jest rozwiązaniem.', 'C': 'Przy dzieleniu przez liczbę ujemną zwrot nierówności się zmienia: z $-x\\ge9$ wynika $x\\le-9$.', 'D': 'Przy dzieleniu przez liczbę ujemną zwrot nierówności się zmienia. Ponadto nierówność jest nieostra.'},
   hint=['Pomnóż obie strony przez $7$ i podziel przez $2$.', 'Z $5-x\\ge14$ otrzymasz $-x\\ge9$. Uważaj na zwrot.'],
   rozwiazanie='$2(5-x)\\ge28$, $5-x\\ge14$, $-x\\ge9$, $x\\le-9$: przedział $(-\\infty,-9]$.')

tw('6', 1, WYB + '\n\nRównanie $\\dfrac{x(x-4)(3+x)}{3x-12}=0$ w zbiorze liczb rzeczywistych ma dokładnie',
   opcje={'A': 'jedno rozwiązanie: $(-3)$.', 'B': 'dwa rozwiązania: $(-3)$ oraz $0$.', 'C': 'dwa rozwiązania: $0$ oraz $4$.', 'D': 'trzy rozwiązania: $(-3)$, $0$ oraz $4$.'}, poprawna='B',
   bledy={'A': 'Czynnik $x$ też może być równy zeru. Dla $x=0$ mianownik jest równy $-12$, więc $0$ jest rozwiązaniem.', 'C': 'Dla $x=4$ zeruje się mianownik. Ponadto czynnik $3+x$ zeruje się dla $x=-3$.', 'D': 'Dla $x=4$ zeruje się mianownik, więc ta liczba nie należy do dziedziny równania.'},
   hint=['Ułamek jest równy zeru, gdy licznik jest równy zeru, a mianownik jest różny od zera.', 'Miejsca zerowe licznika: $0$, $4$, $-3$. Sprawdź, czy któreś z nich zeruje mianownik.'],
   rozwiazanie='Założenie: $3x-12\\ne0$, czyli $x\\ne4$. Licznik zeruje się dla $x=0$, $x=4$ i $x=-3$, ale $4$ nie spełnia założenia. Zostają dwa rozwiązania: $-3$ i $0$.')

tw('7', 3, '**Rozwiąż równanie**\n$$x^3-3x^2-5x+15=0.$$\n**Zapisz obliczenia.**',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $3$, $-\\sqrt5$, $\\sqrt5$.'},
            {'pkt': 2, 'kryterium': 'Rozkład $(x-3)(x^2-5)=0$ (albo dwa równania) i rozwiązanie jednego z równań, albo rozkład na czynniki liniowe, albo znalezienie pierwiastka i poprawne podzielenie wielomianu przez dwumian.'},
            {'pkt': 1, 'kryterium': 'Rozkład $(x-3)(x^2-5)$ albo równania $x-3=0$, $x^2-5=0$, albo postać $x^2(x-3)-5(x-3)=0$ z rozwiązaniem $x=3$, albo jedno rozwiązanie wraz ze sprawdzeniem.'}],
   uwagi=['Same trzy poprawne rozwiązania bez obliczeń: $1$ pkt.', 'Rozwiązania zapisane jak dla nierówności, w postaci przedziałów: $2$ pkt.', 'Podzielenie równania przez $x-3$ bez założenia i podanie tylko $\\pm\\sqrt5$: $1$ pkt; z założeniem: $2$ pkt.'],
   odpowiedz='$x=3$, $x=-\\sqrt5$, $x=\\sqrt5$',
   hint=['Pogrupuj wyrazy: dwa pierwsze i dwa ostatnie.', '$x^2(x-3)-5(x-3)=0$. Wyłącz wspólny czynnik $x-3$.'],
   rozwiazanie='$x^2(x-3)-5(x-3)=0$, $(x-3)(x^2-5)=0$. Stąd $x=3$ lub $x^2=5$, czyli $x=-\\sqrt5$ lub $x=\\sqrt5$.')

uk = lambda a, b: '$\\begin{cases}' + a + '\\\\ ' + b + '\\end{cases}$'
tw('8', 1, 'Na rysunku, w kartezjańskim układzie współrzędnych $(x,y)$, przedstawiono interpretację geometryczną jednego z poniższych układów równań A–D.\n\n' + WYB + '\n\nUkładem równań, którego interpretację geometryczną przedstawiono na rysunku, jest', rysunek=fig8(),
   opcje={'A': uk('y=x-1', 'y=2x+3'), 'B': uk('y=-x-1', 'y=2x+3'), 'C': uk('y=x+1', 'y=-2x+3'), 'D': uk('y=x-1', 'y=-2x+3')}, poprawna='D',
   bledy={'A': 'Prosta przechodząca przez $(0,3)$ opada, więc jej współczynnik kierunkowy jest ujemny.', 'B': 'Znaki współczynników kierunkowych są zamienione: prosta przez $(0,-1)$ wznosi się, a prosta przez $(0,3)$ opada.', 'C': 'Prosta wznosząca się przecina oś $Oy$ w punkcie $(0,-1)$, a nie $(0,1)$.'},
   hint=['Odczytaj, w jakich punktach proste przecinają oś $Oy$.', 'Sprawdź, która z prostych opada, a która się wznosi.'],
   rozwiazanie='Jedna prosta przechodzi przez $(0,-1)$ i $(1,0)$: $y=x-1$. Druga przechodzi przez $(0,3)$ i $(1,1)$: $y=-2x+3$.')

tw('9', 2, 'Funkcja $y=f(x)$ jest określona za pomocą tabeli.\n\n| $x$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |\n|---|---|---|---|---|---|---|---|\n| $y$ | $4$ | $-2$ | $1$ | $6$ | $2$ | $0$ | $-3$ |\n\n**Uzupełnij zdania.** Wpisz przy każdym z nich właściwą odpowiedź, wybraną spośród oznaczonych literami A–E.\n\nA.\u00a0$1$ · B.\u00a0$2$ · C.\u00a0$3$ · D.\u00a0$5$ · E.\u00a0$6$',
   luki=[luka('Największa wartość funkcji $f$ jest równa', 'E', 'E', 'e'), luka('Miejsce zerowe funkcji $f$ jest równe', 'D', 'D', 'd')],
   schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: E oraz D.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
   bledy_luk={'1': {'C': 'To argument, dla którego funkcja przyjmuje największą wartość. Pytamy o samą wartość.', 'D': 'Liczba $5$ jest argumentem. Wartości funkcji są w dolnym wierszu.', 'B': 'To $f(4)$. W dolnym wierszu są większe liczby.', 'A': 'To $f(2)$. W dolnym wierszu są większe liczby.'},
              '2': {'A': '$f(1)=-2$, więc $1$ nie jest miejscem zerowym.', 'B': '$f(2)=1$, więc $2$ nie jest miejscem zerowym.', 'C': '$f(3)=6$, więc $3$ nie jest miejscem zerowym.', 'E': '$f(6)=-3$, więc $6$ nie jest miejscem zerowym.'}},
   hint=['Wartości funkcji są w dolnym wierszu, argumenty w górnym.', 'Miejsce zerowe to liczba z górnego wiersza, pod którą stoi $0$.'],
   rozwiazanie='Największa liczba w dolnym wierszu to $6$ (E). Wartość $0$ stoi pod argumentem $5$, więc miejscem zerowym jest $5$ (D).')

tw('10', 1, 'Funkcja liniowa $f$ jest określona wzorem $f(x)=\\sqrt3x+2$. W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $y=f(x)$ jest prostą nachyloną do osi $Ox$ pod kątem ostrym $\\alpha$.\n\n**Uzupełnij zdanie. Wpisz odpowiednią liczbę.**\n\nCosinus kąta $\\alpha$ jest równy … .',
   luki=[luka('$\\cos\\alpha=$', '1/2', '1/2', '0,5')],
   bledy_luk={'1': {'√3/2': 'To sinus kąta $60^\\circ$. Tangens jest równy $\\sqrt3$ dla $\\alpha=60^\\circ$, a $\\cos60^\\circ=\\frac12$.', '√3': 'To tangens kąta $\\alpha$, czyli współczynnik kierunkowy prostej. Pytamy o cosinus.', '60': 'To miara kąta $\\alpha$ w stopniach. Oblicz jeszcze jej cosinus.'}},
   hint=['Współczynnik kierunkowy prostej jest tangensem kąta jej nachylenia do osi $Ox$.', 'Dla jakiego kąta ostrego $\\operatorname{tg}\\alpha=\\sqrt3$?'],
   rozwiazanie='$\\operatorname{tg}\\alpha=\\sqrt3$, więc $\\alpha=60^\\circ$ i $\\cos\\alpha=\\frac12$.')

W11 = 'Pusty kanister na benzynę o pojemności $20$ litrów ma masę $1{,}5$ kg. Jeden litr benzyny ma masę $0{,}75$ kg.\n\nNiech $x$ oznacza liczbę litrów benzyny w tym kanistrze, a $f(x)$ oznacza wyrażoną w kilogramach masę kanistra wraz z benzyną, gdzie $x\\in[0,20]$.'
tw('11.1', 1, PF, wstep=W11,
   stwierdzenia=['Funkcja $f$ jest rosnąca.', 'Funkcja $f$ ma miejsce zerowe.'], poprawna='PF',
   bledy_pf={'1': 'Im więcej benzyny w kanistrze, tym większa jest jego masa, więc funkcja jest rosnąca.', '2': 'Nawet pusty kanister ma masę $1{,}5$ kg, więc $f(x)\\ge1{,}5$ i funkcja nie przyjmuje wartości $0$.'},
   hint=['Co się dzieje z masą, gdy dolewamy benzyny?', 'Jaka jest najmniejsza możliwa masa kanistra?'],
   rozwiazanie='Masa rośnie wraz z ilością benzyny, więc $f$ jest rosnąca (P). Najmniejsza wartość to $f(0)=1{,}5\\gt0$, więc miejsc zerowych nie ma (F).')
tw('11.2', 1, WYB + '\n\nNajwiększa wartość funkcji $f$ jest równa', wstep=W11,
   opcje={'A': '$2{,}25$', 'B': '$15$', 'C': '$16{,}5$', 'D': '$21{,}5$'}, poprawna='C',
   bledy={'A': 'To masa kanistra z jednym litrem benzyny. W pełnym jest $20$ litrów.', 'B': 'To masa samej benzyny. Funkcja $f$ podaje masę kanistra razem z benzyną.', 'D': 'Dodano liczbę litrów zamiast ich masy. Jeden litr benzyny ma masę $0{,}75$ kg.'},
   hint=['Kanister jest najcięższy, gdy jest pełny.', 'Oblicz masę $20$ litrów benzyny i dodaj masę pustego kanistra.'],
   rozwiazanie='Funkcja jest rosnąca, więc największą wartość przyjmuje dla $x=20$: $f(20)=20\\cdot0{,}75+1{,}5=16{,}5$.')
tw('11.3', 1, WYB + '\n\nFunkcja $f$ jest określona wzorem', wstep=W11,
   opcje={'A': '$f(x)=0{,}75x+1{,}5$', 'B': '$f(x)=1{,}5x+0{,}75$', 'C': '$f(x)=0{,}75x+20$', 'D': '$f(x)=20x+0{,}75$'}, poprawna='A',
   bledy={'B': 'Liczby zostały zamienione miejscami. Od liczby litrów zależy masa benzyny, a masa kanistra jest stała.', 'C': 'Liczba $20$ to pojemność kanistra. Do masy benzyny dodajemy masę pustego kanistra, czyli $1{,}5$ kg.', 'D': 'Masa jednego litra to $0{,}75$ kg, a liczba $20$ jest pojemnością kanistra.'},
   hint=['Jaka jest masa $x$ litrów benzyny?', 'Wartość $f(0)$ powinna być masą pustego kanistra.'],
   rozwiazanie='$x$ litrów benzyny ma masę $0{,}75x$ kg, a pusty kanister $1{,}5$ kg, więc $f(x)=0{,}75x+1{,}5$.')

W12 = A.orig['12.1']['wstep']
tw('12.1', 1, WYB + '\n\nZbiorem wartości funkcji $f$ jest przedział', wstep=W12, rysunek=fig12(),
   opcje={'A': '$(-\\infty,-1]$', 'B': '$(-\\infty,2]$', 'C': '$[-3,1]$', 'D': '$[2,+\\infty)$'}, poprawna='B',
   bledy={'A': 'Liczba $-1$ to pierwsza współrzędna wierzchołka. Wartości odczytujemy na osi $Oy$.', 'C': 'Liczby $-3$ i $1$ to miejsca zerowe funkcji.', 'D': 'Ramiona paraboli są skierowane w dół, więc $2$ jest największą wartością.'},
   hint=['Znajdź najwyższy punkt paraboli.', 'Wartości funkcji odczytujemy na osi $Oy$.'],
   rozwiazanie='Najwyższym punktem paraboli jest wierzchołek $(-1,2)$, a ramiona są skierowane w dół. Zbiór wartości: $(-\\infty,2]$.')
tw('12.2', 1, WYB + '\n\nOsią symetrii wykresu funkcji $f$ jest prosta o równaniu', wstep=W12, rysunek=fig12(),
   opcje={'A': '$y=2$', 'B': '$x=2$', 'C': '$y=-1$', 'D': '$x=-1$'}, poprawna='D',
   bledy={'A': 'Prosta $y=2$ jest pozioma. Dotyka paraboli w wierzchołku, ale nie jest jej osią symetrii.', 'B': 'Liczba $2$ to druga współrzędna wierzchołka. Oś symetrii wyznacza pierwsza.', 'C': 'Prosta $y=-1$ jest pozioma, a oś symetrii paraboli jest pionowa.'},
   hint=['Oś symetrii paraboli przechodzi przez wierzchołek.', 'Jest to prosta pionowa, więc ma równanie postaci $x=p$.'],
   rozwiazanie='Oś symetrii jest prostą pionową przechodzącą przez wierzchołek $(-1,2)$: $x=-1$.')
tw('12.3', 1, WYB + '\n\nFunkcja $f$ jest określona wzorem', wstep=W12, rysunek=fig12(),
   opcje={'A': '$f(x)=-\\frac12(x+1)^2+2$', 'B': '$f(x)=-\\frac12(x-1)^2+2$', 'C': '$f(x)=-\\frac12(x+1)^2-2$', 'D': '$f(x)=-\\frac12(x-1)^2-2$'}, poprawna='A',
   bledy={'B': 'Wierzchołkiem tej paraboli jest punkt $(1,2)$. W postaci $(x-p)^2$ liczba $p$ występuje z przeciwnym znakiem.', 'C': 'Wierzchołkiem tej paraboli jest punkt $(-1,-2)$, a na rysunku $(-1,2)$.', 'D': 'Wierzchołkiem tej paraboli jest punkt $(1,-2)$, a na rysunku $(-1,2)$.'},
   hint=['Postać kanoniczna to $f(x)=a(x-p)^2+q$, gdzie $(p,q)$ jest wierzchołkiem.', 'Wierzchołek to $(-1,2)$, czyli $p=-1$ i $q=2$.'],
   rozwiazanie='Wierzchołek $(-1,2)$, więc $f(x)=a(x+1)^2+2$. Z $f(1)=0$ mamy $4a=-2$, $a=-\\frac12$. Wzór A.')

tw('13', 1, 'Ciąg $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Suma $n$ początkowych wyrazów tego ciągu wyraża się wzorem $S_n=2n^2+n$ dla każdej liczby naturalnej $n\\ge1$.\n\n' + WYB + '\n\nTrzeci wyraz ciągu $(a_n)$ jest równy',
   opcje={'A': '$7$', 'B': '$10$', 'C': '$11$', 'D': '$21$'}, poprawna='C',
   bledy={'A': 'To drugi wyraz: $S_2-S_1=10-3$.', 'B': 'To $S_2$, czyli suma dwóch początkowych wyrazów.', 'D': 'To $S_3$, czyli suma trzech początkowych wyrazów.'},
   hint=['Czym różnią się sumy $S_3$ i $S_2$?', '$a_3=S_3-S_2$.'],
   rozwiazanie='$S_3=18+3=21$, $S_2=8+2=10$, więc $a_3=S_3-S_2=11$.')

tw('14', 1, 'Dany jest ciąg geometryczny $(a_n)$ określony dla każdej liczby naturalnej $n\\ge1$, w którym $a_3=3$ oraz $a_6=24$.\n\n' + WYB + '\n\nIloraz ciągu $(a_n)$ jest równy',
   opcje={'A': '$8$', 'B': '$7$', 'C': '$2\\sqrt2$', 'D': '$2$'}, poprawna='D',
   bledy={'A': 'To $\\frac{a_6}{a_3}=q^3$. Trzeba jeszcze obliczyć pierwiastek trzeciego stopnia.', 'B': 'To $\\frac{24-3}3$, czyli różnica ciągu arytmetycznego.', 'C': 'To pierwiastek kwadratowy z $8$. Od trzeciego do szóstego wyrazu są trzy kroki, więc $q^3=8$.'},
   hint=['Ile razy trzeba pomnożyć $a_3$ przez iloraz, aby otrzymać $a_6$?', '$q^3=\\frac{24}3$.'],
   rozwiazanie='$a_6=a_3q^3$, więc $q^3=\\frac{24}3=8$ i $q=2$.')

tw('15', 1, 'Trzywyrazowy ciąg $(3m+2,\\ 6,\\ 1)$ jest arytmetyczny.\n\n**Dokończ zdanie. Wybierz odpowiedź A albo B oraz odpowiedź 1., 2. albo 3.**\n\nTen ciąg jest\n\n| | | |\n|---|---|---|\n| **A.** rosnący | oraz | **1.** $m=-2$ |\n| **B.** malejący | | **2.** $m=1$ |\n| | | **3.** $m=3$ |',
   luki=[luka('Litera (A albo B):', 'B', 'B', 'b'), luka('Numer (1, 2 albo 3):', '3', '3', '3.')],
   schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: B3.'}],
   bledy_luk={'1': {'A': 'Trzeci wyraz ($1$) jest mniejszy od drugiego ($6$), więc ciąg maleje.'},
              '2': {'1': 'Dla $m=-2$ pierwszy wyraz jest równy $-4$, a różnica między drugim i pierwszym wynosi $10$ zamiast $-5$.', '2': 'Dla $m=1$ pierwszy wyraz jest równy $5$, a różnica między drugim i pierwszym wynosi $1$ zamiast $-5$.'}},
   hint=['Różnica ciągu to $1-6=-5$.', 'Pierwszy wyraz jest równy $6+5=11$, więc $3m+2=11$.'],
   rozwiazanie='$r=1-6=-5\\lt0$, więc ciąg jest malejący. Pierwszy wyraz to $6-(-5)=11$: $3m+2=11$, $m=3$. Odpowiedź B3.')

tw('16', 1, 'Kąt $\\alpha$ jest ostry oraz $\\cos\\alpha=\\dfrac{12}{13}$.\n\n' + WYB + '\n\nTangens kąta $\\alpha$ jest równy',
   opcje={'A': '$\\dfrac{12}5$', 'B': '$\\dfrac5{13}$', 'C': '$\\dfrac5{12}$', 'D': '$\\dfrac1{12}$'}, poprawna='C',
   bledy={'A': 'To odwrotność tangensa. W liczniku powinna być przyprostokątna leżąca naprzeciw kąta $\\alpha$, czyli $5$.', 'B': 'To sinus kąta $\\alpha$. Tangens jest ilorazem sinusa i cosinusa.', 'D': 'Tak wychodzi, gdy przyjmie się $\\sin\\alpha=1-\\cos\\alpha$. W jedynce trygonometrycznej występują kwadraty.'},
   hint=['Oblicz sinus z jedynki trygonometrycznej albo narysuj trójkąt prostokątny o przyprostokątnej $12$ i przeciwprostokątnej $13$.', 'Druga przyprostokątna to $\\sqrt{13^2-12^2}=5$.'],
   rozwiazanie='$\\sin\\alpha=\\sqrt{1-\\frac{144}{169}}=\\sqrt{\\frac{25}{169}}=\\frac5{13}$, więc $\\operatorname{tg}\\alpha=\\frac5{13}:\\frac{12}{13}=\\frac5{12}$.')

tw('17', 1, 'W trójkącie prostokątnym $ABC$ sinus kąta $CAB$ jest równy $\\dfrac5{13}$, a przeciwprostokątna $AB$ jest o $16$ dłuższa od przyprostokątnej $BC$.\n\n' + WYB + '\n\nDługość przeciwprostokątnej $AB$ tego trójkąta jest równa',
   opcje={'A': '$10$', 'B': '$13$', 'C': '$24$', 'D': '$26$'}, poprawna='D',
   bledy={'A': 'To długość przyprostokątnej $BC$.', 'B': 'Liczby $5$ i $13$ podają tylko stosunek długości boków. Ich różnica to $8$, a powinna być równa $16$.', 'C': 'To długość przyprostokątnej $AC$.'},
   hint=['Bok $BC$ leży naprzeciw kąta $CAB$, więc $\\frac{|BC|}{|AB|}=\\frac5{13}$.', 'Oznacz $|BC|=5x$ i $|AB|=13x$. Ich różnica jest równa $16$.'],
   rozwiazanie='$\\frac{|BC|}{|AB|}=\\frac5{13}$, więc $|BC|=5x$, $|AB|=13x$. Z $13x-5x=16$ mamy $x=2$ i $|AB|=26$.')

tw('18', 1, 'Dany jest trójkąt $ABC$, w którym $|AB|=6$, $|AC|=5$ oraz $\\cos|\\sphericalangle BAC|=\\dfrac25$.\n\n' + WYB + '\n\nDługość boku $BC$ tego trójkąta jest równa',
   opcje={'A': '$7$', 'B': '$\\sqrt{37}$', 'C': '$\\sqrt{73}$', 'D': '$\\sqrt{85}$'}, poprawna='B',
   bledy={'A': 'We wzorze cosinusów iloczyn boków jest pomnożony przez $2$: odejmujemy $2\\cdot6\\cdot5\\cdot\\frac25=24$, a nie $12$.', 'C': 'Iloczyn odejmujemy, a nie dodajemy. Występuje w nim też czynnik $2$.', 'D': 'Składnik $2ab\\cos\\gamma$ odejmujemy: $61-24$, a nie $61+24$.'},
   hint=['Znasz dwa boki i kąt między nimi. Które twierdzenie pasuje?', '$|BC|^2=6^2+5^2-2\\cdot6\\cdot5\\cdot\\frac25$.'],
   rozwiazanie='Z twierdzenia cosinusów $|BC|^2=36+25-2\\cdot6\\cdot5\\cdot\\frac25=61-24=37$, więc $|BC|=\\sqrt{37}$.')

tw('19', 1, 'Punkty $K$, $L$ oraz $M$ leżą na okręgu o środku w punkcie $S$. Miara kąta $KSM$ jest równa $140^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta wpisanego $KLM$ jest równa', rysunek=fig19(),
   opcje={'A': '$120^\\circ$', 'B': '$110^\\circ$', 'C': '$90^\\circ$', 'D': '$70^\\circ$'}, poprawna='B',
   bledy={'A': 'Kąt środkowy oparty na dłuższym łuku ma $360^\\circ-140^\\circ=220^\\circ$. Połowa to $110^\\circ$.', 'C': 'Kąt wpisany jest prosty, gdy opiera się na średnicy, a $KM$ nie jest średnicą.', 'D': 'Tyle miałby kąt wpisany o wierzchołku na dłuższym łuku $KM$. Punkt $L$ leży na krótszym, więc kąt $KLM$ jest oparty na dłuższym łuku.'},
   hint=['Kąt $KLM$ jest oparty na tym łuku $KM$, na którym nie leży punkt $L$.', 'Kąt środkowy oparty na tym łuku ma $360^\\circ-140^\\circ$.'],
   rozwiazanie='Kąt $KLM$ jest oparty na dłuższym łuku $KM$. Kąt środkowy oparty na tym łuku ma $360^\\circ-140^\\circ=220^\\circ$, więc $|\\sphericalangle KLM|=110^\\circ$.')

tw('20', 2, 'Podstawy trapezu prostokątnego $ABCD$ mają długości: $|AB|=9$ oraz $|CD|=3$. Wysokość $AD$ tego trapezu ma długość $16$. Na odcinku $AD$ leży punkt $E$ taki, że $|\\sphericalangle BEA|=|\\sphericalangle CED|$ (zobacz rysunek).\n\n**Oblicz długość odcinka $BE$. Zapisz obliczenia.**', rysunek=fig20(),
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $|BE|=15$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $|DE|=4$ albo $|AE|=12$.'}],
   uwagi=['Sam wynik $|BE|=15$ albo wynik otrzymany błędną metodą: $0$ pkt.'],
   odpowiedz='$|BE|=15$',
   hint=['Trójkąty $ABE$ i $DCE$ mają po dwa równe kąty. Jaka jest skala ich podobieństwa?', '$\\frac{|AE|}{|DE|}=\\frac93=3$, a $|AE|+|DE|=16$.'],
   rozwiazanie='Trójkąty prostokątne $ABE$ i $DCE$ są podobne (kąty proste i równe kąty przy $E$), więc $\\frac{|AE|}{|DE|}=\\frac93=3$. Z $|AE|+|DE|=16$ mamy $|DE|=4$, $|AE|=12$. $|BE|=\\sqrt{9^2+12^2}=15$.')

tw('21', 4, 'W kartezjańskim układzie współrzędnych $(x,y)$ przekątne równoległoboku $ABCD$ przecinają się w punkcie $S=(8,10)$. Bok $AB$ tego równoległoboku zawiera się w prostej o równaniu $y=\\frac13x+2$, a bok $AD$ zawiera się w prostej o równaniu $y=3x-6$.\n\n**Oblicz współrzędne punktu $B$. Zapisz obliczenia.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $B=(9,5)$.'},
            {'pkt': 3, 'kryterium': 'Równanie prostej $BC$: $y=3x-22$, albo $D=(7,15)$, albo $A$ i środek boku $AB$: $(6,4)$, albo $C$ i środek boku $BC$: $(11,11)$, albo układ równań pozwalający obliczyć jedną ze współrzędnych punktu $B$.'},
            {'pkt': 2, 'kryterium': 'Obliczenie $C=(13,17)$ albo środka boku $AB$ lub $BC$, albo $A=(3,3)$ i równania prostej przechodzącej przez $S$ i środek boku $AB$, albo zależności między współrzędnymi $B$, $D$ i $S$ wraz z zapisem $B$ za pomocą jednej zmiennej.'},
            {'pkt': 1, 'kryterium': 'Obliczenie współrzędnych punktu $A=(3,3)$ albo inny pierwszy istotny krok, np. warunek na środek przekątnej $BD$.'}],
   odpowiedz='$B=(9,5)$',
   hint=['Punkt $A$ jest przecięciem podanych prostych, a $S$ jest środkiem przekątnej $AC$.', 'Prosta $BC$ jest równoległa do $AD$ i przechodzi przez $C$. Punkt $B$ to jej przecięcie z prostą $AB$.'],
   rozwiazanie='$\\frac13x+2=3x-6$, więc $x=3$ i $A=(3,3)$. $S$ jest środkiem $AC$: $C=(13,17)$. Prosta $BC$: $y=3x+b$, $17=39+b$, $b=-22$. $\\frac13x+2=3x-22$ daje $x=9$, $y=5$: $B=(9,5)$.')

tw('22', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ proste $k$ oraz $l$ są określone równaniami\n$$\\begin{aligned}k&:\\ y=(4m-3)x+1\\\\ l&:\\ y=(m+6)x-5\\end{aligned}$$\n' + WYB + '\n\nProste $k$ oraz $l$ są równoległe, gdy liczba $m$ jest równa',
   opcje={'A': '$(-3)$', 'B': '$1$', 'C': '$3$', 'D': '$9$'}, poprawna='C',
   bledy={'A': 'Błąd znaku przy przenoszeniu wyrazów: $4m-m=6+3$.', 'B': 'Dla $m=1$ współczynniki kierunkowe są równe $1$ i $7$. Przy przenoszeniu $-3$ na drugą stronę zmienia się znak.', 'D': 'To wspólny współczynnik kierunkowy obu prostych, a pytamy o liczbę $m$.'},
   hint=['Proste równoległe mają równe współczynniki kierunkowe.', '$4m-3=m+6$.'],
   rozwiazanie='$4m-3=m+6$, więc $3m=9$ i $m=3$. Obie proste mają wtedy współczynnik kierunkowy $9$, a różne wyrazy wolne.')

tw('23', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ odcinek o końcach $A=(-5,2)$ oraz $B=(3,8)$ jest średnicą okręgu $\\mathcal{O}$.\n\n' + WYB + '\n\nOkrąg $\\mathcal{O}$ jest określony równaniem',
   opcje={'A': '$(x-4)^2+(y-3)^2=25$', 'B': '$(x+1)^2+(y-5)^2=25$', 'C': '$(x-1)^2+(y-5)^2=25$', 'D': '$(x+1)^2+(y-5)^2=100$'}, poprawna='B',
   bledy={'A': 'Punkt $(4,3)$ to połowa różnicy współrzędnych. Środek odcinka otrzymujemy z połowy sumy.', 'C': 'To okrąg o środku $(1,5)$. Pierwsza współrzędna środka to $\\frac{-5+3}2=-1$, a w równaniu występuje $x+1$.', 'D': 'Średnica ma długość $10$, więc promień jest równy $5$, a po prawej stronie równania stoi jego kwadrat.'},
   hint=['Środek okręgu jest środkiem średnicy.', 'Współrzędne środka: $\\frac{-5+3}2$ oraz $\\frac{2+8}2$.'],
   rozwiazanie='Środek: $\\left(\\frac{-5+3}2,\\frac{2+8}2\\right)=(-1,5)$. $r^2=(3+1)^2+(8-5)^2=16+9=25$. Równanie: $(x+1)^2+(y-5)^2=25$.')

tw('24', 1, WYB + '\n\nLiczba wszystkich wierzchołków ostrosłupa prawidłowego jest równa $9$. Liczba wszystkich krawędzi tego ostrosłupa jest równa',
   opcje={'A': '$8$', 'B': '$9$', 'C': '$16$', 'D': '$18$'}, poprawna='C',
   bledy={'A': 'To liczba krawędzi samej podstawy. Są jeszcze krawędzie boczne.', 'B': 'Tyle jest wierzchołków, a także ścian tego ostrosłupa.', 'D': 'Spośród $9$ wierzchołków jeden nie należy do podstawy, więc podstawa ma ich $8$, a nie $9$.'},
   hint=['Jeden z wierzchołków leży poza podstawą. Ile wierzchołków ma podstawa?', 'Krawędzi podstawy jest tyle samo, ile krawędzi bocznych.'],
   rozwiazanie='Podstawa ma $9-1=8$ wierzchołków, więc jest ośmiokątem. Krawędzi podstawy jest $8$ i krawędzi bocznych też $8$, razem $16$.')

tw('25', 1, 'Długości trzech wychodzących z jednego wierzchołka krawędzi prostopadłościanu są trzema kolejnymi liczbami naturalnymi nieparzystymi. Najkrótsza krawędź tego prostopadłościanu ma długość $5$.\n\n' + WYB + '\n\nPole powierzchni całkowitej tego prostopadłościanu jest równe',
   opcje={'A': '$315$', 'B': '$286$', 'C': '$214$', 'D': '$143$'}, poprawna='B',
   bledy={'A': 'To objętość prostopadłościanu: $5\\cdot7\\cdot9$.', 'C': 'To pole powierzchni prostopadłościanu o krawędziach $5,6,7$, czyli o kolejnych liczbach naturalnych.', 'D': 'To suma pól trzech różnych ścian. Każda z nich występuje dwa razy.'},
   hint=['Kolejne liczby nieparzyste różnią się o $2$.', 'Krawędzie mają długości $5,7,9$. Zsumuj pola trzech par ścian.'],
   rozwiazanie='Krawędzie: $5,7,9$. $P=2(5\\cdot7+5\\cdot9+7\\cdot9)=2(35+45+63)=286$.')

tw('26', 1, 'Dany jest prostopadłościan $ABCDEFGH$, w którym podstawy $ABCD$ i $EFGH$ są kwadratami o boku długości $5$. Przekątna $BH$ tego prostopadłościanu tworzy z przekątną $AH$ ściany bocznej $ADHE$ kąt o mierze $30^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nPrzekątna $AH$ ściany bocznej tego prostopadłościanu ma długość równą', rysunek=fig26(),
   opcje={'A': '$5\\sqrt3$', 'B': '$10$', 'C': '$\\dfrac{5\\sqrt3}3$', 'D': '$5\\sqrt2$'}, poprawna='A',
   bledy={'B': 'To długość przekątnej $BH$ prostopadłościanu.', 'C': 'Tak wychodzi, gdy krawędź $AB$ uzna się za przyległą do kąta $30^\\circ$. Leży ona naprzeciw tego kąta.', 'D': 'To przekątna kwadratu $ABCD$. Ściana $ADHE$ nie musi być kwadratem.'},
   hint=['Krawędź $AB$ jest prostopadła do ściany $ADHE$, więc trójkąt $ABH$ ma kąt prosty przy $A$.', '$\\operatorname{tg}30^\\circ=\\frac{|AB|}{|AH|}$.'],
   rozwiazanie='$AB\\perp AH$, więc w trójkącie prostokątnym $ABH$ mamy $\\operatorname{tg}30^\\circ=\\frac5{|AH|}$. Stąd $|AH|=\\frac5{\\operatorname{tg}30^\\circ}=5\\sqrt3$.')

tw('27', 1, WYB + '\n\nWszystkich liczb naturalnych dwucyfrowych, w których zapisie dziesiętnym cyfra dziesiątek jest o $4$ mniejsza od cyfry jedności, jest',
   opcje={'A': '$11$', 'B': '$6$', 'C': '$5$', 'D': '$4$'}, poprawna='C',
   bledy={'A': 'To liczby dwucyfrowe, w których cyfry różnią się o $4$ w dowolną stronę. Cyfra dziesiątek ma być mniejsza.', 'B': 'Doliczono zapis $04$, a liczba dwucyfrowa nie zaczyna się od zera.', 'D': 'Wypisz wszystkie takie liczby, zaczynając od $15$. Ostatnia to $59$.'},
   hint=['Wypisz takie liczby po kolei.', 'Najmniejsza to $15$, a największa $59$.'],
   rozwiazanie='$15,26,37,48,59$, czyli $5$ liczb.')

tw('28', 1, 'W tabeli zestawiono liczbę punktów uzyskanych przez $25$ uczniów pewnej klasy za rozwiązanie jednego z zadań testu z fizyki.\n\n| Liczba punktów | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |\n|---|---|---|---|---|---|---|\n| Liczba uczniów | $1$ | $3$ | $4$ | $5$ | $8$ | $4$ |\n\n' + WYB + '\n\nŚrednia arytmetyczna liczby punktów uzyskanych za rozwiązanie tego zadania przez uczniów tej klasy jest równa',
   opcje={'A': '$2{,}5$', 'B': '$3$', 'C': '$3{,}12$', 'D': '$4$'}, poprawna='C',
   bledy={'A': 'To średnia liczb $0,1,2,3,4,5$. Trzeba uwzględnić, ilu uczniów otrzymało każdy z wyników.', 'B': 'To środkowy, trzynasty wynik, czyli mediana.', 'D': 'To najczęstszy wynik, czyli dominanta.'},
   hint=['Suma punktów całej klasy to suma iloczynów: liczba punktów razy liczba uczniów.', 'Podziel sumę $78$ przez liczbę uczniów.'],
   rozwiazanie='Suma punktów: $0\\cdot1+1\\cdot3+2\\cdot4+3\\cdot5+4\\cdot8+5\\cdot4=78$. Średnia: $\\frac{78}{25}=3{,}12$.')

tw('29', 2, 'Dane są dwa zbiory: $C=\\{0,2,3,6,8\\}$ oraz $D=\\{1,4,5\\}$. Losujemy jedną liczbę ze zbioru $C$, a następnie losujemy jedną liczbę ze zbioru $D$.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że suma wylosowanych liczb będzie mniejsza od $6$. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P(A)=\\frac5{15}=\\frac13$.'},
            {'pkt': 1, 'kryterium': 'Liczba wszystkich zdarzeń elementarnych $|\\Omega|=15$ (albo ich wypisanie, tabela, pełne drzewo), albo wszystkie zdarzenia sprzyjające i żadne niewłaściwe, albo $|A|=5$, albo sam wynik $\\frac5{15}$.'}],
   uwagi=['Same liczby $5$ lub $15$ bez wyjaśnienia ich znaczenia: $0$ pkt.'],
   odpowiedz='$P(A)=\\frac13$',
   hint=['Ile jest wszystkich par (liczba ze zbioru $C$, liczba ze zbioru $D$)?', 'Sprawdź po kolei każdą liczbę ze zbioru $C$: które liczby ze zbioru $D$ można do niej dodać, aby suma nie osiągnęła $6$?'],
   rozwiazanie='$|\\Omega|=5\\cdot3=15$. Suma jest mniejsza od $6$ dla par $(0,1),(0,4),(0,5),(2,1),(3,1)$, więc $|A|=5$ i $P(A)=\\frac5{15}=\\frac13$.')

tw('30', 3, 'Suma dwóch nieujemnych liczb rzeczywistych $x$ oraz $y$ jest równa $20$.\n\n**Wyznacz $x$ oraz $y$, dla których wartość wyrażenia $x^2+4y^2$ jest najmniejsza. Oblicz tę najmniejszą wartość. Zapisz obliczenia.**',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wyniki: $x=16$, $y=4$, najmniejsza wartość $320$.'},
            {'pkt': 2, 'kryterium': 'Poprawny wzór funkcji jednej zmiennej, np. $f(y)=(20-y)^2+4y^2$, oraz obliczenie argumentu, dla którego wartość jest najmniejsza, albo samej najmniejszej wartości.'},
            {'pkt': 1, 'kryterium': 'Poprawny wzór funkcji jednej zmiennej, np. $f(y)=(20-y)^2+4y^2$ albo $f(x)=x^2+4(20-x)^2$.'}],
   uwagi=['Gdy obliczona pierwsza współrzędna wierzchołka leży poza przedziałem $[0,20]$: co najwyżej $1$ pkt.'],
   odpowiedz='$x=16$, $y=4$, najmniejsza wartość: $320$',
   hint=['Wyraź $x$ za pomocą $y$: $x=20-y$, i podstaw do wyrażenia.', 'Otrzymasz funkcję $f(y)=5y^2-40y+400$ dla $y\\in[0,20]$. Gdzie parabola ma wierzchołek?'],
   rozwiazanie='$x=20-y$, więc $f(y)=(20-y)^2+4y^2=5y^2-40y+400$ dla $y\\in[0,20]$. Wierzchołek: $y=\\frac{40}{10}=4\\in[0,20]$, ramiona w górę. $x=16$, najmniejsza wartość: $f(4)=256+64=320$.')


# ---------- sprawdzenie wyników ----------
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(z['pkt'] == A.orig[n]['pkt'] for n, z in B.items())
near = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
assert sum(abs(x - 2) < 4 for x in range(-50, 50)) == 7 and near((16 / 25) ** -.5, 1.25) and all(((2 * n + 3) ** 2 + 7) % 4 == 0 for n in range(1, 99))
lg = lambda b, x: math.log(x) / math.log(b); L4 = lg(3, 9) + lg(3, 16)
V4 = dict(A=lg(3, 144), B=lg(3, 25), C=2 * lg(9, 12), D=2 * lg(3, 5), E=lg(9, 144), F=2 + 4 * lg(3, 2)); assert [k for k, v in V4.items() if near(v, L4)] == ['A', 'F']
assert all((Fr(2 * (5 - x), 7) >= 4) == (x <= -9) for x in range(-40, 40)) and [x for x in range(-9, 9) if x != 4 and x * (x - 4) * (3 + x) == 0] == [-3, 0]
assert all(near(x ** 3 - 3 * x * x - 5 * x + 15, 0) for x in (3, 5 ** .5, -5 ** .5)) and 5.3 - 1 == 4.3 and near(-2 * -1.15 + 3, 5.3)
T9 = [4, -2, 1, 6, 2, 0, -3]; assert max(T9) == 6 and T9.index(0) == 5 and T9.count(0) == 1
assert near(math.tan(math.pi / 3), 3 ** .5) and near(math.cos(math.pi / 3), .5) and .75 * 20 + 1.5 == 16.5 and .75 + 1.5 == 2.25
f12 = lambda x: -Fr(1, 2) * (x + 1) ** 2 + 2; assert f12(-3) == f12(1) == 0 and f12(-1) == 2
Sn = lambda n: 2 * n * n + n; assert Sn(3) - Sn(2) == 11 and Sn(2) - Sn(1) == 7 and 3 * 2 ** 3 == 24 and 1 - 6 == 6 - (3 * 3 + 2) and near(math.tan(math.acos(12 / 13)), 5 / 12)
assert Fr(26 - 16, 26) == Fr(5, 13) and 26 ** 2 - 10 ** 2 == 24 ** 2 and 36 + 25 - 2 * 30 * Fr(2, 5) == 37 and 36 + 25 - 30 * Fr(2, 5) == 49 and (360 - 140) / 2 == 110
assert Fr(12, 4) == Fr(9, 3) and 12 + 4 == 16 and math.hypot(9, 12) == 15
A21, C21, B21, D21 = (3, 3), (13, 17), (9, 5), (7, 15)
assert Fr(3, 3) + 2 == 3 * 3 - 6 == 3 and Fr(9, 3) + 2 == 5 == 3 * 9 - 22 and 3 * 7 - 6 == 15 and 3 * 13 - 22 == 17 and all((P[i] + Q[i]) == 2 * (8, 10)[i] for P, Q in ((A21, C21), (B21, D21)) for i in (0, 1))
assert 4 * 3 - 3 == 3 + 6 and (3 + 1) ** 2 + (8 - 5) ** 2 == 25 == (-5 + 1) ** 2 + (2 - 5) ** 2 and 2 * (5 * 7 + 5 * 9 + 7 * 9) == 286 and 2 * (5 * 6 + 5 * 7 + 6 * 7) == 214
assert near(5 / math.tan(math.pi / 6), 5 * 3 ** .5) and near(5 / math.sin(math.pi / 6), 10) and sum(n // 10 == n % 10 - 4 for n in range(10, 100)) == 5 and sum(abs(n // 10 - n % 10) == 4 for n in range(10, 100)) == 11
U = [1, 3, 4, 5, 8, 4]; assert sum(U) == 25 and Fr(sum(i * u for i, u in enumerate(U)), 25) == Fr(312, 100) and median([i for i, u in enumerate(U) for _ in range(u)]) == 3
assert sum(c + d < 6 for c, d in product((0, 2, 3, 6, 8), (1, 4, 5))) == 5
f30 = lambda y: (20 - y) ** 2 + 4 * y * y; assert min((f30(Fr(i, 10)), Fr(i, 10)) for i in range(201)) == (320, 4) and f30(0) == 400 and f30(20) == 1600

A.zapisz()
