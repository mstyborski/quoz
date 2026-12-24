#!/usr/bin/env python3
"""Arkusz PP grudzień 2023 (test diagnostyczny CKE, formuła 2023) → matura/data/arkusze/PP-2023-12.json.
Treść i klucz: CKE. Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura. Arkusz miał 46 punktów."""
import math
from fractions import Fraction as Fr
from itertools import permutations, product
from wspolne import Arkusz, luka, WYB, PF
from rysunki import Svg, Graph, SHADE, INK, arrow_defs, bar_chart

A = Arkusz('PP-2023-12', 'Diagnostyczna CKE PP, grudzień 2023', 'CKE, test diagnostyczny z matematyki, poziom podstawowy, grudzień 2023, zad. ', pkt=46, kolejnosc=5.8)
t = A.task


# ---------- rysunki ----------
def fig4():
    s = Svg(280, 56); y, a, b = 32, 80, 200
    s.add(arrow_defs()); s.add(f'<rect x="{a}" y="{y - 14}" width="{b - a}" height="14" fill="{SHADE}"/>')
    s.line((a, y - 14), (b, y - 14), w=1.1); s.line((a, y - 14), (a, y), w=1.1); s.line((b, y - 14), (b, y), w=1.1)
    s.add(f'<line x1="8" y1="{y}" x2="266" y2="{y}" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/>')
    s.dot((a, y), True); s.dot((b, y), True)
    s.text((a, y + 18), '−3', italic=False); s.text((b, y + 18), '7', italic=False); s.text((262, y + 18), 'x')
    return s.svg()


F = lambda x: Fr(1, 2) * (x - 4) ** 2 - 2


def par(g, fn, w=2):
    xs = [g.x0 + Fr(i, 40) for i in range(40 * (g.x1 - g.x0) + 1)]
    xs = [x for x in xs if g.y0 <= fn(x) <= g.y1]
    return g.fn(lambda x: float(fn(x)), float(xs[0]), float(xs[-1]), w=w)


def podpisy(g, co=2):
    m = lambda n: ('−' if n < 0 else '') + str(abs(n))
    for i in range(g.x0, g.x1 + 1):
        if i and i % co == 0: g.text((g.P(i, 0)[0], g.P(0, 0)[1] + 14), m(i), italic=False)
    for j in range(g.y0, g.y1 + 1):
        if j and j % co == 0: g.text((g.P(0, 0)[0] - 5, g.P(0, j)[1] + 4), m(j), italic=False, anchor='end')
    g.text((g.P(0, 0)[0] - 5, g.P(0, 0)[1] + 14), '0', italic=False, anchor='end')


def fig11():
    g = Graph(-3, 9, -3, 9, u=22, size=12, labels=False); podpisy(g); par(g, F); g.text(g.P(5.4, 7.4), 'y = f(x)', size=14)
    return g.svg()


G114 = {'A': lambda x: F(x - 1), 'B': lambda x: F(x + 1), 'C': lambda x: F(x) - 1, 'D': lambda x: F(x) + 1}


def fig114(fn):
    g = Graph(-3, 9, -3, 9, u=11, pad=18, size=13, labels=False); podpisy(g, 3); par(g, fn)
    return g.svg()


K16 = {'A': (-2, 3), 'B': (-3, 2), 'C': (3, 2), 'D': (1, 3), 'E': (-1, 3), 'F': (3, 1)}


def fig16():
    pw, ph = 178, 146; s = Svg(2 * pw, 3 * ph)
    for i, (n, (x, y)) in enumerate(K16.items()):
        g = Graph(-3, 3, -1, 3, u=21, pad=20, size=11, labels=False); O = g.P(0, 0)
        for k in (-3, -2, -1, 1, 2, 3): g.text((g.P(k, 0)[0], O[1] + 13), ('−' if k < 0 else '') + str(abs(k)), italic=False)
        for k in (1, 2, 3): g.text((O[0] - 5 if x > 0 else O[0] + 5, g.P(0, k)[1] + 4), str(k), italic=False, anchor='end' if x > 0 else 'start')
        g.angle(O, g.P(2, 0), g.P(x, y), r=15); g.seg((0, 0), (x * 1.08, y * 1.08), w=1.8); g.seg((0, 0), (3, 0), w=1.8); g.pt((x, y))
        g.text((g.P(x, y)[0] + (11 if n == 'D' else -11 if x < 0 else 0), g.P(x, y)[1] + (4 if n in 'DE' else -7)), n, size=13)
        X, Y = (i % 2) * pw + 8, (i // 2) * ph + 6
        s.add(f'<svg x="{X}" y="{Y}" width="{g.w}" height="{g.h}" viewBox="0 0 {g.w} {g.h}" font-size="11">' + ''.join(g.el) + '</svg>')
        s.text((X + 4, Y + 10), n + '.', italic=False, bold=True, size=14)
    return s.svg()


def fig22():
    s = Svg(290, 270); c, r = (140, 125), 98
    P = lambda d: (c[0] + r * math.cos(math.radians(d)), c[1] - r * math.sin(math.radians(d)))
    A_, C, B = P(270), P(90), P(-26)      # cięciwa AB tworzy ze styczną kąt 32°
    s.angle(c, B, C, r=26); s.angle(A_, (A_[0] + 50, A_[1]), B, r=42, label='32°', lr=30); s.circle(c, r)
    s.line((18, A_[1]), (276, A_[1])); s.poly([A_, B, C]); s.line(c, B); s.dot(c, r=2.4)
    s.text((26, A_[1] - 8), 'k'); s.text((A_[0], A_[1] + 19), 'A'); s.text((B[0] + 12, B[1] + 5), 'B'); s.text((C[0], C[1] - 8), 'C'); s.text((c[0] - 13, c[1] + 5), 'O')
    return s.svg()


def fig23():
    a = 135; s = Svg(270, 170); A_ = (24, 144); B = (A_[0] + a, 144); D = (A_[0] + a / 2, 144 - a * math.sqrt(3) / 2); C = (D[0] + a, D[1])
    s.angle(A_, B, C, r=44, label='30°', lr=30); s.poly([A_, B, C, D]); s.line(A_, C)
    s.text((A_[0] - 10, A_[1] + 14), 'A'); s.text((B[0] + 4, B[1] + 17), 'B'); s.text((C[0] + 12, C[1] - 3), 'C'); s.text((D[0] - 8, D[1] - 6), 'D')
    s.text(((A_[0] + C[0]) / 2 - 6, (A_[1] + C[1]) / 2 - 7), '12', italic=False)
    return s.svg()


def fig24():
    u, c = 14, (125, 125); r = 7 * u; kt = math.radians(65)
    e = (math.cos(kt), -math.sin(kt)); B = (c[0] + r * e[0], c[1] + r * e[1]); A_ = (c[0] - r * e[0], c[1] - r * e[1]); Pp = (c[0] + 3 * u * e[0], c[1] + 3 * u * e[1])
    # kąt φ między SP a PD: z tw. cosinusów |SD| = 7 przy |SP| = 3, |PD| = 5
    cs = (49 - 9 - 25) / 30; f0 = math.atan2(e[1], e[0]) - math.acos(cs); d = (math.cos(f0), math.sin(f0))
    D = (Pp[0] + 5 * u * d[0], Pp[1] + 5 * u * d[1]); C = (Pp[0] - 8 * u * d[0], Pp[1] - 8 * u * d[1])
    s = Svg(250, 250); s.circle(c, r); s.line(A_, B); s.line(C, D)
    for q in (A_, B, C, D, c, Pp): s.dot(q, r=2.4)
    for q, n, dx, dy in ((A_, 'A', -8, 15), (B, 'B', 8, -7), (C, 'C', 11, 11), (D, 'D', -11, -5), (c, 'S', -11, 5), (Pp, 'P', -11, 3)): s.text((q[0] + dx, q[1] + dy), n)
    assert all(abs(math.dist(q, c) - r) < 1e-9 for q in (A_, B, C, D))
    return s.svg()


def fig25():
    s = Svg(240, 220); a, dx, dy = 115, 57, -56; A_, B = (24, 196), (24 + a, 196); D, C = (A_[0] + dx, A_[1] + dy), (B[0] + dx, B[1] + dy)
    E, F_, G, H = [(p[0], p[1] - a) for p in (A_, B, C, D)]
    for p, q in ((A_, B), (B, C), (A_, E), (B, F_), (C, G), (E, F_), (F_, G), (G, H), (H, E)): s.line(p, q)
    for p in (A_, C, H): s.line(D, p, dash=True)
    s.dot((98, 94), r=2.4); s.text((97, 111), 'P'); s.text((G[0] + 11, (G[1] + C[1]) / 2 + 5), '5', italic=False)
    for p, n, x, y in ((A_, 'A', -2, 16), (B, 'B', 2, 16), (C, 'C', 11, 8), (D, 'D', -10, 3), (E, 'E', -10, 5), (F_, 'F', 11, 6), (G, 'G', 10, 0), (H, 'H', -9, 1)): s.text((p[0] + x, p[1] + y), n)
    return s.svg()


def fig26():
    s = Svg(330, 185); L, R, Q, T = (12, 170), (205, 170), (310, 116), (117, 116)
    O = ((L[0] + Q[0]) / 2, (L[1] + Q[1]) / 2); S = (O[0], 12); E = ((R[0] + Q[0]) / 2, (R[1] + Q[1]) / 2)
    s.add(f'<polygon points="{O[0]},{O[1]} {E[0]},{E[1]} {S[0]},{S[1]}" fill="{SHADE}" fill-opacity=".55" stroke="none"/>')
    s.angle(E, O, S, r=26, label='α', lr=17)
    s.line(L, R); s.line(R, Q); s.line(Q, T, dash=True); s.line(T, L, dash=True); s.line(L, Q, dash=True, w=1); s.line(T, R, dash=True, w=1)
    for p in (L, R, Q): s.line(S, p)
    s.line(S, T, dash=True); s.line(S, O, dash=True); s.line(O, E, dash=True); s.line(S, E, dash=True, w=1.8)
    s.poly([(O[0] + 10, O[1]), (O[0] + 10, O[1] - 10), (O[0], O[1] - 10)], close=False, w=1)
    return s.svg()


# ---------- zadania ----------
t('1', 'wybor', 1, 'I', 'I.4', WYB + '\n\nLiczba $\\left(3^{-2{,}4}\\cdot3^{\\frac25}\\right)^{\\frac12}$ jest równa',
  opcje={'A': '$\\sqrt3$', 'B': '$\\dfrac{\\sqrt3}3$', 'C': '$\\dfrac13$', 'D': '$0{,}3$'}, poprawna='C',
  bledy={'A': 'Sprawdź wykładniki: $-2{,}4+0{,}4=-2$, a po pomnożeniu przez $\\tfrac12$ otrzymujemy $-1$.', 'B': 'To $3^{-\\frac12}$, a wykładnik jest równy $-1$.', 'D': '$3^{-1}=\\tfrac13$, a to nie jest dokładnie $0{,}3$.'},
  hint=['Zapisz oba wykładniki w tej samej postaci: $\\tfrac25=0{,}4$.', '$3^{-2{,}4+0{,}4}=3^{-2}$; pozostaje potęga o wykładniku $\\tfrac12$.'],
  rozwiazanie='$\\left(3^{-2{,}4}\\cdot3^{0{,}4}\\right)^{\\frac12}=\\left(3^{-2}\\right)^{\\frac12}=3^{-1}=\\dfrac13$.')

t('2', 'wybor', 1, 'I', 'I.9', WYB + '\n\nLiczba $\\log_296-\\log_23$ jest równa',
  opcje={'A': '$\\log_293$', 'B': '$\\log_230$', 'C': '$4$', 'D': '$5$'}, poprawna='D',
  bledy={'A': 'Różnica logarytmów to logarytm ilorazu, a nie różnicy liczb.', 'B': 'Błąd rachunku: $96:3=32$.', 'C': '$2^4=16$, a potrzebujemy $32$.'},
  hint=['Różnica logarytmów o tej samej podstawie to logarytm ilorazu.', '$\\log_2\\tfrac{96}3=\\log_232$.'],
  rozwiazanie='$\\log_296-\\log_23=\\log_2\\dfrac{96}{3}=\\log_232=5$, bo $2^5=32$.')

t('3', 'wybor', 1, 'III', 'I.8', 'Pan Grzegorz wpłacił do banku pewną kwotę na lokatę dwuletnią. Po każdym rocznym okresie oszczędzania bank doliczał odsetki w wysokości $5\\%$ od kwoty bieżącego kapitału znajdującego się na lokacie. Po dwóch latach oszczędzania pan Grzegorz odebrał z tego banku wraz z odsetkami kwotę $4851$ zł (bez uwzględnienia podatków).\n\n' + WYB + '\n\nKwota wpłacona przez pana Grzegorza na tę lokatę była równa',
  opcje={'A': '$4300$ zł', 'B': '$4400$ zł', 'C': '$4500$ zł', 'D': '$4600$ zł'}, poprawna='B',
  bledy={'A': 'Z kwoty $4300$ zł po dwóch latach byłoby $4300\\cdot1{,}05^2=4740{,}75$ zł.', 'C': 'Z kwoty $4500$ zł po dwóch latach byłoby $4500\\cdot1{,}05^2=4961{,}25$ zł.', 'D': 'Kwota $4600$ zł po jednym roku wzrosłaby do $4830$ zł, a po dwóch latach do $5071{,}50$ zł.'},
  hint=['Po roku kwota rośnie $1{,}05$ raza. Ile razy wzrośnie po dwóch latach?', '$K\\cdot1{,}05^2=4851$, gdzie $1{,}05^2=1{,}1025$.'],
  rozwiazanie='$K\\cdot1{,}05^2=4851$, $1{,}1025K=4851$, $K=4400$. Sprawdzenie: $4400\\to4620\\to4851$.')

t('4', 'wybor', 1, 'II', 'I.7', 'Na osi liczbowej zaznaczono przedział.\n\n' + WYB + '\n\nZbiór zaznaczony na osi jest zbiorem wszystkich rozwiązań nierówności', rysunek=fig4(),
  opcje={'A': '$|x-2|<5$', 'B': '$|x-2|>5$', 'C': '$|x-5|<2$', 'D': '$|x-5|>2$'}, poprawna='A',
  bledy={'B': 'Znak $>$ opisuje liczby leżące na zewnątrz, a zaznaczono te między $-3$ a $7$.', 'C': 'Zamienione liczby: środkiem przedziału jest $2$, a połową jego długości $5$.', 'D': 'Zamienione liczby i znak: środkiem przedziału jest $2$, a zaznaczono liczby między końcami.'},
  hint=['Która liczba leży w połowie drogi między $-3$ a $7$?', 'Środek to $\\tfrac{-3+7}2=2$, a odległość od niego do końców wynosi $5$.'],
  rozwiazanie='Środek przedziału $(-3,7)$ to $\\tfrac{-3+7}2=2$, a odległość do każdego z końców jest równa $5$. Zaznaczono liczby odległe od $2$ o mniej niż $5$: $|x-2|<5$.')

t('5', 'otwarte', 2, 'IV', 'I.2', '**Wykaż, że dla każdej liczby całkowitej nieparzystej $n$ liczba $3n^2+4n+1$ jest podzielna przez $4$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie: podstawienie $n=2l+1$ i postać $4(3l^2+5l+2)$ z uwagą, że $l$ jest liczbą całkowitą; albo postać $(3n+1)(n+1)$ i uzasadnienie, że jest to iloczyn dwóch liczb parzystych.'},
           {'pkt': 1, 'kryterium': 'Podstawienie $n=2l+1$ i zapis $3(4l^2+4l+1)+4(2l+1)+1$ albo postać iloczynowa $(3n+1)(n+1)$ bez dokończenia dowodu.'}],
  uwagi=['Sprawdzenie tezy tylko dla wybranych $n$ daje $0$ pkt.'],
  hint=['Liczbę nieparzystą można zapisać jako $n=2k+1$, gdzie $k$ jest liczbą całkowitą.', 'Możesz też rozłożyć wyrażenie na czynniki: $(3n+1)(n+1)$. Jakie są te czynniki, gdy $n$ jest nieparzyste?'],
  rozwiazanie='Niech $n=2k+1$, gdzie $k$ jest liczbą całkowitą. Wtedy $3n^2+4n+1=3(4k^2+4k+1)+4(2k+1)+1=12k^2+20k+8=4(3k^2+5k+2)$. Liczba $3k^2+5k+2$ jest całkowita, więc $3n^2+4n+1$ jest podzielne przez $4$.')

t('6', 'wybor', 1, 'I', 'IV.1', 'Dany jest układ równań $$\\begin{cases}x-3y+5=0\\\\2x+y+3=0\\end{cases}$$\n\n' + WYB + '\n\nRozwiązaniem tego układu równań jest para liczb', szerokie=1,
  opcje={'A': '$x=1$ i $y=2$', 'B': '$x=0$ i $y=-3$', 'C': '$x=-2$ i $y=1$', 'D': '$x=-1$ i $y=-1$'}, poprawna='C',
  bledy={'A': 'Ta para spełnia tylko pierwsze równanie: $2\\cdot1+2+3=7\\ne0$.', 'B': 'Ta para spełnia tylko drugie równanie: $0+9+5=14\\ne0$.', 'D': 'Ta para spełnia tylko drugie równanie: $-1+3+5=7\\ne0$.'},
  hint=['Z drugiego równania wyznacz $y$ i podstaw do pierwszego.', '$y=-2x-3$, więc $x-3(-2x-3)+5=0$.'],
  rozwiazanie='$y=-2x-3$. Po podstawieniu: $x+6x+9+5=0$, $7x=-14$, $x=-2$. Wtedy $y=4-3=1$.')

t('7', 'wybor', 1, 'I', 'II.4 II.1', WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od $(-3)$ i $(-2)$ wartość wyrażenia $$\\frac{x+3}{x^2+4x+4}\\cdot\\frac{x^2+2x}{2x+6}$$ jest równa wartości wyrażenia',
  opcje={'A': '$\\dfrac x2$', 'B': '$\\dfrac x4$', 'C': '$\\dfrac x{2x+4}$', 'D': '$\\dfrac{x^3+3x^2}{6x^2+24x+24}$'}, poprawna='C',
  bledy={'A': 'W mianowniku $(x+2)^2$ po skróceniu zostaje jeszcze jeden czynnik $x+2$.', 'B': 'Skrócone składniki zamiast czynników: skracać wolno tylko czynniki licznika i mianownika.', 'D': 'Błędnie pomnożone mianowniki i liczniki; najpierw rozłóż je na czynniki i skróć.'},
  hint=['Rozłóż liczniki i mianowniki na czynniki: $x^2+4x+4=(x+2)^2$, $x^2+2x=x(x+2)$.', '$\\dfrac{x+3}{(x+2)^2}\\cdot\\dfrac{x(x+2)}{2(x+3)}$ – skróć $x+3$ oraz $x+2$.'],
  rozwiazanie='$\\dfrac{x+3}{(x+2)^2}\\cdot\\dfrac{x(x+2)}{2(x+3)}=\\dfrac{x}{2(x+2)}=\\dfrac x{2x+4}$.')

t('8', 'wybor', 1, 'III', 'II.2 III.5', 'Dany jest wielomian $W(x)=-3x^3-x^2+kx+1$, gdzie $k$ jest pewną liczbą rzeczywistą. Wiadomo, że wielomian $W$ można zapisać w postaci $W(x)=(x+1)\\cdot Q(x)$ dla pewnego wielomianu $Q$.\n\n' + WYB + '\n\nLiczba $k$ jest równa',
  opcje={'A': '$29$', 'B': '$(-3)$', 'C': '$0$', 'D': '$3$'}, poprawna='D',
  bledy={'A': 'Sprawdź, którą liczbę podstawiasz: czynnik $x+1$ zeruje się dla $x=-1$.', 'B': 'Błąd znaku: z $3-k=0$ wynika $k=3$.', 'C': 'Dla $k=0$ mamy $W(-1)=3-1+1=3\\ne0$.'},
  hint=['Podstaw do równości $W(x)=(x+1)\\cdot Q(x)$ liczbę, dla której $x+1=0$.', '$W(-1)=0$, a $W(-1)=3-1-k+1$.'],
  rozwiazanie='Dla $x=-1$ czynnik $x+1$ jest równy $0$, więc $W(-1)=0$. $W(-1)=-3\\cdot(-1)-1-k+1=3-k$, zatem $k=3$.')

t('9', 'otwarte', 3, 'IV', 'III.5', '**Rozwiąż równanie** $$2x^3+3x^2=10x+15$$ **Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-\\sqrt5$, $-\\tfrac32$, $\\sqrt5$.'},
           {'pkt': 2, 'kryterium': 'Postać $(2x+3)(x^2-5)=0$ i rozwiązanie jednego z równań: $x=-\\tfrac32$ albo $x=\\pm\\sqrt5$; albo rozkład na czynniki liniowe; albo jeden pierwiastek i poprawne dzielenie przez dwumian.'},
           {'pkt': 1, 'kryterium': 'Doprowadzenie do postaci iloczynowej, np. $(2x+3)(x^2-5)=0$, albo jedno poprawne rozwiązanie.'}],
  uwagi=['Podzielenie obu stron równania przez $2x+3$ bez rozpatrzenia przypadku $2x+3=0$ gubi rozwiązanie $-\\tfrac32$.'],
  hint=['Przenieś wszystkie wyrazy na jedną stronę i pogrupuj je parami.', '$x^2(2x+3)-5(2x+3)=(2x+3)(x^2-5)$.'],
  rozwiazanie='$2x^3+3x^2-10x-15=0$, $x^2(2x+3)-5(2x+3)=0$, $(2x+3)(x^2-5)=0$. Stąd $x=-\\tfrac32$ lub $x^2=5$, czyli $x=\\sqrt5$ lub $x=-\\sqrt5$.')

t('10', 'pf', 1, 'II', 'V.5 V.2', PF, wstep='Funkcja liniowa $f$ jest określona wzorem $f(x)=-\\frac16x+\\frac23$.',
  stwierdzenia=['Miejscem zerowym funkcji $f$ jest liczba $4$.', 'Punkt przecięcia wykresu funkcji $f$ z osią $Oy$ ma współrzędne $\\left(0,-\\tfrac16\\right)$.'], poprawna='PF',
  bledy_pf={'1': '$f(4)=-\\tfrac46+\\tfrac23=0$.', '2': '$f(0)=\\tfrac23$, więc tym punktem jest $\\left(0,\\tfrac23\\right)$; liczba $-\\tfrac16$ to współczynnik kierunkowy.'},
  hint=['Oblicz $f(4)$.', 'Punkt na osi $Oy$ ma pierwszą współrzędną $0$: oblicz $f(0)$.'],
  rozwiazanie='$f(4)=-\\tfrac46+\\tfrac23=0$ (P). $f(0)=\\tfrac23$, więc wykres przecina oś $Oy$ w punkcie $\\left(0,\\tfrac23\\right)$ (F).')

W11 = 'W kartezjańskim układzie współrzędnych $(x,y)$ przedstawiono fragment wykresu funkcji kwadratowej $f$ (zobacz rysunek). Wierzchołek paraboli, która jest wykresem funkcji $f$, oraz punkty przecięcia paraboli z osiami układu współrzędnych mają współrzędne całkowite.'
t('11.1', 'wybor', 1, 'II', 'V.4', WYB + '\n\nZbiorem wartości funkcji $f$ jest przedział', wstep=W11, rysunek=fig11(),
  opcje={'A': '$(-\\infty,-2]$', 'B': '$(-\\infty,4]$', 'C': '$[-2,+\\infty)$', 'D': '$[4,+\\infty)$'}, poprawna='C',
  bledy={'A': 'Ramiona paraboli są skierowane w górę, więc $-2$ jest wartością najmniejszą.', 'B': 'Liczba $4$ to argument, dla którego funkcja ma wartość najmniejszą, a ramiona są skierowane w górę.', 'D': 'Liczba $4$ to pierwsza współrzędna wierzchołka; wartości odczytujemy z osi $Oy$.'},
  hint=['Wartości funkcji odczytujemy z osi $Oy$.', 'Wierzchołek paraboli to $(4,-2)$, a ramiona są skierowane w górę.'],
  rozwiazanie='Wierzchołek paraboli to punkt $(4,-2)$, a ramiona są skierowane w górę. Najmniejszą wartością jest $-2$, więc zbiorem wartości jest $[-2,+\\infty)$.')

t('11.2', 'krotka', 1, 'II', 'V.4', '**Zapisz w postaci przedziału zbiór wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości ujemne.**', wstep=W11, rysunek=fig11(),
  luki=[luka('Szukanym zbiorem jest przedział', '(2,6)', '(2,6)', ']2,6[')],
  bledy_luk={'1': {'[2,6]': 'Dla argumentów $2$ i $6$ wartość jest równa $0$, a zero nie jest liczbą ujemną. Przedział powinien być otwarty.', '[-2,0)': 'To ujemne wartości funkcji, a pytamy o argumenty, czyli liczby z osi $Ox$.', '(-2,0)': 'To wartości z osi $Oy$, a pytamy o argumenty, czyli liczby z osi $Ox$.'}},
  hint=['Szukamy argumentów, dla których wykres leży pod osią $Ox$.', 'Miejsca zerowe to $2$ i $6$. Czy te liczby należą do szukanego zbioru?'],
  rozwiazanie='Miejsca zerowe funkcji to $2$ i $6$. Między nimi wykres leży pod osią $Ox$, więc $f(x)<0$ dla $x\\in(2,6)$. Końce nie należą do zbioru, bo $f(2)=f(6)=0$.')

t('11.3', 'uzupelnij', 2, 'II', 'V.9', '**Uzupełnij zdanie. Wybierz dwie właściwe odpowiedzi spośród oznaczonych literami A–F.**\n\nWzór funkcji $f$ można przedstawić w postaci: … oraz … .\n\nA. $f(x)=\\frac12(x-2)(x-6)$\n\nB. $f(x)=\\frac12(x-4)^2-2$\n\nC. $f(x)=2(x-2)(x-6)$\n\nD. $f(x)=\\frac12(x+4)^2-2$\n\nE. $f(x)=2(x+2)(x+6)$\n\nF. $f(x)=2(x+4)^2-2$', wstep=W11, rysunek=fig11(),
  luki=[luka('Pierwsza litera:', 'A', 'A', 'a', 'B', 'b'), luka('Druga litera:', 'B', 'B', 'b', 'A', 'a')],
  schemat=[{'pkt': 2, 'kryterium': 'Dwie odpowiedzi, obie poprawne: A i B.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
  uwagi=['Kolejność liter nie ma znaczenia; wpisz dwie różne litery.'],
  bledy_luk={str(i): {'C': 'Miejsca zerowe się zgadzają, ale dla $x=0$ ten wzór daje $24$, a wykres przechodzi przez $(0,6)$.', 'D': 'Wierzchołek tej paraboli to $(-4,-2)$, a na rysunku $(4,-2)$.', 'E': 'Miejsca zerowe tej funkcji to $-2$ i $-6$, a na rysunku $2$ i $6$.', 'F': 'Wierzchołek tej paraboli to $(-4,-2)$, a na rysunku $(4,-2)$.'} for i in (1, 2)},
  hint=['Odczytaj miejsca zerowe (postać iloczynowa) i wierzchołek (postać kanoniczna).', 'Współczynnik $a$ znajdziesz z punktu $(0,6)$: $a\\cdot(0-2)(0-6)=6$.'],
  rozwiazanie='Miejsca zerowe $2$ i $6$: $f(x)=a(x-2)(x-6)$. Z $f(0)=6$ mamy $12a=6$, $a=\\tfrac12$ – wzór A. Wierzchołek $(4,-2)$: $f(x)=\\tfrac12(x-4)^2-2$ – wzór B.')

t('11.4', 'wybor', 1, 'II', 'V.12', 'Funkcja kwadratowa $g$ jest określona za pomocą funkcji $f$ następująco: $g(x)=f(x+1)$. Na jednym z rysunków A–D przedstawiono, w kartezjańskim układzie współrzędnych $(x,y)$, fragment wykresu funkcji $y=g(x)$.\n\n' + WYB + '\n\nFragment wykresu funkcji $y=g(x)$ przedstawiono na rysunku', wstep=W11, rysunek=fig11(),
  opcje={k: fig114(v) for k, v in G114.items()}, poprawna='B',
  bledy={'A': 'To przesunięcie o $1$ w prawo, czyli wykres $f(x-1)$.', 'C': 'To przesunięcie o $1$ w dół, czyli wykres $f(x)-1$.', 'D': 'To przesunięcie o $1$ w górę, czyli wykres $f(x)+1$.'},
  hint=['Śledź wierzchołek paraboli. Dla jakiego $x$ zachodzi $x+1=4$?', 'Wykres $y=f(x+1)$ powstaje przez przesunięcie wykresu $f$ o $1$ jednostkę w lewo.'],
  rozwiazanie='Wykres $y=f(x+1)$ to wykres funkcji $f$ przesunięty o $1$ w lewo. Wierzchołek $(4,-2)$ przechodzi na $(3,-2)$, a miejsca zerowe $2$ i $6$ na $1$ i $5$ – rysunek B.')

t('12', 'wybor', 1, 'III', 'V.14 V.2', 'Proces stygnięcia naparu z ziół w otoczeniu o stałej temperaturze $22\\ ^\\circ\\mathrm C$ opisuje funkcja wykładnicza $T(x)=78\\cdot2^{-0{,}05x}+22$, gdzie $T(x)$ to temperatura naparu wyrażona w stopniach Celsjusza ($^\\circ\\mathrm C$) po $x$ minutach liczonych od momentu $x=0$, w którym zioła zalano wrzątkiem.\n\n' + WYB + '\n\nTemperatura naparu po $20$ minutach od momentu zalania ziół wrzątkiem jest równa',
  opcje={'A': '$22\\ ^\\circ\\mathrm C$', 'B': '$39\\ ^\\circ\\mathrm C$', 'C': '$78\\ ^\\circ\\mathrm C$', 'D': '$61\\ ^\\circ\\mathrm C$'}, poprawna='D',
  bledy={'A': 'To temperatura otoczenia; napar będzie się do niej zbliżał, ale po $20$ minutach jest jeszcze cieplejszy.', 'B': 'To $78\\cdot2^{-1}$; trzeba jeszcze dodać $22$.', 'C': 'To różnica między temperaturą początkową $100\\ ^\\circ\\mathrm C$ a temperaturą otoczenia.'},
  hint=['Podstaw $x=20$ i zacznij od wykładnika.', '$-0{,}05\\cdot20=-1$, a $2^{-1}=\\tfrac12$.'],
  rozwiazanie='$T(20)=78\\cdot2^{-0{,}05\\cdot20}+22=78\\cdot2^{-1}+22=39+22=61$ ($^\\circ\\mathrm C$).')

t('13', 'wybor', 1, 'III', 'VI.5', 'Ciąg arytmetyczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. W tym ciągu $a_2=4$ oraz $a_3=9$.\n\n' + WYB + '\n\nSzósty wyraz ciągu $(a_n)$ jest równy',
  opcje={'A': '$24$', 'B': '$29$', 'C': '$36$', 'D': '$69$'}, poprawna='A',
  bledy={'B': 'To siódmy wyraz: od $a_3$ do $a_6$ są trzy kroki, a nie cztery.', 'C': 'To $6^2$; ciąg jest arytmetyczny, więc kolejne wyrazy różnią się o stałą liczbę $5$.', 'D': 'To suma sześciu początkowych wyrazów, a pytanie dotyczy szóstego wyrazu.'},
  hint=['Różnica ciągu to $a_3-a_2$.', '$r=5$; od trzeciego do szóstego wyrazu są trzy kroki.'],
  rozwiazanie='$r=a_3-a_2=9-4=5$. $a_6=a_3+3r=9+15=24$.')

t('14', 'pf', 1, 'II', 'VI.1', PF, wstep='Ciąg $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Suma $n$ początkowych wyrazów tego ciągu jest określona wzorem $S_n=4\\cdot(2^n-1)$ dla każdej liczby naturalnej $n\\ge1$.',
  stwierdzenia=['Pierwszy wyraz ciągu $(a_n)$ jest równy $4$.', 'Drugi wyraz ciągu $(a_n)$ jest równy $12$.'], poprawna='PF',
  bledy_pf={'1': '$a_1=S_1=4\\cdot(2-1)=4$.', '2': 'Liczba $12$ to $S_2=a_1+a_2$, a więc $a_2=12-4=8$.'},
  hint=['Suma jednego początkowego wyrazu to po prostu $a_1$.', '$S_2=a_1+a_2$, więc $a_2=S_2-S_1$.'],
  rozwiazanie='$a_1=S_1=4\\cdot(2^1-1)=4$ (P). $S_2=4\\cdot(2^2-1)=12$, więc $a_2=S_2-S_1=8$ (F).')

t('15', 'wybor', 1, 'III', 'VI.7', 'Trzywyrazowy ciąg $(1-2a,\\ 12,\\ 48)$ jest geometryczny.\n\n' + WYB + '\n\nLiczba $a$ jest równa',
  opcje={'A': '$(-1)$', 'B': '$3$', 'C': '$4$', 'D': '$12{,}5$'}, poprawna='A',
  bledy={'B': 'To pierwszy wyraz ciągu, czyli $1-2a$, a nie $a$.', 'C': 'To iloraz ciągu: $48:12=4$.', 'D': 'Potraktowany jak arytmetyczny: $1-2a=-24$. W ciągu geometrycznym stały jest iloraz.'},
  hint=['Iloraz ciągu to $\\tfrac{48}{12}=4$.', 'Pierwszy wyraz jest równy $12:4=3$, więc $1-2a=3$.'],
  rozwiazanie='$q=\\tfrac{48}{12}=4$, więc pierwszy wyraz to $\\tfrac{12}4=3$: $1-2a=3$, $a=-1$.')

t('16', 'uzupelnij', 2, 'II', 'VII.1', 'Dane są dwa kąty o miarach $\\alpha$ oraz $\\beta$, spełniające warunki: $\\alpha\\in(0^\\circ,180^\\circ)$ i $\\operatorname{tg}\\alpha=-\\frac23$ oraz $\\beta\\in(0^\\circ,180^\\circ)$ i $\\cos\\beta=\\frac1{\\sqrt{10}}$.\n\nNa rysunkach A–F w kartezjańskim układzie współrzędnych $(x,y)$ zaznaczono różne kąty – w tym kąt o mierze $\\alpha$ oraz kąt o mierze $\\beta$. Jedno z ramion każdego z tych kątów pokrywa się z dodatnią półosią $Ox$, a drugie przechodzi przez jeden z punktów o współrzędnych całkowitych: $A$ lub $B$, lub $C$, lub $D$, lub $E$, lub $F$.\n\n**Uzupełnij zdania.** Wpisz przy każdym z nich właściwą odpowiedź, wybraną spośród oznaczonych literami A–F.', rysunek=fig16(),
  luki=[luka('Kąt $\\alpha$ jest zaznaczony na rysunku', 'B', 'B', 'b'), luka('Kąt $\\beta$ jest zaznaczony na rysunku', 'D', 'D', 'd')],
  schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: B oraz D.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
  bledy_luk={'1': {'A': 'Dla punktu $(-2,3)$ tangens jest równy $-\\tfrac32$; tangens to $\\tfrac yx$, a nie $\\tfrac xy$.', 'C': 'Dla punktu $(3,2)$ tangens jest dodatni: $\\tfrac23$. Kąt o ujemnym tangensie jest rozwarty.', 'E': 'Dla punktu $(-1,3)$ tangens jest równy $-3$.'},
             '2': {'E': 'Dla punktu $(-1,3)$ cosinus jest ujemny: $-\\tfrac1{\\sqrt{10}}$.', 'F': 'Dla punktu $(3,1)$ cosinus jest równy $\\tfrac3{\\sqrt{10}}$; liczba $\\tfrac1{\\sqrt{10}}$ to sinus tego kąta.'}},
  hint=['Dla punktu $(x,y)$ na ramieniu kąta: $\\operatorname{tg}\\alpha=\\tfrac yx$, $\\cos\\beta=\\tfrac xr$, gdzie $r=\\sqrt{x^2+y^2}$.', 'Tangens ujemny oznacza kąt rozwarty, a dodatni cosinus kąt ostry.'],
  rozwiazanie='$\\operatorname{tg}\\alpha=\\tfrac yx=-\\tfrac23=\\tfrac2{-3}$: punkt $B=(-3,2)$. $\\cos\\beta=\\tfrac xr=\\tfrac1{\\sqrt{10}}$: $x=1$, $r=\\sqrt{10}$, więc $y=3$ i punkt $D=(1,3)$.')

t('17', 'wybor', 1, 'III', 'VII.2', 'Kąt $\\alpha$ jest ostry oraz $\\sin\\alpha=\\dfrac{\\sqrt5}3$.\n\n' + WYB + '\n\nTangens kąta $\\alpha$ jest równy',
  opcje={'A': '$\\dfrac{\\sqrt5}2$', 'B': '$\\dfrac23$', 'C': '$\\dfrac{2\\sqrt5}5$', 'D': '$\\dfrac{3\\sqrt5}5$'}, poprawna='A',
  bledy={'B': 'To cosinus kąta $\\alpha$.', 'C': 'To odwrotność tangensa: $\\tfrac2{\\sqrt5}=\\tfrac{2\\sqrt5}5$.', 'D': 'To odwrotność sinusa: $\\tfrac3{\\sqrt5}=\\tfrac{3\\sqrt5}5$.'},
  hint=['Oblicz cosinus z jedynki trygonometrycznej.', '$\\cos^2\\alpha=1-\\tfrac59=\\tfrac49$, a kąt jest ostry.'],
  rozwiazanie='$\\cos^2\\alpha=1-\\tfrac59=\\tfrac49$, a kąt jest ostry, więc $\\cos\\alpha=\\tfrac23$. $\\operatorname{tg}\\alpha=\\dfrac{\\sqrt5}3:\\dfrac23=\\dfrac{\\sqrt5}2$.')

t('18', 'wybor', 1, 'III', 'IX.1 IX.2', 'W kartezjańskim układzie współrzędnych $(x,y)$ dana jest prosta $l$ o równaniu $y=\\dfrac32x-\\dfrac{15}2$. Prosta $k$ jest prostopadła do prostej $l$ i przechodzi przez punkt $P=(6,0)$.\n\n' + WYB + '\n\nProsta $k$ ma równanie',
  opcje={'A': '$y=\\tfrac32x+6$', 'B': '$y=-\\tfrac23x+6$', 'C': '$y=\\tfrac32x-9$', 'D': '$y=-\\tfrac23x+4$'}, poprawna='D',
  bledy={'A': 'Ta prosta jest równoległa do $l$, a liczba $6$ to pierwsza współrzędna punktu $P$, nie wyraz wolny.', 'B': 'Dobry współczynnik kierunkowy, ale dla $x=6$ otrzymujemy $y=2$, a nie $0$.', 'C': 'Ta prosta przechodzi przez $P$, ale jest równoległa do $l$.'},
  hint=['Iloczyn współczynników kierunkowych prostych prostopadłych jest równy $-1$.', '$a=-\\tfrac23$; podstaw punkt $P$: $0=-\\tfrac23\\cdot6+b$.'],
  rozwiazanie='$a\\cdot\\tfrac32=-1$, więc $a=-\\tfrac23$. Z punktu $P$: $0=-\\tfrac23\\cdot6+b=-4+b$, $b=4$. Równanie: $y=-\\tfrac23x+4$.')

t('19', 'wybor', 1, 'III', 'IX.1', 'W kartezjańskim układzie współrzędnych $(x,y)$ dane są proste $k$ oraz $l$ o równaniach $$\\begin{aligned}&k\\colon\\ y=-\\tfrac12x-7\\\\&l\\colon\\ y=(2m-1)x+13\\end{aligned}$$\n\n' + WYB + '\n\nProste $k$ oraz $l$ są równoległe, gdy',
  opcje={'A': '$m=\\left(-\\tfrac12\\right)$', 'B': '$m=\\tfrac14$', 'C': '$m=\\tfrac32$', 'D': '$m=2$'}, poprawna='B',
  bledy={'A': 'To współczynnik kierunkowy prostej $k$. Trzeba rozwiązać równanie $2m-1=-\\tfrac12$.', 'C': 'Wtedy $2m-1=2$, a proste są prostopadłe.', 'D': 'Wtedy $2m-1=3$, a powinno być $-\\tfrac12$.'},
  hint=['Proste równoległe mają równe współczynniki kierunkowe.', '$2m-1=-\\tfrac12$.'],
  rozwiazanie='$2m-1=-\\tfrac12$, $2m=\\tfrac12$, $m=\\tfrac14$.')

t('20', 'wybor', 1, 'II', 'IX.4', 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest okrąg $\\mathcal O$ o środku w punkcie $S=(4,-2)$. Okrąg $\\mathcal O$ jest styczny do osi $Ox$ układu współrzędnych.\n\n' + WYB + '\n\nOkrąg $\\mathcal O$ jest określony równaniem', szerokie=1,
  opcje={'A': '$(x-4)^2+(y+2)^2=4$', 'B': '$(x-4)^2+(y+2)^2=2$', 'C': '$(x+4)^2+(y-2)^2=4$', 'D': '$(x+4)^2+(y-2)^2=2$'}, poprawna='A',
  bledy={'B': 'Po prawej stronie równania jest $r^2$, a nie $r$: $2^2=4$.', 'C': 'Środkiem tego okręgu jest $(-4,2)$; w nawiasach współrzędne środka odejmujemy.', 'D': 'Środkiem tego okręgu jest $(-4,2)$, a po prawej stronie powinno być $r^2=4$.'},
  hint=['Jaka jest odległość punktu $S$ od osi $Ox$?', '$r=2$; równanie okręgu to $(x-a)^2+(y-b)^2=r^2$.'],
  rozwiazanie='Okrąg jest styczny do osi $Ox$, więc jego promień to odległość punktu $S$ od tej osi: $r=|-2|=2$. Równanie: $(x-4)^2+(y+2)^2=4$.')

t('21', 'wybor', 1, 'III', 'IX.3', 'W kartezjańskim układzie współrzędnych $(x,y)$ punkty $K=(-7,-2)$ oraz $L=(-1,4)$ są wierzchołkami trójkąta równobocznego $KLM$.\n\n' + WYB + '\n\nPole trójkąta $KLM$ jest równe',
  opcje={'A': '$17\\sqrt2$', 'B': '$17\\sqrt3$', 'C': '$18\\sqrt2$', 'D': '$18\\sqrt3$'}, poprawna='D',
  bledy={'A': 'We wzorze na pole trójkąta równobocznego jest $\\sqrt3$, a $|KL|^2=6^2+6^2=72$.', 'B': 'Sprawdź kwadrat boku: $6^2+6^2=72$, a $72:4=18$.', 'C': 'We wzorze na pole trójkąta równobocznego jest $\\sqrt3$, a nie $\\sqrt2$.'},
  hint=['Pole trójkąta równobocznego: $\\tfrac{a^2\\sqrt3}4$. Wystarczy znać $a^2$.', '$|KL|^2=(-1+7)^2+(4+2)^2$.'],
  rozwiazanie='$|KL|^2=6^2+6^2=72$. Pole: $\\dfrac{72\\sqrt3}4=18\\sqrt3$.')

t('22', 'wybor', 1, 'IV', 'VIII.5', 'Punkty $A$, $B$ oraz $C$ leżą na okręgu o środku w punkcie $O$. Prosta $k$ jest styczna do tego okręgu w punkcie $A$ i tworzy z cięciwą $AB$ kąt o mierze $32^\\circ$. Ponadto odcinek $AC$ jest średnicą tego okręgu (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta rozwartego $BOC$ jest równa', rysunek=fig22(),
  opcje={'A': '$148^\\circ$', 'B': '$116^\\circ$', 'C': '$154^\\circ$', 'D': '$122^\\circ$'}, poprawna='B',
  bledy={'A': 'To $180^\\circ-32^\\circ$; kąt $AOB$ ma jednak $64^\\circ$, a nie $32^\\circ$.', 'C': 'Sprawdź rachunek: kąt $OAB$ ma $58^\\circ$, a $2\\cdot58^\\circ=116^\\circ$.', 'D': 'To $32^\\circ+90^\\circ$; policz najpierw kąty trójkąta $OAB$.'},
  hint=['Promień $OA$ jest prostopadły do stycznej $k$. Jaką miarę ma kąt $OAB$?', '$|\\sphericalangle OAB|=58^\\circ$; kąt $BOC$ jest środkowy i oparty na tym samym łuku co kąt wpisany $BAC$.'],
  rozwiazanie='$OA\\perp k$, więc $|\\sphericalangle BAC|=90^\\circ-32^\\circ=58^\\circ$. Kąt środkowy $BOC$ jest oparty na tym samym łuku co kąt wpisany $BAC$, więc ma miarę $2\\cdot58^\\circ=116^\\circ$.')

t('23', 'wybor', 1, 'II', 'VIII.4 VII.4', 'W rombie $ABCD$ dłuższa przekątna $AC$ ma długość $12$ i tworzy z bokiem $AB$ kąt o mierze $30^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nPole rombu $ABCD$ jest równe', rysunek=fig23(),
  opcje={'A': '$24$', 'B': '$36$', 'C': '$24\\sqrt3$', 'D': '$36\\sqrt2$'}, poprawna='C',
  bledy={'A': 'Zgubiony czynnik $\\sqrt3$: połowa krótszej przekątnej to $6\\operatorname{tg}30^\\circ=2\\sqrt3$.', 'B': 'Połowa krótszej przekątnej to $6\\operatorname{tg}30^\\circ=2\\sqrt3$, a nie $3$.', 'D': 'W kącie $30^\\circ$ pojawia się $\\sqrt3$; $\\sqrt2$ wiąże się z kątem $45^\\circ$.'},
  hint=['Przekątne rombu są prostopadłe i dzielą się na połowy. Rozważ jeden z czterech trójkątów prostokątnych.', 'Połowa krótszej przekątnej: $6\\cdot\\operatorname{tg}30^\\circ=2\\sqrt3$.'],
  rozwiazanie='Połowa krótszej przekątnej: $6\\operatorname{tg}30^\\circ=2\\sqrt3$, więc $|BD|=4\\sqrt3$. Pole: $\\tfrac12\\cdot12\\cdot4\\sqrt3=24\\sqrt3$.')

t('24', 'otwarte', 2, 'IV', 'VIII.8 VIII.5', 'Dany jest okrąg $\\mathcal O$ o środku w punkcie $S$. Średnica $AB$ tego okręgu przecina cięciwę $CD$ w punkcie $P$ (zobacz rysunek). Ponadto: $|PB|=4$, $|PC|=8$ oraz $|PD|=5$.\n\n**Oblicz promień okręgu $\\mathcal O$. Zapisz obliczenia.**', rysunek=fig24(),
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $r=7$.'},
           {'pkt': 1, 'kryterium': 'Wykazanie podobieństwa trójkątów $APC$ i $DPB$ (albo $APD$ i $CPB$) lub zapis równości $|PA|\\cdot|PB|=|PC|\\cdot|PD|$.'}],
  hint=['Narysuj odcinki $AC$ i $BD$. Trójkąty $APC$ i $DPB$ mają równe kąty przy wierzchołku $P$. A pozostałe?', 'Z podobieństwa: $\\dfrac{|PA|}{|PD|}=\\dfrac{|PC|}{|PB|}$.'],
  rozwiazanie='Kąty $CAB$ i $CDB$ są wpisane i oparte na tym samym łuku $BC$, a kąty $APC$ i $DPB$ są wierzchołkowe, więc trójkąty $APC$ i $DPB$ są podobne. Stąd $\\dfrac{|PA|}{|PD|}=\\dfrac{|PC|}{|PB|}$, czyli $|PA|=\\dfrac{5\\cdot8}4=10$. Średnica: $|AB|=10+4=14$, więc $r=7$.')

t('25', 'wybor', 1, 'IV', 'X.1', 'Dany jest sześcian $ABCDEFGH$ o krawędzi długości $5$. Wewnątrz sześcianu znajduje się punkt $P$ (zobacz rysunek).\n\n' + WYB + '\n\nSuma odległości punktu $P$ od wszystkich ścian sześcianu $ABCDEFGH$ jest równa', rysunek=fig25(),
  opcje={'A': '$15$', 'B': '$20$', 'C': '$25$', 'D': '$30$'}, poprawna='A',
  bledy={'B': 'Sześcian ma trzy pary równoległych ścian, więc składników równych $5$ jest trzy, a nie cztery.', 'C': 'Składników równych $5$ jest tyle, ile par równoległych ścian, czyli trzy.', 'D': 'Pomnożona liczba ścian przez krawędź. Na każdą parę równoległych ścian przypada łącznie $5$.'},
  hint=['Rozważ dwie równoległe ściany, na przykład dolną i górną.', 'Suma odległości punktu $P$ od dwóch równoległych ścian jest równa krawędzi sześcianu.'],
  rozwiazanie='Suma odległości punktu $P$ od dwóch równoległych ścian jest równa odległości między nimi, czyli $5$. Par równoległych ścian jest trzy, więc szukana suma to $3\\cdot5=15$.')

t('26', 'otwarte', 3, 'III', 'X.2 X.5', 'Objętość ostrosłupa prawidłowego czworokątnego jest równa $384$. Wysokość ściany bocznej tego ostrosłupa tworzy z płaszczyzną podstawy kąt o mierze $\\alpha$ taki, że $\\operatorname{tg}\\alpha=\\dfrac43$ (zobacz rysunek).\n\n**Oblicz wysokość ściany bocznej tego ostrosłupa. Zapisz obliczenia.**', rysunek=fig26(),
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $h_b=10$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie krawędzi podstawy $a=12$ albo wysokości ostrosłupa $H=8$, albo współczynnika proporcjonalności $x=2$.'},
           {'pkt': 1, 'kryterium': 'Dwa równania z niewiadomymi $a$ i $H$: $\\dfrac{H}{\\frac12a}=\\dfrac43$ oraz $\\tfrac13a^2H=384$, albo oznaczenia $\\tfrac12a=3x$, $H=4x$ z równaniem $\\tfrac13(6x)^2\\cdot4x=384$.'}],
  hint=['W trójkącie prostokątnym z kątem $\\alpha$ przyprostokątnymi są $H$ i $\\tfrac a2$. Ich stosunek to $\\tfrac43$, więc oznacz $H=4x$, $\\tfrac a2=3x$.', '$\\tfrac13\\cdot(6x)^2\\cdot4x=384$, czyli $48x^3=384$.'],
  rozwiazanie='Oznaczmy $H=4x$, $\\tfrac a2=3x$ ($x>0$), bo $\\operatorname{tg}\\alpha=\\tfrac{H}{a/2}=\\tfrac43$. Wtedy $a=6x$ i $\\tfrac13(6x)^2\\cdot4x=384$, $48x^3=384$, $x^3=8$, $x=2$. Zatem $H=8$, $\\tfrac a2=6$ i $h_b=\\sqrt{8^2+6^2}=10$.')

t('27', 'otwarte', 2, 'III', 'XI.2 VI.7', 'E-dowód ma zapisany na pierwszej stronie specjalny sześciocyfrowy numer CAN, który zabezpiecza go przed odczytaniem danych przez osoby nieuprawnione.\n\n**Oblicz, ile jest wszystkich sześciocyfrowych numerów CAN o różnych cyfrach, spełniających warunek: trzy pierwsze cyfry są kolejnymi wyrazami ciągu arytmetycznego o różnicy $(-3)$. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $840$.'},
           {'pkt': 1, 'kryterium': 'Wypisanie czterech początków numeru: $(9,6,3)$, $(8,5,2)$, $(7,4,1)$, $(6,3,0)$, albo liczba możliwości wyboru trzech ostatnich cyfr: $7\\cdot6\\cdot5$.'}],
  uwagi=['Sam wynik $840$, bez obliczeń, daje $1$ pkt.', 'Pominięcie cyfry $0$ (konsekwentne) daje najwyżej $1$ pkt.'],
  hint=['Wypisz trójki cyfr, w których każda następna jest o $3$ mniejsza od poprzedniej. Pamiętaj o zerze.', 'Są $4$ takie trójki. Na kolejne miejsca zostaje $7$, $6$ i $5$ cyfr.'],
  rozwiazanie='Trzy pierwsze cyfry to $963$, $852$, $741$ albo $630$ – $4$ możliwości. Pozostałe trzy cyfry wybieramy spośród $7$ niewykorzystanych: $7\\cdot6\\cdot5=210$ możliwości. Razem $4\\cdot210=840$.')

t('28', 'wybor', 1, 'III', 'XII.1', 'Doświadczenie losowe polega na dwukrotnym rzucie symetryczną sześcienną kostką do gry, która na każdej ściance ma inną liczbę oczek – od jednego oczka do sześciu oczek.\n\n' + WYB + '\n\nPrawdopodobieństwo zdarzenia polegającego na tym, że iloczyn liczb wyrzuconych oczek jest liczbą nieparzystą, jest równe',
  opcje={'A': '$\\tfrac12$', 'B': '$\\tfrac15$', 'C': '$\\tfrac14$', 'D': '$\\tfrac34$'}, poprawna='C',
  bledy={'A': 'Iloczyn jest nieparzysty tylko wtedy, gdy oba czynniki są nieparzyste, a to zdarza się rzadziej niż w połowie przypadków.', 'B': 'Wszystkich par jest $36$, a sprzyjających $9$.', 'D': 'To prawdopodobieństwo, że iloczyn jest parzysty.'},
  hint=['Kiedy iloczyn dwóch liczb naturalnych jest nieparzysty?', 'W obu rzutach musi wypaść $1$, $3$ albo $5$: $3\\cdot3$ par.'],
  rozwiazanie='$|\\Omega|=36$. Iloczyn jest nieparzysty, gdy obie liczby są nieparzyste: $3\\cdot3=9$ par. $P=\\tfrac9{36}=\\tfrac14$.')

JB = dict(zip(range(17, 24), (2, 6, 8, 17, 11, 3, 3)))
F29 = bar_chart(list(JB.values()), [str(k) for k in JB], 18, 'masa jabłka (w dag)', 'liczba|jabłek', h=330)
W29 = 'W hurtowni owoców wyselekcjonowane jabłko spełnia normę jakości, gdy jego masa (po zaokrągleniu do pełnych dekagramów) mieści się w przedziale $[19\\ \\mathrm{dag},\\ 21\\ \\mathrm{dag}]$. Pobrano próbę kontrolną liczącą $50$ jabłek i następnie zważono każde z nich. Na wykresie słupkowym przedstawiono rozkład masy jabłek w badanej próbie. Na osi poziomej podano – wyrażoną w dekagramach – masę jabłka (w zaokrągleniu do pełnych dekagramów), a na osi pionowej przedstawiono liczbę jabłek o określonej masie.'
t('29.1', 'wybor', 1, 'II', 'XII.1', 'Spośród $50$ zważonych jabłek z pobranej próby kontrolnej losujemy jedno jabłko.\n\n' + WYB + '\n\nPrawdopodobieństwo zdarzenia polegającego na tym, że wylosowane jabłko spełnia normę jakości, jest równe', wstep=W29, rysunek=F29,
  opcje={'A': '$\\tfrac37$', 'B': '$\\tfrac57$', 'C': '$\\tfrac{18}{25}$', 'D': '$\\tfrac9{10}$'}, poprawna='C',
  bledy={'A': 'Policzone słupki ($3$ z $7$), a nie jabłka.', 'B': 'Liczba jabłek w próbie to $50$, a nie $7$; słupki mają różne wysokości.', 'D': 'Sprawdź sumę: jabłek o masie $19$, $20$ i $21$ dag jest $8+17+11=36$.'},
  hint=['Odczytaj, ile jabłek ma masę $19$, $20$ i $21$ dag.', '$8+17+11=36$ jabłek z $50$.'],
  rozwiazanie='Normę spełnia $8+17+11=36$ jabłek z $50$, więc $P=\\tfrac{36}{50}=\\tfrac{18}{25}$.')

t('29.2', 'krotka', 1, 'II', 'XII.2', '**Dokończ zdanie tak, aby było prawdziwe. Wybierz odpowiedź A albo B oraz jej uzasadnienie 1., 2. albo 3.**\n\nDominanta masy $50$ zważonych jabłek (w zaokrągleniu do pełnych dekagramów) z pobranej próby kontrolnej jest równa\n\n**A.** $20$ dag, **B.** $23$ dag,\n\nponieważ\n\n**1.** ta masa jest największa w tej próbie.\n\n**2.** iloczyn tej masy i liczby jabłek o takiej masie jest największy w tej próbie.\n\n**3.** ta masa występuje najliczniej w tej próbie.', wstep=W29, rysunek=F29,
  luki=[luka('Litera (A albo B):', 'A', 'A', 'a'), luka('Numer (1, 2 albo 3):', '3', '3', '3.')],
  schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: A3.'}],
  bledy_luk={'1': {'B': 'To największa masa w próbie, ale mają ją tylko $3$ jabłka.'},
             '2': {'1': 'Dominanta to wartość najczęstsza; nie musi być największa.', '2': 'Definicja dominanty nie używa iloczynu; liczy się tylko to, jak często wartość występuje.'}},
  hint=['Dominanta to wartość, która występuje najczęściej.', 'Który słupek jest najwyższy?'],
  rozwiazanie='Najwyższy słupek odpowiada masie $20$ dag ($17$ jabłek), więc dominanta jest równa $20$ dag – ta masa występuje najliczniej. Odpowiedź A3.')

t('30', 'otwarte', 4, 'III', 'XIII', 'Zgodnie z założeniem architekta okno na poddaszu ma mieć kształt trapezu równoramiennego, który nie jest równoległobokiem. Dłuższa podstawa trapezu ma mieć długość $12$ dm, a suma długości krótszej podstawy i wysokości tego trapezu ma być równa $18$ dm.\n\n**Oblicz, jaką długość powinna mieć krótsza podstawa tego trapezu, tak aby pole powierzchni okna było największe. Oblicz to pole. Zapisz obliczenia.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i oba wyniki: $b=3$ dm, $P=112{,}5$ dm².'},
           {'pkt': 3, 'kryterium': 'Wzór funkcji pola jednej zmiennej i pierwsza współrzędna wierzchołka: $b=3$ (albo $h=15$).'},
           {'pkt': 2, 'kryterium': 'Wzór funkcji pola jednej zmiennej: $P(b)=\\tfrac12(12+b)(18-b)$ albo $P(h)=\\tfrac12(30-h)h$.'},
           {'pkt': 1, 'kryterium': 'Związek $b+h=18$ oraz wzór na pole z dwiema zmiennymi: $P=\\tfrac12(12+b)h$.'}],
  uwagi=['Porównanie pól dla kilku wybranych wymiarów, bez wzoru funkcji, daje $0$ pkt.'],
  hint=['Oznacz krótszą podstawę przez $b$. Wtedy wysokość jest równa $18-b$. Jak zapisać pole trapezu?', '$P(b)=\\tfrac12(12+b)(18-b)$ dla $b\\in(0,12)$. Miejsca zerowe tego wzoru to $-12$ i $18$.'],
  rozwiazanie='$h=18-b$, $b\\in(0,12)$. $P(b)=\\tfrac12(12+b)(18-b)$. Parabola ma ramiona skierowane w dół, a jej wierzchołek leży w $p=\\tfrac{-12+18}2=3\\in(0,12)$. $P(3)=\\tfrac12\\cdot15\\cdot15=112{,}5$. Krótsza podstawa powinna mieć $3$ dm, a pole okna będzie wtedy równe $112{,}5$ dm².')


# ---------- sprawdzenie wyników (klucz CKE) ----------
K = {z['nr']: z for z in A.T}
KLUCZ = dict(zip('1 2 3 4 6 7 8 10 11.1 11.4 12 13 14 15 17 18 19 20 21 22 23 25 28 29.1'.split(), 'C D B A C C D PF C B D A PF A A D B A D B C A C C'.split()))
for nr, p in KLUCZ.items(): assert K[nr]['poprawna'] == p, nr
assert sum(z['pkt'] for z in A.T) == 46 and len(A.T) == 34, (sum(z['pkt'] for z in A.T), len(A.T))
R = [Fr(i, 6) for i in range(-60, 61)]
assert abs((3 ** -2.4 * 3 ** .4) ** .5 - 1 / 3) < 1e-12 and Fr(96, 3) == 2 ** 5 and Fr('1.05') ** 2 * 4400 == 4851
assert Fr('1.05') ** 2 * 4300 == Fr('4740.75') and Fr('1.05') ** 2 * 4500 == Fr('4961.25') and Fr('1.05') ** 2 * 4600 == Fr('5071.5')
assert all((abs(x - 2) < 5) == (-3 < x < 7) for x in R)
assert all((3 * n * n + 4 * n + 1) % 4 == 0 and 3 * n * n + 4 * n + 1 == (3 * n + 1) * (n + 1) for n in range(-99, 100, 2)) and all(3 * (2 * k + 1) ** 2 + 4 * (2 * k + 1) + 1 == 4 * (3 * k * k + 5 * k + 2) for k in range(-20, 20))
assert [(x, y) for x, y in ((1, 2), (0, -3), (-2, 1), (-1, -1)) if x - 3 * y + 5 == 0 == 2 * x + y + 3] == [(-2, 1)]
assert all((x + 3) / (x * x + 4 * x + 4) * (x * x + 2 * x) / (2 * x + 6) == x / (2 * x + 4) for x in R if x not in (-3, -2))
W = lambda x, k=3: -3 * x ** 3 - x ** 2 + k * x + 1
assert W(-1) == 0 and W(1, 3) == 0 and W(-1, 0) == 3
assert all(abs(2 * x ** 3 + 3 * x ** 2 - 10 * x - 15) < 1e-9 for x in (-1.5, math.sqrt(5), -math.sqrt(5)))
assert Fr(-1, 6) * 4 + Fr(2, 3) == 0
assert F(4) == -2 and F(2) == F(6) == 0 and F(0) == 6 and all((F(x) < 0) == (2 < x < 6) for x in R)
W113 = dict(A=lambda x: Fr(1, 2) * (x - 2) * (x - 6), B=lambda x: Fr(1, 2) * (x - 4) ** 2 - 2, C=lambda x: 2 * (x - 2) * (x - 6), D=lambda x: Fr(1, 2) * (x + 4) ** 2 - 2, E=lambda x: 2 * (x + 2) * (x + 6), F=lambda x: 2 * (x + 4) ** 2 - 2)
assert [n for n, h in W113.items() if all(h(x) == F(x) for x in R)] == ['A', 'B'] and [n for n, h in G114.items() if all(h(x) == F(x + 1) for x in R)] == ['B']
assert 78 / 2 + 22 == 61 and 9 + 3 * 5 == 24 and sum(-1 + 5 * i for i in range(6)) == 69
S = lambda n: 4 * (2 ** n - 1); assert S(1) == 4 and S(2) - S(1) == 8
assert (1 - 2 * -1) * 48 == 12 ** 2
assert [n for n, (x, y) in K16.items() if Fr(y, x) == Fr(-2, 3)] == ['B'] and [n for n, (x, y) in K16.items() if abs(x / math.hypot(x, y) - 1 / math.sqrt(10)) < 1e-12] == ['D']
assert abs(math.tan(math.asin(math.sqrt(5) / 3)) - math.sqrt(5) / 2) < 1e-12
assert Fr(-2, 3) * Fr(3, 2) == -1 and Fr(-2, 3) * 6 + 4 == 0 and 2 * Fr(1, 4) - 1 == Fr(-1, 2)
assert (-1 + 7) ** 2 + (4 + 2) ** 2 == 72 and 72 / 4 == 18 and 2 * (90 - 32) == 116
assert abs(12 * 2 * 6 * math.tan(math.pi / 6) / 2 - 24 * math.sqrt(3)) < 1e-9 and (Fr(5 * 8, 4) + 4) / 2 == 7
assert Fr(1, 3) * 12 ** 2 * 8 == 384 and Fr(8, 6) == Fr(4, 3) and math.hypot(8, 6) == 10
assert sum(p[0] - p[1] == 3 == p[1] - p[2] for p in permutations(range(10), 6)) == 840
assert Fr(sum(a * b % 2 for a, b in product(range(1, 7), repeat=2)), 36) == Fr(1, 4)
assert sum(JB.values()) == 50 and Fr(JB[19] + JB[20] + JB[21], 50) == Fr(18, 25) and max(JB, key=JB.get) == 20
P30 = lambda b: Fr(1, 2) * (12 + b) * (18 - b); assert max((P30(Fr(i, 10)), Fr(i, 10)) for i in range(1, 120)) == (Fr(225, 2), 3)

A.zapisz()
