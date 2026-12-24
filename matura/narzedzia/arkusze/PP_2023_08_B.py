#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza CKE PP sierpień 2023 → dopisywane do PP-2023-08.json (sufiks -B).
Bez bliźniaków do zadań 14.3 i 23 (zagadnienia spoza podstawy z 2024 r.). Wyniki sprawdzone rachunkiem (asercje)."""
import math
from fractions import Fraction as Fr
from itertools import permutations
from statistics import median
from wspolne import Blizniaki, luka, WYB, PF
from rysunki import Svg, Graph, SHADE, INK, GRID, arrow_defs

A = Blizniaki('PP-2023-08', 'matura poprawkowa PP, sierpień 2023', dop='matury poprawkowej PP, sierpień 2023')
tw = A.tw
ZAKUPY = [(20, 12), (50, 30), (80, 20), (100, 18), (150, 10), (200, 8), (300, 2)]


# ---------- rysunki ----------
def os_liczb(zewn, a, b):
    s = Svg(280, 54); y = 30; X = lambda v: 100 + 16 * v
    s.add(arrow_defs())
    for x0, x1 in ([(14, X(a)), (X(b), 252)] if zewn else [(X(a), X(b))]):
        s.add(f'<rect x="{x0}" y="{y - 13}" width="{x1 - x0}" height="13" fill="{SHADE}"/>'); s.line((x0, y - 13), (x1, y - 13), w=1.1)
    for c in (a, b): s.line((X(c), y - 13), (X(c), y), w=1.1)
    s.add(f'<line x1="8" y1="{y}" x2="268" y2="{y}" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/>')
    for i in range(-4, 9): s.line((X(i), y - 3), (X(i), y + 3), w=1)
    for c in (a, b): s.dot((X(c), y), True)
    for v in (-2, 0, 2, 6): s.text((X(v), y + 18), str(v).replace('-', '−'), italic=False)
    s.text((266, y + 18), 'x')
    return s.svg()


F14 = [[(-7, -3), (-5, -3)], [(-4, 4), (1, -1), (4, -1)], [(5, -2), (7, 4)]]
def fig14():
    g = Graph(-7, 7, -5, 5, u=21)
    for K in F14:
        for p, q in zip(K, K[1:]): g.seg(p, q)
        g.pt(K[0]); g.pt(K[-1])
    g.text(g.P(2.6, 3.4), 'y = f(x)')
    return g.svg()


def fig24():
    s = Svg(290, 130); k = 19.5; h = 3 * 2 ** .5; P = lambda x, y: (22 + x * k, 106 - y * k); b = 4 + 2 * h
    A_, B, C, D = P(0, 0), P(b, 0), P(4 + h, h), P(h, h)
    s.angle(A_, B, D, r=32, label='45°', lr=22); s.angle(B, C, A_, r=32, label='45°', lr=22); s.poly([A_, B, C, D])
    for p, n, dx, dy, it in ((A_, 'A', -9, 15, 1), (B, 'B', 9, 15, 1), (C, 'C', 5, -6, 1), (D, 'D', -5, -6, 1), (P(h + 2, h), '4', 0, -6, 0), (P(h / 2, h / 2), '6', -10, 0, 0)):
        s.text((p[0] + dx, p[1] + dy), n, italic=bool(it))
    return s.svg()


def fig32():
    s = Svg(330, 236, 12); L, B, T, R = 64, 184, 16, 322; ux = (R - L) / 7; uy = (B - T) / 35
    for v in range(0, 36, 5): s.line((L, B - v * uy), (R, B - v * uy), w=.6, color=GRID); s.text((L - 7, B - v * uy + 4), str(v), italic=False, anchor='end')
    for i, (z, n) in enumerate(ZAKUPY):
        x = L + (i + .5) * ux
        s.add(f'<rect x="{x - 8:.1f}" y="{B - n * uy:.1f}" width="16" height="{n * uy:.1f}" fill="{SHADE}" stroke="{INK}" stroke-width="1.1"/>')
        s.text((x, B - n * uy - 4), str(n), italic=False); s.text((x, B + 16), str(z), italic=False)
    s.line((L, T), (L, B), w=1.2); s.line((L, B), (R, B), w=1.2)
    s.text(((L + R) / 2, 226), 'wartość zakupów (w zł)', italic=False); s.text((2, 10), 'liczba klientów', italic=False, anchor='start')
    return s.svg()


# ---------- zadania ----------
tw('1', 1, 'Dana jest nierówność\n$$|x-4|\\gt2.$$\nNa którym rysunku poprawnie zaznaczono na osi liczbowej zbiór wszystkich liczb rzeczywistych spełniających powyższą nierówność? Wybierz właściwą odpowiedź spośród podanych.',
   szerokie=1, opcje={'A': os_liczb(False, 2, 6), 'B': os_liczb(True, 2, 6), 'C': os_liczb(True, -2, 6), 'D': os_liczb(False, -2, 6)}, poprawna='B',
   bledy={'A': 'To rozwiązanie nierówności $|x-4|\\lt2$. Sprawdź na przykład $x=4$: $|4-4|=0$, a to nie jest więcej niż $2$.', 'C': 'Lewy koniec to $4-2=2$, a nie $-2$. Sprawdź na przykład $x=0$: $|0-4|=4\\gt2$.', 'D': 'Szukamy liczb odległych od $4$ o więcej niż $2$, więc leżą one dalej od czwórki, po obu jej stronach.'},
   hint=['Odczytaj $|x-4|$ jako odległość na osi liczbowej. Od jakiej liczby ją mierzymy?', 'Zaznacz liczby odległe od $4$ dokładnie o $2$. Gdzie leżą liczby bardziej odległe?'],
   rozwiazanie='$|x-4|\\gt2$, gdy $x-4\\lt-2$ lub $x-4\\gt2$, czyli $x\\lt2$ lub $x\\gt6$. Rysunek B.')

tw('2', 1, WYB + '\n\nLiczba $5\\sqrt{12}-\\sqrt{75}$ jest równa',
   opcje={'A': '$5\\cdot3^{\\frac12}$', 'B': '$(5\\cdot3)^{\\frac12}$', 'C': '$5$', 'D': '$-3\\cdot3^{\\frac12}$'}, poprawna='A',
   bledy={'B': '$(5\\cdot3)^{\\frac12}=\\sqrt{15}$. W liczbie $5\\sqrt3$ piątka nie stoi pod pierwiastkiem.', 'C': 'Po odjęciu zostaje jeszcze czynnik $\\sqrt3$: $10\\sqrt3-5\\sqrt3=5\\sqrt3$.', 'D': 'To $2\\sqrt3-5\\sqrt3$. Pominięto piątkę przed pierwiastkiem z $12$: $5\\sqrt{12}=10\\sqrt3$.'},
   hint=['Liczby $12$ i $75$ zapisz jako iloczyny kwadratu liczby naturalnej i trójki.', 'Wyłącz czynniki przed pierwiastek i odejmij. Wykładnik $\\frac12$ oznacza pierwiastek kwadratowy.'],
   rozwiazanie='$5\\sqrt{12}-\\sqrt{75}=10\\sqrt3-5\\sqrt3=5\\sqrt3=5\\cdot3^{\\frac12}$.')

tw('3', 1, WYB + '\n\nLiczba $\\log_81-2\\log_82$ jest równa',
   opcje={'A': '$\\dfrac23$', 'B': '$\\dfrac13$', 'C': '$\\left(-\\dfrac13\\right)$', 'D': '$\\left(-\\dfrac23\\right)$'}, poprawna='D',
   bledy={'A': '$\\log_81=0$, więc od zera odejmujemy liczbę dodatnią. Wynik jest ujemny.', 'B': '$\\log_81=0$, a $2\\log_82=\\frac23$. Sprawdź także znak.', 'C': '$\\log_82=\\frac13$, a w zadaniu jest jeszcze czynnik $2$ przed logarytmem.'},
   hint=['Oblicz osobno $\\log_81$ i $\\log_82$.', 'Dwójka jest pierwiastkiem trzeciego stopnia z ósemki. Jaki to wykładnik?'],
   rozwiazanie='$\\log_81=0$, a $\\log_82=\\frac13$, bo $8^{\\frac13}=2$. Wynik: $0-2\\cdot\\frac13=-\\frac23$.')

tw('4', 2, '**Wykaż, że dla każdej liczby naturalnej $n\\ge1$ liczba $5n^3+20n^2+15n$ jest podzielna przez $10$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Uzasadnienie, że liczba $5n^3+20n^2+15n$ jest podzielna przez $5$ oraz przez $2$.'},
            {'pkt': 1, 'kryterium': 'Postać $5n(n^2+4n+3)$ albo $5n(n+1)(n+3)$, albo uzasadnienie podzielności tylko przez $5$ lub tylko przez $2$, albo pełne rozumowanie tylko dla liczb parzystych (lub tylko nieparzystych).'}],
   uwagi=['Sprawdzenie tezy tylko dla wybranych wartości $n$: $0$ pkt.'], odpowiedz='dowód',
   hint=['Podzielność przez $5$ zobaczysz po wyłączeniu wspólnego czynnika. Co zostanie w nawiasie?', 'Rozłóż trójmian $n^2+4n+3$ na czynniki i poszukaj dwóch kolejnych liczb naturalnych.'],
   rozwiazanie='$5n^3+20n^2+15n=5n(n^2+4n+3)=5\\cdot n(n+1)\\cdot(n+3)$. Liczby $n$ i $n+1$ są kolejne, więc jedna z nich jest parzysta i $n(n+1)=2k$ dla pewnej liczby całkowitej $k$. Zatem liczba jest równa $10k(n+3)$, czyli dzieli się przez $10$.')

tw('5', 1, WYB + '\n\nWartość wyrażenia $\\dfrac{5^{-1}}{\\left(-\\frac15\\right)^{-3}}\\cdot125$ jest równa',
   opcje={'A': '$(-5)$', 'B': '$5$', 'C': '$\\left(-\\dfrac15\\right)$', 'D': '$\\dfrac15$'}, poprawna='C',
   bledy={'A': '$5^{-1}$ to odwrotność piątki, czyli $\\frac15$.', 'B': '$5^{-1}=\\frac15$, a $\\left(-\\frac15\\right)^{-3}=(-5)^3$ jest liczbą ujemną.', 'D': 'Potęga liczby ujemnej o wykładniku nieparzystym jest ujemna: $\\left(-\\frac15\\right)^{-3}=(-5)^3=-125$.'},
   hint=['Zastąp ujemne wykładniki dodatnimi, biorąc odwrotności podstaw.', 'Jaki znak ma trzecia potęga liczby ujemnej?'],
   rozwiazanie='$5^{-1}=\\frac15$, $\\left(-\\frac15\\right)^{-3}=(-5)^3=-125$, więc $\\frac15:(-125)\\cdot125=-\\frac15$.')

tw('6', 1, WYB + '\n\nWartość wyrażenia $(5-\\sqrt2)^2-(\\sqrt2-5)^2$ jest równa',
   opcje={'A': '$46$', 'B': '$(-20\\sqrt2)$', 'C': '$0$', 'D': '$54$'}, poprawna='C',
   bledy={'A': 'Kwadrat różnicy to nie różnica kwadratów. Oba nawiasy dają $27-10\\sqrt2$.', 'B': 'Tak wychodzi po pomyleniu znaku podwojonego iloczynu: $(\\sqrt2-5)^2=2-10\\sqrt2+25$, z minusem.', 'D': 'To suma liczb $27$ i $27$. Między kwadratami stoi minus, a w każdym z nich brakuje podwojonego iloczynu.'},
   hint=['Czym różnią się liczby $5-\\sqrt2$ i $\\sqrt2-5$? Porównaj ich znaki.', 'Co wiadomo o kwadratach liczb przeciwnych?'],
   rozwiazanie='$\\sqrt2-5=-(5-\\sqrt2)$, a kwadraty liczb przeciwnych są równe. Różnica wynosi $0$.')

tw('7', 1, WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od $0$ wartość wyrażenia $\\dfrac1{3x}-2x$ jest równa wartości wyrażenia',
   opcje={'A': '$\\dfrac{1-6x^2}{3x}$', 'B': '$\\dfrac{1-2x}{3x}$', 'C': '$\\dfrac1x$', 'D': '$-\\dfrac1{3x}$'}, poprawna='A',
   bledy={'B': 'Aby zapisać $2x$ z mianownikiem $3x$, trzeba licznik także pomnożyć przez $3x$: $2x=\\frac{6x^2}{3x}$.', 'C': 'Nie wolno odjąć $2x$ od mianownika. Najpierw sprowadź oba składniki do wspólnego mianownika.', 'D': 'Sprawdź dla $x=1$: $\\frac13-2=-\\frac53$, a nie $-\\frac13$.'},
   hint=['Zapisz $2x$ jako ułamek o mianowniku $3x$.', 'Odejmij liczniki. Wynik możesz sprawdzić, podstawiając $x=1$.'],
   rozwiazanie='$\\frac1{3x}-2x=\\frac1{3x}-\\frac{6x^2}{3x}=\\frac{1-6x^2}{3x}$.')

tw('8', 1, WYB + '\n\nRównanie\n$$\\frac{(x^2+4x)(x^2+9)}{x^2-16}=0$$\nw zbiorze liczb rzeczywistych ma dokładnie',
   opcje={'A': 'jedno rozwiązanie.', 'B': 'dwa rozwiązania.', 'C': 'trzy rozwiązania.', 'D': 'cztery rozwiązania.'}, poprawna='A',
   bledy={'B': 'Licznik zeruje się dla $0$ i $-4$, ale dla $x=-4$ mianownik też jest równy $0$. Ta liczba nie należy do dziedziny.', 'C': 'Czynnik $x^2+9$ jest zawsze dodatni, a dla $x=-4$ wyrażenie nie ma sensu.', 'D': 'Rozwiązania daje tylko licznik, a czynnik $x^2+9$ jest zawsze dodatni. Liczby $4$ i $-4$ zerują mianownik.'},
   hint=['Zacznij od dziedziny: dla jakich liczb mianownik jest równy zeru?', 'Znajdź miejsca zerowe licznika i sprawdź, czy każde z nich należy do dziedziny.'],
   rozwiazanie='Założenie: $x\\ne4$ i $x\\ne-4$. $x(x+4)=0$ daje $x=0$ lub $x=-4$, a $x^2+9\\gt0$. Liczba $-4$ nie spełnia założenia, więc jedynym rozwiązaniem jest $0$.')

tw('9', 3, '**Rozwiąż równanie**\n$$2x^3+5x^2-8x-20=0.$$\n**Zapisz obliczenia.**',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-\\frac52$, $-2$, $2$.'},
            {'pkt': 2, 'kryterium': 'Rozkład $(2x+5)(x^2-4)=0$ (albo dwa równania) i rozwiązanie jednego z równań, albo rozkład na czynniki liniowe, albo znalezienie pierwiastka i poprawne podzielenie wielomianu przez dwumian.'},
            {'pkt': 1, 'kryterium': 'Rozkład na iloczyn wielomianów stopnia co najwyżej drugiego, np. $(2x+5)(x^2-4)=0$, albo równania $2x+5=0$, $x^2-4=0$, albo jedno rozwiązanie.'}],
   uwagi=['Rozwiązania zapisane jak dla nierówności, w postaci przedziałów: $2$ pkt.', 'Czynnik $2x+5$ zapisany z wykładnikiem $2$: co najwyżej $2$ pkt.'],
   odpowiedz='$x=-\\frac52$, $x=-2$, $x=2$',
   hint=['Połącz wyrazy w pary i z każdej wyłącz wspólny czynnik.', 'Z pierwszej pary wyłącz $x^2$, a z drugiej $-4$. W obu nawiasach powinno zostać to samo.'],
   rozwiazanie='$x^2(2x+5)-4(2x+5)=0$, $(2x+5)(x^2-4)=0$. Stąd $x=-\\frac52$ lub $x=2$, lub $x=-2$.')

tw('10', 1, WYB + '\n\nW kartezjańskim układzie współrzędnych $(x,y)$ punkt $(5,-3)$ jest punktem przecięcia prostych o równaniach',
   opcje={'A': '$x-y=8$ i $x+2y=1$.', 'B': '$x+y=2$ i $2x-y=13$.', 'C': '$2x+3y=1$ i $-x+y=8$.', 'D': '$3x+y=12$ i $x-3y=-4$.'}, poprawna='B',
   bledy={'A': 'Pierwsze równanie jest spełnione, ale w drugim $5+2\\cdot(-3)=-1$, a nie $1$.', 'C': 'Pierwsze równanie jest spełnione, ale w drugim $-5+(-3)=-8$, a nie $8$.', 'D': 'Pierwsze równanie jest spełnione, ale w drugim $5-3\\cdot(-3)=14$, a nie $-4$.'},
   hint=['Jakie warunki spełniają współrzędne punktu wspólnego dwóch prostych?', 'Podstaw $x=5$ i $y=-3$ do obu równań w każdej odpowiedzi. Liczbę ujemną zapisuj w nawiasie.'],
   rozwiazanie='Dla $x=5$, $y=-3$: $x+y=2$ oraz $2x-y=10+3=13$. Oba równania są spełnione tylko w odpowiedzi B.')

tw('11', 1, 'Miejscem zerowym funkcji liniowej $f$ jest liczba $3$. Wykres tej funkcji przechodzi przez punkt $(-1,-8)$.\n\n' + WYB + '\n\nWzór funkcji $f$ ma postać',
   opcje={'A': '$f(x)=\\dfrac12x-\\dfrac32$', 'B': '$f(x)=3x-5$', 'C': '$f(x)=-2x+6$', 'D': '$f(x)=2x-6$'}, poprawna='D',
   bledy={'A': 'Miejscem zerowym jest $3$, ale $f(-1)=-2$, a nie $-8$.', 'B': '$f(-1)=-8$ się zgadza, ale $f(3)=4$, więc $3$ nie jest miejscem zerowym.', 'C': 'Miejscem zerowym jest $3$, ale $f(-1)=8$, a nie $-8$.'},
   hint=['Podaj współrzędne dwóch punktów, przez które przechodzi wykres.', 'Oblicz współczynnik kierunkowy prostej przechodzącej przez $(3,0)$ i $(-1,-8)$ albo sprawdź oba warunki w każdej odpowiedzi.'],
   rozwiazanie='$a=\\frac{0-(-8)}{3-(-1)}=2$, a z warunku $f(3)=0$ mamy $b=-6$. $f(x)=2x-6$.')

tw('12', 1, 'Funkcja $f$ jest określona dla każdej liczby rzeczywistej $x$ wzorem $f(x)=\\dfrac{x+k}{x^2+2}$, gdzie $k$ jest pewną liczbą rzeczywistą. Ta funkcja spełnia warunek $f(2)=-1$.\n\n' + WYB + '\n\nWartość współczynnika $k$ we wzorze tej funkcji jest równa',
   opcje={'A': '$(-4)$', 'B': '$(-8)$', 'C': '$(-6)$', 'D': '$8$'}, poprawna='B',
   bledy={'A': '$2+k=-6$, więc $k=-6-2=-8$.', 'C': 'Liczbie $-6$ jest równe całe wyrażenie $2+k$, a nie samo $k$.', 'D': 'Z równania $2+k=-6$ wynika $k=-8$. Dla $k=8$ byłoby $f(2)=\\frac53$.'},
   hint=['Oblicz licznik i mianownik dla $x=2$.', 'Rozwiąż równanie $\\frac{2+k}6=-1$.'],
   rozwiazanie='$f(2)=\\frac{2+k}6=-1$, więc $2+k=-6$ i $k=-8$.')

tw('13', 1, 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=(x+7)^2-144$. Jednym z miejsc zerowych tej funkcji jest liczba $5$.\n\n' + WYB + '\n\nDrugim miejscem zerowym funkcji $f$ jest liczba',
   opcje={'A': '$(-19)$', 'B': '$(-9)$', 'C': '$9$', 'D': '$19$'}, poprawna='A',
   bledy={'B': 'Odległość liczby $5$ od $-7$ to $12$, a nie $2$.', 'C': 'Osią symetrii paraboli jest prosta $x=-7$, a nie $x=7$.', 'D': 'Miejsca zerowe są równo oddalone od $-7$. Liczba $19$ leży od $-7$ znacznie dalej niż $5$.'},
   hint=['Odczytaj z wzoru oś symetrii paraboli. Jak położone są względem niej miejsca zerowe?', 'Oblicz odległość liczby $5$ od $-7$ i odłóż ją po drugiej stronie.'],
   rozwiazanie='$(x+7)^2=144=12^2$, więc $x+7=12$ lub $x+7=-12$. Stąd $x=5$ lub $x=-19$.')

W14 = 'W kartezjańskim układzie współrzędnych $(x,y)$ narysowano wykres funkcji $y=f(x)$ (zobacz rysunek).'
tw('14.1', 1, WYB + '\n\nFunkcja $f$ jest malejąca w przedziale', wstep=W14, rysunek=fig14(),
   opcje={'A': '$[5,7]$', 'B': '$[-4,4]$', 'C': '$[-4,1]$', 'D': '$[-7,-5]$'}, poprawna='C',
   bledy={'A': 'Od $5$ do $7$ wykres się wznosi, więc funkcja rośnie.', 'B': 'Od $-4$ do $1$ wykres opada, ale od $1$ do $4$ biegnie poziomo, więc funkcja jest tam stała.', 'D': 'Od $-7$ do $-5$ wykres biegnie poziomo, więc funkcja jest stała.'},
   hint=['Prześledź wykres od lewej do prawej i wskaż część, która opada.', 'Odczytaj z osi $Ox$ początek i koniec tej części.'],
   rozwiazanie='Wykres opada tylko na odcinku od punktu $(-4,4)$ do punktu $(1,-1)$. Funkcja jest malejąca w przedziale $[-4,1]$.')
_pr = lambda a, b, l, p: [f'{l}{a}{s}{b}{p}' for s in ',;']
tw('14.2', 1, 'W arkuszu odpowiedź zapisuje się jako sumę przedziałów. Tutaj suma składa się z trzech przedziałów. Wpisz je w kolejności od lewej do prawej, na przykład $(1,2]$.\n\n**Podaj zbiór wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości mniejsze od $1$.**', wstep=W14, rysunek=fig14(),
   luki=[luka('Pierwszy przedział:', '[−7,−5]', *_pr(-7, -5, '[', ']')), luka('Drugi przedział:', '(−1,4]', *_pr(-1, 4, '(', ']')), luka('Trzeci przedział:', '[5,6)', *_pr(5, 6, '[', ')'))],
   schemat=[{'pkt': 1, 'kryterium': 'Poprawny zbiór: $[-7,-5]\\cup(-1,4]\\cup[5,6)$.'}],
   bledy_luk={'1': {'[-7,-4]': 'Między $-5$ a $-4$ funkcja nie jest określona, a $f(-4)=4$. Pierwszy przedział kończy się w $-5$.', '(-7,-5)': 'Końce tego odcinka należą do wykresu, a wartość $-3$ jest mniejsza od $1$, więc oba argumenty należą do zbioru.'},
              '2': {'[-1,4]': '$f(-1)=1$, a szukamy wartości mniejszych od $1$.', '(0,4]': 'Dla $x$ bliskich $0$ wartości są bliskie $0$. Porównuj wykres z prostą $y=1$.', '(-1,4)': 'Punkt $(4,-1)$ należy do wykresu, a $-1\\lt1$.'},
              '3': {'[5,6]': '$f(6)=1$, a szukamy wartości mniejszych od $1$.', '(5,6)': 'Punkt $(5,-2)$ należy do wykresu, a $-2\\lt1$.', '[5,7]': 'Dla $x$ większych od $6$ wykres leży nad prostą $y=1$.'}},
   hint=['Narysuj prostą $y=1$. Które części wykresu leżą pod nią?', 'Każdy koniec rozważ osobno: czy należy do wykresu i czy wartość w nim jest mniejsza od $1$?'],
   rozwiazanie='Pod prostą $y=1$ leżą: cały odcinek dla $x\\in[-7,-5]$, część łamanej dla $x\\in(-1,4]$, bo $f(-1)=1$, oraz część odcinka dla $x\\in[5,6)$, bo $f(6)=1$. Zbiór: $[-7,-5]\\cup(-1,4]\\cup[5,6)$.')

tw('15', 2, 'Funkcje $A$, $B$, $C$, $D$, $E$ oraz $F$ są określone dla każdej liczby rzeczywistej $x$. Wzory tych funkcji podano poniżej.\n\n**A.** $A(x)=-x^2-3$\n\n**B.** $B(x)=(x-4)^2-3$\n\n**C.** $C(x)=(x+3)^2$\n\n**D.** $D(x)=2x^2+4x-1$\n\n**E.** $E(x)=-2x^2+4x-5$\n\n**F.** $F(x)=x^2-6x+12$\n\n**Uzupełnij zdanie. Wybierz dwie właściwe odpowiedzi spośród oznaczonych literami A–F i wpisz te litery.**\n\nPrzedział $[-3,+\\infty)$ jest zbiorem wartości funkcji … oraz … .',
   luki=[luka('Funkcja:', 'B (druga: D)', 'B', 'D'), luka('oraz funkcja:', 'D (druga: B)', 'B', 'D')], rozne=1,
   schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: B oraz D.'}, {'pkt': 1, 'kryterium': 'Dokładnie jedna poprawna odpowiedź.'}],
   bledy_luk={k: {'A': 'Ramiona tej paraboli są skierowane w dół. Zbiorem wartości jest $(-\\infty,-3]$.', 'C': 'Najmniejszą wartością jest $0$, a liczba $-3$ jest argumentem, dla którego funkcja ją przyjmuje.', 'E': 'Największą wartością jest $E(1)=-3$, a ramiona są skierowane w dół. Zbiorem wartości jest $(-\\infty,-3]$.', 'F': 'Najmniejszą wartością jest $F(3)=9-18+12=3$. Zbiorem wartości jest $[3,+\\infty)$.'} for k in '12'},
   hint=['Czy funkcja o zbiorze wartości $[-3,+\\infty)$ ma wartość najmniejszą, czy największą? Co z tego wynika dla ramion paraboli?', 'Dla każdej paraboli o ramionach skierowanych w górę oblicz drugą współrzędną wierzchołka.'],
   rozwiazanie='Ramiona w górę mają parabole B, C, D i F. Drugie współrzędne wierzchołków: B: $-3$, C: $0$, D: $p=-1$, $D(-1)=2-4-1=-3$, F: $p=3$, $F(3)=3$. Odpowiedź: B i D.')

tw('16', 1, 'Ciąg $(a_n)$ jest określony wzorem $a_n=(-1)^{n+1}\\cdot\\dfrac{n+3}2$ dla każdej liczby naturalnej $n\\ge1$.\n\n' + WYB + '\n\nPiąty wyraz tego ciągu jest równy',
   opcje={'A': '$(-4)$', 'B': '$4$', 'C': '$5$', 'D': '$1$'}, poprawna='B',
   bledy={'A': 'Wykładnik potęgi to $n+1=6$, a $(-1)^6=1$, więc piąty wyraz jest dodatni.', 'C': 'Piątka to numer wyrazu. Podstaw ją do wzoru.', 'D': '$(-1)^6=1$, ale trzeba tę liczbę pomnożyć jeszcze przez $\\frac{5+3}2=4$.'},
   hint=['Wstaw $5$ w każdym miejscu, w którym we wzorze stoi $n$.', 'Jaki wykładnik ma wtedy potęga liczby $-1$: parzysty czy nieparzysty?'], rozwiazanie='$a_5=(-1)^6\\cdot\\frac{5+3}2=1\\cdot4=4$.')

tw('17', 1, PF, wstep='Dany jest ciąg geometryczny $(a_n)$, określony dla każdej liczby naturalnej $n\\ge1$. Pierwszy wyraz tego ciągu jest równy $(-162)$, natomiast iloraz ciągu jest równy $\\left(-\\dfrac13\\right)$.',
   stwierdzenia=['Wyraz $a_{2026}$ jest liczbą dodatnią.', 'Różnica $a_3-a_2$ jest równa $36$.'], poprawna='PF',
   bledy_pf={'1': '$a_{2026}=-162\\cdot\\left(-\\frac13\\right)^{2025}$. Wykładnik $2025$ jest nieparzysty, więc potęga jest ujemna, a iloczyn dwóch liczb ujemnych jest dodatni.', '2': '$a_2=54$, $a_3=-18$, a $-18-54=-72$. Liczba $36$ to suma tych wyrazów.'},
   hint=['Wypisz znaki kilku początkowych wyrazów. Jaki znak mają wyrazy o numerach parzystych?', 'Oblicz $a_2$ i $a_3$, a potem odejmij je w podanej kolejności.'],
   rozwiazanie='$a_{2026}=-162\\cdot\\left(-\\frac13\\right)^{2025}\\gt0$ (P). $a_2=54$, $a_3=-18$, $a_3-a_2=-72$ (F).')

tw('18', 2, 'Ciąg $(x^2-6x,\\ 2x^2,\\ 3x^2+18)$ jest arytmetyczny.\n\n**Oblicz $x$. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $x=3$.'}, {'pkt': 1, 'kryterium': 'Równanie wynikające z własności ciągu arytmetycznego: $\\frac{x^2-6x+3x^2+18}2=2x^2$ albo $2x^2-(x^2-6x)=(3x^2+18)-2x^2$.'}],
   uwagi=['Pomylenie ciągu arytmetycznego z geometrycznym: $0$ pkt.', 'Pominięcie nawiasu w równaniu $2x^2-x^2-6x=(3x^2+18)-2x^2$ i konsekwentne rozwiązanie: $1$ pkt.'],
   odpowiedz='$x=3$',
   hint=['Jaki związek łączy środkowy wyraz ciągu arytmetycznego z wyrazami skrajnymi?', 'Podwojony środkowy wyraz jest równy sumie skrajnych. W tym równaniu wyrazy z $x^2$ się zredukują.'],
   rozwiazanie='$2\\cdot2x^2=(x^2-6x)+(3x^2+18)$, $4x^2=4x^2-6x+18$, $6x=18$, $x=3$.')

tw('19', 1, 'Kąt $\\alpha$ jest ostry i $\\sin\\alpha=\\dfrac{2\\sqrt{10}}7$.\n\n' + WYB + '\n\nCosinus kąta $\\alpha$ jest równy',
   opcje={'A': '$\\dfrac9{49}$', 'B': '$\\dfrac{40}{49}$', 'C': '$\\dfrac37$', 'D': '$\\dfrac{\\sqrt{10}}7$'}, poprawna='C',
   bledy={'A': 'To $\\cos^2\\alpha$. Trzeba jeszcze obliczyć pierwiastek.', 'B': 'To $\\sin^2\\alpha$.', 'D': 'Sprawdź, czy suma kwadratów sinusa i cosinusa jest równa $1$: $\\frac{40}{49}+\\frac{10}{49}\\ne1$.'},
   hint=['Jaka równość łączy sinus i cosinus tego samego kąta?', 'Oblicz $\\sin^2\\alpha$. Pamiętaj, aby podnieść do kwadratu także dwójkę.'],
   rozwiazanie='$\\cos^2\\alpha=1-\\frac{40}{49}=\\frac9{49}$, a $\\cos\\alpha\\gt0$, więc $\\cos\\alpha=\\frac37$.')

tw('20', 1, 'Trapez $T_1$, o polu równym $18$ i obwodzie $20$, jest podobny do trapezu $T_2$. Pole trapezu $T_2$ jest równe $162$.\n\n' + WYB + '\n\nObwód trapezu $T_2$ jest równy',
   opcje={'A': '$\\dfrac{20}3$', 'B': '$90$', 'C': '$180$', 'D': '$60$'}, poprawna='D',
   bledy={'A': 'Trapez $T_2$ ma większe pole, więc ma też większy obwód. Przez $3$ trzeba pomnożyć, a nie podzielić.', 'B': 'Skala podobieństwa to pierwiastek z ilorazu pól: $\\sqrt9=3$, a nie połowa tego ilorazu.', 'C': 'Dziewięć razy większe jest pole. Obwód zmienia się tak jak długości, czyli trzy razy.'},
   hint=['Oblicz, ile razy pole trapezu $T_2$ jest większe od pola trapezu $T_1$.', 'Iloraz pól to kwadrat skali podobieństwa. W jakiej skali zmienia się obwód?'],
   rozwiazanie='$k^2=\\frac{162}{18}=9$, więc $k=3$. Obwód: $3\\cdot20=60$.')

tw('21', 1, 'Koło ma promień równy $4$.\n\n' + WYB + '\n\n**Obwód** wycinka tego koła o kącie środkowym $45^\\circ$ jest równy',
   opcje={'A': '$\\pi+8$', 'B': '$2\\pi+8$', 'C': '$\\pi$', 'D': '$2\\pi$'}, poprawna='A',
   bledy={'B': 'Do promieni dodano pole wycinka. Potrzebna jest długość łuku: $\\frac18\\cdot8\\pi$.', 'C': 'To długość samego łuku. Obwód wycinka zawiera jeszcze dwa promienie.', 'D': 'To pole wycinka: $\\frac18\\cdot16\\pi$.'},
   hint=['Naszkicuj wycinek. Jakie trzy linie tworzą jego brzeg?', 'Jaką częścią okręgu jest łuk oparty na kącie $45^\\circ$?'],
   rozwiazanie='Łuk: $\\frac{45}{360}\\cdot2\\pi\\cdot4=\\pi$. Dwa promienie: $8$. Obwód: $\\pi+8$.')

tw('22', 1, 'W okręgu $\\mathcal{O}$ kąt środkowy $\\beta$ oraz kąt wpisany $\\alpha$ są oparte na tym samym łuku. Kąt $\\beta$ ma miarę o $55^\\circ$ większą od kąta $\\alpha$.\n\n' + WYB + '\n\nMiara kąta $\\beta$ jest równa',
   opcje={'A': '$55^\\circ$', 'B': '$95^\\circ$', 'C': '$110^\\circ$', 'D': '$165^\\circ$'}, poprawna='C',
   bledy={'A': 'To miara kąta $\\alpha$, a zarazem różnica między kątami. Kąt $\\beta$ jest od niej dwa razy większy.', 'B': 'Wtedy $\\alpha=47{,}5^\\circ$, a różnica byłaby równa $47{,}5^\\circ$.', 'D': 'Wtedy $\\alpha=82{,}5^\\circ$, a różnica byłaby równa $82{,}5^\\circ$.'},
   hint=['Ile razy kąt środkowy jest większy od kąta wpisanego opartego na tym samym łuku?', 'Zapisz $\\beta$ na dwa sposoby: za pomocą dwukrotności i za pomocą różnicy.'],
   rozwiazanie='$\\beta=2\\alpha$ i $\\beta=\\alpha+55^\\circ$, więc $\\alpha=55^\\circ$, a $\\beta=110^\\circ$.')

tw('24', 2, 'Dany jest trapez równoramienny $ABCD$, w którym podstawa $CD$ ma długość $4$, ramię $AD$ ma długość $6$, a kąty $BAD$ oraz $ABC$ mają miarę $45^\\circ$ (zobacz rysunek).\n\n**Oblicz pole tego trapezu. Zapisz obliczenia.**', rysunek=fig24(),
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $18+12\\sqrt2$.'}, {'pkt': 1, 'kryterium': 'Wysokość trapezu $3\\sqrt2$ albo długość $3\\sqrt2$ odcinka od wierzchołka $A$ do spodka wysokości.'}],
   uwagi=['Błędne zastosowanie funkcji trygonometrycznych lub związków w trójkącie o kątach $45^\\circ$, $45^\\circ$, $90^\\circ$: $0$ pkt.'], odpowiedz='$18+12\\sqrt2$',
   hint=['Wysokość poprowadzona z wierzchołka $D$ odcina trójkąt prostokątny. Jakie ma kąty?', 'Przyprostokątne tego trójkąta są równe. Oblicz je, znając przeciwprostokątną $6$, a potem znajdź dłuższą podstawę.'],
   rozwiazanie='Wysokość: $6\\sin45^\\circ=3\\sqrt2$. Rzut ramienia na podstawę: $6\\cos45^\\circ=3\\sqrt2$, więc $|AB|=4+2\\cdot3\\sqrt2=4+6\\sqrt2$. Pole: $\\frac{(4+6\\sqrt2)+4}2\\cdot3\\sqrt2=(4+3\\sqrt2)\\cdot3\\sqrt2=18+12\\sqrt2$.')

tw('25', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ dane są prosta $k$ o równaniu $y=-\\dfrac23x+\\dfrac53$ oraz punkt $P=(6,-1)$.\n\n' + WYB + '\n\nProsta przechodząca przez punkt $P$ i równoległa do prostej $k$ ma równanie',
   opcje={'A': '$y=\\dfrac32x-10$', 'B': '$y=-\\dfrac32x+8$', 'C': '$y=-\\dfrac23x+3$', 'D': '$y=\\dfrac23x-5$'}, poprawna='C',
   bledy={'A': 'To równanie prostej prostopadłej do $k$, przechodzącej przez punkt $P$.', 'B': 'Współczynnik kierunkowy prostej równoległej się nie zmienia. Pozostaje $-\\frac23$.', 'D': 'Proste równoległe mają ten sam współczynnik kierunkowy: $-\\frac23$, a nie $\\frac23$.'},
   hint=['Odczytaj współczynnik kierunkowy prostej $k$. Czy zmieni się dla prostej równoległej?', 'Wyraz wolny obliczysz, podstawiając współrzędne punktu $P$ do równania $y=-\\frac23x+b$.'],
   rozwiazanie='$y=-\\frac23x+b$, $-1=-\\frac23\\cdot6+b=-4+b$, więc $b=3$. $y=-\\frac23x+3$.')

tw('26', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest okrąg $\\mathcal{O}$ o środku $S=(3,-5)$ i promieniu $4$.\n\n' + WYB + '\n\nOkrąg $\\mathcal{O}$ jest określony równaniem',
   opcje={'A': '$(x-3)^2+(y+5)^2=4$', 'B': '$(x-3)^2+(y+5)^2=16$', 'C': '$(x+3)^2+(y-5)^2=4$', 'D': '$(x+3)^2+(y-5)^2=16$'}, poprawna='B',
   bledy={'A': 'Środek się zgadza, ale po prawej stronie powinien stać kwadrat promienia: $4^2=16$.', 'C': 'Środkiem tego okręgu jest $(-3,5)$, a po prawej stronie powinien stać kwadrat promienia.', 'D': 'Ten okrąg ma środek $(-3,5)$. We wzorze odejmujemy współrzędne środka: $y-(-5)=y+5$.'},
   hint=['Przypomnij sobie równanie okręgu o środku $(a,b)$ i promieniu $r$.', 'Podstaw $a=3$, $b=-5$, $r=4$. Co powstaje z wyrażenia $y-(-5)$?'],
   rozwiazanie='$(x-3)^2+(y-(-5))^2=4^2$, czyli $(x-3)^2+(y+5)^2=16$.')

tw('27', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ proste o równaniach:\n\n• $y=2x+6$\n\n• $y=-2x+6$\n\n• $y=-2$\n\nprzecinają się w punktach, które są wierzchołkami trójkąta $KLM$.\n\n**Dokończ zdanie tak, aby było prawdziwe. Wybierz odpowiedź A albo B oraz jej uzasadnienie 1., 2. albo 3.**\n\nTrójkąt $KLM$ jest\n\n**A.** równoramienny,\n\n**B.** prostokątny,\n\nponieważ\n\n**1.** oś $Ox$ jest równoległa do jednego z boków tego trójkąta.\n\n**2.** dwie z tych prostych są prostopadłe.\n\n**3.** oś $Oy$ jest osią symetrii tego trójkąta.',
   luki=[luka('Litera (A albo B):', 'A', 'A', 'a'), luka('Numer (1, 2 albo 3):', '3', '3', '3.')],
   schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: A3.'}],
   bledy_luk={'1': {'B': 'Współczynniki kierunkowe prostych to $2$, $-2$ i $0$. Iloczyn żadnych dwóch z nich nie jest równy $-1$, więc w trójkącie nie ma kąta prostego.'},
              '2': {'1': 'Oś $Ox$ rzeczywiście jest równoległa do boku leżącego na prostej $y=-2$, ale z tego nie wynika, że trójkąt jest równoramienny.', '2': 'Iloczyn współczynników $2$ i $-2$ jest równy $-4$, a nie $-1$, więc te proste nie są prostopadłe.'}},
   hint=['Oblicz współrzędne wierzchołków trójkąta i zaznacz je w układzie.', 'Porównaj położenie dwóch wierzchołków leżących na prostej $y=-2$. Dopiero potem wybierz uzasadnienie.'],
   rozwiazanie='Wierzchołki: $(0,6)$, $(-4,-2)$, $(4,-2)$. Dwa ostatnie są symetryczne względem osi $Oy$, a pierwszy na niej leży, więc oś $Oy$ jest osią symetrii trójkąta. Trójkąt jest równoramienny. Odpowiedź A3.')

tw('28', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ punkt $A=(-1,5)$ jest wierzchołkiem równoległoboku $ABCD$. Punkt $S=(1,-1)$ jest środkiem symetrii tego równoległoboku.\n\n' + WYB + '\n\nDługość przekątnej $AC$ równoległoboku $ABCD$ jest równa',
   opcje={'A': '$4\\sqrt{10}$', 'B': '$2\\sqrt{10}$', 'C': '$8$', 'D': '$4$'}, poprawna='A',
   bledy={'B': 'To długość odcinka $AS$, czyli połowa przekątnej.', 'C': 'Tak wychodzi po dodaniu współrzędnych zamiast odjęcia. Różnice to $1-(-1)=2$ oraz $-1-5=-6$.', 'D': 'Sprawdź różnice współrzędnych: $1-(-1)=2$ oraz $-1-5=-6$. Pamiętaj też, że $AS$ to połowa przekątnej.'},
   hint=['W którym punkcie przekątnej $AC$ leży środek symetrii równoległoboku?', 'Oblicz odległość punktów $A$ i $S$. Jaką częścią przekątnej jest odcinek $AS$?'],
   rozwiazanie='$|AS|=\\sqrt{2^2+(-6)^2}=\\sqrt{40}=2\\sqrt{10}$. Punkt $S$ jest środkiem przekątnej, więc $|AC|=4\\sqrt{10}$.')

W29 = 'W graniastosłupie prawidłowym sześciokątnym krawędź podstawy ma długość równą $4$, a krawędź boczna ma długość równą $6$.'
tw('29.1', 1, WYB + '\n\nPole powierzchni całkowitej tego graniastosłupa jest równe', wstep=W29,
   opcje={'A': '$144+8\\sqrt3$', 'B': '$144+24\\sqrt3$', 'C': '$144+48\\sqrt3$', 'D': '$144+96\\sqrt3$'}, poprawna='C',
   bledy={'A': 'Sześciokąt foremny składa się z sześciu trójkątów równobocznych, a nie z jednego. Pole jednego to $4\\sqrt3$.', 'B': 'Graniastosłup ma dwie podstawy, a $24\\sqrt3$ to pole jednej.', 'D': 'Pole trójkąta równobocznego o boku $4$ to $\\frac{16\\sqrt3}4=4\\sqrt3$. Dwie podstawy to dwanaście takich trójkątów.'},
   hint=['Jakim wielokątem jest każda ściana boczna i ile jest takich ścian?', 'Podziel podstawę na trójkąty równoboczne o boku $4$. Pamiętaj, że podstawy są dwie.'],
   rozwiazanie='Ściany boczne: $6\\cdot4\\cdot6=144$. Podstawa: $6\\cdot\\frac{4^2\\sqrt3}4=24\\sqrt3$. Razem: $144+48\\sqrt3$.')
tw('29.2', 1, '**Oblicz cosinus kąta nachylenia dłuższej przekątnej tego graniastosłupa do płaszczyzny podstawy graniastosłupa. Zapisz obliczenia.**', wstep=W29,
   schemat=[{'pkt': 1, 'kryterium': 'Poprawna metoda i wynik: $\\frac45$.'}], odpowiedz='$\\frac45$',
   hint=['Jaki odcinek podstawy jest rzutem dłuższej przekątnej graniastosłupa? Podziel sześciokąt na trójkąty równoboczne.', 'Rzut, krawędź boczna i przekątna graniastosłupa tworzą trójkąt prostokątny. Oblicz jego przeciwprostokątną.'],
   rozwiazanie='Dłuższa przekątna podstawy: $2\\cdot4=8$. Dłuższa przekątna graniastosłupa: $\\sqrt{8^2+6^2}=10$. $\\cos\\alpha=\\frac8{10}=\\frac45$.')

tw('30', 1, WYB + '\n\nWszystkich liczb naturalnych pięciocyfrowych, w których zapisie dziesiętnym cyfry się **nie powtarzają**, jest',
   opcje={'A': '$9\\cdot9\\cdot8\\cdot7\\cdot6$', 'B': '$10\\cdot9\\cdot8\\cdot7\\cdot6$', 'C': '$9\\cdot9\\cdot9\\cdot9\\cdot9$', 'D': '$9\\cdot10\\cdot10\\cdot10\\cdot10$'}, poprawna='A',
   bledy={'B': 'Pierwszą cyfrą nie może być $0$, więc możliwości jest $9$, a nie $10$.', 'C': 'Z każdą kolejną cyfrą wybór się zmniejsza, bo wykorzystanych cyfr nie wolno powtórzyć.', 'D': 'To liczba wszystkich liczb pięciocyfrowych, także tych z powtarzającymi się cyframi.'},
   hint=['Ustal liczbę możliwości dla kolejnych cyfr, zaczynając od pierwszej.', 'Dlaczego na pierwszym i na drugim miejscu jest tyle samo możliwości? Zastanów się nad rolą zera.'],
   rozwiazanie='Pierwsza cyfra: $9$ możliwości (bez zera). Druga: $9$ (dowolna oprócz pierwszej). Trzecia: $8$, czwarta: $7$, piąta: $6$. Razem $9\\cdot9\\cdot8\\cdot7\\cdot6$.')

tw('31', 2, 'Ze zbioru siedmiu liczb $\\{1,2,3,4,5,6,7\\}$ losujemy bez zwracania kolejno dwa razy po jednej liczbie.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że obie wylosowane liczby są parzyste. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P(A)=\\frac6{42}=\\frac17$.'},
            {'pkt': 1, 'kryterium': 'Liczba wszystkich zdarzeń elementarnych $|\\Omega|=7\\cdot6$ (albo ich wypisanie, tabela, pełne drzewo), albo wszystkie zdarzenia sprzyjające i żadne niewłaściwe, albo $|A|=6$, albo sam zapis $P(A)=\\frac6{42}$.'}],
   uwagi=['Same liczby $6$ i $42$ bez wyjaśnienia ich znaczenia: $0$ pkt.'], odpowiedz='$P(A)=\\frac17$',
   hint=['Ile liczb zostaje w zbiorze po pierwszym losowaniu?', 'Wypisz liczby parzyste i policz, na ile sposobów można wylosować kolejno dwie różne.'],
   rozwiazanie='$|\\Omega|=7\\cdot6=42$. Parzyste są $2,4,6$, więc $|A|=3\\cdot2=6$. $P(A)=\\frac6{42}=\\frac17$.')

tw('32', 1, 'Na diagramie przedstawiono rozkład wartości zakupów stu klientów pewnego sklepu w ciągu jednego dnia.\n\n' + WYB + '\n\nŚrednia wartość zakupów jednego klienta w tym dniu jest równa', rysunek=fig32(),
   opcje={'A': '$128{,}57$ zł', 'B': '$100$ zł', 'C': '$80$ zł', 'D': '$88{,}40$ zł'}, poprawna='D',
   bledy={'A': 'To w przybliżeniu średnia siedmiu kwot podpisanych pod słupkami. Trzeba uwzględnić, ilu klientów wydało każdą z nich.', 'B': 'To jedna z kwot na diagramie. Średnią oblicza się z wartości zakupów wszystkich klientów.', 'C': 'To mediana. Średnią obliczamy, dzieląc sumę wartości wszystkich zakupów przez liczbę klientów.'},
   hint=['Ile razem wydali klienci, których opisuje pierwszy słupek? Podobnie oblicz kwoty dla pozostałych.', 'Dodaj siedem otrzymanych kwot i podziel przez liczbę wszystkich klientów.'],
   rozwiazanie='Suma: $240+1500+1600+1800+1500+1600+600=8840$ zł. Średnia: $\\frac{8840}{100}=88{,}40$ zł.')

tw('33', 4, 'Pracownia wykonuje lampy, które sprzedaje po $126$ złotych za sztukę. Właścicielka, na podstawie analizy rzeczywistych wpływów i wydatków, stwierdziła, że:\n\n• przychód $P$ (w złotych) ze sprzedaży $x$ lamp można opisać funkcją $P(x)=126x$\n\n• koszt $K$ (w złotych) produkcji $x$ lamp dziennie można opisać funkcją $K(x)=2x^2+6x+350$\n\nDziennie w pracowni można wykonać co najwyżej $45$ lamp.\n\n**Oblicz, ile lamp powinna dziennie sprzedawać pracownia, aby zysk ze sprzedaży lamp wykonanych w ciągu jednego dnia był możliwie największy. Oblicz ten największy zysk. Zapisz obliczenia.**\n\n*Wskazówka: przyjmij, że zysk jest różnicą przychodu i kosztów.*',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $30$ lamp, $1450$ zł.'}, {'pkt': 3, 'kryterium': 'Obliczenie liczby lamp, przy której zysk jest największy: $30$.'},
            {'pkt': 2, 'kryterium': 'Poprawny wzór funkcji zysku: $Z(x)=-2x^2+120x-350$.'}, {'pkt': 1, 'kryterium': 'Zapisanie zysku w postaci $Z(x)=P(x)-K(x)$.'}],
   uwagi=['Wzór funkcji zysku i samo $Z(30)=1450$ bez uzasadnienia, że to wartość największa: $3$ pkt.'], odpowiedz='$30$ lamp, zysk $1450$ zł',
   hint=['Zapisz zysk jako funkcję liczby lamp. Koszt odejmij w nawiasie.', 'Otrzymasz funkcję kwadratową. W którym punkcie paraboli o ramionach skierowanych w dół wartość jest największa i czy ten argument spełnia warunki zadania?'],
   rozwiazanie='$Z(x)=126x-(2x^2+6x+350)=-2x^2+120x-350$ dla liczb całkowitych $0\\le x\\le45$. Ramiona paraboli są skierowane w dół, a $x_w=\\frac{-120}{-4}=30$ należy do dziedziny. $Z(30)=-1800+3600-350=1450$. Pracownia powinna sprzedawać $30$ lamp, a największy zysk to $1450$ zł.')

# ---------- kontrola rachunków ----------
near = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
r2, r3 = 2 ** .5, 3 ** .5
assert all((abs(x - 4) > 2) == (x < 2 or x > 6) for x in range(-20, 20)) and near(5 * 12 ** .5 - 75 ** .5, 5 * r3) and near(2 * r3 - 5 * r3, -3 * r3) and near(-2 * math.log(2, 8), -2 / 3)
assert all((5 * n ** 3 + 20 * n * n + 15 * n) % 10 == 0 and 5 * n ** 3 + 20 * n * n + 15 * n == 5 * n * (n + 1) * (n + 3) for n in range(1, 200))
assert Fr(1, 5) / Fr(-1, 5) ** -3 * 125 == Fr(-1, 5) and near((5 - r2) ** 2, (r2 - 5) ** 2) and near((5 - r2) ** 2, 27 - 10 * r2) and 23 + 23 == 46
for x in (Fr(5), Fr(-2, 3)): assert 1 / (3 * x) - 2 * x == (1 - 6 * x * x) / (3 * x)
assert [x for x in range(-50, 51) if x * x != 16 and (x * x + 4 * x) * (x * x + 9) == 0] == [0] and all(2 * x ** 3 + 5 * x * x - 8 * x - 20 == 0 for x in (Fr(-5, 2), Fr(-2), Fr(2)))
x, y = 5, -3; assert (x + y, 2 * x - y) == (2, 13) and (x - y, 2 * x + 3 * y, 3 * x + y) == (8, 1, 12) and (x + 2 * y, -x + y, x - 3 * y) == (-1, -8, 14)
assert 2 * 3 - 6 == 0 and 2 * -1 - 6 == -8 and 3 * -1 - 5 == -8 and Fr(2 - 8, 6) == -1 and Fr(2 + 8, 6) == Fr(5, 3) and (5 + 7) ** 2 == 144 == (-19 + 7) ** 2
def fval(L, x):
    for K in L:
        for (a, b), (c, d) in zip(K, K[1:]):
            if a <= x <= c: return b + Fr(d - b) * Fr(x - a) / (c - a)
S14 = [Fr(i, 10) for i in range(-70, 71) if fval(F14, Fr(i, 10)) is not None]
assert [x for x in S14 if fval(F14, x) < 1] == [x for x in S14 if x <= -5 or -1 < x <= 4 or 5 <= x < 6] and fval(F14, 0) == 0
assert 2 - 4 - 1 == -3 == -2 + 4 - 5 and 9 - 18 + 12 == 3 and (-1) ** 6 * Fr(8, 2) == 4
a = [-162 * Fr(-1, 3) ** i for i in range(2026)]; assert a[2025] > 0 and a[1] == 54 and a[2] == -18 and a[2] - a[1] == -72
c = [9 - 18, 18, 27 + 18]; assert c[1] - c[0] == c[2] - c[1] == 27
assert Fr(40, 49) + Fr(9, 49) == 1 and near(20 * (162 / 18) ** .5, 60) and near(math.radians(45) * 4, math.pi) and near(math.pi * 16 / 8, 2 * math.pi)
h = 6 * math.sin(math.pi / 4); assert near((4 + 4 + 2 * h) / 2 * h, 18 + 12 * r2) and all(v * 6 + b == -1 for v, b in ((Fr(-2, 3), 3), (Fr(2, 3), -5), (Fr(-3, 2), 8), (Fr(3, 2), -10)))
assert 2 * -4 + 6 == -2 == -2 * 4 + 6 and near(math.dist((0, 6), (-4, -2)), math.dist((0, 6), (4, -2))) and 80 + 80 != 64 and near(2 * math.dist((-1, 5), (1, -1)), 4 * 10 ** .5)
assert 6 * 4 * 6 == 144 and near(12 * 16 * r3 / 4, 48 * r3) and math.hypot(8, 6) == 10
assert sum(len(set(str(n))) == 5 for n in range(10000, 100000)) == 9 * 9 * 8 * 7 * 6
om = list(permutations(range(1, 8), 2)); assert Fr(sum(p % 2 == 0 == q % 2 for p, q in om), len(om)) == Fr(1, 7)
assert sum(n for _, n in ZAKUPY) == 100 and sum(z * n for z, n in ZAKUPY) == 8840 and round(sum(z for z, _ in ZAKUPY) / 7, 2) == 128.57 and median([z for z, n in ZAKUPY for _ in range(n)]) == 80
Z = lambda x: 126 * x - (2 * x * x + 6 * x + 350); assert max(range(46), key=Z) == 30 and Z(30) == 1450 and Z(0) == -350 and Z(45) == 1000
B = {z['nr']: z for z in A.B}
assert set(A.orig) - {'14.3', '23'} == set(B) and all(z['pkt'] == A.orig[n]['pkt'] for n, z in B.items())

A.zapisz()
