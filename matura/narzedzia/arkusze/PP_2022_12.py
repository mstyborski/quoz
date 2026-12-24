#!/usr/bin/env python3
"""Arkusz PP grudzień 2022 (test diagnostyczny CKE, formuła 2023) → matura/data/arkusze/PP-2022-12.json.
Treść i klucz: CKE. Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura. Arkusz miał 46 punktów."""
import math
from fractions import Fraction as Fr
from statistics import mean, pstdev
from wspolne import Arkusz, luka, WYB, PF
from rysunki import Svg, Graph, SHADE, INK, arrow_defs

A = Arkusz('PP-2022-12', 'Diagnostyczna CKE PP, grudzień 2022', 'CKE, test diagnostyczny z matematyki, poziom podstawowy, grudzień 2022, zad. ', pkt=46, kolejnosc=7.2)
t = A.task
POZA = 'Zagadnienie spoza podstawy programowej z 2024 r.'


# ---------- rysunki ----------
def podpisy(g, co=2, dx={}):
    m = lambda n: ('−' if n < 0 else '') + str(abs(n))
    for i in range(g.x0, g.x1 + 1):
        if i and i % co == 0: g.text((g.P(i, 0)[0] + dx.get(i, 0), g.P(0, 0)[1] + 14), m(i), italic=False)
    for j in range(g.y0, g.y1 + 1):
        if j and j % co == 0: g.text((g.P(0, 0)[0] - 5, g.P(0, j)[1] + 4), m(j), italic=False, anchor='end')
    g.text((g.P(0, 0)[0] - 5, g.P(0, 0)[1] + 14), '0', italic=False, anchor='end')


F7 = lambda x: 3 * (x - 5) ** 2 - 3


def fig7():
    g = Graph(-3, 8, -4, 7, u=24, size=12, labels=False); podpisy(g, 1, {4: -8, 6: 8}); d = math.sqrt(10 / 3)
    g.fn(F7, 5 - d, 5 + d); g.text(g.P(1.9, 4.4), 'y = f(x)', size=14)
    return g.svg()


P10 = {'A': ((1, -1), (-1, 1)), 'B': ((1, -1), (-1, -1)), 'C': ((1, 1), (-1, -1)), 'D': ((1, 1), (-1, 1))}


def fig10(proste):
    g = Graph(-5, 5, -5, 5, u=13, pad=18, size=14, labels=False)
    for a, b in proste:
        xs = [x for x in (Fr(i, 4) for i in range(-20, 21)) if abs(a * x + b) <= 5]; g.seg((xs[0], a * xs[0] + b), (xs[-1], a * xs[-1] + b), w=1.8)
    g.text((g.P(1, 0)[0] + 3, g.P(0, 0)[1] + 15), '1', italic=False); g.text((g.P(0, 1)[0] - 8, g.P(0, 1)[1] + 2), '1', italic=False)
    return g.svg()


def fig19():
    s = Svg(270, 255); c, r = (135, 128), 98
    P = lambda d, q=r: (c[0] + q * math.cos(math.radians(d)), c[1] - q * math.sin(math.radians(d)))
    A_, B, C = P(210), P(320), P(80)
    s.poly([A_, B, C], fill=SHADE); s.angle(c, A_, C, r=36, fill='#fff'); s.angle(c, B, A_, r=32, fill='#fff'); s.circle(c, r); s.poly([A_, B, C])
    for q in (A_, B, C): s.line(c, q)
    s.dot(c, r=2.4); s.text(P(147, 20), '130°', italic=False, size=12); s.text(P(265, 22), '110°', italic=False, size=12); s.text((c[0] + 13, c[1] - 1), 'O')
    s.text((A_[0] - 9, A_[1] + 12), 'A'); s.text((B[0] + 10, B[1] + 11), 'B'); s.text((C[0] + 2, C[1] - 7), 'C')
    return s.svg()


def fig20():
    s = Svg(320, 185); x0, x1, y0, y1 = 95, 225, 42, 112
    s.add(f'<rect x="8" y="{y1}" width="304" height="66" fill="{SHADE}" stroke="none"/><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{SHADE}" fill-opacity=".45" stroke="none"/>')
    s.line((8, y1), (312, y1), w=1.4); s.poly([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], close=False, dash=True, w=2)
    s.text((x0 - 13, (y0 + y1) / 2 + 5), 'a'); s.text(((x0 + x1) / 2, y0 - 9), 'b'); s.text(((x0 + x1) / 2, (y0 + y1) / 2 + 5), 'kąpielisko', italic=False)
    s.line((x1, 74), (255, 52), w=.9); s.text((268, 48), 'lina', italic=False, size=13); s.text((276, 100), 'woda', italic=False, size=13); s.text((160, 148), 'plaża', italic=False)
    return s.svg()


def fig21():
    s = Svg(230, 220); r = 92; A_ = (110, 112); B, D, C = (A_[0] + r, A_[1]), (A_[0], A_[1] - r), (A_[0] + r, A_[1] - r)
    s.circle(A_, r); s.add(f'<path d="M{A_[0]},{A_[1]} L{B[0]},{B[1]} A{r},{r} 0 0 0 {D[0]},{D[1]} Z" fill="{SHADE}" stroke="none"/>'); s.poly([A_, B, C, D])
    q = (A_[0] + r * math.cos(math.pi / 4), A_[1] - r * math.sin(math.pi / 4)); s.line(A_, q, dash=True, w=1)
    s.text((A_[0] + r / 2, A_[1] + 16), '8', italic=False); s.text((A_[0] + 27, A_[1] - 39), '8', italic=False)
    for p, n, dx, dy in ((A_, 'A', -9, 13), (B, 'B', 12, 13), (C, 'C', 9, -4), (D, 'D', -3, -6)): s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


def fig22():
    u = 15; s = Svg(285, 185); o = math.sqrt(52); X = lambda x, y: (20 + x * u, 72 - y * u)
    A_, O, C, D, B = X(0, 0), X(o, 0), X(o + 9, 0), X(16 / o, 24 / o), X(o + 9, -6)
    s.angle(D, O, A_, r=15); s.angle(C, B, O, r=15); s.line(A_, C); s.line(D, B); s.line(A_, D); s.line(C, B)
    for p, n, dx, dy in ((A_, 'A', -9, 5), (O, 'O', 5, -8), (C, 'C', 8, -5), (D, 'D', 0, -7), (B, 'B', 8, 12)): s.text((p[0] + dx, p[1] + dy), n)
    s.text(((A_[0] + D[0]) / 2 - 9, (A_[1] + D[1]) / 2 - 2), '4', italic=False); s.text(((O[0] + D[0]) / 2 + 9, (O[1] + D[1]) / 2 - 4), '6', italic=False); s.text((C[0] + 11, (C[1] + B[1]) / 2 + 5), '6', italic=False)
    assert abs((D[0] - A_[0]) * (D[0] - O[0]) + (D[1] - A_[1]) * (D[1] - O[1])) < 1e-6
    return s.svg()


def fig23():
    # przekątne 16 i 12, kąt AOB = 62°, bok AB poziomy; F dzieli AB w stosunku 4 : 3
    ob = 62; AB = math.sqrt(64 + 36 - 96 * math.cos(math.radians(ob))); xa = (64 + AB * AB - 36) / (2 * AB); h = math.sqrt(64 - xa * xa); u = 14.5
    X = lambda x, y: (24 + x * u, 26 + (2 * h - y) * u); W = lambda p, q, k: (p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k)
    a, b, o = (0, 0), (AB, 0), (xa, h); c, d = (2 * xa, 2 * h), (2 * xa - AB, 2 * h)
    f, e, g, hh = W(a, b, 4 / 7), W(a, d, 4 / 7), W(c, b, 4 / 7), W(c, d, 4 / 7)
    assert all(abs(math.dist(p, q) - 48 / 7) < 1e-9 for p, q in ((e, f), (f, g), (g, hh), (hh, e))) and abs(math.dist(a, c) - 16) < 1e-9 and abs(math.dist(b, d) - 12) < 1e-9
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
    s = Svg(290, 175); A_, B, C, D = (24, 146), (225, 146), (167, 26), (100, 26); O = (D[0] + (B[0] - D[0]) / 4, D[1] + 30)
    s.poly([A_, B, C, D]); s.line(A_, C, dash=True); s.line(B, D, dash=True); s.line((C[0] + 6, 26), (262, 26), dash=True, w=.9); s.line((B[0] + 6, 146), (262, 146), dash=True, w=.9); s.line((255, 28), (255, 144), w=1)
    for y, k in ((26, 1), (146, -1)): s.poly([(251, y + 8 * k), (255, y + k), (259, y + 8 * k)], fill=INK, w=1)
    s.text((271, 91), '12', italic=False)
    for p, n, dx, dy in ((A_, 'A', -9, 13), (B, 'B', 4, 17), (C, 'C', 0, -7), (D, 'D', -4, -7), (O, 'O', 13, 6)): s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


def fig30():
    s = Svg(240, 225); a, dx, dy = 118, 54, -54; A_, B = (24, 200), (24 + a, 200); D, C = (A_[0] + dx, A_[1] + dy), (B[0] + dx, B[1] + dy)
    E, F_, G, H = [(p[0], p[1] - a) for p in (A_, B, C, D)]; W = ((E[0] + G[0]) / 2, (E[1] + G[1]) / 2)
    s.poly([A_, B, C, D], fill=SHADE, w=.1)
    for p, q in ((A_, B), (B, C), (A_, E), (B, F_), (C, G), (E, F_), (F_, G), (G, H), (H, E), (W, A_), (W, B), (W, C)): s.line(p, q)
    for p in (A_, C, H): s.line(D, p, dash=True)
    s.line(E, G, dash=True, w=1); s.line(F_, H, dash=True, w=1); s.line(W, D, dash=True)
    s.text((G[0] + 11, (G[1] + C[1]) / 2 + 5), '9', italic=False); s.text((W[0], W[1] - 8), 'W')
    for p, n, x, y in ((A_, 'A', -2, 16), (B, 'B', 2, 16), (C, 'C', 11, 8), (D, 'D', -10, 3), (E, 'E', -10, 5), (F_, 'F', 10, 9), (G, 'G', 10, 0), (H, 'H', -9, 1)): s.text((p[0] + x, p[1] + y), n)
    return s.svg()


# ---------- zadania ----------
t('1', 'wybor', 1, 'I', 'I.4', WYB + '\n\nLiczba $\\left(5\\cdot5^{\\frac12}\\right)^{\\frac13}$ jest równa',
  opcje={'A': '$\\sqrt[6]5$', 'B': '$\\sqrt[3]{25}$', 'C': '$\\sqrt5$', 'D': '$\\sqrt[3]5$'}, poprawna='C',
  bledy={'A': 'Przy mnożeniu potęg o tej samej podstawie wykładniki się dodaje: $1+\\tfrac12=\\tfrac32$, a nie mnoży.', 'B': 'To $5^{\\frac23}$, a wykładnik jest równy $\\tfrac32\\cdot\\tfrac13=\\tfrac12$.', 'D': 'To $5^{\\frac13}$; pominięty czynnik $5^{\\frac12}$ pod nawiasem.'},
  hint=['Zapisz iloczyn w nawiasie jako jedną potęgę piątki.', '$5\\cdot5^{\\frac12}=5^{\\frac32}$, a $\\tfrac32\\cdot\\tfrac13=\\tfrac12$.'],
  rozwiazanie='$\\left(5\\cdot5^{\\frac12}\\right)^{\\frac13}=\\left(5^{\\frac32}\\right)^{\\frac13}=5^{\\frac12}=\\sqrt5$.')

t('2', 'wybor', 1, 'III', 'I.8', 'Pan Nowak kupił obligacje Skarbu Państwa za $40\\,000$ zł oprocentowane $7\\%$ w skali roku. Odsetki są naliczane i kapitalizowane co rok.\n\n' + WYB + '\n\nWartość obligacji kupionych przez pana Nowaka będzie po dwóch latach równa', szerokie=1,
  opcje={'A': '$40\\,000\\cdot(1{,}07)^2$ zł', 'B': '$40\\,000\\cdot(1{,}7)^2$ zł', 'C': '$40\\,000\\cdot1{,}14$ zł', 'D': '$40\\,000\\cdot1{,}49$ zł'}, poprawna='A',
  bledy={'B': 'Wzrost o $7\\%$ to mnożenie przez $1{,}07$; mnożenie przez $1{,}7$ oznacza wzrost o $70\\%$.', 'C': 'Tak byłoby bez kapitalizacji. Odsetki za drugi rok liczy się od kwoty powiększonej już o odsetki za pierwszy rok.', 'D': 'Liczba $0{,}49$ to $0{,}7^2$; po dwóch latach mnożnik jest równy $1{,}07^2=1{,}1449$.'},
  hint=['Ile razy wzrasta kwota po jednym roku?', 'Po roku: $40\\,000\\cdot1{,}07$. Po drugim roku ta nowa kwota znów rośnie o $7\\%$.'],
  rozwiazanie='Po każdym roku kwota rośnie $1{,}07$ raza, więc po dwóch latach wartość obligacji to $40\\,000\\cdot1{,}07\\cdot1{,}07=40\\,000\\cdot(1{,}07)^2$ zł, czyli $45\\,796$ zł.')

UK = lambda a, b: '$\\begin{cases}' + a + '\\\\ ' + b + '\\end{cases}$'
t('3', 'wybor', 1, 'III', 'IV.2', 'Właściciel sklepu kupił w hurtowni $50$ par identycznych spodni po $x$ zł za parę i $40$ identycznych marynarek po $y$ zł za sztukę. Za zakupy w hurtowni zapłacił $8000$ zł. Po doliczeniu marży $50\\%$ na każdą parę spodni i $20\\%$ na każdą marynarkę ceny detaliczne spodni i marynarki były jednakowe.\n\n' + WYB + '\n\nCenę pary spodni $x$ oraz cenę marynarki $y$, jakie trzeba zapłacić w hurtowni, można obliczyć z układu równań', szerokie=1,
  opcje={'A': UK('x+y=8000', '0{,}5x=0{,}2y'), 'B': UK('50x+40y=8000', '0{,}5x=0{,}2y'), 'C': UK('50x+40y=8000', '1{,}5x=1{,}2y'), 'D': UK('x+y=8000', '1{,}5x=1{,}2y')}, poprawna='C',
  bledy={'A': 'Pominięte liczby sztuk ($50$ i $40$), a w drugim równaniu przyrównane same marże.', 'B': 'Drugie równanie porównuje same marże, a równe mają być całe ceny detaliczne.', 'D': 'W pierwszym równaniu trzeba uwzględnić liczby sztuk: $50x+40y$.'},
  hint=['Ile kosztowało $50$ par spodni, a ile $40$ marynarek?', 'Cena powiększona o $50\\%$ to $1{,}5x$, a cena powiększona o $20\\%$ to $1{,}2y$.'],
  rozwiazanie='Zakupy: $50x+40y=8000$. Ceny detaliczne: $1{,}5x$ i $1{,}2y$; są równe, więc $1{,}5x=1{,}2y$. To układ C, a jego rozwiązanie to $x=80$, $y=100$.')

t('4', 'wybor', 1, 'I', 'II.4', 'Liczby rzeczywiste $x$ i $y$ są dodatnie oraz $x\\ne y$.\n\n' + WYB + '\n\nWyrażenie $\\dfrac1{x-y}+\\dfrac1{x+y}$ można przekształcić do postaci',
  opcje={'A': '$\\dfrac2{x-y}$', 'B': '$\\dfrac2{x^2-y^2}$', 'C': '$\\dfrac{2x}{x^2-y^2}$', 'D': '$\\dfrac{-2xy}{x+y}$'}, poprawna='C',
  bledy={'A': 'Ułamki mają różne mianowniki, więc najpierw trzeba je sprowadzić do wspólnego mianownika.', 'B': 'Dodane liczniki bez rozszerzenia ułamków: po rozszerzeniu to $(x+y)+(x-y)=2x$.', 'D': 'Wspólnym mianownikiem jest $(x-y)(x+y)$, a licznik to suma $(x+y)+(x-y)$.'},
  hint=['Wspólnym mianownikiem jest $(x-y)(x+y)$.', 'W liczniku otrzymasz $(x+y)+(x-y)$.'],
  rozwiazanie='$\\dfrac1{x-y}+\\dfrac1{x+y}=\\dfrac{(x+y)+(x-y)}{(x-y)(x+y)}=\\dfrac{2x}{x^2-y^2}$.')

t('5', 'wybor', 1, 'III', 'XI.2', WYB + '\n\nWszystkich różnych liczb naturalnych czterocyfrowych, w których zapisie dziesiętnym wszystkie cyfry są różne, jest',
  opcje={'A': '$9\\cdot8\\cdot7\\cdot6$', 'B': '$9\\cdot9\\cdot8\\cdot7$', 'C': '$10\\cdot9\\cdot8\\cdot7$', 'D': '$9\\cdot10\\cdot10\\cdot10$'}, poprawna='B',
  bledy={'A': 'Pominięta cyfra $0$: na drugim miejscu może ona stać, więc jest tam $9$ możliwości.', 'C': 'Policzone też zapisy zaczynające się od $0$; na pierwszym miejscu jest $9$ możliwości.', 'D': 'To liczba wszystkich liczb czterocyfrowych, także z powtarzającymi się cyframi.'},
  hint=['Jakie cyfry mogą stać na pierwszym miejscu?', 'Na drugim miejscu nie może stać cyfra już użyta, ale może stać $0$.'],
  rozwiazanie='Pierwsza cyfra: $9$ możliwości (bez $0$). Druga: $9$ (z $0$, bez użytej cyfry). Trzecia: $8$. Czwarta: $7$. Razem $9\\cdot9\\cdot8\\cdot7=4536$.')

t('6', 'wybor', 1, 'I', 'I.9 V.2', 'Funkcja $f$ jest określona wzorem $f(x)=-\\log x$ dla wszystkich liczb rzeczywistych dodatnich $x$.\n\n' + WYB + '\n\nWartość funkcji $f$ dla argumentu $x=\\sqrt{10}$ jest równa',
  opcje={'A': '$2$', 'B': '$\\left(-\\tfrac12\\right)$', 'C': '$\\tfrac12$', 'D': '$(-2)$'}, poprawna='B',
  bledy={'A': '$\\log100=2$, a tutaj logarytmujemy $\\sqrt{10}=10^{\\frac12}$.', 'C': 'Pominięty minus stojący przed logarytmem.', 'D': 'To $-\\log100$; dla $\\sqrt{10}$ wykładnik jest równy $\\tfrac12$.'},
  hint=['Zapis $\\log x$ bez podstawy oznacza logarytm przy podstawie $10$.', '$\\sqrt{10}=10^{\\frac12}$; pamiętaj o minusie we wzorze funkcji.'],
  rozwiazanie='$f(\\sqrt{10})=-\\log\\sqrt{10}=-\\log10^{\\frac12}=-\\tfrac12$.')

W7 = 'W kartezjańskim układzie współrzędnych $(x,y)$ przedstawiono fragment wykresu funkcji kwadratowej $f(x)=ax^2+bx+c$. Wierzchołek paraboli, która jest wykresem funkcji $f$, ma współrzędne $(5,-3)$. Jeden z punktów przecięcia paraboli z osią $Ox$ układu współrzędnych ma współrzędne $(4,0)$.'
t('7.1', 'krotka', 1, 'II', 'V.4', '**Zapisz zbiór wszystkich wartości funkcji $f$.**', wstep=W7, rysunek=fig7(),
  luki=[luka('Zbiorem wartości funkcji $f$ jest przedział', '[-3,+∞)', '[-3,+∞)', '[-3,∞)', '<-3,+∞)', '<-3,∞)', '[-3,+oo)', '[-3,oo)', '[-3,+inf)', '[-3,inf)')],
  bledy_luk={'1': {'(-3,+∞)': 'Liczba $-3$ jest wartością funkcji: $f(5)=-3$, więc przedział jest z lewej strony domknięty.', '(-∞,-3]': 'Ramiona paraboli są skierowane w górę, więc $-3$ jest wartością najmniejszą.', '[5,+∞)': 'Liczba $5$ to argument, dla którego funkcja ma wartość najmniejszą.'}},
  hint=['Wartości funkcji odczytujemy z osi $Oy$.', 'Najniższym punktem paraboli jest wierzchołek $(5,-3)$.'],
  rozwiazanie='Wierzchołek $(5,-3)$ jest najniższym punktem paraboli, a ramiona są skierowane w górę. Zbiorem wartości jest $[-3,+\\infty)$.')

t('7.2', 'otwarte', 2, 'III', 'V.9 V.8', '**Wyznacz wzór funkcji kwadratowej $f$ w postaci kanonicznej. Zapisz obliczenia.**', wstep=W7, rysunek=fig7(),
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $f(x)=3(x-5)^2-3$.'},
           {'pkt': 1, 'kryterium': 'Zapis $f(x)=a(x-5)^2-3$ albo $f(x)=a(x-4)(x-6)$, albo postać ogólna $f(x)=3x^2-30x+72$.'}],
  hint=['Postać kanoniczna to $f(x)=a(x-p)^2+q$, gdzie $(p,q)$ jest wierzchołkiem.', 'Podstaw punkt $(4,0)$ do wzoru $f(x)=a(x-5)^2-3$.'],
  rozwiazanie='Wierzchołek $(5,-3)$: $f(x)=a(x-5)^2-3$. Punkt $(4,0)$ należy do wykresu: $a(4-5)^2-3=0$, więc $a=3$. Zatem $f(x)=3(x-5)^2-3$.')

t('8', 'wybor', 1, 'III', 'III.4', 'Dana jest nierówność kwadratowa $$(3x-9)(x+k)<0$$ z niewiadomą $x$ i parametrem $k\\in\\mathbb R$. Rozwiązaniem tej nierówności jest przedział $(-2,3)$.\n\n' + WYB + '\n\nLiczba $k$ jest równa',
  opcje={'A': '$(-2)$', 'B': '$2$', 'C': '$(-3)$', 'D': '$3$'}, poprawna='B',
  bledy={'A': 'Miejscem zerowym czynnika $x+k$ jest $-k$. Skoro $-k=-2$, to $k=2$.', 'C': 'Miejsce zerowe $3$ pochodzi od czynnika $3x-9$, a nie od $x+k$.', 'D': 'Dla $k=3$ przedziałem rozwiązań byłby $(-3,3)$.'},
  hint=['Końce przedziału rozwiązań to miejsca zerowe lewej strony nierówności.', 'Czynnik $3x-9$ zeruje się dla $x=3$, więc $x+k$ zeruje się dla $x=-2$.'],
  rozwiazanie='Miejsca zerowe lewej strony to $3$ (z czynnika $3x-9$) i $-k$. Końcami przedziału są $-2$ i $3$, więc $-k=-2$, czyli $k=2$.')

t('9', 'krotka', 1, 'IV', 'V.8', 'Dana jest funkcja kwadratowa $f(x)=ax^2+bx+c$, gdzie $a$, $b$ i $c$ są liczbami rzeczywistymi takimi, że $a\\ne0$ oraz $c<0$. Funkcja $f$ nie ma miejsc zerowych.\n\n**Dokończ zdanie tak, aby było prawdziwe. Wybierz odpowiedź A albo B oraz jej uzasadnienie 1., 2. albo 3.**\n\nWykres funkcji $f$ leży w całości\n\n**A.** nad osią $Ox$, **B.** pod osią $Ox$,\n\nponieważ\n\n**1.** $a<0$ i $b^2-4ac<0$.\n\n**2.** $a>0$ i $b^2-4ac<0$.\n\n**3.** $a<0$ i $b^2-4ac=0$.',
  luki=[luka('Litera (A albo B):', 'B', 'B', 'b'), luka('Numer (1, 2 albo 3):', '1', '1', '1.')],
  schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: B1.'}],
  bledy_luk={'1': {'A': '$f(0)=c<0$, więc punkt $(0,c)$ wykresu leży pod osią $Ox$, a wykres nie przecina tej osi.'},
             '2': {'2': 'Przy $a>0$ ramiona są skierowane w górę i wykres nie mógłby leżeć w całości pod osią $Ox$.', '3': 'Gdy $b^2-4ac=0$, funkcja ma jedno miejsce zerowe, a z założenia nie ma żadnego.'}},
  hint=['Po której stronie osi $Ox$ leży punkt $(0,c)$?', 'Brak miejsc zerowych oznacza ujemny wyróżnik. Jak muszą być skierowane ramiona paraboli?'],
  rozwiazanie='Punkt $(0,c)$ należy do wykresu i leży pod osią $Ox$, bo $c<0$. Wykres nie przecina osi $Ox$, więc cały leży pod nią. Ramiona są zatem skierowane w dół ($a<0$), a wyróżnik jest ujemny. Odpowiedź B1.')

t('10', 'wybor', 1, 'II', 'IV.1 V.5', 'Dany jest układ równań $$\\begin{cases}y=x-1\\\\y=-x+1\\end{cases}$$ Na którym z rysunków A–D przedstawiona jest interpretacja geometryczna tego układu równań? Wybierz właściwą odpowiedź spośród podanych.',
  opcje={k: fig10(v) for k, v in P10.items()}, poprawna='A',
  bledy={'B': 'Tu obie proste przecinają oś $Oy$ w punkcie $(0,-1)$, a prosta $y=-x+1$ przecina ją w $(0,1)$.', 'C': 'Tu prosta rosnąca przechodzi przez $(0,1)$, a malejąca przez $(0,-1)$; w układzie jest odwrotnie.', 'D': 'Tu obie proste przecinają oś $Oy$ w punkcie $(0,1)$, a prosta $y=x-1$ przecina ją w $(0,-1)$.'},
  hint=['Odczytaj z równań, w jakich punktach proste przecinają oś $Oy$.', 'Rozwiąż układ: w jakim punkcie przecinają się proste?'],
  rozwiazanie='$x-1=-x+1$ daje $x=1$, $y=0$, więc proste przecinają się w punkcie $(1,0)$. Prosta rosnąca przecina oś $Oy$ w $(0,-1)$, a malejąca w $(0,1)$ – rysunek A.')

t('11', 'wybor', 1, 'I', 'III.5 II.3', 'Dany jest wielomian $W$ określony wzorem $W(x)=x^3-2x^2-3x+6$ dla każdej liczby rzeczywistej $x$.\n\n' + WYB + '\n\nWielomian $W$ przy rozkładzie na czynniki ma postać', szerokie=1,
  opcje={'A': '$W(x)=(x+2)(x^2-3)$', 'B': '$W(x)=(x-2)(x^2-3)$', 'C': '$W(x)=(x+2)(x^2+3)$', 'D': '$W(x)=(x-2)(x^2+3)$'}, poprawna='B',
  bledy={'A': 'Po wymnożeniu wyraz z $x^2$ to $+2x^2$, a powinien być $-2x^2$.', 'C': 'Po wymnożeniu otrzymujemy $x^3+2x^2+3x+6$.', 'D': 'Po wymnożeniu otrzymujemy $x^3-2x^2+3x-6$.'},
  hint=['Pogrupuj wyrazy: dwa pierwsze i dwa ostatnie.', '$x^2(x-2)-3(x-2)$; pamiętaj o znaku przy wyłączaniu $-3$.'],
  rozwiazanie='$x^3-2x^2-3x+6=x^2(x-2)-3(x-2)=(x-2)(x^2-3)$.')

t('12', 'wybor', 1, 'III', 'III.1', WYB + '\n\nRównanie $\\dfrac{(4-x)(2x-3)}{(3x-5)(3-2x)}=0$ w zbiorze liczb rzeczywistych ma dokładnie',
  opcje={'A': 'jedno rozwiązanie.', 'B': 'dwa rozwiązania.', 'C': 'trzy rozwiązania.', 'D': 'cztery rozwiązania.'}, poprawna='A',
  bledy={'B': 'Liczba $\\tfrac32$ zeruje licznik, ale także mianownik, więc nie należy do dziedziny.', 'C': 'Liczby zerujące mianownik nie są rozwiązaniami: nie należą do dziedziny.', 'D': 'Policzone miejsca zerowe licznika i mianownika razem; rozwiązaniami są tylko te miejsca zerowe licznika, które należą do dziedziny.'},
  hint=['Zacznij od dziedziny: $3x-5\\ne0$ i $3-2x\\ne0$.', 'Licznik zeruje się dla $4$ i $\\tfrac32$. Które z tych liczb należą do dziedziny?'],
  rozwiazanie='Dziedzina: $x\\ne\\tfrac53$ i $x\\ne\\tfrac32$. Licznik zeruje się dla $x=4$ i $x=\\tfrac32$, ale $\\tfrac32$ nie należy do dziedziny. Jedynym rozwiązaniem jest $x=4$.')

t('13', 'wybor', 1, 'III', 'III.3', 'Dana jest nierówność $$2-\\frac x2\\ge\\frac x3-3$$\n\n' + WYB + '\n\nNajwiększą liczbą całkowitą, która spełnia tę nierówność, jest',
  opcje={'A': '$6$', 'B': '$5$', 'C': '$7$', 'D': '$(-6)$'}, poprawna='A',
  bledy={'B': 'Nierówność jest nieostra, więc $6$ też ją spełnia: $2-3\\ge2-3$.', 'C': 'Dla $x=7$ lewa strona to $-\\tfrac32$, a prawa $-\\tfrac23$; nierówność nie jest spełniona.', 'D': 'Błąd znaku: z $-5x\\ge-30$ wynika $x\\le6$.'},
  hint=['Pomnóż obie strony przez $6$.', '$12-3x\\ge2x-18$, czyli $-5x\\ge-30$.'],
  rozwiazanie='$12-3x\\ge2x-18$, $-5x\\ge-30$, $x\\le6$. Największą liczbą całkowitą spełniającą ten warunek jest $6$.')

t('14', 'otwarte', 2, 'IV', 'I.2', '**Wykaż, że dla każdej liczby naturalnej $n$ liczba $5n^2+15n$ jest podzielna przez $10$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie: postać $5n(n+3)$ i uzasadnienie, że iloczyn $n(n+3)$ jest parzysty, albo pełne rozpatrzenie obu przypadków: $n=2k$ oraz $n=2k+1$.'},
           {'pkt': 1, 'kryterium': 'Postać $5n(n+3)$ albo poprawne rozpatrzenie jednego z przypadków.'}],
  uwagi=['Sprawdzenie tezy tylko dla wybranych $n$ daje $0$ pkt.'],
  hint=['Wyłącz wspólny czynnik $5n$ przed nawias.', '$5n(n+3)$: wystarczy uzasadnić, że $n(n+3)$ jest liczbą parzystą. Liczby $n$ i $n+3$ różnią się o $3$.'],
  rozwiazanie='$5n^2+15n=5n(n+3)$. Liczby $n$ i $n+3$ różnią się o liczbę nieparzystą, więc jedna z nich jest parzysta. Zatem $n(n+3)=2k$ dla pewnej liczby naturalnej $k$ i $5n(n+3)=10k$, czyli liczba $5n^2+15n$ jest podzielna przez $10$.')

t('15', 'pf', 1, 'III', 'VI.1 VI.3', PF, wstep='Dany jest ciąg $(a_n)$ określony wzorem $a_n=2n^2+n$ dla każdej liczby naturalnej $n\\ge1$.',
  stwierdzenia=['Ciąg $(a_n)$ jest malejący.', 'Ósmy wyraz ciągu $(a_n)$ jest równy $136$.'], poprawna='FP',
  bledy_pf={'1': '$a_1=3$, $a_2=10$, więc ciąg nie jest malejący.', '2': '$a_8=2\\cdot64+8=136$.'},
  hint=['Oblicz dwa pierwsze wyrazy.', '$a_8=2\\cdot8^2+8$.'],
  rozwiazanie='$a_1=3<a_2=10$, więc ciąg nie jest malejący (F). $a_8=2\\cdot8^2+8=128+8=136$ (P).')

t('16', 'wybor', 1, 'III', 'VI.5', 'Pięciowyrazowy ciąg $\\left(-3,\\ \\frac12,\\ x,\\ y,\\ 11\\right)$ jest arytmetyczny.\n\n' + WYB + '\n\nLiczby $x$ oraz $y$ są równe', szerokie=1,
  opcje={'A': '$x=4$ oraz $y=\\tfrac{15}2$', 'B': '$x=\\tfrac{15}2$ oraz $y=4$', 'C': '$x=-4$ oraz $y=\\tfrac{15}2$', 'D': '$x=-\\tfrac{15}2$ oraz $y=4$'}, poprawna='A',
  bledy={'B': 'Zamieniona kolejność: ciąg rośnie, więc $x<y$.', 'C': 'Błąd znaku: $\\tfrac12+\\tfrac72=4$.', 'D': 'Ciąg rośnie, więc $x$ musi leżeć między $\\tfrac12$ a $11$.'},
  hint=['Oblicz różnicę ciągu z dwóch pierwszych wyrazów.', '$r=\\tfrac12-(-3)=\\tfrac72$.'],
  rozwiazanie='$r=\\tfrac12-(-3)=\\tfrac72$. $x=\\tfrac12+\\tfrac72=4$, $y=4+\\tfrac72=\\tfrac{15}2$. Sprawdzenie: $\\tfrac{15}2+\\tfrac72=11$.')

t('17', 'uzupelnij', 2, 'III', 'VI.6', 'Dany jest ciąg geometryczny $(a_n)$, określony dla każdej liczby naturalnej $n\\ge1$. W tym ciągu $a_1=-5$, $a_2=15$, $a_3=-45$.\n\n**Dokończ zdanie. Wybierz dwie odpowiedzi tak, aby dla każdej z nich dokończenie poniższego zdania było prawdziwe.**\n\nWzór ogólny ciągu $(a_n)$ ma postać\n\nA. $a_n=-5\\cdot(-3)^{n-1}$\n\nB. $a_n=-5\\cdot(-3)^n$\n\nC. $a_n=-5\\cdot3^{n-1}$\n\nD. $a_n=-5\\cdot\\dfrac{(-3)^n}3$\n\nE. $a_n=5\\cdot\\dfrac{(-3)^n}3$\n\nF. $a_n=5\\cdot(-3)^n\\cdot3$',
  luki=[luka('Pierwsza litera:', 'A', 'A', 'a', 'E', 'e'), luka('Druga litera:', 'E', 'E', 'e', 'A', 'a')],
  schemat=[{'pkt': 2, 'kryterium': 'Dwie odpowiedzi, obie poprawne: A i E.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
  uwagi=['Kolejność liter nie ma znaczenia; wpisz dwie różne litery.'],
  bledy_luk={str(i): {'B': 'Dla $n=1$ ten wzór daje $15$, a $a_1=-5$.', 'C': 'Dla $n=2$ ten wzór daje $-15$, a $a_2=15$. Iloraz ciągu to $-3$.', 'D': 'Dla $n=1$ ten wzór daje $5$, a $a_1=-5$.', 'F': 'Dla $n=1$ ten wzór daje $-45$, a $a_1=-5$.'} for i in (1, 2)},
  hint=['Iloraz ciągu to $\\tfrac{15}{-5}=-3$; skorzystaj ze wzoru $a_n=a_1\\cdot q^{n-1}$.', 'Każdy wzór możesz sprawdzić, podstawiając $n=1$ i $n=2$.'],
  rozwiazanie='$q=\\tfrac{15}{-5}=-3$, więc $a_n=-5\\cdot(-3)^{n-1}$ (A). Ponieważ $(-3)^{n-1}=\\dfrac{(-3)^n}{-3}$, mamy też $a_n=-5\\cdot\\dfrac{(-3)^n}{-3}=5\\cdot\\dfrac{(-3)^n}3$ (E).')

t('18', 'wybor', 1, 'III', 'VII.2', 'Kąt $\\alpha$ jest ostry oraz $\\dfrac1{\\sin^2\\alpha}+\\dfrac1{\\cos^2\\alpha}=\\dfrac{64}9$.\n\n' + WYB + '\n\nWartość wyrażenia $\\sin\\alpha\\cdot\\cos\\alpha$ jest równa',
  opcje={'A': '$\\tfrac83$', 'B': '$\\tfrac38$', 'C': '$\\tfrac{64}9$', 'D': '$\\tfrac9{64}$'}, poprawna='B',
  bledy={'A': 'To odwrotność szukanej liczby. Iloczyn sinusa i cosinusa jest mniejszy od $1$.', 'C': 'To $\\tfrac1{\\sin^2\\alpha\\cos^2\\alpha}$; trzeba odwrócić ułamek i wyciągnąć pierwiastek.', 'D': 'To $\\sin^2\\alpha\\cdot\\cos^2\\alpha$; trzeba jeszcze wyciągnąć pierwiastek.'},
  hint=['Dodaj ułamki, sprowadzając je do wspólnego mianownika.', 'W liczniku otrzymasz $\\cos^2\\alpha+\\sin^2\\alpha=1$.'],
  rozwiazanie='$\\dfrac1{\\sin^2\\alpha}+\\dfrac1{\\cos^2\\alpha}=\\dfrac{\\cos^2\\alpha+\\sin^2\\alpha}{\\sin^2\\alpha\\cos^2\\alpha}=\\dfrac1{(\\sin\\alpha\\cos\\alpha)^2}=\\dfrac{64}9$, więc $(\\sin\\alpha\\cos\\alpha)^2=\\tfrac9{64}$. Kąt jest ostry, zatem $\\sin\\alpha\\cos\\alpha=\\tfrac38$.')

t('19', 'wybor', 1, 'IV', 'VIII.5', 'Punkty $A$, $B$, $C$ leżą na okręgu o środku $O$. Ponadto $|\\sphericalangle AOC|=130^\\circ$ oraz $|\\sphericalangle BOA|=110^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta wewnętrznego $BAC$ trójkąta $ABC$ jest równa', rysunek=fig19(),
  opcje={'A': '$60^\\circ$', 'B': '$55^\\circ$', 'C': '$50^\\circ$', 'D': '$65^\\circ$'}, poprawna='A',
  bledy={'B': 'To miara kąta $ACB$, opartego na tym samym łuku co kąt $BOA$.', 'C': 'Kąt $BAC$ to połowa kąta $BOC$, który ma $120^\\circ$.', 'D': 'To miara kąta $ABC$, opartego na tym samym łuku co kąt $AOC$.'},
  hint=['Kąty $AOC$, $BOA$ i $BOC$ dają razem $360^\\circ$.', '$|\\sphericalangle BOC|=120^\\circ$, a kąt wpisany $BAC$ jest oparty na tym samym łuku.'],
  rozwiazanie='$|\\sphericalangle BOC|=360^\\circ-130^\\circ-110^\\circ=120^\\circ$. Kąt wpisany $BAC$ jest oparty na tym samym łuku $BC$, więc ma miarę $\\tfrac{120^\\circ}2=60^\\circ$.')

t('20', 'otwarte', 4, 'III', 'XIII', 'Do wyznaczenia trzech boków pewnego kąpieliska w kształcie prostokąta należy użyć liny o długości $200$ m. Czwarty bok tego kąpieliska będzie pokrywał się z brzegiem plaży, który w tym miejscu jest linią prostą (zobacz rysunek).\n\n**Oblicz wymiary $a$ i $b$ kąpieliska tak, aby jego powierzchnia była największa. Zapisz obliczenia.**', rysunek=fig20(),
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i oba wymiary: $a=50$ m, $b=100$ m.'},
           {'pkt': 3, 'kryterium': 'Wzór funkcji pola jednej zmiennej z dziedziną, np. $a\\in(0,100)$, i pierwsza współrzędna wierzchołka: $a=50$ (albo $b=100$).'},
           {'pkt': 2, 'kryterium': 'Wzór funkcji pola jednej zmiennej: $P(a)=a(200-2a)$ albo $P(b)=\\tfrac12b(200-b)$.'},
           {'pkt': 1, 'kryterium': 'Związek między wymiarami: $2a+b=200$.'}],
  hint=['Lina wyznacza trzy boki: dwa o długości $a$ i jeden o długości $b$.', '$2a+b=200$, więc $b=200-2a$, a pole to $P(a)=a(200-2a)$ dla $a\\in(0,100)$.'],
  rozwiazanie='$2a+b=200$, więc $b=200-2a$, gdzie $a\\in(0,100)$. $P(a)=a(200-2a)=-2a^2+200a$. Parabola ma ramiona skierowane w dół, a jej wierzchołek leży w $a=\\dfrac{-200}{2\\cdot(-2)}=50\\in(0,100)$. Wtedy $b=200-100=100$. Wymiary: $a=50$ m, $b=100$ m.')

t('21', 'wybor', 1, 'II', 'VIII.6', 'Dany jest kwadrat $ABCD$ o boku długości $8$. Z wierzchołka $A$ zakreślono koło o promieniu równym długości boku kwadratu (zobacz rysunek).\n\n' + WYB + '\n\nPole powierzchni części wspólnej koła i kwadratu jest równe', rysunek=fig21(),
  opcje={'A': '$16\\pi$', 'B': '$8\\pi$', 'C': '$4\\sqrt2\\pi$', 'D': '$16\\sqrt2\\pi$'}, poprawna='A',
  bledy={'B': 'Pole koła to $64\\pi$, a jego czwarta część $16\\pi$.', 'C': 'Promień jest równy $8$, a nie połowie przekątnej kwadratu.', 'D': 'Promień jest równy $8$; przekątna kwadratu nie jest tu potrzebna.'},
  hint=['Jaką częścią całego koła jest część wspólna?', 'Kąt kwadratu ma $90^\\circ$, więc jest to ćwierć koła o promieniu $8$.'],
  rozwiazanie='Kąt przy wierzchołku $A$ ma $90^\\circ$, więc część wspólna to ćwierć koła o promieniu $8$: $\\tfrac14\\cdot\\pi\\cdot8^2=16\\pi$.')

t('22', 'wybor', 1, 'IV', 'VIII.8', 'Odcinki $AC$ i $BD$ przecinają się w punkcie $O$. Ponadto $|AD|=4$ i $|OD|=|BC|=6$. Kąty $ODA$ i $BCO$ są proste (zobacz rysunek).\n\n' + WYB + '\n\nDługość odcinka $OC$ jest równa', rysunek=fig22(),
  opcje={'A': '$9$', 'B': '$8$', 'C': '$2\\sqrt{13}$', 'D': '$3\\sqrt{13}$'}, poprawna='A',
  bledy={'B': 'Różnice boków nie są zachowane; w trójkątach podobnych równe są stosunki: $\\tfrac{|OC|}{6}=\\tfrac64$.', 'C': 'To długość odcinka $AO$: $\\sqrt{4^2+6^2}$.', 'D': 'To długość odcinka $OB$: $\\sqrt{6^2+9^2}$.'},
  hint=['Trójkąty $ODA$ i $OCB$ mają po kącie prostym i równe kąty przy wierzchołku $O$.', '$\\dfrac{|OC|}{|OD|}=\\dfrac{|BC|}{|AD|}$.'],
  rozwiazanie='Trójkąty $ODA$ i $OCB$ są podobne (kąty proste i kąty wierzchołkowe przy $O$). $\\dfrac{|OC|}{|OD|}=\\dfrac{|BC|}{|AD|}$, czyli $\\dfrac{|OC|}6=\\dfrac64$, więc $|OC|=9$.')

t('23', 'otwarte', 2, 'IV', 'VIII.8 VIII.4', 'Przekątne równoległoboku $ABCD$ mają długości: $|AC|=16$ oraz $|BD|=12$. Wierzchołki $E$, $F$, $G$ oraz $H$ rombu $EFGH$ leżą na bokach równoległoboku $ABCD$ (zobacz rysunek). Boki tego rombu są równoległe do przekątnych równoległoboku.\n\n**Oblicz długość boku rombu $EFGH$. Zapisz obliczenia.**', rysunek=fig23(),
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: bok rombu ma długość $\\tfrac{48}7$.'},
           {'pkt': 1, 'kryterium': 'Zależność między odcinkami z podobieństwa trójkątów, np. $\\dfrac{|AF|}{|EF|}=\\dfrac{|AB|}{|BD|}$ albo $\\dfrac{|BF|}{|FG|}=\\dfrac{|AB|}{|AC|}$.'}],
  hint=['Trójkąt $AFE$ jest podobny do $ABD$, a trójkąt $BFG$ do $BAC$.', 'Oznacz bok rombu przez $x$: $|AF|=\\tfrac x{12}|AB|$, $|BF|=\\tfrac x{16}|AB|$, a razem dają $|AB|$.'],
  rozwiazanie='Niech $x$ będzie długością boku rombu. $EF\\parallel BD$, więc trójkąty $AFE$ i $ABD$ są podobne: $\\tfrac{|AF|}{|AB|}=\\tfrac x{12}$. $FG\\parallel AC$, więc trójkąty $BFG$ i $BAC$ są podobne: $\\tfrac{|BF|}{|AB|}=\\tfrac x{16}$. Ponieważ $|AF|+|BF|=|AB|$, mamy $\\tfrac x{12}+\\tfrac x{16}=1$, $\\tfrac{7x}{48}=1$, $x=\\tfrac{48}7$.')

t('24', 'otwarte', 2, 'III', 'VII.3 VII.2', 'Dany jest trójkąt $ABC$, w którym $|AC|=4$, $|AB|=3$, $\\cos\\sphericalangle BAC=\\dfrac45$.\n\n**Oblicz pole trójkąta $ABC$. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P=\\tfrac{18}5$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $\\sin\\sphericalangle BAC=\\tfrac35$ albo wysokości $h=\\tfrac{12}5$, albo $|BC|^2=\\tfrac{29}5$.'}],
  uwagi=['Trójkąt nie jest prostokątny, choć liczby $3$ i $4$ mogą to sugerować.'],
  hint=['Pole trójkąta: $\\tfrac12\\cdot|AB|\\cdot|AC|\\cdot\\sin\\sphericalangle BAC$. Brakuje sinusa.', '$\\sin^2\\alpha=1-\\tfrac{16}{25}=\\tfrac9{25}$.'],
  rozwiazanie='Oznaczmy $\\alpha=\\sphericalangle BAC$. $\\sin^2\\alpha=1-\\left(\\tfrac45\\right)^2=\\tfrac9{25}$, a sinus kąta trójkąta jest dodatni, więc $\\sin\\alpha=\\tfrac35$. $P=\\tfrac12\\cdot3\\cdot4\\cdot\\tfrac35=\\tfrac{18}5$.')

W25 = 'Dany jest sześciokąt foremny $ABCDEF$ o polu równym $6\\sqrt3$ (zobacz rysunek).'
t('25.1', 'wybor', 1, 'II', 'VIII.3', WYB + '\n\nPole trójkąta $ABE$ jest równe', wstep=W25, rysunek=fig25(),
  opcje={'A': '$6$', 'B': '$4\\sqrt3$', 'C': '$2\\sqrt3$', 'D': '$4$'}, poprawna='C',
  bledy={'A': 'Pole trójkąta $ABE$ to trzecia część pola sześciokąta, czyli $\\tfrac{6\\sqrt3}3$.', 'B': 'To pole prostokąta $ABDE$; trójkąt $ABE$ jest jego połową.', 'D': 'Zgubiony czynnik $\\sqrt3$: $|AE|=2\\sqrt3$.'},
  hint=['Sześciokąt foremny składa się z sześciu trójkątów równobocznych. Jakie jest pole jednego z nich?', 'Bok sześciokąta ma długość $2$; trójkąt $ABE$ jest prostokątny, a $|BE|=4$.'],
  rozwiazanie='Pole jednego z sześciu trójkątów równobocznych to $\\sqrt3$, więc $\\tfrac{a^2\\sqrt3}4=\\sqrt3$ i $a=2$. W trójkącie prostokątnym $ABE$: $|AB|=2$, $|BE|=4$, $|AE|=2\\sqrt3$. Pole: $\\tfrac12\\cdot2\\cdot2\\sqrt3=2\\sqrt3$.')

t('25.2', 'wybor', 1, 'II', 'VIII.3', WYB + '\n\nDługość odcinka $AE$ jest równa', wstep=W25, rysunek=fig25(),
  opcje={'A': '$2$', 'B': '$2\\sqrt3$', 'C': '$4\\sqrt3$', 'D': '$4$'}, poprawna='B',
  bledy={'A': 'To długość boku sześciokąta.', 'C': 'To dwa razy za dużo: $|AE|=a\\sqrt3$, gdzie $a=2$.', 'D': 'To długość dłuższej przekątnej, na przykład $BE$.'},
  hint=['Oblicz bok sześciokąta z pola: $6\\cdot\\tfrac{a^2\\sqrt3}4=6\\sqrt3$.', '$AE$ to krótsza przekątna: dwie wysokości trójkąta równobocznego o boku $a$.'],
  rozwiazanie='$6\\cdot\\tfrac{a^2\\sqrt3}4=6\\sqrt3$, więc $a^2=4$, $a=2$. Krótsza przekątna sześciokąta foremnego to $a\\sqrt3$, czyli $|AE|=2\\sqrt3$.')

t('26', 'wybor', 1, 'IV', 'VIII.8', 'Dany jest trapez $ABCD$, w którym $AB\\parallel CD$ oraz przekątne $AC$ i $BD$ przecinają się w punkcie $O$ (zobacz rysunek). Wysokość tego trapezu jest równa $12$. Obwód trójkąta $ABO$ jest równy $39$, a obwód trójkąta $CDO$ jest równy $13$.\n\n' + WYB + '\n\nWysokość trójkąta $ABO$ poprowadzona z punktu $O$ jest równa', rysunek=fig26(),
  opcje={'A': '$3$', 'B': '$4$', 'C': '$9$', 'D': '$6$'}, poprawna='C',
  bledy={'A': 'To wysokość mniejszego trójkąta $CDO$.', 'B': 'Wysokość $12$ dzielimy na $3+1=4$ równe części, a trójkąt $ABO$ ma ich trzy: $3\\cdot3=9$.', 'D': 'Punkt $O$ nie leży w połowie wysokości, bo trójkąty nie są przystające.'},
  hint=['Trójkąty $ABO$ i $CDO$ są podobne. Jaka jest skala podobieństwa?', 'Skala to $\\tfrac{39}{13}=3$, więc wysokości są równe $3h$ i $h$, a razem dają $12$.'],
  rozwiazanie='$AB\\parallel CD$, więc trójkąty $ABO$ i $CDO$ są podobne w skali $\\tfrac{39}{13}=3$. Ich wysokości z punktu $O$ to $3h$ i $h$, a $3h+h=12$. Stąd $h=3$, a wysokość trójkąta $ABO$ jest równa $9$.')

t('27', 'wybor', 1, 'III', 'IX.4', 'Na płaszczyźnie, w kartezjańskim układzie współrzędnych $(x,y)$, dany jest okrąg $\\mathcal O$ o równaniu $$(x-3)^2+(y-3)^2=13$$\n\n' + WYB + '\n\nOkrąg $\\mathcal O$ przecina oś $Oy$ w punktach o współrzędnych', szerokie=1,
  opcje={'A': '$(0,1)$ i $(0,5)$.', 'B': '$(0,1)$ i $(0,-5)$.', 'C': '$(1,0)$ i $(5,0)$.', 'D': '$(0,-1)$ i $(0,5)$.'}, poprawna='A',
  bledy={'B': 'Z $y-3=2$ wynika $y=5$, a nie $-5$.', 'C': 'To punkty przecięcia okręgu z osią $Ox$.', 'D': 'Z $y-3=-2$ wynika $y=1$, a nie $-1$.'},
  hint=['Punkty osi $Oy$ mają pierwszą współrzędną równą $0$.', 'Podstaw $x=0$: $9+(y-3)^2=13$.'],
  rozwiazanie='Dla $x=0$: $9+(y-3)^2=13$, $(y-3)^2=4$, więc $y-3=2$ lub $y-3=-2$. Stąd $y=5$ lub $y=1$: punkty $(0,1)$ i $(0,5)$.')

t('28', 'wybor', 1, 'II', 'IX.1', 'Na płaszczyźnie, w kartezjańskim układzie współrzędnych $(x,y)$, dane są proste $k$ oraz $l$ o równaniach $$\\begin{aligned}&k\\colon\\ y=\\tfrac13x-1\\\\&l\\colon\\ y=-3x+6\\end{aligned}$$\n\n' + WYB + '\n\nProste $k$ oraz $l$', szerokie=1,
  opcje={'A': 'nie mają punktów wspólnych.', 'B': 'są prostopadłe.', 'C': 'przecinają się w punkcie $P=(0,-1)$.', 'D': 'się pokrywają.'}, poprawna='B',
  bledy={'A': 'Współczynniki kierunkowe są różne, więc proste się przecinają.', 'C': 'Punkt $(0,-1)$ leży na prostej $k$, ale nie na $l$: dla $x=0$ prosta $l$ przechodzi przez $(0,6)$.', 'D': 'Proste mają różne współczynniki kierunkowe, więc nie mogą się pokrywać.'},
  hint=['Porównaj współczynniki kierunkowe obu prostych.', 'Oblicz iloczyn $\\tfrac13\\cdot(-3)$.'],
  rozwiazanie='$\\tfrac13\\cdot(-3)=-1$, więc proste $k$ i $l$ są prostopadłe.')

t('29', 'wybor', 1, 'III', 'IX.1 IX.2', 'Na płaszczyźnie, w kartezjańskim układzie współrzędnych $(x,y)$, dane są punkty $A=(1,2)$ i $B=(2m,m)$, gdzie $m$ jest liczbą rzeczywistą, oraz prosta $k$ o równaniu $y=-x-1$.\n\n' + WYB + '\n\nProsta przechodząca przez punkty $A$ i $B$ jest równoległa do prostej $k$, gdy',
  opcje={'A': '$m=-1$', 'B': '$m=1$', 'C': '$m=\\tfrac12$', 'D': '$m=2$'}, poprawna='B',
  bledy={'A': 'Wtedy $B=(-2,-1)$, a prosta $AB$ ma współczynnik kierunkowy $1$, czyli jest prostopadła do $k$.', 'C': 'Wtedy $B=\\left(1,\\tfrac12\\right)$ i prosta $AB$ jest pionowa.', 'D': 'Wtedy $B=(4,2)$ i prosta $AB$ jest pozioma.'},
  hint=['Prosta $AB$ ma mieć współczynnik kierunkowy $-1$.', '$\\dfrac{m-2}{2m-1}=-1$.'],
  rozwiazanie='Współczynnik kierunkowy prostej $AB$: $\\dfrac{m-2}{2m-1}=-1$, czyli $m-2=-2m+1$, $3m=3$, $m=1$. Wtedy $B=(2,1)$.')

W30 = 'Dany jest sześcian $ABCDEFGH$ o krawędzi długości $9$. Wierzchołki podstawy $ABCD$ sześcianu połączono odcinkami z punktem $W$, który jest punktem przecięcia przekątnych podstawy $EFGH$. Otrzymano w ten sposób ostrosłup prawidłowy czworokątny $ABCDW$ (zobacz rysunek).'
t('30.1', 'wybor', 1, 'II', 'X.5', WYB + '\n\nObjętość $V$ ostrosłupa $ABCDW$ jest równa', wstep=W30, rysunek=fig30(),
  opcje={'A': '$243$', 'B': '$364{,}5$', 'C': '$489$', 'D': '$729$'}, poprawna='A',
  bledy={'B': 'To połowa objętości sześcianu; we wzorze na objętość ostrosłupa jest czynnik $\\tfrac13$.', 'C': 'Objętość ostrosłupa to trzecia część objętości sześcianu: $729:3=243$.', 'D': 'To objętość całego sześcianu.'},
  hint=['Jaką wysokość ma ten ostrosłup?', '$V=\\tfrac13\\cdot9^2\\cdot9$.'],
  rozwiazanie='Podstawą jest kwadrat o boku $9$, a wysokość ostrosłupa jest równa krawędzi sześcianu: $V=\\tfrac13\\cdot81\\cdot9=243$.')

t('30.2', 'otwarte', 2, 'III', 'X.2 VII.4', '**Oblicz cosinus kąta nachylenia krawędzi bocznej ostrosłupa do płaszczyzny podstawy. Zapisz obliczenia.**', wstep=W30, rysunek=fig30(),
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $\\cos\\alpha=\\tfrac{\\sqrt3}3$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie połowy przekątnej podstawy: $|AO|=\\tfrac{9\\sqrt2}2$.'}],
  hint=['Kąt leży w trójkącie prostokątnym: wysokość ostrosłupa, połowa przekątnej podstawy, krawędź boczna.', 'Przyprostokątne to $9$ i $\\tfrac{9\\sqrt2}2$; oblicz przeciwprostokątną z twierdzenia Pitagorasa.'],
  rozwiazanie='Niech $O$ będzie środkiem podstawy $ABCD$. $|AO|=\\tfrac{9\\sqrt2}2$, $|OW|=9$. $|AW|^2=\\tfrac{81}2+81=\\tfrac{243}2$, więc $|AW|=\\tfrac{9\\sqrt6}2$. $\\cos\\alpha=\\dfrac{|AO|}{|AW|}=\\dfrac{9\\sqrt2}{9\\sqrt6}=\\dfrac1{\\sqrt3}=\\dfrac{\\sqrt3}3$.')

t('31', 'wybor', 1, 'III', 'X.6', 'Dany jest sześcian $\\mathcal F$ o krawędzi długości $a$ i objętości $V$ oraz sześcian $\\mathcal G$ o krawędzi długości $3a$.\n\n' + WYB + '\n\nObjętość sześcianu $\\mathcal G$ jest równa',
  opcje={'A': '$3V$', 'B': '$9V$', 'C': '$18V$', 'D': '$27V$'}, poprawna='D',
  bledy={'A': 'Trzy razy rosną długości, a objętość rośnie $3^3$ razy.', 'B': 'Dziewięć razy rosną pola powierzchni; objętość rośnie $3^3$ razy.', 'C': 'Objętość rośnie $3\\cdot3\\cdot3=27$ razy.'},
  hint=['Zapisz objętość sześcianu o krawędzi $3a$.', '$(3a)^3=27a^3$.'],
  rozwiazanie='$V=a^3$, a objętość sześcianu $\\mathcal G$ to $(3a)^3=27a^3=27V$.')

t('32', 'wybor', 1, 'III', 'XII.1', 'Na loterii stosunek liczby losów wygrywających do liczby losów przegrywających jest równy $2:7$. Zakupiono jeden los z tej loterii.\n\n' + WYB + '\n\nPrawdopodobieństwo zdarzenia polegającego na tym, że zakupiony los jest wygrywający, jest równe',
  opcje={'A': '$\\tfrac19$', 'B': '$\\tfrac12$', 'C': '$\\tfrac29$', 'D': '$\\tfrac27$'}, poprawna='C',
  bledy={'A': 'Na $9$ losów przypadają $2$ wygrywające, a nie $1$.', 'B': 'Losów wygrywających jest mniej niż przegrywających, więc prawdopodobieństwo jest mniejsze od $\\tfrac12$.', 'D': 'To stosunek losów wygrywających do przegrywających; dzielimy przez liczbę wszystkich losów.'},
  hint=['Ile części przypada na wszystkie losy?', 'Wygrywające to $2$ części z $2+7=9$.'],
  rozwiazanie='Na każde $2$ losy wygrywające przypada $7$ przegrywających, więc wygrywające stanowią $\\tfrac2{2+7}=\\tfrac29$ wszystkich losów.')

t('33', 'otwarte', 2, 'III', 'XII.2', 'W eksperymencie badano kiełkowanie nasion w pięciu donicach. Na koniec eksperymentu policzono wykiełkowane nasiona w każdej z donic:\n\n- w I donicy – $133$ nasiona\n- w II donicy – $140$ nasion\n- w III donicy – $119$ nasion\n- w IV donicy – $147$ nasion\n- w V donicy – $161$ nasion.\n\nOdchylenie standardowe liczby wykiełkowanych nasion jest równe ${\\sigma=14}$.\n\n**Podaj numery donic, w których liczba wykiełkowanych nasion mieści się w przedziale określonym przez jedno odchylenie standardowe od średniej. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Końce przedziału $126$ i $154$ oraz numery donic: I, II, IV.'},
           {'pkt': 1, 'kryterium': 'Obliczenie średniej liczby wykiełkowanych nasion: $140$.'}],
  uwagi=[POZA[:-1] + ' (odchylenie standardowe). Wartość odchylenia jest podana, więc do rozwiązania wystarcza średnia.'],
  hint=['Oblicz średnią liczbę wykiełkowanych nasion.', 'Przedział ma końce $140-14$ i $140+14$.'],
  rozwiazanie='Średnia: $\\tfrac{133+140+119+147+161}5=\\tfrac{700}5=140$. Przedział: od $140-14=126$ do $140+14=154$. Mieszczą się w nim liczby $133$, $140$ i $147$, czyli donice I, II i IV.')


# ---------- sprawdzenie wyników (klucz CKE) ----------
K = {z['nr']: z for z in A.T}
KLUCZ = dict(zip('1 2 3 4 5 6 8 10 11 12 13 15 16 18 19 21 22 25.1 25.2 26 27 28 29 30.1 31 32'.split(), 'C A C C B B B A B A A FP A B A A A C B C A B B A D C'.split()))
for nr, p in KLUCZ.items(): assert K[nr]['poprawna'] == p, nr
assert sum(z['pkt'] for z in A.T) == 46 and len(A.T) == 36, (sum(z['pkt'] for z in A.T), len(A.T))
R = [Fr(i, 6) for i in range(-60, 61)]
assert abs((5 * 5 ** .5) ** (1 / 3) - 5 ** .5) < 1e-12 and 40000 * Fr('1.07') ** 2 == 45796 and Fr('1.07') ** 2 == Fr('1.1449')
assert 50 * 80 + 40 * 100 == 8000 and Fr('1.5') * 80 == Fr('1.2') * 100
assert all(1 / Fr(x - y) + 1 / Fr(x + y) == Fr(2 * x, x * x - y * y) for x in range(1, 9) for y in range(1, 9) if x != y)
assert sum(len(set(str(n))) == 4 for n in range(1000, 10000)) == 9 * 9 * 8 * 7 == 4536
assert abs(-math.log10(math.sqrt(10)) + .5) < 1e-12
assert F7(5) == -3 and F7(4) == F7(6) == 0 and all(F7(x) == 3 * x * x - 30 * x + 72 for x in R)
assert all(((3 * x - 9) * (x + 2) < 0) == (-2 < x < 3) for x in R)
assert all(not any(a * x * x + b * x + c == 0 for x in R) or b * b - 4 * a * c >= 0 for a in (-1, -2) for b in range(-3, 4) for c in (-1, -2, -3))
assert P10['A'] == ((1, -1), (-1, 1)) and 1 - 1 == 0 == -1 + 1
assert all(x ** 3 - 2 * x * x - 3 * x + 6 == (x - 2) * (x * x - 3) for x in R)
assert [x for x in (4, Fr(3, 2)) if (3 * x - 5) * (3 - 2 * x) != 0] == [4]
assert max(n for n in range(-50, 50) if 2 - Fr(n, 2) >= Fr(n, 3) - 3) == 6
assert all((5 * n * n + 15 * n) % 10 == 0 for n in range(300))
a15 = lambda n: 2 * n * n + n; assert a15(1) == 3 and a15(2) == 10 and a15(8) == 136
assert [Fr(-3) + i * Fr(7, 2) for i in range(5)] == [-3, Fr(1, 2), 4, Fr(15, 2), 11]
W17 = dict(A=lambda n: -5 * (-3) ** (n - 1), B=lambda n: -5 * (-3) ** n, C=lambda n: -5 * 3 ** (n - 1), D=lambda n: -5 * Fr((-3) ** n, 3), E=lambda n: 5 * Fr((-3) ** n, 3), F=lambda n: 5 * (-3) ** n * 3)
assert [k for k, h in W17.items() if [h(1), h(2), h(3)] == [-5, 15, -45]] == ['A', 'E'] and [W17[k](1) for k in 'BDF'] == [15, 5, -45] and W17['C'](2) == -15
s2 = (1 - math.sqrt(1 - 4 * 9 / 64)) / 2; assert abs(1 / s2 + 1 / (1 - s2) - 64 / 9) < 1e-9 and abs(math.sqrt(s2 * (1 - s2)) - 3 / 8) < 1e-12
assert (360 - 130 - 110) / 2 == 60
P20 = lambda a: a * (200 - 2 * a); assert max(range(1, 100), key=P20) == 50 and P20(50) == 5000
assert 8 ** 2 / 4 == 16 and Fr(6 * 6, 4) == 9 and Fr(48, 7) / 12 + Fr(48, 7) / 16 == 1
assert Fr(1, 2) * 3 * 4 * Fr(3, 5) == Fr(18, 5) and Fr(4, 5) ** 2 + Fr(3, 5) ** 2 == 1 and 9 + 16 - 24 * Fr(4, 5) == Fr(29, 5)
assert abs(6 * 4 * math.sqrt(3) / 4 - 6 * math.sqrt(3)) < 1e-12 and abs(math.sqrt(16 - 4) - 2 * math.sqrt(3)) < 1e-12
assert Fr(39, 13) == 3 and 12 * Fr(3, 4) == 9 and all(9 + (y - 3) ** 2 == 13 for y in (1, 5)) and Fr(1, 3) * -3 == -1
assert Fr(1 - 2, 2 * 1 - 1) == -1 and Fr(-1 - 2, -2 - 1) == 1
assert 9 ** 3 / 3 == 243 and abs((9 / math.sqrt(2)) / math.hypot(9, 9 / math.sqrt(2)) - math.sqrt(3) / 3) < 1e-12 and Fr(2, 9) + Fr(7, 9) == 1
D33 = [133, 140, 119, 147, 161]; assert mean(D33) == 140 and pstdev(D33) == 14 and [i + 1 for i, x in enumerate(D33) if 126 <= x <= 154] == [1, 2, 4]

A.zapisz()
