#!/usr/bin/env python3
"""Arkusz CKE PP sierpień 2023 (termin poprawkowy, formuła 2023) → matura/data/arkusze/PP-2023-08.json.
Treść i klucz: CKE (sierpień 2023). Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura."""
import math
from fractions import Fraction as Fr
from itertools import permutations
from wspolne import Arkusz, luka, WYB, PF
from rysunki import Svg, Graph, SHADE, INK, GRID, arrow_defs

A = Arkusz('PP-2023-08', 'Matura poprawkowa PP, sierpień 2023', 'CKE, egzamin maturalny z matematyki, poziom podstawowy, sierpień 2023 (termin poprawkowy), zad. ', pkt=46, kolejnosc=5.9)
t = A.task
POZA = 'Zagadnienie spoza podstawy programowej z 2024 r.'
PLACE = [(4800, 10), (5100, 36), (5500, 5), (5900, 25), (6400, 18), (7500, 4), (8600, 2)]


# ---------- rysunki ----------
def os_liczb(zewn, a, b):
    s = Svg(280, 54); y = 30; X = lambda v: 100 + 16 * v
    s.add(arrow_defs())
    for x0, x1 in ([(14, X(a)), (X(b), 252)] if zewn else [(X(a), X(b))]):
        s.add(f'<rect x="{x0}" y="{y - 13}" width="{x1 - x0}" height="13" fill="{SHADE}"/>'); s.line((x0, y - 13), (x1, y - 13), w=1.1)
    for c in (a, b): s.line((X(c), y - 13), (X(c), y), w=1.1)
    s.add(f'<line x1="8" y1="{y}" x2="268" y2="{y}" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/>')
    for i in range(-3, 8): s.line((X(i), y - 3), (X(i), y + 3), w=1)
    for c in (a, b): s.dot((X(c), y), True)
    for v in (-3, 0, 3, 7): s.text((X(v), y + 18), str(v).replace('-', '−'), italic=False)
    s.text((266, y + 18), 'x')
    return s.svg()


F14 = [[(-7, 4), (-5, 4)], [(-4, 4), (-1, 4), (4, -1)], [(5, 1), (7, 6)]]
def lam(L, u=21, **k):
    g = Graph(-7, 7, -6, 6, u=u, **k)
    for K in L:
        for p, q in zip(K, K[1:]): g.seg(p, q)
        g.pt(K[0]); g.pt(K[-1])
    return g
def fig14():
    g = lam(F14); g.text(g.P(3.2, 5), 'y = f(x)'); return g.svg()
OP = {'A': [[(-7, 1), (-5, 6)], [(-4, -1), (1, 4), (4, 4)], [(5, 4), (7, 4)]], 'B': [[(-7, 6), (-5, 1)], [(-4, -1), (1, 4), (4, 4)], [(5, 4), (7, 4)]],
      'C': [[(-7, -6), (-5, -6)], [(-4, -6), (-1, -6), (4, -1)], [(5, 1), (7, -4)]], 'D': [[(-7, -4), (-5, -4)], [(-4, -4), (-1, -4), (4, 1)], [(5, -1), (7, -6)]]}


def fig24():
    s = Svg(290, 130); k = 25; P = lambda x, y: (22 + x * k, 106 - y * k); h = 2 * 3 ** .5
    A_, B, C, D = P(0, 0), P(10, 0), P(8, h), P(2, h)
    s.angle(A_, B, D, r=30, label='60°', lr=19); s.angle(B, C, A_, r=30, label='60°', lr=19); s.poly([A_, B, C, D])
    for p, n, dx, dy, it in ((A_, 'A', -9, 15, 1), (B, 'B', 9, 15, 1), (C, 'C', 5, -6, 1), (D, 'D', -5, -6, 1), (P(5, h), '6', 0, -6, 0), (P(1, h / 2), '4', -10, 0, 0)):
        s.text((p[0] + dx, p[1] + dy), n, italic=bool(it))
    return s.svg()


def fig32():
    s = Svg(330, 236, 12); L, B, T, R = 64, 184, 16, 322; ux = (R - L) / 7; uy = (B - T) / 40
    for v in range(0, 41, 5): s.line((L, B - v * uy), (R, B - v * uy), w=.6, color=GRID); s.text((L - 7, B - v * uy + 4), str(v), italic=False, anchor='end')
    for i, (z, n) in enumerate(PLACE):
        x = L + (i + .5) * ux
        s.add(f'<rect x="{x - 8:.1f}" y="{B - n * uy:.1f}" width="16" height="{n * uy:.1f}" fill="{SHADE}" stroke="{INK}" stroke-width="1.1"/>')
        s.text((x, B - n * uy - 4), str(n), italic=False); s.text((x, B + 16), str(z), italic=False)
    s.line((L, T), (L, B), w=1.2); s.line((L, B), (R, B), w=1.2)
    s.text(((L + R) / 2, 226), 'wynagrodzenie brutto za styczeń 2023 (w zł)', italic=False); s.text((2, 10), 'liczba pracowników', italic=False, anchor='start')
    return s.svg()


# ---------- zadania ----------
t('1', 'wybor', 1, 'II', 'I.7', 'Dana jest nierówność\n$$|x-5|\\lt2.$$\nNa którym rysunku poprawnie zaznaczono na osi liczbowej zbiór wszystkich liczb rzeczywistych spełniających powyższą nierówność? Wybierz właściwą odpowiedź spośród podanych.',
  szerokie=1, opcje={'A': os_liczb(True, -3, 7), 'B': os_liczb(False, -3, 7), 'C': os_liczb(True, 3, 7), 'D': os_liczb(False, 3, 7)}, poprawna='D',
  bledy={'A': 'Szukamy liczb odległych od $5$ o mniej niż $2$, więc leżą one po obu stronach piątki, blisko niej.', 'B': 'Lewy koniec to $5-2=3$, a nie $-3$. Sprawdź na przykład $x=0$: $|0-5|=5$.', 'C': 'To rozwiązanie nierówności $|x-5|\\gt2$.'},
  hint=['$|x-5|$ to odległość liczby $x$ od liczby $5$ na osi.', 'Szukamy liczb odległych od $5$ o mniej niż $2$.'],
  rozwiazanie='$|x-5|\\lt2$, gdy $-2\\lt x-5\\lt2$, czyli $3\\lt x\\lt7$. Rysunek D.')

t('2', 'wybor', 1, 'I', 'I.4 I.3', WYB + '\n\nLiczba $3\\sqrt{45}-\\sqrt{20}$ jest równa',
  opcje={'A': '$(7\\cdot5)^{\\frac12}$', 'B': '$5^{\\frac12}$', 'C': '$7$', 'D': '$7\\cdot5^{\\frac12}$'}, poprawna='D',
  bledy={'A': '$(7\\cdot5)^{\\frac12}=\\sqrt{35}$. W liczbie $7\\sqrt5$ siódemka nie stoi pod pierwiastkiem.', 'B': 'To $3\\sqrt5-2\\sqrt5$. Pominięto trójkę przed pierwiastkiem z $45$: $3\\sqrt{45}=9\\sqrt5$.', 'C': 'Po odjęciu zostaje jeszcze czynnik $\\sqrt5$: $9\\sqrt5-2\\sqrt5=7\\sqrt5$.'},
  hint=['Wyłącz czynniki przed pierwiastek: $45=9\\cdot5$, $20=4\\cdot5$.', '$5^{\\frac12}=\\sqrt5$.'],
  rozwiazanie='$3\\sqrt{45}-\\sqrt{20}=9\\sqrt5-2\\sqrt5=7\\sqrt5=7\\cdot5^{\\frac12}$.')

t('3', 'wybor', 1, 'I', 'I.9', WYB + '\n\nLiczba $\\log_{25}1-\\dfrac12\\log_{25}5$ jest równa',
  opcje={'A': '$\\left(-\\dfrac14\\right)$', 'B': '$\\left(-\\dfrac12\\right)$', 'C': '$\\dfrac14$', 'D': '$\\dfrac12$'}, poprawna='A',
  bledy={'B': '$\\log_{25}5=\\frac12$, a w zadaniu jest jeszcze czynnik $\\frac12$ przed logarytmem.', 'C': '$\\log_{25}1=0$, więc od zera odejmujemy liczbę dodatnią. Wynik jest ujemny.', 'D': '$\\log_{25}1=0$, a $\\frac12\\log_{25}5=\\frac14$. Sprawdź także znak.'},
  hint=['Do której potęgi trzeba podnieść $25$, aby otrzymać $1$? A do której, aby otrzymać $5$?', '$\\log_{25}1=0$, $\\log_{25}5=\\frac12$.'],
  rozwiazanie='$\\log_{25}1=0$, a $\\log_{25}5=\\frac12$, bo $25^{\\frac12}=5$. Wynik: $0-\\frac12\\cdot\\frac12=-\\frac14$.')

t('4', 'otwarte', 2, 'IV', 'I.2', '**Wykaż, że dla każdej liczby naturalnej $n\\ge1$ liczba $3n^3+18n^2+15n$ jest podzielna przez $6$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Uzasadnienie, że liczba $3n^3+18n^2+15n$ jest podzielna przez $3$ oraz przez $2$.'},
           {'pkt': 1, 'kryterium': 'Postać $3n(n^2+6n+5)$ albo $3n(n+1)(n+5)$, albo uzasadnienie podzielności tylko przez $3$ lub tylko przez $2$, albo pełne rozumowanie tylko dla liczb parzystych (lub tylko nieparzystych).'}],
  uwagi=['Sprawdzenie tezy tylko dla wybranych wartości $n$: $0$ pkt.'], odpowiedz='dowód',
  hint=['Wyłącz $3n$ przed nawias i rozłóż trójmian na czynniki.', 'Popatrz na iloczyn $n(n+1)$. Co wiadomo o dwóch kolejnych liczbach naturalnych?'],
  rozwiazanie='$3n^3+18n^2+15n=3n(n^2+6n+5)=3\\cdot n(n+1)\\cdot(n+5)$. Liczby $n$ i $n+1$ są kolejne, więc jedna z nich jest parzysta i $n(n+1)=2k$ dla pewnej liczby całkowitej $k$. Zatem liczba jest równa $6k(n+5)$, czyli dzieli się przez $6$.')

t('5', 'wybor', 1, 'I', 'I.4 I.1', WYB + '\n\nWartość wyrażenia $\\dfrac{3^{-1}}{\\left(-\\frac19\\right)^{-2}}\\cdot81$ jest równa',
  opcje={'A': '$\\dfrac13$', 'B': '$\\left(-\\dfrac13\\right)$', 'C': '$3$', 'D': '$(-3)$'}, poprawna='A',
  bledy={'B': 'Potęga o wykładniku parzystym jest dodatnia: $\\left(-\\frac19\\right)^{-2}=(-9)^2=81$.', 'C': '$3^{-1}$ to odwrotność trójki, czyli $\\frac13$.', 'D': '$3^{-1}=\\frac13$, a $\\left(-\\frac19\\right)^{-2}=81$. Obie liczby są dodatnie.'},
  hint=['Ujemny wykładnik oznacza odwrotność podstawy.', '$\\left(-\\frac19\\right)^{-2}=(-9)^2$.'],
  rozwiazanie='$3^{-1}=\\frac13$, $\\left(-\\frac19\\right)^{-2}=(-9)^2=81$, więc $\\frac13:81\\cdot81=\\frac13$.')

t('6', 'wybor', 1, 'I', 'II.1 I.3', WYB + '\n\nWartość wyrażenia $(2-\\sqrt3)^2-(\\sqrt3-2)^2$ jest równa',
  opcje={'A': '$(-2\\sqrt3)$', 'B': '$0$', 'C': '$6$', 'D': '$8\\sqrt3$'}, poprawna='B',
  bledy={'A': 'Oba kwadraty są równe $7-4\\sqrt3$, więc ich różnica to $0$.', 'C': 'Kwadrat różnicy zawiera wszystkie trzy składniki. Oba nawiasy dają $7-4\\sqrt3$.', 'D': 'Tak wychodzi po pomyleniu znaku podwojonego iloczynu: $(\\sqrt3-2)^2=3-4\\sqrt3+4$, z minusem.'},
  hint=['Porównaj liczby $2-\\sqrt3$ i $\\sqrt3-2$.', 'Liczby przeciwne mają równe kwadraty.'],
  rozwiazanie='$\\sqrt3-2=-(2-\\sqrt3)$, a kwadraty liczb przeciwnych są równe. Różnica wynosi $0$.')

t('7', 'wybor', 1, 'I', 'II.4', WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od $0$ wartość wyrażenia $\\dfrac1{2x}-x$ jest równa wartości wyrażenia',
  opcje={'A': '$\\dfrac1x$', 'B': '$\\dfrac{1-x}{2x}$', 'C': '$\\dfrac{1-2x^2}{2x}$', 'D': '$-\\dfrac1{2x}$'}, poprawna='C',
  bledy={'A': 'Nie wolno odjąć $x$ od mianownika. Najpierw sprowadź oba składniki do wspólnego mianownika.', 'B': 'Aby zapisać $x$ z mianownikiem $2x$, trzeba licznik także pomnożyć przez $2x$: $x=\\frac{2x^2}{2x}$.', 'D': 'Sprawdź dla $x=1$: $\\frac12-1=-\\frac12$ się zgadza, ale dla $x=2$ otrzymujesz $\\frac14-2$, a nie $-\\frac14$.'},
  hint=['Sprowadź oba składniki do wspólnego mianownika $2x$.', '$x=\\frac{x\\cdot2x}{2x}$.'],
  rozwiazanie='$\\frac1{2x}-x=\\frac1{2x}-\\frac{2x^2}{2x}=\\frac{1-2x^2}{2x}$.')

t('8', 'wybor', 1, 'I', 'III.1 III.5', WYB + '\n\nRównanie\n$$\\frac{(x^2-3x)(x^2+1)}{x^2-25}=0$$\nw zbiorze liczb rzeczywistych ma dokładnie',
  opcje={'A': 'jedno rozwiązanie.', 'B': 'dwa rozwiązania.', 'C': 'trzy rozwiązania.', 'D': 'cztery rozwiązania.'}, poprawna='B',
  bledy={'A': '$x^2-3x=x(x-3)$ zeruje się dla dwóch liczb: $0$ i $3$.', 'C': 'Czynnik $x^2+1$ jest zawsze dodatni, więc nie daje rozwiązań.', 'D': 'Rozwiązania daje tylko licznik. Liczby $5$ i $-5$ zerują mianownik, więc dla nich wyrażenie nie ma sensu.'},
  hint=['Ułamek jest równy zeru, gdy jego licznik jest zerem, a mianownik nie jest.', '$x^2-3x=x(x-3)$, a $x^2+1$ jest zawsze dodatnie.'],
  rozwiazanie='Założenie: $x\\ne5$ i $x\\ne-5$. $x(x-3)=0$ daje $x=0$ lub $x=3$, a $x^2+1\\gt0$. Obie liczby spełniają założenie, więc są dwa rozwiązania.')

t('9', 'otwarte', 3, 'III', 'III.5', '**Rozwiąż równanie**\n$$3x^3-2x^2-3x+2=0.$$\n**Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-1$, $\\frac23$, $1$.'},
           {'pkt': 2, 'kryterium': 'Rozkład $(3x-2)(x^2-1)=0$ (albo dwa równania) i rozwiązanie jednego z równań, albo rozkład na czynniki liniowe, albo znalezienie pierwiastka i poprawne podzielenie wielomianu przez dwumian.'},
           {'pkt': 1, 'kryterium': 'Rozkład na iloczyn wielomianów stopnia co najwyżej drugiego, np. $(3x-2)(x^2-1)=0$, albo równania $3x-2=0$, $x^2-1=0$, albo jedno rozwiązanie.'}],
  uwagi=['Rozwiązania zapisane jak dla nierówności, w postaci przedziałów: $2$ pkt.', 'Czynnik $3x-2$ zapisany z wykładnikiem $2$: co najwyżej $2$ pkt.'],
  odpowiedz='$x=-1$, $x=\\frac23$, $x=1$',
  hint=['Pogrupuj wyrazy: dwa pierwsze i dwa ostatnie.', '$x^2(3x-2)-(3x-2)=0$.'],
  rozwiazanie='$x^2(3x-2)-(3x-2)=0$, $(3x-2)(x^2-1)=0$. Stąd $x=\\frac23$ lub $x=1$, lub $x=-1$.')

t('10', 'wybor', 1, 'II', 'IV.1', WYB + '\n\nW kartezjańskim układzie współrzędnych $(x,y)$ punkt $(-8,6)$ jest punktem przecięcia prostych o równaniach',
  opcje={'A': '$2x+3y=2$ i $-x+y=-14$.', 'B': '$3x+2y=-12$ i $2x+y=10$.', 'C': '$x+y=-2$ i $x-2y=4$.', 'D': '$x-y=-14$ i $-2x+y=22$.'}, poprawna='D',
  bledy={'A': 'Pierwsze równanie jest spełnione, ale w drugim $-(-8)+6=14$, a nie $-14$.', 'B': 'Pierwsze równanie jest spełnione, ale w drugim $2\\cdot(-8)+6=-10$, a nie $10$.', 'C': 'Pierwsze równanie jest spełnione, ale w drugim $-8-12=-20$, a nie $4$.'},
  hint=['Punkt przecięcia leży na obu prostych, więc spełnia oba równania.', 'Podstaw $x=-8$, $y=6$ do równań z każdej odpowiedzi. Uważaj na znaki.'],
  rozwiazanie='Dla $x=-8$, $y=6$: $x-y=-14$ oraz $-2x+y=16+6=22$. Oba równania są spełnione tylko w odpowiedzi D.')

t('11', 'wybor', 1, 'II', 'V.6', 'Miejscem zerowym funkcji liniowej $f$ jest liczba $1$. Wykres tej funkcji przechodzi przez punkt $(-1,4)$.\n\n' + WYB + '\n\nWzór funkcji $f$ ma postać',
  opcje={'A': '$f(x)=-\\dfrac12x+1$', 'B': '$f(x)=-\\dfrac13x+\\dfrac13$', 'C': '$f(x)=-2x+2$', 'D': '$f(x)=-3x+1$'}, poprawna='C',
  bledy={'A': 'Miejscem zerowym tej funkcji jest $2$.', 'B': 'Miejscem zerowym jest $1$, ale $f(-1)=\\frac23$, a nie $4$.', 'D': '$f(-1)=4$ się zgadza, ale $f(1)=-2$, więc $1$ nie jest miejscem zerowym.'},
  hint=['Zapisz oba warunki: $f(1)=0$ oraz $f(-1)=4$.', 'Oblicz współczynnik kierunkowy prostej przechodzącej przez punkty $(1,0)$ i $(-1,4)$.'],
  rozwiazanie='$a=\\frac{0-4}{1-(-1)}=-2$, a z warunku $f(1)=0$ mamy $b=2$. $f(x)=-2x+2$.')

t('12', 'wybor', 1, 'I', 'V.2', 'Funkcja $f$ jest określona dla każdej liczby rzeczywistej $x$ wzorem $f(x)=\\dfrac{x-k}{x^2+1}$, gdzie $k$ jest pewną liczbą rzeczywistą. Ta funkcja spełnia warunek $f(1)=2$.\n\n' + WYB + '\n\nWartość współczynnika $k$ we wzorze tej funkcji jest równa',
  opcje={'A': '$(-3)$', 'B': '$3$', 'C': '$(-4)$', 'D': '$4$'}, poprawna='A',
  bledy={'B': 'Z równania $1-k=4$ wynika $k=-3$. Dla $k=3$ byłoby $f(1)=-1$.', 'C': '$1-k=4$, więc $k=1-4=-3$.', 'D': 'Liczbie $4$ jest równe całe wyrażenie $1-k$, a nie samo $k$.'},
  hint=['Podstaw $x=1$ do wzoru funkcji.', 'Rozwiąż równanie $\\frac{1-k}2=2$.'],
  rozwiazanie='$f(1)=\\frac{1-k}2=2$, więc $1-k=4$ i $k=-3$.')

t('13', 'wybor', 1, 'II', 'V.8 V.2', 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=(x-13)^2-256$. Jednym z miejsc zerowych tej funkcji jest liczba $(-3)$.\n\n' + WYB + '\n\nDrugim miejscem zerowym funkcji $f$ jest liczba',
  opcje={'A': '$(-29)$', 'B': '$(-23)$', 'C': '$23$', 'D': '$29$'}, poprawna='D',
  bledy={'A': 'Osią symetrii paraboli jest prosta $x=13$, a nie $x=-13$, dlatego drugie miejsce zerowe leży na prawo od $13$.', 'B': 'Miejsca zerowe są równo oddalone od $13$. Odległość liczby $-3$ od $13$ to $16$.', 'C': 'Odległość liczby $-3$ od $13$ to $16$, a nie $10$.'},
  hint=['Miejsca zerowe leżą symetrycznie względem pierwszej współrzędnej wierzchołka.', 'Odległość $-3$ od $13$ to $16$. Odłóż tyle samo po drugiej stronie.'],
  rozwiazanie='$(x-13)^2=256=16^2$, więc $x-13=-16$ lub $x-13=16$. Stąd $x=-3$ lub $x=29$.')

W14 = 'W kartezjańskim układzie współrzędnych $(x,y)$ narysowano wykres funkcji $y=f(x)$ (zobacz rysunek).'
t('14.1', 'wybor', 1, 'II', 'V.4', WYB + '\n\nFunkcja $f$ jest rosnąca w przedziale', wstep=W14, rysunek=fig14(),
  opcje={'A': '$[-5,4]$', 'B': '$[5,7]$', 'C': '$[1,5]$', 'D': '$[-1,5]$'}, poprawna='B',
  bledy={'A': 'Funkcja nie jest określona w całym tym przedziale. Tam, gdzie jest określona, najpierw jest stała, a potem maleje.', 'C': 'Od $1$ do $4$ wykres opada, więc funkcja maleje.', 'D': 'Od $-1$ do $4$ wykres opada, więc funkcja maleje.'},
  hint=['Czytaj wykres od lewej do prawej. Gdzie się wznosi?', 'Przedziały monotoniczności podajemy za pomocą argumentów, czyli odczytujemy z osi $Ox$.'],
  rozwiazanie='Wykres wznosi się tylko na odcinku od punktu $(5,1)$ do punktu $(7,6)$. Funkcja jest rosnąca w przedziale $[5,7]$.')
_pr = lambda a, b, l, p: [f'{l}{a}{s}{b}{p}' for s in ',;'] 
t('14.2', 'krotka', 1, 'II', 'V.4', 'W arkuszu odpowiedź zapisuje się jako sumę przedziałów. Tutaj suma składa się z trzech przedziałów. Wpisz je w kolejności od lewej do prawej, na przykład $(1,2]$.\n\n**Podaj zbiór wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości większe od $1$.**', wstep=W14, rysunek=fig14(),
  luki=[luka('Pierwszy przedział:', '[−7,−5]', *_pr(-7, -5, '[', ']')), luka('Drugi przedział:', '[−4,2)', *_pr(-4, 2, '[', ')')), luka('Trzeci przedział:', '(5,7]', *_pr(5, 7, '(', ']'))],
  schemat=[{'pkt': 1, 'kryterium': 'Poprawny zbiór: $[-7,-5]\\cup[-4,2)\\cup(5,7]$.'}],
  bledy_luk={'1': {'[-7,-4]': 'Między $-5$ a $-4$ funkcja nie jest określona, więc trzeba podać dwa osobne przedziały.', '(-7,-5)': 'Końce tego odcinka należą do wykresu, a wartość $4$ jest większa od $1$, więc oba argumenty należą do zbioru.'},
             '2': {'[-4,2]': '$f(2)=1$, a szukamy wartości większych od $1$.', '[-4,3)': 'Dla $x$ bliskich $3$ wartości są bliskie $0$. Porównuj wykres z prostą $y=1$.', '(-4,2)': 'Punkt $(-4,4)$ należy do wykresu, a $4\\gt1$.'},
             '3': {'[5,7]': '$f(5)=1$, a szukamy wartości większych od $1$.', '(5,7)': 'Punkt $(7,6)$ należy do wykresu, a $6\\gt1$.'}},
  hint=['Poprowadź prostą $y=1$ i zaznacz części wykresu leżące nad nią.', 'Sprawdź każdy koniec osobno. Czy wartość w nim jest większa od $1$, czy równa $1$?'],
  rozwiazanie='Nad prostą $y=1$ leżą: cały odcinek dla $x\\in[-7,-5]$, część łamanej dla $x\\in[-4,2)$, bo $f(2)=1$, oraz odcinek dla $x\\in(5,7]$, bo $f(5)=1$. Zbiór: $[-7,-5]\\cup[-4,2)\\cup(5,7]$.')
t('14.3', 'wybor', 1, 'II', 'V.12', 'Funkcja $g$ jest określona za pomocą funkcji $f$ następująco: $g(x)=f(-x)$ dla każdego $x\\in[-7,-5]\\cup[-4,4]\\cup[5,7]$. Na jednym z rysunków A–D przedstawiono, w kartezjańskim układzie współrzędnych $(x,y)$, wykres funkcji $y=g(x)$.\n\n' + WYB + '\n\nWykres funkcji $y=g(x)$ przedstawiono na rysunku', wstep=W14, rysunek=fig14(),
  opcje={k: lam(L, u=11, size=8).svg() for k, L in OP.items()}, poprawna='B', uwagi=[POZA[:-1] + ' (wykres funkcji $y=f(-x)$).'],
  bledy={'A': 'Fragment dla $x\\in[-7,-5]$ jest przesunięty, a powinien być odbity: $g(-7)=f(7)=6$.', 'C': 'Wartości funkcji $g$ są takie same jak funkcji $f$, a więc $g(-7)=f(7)=6$.', 'D': 'To wykres funkcji $y=-f(x)$, czyli odbicie względem osi $Ox$.'},
  hint=['Oblicz kilka wartości, na przykład $g(-7)=f(7)$ oraz $g(-5)=f(5)$.', 'Wykres funkcji $y=f(-x)$ jest odbiciem wykresu funkcji $f$ względem osi $Oy$.'],
  rozwiazanie='$g(-7)=f(7)=6$, $g(-5)=f(5)=1$, $g(1)=f(-1)=4$. Wykres jest odbiciem wykresu funkcji $f$ względem osi $Oy$: rysunek B.')

t('15', 'uzupelnij', 2, 'II', 'V.4 V.8', 'Funkcje $A$, $B$, $C$, $D$, $E$ oraz $F$ są określone dla każdej liczby rzeczywistej $x$. Wzory tych funkcji podano poniżej.\n\n**A.** $A(x)=-(x-3)^2+2$\n\n**B.** $B(x)=x^2+2$\n\n**C.** $C(x)=-5(x-2)^2$\n\n**D.** $D(x)=(x-2)^2$\n\n**E.** $E(x)=2x^2-8x+10$\n\n**F.** $F(x)=-2x^2+4x$\n\n**Uzupełnij zdanie. Wybierz dwie właściwe odpowiedzi spośród oznaczonych literami A–F i wpisz te litery.**\n\nPrzedział $(-\\infty,2]$ jest zbiorem wartości funkcji … oraz … .',
  luki=[luka('Funkcja:', 'A (druga: F)', 'A', 'F'), luka('oraz funkcja:', 'F (druga: A)', 'A', 'F')], rozne=1,
  schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: A oraz F.'}, {'pkt': 1, 'kryterium': 'Dokładnie jedna poprawna odpowiedź.'}],
  bledy_luk={k: {'B': 'Ramiona tej paraboli są skierowane w górę. Zbiorem wartości jest $[2,+\\infty)$.', 'C': 'Największą wartością jest $0$, a liczba $2$ jest argumentem, dla którego funkcja ją przyjmuje.', 'D': 'Ramiona tej paraboli są skierowane w górę. Zbiorem wartości jest $[0,+\\infty)$.', 'E': 'Najmniejszą wartością jest $E(2)=2$, a ramiona są skierowane w górę. Zbiorem wartości jest $[2,+\\infty)$.'} for k in '12'},
  hint=['Zbiór wartości $(-\\infty,2]$ oznacza ramiona skierowane w dół i wierzchołek o drugiej współrzędnej $2$.', 'W postaci ogólnej oblicz $p=-\\frac b{2a}$, a potem wartość funkcji dla $p$.'],
  rozwiazanie='Ramiona w dół mają parabole A, C i F. Drugie współrzędne wierzchołków: A: $2$, C: $0$, F: $p=1$, $F(1)=-2+4=2$. Odpowiedź: A i F.')

t('16', 'wybor', 1, 'I', 'VI.1', 'Ciąg $(a_n)$ jest określony wzorem $a_n=(-1)^n\\cdot\\dfrac{n+1}2$ dla każdej liczby naturalnej $n\\ge1$.\n\n' + WYB + '\n\nTrzeci wyraz tego ciągu jest równy',
  opcje={'A': '$2$', 'B': '$(-2)$', 'C': '$3$', 'D': '$(-1)$'}, poprawna='B',
  bledy={'A': '$(-1)^3=-1$, więc trzeci wyraz jest ujemny.', 'C': 'Trójka to numer wyrazu. Podstaw ją do wzoru.', 'D': '$(-1)^3=-1$, ale trzeba tę liczbę pomnożyć jeszcze przez $\\frac{3+1}2=2$.'},
  hint=['Podstaw $n=3$ do wzoru.', '$(-1)^3=-1$.'], rozwiazanie='$a_3=(-1)^3\\cdot\\frac{3+1}2=-1\\cdot2=-2$.')

t('17', 'pf', 1, 'III', 'VI.6', PF, wstep='Dany jest ciąg geometryczny $(a_n)$, określony dla każdej liczby naturalnej $n\\ge1$. Pierwszy wyraz tego ciągu jest równy $128$, natomiast iloraz ciągu jest równy $\\left(-\\dfrac12\\right)$.',
  stwierdzenia=['Wyraz $a_{2023}$ jest liczbą ujemną.', 'Różnica $a_3-a_2$ jest równa $96$.'], poprawna='FP',
  bledy_pf={'1': '$a_{2023}=128\\cdot\\left(-\\frac12\\right)^{2022}$, a wykładnik $2022$ jest parzysty, więc wyraz jest dodatni.', '2': '$a_2=-64$, $a_3=32$, a $32-(-64)=96$.'},
  hint=['Wyrazy o numerach nieparzystych i parzystych mają różne znaki. Które są dodatnie?', 'Oblicz $a_2$ i $a_3$. Odejmowanie liczby ujemnej to dodawanie.'],
  rozwiazanie='$a_{2023}=128\\cdot\\left(-\\frac12\\right)^{2022}\\gt0$ (F). $a_2=-64$, $a_3=32$, $a_3-a_2=96$ (P).')

t('18', 'otwarte', 2, 'III', 'VI.7', 'Ciąg $(3x^2+5x,\\ x^2,\\ 20-x^2)$ jest arytmetyczny.\n\n**Oblicz $x$. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $x=-4$.'}, {'pkt': 1, 'kryterium': 'Równanie wynikające z własności ciągu arytmetycznego: $\\frac{3x^2+5x+20-x^2}2=x^2$ albo $x^2-(3x^2+5x)=(20-x^2)-x^2$.'}],
  uwagi=['Pomylenie ciągu arytmetycznego z geometrycznym: $0$ pkt.', 'Pominięcie nawiasu w równaniu $x^2-3x^2+5x=(20-x^2)-x^2$ i konsekwentne rozwiązanie: $1$ pkt.'],
  odpowiedz='$x=-4$',
  hint=['W trzywyrazowym ciągu arytmetycznym środkowy wyraz jest średnią arytmetyczną wyrazów skrajnych.', '$2x^2=(3x^2+5x)+(20-x^2)$.'],
  rozwiazanie='$2x^2=3x^2+5x+20-x^2$, $2x^2=2x^2+5x+20$, $5x=-20$, $x=-4$.')

t('19', 'wybor', 1, 'I', 'VII.2', 'Kąt $\\alpha$ jest ostry i $\\cos\\alpha=\\dfrac{2\\sqrt6}7$.\n\n' + WYB + '\n\nSinus kąta $\\alpha$ jest równy',
  opcje={'A': '$\\dfrac{24}{49}$', 'B': '$\\dfrac57$', 'C': '$\\dfrac{25}{49}$', 'D': '$\\dfrac{\\sqrt6}7$'}, poprawna='B',
  bledy={'A': 'To $\\cos^2\\alpha$.', 'C': 'To $\\sin^2\\alpha$. Trzeba jeszcze obliczyć pierwiastek.', 'D': 'Sprawdź, czy suma kwadratów sinusa i cosinusa jest równa $1$: $\\frac6{49}+\\frac{24}{49}\\ne1$.'},
  hint=['Skorzystaj z jedynki trygonometrycznej.', '$\\sin^2\\alpha=1-\\frac{24}{49}$, a sinus kąta ostrego jest dodatni.'],
  rozwiazanie='$\\sin^2\\alpha=1-\\frac{24}{49}=\\frac{25}{49}$, a $\\sin\\alpha\\gt0$, więc $\\sin\\alpha=\\frac57$.')

t('20', 'wybor', 1, 'III', 'VIII.9', 'Trapez $T_1$, o polu równym $52$ i obwodzie $36$, jest podobny do trapezu $T_2$. Pole trapezu $T_2$ jest równe $13$.\n\n' + WYB + '\n\nObwód trapezu $T_2$ jest równy',
  opcje={'A': '$18$', 'B': '$9$', 'C': '$\\dfrac{169}9$', 'D': '$\\dfrac{52}3$'}, poprawna='A',
  bledy={'B': 'Cztery razy mniejsze jest pole. Obwód zmienia się tak jak długości, czyli dwa razy.', 'C': 'To $\\frac{13^2}{9}$. Obwód zależy od skali podobieństwa, którą trzeba obliczyć z ilorazu pól.', 'D': 'Skala podobieństwa to pierwiastek z ilorazu pól: $\\sqrt{\\frac{13}{52}}=\\frac12$.'},
  hint=['Stosunek pól figur podobnych jest równy kwadratowi skali podobieństwa.', '$k^2=\\frac{13}{52}=\\frac14$.'],
  rozwiazanie='$k^2=\\frac{13}{52}=\\frac14$, więc $k=\\frac12$. Obwód: $\\frac12\\cdot36=18$.')

t('21', 'wybor', 1, 'II', 'VIII.6', 'Koło ma promień równy $3$.\n\n' + WYB + '\n\n**Obwód** wycinka tego koła o kącie środkowym $30^\\circ$ jest równy',
  opcje={'A': '$\\dfrac34\\pi$', 'B': '$\\dfrac12\\pi$', 'C': '$\\dfrac34\\pi+6$', 'D': '$\\dfrac12\\pi+6$'}, poprawna='D',
  bledy={'A': 'To pole wycinka: $\\frac1{12}\\cdot9\\pi$.', 'B': 'To długość samego łuku. Obwód wycinka zawiera jeszcze dwa promienie.', 'C': 'Do promieni dodano pole wycinka. Potrzebna jest długość łuku: $\\frac1{12}\\cdot6\\pi$.'},
  hint=['Z jakich linii składa się brzeg wycinka koła?', 'Łuk to $\\frac{30}{360}$ okręgu. Do jego długości dodaj dwa promienie.'],
  rozwiazanie='Łuk: $\\frac{30}{360}\\cdot2\\pi\\cdot3=\\frac12\\pi$. Dwa promienie: $6$. Obwód: $\\frac12\\pi+6$.')

t('22', 'wybor', 1, 'II', 'VIII.5', 'W okręgu $\\mathcal{O}$ kąt środkowy $\\beta$ oraz kąt wpisany $\\alpha$ są oparte na tym samym łuku. Kąt $\\beta$ ma miarę o $40^\\circ$ większą od kąta $\\alpha$.\n\n' + WYB + '\n\nMiara kąta $\\beta$ jest równa',
  opcje={'A': '$40^\\circ$', 'B': '$80^\\circ$', 'C': '$100^\\circ$', 'D': '$120^\\circ$'}, poprawna='B',
  bledy={'A': 'To miara kąta $\\alpha$, a zarazem różnica między kątami. Kąt $\\beta$ jest od niej dwa razy większy.', 'C': 'Wtedy $\\alpha=50^\\circ$, a różnica byłaby równa $50^\\circ$.', 'D': 'Wtedy $\\alpha=60^\\circ$, a różnica byłaby równa $60^\\circ$.'},
  hint=['Kąt środkowy jest dwa razy większy od kąta wpisanego opartego na tym samym łuku.', 'Rozwiąż równanie $2\\alpha=\\alpha+40^\\circ$.'],
  rozwiazanie='$\\beta=2\\alpha$ i $\\beta=\\alpha+40^\\circ$, więc $\\alpha=40^\\circ$, a $\\beta=80^\\circ$.')

t('23', 'wybor', 1, 'III', 'VIII.7', 'W trójkącie $ABC$ długość boku $AC$ jest równa $3$, a długość boku $BC$ jest równa $4$. Dwusieczna kąta $ACB$ przecina bok $AB$ w punkcie $D$.\n\n' + WYB + '\n\nStosunek $|AD|:|DB|$ jest równy',
  opcje={'A': '$4:3$', 'B': '$4:7$', 'C': '$3:4$', 'D': '$3:7$'}, poprawna='C', uwagi=[POZA[:-1] + ' (twierdzenie o dwusiecznej kąta).'],
  bledy={'A': 'Odcinek $AD$ sąsiaduje z krótszym bokiem $AC$, więc jest krótszy od $DB$.', 'B': 'To stosunek $|DB|:|AB|$.', 'D': 'To stosunek $|AD|:|AB|$.'},
  hint=['Dwusieczna kąta trójkąta dzieli przeciwległy bok proporcjonalnie do dwóch pozostałych boków.', 'Odcinek $AD$ sąsiaduje z bokiem $AC$, a odcinek $DB$ z bokiem $BC$.'],
  rozwiazanie='Z twierdzenia o dwusiecznej kąta $\\frac{|AD|}{|DB|}=\\frac{|AC|}{|BC|}=\\frac34$.')

t('24', 'otwarte', 2, 'III', 'VII.4 VIII.12 VIII.4', 'Dany jest trapez równoramienny $ABCD$, w którym podstawa $CD$ ma długość $6$, ramię $AD$ ma długość $4$, a kąty $BAD$ oraz $ABC$ mają miarę $60^\\circ$ (zobacz rysunek).\n\n**Oblicz pole tego trapezu. Zapisz obliczenia.**', rysunek=fig24(),
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $16\\sqrt3$.'}, {'pkt': 1, 'kryterium': 'Wysokość trapezu $2\\sqrt3$ albo długość $2$ odcinka od wierzchołka $A$ do spodka wysokości, albo podział trapezu na równoległobok i trójkąt równoboczny z zapisaniem pola jako sumy.'}],
  uwagi=['Błędne zastosowanie funkcji trygonometrycznych lub związków w trójkącie o kątach $30^\\circ$, $60^\\circ$, $90^\\circ$: $0$ pkt.'], odpowiedz='$16\\sqrt3$',
  hint=['Poprowadź wysokość z wierzchołka $D$. Powstanie trójkąt o kątach $30^\\circ$, $60^\\circ$, $90^\\circ$.', 'Przyprostokątne tego trójkąta to $2$ i $2\\sqrt3$, więc dłuższa podstawa ma długość $2+6+2$.'],
  rozwiazanie='Wysokość: $4\\sin60^\\circ=2\\sqrt3$. Rzut ramienia na podstawę: $4\\cos60^\\circ=2$, więc $|AB|=6+2\\cdot2=10$. Pole: $\\frac{10+6}2\\cdot2\\sqrt3=16\\sqrt3$.')

t('25', 'wybor', 1, 'III', 'IX.1', 'W kartezjańskim układzie współrzędnych $(x,y)$ dane są prosta $k$ o równaniu $y=\\dfrac34x-\\dfrac74$ oraz punkt $P=(12,-1)$.\n\n' + WYB + '\n\nProsta przechodząca przez punkt $P$ i równoległa do prostej $k$ ma równanie',
  opcje={'A': '$y=-\\dfrac34x+8$', 'B': '$y=\\dfrac34x-10$', 'C': '$y=\\dfrac43x-17$', 'D': '$y=-\\dfrac43x+15$'}, poprawna='B',
  bledy={'A': 'Proste równoległe mają ten sam współczynnik kierunkowy: $\\frac34$, a nie $-\\frac34$.', 'C': 'Współczynnik kierunkowy prostej równoległej się nie zmienia. Pozostaje $\\frac34$.', 'D': 'To równanie prostej prostopadłej do $k$, przechodzącej przez punkt $P$.'},
  hint=['Jaki współczynnik kierunkowy mają proste równoległe?', 'Zapisz $y=\\frac34x+b$ i podstaw współrzędne punktu $P$.'],
  rozwiazanie='$y=\\frac34x+b$, $-1=\\frac34\\cdot12+b=9+b$, więc $b=-10$. $y=\\frac34x-10$.')

t('26', 'wybor', 1, 'II', 'IX.4', 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest okrąg $\\mathcal{O}$ o środku $S=(-1,2)$ i promieniu $3$.\n\n' + WYB + '\n\nOkrąg $\\mathcal{O}$ jest określony równaniem',
  opcje={'A': '$(x-1)^2+(y+2)^2=9$', 'B': '$(x-1)^2+(y+2)^2=3$', 'C': '$(x+1)^2+(y-2)^2=9$', 'D': '$(x+1)^2+(y-2)^2=3$'}, poprawna='C',
  bledy={'A': 'Ten okrąg ma środek $(1,-2)$. We wzorze odejmujemy współrzędne środka: $x-(-1)=x+1$.', 'B': 'Środkiem tego okręgu jest $(1,-2)$, a po prawej stronie powinien stać kwadrat promienia.', 'D': 'Środek się zgadza, ale po prawej stronie powinien stać kwadrat promienia: $3^2=9$.'},
  hint=['Równanie okręgu o środku $(a,b)$ i promieniu $r$: $(x-a)^2+(y-b)^2=r^2$.', '$x-(-1)=x+1$, $r^2=9$.'],
  rozwiazanie='$(x-(-1))^2+(y-2)^2=3^2$, czyli $(x+1)^2+(y-2)^2=9$.')

t('27', 'krotka', 1, 'IV', 'IX.1', 'W kartezjańskim układzie współrzędnych $(x,y)$ proste o równaniach:\n\n• $y=\\sqrt3x+6$\n\n• $y=-\\sqrt3x+6$\n\n• $y=-\\dfrac1{\\sqrt3}x-2$\n\nprzecinają się w punktach, które są wierzchołkami trójkąta $KLM$.\n\n**Dokończ zdanie tak, aby było prawdziwe. Wybierz odpowiedź A albo B oraz jej uzasadnienie 1., 2. albo 3.**\n\nTrójkąt $KLM$ jest\n\n**A.** równoramienny,\n\n**B.** prostokątny,\n\nponieważ\n\n**1.** oś $Ox$ przechodzi przez jeden z wierzchołków tego trójkąta i środek jednego z boków tego trójkąta.\n\n**2.** dwie z tych prostych są prostopadłe.\n\n**3.** oś $Oy$ zawiera dwusieczną tego trójkąta.',
  luki=[luka('Litera (A albo B):', 'B', 'B', 'b'), luka('Numer (1, 2 albo 3):', '2', '2', '2.')],
  schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: B2.'}],
  bledy_luk={'1': {'A': 'Proste są nachylone do osi $Ox$ pod kątami $60^\\circ$, $120^\\circ$ i $150^\\circ$, więc kąty trójkąta to $60^\\circ$, $30^\\circ$ i $90^\\circ$.'},
             '2': {'1': 'Oś $Ox$ rzeczywiście przechodzi przez wierzchołek $(-2\\sqrt3,0)$ i środek przeciwległego boku, ale z tego nie wynika, że trójkąt jest prostokątny.', '3': 'Oś $Oy$ rzeczywiście zawiera dwusieczną, ale z tego nie wynika, że trójkąt jest prostokątny.'}},
  hint=['Porównaj współczynniki kierunkowe prostych parami.', 'Proste są prostopadłe, gdy iloczyn ich współczynników kierunkowych jest równy $-1$.'],
  rozwiazanie='$\\sqrt3\\cdot\\left(-\\frac1{\\sqrt3}\\right)=-1$, więc pierwsza i trzecia prosta są prostopadłe. Trójkąt jest prostokątny. Odpowiedź B2.')

t('28', 'wybor', 1, 'III', 'IX.2 VIII.4', 'W kartezjańskim układzie współrzędnych $(x,y)$ punkt $A=(-1,-4)$ jest wierzchołkiem równoległoboku $ABCD$. Punkt $S=(2,2)$ jest środkiem symetrii tego równoległoboku.\n\n' + WYB + '\n\nDługość przekątnej $AC$ równoległoboku $ABCD$ jest równa',
  opcje={'A': '$\\sqrt5$', 'B': '$2\\sqrt5$', 'C': '$3\\sqrt5$', 'D': '$6\\sqrt5$'}, poprawna='D',
  bledy={'A': '$\\sqrt{1^2+(-2)^2}$ wychodzi po dodaniu współrzędnych zamiast odjęcia. Różnice to $2-(-1)=3$ oraz $2-(-4)=6$.', 'B': 'Sprawdź różnice współrzędnych: $2-(-1)=3$ oraz $2-(-4)=6$.', 'C': 'To długość odcinka $AS$, czyli połowa przekątnej.'},
  hint=['Środkiem symetrii równoległoboku jest punkt przecięcia przekątnych, który dzieli je na połowy.', 'Oblicz $|AS|$ i podwój wynik.'],
  rozwiazanie='$|AS|=\\sqrt{3^2+6^2}=3\\sqrt5$. Punkt $S$ jest środkiem przekątnej, więc $|AC|=6\\sqrt5$.')

W29 = 'Każda krawędź graniastosłupa prawidłowego sześciokątnego ma długość równą $6$.'
t('29.1', 'wybor', 1, 'II', 'X.5 VIII.3', WYB + '\n\nPole powierzchni całkowitej tego graniastosłupa jest równe', wstep=W29,
  opcje={'A': '$216+18\\sqrt3$', 'B': '$216+54\\sqrt3$', 'C': '$216+216\\sqrt3$', 'D': '$216+108\\sqrt3$'}, poprawna='D',
  bledy={'A': 'Sześciokąt foremny składa się z sześciu trójkątów równobocznych, a nie z jednego. Pole jednego to $9\\sqrt3$.', 'B': 'Graniastosłup ma dwie podstawy, a $54\\sqrt3$ to pole jednej.', 'C': 'Pole trójkąta równobocznego o boku $6$ to $\\frac{36\\sqrt3}4=9\\sqrt3$. Dwie podstawy to dwanaście takich trójkątów.'},
  hint=['Ściany boczne to sześć kwadratów o boku $6$.', 'Podstawa składa się z sześciu trójkątów równobocznych o boku $6$.'],
  rozwiazanie='Ściany boczne: $6\\cdot6^2=216$. Podstawa: $6\\cdot\\frac{6^2\\sqrt3}4=54\\sqrt3$. Razem: $216+108\\sqrt3$.')
t('29.2', 'otwarte', 1, 'II', 'X.2 VIII.3', '**Oblicz cosinus kąta nachylenia dłuższej przekątnej tego graniastosłupa do płaszczyzny podstawy graniastosłupa. Zapisz obliczenia.**', wstep=W29,
  schemat=[{'pkt': 1, 'kryterium': 'Poprawna metoda i wynik: $\\frac2{\\sqrt5}$ (czyli $\\frac{2\\sqrt5}5$).'}], odpowiedz='$\\frac{2\\sqrt5}5$',
  hint=['Rzutem dłuższej przekątnej graniastosłupa na podstawę jest dłuższa przekątna sześciokąta. Ma ona długość $2\\cdot6$.', 'Przekątna graniastosłupa jest przeciwprostokątną trójkąta o przyprostokątnych $12$ i $6$.'],
  rozwiazanie='Dłuższa przekątna podstawy: $12$. Dłuższa przekątna graniastosłupa: $\\sqrt{12^2+6^2}=6\\sqrt5$. $\\cos\\alpha=\\frac{12}{6\\sqrt5}=\\frac2{\\sqrt5}=\\frac{2\\sqrt5}5$.')

t('30', 'wybor', 1, 'III', 'XI.2', WYB + '\n\nWszystkich liczb naturalnych czterocyfrowych, w których zapisie dziesiętnym cyfry się **nie powtarzają**, jest',
  opcje={'A': '$9\\cdot10\\cdot10\\cdot10\\cdot10$', 'B': '$9\\cdot9\\cdot9\\cdot9$', 'C': '$10\\cdot9\\cdot8\\cdot7$', 'D': '$9\\cdot9\\cdot8\\cdot7$'}, poprawna='D',
  bledy={'A': 'Ten iloczyn dopuszcza powtórzenia cyfr i ma o jeden czynnik za dużo.', 'B': 'Z każdą kolejną cyfrą wybór się zmniejsza, bo wykorzystanych cyfr nie wolno powtórzyć.', 'C': 'Pierwszą cyfrą nie może być $0$, więc możliwości jest $9$, a nie $10$.'},
  hint=['Zacznij od pierwszej cyfry. Która cyfra nie może tam stać?', 'Na drugim miejscu może już stać $0$, ale nie może powtórzyć się pierwsza cyfra.'],
  rozwiazanie='Pierwsza cyfra: $9$ możliwości (bez zera). Druga: $9$ (dowolna oprócz pierwszej). Trzecia: $8$, czwarta: $7$. Razem $9\\cdot9\\cdot8\\cdot7$.')

t('31', 'otwarte', 2, 'III', 'XII.1', 'Ze zbioru pięciu liczb $\\{1,2,3,4,5\\}$ losujemy bez zwracania kolejno dwa razy po jednej liczbie.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że obie wylosowane liczby są nieparzyste. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P(A)=\\frac6{20}=\\frac3{10}$.'},
           {'pkt': 1, 'kryterium': 'Liczba wszystkich zdarzeń elementarnych $|\\Omega|=5\\cdot4$ (albo ich wypisanie, tabela, pełne drzewo), albo wszystkie zdarzenia sprzyjające i żadne niewłaściwe, albo $|A|=6$, albo sam zapis $P(A)=\\frac6{20}$.'}],
  uwagi=['Same liczby $6$ i $20$ bez wyjaśnienia ich znaczenia: $0$ pkt.'], odpowiedz='$P(A)=\\frac3{10}$',
  hint=['Wylosowanej liczby nie zwracamy. Ile jest możliwości za drugim razem?', 'Nieparzyste są trzy liczby: $1$, $3$, $5$.'],
  rozwiazanie='$|\\Omega|=5\\cdot4=20$. Nieparzyste są $1,3,5$, więc $|A|=3\\cdot2=6$. $P(A)=\\frac6{20}=\\frac3{10}$.')

t('32', 'wybor', 1, 'II', 'XII.2', 'Na diagramie przedstawiono rozkład wynagrodzenia brutto wszystkich stu pracowników pewnej firmy za styczeń $2023$ roku.\n\n' + WYB + '\n\nŚrednia wynagrodzenia brutto wszystkich pracowników tej firmy za styczeń $2023$ roku jest równa', rysunek=fig32(),
  opcje={'A': '$5\\,690$ zł', 'B': '$5\\,280$ zł', 'C': '$6\\,257$ zł', 'D': '$5\\,900$ zł'}, poprawna='A',
  bledy={'B': 'Wykonaj obliczenia jeszcze raz: suma wszystkich wynagrodzeń to $569\\,000$ zł, a pracowników jest $100$.', 'C': 'To w przybliżeniu średnia siedmiu kwot podpisanych pod słupkami. Trzeba uwzględnić, ilu pracowników otrzymało każdą z nich.', 'D': 'To jedna z kwot na diagramie. Średnią oblicza się ze wszystkich wynagrodzeń.'},
  hint=['Każdą kwotę pomnóż przez liczbę pracowników, którzy ją otrzymali.', 'Sumę podziel przez $100$.'],
  rozwiazanie='Suma: $48\\,000+183\\,600+27\\,500+147\\,500+115\\,200+30\\,000+17\\,200=569\\,000$ zł. Średnia: $\\frac{569\\,000}{100}=5\\,690$ zł.')

t('33', 'otwarte', 4, 'III', 'XIII V.11', 'Zakład stolarski produkuje krzesła, które sprzedaje po $196$ złotych za sztukę. Właściciel, na podstawie analizy rzeczywistych wpływów i wydatków, stwierdził, że:\n\n• przychód $P$ (w złotych) ze sprzedaży $x$ krzeseł można opisać funkcją $P(x)=196x$\n\n• koszt $K$ (w złotych) produkcji $x$ krzeseł dziennie można opisać funkcją $K(x)=4x^2+4x+240$\n\nDziennie w zakładzie można wyprodukować co najwyżej $30$ krzeseł.\n\n**Oblicz, ile krzeseł powinien dziennie sprzedawać zakład, aby zysk ze sprzedaży krzeseł wyprodukowanych przez ten zakład w ciągu jednego dnia był możliwie największy. Oblicz ten największy zysk. Zapisz obliczenia.**\n\n*Wskazówka: przyjmij, że zysk jest różnicą przychodu i kosztów.*',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $24$ krzesła, $2064$ zł.'}, {'pkt': 3, 'kryterium': 'Obliczenie liczby krzeseł, przy której zysk jest największy: $24$.'},
           {'pkt': 2, 'kryterium': 'Poprawny wzór funkcji zysku: $Z(x)=-4x^2+192x-240$.'}, {'pkt': 1, 'kryterium': 'Zapisanie zysku w postaci $Z(x)=P(x)-K(x)$.'}],
  uwagi=['Wzór funkcji zysku i samo $Z(24)=2064$ bez uzasadnienia, że to wartość największa: $3$ pkt.'], odpowiedz='$24$ krzesła, zysk $2064$ zł',
  hint=['Odejmij koszt od przychodu. Uważaj na znaki przy opuszczaniu nawiasu.', 'Zysk $Z(x)=-4x^2+192x-240$ jest największy w wierzchołku paraboli. Sprawdź, czy ta liczba krzeseł mieści się w ograniczeniu.'],
  rozwiazanie='$Z(x)=196x-(4x^2+4x+240)=-4x^2+192x-240$ dla liczb całkowitych $0\\le x\\le30$. Ramiona paraboli są skierowane w dół, a $x_w=\\frac{-192}{-8}=24$ należy do dziedziny. $Z(24)=-2304+4608-240=2064$. Zakład powinien sprzedawać $24$ krzesła, a największy zysk to $2064$ zł.')

# ---------- kontrola rachunków ----------
near = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
assert [x for x in range(-20, 20) if abs(x - 5) < 2] == [4, 5, 6] and near(3 * 45 ** .5 - 20 ** .5, 7 * 5 ** .5) and near(-.5 * math.log(5, 25), -.25)
assert all((3 * n ** 3 + 18 * n * n + 15 * n) % 6 == 0 and 3 * n ** 3 + 18 * n * n + 15 * n == 3 * n * (n + 1) * (n + 5) for n in range(1, 200))
assert Fr(1, 3) / Fr(-1, 9) ** -2 * 81 == Fr(1, 3) and near((2 - 3 ** .5) ** 2, (3 ** .5 - 2) ** 2)
for x in (Fr(5), Fr(-2, 3)): assert 1 / (2 * x) - x == (1 - 2 * x * x) / (2 * x)
assert all(3 * x ** 3 - 2 * x * x - 3 * x + 2 == 0 for x in (Fr(-1), Fr(2, 3), Fr(1)))
x, y = -8, 6; assert (x - y, -2 * x + y) == (-14, 22) and (2 * x + 3 * y, 3 * x + 2 * y, x + y) == (2, -12, -2) and -x + y != -14 and 2 * x + y != 10 and x - 2 * y != 4
assert -2 * 1 + 2 == 0 and -2 * -1 + 2 == 4 and (1 + 3) / 2 == 2 and (29 - 13) ** 2 == 256 == (-3 - 13) ** 2
def fval(L, x):
    for K in L:
        for (a, b), (c, d) in zip(K, K[1:]):
            if a <= x <= c: return b + Fr(d - b) * Fr(x - a) / (c - a)
S14 = [Fr(i, 10) for i in range(-70, 71) if fval(F14, Fr(i, 10)) is not None]
assert [x for x in S14 if fval(F14, x) > 1] == [x for x in S14 if x <= -5 or -4 <= x < 2 or x > 5]
assert [k for k, L in OP.items() if all(fval(L, -x) == fval(F14, x) for x in S14)] == ['B']
assert -2 + 4 == 2 and 2 * 4 - 16 + 10 == 2 and (-1) ** 3 * 2 == -2
a = [128 * Fr(-1, 2) ** i for i in range(2023)]; assert a[2022] > 0 and a[2] - a[1] == 96
c = [3 * 16 - 20, 16, 20 - 16]; assert c[1] - c[0] == c[2] - c[1]
assert near(24 / 49 + (5 / 7) ** 2, 1) and near(36 * (13 / 52) ** .5, 18) and near(math.radians(30) * 3, math.pi / 2)
assert near((10 + 6) / 2 * 4 * math.sin(math.pi / 3), 16 * 3 ** .5) and Fr(3, 4) * 12 - 10 == -1 and near(2 * math.dist((-1, -4), (2, 2)), 6 * 5 ** .5)
# trójkąt z zad. 27: kąty 30°, 60°, 90°, żaden wierzchołek na osi Ox
r3 = 3 ** .5; L27 = [(r3, 6), (-r3, 6), (-1 / r3, -2)]
W = [((b2 - b1) / (a1 - a2), a1 * (b2 - b1) / (a1 - a2) + b1) for (a1, b1), (a2, b2) in ((L27[0], L27[1]), (L27[1], L27[2]), (L27[0], L27[2]))]
d = sorted(math.dist(W[i], W[j]) for i, j in ((0, 1), (1, 2), (0, 2))); assert near(d[0] ** 2 + d[1] ** 2, d[2] ** 2) and near(d[2], 2 * d[0]) and near(W[2][0], -2 * r3) and near(W[2][1], 0) and near(W[0][1] + W[1][1], 0)
assert near(6 * 36 * r3 / 4, 54 * r3) and near(12 / math.hypot(12, 6), 2 * 5 ** .5 / 5)
assert sum(len(set(str(n))) == 4 for n in range(1000, 10000)) == 9 * 9 * 8 * 7
om = list(permutations(range(1, 6), 2)); assert Fr(sum(a % 2 * b % 2 for a, b in om), len(om)) == Fr(3, 10)
assert sum(n for _, n in PLACE) == 100 and sum(z * n for z, n in PLACE) == 569000 and round(sum(z for z, _ in PLACE) / 7) == 6257
Z = lambda x: 196 * x - (4 * x * x + 4 * x + 240); assert max(range(31), key=Z) == 24 and Z(24) == 2064 and Z(0) == -240 and Z(30) == 1920
assert sum(z['pkt'] for z in A.T) == 46

A.zapisz()
