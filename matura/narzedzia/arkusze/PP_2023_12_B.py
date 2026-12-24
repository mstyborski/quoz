#!/usr/bin/env python3
"""Bliźniaki do arkusza PP-2023-12. Treść autorska Q Matury; dopisuje zadania do matura/data/arkusze/PP-2023-12.json."""
import math
from fractions import Fraction as Fr
from itertools import permutations, product
from wspolne import Blizniaki, luka, WYB, PF
from rysunki import Svg, Graph, SHADE, INK, arrow_defs, bar_chart

A = Blizniaki('PP-2023-12', 'matura PP, grudzień 2023', dop='matury PP, grudzień 2023')
tw = A.tw


# ---------- rysunki ----------
def fig4():
    s = Svg(280, 56); y, a, b = 32, 80, 200
    s.add(arrow_defs()); s.add(f'<rect x="{a}" y="{y - 14}" width="{b - a}" height="14" fill="{SHADE}"/>')
    s.line((a, y - 14), (b, y - 14), w=1.1); s.line((a, y - 14), (a, y), w=1.1); s.line((b, y - 14), (b, y), w=1.1)
    s.add(f'<line x1="8" y1="{y}" x2="266" y2="{y}" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/>')
    s.dot((a, y), True); s.dot((b, y), True)
    s.text((a, y + 18), '−6', italic=False); s.text((b, y + 18), '2', italic=False); s.text((262, y + 18), 'x')
    return s.svg()


F = lambda x: -(x - 1) ** 2 + 4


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
    g = Graph(-4, 6, -5, 6, u=24, size=12, labels=False); podpisy(g); par(g, F); g.text(g.P(4.3, 3.3), 'y = f(x)', size=14)
    return g.svg()


G114 = {'A': lambda x: F(x + 1), 'B': lambda x: F(x) + 1, 'C': lambda x: F(x - 1), 'D': lambda x: F(x) - 1}


def fig114(fn):
    g = Graph(-4, 6, -5, 6, u=12, pad=18, size=13, labels=False); podpisy(g, 2); par(g, fn)
    return g.svg()


K16 = {'A': (-1, 2), 'B': (2, 1), 'C': (-2, 1), 'D': (3, 2), 'E': (2, 3), 'F': (-2, 3)}


def fig16():
    pw, ph = 178, 146; s = Svg(2 * pw, 3 * ph)
    for i, (n, (x, y)) in enumerate(K16.items()):
        g = Graph(-3, 3, -1, 3, u=21, pad=20, size=11, labels=False); O = g.P(0, 0)
        for k in (-3, -2, -1, 1, 2, 3): g.text((g.P(k, 0)[0], O[1] + 13), ('−' if k < 0 else '') + str(abs(k)), italic=False)
        for k in (1, 2, 3): g.text((O[0] - 5 if x > 0 else O[0] + 5, g.P(0, k)[1] + 4), str(k), italic=False, anchor='end' if x > 0 else 'start')
        g.angle(O, g.P(2, 0), g.P(x, y), r=15); g.seg((0, 0), (x * 1.08, y * 1.08), w=1.8); g.seg((0, 0), (3, 0), w=1.8); g.pt((x, y))
        g.text((g.P(x, y)[0] + (11 if n == 'E' else -11 if x < 0 else 0), g.P(x, y)[1] + (4 if n in 'EF' else -7)), n, size=13)
        X, Y = (i % 2) * pw + 8, (i // 2) * ph + 6
        s.add(f'<svg x="{X}" y="{Y}" width="{g.w}" height="{g.h}" viewBox="0 0 {g.w} {g.h}" font-size="11">' + ''.join(g.el) + '</svg>')
        s.text((X + 4, Y + 10), n + '.', italic=False, bold=True, size=14)
    return s.svg()


def fig22():
    s = Svg(290, 270); c, r = (140, 125), 98
    P = lambda d: (c[0] + r * math.cos(math.radians(d)), c[1] - r * math.sin(math.radians(d)))
    A_, C, B = P(270), P(90), P(-8)      # cięciwa AB tworzy ze styczną kąt 41°
    s.angle(c, B, C, r=26); s.angle(A_, (A_[0] + 50, A_[1]), B, r=42, label='41°', lr=30); s.circle(c, r)
    s.line((18, A_[1]), (276, A_[1])); s.poly([A_, B, C]); s.line(c, B); s.dot(c, r=2.4)
    s.text((26, A_[1] - 8), 'k'); s.text((A_[0], A_[1] + 19), 'A'); s.text((B[0] + 12, B[1] + 5), 'B'); s.text((C[0], C[1] - 8), 'C'); s.text((c[0] - 13, c[1] + 5), 'O')
    return s.svg()


def fig23():
    a = 135; s = Svg(270, 170); A_ = (24, 144); B = (A_[0] + a, 144); D = (A_[0] + a / 2, 144 - a * math.sqrt(3) / 2); C = (D[0] + a, D[1])
    s.angle(A_, B, C, r=44, label='30°', lr=30); s.poly([A_, B, C, D]); s.line(A_, C)
    s.text((A_[0] - 10, A_[1] + 14), 'A'); s.text((B[0] + 4, B[1] + 17), 'B'); s.text((C[0] + 12, C[1] - 3), 'C'); s.text((D[0] - 8, D[1] - 6), 'D')
    s.text(((A_[0] + C[0]) / 2 - 6, (A_[1] + C[1]) / 2 - 7), '18', italic=False)
    return s.svg()


def fig24():
    u, c = 98 / 9, (125, 125); r = 9 * u; kt = math.radians(65)
    e = (math.cos(kt), -math.sin(kt)); B = (c[0] + r * e[0], c[1] + r * e[1]); A_ = (c[0] - r * e[0], c[1] - r * e[1]); Pp = (c[0] + 6 * u * e[0], c[1] + 6 * u * e[1])
    # kąt φ między SP a PD: z tw. cosinusów |SD| = 9 przy |SP| = 6, |PD| = 5
    cs = (81 - 36 - 25) / 60; f0 = math.atan2(e[1], e[0]) - math.acos(cs); d = (math.cos(f0), math.sin(f0))
    D = (Pp[0] + 5 * u * d[0], Pp[1] + 5 * u * d[1]); C = (Pp[0] - 9 * u * d[0], Pp[1] - 9 * u * d[1])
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
    s.dot((98, 94), r=2.4); s.text((97, 111), 'P'); s.text((G[0] + 11, (G[1] + C[1]) / 2 + 5), '8', italic=False)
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
tw('1', 1, WYB + '\n\nLiczba $\\left(7^{-2{,}6}\\cdot7^{\\frac35}\\right)^{\\frac12}$ jest równa',
   opcje={'A': '$\\dfrac17$', 'B': '$\\dfrac{\\sqrt7}7$', 'C': '$\\sqrt7$', 'D': '$0{,}14$'}, poprawna='A',
   bledy={'B': 'To $7^{-\\frac12}$, a po pomnożeniu wykładnika $-2$ przez $\\tfrac12$ otrzymujemy $-1$.', 'C': 'To $7^{\\frac12}$. Sprawdź sumę wykładników: $-2{,}6+0{,}6=-2$.', 'D': '$7^{-1}=\\tfrac17=0{,}142857\\ldots$, a więc $0{,}14$ to tylko przybliżenie.'},
   hint=['Zamień $\\tfrac35$ na ułamek dziesiętny i dodaj wykładniki.', 'W nawiasie jest $7^{-2}$. Potęgę potęgi obliczamy, mnożąc wykładniki.'],
   rozwiazanie='$\\left(7^{-2{,}6}\\cdot7^{0{,}6}\\right)^{\\frac12}=\\left(7^{-2}\\right)^{\\frac12}=7^{-1}=\\dfrac17$.')

tw('2', 1, WYB + '\n\nLiczba $\\log_3162-\\log_32$ jest równa',
   opcje={'A': '$\\log_3160$', 'B': '$4$', 'C': '$\\log_380$', 'D': '$3$'}, poprawna='B',
   bledy={'A': 'Odjęte liczby logarytmowane: różnica logarytmów to logarytm ilorazu.', 'C': 'Błąd rachunku: $162:2=81$.', 'D': '$3^3=27$, a potrzebujemy $81$.'},
   hint=['Oba logarytmy mają podstawę $3$, więc ich różnicę można zapisać jako jeden logarytm.', '$\\log_3\\tfrac{162}2=\\log_381$. Którą potęgą trójki jest $81$?'],
   rozwiazanie='$\\log_3162-\\log_32=\\log_3\\dfrac{162}2=\\log_381=4$, bo $3^4=81$.')

tw('3', 1, 'Pani Ewa wpłaciła do banku pewną kwotę na lokatę dwuletnią. Po każdym rocznym okresie oszczędzania bank doliczał odsetki w wysokości $4\\%$ od kwoty bieżącego kapitału znajdującego się na lokacie. Po dwóch latach oszczędzania pani Ewa odebrała z tego banku wraz z odsetkami kwotę $8112$ zł (bez uwzględnienia podatków).\n\n' + WYB + '\n\nKwota wpłacona przez panią Ewę na tę lokatę była równa',
   opcje={'A': '$7300$ zł', 'B': '$7400$ zł', 'C': '$7500$ zł', 'D': '$7600$ zł'}, poprawna='C',
   bledy={'A': 'Z kwoty $7300$ zł po dwóch latach byłoby $7300\\cdot1{,}04^2=7895{,}68$ zł.', 'B': 'Z kwoty $7400$ zł po dwóch latach byłoby $7400\\cdot1{,}04^2=8003{,}84$ zł.', 'D': 'Kwota $7600$ zł po jednym roku wzrosłaby do $7904$ zł, a po dwóch latach do $8220{,}16$ zł.'},
   hint=['Przez jaką liczbę mnoży się kapitał po każdym roku?', 'Jeśli $K$ to kwota wpłacona, to $1{,}04^2\\cdot K=8112$. Oblicz najpierw $1{,}04^2$.'],
   rozwiazanie='$K\\cdot1{,}04^2=8112$, $1{,}0816K=8112$, $K=7500$. Sprawdzenie: $7500\\to7800\\to8112$.')

tw('4', 1, 'Na osi liczbowej zaznaczono przedział.\n\n' + WYB + '\n\nZbiór zaznaczony na osi jest zbiorem wszystkich rozwiązań nierówności', rysunek=fig4(),
   opcje={'A': '$|x+2|>4$', 'B': '$|x-2|<4$', 'C': '$|x+4|<2$', 'D': '$|x+2|<4$'}, poprawna='D',
   bledy={'A': 'Ta nierówność opisuje liczby na zewnątrz przedziału, a zaznaczono liczby między $-6$ a $2$.', 'B': 'To przedział $(-2,6)$: jego środkiem jest $2$, a nie $-2$.', 'C': 'Zamienione liczby: środkiem przedziału jest $-2$, a połową jego długości $4$.'},
   hint=['Znajdź środek przedziału, czyli średnią jego końców.', 'Środek to $-2$. Odległość liczby $x$ od $-2$ zapisujemy jako $|x+2|$.'],
   rozwiazanie='Środek przedziału $(-6,2)$ to $\\tfrac{-6+2}2=-2$, a odległość do każdego z końców jest równa $4$. Zaznaczono liczby odległe od $-2$ o mniej niż $4$: $|x+2|<4$.')

tw('5', 2, '**Wykaż, że dla każdej liczby całkowitej nieparzystej $n$ liczba $5n^2+6n+1$ jest podzielna przez $4$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie: podstawienie $n=2k+1$ i postać $4(5k^2+8k+3)$ z uwagą, że $k$ jest liczbą całkowitą; albo postać $(5n+1)(n+1)$ i uzasadnienie, że jest to iloczyn dwóch liczb parzystych.'},
            {'pkt': 1, 'kryterium': 'Podstawienie $n=2k+1$ i zapis $5(4k^2+4k+1)+6(2k+1)+1$ albo postać iloczynowa $(5n+1)(n+1)$ bez dokończenia dowodu.'}],
   uwagi=['Sprawdzenie tezy tylko dla wybranych $n$ daje $0$ pkt.'],
   hint=['Zapisz $n$ w postaci, która pokazuje, że jest liczbą nieparzystą.', 'Druga droga: $5n^2+6n+1=(5n+1)(n+1)$. Zbadaj parzystość obu czynników.'],
   rozwiazanie='Niech $n=2k+1$, gdzie $k$ jest liczbą całkowitą. Wtedy $5n^2+6n+1=5(4k^2+4k+1)+6(2k+1)+1=20k^2+32k+12=4(5k^2+8k+3)$. Liczba $5k^2+8k+3$ jest całkowita, więc $5n^2+6n+1$ jest podzielne przez $4$.')

tw('6', 1, 'Dany jest układ równań $$\\begin{cases}x+2y-1=0\\\\3x-y-10=0\\end{cases}$$\n\n' + WYB + '\n\nRozwiązaniem tego układu równań jest para liczb', szerokie=1,
   opcje={'A': '$x=1$ i $y=0$', 'B': '$x=3$ i $y=-1$', 'C': '$x=2$ i $y=-4$', 'D': '$x=4$ i $y=2$'}, poprawna='B',
   bledy={'A': 'Ta para spełnia tylko pierwsze równanie: $3\\cdot1-0-10=-7\\ne0$.', 'C': 'Ta para spełnia tylko drugie równanie: $2-8-1=-7\\ne0$.', 'D': 'Ta para spełnia tylko drugie równanie: $4+4-1=7\\ne0$.'},
   hint=['Z pierwszego równania łatwo wyznaczyć $x$.', '$x=1-2y$, więc $3(1-2y)-y-10=0$.'],
   rozwiazanie='$x=1-2y$. Po podstawieniu: $3-6y-y-10=0$, $-7y=7$, $y=-1$. Wtedy $x=1+2=3$.')

tw('7', 1, WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od $3$ i $4$ wartość wyrażenia $$\\frac{x-4}{x^2-6x+9}\\cdot\\frac{x^2-3x}{3x-12}$$ jest równa wartości wyrażenia',
   opcje={'A': '$\\dfrac x{3x-9}$', 'B': '$\\dfrac x3$', 'C': '$\\dfrac x{3x-3}$', 'D': '$\\dfrac x{x-3}$'}, poprawna='A',
   bledy={'B': 'W mianowniku $(x-3)^2$ po skróceniu zostaje jeszcze jeden czynnik $x-3$.', 'C': 'Błąd przy mnożeniu nawiasu: $3(x-3)=3x-9$.', 'D': 'Zgubiony czynnik $3$: $3x-12=3(x-4)$.'},
   hint=['Mianownik pierwszego ułamka jest kwadratem różnicy. Z pozostałych wyrażeń wyłącz wspólne czynniki.', '$\\dfrac{x-4}{(x-3)^2}\\cdot\\dfrac{x(x-3)}{3(x-4)}$ – które czynniki się skrócą?'],
   rozwiazanie='$\\dfrac{x-4}{(x-3)^2}\\cdot\\dfrac{x(x-3)}{3(x-4)}=\\dfrac x{3(x-3)}=\\dfrac x{3x-9}$.')

tw('8', 1, 'Dany jest wielomian $W(x)=2x^3-3x^2+kx+6$, gdzie $k$ jest pewną liczbą rzeczywistą. Wiadomo, że wielomian $W$ można zapisać w postaci $W(x)=(x-2)\\cdot Q(x)$ dla pewnego wielomianu $Q$.\n\n' + WYB + '\n\nLiczba $k$ jest równa',
   opcje={'A': '$(-11)$', 'B': '$(-5)$', 'C': '$0$', 'D': '$5$'}, poprawna='B',
   bledy={'A': 'Podstawiona liczba $-2$, a czynnik $x-2$ jest równy zeru dla $x=2$.', 'C': 'Dla $k=0$ mamy $W(2)=16-12+6=10\\ne0$.', 'D': 'Błąd znaku: z $10+2k=0$ wynika $k=-5$.'},
   hint=['Dla jakiego $x$ iloczyn $(x-2)\\cdot Q(x)$ na pewno jest zerem?', '$W(2)=0$, a $W(2)=16-12+2k+6$.'],
   rozwiazanie='Dla $x=2$ czynnik $x-2$ jest równy $0$, więc $W(2)=0$. $W(2)=16-12+2k+6=10+2k$, zatem $k=-5$.')

tw('9', 3, '**Rozwiąż równanie** $$3x^3-2x^2=21x-14$$ **Zapisz obliczenia.**',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-\\sqrt7$, $\\tfrac23$, $\\sqrt7$.'},
            {'pkt': 2, 'kryterium': 'Postać $(3x-2)(x^2-7)=0$ i rozwiązanie jednego z równań: $x=\\tfrac23$ albo $x=\\pm\\sqrt7$; albo rozkład na czynniki liniowe; albo jeden pierwiastek i poprawne dzielenie przez dwumian.'},
            {'pkt': 1, 'kryterium': 'Doprowadzenie do postaci iloczynowej, np. $(3x-2)(x^2-7)=0$, albo jedno poprawne rozwiązanie.'}],
   uwagi=['Podzielenie obu stron równania przez $3x-2$ bez rozpatrzenia przypadku $3x-2=0$ gubi rozwiązanie $\\tfrac23$.'],
   hint=['Uporządkuj równanie tak, aby po prawej stronie zostało zero. Potem szukaj wspólnego nawiasu.', '$x^2(3x-2)-7(3x-2)=0$.'],
   rozwiazanie='$3x^3-2x^2-21x+14=0$, $x^2(3x-2)-7(3x-2)=0$, $(3x-2)(x^2-7)=0$. Stąd $x=\\tfrac23$ lub $x^2=7$, czyli $x=\\sqrt7$ lub $x=-\\sqrt7$.')

tw('10', 1, PF, wstep='Funkcja liniowa $f$ jest określona wzorem $f(x)=-\\frac25x+\\frac65$.',
   stwierdzenia=['Miejscem zerowym funkcji $f$ jest liczba $(-3)$.', 'Punkt przecięcia wykresu funkcji $f$ z osią $Oy$ ma współrzędne $\\left(0,\\tfrac65\\right)$.'], poprawna='FP',
   bledy_pf={'1': '$f(-3)=\\tfrac65+\\tfrac65=\\tfrac{12}5$; miejscem zerowym jest liczba $3$.', '2': '$f(0)=\\tfrac65$, więc wykres przecina oś $Oy$ w punkcie $\\left(0,\\tfrac65\\right)$.'},
   hint=['Liczbę podaną jako miejsce zerowe podstaw do wzoru. Czy wynikiem jest zero?', 'Na osi $Oy$ leżą punkty, dla których $x=0$.'],
   rozwiazanie='$f(-3)=\\tfrac65+\\tfrac65=\\tfrac{12}5\\ne0$ (F). $f(0)=\\tfrac65$, więc wykres przecina oś $Oy$ w punkcie $\\left(0,\\tfrac65\\right)$ (P).')

W11 = 'W kartezjańskim układzie współrzędnych $(x,y)$ przedstawiono fragment wykresu funkcji kwadratowej $f$ (zobacz rysunek). Wierzchołek paraboli, która jest wykresem funkcji $f$, oraz punkty przecięcia paraboli z osiami układu współrzędnych mają współrzędne całkowite.'
tw('11.1', 1, WYB + '\n\nZbiorem wartości funkcji $f$ jest przedział', wstep=W11, rysunek=fig11(),
   opcje={'A': '$(-\\infty,1]$', 'B': '$[1,+\\infty)$', 'C': '$[4,+\\infty)$', 'D': '$(-\\infty,4]$'}, poprawna='D',
   bledy={'A': 'Liczba $1$ to argument, dla którego funkcja ma wartość największą; wartości odczytujemy z osi $Oy$.', 'B': 'Liczba $1$ to pierwsza współrzędna wierzchołka, a ramiona paraboli są skierowane w dół.', 'C': 'Ramiona paraboli są skierowane w dół, więc $4$ jest wartością największą.'},
   hint=['Odczytaj drugą współrzędną wierzchołka i kierunek ramion paraboli.', 'Wierzchołek to $(1,4)$, a ramiona są skierowane w dół. Czy funkcja może mieć wartość większą od $4$?'],
   rozwiazanie='Wierzchołek paraboli to punkt $(1,4)$, a ramiona są skierowane w dół. Największą wartością jest $4$, więc zbiorem wartości jest $(-\\infty,4]$.')

tw('11.2', 1, '**Zapisz w postaci przedziału zbiór wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości dodatnie.**', wstep=W11, rysunek=fig11(),
   luki=[luka('Szukanym zbiorem jest przedział', '(-1,3)', '(-1,3)', ']-1,3[')],
   bledy_luk={'1': {'[-1,3]': 'Dla argumentów $-1$ i $3$ wartość jest równa $0$, a zero nie jest liczbą dodatnią. Przedział powinien być otwarty.', '(0,4]': 'To dodatnie wartości funkcji, a pytamy o argumenty, czyli liczby z osi $Ox$.', '(0,4)': 'To wartości z osi $Oy$, a pytamy o argumenty, czyli liczby z osi $Ox$.'}},
   hint=['Znajdź część wykresu, która leży nad osią $Ox$, i odczytaj jej argumenty.', 'Wykres przecina oś $Ox$ dla $x=-1$ i $x=3$. Jaka jest wartość funkcji w tych punktach?'],
   rozwiazanie='Miejsca zerowe funkcji to $-1$ i $3$. Między nimi wykres leży nad osią $Ox$, więc $f(x)>0$ dla $x\\in(-1,3)$. Końce nie należą do zbioru, bo $f(-1)=f(3)=0$.')

tw('11.3', 2, '**Uzupełnij zdanie. Wybierz dwie właściwe odpowiedzi spośród oznaczonych literami A–F.**\n\nWzór funkcji $f$ można przedstawić w postaci: … oraz … .\n\nA. $f(x)=(x+1)(x-3)$\n\nB. $f(x)=-(x+1)(x-3)$\n\nC. $f(x)=-(x-1)(x+3)$\n\nD. $f(x)=-(x+1)^2+4$\n\nE. $f(x)=-(x-1)^2+4$\n\nF. $f(x)=(x-1)^2+4$', wstep=W11, rysunek=fig11(),
   luki=[luka('Pierwsza litera:', 'B', 'B', 'b', 'E', 'e'), luka('Druga litera:', 'E', 'E', 'e', 'B', 'b')],
   schemat=[{'pkt': 2, 'kryterium': 'Dwie odpowiedzi, obie poprawne: B i E.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
   uwagi=['Kolejność liter nie ma znaczenia; wpisz dwie różne litery.'],
   bledy_luk={str(i): {'A': 'Miejsca zerowe się zgadzają, ale dla $x=0$ ten wzór daje $-3$, a wykres przechodzi przez $(0,3)$.', 'C': 'Miejsca zerowe tej funkcji to $1$ i $-3$, a na rysunku $-1$ i $3$.', 'D': 'Wierzchołek tej paraboli to $(-1,4)$, a na rysunku $(1,4)$.', 'F': 'Wierzchołek się zgadza, ale ramiona tej paraboli są skierowane w górę.'} for i in (1, 2)},
   hint=['Jeden wzór zapisz z miejsc zerowych, a drugi ze współrzędnych wierzchołka.', 'Z punktu $(0,3)$ mamy $a\\cdot(0+1)(0-3)=3$, więc $a=-1$.'],
   rozwiazanie='Miejsca zerowe $-1$ i $3$: $f(x)=a(x+1)(x-3)$. Z $f(0)=3$ mamy $-3a=3$, $a=-1$ – wzór B. Wierzchołek $(1,4)$: $f(x)=-(x-1)^2+4$ – wzór E.')

tw('11.4', 1, 'Funkcja kwadratowa $g$ jest określona za pomocą funkcji $f$ następująco: $g(x)=f(x-1)$. Na jednym z rysunków A–D przedstawiono, w kartezjańskim układzie współrzędnych $(x,y)$, fragment wykresu funkcji $y=g(x)$.\n\n' + WYB + '\n\nFragment wykresu funkcji $y=g(x)$ przedstawiono na rysunku', wstep=W11, rysunek=fig11(),
   opcje={k: fig114(v) for k, v in G114.items()}, poprawna='C',
   bledy={'A': 'To przesunięcie o $1$ w lewo, czyli wykres $f(x+1)$.', 'B': 'To przesunięcie o $1$ w górę, czyli wykres $f(x)+1$.', 'D': 'To przesunięcie o $1$ w dół, czyli wykres $f(x)-1$.'},
   hint=['Funkcja $f$ ma wartość największą dla argumentu $1$. Dla jakiego $x$ ma ją funkcja $g$?', 'Z $x-1=1$ wynika $x=2$, więc wykres przesuwa się w prawo.'],
   rozwiazanie='Wykres $y=f(x-1)$ to wykres funkcji $f$ przesunięty o $1$ w prawo. Wierzchołek $(1,4)$ przechodzi na $(2,4)$, a miejsca zerowe $-1$ i $3$ na $0$ i $4$ – rysunek C.')

tw('12', 1, 'Chleb wyjęty z pieca stygnie w pomieszczeniu o stałej temperaturze $20\\ ^\\circ\\mathrm C$. Proces ten opisuje funkcja wykładnicza $T(x)=160\\cdot2^{-0{,}1x}+20$, gdzie $T(x)$ to temperatura chleba wyrażona w stopniach Celsjusza ($^\\circ\\mathrm C$) po $x$ minutach liczonych od momentu $x=0$, w którym chleb wyjęto z pieca.\n\n' + WYB + '\n\nTemperatura chleba po $20$ minutach od momentu wyjęcia z pieca jest równa',
   opcje={'A': '$20\\ ^\\circ\\mathrm C$', 'B': '$40\\ ^\\circ\\mathrm C$', 'C': '$60\\ ^\\circ\\mathrm C$', 'D': '$100\\ ^\\circ\\mathrm C$'}, poprawna='C',
   bledy={'A': 'To temperatura pomieszczenia; po $20$ minutach chleb jest od niego jeszcze cieplejszy.', 'B': 'To $160\\cdot2^{-2}$; trzeba jeszcze dodać $20$.', 'D': 'To temperatura po $10$ minutach: $160\\cdot2^{-1}+20$.'},
   hint=['Oblicz wykładnik dla $x=20$.', '$-0{,}1\\cdot20=-2$, a $2^{-2}=\\tfrac14$.'],
   rozwiazanie='$T(20)=160\\cdot2^{-0{,}1\\cdot20}+20=160\\cdot2^{-2}+20=40+20=60$ ($^\\circ\\mathrm C$).')

tw('13', 1, 'Ciąg arytmetyczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. W tym ciągu $a_3=17$ oraz $a_4=13$.\n\n' + WYB + '\n\nSiódmy wyraz ciągu $(a_n)$ jest równy',
   opcje={'A': '$(-3)$', 'B': '$1$', 'C': '$5$', 'D': '$25$'}, poprawna='B',
   bledy={'A': 'To ósmy wyraz: od $a_4$ do $a_7$ są trzy kroki, a nie cztery.', 'C': 'To szósty wyraz: od $a_4$ do $a_7$ są trzy kroki, a nie dwa.', 'D': 'Błąd znaku: ciąg jest malejący, więc różnica jest równa $-4$.'},
   hint=['Od wyrazu $a_4$ odejmij $a_3$. Jaki znak ma różnica ciągu?', '$r=-4$, a $a_7=a_4+3r$.'],
   rozwiazanie='$r=a_4-a_3=13-17=-4$. $a_7=a_4+3r=13-12=1$.')

tw('14', 1, PF, wstep='Ciąg $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Suma $n$ początkowych wyrazów tego ciągu jest określona wzorem $S_n=5\\cdot(3^n-1)$ dla każdej liczby naturalnej $n\\ge1$.',
   stwierdzenia=['Pierwszy wyraz ciągu $(a_n)$ jest równy $10$.', 'Drugi wyraz ciągu $(a_n)$ jest równy $30$.'], poprawna='PP',
   bledy_pf={'1': '$a_1=S_1=5\\cdot(3-1)=10$.', '2': '$S_2=5\\cdot(9-1)=40$ to suma dwóch wyrazów, więc $a_2=40-10=30$.'},
   hint=['Podstaw $n=1$. Ile wyrazów ma wtedy suma?', 'Oblicz $S_2$ i odejmij od niej pierwszy wyraz.'],
   rozwiazanie='$a_1=S_1=5\\cdot(3^1-1)=10$ (P). $S_2=5\\cdot(3^2-1)=40$, więc $a_2=S_2-S_1=30$ (P).')

tw('15', 1, 'Trzywyrazowy ciąg $(2a-3,\\ 15,\\ 45)$ jest geometryczny.\n\n' + WYB + '\n\nLiczba $a$ jest równa',
   opcje={'A': '$(-6)$', 'B': '$3$', 'C': '$4$', 'D': '$5$'}, poprawna='C',
   bledy={'A': 'Potraktowany jak arytmetyczny: $2a-3=-15$. W ciągu geometrycznym stały jest iloraz.', 'B': 'To iloraz ciągu: $45:15=3$.', 'D': 'To pierwszy wyraz ciągu, czyli $2a-3$, a nie $a$.'},
   hint=['Oblicz iloraz z dwóch wyrazów, które znasz.', 'Pierwszy wyraz to $15:3=5$. Porównaj go z $2a-3$.'],
   rozwiazanie='$q=\\tfrac{45}{15}=3$, więc pierwszy wyraz to $\\tfrac{15}3=5$: $2a-3=5$, $a=4$.')

tw('16', 2, 'Dane są dwa kąty o miarach $\\alpha$ oraz $\\beta$, spełniające warunki: $\\alpha\\in(0^\\circ,180^\\circ)$ i $\\operatorname{tg}\\alpha=-\\frac12$ oraz $\\beta\\in(0^\\circ,180^\\circ)$ i $\\cos\\beta=\\frac2{\\sqrt{13}}$.\n\nNa rysunkach A–F w kartezjańskim układzie współrzędnych $(x,y)$ zaznaczono różne kąty – w tym kąt o mierze $\\alpha$ oraz kąt o mierze $\\beta$. Jedno z ramion każdego z tych kątów pokrywa się z dodatnią półosią $Ox$, a drugie przechodzi przez jeden z punktów o współrzędnych całkowitych: $A$ lub $B$, lub $C$, lub $D$, lub $E$, lub $F$.\n\n**Uzupełnij zdania.** Wpisz przy każdym z nich właściwą odpowiedź, wybraną spośród oznaczonych literami A–F.', rysunek=fig16(),
   luki=[luka('Kąt $\\alpha$ jest zaznaczony na rysunku', 'C', 'C', 'c'), luka('Kąt $\\beta$ jest zaznaczony na rysunku', 'E', 'E', 'e')],
   schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: C oraz E.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
   bledy_luk={'1': {'A': 'Dla punktu $(-1,2)$ tangens jest równy $-2$; tangens to $\\tfrac yx$, a nie $\\tfrac xy$.', 'B': 'Dla punktu $(2,1)$ tangens jest dodatni: $\\tfrac12$. Kąt o ujemnym tangensie jest rozwarty.', 'F': 'Dla punktu $(-2,3)$ tangens jest równy $-\\tfrac32$.'},
              '2': {'D': 'Dla punktu $(3,2)$ cosinus jest równy $\\tfrac3{\\sqrt{13}}$; liczba $\\tfrac2{\\sqrt{13}}$ to sinus tego kąta.', 'F': 'Dla punktu $(-2,3)$ cosinus jest ujemny: $-\\tfrac2{\\sqrt{13}}$.'}},
   hint=['Znak tangensa i cosinusa podpowiada, czy kąt jest ostry, czy rozwarty. Zacznij od tego podziału.', 'Szukaj punktu, dla którego $\\tfrac yx=-\\tfrac12$, oraz punktu, dla którego $x=2$ i $\\sqrt{x^2+y^2}=\\sqrt{13}$.'],
   rozwiazanie='$\\operatorname{tg}\\alpha=\\tfrac yx=-\\tfrac12=\\tfrac1{-2}$: punkt $C=(-2,1)$. $\\cos\\beta=\\tfrac xr=\\tfrac2{\\sqrt{13}}$: $x=2$, $r=\\sqrt{13}$, więc $y=3$ i punkt $E=(2,3)$.')

tw('17', 1, 'Kąt $\\alpha$ jest ostry oraz $\\sin\\alpha=\\dfrac{\\sqrt7}4$.\n\n' + WYB + '\n\nTangens kąta $\\alpha$ jest równy',
   opcje={'A': '$\\dfrac{3\\sqrt7}7$', 'B': '$\\dfrac34$', 'C': '$\\dfrac{4\\sqrt7}7$', 'D': '$\\dfrac{\\sqrt7}3$'}, poprawna='D',
   bledy={'A': 'To odwrotność tangensa: $\\tfrac3{\\sqrt7}=\\tfrac{3\\sqrt7}7$.', 'B': 'To cosinus kąta $\\alpha$.', 'C': 'To odwrotność sinusa: $\\tfrac4{\\sqrt7}=\\tfrac{4\\sqrt7}7$.'},
   hint=['Tangens to iloraz sinusa i cosinusa. Czego jeszcze brakuje?', '$\\cos^2\\alpha=1-\\tfrac7{16}=\\tfrac9{16}$; cosinus kąta ostrego jest dodatni.'],
   rozwiazanie='$\\cos^2\\alpha=1-\\tfrac7{16}=\\tfrac9{16}$, a kąt jest ostry, więc $\\cos\\alpha=\\tfrac34$. $\\operatorname{tg}\\alpha=\\dfrac{\\sqrt7}4:\\dfrac34=\\dfrac{\\sqrt7}3$.')

tw('18', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ dana jest prosta $l$ o równaniu $y=\\dfrac25x-3$. Prosta $k$ jest prostopadła do prostej $l$ i przechodzi przez punkt $P=(4,0)$.\n\n' + WYB + '\n\nProsta $k$ ma równanie',
   opcje={'A': '$y=-\\tfrac52x+10$', 'B': '$y=-\\tfrac52x+4$', 'C': '$y=\\tfrac25x+4$', 'D': '$y=\\tfrac25x-\\tfrac85$'}, poprawna='A',
   bledy={'B': 'Dobry współczynnik kierunkowy, ale dla $x=4$ otrzymujemy $y=-6$, a nie $0$.', 'C': 'Ta prosta jest równoległa do $l$, a liczba $4$ to pierwsza współrzędna punktu $P$, nie wyraz wolny.', 'D': 'Ta prosta przechodzi przez $P$, ale jest równoległa do $l$.'},
   hint=['Współczynnik kierunkowy prostej $k$ to odwrotność liczby $\\tfrac25$ z przeciwnym znakiem.', 'Równanie ma postać $y=-\\tfrac52x+b$, a dla $x=4$ musi być $y=0$.'],
   rozwiazanie='$a\\cdot\\tfrac25=-1$, więc $a=-\\tfrac52$. Z punktu $P$: $0=-\\tfrac52\\cdot4+b=-10+b$, $b=10$. Równanie: $y=-\\tfrac52x+10$.')

tw('19', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ dane są proste $k$ oraz $l$ o równaniach $$\\begin{aligned}&k\\colon\\ y=-\\tfrac13x+5\\\\&l\\colon\\ y=(3m+1)x-2\\end{aligned}$$\n\n' + WYB + '\n\nProste $k$ oraz $l$ są równoległe, gdy',
   opcje={'A': '$m=\\left(-\\tfrac13\\right)$', 'B': '$m=\\tfrac23$', 'C': '$m=\\left(-\\tfrac29\\right)$', 'D': '$m=\\left(-\\tfrac49\\right)$'}, poprawna='D',
   bledy={'A': 'To współczynnik kierunkowy prostej $k$. Trzeba rozwiązać równanie $3m+1=-\\tfrac13$.', 'B': 'Wtedy $3m+1=3$, a proste są prostopadłe.', 'C': 'Sprawdź rachunek: $-\\tfrac13-1=-\\tfrac43$, a nie $-\\tfrac23$.'},
   hint=['Porównaj liczby stojące przy $x$ w obu równaniach.', '$3m+1=-\\tfrac13$, więc $3m=-\\tfrac43$.'],
   rozwiazanie='$3m+1=-\\tfrac13$, $3m=-\\tfrac43$, $m=-\\tfrac49$.')

tw('20', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest okrąg $\\mathcal O$ o środku w punkcie $S=(-3,5)$. Okrąg $\\mathcal O$ jest styczny do osi $Oy$ układu współrzędnych.\n\n' + WYB + '\n\nOkrąg $\\mathcal O$ jest określony równaniem', szerokie=1,
   opcje={'A': '$(x+3)^2+(y-5)^2=3$', 'B': '$(x-3)^2+(y+5)^2=9$', 'C': '$(x+3)^2+(y-5)^2=9$', 'D': '$(x+3)^2+(y-5)^2=25$'}, poprawna='C',
   bledy={'A': 'Po prawej stronie równania jest $r^2$, a nie $r$: $3^2=9$.', 'B': 'Środkiem tego okręgu jest $(3,-5)$; w nawiasach współrzędne środka odejmujemy.', 'D': 'Promień $5$ miałby okrąg styczny do osi $Ox$; odległość punktu $S$ od osi $Oy$ to $3$.'},
   hint=['Promień to odległość środka od osi $Oy$. Która współrzędna o niej decyduje?', '$r=|-3|=3$. Podstaw środek i promień do równania okręgu.'],
   rozwiazanie='Okrąg jest styczny do osi $Oy$, więc jego promień to odległość punktu $S$ od tej osi: $r=|-3|=3$. Równanie: $(x+3)^2+(y-5)^2=9$.')

tw('21', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ punkty $K=(-3,5)$ oraz $L=(1,-1)$ są wierzchołkami trójkąta równobocznego $KLM$.\n\n' + WYB + '\n\nPole trójkąta $KLM$ jest równe',
   opcje={'A': '$13\\sqrt3$', 'B': '$13\\sqrt2$', 'C': '$25\\sqrt3$', 'D': '$26\\sqrt3$'}, poprawna='A',
   bledy={'B': 'We wzorze na pole trójkąta równobocznego jest $\\sqrt3$, a nie $\\sqrt2$.', 'C': 'Bok nie jest sumą przyrostów $4+6$; jego kwadrat to $4^2+6^2=52$.', 'D': 'We wzorze na pole dzielimy przez $4$, a nie przez $2$: $52:4=13$.'},
   hint=['Do obliczenia pola wystarczy kwadrat długości boku, bez wyciągania pierwiastka.', '$|KL|^2=(1+3)^2+(-1-5)^2$.'],
   rozwiazanie='$|KL|^2=4^2+(-6)^2=52$. Pole: $\\dfrac{52\\sqrt3}4=13\\sqrt3$.')

tw('22', 1, 'Punkty $A$, $B$ oraz $C$ leżą na okręgu o środku w punkcie $O$. Prosta $k$ jest styczna do tego okręgu w punkcie $A$ i tworzy z cięciwą $AB$ kąt o mierze $41^\\circ$. Ponadto odcinek $AC$ jest średnicą tego okręgu (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta rozwartego $BOC$ jest równa', rysunek=fig22(),
   opcje={'A': '$139^\\circ$', 'B': '$82^\\circ$', 'C': '$131^\\circ$', 'D': '$98^\\circ$'}, poprawna='D',
   bledy={'A': 'To $180^\\circ-41^\\circ$; kąt $AOB$ ma jednak $82^\\circ$, a nie $41^\\circ$.', 'B': 'To miara kąta $AOB$; kąt $BOC$ jest do niego przyległy.', 'C': 'To $41^\\circ+90^\\circ$; policz najpierw kąty trójkąta $OAB$.'},
   hint=['Styczna tworzy z promieniem poprowadzonym do punktu styczności kąt prosty.', '$|\\sphericalangle OAB|=90^\\circ-41^\\circ=49^\\circ$, a trójkąt $OAB$ jest równoramienny.'],
   rozwiazanie='$OA\\perp k$, więc $|\\sphericalangle BAC|=90^\\circ-41^\\circ=49^\\circ$. Kąt środkowy $BOC$ jest oparty na tym samym łuku co kąt wpisany $BAC$, więc ma miarę $2\\cdot49^\\circ=98^\\circ$.')

tw('23', 1, 'W rombie $ABCD$ dłuższa przekątna $AC$ ma długość $18$ i tworzy z bokiem $AB$ kąt o mierze $30^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nPole rombu $ABCD$ jest równe', rysunek=fig23(),
   opcje={'A': '$54$', 'B': '$54\\sqrt3$', 'C': '$27\\sqrt3$', 'D': '$81$'}, poprawna='B',
   bledy={'A': 'Zgubiony czynnik $\\sqrt3$: połowa krótszej przekątnej to $9\\operatorname{tg}30^\\circ=3\\sqrt3$.', 'C': 'To pole połowy rombu, czyli trójkąta $ABC$.', 'D': 'Połowa krótszej przekątnej to $9\\operatorname{tg}30^\\circ=3\\sqrt3$, a nie $4{,}5$.'},
   hint=['Przekątne dzielą romb na cztery przystające trójkąty prostokątne. Jedna przyprostokątna każdego z nich ma długość $9$.', 'Druga przyprostokątna to $9\\cdot\\operatorname{tg}30^\\circ=3\\sqrt3$.'],
   rozwiazanie='Połowa krótszej przekątnej: $9\\operatorname{tg}30^\\circ=3\\sqrt3$, więc $|BD|=6\\sqrt3$. Pole: $\\tfrac12\\cdot18\\cdot6\\sqrt3=54\\sqrt3$.')

tw('24', 2, 'Dany jest okrąg $\\mathcal O$ o środku w punkcie $S$. Średnica $AB$ tego okręgu przecina cięciwę $CD$ w punkcie $P$ (zobacz rysunek). Ponadto: $|PB|=3$, $|PC|=9$ oraz $|PD|=5$.\n\n**Oblicz promień okręgu $\\mathcal O$. Zapisz obliczenia.**', rysunek=fig24(),
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $r=9$.'},
            {'pkt': 1, 'kryterium': 'Wykazanie podobieństwa trójkątów $APC$ i $DPB$ (albo $APD$ i $CPB$) lub zapis równości $|PA|\\cdot|PB|=|PC|\\cdot|PD|$.'}],
   hint=['Dorysuj cięciwy $AC$ i $BD$, a potem poszukaj kątów wpisanych opartych na tym samym łuku.', 'Trójkąty $APC$ i $DPB$ są podobne, więc $|PA|\\cdot|PB|=|PC|\\cdot|PD|$.'],
   rozwiazanie='Kąty $CAB$ i $CDB$ są wpisane i oparte na tym samym łuku $BC$, a kąty $APC$ i $DPB$ są wierzchołkowe, więc trójkąty $APC$ i $DPB$ są podobne. Stąd $\\dfrac{|PA|}{|PD|}=\\dfrac{|PC|}{|PB|}$, czyli $|PA|=\\dfrac{5\\cdot9}3=15$. Średnica: $|AB|=15+3=18$, więc $r=9$.')

tw('25', 1, 'Dany jest sześcian $ABCDEFGH$ o krawędzi długości $8$. Wewnątrz sześcianu znajduje się punkt $P$ (zobacz rysunek).\n\n' + WYB + '\n\nSuma odległości punktu $P$ od wszystkich ścian sześcianu $ABCDEFGH$ jest równa', rysunek=fig25(),
   opcje={'A': '$16$', 'B': '$24$', 'C': '$32$', 'D': '$48$'}, poprawna='B',
   bledy={'A': 'Sześcian ma trzy pary równoległych ścian, więc składników równych $8$ jest trzy, a nie dwa.', 'C': 'Składników równych $8$ jest tyle, ile par równoległych ścian, czyli trzy, a nie cztery.', 'D': 'Pomnożona liczba ścian przez krawędź. Na każdą parę równoległych ścian przypada łącznie $8$.'},
   hint=['Połącz ściany w pary: dolną z górną, przednią z tylną, lewą z prawą.', 'Odległości punktu $P$ od ściany dolnej i górnej dają razem $8$.'],
   rozwiazanie='Suma odległości punktu $P$ od dwóch równoległych ścian jest równa odległości między nimi, czyli $8$. Par równoległych ścian jest trzy, więc szukana suma to $3\\cdot8=24$.')

tw('26', 3, 'Objętość ostrosłupa prawidłowego czworokątnego jest równa $3200$. Wysokość ściany bocznej tego ostrosłupa tworzy z płaszczyzną podstawy kąt o mierze $\\alpha$ taki, że $\\operatorname{tg}\\alpha=\\dfrac{12}5$ (zobacz rysunek).\n\n**Oblicz wysokość ściany bocznej tego ostrosłupa. Zapisz obliczenia.**', rysunek=fig26(),
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $h_b=26$.'},
            {'pkt': 2, 'kryterium': 'Obliczenie krawędzi podstawy $a=20$ albo wysokości ostrosłupa $H=24$, albo współczynnika proporcjonalności $x=2$.'},
            {'pkt': 1, 'kryterium': 'Dwa równania z niewiadomymi $a$ i $H$: $\\dfrac{H}{\\frac12a}=\\dfrac{12}5$ oraz $\\tfrac13a^2H=3200$, albo oznaczenia $\\tfrac12a=5x$, $H=12x$ z równaniem $\\tfrac13(10x)^2\\cdot12x=3200$.'}],
   hint=['Tangens podaje stosunek wysokości ostrosłupa do połowy krawędzi podstawy. Oznacz te długości przez $12x$ i $5x$.', 'Krawędź podstawy to $10x$, więc $\\tfrac13\\cdot(10x)^2\\cdot12x=400x^3$.'],
   rozwiazanie='Oznaczmy $H=12x$, $\\tfrac a2=5x$ ($x>0$), bo $\\operatorname{tg}\\alpha=\\tfrac{H}{a/2}=\\tfrac{12}5$. Wtedy $a=10x$ i $\\tfrac13(10x)^2\\cdot12x=3200$, $400x^3=3200$, $x^3=8$, $x=2$. Zatem $H=24$, $\\tfrac a2=10$ i $h_b=\\sqrt{24^2+10^2}=26$.')

tw('27', 2, 'Karta wstępu do biblioteki ma nadrukowany sześciocyfrowy kod, który może zaczynać się dowolną cyfrą, także zerem.\n\n**Oblicz, ile jest wszystkich sześciocyfrowych kodów o różnych cyfrach, spełniających warunek: trzy pierwsze cyfry są kolejnymi wyrazami ciągu arytmetycznego o różnicy $(-2)$. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $1260$.'},
            {'pkt': 1, 'kryterium': 'Wypisanie sześciu początków kodu: $(9,7,5)$, $(8,6,4)$, $(7,5,3)$, $(6,4,2)$, $(5,3,1)$, $(4,2,0)$, albo liczba możliwości wyboru trzech ostatnich cyfr: $7\\cdot6\\cdot5$.'}],
   uwagi=['Sam wynik $1260$, bez obliczeń, daje $1$ pkt.', 'Pominięcie cyfry $0$ (konsekwentne) daje najwyżej $1$ pkt.'],
   hint=['Zacznij od trójki $9$, $7$, $5$ i wypisz wszystkie następne. Czy ostatnią cyfrą może być $0$?', 'Trójek jest $6$. Trzy pozostałe cyfry wybieramy po kolei spośród siedmiu niewykorzystanych.'],
   rozwiazanie='Trzy pierwsze cyfry to $975$, $864$, $753$, $642$, $531$ albo $420$ – $6$ możliwości. Pozostałe trzy cyfry wybieramy spośród $7$ niewykorzystanych: $7\\cdot6\\cdot5=210$ możliwości. Razem $6\\cdot210=1260$.')

tw('28', 1, 'Doświadczenie losowe polega na dwukrotnym rzucie symetryczną sześcienną kostką do gry, która na każdej ściance ma inną liczbę oczek – od jednego oczka do sześciu oczek.\n\n' + WYB + '\n\nPrawdopodobieństwo zdarzenia polegającego na tym, że iloczyn liczb wyrzuconych oczek nie jest podzielny przez $3$, jest równe',
   opcje={'A': '$\\tfrac49$', 'B': '$\\tfrac23$', 'C': '$\\tfrac59$', 'D': '$\\tfrac13$'}, poprawna='A',
   bledy={'B': 'To prawdopodobieństwo dla jednego rzutu, a warunek muszą spełnić obie liczby oczek.', 'C': 'To prawdopodobieństwo, że iloczyn jest podzielny przez $3$.', 'D': 'To prawdopodobieństwo, że w jednym rzucie wypadnie $3$ albo $6$.'},
   hint=['Liczba $3$ jest pierwsza. Jakie muszą być czynniki, żeby iloczyn się przez nią nie dzielił?', 'W obu rzutach musi wypaść $1$, $2$, $4$ albo $5$. Ile jest takich par?'],
   rozwiazanie='$|\\Omega|=36$. Iloczyn nie dzieli się przez $3$, gdy żadna z liczb nie dzieli się przez $3$: $4\\cdot4=16$ par. $P=\\tfrac{16}{36}=\\tfrac49$.')

JB = dict(zip(range(56, 63), (2, 5, 9, 12, 7, 4, 1)))
F29 = bar_chart(list(JB.values()), [str(k) for k in JB], 14, 'masa bułki (w g)', 'liczba|bułek', h=330)
W29 = 'W piekarni bułka spełnia normę jakości, gdy jej masa (po zaokrągleniu do pełnych gramów) mieści się w przedziale $[58\\ \\mathrm g,\\ 60\\ \\mathrm g]$. Pobrano próbę kontrolną liczącą $40$ bułek i następnie zważono każdą z nich. Na wykresie słupkowym przedstawiono rozkład masy bułek w badanej próbie. Na osi poziomej podano – wyrażoną w gramach – masę bułki (w zaokrągleniu do pełnych gramów), a na osi pionowej przedstawiono liczbę bułek o określonej masie.'
tw('29.1', 1, 'Spośród $40$ zważonych bułek z pobranej próby kontrolnej losujemy jedną bułkę.\n\n' + WYB + '\n\nPrawdopodobieństwo zdarzenia polegającego na tym, że wylosowana bułka spełnia normę jakości, jest równe', wstep=W29, rysunek=F29,
   opcje={'A': '$\\tfrac37$', 'B': '$\\tfrac{21}{40}$', 'C': '$\\tfrac7{10}$', 'D': '$\\tfrac34$'}, poprawna='C',
   bledy={'A': 'Policzone słupki ($3$ z $7$), a nie bułki.', 'B': 'Pominięte bułki o masie $60$ g; przedział jest domknięty, więc one też spełniają normę.', 'D': 'Sprawdź sumę: bułek o masie $58$, $59$ i $60$ g jest $9+12+7=28$.'},
   hint=['Które słupki odpowiadają masom z przedziału $[58,60]$? Pamiętaj o obu końcach.', '$9+12+7=28$ bułek z $40$.'],
   rozwiazanie='Normę spełnia $9+12+7=28$ bułek z $40$, więc $P=\\tfrac{28}{40}=\\tfrac7{10}$.')

tw('29.2', 1, '**Dokończ zdanie tak, aby było prawdziwe. Wybierz odpowiedź A albo B oraz jej uzasadnienie 1., 2. albo 3.**\n\nDominanta masy $40$ zważonych bułek (w zaokrągleniu do pełnych gramów) z pobranej próby kontrolnej jest równa\n\n**A.** $62$ g, **B.** $59$ g,\n\nponieważ\n\n**1.** ta masa występuje najliczniej w tej próbie.\n\n**2.** ta masa jest największa w tej próbie.\n\n**3.** iloczyn tej masy i liczby bułek o takiej masie jest największy w tej próbie.', wstep=W29, rysunek=F29,
   luki=[luka('Litera (A albo B):', 'B', 'B', 'b'), luka('Numer (1, 2 albo 3):', '1', '1', '1.')],
   schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: B1.'}],
   bledy_luk={'1': {'A': 'To największa masa w próbie, ale ma ją tylko jedna bułka.'},
              '2': {'2': 'Dominanta to wartość najczęstsza; nie musi być największa.', '3': 'Definicja dominanty nie używa iloczynu; liczy się tylko to, jak często wartość występuje.'}},
   hint=['Przypomnij sobie definicję dominanty: decyduje o niej liczba wystąpień.', 'Odczytaj z osi poziomej masę, której odpowiada najwyższy słupek.'],
   rozwiazanie='Najwyższy słupek odpowiada masie $59$ g ($12$ bułek), więc dominanta jest równa $59$ g – ta masa występuje najliczniej. Odpowiedź B1.')

tw('30', 4, 'Zgodnie z projektem skwer w parku ma mieć kształt trapezu równoramiennego, który nie jest równoległobokiem. Dłuższa podstawa trapezu ma mieć długość $14$ m, a suma długości krótszej podstawy i wysokości tego trapezu ma być równa $22$ m.\n\n**Oblicz, jaką długość powinna mieć krótsza podstawa tego trapezu, tak aby pole powierzchni skweru było największe. Oblicz to pole. Zapisz obliczenia.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i oba wyniki: $b=4$ m, $P=162$ m².'},
            {'pkt': 3, 'kryterium': 'Wzór funkcji pola jednej zmiennej i pierwsza współrzędna wierzchołka: $b=4$ (albo $h=18$).'},
            {'pkt': 2, 'kryterium': 'Wzór funkcji pola jednej zmiennej: $P(b)=\\tfrac12(14+b)(22-b)$ albo $P(h)=\\tfrac12(36-h)h$.'},
            {'pkt': 1, 'kryterium': 'Związek $b+h=22$ oraz wzór na pole z dwiema zmiennymi: $P=\\tfrac12(14+b)h$.'}],
   uwagi=['Porównanie pól dla kilku wybranych wymiarów, bez wzoru funkcji, daje $0$ pkt.'],
   hint=['Wysokość wyraź za pomocą krótszej podstawy, a potem zapisz pole jako funkcję jednej zmiennej.', '$P(b)=\\tfrac12(14+b)(22-b)$ dla $b\\in(0,14)$. Wierzchołek paraboli leży w połowie drogi między miejscami zerowymi.'],
   rozwiazanie='$h=22-b$, $b\\in(0,14)$. $P(b)=\\tfrac12(14+b)(22-b)$. Parabola ma ramiona skierowane w dół, a jej wierzchołek leży w $p=\\tfrac{-14+22}2=4\\in(0,14)$. $P(4)=\\tfrac12\\cdot18\\cdot18=162$. Krótsza podstawa powinna mieć $4$ m, a pole skweru będzie wtedy równe $162$ m².')


# ---------- sprawdzenie wyników ----------
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(B[n]['pkt'] == A.orig[n]['pkt'] for n in B) and sum(z['pkt'] for z in A.B) == 46
KLUCZ = dict(zip('1 2 3 4 6 7 8 10 11.1 11.4 12 13 14 15 17 18 19 20 21 22 23 25 28 29.1'.split(), 'A B C D B A B FP D C C B PP C D A D C A D B B A C'.split()))
for nr, p in KLUCZ.items(): assert B[nr]['poprawna'] == p, nr
R = [Fr(i, 6) for i in range(-60, 61)]
assert abs((7 ** -2.6 * 7 ** .6) ** .5 - 1 / 7) < 1e-12 and Fr(162, 2) == 3 ** 4
Q = Fr('1.04') ** 2; assert (7500 * Q, 7300 * Q, 7400 * Q, 7600 * Q) == (8112, Fr('7895.68'), Fr('8003.84'), Fr('8220.16'))
assert all((abs(x + 2) < 4) == (-6 < x < 2) for x in R) and all((abs(x - 2) < 4) == (-2 < x < 6) for x in R)
assert all((5 * n * n + 6 * n + 1) % 4 == 0 and 5 * n * n + 6 * n + 1 == (5 * n + 1) * (n + 1) for n in range(-99, 100, 2)) and all(5 * (2 * k + 1) ** 2 + 6 * (2 * k + 1) + 1 == 4 * (5 * k * k + 8 * k + 3) for k in range(-20, 20))
U6 = [(x + 2 * y - 1, 3 * x - y - 10) for x, y in ((1, 0), (3, -1), (2, -4), (4, 2))]; assert U6 == [(0, -7), (0, 0), (-7, 0), (7, 0)]
assert all((x - 4) / (x * x - 6 * x + 9) * (x * x - 3 * x) / (3 * x - 12) == x / (3 * x - 9) for x in R if x not in (3, 4))
W = lambda x, k: 2 * x ** 3 - 3 * x ** 2 + k * x + 6
assert W(2, -5) == 0 and W(2, 0) == 10 and W(-2, -11) == 0
assert all(abs(3 * x ** 3 - 2 * x ** 2 - 21 * x + 14) < 1e-9 for x in (2 / 3, math.sqrt(7), -math.sqrt(7)))
f10 = lambda x: Fr(-2, 5) * x + Fr(6, 5); assert f10(3) == 0 and f10(-3) == Fr(12, 5)
assert F(1) == 4 and F(-1) == F(3) == 0 and F(0) == 3 and all((F(x) > 0) == (-1 < x < 3) for x in R)
W113 = dict(A=lambda x: (x + 1) * (x - 3), B=lambda x: -(x + 1) * (x - 3), C=lambda x: -(x - 1) * (x + 3), D=lambda x: -(x + 1) ** 2 + 4, E=lambda x: -(x - 1) ** 2 + 4, F=lambda x: (x - 1) ** 2 + 4)
assert [n for n, h in W113.items() if all(h(x) == F(x) for x in R)] == ['B', 'E'] and [n for n, h in G114.items() if all(h(x) == F(x - 1) for x in R)] == ['C']
assert 160 / 4 + 20 == 60 and 160 / 2 + 20 == 100 and 13 + 3 * -4 == 1
S = lambda n: 5 * (3 ** n - 1); assert S(1) == 10 and S(2) - S(1) == 30
assert (2 * 4 - 3) * 45 == 15 ** 2
assert [n for n, (x, y) in K16.items() if Fr(y, x) == Fr(-1, 2)] == ['C'] and [n for n, (x, y) in K16.items() if abs(x / math.hypot(x, y) - 2 / math.sqrt(13)) < 1e-12] == ['E']
assert abs(math.tan(math.asin(math.sqrt(7) / 4)) - math.sqrt(7) / 3) < 1e-12
assert Fr(-5, 2) * Fr(2, 5) == -1 and Fr(-5, 2) * 4 + 10 == 0 and Fr(2, 5) * 4 - Fr(8, 5) == 0 and 3 * Fr(-4, 9) + 1 == Fr(-1, 3) and 3 * Fr(2, 3) + 1 == 3
assert (1 + 3) ** 2 + (-1 - 5) ** 2 == 52 and 52 / 4 == 13 and 2 * (90 - 41) == 98
assert abs(18 * 2 * 9 * math.tan(math.pi / 6) / 2 - 54 * math.sqrt(3)) < 1e-9 and (Fr(5 * 9, 3) + 3) / 2 == 9
assert Fr(1, 3) * 20 ** 2 * 24 == 3200 and Fr(24, 10) == Fr(12, 5) and math.hypot(24, 10) == 26
assert sum(p[0] - p[1] == 2 == p[1] - p[2] for p in permutations(range(10), 6)) == 1260
assert Fr(sum(a * b % 3 > 0 for a, b in product(range(1, 7), repeat=2)), 36) == Fr(4, 9)
assert sum(JB.values()) == 40 and Fr(JB[58] + JB[59] + JB[60], 40) == Fr(7, 10) and max(JB, key=JB.get) == 59
P30 = lambda b: Fr(1, 2) * (14 + b) * (22 - b); assert max((P30(Fr(i, 10)), Fr(i, 10)) for i in range(1, 140)) == (162, 4)

A.zapisz()
