#!/usr/bin/env python3
"""Arkusz próbny CKE PP marzec 2026 (formuła 2023) → matura/data/arkusze/PP-2026-03.json.
Treść i klucz: CKE. Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura."""
import math
from wspolne import Arkusz, luka, WYB, PF, UZ, UZP
from rysunki import Svg, Graph, SHADE, f as fm

A = Arkusz('PP-2026-03', 'Próbna CKE PP, marzec 2026', 'CKE, próbny egzamin maturalny z matematyki, poziom podstawowy, marzec 2026, zad. ', kolejnosc=1.3)
t = A.task


def fig11():
    g = Graph(-5, 5, -5, 5, u=24)
    g.seg((-4, 1), (-2, 3)); g.seg((-2, 1), (1, 4)); g.seg((1, 3), (3, -1))
    g.pt((-4, 1)); g.pt((-2, 3), True); g.pt((-2, 1)); g.pt((1, 4)); g.pt((1, 3), True); g.pt((3, -1))
    g.text(g.P(-3.4, 4.4), 'y = f(x)')
    return g.svg()


def fig20():
    s = Svg(290, 300); c, r = (145, 150), 120
    P = lambda deg: (c[0] + r * math.cos(math.radians(deg)), c[1] - r * math.sin(math.radians(deg)))
    D, B, C, A_ = P(90), P(270), P(0), P(156)
    K = (c[0], A_[1] + (C[1] - A_[1]) * (c[0] - A_[0]) / (C[0] - A_[0]))
    s.circle(c, r); s.angle(D, A_, B, r=24); s.line(D, B); s.line(A_, C); s.line(A_, D); s.line(c, C)
    s.add(f'<path d="M{fm(c[0])} {fm(c[1] + 14)} h14 v-14" fill="none" stroke="#222" stroke-width="0.9"/>')
    s.angle(K, A_, D, r=22, fill='none', label='78°', lr=34); s.dot(c, r=2.4)
    s.text((D[0], D[1] - 8), 'D'); s.text((B[0], B[1] + 18), 'B'); s.text((C[0] + 12, C[1] + 5), 'C'); s.text((A_[0] - 12, A_[1] + 4), 'A')
    s.text((c[0] - 12, c[1] + 5), 'O'); s.text((K[0] + 11, K[1] + 17), 'K')
    return s.svg()


def fig22():
    s = Svg(240, 230); c, r = (120, 115), 100
    pts = [(c[0] + r * math.cos(math.radians(60 * i)), c[1] - r * math.sin(math.radians(60 * i))) for i in range(6)]
    s.circle(c, r, fill=SHADE); s.poly(pts, fill='white')
    return s.svg()


def fig25():
    s = Svg(280, 270); a, dx, dy = 150, 55, 50
    A_, B = (40, 230), (40 + a, 230); E, F = (40, 230 - a), (40 + a, 230 - a)
    D, C = (A_[0] + dx, A_[1] - dy), (B[0] + dx, B[1] - dy); H, G = (E[0] + dx, E[1] - dy), (F[0] + dx, F[1] - dy)
    s.add(f'<polygon points="{A_[0]},{A_[1]} {fm(C[0])},{fm(C[1])} {fm(H[0])},{fm(H[1])}" fill="#eee" stroke="none"/>')
    for p, q in ((A_, B), (B, F), (F, E), (E, A_), (E, H), (H, G), (G, F), (B, C), (C, G)): s.line(p, q)
    for p, q in ((A_, D), (D, C), (D, H)): s.line(p, q, dash=True, w=1.1)
    s.line(A_, C); s.line(C, H); s.line(A_, H)
    for p, n, dx_, dy_ in ((A_, 'A', -4, 18), (B, 'B', 4, 18), (C, 'C', 12, 4), (D, 'D', -10, -4), (E, 'E', -12, 0), (F, 'F', 8, 12), (G, 'G', 6, -6), (H, 'H', -2, -8)):
        s.text((p[0] + dx_, p[1] + dy_), n)
    return s.svg()


def fig28():
    s = Svg(260, 300)
    s.poly([(110, 52), (124, 22), (134, 38), (144, 18), (156, 52)], fill='white'); s.ellipse((133, 56), 46, 9)
    s.circle((133, 84), 20, fill='white')
    s.poly([(103, 108), (163, 108), (163, 188), (103, 188)], fill='white')
    s.poly([(163, 108), (178, 108), (196, 182), (182, 186)], fill='white')
    s.poly([(103, 108), (86, 108), (74, 176), (88, 178)], fill='white')
    s.poly([(103, 188), (163, 188), (170, 262), (150, 262), (134, 206), (118, 262), (96, 262)], fill='white')
    s.poly([(74, 178), (88, 182), (68, 236), (56, 232)], fill='white')
    s.poly([(44, 226), (70, 238), (64, 256), (36, 246)], fill='white')
    for p, n in (((133, 62), '1'), ((133, 89), '2'), ((133, 150), '3'), ((133, 202), '4'), ((70, 208), '5'), ((52, 246), '6')):
        s.text(p, n, italic=False, size=12)
    return s.svg()


def fig31():
    s = Svg(340, 210, 12); c, r = (100, 105), 88
    data = [(8, '#e6e6e6', '0'), (42, 'white', '1'), (32, '#d2d2d2', '2'), (12, '#bdbdbd', '3'), (6, '#808080', '4')]
    ang = 90; leg_y = 26
    for pct, col, n in data:
        a2 = ang - pct * 3.6
        p1 = (c[0] + r * math.cos(math.radians(ang)), c[1] - r * math.sin(math.radians(ang)))
        p2 = (c[0] + r * math.cos(math.radians(a2)), c[1] - r * math.sin(math.radians(a2)))
        large = 1 if pct > 50 else 0
        s.add(f'<path d="M{c[0]} {c[1]} L{fm(p1[0])} {fm(p1[1])} A{r} {r} 0 {large} 1 {fm(p2[0])} {fm(p2[1])} Z" fill="{col}" stroke="#222" stroke-width="1"/>')
        m = math.radians((ang + a2) / 2); rr = r * (0.72 if pct > 7 else 0.8)
        s.text((c[0] + rr * math.cos(m), c[1] - rr * math.sin(m) + 4), f'{pct}%', italic=False)
        s.add(f'<rect x="206" y="{leg_y - 10}" width="12" height="12" fill="{col}" stroke="#222" stroke-width="0.8"/>')
        s.text((224, leg_y), f'{n} {"goli" if n in "0" else "gol" if n == "1" else "gole"}', italic=False, anchor='start')
        ang = a2; leg_y += 22
    s.text((206, leg_y + 4), 'liczba goli w meczu', italic=True, anchor='start', size=11)
    return s.svg()


t('1', 'wybor', 1, 'III', 'I.1', 'Liczby $x$ oraz $y$ są całkowite i dodatnie. W wyniku dzielenia liczby $x$ przez liczbę $y$ otrzymano iloraz $20$ i resztę $26$.\n\n' + WYB + '\n\nLiczba $\\dfrac{x}{y}$ jest równa',
  opcje={'A': '$26+\\dfrac{20}{x}$', 'B': '$26+\\dfrac{20}{y}$', 'C': '$20+\\dfrac{26}{x}$', 'D': '$20+\\dfrac{26}{y}$'}, poprawna='D',
  bledy={'A': 'Zamienione iloraz i reszta, a resztę dzieli się przez dzielnik $y$.', 'B': 'Zamienione iloraz i reszta: $x=20y+26$.', 'C': 'Resztę dzieli się przez dzielnik $y$, a nie przez $x$.'},
  hint=['Dzielenie z resztą: $x=\\text{iloraz}\\cdot y+\\text{reszta}$.', '$x=20y+26$ – podziel obie strony przez $y$.'],
  rozwiazanie='$x=20y+26$, więc $\\dfrac{x}{y}=20+\\dfrac{26}{y}$.')

t('2', 'wybor', 1, 'I', 'I.3', WYB + '\n\nLiczba $\\dfrac{\\sqrt[3]{50}\\cdot\\sqrt[3]{-15}}{\\sqrt[3]{2}\\cdot\\sqrt[3]{3}}$ jest równa',
  opcje={'A': '$5$', 'B': '$(-5)$', 'C': '$5\\sqrt[3]{5}$', 'D': '$\\left(-5\\sqrt[3]{5}\\right)$'}, poprawna='B',
  bledy={'A': 'Pierwiastek trzeciego stopnia z liczby ujemnej jest ujemny: $\\sqrt[3]{-125}=-5$.', 'C': 'Błędne skrócenie: $\\tfrac{50\\cdot15}{6}=125=5^3$.', 'D': 'Błędne skrócenie: $\\tfrac{50\\cdot(-15)}{6}=-125=(-5)^3$.'},
  hint=['Połącz wszystko pod jednym pierwiastkiem trzeciego stopnia.', '$\\dfrac{50\\cdot(-15)}{2\\cdot3}=-125$.'],
  rozwiazanie='$\\sqrt[3]{\\dfrac{50\\cdot(-15)}{6}}=\\sqrt[3]{-125}=-5$.')

t('3', 'wybor', 1, 'I', 'I.4', WYB + '\n\nLiczba $\\dfrac{3^{10}\\cdot9^{20}}{27^{15}}$ jest równa',
  opcje={'A': '$1$', 'B': '$3^5$', 'C': '$3^{15}$', 'D': '$3^{45}$'}, poprawna='B',
  bledy={'A': '$9^{20}=3^{40}$ i $27^{15}=3^{45}$; licznik to $3^{50}$, nie $3^{45}$.', 'C': 'Nie zamienione podstawy $9$ i $27$ na potęgi liczby $3$.', 'D': 'To mianownik $27^{15}=3^{45}$, a nie cały iloraz.'},
  hint=['Zapisz $9$ i $27$ jako potęgi liczby $3$.', '$\\dfrac{3^{10}\\cdot3^{40}}{3^{45}}$.'],
  rozwiazanie='$\\dfrac{3^{10}\\cdot3^{40}}{3^{45}}=3^{50-45}=3^5$.')

t('4', 'wybor', 1, 'III', 'I.1 I.9', WYB + '\n\nLiczba $\\log_8\\sqrt[5]{2}$ jest równa',
  opcje={'A': '$\\tfrac{1}{15}$', 'B': '$(-15)$', 'C': '$\\tfrac35$', 'D': '$\\tfrac53$'}, poprawna='A',
  bledy={'B': 'Logarytm liczby większej od $1$ przy podstawie większej od $1$ jest dodatni; $\\sqrt[5]2=2^{1/5}$.', 'C': 'Pomnożone zamiast podzielone: $\\log_8 2=\\tfrac13$, więc wynik to $\\tfrac15\\cdot\\tfrac13$.', 'D': 'Odwrócone wykładniki: $8^{1/15}=2^{1/5}$.'},
  hint=['Zapisz obie liczby jako potęgi liczby $2$: $8=2^3$, $\\sqrt[5]2=2^{1/5}$.', 'Szukasz $x$: $2^{3x}=2^{1/5}$.'],
  rozwiazanie='$8^x=2^{1/5}\\Rightarrow 3x=\\tfrac15\\Rightarrow x=\\tfrac1{15}$.')

t('5', 'otwarte', 2, 'IV', 'I.2 II.1', '**Wykaż, że liczba $2501^4-2499^4$ jest podzielna przez $10\\,000$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawne przekształcenia i pełne rozumowanie.'},
           {'pkt': 1, 'kryterium': 'Zapis $(2501^2-2499^2)(2501^2+2499^2)$.'}],
  hint=['Skorzystaj ze wzoru $a^2-b^2=(a-b)(a+b)$ dla $a=2501^2$, $b=2499^2$.', 'Jeszcze raz ten sam wzór: $2501^2-2499^2=(2501-2499)(2501+2499)$.'],
  rozwiazanie='$2501^4-2499^4=(2501^2-2499^2)(2501^2+2499^2)=(2501-2499)(2501+2499)(2501^2+2499^2)=2\\cdot5000\\cdot(2501^2+2499^2)=10\\,000\\cdot(2501^2+2499^2)$, a nawias jest liczbą całkowitą.')

t('6', 'wybor', 1, 'III', 'II.4', WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od $(-10)$ oraz różnej od $0$ wartość wyrażenia $\\dfrac{x^2+20x+100}{x^3}\\cdot\\dfrac{x^2}{x+10}$ jest równa wartości wyrażenia',
  opcje={'A': '$20x+10$', 'B': '$\\dfrac1x$', 'C': '$\\dfrac{x+10}{x}$', 'D': '$\\dfrac{x^2+30}{x}$'}, poprawna='C',
  bledy={'A': 'Skracać można tylko czynniki, nie składniki sumy.', 'B': '$x^2+20x+100=(x+10)^2$ – po skróceniu zostaje jeden czynnik $x+10$.', 'D': 'Skracać można tylko czynniki: $(x+10)^2$ przez $x+10$.'},
  hint=['$x^2+20x+100$ to kwadrat sumy.', '$\\dfrac{(x+10)^2}{x^3}\\cdot\\dfrac{x^2}{x+10}$ – skróć czynniki.'],
  rozwiazanie='$\\dfrac{(x+10)^2\\cdot x^2}{x^3(x+10)}=\\dfrac{x+10}{x}$.')

t('7', 'wybor', 1, 'III', 'III.5', WYB + '\n\nRównanie $2x(x^2-3)(x^2+2x+3)=0$ w zbiorze liczb rzeczywistych ma dokładnie',
  opcje={'A': 'jedno rozwiązanie.', 'B': 'dwa rozwiązania.', 'C': 'trzy rozwiązania.', 'D': 'pięć rozwiązań.'}, poprawna='C',
  bledy={'D': 'Trójmian $x^2+2x+3$ ma $\\Delta=4-12<0$, więc nie ma pierwiastków.', 'B': 'Równanie $x^2=3$ ma dwa rozwiązania $\\pm\\sqrt3$, a do tego $x=0$.', 'A': 'Równanie $x^2=3$ ma dwa rozwiązania $\\pm\\sqrt3$, a do tego $x=0$.'},
  hint=['Iloczyn jest zerem, gdy któryś czynnik jest zerem – zbadaj każdy osobno.', 'Policz wyróżnik trójmianu $x^2+2x+3$.'],
  rozwiazanie='$2x=0\\Rightarrow x=0$; $x^2=3\\Rightarrow x=\\pm\\sqrt3$; $x^2+2x+3$ ma $\\Delta=-8<0$. Razem trzy rozwiązania.')

t('8', 'otwarte', 2, 'III', 'III.4', '**Rozwiąż nierówność**\n$$(x-3)(x+5)>9$$\n**Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $x\\in(-\\infty,-6)\\cup(4,+\\infty)$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie pierwiastków trójmianu $x^2+2x-24$: $-6$ i $4$.'}],
  hint=['Nie odczytuj pierwiastków z lewej strony – po prawej jest $9$, a nie $0$. Wymnóż i przenieś $9$.', '$x^2+2x-24>0$; pierwiastki to $-6$ i $4$.'],
  rozwiazanie='$x^2+2x-15>9\\Rightarrow x^2+2x-24>0$, $\\Delta=100$, $x_1=-6$, $x_2=4$. Ramiona w górę, więc $x\\in(-\\infty,-6)\\cup(4,+\\infty)$.')

t('9', 'pf', 1, 'III', 'IV.1', PF, wstep='Rozwiązaniem układu równań $\\begin{cases}20x+20y=1\\\\ 26x-26y=1\\end{cases}$ jest para liczb: $x=x_0$, $y=y_0$.',
  stwierdzenia=['Suma $x_0+y_0$ jest liczbą dodatnią.', 'Iloczyn $x_0\\cdot y_0$ jest liczbą dodatnią.'], poprawna='PP',
  bledy_pf={'1': 'Z pierwszego równania $x_0+y_0=\\tfrac1{20}>0$.', '2': '$x_0-y_0=\\tfrac1{26}<\\tfrac1{20}=x_0+y_0$, więc $y_0>0$; także $x_0>0$.'},
  hint=['Podziel równania: $x+y=\\tfrac1{20}$, $x-y=\\tfrac1{26}$.', 'Dodaj i odejmij równania, żeby wyznaczyć znaki $x_0$ i $y_0$.'],
  rozwiazanie='$x_0+y_0=\\tfrac1{20}>0$ (P). $x_0=\\tfrac12\\left(\\tfrac1{20}+\\tfrac1{26}\\right)>0$, $y_0=\\tfrac12\\left(\\tfrac1{20}-\\tfrac1{26}\\right)>0$, więc iloczyn jest dodatni (P).')

t('10', 'pf', 1, 'III', 'V.5', PF, wstep='Funkcja liniowa $f$ jest określona wzorem $f(x)=(k+2)x+(k-3)$, gdzie $k$ jest liczbą rzeczywistą.',
  stwierdzenia=['Funkcja $f$ jest malejąca dla każdej liczby $k$ należącej do przedziału $(-\\infty,2)$.', 'W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $f$ przechodzi przez punkt $(0,1)$ dla $k=4$.'], poprawna='FP',
  bledy_pf={'1': 'Funkcja maleje, gdy $k+2<0$, czyli $k<-2$; np. dla $k=0$ jest rosnąca.', '2': 'Dla $k=4$: $f(0)=4-3=1$.'},
  hint=['Funkcja liniowa maleje, gdy współczynnik kierunkowy jest ujemny: $k+2<0$.', 'Punkt $(0,1)$: sprawdź $f(0)=k-3$.'],
  rozwiazanie='$f$ maleje dla $k<-2$, a nie dla każdego $k<2$ (F). Dla $k=4$: $f(0)=1$ (P).')

W11 = 'Funkcja $f$ jest określona następująco:\n$$f(x)=\\begin{cases}x+5 & \\text{dla } x\\in[-4,-2)\\\\ x+3 & \\text{dla } x\\in[-2,1]\\\\ -2x+5 & \\text{dla } x\\in(1,3]\\end{cases}$$\nWykres funkcji $y=f(x)$ przedstawiono na rysunku.'
F11 = fig11()
t('11.1', 'pf', 1, 'II', 'V.4', PF, wstep=W11, rysunek=F11,
  stwierdzenia=['Funkcja $f$ jest rosnąca w przedziale $[-4,-2]$.', 'Funkcja $f$ jest malejąca w przedziale $[1,3]$.'], poprawna='FP',
  bledy_pf={'1': 'Na końcu przedziału wartość spada: $f(-2)=1$, choć tuż przed $-2$ wartości są bliskie $3$.', '2': '$f(1)=4$, a dla $x\\in(1,3]$ wartości maleją od $3$ do $-1$ – wszystkie są mniejsze od $4$.'},
  hint=['Sprawdź, czy przedział zawiera punkt, w którym wykres „skacze”.', 'Porównaj $f(-2)$ z wartościami tuż przed $-2$, a $f(1)$ z wartościami tuż za $1$.'],
  rozwiazanie='W $[-4,-2]$: $f(-3)=2>f(-2)=1$, więc nie jest rosnąca (F). W $[1,3]$: $f(1)=4$, a dalej wartości maleją od $3$ do $-1$ – funkcja jest malejąca (P).')

t('11.2', 'uzupelnij', 2, 'II', 'V.3 V.4', UZ, wstep=W11, rysunek=F11,
  luki=[luka('1. Największa wartość funkcji $f$ jest równa', '4'), luka('2. Równanie $f(x)=\\sqrt5$ ma … rozwiązania.', '3')],
  bledy_luk={'1': {'3': 'Punkt $(1,4)$ jest zamalowany: $f(1)=4$.', '1': 'Pytanie dotyczy wartości, a nie argumentu.'},
             '2': {'2': 'Prosta $y=\\sqrt5\\approx2{,}24$ przecina wszystkie trzy odcinki wykresu.'}},
  hint=['Najwyższy zamalowany punkt wykresu.', 'Narysuj poziomą prostą $y=\\sqrt5\\approx2{,}24$ i policz punkty wspólne z wykresem.'],
  rozwiazanie='Największa wartość: $f(1)=4$. Prosta $y=\\sqrt5$ przecina każdy z trzech odcinków: $x=\\sqrt5-5$, $x=\\sqrt5-3$, $x=\\tfrac{5-\\sqrt5}{2}$ – trzy rozwiązania.')

t('11.3', 'uzupelnij', 2, 'II', 'V.4 I.6', UZP, wstep=W11, rysunek=F11,
  luki=[luka('1. Dziedziną funkcji $f$ jest przedział', '[-4,3]', '[-4,3]', '<-4,3>'),
        luka('2. Zbiorem wszystkich rozwiązań nierówności $f(x)<1$ jest przedział', '(2,3]', '(2,3]', '(2,3>')],
  bledy_luk={'1': {'[-4,3)': 'Punkt $(3,-1)$ jest zamalowany – $3$ należy do dziedziny.'},
             '2': {'[2,3]': '$f(2)=1$, a nierówność jest ostra.', '(-4,-2)∪(2,3]': 'Dla $x\\in[-4,-2)$ wartości są co najmniej $1$ ($f(-4)=1$).'}},
  hint=['Dziedzina: od skrajnie lewego do skrajnie prawego punktu wykresu (sprawdź kółka).', 'Gdzie wykres leży poniżej prostej $y=1$? $-2x+5<1$.'],
  rozwiazanie='Dziedzina: $[-4,3]$. $f(x)<1$ tylko na trzecim odcinku: $-2x+5<1\\Rightarrow x>2$, czyli $x\\in(2,3]$ (pozostałe odcinki mają wartości $\\ge1$).')

t('12', 'otwarte', 3, 'IV', 'V.7 V.11', 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=-16x^2+40x+11$. W kartezjańskim układzie współrzędnych $(x,y)$ wykresem funkcji $f$ jest parabola o wierzchołku w punkcie $C$. Ta parabola przecina oś $Ox$ w punktach $A$ oraz $B$.\n\n**Oblicz pole trójkąta $ABC$. Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $P_{ABC}=54$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie rzędnej wierzchołka $q=36$ oraz miejsc zerowych $-\\tfrac14$ i $\\tfrac{11}{4}$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $q=36$ albo miejsc zerowych.'}],
  hint=['Podstawa trójkąta to odcinek $AB$ między miejscami zerowymi, wysokość to $|q|$.', '$\\Delta=40^2+4\\cdot16\\cdot11=2304=48^2$; $p=\\tfrac{40}{32}$.'],
  rozwiazanie='$\\Delta=2304$, $x_1=\\dfrac{-40+48}{-32}=-\\tfrac14$, $x_2=\\dfrac{-40-48}{-32}=\\tfrac{11}{4}$, $|AB|=3$. $p=\\tfrac54$, $q=f\\left(\\tfrac54\\right)=-25+50+11=36$. $P=\\tfrac12\\cdot3\\cdot36=54$.')

t('13', 'wybor', 1, 'III', 'V.13', 'Wielkości $x$ oraz $y$ zestawione w tabeli są **odwrotnie** proporcjonalne.\n\n| $x$ | $18$ | $24$ |\n|---|---|---|\n| $y$ | $9$ | $a$ |\n\n' + WYB + '\n\nLiczba $a$ jest równa',
  opcje={'A': '$3$', 'B': '$6{,}75$', 'C': '$12$', 'D': '$15$'}, poprawna='B',
  bledy={'C': 'To wynik dla proporcjonalności prostej ($\\tfrac{y}{x}$ stałe).', 'A': 'Przy odwrotnej proporcjonalności stały jest iloczyn $xy$, a nie różnica.', 'D': 'Przy odwrotnej proporcjonalności stały jest iloczyn $xy$, a nie suma.'},
  hint=['Odwrotna proporcjonalność: iloczyn $x\\cdot y$ jest stały.', '$18\\cdot9=24\\cdot a$.'],
  rozwiazanie='$18\\cdot9=162=24a\\Rightarrow a=\\tfrac{162}{24}=6{,}75$.')

t('14', 'otwarte', 3, 'IV', 'VI.1 VI.7', 'Ciąg $(a_n)$ jest określony wzorem $a_n=\\dfrac{3n+9}{n+1}$ dla każdej liczby naturalnej $n\\ge1$.\n\n**Wyznacz wszystkie wartości $x$, dla których trzywyrazowy ciąg $(a_5,\\ 2x^2,\\ 3x^2+5)$ jest arytmetyczny. Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $x=-3$ oraz $x=3$.'},
           {'pkt': 2, 'kryterium': 'Równanie z niewiadomą $x$, np. $\\tfrac{4+3x^2+5}{2}=2x^2$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $a_5=4$ albo zapis warunku ciągu arytmetycznego dla tych wyrazów.'}],
  hint=['Oblicz $a_5$ ze wzoru.', 'W ciągu arytmetycznym wyraz środkowy jest średnią arytmetyczną skrajnych.'],
  rozwiazanie='$a_5=\\tfrac{24}{6}=4$. $2\\cdot2x^2=4+3x^2+5\\Rightarrow x^2=9\\Rightarrow x=-3$ lub $x=3$.')

t('15', 'wybor', 1, 'III', 'VI.4 VI.7 VI.5', 'Ciąg $(a_n)$ jest określony następująco:\n$$\\begin{cases}a_1=5\\\\ a_{n+1}=a_n+2\\end{cases}\\quad\\text{dla każdej liczby naturalnej } n\\ge1.$$\n\n' + WYB + '\n\nSuma stu początkowych kolejnych wyrazów ciągu $(a_n)$ jest równa',
  opcje={'A': '$203$', 'B': '$205$', 'C': '$10\\,400$', 'D': '$10\\,500$'}, poprawna='C',
  bledy={'A': 'To setny wyraz ciągu, a nie suma.', 'B': 'To $a_{101}$, a nie suma.', 'D': 'Przyjęto $a_{100}=5+100\\cdot2$; tymczasem $a_{100}=a_1+99r=203$.'},
  hint=['To ciąg arytmetyczny: $a_1=5$, $r=2$.', '$a_{100}=5+99\\cdot2$; $S_{100}=\\tfrac{a_1+a_{100}}{2}\\cdot100$.'],
  rozwiazanie='$a_{100}=5+99\\cdot2=203$, $S_{100}=\\tfrac{5+203}{2}\\cdot100=10\\,400$.')

t('16', 'wybor', 1, 'III', 'VI.6', 'Ciąg geometryczny $(a_n)$, określony dla każdej liczby naturalnej $n\\ge1$, jest **malejący**. Wyrazy tego ciągu spełniają warunek $a_6=25\\cdot a_8$.\n\n' + WYB + '\n\nIloraz ciągu $(a_n)$ jest równy',
  opcje={'A': '$\\tfrac15$', 'B': '$\\left(-\\tfrac15\\right)$', 'C': '$5$', 'D': '$(-5)$'}, poprawna='A',
  bledy={'B': 'Przy ujemnym ilorazie znaki wyrazów się przeplatają, więc ciąg nie jest monotoniczny.', 'C': '$a_8=a_6q^2$, więc $q^2=\\tfrac1{25}$, a nie $25$.', 'D': '$q^2=\\tfrac1{25}$; ujemny iloraz nie daje ciągu malejącego.'},
  hint=['$a_8=a_6\\cdot q^2$.', '$q^2=\\tfrac1{25}$ – który znak daje ciąg malejący?'],
  rozwiazanie='$a_6=25a_6q^2\\Rightarrow q^2=\\tfrac1{25}$, $q=\\pm\\tfrac15$. Ciąg z $q=-\\tfrac15$ nie jest monotoniczny, więc $q=\\tfrac15$ (przy dodatnich wyrazach ciąg maleje).')

t('17', 'otwarte', 2, 'III', 'VII.2', 'Kąt o mierze $\\alpha$ jest rozwarty oraz $\\sin\\alpha=\\frac{1}{\\sqrt3}$.\n\n**Oblicz wartość wyrażenia $\\dfrac{3\\sin\\alpha}{\\operatorname{tg}\\alpha}$. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $-\\sqrt6$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $\\cos\\alpha=-\\tfrac{\\sqrt6}{3}$ (lub $-\\sqrt{\\tfrac23}$).'}],
  hint=['$\\dfrac{\\sin\\alpha}{\\operatorname{tg}\\alpha}=\\cos\\alpha$, więc wyrażenie to $3\\cos\\alpha$.', 'Kąt rozwarty ma ujemny cosinus: $\\cos^2\\alpha=1-\\tfrac13$.'],
  rozwiazanie='$\\dfrac{3\\sin\\alpha}{\\operatorname{tg}\\alpha}=3\\cos\\alpha$. $\\cos^2\\alpha=\\tfrac23$, kąt rozwarty, więc $\\cos\\alpha=-\\tfrac{\\sqrt6}{3}$, a wyrażenie wynosi $-\\sqrt6$.')

t('18', 'wybor', 1, 'III', 'VII.4', 'Dany jest trójkąt prostokątny $ABC$, w którym bok $BC$ jest przeciwprostokątną oraz $|AC|=6$. Tangens kąta $BCA$ jest równy $\\frac32$.\n\n' + WYB + '\n\nOdcinek $AB$ ma długość',
  opcje={'A': '$3$', 'B': '$4$', 'C': '$9$', 'D': '$\\sqrt{117}$'}, poprawna='C',
  bledy={'B': 'Odwrócony tangens: $\\operatorname{tg}\\sphericalangle C=\\tfrac{|AB|}{|AC|}$.', 'D': 'To długość przeciwprostokątnej $BC$.', 'A': '$|AB|=|AC|\\cdot\\tfrac32$, a nie $\\tfrac{|AC|}{2}$.'},
  hint=['Kąt prosty jest przy $A$; dla kąta $C$ przyprostokątna naprzeciw to $AB$, przyległa to $AC$.', '$\\tfrac{|AB|}{6}=\\tfrac32$.'],
  rozwiazanie='$\\operatorname{tg}\\sphericalangle BCA=\\tfrac{|AB|}{|AC|}=\\tfrac32$, więc $|AB|=9$.')

t('19', 'wybor', 1, 'II', 'VIII.10', WYB + '\n\nW każdym trójkącie środek okręgu wpisanego w ten trójkąt leży w punkcie przecięcia się',
  opcje={'A': 'dwusiecznych kątów tego trójkąta.', 'B': 'symetralnych boków tego trójkąta.', 'C': 'środkowych tego trójkąta.', 'D': 'wysokości tego trójkąta.'}, poprawna='A',
  bledy={'B': 'Symetralne boków przecinają się w środku okręgu opisanego.', 'C': 'Środkowe przecinają się w środku ciężkości.', 'D': 'Wysokości przecinają się w ortocentrum.'},
  hint=['Środek okręgu wpisanego jest jednakowo odległy od wszystkich boków.', 'Zbiór punktów jednakowo odległych od ramion kąta to dwusieczna.'],
  rozwiazanie='Środek okręgu wpisanego jest równoodległy od boków, więc leży na dwusiecznych wszystkich kątów – w ich punkcie przecięcia.')

t('20', 'wybor', 1, 'IV', 'VIII.5', 'Punkty $A$, $B$, $C$ oraz $D$ leżą na okręgu o środku w punkcie $O$. Punkt $K$ jest punktem przecięcia cięciwy $AC$ i średnicy $BD$. Kąt $COB$ jest prosty, a kąt $AKD$ ma miarę $78^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta ostrego $BDA$ jest równa', rysunek=fig20(),
  opcje={'A': '$45^\\circ$', 'B': '$51^\\circ$', 'C': '$57^\\circ$', 'D': '$78^\\circ$'}, poprawna='C',
  bledy={'A': 'To kąt wpisany oparty na łuku $BC$ (połowa kąta prostego $COB$), a nie szukany.', 'D': 'To kąt $AKD$, a nie kąt $BDA$.', 'B': 'Trzeba użyć trójkąta $KOC$ ($90^\\circ$, $78^\\circ$, $12^\\circ$) i równoramiennego $AOC$.'},
  hint=['W trójkącie $KOC$ znasz dwa kąty: $90^\\circ$ przy $O$ i $78^\\circ$ przy $K$ (kąty wierzchołkowe).', 'Trójkąt $AOC$ jest równoramienny ($|OA|=|OC|$); kąt $BDA$ to połowa kąta środkowego $AOB$.'],
  rozwiazanie='W trójkącie $KOC$: $|\\sphericalangle OKC|=78^\\circ$, $|\\sphericalangle KOC|=90^\\circ$, więc $|\\sphericalangle OCA|=12^\\circ=|\\sphericalangle OAC|$ i $|\\sphericalangle AOC|=156^\\circ$. Stąd $|\\sphericalangle AOD|=156^\\circ-90^\\circ=66^\\circ$, $|\\sphericalangle AOB|=114^\\circ$, a kąt wpisany $BDA$ ma $57^\\circ$.')

t('21', 'otwarte', 3, 'IV', 'VIII.11', 'Dany jest trapez równoramienny $ABCD$ o podstawach $AB$ i $CD$, w którym $|AB|=2\\cdot|CD|$. Przekątna $AC$ tego trapezu jest zawarta w dwusiecznej kąta $DAB$.\n\n**Wykaż, że w tym trapezie miara kąta $DAB$ jest równa $60^\\circ$.**',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 2, 'kryterium': 'Wyznaczenie długości boków w zależności od jednej zmiennej (np. $|AD|=|CD|=a$, $|AB|=2a$) i zapis prowadzący do kąta.'},
           {'pkt': 1, 'kryterium': 'Zapisanie, że trójkąt $ACD$ jest równoramienny.'}],
  hint=['Kąty $CAB$ i $ACD$ są naprzemianległe ($AB\\parallel CD$), a $AC$ jest dwusieczną.', 'Stąd $|AD|=|CD|=a$; rzut ramienia na podstawę $AB$ ma długość $\\tfrac{2a-a}{2}$.'],
  rozwiazanie='$|\\sphericalangle DAC|=|\\sphericalangle CAB|$ (dwusieczna) i $|\\sphericalangle CAB|=|\\sphericalangle DCA|$ (naprzemianległe), więc trójkąt $ACD$ jest równoramienny: $|AD|=|CD|=a$, $|AB|=2a$. Rzut ramienia $AD$ na $AB$ ma długość $\\tfrac{2a-a}{2}=\\tfrac a2$, więc $\\cos\\sphericalangle DAB=\\tfrac{a/2}{a}=\\tfrac12$ i $|\\sphericalangle DAB|=60^\\circ$.')

t('22', 'wybor', 1, 'IV', 'VIII.3', 'Sześciokąt foremny wpisano w koło o promieniu $1$ (zobacz rysunek).\n\n' + WYB + '\n\nPole zacieniowanej figury jest równe', rysunek=fig22(),
  opcje={'A': '$\\pi-\\dfrac{\\sqrt3}{4}$', 'B': '$\\pi-\\dfrac{3\\sqrt3}{2}$', 'C': '$\\dfrac{\\pi-\\sqrt3}{4}$', 'D': '$\\dfrac{\\pi-3\\sqrt3}{2}$'}, poprawna='B',
  bledy={'A': 'Odjęte pole jednego trójkąta równobocznego zamiast sześciu.', 'D': 'Pole koła to $\\pi r^2=\\pi$ – nie dzieli się go przez $2$.', 'C': 'Pole zacieniowane = pole koła minus pole całego sześciokąta.'},
  hint=['Zacieniowana figura = koło minus sześciokąt.', 'Sześciokąt foremny o boku $1$ to sześć trójkątów równobocznych o polu $\\tfrac{\\sqrt3}{4}$.'],
  rozwiazanie='$P=\\pi\\cdot1^2-6\\cdot\\tfrac{\\sqrt3}{4}=\\pi-\\tfrac{3\\sqrt3}{2}$.')

t('23', 'wybor', 1, 'III', 'IX.2', 'W kartezjańskim układzie współrzędnych $(x,y)$ proste $k$ oraz $l$ są określone równaniami\n$$k:\\ (m-1)x+3y+5=0\\qquad l:\\ 6x+y+7=0$$\n\n' + WYB + '\n\nProste $k$ oraz $l$ są równoległe, gdy liczba $m$ jest równa',
  opcje={'A': '$6$', 'B': '$7$', 'C': '$18$', 'D': '$19$'}, poprawna='D',
  bledy={'B': 'Współczynniki przy $y$ są różne ($3$ i $1$) – trzeba porównać współczynniki kierunkowe: $-\\tfrac{m-1}{3}=-6$.', 'C': 'Z $m-1=18$ wynika $m=19$.', 'A': 'Porównano $m$ z $6$ bez sprowadzenia do postaci kierunkowej.'},
  hint=['Zapisz obie proste w postaci kierunkowej $y=ax+b$.', '$k:\\ y=-\\tfrac{m-1}{3}x-\\tfrac53$, $l:\\ y=-6x-7$.'],
  rozwiazanie='$-\\tfrac{m-1}{3}=-6\\Rightarrow m-1=18\\Rightarrow m=19$.')

t('24', 'otwarte', 4, 'IV', 'IX.3 IX.4 IX.5', 'W kartezjańskim układzie współrzędnych $(x,y)$ punkty $A=(-3,0)$ oraz $C=(5,6)$ są końcami przekątnej kwadratu $ABCD$. Kwadrat $A\'B\'C\'D\'$ jest obrazem kwadratu $ABCD$ w symetrii osiowej względem osi $Oy$.\n\n**Wyznacz równanie okręgu opisanego na kwadracie $A\'B\'C\'D\'$. Zapisz obliczenia.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $(x+1)^2+(y-3)^2=25$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie promienia $r=5$ (lub $r^2=25$) oraz środka $S\'=(-1,3)$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie $A\'=(3,0)$, $C\'=(-5,6)$ oraz $r=5$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $A\'$ i $C\'$ albo promienia okręgu.'}],
  hint=['Symetria względem osi $Oy$ zmienia znak pierwszej współrzędnej.', 'Środek okręgu opisanego na kwadracie to środek przekątnej, a promień to połowa jej długości.'],
  rozwiazanie='$A\'=(3,0)$, $C\'=(-5,6)$. Środek: $S\'=(-1,3)$. $|A\'C\'|=\\sqrt{64+36}=10$, więc $r=5$. Równanie: $(x+1)^2+(y-3)^2=25$.')

t('25', 'wybor', 1, 'IV', 'X.3 VIII.3', 'Dany jest sześcian $ABCDEFGH$ (zobacz rysunek). Pole trójkąta $ACH$ jest równe $4\\sqrt3$.\n\n' + WYB + '\n\nDługość krawędzi tego sześcianu jest równa', rysunek=fig25(),
  opcje={'A': '$2$', 'B': '$2\\sqrt2$', 'C': '$4$', 'D': '$4\\sqrt2$'}, poprawna='B',
  bledy={'D': 'To bok trójkąta $ACH$ (przekątna ściany), a nie krawędź.', 'C': 'Z $\\tfrac{\\sqrt3}{4}(a\\sqrt2)^2=4\\sqrt3$ wynika $a^2=8$, a nie $16$.', 'A': 'Trójkąt $ACH$ ma bok $a\\sqrt2$, a nie $a$.'},
  hint=['Trójkąt $ACH$ jest równoboczny – jego boki to przekątne ścian $a\\sqrt2$.', '$\\tfrac{\\sqrt3}{4}\\cdot2a^2=4\\sqrt3$.'],
  rozwiazanie='$\\tfrac{(a\\sqrt2)^2\\sqrt3}{4}=\\tfrac{\\sqrt3}{2}a^2=4\\sqrt3\\Rightarrow a^2=8\\Rightarrow a=2\\sqrt2$.')

t('26', 'otwarte', 2, 'IV', 'X.3 X.5', 'Dany jest ostrosłup prawidłowy czworokątny, w którym krawędź podstawy ma długość $12$. Ściana boczna tego ostrosłupa tworzy z płaszczyzną podstawy kąt o mierze $30^\\circ$.\n\n**Oblicz objętość tego ostrosłupa. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $V=96\\sqrt3$.'}, {'pkt': 1, 'kryterium': 'Obliczenie wysokości $H=2\\sqrt3$.'}],
  hint=['Kąt ściany bocznej z podstawą leży w trójkącie: wysokość ostrosłupa, wysokość ściany i odcinek od środka podstawy do środka krawędzi (długość $6$).', '$H=6\\operatorname{tg}30^\\circ$.'],
  rozwiazanie='$H=6\\operatorname{tg}30^\\circ=6\\cdot\\tfrac{\\sqrt3}{3}=2\\sqrt3$. $V=\\tfrac13\\cdot144\\cdot2\\sqrt3=96\\sqrt3$.')

t('27', 'pf', 1, 'III', 'VIII.9 X.6', PF, wstep='Pole powierzchni całkowitej walca $\\mathcal{C}_1$ jest równe $12\\pi$, a objętość tego walca jest równa $4\\pi$. Walec $\\mathcal{C}_2$ jest podobny do walca $\\mathcal{C}_1$ w skali $k=2$.',
  stwierdzenia=['Pole powierzchni całkowitej walca $\\mathcal{C}_2$ jest równe $48\\pi$.', 'Objętość walca $\\mathcal{C}_2$ jest równa $32\\pi$.'], poprawna='PP',
  bledy_pf={'1': 'Pola zmieniają się w skali $k^2=4$: $4\\cdot12\\pi=48\\pi$.', '2': 'Objętości zmieniają się w skali $k^3=8$: $8\\cdot4\\pi=32\\pi$.'},
  hint=['Przy podobieństwie w skali $k$ pola mnożą się przez $k^2$.', 'Objętości mnożą się przez $k^3$.'],
  rozwiazanie='$P_2=k^2P_1=4\\cdot12\\pi=48\\pi$ (P). $V_2=k^3V_1=8\\cdot4\\pi=32\\pi$ (P).')

t('28', 'wybor', 1, 'III', 'XI.2', 'Rysunek drwala składa się z sześciu obszarów ponumerowanych liczbami od $1$ do $6$ (zobacz rysunek: $1$ – kapelusz, $2$ – głowa, $3$ – tułów, $4$ – nogi, $5$ – ręka, $6$ – siekiera). Każdy z tych obszarów należy pokolorować jednym z siedmiu kolorów w taki sposób, aby każde dwa obszary graniczące ze sobą miały różny kolor.\n\n' + WYB + '\n\nWszystkich takich sposobów pokolorowania drwala jest', rysunek=fig28(),
  opcje={'A': '$7\\cdot6^5$', 'B': '$7^3\\cdot6^3$', 'C': '$7\\cdot6$', 'D': '$7\\cdot6\\cdot5\\cdot4\\cdot3\\cdot2$'}, poprawna='A',
  bledy={'D': 'Kolory mogą się powtarzać w obszarach, które ze sobą nie graniczą (np. kapelusz i tułów).', 'C': 'Kolorujemy sześć obszarów, a nie dwa.', 'B': 'Tylko pierwszy obszar ma $7$ możliwości; każdy kolejny graniczy z jednym już pokolorowanym.'},
  hint=['Koloruj po kolei: kapelusz, głowa, tułów, nogi, ręka, siekiera.', 'Każdy kolejny obszar graniczy z dokładnie jednym już pokolorowanym – ma $6$ możliwości.'],
  rozwiazanie='Kapelusz: $7$ kolorów; głowa (graniczy z kapeluszem): $6$; tułów (z głową): $6$; nogi (z tułowiem): $6$; ręka (z tułowiem): $6$; siekiera (z ręką): $6$. Razem $7\\cdot6^5$.')

t('29', 'wybor', 1, 'III', 'XII.1', 'Ze zbioru wszystkich liczb naturalnych dwucyfrowych losujemy jedną liczbę. Zdarzenie $A$ polega na tym, że wylosujemy liczbę, która jest wielokrotnością liczby $34$.\n\n' + WYB + '\n\nPrawdopodobieństwo zdarzenia $A$ jest równe',
  opcje={'A': '$\\tfrac1{89}$', 'B': '$\\tfrac2{89}$', 'C': '$\\tfrac1{90}$', 'D': '$\\tfrac2{90}$'}, poprawna='D',
  bledy={'B': 'Liczb dwucyfrowych jest $99-10+1=90$, a nie $89$.', 'C': 'Wielokrotności $34$ wśród dwucyfrowych są dwie: $34$ i $68$.', 'A': 'Liczb dwucyfrowych jest $90$, a wielokrotności $34$ – dwie.'},
  hint=['Ile jest liczb od $10$ do $99$?', 'Wypisz dwucyfrowe wielokrotności $34$.'],
  rozwiazanie='$|\\Omega|=90$, $A=\\{34,68\\}$, więc $P(A)=\\tfrac2{90}$.')

t('30', 'wybor', 1, 'I', 'XII.2', 'Wykładowca akademicki, aby ustalić oceny semestralne, oblicza średnie ważone ocen otrzymanych przez studentów. Ocenom przypisano wagi: ocena z kartkówki – waga $2$, ocena z projektu – waga $3$, ocena za aktywność – waga $4$.\n\nKarolina w trakcie semestru otrzymała następujące oceny:\n\n| Kartkówki | Projekty | Aktywność |\n|---|---|---|\n| $4,\\ 4,\\ 3$ | $2,\\ 5$ | $5,\\ 4$ |\n\n' + WYB + '\n\nŚrednia ważona ocen uzyskanych przez Karolinę jest równa',
  opcje={'A': '$3{,}85$', 'B': '$3{,}9$', 'C': '$3{,}95$', 'D': '$4$'}, poprawna='C',
  bledy={'A': 'Policzona (w przybliżeniu) zwykła średnia, bez wag.', 'D': 'Suma wag to $3\\cdot2+2\\cdot3+2\\cdot4=20$ – każda ocena ma własną wagę.', 'B': 'Sprawdź sumę iloczynów: $2\\cdot11+3\\cdot7+4\\cdot9=79$.'},
  hint=['Średnia ważona: $\\dfrac{\\sum(\\text{ocena}\\cdot\\text{waga})}{\\sum\\text{wag}}$; każda ocena liczy się osobno.', 'Licznik: $2(4+4+3)+3(2+5)+4(5+4)$, mianownik: $3\\cdot2+2\\cdot3+2\\cdot4$.'],
  rozwiazanie='$\\dfrac{2\\cdot11+3\\cdot7+4\\cdot9}{6+6+8}=\\dfrac{79}{20}=3{,}95$.')

t('31', 'wybor', 1, 'II', 'XII.2', 'Podczas pewnego turnieju piłkarskiego rozegrano $50$ meczów. Na diagramie kołowym przedstawiono informacje o liczbie goli strzelonych w tych meczach: $0$ goli – $8\\%$ meczów, $1$ gol – $42\\%$, $2$ gole – $32\\%$, $3$ gole – $12\\%$, $4$ gole – $6\\%$.\n\n' + WYB + '\n\nMediana liczb goli strzelonych w meczach tego turnieju jest równa', rysunek=fig31(),
  opcje={'A': '$1$', 'B': '$1{,}5$', 'C': '$2$', 'D': '$2{,}5$'}, poprawna='B',
  bledy={'A': 'To dominanta; przy $50$ meczach mediana to średnia $25.$ i $26.$ wyniku: $1$ i $2$.', 'C': 'Przy $50$ meczach mediana to średnia $25.$ i $26.$ wyniku: $1$ i $2$.', 'D': 'Mediana dotyczy meczów uporządkowanych według liczby goli, a nie wartości $0$–$4$.'},
  hint=['Zamień procenty na liczby meczów: $4,21,16,6,3$.', 'Mediana przy $50$ wynikach to średnia $25.$ i $26.$ po uporządkowaniu.'],
  rozwiazanie='Meczów: $0$ goli – $4$, $1$ gol – $21$, $2$ gole – $16$, $3$ – $6$, $4$ – $3$. Narastająco: $4$, $25$, … – $25.$ mecz ma $1$ gola, $26.$ – $2$ gole. Mediana: $1{,}5$.')

W32 = 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=-5(x-\\pi)^2+\\sqrt2$.'
t('32.1', 'wybor', 1, 'III', 'V.10', WYB + '\n\nFunkcja $f$ przyjmuje wartość **największą** w przedziale $[0,6]$ dla argumentu', wstep=W32,
  opcje={'A': '$0$', 'B': '$3$', 'C': '$\\pi$', 'D': '$6$'}, poprawna='C',
  bledy={'A': 'Ramiona paraboli są w dół, a wierzchołek $x=\\pi$ należy do przedziału – tam jest największa wartość.', 'B': '$3$ jest blisko wierzchołka, ale wierzchołek to $x=\\pi\\approx3{,}14$.', 'D': 'Ramiona paraboli są w dół, a wierzchołek $x=\\pi$ należy do przedziału.'},
  hint=['Odczytaj wierzchołek z postaci kanonicznej.', 'Współczynnik $-5<0$: wierzchołek jest najwyższym punktem.'],
  rozwiazanie='Wierzchołek $W=(\\pi,\\sqrt2)$, ramiona w dół, $\\pi\\in[0,6]$ – największa wartość jest dla $x=\\pi$.')

t('32.2', 'wybor', 1, 'III', 'V.10', WYB + '\n\nFunkcja $f$ przyjmuje wartość **najmniejszą** w przedziale $[0,6]$ dla argumentu', wstep=W32,
  opcje={'A': '$0$', 'B': '$3$', 'C': '$\\pi$', 'D': '$6$'}, poprawna='A',
  bledy={'D': 'Najmniejsza wartość jest na końcu przedziału dalszym od wierzchołka: $\\pi-0\\approx3{,}14>6-\\pi\\approx2{,}86$.', 'C': 'W wierzchołku ($x=\\pi$) jest wartość największa, nie najmniejsza.', 'B': 'Blisko wierzchołka wartości są duże; najmniejsza jest na końcu przedziału.'},
  hint=['Przy ramionach w dół najmniejsza wartość na przedziale domkniętym jest w jednym z końców.', 'Który koniec, $0$ czy $6$, leży dalej od $\\pi\\approx3{,}14$?'],
  rozwiazanie='Najmniejsza wartość jest w końcu przedziału dalszym od $\\pi$: $|0-\\pi|\\approx3{,}14>|6-\\pi|\\approx2{,}86$, więc dla $x=0$.')

A.zapisz()
