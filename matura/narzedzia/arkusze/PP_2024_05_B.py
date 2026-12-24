#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza PP maj 2024 → dopisywane do matura/data/arkusze/PP-2024-05.json
(sufiks -B, pole blizniak_od). Ta sama struktura i wymagania co oryginał, inne liczby lub kontekst.
Bez bliźniaka zostaje zadanie 20 (twierdzenie o dwusiecznej, spoza podstawy z 2024 r.), a w 14.4 są tylko przesunięcia wykresu.
Każdy wynik sprawdzony rachunkiem (asercje na końcu pliku). Uruchamiać po PP_2024_05.py."""
import math
from fractions import Fraction as Fr
from itertools import permutations, product
from statistics import mean, median
from wspolne import Blizniaki, luka, WYB, PF
from rysunki import Svg, Graph, GRID, SHADE, INK, arrow_defs, bar_chart

A = Blizniaki('PP-2024-05', 'matura PP, maj 2024')
tw = A.tw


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
    s.text((a, y + 18), '−5', italic=False); s.text((b, y + 18), '1', italic=False); s.text((262, y + 18), 'x')
    return s.svg()


def fig11():
    g = Graph(-5, 5, -4, 6, u=24, labels=False)
    g.el = [e for e in g.el if GRID not in e]   # w arkuszu bez kratki, tylko jednostki na osiach
    for i in range(-5, 5): g.line((g.P(i, 0)[0], g.P(i, 0)[1] - 3), (g.P(i, 0)[0], g.P(i, 0)[1] + 3), w=1)
    for j in range(-4, 6): g.line((g.P(0, j)[0] - 3, g.P(0, j)[1]), (g.P(0, j)[0] + 3, g.P(0, j)[1]), w=1)
    g.seg((-5, -.5), (4.8, 4.4)); g.seg((-2, -4), (5, -.5))
    g.text((g.P(1, 0)[0], g.P(1, 0)[1] + 16), '1', italic=False); g.text((g.P(0, 1)[0] + 9, g.P(0, 1)[1] + 4), '1', italic=False); g.text((g.P(0, 0)[0] - 8, g.P(0, 0)[1] + 16), '0', italic=False)
    return g.svg()


F = lambda x: (x + 1) ** 2 - 4


def par(g, fn, w=2):
    xs = [g.x0 + i * (g.x1 - g.x0) / 400 for i in range(401)]
    xs = [x for x in xs if g.y0 <= fn(x) <= g.y1]
    return g.fn(fn, xs[0], xs[-1], w=w)


def podpisy(g, prawo=(), gora=()):
    """Liczby przy co drugiej kratce – przy małej skali nie nachodzą na siebie; prawo i gora – liczby po drugiej stronie osi, gdy przeszkadza wykres."""
    m = lambda n: ('−' if n < 0 else '') + str(abs(n))
    for i in range(g.x0, g.x1 + 1):
        if i and i % 2 == 0: g.text((g.P(i, 0)[0], g.P(0, 0)[1] + (-5 if i in gora else 13)), m(i), italic=False)
    for j in range(g.y0, g.y1 + 1):
        if j and j % 2 == 0: g.text((g.P(0, 0)[0] + (5 if j in prawo else -5), g.P(0, j)[1] + 4), m(j), italic=False, anchor='start' if j in prawo else 'end')
    g.text((g.P(0, 0)[0] + (5 if 0 in prawo else -5), g.P(0, 0)[1] + 13), '0', italic=False, anchor='start' if 0 in prawo else 'end')


def fig14():
    g = Graph(-7, 5, -6, 10, u=20, size=12, labels=False); podpisy(g, prawo=(-4,))
    par(g, F); g.text(g.P(3.6, 3.4), 'y = f(x)', size=14)
    return g.svg()


W144 = [('A', -8, 2, -6, 10, lambda x: F(x + 2)), ('B', -6, 4, -8, 8, lambda x: F(x) - 2), ('C', -4, 6, -6, 10, lambda x: F(x - 2)),
        ('D', -6, 4, -10, 6, lambda x: -F(x)), ('E', -6, 4, -6, 10, lambda x: F(x) + 2), ('F', -4, 6, -10, 6, lambda x: -F(x - 2))]


PODP = {'B': ((-6,),), 'C': ((0, -2),), 'D': ((4,),), 'E': ((-2,), (-2,)), 'F': ((2,),)}   # liczby po drugiej stronie osi


def fig144():
    u, pw, ph = 14, 192, 276; s = Svg(2 * pw, 3 * ph)
    for i, (n, x0, x1, y0, y1, fn) in enumerate(W144):
        g = Graph(x0, x1, y0, y1, u=u, pad=22, size=11, labels=False); podpisy(g, *PODP.get(n, ())); par(g, fn, 1.8)
        X, Y = (i % 2) * pw + 6, (i // 2) * ph + 4
        s.add(f'<svg x="{X}" y="{Y}" width="{g.w}" height="{g.h}" viewBox="0 0 {g.w} {g.h}" font-size="11">' + ''.join(g.el) + '</svg>')
        s.text((X + 8, Y + 15), n + '.', italic=False, bold=True, size=15)
    return s.svg()


def fig18():
    g = Graph(-4, 3, -1, 3, u=32); O = g.P(0, 0)
    g.angle(O, g.P(-2, 1), g.P(2, 0), r=22, label='α', lr=13)
    g.seg((0, 0), (-4, 2)); g.seg((0, 0), (3, 0))
    return g.svg()


def fig22():
    s = Svg(280, 260); c, r = (130, 130), 100
    P = lambda d, q=r: (c[0] + q * math.cos(math.radians(d)), c[1] - q * math.sin(math.radians(d)))
    A_, B, C = P(235), P(305), P(146)
    s.circle(c, r); s.angle(A_, B, c, r=46); s.angle(C, A_, B, r=58, fill='none', label='35°', lr=43)
    s.poly([A_, B, C]); s.line(A_, P(55, 130)); s.dot(c, r=2.4)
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
    if wys: s.text((D[2][0] + 13, (D[2][1] + G[2][1]) / 2 + 5), '4', italic=False)
    return s.svg()


def fig31():
    s = Svg(300, 150); x0, y0, w, h = 40, 34, 110, 90
    s.poly([(x0, y0), (x0 + 2 * w, y0), (x0 + 2 * w, y0 + h), (x0, y0 + h)], dash=True); s.line((x0 + w, y0), (x0 + w, y0 + h), dash=True)
    for i in range(2): s.text((x0 + (i + .5) * w, y0 - 9), 'y'); s.text((x0 + (i + .5) * w, y0 + h / 2 + 5), f'padok {i + 1}.', italic=False, size=13)
    s.text((x0 - 14, y0 + h / 2 + 5), 'x')
    return s.svg()


# ---------- zadania ----------
tw('1', 1, 'Dana jest nierówność $$|x+2|\\le3$$ Na którym rysunku poprawnie zaznaczono na osi liczbowej zbiór wszystkich liczb rzeczywistych spełniających powyższą nierówność? Wybierz właściwą odpowiedź spośród podanych.',
   szerokie=1, opcje={'A': os_liczb(True, True), 'B': os_liczb(False, False), 'C': os_liczb(False, True), 'D': os_liczb(True, False)}, poprawna='C',
   bledy={'A': 'To rozwiązanie nierówności $|x+2|\\ge3$: liczby odległe od $-2$ co najmniej o $3$.', 'B': 'Nierówność jest nieostra, więc liczby $-5$ i $1$ też ją spełniają.', 'D': 'To rozwiązanie nierówności $|x+2|>3$.'},
   hint=['$|x+2|$ to odległość liczby $x$ od liczby $-2$ na osi.', 'Szukamy liczb odległych od $-2$ najwyżej o $3$: od $-2-3$ do $-2+3$.'],
   rozwiazanie='$|x+2|\\le3$, gdy $-3\\le x+2\\le3$, czyli $x\\in[-5,1]$. Końce należą do zbioru, bo nierówność jest nieostra.')

tw('2', 1, WYB + '\n\nLiczba $\\left(\\dfrac1{27}\\right)^4\\cdot9^{10}$ jest równa',
   opcje={'A': '$3^8$', 'B': '$3^6$', 'C': '$3^{32}$', 'D': '$3^{-2}$'}, poprawna='A',
   bledy={'B': 'Wykładniki $4$ i $10$ odjęto, choć podstawy potęg są różne. Najpierw zapisz obie liczby jako potęgi trójki.', 'C': 'Pominięty minus: $\\left(\\tfrac1{27}\\right)^4=3^{-12}$.', 'D': 'To byłby wynik przy $9^{10}=3^{10}$; tymczasem $(3^2)^{10}=3^{20}$.'},
   hint=['Zapisz obie liczby jako potęgi trójki: $\\tfrac1{27}=3^{-3}$, $9=3^2$.', '$3^{-3\\cdot4}\\cdot3^{2\\cdot10}$.'],
   rozwiazanie='$\\left(3^{-3}\\right)^4\\cdot\\left(3^2\\right)^{10}=3^{-12}\\cdot3^{20}=3^8$.')

tw('3', 2, '**Wykaż, że dla każdej liczby naturalnej $n\\ge1$ liczba $n^2+(n+1)^2+(n+2)^2+(n+3)^2$ przy dzieleniu przez $4$ daje resztę $2$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie: postać $4(n^2+3n+3)+2$ z uzasadnieniem, że $n^2+3n+3$ jest liczbą całkowitą, albo postać $4n^2+12n+14$ z uzasadnieniem, że $4n^2$ i $12n$ dzielą się przez $4$, a $14$ daje resztę $2$.'},
            {'pkt': 1, 'kryterium': 'Poprawne rozwinięcie kwadratów i redukcja do postaci $4n^2+12n+14$.'}],
   uwagi=['Sprawdzenie tezy tylko dla wybranych $n$ daje $0$ pkt.'],
   hint=['Rozwiń kwadraty i zredukuj wyrazy podobne.', 'Otrzymasz $4n^2+12n+14$; zapisz $14=12+2$ i wyłącz $4$ przed nawias.'],
   rozwiazanie='$n^2+(n^2+2n+1)+(n^2+4n+4)+(n^2+6n+9)=4n^2+12n+14=4(n^2+3n+3)+2$. Liczba $n^2+3n+3$ jest całkowita, więc reszta z dzielenia przez $4$ jest równa $2$.')

tw('4', 1, WYB + '\n\nLiczba $\\log_{\\sqrt2}8$ jest równa',
   opcje={'A': '$3$', 'B': '$4$', 'C': '$8$', 'D': '$6$'}, poprawna='D',
   bledy={'A': 'To $\\log_28$. Tutaj podstawą jest $\\sqrt2$.', 'B': '$(\\sqrt2)^4=4$, a potrzebujemy $8$.', 'C': 'To liczba logarytmowana; logarytm jest wykładnikiem potęgi.'},
   hint=['Do jakiej potęgi trzeba podnieść $\\sqrt2$, aby otrzymać $8$?', '$(\\sqrt2)^2=2$, a $2^3=8$.'],
   rozwiazanie='$(\\sqrt2)^6=\\left((\\sqrt2)^2\\right)^3=2^3=8$, więc $\\log_{\\sqrt2}8=6$.')

tw('5', 1, WYB + '\n\nDla każdej liczby rzeczywistej $a$ i dla każdej liczby rzeczywistej $b$ wartość wyrażenia $(a+3b)^2-(a-3b)^2$ jest równa wartości wyrażenia',
   opcje={'A': '$6ab$', 'B': '$-12ab$', 'C': '$18b^2$', 'D': '$12ab$'}, poprawna='D',
   bledy={'A': 'Podwojony iloczyn występuje w obu kwadratach: $6ab-(-6ab)=12ab$.', 'B': 'Błąd znaku: $6ab-(-6ab)=12ab$.', 'C': 'Wyrazy $9b^2$ się redukują: $9b^2-9b^2=0$.'},
   hint=['Rozwiń oba kwadraty albo użyj wzoru $x^2-y^2=(x-y)(x+y)$.', '$(a^2+6ab+9b^2)-(a^2-6ab+9b^2)$.'],
   rozwiazanie='$(a^2+6ab+9b^2)-(a^2-6ab+9b^2)=12ab$.')

tw('6', 1, WYB + '\n\nZbiorem wszystkich rozwiązań nierówności $$2-\\frac43x>\\frac12-x$$ jest przedział',
   opcje={'A': '$\\left(-\\infty,-\\tfrac92\\right)$', 'B': '$\\left(-\\infty,\\tfrac92\\right)$', 'C': '$\\left(-\\tfrac92,+\\infty\\right)$', 'D': '$\\left(\\tfrac92,+\\infty\\right)$'}, poprawna='B',
   bledy={'A': 'Iloraz dwóch liczb ujemnych $-9$ i $-2$ jest dodatni.', 'C': 'Błąd znaku i zwrotu: z $-2x>-9$ wynika $x<\\tfrac92$.', 'D': 'Przy dzieleniu przez liczbę ujemną zwrot nierówności się zmienia.'},
   hint=['Pomnóż obie strony przez $6$, aby pozbyć się ułamków.', '$12-8x>3-6x$, czyli $-2x>-9$.'],
   rozwiazanie='$12-8x>3-6x$, $-2x>-9$, $x<\\tfrac92$. Zbiór rozwiązań: $\\left(-\\infty,\\tfrac92\\right)$.')

tw('7', 1, WYB + '\n\nRównanie $\\dfrac{x-4}{(x+1)(x-5)}=0$ w zbiorze liczb rzeczywistych',
   opcje={'A': 'nie ma rozwiązania.', 'B': 'ma dokładnie dwa rozwiązania: $(-1)$ oraz $5$.', 'C': 'ma dokładnie jedno rozwiązanie: $4$.', 'D': 'ma dokładnie trzy rozwiązania: $(-1)$, $4$ oraz $5$.'}, poprawna='C',
   bledy={'A': 'Licznik zeruje się dla $x=4$, a mianownik jest wtedy różny od zera.', 'B': 'To miejsca zerowe mianownika; dla nich wyrażenie nie ma sensu.', 'D': 'Liczby $-1$ i $5$ nie należą do dziedziny równania.'},
   hint=['Ułamek jest równy zero, gdy jego licznik jest zerem, a mianownik nie.', '$x-4=0$ daje $x=4$; sprawdź mianownik dla tej liczby.'],
   rozwiazanie='Dziedzina: $x\\ne-1$ i $x\\ne5$. Licznik: $x-4=0$, więc $x=4$. Mianownik dla $x=4$ jest równy $5\\cdot(-1)=-5\\ne0$, więc $4$ jest jedynym rozwiązaniem.')

tw('8', 1, PF, wstep='Dany jest wielomian $W(x)=2x^3-8x^2+6x$.',
   stwierdzenia=['Wielomian $W$ jest iloczynem wielomianów $F(x)=2x$ i $G(x)=x^2-4x+6$.', 'Liczba $3$ jest rozwiązaniem równania $W(x)=0$.'], poprawna='FP',
   bledy_pf={'1': '$2x(x^2-4x+6)=2x^3-8x^2+12x$, a w $W(x)$ jest $6x$.', '2': '$W(3)=54-72+18=0$.'},
   hint=['Pomnóż $2x$ przez każdy składnik wielomianu $G$.', 'Oblicz $W(3)=2\\cdot27-8\\cdot9+6\\cdot3$.'],
   rozwiazanie='$2x(x^2-4x+6)=2x^3-8x^2+12x\\ne W(x)$ (F). $W(3)=54-72+18=0$ (P).')

tw('9', 3, '**Rozwiąż równanie** $$x^3+4x^2-5x-20=0$$ **Zapisz obliczenia.**',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-4$, $-\\sqrt5$, $\\sqrt5$.'},
            {'pkt': 2, 'kryterium': 'Postać $(x+4)(x^2-5)=0$ i rozwiązanie jednego z równań: $x=-4$ albo $x=\\pm\\sqrt5$.'},
            {'pkt': 1, 'kryterium': 'Zapis lewej strony jako iloczynu, np. $(x+4)(x^2-5)$, albo jedno rozwiązanie ze sprawdzeniem, że spełnia równanie.'}],
   uwagi=['Podzielenie obu stron przez $x+4$ bez założenia $x\\ne-4$ gubi rozwiązanie i kosztuje punkty.'],
   hint=['Pogrupuj wyrazy: dwa pierwsze i dwa ostatnie.', '$x^2(x+4)-5(x+4)=(x+4)(x^2-5)$.'],
   rozwiazanie='$x^2(x+4)-5(x+4)=0$, $(x+4)(x^2-5)=0$. Stąd $x+4=0$ lub $x^2=5$, czyli $x=-4$, $x=\\sqrt5$ lub $x=-\\sqrt5$.')

ZES = lambda r2: '$\\begin{cases}x+y=2100\\\\' + r2 + '\\end{cases}$'
tw('10', 1, 'We wrześniu do dwóch sklepów dostarczono łącznie $2100$ zeszytów. Po tygodniu okazało się, że w pierwszym sklepie sprzedano $20\\%$ dostarczonych zeszytów, a w drugim $10\\%$. Nowych zeszytów nie dowożono. Liczba zeszytów, które pozostały w drugim sklepie, stanowiła $75\\%$ liczby zeszytów, które pozostały w pierwszym sklepie.\n\nNiech $x$ oraz $y$ oznaczają liczby zeszytów dostarczonych – odpowiednio – do pierwszego i drugiego sklepu.\n\n' + WYB + '\n\nUkładem równań, którego poprawne rozwiązanie prowadzi do obliczenia liczb $x$ oraz $y$, jest',
   szerokie=1, opcje={'A': ZES('0{,}8x=0{,}75\\cdot0{,}9y'), 'B': ZES('0{,}2x\\cdot0{,}75=0{,}1y'), 'C': ZES('0{,}25\\cdot0{,}8x=0{,}9y'), 'D': ZES('0{,}75\\cdot0{,}8x=0{,}9y')}, poprawna='D',
   bledy={'A': 'Odwrócona zależność: to w drugim sklepie zostało $75\\%$ tego, co w pierwszym.', 'B': 'Zapisane zeszyty sprzedane ($20\\%$ i $10\\%$), a warunek dotyczy tych, które pozostały.', 'C': 'W drugim sklepie zostało $75\\%$ tego, co w pierwszym, czyli o $25\\%$ mniej.'},
   hint=['W pierwszym sklepie zostało $0{,}8x$ zeszytów, a w drugim $0{,}9y$.', 'Liczba zeszytów w drugim sklepie to $75\\%$ liczby zeszytów w pierwszym.'],
   rozwiazanie='Pozostało $0{,}8x$ zeszytów w pierwszym i $0{,}9y$ w drugim sklepie. Warunek: $0{,}9y=0{,}75\\cdot0{,}8x$; razem dostarczono $x+y=2100$. Rozwiązanie: $x=1260$, $y=840$.')

UK = lambda a, b: '$\\begin{cases}y=' + a + '\\\\[4pt] y=' + b + '\\end{cases}$'
tw('11', 1, 'Na rysunku, w kartezjańskim układzie współrzędnych $(x,y)$, przedstawiono dwie proste równoległe, które są interpretacją geometryczną jednego z poniższych układów równań A–D.\n\n' + WYB + '\n\nUkładem równań, którego interpretację geometryczną przedstawiono na rysunku, jest', rysunek=fig11(),
   opcje={'A': UK('-\\frac12x+2', '-\\frac12x-3'), 'B': UK('\\frac12x+2', '-2x-3'), 'C': UK('\\frac12x+2', '\\frac12x-3'), 'D': UK('\\frac12x-2', '\\frac12x+3')}, poprawna='C',
   bledy={'A': 'Te proste są równoległe, ale to wykresy funkcji malejących; na rysunku obie funkcje rosną.', 'B': 'Te proste mają różne współczynniki kierunkowe, więc nie są równoległe (są prostopadłe).', 'D': 'Wyrazy wolne to miejsca przecięcia z osią $Oy$: na rysunku $2$ i $-3$, a nie $-2$ i $3$.'},
   hint=['Proste równoległe mają równe współczynniki kierunkowe.', 'Odczytaj z rysunku, w jakich punktach proste przecinają oś $Oy$.'],
   rozwiazanie='Obie proste są wykresami funkcji rosnących i są równoległe, więc mają ten sam dodatni współczynnik kierunkowy: zostają układy C i D. Proste przecinają oś $Oy$ w punktach $(0,2)$ i $(0,-3)$, więc jest to układ C.')

tw('12', 1, 'Funkcja liniowa $f$ jest określona wzorem $f(x)=(3k-4)x+k+2$, gdzie $k\\in\\mathbb R$.\n\n' + WYB + '\n\nFunkcja $f$ jest rosnąca dla każdej liczby $k$ należącej do przedziału',
   opcje={'A': '$(-2,+\\infty)$', 'B': '$(-\\infty,-2)$', 'C': '$\\left(\\tfrac43,+\\infty\\right)$', 'D': '$\\left(-\\infty,\\tfrac43\\right)$'}, poprawna='C',
   bledy={'A': 'Badany wyraz wolny $k+2$, a o monotoniczności decyduje współczynnik przy $x$.', 'B': 'Badany wyraz wolny $k+2$, a o monotoniczności decyduje współczynnik przy $x$.', 'D': 'Dla tych liczb $3k-4<0$, więc funkcja jest malejąca.'},
   hint=['Funkcja liniowa jest rosnąca, gdy jej współczynnik kierunkowy jest dodatni.', '$3k-4>0$.'],
   rozwiazanie='$3k-4>0\\Rightarrow3k>4\\Rightarrow k>\\tfrac43$, czyli $k\\in\\left(\\tfrac43,+\\infty\\right)$.')

tw('13', 1, 'Funkcje liniowe $f$ oraz $g$, określone wzorami $f(x)=2x-8$ oraz $g(x)=ax+6$, mają to samo miejsce zerowe.\n\n' + WYB + '\n\nWspółczynnik $a$ we wzorze funkcji $g$ jest równy',
   opcje={'A': '$\\left(-\\tfrac32\\right)$', 'B': '$\\left(-\\tfrac23\\right)$', 'C': '$\\tfrac23$', 'D': '$\\tfrac32$'}, poprawna='A',
   bledy={'B': 'Odwrócony ułamek: z $4a=-6$ wynika $a=-\\tfrac32$.', 'C': 'Odwrócony ułamek i błąd znaku: $4a=-6$.', 'D': 'Błąd znaku: $4a+6=0$ daje $4a=-6$.'},
   hint=['Znajdź miejsce zerowe funkcji $f$.', '$f(4)=0$, więc także $g(4)=4a+6=0$.'],
   rozwiazanie='$2x-8=0\\Rightarrow x=4$. $g(4)=4a+6=0\\Rightarrow a=-\\tfrac64=-\\tfrac32$.')

W14 = A.orig['14.1']['wstep']
tw('14.1', 1, '**Uzupełnij zdanie.** Wpisz odpowiedni przedział w wykropkowanym miejscu tak, aby zdanie było prawdziwe.', wstep=W14, rysunek=fig14(), schemat=[{"pkt": 1, "kryterium": "Poprawne uzupełnienie zdania."}],
   luki=[luka('Zbiorem wszystkich rozwiązań nierówności $f(x)\\le0$ jest przedział', '[-3,1]', '[-3,1]', '<-3,1>')],
   bledy_luk={'1': {'(-3,1)': 'Nierówność jest nieostra, więc miejsca zerowe $-3$ i $1$ też ją spełniają.', '[-4,0]': 'To wartości, a pytamy o argumenty $x$, dla których wykres leży pod osią $Ox$ lub na niej.'}},
   hint=['Szukamy argumentów, dla których wykres leży pod osią $Ox$ lub na niej.', 'Miejsca zerowe to $-3$ i $1$.'],
   rozwiazanie='Miejsca zerowe funkcji $f$ to $-3$ i $1$, a między nimi wykres leży pod osią $Ox$. Nierówność jest nieostra, więc $f(x)\\le0$ dla $x\\in[-3,1]$.')

tw('14.2', 1, WYB + '\n\nFunkcja kwadratowa $f$ jest określona wzorem', wstep=W14, rysunek=fig14(),
   opcje={'A': '$f(x)=(x-1)^2-4$', 'B': '$f(x)=(x+1)^2+4$', 'C': '$f(x)=(x+1)^2-4$', 'D': '$f(x)=(x-1)^2+4$'}, poprawna='C',
   bledy={'A': 'Wierzchołek tej paraboli to $(1,-4)$; dla $p=-1$ w nawiasie jest $x+1$.', 'B': 'Druga współrzędna wierzchołka to $-4$, więc na końcu wzoru stoi $-4$.', 'D': 'Wierzchołek tej paraboli to $(1,4)$, a na rysunku $(-1,-4)$.'},
   hint=['Odczytaj wierzchołek paraboli i skorzystaj z postaci kanonicznej $a(x-p)^2+q$.', 'Wierzchołek to $(-1,-4)$, a ramiona są skierowane w górę.'],
   rozwiazanie='Wierzchołek $(-1,-4)$, więc $f(x)=a(x+1)^2-4$. Z $f(1)=0$ mamy $4a-4=0$, $a=1$, zatem $f(x)=(x+1)^2-4$.')

tw('14.3', 1, WYB + '\n\nDla funkcji $f$ prawdziwa jest równość', wstep=W14, rysunek=fig14(),
   opcje={'A': '$f(-5)=f(2)$', 'B': '$f(-5)=f(3)$', 'C': '$f(-5)=f(4)$', 'D': '$f(-5)=f(5)$'}, poprawna='B',
   bledy={'A': 'Liczby $-5$ i $2$ nie są równo odległe od $-1$: odległości to $4$ i $3$.', 'C': 'Liczby $-5$ i $4$ nie są równo odległe od $-1$: odległości to $4$ i $5$.', 'D': 'Osią symetrii jest prosta $x=-1$, a nie oś $Oy$.'},
   hint=['Parabola jest symetryczna względem prostej $x=-1$.', 'Liczba $-5$ jest odległa od $-1$ o $4$. Która liczba po drugiej stronie też?'],
   rozwiazanie='Osią symetrii paraboli jest prosta $x=-1$. Liczby $-5$ i $3$ są od $-1$ równo odległe (o $4$), więc $f(-5)=f(3)$. Obie wartości są równe $12$.')

tw('14.4', 2, 'Funkcje kwadratowe $g$ oraz $h$ są określone za pomocą funkcji $f$ następująco: $g(x)=f(x-2)$, $h(x)=f(x)+2$. Na rysunkach A–F przedstawiono, w kartezjańskim układzie współrzędnych $(x,y)$, fragmenty wykresów różnych funkcji – w tym fragment wykresu funkcji $g$ oraz fragment wykresu funkcji $h$.\n\n**Każdej z funkcji $g$ oraz $h$ przyporządkuj fragment jej wykresu.** Wpisz właściwą odpowiedź, wybraną spośród oznaczonych literami A–F.',
   wstep='Wykresem funkcji kwadratowej $f$ jest parabola o wierzchołku $(-1,-4)$, która przecina oś $Ox$ w punktach $(-3,0)$ i $(1,0)$.', rysunek=fig144(),
   schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
   luki=[luka('Fragment wykresu funkcji $y=g(x)$ przedstawiono na rysunku', 'C', 'C', 'c'), luka('Fragment wykresu funkcji $y=h(x)$ przedstawiono na rysunku', 'E', 'E', 'e')],
   bledy_luk={'1': {'A': 'Wykres $y=f(x-2)$ powstaje przez przesunięcie o $2$ jednostki w prawo, a nie w lewo.', 'B': 'To przesunięcie w dół, czyli $f(x)-2$; odjęcie $2$ od argumentu przesuwa wykres w prawo.', 'E': 'To wykres funkcji $h$, czyli przesunięcie w górę.'},
              '2': {'B': 'To przesunięcie o $2$ jednostki w dół; dodanie $2$ do wartości przesuwa wykres w górę.', 'C': 'To wykres funkcji $g$, czyli przesunięcie w prawo.'}},
   hint=['Śledź wierzchołek: dla $g(x)=f(x-2)$ wykres przesuwa się o $2$ jednostki w prawo.', 'Dla $h(x)=f(x)+2$ każda wartość rośnie o $2$, więc wierzchołek $(-1,-4)$ przechodzi na $(-1,-2)$.'],
   rozwiazanie='$g(x)=f(x-2)$: przesunięcie o $2$ w prawo, wierzchołek $(1,-4)$ – rysunek C. $h(x)=f(x)+2$: przesunięcie o $2$ w górę, wierzchołek $(-1,-2)$ – rysunek E.')

tw('15', 1, PF, wstep='Ciąg $(a_n)$ jest określony wzorem $a_n=(-1)^n\\cdot(6-n)$ dla każdej liczby naturalnej $n\\ge1$.',
   stwierdzenia=['Drugi wyraz ciągu $(a_n)$ jest dwa razy mniejszy od czwartego wyrazu tego ciągu.', 'Dokładnie jeden wyraz ciągu $(a_n)$ jest równy $0$.'], poprawna='FP',
   bledy_pf={'1': '$a_2=4$, $a_4=2$, więc drugi wyraz jest dwa razy większy od czwartego.', '2': '$(-1)^n$ nigdy nie jest zerem, a $6-n=0$ tylko dla $n=6$.'},
   hint=['Oblicz $a_2$ i $a_4$.', 'Iloczyn jest równy zero, gdy jeden z czynników jest zerem. Kiedy $6-n=0$?'],
   rozwiazanie='$a_2=1\\cdot4=4$, $a_4=1\\cdot2=2$, więc $a_2=2a_4$ (F). $a_n=0$ tylko wtedy, gdy $6-n=0$, czyli dla $n=6$ (P).')

tw('16', 1, 'Trzywyrazowy ciąg $(4,\\ 12,\\ 2m+4)$ jest geometryczny.\n\n**Dokończ zdanie. Wybierz odpowiedź A albo B oraz odpowiedź 1., 2. albo 3.**\n\nTen ciąg jest\n\n**A.** rosnący, **B.** malejący\n\noraz\n\n**1.** $m=16$\n\n**2.** $m=8$\n\n**3.** $m=18$',
   luki=[luka('Litera (A albo B):', 'A', 'A', 'a'), luka('Numer (1, 2 albo 3):', '1', '1', '1.')],
   schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: A1.'}],
   bledy_luk={'1': {'B': 'Drugi wyraz ($12$) jest większy od pierwszego ($4$), więc ciąg rośnie.'},
              '2': {'2': 'Dla $m=8$ trzeci wyraz jest równy $20$, a wtedy ciąg jest arytmetyczny.', '3': 'Dla $m=18$ trzeci wyraz jest równy $40$, a powinien być równy $36$.'}},
   hint=['Iloraz ciągu to $\\tfrac{12}4=3$.', 'Trzeci wyraz jest równy $12\\cdot3=36$, więc $2m+4=36$.'],
   rozwiazanie='$q=\\tfrac{12}4=3$, więc trzeci wyraz to $36$: $2m+4=36$, $m=16$. Ciąg $4,12,36$ jest rosnący – odpowiedź A1.')

tw('17', 2, 'Ciąg arytmetyczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Piąty wyraz tego ciągu jest równy $3$, a suma siedemnastu początkowych kolejnych wyrazów tego ciągu jest równa $(-51)$.\n\n**Oblicz różnicę tego ciągu. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $r=-\\tfrac32$.'},
            {'pkt': 1, 'kryterium': 'Układ równań pozwalający obliczyć $r$, np. $a_1+4r=3$ oraz $\\tfrac{2a_1+16r}{2}\\cdot17=-51$, albo $a_9=-3$ z własności ciągu.'}],
   uwagi=['Pomylenie ciągu arytmetycznego z geometrycznym daje $0$ pkt.'],
   hint=['Zapisz oba warunki za pomocą $a_1$ i $r$: $a_5=a_1+4r$, $S_{17}=\\tfrac{2a_1+16r}{2}\\cdot17$.', 'Z drugiego warunku $a_1+8r=-3$; odejmij od niego $a_1+4r=3$.'],
   rozwiazanie='$a_1+4r=3$ oraz $\\dfrac{2a_1+16r}{2}\\cdot17=-51$, czyli $a_1+8r=-3$. Odejmując równania stronami, otrzymujemy $4r=-6$, więc $r=-\\tfrac32$.')

tw('18', 2, 'W kartezjańskim układzie współrzędnych $(x,y)$ zaznaczono kąt o mierze $\\alpha$ taki, że $\\operatorname{tg}\\alpha=-\\frac12$ oraz $90^\\circ<\\alpha<180^\\circ$ (zobacz rysunek).\n\n**Uzupełnij zdanie. Wybierz dwie właściwe odpowiedzi spośród oznaczonych literami A–F.**\n\nPrawdziwe są zależności: … oraz … .\n\n| | |\n|---|---|\n| A. $\\sin\\alpha>0$ | B. $\\cos\\alpha>0$ |\n| C. $\\sin\\alpha\\cdot\\cos\\alpha>0$ | D. $\\sin\\alpha=-2\\cos\\alpha$ |\n| E. $\\cos\\alpha=-2\\sin\\alpha$ | F. $\\sin\\alpha=\\tfrac12\\cos\\alpha$ |', rysunek=fig18(),
   luki=[luka('Pierwsza litera:', 'A', 'A', 'a', 'E', 'e'), luka('Druga litera:', 'E', 'E', 'e', 'A', 'a')],
   schemat=[{'pkt': 2, 'kryterium': 'Dwie odpowiedzi, obie poprawne: A i E.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
   uwagi=['Kolejność liter nie ma znaczenia; wpisz dwie różne litery.'],
   bledy_luk={str(i): {'B': 'Dla kąta rozwartego cosinus jest ujemny.', 'C': 'Sinus jest dodatni, a cosinus ujemny, więc ich iloczyn jest ujemny.', 'D': 'Wtedy tangens byłby równy $-2$, a jest równy $-\\tfrac12$.', 'F': 'Zgubiony minus: $\\sin\\alpha=-\\tfrac12\\cos\\alpha$.'} for i in (1, 2)},
   hint=['Jakie znaki mają sinus i cosinus kąta rozwartego?', '$\\dfrac{\\sin\\alpha}{\\cos\\alpha}=-\\dfrac12$; pomnóż „na krzyż”.'],
   rozwiazanie='Dla $90^\\circ<\\alpha<180^\\circ$ mamy $\\sin\\alpha>0$ (A). Z $\\dfrac{\\sin\\alpha}{\\cos\\alpha}=-\\dfrac12$ wynika $\\cos\\alpha=-2\\sin\\alpha$ (E).')

tw('19', 1, WYB + '\n\nLiczba $\\cos^340^\\circ+\\sin^240^\\circ\\cdot\\cos40^\\circ$ jest równa',
   opcje={'A': '$\\sin40^\\circ$', 'B': '$\\sin40^\\circ\\cdot\\cos40^\\circ$', 'C': '$\\cos40^\\circ$', 'D': '$1$'}, poprawna='C',
   bledy={'A': 'Wspólnym czynnikiem jest $\\cos40^\\circ$.', 'B': 'Po wyłączeniu $\\cos40^\\circ$ w nawiasie zostaje jedynka.', 'D': 'Jedynce jest równa suma w nawiasie; przed nawiasem stoi jeszcze $\\cos40^\\circ$.'},
   hint=['Wyłącz wspólny czynnik $\\cos40^\\circ$ przed nawias.', 'W nawiasie: $\\cos^240^\\circ+\\sin^240^\\circ=1$.'],
   rozwiazanie='$\\cos40^\\circ\\left(\\cos^240^\\circ+\\sin^240^\\circ\\right)=\\cos40^\\circ\\cdot1=\\cos40^\\circ$.')

tw('21', 1, 'Dany jest równoległobok o bokach długości $5$ i $6$ oraz o kącie między nimi o mierze $135^\\circ$.\n\n' + WYB + '\n\nPole tego równoległoboku jest równe',
   opcje={'A': '$15$', 'B': '$15\\sqrt2$', 'C': '$15\\sqrt3$', 'D': '$30$'}, poprawna='B',
   bledy={'A': 'Użyty $\\sin30^\\circ=\\tfrac12$ zamiast $\\sin135^\\circ=\\tfrac{\\sqrt2}2$.', 'C': '$\\tfrac{\\sqrt3}2$ to sinus $120^\\circ$; $\\sin135^\\circ=\\sin45^\\circ=\\tfrac{\\sqrt2}2$.', 'D': 'To pole prostokąta o bokach $5$ i $6$; tu trzeba pomnożyć przez $\\sin135^\\circ$.'},
   hint=['Pole równoległoboku: $P=a\\cdot b\\cdot\\sin\\alpha$.', '$\\sin135^\\circ=\\sin45^\\circ=\\tfrac{\\sqrt2}2$.'],
   rozwiazanie='$P=5\\cdot6\\cdot\\sin135^\\circ=30\\cdot\\dfrac{\\sqrt2}2=15\\sqrt2$.')

tw('22', 1, 'W trójkącie $ABC$, wpisanym w okrąg o środku w punkcie $S$, kąt $ACB$ ma miarę $35^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta ostrego $BAS$ jest równa', rysunek=fig22(),
   opcje={'A': '$35^\\circ$', 'B': '$55^\\circ$', 'C': '$70^\\circ$', 'D': '$72{,}5^\\circ$'}, poprawna='B',
   bledy={'A': 'Kąt $BAS$ nie jest oparty na tym samym łuku co $ACB$; jest kątem przy podstawie trójkąta $ABS$.', 'C': 'To miara kąta środkowego $ASB$.', 'D': 'Kąt środkowy jest dwa razy większy od wpisanego, więc $|\\sphericalangle ASB|=70^\\circ$.'},
   hint=['Kąt środkowy $ASB$ jest dwa razy większy od kąta wpisanego $ACB$.', 'Trójkąt $ABS$ jest równoramienny, bo $|SA|=|SB|$.'],
   rozwiazanie='$|\\sphericalangle ASB|=2\\cdot35^\\circ=70^\\circ$. Trójkąt $ABS$ jest równoramienny ($|SA|=|SB|$), więc $|\\sphericalangle BAS|=\\dfrac{180^\\circ-70^\\circ}2=55^\\circ$.')

tw('23', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ proste $k$ oraz $l$ są określone równaniami\n$$\\begin{aligned}k:&\\ y=(2m-1)x+3\\\\ l:&\\ y=-\\tfrac13x-5\\end{aligned}$$\n\n' + WYB + '\n\nProste $k$ oraz $l$ są prostopadłe, gdy liczba $m$ jest równa',
   opcje={'A': '$(-1)$', 'B': '$\\tfrac13$', 'C': '$2$', 'D': '$3$'}, poprawna='C',
   bledy={'A': 'Pominięta zmiana znaku: $2m-1$ ma być równe $3$, a nie $-3$.', 'B': 'To warunek równoległości: $2m-1=-\\tfrac13$.', 'D': 'To współczynnik kierunkowy prostej $k$, czyli $2m-1$, a nie $m$.'},
   hint=['Proste są prostopadłe, gdy iloczyn współczynników kierunkowych jest równy $-1$.', '$(2m-1)\\cdot\\left(-\\tfrac13\\right)=-1$, więc $2m-1=3$.'],
   rozwiazanie='$(2m-1)\\cdot\\left(-\\tfrac13\\right)=-1\\Rightarrow2m-1=3\\Rightarrow m=2$.')

tw('24', 2, 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest równoległobok $ABCD$, w którym $A=(-4,1)$ oraz $B=(4,-3)$. Przekątne $AC$ oraz $BD$ tego równoległoboku przecinają się w punkcie $P=(3,2)$.\n\n**Oblicz długość boku $BC$ tego równoległoboku. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $|BC|=\\sqrt{72}=6\\sqrt2$.'},
            {'pkt': 1, 'kryterium': 'Współrzędne punktu $C=(10,3)$ albo $D=(2,7)$, albo środka boku $AB$: $(0,-1)$ wraz z zależnością $|BC|=2|PS|$.'}],
   hint=['Przekątne równoległoboku dzielą się na połowy, więc $P$ jest środkiem odcinka $AC$.', 'Oblicz współrzędne punktu $C$, a potem odległość $|BC|$.'],
   rozwiazanie='$P$ jest środkiem przekątnej $AC$: $\\dfrac{-4+x_C}2=3$, $\\dfrac{1+y_C}2=2$, więc $C=(10,3)$. $|BC|=\\sqrt{(10-4)^2+(3+3)^2}=\\sqrt{36+36}=\\sqrt{72}=6\\sqrt2$.')

W25 = 'Wysokość graniastosłupa prawidłowego sześciokątnego jest równa $4$ (zobacz rysunek). Pole podstawy tego graniastosłupa jest równe $9\\sqrt3$.'
tw('25.1', 1, WYB + '\n\nPole jednej ściany bocznej tego graniastosłupa jest równe', wstep=W25, rysunek=granias(wys=True),
   opcje={'A': '$24$', 'B': '$4\\sqrt6$', 'C': '$24\\sqrt6$', 'D': '$144$'}, poprawna='B',
   bledy={'A': 'Pomnożono $a^2=6$ przez wysokość; bok podstawy to $a=\\sqrt6$.', 'C': 'To pole powierzchni bocznej, czyli sześciu ścian; pytamy o jedną.', 'D': 'Pomnożono $a^2=6$ zamiast $a=\\sqrt6$ i policzono sześć ścian.'},
   hint=['Podstawa składa się z sześciu trójkątów równobocznych: $6\\cdot\\tfrac{a^2\\sqrt3}4=9\\sqrt3$.', '$a^2=6$, a ściana boczna jest prostokątem o bokach $a$ i $4$.'],
   rozwiazanie='$6\\cdot\\dfrac{a^2\\sqrt3}4=9\\sqrt3\\Rightarrow a^2=6\\Rightarrow a=\\sqrt6$. Pole ściany bocznej: $4\\cdot\\sqrt6=4\\sqrt6$.')

tw('25.2', 1, WYB + '\n\nKąt nachylenia krótszej przekątnej graniastosłupa prawidłowego sześciokątnego (przekątnej, która nie leży w ścianie bocznej ani w podstawie) do płaszczyzny podstawy jest zaznaczony na rysunku', wstep=W25,
   opcje={'A': granias((0, lambda D, G: G[3], lambda D, G: D[3])), 'B': granias((1, lambda D, G: G[3], lambda D, G: D[4])), 'C': granias((0, lambda D, G: G[2], lambda D, G: D[2])), 'D': granias((1, lambda D, G: G[3], lambda D, G: D[2]))}, poprawna='C',
   bledy={'A': 'Kąt między odcinkiem i jego rzutem jest zaznaczony dobrze, ale to najdłuższa przekątna graniastosłupa.', 'B': 'To krótsza przekątna, ale drugie ramię kąta nie jest jej rzutem na podstawę: prowadzi do innego wierzchołka.', 'D': 'Drugie ramię kąta to krawędź podstawy, a nie rzut przekątnej na podstawę.'},
   hint=['Kąt między odcinkiem a płaszczyzną to kąt między odcinkiem i jego rzutem prostokątnym na tę płaszczyznę.', 'Rzutem krótszej przekątnej graniastosłupa jest krótsza przekątna podstawy.'],
   rozwiazanie='Krótsza przekątna graniastosłupa łączy wierzchołki leżące nad końcami krótszej przekątnej podstawy. Jej rzutem na podstawę jest ta właśnie przekątna, więc szukany kąt zaznaczono na rysunku C.')

tw('26', 1, 'Ostrosłup $F_1$ jest podobny do ostrosłupa $F_2$. Objętość ostrosłupa $F_1$ jest równa $16$. Objętość ostrosłupa $F_2$ jest równa $54$.\n\n**Uzupełnij zdanie.** Wpisz odpowiednią liczbę w wykropkowanym miejscu tak, aby zdanie było prawdziwe.', schemat=[{"pkt": 1, "kryterium": "Poprawne uzupełnienie zdania."}],
   luki=[luka('Stosunek pola powierzchni całkowitej ostrosłupa $F_2$ do pola powierzchni całkowitej ostrosłupa $F_1$ jest równy', '9/4', '9/4', '9:4', '2,25', '2 1/4')],
   bledy_luk={'1': {'27/8': 'To stosunek objętości, czyli $k^3$. Stosunek pól to $k^2$.', '3/2': 'To skala podobieństwa $k$. Stosunek pól to $k^2$.', '1,5': 'To skala podobieństwa $k$. Stosunek pól to $k^2$.', '4/9': 'To stosunek odwrotny: pole $F_1$ do pola $F_2$.'}},
   hint=['Stosunek objętości brył podobnych to sześcian skali podobieństwa.', '$k^3=\\tfrac{54}{16}=\\tfrac{27}8$; stosunek pól jest równy $k^2$.'],
   rozwiazanie='$k^3=\\dfrac{54}{16}=\\dfrac{27}8\\Rightarrow k=\\dfrac32$. Stosunek pól powierzchni: $k^2=\\dfrac94$.')

tw('27', 1, 'Rozważamy wszystkie kody pięciocyfrowe utworzone tylko z cyfr $2$, $4$, $5$, $7$, $9$, przy czym w każdym kodzie każda z tych cyfr występuje dokładnie jeden raz.\n\n' + WYB + '\n\nLiczba wszystkich takich kodów jest równa',
   opcje={'A': '$5$', 'B': '$15$', 'C': '$25$', 'D': '$120$'}, poprawna='D',
   bledy={'A': 'To liczba wyborów samej pierwszej cyfry.', 'B': 'Dodano $5+4+3+2+1$; w regule mnożenia liczby wyborów się mnoży.', 'C': 'To $5\\cdot5$; liczba możliwych cyfr maleje na kolejnych miejscach, a miejsc jest pięć.'},
   hint=['Na ile sposobów można wybrać pierwszą cyfrę, a na ile każdą następną?', 'Reguła mnożenia: $5\\cdot4\\cdot3\\cdot2\\cdot1$.'],
   rozwiazanie='Z reguły mnożenia: $5\\cdot4\\cdot3\\cdot2\\cdot1=120$.')

tw('28', 1, 'Średnia arytmetyczna czterech liczb: $a$, $b$, $c$, $d$, jest równa $8$.\n\n' + WYB + '\n\nŚrednia arytmetyczna pięciu liczb: $a$, $b$, $c$, $d$, $8$, jest równa',
   opcje={'A': '$6{,}4$', 'B': '$8$', 'C': '$10$', 'D': '$16$'}, poprawna='B',
   bledy={'A': 'To $\\tfrac{32}5$: w sumie pominięto dopisaną liczbę $8$.', 'C': 'To $\\tfrac{40}4$: liczb jest teraz pięć.', 'D': 'Średnia pięciu liczb nie powstaje przez dodanie nowej liczby do poprzedniej średniej.'},
   hint=['Oblicz sumę $a+b+c+d$.', 'Suma czterech liczb to $32$, a po dopisaniu ósemki $40$.'],
   rozwiazanie='$a+b+c+d=4\\cdot8=32$, więc $\\dfrac{32+8}5=\\dfrac{40}5=8$.')

OC = [2, 3, 4, 3, 8, 4]
tw('29', 1, A.orig['29']['tresc'], rysunek=bar_chart(OC, list('123456'), 8, 'ocena', 'liczba|uczniów'),
   opcje={'A': '$3{,}5$', 'B': '$4$', 'C': '$4{,}5$', 'D': '$5$'}, poprawna='C',
   bledy={'A': 'To średnia liczb od $1$ do $6$ z osi poziomej; trzeba uwzględnić, ilu uczniów otrzymało każdą ocenę.', 'B': 'To tylko $12$. ocena; przy parzystej liczbie danych bierzemy średnią dwóch środkowych.', 'D': 'To tylko $13$. ocena, a zarazem ocena najczęstsza; przy parzystej liczbie danych bierzemy średnią dwóch środkowych.'},
   hint=['Policz wszystkich uczniów. Które miejsca są środkowe?', 'Uczniów jest $24$, więc potrzebne są $12$. i $13$. ocena w uporządkowanym szeregu.'],
   rozwiazanie='Uczniów jest $24$. Narastająco: $2$, $5$, $9$, $12$, $20$, $24$, więc $12$. ocena to $4$, a $13$. to $5$. Mediana: $\\dfrac{4+5}2=4{,}5$.')

tw('30', 2, 'Dany jest pięcioelementowy zbiór $K=\\{2,3,4,5,6\\}$. Wylosowanie każdej liczby z tego zbioru jest jednakowo prawdopodobne. Ze zbioru $K$ losujemy ze zwracaniem kolejno dwa razy po jednej liczbie i zapisujemy je w kolejności losowania.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że suma wylosowanych liczb jest liczbą nieparzystą. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P(A)=\\tfrac{12}{25}$.'},
            {'pkt': 1, 'kryterium': 'Liczba wszystkich zdarzeń elementarnych $|\\Omega|=5\\cdot5=25$ (albo ich wypisanie, tabela, pełne drzewo) albo liczba zdarzeń sprzyjających $|A|=12$.'}],
   uwagi=['Rozważanie losowania bez zwracania daje $0$ pkt.'],
   hint=['Kiedy suma dwóch liczb jest nieparzysta?', 'Jedna liczba musi być parzysta, a druga nieparzysta. Uwzględnij obie kolejności.'],
   rozwiazanie='$|\\Omega|=5\\cdot5=25$. Suma jest nieparzysta, gdy jedna liczba jest parzysta ($2,4,6$), a druga nieparzysta ($3,5$). Takich par jest $3\\cdot2+2\\cdot3=12$, więc $P(A)=\\dfrac{12}{25}$.')

tw('31', 4, 'W stadninie koni, na płaskiej łące, należy ogrodzić taśmą dwa identyczne padoki o wspólnym boku. Każdy z padoków ma kształt prostokąta (jak pokazano na rysunku – widok z góry, linią przerywaną zaznaczono taśmę). Do wykonania tego ogrodzenia należy zużyć $240$ metrów taśmy, rozpiętej w jednym rzędzie.\n\n**Oblicz wymiary $x$ oraz $y$ jednego padoku, przy których suma pól obu padoków będzie największa. W obliczeniach pomiń szerokość wejścia na każdy z padoków. Zapisz obliczenia.**', rysunek=fig31(),
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wyniki: $x=40$ m oraz $y=30$ m.'},
            {'pkt': 3, 'kryterium': 'Wzór funkcji pola jednej zmiennej i obliczenie argumentu, dla którego pole jest największe.'},
            {'pkt': 2, 'kryterium': 'Wzór funkcji pola jednej zmiennej, np. $P(y)=2y\\left(80-\\tfrac43y\\right)$.'},
            {'pkt': 1, 'kryterium': 'Zależność między wymiarami: $3x+4y=240$.'}],
   hint=['Policz na rysunku, ile jest odcinków długości $x$, a ile długości $y$.', '$3x+4y=240$, więc $y=60-\\tfrac34x$, a suma pól to $P(x)=2x\\left(60-\\tfrac34x\\right)$.'],
   rozwiazanie='$3x+4y=240\\Rightarrow y=60-\\tfrac34x$, gdzie $x\\in(0,80)$. Suma pól: $P(x)=2xy=2x\\left(60-\\tfrac34x\\right)=-\\tfrac32x^2+120x$. Parabola ma ramiona w dół, a jej wierzchołek leży w $x=\\dfrac{-120}{2\\cdot\\left(-\\frac32\\right)}=40\\in(0,80)$. Wtedy $y=60-30=30$. Wymiary: $x=40$ m, $y=30$ m.')


# ---------- sprawdzenie wyników ----------
B = {z['nr']: z for z in A.B}
assert set(A.orig) - set(B) == {'20'} and all(z['pkt'] == A.orig[n]['pkt'] for n, z in B.items())
R = [Fr(i, 6) for i in range(-60, 61)]
assert all((abs(x + 2) <= 3) == (-5 <= x <= 1) for x in R)
assert Fr(1, 27) ** 4 * 9 ** 10 == 3 ** 8
assert all(sum((n + i) ** 2 for i in range(4)) == 4 * (n * n + 3 * n + 3) + 2 for n in range(1, 200))
assert abs(math.log(8, math.sqrt(2)) - 6) < 1e-12
assert all((a + 3 * b) ** 2 - (a - 3 * b) ** 2 == 12 * a * b for a in range(-5, 6) for b in range(-5, 6))
assert all((2 - Fr(4, 3) * x > Fr(1, 2) - x) == (x < Fr(9, 2)) for x in R) and (4 + 1) * (4 - 5) == -5
W = lambda x: 2 * x ** 3 - 8 * x ** 2 + 6 * x; assert W(3) == 0 and W(1) != 2 * (1 - 4 + 6) and all(2 * x * (x * x - 4 * x + 6) == 2 * x ** 3 - 8 * x * x + 12 * x for x in R)
assert all(abs(x ** 3 + 4 * x ** 2 - 5 * x - 20) < 1e-12 for x in (-4, math.sqrt(5), -math.sqrt(5)))
assert 1260 + 840 == 2100 and Fr('0.75') * Fr('0.8') * 1260 == Fr('0.9') * 840
assert all((3 * k - 4 > 0) == (k > Fr(4, 3)) for k in R) and 2 * 4 - 8 == 0 == Fr(-3, 2) * 4 + 6
assert F(-3) == F(1) == 0 and F(0) == -3 and F(-1) == -4 and F(-5) == F(3) == 12 and 12 not in (F(2), F(4), F(5)) and all((F(x) <= 0) == (-3 <= x <= 1) for x in R)
FN = {n: fn for n, *_, fn in W144}
assert [n for n in FN if all(FN[n](x) == F(x - 2) for x in range(-9, 9))] == ['C'] and [n for n in FN if all(FN[n](x) == F(x) + 2 for x in range(-9, 9))] == ['E']
a15 = lambda n: (-1) ** n * (6 - n); assert a15(2) == 4 == 2 * a15(4) and [n for n in range(1, 99) if a15(n) == 0] == [6]
assert 4 * (2 * 16 + 4) == 12 * 12 and 2 * 8 + 4 == 20 and 2 * 18 + 4 == 40
a17 = [9 - Fr(3, 2) * i for i in range(17)]; assert a17[4] == 3 and sum(a17) == -51 and a17[8] == -3
al = math.pi + math.atan(-.5); assert math.sin(al) > 0 > math.cos(al) and abs(math.cos(al) + 2 * math.sin(al)) < 1e-12
s4, c4 = math.sin(math.radians(40)), math.cos(math.radians(40)); assert abs(c4 ** 3 + s4 ** 2 * c4 - c4) < 1e-12
assert abs(30 * math.sin(math.radians(135)) - 15 * math.sqrt(2)) < 1e-12 and (180 - 2 * 35) / 2 == 55 and (2 * 2 - 1) * Fr(-1, 3) == -1
C = (2 * 3 + 4, 2 * 2 - 1); assert C == (10, 3) and (C[0] - 4) ** 2 + (C[1] + 3) ** 2 == 72 and (2 * 3 - 4, 2 * 2 + 3) == (2, 7)
assert abs(6 * 6 * math.sqrt(3) / 4 - 9 * math.sqrt(3)) < 1e-12 and Fr(3, 2) ** 3 == Fr(54, 16) and Fr(3, 2) ** 2 == Fr(9, 4)
assert len(list(permutations('24579'))) == 120 and Fr(4 * 8 + 8, 5) == 8
dane = [o + 1 for o, n in enumerate(OC) for _ in range(n)]; assert len(dane) == 24 and median(dane) == 4.5 and dane[11] == 4 and dane[12] == 5
assert sum((x + y) % 2 for x, y in product(range(2, 7), repeat=2)) == 12
P31 = lambda x: 2 * x * (60 - Fr(3, 4) * x); assert max((P31(Fr(i, 10)), Fr(i, 10)) for i in range(1, 800))[1] == 40 and 3 * 40 + 4 * 30 == 240 and P31(40) == 2400

A.zapisz()
