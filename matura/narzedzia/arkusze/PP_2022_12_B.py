#!/usr/bin/env python3
"""Bliźniaki do arkusza PP-2022-12. Treść autorska Q Matury; dopisuje zadania do matura/data/arkusze/PP-2022-12.json.
Zadanie 33 (odchylenie standardowe, sekcja „Powrót do przeszłości”) celowo nie ma bliźniaka."""
import math
from fractions import Fraction as Fr
from wspolne import Blizniaki, luka, WYB, PF
from rysunki import Svg, Graph, SHADE, INK, arrow_defs

A = Blizniaki('PP-2022-12', 'matura PP, grudzień 2022', dop='matury PP, grudzień 2022')
tw = A.tw


# ---------- rysunki ----------
def podpisy(g, co=2, dx={}):
    m = lambda n: ('−' if n < 0 else '') + str(abs(n))
    for i in range(g.x0, g.x1 + 1):
        if i and i % co == 0: g.text((g.P(i, 0)[0] + dx.get(i, 0), g.P(0, 0)[1] + 14), m(i), italic=False)
    for j in range(g.y0, g.y1 + 1):
        if j and j % co == 0: g.text((g.P(0, 0)[0] - 5, g.P(0, j)[1] + 4), m(j), italic=False, anchor='end')
    g.text((g.P(0, 0)[0] - 5, g.P(0, 0)[1] + 14), '0', italic=False, anchor='end')


F7 = lambda x: -2 * (x - 3) ** 2 + 2


def fig7():
    g = Graph(-3, 8, -6, 4, u=24, size=12, labels=False); podpisy(g, 1, {2: -8, 4: 8}); d = 2
    g.fn(F7, 3 - d, 3 + d); g.text(g.P(5.6, 2.4), 'y = f(x)', size=14)
    return g.svg()


P10 = {'A': ((1, 2), (-1, 2)), 'B': ((1, 2), (-1, -2)), 'C': ((1, -2), (-1, -2)), 'D': ((1, -2), (-1, 2))}


def fig10(proste):
    g = Graph(-5, 5, -5, 5, u=13, pad=18, size=14, labels=False)
    for a, b in proste:
        xs = [x for x in (Fr(i, 4) for i in range(-20, 21)) if abs(a * x + b) <= 5]; g.seg((xs[0], a * xs[0] + b), (xs[-1], a * xs[-1] + b), w=1.8)
    g.text((g.P(1, 0)[0] + 3, g.P(0, 0)[1] + 15), '1', italic=False); g.text((g.P(0, 1)[0] - 8, g.P(0, 1)[1] + 2), '1', italic=False)
    return g.svg()


def fig19():
    s = Svg(270, 255); c, r = (135, 128), 98
    P = lambda d, q=r: (c[0] + q * math.cos(math.radians(d)), c[1] - q * math.sin(math.radians(d)))
    A_, B, C = P(210), P(314), P(64)
    s.poly([A_, B, C], fill=SHADE); s.angle(c, A_, C, r=36, fill='#fff'); s.angle(c, B, A_, r=32, fill='#fff'); s.circle(c, r); s.poly([A_, B, C])
    for q in (A_, B, C): s.line(c, q)
    s.dot(c, r=2.4); s.text(P(139, 15), '146°', italic=False, size=12); s.text(P(262, 22), '104°', italic=False, size=12); s.text((c[0] + 13, c[1] - 1), 'O')
    s.text((A_[0] - 9, A_[1] + 12), 'A'); s.text((B[0] + 10, B[1] + 11), 'B'); s.text((C[0] + 2, C[1] - 7), 'C')
    return s.svg()


def fig20():
    s = Svg(320, 185); x0, x1, y0, y1 = 95, 225, 42, 112
    s.add(f'<rect x="8" y="{y1}" width="304" height="66" fill="{SHADE}" stroke="none"/><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{SHADE}" fill-opacity=".45" stroke="none"/>')
    s.line((8, y1), (312, y1), w=1.4); s.poly([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], close=False, dash=True, w=2)
    s.text((x0 - 13, (y0 + y1) / 2 + 5), 'a'); s.text(((x0 + x1) / 2, y0 - 9), 'b'); s.text(((x0 + x1) / 2, (y0 + y1) / 2 + 5), 'ogródek', italic=False)
    s.line((x1, 74), (255, 52), w=.9); s.text((268, 48), 'siatka', italic=False, size=13); s.text((274, 100), 'trawnik', italic=False, size=13); s.text((160, 148), 'mur', italic=False)
    return s.svg()


def fig21():
    s = Svg(230, 220); r = 92; A_ = (110, 112); B, D, C = (A_[0] + r, A_[1]), (A_[0], A_[1] - r), (A_[0] + r, A_[1] - r)
    s.circle(A_, r); s.add(f'<path d="M{A_[0]},{A_[1]} L{B[0]},{B[1]} A{r},{r} 0 0 0 {D[0]},{D[1]} Z" fill="{SHADE}" stroke="none"/>'); s.poly([A_, B, C, D])
    q = (A_[0] + r * math.cos(math.pi / 4), A_[1] - r * math.sin(math.pi / 4)); s.line(A_, q, dash=True, w=1)
    s.text((A_[0] + r / 2, A_[1] + 16), '6', italic=False); s.text((A_[0] + 27, A_[1] - 39), '6', italic=False)
    for p, n, dx, dy in ((A_, 'A', -9, 13), (B, 'B', 12, 13), (C, 'C', 9, -4), (D, 'D', -3, -6)): s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


def fig22():
    u = 13; s = Svg(285, 160); o = math.sqrt(45); X = lambda x, y: (20 + x * u, 62 - y * u)
    A_, O, C, D, B = X(0, 0), X(o, 0), X(o + 12, 0), X(9 / o, 18 / o), X(o + 12, -6)
    s.angle(D, O, A_, r=15); s.angle(C, B, O, r=15); s.line(A_, C); s.line(D, B); s.line(A_, D); s.line(C, B)
    for p, n, dx, dy in ((A_, 'A', -9, 5), (O, 'O', 5, -8), (C, 'C', 8, -5), (D, 'D', 0, -7), (B, 'B', 8, 12)): s.text((p[0] + dx, p[1] + dy), n)
    s.text(((A_[0] + D[0]) / 2 - 9, (A_[1] + D[1]) / 2 - 2), '3', italic=False); s.text(((O[0] + D[0]) / 2 + 9, (O[1] + D[1]) / 2 - 4), '6', italic=False); s.text((C[0] + 11, (C[1] + B[1]) / 2 + 5), '6', italic=False)
    assert abs((D[0] - A_[0]) * (D[0] - O[0]) + (D[1] - A_[1]) * (D[1] - O[1])) < 1e-6
    return s.svg()


def fig23():
    # przekątne 15 i 10, kąt AOB = 62°, bok AB poziomy; F dzieli AB w stosunku 3 : 2
    ob = 62; AB = math.sqrt(56.25 + 25 - 75 * math.cos(math.radians(ob))); xa = (56.25 + AB * AB - 25) / (2 * AB); h = math.sqrt(56.25 - xa * xa); u = 16
    X = lambda x, y: (24 + x * u, 26 + (2 * h - y) * u); W = lambda p, q, k: (p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k)
    a, b, o = (0, 0), (AB, 0), (xa, h); c, d = (2 * xa, 2 * h), (2 * xa - AB, 2 * h)
    f, e, g, hh = W(a, b, 3 / 5), W(a, d, 3 / 5), W(c, b, 3 / 5), W(c, d, 3 / 5)
    assert all(abs(math.dist(p, q) - 6) < 1e-9 for p, q in ((e, f), (f, g), (g, hh), (hh, e))) and abs(math.dist(a, c) - 15) < 1e-9 and abs(math.dist(b, d) - 10) < 1e-9
    s = Svg(X(*c)[0] + 26, 2 * h * u + 52); s.poly([X(*p) for p in (e, f, g, hh)], fill=SHADE); s.poly([X(*p) for p in (a, b, c, d)])
    s.line(X(*a), X(*c), dash=True, w=1); s.line(X(*b), X(*d), dash=True, w=1)
    for p, n, dx, dy in ((a, 'A', -9, 13), (b, 'B', 6, 16), (c, 'C', 10, -3), (d, 'D', -8, -5), (e, 'E', -12, 4), (f, 'F', 0, 17), (g, 'G', 12, 6), (hh, 'H', 0, -8), (o, 'O', -14, 5)): s.text((X(*p)[0] + dx, X(*p)[1] + dy), n)
    return s.svg()


def fig25():
    s = Svg(250, 220); c, r = (125, 110), 92; V = [(c[0] + r * math.cos(math.radians(d)), c[1] - r * math.sin(math.radians(d))) for d in (240, 300, 0, 60, 120, 180)]
    s.poly([V[0], V[1], V[4]], fill=SHADE); s.poly(V)
    for p, n, dx, dy in zip(V, 'ABCDEF', (-5, 5, 12, 5, -5, -12), (17, 17, 5, -7, -7, 5)): s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


def fig26():
    s = Svg(290, 175); A_, B, C, D = (24, 146), (225, 146), (194, 26), (60, 26); O = (D[0] + (B[0] - D[0]) * 2 / 5, D[1] + 48)
    s.poly([A_, B, C, D]); s.line(A_, C, dash=True); s.line(B, D, dash=True); s.line((C[0] + 6, 26), (262, 26), dash=True, w=.9); s.line((B[0] + 6, 146), (262, 146), dash=True, w=.9); s.line((255, 28), (255, 144), w=1)
    for y, k in ((26, 1), (146, -1)): s.poly([(251, y + 8 * k), (255, y + k), (259, y + 8 * k)], fill=INK, w=1)
    s.text((271, 91), '20', italic=False)
    for p, n, dx, dy in ((A_, 'A', -9, 13), (B, 'B', 4, 17), (C, 'C', 0, -7), (D, 'D', -4, -7), (O, 'O', 13, 6)): s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


def fig30():
    s = Svg(240, 225); a, dx, dy = 118, 54, -54; A_, B = (24, 200), (24 + a, 200); D, C = (A_[0] + dx, A_[1] + dy), (B[0] + dx, B[1] + dy)
    E, F_, G, H = [(p[0], p[1] - a) for p in (A_, B, C, D)]; W = ((E[0] + G[0]) / 2, (E[1] + G[1]) / 2)
    s.poly([A_, B, C, D], fill=SHADE, w=.1)
    for p, q in ((A_, B), (B, C), (A_, E), (B, F_), (C, G), (E, F_), (F_, G), (G, H), (H, E), (W, A_), (W, B), (W, C)): s.line(p, q)
    for p in (A_, C, H): s.line(D, p, dash=True)
    s.line(E, G, dash=True, w=1); s.line(F_, H, dash=True, w=1); s.line(W, D, dash=True)
    s.text((G[0] + 11, (G[1] + C[1]) / 2 + 5), '6', italic=False); s.text((W[0], W[1] - 8), 'W')
    for p, n, x, y in ((A_, 'A', -2, 16), (B, 'B', 2, 16), (C, 'C', 11, 8), (D, 'D', -10, 3), (E, 'E', -10, 5), (F_, 'F', 10, 9), (G, 'G', 10, 0), (H, 'H', -9, 1)): s.text((p[0] + x, p[1] + y), n)
    return s.svg()


# ---------- zadania ----------
tw('1', 1, WYB + '\n\nLiczba $\\left(7^2\\cdot7^{\\frac12}\\right)^{\\frac15}$ jest równa',
   opcje={'A': '$\\sqrt[5]7$', 'B': '$\\sqrt[5]{49}$', 'C': '$\\sqrt[10]7$', 'D': '$\\sqrt7$'}, poprawna='D',
   bledy={'A': 'Przy mnożeniu potęg o tej samej podstawie wykładniki się dodaje: $2+\\tfrac12=\\tfrac52$, a nie mnoży.', 'B': 'To $7^{\\frac25}$; pominięty czynnik $7^{\\frac12}$ pod nawiasem.', 'C': 'To $7^{\\frac1{10}}$; pominięty czynnik $7^2$ pod nawiasem.'},
   hint=['Najpierw połącz obie potęgi w nawiasie, dodając wykładniki.', '$2+\\tfrac12=\\tfrac52$. Co się stanie z tym wykładnikiem po podniesieniu do potęgi $\\tfrac15$?'],
   rozwiazanie='$\\left(7^2\\cdot7^{\\frac12}\\right)^{\\frac15}=\\left(7^{\\frac52}\\right)^{\\frac15}=7^{\\frac12}=\\sqrt7$.')

tw('2', 1, 'Pani Lis kupiła obligacje Skarbu Państwa za $60\\,000$ zł oprocentowane $6\\%$ w skali roku. Odsetki są naliczane i kapitalizowane co rok.\n\n' + WYB + '\n\nWartość obligacji kupionych przez panią Lis będzie po dwóch latach równa', szerokie=1,
   opcje={'A': '$60\\,000\\cdot(1{,}6)^2$ zł', 'B': '$60\\,000\\cdot1{,}12$ zł', 'C': '$60\\,000\\cdot(1{,}06)^2$ zł', 'D': '$60\\,000\\cdot1{,}36$ zł'}, poprawna='C',
   bledy={'A': 'Wzrost o $6\\%$ to mnożenie przez $1{,}06$; mnożenie przez $1{,}6$ oznacza wzrost o $60\\%$.', 'B': 'Tak byłoby bez kapitalizacji. Odsetki za drugi rok liczy się od kwoty powiększonej już o odsetki za pierwszy rok.', 'D': 'Liczba $0{,}36$ to $0{,}6^2$; po dwóch latach mnożnik jest równy $1{,}06^2=1{,}1236$.'},
   hint=['Zapisz liczbę $106\\%$ w postaci dziesiętnej.', 'Każdy rok to jedno mnożenie przez $1{,}06$. Ile takich mnożeń będzie przez dwa lata?'],
   rozwiazanie='Po każdym roku kwota rośnie $1{,}06$ raza, więc po dwóch latach wartość obligacji to $60\\,000\\cdot1{,}06\\cdot1{,}06=60\\,000\\cdot(1{,}06)^2$ zł, czyli $67\\,416$ zł.')

UK = lambda a, b: '$\\begin{cases}' + a + '\\\\ ' + b + '\\end{cases}$'
tw('3', 1, 'Właścicielka księgarni kupiła w hurtowni $60$ egzemplarzy tej samej książki po $x$ zł za sztukę i $50$ jednakowych gier planszowych po $y$ zł za sztukę. Za zakupy w hurtowni zapłaciła $3550$ zł. Po doliczeniu marży $40\\%$ na każdą książkę i $20\\%$ na każdą grę ceny detaliczne książki i gry były jednakowe.\n\n' + WYB + '\n\nCenę książki $x$ oraz cenę gry $y$, jakie trzeba zapłacić w hurtowni, można obliczyć z układu równań', szerokie=1,
   opcje={'A': UK('60x+50y=3550', '1{,}4x=1{,}2y'), 'B': UK('60x+50y=3550', '0{,}4x=0{,}2y'), 'C': UK('x+y=3550', '1{,}4x=1{,}2y'), 'D': UK('x+y=3550', '0{,}4x=0{,}2y')}, poprawna='A',
   bledy={'B': 'Drugie równanie porównuje same marże, a równe mają być całe ceny detaliczne.', 'C': 'W pierwszym równaniu trzeba uwzględnić liczby sztuk: $60x+50y$.', 'D': 'Pominięte liczby sztuk ($60$ i $50$), a w drugim równaniu przyrównane same marże.'},
   hint=['Pierwsze równanie opisuje zapłatę w hurtowni. Pamiętaj o liczbie sztuk.', 'Marża $40\\%$ powiększa cenę do $140\\%$, a marża $20\\%$ do $120\\%$.'],
   rozwiazanie='Zakupy: $60x+50y=3550$. Ceny detaliczne: $1{,}4x$ i $1{,}2y$; są równe, więc $1{,}4x=1{,}2y$. To układ A, a jego rozwiązanie to $x=30$, $y=35$.')

tw('4', 1, 'Liczby rzeczywiste $x$ i $y$ są dodatnie oraz $x\\ne y$.\n\n' + WYB + '\n\nWyrażenie $\\dfrac1{x-y}-\\dfrac1{x+y}$ można przekształcić do postaci',
   opcje={'A': '$0$', 'B': '$\\dfrac{2y}{x^2-y^2}$', 'C': '$\\dfrac{2x}{x^2-y^2}$', 'D': '$-\\dfrac1{2y}$'}, poprawna='B',
   bledy={'A': 'Ułamki mają równe liczniki, ale różne mianowniki, więc ich różnica nie jest zerem.', 'C': 'Błąd znaku: odejmujemy cały drugi licznik, więc $(x+y)-(x-y)=2y$.', 'D': 'Odjęte mianowniki. Ułamki trzeba najpierw sprowadzić do wspólnego mianownika.'},
   hint=['Rozszerz pierwszy ułamek przez $x+y$, a drugi przez $x-y$.', 'Licznik różnicy to $(x+y)-(x-y)$. Uważaj na znak przed nawiasem.'],
   rozwiazanie='$\\dfrac1{x-y}-\\dfrac1{x+y}=\\dfrac{(x+y)-(x-y)}{(x-y)(x+y)}=\\dfrac{2y}{x^2-y^2}$.')

tw('5', 1, WYB + '\n\nWszystkich różnych liczb naturalnych pięciocyfrowych, w których zapisie dziesiętnym wszystkie cyfry są różne, jest',
   opcje={'A': '$9\\cdot8\\cdot7\\cdot6\\cdot5$', 'B': '$10\\cdot9\\cdot8\\cdot7\\cdot6$', 'C': '$9\\cdot10^4$', 'D': '$9\\cdot9\\cdot8\\cdot7\\cdot6$'}, poprawna='D',
   bledy={'A': 'Pominięta cyfra $0$: na drugim miejscu może ona stać, więc jest tam $9$ możliwości.', 'B': 'Policzone też zapisy zaczynające się od $0$; na pierwszym miejscu jest $9$ możliwości.', 'C': 'To liczba wszystkich liczb pięciocyfrowych, także z powtarzającymi się cyframi.'},
   hint=['Wypełniaj kolejne miejsca od lewej. Której cyfry nie można postawić na początku?', 'Od drugiego miejsca zero jest już dozwolone, ale użytych cyfr nie można powtórzyć.'],
   rozwiazanie='Pierwsza cyfra: $9$ możliwości (bez $0$). Druga: $9$ (z $0$, bez użytej cyfry). Kolejne: $8$, $7$ i $6$. Razem $9\\cdot9\\cdot8\\cdot7\\cdot6=27\\,216$.')

tw('6', 1, 'Funkcja $f$ jest określona wzorem $f(x)=-\\log_3x$ dla wszystkich liczb rzeczywistych dodatnich $x$.\n\n' + WYB + '\n\nWartość funkcji $f$ dla argumentu $x=\\sqrt{27}$ jest równa',
   opcje={'A': '$\\tfrac32$', 'B': '$\\left(-\\tfrac23\\right)$', 'C': '$\\left(-\\tfrac32\\right)$', 'D': '$(-3)$'}, poprawna='C',
   bledy={'A': 'Pominięty minus stojący przed logarytmem.', 'B': 'Odwrócony wykładnik: $\\sqrt{27}=\\left(3^3\\right)^{\\frac12}=3^{\\frac32}$.', 'D': 'To $-\\log_327$; pominięty pierwiastek.'},
   hint=['Zapisz $\\sqrt{27}$ jako potęgę trójki.', '$27=3^3$, a pierwiastek kwadratowy to potęga o wykładniku $\\tfrac12$.'],
   rozwiazanie='$f(\\sqrt{27})=-\\log_3\\sqrt{27}=-\\log_33^{\\frac32}=-\\tfrac32$.')

W7 = 'W kartezjańskim układzie współrzędnych $(x,y)$ przedstawiono fragment wykresu funkcji kwadratowej $f(x)=ax^2+bx+c$. Wierzchołek paraboli, która jest wykresem funkcji $f$, ma współrzędne $(3,2)$. Jeden z punktów przecięcia paraboli z osią $Ox$ układu współrzędnych ma współrzędne $(2,0)$.'
tw('7.1', 1, '**Zapisz zbiór wszystkich wartości funkcji $f$.**', wstep=W7, rysunek=fig7(),
   luki=[luka('Zbiorem wartości funkcji $f$ jest przedział', '(-∞,2]', '(-∞,2]', '(-∞,2>', '(-oo,2]', '(-inf,2]')],
   bledy_luk={'1': {'(-∞,2)': 'Liczba $2$ jest wartością funkcji: $f(3)=2$, więc przedział jest z prawej strony domknięty.', '[2,+∞)': 'Ramiona paraboli są skierowane w dół, więc $2$ jest wartością największą.', '(-∞,3]': 'Liczba $3$ to argument, dla którego funkcja ma wartość największą.'}},
   hint=['Czy ta funkcja ma wartość największą, czy najmniejszą? Spójrz na kierunek ramion.', 'Najwyższym punktem paraboli jest wierzchołek $(3,2)$. Która współrzędna jest wartością funkcji?'],
   rozwiazanie='Wierzchołek $(3,2)$ jest najwyższym punktem paraboli, a ramiona są skierowane w dół. Zbiorem wartości jest $(-\\infty,2]$.')

tw('7.2', 2, '**Wyznacz wzór funkcji kwadratowej $f$ w postaci kanonicznej. Zapisz obliczenia.**', wstep=W7, rysunek=fig7(),
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $f(x)=-2(x-3)^2+2$.'},
            {'pkt': 1, 'kryterium': 'Zapis $f(x)=a(x-3)^2+2$ albo $f(x)=a(x-2)(x-4)$, albo postać ogólna $f(x)=-2x^2+12x-16$.'}],
   hint=['Wstaw współrzędne wierzchołka do postaci $f(x)=a(x-p)^2+q$. Która liczba pozostaje nieznana?', 'Skorzystaj z tego, że $f(2)=0$.'],
   rozwiazanie='Wierzchołek $(3,2)$: $f(x)=a(x-3)^2+2$. Punkt $(2,0)$ należy do wykresu: $a(2-3)^2+2=0$, więc $a=-2$. Zatem $f(x)=-2(x-3)^2+2$.')

tw('8', 1, 'Dana jest nierówność kwadratowa $$(2x-10)(x+k)<0$$ z niewiadomą $x$ i parametrem $k\\in\\mathbb R$. Rozwiązaniem tej nierówności jest przedział $(-4,5)$.\n\n' + WYB + '\n\nLiczba $k$ jest równa',
   opcje={'A': '$4$', 'B': '$(-4)$', 'C': '$5$', 'D': '$(-5)$'}, poprawna='A',
   bledy={'B': 'Miejscem zerowym czynnika $x+k$ jest $-k$. Skoro $-k=-4$, to $k=4$.', 'C': 'Dla $k=5$ przedziałem rozwiązań byłby $(-5,5)$.', 'D': 'Miejsce zerowe $5$ pochodzi od czynnika $2x-10$, a nie od $x+k$.'},
   hint=['Dla jakiego $x$ czynnik $2x-10$ jest zerem? Czy ta liczba jest końcem przedziału?', 'Drugi koniec, $-4$, musi być miejscem zerowym czynnika $x+k$.'],
   rozwiazanie='Miejsca zerowe lewej strony to $5$ (z czynnika $2x-10$) i $-k$. Końcami przedziału są $-4$ i $5$, więc $-k=-4$, czyli $k=4$.')

tw('9', 1, 'Dana jest funkcja kwadratowa $f(x)=ax^2+bx+c$, gdzie $a$, $b$ i $c$ są liczbami rzeczywistymi takimi, że $a\\ne0$ oraz $c>0$. Funkcja $f$ nie ma miejsc zerowych.\n\n**Dokończ zdanie tak, aby było prawdziwe. Wybierz odpowiedź A albo B oraz jej uzasadnienie 1., 2. albo 3.**\n\nWykres funkcji $f$ leży w całości\n\n**A.** nad osią $Ox$, **B.** pod osią $Ox$,\n\nponieważ\n\n**1.** $a<0$ i $b^2-4ac<0$.\n\n**2.** $a>0$ i $b^2-4ac=0$.\n\n**3.** $a>0$ i $b^2-4ac<0$.',
   luki=[luka('Litera (A albo B):', 'A', 'A', 'a'), luka('Numer (1, 2 albo 3):', '3', '3', '3.')],
   schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: A3.'}],
   bledy_luk={'1': {'B': '$f(0)=c>0$, więc punkt $(0,c)$ wykresu leży nad osią $Ox$, a wykres nie przecina tej osi.'},
              '2': {'1': 'Przy $a<0$ ramiona są skierowane w dół i wykres nie mógłby leżeć w całości nad osią $Ox$.', '2': 'Gdy $b^2-4ac=0$, funkcja ma jedno miejsce zerowe, a z założenia nie ma żadnego.'}},
   hint=['Oblicz $f(0)$. Jaki znak ma ta wartość?', 'Parabola bez miejsc zerowych leży po jednej stronie osi $Ox$. Jaki musi być wtedy wyróżnik?'],
   rozwiazanie='Punkt $(0,c)$ należy do wykresu i leży nad osią $Ox$, bo $c>0$. Wykres nie przecina osi $Ox$, więc cały leży nad nią. Ramiona są zatem skierowane w górę ($a>0$), a wyróżnik jest ujemny. Odpowiedź A3.')

tw('10', 1, 'Dany jest układ równań $$\\begin{cases}y=x+2\\\\y=-x-2\\end{cases}$$ Na którym z rysunków A–D przedstawiona jest interpretacja geometryczna tego układu równań? Wybierz właściwą odpowiedź spośród podanych.',
   opcje={k: fig10(v) for k, v in P10.items()}, poprawna='B',
   bledy={'A': 'Tu obie proste przecinają oś $Oy$ w punkcie $(0,2)$, a prosta $y=-x-2$ przecina ją w $(0,-2)$.', 'C': 'Tu obie proste przecinają oś $Oy$ w punkcie $(0,-2)$, a prosta $y=x+2$ przecina ją w $(0,2)$.', 'D': 'Tu prosta rosnąca przechodzi przez $(0,-2)$, a malejąca przez $(0,2)$; w układzie jest odwrotnie.'},
   hint=['Wyraz wolny mówi, gdzie prosta przecina oś $Oy$. Ustal te punkty dla obu prostych.', 'Porównaj prawe strony: $x+2=-x-2$. Gdzie leży punkt wspólny?'],
   rozwiazanie='$x+2=-x-2$ daje $x=-2$, $y=0$, więc proste przecinają się w punkcie $(-2,0)$. Prosta rosnąca przecina oś $Oy$ w $(0,2)$, a malejąca w $(0,-2)$ – rysunek B.')

tw('11', 1, 'Dany jest wielomian $W$ określony wzorem $W(x)=x^3+4x^2-5x-20$ dla każdej liczby rzeczywistej $x$.\n\n' + WYB + '\n\nWielomian $W$ przy rozkładzie na czynniki ma postać', szerokie=1,
   opcje={'A': '$W(x)=(x-4)(x^2-5)$', 'B': '$W(x)=(x-4)(x^2+5)$', 'C': '$W(x)=(x+4)(x^2-5)$', 'D': '$W(x)=(x+4)(x^2+5)$'}, poprawna='C',
   bledy={'A': 'Po wymnożeniu wyraz z $x^2$ to $-4x^2$, a powinien być $+4x^2$.', 'B': 'Po wymnożeniu otrzymujemy $x^3-4x^2+5x-20$.', 'D': 'Po wymnożeniu otrzymujemy $x^3+4x^2+5x+20$.'},
   hint=['Z pierwszych dwóch wyrazów wyłącz $x^2$. Co można wyłączyć z dwóch następnych?', '$-5x-20=-5(x+4)$, więc w obu parach pojawia się ten sam nawias.'],
   rozwiazanie='$x^3+4x^2-5x-20=x^2(x+4)-5(x+4)=(x+4)(x^2-5)$.')

tw('12', 1, WYB + '\n\nRównanie $\\dfrac{(x-5)(3x+2)}{(x+5)(2-3x)}=0$ w zbiorze liczb rzeczywistych ma dokładnie',
   opcje={'A': 'jedno rozwiązanie.', 'B': 'dwa rozwiązania.', 'C': 'trzy rozwiązania.', 'D': 'cztery rozwiązania.'}, poprawna='B',
   bledy={'A': 'Z dziedziny wykluczamy $-5$ i $\\tfrac23$. Miejsca zerowe licznika to $5$ i $-\\tfrac23$, więc oba są rozwiązaniami.', 'C': 'Liczby zerujące mianownik nie są rozwiązaniami: nie należą do dziedziny.', 'D': 'Policzone miejsca zerowe licznika i mianownika razem; rozwiązaniami są tylko te miejsca zerowe licznika, które należą do dziedziny.'},
   hint=['Wypisz osobno liczby zerujące mianownik i liczby zerujące licznik.', 'Mianownik jest zerem dla $-5$ i $\\tfrac23$, a licznik dla $5$ i $-\\tfrac23$. Porównaj znaki.'],
   rozwiazanie='Dziedzina: $x\\ne-5$ i $x\\ne\\tfrac23$. Licznik zeruje się dla $x=5$ i $x=-\\tfrac23$. Obie liczby należą do dziedziny, więc równanie ma dwa rozwiązania.')

tw('13', 1, 'Dana jest nierówność $$3-\\frac x4\\ge\\frac x3-4$$\n\n' + WYB + '\n\nNajwiększą liczbą całkowitą, która spełnia tę nierówność, jest',
   opcje={'A': '$(-12)$', 'B': '$11$', 'C': '$12$', 'D': '$13$'}, poprawna='C',
   bledy={'A': 'Błąd znaku: z $-7x\\ge-84$ wynika $x\\le12$.', 'B': 'Nierówność jest nieostra, więc $12$ też ją spełnia: $3-3\\ge4-4$.', 'D': 'Dla $x=13$ lewa strona to $-\\tfrac14$, a prawa $\\tfrac13$; nierówność nie jest spełniona.'},
   hint=['Znajdź liczbę, która usunie oba mianowniki naraz.', 'Po pomnożeniu przez $12$: $36-3x\\ge4x-48$.'],
   rozwiazanie='$36-3x\\ge4x-48$, $-7x\\ge-84$, $x\\le12$. Największą liczbą całkowitą spełniającą ten warunek jest $12$.')

tw('14', 2, '**Wykaż, że dla każdej liczby naturalnej $n$ liczba $3n^2+15n$ jest podzielna przez $6$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie: postać $3n(n+5)$ i uzasadnienie, że iloczyn $n(n+5)$ jest parzysty, albo pełne rozpatrzenie obu przypadków: $n=2k$ oraz $n=2k+1$.'},
            {'pkt': 1, 'kryterium': 'Postać $3n(n+5)$ albo poprawne rozpatrzenie jednego z przypadków.'}],
   uwagi=['Sprawdzenie tezy tylko dla wybranych $n$ daje $0$ pkt.'],
   hint=['Zapisz wyrażenie jako iloczyn. Podzielność przez $3$ będzie wtedy widoczna.', 'Zostaje podzielność $n(n+5)$ przez $2$. Rozważ osobno $n$ parzyste i $n$ nieparzyste.'],
   rozwiazanie='$3n^2+15n=3n(n+5)$. Liczby $n$ i $n+5$ różnią się o liczbę nieparzystą, więc jedna z nich jest parzysta. Zatem $n(n+5)=2k$ dla pewnej liczby naturalnej $k$ i $3n(n+5)=6k$, czyli liczba $3n^2+15n$ jest podzielna przez $6$.')

tw('15', 1, PF, wstep='Dany jest ciąg $(a_n)$ określony wzorem $a_n=3n^2-2n$ dla każdej liczby naturalnej $n\\ge1$.',
   stwierdzenia=['Ciąg $(a_n)$ jest rosnący.', 'Siódmy wyraz ciągu $(a_n)$ jest równy $427$.'], poprawna='PF',
   bledy_pf={'1': '$a_{n+1}-a_n=6n+1>0$, więc każdy wyraz jest większy od poprzedniego.', '2': '$a_7=3\\cdot49-14=133$. Do kwadratu podnosimy tylko $n$, a nie $3n$.'},
   hint=['Zbadaj znak różnicy $a_{n+1}-a_n$.', 'W wyrażeniu $3n^2$ najpierw wykonujemy potęgowanie: $3\\cdot7^2=3\\cdot49$.'],
   rozwiazanie='$a_{n+1}-a_n=3(n+1)^2-2(n+1)-3n^2+2n=6n+1>0$, więc ciąg jest rosnący (P). $a_7=3\\cdot49-14=133\\ne427$ (F).')

tw('16', 1, 'Pięciowyrazowy ciąg $\\left(5,\\ \\frac72,\\ x,\\ y,\\ -1\\right)$ jest arytmetyczny.\n\n' + WYB + '\n\nLiczby $x$ oraz $y$ są równe', szerokie=1,
   opcje={'A': '$x=\\tfrac12$ oraz $y=2$', 'B': '$x=2$ oraz $y=-\\tfrac12$', 'C': '$x=-2$ oraz $y=\\tfrac12$', 'D': '$x=2$ oraz $y=\\tfrac12$'}, poprawna='D',
   bledy={'A': 'Zamieniona kolejność: ciąg maleje, więc $x>y$.', 'B': 'Błąd rachunku: $2-\\tfrac32=\\tfrac12$.', 'C': 'Błąd znaku: $\\tfrac72-\\tfrac32=2$.'},
   hint=['Od drugiego wyrazu odejmij pierwszy. Czy ciąg rośnie, czy maleje?', '$r=-\\tfrac32$. Dodawaj tę liczbę do kolejnych wyrazów.'],
   rozwiazanie='$r=\\tfrac72-5=-\\tfrac32$. $x=\\tfrac72-\\tfrac32=2$, $y=2-\\tfrac32=\\tfrac12$. Sprawdzenie: $\\tfrac12-\\tfrac32=-1$.')

tw('17', 2, 'Dany jest ciąg geometryczny $(a_n)$, określony dla każdej liczby naturalnej $n\\ge1$. W tym ciągu $a_1=3$, $a_2=-6$, $a_3=12$.\n\n**Dokończ zdanie. Wybierz dwie odpowiedzi tak, aby dla każdej z nich dokończenie poniższego zdania było prawdziwe.**\n\nWzór ogólny ciągu $(a_n)$ ma postać\n\nA. $a_n=3\\cdot(-2)^n$\n\nB. $a_n=3\\cdot(-2)^{n-1}$\n\nC. $a_n=3\\cdot2^{n-1}$\n\nD. $a_n=-3\\cdot\\dfrac{(-2)^n}2$\n\nE. $a_n=3\\cdot\\dfrac{(-2)^n}2$\n\nF. $a_n=-3\\cdot(-2)^n\\cdot2$',
   luki=[luka('Pierwsza litera:', 'B', 'B', 'b', 'D', 'd'), luka('Druga litera:', 'D', 'D', 'd', 'B', 'b')],
   schemat=[{'pkt': 2, 'kryterium': 'Dwie odpowiedzi, obie poprawne: B i D.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
   uwagi=['Kolejność liter nie ma znaczenia; wpisz dwie różne litery.'],
   bledy_luk={str(i): {'A': 'Dla $n=1$ ten wzór daje $-6$, a $a_1=3$.', 'C': 'Dla $n=2$ ten wzór daje $6$, a $a_2=-6$. Iloraz ciągu to $-2$.', 'E': 'Dla $n=1$ ten wzór daje $-3$, a $a_1=3$.', 'F': 'Dla $n=1$ ten wzór daje $12$, a $a_1=3$.'} for i in (1, 2)},
   hint=['Oblicz iloraz ciągu i zapisz wzór ogólny z definicji.', 'Drugi wzór wygląda inaczej, ale musi dawać te same wyrazy. Sprawdź $n=1$ i $n=2$.'],
   rozwiazanie='$q=\\tfrac{-6}3=-2$, więc $a_n=3\\cdot(-2)^{n-1}$ (B). Ponieważ $(-2)^{n-1}=\\dfrac{(-2)^n}{-2}$, mamy też $a_n=3\\cdot\\dfrac{(-2)^n}{-2}=-3\\cdot\\dfrac{(-2)^n}2$ (D).')

tw('18', 1, 'Kąt $\\alpha$ jest ostry oraz $\\dfrac1{\\sin^2\\alpha}+\\dfrac1{\\cos^2\\alpha}=\\dfrac{25}4$.\n\n' + WYB + '\n\nWartość wyrażenia $\\sin\\alpha\\cdot\\cos\\alpha$ jest równa',
   opcje={'A': '$\\tfrac25$', 'B': '$\\tfrac52$', 'C': '$\\tfrac4{25}$', 'D': '$\\tfrac{25}4$'}, poprawna='A',
   bledy={'B': 'To odwrotność szukanej liczby. Iloczyn sinusa i cosinusa jest mniejszy od $1$.', 'C': 'To $\\sin^2\\alpha\\cdot\\cos^2\\alpha$; trzeba jeszcze wyciągnąć pierwiastek.', 'D': 'To $\\tfrac1{\\sin^2\\alpha\\cos^2\\alpha}$; trzeba odwrócić ułamek i wyciągnąć pierwiastek.'},
   hint=['Wspólnym mianownikiem jest $\\sin^2\\alpha\\cdot\\cos^2\\alpha$. Co otrzymasz w liczniku?', 'Z jedynki trygonometrycznej $\\dfrac1{\\sin^2\\alpha\\cos^2\\alpha}=\\dfrac{25}4$.'],
   rozwiazanie='$\\dfrac1{\\sin^2\\alpha}+\\dfrac1{\\cos^2\\alpha}=\\dfrac{\\cos^2\\alpha+\\sin^2\\alpha}{\\sin^2\\alpha\\cos^2\\alpha}=\\dfrac1{(\\sin\\alpha\\cos\\alpha)^2}=\\dfrac{25}4$, więc $(\\sin\\alpha\\cos\\alpha)^2=\\tfrac4{25}$. Kąt jest ostry, zatem $\\sin\\alpha\\cos\\alpha=\\tfrac25$.')

tw('19', 1, 'Punkty $A$, $B$, $C$ leżą na okręgu o środku $O$. Ponadto $|\\sphericalangle AOC|=146^\\circ$ oraz $|\\sphericalangle BOA|=104^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta wewnętrznego $BAC$ trójkąta $ABC$ jest równa', rysunek=fig19(),
   opcje={'A': '$73^\\circ$', 'B': '$52^\\circ$', 'C': '$55^\\circ$', 'D': '$110^\\circ$'}, poprawna='C',
   bledy={'A': 'To miara kąta $ABC$, opartego na tym samym łuku co kąt $AOC$.', 'B': 'To miara kąta $ACB$, opartego na tym samym łuku co kąt $BOA$.', 'D': 'To miara kąta środkowego $BOC$; kąt wpisany $BAC$ jest dwa razy mniejszy.'},
   hint=['Na którym łuku jest oparty kąt $BAC$? Znajdź kąt środkowy oparty na tym samym łuku.', '$|\\sphericalangle BOC|=360^\\circ-146^\\circ-104^\\circ$.'],
   rozwiazanie='$|\\sphericalangle BOC|=360^\\circ-146^\\circ-104^\\circ=110^\\circ$. Kąt wpisany $BAC$ jest oparty na tym samym łuku $BC$, więc ma miarę $\\tfrac{110^\\circ}2=55^\\circ$.')

tw('20', 4, 'Do ogrodzenia trzech boków ogródka w kształcie prostokąta przeznaczono siatkę o długości $36$ m. Czwarty bok tego ogródka będzie przylegał do muru, który w tym miejscu jest linią prostą (zobacz rysunek).\n\n**Oblicz wymiary $a$ i $b$ ogródka tak, aby jego powierzchnia była największa. Zapisz obliczenia.**', rysunek=fig20(),
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i oba wymiary: $a=9$ m, $b=18$ m.'},
            {'pkt': 3, 'kryterium': 'Wzór funkcji pola jednej zmiennej z dziedziną, np. $a\\in(0,18)$, i pierwsza współrzędna wierzchołka: $a=9$ (albo $b=18$).'},
            {'pkt': 2, 'kryterium': 'Wzór funkcji pola jednej zmiennej: $P(a)=a(36-2a)$ albo $P(b)=\\tfrac12b(36-b)$.'},
            {'pkt': 1, 'kryterium': 'Związek między wymiarami: $2a+b=36$.'}],
   hint=['Zapisz długość siatki za pomocą $a$ i $b$. Pamiętaj, że przy murze siatki nie ma.', 'Z równości $2a+b=36$ wyznacz $b$ i zapisz pole jako funkcję zmiennej $a$.'],
   rozwiazanie='$2a+b=36$, więc $b=36-2a$, gdzie $a\\in(0,18)$. $P(a)=a(36-2a)=-2a^2+36a$. Parabola ma ramiona skierowane w dół, a jej wierzchołek leży w $a=\\dfrac{-36}{2\\cdot(-2)}=9\\in(0,18)$. Wtedy $b=36-18=18$. Wymiary: $a=9$ m, $b=18$ m.')

tw('21', 1, 'Dany jest kwadrat $ABCD$ o boku długości $6$. Z wierzchołka $A$ zakreślono koło o promieniu równym długości boku kwadratu (zobacz rysunek).\n\n' + WYB + '\n\nPole powierzchni części wspólnej koła i kwadratu jest równe', rysunek=fig21(),
   opcje={'A': '$3\\pi$', 'B': '$9\\pi$', 'C': '$9\\sqrt2\\pi$', 'D': '$36\\pi$'}, poprawna='B',
   bledy={'A': 'To długość łuku $BD$: $\\tfrac14\\cdot2\\pi\\cdot6$. Pole koła to $\\pi r^2$.', 'C': 'Promień jest równy $6$; przekątna kwadratu nie jest tu potrzebna.', 'D': 'To pole całego koła, a część wspólna to jego ćwiartka.'},
   hint=['Kąt przy wierzchołku $A$ jest prosty. Jaki to ułamek kąta pełnego?', 'Pole całego koła to $36\\pi$.'],
   rozwiazanie='Kąt przy wierzchołku $A$ ma $90^\\circ$, więc część wspólna to ćwierć koła o promieniu $6$: $\\tfrac14\\cdot\\pi\\cdot6^2=9\\pi$.')

tw('22', 1, 'Odcinki $AC$ i $BD$ przecinają się w punkcie $O$. Ponadto $|AD|=3$ i $|OD|=|BC|=6$. Kąty $ODA$ i $BCO$ są proste (zobacz rysunek).\n\n' + WYB + '\n\nDługość odcinka $OC$ jest równa', rysunek=fig22(),
   opcje={'A': '$9$', 'B': '$3\\sqrt5$', 'C': '$6\\sqrt5$', 'D': '$12$'}, poprawna='D',
   bledy={'A': 'Różnice boków nie są zachowane; w trójkątach podobnych równe są stosunki: $\\tfrac{|OC|}6=\\tfrac63$.', 'B': 'To długość odcinka $AO$: $\\sqrt{3^2+6^2}$.', 'C': 'To długość odcinka $OB$: $\\sqrt{6^2+12^2}$.'},
   hint=['Znajdź dwa trójkąty podobne. Które kąty mają równe?', 'Bok $BC$ odpowiada bokowi $AD$, a bok $OC$ bokowi $OD$. Skala to $\\tfrac63$.'],
   rozwiazanie='Trójkąty $ODA$ i $OCB$ są podobne (kąty proste i kąty wierzchołkowe przy $O$). $\\dfrac{|OC|}{|OD|}=\\dfrac{|BC|}{|AD|}$, czyli $\\dfrac{|OC|}6=\\dfrac63$, więc $|OC|=12$.')

tw('23', 2, 'Przekątne równoległoboku $ABCD$ mają długości: $|AC|=15$ oraz $|BD|=10$. Wierzchołki $E$, $F$, $G$ oraz $H$ rombu $EFGH$ leżą na bokach równoległoboku $ABCD$ (zobacz rysunek). Boki tego rombu są równoległe do przekątnych równoległoboku.\n\n**Oblicz długość boku rombu $EFGH$. Zapisz obliczenia.**', rysunek=fig23(),
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: bok rombu ma długość $6$.'},
            {'pkt': 1, 'kryterium': 'Zależność między odcinkami z podobieństwa trójkątów, np. $\\dfrac{|AF|}{|EF|}=\\dfrac{|AB|}{|BD|}$ albo $\\dfrac{|BF|}{|FG|}=\\dfrac{|AB|}{|AC|}$.'}],
   hint=['Poszukaj trójkątów podobnych, w których jednym z boków jest bok rombu, a odpowiadającym mu bokiem przekątna równoległoboku.', 'Jeśli $x$ to bok rombu, to $\\tfrac{|AF|}{|AB|}=\\tfrac x{10}$ oraz $\\tfrac{|BF|}{|AB|}=\\tfrac x{15}$. Ile jest równa suma tych ułamków?'],
   rozwiazanie='Niech $x$ będzie długością boku rombu. $EF\\parallel BD$, więc trójkąty $AFE$ i $ABD$ są podobne: $\\tfrac{|AF|}{|AB|}=\\tfrac x{10}$. $FG\\parallel AC$, więc trójkąty $BFG$ i $BAC$ są podobne: $\\tfrac{|BF|}{|AB|}=\\tfrac x{15}$. Ponieważ $|AF|+|BF|=|AB|$, mamy $\\tfrac x{10}+\\tfrac x{15}=1$, $\\tfrac{5x}{30}=1$, $x=6$.')

tw('24', 2, 'Dany jest trójkąt $ABC$, w którym $|AC|=7$, $|AB|=5$, $\\cos\\sphericalangle BAC=\\dfrac35$.\n\n**Oblicz pole trójkąta $ABC$. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P=14$.'},
            {'pkt': 1, 'kryterium': 'Obliczenie $\\sin\\sphericalangle BAC=\\tfrac45$ albo wysokości opuszczonej na bok $AC$: $h=4$, albo $|BC|^2=32$.'}],
   uwagi=['Zapis $P=\\tfrac12\\cdot5\\cdot7$ byłby poprawny tylko dla kąta prostego przy wierzchołku $A$.'],
   hint=['Znasz dwa boki i cosinus kąta między nimi. Jaka funkcja tego kąta występuje we wzorze na pole?', 'Z jedynki trygonometrycznej: $\\sin^2\\alpha=1-\\tfrac9{25}$.'],
   rozwiazanie='Oznaczmy $\\alpha=\\sphericalangle BAC$. $\\sin^2\\alpha=1-\\left(\\tfrac35\\right)^2=\\tfrac{16}{25}$, a sinus kąta trójkąta jest dodatni, więc $\\sin\\alpha=\\tfrac45$. $P=\\tfrac12\\cdot5\\cdot7\\cdot\\tfrac45=14$.')

W25 = 'Dany jest sześciokąt foremny $ABCDEF$ o polu równym $24\\sqrt3$ (zobacz rysunek).'
tw('25.1', 1, WYB + '\n\nPole trójkąta $ABE$ jest równe', wstep=W25, rysunek=fig25(),
   opcje={'A': '$8$', 'B': '$8\\sqrt3$', 'C': '$16$', 'D': '$16\\sqrt3$'}, poprawna='B',
   bledy={'A': 'Zgubiony czynnik $\\sqrt3$: $|AE|=4\\sqrt3$.', 'C': 'Przyprostokątnymi są $AB$ i $AE$; odcinek $BE$ długości $8$ to przeciwprostokątna.', 'D': 'To pole prostokąta $ABDE$; trójkąt $ABE$ jest jego połową.'},
   hint=['Podziel sześciokąt na sześć trójkątów równobocznych i oblicz bok z pola jednego z nich.', 'Bok ma długość $4$, a trójkąt $ABE$ jest prostokątny z kątem prostym przy $A$.'],
   rozwiazanie='Pole jednego z sześciu trójkątów równobocznych to $4\\sqrt3$, więc $\\tfrac{a^2\\sqrt3}4=4\\sqrt3$ i $a=4$. W trójkącie prostokątnym $ABE$: $|AB|=4$, $|BE|=8$, $|AE|=4\\sqrt3$. Pole: $\\tfrac12\\cdot4\\cdot4\\sqrt3=8\\sqrt3$.')

tw('25.2', 1, WYB + '\n\nDługość odcinka $AE$ jest równa', wstep=W25, rysunek=fig25(),
   opcje={'A': '$4$', 'B': '$8$', 'C': '$4\\sqrt3$', 'D': '$8\\sqrt3$'}, poprawna='C',
   bledy={'A': 'To długość boku sześciokąta.', 'B': 'To długość dłuższej przekątnej, na przykład $BE$.', 'D': 'To dwa razy za dużo: $|AE|=a\\sqrt3$, gdzie $a=4$.'},
   hint=['Z równania $6\\cdot\\tfrac{a^2\\sqrt3}4=24\\sqrt3$ oblicz długość boku.', 'Odcinek $AE$ łączy co drugi wierzchołek. Składa się z dwóch wysokości trójkątów równobocznych o boku $4$.'],
   rozwiazanie='$6\\cdot\\tfrac{a^2\\sqrt3}4=24\\sqrt3$, więc $a^2=16$, $a=4$. Krótsza przekątna sześciokąta foremnego to $a\\sqrt3$, czyli $|AE|=4\\sqrt3$.')

tw('26', 1, 'Dany jest trapez $ABCD$, w którym $AB\\parallel CD$ oraz przekątne $AC$ i $BD$ przecinają się w punkcie $O$ (zobacz rysunek). Wysokość tego trapezu jest równa $20$. Obwód trójkąta $ABO$ jest równy $72$, a obwód trójkąta $CDO$ jest równy $48$.\n\n' + WYB + '\n\nWysokość trójkąta $ABO$ poprowadzona z punktu $O$ jest równa', rysunek=fig26(),
   opcje={'A': '$4$', 'B': '$8$', 'C': '$10$', 'D': '$12$'}, poprawna='D',
   bledy={'A': 'To jedna z pięciu równych części wysokości $20$, a na trójkąt $ABO$ przypadają trzy takie części.', 'B': 'To wysokość mniejszego trójkąta $CDO$.', 'C': 'Punkt $O$ nie leży w połowie wysokości, bo trójkąty nie są przystające.'},
   hint=['Stosunek obwodów trójkątów podobnych jest równy skali podobieństwa.', 'Skala to $\\tfrac{72}{48}=\\tfrac32$, więc wysokości można oznaczyć przez $3h$ i $2h$.'],
   rozwiazanie='$AB\\parallel CD$, więc trójkąty $ABO$ i $CDO$ są podobne w skali $\\tfrac{72}{48}=\\tfrac32$. Ich wysokości z punktu $O$ to $3h$ i $2h$, a $3h+2h=20$. Stąd $h=4$, a wysokość trójkąta $ABO$ jest równa $12$.')

tw('27', 1, 'Na płaszczyźnie, w kartezjańskim układzie współrzędnych $(x,y)$, dany jest okrąg $\\mathcal O$ o równaniu $$(x-4)^2+(y+4)^2=25$$\n\n' + WYB + '\n\nOkrąg $\\mathcal O$ przecina oś $Oy$ w punktach o współrzędnych', szerokie=1,
   opcje={'A': '$(0,1)$ i $(0,7)$.', 'B': '$(0,-7)$ i $(0,-1)$.', 'C': '$(1,0)$ i $(7,0)$.', 'D': '$(0,-1)$ i $(0,7)$.'}, poprawna='B',
   bledy={'A': 'Tak byłoby dla czynnika $(y-4)^2$. Z $y+4=3$ wynika $y=-1$.', 'C': 'To punkty przecięcia okręgu z osią $Ox$.', 'D': 'Z $y+4=-3$ wynika $y=-7$, a nie $7$.'},
   hint=['Którą współrzędną znasz, gdy punkt leży na osi $Oy$?', 'Dla $x=0$ mamy $16+(y+4)^2=25$. Pamiętaj o dwóch rozwiązaniach.'],
   rozwiazanie='Dla $x=0$: $16+(y+4)^2=25$, $(y+4)^2=9$, więc $y+4=3$ lub $y+4=-3$. Stąd $y=-1$ lub $y=-7$: punkty $(0,-7)$ i $(0,-1)$.')

tw('28', 1, 'Na płaszczyźnie, w kartezjańskim układzie współrzędnych $(x,y)$, dane są proste $k$ oraz $l$ o równaniach $$\\begin{aligned}&k\\colon\\ y=\\tfrac12x-3\\\\&l\\colon\\ y=\\tfrac12x+4\\end{aligned}$$\n\n' + WYB + '\n\nProste $k$ oraz $l$', szerokie=1,
   opcje={'A': 'są prostopadłe.', 'B': 'się pokrywają.', 'C': 'nie mają punktów wspólnych.', 'D': 'przecinają się w punkcie $P=(0,4)$.'}, poprawna='C',
   bledy={'A': 'Proste są prostopadłe, gdy iloczyn ich współczynników kierunkowych jest równy $-1$, a tutaj to $\\tfrac14$.', 'B': 'Proste mają różne wyrazy wolne, więc przecinają oś $Oy$ w różnych punktach.', 'D': 'Punkt $(0,4)$ leży na prostej $l$, ale nie na $k$: dla $x=0$ prosta $k$ przechodzi przez $(0,-3)$.'},
   hint=['Zwróć uwagę na liczby stojące przed $x$. Co mówią o kierunku prostych?', 'Proste są równoległe. Czy przecinają oś $Oy$ w tym samym punkcie?'],
   rozwiazanie='Współczynniki kierunkowe są równe, więc proste są równoległe. Wyrazy wolne $-3$ i $4$ są różne, więc proste się nie pokrywają. Nie mają zatem punktów wspólnych.')

tw('29', 1, 'Na płaszczyźnie, w kartezjańskim układzie współrzędnych $(x,y)$, dane są punkty $A=(2,1)$ i $B=(m,3m)$, gdzie $m$ jest liczbą rzeczywistą, oraz prosta $k$ o równaniu $y=2x-5$.\n\n' + WYB + '\n\nProsta przechodząca przez punkty $A$ i $B$ jest równoległa do prostej $k$, gdy',
   opcje={'A': '$m=-3$', 'B': '$m=\\tfrac13$', 'C': '$m=\\tfrac47$', 'D': '$m=2$'}, poprawna='A',
   bledy={'B': 'Wtedy $B=\\left(\\tfrac13,1\\right)$ i prosta $AB$ jest pozioma.', 'C': 'Wtedy prosta $AB$ ma współczynnik kierunkowy $-\\tfrac12$, czyli jest prostopadła do $k$.', 'D': 'Wtedy $B=(2,6)$ i prosta $AB$ jest pionowa.'},
   hint=['Zapisz współczynnik kierunkowy prostej $AB$ jako iloraz różnic współrzędnych.', 'Ma on być równy $2$, więc $3m-1=2(m-2)$.'],
   rozwiazanie='Współczynnik kierunkowy prostej $AB$: $\\dfrac{3m-1}{m-2}=2$, czyli $3m-1=2m-4$, $m=-3$. Wtedy $B=(-3,-9)$.')

W30 = 'Dany jest sześcian $ABCDEFGH$ o krawędzi długości $6$. Wierzchołki podstawy $ABCD$ sześcianu połączono odcinkami z punktem $W$, który jest punktem przecięcia przekątnych podstawy $EFGH$. Otrzymano w ten sposób ostrosłup prawidłowy czworokątny $ABCDW$ (zobacz rysunek).'
tw('30.1', 1, WYB + '\n\nObjętość $V$ ostrosłupa $ABCDW$ jest równa', wstep=W30, rysunek=fig30(),
   opcje={'A': '$216$', 'B': '$108$', 'C': '$72$', 'D': '$36$'}, poprawna='C',
   bledy={'A': 'To objętość całego sześcianu.', 'B': 'To połowa objętości sześcianu; we wzorze na objętość ostrosłupa jest czynnik $\\tfrac13$.', 'D': 'Wysokość ostrosłupa jest równa całej krawędzi sześcianu, czyli $6$, a nie jej połowie.'},
   hint=['Punkt $W$ leży na górnej ścianie sześcianu. Jak daleko jest od podstawy $ABCD$?', 'Podstawa ma pole $36$, a wysokość ostrosłupa jest równa $6$.'],
   rozwiazanie='Podstawą jest kwadrat o boku $6$, a wysokość ostrosłupa jest równa krawędzi sześcianu: $V=\\tfrac13\\cdot36\\cdot6=72$.')

tw('30.2', 2, '**Oblicz sinus kąta nachylenia krawędzi bocznej ostrosłupa do płaszczyzny podstawy. Zapisz obliczenia.**', wstep=W30, rysunek=fig30(),
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $\\sin\\alpha=\\tfrac{\\sqrt6}3$.'},
            {'pkt': 1, 'kryterium': 'Obliczenie połowy przekątnej podstawy: $|AO|=3\\sqrt2$.'}],
   hint=['Rzutem krawędzi bocznej na podstawę jest odcinek od wierzchołka do środka kwadratu. Oblicz jego długość.', 'Krawędź boczna ma długość $\\sqrt{6^2+\\left(3\\sqrt2\\right)^2}$. Która przyprostokątna leży naprzeciw szukanego kąta?'],
   rozwiazanie='Niech $O$ będzie środkiem podstawy $ABCD$. $|AO|=3\\sqrt2$, $|OW|=6$. $|AW|^2=18+36=54$, więc $|AW|=3\\sqrt6$. $\\sin\\alpha=\\dfrac{|OW|}{|AW|}=\\dfrac6{3\\sqrt6}=\\dfrac2{\\sqrt6}=\\dfrac{\\sqrt6}3$.')

tw('31', 1, 'Dany jest sześcian $\\mathcal F$ o krawędzi długości $a$ i objętości $V$ oraz sześcian $\\mathcal G$ o krawędzi długości $4a$.\n\n' + WYB + '\n\nObjętość sześcianu $\\mathcal G$ jest równa',
   opcje={'A': '$64V$', 'B': '$16V$', 'C': '$12V$', 'D': '$4V$'}, poprawna='A',
   bledy={'B': 'Szesnaście razy rosną pola powierzchni; objętość rośnie $4^3$ razy.', 'C': 'Objętość rośnie $4\\cdot4\\cdot4=64$ razy, a nie $4+4+4=12$ razy.', 'D': 'Cztery razy rosną długości, a objętość rośnie $4^3$ razy.'},
   hint=['Ile sześcianów $\\mathcal F$ zmieści się wzdłuż jednej krawędzi sześcianu $\\mathcal G$?', '$(4a)^3=4^3\\cdot a^3$.'],
   rozwiazanie='$V=a^3$, a objętość sześcianu $\\mathcal G$ to $(4a)^3=64a^3=64V$.')

tw('32', 1, 'W skrzynce stosunek liczby jabłek czerwonych do liczby jabłek zielonych jest równy $3:5$. Innych jabłek w skrzynce nie ma. Wybieramy losowo jedno jabłko.\n\n' + WYB + '\n\nPrawdopodobieństwo zdarzenia polegającego na tym, że wybrane jabłko jest czerwone, jest równe',
   opcje={'A': '$\\tfrac18$', 'B': '$\\tfrac38$', 'C': '$\\tfrac35$', 'D': '$\\tfrac58$'}, poprawna='B',
   bledy={'A': 'Na $8$ jabłek przypadają $3$ czerwone, a nie $1$.', 'C': 'To stosunek liczby jabłek czerwonych do zielonych; dzielimy przez liczbę wszystkich jabłek.', 'D': 'To prawdopodobieństwo wybrania jabłka zielonego.'},
   hint=['Podziel wszystkie jabłka na równe części. Ile części jest czerwonych, a ile zielonych?', 'Wszystkich części jest $3+5=8$.'],
   rozwiazanie='Na każde $3$ jabłka czerwone przypada $5$ zielonych, więc czerwone stanowią $\\tfrac3{3+5}=\\tfrac38$ wszystkich jabłek.')


# ---------- sprawdzenie wyników ----------
B = {z['nr']: z for z in A.B}
assert set(A.orig) - {'33'} == set(B) and all(B[n]['pkt'] == A.orig[n]['pkt'] for n in B) and sum(z['pkt'] for z in A.B) == 44
KLUCZ = dict(zip('1 2 3 4 5 6 8 10 11 12 13 15 16 18 19 21 22 25.1 25.2 26 27 28 29 30.1 31 32'.split(), 'D C A B D C A B C B C PF D A C B D B C D B C A C A B'.split()))
for nr, p in KLUCZ.items(): assert B[nr]['poprawna'] == p, nr
R = [Fr(i, 6) for i in range(-60, 61)]
assert abs((49 * 7 ** .5) ** .2 - 7 ** .5) < 1e-12 and 60000 * Fr('1.06') ** 2 == 67416 and Fr('1.06') ** 2 == Fr('1.1236')
assert 60 * 30 + 50 * 35 == 3550 and Fr('1.4') * 30 == Fr('1.2') * 35
assert all(1 / Fr(x - y) - 1 / Fr(x + y) == Fr(2 * y, x * x - y * y) for x in range(1, 9) for y in range(1, 9) if x != y)
assert sum(len(set(str(n))) == 5 for n in range(10000, 100000)) == 9 * 9 * 8 * 7 * 6 == 27216
assert abs(-math.log(math.sqrt(27), 3) + 1.5) < 1e-12
assert F7(3) == 2 and F7(2) == F7(4) == 0 and all(F7(x) == -2 * x * x + 12 * x - 16 for x in R)
assert all(((2 * x - 10) * (x + 4) < 0) == (-4 < x < 5) for x in R)
assert P10['B'] == ((1, 2), (-1, -2)) and -2 + 2 == 0 == 2 - 2
assert all(x ** 3 + 4 * x * x - 5 * x - 20 == (x + 4) * (x * x - 5) for x in R)
assert [x for x in (5, Fr(-2, 3)) if (x + 5) * (2 - 3 * x) != 0] == [5, Fr(-2, 3)]
assert max(n for n in range(-50, 50) if 3 - Fr(n, 4) >= Fr(n, 3) - 4) == 12
assert all((3 * n * n + 15 * n) % 6 == 0 for n in range(300))
a15 = lambda n: 3 * n * n - 2 * n; assert all(a15(n + 1) - a15(n) == 6 * n + 1 for n in range(1, 50)) and a15(7) == 133 and 21 ** 2 - 14 == 427
assert [5 - i * Fr(3, 2) for i in range(5)] == [5, Fr(7, 2), 2, Fr(1, 2), -1]
W17 = dict(A=lambda n: 3 * (-2) ** n, B=lambda n: 3 * (-2) ** (n - 1), C=lambda n: 3 * 2 ** (n - 1), D=lambda n: -3 * Fr((-2) ** n, 2), E=lambda n: 3 * Fr((-2) ** n, 2), F=lambda n: -3 * (-2) ** n * 2)
assert [k for k, h in W17.items() if [h(1), h(2), h(3)] == [3, -6, 12]] == ['B', 'D'] and [W17[k](1) for k in 'AEF'] == [-6, -3, 12] and W17['C'](2) == 6
s2 = (1 - math.sqrt(1 - 4 * 4 / 25)) / 2; assert abs(1 / s2 + 1 / (1 - s2) - 25 / 4) < 1e-9 and abs(math.sqrt(s2 * (1 - s2)) - 2 / 5) < 1e-12
assert (360 - 146 - 104) / 2 == 55
P20 = lambda a: a * (36 - 2 * a); assert max((P20(Fr(i, 10)), Fr(i, 10)) for i in range(1, 180)) == (162, 9)
assert 6 ** 2 / 4 == 9 and Fr(6 * 6, 3) == 12 and Fr(6, 10) + Fr(6, 15) == 1
assert Fr(1, 2) * 5 * 7 * Fr(4, 5) == 14 and Fr(4, 5) ** 2 + Fr(3, 5) ** 2 == 1 and 25 + 49 - 70 * Fr(3, 5) == 32
assert abs(6 * 16 * math.sqrt(3) / 4 - 24 * math.sqrt(3)) < 1e-12 and abs(math.sqrt(64 - 16) - 4 * math.sqrt(3)) < 1e-12
assert Fr(72, 48) == Fr(3, 2) and 20 * Fr(3, 5) == 12 and all(16 + (y + 4) ** 2 == 25 for y in (-1, -7)) and all((x - 4) ** 2 + 16 == 25 for x in (1, 7))
assert Fr(3 * -3 - 1, -3 - 2) == 2 and (3 * Fr(4, 7) - 1) / (Fr(4, 7) - 2) == Fr(-1, 2)
assert 6 ** 3 / 3 == 72 and abs(6 / math.hypot(6, 3 * math.sqrt(2)) - math.sqrt(6) / 3) < 1e-12 and Fr(3, 3 + 5) == Fr(3, 8)

A.zapisz()
