#!/usr/bin/env python3
"""Arkusz CKE PP czerwiec 2023 (termin dodatkowy, formuła 2023) → matura/data/arkusze/PP-2023-06.json.
Treść i klucz: CKE (czerwiec 2023). Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura."""
import math
from fractions import Fraction as Fr
from itertools import permutations
from wspolne import Arkusz, luka, WYB, PF
from rysunki import Svg, Graph, SHADE, INK, arrow_defs

A = Arkusz('PP-2023-06', 'Matura PP, czerwiec 2023', 'CKE, egzamin maturalny z matematyki, poziom podstawowy, czerwiec 2023 (termin dodatkowy), zad. ', pkt=46, kolejnosc=5.95)
t = A.task
r2, r3 = 2 ** .5, 3 ** .5


# ---------- rysunki ----------
F13 = [[(-5, -3), (-4, -3), (-3, -1), (-1, -1)], [(1, 1), (3, 1), (4, 3), (5, 3)]]
def fig13():
    g = Graph(-6, 6, -4, 5, u=23)
    for L in F13:
        for p, q in zip(L, L[1:]): g.seg(p, q)
        g.pt(L[0], True); g.pt(L[-1], True)
    g.text(g.P(3.2, 4.2), 'y = f(x)')
    return g.svg()


def fig14(a, p):
    """Szkic paraboli y = a(x − p)² + q przechodzącej przez (0, 1); na osiach tylko jedynki, jak w arkuszu."""
    q = 1 - a * p * p; s = Svg(130, 120, 11); u = 13; X, Y = (lambda x: 62 + x * u), (lambda y: 62 - y * u); s.add(arrow_defs())
    s.add(f'<line x1="6" y1="62" x2="122" y2="62" stroke="{INK}" stroke-width="1.1" marker-end="url(#ar)"/><line x1="62" y1="116" x2="62" y2="8" stroke="{INK}" stroke-width="1.1" marker-end="url(#ar)"/>')
    s.poly([(X(p + i / 10), Y(a * (i / 10) ** 2 + q)) for i in range(-60, 61) if 6 < Y(a * (i / 10) ** 2 + q) < 116], close=False, w=1.8)
    s.line((75, 59), (75, 65), w=1); s.line((59, 49), (65, 49), w=1)
    s.text((76, 76), '1', italic=False); s.text((55, 53), '1', italic=False); s.text((118, 76), 'x'); s.text((71, 16), 'y')
    return s.svg()


def fig20():
    s = Svg(280, 130); c = 215; h = c / (1 + r3); A_, B, C = (30, 108), (30 + c, 108), (30 + h, 108 - h)
    s.angle(A_, B, C, r=38, label='45°', lr=26); s.angle(B, C, A_, r=52, label='30°', lr=39); s.angle(C, A_, B, r=26, label='105°', lr=15); s.poly([A_, B, C])
    for p, n in (((A_[0] + h / 2 - 11, 108 - h / 2), 'a'), (((B[0] + C[0]) / 2 + 6, 108 - h / 2 - 6), 'b'), ((30 + c / 2, 126), 'c')): s.text(p, n)
    return s.svg()


def fig21():
    k = 23; ab, ad = 28 ** .5 * k, 21 ** .5 * k; s = Svg(230, 230); A_ = (46, 150); B = (46 + ab, 150); D = (46, 150 - ad); S = (46 + ab / 2, 150)
    C = (B[0] + 4 / 7 * (D[0] - B[0]), B[1] + 4 / 7 * (D[1] - B[1])); e = ((B[0] - D[0]) / 7, (B[1] - D[1]) / 7)
    s.circle(S, ab / 2); s.line((46, 18), (46, 205)); s.line((D[0] - e[0] * .7, D[1] - e[1] * .7), (B[0] + e[0] * 1.3, B[1] + e[1] * 1.3)); s.line(A_, B)
    for p in (A_, B, C, D, S): s.dot(p, r=2.2)
    m = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    for p, n, x, y, it in ((A_, 'A', -11, 5, 1), (B, 'B', 7, -8, 1), (C, 'C', 4, -8, 1), (D, 'D', -12, 6, 1), (S, 'S', 0, 17, 1), (m(C, D), '3', 7, -6, 0), (m(B, C), '4', 7, -6, 0), ((46, 200), 'k', -9, 0, 1), ((B[0] + e[0], B[1] + e[1]), 'l', -2, 18, 1)):
        s.text((p[0] + x, p[1] + y), n, italic=bool(it))
    return s.svg()


def fig22():
    s = Svg(260, 140); A_, B, C, D = (22, 118), (236, 118), (164, 28), (46, 28)
    x = 118 / (118 + 214); E = (D[0] + (B[0] - D[0]) * x, D[1] + (B[1] - D[1]) * x)
    s.poly([A_, B, C, D]); s.line(A_, C); s.line(B, D)
    for p, n, u, v in ((A_, 'A', -9, 13), (B, 'B', 9, 13), (C, 'C', 6, -6), (D, 'D', -5, -6), (E, 'E', 1, 19)): s.text((p[0] + u, p[1] + v), n)
    return s.svg()


def fig23():
    s = Svg(220, 218); S, r = (110, 108), 84; P = lambda a: (S[0] + r * math.cos(math.radians(a)), S[1] - r * math.sin(math.radians(a)))
    A_, B, C, D = P(250), P(290), P(50), P(130); s.circle(S, r)
    s.angle(D, A_, B, r=46, label='20°', lr=59); s.angle(B, C, D, r=46, label='40°', lr=34)
    s.line(A_, C); s.line(B, D); s.line(A_, D); s.line(B, C)
    K = _prz(A_, C, B, D)
    for p, n, u, v in ((A_, 'A', -5, 16), (B, 'B', 5, 16), (C, 'C', 8, -3), (D, 'D', -8, -3), (K, 'K', -12, 6)): s.text((p[0] + u, p[1] + v), n)
    return s.svg()
def _prz(p, q, u, v):
    d1, d2 = (q[0] - p[0], q[1] - p[1]), (v[0] - u[0], v[1] - u[1]); k = ((u[0] - p[0]) * d2[1] - (u[1] - p[1]) * d2[0]) / (d1[0] * d2[1] - d1[1] * d2[0])
    return p[0] + k * d1[0], p[1] + k * d1[1]


def fig25():
    s = Svg(290, 130); k = 9.6; h = 10 / r2 * k; w = 8 * r3 * k; A_, B = (22, 106), (22 + w, 106); D, C = (22 + h, 106 - h), (22 + w + h, 106 - h)
    s.angle(B, A_, C, r=24, label='135°', lr=13); s.poly([A_, B, C, D])
    for p, n, u, v, it in ((A_, 'A', -8, 14, 1), (B, 'B', 4, 17, 1), (C, 'C', 9, -3, 1), (D, 'D', -8, -4, 1), ((22 + h / 2, 106 - h / 2), '10', -13, 0, 0)): s.text((p[0] + u, p[1] + v), n, italic=bool(it))
    return s.svg()


def fig30():
    s = Svg(230, 280); k = 15; kat = dict(zip('ABCDEF', (-112, -52, 8, 68, 128, 188)))
    P = lambda n, z=0: (112 + 5 * k * math.cos(math.radians(kat[n])), 222 - 5 * k * .5 * math.sin(math.radians(kat[n])) - z * k)
    T = lambda n: P(n, 9.4)
    s.angle(P('A'), P('D'), T('D'), r=50, label='45°', lr=38)
    for u, v in ('FA', 'AB', 'BC'): s.line(P(u), P(v))
    for u, v in ('CD', 'DE', 'EF'): s.line(P(u), P(v), dash=True)
    s.poly([T(n) for n in 'ABCDEF'])
    for n in 'FABC': s.line(P(n), T(n))
    for n in 'DE': s.line(P(n), T(n), dash=True)
    s.line(P('A'), P('D'), w=1.1); s.line(P('A'), T('D'))
    for n, u, v in (('A', -5, 17), ('B', 4, 17), ('C', 11, 7), ('D', 11, 2), ('E', -10, 0), ('F', -10, 7)): p = P(n); s.text((p[0] + u, p[1] + v), n)
    for n, u, v in (('A', -9, 16), ('B', 11, 15), ('C', 12, 3), ('D', 7, -6), ('E', -5, -7), ('F', -11, 3)): p = T(n); s.text((p[0] + u, p[1] + v), n + '′')
    p, q = P('B'), P('C'); s.text(((p[0] + q[0]) / 2 + 9, (p[1] + q[1]) / 2 + 12), '5', italic=False)
    return s.svg()


def fig33():
    s = Svg(330, 152); P = lambda x, y: (52 + x * .65, 112 - y * 1.0); A_, B, D, C = P(0, 0), P(400, 0), P(50, 75), P(150, 75); y = 45; E, F = P(50 * y / 75, y), P(400 - 250 * y / 75, y)
    s.poly([P(50 * y / 75, 0), P(400 - 250 * y / 75, 0), F, E], fill=SHADE); s.poly([A_, B, C, D]); s.add(arrow_defs())
    s.line((14, D[1]), D, dash=True, w=1); s.line((14, 112), A_, dash=True, w=1); s.line((24, D[1]), (24, 112), w=1)
    for a, b in (((24, D[1]), 1), ((24, 112), -1)): s.poly([a, (a[0] - 3, a[1] + 7 * b), (a[0] + 3, a[1] + 7 * b)], fill=INK, w=.5)
    for p, n, u, v, it in ((A_, 'A', -5, 16, 1), (B, 'B', 4, 16, 1), (C, 'C', 5, -5, 1), (D, 'D', -4, -5, 1), (E, 'E', -10, 1, 1), (F, 'F', 9, -4, 1), (P(100, 75), '100 m', 0, -8, 0), (P(200, 0), '400 m', 0, 17, 0), ((38, 80), '75 m', 10, 0, 0), (((E[0] + F[0]) / 2, 94), 'plac na parking', 0, 0, 0)):
        s.text((p[0] + u, p[1] + v), n, italic=bool(it), size=None if it else 12)
    return s.svg()


# ---------- zadania ----------
t('1', 'wybor', 1, 'I', 'I.7', WYB + '\n\nWszystkich liczb całkowitych **dodatnich** spełniających nierówność $|x+5|\\lt15$ jest',
  opcje={'A': '$9$', 'B': '$10$', 'C': '$20$', 'D': '$21$'}, poprawna='A',
  bledy={'B': 'Nierówność jest ostra, więc $x=10$ jej nie spełnia: $|10+5|=15$.', 'C': 'Rozwiązania leżą między $-20$ a $10$. Pytanie dotyczy tylko liczb dodatnich.', 'D': 'Pytanie dotyczy tylko liczb dodatnich. Sprawdź też, czy końce przedziału spełniają nierówność.'},
  hint=['$|x+5|$ to odległość liczby $x$ od $-5$.', 'Rozwiąż nierówność $-15\\lt x+5\\lt15$ i wybierz liczby całkowite dodatnie.'],
  rozwiazanie='$-15\\lt x+5\\lt15$, czyli $-20\\lt x\\lt10$. Dodatnie liczby całkowite to $1,2,\\dots,9$, jest ich $9$.')

t('2', 'wybor', 1, 'I', 'I.4', WYB + '\n\nDla każdej dodatniej liczby rzeczywistej $x$ iloczyn $\\sqrt x\\cdot\\sqrt[3]x\\cdot\\sqrt[6]x$ jest równy',
  opcje={'A': '$x$', 'B': '$\\sqrt[10]x$', 'C': '$\\sqrt[18]x$', 'D': '$x^2$'}, poprawna='A',
  bledy={'B': 'Stopni pierwiastków się nie dodaje. Zapisz pierwiastki jako potęgi: $x^{\\frac12}\\cdot x^{\\frac13}\\cdot x^{\\frac16}$.', 'C': 'Mnożenie stopni pierwiastków odpowiada pierwiastkowi z pierwiastka. Tutaj dodajemy wykładniki $\\frac12$, $\\frac13$, $\\frac16$.', 'D': '$\\frac12+\\frac13+\\frac16=1$, a nie $2$.'},
  hint=['Zapisz każdy pierwiastek jako potęgę o wykładniku ułamkowym.', 'Dodaj wykładniki: $\\frac12+\\frac13+\\frac16$.'],
  rozwiazanie='$x^{\\frac12}\\cdot x^{\\frac13}\\cdot x^{\\frac16}=x^{\\frac{3+2+1}6}=x^1=x$.')

t('3', 'otwarte', 2, 'IV', 'I.2', '**Wykaż, że dla każdej liczby całkowitej $k$ reszta z dzielenia liczby $49k^2+7k-2$ przez $7$ jest równa $5$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Postać $7\\cdot(7k^2+k-1)+5$ oraz zapisanie, że $7k^2+k-1$ jest liczbą całkowitą.'}, {'pkt': 1, 'kryterium': 'Przekształcenie wyrażenia do postaci $7\\cdot(7k^2+k-1)+5$.'}],
  uwagi=['Sprawdzenie tezy dla wybranych wartości $k$: $0$ pkt.'], odpowiedz='dowód',
  hint=['Reszta musi być liczbą od $0$ do $6$. Jak zapisać $-2$ za pomocą wielokrotności siódemki i piątki?', '$-2=-7+5$. Wyłącz teraz $7$ przed nawias.'],
  rozwiazanie='$49k^2+7k-2=49k^2+7k-7+5=7(7k^2+k-1)+5$. Liczba $7k^2+k-1$ jest całkowita, a $0\\le5\\lt7$, więc reszta z dzielenia przez $7$ jest równa $5$.')

t('4', 'wybor', 1, 'II', 'I.8', 'Klient wpłacił do banku $30\\,000$ zł na lokatę dwuletnią. Po każdym rocznym okresie oszczędzania bank dolicza odsetki w wysokości $7\\%$ od kwoty bieżącego kapitału znajdującego się na lokacie.\n\n' + WYB + '\n\nPo dwóch latach oszczędzania łączna wartość doliczonych odsetek na tej lokacie (bez uwzględniania podatków) jest równa',
  opcje={'A': '$2100$ zł', 'B': '$2247$ zł', 'C': '$4200$ zł', 'D': '$4347$ zł'}, poprawna='D',
  bledy={'A': 'To odsetki tylko za pierwszy rok.', 'B': 'To odsetki tylko za drugi rok.', 'C': 'W drugim roku odsetki liczy się od kwoty powiększonej o odsetki z pierwszego roku.'},
  hint=['Oblicz kwotę na lokacie po dwóch latach: $30\\,000\\cdot1{,}07^2$.', 'Pytanie dotyczy samych odsetek, więc od wyniku odejmij wpłaconą kwotę.'],
  rozwiazanie='$30\\,000\\cdot1{,}07^2=34\\,347$ zł, a odsetki to $34\\,347-30\\,000=4347$ zł.')

t('5', 'wybor', 1, 'I', 'I.9', WYB + '\n\nLiczba $\\log_2\\left(\\dfrac18\\right)+\\log_24$ jest równa',
  opcje={'A': '$(-1)$', 'B': '$\\dfrac12$', 'C': '$2$', 'D': '$5$'}, poprawna='A',
  bledy={'B': 'To iloczyn $\\frac18\\cdot4$. Trzeba jeszcze obliczyć jego logarytm.', 'C': 'To tylko $\\log_24$. Trzeba dodać $\\log_2\\frac18=-3$.', 'D': '$\\log_2\\frac18=-3$, a nie $3$.'},
  hint=['Do której potęgi trzeba podnieść $2$, aby otrzymać $\\frac18$?', '$\\frac18=2^{-3}$, $4=2^2$.'], rozwiazanie='$\\log_2\\frac18=-3$, $\\log_24=2$. Suma: $-3+2=-1$.')

t('6', 'wybor', 1, 'I', 'II.1', WYB + '\n\nLiczba $(1+\\sqrt5)^2-(1-\\sqrt5)^2$ jest równa',
  opcje={'A': '$0$', 'B': '$(-10)$', 'C': '$4\\sqrt5$', 'D': '$2+2\\sqrt5$'}, poprawna='C',
  bledy={'A': 'Liczby $1+\\sqrt5$ i $1-\\sqrt5$ nie są ani równe, ani przeciwne, więc ich kwadraty są różne.', 'B': 'Kwadrat sumy to nie suma kwadratów. Zapisz podwojony iloczyn w obu nawiasach.', 'D': 'Skorzystaj ze wzoru $a^2-b^2=(a-b)(a+b)$: czynnikami są $2\\sqrt5$ i $2$, a mnożymy je, a nie dodajemy.'},
  hint=['Możesz skorzystać ze wzoru $a^2-b^2=(a-b)(a+b)$.', 'Suma nawiasów to $2$, a różnica $2\\sqrt5$.'], rozwiazanie='$(6+2\\sqrt5)-(6-2\\sqrt5)=4\\sqrt5$.')

t('7', 'wybor', 1, 'I', 'II.4', WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od $0$ i $2$ wyrażenie $\\dfrac{x^2+x}{(x-2)^2}\\cdot\\dfrac{x-2}x$ jest równe',
  opcje={'A': '$\\dfrac{x^2+1}{x-2}$', 'B': '$\\dfrac{x+1}2$', 'C': '$\\dfrac{x^2}{(x-2)^2}$', 'D': '$\\dfrac{x+1}{x-2}$'}, poprawna='D',
  bledy={'A': 'Skracać wolno tylko wspólne czynniki. W liczniku najpierw wyłącz $x$ przed nawias.', 'B': 'W mianowniku zostaje cały czynnik $x-2$, a nie sama liczba $2$.', 'C': 'Po skróceniu z $x^2+x=x(x+1)$ zostaje czynnik $x+1$, a w mianowniku tylko jeden czynnik $x-2$.'},
  hint=['Zapisz $x^2+x$ jako iloczyn.', 'Skróć $x$ oraz jeden z czynników $x-2$.'], rozwiazanie='$\\frac{x(x+1)}{(x-2)^2}\\cdot\\frac{x-2}x=\\frac{x+1}{x-2}$.')

t('8', 'otwarte', 2, 'I', 'III.4', '**Rozwiąż nierówność**\n$$x(2x-1)\\lt2x.$$\n**Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i zbiór rozwiązań: $\\left(0,\\frac32\\right)$, także zaznaczony na osi z poprawnymi końcami.'}, {'pkt': 1, 'kryterium': 'Pierwiastki trójmianu $2x^2-3x$: $0$ i $\\frac32$, albo poprawne rozwiązanie dwóch z trzech przypadków przy rozważaniu znaku $x$.'}],
  uwagi=['Błąd rachunkowy w pierwiastkach (ale dwa różne pierwiastki) i konsekwentny zapis zbioru rozwiązań: $1$ pkt.'], odpowiedz='$x\\in\\left(0,\\frac32\\right)$',
  hint=['Nie dziel obu stron przez $x$, bo nie znasz jego znaku. Przenieś wszystko na lewą stronę.', '$2x^2-3x\\lt0$, czyli $x(2x-3)\\lt0$. Naszkicuj parabolę.'],
  rozwiazanie='$2x^2-x-2x\\lt0$, $2x^2-3x\\lt0$, $x(2x-3)\\lt0$. Pierwiastki: $0$ i $\\frac32$, ramiona paraboli skierowane w górę, więc $x\\in\\left(0,\\frac32\\right)$.')

t('9', 'otwarte', 3, 'III', 'III.5', '**Rozwiąż równanie**\n$$x^3+4x^2-9x-36=0.$$\n**Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-4$, $-3$, $3$.'},
           {'pkt': 2, 'kryterium': 'Rozkład na iloczyn wielomianów stopnia co najwyżej drugiego i rozwiązanie jednego z równań, albo rozkład na czynniki liniowe, albo znalezienie pierwiastka i podzielenie wielomianu przez odpowiedni dwumian.'},
           {'pkt': 1, 'kryterium': 'Rozkład, np. $(x+4)(x^2-9)=0$, albo równania $x+4=0$, $x^2-9=0$, albo jedno rozwiązanie.'}],
  odpowiedz='$x=-4$, $x=-3$, $x=3$', hint=['Pogrupuj wyrazy: dwa pierwsze i dwa ostatnie.', '$x^2(x+4)-9(x+4)=0$.'],
  rozwiazanie='$x^2(x+4)-9(x+4)=0$, $(x+4)(x^2-9)=0$, $(x+4)(x-3)(x+3)=0$. Rozwiązania: $-4$, $-3$, $3$.')

t('10', 'wybor', 1, 'I', 'III.1 III.5', WYB + '\n\nRównanie\n$$\\frac{(x^2-3x)(x+2)}{x^2-4}=0$$\nw zbiorze liczb rzeczywistych ma dokładnie',
  opcje={'A': 'jedno rozwiązanie.', 'B': 'dwa rozwiązania.', 'C': 'trzy rozwiązania.', 'D': 'cztery rozwiązania.'}, poprawna='B',
  bledy={'A': 'Czynnik $x^2-3x=x(x-3)$ zeruje się dla dwóch liczb: $0$ i $3$. Obie spełniają założenie.', 'C': 'Liczba $-2$ zeruje licznik, ale zeruje też mianownik, więc nie jest rozwiązaniem.', 'D': 'Rozwiązań szukamy wśród miejsc zerowych licznika: $0$, $3$, $-2$. Ostatnia z tych liczb zeruje mianownik.'},
  hint=['Zapisz założenie: mianownik jest różny od zera.', 'Znajdź miejsca zerowe licznika i sprawdź, które z nich spełniają założenie.'],
  rozwiazanie='Założenie: $x\\ne2$, $x\\ne-2$. Licznik zeruje się dla $x=0$, $x=3$, $x=-2$, ale $-2$ nie spełnia założenia. Zostają dwa rozwiązania: $0$ i $3$.')

t('11', 'wybor', 1, 'II', 'V.5 IX.1', WYB + '\n\nW kartezjańskim układzie współrzędnych $(x,y)$ wykresy funkcji liniowych $f(x)=(2m+3)x+5$ oraz $g(x)=-x$ nie mają punktów wspólnych dla',
  opcje={'A': '$m=-2$', 'B': '$m=-1$', 'C': '$m=1$', 'D': '$m=2$'}, poprawna='A',
  bledy={'B': 'Dla $m=-1$ współczynnik kierunkowy jest równy $1$. Wtedy proste są prostopadłe, więc mają punkt wspólny.', 'C': 'Dla $m=1$ współczynnik kierunkowy jest równy $5$, a powinien być równy $-1$.', 'D': 'Dla $m=2$ współczynnik kierunkowy jest równy $7$, a powinien być równy $-1$.'},
  hint=['Dwie proste nie mają punktów wspólnych, gdy są równoległe i różne.', 'Porównaj współczynniki kierunkowe: $2m+3=-1$.'], rozwiazanie='$2m+3=-1$, więc $m=-2$. Wyrazy wolne $5$ i $0$ są różne, więc proste są równoległe i nie pokrywają się.')

t('12', 'wybor', 1, 'I', 'V.6 IX.2', 'W kartezjańskim układzie współrzędnych $(x,y)$ prosta o równaniu $y=ax+b$ przechodzi przez punkty $A=(-3,-1)$ oraz $B=(4,3)$.\n\n' + WYB + '\n\nWspółczynnik $a$ w równaniu tej prostej jest równy',
  opcje={'A': '$(-4)$', 'B': '$\\left(-\\dfrac12\\right)$', 'C': '$2$', 'D': '$\\dfrac47$'}, poprawna='D',
  bledy={'A': 'Sprawdź znaki przy odejmowaniu współrzędnych: $3-(-1)=4$, $4-(-3)=7$.', 'B': 'Prosta wznosi się od punktu $A$ do punktu $B$, więc współczynnik jest dodatni.', 'C': 'Odejmowanie liczby ujemnej to dodawanie: $3-(-1)=4$ oraz $4-(-3)=7$.'},
  hint=['$a=\\frac{y_B-y_A}{x_B-x_A}$.', 'Uważaj na odejmowanie liczb ujemnych.'], rozwiazanie='$a=\\frac{3-(-1)}{4-(-3)}=\\frac47$.')

W13 = 'W kartezjańskim układzie współrzędnych $(x,y)$ narysowano wykres funkcji $y=f(x)$ (zobacz rysunek).'
t('13.1', 'uzupelnij', 2, 'II', 'V.4', '**Uzupełnij zdania.** Wpisz przy każdym z nich właściwą odpowiedź, wybraną spośród oznaczonych literami A–F.\n\n**A.** $[-3,-1]\\cup[1,3]$\n\n**B.** $(-3,3)$\n\n**C.** $(-3,-1)\\cup(1,3)$\n\n**D.** $[-5,-1]\\cup[1,5]$\n\n**E.** $(-5,5)$\n\n**F.** $(-5,-1)\\cup(1,5)$', wstep=W13, rysunek=fig13(),
  luki=[luka('Dziedziną funkcji $f$ jest zbiór', 'F', 'F', 'f'), luka('Zbiorem wartości funkcji $f$ jest zbiór', 'A', 'A', 'a')],
  schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: F oraz A.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
  bledy_luk={'1': {'A': 'To zbiór wartości. Dziedzinę odczytujemy z osi $Ox$.', 'D': 'Kółka na końcach wykresu są niezamalowane, więc te argumenty nie należą do dziedziny.', 'E': 'Między $-1$ a $1$ nie ma wykresu, więc funkcja nie jest tam określona.'},
             '2': {'B': 'Funkcja nie przyjmuje wartości między $-1$ a $1$, a wartości $-3$ i $3$ przyjmuje.', 'C': 'Wartości $-3$, $-1$, $1$ i $3$ są przyjmowane na poziomych odcinkach, więc należą do zbioru.', 'F': 'To dziedzina. Zbiór wartości odczytujemy z osi $Oy$.'}},
  hint=['Dziedzinę odczytasz z osi $Ox$, a zbiór wartości z osi $Oy$. Zwróć uwagę na niezamalowane kółka.', 'Wartość $3$ funkcja przyjmuje na przykład dla $x=4$, a wartość $-3$ dla $x=-4$.'],
  rozwiazanie='Dziedzina: $(-5,-1)\\cup(1,5)$, bo końce wykresu są niezamalowane (F). Wartości $-3$, $-1$, $1$, $3$ są przyjmowane na poziomych odcinkach, więc zbiór wartości to $[-3,-1]\\cup[1,3]$ (A).')
t('13.2', 'uzupelnij', 1, 'II', 'V.4', '**Zapisz zbiór wszystkich rozwiązań nierówności $f(x)\\lt-1$.**', wstep=W13, rysunek=fig13(),
  luki=[luka('Zbiór rozwiązań:', '(−5,−3)', '(-5,-3)', '(-5;-3)')],
  schemat=[{'pkt': 1, 'kryterium': 'Poprawny zbiór: $(-5,-3)$.'}],
  bledy_luk={'1': {'(-5,-3]': '$f(-3)=-1$, a nierówność jest ostra.', '[-5,-3)': 'Funkcja nie jest określona dla $x=-5$.', '[-5,-3]': 'Funkcja nie jest określona dla $x=-5$, a dla $x=-3$ ma wartość $-1$, która nie jest mniejsza od $-1$.', '(-5,-1)': 'Dla $x\\in[-3,-1)$ wartość funkcji jest równa dokładnie $-1$.', '[-3,-1)': 'To zbiór wartości, które są mniejsze od $-1$. Rozwiązania odczytujemy z osi $Ox$.'}},
  hint=['Znajdź część wykresu leżącą pod prostą $y=-1$.', 'Czy argumenty $-5$ i $-3$ spełniają nierówność?'],
  rozwiazanie='Pod prostą $y=-1$ wykres leży dla $x\\in(-5,-3)$. Dla $x=-3$ wartość jest równa $-1$, a dla $x=-5$ funkcja nie jest określona.')

t('14', 'wybor', 1, 'III', 'V.8 V.7', 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=ax^2+bx+1$, gdzie $a$ oraz $b$ są pewnymi liczbami rzeczywistymi, takimi, że $a\\lt0$ i $b\\gt0$. Na jednym z rysunków A–D przedstawiono fragment wykresu tej funkcji w kartezjańskim układzie współrzędnych $(x,y)$.\n\n' + WYB + '\n\nFragment wykresu funkcji $f$ przedstawiono na rysunku',
  opcje={'A': fig14(.62, -2.2), 'B': fig14(-.62, -2.2), 'C': fig14(.62, 2.2), 'D': fig14(-.62, 2.2)}, poprawna='D',
  bledy={'A': 'Dla $a\\lt0$ ramiona paraboli są skierowane w dół.', 'B': 'Pierwsza współrzędna wierzchołka to $-\\frac b{2a}$. Dla $a\\lt0$ i $b\\gt0$ jest ona dodatnia.', 'C': 'Dla $a\\lt0$ ramiona paraboli są skierowane w dół.'},
  hint=['Znak współczynnika $a$ decyduje o kierunku ramion.', 'Określ znak pierwszej współrzędnej wierzchołka: $p=-\\frac b{2a}$.'],
  rozwiazanie='$a\\lt0$: ramiona w dół (B lub D). $p=-\\frac b{2a}\\gt0$, bo $a$ i $b$ mają różne znaki, więc wierzchołek leży na prawo od osi $Oy$. Rysunek D.')

W15 = 'Masa $m$ leku $\\mathcal{L}$ zażytego przez chorego zmienia się w organizmie zgodnie z zależnością wykładniczą\n$$m(t)=m_0\\cdot(0{,}6)^{0{,}25t}$$\ngdzie:\n\n$m_0$ – masa (wyrażona w mg) przyjętej w chwili $t=0$ dawki leku,\n\n$t$ – czas (wyrażony w godzinach) liczony od momentu $t=0$ zażycia leku.'
t('15.1', 'otwarte', 1, 'II', 'V.14', 'Chory przyjął jednorazowo lek $\\mathcal{L}$ w dawce $200$ mg.\n\n**Oblicz, ile mg leku $\\mathcal{L}$ pozostanie w organizmie chorego po $12$ godzinach od momentu przyjęcia dawki. Zapisz obliczenia.**', wstep=W15,
  schemat=[{'pkt': 1, 'kryterium': 'Poprawna metoda i wynik: $43{,}2$ mg (brak jednostki nie obniża oceny).'}], odpowiedz='$43{,}2$ mg',
  hint=['Podstaw $m_0=200$ i $t=12$.', 'Wykładnik: $0{,}25\\cdot12=3$.'], rozwiazanie='$m(12)=200\\cdot(0{,}6)^{0{,}25\\cdot12}=200\\cdot(0{,}6)^3=200\\cdot0{,}216=43{,}2$ mg.')
t('15.2', 'otwarte', 1, 'III', 'VI.6 V.14 I.4', 'Liczby $m(2{,}5)$, $m(4{,}5)$, $m(6{,}5)$ w podanej kolejności tworzą ciąg geometryczny.\n\n**Oblicz iloraz tego ciągu. Zapisz obliczenia.**', wstep=W15,
  schemat=[{'pkt': 1, 'kryterium': 'Poprawna metoda i wynik: $\\sqrt{\\frac35}$, czyli $(0{,}6)^{0{,}5}$.'}], odpowiedz='$\\sqrt{\\frac35}$, czyli $(0{,}6)^{0{,}5}$',
  hint=['Iloraz ciągu to $\\frac{m(4{,}5)}{m(2{,}5)}$. Masa $m_0$ się skróci.', 'Przy dzieleniu potęg o tej samej podstawie wykładniki się odejmuje.'],
  rozwiazanie='$q=\\frac{m_0\\cdot(0{,}6)^{0{,}25\\cdot4{,}5}}{m_0\\cdot(0{,}6)^{0{,}25\\cdot2{,}5}}=(0{,}6)^{0{,}25\\cdot2}=(0{,}6)^{0{,}5}=\\sqrt{\\frac35}$.')

t('16', 'wybor', 1, 'I', 'VI.1 III.3', 'Ciąg $(a_n)$ jest określony wzorem $a_n=\\dfrac{n-2}3$ dla każdej liczby naturalnej $n\\ge1$.\n\n' + WYB + '\n\nLiczba wyrazów tego ciągu mniejszych od $10$ jest równa',
  opcje={'A': '$28$', 'B': '$31$', 'C': '$32$', 'D': '$27$'}, poprawna='B',
  bledy={'A': 'Sprawdź przekształcenie: z $n-2\\lt30$ wynika $n\\lt32$. Dwójkę dodajemy, a nie odejmujemy.', 'C': 'Dla $n=32$ wyraz jest równy dokładnie $10$, a szukamy wyrazów mniejszych od $10$.', 'D': 'Z $n-2\\lt30$ wynika $n\\lt32$. Dwójkę dodajemy, a nie odejmujemy.'},
  hint=['Rozwiąż nierówność $\\frac{n-2}3\\lt10$.', 'Ile liczb naturalnych, począwszy od $1$, jest mniejszych od $32$?'], rozwiazanie='$\\frac{n-2}3\\lt10$, $n-2\\lt30$, $n\\lt32$. Spełniają to liczby $1,2,\\dots,31$, czyli $31$ wyrazów.')

t('17', 'wybor', 1, 'I', 'VI.7', 'Trzywyrazowy ciąg $(1,\\ 4,\\ a+5)$ jest arytmetyczny.\n\n' + WYB + '\n\nLiczba $a$ jest równa',
  opcje={'A': '$0$', 'B': '$7$', 'C': '$2$', 'D': '$11$'}, poprawna='C',
  bledy={'A': 'Wtedy trzeci wyraz byłby równy $5$, a różnice $3$ i $1$ nie są równe.', 'B': 'To trzeci wyraz ciągu, czyli $a+5$.', 'D': 'Dla $a=11$ trzeci wyraz byłby równy $16$. Taki ciąg jest geometryczny, a nie arytmetyczny.'},
  hint=['Oblicz różnicę ciągu i trzeci wyraz.', 'Trzeci wyraz jest równy $7$. Rozwiąż równanie $a+5=7$.'], rozwiazanie='$r=4-1=3$, trzeci wyraz to $7$. $a+5=7$, $a=2$.')

t('18', 'wybor', 1, 'I', 'VI.6', 'Ciąg geometryczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. W tym ciągu $a_1=3{,}75$ oraz $a_2=-7{,}5$.\n\n' + WYB + '\n\nSuma trzech początkowych wyrazów ciągu $(a_n)$ jest równa',
  opcje={'A': '$11{,}25$', 'B': '$(-18{,}75)$', 'C': '$15$', 'D': '$(-15)$'}, poprawna='A',
  bledy={'B': 'Trzeci wyraz jest dodatni: $-7{,}5\\cdot(-2)=15$.', 'C': 'To trzeci wyraz ciągu, a pytanie dotyczy sumy.', 'D': 'Trzeci wyraz jest dodatni i równy $15$, a do sumy trzeba dodać jeszcze dwa pierwsze.'},
  hint=['Oblicz iloraz ciągu.', '$q=-2$, więc $a_3=15$. Dodaj trzy wyrazy.'], rozwiazanie='$q=\\frac{-7{,}5}{3{,}75}=-2$, $a_3=15$. Suma: $3{,}75-7{,}5+15=11{,}25$.')

t('19', 'wybor', 1, 'I', 'VII.2', WYB + '\n\nDla każdego kąta ostrego $\\alpha$ wyrażenie $\\cos\\alpha-\\cos\\alpha\\cdot\\sin^2\\alpha$ jest równe',
  opcje={'A': '$\\cos^3\\alpha$', 'B': '$\\sin^2\\alpha$', 'C': '$1-\\sin^2\\alpha$', 'D': '$\\cos\\alpha$'}, poprawna='A',
  bledy={'B': 'Po wyłączeniu $\\cos\\alpha$ przed nawias w nawiasie zostaje $1-\\sin^2\\alpha=\\cos^2\\alpha$.', 'C': 'To tylko wyrażenie w nawiasie. Przed nawiasem stoi jeszcze $\\cos\\alpha$.', 'D': 'Tak byłoby, gdyby drugi składnik był równy zeru.'},
  hint=['Wyłącz $\\cos\\alpha$ przed nawias.', '$1-\\sin^2\\alpha=\\cos^2\\alpha$.'], rozwiazanie='$\\cos\\alpha(1-\\sin^2\\alpha)=\\cos\\alpha\\cdot\\cos^2\\alpha=\\cos^3\\alpha$.')

t('20', 'uzupelnij', 2, 'I', 'VII.3', 'Dany jest trójkąt, którego kąty mają miary $30^\\circ$, $45^\\circ$ oraz $105^\\circ$. Długości boków trójkąta, leżących naprzeciwko tych kątów, są równe – odpowiednio – $a$, $b$ oraz $c$ (zobacz rysunek).\n\n**Uzupełnij zdanie. Wybierz dwie właściwe odpowiedzi spośród oznaczonych literami A–F i wpisz te litery.**\n\nPole tego trójkąta poprawnie określają wyrażenia oznaczone literami: … oraz … .\n\n**A.** $\\dfrac{\\sqrt2}2\\cdot a\\cdot c$\n\n**B.** $\\dfrac14\\cdot a\\cdot c$\n\n**C.** $\\dfrac{\\sqrt2}4\\cdot a\\cdot c$\n\n**D.** $\\dfrac{\\sqrt3}4\\cdot b\\cdot c$\n\n**E.** $\\dfrac12\\cdot b\\cdot c$\n\n**F.** $\\dfrac14\\cdot b\\cdot c$', rysunek=fig20(),
  luki=[luka('Pierwsza odpowiedź:', 'C (druga: F)', 'C', 'F'), luka('Druga odpowiedź:', 'F (druga: C)', 'C', 'F')], rozne=1,
  schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: C oraz F.'}, {'pkt': 1, 'kryterium': 'Dokładnie jedna poprawna odpowiedź: C albo F.'}],
  bledy_luk={k: {'A': 'We wzorze na pole jest jeszcze czynnik $\\frac12$: $\\frac12\\cdot a\\cdot c\\cdot\\sin45^\\circ$.', 'B': 'Między bokami $a$ i $c$ leży kąt $45^\\circ$, a nie $30^\\circ$.', 'D': 'Między bokami $b$ i $c$ leży kąt $30^\\circ$, a $\\sin30^\\circ=\\frac12$.', 'E': 'We wzorze na pole jest czynnik $\\frac12$, a drugi pochodzi z sinusa: $\\frac12\\cdot b\\cdot c\\cdot\\sin30^\\circ$.'} for k in '12'},
  hint=['Pole trójkąta: $\\frac12\\cdot$ iloczyn dwóch boków $\\cdot$ sinus kąta między nimi.', 'Między $a$ i $c$ leży kąt $45^\\circ$, a między $b$ i $c$ kąt $30^\\circ$.'],
  rozwiazanie='$P=\\frac12ac\\sin45^\\circ=\\frac{\\sqrt2}4ac$ (C) oraz $P=\\frac12bc\\sin30^\\circ=\\frac14bc$ (F).')

t('21', 'wybor', 1, 'III', 'VIII.8 VIII.5', 'Odcinek $AB$ jest średnicą okręgu o środku $S$. Prosta $k$ jest styczna do tego okręgu w punkcie $A$. Prosta $l$ przecina ten okrąg w punktach $B$ i $C$. Proste $k$ i $l$ przecinają się w punkcie $D$, przy czym $|BC|=4$ i $|CD|=3$ (zobacz rysunek).\n\n' + WYB + '\n\nOdległość punktu $A$ od prostej $l$ jest równa', rysunek=fig21(),
  opcje={'A': '$\\dfrac72$', 'B': '$5$', 'C': '$\\sqrt{12}$', 'D': '$\\sqrt3+2$'}, poprawna='C',
  bledy={'A': 'To połowa odcinka $BD$. Odległość punktu od prostej mierzymy wzdłuż odcinka prostopadłego, a jest nim $AC$.', 'B': 'Odcinki $3$ i $4$ leżą na jednej prostej, więc nie są przyprostokątnymi jednego trójkąta.', 'D': 'To suma pierwiastków z liczb $3$ i $4$. Wysokość jest pierwiastkiem z ich iloczynu.'},
  hint=['Kąt $ACB$ jest oparty na średnicy. Co to mówi o odcinku $AC$ i prostej $l$?', 'W trójkącie prostokątnym $ABD$ odcinek $AC$ jest wysokością: $|AC|^2=|BC|\\cdot|CD|$.'],
  rozwiazanie='Kąt $ACB$ jest oparty na średnicy, więc $AC\\perp l$ i szukaną odległością jest $|AC|$. Kąt $BAD$ jest prosty (styczna), więc $AC$ jest wysokością trójkąta prostokątnego $ABD$ i $|AC|^2=4\\cdot3$. $|AC|=\\sqrt{12}$.')

t('22', 'pf', 1, 'II', 'VIII.8 VIII.4', PF, wstep='W trapezie $ABCD$ o podstawach $AB$ i $CD$ przekątne przecinają się w punkcie $E$ (zobacz rysunek).', rysunek=fig22(),
  stwierdzenia=['Trójkąt $ABE$ jest podobny do trójkąta $CDE$.', 'Pole trójkąta $ACD$ jest równe polu trójkąta $BCD$.'], poprawna='PP',
  bledy_pf={'1': 'Kąty przy wierzchołku $E$ są wierzchołkowe, a kąty przy podstawach są naprzemianległe. Trójkąty mają więc równe kąty.', '2': 'Oba trójkąty mają wspólną podstawę $CD$ i tę samą wysokość, równą wysokości trapezu.'},
  hint=['Poszukaj równych kątów w trójkątach $ABE$ i $CDE$. Podstawy trapezu są równoległe.', 'Trójkąty $ACD$ i $BCD$ mają wspólną podstawę $CD$. Co można powiedzieć o ich wysokościach?'],
  rozwiazanie='$AB\\parallel CD$, więc kąty naprzemianległe są równe, a kąty przy $E$ są wierzchołkowe. Trójkąty są podobne (P). Trójkąty $ACD$ i $BCD$ mają wspólną podstawę $CD$ i wysokość równą wysokości trapezu, więc ich pola są równe (P).')

t('23', 'wybor', 1, 'II', 'VIII.5', 'Na łukach $AB$ i $CD$ okręgu są oparte kąty wpisane $ADB$ i $DBC$, takie, że $|\\sphericalangle ADB|=20^\\circ$ i $|\\sphericalangle DBC|=40^\\circ$ (zobacz rysunek). Cięciwy $AC$ i $BD$ przecinają się w punkcie $K$.\n\n' + WYB + '\n\nMiara kąta $DKC$ jest równa', rysunek=fig23(),
  opcje={'A': '$80^\\circ$', 'B': '$60^\\circ$', 'C': '$50^\\circ$', 'D': '$40^\\circ$'}, poprawna='B',
  bledy={'A': 'To miara kąta środkowego opartego na łuku $CD$. Punkt $K$ nie jest środkiem okręgu.', 'C': 'Szukany kąt jest sumą kątów $20^\\circ$ i $40^\\circ$.', 'D': 'To miara kąta $DBC$. Kąt $DKC$ jest kątem zewnętrznym trójkąta $KBC$, więc jest od niego większy.'},
  hint=['Znajdź drugi kąt wpisany oparty na łuku $AB$.', 'W trójkącie $KBC$ kąty przy $B$ i $C$ mają $40^\\circ$ i $20^\\circ$. Kąt $DKC$ jest kątem zewnętrznym tego trójkąta.'],
  rozwiazanie='$|\\sphericalangle ACB|=|\\sphericalangle ADB|=20^\\circ$ (ten sam łuk $AB$). Kąt $DKC$ jest kątem zewnętrznym trójkąta $KBC$, więc ma $40^\\circ+20^\\circ=60^\\circ$.')

t('24', 'krotka', 1, 'IV', 'VIII.9', 'Pole trójkąta równobocznego $T_1$ jest równe $\\dfrac{(1{,}5)^2\\cdot\\sqrt3}4$. Pole trójkąta równobocznego $T_2$ jest równe $\\dfrac{(4{,}5)^2\\cdot\\sqrt3}4$.\n\n**Dokończ zdanie tak, aby było prawdziwe. Wybierz odpowiedź A albo B oraz jej uzasadnienie 1., 2. albo 3.**\n\nTrójkąt $T_2$ jest podobny do trójkąta $T_1$ w skali\n\n**A.** $3$,\n\n**B.** $9$,\n\nponieważ\n\n**1.** każdy z tych trójkątów ma dokładnie trzy osie symetrii.\n\n**2.** pole trójkąta $T_2$ jest $9$ razy większe od pola trójkąta $T_1$.\n\n**3.** bok trójkąta $T_2$ jest o $3$ dłuższy od boku trójkąta $T_1$.',
  luki=[luka('Litera (A albo B):', 'A', 'A', 'a'), luka('Numer (1, 2 albo 3):', '2', '2', '2.')], schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: A2.'}],
  bledy_luk={'1': {'B': 'Dziewięć razy większe jest pole. Skala podobieństwa to pierwiastek z ilorazu pól.'},
             '2': {'1': 'Trzy osie symetrii ma każdy trójkąt równoboczny, więc ta własność nic nie mówi o skali.', '3': 'Skala jest ilorazem długości boków, a nie ich różnicą.'}},
  hint=['Porównaj wzór na pole trójkąta równobocznego, $\\frac{a^2\\sqrt3}4$, z podanymi polami.', 'Iloraz pól jest równy kwadratowi skali podobieństwa.'],
  rozwiazanie='Boki trójkątów to $1{,}5$ i $4{,}5$, więc skala jest równa $3$. Wynika to z ilorazu pól: $k^2=9$. Odpowiedź A2.')

t('25', 'wybor', 1, 'II', 'VIII.12 VIII.4', 'Pole równoległoboku $ABCD$ jest równe $40\\sqrt6$. Bok $AD$ tego równoległoboku ma długość $10$, a kąt $ABC$ równoległoboku ma miarę $135^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nDługość boku $AB$ jest równa', rysunek=fig25(),
  opcje={'A': '$8\\sqrt3$', 'B': '$8\\sqrt2$', 'C': '$16\\sqrt2$', 'D': '$16\\sqrt3$'}, poprawna='A',
  bledy={'B': 'Sinus kąta $135^\\circ$ jest równy $\\frac{\\sqrt2}2$, a nie $\\frac{\\sqrt3}2$.', 'C': 'Sprawdź sinus kąta $135^\\circ$ i wzór na pole. W równoległoboku nie ma czynnika $\\frac12$.', 'D': 'Pole równoległoboku to $ab\\sin\\alpha$, bez czynnika $\\frac12$, który występuje we wzorze na pole trójkąta.'},
  hint=['Pole równoległoboku to iloczyn dwóch sąsiednich boków i sinusa kąta między nimi.', '$\\sin135^\\circ=\\sin45^\\circ=\\frac{\\sqrt2}2$, a $|BC|=|AD|=10$.'],
  rozwiazanie='$|BC|=|AD|=10$. $|AB|\\cdot10\\cdot\\sin135^\\circ=40\\sqrt6$, czyli $5\\sqrt2\\cdot|AB|=40\\sqrt6$, $|AB|=\\frac{8\\sqrt6}{\\sqrt2}=8\\sqrt3$.')

t('26', 'wybor', 1, 'II', 'IX.2 V.6', 'Funkcja liniowa $f$ jest określona wzorem $f(x)=-x+1$. Funkcja $g$ jest liniowa. W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $g$ przechodzi przez punkt $P=(0,-1)$ i jest prostopadły do wykresu funkcji $f$.\n\n' + WYB + '\n\nWzorem funkcji $g$ jest',
  opcje={'A': '$g(x)=x+1$', 'B': '$g(x)=-x-1$', 'C': '$g(x)=-x+1$', 'D': '$g(x)=x-1$'}, poprawna='D',
  bledy={'A': 'Współczynnik kierunkowy jest poprawny, ale ten wykres przecina oś $Oy$ w punkcie $(0,1)$.', 'B': 'Ten wykres przechodzi przez punkt $P$, ale jest równoległy do wykresu funkcji $f$.', 'C': 'To wzór funkcji $f$.'},
  hint=['Iloczyn współczynników kierunkowych prostych prostopadłych jest równy $-1$.', 'Punkt $P$ leży na osi $Oy$, więc od razu podaje wyraz wolny.'], rozwiazanie='$-1\\cdot a=-1$, więc $a=1$. Punkt $(0,-1)$ daje $b=-1$. $g(x)=x-1$.')

t('27', 'wybor', 1, 'III', 'IX.3 VIII.4', 'W kartezjańskim układzie współrzędnych $(x,y)$ punkty $A=(-1,5)$ oraz $C=(3,-3)$ są przeciwległymi wierzchołkami kwadratu $ABCD$.\n\n' + WYB + '\n\nPole kwadratu $ABCD$ jest równe',
  opcje={'A': '$8\\sqrt{10}$', 'B': '$16\\sqrt5$', 'C': '$40$', 'D': '$80$'}, poprawna='C',
  bledy={'A': 'To obwód kwadratu: jego bok ma długość $\\sqrt{40}=2\\sqrt{10}$.', 'B': 'Tak wychodzi obwód kwadratu o boku $|AC|$. Odcinek $AC$ jest przekątną, a pytanie dotyczy pola.', 'D': 'To $|AC|^2$. Odcinek $AC$ jest przekątną, a pole kwadratu to połowa kwadratu przekątnej.'},
  hint=['Odcinek $AC$ jest przekątną kwadratu. Oblicz jego długość.', 'Pole kwadratu o przekątnej $p$ jest równe $\\frac12p^2$.'], rozwiazanie='$|AC|=\\sqrt{4^2+(-8)^2}=\\sqrt{80}$. $P=\\frac12|AC|^2=40$.')

t('28', 'wybor', 1, 'II', 'IX.3', 'W kartezjańskim układzie współrzędnych $(x,y)$ dane są punkty $A=(1,7)$ oraz $P=(3,1)$. Punkt $P$ dzieli odcinek $AB$ tak, że $|AP|:|PB|=1:3$.\n\n' + WYB + '\n\nPunkt $B$ ma współrzędne',
  opcje={'A': '$(9,-5)$', 'B': '$(9,-17)$', 'C': '$(7,-11)$', 'D': '$(5,-5)$'}, poprawna='B',
  bledy={'A': 'Pierwsza współrzędna jest poprawna. Od $A$ do $P$ druga współrzędna maleje o $6$, więc od $P$ do $B$ musi zmaleć o $18$.', 'C': 'Przesunięcie z $A$ do $P$ powtórzono dwa razy. Odcinek $PB$ jest trzy razy dłuższy od $AP$.', 'D': 'Dla tego punktu $P$ byłby środkiem odcinka $AB$.'},
  hint=['O ile zmieniają się współrzędne przy przejściu od $A$ do $P$?', 'Odcinek $PB$ jest trzy razy dłuższy i ma ten sam kierunek. Powtórz to przesunięcie trzy razy, zaczynając od $P$.'],
  rozwiazanie='Od $A$ do $P$: $+2$ i $-6$. Od $P$ do $B$ trzy razy więcej: $+6$ i $-18$. $B=(3+6,1-18)=(9,-17)$.')

W29 = 'Dany jest ostrosłup, którego podstawą jest kwadrat o boku $6$. Jedna z krawędzi bocznych tego ostrosłupa ma długość $12$ i jest prostopadła do płaszczyzny podstawy.'
t('29.1', 'uzupelnij', 1, 'I', 'X.5', '**Uzupełnij zdanie. Wpisz odpowiednią wartość liczbową.**\n\nObjętość tego ostrosłupa jest równa … .', wstep=W29, luki=[luka('Objętość:', '144')],
  bledy_luk={'1': {'432': 'To objętość graniastosłupa. We wzorze na objętość ostrosłupa jest czynnik $\\frac13$.', '216': 'We wzorze na objętość ostrosłupa jest czynnik $\\frac13$, a nie $\\frac12$.'}},
  hint=['Krawędź prostopadła do podstawy jest wysokością ostrosłupa.', '$V=\\frac13\\cdot P_p\\cdot H$.'], rozwiazanie='$V=\\frac13\\cdot6^2\\cdot12=144$.')
t('29.2', 'wybor', 1, 'II', 'X.2 VII.4', WYB + '\n\nTangens kąta nachylenia najdłuższej krawędzi bocznej tego ostrosłupa do płaszczyzny podstawy jest równy', wstep=W29,
  opcje={'A': '$\\sqrt2$', 'B': '$\\dfrac{\\sqrt6}3$', 'C': '$\\dfrac{\\sqrt2}2$', 'D': '$\\dfrac{\\sqrt3}3$'}, poprawna='A',
  bledy={'B': 'To sinus szukanego kąta: $\\frac{12}{\\sqrt{216}}$.', 'C': 'To odwrotność tangensa. Naprzeciw kąta leży wysokość $12$, a przy nim przekątna podstawy $6\\sqrt2$.', 'D': 'To cosinus szukanego kąta: $\\frac{6\\sqrt2}{\\sqrt{216}}$.'},
  hint=['Najdłuższa krawędź boczna wychodzi z wierzchołka podstawy najbardziej oddalonego od spodka wysokości.', 'Jej rzutem na podstawę jest przekątna kwadratu o długości $6\\sqrt2$.'],
  rozwiazanie='Rzutem najdłuższej krawędzi na podstawę jest przekątna kwadratu: $6\\sqrt2$. $\\operatorname{tg}\\alpha=\\frac{12}{6\\sqrt2}=\\frac2{\\sqrt2}=\\sqrt2$.')

t('30', 'wybor', 1, 'II', 'X.2 VIII.3', 'Dany jest graniastosłup prawidłowy sześciokątny $ABCDEFA\'B\'C\'D\'E\'F\'$, w którym krawędź podstawy ma długość $5$. Przekątna $AD\'$ tego graniastosłupa jest nachylona do płaszczyzny podstawy pod kątem $45^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nPole ściany bocznej tego graniastosłupa jest równe', rysunek=fig30(),
  opcje={'A': '$12{,}5$', 'B': '$25$', 'C': '$50$', 'D': '$100$'}, poprawna='C',
  bledy={'A': 'Wysokość graniastosłupa jest równa przekątnej podstawy $AD$, czyli $10$, a ściana boczna jest prostokątem.', 'B': 'Tak byłoby, gdyby wysokość była równa krawędzi podstawy. Kąt $45^\\circ$ daje wysokość równą przekątnej $AD$, czyli $10$.', 'D': 'To kwadrat wysokości. Ściana boczna ma wymiary $5$ na $10$.'},
  hint=['Trójkąt $ADD\'$ jest prostokątny i ma kąt $45^\\circ$. Jakie są jego przyprostokątne?', 'Dłuższa przekątna sześciokąta foremnego jest dwa razy dłuższa od jego boku.'],
  rozwiazanie='$|AD|=2\\cdot5=10$. Trójkąt $ADD\'$ jest prostokątny z kątem $45^\\circ$, więc $|DD\'|=10$. Ściana boczna: $5\\cdot10=50$.')

t('31', 'wybor', 1, 'III', 'XI.1', WYB + '\n\nWszystkich liczb naturalnych trzycyfrowych o sumie cyfr równej $3$ jest',
  opcje={'A': '$8$', 'B': '$4$', 'C': '$5$', 'D': '$6$'}, poprawna='D',
  bledy={'A': 'Pierwszą cyfrą nie może być zero. Wypisz te liczby po kolei.', 'B': 'Brakuje dwóch liczb. Sprawdź kolejno liczby zaczynające się od $3$, od $2$ i od $1$.', 'C': 'Brakuje jednej liczby. Sprawdź, czy na liście jest $111$ oraz $300$.'},
  hint=['Wypisz liczby po kolei, zaczynając od największej możliwej pierwszej cyfry.', 'Pierwsza cyfra: $3$, $2$ albo $1$. Ile zostaje na pozostałe dwie?'], rozwiazanie='$300$, $210$, $201$, $120$, $111$, $102$, czyli $6$ liczb.')

t('32', 'otwarte', 2, 'III', 'XII.1', 'Ze zbioru ośmiu kolejnych liczb naturalnych – od $1$ do $8$ – losujemy kolejno bez zwracania dwa razy po jednej liczbie. Niech $A$ oznacza zdarzenie polegające na tym, że suma wylosowanych liczb jest dzielnikiem liczby $8$.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P(A)=\\frac8{56}=\\frac17$.'},
           {'pkt': 1, 'kryterium': 'Liczba wszystkich zdarzeń elementarnych $|\\Omega|=8\\cdot7$, albo wypisanie wszystkich zdarzeń sprzyjających i żadnego niewłaściwego, albo $|A|=8$, albo sam zapis $P(A)=\\frac8{56}$.'}],
  uwagi=['Same liczby $8$ i $56$ bez wyjaśnienia ich znaczenia: $0$ pkt.'], odpowiedz='$P(A)=\\frac17$',
  hint=['Dzielniki liczby $8$ to $1$, $2$, $4$, $8$. Które z nich mogą być sumą dwóch różnych liczb ze zbioru?', 'Wypisz pary o sumie $4$ i o sumie $8$. Kolejność losowania ma znaczenie.'],
  rozwiazanie='$|\\Omega|=8\\cdot7=56$. Suma dwóch różnych liczb jest co najmniej równa $3$, więc musi być równa $4$ albo $8$: $(1,3),(3,1),(1,7),(7,1),(2,6),(6,2),(3,5),(5,3)$. $|A|=8$, $P(A)=\\frac8{56}=\\frac17$.')

t('33', 'otwarte', 4, 'III', 'XIII V.11', 'Działka ma kształt trapezu. Podstawy $AB$ i $CD$ tego trapezu mają długości $|AB|=400$ m oraz $|CD|=100$ m. Wysokość trapezu jest równa $75$ m, a jego kąty $DAB$ i $ABC$ są ostre.\n\nZ działki postanowiono wydzielić plac w kształcie prostokąta z przeznaczeniem na parking. Dwa z wierzchołków tego prostokąta mają leżeć na podstawie $AB$ tego trapezu, a dwa pozostałe – $E$ oraz $F$ – na ramionach $AD$ i $BC$ trapezu (zobacz rysunek).\n\n**Wyznacz długości boków prostokąta, dla których powierzchnia wydzielonego placu będzie największa. Wyznacz tę największą powierzchnię. Zapisz obliczenia.**\n\n*Wskazówka: aby powiązać ze sobą wymiary prostokąta, skorzystaj z tego, że pole trapezu $ABCD$ jest sumą pól trapezów $ABFE$ oraz $EFCD$: $P_{ABCD}=P_{ABFE}+P_{EFCD}$.*', rysunek=fig33(),
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wyniki: $50$ m $\\times$ $200$ m, $10\\,000$ m².'}, {'pkt': 3, 'kryterium': 'Dziedzina $(0,75]$ i argument, dla którego pole jest największe: $x=50$ m.'},
           {'pkt': 2, 'kryterium': 'Wzór na pole placu w zależności od jednego boku, np. $P(x)=x(400-4x)$.'}, {'pkt': 1, 'kryterium': 'Zależność między wymiarami placu, np. $y=400-4x$.'}],
  odpowiedz='$50$ m $\\times$ $200$ m, $10\\,000$ m²',
  hint=['Oznacz bok prostopadły do $AB$ przez $x$, a $|EF|$ przez $y$. Zapisz pola trzech trapezów i porównaj je według wskazówki.', 'Powinno wyjść $y=400-4x$. Pole $P(x)=x(400-4x)$ to funkcja kwadratowa. Pamiętaj o dziedzinie.'],
  rozwiazanie='$x$ – bok prostopadły do $AB$, $y=|EF|$. $\\frac{400+100}2\\cdot75=\\frac{400+y}2\\cdot x+\\frac{y+100}2\\cdot(75-x)$, czyli $37\\,500=300x+75y+7500$, $y=400-4x$. $P(x)=x(400-4x)=-4x^2+400x$ dla $x\\in(0,75]$. $x_w=\\frac{-400}{-8}=50\\in(0,75]$, $y=200$, $P(50)=10\\,000$. Boki: $50$ m i $200$ m, pole $10\\,000$ m².')

# ---------- kontrola rachunków ----------
near = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
assert sum(abs(x + 5) < 15 for x in range(1, 99)) == 9 and Fr(1, 2) + Fr(1, 3) + Fr(1, 6) == 1 and all((49 * k * k + 7 * k - 2) % 7 == 5 for k in range(-99, 99))
assert 30000 * Fr(107, 100) ** 2 - 30000 == 4347 and math.log2(1 / 8) + 2 == -1 and near((1 + 5 ** .5) ** 2 - (1 - 5 ** .5) ** 2, 4 * 5 ** .5)
for x in (Fr(5), Fr(-2, 3)): assert (x * x + x) / (x - 2) ** 2 * (x - 2) / x == (x + 1) / (x - 2)
assert [x for x in (Fr(i, 4) for i in range(-20, 20)) if x * (2 * x - 1) < 2 * x] == [Fr(i, 4) for i in range(1, 6)] and [x for x in range(-9, 9) if x ** 3 + 4 * x * x - 9 * x - 36 == 0] == [-4, -3, 3]
assert [x for x in range(-9, 9) if x * x != 4 and (x * x - 3 * x) * (x + 2) == 0] == [0, 3] and 2 * -2 + 3 == -1 and Fr(3 + 1, 4 + 3) == Fr(4, 7)
def f13(x):
    for L in F13:
        if L[0][0] < x < L[-1][0]:
            for (a, b), (c, d) in zip(L, L[1:]):
                if a <= x <= c: return b + Fr(d - b) * Fr(x - a) / (c - a)
S = [Fr(i, 10) for i in range(-60, 61)]; V = [f13(x) for x in S if f13(x) is not None]
assert min(V) == -3 and max(V) == 3 and -1 in V and 1 in V and not any(-1 < v < 1 for v in V) and [x for x in S if f13(x) is not None and f13(x) < -1] == [x for x in S if -5 < x < -3]
assert near(200 * .6 ** 3, 43.2) and near(.6 ** (.25 * 2), (3 / 5) ** .5) and sum(Fr(n - 2, 3) < 10 for n in range(1, 99)) == 31 and 2 * 4 == 1 + 2 + 5
assert 3.75 - 7.5 + 15 == 11.25 and near(math.cos(1) - math.cos(1) * math.sin(1) ** 2, math.cos(1) ** 3)
a, b, c = (math.sin(math.radians(k)) for k in (30, 45, 105)); P20 = a * b * c / 2; assert near(r2 / 4 * a * c, P20 * 1) and near(b * c / 4, P20)
assert near(28 ** .5 * 21 ** .5 / 7, 12 ** .5) and near((4.5 / 1.5) ** 2, 9) and near(8 * r3 * 10 * math.sin(math.radians(135)), 40 * 6 ** .5)
assert (4 ** 2 + 8 ** 2) / 2 == 40 and near(math.dist((1, 7), (3, 1)) * 3, math.dist((3, 1), (9, -17))) and near(math.dist((1, 7), (9, -17)), 4 * math.dist((1, 7), (3, 1)))
assert 36 * 12 / 3 == 144 and near(12 / (6 * r2), r2) and sum(sum(map(int, str(n))) == 3 for n in range(100, 1000)) == 6
om = list(permutations(range(1, 9), 2)); assert Fr(sum(8 % (i + j) == 0 for i, j in om), len(om)) == Fr(1, 7)
for x in range(1, 76): y = 400 - 4 * x; assert 500 * 75 == (400 + y) * x + (y + 100) * (75 - x)
assert max(range(1, 76), key=lambda x: x * (400 - 4 * x)) == 50 and 50 * 200 == 10000
assert sum(z['pkt'] for z in A.T) == 46

A.zapisz()
