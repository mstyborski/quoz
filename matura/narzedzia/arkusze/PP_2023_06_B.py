#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza CKE PP czerwiec 2023 → dopisywane do PP-2023-06.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from fractions import Fraction as Fr
from itertools import permutations
from wspolne import Blizniaki, luka, WYB, PF
from rysunki import Svg, Graph, SHADE, INK, arrow_defs

A = Blizniaki('PP-2023-06', 'matura PP, czerwiec 2023', dop='matury PP, czerwiec 2023')
tw = A.tw
r2, r3 = 2 ** .5, 3 ** .5
Z = '**Zapisz obliczenia.**'


# ---------- rysunki ----------
F13 = [[(-4, 2), (-3, 2), (-2, 4), (-1, 4)], [(1, -4), (3, -4), (4, -2), (6, -2)]]
def fig13():
    g = Graph(-5, 7, -5, 5, u=22)
    for L in F13:
        for p, q in zip(L, L[1:]): g.seg(p, q)
        g.pt(L[0], True); g.pt(L[-1], True)
    g.text(g.P(3.2, 3.2), 'y = f(x)')
    return g.svg()


def fig14(a, p):
    """Szkic paraboli y = a(x − p)² + q przechodzącej przez (0, 1); na osiach tylko jedynki."""
    q = 1 - a * p * p; s = Svg(130, 120, 11); u = 13; X, Y = (lambda x: 62 + x * u), (lambda y: 62 - y * u); s.add(arrow_defs())
    s.add(f'<line x1="6" y1="62" x2="122" y2="62" stroke="{INK}" stroke-width="1.1" marker-end="url(#ar)"/><line x1="62" y1="116" x2="62" y2="8" stroke="{INK}" stroke-width="1.1" marker-end="url(#ar)"/>')
    s.poly([(X(p + i / 10), Y(a * (i / 10) ** 2 + q)) for i in range(-60, 61) if 6 < Y(a * (i / 10) ** 2 + q) < 116], close=False, w=1.8)
    s.line((75, 59), (75, 65), w=1); s.line((59, 49), (65, 49), w=1)
    s.text((76, 76), '1', italic=False); s.text((55, 53), '1', italic=False); s.text((118, 76), 'x'); s.text((71, 16), 'y')
    return s.svg()


def fig20():
    s = Svg(250, 158); c = 195; h = c / (1 + 1 / r3); A_, B, C = (28, 136), (28 + c, 136), (28 + h / r3, 136 - h)
    s.angle(A_, B, C, r=30, label='60°', lr=18); s.angle(B, C, A_, r=34, label='45°', lr=22); s.angle(C, A_, B, r=28, label='75°', lr=17); s.poly([A_, B, C])
    for p, n in (((A_[0] + h / r3 / 2 - 11, 136 - h / 2), 'a'), (((B[0] + C[0]) / 2 + 10, 136 - h / 2 - 5), 'b'), ((28 + c / 2, 153), 'c')): s.text(p, n)
    return s.svg()


def fig21():
    k = 23; ab, ad = 35 ** .5 * k, 14 ** .5 * k; s = Svg(235, 230); A_ = (40, 140); B = (40 + ab, 140); D = (40, 140 - ad); S = (40 + ab / 2, 140)
    C = (B[0] + 5 / 7 * (D[0] - B[0]), B[1] + 5 / 7 * (D[1] - B[1])); e = ((B[0] - D[0]) / 7, (B[1] - D[1]) / 7)
    s.circle(S, ab / 2); s.line((40, 24), (40, 215)); s.line((D[0] - e[0] * .9, D[1] - e[1] * .9), (B[0] + e[0] * 1.3, B[1] + e[1] * 1.3)); s.line(A_, B)
    for p in (A_, B, C, D, S): s.dot(p, r=2.2)
    m = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    for p, n, x, y, it in ((A_, 'A', -11, 5, 1), (B, 'B', 9, -7, 1), (C, 'C', 6, -9, 1), (D, 'D', -12, 6, 1), (S, 'S', 0, 17, 1), (m(C, D), '2', 6, -7, 0), (m(B, C), '5', 5, -8, 0), ((40, 210), 'k', -9, 0, 1), ((B[0] + e[0], B[1] + e[1]), 'l', -2, 17, 1)):
        s.text((p[0] + x, p[1] + y), n, italic=bool(it))
    return s.svg()


def fig22():
    s = Svg(260, 140); A_, B, C, D = (22, 118), (236, 118), (163, 28), (56, 28); E = (D[0] + (B[0] - D[0]) / 3, D[1] + (B[1] - D[1]) / 3)
    s.poly([A_, B, C, D]); s.line(A_, C); s.line(B, D)
    for p, n, u, v in ((A_, 'A', -9, 13), (B, 'B', 9, 13), (C, 'C', 6, -6), (D, 'D', -5, -6), (E, 'E', 1, 19)): s.text((p[0] + u, p[1] + v), n)
    return s.svg()


def _prz(p, q, u, v):
    d1, d2 = (q[0] - p[0], q[1] - p[1]), (v[0] - u[0], v[1] - u[1]); k = ((u[0] - p[0]) * d2[1] - (u[1] - p[1]) * d2[0]) / (d1[0] * d2[1] - d1[1] * d2[0])
    return p[0] + k * d1[0], p[1] + k * d1[1]
def fig23():
    s = Svg(220, 218); S, r = (110, 108), 84; P = lambda a: (S[0] + r * math.cos(math.radians(a)), S[1] - r * math.sin(math.radians(a)))
    A_, B, C, D = P(245), P(295), P(45), P(135); s.circle(S, r)
    s.angle(D, A_, B, r=40, label='25°', lr=54); s.angle(B, C, D, r=40, label='45°', lr=28)
    s.line(A_, C); s.line(B, D); s.line(A_, D); s.line(B, C); K = _prz(A_, C, B, D)
    for p, n, u, v in ((A_, 'A', -5, 16), (B, 'B', 5, 16), (C, 'C', 9, -3), (D, 'D', -9, -3), (K, 'K', -13, 6)): s.text((p[0] + u, p[1] + v), n)
    return s.svg()


def fig25():
    s = Svg(270, 124); k = 16; h = 3 * r3 * k; d = 3 * k; w = 8 * r2 * k; A_, B = (22, 102), (22 + w, 102); D, C = (22 + d, 102 - h), (22 + w + d, 102 - h)
    s.angle(B, A_, C, r=24, label='120°', lr=13); s.poly([A_, B, C, D])
    for p, n, u, v, it in ((A_, 'A', -8, 14, 1), (B, 'B', 4, 17, 1), (C, 'C', 9, -3, 1), (D, 'D', -8, -4, 1), ((22 + d / 2, 102 - h / 2), '6', -11, 0, 0)): s.text((p[0] + u, p[1] + v), n, italic=bool(it))
    return s.svg()


def fig30():
    s = Svg(210, 298); k = 14.5; H = 8 * r3; kat = dict(zip('ABCDEF', (-112, -52, 8, 68, 128, 188)))
    P = lambda n, z=0: (102 + 4 * k * math.cos(math.radians(kat[n])), 251 - 4 * k * .5 * math.sin(math.radians(kat[n])) - z * k)
    T = lambda n: P(n, H)
    s.angle(P('A'), P('D'), T('D'), r=44, label='60°', lr=30)
    for u, v in ('FA', 'AB', 'BC'): s.line(P(u), P(v))
    for u, v in ('CD', 'DE', 'EF'): s.line(P(u), P(v), dash=True)
    s.poly([T(n) for n in 'ABCDEF'])
    for n in 'FABC': s.line(P(n), T(n))
    for n in 'DE': s.line(P(n), T(n), dash=True)
    s.line(P('A'), P('D'), w=1.1); s.line(P('A'), T('D'))
    for n, u, v in (('A', -5, 17), ('B', 4, 17), ('C', 11, 7), ('D', 10, -1), ('E', -10, 0), ('F', -10, 7)): p = P(n); s.text((p[0] + u, p[1] + v), n)
    for n, u, v in (('A', 1, -7), ('B', 11, 15), ('C', 12, 3), ('D', 7, -6), ('E', -5, -7), ('F', -11, 3)): p = T(n); s.text((p[0] + u, p[1] + v), n + '′')
    p, q = P('B'), P('C'); s.text(((p[0] + q[0]) / 2 + 9, (p[1] + q[1]) / 2 + 12), '4', italic=False)
    return s.svg()


def fig33():
    s = Svg(330, 152); P = lambda x, y: (52 + x * .86, 112 - y * .95); A_, B, D, C = P(0, 0), P(300, 0), P(40, 80), P(100, 80); y = 48; E, F = P(y / 2, y), P(300 - 2.5 * y, y)
    s.poly([P(y / 2, 0), P(300 - 2.5 * y, 0), F, E], fill=SHADE); s.poly([A_, B, C, D]); s.add(arrow_defs())
    s.line((14, D[1]), D, dash=True, w=1); s.line((14, 112), A_, dash=True, w=1); s.line((24, D[1]), (24, 112), w=1)
    for a, b in (((24, D[1]), 1), ((24, 112), -1)): s.poly([a, (a[0] - 3, a[1] + 7 * b), (a[0] + 3, a[1] + 7 * b)], fill=INK, w=.5)
    for p, n, u, v, it in ((A_, 'A', -5, 16, 1), (B, 'B', 4, 16, 1), (C, 'C', 5, -5, 1), (D, 'D', -4, -5, 1), (E, 'E', -10, 1, 1), (F, 'F', 9, -4, 1), (P(70, 80), '60 cm', 0, -8, 0), (P(150, 0), '300 cm', 0, 17, 0), ((38, 78), '80 cm', 10, 0, 0), (((E[0] + F[0]) / 2, 93), 'baner', 0, 0, 0)):
        s.text((p[0] + u, p[1] + v), n, italic=bool(it), size=None if it else 12)
    return s.svg()


# ---------- zadania ----------
tw('1', 1, WYB + '\n\nWszystkich liczb całkowitych **dodatnich** spełniających nierówność $|x-4|\\lt12$ jest',
   opcje={'A': '$7$', 'B': '$15$', 'C': '$16$', 'D': '$23$'}, poprawna='B',
   bledy={'A': 'Tyle jest rozwiązań całkowitych ujemnych: od $-7$ do $-1$.', 'C': 'Liczba $16$ nie spełnia nierówności: $|16-4|=12$, a nierówność jest ostra.', 'D': 'To liczba wszystkich rozwiązań całkowitych. Pytanie dotyczy tylko liczb dodatnich.'},
   hint=['Które liczby leżą na osi w odległości mniejszej niż $12$ od liczby $4$?', 'Zapisz rozwiązanie jako przedział i zostaw w nim tylko liczby całkowite większe od zera.'],
   rozwiazanie='$-12\\lt x-4\\lt12$, czyli $-8\\lt x\\lt16$. Dodatnie liczby całkowite to $1,2,\\dots,15$, jest ich $15$.')

tw('2', 1, WYB + '\n\nDla każdej dodatniej liczby rzeczywistej $x$ iloczyn $\\sqrt x\\cdot\\sqrt[3]{x^2}\\cdot\\sqrt[6]{x^5}$ jest równy',
   opcje={'A': '$x$', 'B': '$\\sqrt[11]{x^8}$', 'C': '$x^2$', 'D': '$\\sqrt[18]{x^5}$'}, poprawna='C',
   bledy={'A': 'Suma wykładników $\\frac12+\\frac23+\\frac56$ jest większa od $1$. Sprowadź ułamki do mianownika $6$.', 'B': 'Stopni pierwiastków się nie dodaje. Zapisz pierwiastki jako potęgi o wykładnikach ułamkowych.', 'D': 'Wykładniki zostały pomnożone. Przy mnożeniu potęg o tej samej podstawie wykładniki się dodaje.'},
   hint=['Jak zapisać $\\sqrt[3]{x^2}$ w postaci potęgi liczby $x$?', 'Wykładniki to $\\frac12$, $\\frac23$ i $\\frac56$. Sprowadź je do wspólnego mianownika i dodaj.'],
   rozwiazanie='$x^{\\frac12}\\cdot x^{\\frac23}\\cdot x^{\\frac56}=x^{\\frac{3+4+5}6}=x^2$.')

tw('3', 2, '**Wykaż, że dla każdej liczby całkowitej $k$ reszta z dzielenia liczby $36k^2+6k-5$ przez $6$ jest równa $1$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Postać $6\\cdot(6k^2+k-1)+1$ oraz zapisanie, że $6k^2+k-1$ jest liczbą całkowitą.'}, {'pkt': 1, 'kryterium': 'Przekształcenie wyrażenia do postaci $6\\cdot(6k^2+k-1)+1$.'}],
   uwagi=['Sprawdzenie tezy dla wybranych wartości $k$: $0$ pkt.'], odpowiedz='dowód',
   hint=['Dąż do postaci $6\\cdot(\\text{liczba całkowita})+1$. Jak rozpisać $-5$, aby pojawiła się jedynka?', 'Zapisz $-5=-6+1$ i wyłącz $6$ przed nawias z pierwszych trzech składników.'],
   rozwiazanie='$36k^2+6k-5=36k^2+6k-6+1=6(6k^2+k-1)+1$. Liczba $6k^2+k-1$ jest całkowita, a $0\\le1\\lt6$, więc reszta z dzielenia przez $6$ jest równa $1$.')

tw('4', 1, 'Pani Zofia wpłaciła $40\\,000$ zł na lokatę dwuletnią. Po każdym rocznym okresie oszczędzania bank dolicza odsetki w wysokości $6\\%$ od kwoty bieżącego kapitału znajdującego się na lokacie.\n\n' + WYB + '\n\nPo dwóch latach oszczędzania łączna wartość doliczonych odsetek na tej lokacie (bez uwzględniania podatków) jest równa',
   opcje={'A': '$4944$ zł', 'B': '$4800$ zł', 'C': '$2544$ zł', 'D': '$2400$ zł'}, poprawna='A',
   bledy={'B': 'W drugim roku odsetki nalicza się także od odsetek dopisanych po pierwszym roku.', 'C': 'To odsetki tylko za drugi rok.', 'D': 'To odsetki tylko za pierwszy rok.'},
   hint=['Od jakiej kwoty bank naliczy odsetki po drugim roku?', 'Możesz obliczyć odsetki osobno za każdy rok i je dodać albo obliczyć $40\\,000\\cdot1{,}06^2$ i odjąć wpłatę.'],
   rozwiazanie='$40\\,000\\cdot1{,}06^2=44\\,944$ zł, a odsetki to $44\\,944-40\\,000=4944$ zł.')

tw('5', 1, WYB + '\n\nLiczba $\\log_3\\left(\\dfrac19\\right)+\\log_381$ jest równa',
   opcje={'A': '$(-2)$', 'B': '$2$', 'C': '$6$', 'D': '$9$'}, poprawna='B',
   bledy={'A': 'To tylko $\\log_3\\frac19$. Trzeba dodać $\\log_381=4$.', 'C': '$\\log_3\\frac19=-2$. Znak minus zmienia wynik dodawania.', 'D': 'To iloczyn $\\frac19\\cdot81$. Trzeba jeszcze obliczyć jego logarytm.'},
   hint=['Zapisz $\\frac19$ i $81$ jako potęgi trójki.', 'Logarytm to wykładnik. Odczytaj oba wykładniki i je dodaj.'], rozwiazanie='$\\log_3\\frac19=-2$, $\\log_381=4$. Suma: $-2+4=2$.')

tw('6', 1, WYB + '\n\nLiczba $(2+\\sqrt3)^2-(2-\\sqrt3)^2$ jest równa',
   opcje={'A': '$0$', 'B': '$14$', 'C': '$4+2\\sqrt3$', 'D': '$8\\sqrt3$'}, poprawna='D',
   bledy={'A': 'Oba nawiasy są dodatnie i różne, więc ich kwadraty nie są równe.', 'B': 'To suma kwadratów. Przy odejmowaniu nawiasu zmieniają się znaki wszystkich jego składników.', 'C': 'Suma nawiasów to $4$, a różnica $2\\sqrt3$. We wzorze na różnicę kwadratów te liczby się mnoży.'},
   hint=['Podnieś oba nawiasy do kwadratu. Które składniki się zredukują?', 'Pamiętaj o podwojonym iloczynie $2\\cdot2\\cdot\\sqrt3$ i o zmianie znaków po odjęciu nawiasu.'], rozwiazanie='$(7+4\\sqrt3)-(7-4\\sqrt3)=8\\sqrt3$.')

tw('7', 1, WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od $0$ i $-3$ wyrażenie $\\dfrac{x^2-2x}{(x+3)^2}\\cdot\\dfrac{x+3}x$ jest równe',
   opcje={'A': '$\\dfrac{x-2}{x+3}$', 'B': '$\\dfrac{x^2-2}{x+3}$', 'C': '$\\dfrac{x-2}3$', 'D': '$\\dfrac{x^2}{(x+3)^2}$'}, poprawna='A',
   bledy={'B': 'Przez $x$ trzeba podzielić cały licznik $x^2-2x$, a więc oba jego składniki.', 'C': 'Skraca się jeden cały czynnik $x+3$ z kwadratu, a drugi zostaje w mianowniku.', 'D': 'Po zapisaniu licznika jako $x(x-2)$ skracają się $x$ oraz jeden czynnik $x+3$.'},
   hint=['Które z wyrażeń można rozłożyć na czynniki?', 'Zapisz $x^2-2x=x(x-2)$ i poszukaj czynników, które powtarzają się w liczniku i mianowniku.'], rozwiazanie='$\\frac{x(x-2)}{(x+3)^2}\\cdot\\frac{x+3}x=\\frac{x-2}{x+3}$.')

tw('8', 2, '**Rozwiąż nierówność**\n$$x(3x+2)\\le7x.$$\n' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i zbiór rozwiązań: $\\left[0,\\frac53\\right]$, także zaznaczony na osi z poprawnymi końcami.'}, {'pkt': 1, 'kryterium': 'Pierwiastki trójmianu $3x^2-5x$: $0$ i $\\frac53$, albo poprawne rozwiązanie dwóch z trzech przypadków przy rozważaniu znaku $x$.'}],
   uwagi=['Błąd rachunkowy w pierwiastkach (ale dwa różne pierwiastki) i konsekwentny zapis zbioru rozwiązań: $1$ pkt.'], odpowiedz='$x\\in\\left[0,\\frac53\\right]$',
   hint=['Przenieś $7x$ na lewą stronę i uporządkuj trójmian.', 'Wyłącz $x$ przed nawias, znajdź miejsca zerowe i zdecyduj, czy należą one do zbioru rozwiązań.'],
   rozwiazanie='$3x^2+2x-7x\\le0$, $3x^2-5x\\le0$, $x(3x-5)\\le0$. Pierwiastki: $0$ i $\\frac53$, ramiona paraboli skierowane w górę, więc $x\\in\\left[0,\\frac53\\right]$.')

tw('9', 3, '**Rozwiąż równanie**\n$$x^3-5x^2-4x+20=0.$$\n' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-2$, $2$, $5$.'},
            {'pkt': 2, 'kryterium': 'Rozkład na iloczyn wielomianów stopnia co najwyżej drugiego i rozwiązanie jednego z równań, albo rozkład na czynniki liniowe, albo znalezienie pierwiastka i podzielenie wielomianu przez odpowiedni dwumian.'},
            {'pkt': 1, 'kryterium': 'Rozkład, np. $(x-5)(x^2-4)=0$, albo równania $x-5=0$, $x^2-4=0$, albo jedno rozwiązanie.'}],
   odpowiedz='$x=-2$, $x=2$, $x=5$', hint=['Wyłącz wspólny czynnik osobno z dwóch pierwszych i z dwóch ostatnich wyrazów.', 'Z ostatnich dwóch wyrazów wyłącz $-4$, aby otrzymać ten sam nawias co wcześniej.'],
   rozwiazanie='$x^2(x-5)-4(x-5)=0$, $(x-5)(x^2-4)=0$, $(x-5)(x-2)(x+2)=0$. Rozwiązania: $-2$, $2$, $5$.')

tw('10', 1, WYB + '\n\nRównanie\n$$\\frac{(x^2-4x)(x+4)}{x^2-16}=0$$\nw zbiorze liczb rzeczywistych ma dokładnie',
   opcje={'A': 'jedno rozwiązanie.', 'B': 'dwa rozwiązania.', 'C': 'trzy rozwiązania.', 'D': 'cztery rozwiązania.'}, poprawna='A',
   bledy={'B': 'Mianownik zeruje się dla dwóch liczb: $4$ i $-4$. Obie trzeba odrzucić.', 'C': 'To liczba miejsc zerowych licznika. Dwa z nich zerują także mianownik.', 'D': 'Rozwiązań szukamy wśród miejsc zerowych licznika: $0$, $4$, $-4$. Dwie z tych liczb zerują mianownik.'},
   hint=['Dla jakich $x$ wyrażenie po lewej stronie ma sens?', 'Ułamek jest równy zeru, gdy jego licznik jest zerem, a mianownik nie. Sprawdź każde miejsce zerowe licznika.'],
   rozwiazanie='Założenie: $x\\ne4$, $x\\ne-4$. Licznik zeruje się dla $x=0$, $x=4$, $x=-4$, ale tylko $0$ spełnia założenie. Równanie ma jedno rozwiązanie.')

tw('11', 1, WYB + '\n\nW kartezjańskim układzie współrzędnych $(x,y)$ wykresy funkcji liniowych $f(x)=(3m-4)x+2$ oraz $g(x)=2x$ nie mają punktów wspólnych dla',
   opcje={'A': '$m=-2$', 'B': '$m=1$', 'C': '$m=2$', 'D': '$m=3$'}, poprawna='C',
   bledy={'A': 'Dla $m=-2$ współczynnik kierunkowy jest równy $-10$, a powinien być równy $2$.', 'B': 'Dla $m=1$ współczynnik kierunkowy jest równy $-1$, a powinien być równy $2$.', 'D': 'Dla $m=3$ współczynnik kierunkowy jest równy $5$, a powinien być równy $2$.'},
   hint=['Jak muszą być położone względem siebie dwie proste, które nigdzie się nie przecinają?', 'Współczynnik przy $x$ musi być taki sam w obu wzorach. Sprawdź też wyrazy wolne.'], rozwiazanie='$3m-4=2$, więc $m=2$. Wyrazy wolne $2$ i $0$ są różne, więc proste są równoległe i nie pokrywają się.')

tw('12', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ prosta o równaniu $y=ax+b$ przechodzi przez punkty $A=(-2,5)$ oraz $B=(3,-1)$.\n\n' + WYB + '\n\nWspółczynnik $a$ w równaniu tej prostej jest równy',
   opcje={'A': '$(-6)$', 'B': '$\\left(-\\dfrac65\\right)$', 'C': '$\\left(-\\dfrac56\\right)$', 'D': '$\\dfrac65$'}, poprawna='B',
   bledy={'A': 'Różnica pierwszych współrzędnych to $3-(-2)=5$.', 'C': 'To odwrotność. W liczniku stoi różnica drugich współrzędnych, a w mianowniku pierwszych.', 'D': 'Od punktu $A$ do punktu $B$ prosta opada, więc współczynnik jest ujemny.'},
   hint=['O ile zmienia się $y$, gdy $x$ rośnie od $-2$ do $3$?', 'Podziel zmianę $y$ przez zmianę $x$. Zwróć uwagę na znak zmiany $y$.'], rozwiazanie='$a=\\frac{-1-5}{3-(-2)}=-\\frac65$.')

W13 = 'W kartezjańskim układzie współrzędnych $(x,y)$ narysowano wykres funkcji $y=f(x)$ (zobacz rysunek).'
tw('13.1', 2, '**Uzupełnij zdania.** Wpisz przy każdym z nich właściwą odpowiedź, wybraną spośród oznaczonych literami A–F.\n\n**A.** $(-4,-1)\\cup(1,6)$\n\n**B.** $[-4,-1]\\cup[1,6]$\n\n**C.** $(-4,6)$\n\n**D.** $(-4,-2)\\cup(2,4)$\n\n**E.** $[-4,4]$\n\n**F.** $[-4,-2]\\cup[2,4]$', wstep=W13, rysunek=fig13(),
   luki=[luka('Dziedziną funkcji $f$ jest zbiór', 'A', 'A', 'a'), luka('Zbiorem wartości funkcji $f$ jest zbiór', 'F', 'F', 'f')],
   schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: A oraz F.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
   bledy_luk={'1': {'B': 'Na końcach wykresu są niezamalowane kółka, więc argumenty $-4$, $-1$, $1$ i $6$ nie należą do dziedziny.', 'C': 'Dla argumentów od $-1$ do $1$ funkcja nie jest określona.', 'F': 'To zbiór wartości. Dziedzinę odczytujemy z osi $Ox$.'},
              '2': {'A': 'To dziedzina. Zbiór wartości odczytujemy z osi $Oy$.', 'D': 'Wartości $-4$, $-2$, $2$ i $4$ są przyjmowane na poziomych odcinkach, więc należą do zbioru.', 'E': 'Funkcja nie przyjmuje żadnej wartości między $-2$ a $2$.'}},
   hint=['Zrzutuj w myśli wykres na oś $Ox$, a potem na oś $Oy$. Ile części ma każdy z tych rzutów?', 'Niezamalowane kółko wyklucza argument. Wartość z końca może być jednak przyjmowana w innym punkcie poziomego odcinka.'],
   rozwiazanie='Dziedzina: $(-4,-1)\\cup(1,6)$, bo końce wykresu są niezamalowane (A). Wartości $-4$, $-2$, $2$, $4$ są przyjmowane na poziomych odcinkach, więc zbiór wartości to $[-4,-2]\\cup[2,4]$ (F).')
tw('13.2', 1, '**Zapisz zbiór wszystkich rozwiązań nierówności $f(x)\\gt2$.**', wstep=W13, rysunek=fig13(),
   luki=[luka('Zbiór rozwiązań:', '(−3,−1)', '(-3,-1)', '(-3;-1)')], schemat=[{'pkt': 1, 'kryterium': 'Poprawny zbiór: $(-3,-1)$.'}],
   bledy_luk={'1': {'[-3,-1)': '$f(-3)=2$, a nierówność jest ostra.', '(-3,-1]': 'Funkcja nie jest określona dla $x=-1$.', '[-3,-1]': 'Funkcja nie jest określona dla $x=-1$, a dla $x=-3$ ma wartość $2$, która nie jest większa od $2$.', '(-4,-1)': 'Dla $x\\in(-4,-3]$ wartość funkcji jest równa dokładnie $2$.', '(2,4]': 'To zbiór wartości, które są większe od $2$. Rozwiązania odczytujemy z osi $Ox$.'}},
   hint=['Narysuj w myśli prostą $y=2$. Która część wykresu leży nad nią?', 'Odczytaj argumenty tej części. Sprawdź osobno oba końce: jeden pod kątem wartości, drugi pod kątem dziedziny.'],
   rozwiazanie='Nad prostą $y=2$ wykres leży dla $x\\in(-3,-1)$. Dla $x=-3$ wartość jest równa $2$, a dla $x=-1$ funkcja nie jest określona.')

tw('14', 1, 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=ax^2+bx+1$, gdzie $a$ oraz $b$ są pewnymi liczbami rzeczywistymi, takimi, że $a\\gt0$ i $b\\gt0$. Na jednym z rysunków A–D przedstawiono fragment wykresu tej funkcji w kartezjańskim układzie współrzędnych $(x,y)$.\n\n' + WYB + '\n\nFragment wykresu funkcji $f$ przedstawiono na rysunku',
   opcje={'A': fig14(-.62, -2.2), 'B': fig14(.62, -2.2), 'C': fig14(-.62, 2.2), 'D': fig14(.62, 2.2)}, poprawna='B',
   bledy={'A': 'Dla $a\\gt0$ ramiona paraboli są skierowane w górę.', 'C': 'Dla $a\\gt0$ ramiona paraboli są skierowane w górę.', 'D': 'Dla dodatnich $a$ i $b$ liczba $-\\frac b{2a}$ jest ujemna, więc wierzchołek leży na lewo od osi $Oy$.'},
   hint=['Które dwa rysunki odpadają od razu ze względu na znak $a$?', 'Wierzchołek ma pierwszą współrzędną $-\\frac b{2a}$. Po której stronie osi $Oy$ leży, gdy $a$ i $b$ są dodatnie?'],
   rozwiazanie='$a\\gt0$: ramiona w górę (B lub D). $p=-\\frac b{2a}\\lt0$, bo $a$ i $b$ są dodatnie, więc wierzchołek leży na lewo od osi $Oy$. Rysunek B.')

W15 = 'Masa $m$ kofeiny w organizmie pewnej osoby zmienia się po wypiciu kawy zgodnie z zależnością wykładniczą\n$$m(t)=m_0\\cdot(0{,}5)^{0{,}2t}$$\ngdzie:\n\n$m_0$ – masa kofeiny (wyrażona w mg) przyjętej w chwili $t=0$,\n\n$t$ – czas (wyrażony w godzinach) liczony od momentu $t=0$.'
tw('15.1', 1, 'W wypitej kawie było $160$ mg kofeiny.\n\n**Oblicz, ile mg kofeiny pozostanie w organizmie tej osoby po $15$ godzinach. Zapisz obliczenia.**', wstep=W15,
   schemat=[{'pkt': 1, 'kryterium': 'Poprawna metoda i wynik: $20$ mg (brak jednostki nie obniża oceny).'}], odpowiedz='$20$ mg',
   hint=['Które wielkości ze wzoru są podane w treści?', 'Najpierw oblicz wykładnik $0{,}2t$ dla $t=15$, a dopiero potem potęgę.'], rozwiazanie='$m(15)=160\\cdot(0{,}5)^{0{,}2\\cdot15}=160\\cdot(0{,}5)^3=160\\cdot0{,}125=20$ mg.')
tw('15.2', 1, 'Liczby $m(1{,}5)$, $m(4)$, $m(6{,}5)$ w podanej kolejności tworzą ciąg geometryczny.\n\n**Oblicz iloraz tego ciągu. Zapisz obliczenia.**', wstep=W15,
   schemat=[{'pkt': 1, 'kryterium': 'Poprawna metoda i wynik: $\\frac{\\sqrt2}2$, czyli $(0{,}5)^{0{,}5}$.'}], odpowiedz='$\\frac{\\sqrt2}2$, czyli $(0{,}5)^{0{,}5}$',
   hint=['Podziel drugi wyraz przez pierwszy. Co stanie się z $m_0$?', 'Różnica wykładników to $0{,}2\\cdot(4-1{,}5)$. Potęgę o wykładniku $\\frac12$ zapisz jako pierwiastek.'],
   rozwiazanie='$q=\\frac{m_0\\cdot(0{,}5)^{0{,}2\\cdot4}}{m_0\\cdot(0{,}5)^{0{,}2\\cdot1{,}5}}=(0{,}5)^{0{,}2\\cdot2{,}5}=(0{,}5)^{0{,}5}=\\sqrt{\\frac12}=\\frac{\\sqrt2}2$.')

tw('16', 1, 'Ciąg $(a_n)$ jest określony wzorem $a_n=\\dfrac{n+3}4$ dla każdej liczby naturalnej $n\\ge1$.\n\n' + WYB + '\n\nLiczba wyrazów tego ciągu mniejszych od $10$ jest równa',
   opcje={'A': '$36$', 'B': '$37$', 'C': '$39$', 'D': '$42$'}, poprawna='A',
   bledy={'B': 'Dla $n=37$ wyraz jest równy dokładnie $10$, a szukamy wyrazów mniejszych od $10$.', 'C': 'W nierówności $n+3\\lt40$ trzeba jeszcze odjąć $3$ od obu stron.', 'D': 'Z $n+3\\lt40$ wynika $n\\lt37$. Trójkę odejmujemy od prawej strony.'},
   hint=['Zapisz warunek „wyraz jest mniejszy od $10$” jako nierówność z niewiadomą $n$.', 'Po rozwiązaniu nierówności policz liczby naturalne, które ją spełniają. Czy liczba z końca się do nich zalicza?'], rozwiazanie='$\\frac{n+3}4\\lt10$, $n+3\\lt40$, $n\\lt37$. Spełniają to liczby $1,2,\\dots,36$, czyli $36$ wyrazów.')

tw('17', 1, 'Trzywyrazowy ciąg $(2,\\ 7,\\ a-3)$ jest arytmetyczny.\n\n' + WYB + '\n\nLiczba $a$ jest równa',
   opcje={'A': '$5$', 'B': '$9$', 'C': '$12$', 'D': '$15$'}, poprawna='D',
   bledy={'A': 'To różnica ciągu.', 'B': 'Trzeci wyraz jest równy $12$. Z równania $a-3=12$ liczbę $a$ otrzymamy przez dodanie trójki.', 'C': 'To trzeci wyraz ciągu, czyli $a-3$.'},
   hint=['O ile drugi wyraz jest większy od pierwszego?', 'Trzeci wyraz jest większy od drugiego o tyle samo. Przyrównaj go do $a-3$.'], rozwiazanie='$r=7-2=5$, trzeci wyraz to $12$. $a-3=12$, $a=15$.')

tw('18', 1, 'Ciąg geometryczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. W tym ciągu $a_1=2{,}5$ oraz $a_2=-7{,}5$.\n\n' + WYB + '\n\nSuma trzech początkowych wyrazów ciągu $(a_n)$ jest równa',
   opcje={'A': '$(-27{,}5)$', 'B': '$(-5)$', 'C': '$17{,}5$', 'D': '$22{,}5$'}, poprawna='C',
   bledy={'A': 'Trzeci wyraz jest iloczynem dwóch liczb ujemnych: $-7{,}5\\cdot(-3)=22{,}5$.', 'B': 'To suma tylko dwóch początkowych wyrazów.', 'D': 'To trzeci wyraz ciągu, a pytanie dotyczy sumy.'},
   hint=['Przez jaką liczbę mnożymy $2{,}5$, aby otrzymać $-7{,}5$?', 'Oblicz trzeci wyraz. Jaki ma znak?'], rozwiazanie='$q=\\frac{-7{,}5}{2{,}5}=-3$, $a_3=22{,}5$. Suma: $2{,}5-7{,}5+22{,}5=17{,}5$.')

tw('19', 1, WYB + '\n\nDla każdego kąta ostrego $\\alpha$ wyrażenie $\\sin^3\\alpha+\\sin\\alpha\\cdot\\cos^2\\alpha$ jest równe',
   opcje={'A': '$1$', 'B': '$\\sin\\alpha$', 'C': '$\\sin^2\\alpha$', 'D': '$\\sin^3\\alpha$'}, poprawna='B',
   bledy={'A': 'Jedynce jest równe wyrażenie w nawiasie: $\\sin^2\\alpha+\\cos^2\\alpha$. Przed nawiasem stoi jeszcze $\\sin\\alpha$.', 'C': 'Przed nawias wyłączamy $\\sin\\alpha$ w pierwszej potędze, a nawias jest równy $1$.', 'D': 'Tak byłoby, gdyby drugi składnik był równy zeru.'},
   hint=['Jaki czynnik powtarza się w obu składnikach?', 'Po wyłączeniu wspólnego czynnika w nawiasie zostaje suma ze wzoru na jedynkę trygonometryczną.'], rozwiazanie='$\\sin\\alpha(\\sin^2\\alpha+\\cos^2\\alpha)=\\sin\\alpha\\cdot1=\\sin\\alpha$.')

tw('20', 2, 'Dany jest trójkąt, którego kąty mają miary $45^\\circ$, $60^\\circ$ oraz $75^\\circ$. Długości boków trójkąta, leżących naprzeciwko tych kątów, są równe – odpowiednio – $a$, $b$ oraz $c$ (zobacz rysunek).\n\n**Uzupełnij zdanie. Wybierz dwie właściwe odpowiedzi spośród oznaczonych literami A–F i wpisz te litery.**\n\nPole tego trójkąta poprawnie określają wyrażenia oznaczone literami: … oraz … .\n\n**A.** $\\dfrac{\\sqrt3}4\\cdot a\\cdot c$\n\n**B.** $\\dfrac{\\sqrt2}4\\cdot a\\cdot c$\n\n**C.** $\\dfrac{\\sqrt3}2\\cdot a\\cdot c$\n\n**D.** $\\dfrac{\\sqrt2}4\\cdot b\\cdot c$\n\n**E.** $\\dfrac{\\sqrt3}4\\cdot b\\cdot c$\n\n**F.** $\\dfrac{\\sqrt2}2\\cdot b\\cdot c$', rysunek=fig20(),
   luki=[luka('Pierwsza odpowiedź:', 'A (druga: D)', 'A', 'D'), luka('Druga odpowiedź:', 'D (druga: A)', 'A', 'D')], rozne=1,
   schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: A oraz D.'}, {'pkt': 1, 'kryterium': 'Dokładnie jedna poprawna odpowiedź: A albo D.'}],
   bledy_luk={k: {'B': 'Boki $a$ i $c$ tworzą kąt $60^\\circ$, a $\\sin60^\\circ=\\frac{\\sqrt3}2$.', 'C': 'We wzorze na pole jest jeszcze czynnik $\\frac12$: $\\frac12\\cdot a\\cdot c\\cdot\\sin60^\\circ$.', 'E': 'Boki $b$ i $c$ tworzą kąt $45^\\circ$, a $\\sin45^\\circ=\\frac{\\sqrt2}2$.', 'F': 'We wzorze na pole jest jeszcze czynnik $\\frac12$: $\\frac12\\cdot b\\cdot c\\cdot\\sin45^\\circ$.'} for k in '12'},
   hint=['Odczytaj z rysunku, jaki kąt tworzą boki $a$ i $c$, a jaki boki $b$ i $c$.', 'Zapisz dla każdej z tych par wzór na pole z sinusem kąta między bokami i porównaj wynik z odpowiedziami.'],
   rozwiazanie='$P=\\frac12ac\\sin60^\\circ=\\frac{\\sqrt3}4ac$ (A) oraz $P=\\frac12bc\\sin45^\\circ=\\frac{\\sqrt2}4bc$ (D).')

tw('21', 1, 'Odcinek $AB$ jest średnicą okręgu o środku $S$. Prosta $k$ jest styczna do tego okręgu w punkcie $A$. Prosta $l$ przecina ten okrąg w punktach $B$ i $C$. Proste $k$ i $l$ przecinają się w punkcie $D$, przy czym $|BC|=5$ i $|CD|=2$ (zobacz rysunek).\n\n' + WYB + '\n\nOdległość punktu $A$ od prostej $l$ jest równa', rysunek=fig21(),
   opcje={'A': '$\\sqrt{10}$', 'B': '$\\dfrac72$', 'C': '$\\sqrt{29}$', 'D': '$\\sqrt2+\\sqrt5$'}, poprawna='A',
   bledy={'B': 'To połowa odcinka $BD$. Szukaną odległością jest długość odcinka $AC$, prostopadłego do prostej $l$.', 'C': 'Odcinki o długościach $2$ i $5$ leżą na jednej prostej, więc nie są przyprostokątnymi jednego trójkąta.', 'D': 'Wysokość jest równa pierwiastkowi z iloczynu liczb $5$ i $2$. Tutaj dodano ich pierwiastki.'},
   hint=['Poprowadź odcinek $AC$. Jaki kąt tworzy z prostą $l$, skoro $AB$ jest średnicą?', 'Trójkąt $ABD$ jest prostokątny. Skorzystaj z podobieństwa trójkątów, na które dzieli go odcinek $AC$.'],
   rozwiazanie='Kąt $ACB$ jest oparty na średnicy, więc $AC\\perp l$ i szukaną odległością jest $|AC|$. Kąt $BAD$ jest prosty (styczna), więc $AC$ jest wysokością trójkąta prostokątnego $ABD$ i $|AC|^2=5\\cdot2$. $|AC|=\\sqrt{10}$.')

tw('22', 1, PF, wstep='W trapezie $ABCD$ podstawa $AB$ jest dwa razy dłuższa od podstawy $CD$. Przekątne tego trapezu przecinają się w punkcie $E$ (zobacz rysunek).', rysunek=fig22(),
   stwierdzenia=['Pole trójkąta $ABE$ jest dwa razy większe od pola trójkąta $CDE$.', 'Pole trójkąta $ABC$ jest równe polu trójkąta $ABD$.'], poprawna='FP',
   bledy_pf={'1': 'Trójkąty $ABE$ i $CDE$ są podobne w skali $2$. Stosunek pól jest równy kwadratowi skali, czyli $4$.', '2': 'Oba trójkąty mają wspólną podstawę $AB$ i tę samą wysokość, równą wysokości trapezu.'},
   hint=['Uzasadnij, że trójkąty $ABE$ i $CDE$ są podobne, i podaj skalę. Jak skala wpływa na pola?', 'Dla drugiego zdania wybierz wspólną podstawę $AB$ i porównaj wysokości.'],
   rozwiazanie='$\\triangle ABE\\sim\\triangle CDE$ w skali $\\frac{|AB|}{|CD|}=2$, więc pole trójkąta $ABE$ jest $4$ razy większe (F). Trójkąty $ABC$ i $ABD$ mają wspólną podstawę $AB$ i wysokość równą wysokości trapezu, więc ich pola są równe (P).')

tw('23', 1, 'Na łukach $AB$ i $CD$ okręgu są oparte kąty wpisane $ADB$ i $DBC$, takie, że $|\\sphericalangle ADB|=25^\\circ$ i $|\\sphericalangle DBC|=45^\\circ$ (zobacz rysunek). Cięciwy $AC$ i $BD$ przecinają się w punkcie $K$.\n\n' + WYB + '\n\nMiara kąta $AKD$ jest równa', rysunek=fig23(),
   opcje={'A': '$70^\\circ$', 'B': '$90^\\circ$', 'C': '$110^\\circ$', 'D': '$140^\\circ$'}, poprawna='C',
   bledy={'A': 'To miara kąta $DKC$, przyległego do szukanego kąta.', 'B': 'To miara kąta środkowego opartego na łuku $CD$. Punkt $K$ nie jest środkiem okręgu.', 'D': 'To suma miar kątów środkowych opartych na łukach $AB$ i $CD$. W trójkącie $AKD$ występują kąty wpisane.'},
   hint=['Szukany kąt należy do trójkąta $AKD$. Jeden z jego kątów jest podany. Na jakim łuku opiera się drugi?', 'Kąty $DAC$ i $DBC$ są oparte na tym samym łuku $CD$. Suma kątów trójkąta $AKD$ to $180^\\circ$.'],
   rozwiazanie='$|\\sphericalangle DAC|=|\\sphericalangle DBC|=45^\\circ$ (ten sam łuk $CD$). W trójkącie $AKD$: $|\\sphericalangle AKD|=180^\\circ-45^\\circ-25^\\circ=110^\\circ$.')

tw('24', 1, 'Pole trójkąta równobocznego $T_1$ jest równe $\\dfrac{(2{,}5)^2\\cdot\\sqrt3}4$. Pole trójkąta równobocznego $T_2$ jest równe $\\dfrac{10^2\\cdot\\sqrt3}4$.\n\n**Dokończ zdanie tak, aby było prawdziwe. Wybierz odpowiedź A albo B oraz jej uzasadnienie 1., 2. albo 3.**\n\nTrójkąt $T_2$ jest podobny do trójkąta $T_1$ w skali\n\n**A.** $16$,\n\n**B.** $4$,\n\nponieważ\n\n**1.** bok trójkąta $T_2$ jest o $7{,}5$ dłuższy od boku trójkąta $T_1$.\n\n**2.** wszystkie kąty obu trójkątów mają miarę $60^\\circ$.\n\n**3.** pole trójkąta $T_2$ jest $16$ razy większe od pola trójkąta $T_1$.',
   luki=[luka('Litera (A albo B):', 'B', 'B', 'b'), luka('Numer (1, 2 albo 3):', '3', '3', '3.')], schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: B3.'}],
   bledy_luk={'1': {'A': 'Szesnaście razy większe jest pole. Skala podobieństwa to pierwiastek z ilorazu pól.'},
              '2': {'1': 'Skalę otrzymujemy z dzielenia długości boków. Różnica długości jej nie wyznacza.', '2': 'Z równości kątów wynika samo podobieństwo trójkątów, ale nie wynika z niej skala.'}},
   hint=['Odczytaj z podanych pól długości boków obu trójkątów.', 'Skala to iloraz boków. Jak ten iloraz wiąże się z ilorazem pól?'],
   rozwiazanie='Boki trójkątów to $2{,}5$ i $10$, więc skala jest równa $4$. Wynika to z ilorazu pól: $k^2=16$. Odpowiedź B3.')

tw('25', 1, 'Pole równoległoboku $ABCD$ jest równe $24\\sqrt6$. Bok $AD$ tego równoległoboku ma długość $6$, a kąt $ABC$ równoległoboku ma miarę $120^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nDługość boku $AB$ jest równa', rysunek=fig25(),
   opcje={'A': '$4\\sqrt6$', 'B': '$8\\sqrt2$', 'C': '$8\\sqrt3$', 'D': '$16\\sqrt2$'}, poprawna='B',
   bledy={'A': 'To iloraz pola i boku $AD$, czyli wysokość opuszczona na ten bok. Bok $AB$ jest od niej dłuższy.', 'C': 'Sinus kąta $120^\\circ$ jest równy $\\frac{\\sqrt3}2$. Wartość $\\frac{\\sqrt2}2$ ma sinus kąta $135^\\circ$.', 'D': 'We wzorze na pole równoległoboku nie ma czynnika $\\frac12$. Występuje on we wzorze na pole trójkąta.'},
   hint=['Które boki tworzą kąt $ABC$? Długość jednego z nich znasz z własności równoległoboku.', 'Zapisz pole jako iloczyn boków i sinusa kąta między nimi. $\\sin120^\\circ=\\sin60^\\circ$.'],
   rozwiazanie='$|BC|=|AD|=6$. $|AB|\\cdot6\\cdot\\sin120^\\circ=24\\sqrt6$, czyli $3\\sqrt3\\cdot|AB|=24\\sqrt6$, $|AB|=\\frac{8\\sqrt6}{\\sqrt3}=8\\sqrt2$.')

tw('26', 1, 'Funkcja liniowa $f$ jest określona wzorem $f(x)=2x+3$. Funkcja $g$ jest liniowa. W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $g$ przechodzi przez punkt $P=(0,4)$ i jest prostopadły do wykresu funkcji $f$.\n\n' + WYB + '\n\nWzorem funkcji $g$ jest',
   opcje={'A': '$g(x)=-\\dfrac12x+4$', 'B': '$g(x)=2x+4$', 'C': '$g(x)=-\\dfrac12x+3$', 'D': '$g(x)=\\dfrac12x+4$'}, poprawna='A',
   bledy={'B': 'Ten wykres przechodzi przez punkt $P$, ale jest równoległy do wykresu funkcji $f$.', 'C': 'Współczynnik kierunkowy jest poprawny, ale ten wykres przecina oś $Oy$ w punkcie $(0,3)$.', 'D': 'Iloczyn $2\\cdot\\frac12$ jest równy $1$, a dla prostych prostopadłych powinien być równy $-1$.'},
   hint=['Przez jaką liczbę trzeba pomnożyć $2$, aby otrzymać $-1$?', 'Wyraz wolny funkcji $g$ odczytasz bez rachunków z położenia punktu $P$.'], rozwiazanie='$2\\cdot a=-1$, więc $a=-\\frac12$. Punkt $(0,4)$ daje $b=4$. $g(x)=-\\frac12x+4$.')

tw('27', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ punkty $A=(-2,1)$ oraz $C=(4,3)$ są przeciwległymi wierzchołkami kwadratu $ABCD$.\n\n' + WYB + '\n\nPole kwadratu $ABCD$ jest równe',
   opcje={'A': '$8\\sqrt5$', 'B': '$20$', 'C': '$8\\sqrt{10}$', 'D': '$40$'}, poprawna='B',
   bledy={'A': 'To obwód kwadratu: jego bok ma długość $\\sqrt{20}=2\\sqrt5$.', 'C': 'Tak wychodzi obwód kwadratu o boku $|AC|$. Odcinek $AC$ jest przekątną, a pytanie dotyczy pola.', 'D': 'Tak wychodzi, gdy $|AC|$ potraktujemy jak bok. Odcinek $AC$ łączy przeciwległe wierzchołki.'},
   hint=['Czym jest odcinek $AC$ w tym kwadracie: bokiem czy przekątną?', 'Wystarczy obliczyć $|AC|^2$. Pole kwadratu jest połową kwadratu przekątnej.'], rozwiazanie='$|AC|=\\sqrt{6^2+2^2}=\\sqrt{40}$. $P=\\frac12|AC|^2=20$.')

tw('28', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ dane są punkty $A=(-2,3)$ oraz $P=(1,1)$. Punkt $P$ dzieli odcinek $AB$ tak, że $|AP|:|PB|=1:2$.\n\n' + WYB + '\n\nPunkt $B$ ma współrzędne',
   opcje={'A': '$(4,-1)$', 'B': '$(10,-5)$', 'C': '$(7,-1)$', 'D': '$(7,-3)$'}, poprawna='D',
   bledy={'A': 'Dla tego punktu $P$ byłby środkiem odcinka $AB$.', 'B': 'Przesunięcie z $A$ do $P$ powtórzono trzy razy. Odcinek $PB$ jest dwa razy dłuższy od $AP$.', 'C': 'Pierwsza współrzędna jest poprawna. Od $A$ do $P$ druga współrzędna maleje o $2$, więc od $P$ do $B$ musi zmaleć o $4$.'},
   hint=['Opisz przejście od $A$ do $P$: o ile w prawo i o ile w dół?', 'Od $P$ idziemy dalej w tym samym kierunku, na odległość dwa razy większą.'],
   rozwiazanie='Od $A$ do $P$: $+3$ i $-2$. Od $P$ do $B$ dwa razy więcej: $+6$ i $-4$. $B=(1+6,1-4)=(7,-3)$.')

W29 = 'Dany jest ostrosłup, którego podstawą jest kwadrat o boku $6$. Jedna z krawędzi bocznych tego ostrosłupa jest prostopadła do płaszczyzny podstawy i ma taką samą długość jak bok podstawy.'
tw('29.1', 1, '**Uzupełnij zdanie. Wpisz odpowiednią wartość liczbową.**\n\nObjętość tego ostrosłupa jest równa … .', wstep=W29, luki=[luka('Objętość:', '72')],
   bledy_luk={'1': {'216': 'To objętość sześcianu o krawędzi $6$. We wzorze na objętość ostrosłupa jest czynnik $\\frac13$.', '108': 'We wzorze na objętość ostrosłupa jest czynnik $\\frac13$, a nie $\\frac12$.'}},
   hint=['Która krawędź jest wysokością tego ostrosłupa?', 'Oblicz pole podstawy, pomnóż je przez wysokość i weź jedną trzecią wyniku.'], rozwiazanie='$V=\\frac13\\cdot6^2\\cdot6=72$.')
tw('29.2', 1, WYB + '\n\nTangens kąta nachylenia najdłuższej krawędzi bocznej tego ostrosłupa do płaszczyzny podstawy jest równy', wstep=W29,
   opcje={'A': '$\\dfrac{\\sqrt6}3$', 'B': '$\\dfrac{\\sqrt3}3$', 'C': '$\\dfrac{\\sqrt2}2$', 'D': '$\\sqrt2$'}, poprawna='C',
   bledy={'A': 'To cosinus szukanego kąta: $\\frac{6\\sqrt2}{6\\sqrt3}$.', 'B': 'To sinus szukanego kąta: $\\frac6{6\\sqrt3}$.', 'D': 'To odwrotność tangensa. Wysokość leży naprzeciw kąta, więc stoi w liczniku.'},
   hint=['Który wierzchołek podstawy leży najdalej od spodka wysokości?', 'Kąt nachylenia leży między krawędzią a jej rzutem, czyli przekątną podstawy. Oblicz iloraz wysokości i tej przekątnej.'],
   rozwiazanie='Rzutem najdłuższej krawędzi na podstawę jest przekątna kwadratu: $6\\sqrt2$. $\\operatorname{tg}\\alpha=\\frac6{6\\sqrt2}=\\frac1{\\sqrt2}=\\frac{\\sqrt2}2$.')

tw('30', 1, 'Dany jest graniastosłup prawidłowy sześciokątny $ABCDEFA\'B\'C\'D\'E\'F\'$, w którym krawędź podstawy ma długość $4$. Przekątna $AD\'$ tego graniastosłupa jest nachylona do płaszczyzny podstawy pod kątem $60^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nPole ściany bocznej tego graniastosłupa jest równe', rysunek=fig30(),
   opcje={'A': '$16\\sqrt3$', 'B': '$\\dfrac{32\\sqrt3}3$', 'C': '$32$', 'D': '$32\\sqrt3$'}, poprawna='D',
   bledy={'A': 'Tak wychodzi, gdy zamiast przekątnej $|AD|=8$ weźmiemy krawędź podstawy.', 'B': 'Wysokość leży naprzeciw kąta $60^\\circ$, więc jest $\\sqrt3$ razy dłuższa od $|AD|$. Tutaj długość $|AD|$ podzielono przez $\\sqrt3$.', 'C': 'Tak byłoby dla kąta $45^\\circ$, gdy wysokość jest równa przekątnej $AD$.'},
   hint=['Oblicz długość $AD$. Sześciokąt foremny składa się z sześciu trójkątów równobocznych.', 'W trójkącie prostokątnym $ADD\'$ skorzystaj z $\\operatorname{tg}60^\\circ=\\sqrt3$.'],
   rozwiazanie='$|AD|=2\\cdot4=8$. $|DD\'|=8\\cdot\\operatorname{tg}60^\\circ=8\\sqrt3$. Ściana boczna: $4\\cdot8\\sqrt3=32\\sqrt3$.')

tw('31', 1, WYB + '\n\nWszystkich liczb naturalnych trzycyfrowych o sumie cyfr równej $4$ jest',
   opcje={'A': '$8$', 'B': '$9$', 'C': '$10$', 'D': '$15$'}, poprawna='C',
   bledy={'A': 'Brakuje dwóch liczb. Policz osobno liczby zaczynające się od $4$, $3$, $2$ i $1$.', 'B': 'Brakuje jednej liczby. Sprawdź, czy na liście są $400$ oraz $112$.', 'D': 'Tyle jest wszystkich trójek cyfr o sumie $4$, także tych z zerem na początku. Liczba trzycyfrowa nie zaczyna się od zera.'},
   hint=['Uporządkuj liczenie według pierwszej cyfry.', 'Jeśli pierwszą cyfrą jest $2$, to suma dwóch pozostałych wynosi $2$. Na ile sposobów można ją otrzymać?'], rozwiazanie='$400$; $310$, $301$; $220$, $211$, $202$; $130$, $121$, $112$, $103$. Razem $1+2+3+4=10$ liczb.')

tw('32', 2, 'Ze zbioru siedmiu kolejnych liczb naturalnych – od $1$ do $7$ – losujemy kolejno bez zwracania dwa razy po jednej liczbie. Niech $A$ oznacza zdarzenie polegające na tym, że suma wylosowanych liczb jest dzielnikiem liczby $9$.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P(A)=\\frac8{42}=\\frac4{21}$.'},
            {'pkt': 1, 'kryterium': 'Liczba wszystkich zdarzeń elementarnych $|\\Omega|=7\\cdot6$, albo wypisanie wszystkich zdarzeń sprzyjających i żadnego niewłaściwego, albo $|A|=8$, albo sam zapis $P(A)=\\frac8{42}$.'}],
   uwagi=['Same liczby $8$ i $42$ bez wyjaśnienia ich znaczenia: $0$ pkt.'], odpowiedz='$P(A)=\\frac4{21}$',
   hint=['Wypisz dzielniki liczby $9$ i sprawdź, które z nich można otrzymać jako sumę dwóch różnych liczb od $1$ do $7$.', 'Każda para liczb pojawia się w dwóch kolejnościach. Uwzględnij to w liczniku i w mianowniku.'],
   rozwiazanie='$|\\Omega|=7\\cdot6=42$. Suma dwóch różnych liczb jest co najmniej równa $3$, więc musi być równa $3$ albo $9$: $(1,2),(2,1),(2,7),(7,2),(3,6),(6,3),(4,5),(5,4)$. $|A|=8$, $P(A)=\\frac8{42}=\\frac4{21}$.')

tw('33', 4, 'Kawałek tkaniny ma kształt trapezu. Podstawy $AB$ i $CD$ tego trapezu mają długości $|AB|=300$ cm oraz $|CD|=60$ cm. Wysokość trapezu jest równa $80$ cm, a jego kąty $DAB$ i $ABC$ są ostre.\n\nZ tkaniny trzeba wyciąć baner w kształcie prostokąta. Dwa z wierzchołków tego prostokąta mają leżeć na podstawie $AB$ tego trapezu, a dwa pozostałe – $E$ oraz $F$ – na ramionach $AD$ i $BC$ trapezu (zobacz rysunek).\n\n**Wyznacz długości boków prostokąta, dla których powierzchnia wyciętego banera będzie największa. Wyznacz tę największą powierzchnię. Zapisz obliczenia.**\n\n*Wskazówka: aby powiązać ze sobą wymiary prostokąta, skorzystaj z tego, że pole trapezu $ABCD$ jest sumą pól trapezów $ABFE$ oraz $EFCD$: $P_{ABCD}=P_{ABFE}+P_{EFCD}$.*', rysunek=fig33(),
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wyniki: $50$ cm $\\times$ $150$ cm, $7500$ cm².'}, {'pkt': 3, 'kryterium': 'Dziedzina $(0,80]$ i argument, dla którego pole jest największe: $x=50$ cm.'},
            {'pkt': 2, 'kryterium': 'Wzór na pole banera w zależności od jednego boku, np. $P(x)=x(300-3x)$.'}, {'pkt': 1, 'kryterium': 'Zależność między wymiarami banera, np. $y=300-3x$.'}],
   odpowiedz='$50$ cm $\\times$ $150$ cm, $7500$ cm²',
   hint=['Wprowadź dwie niewiadome: wysokość prostokąta $x$ i długość $y=|EF|$. Wskazówka z treści daje równanie, które je wiąże.', 'Z równania wyznacz $y$, a potem zapisz pole jako funkcję zmiennej $x$. Dla jakiego $x$ trójmian osiąga wartość największą?'],
   rozwiazanie='$x$ – bok prostopadły do $AB$, $y=|EF|$. $\\frac{300+60}2\\cdot80=\\frac{300+y}2\\cdot x+\\frac{y+60}2\\cdot(80-x)$, czyli $14\\,400=120x+40y+2400$, $y=300-3x$. $P(x)=x(300-3x)=-3x^2+300x$ dla $x\\in(0,80]$. $x_w=\\frac{-300}{-6}=50\\in(0,80]$, $y=150$, $P(50)=7500$. Boki: $50$ cm i $150$ cm, pole $7500$ cm².')

# ---------- kontrola rachunków ----------
near = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
CAL = [x for x in range(-99, 99) if abs(x - 4) < 12]; assert sum(x > 0 for x in CAL) == 15 and len(CAL) == 23 and sum(x < 0 for x in CAL) == 7
assert Fr(1, 2) + Fr(2, 3) + Fr(5, 6) == 2 and Fr(1, 2) * Fr(2, 3) * Fr(5, 6) == Fr(5, 18) and all((36 * k * k + 6 * k - 5) % 6 == 1 for k in range(-99, 99))
assert 40000 * Fr(106, 100) ** 2 - 40000 == 4944 and near(math.log(1 / 9, 3) + math.log(81, 3), 2) and near((2 + r3) ** 2 - (2 - r3) ** 2, 8 * r3) and near((2 + r3) ** 2 + (2 - r3) ** 2, 14)
for x in (Fr(5), Fr(-2, 3)): assert (x * x - 2 * x) / (x + 3) ** 2 * (x + 3) / x == (x - 2) / (x + 3)
assert [x for x in (Fr(i, 6) for i in range(-30, 31)) if x * (3 * x + 2) <= 7 * x] == [Fr(i, 6) for i in range(0, 11)] and [x for x in range(-9, 9) if x ** 3 - 5 * x * x - 4 * x + 20 == 0] == [-2, 2, 5]
assert [x for x in range(-9, 9) if x * x != 16 and (x * x - 4 * x) * (x + 4) == 0] == [0] and [3 * m - 4 for m in (-2, 1, 2, 3)] == [-10, -1, 2, 5] and Fr(-1 - 5, 3 + 2) == Fr(-6, 5)
def f13(x):
    for L in F13:
        if L[0][0] < x < L[-1][0]:
            for (a, b), (c, d) in zip(L, L[1:]):
                if a <= x <= c: return b + Fr(d - b) * Fr(x - a) / (c - a)
S = [Fr(i, 10) for i in range(-70, 71)]; V = [f13(x) for x in S if f13(x) is not None]
assert [x for x in S if f13(x) is not None] == [x for x in S if -4 < x < -1 or 1 < x < 6] and min(V) == -4 and max(V) == 4 and -2 in V and 2 in V and not any(-2 < v < 2 for v in V)
assert [x for x in S if f13(x) is not None and f13(x) > 2] == [x for x in S if -3 < x < -1]
assert near(160 * .5 ** (.2 * 15), 20) and near(.5 ** (.2 * 2.5), r2 / 2) and 4 - 1.5 == 6.5 - 4 and sum(Fr(n + 3, 4) < 10 for n in range(1, 99)) == 36 and 2 * 7 == 2 + 15 - 3
assert 2.5 * 22.5 == 7.5 ** 2 and 2.5 - 7.5 + 22.5 == 17.5 and near(math.sin(1) ** 3 + math.sin(1) * math.cos(1) ** 2, math.sin(1))
a, b, c = (math.sin(math.radians(k)) for k in (45, 60, 75)); P20 = a * b * c / 2; assert near(r3 / 4 * a * c, P20) and near(r2 / 4 * b * c, P20)
assert near(35 ** .5 * 14 ** .5 / 7, 10 ** .5) and (180 - 25 - 45) == 110 and near((10 / 2.5) ** 2, 16) and near(8 * r2 * 6 * math.sin(math.radians(120)), 24 * 6 ** .5) and near(24 * 6 ** .5 / 6, 4 * 6 ** .5)
assert 2 * -Fr(1, 2) == -1 and (6 ** 2 + 2 ** 2) / 2 == 20 and near(4 * 20 ** .5, 8 * 5 ** .5) and near(math.dist((-2, 3), (1, 1)) * 2, math.dist((1, 1), (7, -3))) and near(math.dist((-2, 3), (7, -3)), 3 * math.dist((-2, 3), (1, 1)))
h29 = math.sqrt(36 + 72); assert 36 * 6 / 3 == 72 and near(6 / (6 * r2), r2 / 2) and near(6 / h29, r3 / 3) and near(6 * r2 / h29, 6 ** .5 / 3)
assert near(4 * 8 * math.tan(math.radians(60)), 32 * r3) and sum(sum(map(int, str(n))) == 4 for n in range(100, 1000)) == 10 and sum(sum(map(int, str(n).zfill(3))) == 4 for n in range(1000)) == 15
om = list(permutations(range(1, 8), 2)); assert len(om) == 42 and Fr(sum(9 % (i + j) == 0 for i, j in om), len(om)) == Fr(4, 21)
for x in range(1, 81): y = 300 - 3 * x; assert 360 * 80 == (300 + y) * x + (y + 60) * (80 - x)
assert max(range(1, 81), key=lambda x: x * (300 - 3 * x)) == 50 and 50 * 150 == 7500
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(z['pkt'] == A.orig[n]['pkt'] for n, z in B.items()) and sum(z['pkt'] for z in A.B) == 46

A.zapisz()
