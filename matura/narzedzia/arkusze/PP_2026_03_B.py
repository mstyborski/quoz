#!/usr/bin/env python3
"""Bliźniaki do arkusza PP-2026-03. Treść autorska Q Matury; dopisuje zadania do matura/data/arkusze/PP-2026-03.json."""
import itertools, math
from fractions import Fraction as Fr
from statistics import mean, median
from wspolne import Blizniaki, luka, WYB, PF, UZ, UZP, SCH_LUKI
from rysunki import Svg, Graph, SHADE, INK, f as fm

A = Blizniaki('PP-2026-03', 'próbna matura PP, marzec 2026', dop='próbnej matury PP, marzec 2026')
tw = A.tw


# ---------- rysunki ----------
def fig11():
    g = Graph(-4, 5, -3, 4, u=26)
    g.seg((-3, 1), (-1, -1)); g.seg((-1, 1), (2, -2)); g.seg((2, -1), (4, 3))
    g.pt((-3, 1)); g.pt((-1, -1), True); g.pt((-1, 1)); g.pt((2, -2)); g.pt((2, -1), True); g.pt((4, 3)); g.text(g.P(1.8, 2.6), 'y = f(x)', size=14)
    return g.svg()


def fig20():
    s = Svg(280, 286, 15); c, r = (140, 142), 112; P = lambda d: (c[0] + r * math.cos(math.radians(d)), c[1] - r * math.sin(math.radians(d)))
    D, B, C, A_ = P(90), P(270), P(0), P(140); K = (c[0], A_[1] + (C[1] - A_[1]) * (c[0] - A_[0]) / (C[0] - A_[0]))
    s.circle(c, r); s.angle(D, A_, B, r=24); s.angle(K, A_, D, r=20, fill='none', label='70°', lr=33)
    for p, q in ((D, B), (A_, C), (A_, D), (c, C)): s.line(p, q)
    s.add(f'<path d="M{fm(c[0])} {fm(c[1] + 12)} h12 v-12" fill="none" stroke="{INK}" stroke-width="0.9"/>'); s.dot(c, r=2.4)
    for p, t, dx, dy in ((D, 'D', 0, -8), (B, 'B', 0, 18), (C, 'C', 12, 5), (A_, 'A', -10, 0), (c, 'O', -13, 6), (K, 'K', 12, -3)): s.text((p[0] + dx, p[1] + dy), t)
    return s.svg()


def fig22():
    s = Svg(230, 220, 15); c, r = (115, 110), 100; P = [(c[0] + r * math.cos(math.radians(60 * i + 30)), c[1] - r * math.sin(math.radians(60 * i + 30))) for i in range(6)]
    s.circle(c, r, fill=SHADE); s.poly(P, fill='white'); s.line(c, P[0], dash=True, w=1); s.dot(c, r=2.4); s.text(((c[0] + P[0][0]) / 2 - 4, (c[1] + P[0][1]) / 2 - 6), '2', italic=False)
    return s.svg()


def fig25():
    s = Svg(270, 254, 15); a, d = 148, (52, -46); A_ = (34, 222); B = (A_[0] + a, A_[1]); C = (B[0] + d[0], B[1] + d[1]); D = (A_[0] + d[0], A_[1] + d[1]); up = lambda p: (p[0], p[1] - a); E, F, G, H = map(up, (A_, B, C, D))
    s.add('<polygon points="' + ' '.join(f'{fm(x)},{fm(y)}' for x, y in (B, D, G)) + '" fill="#e6e6e6" stroke="none"/>')
    s.poly([A_, B, F, E]); s.poly([E, F, G, H]); s.line(B, C); s.line(C, G)
    for q in (A_, C, H): s.line(D, q, dash=True, w=1.1)
    s.line(B, G); s.line(B, D, dash=True); s.line(D, G, dash=True)
    for p, t, dx, dy in ((A_, 'A', -6, 17), (B, 'B', 5, 17), (C, 'C', 12, 5), (D, 'D', -10, -3), (E, 'E', -12, 2), (F, 'F', -8, -7), (G, 'G', 8, -5), (H, 'H', -3, -7)): s.text((p[0] + dx, p[1] + dy), t)
    return s.svg()


def fig28():
    s = Svg(220, 300, 14)
    s.poly([(110, 14), (142, 78), (78, 78)], fill='white'); s.poly([(78, 78), (142, 78), (142, 216), (78, 216)], fill='white')
    s.poly([(78, 140), (78, 200), (32, 236), (32, 196)], fill='white'); s.poly([(142, 140), (142, 200), (188, 236), (188, 196)], fill='white')
    s.poly([(92, 216), (128, 216), (122, 252), (110, 286), (98, 252)], fill='white')
    for p, n in (((110, 62), '1'), ((110, 152), '2'), ((56, 198), '3'), ((164, 198), '4'), ((110, 244), '5')): s.text(p, n, italic=False)
    return s.svg()


ROW = [(0, 10), (1, 15), (2, 25), (3, 30), (4, 20)]


def fig31():
    s = Svg(320, 206, 13); c, r = (102, 102), 90; ang = 90; y = 40
    for (n, p), col in zip(ROW, ('#ffffff', '#ececec', '#d2d2d2', '#b4b4b4', '#969696')):
        b = ang - 3.6 * p; q = lambda t, k=r: (c[0] + k * math.cos(math.radians(t)), c[1] - k * math.sin(math.radians(t))); u, v, m = q(ang), q(b), q((ang + b) / 2, r * .68)
        s.add(f'<path d="M{c[0]} {c[1]} L{fm(u[0])} {fm(u[1])} A{r} {r} 0 0 1 {fm(v[0])} {fm(v[1])} Z" fill="{col}" stroke="{INK}" stroke-width="1"/>'); s.text((m[0], m[1] + 4), f'{p}%', italic=False)
        s.add(f'<rect x="212" y="{y - 11}" width="13" height="13" fill="{col}" stroke="{INK}" stroke-width="0.8"/>'); s.text((232, y), f'{n} ' + ('rowerów' if n == 0 else 'rower' if n == 1 else 'rowery'), italic=False, anchor='start'); ang = b; y += 27
    return s.svg()


# ---------- zadania ----------
tw('1', 1, 'Liczby $x$ oraz $y$ są całkowite i dodatnie. W wyniku dzielenia liczby $x$ przez liczbę $y$ otrzymano iloraz $15$ i resztę $8$.\n\n' + WYB + '\n\nLiczba $\\dfrac xy$ jest równa',
   opcje={'A': '$8+\\dfrac{15}y$', 'B': '$15+\\dfrac8y$', 'C': '$15+\\dfrac8x$', 'D': '$8+\\dfrac{15}x$'}, poprawna='B',
   bledy={'A': 'Zamieniono rolami iloraz i resztę: $x=15y+8$.', 'C': 'Równość $x=15y+8$ dzielimy przez $y$, więc w mianowniku stoi $y$.', 'D': 'Zamieniono rolami iloraz i resztę, a w mianowniku powinien stać dzielnik $y$.'},
   hint=['Zapisz dzielenie z resztą jako równość: $x=15y+8$.', 'Podziel obie strony tej równości przez $y$.'], rozwiazanie='$x=15y+8$, więc $\\dfrac xy=15+\\dfrac8y$.')

tw('2', 1, WYB + '\n\nLiczba $\\dfrac{\\sqrt[3]{45}\\cdot\\sqrt[3]{-18}}{\\sqrt[3]5\\cdot\\sqrt[3]6}$ jest równa',
   opcje={'A': '$(-9)$', 'B': '$(-3)$', 'C': '$3$', 'D': '$9$'}, poprawna='B',
   bledy={'A': 'Liczbę $-27$ podzielono przez $3$; pierwiastek sześcienny to liczba, której sześcian jest równy $-27$.', 'C': 'Pierwiastek sześcienny z liczby ujemnej jest ujemny: $(-3)^3=-27$.', 'D': 'Pierwiastek sześcienny z $-27$ to $-3$; zgubiono minus, a zamiast pierwiastkować podzielono przez $3$.'},
   hint=['Zapisz całe wyrażenie pod jednym pierwiastkiem trzeciego stopnia.', '$\\dfrac{45\\cdot(-18)}{5\\cdot6}=-27$.'], rozwiazanie='$\\sqrt[3]{\\dfrac{45\\cdot(-18)}{30}}=\\sqrt[3]{-27}=-3$.')

tw('3', 1, WYB + '\n\nLiczba $\\dfrac{2^{12}\\cdot4^{10}}{8^9}$ jest równa',
   opcje={'A': '$2^5$', 'B': '$2^{13}$', 'C': '$2^{27}$', 'D': '$2^{59}$'}, poprawna='A',
   bledy={'B': 'Wykładniki $12+10-9$ można tak łączyć dopiero po zamianie $4$ i $8$ na potęgi dwójki.', 'C': 'To sam mianownik: $8^9=2^{27}$.', 'D': 'Wykładnik mianownika trzeba odjąć; tu go dodano.'},
   hint=['Zapisz $4$ i $8$ jako potęgi dwójki.', '$\\dfrac{2^{12}\\cdot2^{20}}{2^{27}}$.'], rozwiazanie='$\\dfrac{2^{12}\\cdot2^{20}}{2^{27}}=2^{32-27}=2^5$.')

tw('4', 1, WYB + '\n\nLiczba $\\log_9\\sqrt[4]3$ jest równa',
   opcje={'A': '$\\tfrac18$', 'B': '$\\tfrac12$', 'C': '$2$', 'D': '$8$'}, poprawna='A',
   bledy={'B': 'To $\\log_93$; trzeba jeszcze uwzględnić pierwiastek czwartego stopnia.', 'C': 'Liczbę $\\tfrac12$ podzielono przez $\\tfrac14$; wykładnik $\\tfrac14$ przechodzi przed logarytm jako czynnik.', 'D': 'To odwrotność wyniku: szukamy wykładnika $x$, dla którego $9^x=3^{\\frac14}$.'},
   hint=['Zapisz obie liczby jako potęgi trójki: $9=3^2$, $\\sqrt[4]3=3^{\\frac14}$.', 'Szukasz liczby $x$, dla której $3^{2x}=3^{\\frac14}$.'], rozwiazanie='$9^x=3^{\\frac14}\\Rightarrow2x=\\tfrac14\\Rightarrow x=\\tfrac18$.')

tw('5', 2, '**Wykaż, że liczba $1501^4-1499^4$ jest podzielna przez $6000$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawne przekształcenia i pełne rozumowanie.'}, {'pkt': 1, 'kryterium': 'Zapis $(1501^2-1499^2)(1501^2+1499^2)$.'}],
   hint=['Czwarta potęga to kwadrat kwadratu. Skorzystaj ze wzoru $a^2-b^2=(a-b)(a+b)$ dla $a=1501^2$ i $b=1499^2$.', 'Do liczby $1501^2-1499^2$ zastosuj ten sam wzór jeszcze raz.'],
   rozwiazanie='$1501^4-1499^4=(1501-1499)(1501+1499)(1501^2+1499^2)=2\\cdot3000\\cdot(1501^2+1499^2)=6000\\cdot(1501^2+1499^2)$, a liczba w nawiasie jest całkowita.')

tw('6', 1, WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od $0$ oraz różnej od $7$ wartość wyrażenia $\\dfrac{x^2-14x+49}{x^2}\\cdot\\dfrac{x^3}{x-7}$ jest równa wartości wyrażenia',
   opcje={'A': '$x-7$', 'B': '$\\dfrac{x-7}x$', 'C': '$x^2-7x$', 'D': '$x^2+7x$'}, poprawna='C',
   bledy={'A': 'Po skróceniu $\\tfrac{x^3}{x^2}$ zostaje jeszcze czynnik $x$.', 'B': 'W liczniku jest $x^3$, a w mianowniku $x^2$, więc $x$ zostaje w liczniku.', 'D': 'Trójmian $x^2-14x+49$ to kwadrat różnicy $(x-7)^2$.'},
   hint=['Rozpoznaj wzór skróconego mnożenia w liczniku pierwszego ułamka.', '$\\dfrac{(x-7)^2}{x^2}\\cdot\\dfrac{x^3}{x-7}$: skróć wspólne czynniki.'], rozwiazanie='$\\dfrac{(x-7)^2\\cdot x^3}{x^2(x-7)}=x(x-7)=x^2-7x$.')

tw('7', 1, WYB + '\n\nRównanie $5x(x^2-7)(x^2-6x+9)=0$ w zbiorze liczb rzeczywistych ma dokładnie',
   opcje={'A': 'dwa rozwiązania.', 'B': 'trzy rozwiązania.', 'C': 'cztery rozwiązania.', 'D': 'pięć rozwiązań.'}, poprawna='C',
   bledy={'A': 'Równanie $x^2=7$ ma dwa rozwiązania; do tego dochodzą $x=0$ i $x=3$.', 'B': 'Równanie $x^2=7$ ma dwa rozwiązania: $\\sqrt7$ i $-\\sqrt7$.', 'D': 'Trójmian $x^2-6x+9=(x-3)^2$ daje tylko jedno rozwiązanie.'},
   hint=['Iloczyn jest równy zeru, gdy któryś czynnik jest równy zeru. Zbadaj każdy osobno.', '$x^2-6x+9=(x-3)^2$.'], rozwiazanie='$x=0$; $x=\\pm\\sqrt7$; $x=3$. Razem cztery rozwiązania.')

tw('8', 2, '**Rozwiąż nierówność**\n$$(x-2)(x+4)>7$$\n**Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $x\\in(-\\infty,-5)\\cup(3,+\\infty)$.'}, {'pkt': 1, 'kryterium': 'Obliczenie pierwiastków trójmianu $x^2+2x-15$: $-5$ i $3$.'}], odpowiedz='$x\\in(-\\infty,-5)\\cup(3,+\\infty)$',
   hint=['Po prawej stronie stoi $7$. Wymnóż nawiasy i przenieś $7$ na lewą stronę.', '$x^2+2x-15>0$.'], rozwiazanie='$x^2+2x-8>7\\Rightarrow x^2+2x-15>0$, $\\Delta=64$, $x_1=-5$, $x_2=3$. Ramiona paraboli są skierowane w górę, więc $x\\in(-\\infty,-5)\\cup(3,+\\infty)$.')

tw('9', 1, PF, wstep='Rozwiązaniem układu równań $\\begin{cases}15x+15y=1\\\\ 12x-12y=1\\end{cases}$ jest para liczb: $x=x_0$, $y=y_0$.',
   stwierdzenia=['Suma $x_0+y_0$ jest liczbą dodatnią.', 'Iloczyn $x_0\\cdot y_0$ jest liczbą dodatnią.'], poprawna='PF',
   bledy_pf={'1': 'Z pierwszego równania $x_0+y_0=\\tfrac1{15}$.', '2': 'Różnica $x_0-y_0=\\tfrac1{12}$ jest większa od sumy $x_0+y_0=\\tfrac1{15}$, więc $y_0<0$, a $x_0>0$.'},
   hint=['Podziel oba równania przez współczynniki: $x+y=\\tfrac1{15}$, $x-y=\\tfrac1{12}$.', 'Dodaj równania stronami, a potem je odejmij. Wystarczą znaki liczb $x_0$ i $y_0$.'],
   rozwiazanie='$x_0+y_0=\\tfrac1{15}>0$. $x_0=\\tfrac12\\left(\\tfrac1{15}+\\tfrac1{12}\\right)>0$, $y_0=\\tfrac12\\left(\\tfrac1{15}-\\tfrac1{12}\\right)<0$, więc iloczyn jest ujemny.')

tw('10', 1, PF, wstep='Funkcja liniowa $f$ jest określona wzorem $f(x)=(k-3)x+(k+1)$, gdzie $k$ jest liczbą rzeczywistą.',
   stwierdzenia=['Funkcja $f$ jest rosnąca dla każdej liczby $k$ należącej do przedziału $(3,+\\infty)$.', 'W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $f$ przechodzi przez punkt $(0,4)$ dla $k=5$.'], poprawna='PF',
   bledy_pf={'1': 'Funkcja liniowa rośnie, gdy współczynnik kierunkowy jest dodatni: $k-3>0$, czyli $k>3$.', '2': 'Dla $k=5$ mamy $f(0)=5+1=6$.'},
   hint=['Jaki znak ma współczynnik kierunkowy funkcji rosnącej?', 'Pierwsza współrzędna punktu $(0,4)$ to $0$, więc oblicz $f(0)=k+1$.'], rozwiazanie='$k-3>0$ dla $k>3$; dla $k=5$ jest $f(0)=6\\ne4$.')

W11 = 'Funkcja $f$ jest określona następująco:\n$$f(x)=\\begin{cases}-x-2 & \\text{dla } x\\in[-3,-1)\\\\ -x & \\text{dla } x\\in[-1,2]\\\\ 2x-5 & \\text{dla } x\\in(2,4]\\end{cases}$$\nWykres funkcji $y=f(x)$ przedstawiono na rysunku.'
F11 = fig11()
tw('11.1', 1, PF, wstep=W11, rysunek=F11,
   stwierdzenia=['Funkcja $f$ jest rosnąca w przedziale $[2,4]$.', 'Funkcja $f$ jest malejąca w przedziale $[-3,-1]$.'], poprawna='PF',
   bledy_pf={'1': 'Wartość $f(2)=-2$ jest mniejsza od wszystkich wartości dla $x\\in(2,4]$, a dalej funkcja rośnie od $-1$ do $3$.', '2': 'Na końcu przedziału wartość skacze w górę: $f(-2)=0$, a $f(-1)=1$.'},
   hint=['Sprawdź, jaką wartość ma funkcja w punktach, w których wykres „skacze”.', 'Porównaj $f(-1)$ z wartościami tuż przed $-1$ oraz $f(2)$ z wartościami tuż za $2$.'],
   rozwiazanie='W $[2,4]$: $f(2)=-2$, a dalej wartości rosną od $-1$ do $3$, więc funkcja jest rosnąca. W $[-3,-1]$: $f(-2)=0<f(-1)=1$, więc funkcja nie jest malejąca.')

tw('11.2', 2, UZ, wstep=W11, rysunek=F11,
   luki=[luka('1. Najmniejsza wartość funkcji $f$ jest równa', '-2', '-2', '−2'), luka('2. Liczba rozwiązań równania $f(x)=-\\sqrt2$ jest równa', '1')],
   bledy_luk={'1': {'2': 'To argument, dla którego funkcja przyjmuje najmniejszą wartość.', '-1': 'Punkt $(2,-2)$ jest zamalowany, więc funkcja przyjmuje też wartość $-2$.'}, '2': {'3': 'Pierwszy i trzeci odcinek leżą powyżej prostej $y=-1$, a $-\\sqrt2\\approx-1{,}41$.', '2': 'Pierwszy i trzeci odcinek leżą powyżej prostej $y=-1$, a $-\\sqrt2\\approx-1{,}41$.'}},
   hint=['Znajdź najniżej położony zamalowany punkt wykresu.', 'Narysuj poziomą prostą $y=-\\sqrt2\\approx-1{,}41$ i policz jej punkty wspólne z wykresem.'],
   rozwiazanie='Najmniejsza wartość: $f(2)=-2$. Prosta $y=-\\sqrt2$ przecina tylko środkowy odcinek, dla $x=\\sqrt2$, więc jest jedno rozwiązanie.', schemat=SCH_LUKI[2])

tw('11.3', 2, UZP, wstep=W11, rysunek=F11,
   luki=[luka('1. Dziedziną funkcji $f$ jest przedział', '[-3,4]', '[-3,4]', '<-3,4>'), luka('2. Zbiorem wszystkich rozwiązań nierówności $f(x)>1$ jest przedział', '(3,4]', '(3,4]', '(3,4>')],
   bledy_luk={'1': {'[-3,4)': 'Punkt $(4,3)$ jest zamalowany, więc $4$ należy do dziedziny.', '[-2,3]': 'To zbiór wartości; dziedzinę odczytujemy z osi $Ox$.'}, '2': {'[3,4]': 'Dla $x=3$ wartość jest równa $1$, a nierówność jest ostra.', '(2,4]': 'Dla $x\\in(2,3]$ wartości są nie większe niż $1$, np. $f(2{,}5)=0$.'}},
   hint=['Dziedzina rozciąga się od skrajnie lewego do skrajnie prawego punktu wykresu.', 'Gdzie wykres leży powyżej prostej $y=1$? Rozwiąż $2x-5>1$.'],
   rozwiazanie='Dziedzina: $[-3,4]$. Na dwóch pierwszych odcinkach wartości są nie większe niż $1$; na trzecim $2x-5>1\\Rightarrow x>3$, czyli $x\\in(3,4]$.', schemat=SCH_LUKI[2])

tw('12', 3, 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=-4x^2+20x-9$. W kartezjańskim układzie współrzędnych $(x,y)$ wykresem funkcji $f$ jest parabola o wierzchołku w punkcie $C$. Ta parabola przecina oś $Ox$ w punktach $A$ oraz $B$.\n\n**Oblicz pole trójkąta $ABC$. Zapisz obliczenia.**',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $P_{ABC}=32$.'}, {'pkt': 2, 'kryterium': 'Obliczenie rzędnej wierzchołka $q=16$ oraz miejsc zerowych $\\tfrac12$ i $\\tfrac92$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $q=16$ albo miejsc zerowych.'}], odpowiedz='$P_{ABC}=32$',
   hint=['Podstawą trójkąta jest odcinek $AB$ na osi $Ox$. Co jest wtedy wysokością?', '$\\Delta=20^2-4\\cdot4\\cdot9=256$; $p=\\tfrac{20}8$.'],
   rozwiazanie='$\\Delta=256$, $x_1=\\tfrac12$, $x_2=\\tfrac92$, $|AB|=4$. $p=\\tfrac52$, $q=f\\left(\\tfrac52\\right)=-25+50-9=16$. $P=\\tfrac12\\cdot4\\cdot16=32$.')

tw('13', 1, 'Wielkości $x$ oraz $y$ zestawione w tabeli są **odwrotnie** proporcjonalne.\n\n| $x$ | $12$ | $15$ |\n|---|---|---|\n| $y$ | $10$ | $a$ |\n\n' + WYB + '\n\nLiczba $a$ jest równa',
   opcje={'A': '$7$', 'B': '$8$', 'C': '$12{,}5$', 'D': '$13$'}, poprawna='B',
   bledy={'A': 'Zachowano stałą sumę $x+y$, a stały jest iloczyn $x\\cdot y$.', 'C': 'Tak byłoby dla wielkości wprost proporcjonalnych.', 'D': 'Do $y$ dodano tyle, ile do $x$; stały jest iloczyn $x\\cdot y$.'},
   hint=['Co jest stałe, gdy wielkości są odwrotnie proporcjonalne?', '$12\\cdot10=15\\cdot a$.'], rozwiazanie='$120=15a\\Rightarrow a=8$.')

tw('14', 3, 'Ciąg $(a_n)$ jest określony wzorem $a_n=\\dfrac{3n+12}{n+1}$ dla każdej liczby naturalnej $n\\ge1$.\n\n**Wyznacz wszystkie wartości $x$, dla których trzywyrazowy ciąg $(a_8,\\ 3x^2,\\ 5x^2+12)$ jest arytmetyczny. Zapisz obliczenia.**',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $x=-4$ oraz $x=4$.'}, {'pkt': 2, 'kryterium': 'Równanie z niewiadomą $x$, np. $\\tfrac{4+5x^2+12}2=3x^2$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $a_8=4$ albo zapis warunku ciągu arytmetycznego dla tych wyrazów.'}], odpowiedz='$x=-4$ lub $x=4$',
   hint=['Zacznij od obliczenia wyrazu $a_8$.', 'Podwojony środkowy wyraz jest równy sumie wyrazów skrajnych: $6x^2=4+5x^2+12$.'], rozwiazanie='$a_8=\\tfrac{36}9=4$. $2\\cdot3x^2=4+5x^2+12\\Rightarrow x^2=16\\Rightarrow x=-4$ lub $x=4$.')

tw('15', 1, 'Ciąg $(a_n)$ jest określony następująco:\n$$\\begin{cases}a_1=4\\\\ a_{n+1}=a_n+3\\end{cases}\\quad\\text{dla każdej liczby naturalnej } n\\ge1.$$\n\n' + WYB + '\n\nSuma sześćdziesięciu początkowych kolejnych wyrazów ciągu $(a_n)$ jest równa',
   opcje={'A': '$181$', 'B': '$184$', 'C': '$5550$', 'D': '$5640$'}, poprawna='C',
   bledy={'A': 'To sześćdziesiąty wyraz ciągu; pytanie dotyczy sumy.', 'B': 'To wyraz $a_{61}$; pytanie dotyczy sumy.', 'D': 'Od wyrazu pierwszego do sześćdziesiątego jest $59$ kroków, więc $a_{60}=4+59\\cdot3$.'},
   hint=['To ciąg arytmetyczny. Jaka jest jego różnica?', '$a_{60}=4+59\\cdot3$, a potem $S_{60}=\\tfrac{a_1+a_{60}}2\\cdot60$.'], rozwiazanie='$a_{60}=4+177=181$, $S_{60}=\\tfrac{4+181}2\\cdot60=5550$.')

tw('16', 1, 'Ciąg geometryczny $(a_n)$, określony dla każdej liczby naturalnej $n\\ge1$, jest **rosnący**. Wyrazy tego ciągu spełniają warunek $a_7=16\\cdot a_5$.\n\n' + WYB + '\n\nIloraz ciągu $(a_n)$ jest równy',
   opcje={'A': '$(-4)$', 'B': '$\\left(-\\tfrac14\\right)$', 'C': '$\\tfrac14$', 'D': '$4$'}, poprawna='D',
   bledy={'A': 'Przy ujemnym ilorazie znaki wyrazów się zmieniają, więc ciąg nie jest rosnący.', 'B': 'Z warunku $a_5q^2=16a_5$ wynika $q^2=16$, a ciąg rosnący nie może mieć ujemnego ilorazu.', 'C': 'Z warunku $a_5q^2=16a_5$ wynika $q^2=16$.'},
   hint=['Od wyrazu piątego do siódmego są dwa kroki: $a_7=a_5q^2$.', '$q^2=16$. Który znak ilorazu daje ciąg rosnący?'], rozwiazanie='$q^2=16$, więc $q=4$ lub $q=-4$. Ciąg o ujemnym ilorazie nie jest monotoniczny, zatem $q=4$.')

tw('17', 2, 'Kąt o mierze $\\alpha$ jest rozwarty oraz $\\sin\\alpha=\\frac1{\\sqrt5}$.\n\n**Oblicz wartość wyrażenia $\\dfrac{5\\sin\\alpha}{\\operatorname{tg}\\alpha}$. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $-2\\sqrt5$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $\\cos\\alpha=-\\tfrac{2\\sqrt5}5$ (lub $-\\tfrac2{\\sqrt5}$).'}], odpowiedz='$-2\\sqrt5$',
   hint=['Zapisz tangens jako iloraz sinusa i cosinusa i uprość wyrażenie.', 'Wyrażenie jest równe $5\\cos\\alpha$. Cosinus kąta rozwartego jest ujemny.'],
   rozwiazanie='$\\dfrac{5\\sin\\alpha}{\\operatorname{tg}\\alpha}=5\\cos\\alpha$. $\\cos^2\\alpha=\\tfrac45$ i $\\cos\\alpha<0$, więc $\\cos\\alpha=-\\tfrac2{\\sqrt5}$, a wyrażenie jest równe $-\\tfrac{10}{\\sqrt5}=-2\\sqrt5$.')

tw('18', 1, 'Dany jest trójkąt prostokątny $ABC$, w którym bok $BC$ jest przeciwprostokątną oraz $|AC|=10$. Tangens kąta $BCA$ jest równy $\\frac45$.\n\n' + WYB + '\n\nOdcinek $AB$ ma długość',
   opcje={'A': '$4$', 'B': '$8$', 'C': '$12{,}5$', 'D': '$\\sqrt{164}$'}, poprawna='B',
   bledy={'A': 'Tangens podaje stosunek boków; licznik $4$ byłby długością boku $AB$ tylko przy $|AC|=5$.', 'C': 'Odwrócono iloraz: naprzeciw kąta $BCA$ leży bok $AB$.', 'D': 'To długość przeciwprostokątnej $BC$.'},
   hint=['Kąt prosty leży przy wierzchołku $A$. Który bok leży naprzeciw kąta $BCA$?', '$\\tfrac{|AB|}{10}=\\tfrac45$.'], rozwiazanie='$\\operatorname{tg}\\sphericalangle BCA=\\tfrac{|AB|}{|AC|}=\\tfrac45$, więc $|AB|=8$.')

tw('19', 1, WYB + '\n\nW każdym trójkącie środek okręgu opisanego na tym trójkącie leży w punkcie przecięcia się',
   opcje={'A': 'dwusiecznych kątów tego trójkąta.', 'B': 'środkowych tego trójkąta.', 'C': 'symetralnych boków tego trójkąta.', 'D': 'wysokości tego trójkąta.'}, poprawna='C',
   bledy={'A': 'Dwusieczne kątów przecinają się w środku okręgu wpisanego w trójkąt.', 'B': 'Środkowe przecinają się w środku ciężkości trójkąta.', 'D': 'Wysokości lub ich przedłużenia przecinają się w ortocentrum.'},
   hint=['Środek okręgu opisanego jest jednakowo odległy od wszystkich wierzchołków.', 'Jaką prostą tworzą punkty jednakowo odległe od końców odcinka?'], rozwiazanie='Środek okręgu opisanego jest jednakowo odległy od wierzchołków, więc leży na symetralnej każdego boku.')

tw('20', 1, 'Punkty $A$, $B$, $C$ oraz $D$ leżą na okręgu o środku w punkcie $O$. Punkt $K$ jest punktem przecięcia cięciwy $AC$ i średnicy $BD$. Kąt $COB$ jest prosty, a kąt $AKD$ ma miarę $70^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta ostrego $BDA$ jest równa', rysunek=fig20(),
   opcje={'A': '$25^\\circ$', 'B': '$45^\\circ$', 'C': '$65^\\circ$', 'D': '$70^\\circ$'}, poprawna='C',
   bledy={'A': 'To miara kąta $DBA$, opartego na łuku $AD$.', 'B': 'To miara kąta wpisanego opartego na łuku $BC$; kąt $BDA$ jest oparty na łuku $AB$.', 'D': 'To miara kąta $AKD$; wierzchołek kąta $BDA$ leży na okręgu.'},
   hint=['W trójkącie $KOC$ znasz kąt prosty przy $O$ i kąt przy $K$, wierzchołkowy do kąta $AKD$.', 'Trójkąt $AOC$ jest równoramienny. Oblicz kąt $AOB$, a potem kąt wpisany oparty na tym samym łuku.'],
   rozwiazanie='$|\\sphericalangle OCA|=20^\\circ=|\\sphericalangle OAC|$, więc $|\\sphericalangle AOC|=140^\\circ$, $|\\sphericalangle AOD|=140^\\circ-90^\\circ=50^\\circ$, $|\\sphericalangle AOB|=130^\\circ$, a kąt wpisany $BDA$ ma $65^\\circ$.')

tw('21', 3, 'Dany jest trapez równoramienny $ABCD$ o podstawach $AB$ i $CD$, w którym kąt $DAB$ ma miarę $60^\\circ$. Przekątna $AC$ tego trapezu jest zawarta w dwusiecznej kąta $DAB$.\n\n**Wykaż, że $|AB|=2\\cdot|CD|$.**',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Uzasadnienie, że $|AD|=|CD|$, i wyznaczenie rzutu ramienia na podstawę $AB$ albo inny postęp prowadzący do tezy (np. kąt $ACB$ jest prosty).'}, {'pkt': 1, 'kryterium': 'Zapisanie, że trójkąt $ACD$ jest równoramienny.'}],
   hint=['Proste $AB$ i $CD$ są równoległe. Porównaj kąty $CAB$, $DCA$ i $DAC$.', 'Oznacz $|AD|=|CD|=a$ i poprowadź wysokości z wierzchołków $C$ i $D$. Jaką długość mają odcinki, które odcinają na podstawie $AB$?'],
   rozwiazanie='$|\\sphericalangle DAC|=|\\sphericalangle CAB|$ (dwusieczna) i $|\\sphericalangle CAB|=|\\sphericalangle DCA|$ (kąty naprzemianległe), więc $|AD|=|CD|=a$. Rzut ramienia na podstawę $AB$ ma długość $a\\cos60^\\circ=\\tfrac a2$, zatem $|AB|=\\tfrac a2+a+\\tfrac a2=2a=2\\cdot|CD|$.')

tw('22', 1, 'Sześciokąt foremny wpisano w koło o promieniu $2$ (zobacz rysunek).\n\n' + WYB + '\n\nPole zacieniowanej figury jest równe', rysunek=fig22(),
   opcje={'A': '$4\\pi-\\sqrt3$', 'B': '$4\\pi-\\dfrac{3\\sqrt3}2$', 'C': '$4\\pi-6\\sqrt3$', 'D': '$\\dfrac{4\\pi-6\\sqrt3}6$'}, poprawna='C',
   bledy={'A': 'Odjęto pole jednego trójkąta równobocznego; sześciokąt składa się z sześciu.', 'B': 'Odjęto pole sześciokąta o boku $1$; tu bok jest równy promieniowi, czyli $2$.', 'D': 'To pole jednego z sześciu zacieniowanych odcinków koła.'},
   hint=['Zacieniowana figura to koło, z którego wycięto sześciokąt.', 'Bok sześciokąta jest równy promieniowi. Sześciokąt składa się z sześciu trójkątów równobocznych o boku $2$.'], rozwiazanie='$P=\\pi\\cdot2^2-6\\cdot\\tfrac{2^2\\sqrt3}4=4\\pi-6\\sqrt3$.')

tw('23', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ proste $k$ oraz $l$ są określone równaniami\n$$k:\\ (m+2)x+2y-3=0\\qquad l:\\ 5x+y+4=0$$\n\n' + WYB + '\n\nProste $k$ oraz $l$ są równoległe, gdy liczba $m$ jest równa',
   opcje={'A': '$3$', 'B': '$5$', 'C': '$8$', 'D': '$10$'}, poprawna='C',
   bledy={'A': 'Porównano współczynniki przy $x$, choć współczynniki przy $y$ są różne: $2$ i $1$.', 'B': 'Porównaj współczynniki kierunkowe: $-\\tfrac{m+2}2=-5$.', 'D': 'Z równania $m+2=10$ wynika $m=8$.'},
   hint=['Zapisz obie proste w postaci $y=ax+b$.', '$k:\\ y=-\\tfrac{m+2}2x+\\tfrac32$, $l:\\ y=-5x-4$.'], rozwiazanie='$-\\tfrac{m+2}2=-5\\Rightarrow m+2=10\\Rightarrow m=8$.')

tw('24', 4, 'W kartezjańskim układzie współrzędnych $(x,y)$ punkty $A=(1,-2)$ oraz $C=(5,6)$ są końcami przekątnej kwadratu $ABCD$. Kwadrat $A\'B\'C\'D\'$ jest obrazem kwadratu $ABCD$ w symetrii osiowej względem osi $Ox$.\n\n**Wyznacz równanie okręgu opisanego na kwadracie $A\'B\'C\'D\'$. Zapisz obliczenia.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $(x-3)^2+(y+2)^2=20$.'}, {'pkt': 3, 'kryterium': 'Obliczenie $r^2=20$ (lub $r=2\\sqrt5$) oraz środka $S\'=(3,-2)$.'}, {'pkt': 2, 'kryterium': 'Obliczenie $A\'=(1,2)$, $C\'=(5,-6)$ oraz $r=2\\sqrt5$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $A\'$ i $C\'$ albo promienia okręgu.'}], odpowiedz='$(x-3)^2+(y+2)^2=20$',
   hint=['Symetria względem osi $Ox$ zmienia znak drugiej współrzędnej, a pierwszą pozostawia bez zmian.', 'Środek okręgu opisanego na kwadracie to środek przekątnej, a promień to połowa jej długości.'],
   rozwiazanie='$A\'=(1,2)$, $C\'=(5,-6)$. Środek: $S\'=(3,-2)$. $|A\'C\'|=\\sqrt{16+64}=4\\sqrt5$, więc $r=2\\sqrt5$ i $r^2=20$. Równanie: $(x-3)^2+(y+2)^2=20$.')

tw('25', 1, 'Dany jest sześcian $ABCDEFGH$ (zobacz rysunek). Pole trójkąta $BDG$ jest równe $18\\sqrt3$.\n\n' + WYB + '\n\nDługość krawędzi tego sześcianu jest równa', rysunek=fig25(),
   opcje={'A': '$3\\sqrt2$', 'B': '$6$', 'C': '$6\\sqrt2$', 'D': '$36$'}, poprawna='B',
   bledy={'A': 'Bok trójkąta ma długość $6\\sqrt2=a\\sqrt2$, więc dzielimy go przez $\\sqrt2$; tu podzielono przez $2$.', 'C': 'To długość boku trójkąta $BDG$, czyli przekątnej ściany.', 'D': 'To kwadrat długości krawędzi: $a^2=36$.'},
   hint=['Boki trójkąta $BDG$ są przekątnymi ścian sześcianu. Jaki to trójkąt?', '$\\tfrac{(a\\sqrt2)^2\\sqrt3}4=18\\sqrt3$.'], rozwiazanie='$\\tfrac{(a\\sqrt2)^2\\sqrt3}4=\\tfrac{a^2\\sqrt3}2=18\\sqrt3\\Rightarrow a^2=36\\Rightarrow a=6$.')

tw('26', 2, 'Dany jest ostrosłup prawidłowy czworokątny, w którym krawędź podstawy ma długość $6$. Ściana boczna tego ostrosłupa tworzy z płaszczyzną podstawy kąt o mierze $60^\\circ$.\n\n**Oblicz objętość tego ostrosłupa. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $V=36\\sqrt3$.'}, {'pkt': 1, 'kryterium': 'Obliczenie wysokości $H=3\\sqrt3$.'}], odpowiedz='$V=36\\sqrt3$',
   hint=['Kąt nachylenia ściany leży w trójkącie, którego bokami są wysokość ostrosłupa, wysokość ściany bocznej i odcinek łączący środek podstawy ze środkiem jej krawędzi.', '$H=3\\operatorname{tg}60^\\circ$.'], rozwiazanie='$H=3\\operatorname{tg}60^\\circ=3\\sqrt3$. $V=\\tfrac13\\cdot36\\cdot3\\sqrt3=36\\sqrt3$.')

tw('27', 1, PF, wstep='Pole powierzchni całkowitej walca $\\mathcal{C}_1$ jest równe $20\\pi$, a objętość tego walca jest równa $12\\pi$. Walec $\\mathcal{C}_2$ jest podobny do walca $\\mathcal{C}_1$ w skali $k=3$.',
   stwierdzenia=['Pole powierzchni całkowitej walca $\\mathcal{C}_2$ jest równe $60\\pi$.', 'Objętość walca $\\mathcal{C}_2$ jest równa $324\\pi$.'], poprawna='FP',
   bledy_pf={'1': 'Pole rośnie $k^2=9$ razy: $9\\cdot20\\pi=180\\pi$.', '2': 'Objętość rośnie $k^3=27$ razy: $27\\cdot12\\pi=324\\pi$.'},
   hint=['Ile razy zwiększa się pole kwadratu, gdy jego bok zwiększymy trzykrotnie?', 'Przy podobieństwie w skali $k$ pola mnoży się przez $k^2$, a objętości przez $k^3$.'], rozwiazanie='$P_2=9\\cdot20\\pi=180\\pi$; $V_2=27\\cdot12\\pi=324\\pi$.')

tw('28', 1, 'Rysunek rakiety składa się z pięciu obszarów ponumerowanych liczbami od $1$ do $5$ (zobacz rysunek: $1$ – czubek, $2$ – kadłub, $3$ – lewy statecznik, $4$ – prawy statecznik, $5$ – płomień). Każdy z tych obszarów należy pokolorować jednym z pięciu kolorów w taki sposób, aby każde dwa obszary graniczące ze sobą miały różny kolor.\n\n' + WYB + '\n\nWszystkich takich sposobów pokolorowania rakiety jest', rysunek=fig28(),
   opcje={'A': '$5^5$', 'B': '$5\\cdot4^4$', 'C': '$5^2\\cdot4^3$', 'D': '$5\\cdot4\\cdot3\\cdot2\\cdot1$'}, poprawna='B',
   bledy={'A': 'Tak byłoby bez warunku, że obszary graniczące ze sobą mają różne kolory.', 'C': 'Wszystkie pięć kolorów można wybierać tylko dla pierwszego z kolorowanych obszarów.', 'D': 'Kolory mogą się powtarzać w obszarach, które ze sobą nie graniczą, np. w obu statecznikach.'},
   hint=['Zacznij od kadłuba. Z którymi obszarami on graniczy?', 'Czubek, stateczniki i płomień graniczą tylko z kadłubem, więc dla każdego z nich zostają $4$ kolory.'], rozwiazanie='Kadłub: $5$ kolorów; każdy z czterech pozostałych obszarów graniczy tylko z kadłubem: po $4$ kolory. Razem $5\\cdot4^4$.')

tw('29', 1, 'Ze zbioru wszystkich liczb naturalnych dwucyfrowych losujemy jedną liczbę. Zdarzenie $A$ polega na tym, że wylosujemy liczbę, która jest wielokrotnością liczby $23$.\n\n' + WYB + '\n\nPrawdopodobieństwo zdarzenia $A$ jest równe',
   opcje={'A': '$\\tfrac3{90}$', 'B': '$\\tfrac4{90}$', 'C': '$\\tfrac4{89}$', 'D': '$\\tfrac5{90}$'}, poprawna='B',
   bledy={'A': 'Dwucyfrowe wielokrotności liczby $23$ to $23$, $46$, $69$ i $92$; jedną pominięto.', 'C': 'Liczb od $10$ do $99$ jest $99-10+1=90$.', 'D': 'Piąta wielokrotność, $115$, ma już trzy cyfry.'},
   hint=['Ile jest liczb od $10$ do $99$?', 'Wypisz dwucyfrowe wielokrotności liczby $23$.'], rozwiazanie='$|\\Omega|=90$, $A=\\{23,46,69,92\\}$, więc $P(A)=\\tfrac4{90}$.')

tw('30', 1, 'Nauczycielka, aby ustalić oceny roczne, oblicza średnie ważone ocen otrzymanych przez uczniów. Ocenom przypisano wagi: ocena ze sprawdzianu – waga $5$, ocena z kartkówki – waga $3$, ocena za aktywność – waga $2$.\n\nMichał w trakcie roku otrzymał następujące oceny:\n\n| Sprawdziany | Kartkówki | Aktywność |\n|---|---|---|\n| $4,\\ 3$ | $5,\\ 4,\\ 2$ | $5,\\ 4,\\ 5$ |\n\n' + WYB + '\n\nŚrednia ważona ocen uzyskanych przez Michała jest równa',
   opcje={'A': '$3{,}2$', 'B': '$3{,}84$', 'C': '$4$', 'D': '$9{,}6$'}, poprawna='B',
   bledy={'A': 'Sumę $96$ podzielono przez $30$; suma wag to $2\\cdot5+3\\cdot3+3\\cdot2=25$.', 'C': 'To zwykła średnia, w której wszystkie oceny liczą się tak samo.', 'D': 'Sumę $96$ podzielono przez $5+3+2$; każda ocena ma własną wagę, więc suma wag to $25$.'},
   hint=['Każdą ocenę pomnóż przez jej wagę, a sumę iloczynów podziel przez sumę wag wszystkich ocen.', 'Licznik: $5(4+3)+3(5+4+2)+2(5+4+5)$, mianownik: $2\\cdot5+3\\cdot3+3\\cdot2$.'], rozwiazanie='$\\dfrac{5\\cdot7+3\\cdot11+2\\cdot14}{10+9+6}=\\dfrac{96}{25}=3{,}84$.')

tw('31', 1, 'Wśród $40$ rodzin przeprowadzono ankietę o liczbie posiadanych rowerów. Wyniki przedstawiono na diagramie kołowym: $0$ rowerów – $10\\%$ rodzin, $1$ rower – $15\\%$, $2$ rowery – $25\\%$, $3$ rowery – $30\\%$, $4$ rowery – $20\\%$.\n\n' + WYB + '\n\nMediana liczby rowerów w tych rodzinach jest równa', rysunek=fig31(),
   opcje={'A': '$2$', 'B': '$2{,}5$', 'C': '$3$', 'D': '$3{,}5$'}, poprawna='B',
   bledy={'A': 'To tylko $20.$ wynik; przy $40$ wynikach mediana jest średnią $20.$ i $21.$', 'C': 'To dominanta, a zarazem $21.$ wynik; mediana jest średnią $20.$ i $21.$ wyniku.', 'D': 'Środkowe wyniki to $2$ i $3$; sprawdź sumy narastające: $4,10,20,32,40$.'},
   hint=['Zamień procenty na liczby rodzin: $4,6,10,12,8$.', 'Przy $40$ wynikach mediana jest średnią $20.$ i $21.$ wyniku po uporządkowaniu.'], rozwiazanie='Liczby rodzin: $4,6,10,12,8$; narastająco: $4,10,20,32,40$. Wynik $20.$ to $2$, a $21.$ to $3$. Mediana: $2{,}5$.')

W32 = 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=3\\left(x-\\sqrt{10}\\right)^2-\\pi$.'
tw('32.1', 1, WYB + '\n\nFunkcja $f$ przyjmuje wartość **najmniejszą** w przedziale $[0,7]$ dla argumentu', wstep=W32,
   opcje={'A': '$0$', 'B': '$3$', 'C': '$\\sqrt{10}$', 'D': '$7$'}, poprawna='C',
   bledy={'A': 'Ramiona paraboli są skierowane w górę, a wierzchołek należy do przedziału, więc to w nim wartość jest najmniejsza.', 'B': 'Liczba $3$ leży blisko wierzchołka, ale jego pierwsza współrzędna to $\\sqrt{10}\\approx3{,}16$.', 'D': 'Ramiona paraboli są skierowane w górę, więc na końcu przedziału wartość jest większa niż w wierzchołku.'},
   hint=['Odczytaj wierzchołek paraboli z postaci kanonicznej.', 'Współczynnik $3$ jest dodatni, więc wierzchołek to najniższy punkt wykresu.'], rozwiazanie='Wierzchołek $W=(\\sqrt{10},-\\pi)$, ramiona skierowane w górę, $\\sqrt{10}\\in[0,7]$.')

tw('32.2', 1, WYB + '\n\nFunkcja $f$ przyjmuje wartość **największą** w przedziale $[0,7]$ dla argumentu', wstep=W32,
   opcje={'A': '$0$', 'B': '$3$', 'C': '$\\sqrt{10}$', 'D': '$7$'}, poprawna='D',
   bledy={'A': 'Dalej od wierzchołka leży drugi koniec: $7-\\sqrt{10}\\approx3{,}84$, a $\\sqrt{10}-0\\approx3{,}16$.', 'B': 'Blisko wierzchołka wartości są małe; największej szukamy na końcach przedziału.', 'C': 'W wierzchołku funkcja przyjmuje wartość najmniejszą.'},
   hint=['Największej wartości szukaj na końcach przedziału.', 'Który koniec, $0$ czy $7$, leży dalej od $\\sqrt{10}\\approx3{,}16$?'], rozwiazanie='$7-\\sqrt{10}\\approx3{,}84>\\sqrt{10}\\approx3{,}16$, więc największa wartość jest dla $x=7$.')


# ---------- sprawdzenie wyników ----------
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(B[n]['pkt'] == A.orig[n]['pkt'] and B[n]['typ'] == A.orig[n]['typ'] for n in B)
KLUCZ = dict(zip('1 2 3 4 6 7 9 10 11.1 13 15 16 18 19 20 22 23 25 27 28 29 30 31 32.1 32.2'.split(), 'B B A A C C PF PF PF B C D B C C C C B FP B B B B C D'.split()))
for nr, p in KLUCZ.items(): assert B[nr]['poprawna'] == p, nr
R = [Fr(i, 6) for i in range(-60, 61)]; near = lambda a, b: abs(a - b) < 1e-9
assert Fr(15 * 9 + 8, 9) == 15 + Fr(8, 9) and Fr(45 * -18, 30) == -27 == (-3) ** 3 and Fr(2 ** 12 * 4 ** 10, 8 ** 9) == 2 ** 5 and near(math.log(3 ** .25, 9), .125)
assert 1501 ** 4 - 1499 ** 4 == 6000 * (1501 ** 2 + 1499 ** 2)
assert all((x * x - 14 * x + 49) / (x * x) * x ** 3 / (x - 7) == x * x - 7 * x for x in R if x not in (0, 7))
assert all(((x - 2) * (x + 4) > 7) == (x < -5 or x > 3) for x in R)
x0, y0 = (Fr(1, 15) + Fr(1, 12)) / 2, (Fr(1, 15) - Fr(1, 12)) / 2; assert 15 * x0 + 15 * y0 == 1 == 12 * x0 - 12 * y0 and x0 > 0 > y0 and x0 + y0 > 0
f11 = lambda x: -x - 2 if -3 <= x < -1 else -x if -1 <= x <= 2 else 2 * x - 5 if 2 < x <= 4 else None
D11 = [x for x in R if f11(x) is not None]; assert (D11[0], D11[-1]) == (-3, 4) and min(map(f11, D11)) == -2 == f11(2) and [x for x in D11 if f11(x) > 1] == [x for x in R if 3 < x <= 4]
S11 = [x for x in D11 if x >= 2]; assert all(f11(a) < f11(b) for a, b in zip(S11, S11[1:])) and f11(-2) < f11(-1) and near(f11(2 ** .5), -2 ** .5) and min(f11(x) for x in D11 if x < -1 or x > 2) > -2 ** .5
f12 = lambda x: -4 * x * x + 20 * x - 9; assert f12(Fr(1, 2)) == f12(Fr(9, 2)) == 0 and f12(Fr(5, 2)) == 16 and Fr(1, 2) * 4 * 16 == 32
assert 12 * 10 == 15 * 8 and Fr(3 * 8 + 12, 9) == 4 and [x for x in range(-20, 21) if 6 * x * x == 4 + 5 * x * x + 12] == [-4, 4]
assert sum(4 + 3 * i for i in range(60)) == 5550 and (4 + 184) * 30 == 5640 and near(-5 * math.sqrt(1 - 1 / 5), -2 * 5 ** .5) and 10 * Fr(4, 5) == 8 and 164 == 100 + 64
assert (180 - 2 * 20) - 90 == 50 and (180 - 50) / 2 == 65 and near(6 * 4 * 3 ** .5 / 4, 6 * 3 ** .5) and Fr(8 + 2, 2) == 5
assert (4 ** 2 + 8 ** 2) / 4 == 20 and ((1 + 5) / 2, (2 - 6) / 2) == (3, -2) and near(2 * 36 * 3 ** .5 / 4, 18 * 3 ** .5) and 36 * 3 / 3 == 36
assert 2 * 2 * (2 + 3) == 20 and 2 * 2 * 3 == 12 and 2 * 6 * (6 + 9) == 180 and 36 * 9 == 324
assert sum(all(k[1] != k[j] for j in (0, 2, 3, 4)) for k in itertools.product(range(5), repeat=5)) == 5 * 4 ** 4
assert [n for n in range(10, 100) if n % 23 == 0] == [23, 46, 69, 92] and Fr(5 * 7 + 3 * 11 + 2 * 14, 25) == Fr('3.84') and mean((4, 3, 5, 4, 2, 5, 4, 5)) == 4 and Fr(96, 30) == Fr('3.2')
L31 = [n for n, p in ROW for _ in range(40 * p // 100)]; assert len(L31) == 40 and median(L31) == 2.5
f32 = lambda x: 3 * (x - 10 ** .5) ** 2; assert min((0, 3, 10 ** .5, 7), key=f32) == 10 ** .5 and max((0, 3, 10 ** .5, 7), key=f32) == 7

A.zapisz()
