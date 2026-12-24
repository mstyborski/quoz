#!/usr/bin/env python3
"""Arkusz PP maj 2024 (termin główny, formuła 2023, wersja A) → matura/data/arkusze/PP-2024-05.json.
Treść i klucz: CKE. Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura. Arkusz miał 46 punktów."""
import math
from fractions import Fraction as Fr
from itertools import permutations, product
from statistics import median
from wspolne import Arkusz, luka, WYB, PF
from rysunki import Svg, Graph, GRID, SHADE, INK, arrow_defs, bar_chart, inter

A = Arkusz('PP-2024-05', 'Matura PP, maj 2024', 'CKE, egzamin maturalny z matematyki, poziom podstawowy, maj 2024 (termin główny), zad. ', pkt=46, kolejnosc=5.5)
t = A.task
POZA = 'Zagadnienie spoza podstawy programowej z 2024 r.'


# ---------- rysunki ----------
def os_liczb(zewn, domk):
    """Oś z zaznaczonym zbiorem: zewn – dwie półproste, w przeciwnym razie odcinek; domk – końce zamalowane."""
    s = Svg(280, 56); y, a, b = 32, 100, 180
    s.add(arrow_defs())
    for x0, x1 in ([(14, a), (b, 250)] if zewn else [(a, b)]):
        s.add(f'<rect x="{x0}" y="{y - 14}" width="{x1 - x0}" height="14" fill="{SHADE}"/>')
        s.line((x0, y - 14), (x1, y - 14), w=1.1)
    s.line((a, y - 14), (a, y), w=1.1); s.line((b, y - 14), (b, y), w=1.1)
    s.add(f'<line x1="8" y1="{y}" x2="266" y2="{y}" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/>')
    s.dot((a, y), not domk); s.dot((b, y), not domk)
    s.text((a, y + 18), '−2', italic=False); s.text((b, y + 18), '4', italic=False); s.text((262, y + 18), 'x')
    return s.svg()


def fig11():
    g = Graph(-5, 5, -4, 6, u=24, labels=False)
    g.el = [e for e in g.el if GRID not in e]   # w arkuszu bez kratki, tylko jednostki na osiach
    for i in range(-5, 5): g.line((g.P(i, 0)[0], g.P(i, 0)[1] - 3), (g.P(i, 0)[0], g.P(i, 0)[1] + 3), w=1)
    for j in range(-4, 6): g.line((g.P(0, j)[0] - 3, g.P(0, j)[1]), (g.P(0, j)[0] + 3, g.P(0, j)[1]), w=1)
    g.seg((-2, 6), (3.2, -1.8)); g.seg((-3.4, 4.1), (2, -4))
    g.text((g.P(1, 0)[0], g.P(1, 0)[1] + 16), '1', italic=False); g.text((g.P(0, 1)[0] - 8, g.P(0, 1)[1] + 4), '1', italic=False); g.text((g.P(0, 0)[0] - 8, g.P(0, 0)[1] + 16), '0', italic=False)
    return g.svg()


F = lambda x: -(x - 1) ** 2 + 9


def par(g, fn, w=2):
    xs = [g.x0 + i * (g.x1 - g.x0) / 400 for i in range(401)]
    xs = [x for x in xs if g.y0 <= fn(x) <= g.y1]
    return g.fn(fn, xs[0], xs[-1], w=w)


def podpisy(g):
    """Liczby przy co drugiej kratce – przy małej skali nie nachodzą na siebie."""
    m = lambda n: ('−' if n < 0 else '') + str(abs(n))
    for i in range(g.x0, g.x1 + 1):
        if i and i % 2 == 0: g.text((g.P(i, 0)[0], g.P(0, 0)[1] + 13), m(i), italic=False)
    for j in range(g.y0, g.y1 + 1):
        if j and j % 2 == 0: g.text((g.P(0, 0)[0] - 5, g.P(0, j)[1] + 4), m(j), italic=False, anchor='end')
    g.text((g.P(0, 0)[0] - 5, g.P(0, 0)[1] + 13), '0', italic=False, anchor='end')


def fig14():
    g = Graph(-7, 7, -6, 10, u=19, size=12, labels=False); podpisy(g)
    par(g, F); g.text(g.P(-4.4, 5.3), 'y = f(x)', size=14)
    return g.svg()


W144 = [('A', -7, 3, -6, 10, lambda x: F(x + 3)), ('B', -3, 7, -6, 10, lambda x: F(x - 2)), ('C', -4, 6, -8, 8, lambda x: F(x) - 3),
        ('D', -4, 6, -10, 6, lambda x: -F(x)), ('E', -6, 4, -6, 10, lambda x: F(-x)), ('F', -6, 4, -10, 6, lambda x: -F(-x))]


def fig144():
    u, pw, ph = 14, 192, 276; s = Svg(2 * pw, 3 * ph)
    for i, (n, x0, x1, y0, y1, fn) in enumerate(W144):
        g = Graph(x0, x1, y0, y1, u=u, pad=22, size=11, labels=False); podpisy(g); par(g, fn, 1.8)
        X, Y = (i % 2) * pw + 6, (i // 2) * ph + 4
        s.add(f'<svg x="{X}" y="{Y}" width="{g.w}" height="{g.h}" viewBox="0 0 {g.w} {g.h}" font-size="11">' + ''.join(g.el) + '</svg>')
        s.text((X + 8, Y + 15), n + '.', italic=False, bold=True, size=15)
    return s.svg()


def fig18():
    g = Graph(-3, 3, -1, 3, u=32); O = g.P(0, 0)
    g.angle(O, g.P(-1, 3), g.P(2, 0), r=22, label='α', lr=13)
    g.seg((0, 0), (-1, 3)); g.seg((0, 0), (3, 0))
    return g.svg()


def fig20():
    s = Svg(300, 180); K, L, M = (30, 150), (270, 150), (118, 26)
    a, b = math.dist(K, M), math.dist(L, M); N = (K[0] + (L[0] - K[0]) * a / (a + b), 150)
    s.angle(M, K, N, r=26, fill='none'); s.angle(M, N, L, r=22, fill='none')
    s.poly([K, L, M]); s.line(M, N)
    for p, n in (((18, 162), 'K'), ((283, 162), 'L'), ((118, 17), 'M'), ((N[0], 169), 'N')): s.text(p, n)
    s.text((62, 84), 'a'); s.text((208, 84), 'b'); s.text(((M[0] + N[0]) / 2 + 11, 98), 'e'); s.text(((K[0] + N[0]) / 2, 166), 'c'); s.text(((L[0] + N[0]) / 2, 166), 'd')
    return s.svg()


def fig22():
    s = Svg(280, 260); c, r = (130, 130), 100
    P = lambda d, q=r: (c[0] + q * math.cos(math.radians(d)), c[1] - q * math.sin(math.radians(d)))
    A_, B, C = P(208), P(292), P(146)
    s.circle(c, r); s.angle(A_, B, c, r=46); s.angle(C, A_, B, r=44, fill='none', label='42°', lr=29)
    s.poly([A_, B, C]); s.line(A_, P(28, 148)); s.dot(c, r=2.4)
    s.text((A_[0] - 13, A_[1] + 6), 'A'); s.text((B[0] + 4, B[1] + 18), 'B'); s.text((C[0] - 10, C[1] - 6), 'C'); s.text((c[0] - 2, c[1] - 10), 'S')
    return s.svg()


HX = [(37, 185), (99, 185), (151, 151), (114, 116), (53, 116), (0, 151)]   # przód-lewy, przód-prawy, prawy, tył-prawy, tył-lewy, lewy


def granias(kat=None, wys=False):
    s = Svg(200, 215); q = 1.05
    D = [(18 + x * q, 6 + y * q) for x, y in HX]; G = [(x, y - 116 * q) for x, y in D]
    if kat:
        v, a, b = kat; s.angle(D[v], a(D, G), b(D, G), r=28)
    for i in range(6):
        j = (i + 1) % 6
        s.line(G[i], G[j]); s.line(D[i], D[j], dash=i in (2, 3, 4)); s.line(D[i], G[i], dash=i in (3, 4))
    if kat: s.line(D[kat[0]], kat[1](D, G), w=2.2); s.line(D[kat[0]], kat[2](D, G), w=2.2)
    if wys: s.text((D[2][0] + 13, (D[2][1] + G[2][1]) / 2 + 5), '6', italic=False)
    return s.svg()


def fig31():
    s = Svg(330, 130); x0, y0, w, h = 40, 34, 84, 66
    s.poly([(x0, y0), (x0 + 3 * w, y0), (x0 + 3 * w, y0 + h), (x0, y0 + h)], dash=True)
    for i in (1, 2): s.line((x0 + i * w, y0), (x0 + i * w, y0 + h), dash=True)
    for i in range(3): s.text((x0 + (i + .5) * w, y0 - 9), 'y'); s.text((x0 + (i + .5) * w, y0 + h / 2 + 5), f'wybieg {i + 1}.', italic=False, size=13)
    s.text((x0 - 14, y0 + h / 2 + 5), 'x')
    return s.svg()


# ---------- zadania ----------
t('1', 'wybor', 1, 'II', 'I.7', 'Dana jest nierówność $$|x-1|\\ge3$$ Na którym rysunku poprawnie zaznaczono na osi liczbowej zbiór wszystkich liczb rzeczywistych spełniających powyższą nierówność? Wybierz właściwą odpowiedź spośród podanych.',
  szerokie=1, opcje={'A': os_liczb(False, True), 'B': os_liczb(True, True), 'C': os_liczb(False, False), 'D': os_liczb(True, False)}, poprawna='B',
  bledy={'A': 'To rozwiązanie nierówności $|x-1|\\le3$: liczby odległe od $1$ najwyżej o $3$.', 'C': 'To rozwiązanie nierówności $|x-1|<3$.', 'D': 'Nierówność jest nieostra, więc liczby $-2$ i $4$ też ją spełniają.'},
  hint=['$|x-1|$ to odległość liczby $x$ od liczby $1$ na osi.', 'Szukamy liczb odległych od $1$ co najmniej o $3$: $x\\le1-3$ lub $x\\ge1+3$.'],
  rozwiazanie='$|x-1|\\ge3$, gdy $x-1\\le-3$ lub $x-1\\ge3$, czyli $x\\in(-\\infty,-2]\\cup[4,+\\infty)$. Końce należą do zbioru, bo nierówność jest nieostra.')

t('2', 'wybor', 1, 'I', 'I.4', WYB + '\n\nLiczba $\\left(\\dfrac{1}{16}\\right)^8\\cdot8^{16}$ jest równa',
  opcje={'A': '$2^{24}$', 'B': '$2^{16}$', 'C': '$2^{12}$', 'D': '$2^8$'}, poprawna='B',
  bledy={'A': 'Sprawdź wykładniki: $\\left(\\tfrac1{16}\\right)^8=2^{-32}$ i $8^{16}=2^{48}$; ich suma to $16$.', 'C': 'Sprawdź wykładniki: $-32+48=16$.', 'D': 'To byłby wynik przy $8^{16}=2^{40}$; tymczasem $(2^3)^{16}=2^{48}$.'},
  hint=['Zapisz obie liczby jako potęgi dwójki: $\\tfrac1{16}=2^{-4}$, $8=2^3$.', '$2^{-4\\cdot8}\\cdot2^{3\\cdot16}$.'],
  rozwiazanie='$\\left(2^{-4}\\right)^8\\cdot\\left(2^3\\right)^{16}=2^{-32}\\cdot2^{48}=2^{16}$.')

t('3', 'otwarte', 2, 'IV', 'I.2', '**Wykaż, że dla każdej liczby naturalnej $n\\ge1$ liczba $n^2+(n+1)^2+(n+2)^2$ przy dzieleniu przez $3$ daje resztę $2$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie: przekształcenie do postaci $3(n^2+2n+1)+2$ albo postać $3n^2+6n+5$ z uzasadnieniem, że $3n^2$ i $6n$ dzielą się przez $3$, a $5$ daje resztę $2$; albo pełny dowód z resztami kwadratów trzech kolejnych liczb.'},
           {'pkt': 1, 'kryterium': 'Przekształcenie do postaci $n^2+n^2+2n+1+n^2+4n+4$ albo zapis, że dokładnie jedna z trzech kolejnych liczb dzieli się przez $3$, a kwadrat liczby niepodzielnej przez $3$ daje resztę $1$.'}],
  uwagi=['Sprawdzenie tezy tylko dla wybranych $n$ daje $0$ pkt.'],
  hint=['Rozwiń kwadraty i zredukuj wyrazy podobne.', 'Otrzymasz $3n^2+6n+5$; zapisz $5=3+2$ i wyłącz $3$ przed nawias.'],
  rozwiazanie='$n^2+(n+1)^2+(n+2)^2=n^2+n^2+2n+1+n^2+4n+4=3n^2+6n+5=3(n^2+2n+1)+2$. Liczba $n^2+2n+1$ jest naturalna, więc $3(n^2+2n+1)$ dzieli się przez $3$, a cała suma daje przy dzieleniu przez $3$ resztę $2$.')

t('4', 'wybor', 1, 'I', 'I.9', WYB + '\n\nLiczba $\\log_{\\sqrt3}9$ jest równa',
  opcje={'A': '$2$', 'B': '$3$', 'C': '$4$', 'D': '$9$'}, poprawna='C',
  bledy={'A': 'To $\\log_39$. Tutaj podstawą jest $\\sqrt3$.', 'B': '$(\\sqrt3)^3=3\\sqrt3$, a nie $9$.', 'D': 'To liczba logarytmowana; logarytm jest wykładnikiem potęgi.'},
  hint=['Do jakiej potęgi trzeba podnieść $\\sqrt3$, aby otrzymać $9$?', '$(\\sqrt3)^2=3$, a $3^2=9$.'],
  rozwiazanie='$(\\sqrt3)^4=\\left((\\sqrt3)^2\\right)^2=3^2=9$, więc $\\log_{\\sqrt3}9=4$.')

t('5', 'wybor', 1, 'I', 'II.1', WYB + '\n\nDla każdej liczby rzeczywistej $a$ i dla każdej liczby rzeczywistej $b$ wartość wyrażenia $(2a+b)^2-(2a-b)^2$ jest równa wartości wyrażenia',
  opcje={'A': '$8a^2$', 'B': '$8ab$', 'C': '$-8ab$', 'D': '$2b^2$'}, poprawna='B',
  bledy={'A': 'Wyrazy $4a^2$ się redukują: $4a^2-4a^2=0$.', 'C': 'Błąd znaku: $4ab-(-4ab)=8ab$.', 'D': 'Pominięte podwojone iloczyny i błąd znaku: $b^2-b^2=0$.'},
  hint=['Rozwiń oba kwadraty albo użyj wzoru $x^2-y^2=(x-y)(x+y)$.', '$(2a+b-2a+b)(2a+b+2a-b)$.'],
  rozwiazanie='$(2a+b)^2-(2a-b)^2=(4a^2+4ab+b^2)-(4a^2-4ab+b^2)=8ab$.')

t('6', 'wybor', 1, 'III', 'III.3', WYB + '\n\nZbiorem wszystkich rozwiązań nierówności $$1-\\frac32x<\\frac23-x$$ jest przedział',
  opcje={'A': '$\\left(-\\infty,-\\tfrac23\\right)$', 'B': '$\\left(-\\infty,\\tfrac23\\right)$', 'C': '$\\left(-\\tfrac23,+\\infty\\right)$', 'D': '$\\left(\\tfrac23,+\\infty\\right)$'}, poprawna='D',
  bledy={'A': 'Błąd znaku i zwrotu: z $-\\tfrac12x<-\\tfrac13$ wynika $x>\\tfrac23$.', 'B': 'Przy dzieleniu przez liczbę ujemną zwrot nierówności się zmienia.', 'C': 'Iloraz dwóch liczb ujemnych $-\\tfrac13$ i $-\\tfrac12$ jest dodatni.'},
  hint=['Pomnóż obie strony przez $6$, aby pozbyć się ułamków.', '$6-9x<4-6x$, czyli $-3x<-2$.'],
  rozwiazanie='$6-9x<4-6x$, $-3x<-2$, $x>\\tfrac23$. Zbiór rozwiązań: $\\left(\\tfrac23,+\\infty\\right)$.')

t('7', 'wybor', 1, 'III', 'III.1', WYB + '\n\nRównanie $\\dfrac{x+1}{(x+2)(x-3)}=0$ w zbiorze liczb rzeczywistych',
  opcje={'A': 'nie ma rozwiązania.', 'B': 'ma dokładnie jedno rozwiązanie: $(-1)$.', 'C': 'ma dokładnie dwa rozwiązania: $(-2)$ oraz $3$.', 'D': 'ma dokładnie trzy rozwiązania: $(-1)$, $(-2)$ oraz $3$.'}, poprawna='B',
  bledy={'A': 'Licznik zeruje się dla $x=-1$, a mianownik jest wtedy różny od zera.', 'C': 'To miejsca zerowe mianownika; dla nich wyrażenie nie ma sensu.', 'D': 'Liczby $-2$ i $3$ nie należą do dziedziny równania.'},
  hint=['Ułamek jest równy zero, gdy jego licznik jest zerem, a mianownik nie.', '$x+1=0$ daje $x=-1$; sprawdź mianownik dla tej liczby.'],
  rozwiazanie='Dziedzina: $x\\ne-2$ i $x\\ne3$. Licznik: $x+1=0$, więc $x=-1$. Mianownik dla $x=-1$ jest równy $1\\cdot(-4)=-4\\ne0$, więc $-1$ jest jedynym rozwiązaniem.')

t('8', 'pf', 1, 'III', 'II.2 III.5', PF, wstep='Dany jest wielomian $W(x)=3x^3+6x^2+9x$.',
  stwierdzenia=['Wielomian $W$ jest iloczynem wielomianów $F(x)=3x$ i $G(x)=x^2+2x+3$.', 'Liczba $(-1)$ jest rozwiązaniem równania $W(x)=0$.'], poprawna='PF',
  bledy_pf={'1': '$3x(x^2+2x+3)=3x^3+6x^2+9x$ – dokładnie $W(x)$.', '2': '$W(-1)=-3+6-9=-6\\ne0$.'},
  hint=['Pomnóż $3x$ przez każdy składnik wielomianu $G$.', 'Oblicz $W(-1)=3\\cdot(-1)+6\\cdot1+9\\cdot(-1)$.'],
  rozwiazanie='$3x\\cdot(x^2+2x+3)=3x^3+6x^2+9x=W(x)$ (P). $W(-1)=-3+6-9=-6\\ne0$ (F).')

t('9', 'otwarte', 3, 'IV', 'III.5', '**Rozwiąż równanie** $$x^3-2x^2-3x+6=0$$ **Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-\\sqrt3$, $\\sqrt3$, $2$.'},
           {'pkt': 2, 'kryterium': 'Postać $(x-2)(x^2-3)=0$ i rozwiązanie jednego z równań: $x=2$ albo $x=\\pm\\sqrt3$; albo rozkład $(x-2)(x-\\sqrt3)(x+\\sqrt3)$.'},
           {'pkt': 1, 'kryterium': 'Zapis lewej strony jako iloczynu, np. $(x-2)(x^2-3)$, albo jedno rozwiązanie ze sprawdzeniem, że spełnia równanie.'}],
  uwagi=['Podzielenie obu stron przez $x-2$ bez założenia $x\\ne2$ gubi rozwiązanie i kosztuje punkty.'],
  hint=['Pogrupuj wyrazy: dwa pierwsze i dwa ostatnie.', '$x^2(x-2)-3(x-2)=(x-2)(x^2-3)$.'],
  rozwiazanie='$x^2(x-2)-3(x-2)=0$, $(x-2)(x^2-3)=0$. Stąd $x-2=0$ lub $x^2=3$, czyli $x=2$, $x=\\sqrt3$ lub $x=-\\sqrt3$.')

SAD = lambda r2: '$\\begin{cases}x+y=1960\\\\' + r2 + '\\end{cases}$'
t('10', 'wybor', 1, 'III', 'IV.2', 'W październiku 2022 roku założono dwa sady, w których posadzono łącznie $1960$ drzew. Po roku stwierdzono, że uschło $5\\%$ drzew w pierwszym sadzie i $10\\%$ drzew w drugim sadzie. Uschnięte drzewa usunięto, a nowych nie dosadzano. Liczba drzew, które pozostały w drugim sadzie, stanowiła $60\\%$ liczby drzew, które pozostały w pierwszym sadzie.\n\nNiech $x$ oraz $y$ oznaczają liczby drzew posadzonych – odpowiednio – w pierwszym i drugim sadzie.\n\n' + WYB + '\n\nUkładem równań, którego poprawne rozwiązanie prowadzi do obliczenia liczby $x$ drzew posadzonych w pierwszym sadzie oraz liczby $y$ drzew posadzonych w drugim sadzie, jest',
  szerokie=1, opcje={'A': SAD('0{,}6\\cdot0{,}95x=0{,}9y'), 'B': SAD('0{,}95x=0{,}6\\cdot0{,}9y'), 'C': SAD('0{,}05x=0{,}6\\cdot0{,}1y'), 'D': SAD('0{,}4\\cdot0{,}95x=0{,}9y')}, poprawna='A',
  bledy={'B': 'Odwrócona zależność: to drugi sad ma $60\\%$ liczby drzew pierwszego.', 'C': 'Zapisane drzewa uschnięte ($5\\%$ i $10\\%$), a warunek dotyczy tych, które pozostały.', 'D': 'Drugi sad stanowi $60\\%$ pierwszego, a nie jest o $60\\%$ mniejszy.'},
  hint=['Po roku w pierwszym sadzie zostało $0{,}95x$ drzew, a w drugim $0{,}9y$.', 'Liczba drzew w drugim sadzie to $60\\%$ liczby drzew w pierwszym.'],
  rozwiazanie='Pozostało $0{,}95x$ drzew w pierwszym i $0{,}9y$ w drugim sadzie. Warunek: $0{,}9y=0{,}6\\cdot0{,}95x$; razem posadzono $x+y=1960$.')

UK = lambda a, b: '$\\begin{cases}y=' + a + '\\\\[4pt] y=' + b + '\\end{cases}$'
t('11', 'wybor', 1, 'II', 'IV.1 IX.1', 'Na rysunku, w kartezjańskim układzie współrzędnych $(x,y)$, przedstawiono dwie proste równoległe, które są interpretacją geometryczną jednego z poniższych układów równań A–D.\n\n' + WYB + '\n\nUkładem równań, którego interpretację geometryczną przedstawiono na rysunku, jest', rysunek=fig11(),
  opcje={'A': UK('-\\frac32x+3', '-\\frac32x-1'), 'B': UK('\\frac32x+3', '-\\frac23x-1'), 'C': UK('\\frac32x+3', '\\frac32x-1'), 'D': UK('-\\frac32x-3', '\\frac32x+1')}, poprawna='A',
  bledy={'B': 'Te proste mają różne współczynniki kierunkowe, więc nie są równoległe (są prostopadłe).', 'C': 'Te proste są równoległe, ale to wykresy funkcji rosnących; na rysunku obie funkcje maleją.', 'D': 'Współczynniki kierunkowe $-\\tfrac32$ i $\\tfrac32$ są różne, więc proste się przecinają.'},
  hint=['Proste równoległe mają równe współczynniki kierunkowe.', 'Obie proste na rysunku opadają, gdy idziemy w prawo, więc współczynnik kierunkowy jest ujemny.'],
  rozwiazanie='Proste są równoległe, więc mają równe współczynniki kierunkowe: zostają układy A i C. Obie proste są wykresami funkcji malejących, więc współczynnik jest ujemny – układ A. Wyrazy wolne $3$ i $-1$ zgadzają się z punktami przecięcia z osią $Oy$: $(0,3)$ i $(0,-1)$.')

t('12', 'wybor', 1, 'III', 'V.5', 'Funkcja liniowa $f$ jest określona wzorem $f(x)=(-2k+3)x+k-1$, gdzie $k\\in\\mathbb R$.\n\n' + WYB + '\n\nFunkcja $f$ jest malejąca dla każdej liczby $k$ należącej do przedziału',
  opcje={'A': '$(-\\infty,1)$', 'B': '$\\left(-\\infty,-\\tfrac32\\right)$', 'C': '$(1,+\\infty)$', 'D': '$\\left(\\tfrac32,+\\infty\\right)$'}, poprawna='D',
  bledy={'A': 'Badany wyraz wolny $k-1$, a o monotoniczności decyduje współczynnik przy $x$.', 'B': 'Błąd znaku: z $-2k+3<0$ wynika $k>\\tfrac32$.', 'C': 'Badany wyraz wolny $k-1$, a o monotoniczności decyduje współczynnik przy $x$.'},
  hint=['Funkcja liniowa jest malejąca, gdy jej współczynnik kierunkowy jest ujemny.', '$-2k+3<0$; pamiętaj o zmianie zwrotu przy dzieleniu przez $-2$.'],
  rozwiazanie='$-2k+3<0\\Rightarrow-2k<-3\\Rightarrow k>\\tfrac32$, czyli $k\\in\\left(\\tfrac32,+\\infty\\right)$.')

t('13', 'wybor', 1, 'III', 'V.6', 'Funkcje liniowe $f$ oraz $g$, określone wzorami $f(x)=3x+6$ oraz $g(x)=ax+7$, mają to samo miejsce zerowe.\n\n' + WYB + '\n\nWspółczynnik $a$ we wzorze funkcji $g$ jest równy',
  opcje={'A': '$\\left(-\\tfrac72\\right)$', 'B': '$\\left(-\\tfrac27\\right)$', 'C': '$\\tfrac27$', 'D': '$\\tfrac72$'}, poprawna='D',
  bledy={'A': 'Błąd znaku: $-2a+7=0$ daje $a=\\tfrac72$.', 'B': 'Odwrócony ułamek i błąd znaku: $2a=7$.', 'C': 'Odwrócony ułamek: z $2a=7$ wynika $a=\\tfrac72$.'},
  hint=['Znajdź miejsce zerowe funkcji $f$.', '$f(-2)=0$, więc także $g(-2)=-2a+7=0$.'],
  rozwiazanie='$3x+6=0\\Rightarrow x=-2$. $g(-2)=-2a+7=0\\Rightarrow a=\\tfrac72$.')

W14 = 'W kartezjańskim układzie współrzędnych $(x,y)$ przedstawiono fragment paraboli, która jest wykresem funkcji kwadratowej $f$ (zobacz rysunek). Wierzchołek tej paraboli oraz punkty przecięcia paraboli z osiami układu współrzędnych mają obie współrzędne całkowite.'
t('14.1', 'krotka', 1, 'II', 'V.4', '**Uzupełnij zdanie.** Wpisz odpowiedni przedział w wykropkowanym miejscu tak, aby zdanie było prawdziwe.', wstep=W14, rysunek=fig14(),
  luki=[luka('Zbiorem wszystkich rozwiązań nierówności $f(x)\\ge0$ jest przedział', '[-2,4]', '[-2,4]', '<-2,4>')],
  bledy_luk={'1': {'(-2,4)': 'Nierówność jest nieostra, więc miejsca zerowe $-2$ i $4$ też ją spełniają.', '[0,9]': 'To wartości, a pytamy o argumenty $x$, dla których wykres leży nad osią $Ox$ lub na niej.'}},
  hint=['Szukamy argumentów, dla których wykres leży nad osią $Ox$ lub na niej.', 'Miejsca zerowe to $-2$ i $4$.'],
  rozwiazanie='Miejsca zerowe funkcji $f$ to $-2$ i $4$, a między nimi wykres leży nad osią $Ox$. Nierówność jest nieostra, więc $f(x)\\ge0$ dla $x\\in[-2,4]$.')

t('14.2', 'wybor', 1, 'II', 'V.9', WYB + '\n\nFunkcja kwadratowa $f$ jest określona wzorem', wstep=W14, rysunek=fig14(),
  opcje={'A': '$f(x)=-(x+1)^2-9$', 'B': '$f(x)=-(x-1)^2+9$', 'C': '$f(x)=-(x-1)^2-9$', 'D': '$f(x)=-(x+1)^2+9$'}, poprawna='B',
  bledy={'A': 'Wierzchołek tej paraboli to $(-1,-9)$, a na rysunku $(1,9)$.', 'C': 'Druga współrzędna wierzchołka to $9$, więc na końcu wzoru stoi $+9$.', 'D': 'Wierzchołek tej paraboli to $(-1,9)$; dla $p=1$ w nawiasie jest $x-1$.'},
  hint=['Odczytaj wierzchołek paraboli i skorzystaj z postaci kanonicznej $a(x-p)^2+q$.', 'Wierzchołek to $(1,9)$, a ramiona są skierowane w dół.'],
  rozwiazanie='Wierzchołek $(1,9)$, więc $f(x)=a(x-1)^2+9$. Z $f(4)=0$ mamy $9a+9=0$, $a=-1$, zatem $f(x)=-(x-1)^2+9$.')

t('14.3', 'wybor', 1, 'II', 'V.3 V.11', WYB + '\n\nDla funkcji $f$ prawdziwa jest równość', wstep=W14, rysunek=fig14(),
  opcje={'A': '$f(-4)=f(6)$', 'B': '$f(-4)=f(5)$', 'C': '$f(-4)=f(4)$', 'D': '$f(-4)=f(7)$'}, poprawna='A',
  bledy={'B': 'Punkty $-4$ i $5$ nie są równo odległe od osi symetrii $x=1$: $5$ i $4$.', 'C': 'Osią symetrii jest prosta $x=1$, a nie oś $Oy$.', 'D': 'Punkty $-4$ i $7$ nie są równo odległe od osi symetrii $x=1$: $5$ i $6$.'},
  hint=['Parabola jest symetryczna względem prostej $x=1$.', 'Liczba $-4$ jest odległa od $1$ o $5$. Która liczba po drugiej stronie też?'],
  rozwiazanie='Osią symetrii paraboli jest prosta $x=1$. Liczby $-4$ i $6$ są od $1$ równo odległe (o $5$), więc $f(-4)=f(6)$. Obie wartości są równe $-16$.')

t('14.4', 'uzupelnij', 2, 'II', 'V.12', 'Funkcje kwadratowe $g$ oraz $h$ są określone za pomocą funkcji $f$ następująco: $g(x)=f(x+3)$, $h(x)=f(-x)$. Na rysunkach A–F przedstawiono, w kartezjańskim układzie współrzędnych $(x,y)$, fragmenty wykresów różnych funkcji – w tym fragment wykresu funkcji $g$ oraz fragment wykresu funkcji $h$.\n\n**Każdej z funkcji $g$ oraz $h$ przyporządkuj fragment jej wykresu.** Wpisz właściwą odpowiedź, wybraną spośród oznaczonych literami A–F.',
  wstep='Wykresem funkcji kwadratowej $f$ jest parabola o wierzchołku $(1,9)$, która przecina oś $Ox$ w punktach $(-2,0)$ i $(4,0)$.', rysunek=fig144(),
  schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
  luki=[luka('Fragment wykresu funkcji $y=g(x)$ przedstawiono na rysunku', 'A', 'A', 'a'), luka('Fragment wykresu funkcji $y=h(x)$ przedstawiono na rysunku', 'E', 'E', 'e')],
  bledy_luk={'1': {'B': 'Wykres $y=f(x+3)$ powstaje przez przesunięcie o $3$ jednostki w lewo, a nie w prawo.', 'C': 'To przesunięcie w dół, czyli $f(x)-3$; dodanie $3$ do argumentu przesuwa wykres w lewo.'},
             '2': {'D': 'To wykres $y=-f(x)$, czyli odbicie względem osi $Ox$. Wykres $f(-x)$ odbijamy względem osi $Oy$.', 'F': 'To odbicie względem obu osi, czyli $-f(-x)$.'}},
  uwagi=['Przekształcenie $y=f(-x)$: zagadnienie spoza podstawy programowej z 2024 r.; od 2025 roku na egzaminie obowiązują tylko przesunięcia wykresu.'],
  hint=['Śledź wierzchołek: dla $g(x)=f(x+3)$ wykres przesuwa się o $3$ jednostki w lewo.', 'Dla $h(x)=f(-x)$ wykres odbija się względem osi $Oy$, więc wierzchołek $(1,9)$ przechodzi na $(-1,9)$.'],
  rozwiazanie='$g(x)=f(x+3)$: przesunięcie o $3$ w lewo, wierzchołek $(-2,9)$ – rysunek A. $h(x)=f(-x)$: odbicie względem osi $Oy$, wierzchołek $(-1,9)$ – rysunek E.')

t('15', 'pf', 1, 'III', 'VI.1', PF, wstep='Ciąg $(a_n)$ jest określony wzorem $a_n=(-1)^n\\cdot(n-5)$ dla każdej liczby naturalnej $n\\ge1$.',
  stwierdzenia=['Pierwszy wyraz ciągu $(a_n)$ jest dwa razy większy od trzeciego wyrazu tego ciągu.', 'Wszystkie wyrazy ciągu $(a_n)$ są dodatnie.'], poprawna='PF',
  bledy_pf={'1': '$a_1=(-1)\\cdot(-4)=4$, $a_3=(-1)\\cdot(-2)=2$, więc $a_1=2a_3$.', '2': 'Na przykład $a_2=1\\cdot(-3)=-3<0$, a $a_5=0$.'},
  hint=['Oblicz kilka początkowych wyrazów, podstawiając $n=1,2,3$.', '$(-1)^n$ jest równe $-1$ dla $n$ nieparzystych i $1$ dla parzystych.'],
  rozwiazanie='$a_1=(-1)(1-5)=4$, $a_3=(-1)(3-5)=2$, więc $a_1=2a_3$ (P). $a_2=1\\cdot(2-5)=-3<0$ (F).')

t('16', 'krotka', 1, 'III', 'VI.7 VI.3', 'Trzywyrazowy ciąg $(12,\\ 6,\\ 2m-1)$ jest geometryczny.\n\n**Dokończ zdanie. Wybierz odpowiedź A albo B oraz odpowiedź 1., 2. albo 3.**\n\nTen ciąg jest\n\n| | | |\n|---|---|---|\n| **A.** rosnący | oraz | **1.** $m=\\frac12$ |\n| **B.** malejący | | **2.** $m=2$ |\n| | | **3.** $m=3$ |',
  luki=[luka('Litera (A albo B):', 'B', 'B', 'b'), luka('Numer (1, 2 albo 3):', '2', '2', '2.')],
  schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: B2.'}],
  bledy_luk={'1': {'A': 'Drugi wyraz ($6$) jest mniejszy od pierwszego ($12$), więc ciąg maleje.'},
             '2': {'1': 'Dla $m=\\tfrac12$ trzeci wyraz jest równy $0$, a iloraz wynosi $\\tfrac12$.', '3': 'Dla $m=3$ trzeci wyraz jest równy $5$; w ciągu geometrycznym o ilorazie $\\tfrac12$ jest to $3$.'}},
  hint=['Iloraz ciągu to $\\tfrac{6}{12}=\\tfrac12$.', 'Trzeci wyraz jest równy $6\\cdot\\tfrac12=3$, więc $2m-1=3$.'],
  rozwiazanie='$q=\\tfrac{6}{12}=\\tfrac12$, więc trzeci wyraz to $3$: $2m-1=3$, $m=2$. Ciąg $12,6,3$ jest malejący – odpowiedź B2.')

t('17', 'otwarte', 2, 'IV', 'VI.5', 'Ciąg arytmetyczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Trzeci wyraz tego ciągu jest równy $(-1)$, a suma piętnastu początkowych kolejnych wyrazów tego ciągu jest równa $(-165)$.\n\n**Oblicz różnicę tego ciągu. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $r=-2$.'},
           {'pkt': 1, 'kryterium': 'Układ równań pozwalający obliczyć $r$, np. $a_1+2r=-1$ oraz $\\tfrac{2a_1+14r}{2}\\cdot15=-165$, albo $a_8=-11$ z własności ciągu.'}],
  uwagi=['Pomylenie ciągu arytmetycznego z geometrycznym daje $0$ pkt.'],
  hint=['Zapisz oba warunki za pomocą $a_1$ i $r$: $a_3=a_1+2r$, $S_{15}=\\tfrac{2a_1+14r}{2}\\cdot15$.', 'Z drugiego warunku $a_1+7r=-11$; odejmij od niego $a_1+2r=-1$.'],
  rozwiazanie='$a_1+2r=-1$ oraz $\\dfrac{2a_1+14r}{2}\\cdot15=-165$, czyli $a_1+7r=-11$. Odejmując równania stronami, otrzymujemy $5r=-10$, więc $r=-2$.')

t('18', 'uzupelnij', 2, 'II', 'VII.1 VII.2', 'W kartezjańskim układzie współrzędnych $(x,y)$ zaznaczono kąt o mierze $\\alpha$ taki, że $\\operatorname{tg}\\alpha=-3$ oraz $90^\\circ<\\alpha<180^\\circ$ (zobacz rysunek).\n\n**Uzupełnij zdanie. Wybierz dwie właściwe odpowiedzi spośród oznaczonych literami A–F.**\n\nPrawdziwe są zależności: … oraz … .\n\n| | |\n|---|---|\n| A. $\\sin\\alpha<0$ | B. $\\sin\\alpha\\cdot\\cos\\alpha<0$ |\n| C. $\\sin\\alpha\\cdot\\cos\\alpha>0$ | D. $\\cos\\alpha>0$ |\n| E. $\\sin\\alpha=-\\tfrac13\\cos\\alpha$ | F. $\\sin\\alpha=-3\\cos\\alpha$ |', rysunek=fig18(),
  luki=[luka('Pierwsza litera:', 'B', 'B', 'b', 'F', 'f'), luka('Druga litera:', 'F', 'F', 'f', 'B', 'b')],
  schemat=[{'pkt': 2, 'kryterium': 'Dwie odpowiedzi, obie poprawne: B i F.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
  uwagi=['Kolejność liter nie ma znaczenia; wpisz dwie różne litery.'],
  bledy_luk={str(i): {'A': 'Dla kąta rozwartego sinus jest dodatni.', 'C': 'Sinus jest dodatni, a cosinus ujemny, więc ich iloczyn jest ujemny.', 'D': 'Dla kąta rozwartego cosinus jest ujemny.', 'E': 'Z $\\tfrac{\\sin\\alpha}{\\cos\\alpha}=-3$ wynika $\\sin\\alpha=-3\\cos\\alpha$.'} for i in (1, 2)},
  hint=['Jakie znaki mają sinus i cosinus kąta rozwartego?', '$\\operatorname{tg}\\alpha=\\dfrac{\\sin\\alpha}{\\cos\\alpha}=-3$; pomnóż obie strony przez $\\cos\\alpha$.'],
  rozwiazanie='Dla $90^\\circ<\\alpha<180^\\circ$ mamy $\\sin\\alpha>0$ i $\\cos\\alpha<0$, więc $\\sin\\alpha\\cdot\\cos\\alpha<0$ (B). Z $\\dfrac{\\sin\\alpha}{\\cos\\alpha}=-3$ wynika $\\sin\\alpha=-3\\cos\\alpha$ (F).')

t('19', 'wybor', 1, 'IV', 'VII.2', WYB + '\n\nLiczba $\\sin^320^\\circ+\\cos^220^\\circ\\cdot\\sin20^\\circ$ jest równa',
  opcje={'A': '$\\cos20^\\circ$', 'B': '$\\sin20^\\circ$', 'C': '$\\operatorname{tg}20^\\circ$', 'D': '$\\sin20^\\circ\\cdot\\cos20^\\circ$'}, poprawna='B',
  bledy={'A': 'Wspólnym czynnikiem jest $\\sin20^\\circ$, a nie $\\cos20^\\circ$.', 'C': 'Nie dzielimy tu przez cosinus; w nawiasie zostaje $\\sin^220^\\circ+\\cos^220^\\circ=1$.', 'D': 'Po wyłączeniu $\\sin20^\\circ$ w nawiasie zostaje jedynka, a nie $\\cos20^\\circ$.'},
  hint=['Wyłącz wspólny czynnik $\\sin20^\\circ$ przed nawias.', 'W nawiasie: $\\sin^220^\\circ+\\cos^220^\\circ=1$.'],
  rozwiazanie='$\\sin20^\\circ\\left(\\sin^220^\\circ+\\cos^220^\\circ\\right)=\\sin20^\\circ\\cdot1=\\sin20^\\circ$.')

t('20', 'wybor', 1, 'III', 'VIII.7', 'Dany jest trójkąt $KLM$, w którym $|KM|=a$, $|LM|=b$ oraz $a\\ne b$. Dwusieczna kąta $KML$ przecina bok $KL$ w punkcie $N$ takim, że $|KN|=c$, $|NL|=d$ oraz $|MN|=e$ (zobacz rysunek).\n\n' + WYB + '\n\nW trójkącie $KLM$ prawdziwa jest równość', rysunek=fig20(),
  opcje={'A': '$a\\cdot b=c\\cdot d$', 'B': '$a\\cdot d=b\\cdot c$', 'C': '$a\\cdot c=b\\cdot d$', 'D': '$a\\cdot b=e\\cdot e$'}, poprawna='B',
  bledy={'A': 'Proporcja z twierdzenia o dwusiecznej to $\\tfrac ac=\\tfrac bd$; mnożymy „na krzyż”.', 'C': 'Pomylone odcinki: bok $a$ jest po tej samej stronie co odcinek $c$, więc $\\tfrac ac=\\tfrac bd$.', 'D': 'Twierdzenie o dwusiecznej nie mówi o długości $e$ odcinka $MN$.'},
  uwagi=[POZA[:-1] + ' (twierdzenie o dwusiecznej kąta).'],
  hint=['Dwusieczna dzieli przeciwległy bok w stosunku długości boków, które z nią sąsiadują.', '$\\dfrac ac=\\dfrac bd$.'],
  rozwiazanie='Z twierdzenia o dwusiecznej kąta: $\\dfrac{|KM|}{|KN|}=\\dfrac{|LM|}{|NL|}$, czyli $\\dfrac ac=\\dfrac bd$, a stąd $a\\cdot d=b\\cdot c$.')

t('21', 'wybor', 1, 'II', 'VIII.12', 'Dany jest równoległobok o bokach długości $3$ i $4$ oraz o kącie między nimi o mierze $120^\\circ$.\n\n' + WYB + '\n\nPole tego równoległoboku jest równe',
  opcje={'A': '$12$', 'B': '$12\\sqrt3$', 'C': '$6$', 'D': '$6\\sqrt3$'}, poprawna='D',
  bledy={'A': 'To pole prostokąta o bokach $3$ i $4$; tu trzeba pomnożyć przez $\\sin120^\\circ$.', 'B': '$\\sin120^\\circ=\\tfrac{\\sqrt3}{2}$, a nie $\\sqrt3$.', 'C': 'Użyty cosinus (albo sinus $30^\\circ$) zamiast $\\sin120^\\circ=\\tfrac{\\sqrt3}2$.'},
  hint=['Pole równoległoboku: $P=a\\cdot b\\cdot\\sin\\alpha$.', '$\\sin120^\\circ=\\sin60^\\circ=\\tfrac{\\sqrt3}{2}$.'],
  rozwiazanie='$P=3\\cdot4\\cdot\\sin120^\\circ=12\\cdot\\dfrac{\\sqrt3}{2}=6\\sqrt3$.')

t('22', 'wybor', 1, 'IV', 'VIII.5', 'W trójkącie $ABC$, wpisanym w okrąg o środku w punkcie $S$, kąt $ACB$ ma miarę $42^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta ostrego $BAS$ jest równa', rysunek=fig22(),
  opcje={'A': '$42^\\circ$', 'B': '$45^\\circ$', 'C': '$48^\\circ$', 'D': '$69^\\circ$'}, poprawna='C',
  bledy={'A': 'Kąt $BAS$ nie jest oparty na tym samym łuku co $ACB$; jest kątem przy podstawie trójkąta $ABS$.', 'B': 'Kąt środkowy $ASB$ ma $84^\\circ$, a nie $90^\\circ$.', 'D': 'Kąt środkowy jest dwa razy większy od wpisanego: $84^\\circ$, a nie $42^\\circ$.'},
  hint=['Kąt środkowy $ASB$ jest oparty na tym samym łuku co kąt wpisany $ACB$.', 'Trójkąt $ABS$ jest równoramienny, a jego kąt przy $S$ ma $84^\\circ$.'],
  rozwiazanie='$|\\sphericalangle ASB|=2\\cdot42^\\circ=84^\\circ$. Trójkąt $ABS$ jest równoramienny ($|SA|=|SB|$), więc $|\\sphericalangle BAS|=\\dfrac{180^\\circ-84^\\circ}{2}=48^\\circ$.')

t('23', 'wybor', 1, 'III', 'IX.2', 'W kartezjańskim układzie współrzędnych $(x,y)$ proste $k$ oraz $l$ są określone równaniami\n$$\\begin{aligned}k:&\\ y=(m+1)x+7\\\\ l:&\\ y=-2x+7\\end{aligned}$$\n\n' + WYB + '\n\nProste $k$ oraz $l$ są prostopadłe, gdy liczba $m$ jest równa',
  opcje={'A': '$\\left(-\\tfrac12\\right)$', 'B': '$\\tfrac12$', 'C': '$(-3)$', 'D': '$1$'}, poprawna='A',
  bledy={'B': 'To współczynnik kierunkowy prostej $k$, czyli $m+1$, a nie $m$.', 'C': 'To warunek równoległości: $m+1=-2$.', 'D': 'Iloczyn współczynników kierunkowych ma być równy $-1$; tu pominięto odwrotność.'},
  hint=['Iloczyn współczynników kierunkowych prostych prostopadłych jest równy $-1$.', '$(m+1)\\cdot(-2)=-1$.'],
  rozwiazanie='$(m+1)\\cdot(-2)=-1\\Rightarrow m+1=\\tfrac12\\Rightarrow m=-\\tfrac12$.')

t('24', 'otwarte', 2, 'IV', 'IX.3 SP-X.4', 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest równoległobok $ABCD$, w którym $A=(-2,6)$ oraz $B=(10,2)$. Przekątne $AC$ oraz $BD$ tego równoległoboku przecinają się w punkcie $P=(6,7)$.\n\n**Oblicz długość boku $BC$ tego równoległoboku. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $|BC|=\\sqrt{52}=2\\sqrt{13}$.'},
           {'pkt': 1, 'kryterium': 'Współrzędne punktu $C=(14,8)$ albo $D=(2,12)$, albo środka boku $AB$: $(4,4)$ wraz z zależnością $|BC|=2|PS|$.'}],
  hint=['Przekątne równoległoboku dzielą się na połowy, więc $P$ jest środkiem $AC$.', '$\\dfrac{-2+x_C}{2}=6$ i $\\dfrac{6+y_C}{2}=7$.'],
  rozwiazanie='$P$ jest środkiem przekątnej $AC$: $\\dfrac{-2+x_C}{2}=6$, $\\dfrac{6+y_C}{2}=7$, więc $C=(14,8)$. $|BC|=\\sqrt{(14-10)^2+(8-2)^2}=\\sqrt{16+36}=\\sqrt{52}=2\\sqrt{13}$.')

W25 = 'Wysokość graniastosłupa prawidłowego sześciokątnego jest równa $6$ (zobacz rysunek). Pole podstawy tego graniastosłupa jest równe $15\\sqrt3$.'
t('25.1', 'wybor', 1, 'II', 'X.5 VIII.3', WYB + '\n\nPole jednej ściany bocznej tego graniastosłupa jest równe', wstep=W25, rysunek=granias(wys=True),
  opcje={'A': '$36\\sqrt{10}$', 'B': '$60$', 'C': '$6\\sqrt{10}$', 'D': '$360$'}, poprawna='C',
  bledy={'A': 'To pole powierzchni bocznej, czyli sześciu ścian; pytamy o jedną.', 'B': 'Pomnożono $a^2=10$ przez wysokość; bok podstawy to $a=\\sqrt{10}$.', 'D': 'Pomnożono $a^2=10$ zamiast $a=\\sqrt{10}$ i policzono sześć ścian.'},
  hint=['Sześciokąt foremny składa się z sześciu trójkątów równobocznych: $6\\cdot\\tfrac{a^2\\sqrt3}{4}=15\\sqrt3$.', 'Stąd $a^2=10$; ściana boczna jest prostokątem o bokach $a$ i $6$.'],
  rozwiazanie='$6\\cdot\\dfrac{a^2\\sqrt3}{4}=15\\sqrt3\\Rightarrow a^2=10\\Rightarrow a=\\sqrt{10}$. Pole ściany bocznej: $6\\cdot\\sqrt{10}=6\\sqrt{10}$.')

t('25.2', 'wybor', 1, 'II', 'X.2', WYB + '\n\nKąt nachylenia najdłuższej przekątnej graniastosłupa prawidłowego sześciokątnego do płaszczyzny podstawy jest zaznaczony na rysunku', wstep=W25,
  opcje={'A': granias((1, lambda D, G: G[4], lambda D, G: D[5])), 'B': granias((0, lambda D, G: G[2], lambda D, G: D[2])), 'C': granias((1, lambda D, G: G[4], lambda D, G: D[0])), 'D': granias((0, lambda D, G: G[3], lambda D, G: D[3]))}, poprawna='D',
  bledy={'A': 'To najdłuższa przekątna, ale drugie ramię kąta nie jest jej rzutem na podstawę: łączy inne wierzchołki.', 'B': 'Kąt między odcinkiem i jego rzutem jest zaznaczony dobrze, ale to krótsza przekątna graniastosłupa.', 'C': 'Drugie ramię kąta to krawędź podstawy, a nie rzut przekątnej na podstawę.'},
  hint=['Kąt nachylenia odcinka do płaszczyzny to kąt między odcinkiem i jego rzutem prostokątnym na tę płaszczyznę.', 'Najdłuższa przekątna graniastosłupa leży nad najdłuższą przekątną sześciokąta, która przechodzi przez jego środek.'],
  rozwiazanie='Najdłuższa przekątna graniastosłupa łączy wierzchołki leżące nad końcami dłuższej przekątnej podstawy. Jej rzutem na podstawę jest ta właśnie przekątna, więc szukany kąt zaznaczono na rysunku D.')

t('26', 'krotka', 1, 'III', 'X.6 VIII.9', 'Ostrosłup $F_1$ jest podobny do ostrosłupa $F_2$. Objętość ostrosłupa $F_1$ jest równa $64$. Objętość ostrosłupa $F_2$ jest równa $512$.\n\n**Uzupełnij zdanie.** Wpisz odpowiednią liczbę w wykropkowanym miejscu tak, aby zdanie było prawdziwe.',
  luki=[luka('Stosunek pola powierzchni całkowitej ostrosłupa $F_2$ do pola powierzchni całkowitej ostrosłupa $F_1$ jest równy', '4', '4', '4:1', '4/1')],
  bledy_luk={'1': {'8': 'To stosunek objętości, czyli $k^3$. Stosunek pól to $k^2$.', '2': 'To skala podobieństwa $k$. Stosunek pól to $k^2$.', '1/4': 'To stosunek odwrotny: pole $F_1$ do pola $F_2$.'}},
  hint=['Stosunek objętości brył podobnych to sześcian skali: $k^3=\\tfrac{512}{64}$.', '$k=2$, a stosunek pól jest równy $k^2$.'],
  rozwiazanie='$k^3=\\dfrac{512}{64}=8\\Rightarrow k=2$. Stosunek pól powierzchni: $k^2=4$.')

t('27', 'wybor', 1, 'III', 'XI.2', 'Rozważamy wszystkie kody czterocyfrowe utworzone tylko z cyfr $1$, $3$, $6$, $8$, przy czym w każdym kodzie każda z tych cyfr występuje dokładnie jeden raz.\n\n' + WYB + '\n\nLiczba wszystkich takich kodów jest równa',
  opcje={'A': '$4$', 'B': '$10$', 'C': '$24$', 'D': '$16$'}, poprawna='C',
  bledy={'A': 'To liczba wyborów samej pierwszej cyfry.', 'B': 'Dodano $4+3+2+1$; w regule mnożenia liczby wyborów się mnoży.', 'D': 'To $4\\cdot4$; liczba możliwych cyfr maleje na kolejnych miejscach, a miejsca są cztery.'},
  hint=['Na pierwszym miejscu może stać jedna z $4$ cyfr, na drugim jedna z $3$ pozostałych.', '$4\\cdot3\\cdot2\\cdot1$.'],
  rozwiazanie='Z reguły mnożenia: $4\\cdot3\\cdot2\\cdot1=24$.')

t('28', 'wybor', 1, 'IV', 'XII.2', 'Średnia arytmetyczna trzech liczb: $a$, $b$, $c$, jest równa $9$.\n\n' + WYB + '\n\nŚrednia arytmetyczna sześciu liczb: $a$, $a$, $b$, $b$, $c$, $c$, jest równa',
  opcje={'A': '$9$', 'B': '$6$', 'C': '$4{,}5$', 'D': '$18$'}, poprawna='A',
  bledy={'B': 'Średnia nie zależy tylko od liczby składników: suma też wzrosła dwukrotnie.', 'C': 'Podzielono przez $6$ sumę trzech liczb; suma sześciu liczb jest dwa razy większa.', 'D': 'Suma wzrosła dwukrotnie, ale liczba składników też.'},
  hint=['Ze średniej trzech liczb wynika ich suma: $a+b+c=27$.', 'Suma sześciu liczb to $2(a+b+c)=54$.'],
  rozwiazanie='$a+b+c=27$, więc $\\dfrac{2a+2b+2c}{6}=\\dfrac{54}{6}=9$.')

OC = [2, 7, 4, 3, 6, 4]
t('29', 'wybor', 1, 'I', 'XII.2', 'Na diagramie przedstawiono wyniki sprawdzianu z matematyki w pewnej klasie maturalnej. Na osi poziomej podano oceny, które uzyskali uczniowie tej klasy, a na osi pionowej podano liczbę uczniów, którzy otrzymali daną ocenę.\n\n' + WYB + '\n\nMediana ocen uzyskanych z tego sprawdzianu przez uczniów tej klasy jest równa', rysunek=bar_chart(OC, list('123456'), 8, 'ocena', 'liczba|uczniów'),
  opcje={'A': '$4{,}5$', 'B': '$4$', 'C': '$3{,}5$', 'D': '$3$'}, poprawna='C',
  bledy={'A': 'Uczniów jest $26$; w uporządkowanym szeregu $13$. ocena to $3$, a $14$. to $4$.', 'B': 'To tylko $14$. ocena; przy parzystej liczbie danych bierzemy średnią dwóch środkowych.', 'D': 'To tylko $13$. ocena; przy parzystej liczbie danych bierzemy średnią dwóch środkowych.'},
  hint=['Policz wszystkich uczniów: $2+7+4+3+6+4$.', 'Przy $26$ ocenach mediana to średnia $13$. i $14$. oceny; licz narastająco: $2,9,13,16,\\dots$'],
  rozwiazanie='Uczniów jest $26$. Narastająco: $2$, $9$, $13$, $16$, $22$, $26$, więc $13$. ocena to $3$, a $14$. to $4$. Mediana: $\\dfrac{3+4}{2}=3{,}5$.')

t('30', 'otwarte', 2, 'III', 'XII.1', 'Dany jest pięcioelementowy zbiór $K=\\{5,6,7,8,9\\}$. Wylosowanie każdej liczby z tego zbioru jest jednakowo prawdopodobne. Ze zbioru $K$ losujemy ze zwracaniem kolejno dwa razy po jednej liczbie i zapisujemy je w kolejności losowania.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że suma wylosowanych liczb jest liczbą parzystą. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P(A)=\\tfrac{13}{25}$.'},
           {'pkt': 1, 'kryterium': 'Liczba wszystkich zdarzeń elementarnych $|\\Omega|=5\\cdot5=25$ (albo ich wypisanie, tabela, pełne drzewo) albo liczba zdarzeń sprzyjających $|A|=13$.'}],
  uwagi=['Rozważanie losowania bez zwracania daje $0$ pkt.'],
  hint=['Losowanie jest ze zwracaniem, więc $|\\Omega|=5\\cdot5$.', 'Suma jest parzysta, gdy obie liczby są parzyste ($2\\cdot2$ par) albo obie nieparzyste ($3\\cdot3$ par).'],
  rozwiazanie='$|\\Omega|=5\\cdot5=25$. Suma jest parzysta, gdy obie liczby są nieparzyste ($5,7,9$: $3\\cdot3=9$ par) albo obie parzyste ($6,8$: $2\\cdot2=4$ pary), więc $|A|=13$ i $P(A)=\\dfrac{13}{25}$.')

t('31', 'otwarte', 4, 'III', 'XIII', 'W schronisku dla zwierząt, na płaskiej powierzchni, należy zbudować ogrodzenie z siatki wydzielające trzy identyczne wybiegi o wspólnych ścianach wewnętrznych. Podstawą każdego z tych trzech wybiegów jest prostokąt (jak pokazano na rysunku – widok z góry, linią przerywaną zaznaczono siatkę). Do wykonania tego ogrodzenia należy zużyć $36$ metrów bieżących siatki.\n\n**Oblicz wymiary $x$ oraz $y$ jednego wybiegu, przy których suma pól podstaw tych trzech wybiegów będzie największa. W obliczeniach pomiń szerokość wejścia na każdy z wybiegów. Zapisz obliczenia.**', rysunek=fig31(),
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wyniki: $x=4{,}5$ m oraz $y=3$ m.'},
           {'pkt': 3, 'kryterium': 'Wzór funkcji pola jednej zmiennej i obliczenie argumentu, dla którego pole jest największe.'},
           {'pkt': 2, 'kryterium': 'Wzór funkcji pola jednej zmiennej, np. $P(y)=3y(9-1{,}5y)$.'},
           {'pkt': 1, 'kryterium': 'Zależność między wymiarami: $4x+6y=36$.'}],
  hint=['Policz na rysunku odcinki siatki: ile jest odcinków długości $x$, a ile długości $y$?', '$4x+6y=36$, więc $x=9-1{,}5y$, a suma pól to $3xy$.'],
  rozwiazanie='$4x+6y=36\\Rightarrow x=9-\\tfrac32y$, gdzie $y\\in(0,6)$. Suma pól: $P(y)=3xy=3y\\left(9-\\tfrac32y\\right)=-\\tfrac92y^2+27y$. Parabola ma ramiona w dół, a jej wierzchołek leży w $y=\\dfrac{-27}{2\\cdot\\left(-\\frac92\\right)}=3\\in(0,6)$. Wtedy $x=9-4{,}5=4{,}5$. Wymiary: $x=4{,}5$ m, $y=3$ m.')


# ---------- sprawdzenie wyników (klucz CKE, wersja A) ----------
K = {z['nr']: z for z in A.T}
KLUCZ = dict(zip('1 2 4 5 6 7 8 10 11 12 13 14.2 14.3 15 19 20 21 22 23 25.1 25.2 27 28 29'.split(), 'B B C B D B PF A A D D B A PF B B D C A C D C A C'.split()))
for nr, p in KLUCZ.items(): assert K[nr]['poprawna'] == p, nr
assert sum(z['pkt'] for z in A.T) == 46 and len(A.T) == 35
R = [Fr(i, 6) for i in range(-60, 61)]
assert all((abs(x - 1) >= 3) == (x <= -2 or x >= 4) for x in R)
assert Fr(1, 16) ** 8 * 8 ** 16 == 2 ** 16
assert all((n * n + (n + 1) ** 2 + (n + 2) ** 2) % 3 == 2 and n * n + (n + 1) ** 2 + (n + 2) ** 2 == 3 * (n * n + 2 * n + 1) + 2 for n in range(1, 200))
assert abs(math.log(9, math.sqrt(3)) - 4) < 1e-12
assert all((2 * a + b) ** 2 - (2 * a - b) ** 2 == 8 * a * b for a in range(-5, 6) for b in range(-5, 6))
assert all((1 - Fr(3, 2) * x < Fr(2, 3) - x) == (x > Fr(2, 3)) for x in R)
assert (-1 + 2) * (-1 - 3) == -4
W = lambda x: 3 * x ** 3 + 6 * x ** 2 + 9 * x
assert all(W(x) == 3 * x * (x * x + 2 * x + 3) for x in range(-5, 6)) and W(-1) == -6
assert all(abs(x ** 3 - 2 * x ** 2 - 3 * x + 6) < 1e-12 for x in (2, math.sqrt(3), -math.sqrt(3)))
x10 = Fr(1960) / (1 + Fr('0.57') / Fr('0.9')); assert x10 == 1200 and Fr('0.9') * (1960 - x10) == Fr('0.6') * Fr('0.95') * x10
assert all((-2 * k + 3 < 0) == (k > Fr(3, 2)) for k in R)
assert Fr(7, 2) * -2 + 7 == 0 == 3 * -2 + 6
assert F(-2) == F(4) == 0 and F(1) == 9 and F(0) == 8 and F(-4) == F(6) == -16 and len({F(-4), F(5), F(4), F(7)}) == 4
assert all((F(x) >= 0) == (-2 <= x <= 4) for x in R)
FN = {n: fn for n, *_, fn in W144}
assert [n for n in FN if all(FN[n](x) == F(x + 3) for x in range(-9, 9))] == ['A'] and [n for n in FN if all(FN[n](x) == F(-x) for x in range(-9, 9))] == ['E']
a15 = lambda n: (-1) ** n * (n - 5); assert a15(1) == 2 * a15(3) and a15(2) == -3 and a15(5) == 0
assert 12 * (2 * 2 - 1) == 6 * 6
assert (a1 := -1 - 2 * -2) == 3 and sum(a1 - 2 * i for i in range(15)) == -165 and a1 + 7 * -2 == -11
al = math.pi + math.atan(-3); assert math.pi / 2 < al < math.pi and math.sin(al) * math.cos(al) < 0 and abs(math.sin(al) + 3 * math.cos(al)) < 1e-12
s20, c20 = math.sin(math.radians(20)), math.cos(math.radians(20)); assert abs(s20 ** 3 + c20 ** 2 * s20 - s20) < 1e-15
Kp, Lp, Mp = (0, 0), (7, 0), (2, 3); u = [math.dist(Kp, Mp), math.dist(Lp, Mp)]   # dwusieczna: kierunek to suma wersorów
d20 = tuple((Kp[i] - Mp[i]) / u[0] + (Lp[i] - Mp[i]) / u[1] for i in (0, 1)); N = inter(Mp, d20, Kp, (1, 0)); assert abs(u[0] * (7 - N[0]) - u[1] * N[0]) < 1e-9
assert abs(12 * math.sin(math.radians(120)) - 6 * math.sqrt(3)) < 1e-12 and (180 - 2 * 42) / 2 == 48
assert (Fr(-1, 2) + 1) * -2 == -1
C = (2 * 6 + 2, 2 * 7 - 6); assert C == (14, 8) and (C[0] - 10) ** 2 + (C[1] - 2) ** 2 == 52
assert abs(6 * 10 * math.sqrt(3) / 4 - 15 * math.sqrt(3)) < 1e-12
assert round((512 / 64) ** (1 / 3)) ** 2 == 4 and len(list(permutations('1368'))) == 24
dane = [o + 1 for o, n in enumerate(OC) for _ in range(n)]; assert len(dane) == 26 and median(dane) == 3.5
assert sum((x + y) % 2 == 0 for x, y in product(range(5, 10), repeat=2)) == 13
P31 = lambda y: 3 * y * (9 - Fr(3, 2) * y); assert max((P31(Fr(i, 100)), Fr(i, 100)) for i in range(1, 600))[1] == 3 and 4 * Fr(9, 2) + 6 * 3 == 36 and P31(3) == Fr(81, 2)

A.zapisz()
