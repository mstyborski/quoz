#!/usr/bin/env python3
"""Arkusz PP wrzesień 2022 (test diagnostyczny CKE, formuła 2023) → matura/data/arkusze/PP-2022-09.json.
Treść i klucz: CKE. Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura. Arkusz miał 46 punktów."""
import math
from fractions import Fraction as Fr
from statistics import mean, median
from wspolne import Arkusz, luka, WYB, PF
from rysunki import Svg, Graph, GRID, SHADE, INK

A = Arkusz('PP-2022-09', 'Diagnostyczna CKE PP, wrzesień 2022', 'CKE, test diagnostyczny z matematyki, poziom podstawowy, wrzesień 2022, zad. ', pkt=46, kolejnosc=7.3)
t = A.task


# ---------- rysunki ----------
def fig8():
    s = Svg(330, 74, 13); X = lambda x: 24 + (x + 7) * 27; y = 34
    s.add(f'<rect x="8" y="{y - 13}" width="{X(-4) - 8}" height="13" fill="{SHADE}" stroke="none"/><rect x="{X(0)}" y="{y - 13}" width="{312 - X(0)}" height="13" fill="{SHADE}" stroke="none"/>')
    s.line((8, y), (320, y), w=1.2); s.poly([(312, y - 4), (320, y), (312, y + 4)], fill=INK, w=1)
    for x, k in ((-4, -1), (0, 1)):
        s.line((X(x), y), (X(x), y - 13), w=1.4); s.line((X(x), y - 13), (8 if k < 0 else 312, y - 13), w=1.4); s.dot((X(x), y), r=3.6)
    for x in range(-7, 4): s.line((X(x), y - 3), (X(x), y + 3), w=1); s.text((X(x), y + 19), ('−' if x < 0 else '') + str(abs(x)), italic=False)
    s.text((318, y + 19), 'x')
    return s.svg()


P10 = [(-5, 2), (-3, -2), (-1, 4), (1, -4), (4, 0)]


def f10(x):
    for (a, b), (c, d) in zip(P10, P10[1:]):
        if a <= x <= c and x < 4: return b + Fr(d - b, c - a) * (Fr(x) - a)


def fig10():
    g = Graph(-6, 5, -5, 5, u=25, size=12, labels=False)
    for p, q in zip(P10, P10[1:]): g.seg(p, q, w=2)
    for p in ((-5, 2), (-4, 0), (-3, -2), (-2, 1), (-1, 4), (0, 0), (1, -4)): g.pt(p)
    g.pt((4, 0), open_=True)
    for i, dx in ((-5, 0), (-4, -7), (-3, 0), (-2, 6), (-1, 0), (1, 6), (2, 0), (3, 4), (4, 0)): g.text((g.P(i, 0)[0] + dx, g.P(0, 0)[1] + 15), ('−' if i < 0 else '') + str(abs(i)), italic=False)
    for j in (-4, -3, -2, -1, 1, 2, 3, 4): g.text((g.P(0, 0)[0] + (-5 if j < 0 else 6), g.P(0, j)[1] + 4), ('−' if j < 0 else '') + str(abs(j)), italic=False, anchor='end' if j < 0 else 'start')
    g.text((g.P(0, 0)[0] - 5, g.P(0, 0)[1] + 15), '0', italic=False, anchor='end'); g.text(g.P(2.6, 2.2), 'y = f(x)', size=14)
    return g.svg()


def fig12():
    s = Svg(320, 170); u = 9.6; v = 24; X = lambda x, y: (62 + x * u, 34 + y * v)
    s.poly([X(0, 0), X(25, 0), X(25, 3.6), X(15, 1.8), X(0, 1.2)], fill=SHADE)

    def strz(p, q):
        s.line(p, q, w=1); L = math.dist(p, q); d = ((q[0] - p[0]) / L, (q[1] - p[1]) / L)
        for (a, b), k in ((p, 1), (q, -1)): s.poly([(a + k * 7 * d[0] - 3.4 * d[1], b + k * 7 * d[1] + 3.4 * d[0]), (a, b), (a + k * 7 * d[0] + 3.4 * d[1], b + k * 7 * d[1] - 3.4 * d[0])], fill=INK, w=.8)
    x0, y0 = X(0, 0); strz((x0 - 9, y0), (x0 - 9, y0 + 1.2 * v)); s.text((x0 - 36, y0 + .6 * v + 5), '1,2 m', italic=False, size=13)
    strz((x0, y0 - 10), (X(9, 0)[0], y0 - 10)); s.text((X(4.5, 0)[0], y0 - 16), 'x'); strz(X(9, 0), X(9, 1.56)); s.text((X(9, 0)[0] + 11, y0 + 22), 'y')
    b = X(0, 3.6)[1] + 20; strz((x0, b), (X(25, 0)[0], b)); s.text((X(12.5, 0)[0], b - 7), '25 m', italic=False, size=13)
    s.line(X(0, 1.2), (x0, b + 6), dash=True, w=.9); s.line(X(25, 3.6), (X(25, 0)[0], b + 6), dash=True, w=.9)
    return s.svg()


def fig20():
    s = Svg(260, 250); c, r = (130, 126), 98; P = lambda d, q=r: (c[0] + q * math.cos(math.radians(d)), c[1] - q * math.sin(math.radians(d)))
    A_, B, C = P(220), P(320), P(120); s.circle(c, r); s.poly([A_, B, C])
    for q in (A_, B, C): s.line(c, q)
    s.dot(c, r=2.4); s.text((c[0], c[1] + 18), 'O'); s.text((B[0] - 40, B[1] - 9), '40°', italic=False, size=12); w = (B[0] - 38 * math.cos(math.radians(45)), B[1] - 38 * math.sin(math.radians(45))); s.line(w, (w[0] + 20, w[1] - 26), w=.8); s.text((w[0] + 23, w[1] - 30), '10°', italic=False, size=12)
    s.text((A_[0] - 9, A_[1] + 12), 'A'); s.text((B[0] + 9, B[1] + 12), 'B'); s.text((C[0] - 6, C[1] - 6), 'C')
    return s.svg()


def fig22():
    ab, bc, ac = 4, 4.6, 6.88; x = (ab ** 2 + ac ** 2 - bc ** 2) / (2 * ab); y = math.sqrt(ac ** 2 - x * x); u = 36; k = 3.2 / 6.88
    X = lambda p: (26 + p[0] * u, 22 + (y - p[1]) * u); A_, B, C = (0, 0), (ab, 0), (x, y); D = (x * k, y * k); E = (D[0] + (D[0] - B[0]) * .22, D[1] + (D[1] - B[1]) * .22)
    s = Svg(X(C)[0] + 26, y * u + 50); s.poly([X(A_), X(B), X(C)]); s.line(X(B), X(E), w=1.1)
    s.text((X(A_)[0] - 8, X(A_)[1] + 14), 'A'); s.text((X(B)[0] + 6, X(B)[1] + 14), 'B'); s.text((X(C)[0] + 9, X(C)[1] - 2), 'C'); s.text((X(D)[0] - 12, X(D)[1] + 5), 'D')
    s.text((X((2, 0))[0], X((2, 0))[1] + 17), '4', italic=False); s.text(((X(A_)[0] + X(D)[0]) / 2 - 15, (X(A_)[1] + X(D)[1]) / 2 - 2), '3,2', italic=False); s.text(((X(B)[0] + X(C)[0]) / 2 + 17, (X(B)[1] + X(C)[1]) / 2 + 6), '4,6', italic=False)
    return s.svg()


PL = {4000: 75, 4800: 50, 5000: 20, 6000: 10, 7000: 5}


def fig24():
    s = Svg(330, 260, 13); left, bottom, top, right = 34, 200, 38, 322; ux = (right - left) / 5; uy = (bottom - top) / 80
    s.text((left - 26, 16), 'liczba pracowników', italic=False, anchor='start')
    for j in range(0, 81, 10): s.line((left, bottom - j * uy), (right, bottom - j * uy), w=.6, color=GRID); s.text((left - 6, bottom - j * uy + 4), str(j), italic=False, anchor='end')
    for i, (p, n) in enumerate(PL.items()):
        x = left + i * ux + ux * .25; s.add(f'<rect x="{x:.1f}" y="{bottom - n * uy:.1f}" width="{ux * .5:.1f}" height="{n * uy:.1f}" fill="{SHADE}" stroke="{INK}" stroke-width="1.1"/>')
        s.text((x + ux * .25, bottom - n * uy - 5), str(n), italic=False); s.text((x + ux * .25, bottom + 17), str(p), italic=False)
    s.line((left, top), (left, bottom), w=1.2); s.line((left, bottom), (right, bottom), w=1.2); s.text(((left + right) / 2, 242), 'płaca miesięczna brutto (w złotych)', italic=False)
    return s.svg()


# ---------- zadania ----------
t('1', 'wybor', 1, 'I', 'I.1 I.4', WYB + '\n\nWartość wyrażenia $\\left(1+3\\cdot2^{-1}\\right)^{-2}$ jest równa',
  opcje={'A': '$\\tfrac{25}4$', 'B': '$\\tfrac4{25}$', 'C': '$\\tfrac{36}{49}$', 'D': '$\\tfrac{40}9$'}, poprawna='B',
  bledy={'A': 'To kwadrat liczby $\\tfrac52$; ujemny wykładnik oznacza jeszcze odwrotność.', 'C': 'To $\\left(\\tfrac76\\right)^{-2}$: potraktowano $3\\cdot2^{-1}$ jak $\\tfrac16$, a jest to $\\tfrac32$.', 'D': 'Najpierw oblicz nawias: $1+\\tfrac32=\\tfrac52$, a potem podnieś go do potęgi $-2$.'},
  hint=['$2^{-1}=\\tfrac12$. Oblicz wartość nawiasu.', 'Nawias jest równy $\\tfrac52$, a $\\left(\\tfrac52\\right)^{-2}=\\left(\\tfrac25\\right)^2$.'],
  rozwiazanie='$\\left(1+3\\cdot\\tfrac12\\right)^{-2}=\\left(\\tfrac52\\right)^{-2}=\\left(\\tfrac25\\right)^2=\\tfrac4{25}$.')

t('2', 'wybor', 1, 'I', 'I.9', WYB + '\n\nWartość wyrażenia $2\\log_55+1-\\frac12\\log_5625$ jest równa',
  opcje={'A': '$1$', 'B': '$5$', 'C': '$10$', 'D': '$25$'}, poprawna='A',
  bledy={'B': 'Ostatni składnik odejmujemy: $2+1-2$, a nie dodajemy.', 'C': '$\\log_55=1$, bo $5^1=5$.', 'D': 'Wartość logarytmu to wykładnik potęgi: $\\log_5625=4$.'},
  hint=['$\\log_55=1$. Jaką potęgą liczby $5$ jest $625$?', '$625=5^4$, więc $\\log_5625=4$.'],
  rozwiazanie='$2\\cdot1+1-\\tfrac12\\cdot4=2+1-2=1$.')

t('3', 'wybor', 1, 'III', 'XI.2', WYB + '\n\nWszystkich różnych liczb naturalnych czterocyfrowych, które są nieparzyste i podzielne przez $25$, jest',
  opcje={'A': '$9\\cdot9\\cdot2$', 'B': '$9\\cdot10\\cdot2$', 'C': '$9\\cdot9\\cdot4$', 'D': '$9\\cdot10\\cdot4$'}, poprawna='B',
  bledy={'A': 'Cyfrą setek może być także $0$, więc jest $10$ możliwości.', 'C': 'Cyfrę setek wybieramy na $10$ sposobów, a nieparzyste końcówki są tylko dwie: $25$ i $75$.', 'D': 'Końcówki $00$ i $50$ dają liczby parzyste; zostają $25$ i $75$.'},
  hint=['Jakie dwie ostatnie cyfry może mieć liczba podzielna przez $25$?', 'Nieparzyste końcówki to $25$ i $75$. Ile jest możliwości dla cyfry tysięcy, a ile dla cyfry setek?'],
  rozwiazanie='Końcówka to $25$ lub $75$ ($2$ możliwości), cyfra setek: $10$ możliwości, cyfra tysięcy: $9$. Razem $9\\cdot10\\cdot2=180$.')

t('4', 'wybor', 1, 'III', 'II.4', WYB + '\n\nDla każdej liczby rzeczywistej $x\\ne1$ wyrażenie $\\dfrac2{x-1}-5$ jest równe',
  opcje={'A': '$\\dfrac{-5x+1}{x-1}$', 'B': '$\\dfrac{-5x+7}{x-1}$', 'C': '$\\dfrac{-5x+3}{x-1}$', 'D': '$\\dfrac{-5x-3}{x-1}$'}, poprawna='B',
  bledy={'A': 'W liczniku jest $2-5(x-1)=2-5x+5$; po dodaniu $2+5=7$.', 'C': 'Wyraz wolny to $2+5=7$.', 'D': 'Minus przed nawiasem zmienia oba znaki: $-5(x-1)=-5x+5$.'},
  hint=['Zapisz $5$ jako ułamek o mianowniku $x-1$.', '$\\dfrac{2-5(x-1)}{x-1}$; uważaj na znaki przy opuszczaniu nawiasu.'],
  rozwiazanie='$\\dfrac2{x-1}-\\dfrac{5(x-1)}{x-1}=\\dfrac{2-5x+5}{x-1}=\\dfrac{-5x+7}{x-1}$.')

t('5', 'uzupelnij', 2, 'III', 'II.1 II.2', '**Dokończ zdanie. Wybierz dwie właściwe odpowiedzi spośród podanych.**\n\nDla każdej liczby rzeczywistej $x$ i dla każdej liczby rzeczywistej $y$ wyrażenie $9-(x^2-2xy+y^2)$ jest równe\n\nA. $[3-(x-2y)]^2$\n\nB. $[3+(x-2y)]^2$\n\nC. $[3-(x+2y)]^2$\n\nD. $[3-(x-y)]\\cdot[3+(x-y)]$\n\nE. $[3-(x+2y)]\\cdot[3+(x+2y)]$\n\nF. $-[(x-y)-3]\\cdot[(x-y)+3]$',
  luki=[luka('Pierwsza litera:', 'D', 'D', 'd', 'F', 'f'), luka('Druga litera:', 'F', 'F', 'f', 'D', 'd')],
  schemat=[{'pkt': 2, 'kryterium': 'Dwie odpowiedzi, obie poprawne: D i F.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
  uwagi=['Kolejność liter nie ma znaczenia; wpisz dwie różne litery.'],
  bledy_luk={str(i): {**{k: 'To kwadrat, czyli liczba nieujemna, a dane wyrażenie bywa ujemne, na przykład dla $x=4$, $y=0$.' for k in 'ABC'}, 'E': 'Po wymnożeniu otrzymujemy $9-(x+2y)^2$, a nie $9-(x-y)^2$.'} for i in (1, 2)},
  hint=['Rozpoznaj w nawiasie kwadrat różnicy.', '$9-(x-y)^2$ to różnica kwadratów liczb $3$ i $x-y$.'],
  rozwiazanie='$9-(x^2-2xy+y^2)=3^2-(x-y)^2=[3-(x-y)]\\cdot[3+(x-y)]$ (D). Ponieważ $3-(x-y)=-[(x-y)-3]$, jest to także $-[(x-y)-3]\\cdot[(x-y)+3]$ (F).')

t('6', 'otwarte', 3, 'III', 'III.5 II.3', '**Rozwiąż równanie** $$3x^3-6x^2-27x+54=0$$\n\n**Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-3$, $2$, $3$.'},
           {'pkt': 2, 'kryterium': 'Postać iloczynowa i rozwiązanie jednego z równań: $x^2-9=0$ albo $x-2=0$.'},
           {'pkt': 1, 'kryterium': 'Zapis lewej strony jako iloczynu wielomianów stopnia co najwyżej drugiego, np. $(x-2)(3x^2-27)$.'}],
  hint=['Podziel obie strony przez $3$, a potem pogrupuj wyrazy.', '$x^2(x-2)-9(x-2)=0$.'],
  rozwiazanie='$x^3-2x^2-9x+18=0$, $x^2(x-2)-9(x-2)=0$, $(x-2)(x^2-9)=0$, $(x-2)(x-3)(x+3)=0$. Rozwiązania: $x=-3$, $x=2$, $x=3$.')

t('7', 'wybor', 1, 'III', 'III.1', WYB + '\n\nRównanie $$\\frac{(x^2+x)(x+3)(x-1)}{x^2-1}=0$$ ma w zbiorze liczb rzeczywistych dokładnie', szerokie=1,
  opcje={'A': 'jedno rozwiązanie: $x=-3$.', 'B': 'dwa rozwiązania: $x=-3$, $x=0$.', 'C': 'trzy rozwiązania: $x=-3$, $x=-1$, $x=0$.', 'D': 'cztery rozwiązania: $x=-3$, $x=-1$, $x=0$, $x=1$.'}, poprawna='B',
  bledy={'A': 'Pominięte rozwiązanie $x=0$: $x^2+x=x(x+1)$ zeruje się także dla $0$.', 'C': 'Liczba $-1$ zeruje mianownik, więc nie należy do dziedziny.', 'D': 'Liczby $-1$ i $1$ zerują mianownik, więc nie należą do dziedziny.'},
  hint=['Zacznij od dziedziny: $x^2-1\\ne0$.', 'Licznik zeruje się dla $-3$, $-1$, $0$ i $1$. Które z tych liczb należą do dziedziny?'],
  rozwiazanie='Dziedzina: $x\\ne-1$ i $x\\ne1$. Licznik $x(x+1)(x+3)(x-1)$ zeruje się dla $x\\in\\{-3,-1,0,1\\}$. Do dziedziny należą $-3$ i $0$.')

t('8', 'wybor', 1, 'III', 'I.7 I.6', 'Spośród nierówności A–D wybierz tę, której zbiór wszystkich rozwiązań zaznaczono na osi liczbowej.', rysunek=fig8(),
  opcje={'A': '$|x+2|\\le2$', 'B': '$|x-2|\\le2$', 'C': '$|x+2|\\ge2$', 'D': '$|x-2|\\ge2$'}, poprawna='C',
  bledy={'A': 'To przedział $[-4,0]$, czyli część osi, której nie zaznaczono (poza końcami).', 'B': 'To przedział $[0,4]$.', 'D': 'Tu środkiem byłaby liczba $2$, a końcami $0$ i $4$.'},
  hint=['Która liczba leży w połowie drogi między $-4$ a $0$?', '$|x+2|$ to odległość liczby $x$ od $-2$. Zaznaczono liczby odległe od $-2$ co najmniej o $2$.'],
  rozwiazanie='Końce przedziałów, $-4$ i $0$, leżą w odległości $2$ od liczby $-2$. Zaznaczono liczby odległe od $-2$ o co najmniej $2$, czyli $|x-(-2)|\\ge2$, a więc $|x+2|\\ge2$.')

UK = lambda a, b: '$\\begin{cases}' + a + '\\\\ ' + b + '\\end{cases}$'
t('9', 'wybor', 1, 'III', 'IV.2', 'Klient banku wypłacił z bankomatu kwotę $1040$ zł. Bankomat wydał kwotę w banknotach o nominałach $20$ zł, $50$ zł oraz $100$ zł. Banknotów $100$-złotowych było dwa razy więcej niż $50$-złotowych, a banknotów $20$-złotowych było o $2$ mniej niż $50$-złotowych.\n\nNiech $x$ oznacza liczbę banknotów $50$-złotowych, a $y$ – liczbę banknotów $20$-złotowych, które otrzymał ten klient.\n\n' + WYB + '\n\nPoprawny układ równań prowadzący do obliczenia liczb $x$ i $y$ to', szerokie=1,
  opcje={'A': UK('20y+50x+100\\cdot2x=1040', 'y=x-2'), 'B': UK('20y+50x+50x\\cdot2=1040', 'y=x-2'), 'C': UK('20y+50x+100\\cdot2x=1040', 'x=y-2'), 'D': UK('20y+50x+50x\\cdot2=1040', 'x=y-2')}, poprawna='A',
  bledy={'B': 'Banknotów $100$-złotowych jest $2x$, więc ich wartość to $100\\cdot2x$.', 'C': 'Banknotów $20$-złotowych jest o $2$ mniej niż $50$-złotowych: $y=x-2$.', 'D': 'Wartość banknotów $100$-złotowych to $100\\cdot2x$, a drugie równanie powinno mieć postać $y=x-2$.'},
  hint=['Ile jest banknotów $100$-złotowych i jaka jest ich łączna wartość?', '„O $2$ mniej niż $50$-złotowych” to $x-2$.'],
  rozwiazanie='Banknotów $100$-złotowych jest $2x$. Wartość: $20y+50x+100\\cdot2x=1040$. Liczba banknotów $20$-złotowych: $y=x-2$. To układ A; jego rozwiązanie to $x=4$, $y=2$.')

W10 = 'Na rysunku, w kartezjańskim układzie współrzędnych $(x,y)$, przedstawiono wykres funkcji $f$ określonej dla każdego $x\\in[-5,4)$. Na tym wykresie zaznaczono punkty o współrzędnych całkowitych.'
t('10.1', 'krotka', 1, 'II', 'V.4', '**Zapisz zbiór wartości funkcji $f$.**', wstep=W10, rysunek=fig10(),
  luki=[luka('Zbiorem wartości funkcji $f$ jest', '[-4,4]', '[-4,4]', '<-4,4>')],
  bledy_luk={'1': {'[-4,4)': 'Wartość $4$ jest przyjmowana: $f(-1)=4$.', '[-5,4)': 'To dziedzina funkcji. Zbiór wartości odczytujemy z osi $Oy$.', '[-4,2]': 'Najwyższym punktem wykresu jest $(-1,4)$.'}},
  hint=['Wartości funkcji odczytujemy z osi $Oy$.', 'Znajdź najniższy i najwyższy punkt wykresu.'],
  rozwiazanie='Najniższy punkt wykresu to $(1,-4)$, a najwyższy $(-1,4)$. Funkcja przyjmuje wszystkie wartości pomiędzy, więc zbiorem wartości jest $[-4,4]$.')

t('10.2', 'pf', 1, 'II', 'V.4', PF, wstep=W10, rysunek=fig10(),
  stwierdzenia=['Dla każdego argumentu z przedziału $(-4,-2)$ funkcja $f$ przyjmuje wartości ujemne.', 'Funkcja $f$ ma trzy miejsca zerowe.'], poprawna='FP',
  bledy_pf={'1': 'Wykres przecina oś $Ox$ jeszcze przed argumentem $-2$; na przykład $f\\left(-\\tfrac{13}6\\right)=\\tfrac12$.', '2': 'Wykres ma z osią $Ox$ trzy punkty wspólne. Punkt $(4,0)$ do niego nie należy, bo $4$ nie należy do dziedziny.'},
  hint=['Sprawdź, gdzie dokładnie wykres przecina oś $Ox$ między $-3$ a $-2$.', 'Pusta kropka oznacza punkt, który nie należy do wykresu.'],
  rozwiazanie='$f(-3)=-2$, $f(-2)=1$, więc jeszcze przed argumentem $-2$ funkcja przyjmuje wartości dodatnie (F). Miejsca zerowe: $-4$, jedno między $-3$ a $-2$ oraz $0$; liczba $4$ nie należy do dziedziny, więc są trzy (P).')

t('10.3', 'wybor', 1, 'II', 'V.4', WYB + '\n\nNajmniejsza wartość funkcji $f$ w przedziale $[-4,0]$ jest równa', wstep=W10, rysunek=fig10(),
  opcje={'A': '$(-4)$', 'B': '$(-3)$', 'C': '$(-2)$', 'D': '$0$'}, poprawna='C',
  bledy={'A': 'Tę wartość funkcja przyjmuje dla $x=1$, a ta liczba nie należy do $[-4,0]$.', 'B': 'To argument, dla którego funkcja ma tu wartość najmniejszą. Pytanie dotyczy wartości.', 'D': 'To wartość funkcji na końcach przedziału; dla $x=-3$ jest ona mniejsza.'},
  hint=['Ogranicz się do części wykresu nad i pod odcinkiem od $-4$ do $0$ na osi $Ox$.', 'Najniższy punkt tej części wykresu to $(-3,-2)$.'],
  rozwiazanie='W przedziale $[-4,0]$ najniższym punktem wykresu jest $(-3,-2)$, więc najmniejszą wartością jest $-2$.')

t('11', 'wybor', 1, 'III', 'IX.4 IX.3', 'W kartezjańskim układzie współrzędnych $(x,y)$ dane są: punkt $A=(8,11)$ oraz okrąg o równaniu $(x-3)^2+(y+1)^2=25$.\n\n' + WYB + '\n\nOdległość punktu $A$ od środka tego okręgu jest równa',
  opcje={'A': '$25$', 'B': '$13$', 'C': '$\\sqrt{125}$', 'D': '$\\sqrt{265}$'}, poprawna='B',
  bledy={'A': 'To kwadrat promienia okręgu.', 'C': 'Błędna druga współrzędna środka: $y+1=y-(-1)$, więc jest to $-1$. Dla środka $(3,1)$ wyszłoby $\\sqrt{125}$.', 'D': 'Błędna pierwsza współrzędna środka: z $x-3$ odczytujemy $3$. Dla środka $(-3,-1)$ wyszłoby $\\sqrt{265}$.'},
  hint=['Odczytaj środek okręgu; uważaj na znak przy $y$.', 'Środkiem jest $S=(3,-1)$. Zastosuj wzór na odległość punktów.'],
  rozwiazanie='$S=(3,-1)$. $|AS|=\\sqrt{(8-3)^2+(11+1)^2}=\\sqrt{25+144}=\\sqrt{169}=13$.')

W12 = 'Basen ma długość $25$ m. W najpłytszym miejscu jego głębokość jest równa $1{,}2$ m. Przekrój podłużny tego basenu przedstawiono poglądowo na rysunku. Głębokość $y$ basenu zmienia się wraz z odległością $x$ od brzegu w sposób opisany funkcją:\n\n- $y=ax+b$ dla $0\\le x\\le15$ m\n- $y=0{,}18x-0{,}9$ dla $15\\text{ m}\\le x\\le25$ m.\n\nOdległość $x$ jest mierzona od płytszego brzegu w poziomie na powierzchni wody (zobacz rysunek). Wielkości $x$ i $y$ są wyrażone w metrach.'
t('12.1', 'wybor', 1, 'III', 'V.2', WYB + '\n\nNajwiększa głębokość basenu jest równa', wstep=W12, rysunek=fig12(),
  opcje={'A': '$5{,}4$ m', 'B': '$3{,}6$ m', 'C': '$2{,}2$ m', 'D': '$1{,}8$ m'}, poprawna='B',
  bledy={'A': 'Wyraz wolny $0{,}9$ odejmujemy: $4{,}5-0{,}9$.', 'C': 'Podstaw $x=25$ do drugiego wzoru: $0{,}18\\cdot25-0{,}9$.', 'D': 'To głębokość w odległości $15$ m od brzegu, gdzie łączą się dwie części dna.'},
  hint=['Przy którym brzegu basen jest najgłębszy?', 'Podstaw $x=25$ do wzoru $y=0{,}18x-0{,}9$.'],
  rozwiazanie='Basen jest najgłębszy przy drugim brzegu, dla $x=25$: $y=0{,}18\\cdot25-0{,}9=4{,}5-0{,}9=3{,}6$ (m).')

t('12.2', 'otwarte', 2, 'III', 'V.6 V.5', '**Oblicz wartość współczynnika $a$ oraz wartość współczynnika $b$. Zapisz obliczenia.**', wstep=W12, rysunek=fig12(),
  schemat=[{'pkt': 2, 'kryterium': 'Oba współczynniki: $b=1{,}2$ i $a=0{,}04$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $b=1{,}2$.'}],
  hint=['Przy płytszym brzegu $x=0$. Jaka jest tam głębokość?', 'W odległości $15$ m oba wzory dają tę samą głębokość. Oblicz ją z drugiego wzoru.'],
  rozwiazanie='Dla $x=0$ głębokość jest równa $1{,}2$, więc $b=1{,}2$. Dla $x=15$: $y=0{,}18\\cdot15-0{,}9=1{,}8$. Zatem $15a+1{,}2=1{,}8$, $15a=0{,}6$, $a=0{,}04$.')

W13 = 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=-(x-1)^2+2$.'
t('13.1', 'wybor', 1, 'III', 'V.8', WYB + '\n\nWykresem funkcji $f$ jest parabola, której wierzchołek ma współrzędne', wstep=W13,
  opcje={'A': '$(1,2)$', 'B': '$(-1,2)$', 'C': '$(1,-2)$', 'D': '$(-1,-2)$'}, poprawna='A',
  bledy={'B': 'We wzorze $a(x-p)^2+q$ przed $p$ stoi minus, więc $x-1$ oznacza $p=1$.', 'C': 'Drugą współrzędną odczytujemy bez zmiany znaku: $q=2$.', 'D': 'Porównaj wzór z $a(x-p)^2+q$: $p=1$, $q=2$.'},
  hint=['To postać kanoniczna $f(x)=a(x-p)^2+q$.', 'Wierzchołkiem jest punkt $(p,q)$.'],
  rozwiazanie='W postaci kanonicznej $f(x)=a(x-p)^2+q$ wierzchołkiem jest $(p,q)$. Tutaj $p=1$ i $q=2$, więc wierzchołek to $(1,2)$.')

t('13.2', 'wybor', 1, 'III', 'V.8 V.4', WYB + '\n\nZbiorem wartości funkcji $f$ jest przedział', wstep=W13,
  opcje={'A': '$(-\\infty,2]$', 'B': '$(-\\infty,2)$', 'C': '$(2,+\\infty)$', 'D': '$[2,+\\infty)$'}, poprawna='A',
  bledy={'B': 'Wartość $2$ jest przyjmowana: $f(1)=2$, więc przedział jest domknięty.', 'C': 'Ramiona paraboli są skierowane w dół, więc $2$ jest wartością największą.', 'D': 'Współczynnik przy kwadracie jest ujemny, więc $2$ jest wartością największą.'},
  hint=['Jak są skierowane ramiona paraboli?', 'Wierzchołek $(1,2)$ jest najwyższym punktem wykresu.'],
  rozwiazanie='$a=-1<0$, więc ramiona są skierowane w dół, a wierzchołek $(1,2)$ jest najwyższym punktem. Zbiorem wartości jest $(-\\infty,2]$.')

W14 = 'Dany jest ciąg $(a_n)$ określony wzorem $a_n=\\dfrac{7^n}{21}$ dla każdej liczby naturalnej $n\\ge1$.'
t('14.1', 'wybor', 1, 'III', 'VI.1 I.4', WYB + '\n\nPięćdziesiątym wyrazem ciągu $(a_n)$ jest', wstep=W14,
  opcje={'A': '$\\dfrac{7^{49}}3$', 'B': '$\\dfrac{7^{50}}3$', 'C': '$\\dfrac{7^{51}}3$', 'D': '$\\dfrac{7^{52}}3$'}, poprawna='A',
  bledy={'B': 'Mianownik $21$ podzielono przez $7$, a licznik nie; po skróceniu wykładnik maleje o $1$.', 'C': 'Dzielenie przez $7$ zmniejsza wykładnik, a nie zwiększa.', 'D': 'W liczniku jest $7^{50}$, a skrócenie przez $7$ daje $7^{49}$.'},
  hint=['Podstaw $n=50$ i zapisz $21$ jako $3\\cdot7$.', '$\\dfrac{7^{50}}{3\\cdot7}$; skróć ułamek przez $7$.'],
  rozwiazanie='$a_{50}=\\dfrac{7^{50}}{21}=\\dfrac{7^{50}}{3\\cdot7}=\\dfrac{7^{49}}3$.')

t('14.2', 'pf', 1, 'III', 'VI.4 VI.1', PF, wstep=W14,
  stwierdzenia=['Ciąg $(a_n)$ jest geometryczny.', 'Suma trzech początkowych wyrazów ciągu $(a_n)$ jest równa $20$.'], poprawna='PF',
  bledy_pf={'1': '$\\dfrac{a_{n+1}}{a_n}=7$ dla każdego $n$, więc ciąg jest geometryczny.', '2': '$\\tfrac13+\\tfrac73+\\tfrac{49}3=\\tfrac{57}3=19$.'},
  hint=['Oblicz iloraz $\\dfrac{a_{n+1}}{a_n}$.', 'Trzy pierwsze wyrazy to $\\tfrac13$, $\\tfrac73$ i $\\tfrac{49}3$.'],
  rozwiazanie='$\\dfrac{a_{n+1}}{a_n}=\\dfrac{7^{n+1}}{7^n}=7$, iloraz jest stały (P). $a_1+a_2+a_3=\\tfrac13+\\tfrac73+\\tfrac{49}3=\\tfrac{57}3=19$ (F).')

t('15', 'wybor', 1, 'III', 'IX.2 V.6', 'Na płaszczyźnie, w kartezjańskim układzie współrzędnych $(x,y)$, dana jest prosta $k$ o równaniu $y=3x+b$, przechodząca przez punkt $A=(-1,3)$.\n\n' + WYB + '\n\nWspółczynnik $b$ w równaniu tej prostej jest równy',
  opcje={'A': '$0$', 'B': '$6$', 'C': '$(-10)$', 'D': '$8$'}, poprawna='B',
  bledy={'A': 'Błąd znaku: $3\\cdot(-1)=-3$, więc $3=-3+b$.', 'C': 'Zamienione współrzędne: $x=-1$, $y=3$.', 'D': 'Z równania $3=-3+b$ wynika $b=3+3=6$.'},
  hint=['Współrzędne punktu $A$ spełniają równanie prostej.', '$3=3\\cdot(-1)+b$.'],
  rozwiazanie='$3=3\\cdot(-1)+b$, więc $b=3+3=6$.')

W16 = 'Dany jest ciąg $(a_n)$ określony wzorem $a_n=3n-1$ dla każdej liczby naturalnej $n\\ge1$.'
t('16.1', 'krotka', 1, 'IV', 'VI.3', '**Dokończ zdanie tak, aby było prawdziwe. Wybierz odpowiedź A, B albo C oraz jej uzasadnienie 1., 2. albo 3.**\n\nCiąg $(a_n)$ jest\n\n**A.** rosnący, **B.** malejący, **C.** stały,\n\nponieważ dla każdej liczby naturalnej $n\\ge1$\n\n**1.** $a_{n+1}-a_n=-1$\n\n**2.** $a_{n+1}-a_n=0$\n\n**3.** $a_{n+1}-a_n=3$', wstep=W16,
  luki=[luka('Litera (A, B albo C):', 'A', 'A', 'a'), luka('Numer (1, 2 albo 3):', '3', '3', '3.')],
  schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: A3.'}],
  bledy_luk={'1': {'B': '$a_1=2$, $a_2=5$: wyrazy rosną.', 'C': '$a_1=2$, $a_2=5$: wyrazy nie są równe.'}, '2': {'1': 'Liczba $-1$ to wyraz wolny we wzorze; różnica kolejnych wyrazów jest równa $3$.', '2': 'Różnica równa $0$ oznaczałaby ciąg stały.'}},
  hint=['Zapisz $a_{n+1}=3(n+1)-1$.', 'Oblicz $a_{n+1}-a_n$ i sprawdź znak.'],
  rozwiazanie='$a_{n+1}-a_n=3(n+1)-1-(3n-1)=3n+2-3n+1=3>0$, więc ciąg jest rosnący. Odpowiedź A3.')

t('16.2', 'wybor', 1, 'III', 'III.3 VI.1', WYB + '\n\nNajmniejszą wartością $n$, dla której wyraz $a_n$ jest większy od $25$, jest', wstep=W16,
  opcje={'A': '$8$', 'B': '$9$', 'C': '$7$', 'D': '$26$'}, poprawna='B',
  bledy={'A': '$a_8=23$, a to mniej niż $25$.', 'C': '$a_7=20$, a to mniej niż $25$.', 'D': '$a_{26}=77$ jest większy od $25$, ale warunek spełniają już wcześniejsze wyrazy.'},
  hint=['Rozwiąż nierówność $3n-1>25$.', '$n>\\tfrac{26}3$, a $n$ jest liczbą naturalną.'],
  rozwiazanie='$3n-1>25$, $n>\\tfrac{26}3=8\\tfrac23$. Najmniejsza liczba naturalna to $9$; $a_9=26$.')

t('16.3', 'wybor', 1, 'III', 'VI.5', WYB + '\n\nSuma $n$ początkowych wyrazów ciągu $(a_n)$ jest równa $57$ dla $n$ równego', wstep=W16,
  opcje={'A': '$6$', 'B': '$23$', 'C': '$5$', 'D': '$11$'}, poprawna='A',
  bledy={'B': 'Suma $23$ wyrazów jest dużo większa od $57$; już szósty wyraz to $17$.', 'C': 'Suma pięciu wyrazów to $2+5+8+11+14=40$.', 'D': 'Suma jedenastu wyrazów to $187$.'},
  hint=['Wypisuj kolejne wyrazy i dodawaj: $2$, $5$, $8$, …', 'Możesz też użyć wzoru $S_n=\\dfrac{2+(3n-1)}2\\cdot n$.'],
  rozwiazanie='$2+5+8+11+14+17=57$, czyli $n=6$. Ze wzoru: $S_6=\\tfrac{2+17}2\\cdot6=57$.')

t('17', 'wybor', 1, 'III', 'IX.1 IX.2', 'Na płaszczyźnie, w kartezjańskim układzie współrzędnych $(x,y)$, dane są:\n\n- prosta $k$ o równaniu $y=\\frac12x+5$\n- prosta $l$ o równaniu $y-1=-2x$.\n\n' + WYB + '\n\nProste $k$ i $l$', szerokie=1,
  opcje={'A': 'się pokrywają.', 'B': 'nie mają punktów wspólnych.', 'C': 'są prostopadłe.', 'D': 'przecinają się pod kątem $30^\\circ$.'}, poprawna='C',
  bledy={'A': 'Współczynniki kierunkowe są różne, więc to dwie różne proste.', 'B': 'Bez punktów wspólnych są różne proste równoległe, a te mają równe współczynniki kierunkowe.', 'D': 'Iloczyn współczynników kierunkowych jest równy $-1$, więc kąt ma $90^\\circ$.'},
  hint=['Zapisz równanie prostej $l$ w postaci kierunkowej.', '$l$: $y=-2x+1$. Oblicz iloczyn współczynników kierunkowych.'],
  rozwiazanie='$l$: $y=-2x+1$. $\\tfrac12\\cdot(-2)=-1$, więc proste są prostopadłe.')

t('18', 'wybor', 1, 'III', 'VII.2 II.1', WYB + '\n\nWartość wyrażenia $(1-\\cos20^\\circ)\\cdot(1+\\cos20^\\circ)-\\sin^220^\\circ$ jest równa',
  opcje={'A': '$(-1)$', 'B': '$0$', 'C': '$1$', 'D': '$20$'}, poprawna='B',
  bledy={'A': '$1-\\cos^220^\\circ$ to $\\sin^220^\\circ$, a różnica dwóch równych liczb to $0$.', 'C': 'Jedynce jest równa suma $\\sin^220^\\circ+\\cos^220^\\circ$; tutaj sinus odejmujemy.', 'D': 'Miara kąta nie jest wartością wyrażenia; skorzystaj z jedynki trygonometrycznej.'},
  hint=['Zastosuj wzór na różnicę kwadratów.', '$1-\\cos^220^\\circ=\\sin^220^\\circ$.'],
  rozwiazanie='$(1-\\cos^220^\\circ)-\\sin^220^\\circ=\\sin^220^\\circ-\\sin^220^\\circ=0$.')

t('19', 'wybor', 1, 'III', 'XII.1', 'W pojemniku są wyłącznie kule białe i czerwone. Stosunek liczby kul białych do liczby kul czerwonych jest równy $4:5$. Z pojemnika losujemy jedną kulę.\n\n' + WYB + '\n\nPrawdopodobieństwo wylosowania kuli białej jest równe',
  opcje={'A': '$\\tfrac49$', 'B': '$\\tfrac45$', 'C': '$\\tfrac19$', 'D': '$\\tfrac14$'}, poprawna='A',
  bledy={'B': 'To stosunek kul białych do czerwonych; dzielimy przez liczbę wszystkich kul.', 'C': 'Na $9$ kul przypadają $4$ białe, a nie $1$.', 'D': 'Białe kule to $4$ części z $9$.'},
  hint=['Ile części przypada na wszystkie kule?', 'Białe to $4$ części z $4+5=9$.'],
  rozwiazanie='Białych jest $4n$, czerwonych $5n$, wszystkich $9n$. $P=\\tfrac{4n}{9n}=\\tfrac49$.')

t('20', 'wybor', 1, 'III', 'VIII.5', 'Punkty $A$, $B$ oraz $C$ leżą na okręgu o środku w punkcie $O$. Kąt $ABO$ ma miarę $40^\\circ$, a kąt $OBC$ ma miarę $10^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta $ACO$ jest równa', rysunek=fig20(),
  opcje={'A': '$30^\\circ$', 'B': '$40^\\circ$', 'C': '$50^\\circ$', 'D': '$60^\\circ$'}, poprawna='B',
  bledy={'A': 'To różnica $40^\\circ-10^\\circ$; tych kątów nie odejmujemy, tylko dodajemy.', 'C': 'To miara kąta $ABC$. Kąt środkowy $AOC$ ma $100^\\circ$, a w trójkącie $AOC$ zostaje po $40^\\circ$.', 'D': 'Kąt $AOC$ ma $100^\\circ$, więc na dwa równe kąty przy podstawie zostaje $80^\\circ$.'},
  hint=['Kąt $ABC$ ma $40^\\circ+10^\\circ=50^\\circ$. Jaką miarę ma kąt środkowy $AOC$?', 'Trójkąt $AOC$ jest równoramienny, bo $|OA|=|OC|$.'],
  rozwiazanie='Kąt wpisany $ABC$ ma $50^\\circ$, więc kąt środkowy $AOC$ oparty na tym samym łuku ma $100^\\circ$. Trójkąt $AOC$ jest równoramienny ($|OA|=|OC|$), zatem $|\\sphericalangle ACO|=\\tfrac{180^\\circ-100^\\circ}2=40^\\circ$.')

t('21', 'otwarte', 2, 'IV', 'VII.4 VIII.1', 'Dany jest trójkąt $ABC$ o bokach długości $6$, $7$ oraz $8$.\n\n**Oblicz cosinus największego kąta tego trójkąta. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Zastosowanie twierdzenia cosinusów i wynik: $\\cos\\alpha=\\tfrac14$.'}, {'pkt': 1, 'kryterium': 'Zapis równania $8^2=6^2+7^2-2\\cdot6\\cdot7\\cdot\\cos\\alpha$.'}],
  hint=['Największy kąt leży naprzeciw najdłuższego boku.', 'Zastosuj twierdzenie cosinusów dla boku długości $8$.'],
  rozwiazanie='Największy kąt $\\alpha$ leży naprzeciw boku $8$. $8^2=6^2+7^2-2\\cdot6\\cdot7\\cos\\alpha$, $64=85-84\\cos\\alpha$, $\\cos\\alpha=\\tfrac{21}{84}=\\tfrac14$.')

t('22', 'wybor', 1, 'III', 'VIII.7', 'W trójkącie $ABC$ bok $AB$ ma długość $4\\text{,}$ a bok $BC$ ma długość $4{,}6$. Dwusieczna kąta $ABC$ przecina bok $AC$ w punkcie $D$ takim, że $|AD|=3{,}2$ (zobacz rysunek).\n\n' + WYB + '\n\nOdcinek $CD$ ma długość', rysunek=fig22(),
  opcje={'A': '$\\tfrac{64}{23}$', 'B': '$\\tfrac{16}5$', 'C': '$\\tfrac{23}4$', 'D': '$\\tfrac{92}{25}$'}, poprawna='D',
  bledy={'A': 'Odwrócona proporcja. Dłuższy odcinek leży przy dłuższym boku, a $\\tfrac{64}{23}<3{,}2$.', 'B': 'Tak byłoby dla $|AB|=|BC|$; dwusieczna dzieli bok $AC$ na połowy tylko wtedy.', 'C': 'To $\\tfrac{4\\cdot4{,}6}{3{,}2}$; w proporcji $\\tfrac{|CD|}{|AD|}=\\tfrac{|BC|}{|AB|}$ mnożymy $3{,}2$ przez $\\tfrac{4{,}6}4$.'},
  uwagi=['Zagadnienie spoza podstawy programowej z 2024 r. (twierdzenie o dwusiecznej kąta).'],
  hint=['Dwusieczna kąta dzieli przeciwległy bok na odcinki proporcjonalne do pozostałych boków.', '$\\dfrac{|CD|}{|AD|}=\\dfrac{|BC|}{|AB|}$.'],
  rozwiazanie='Z twierdzenia o dwusiecznej kąta $\\dfrac{|CD|}{|AD|}=\\dfrac{|BC|}{|AB|}$, więc $|CD|=3{,}2\\cdot\\tfrac{4{,}6}4=3{,}68=\\tfrac{92}{25}$.')

t('23', 'otwarte', 4, 'III', 'XIII V.11', 'Rodzinna firma stolarska produkuje małe wiatraki ogrodowe. Na podstawie analizy rzeczywistych wpływów i wydatków stwierdzono, że:\n\n- przychód $P$ (w złotych) z tygodniowej sprzedaży $x$ wiatraków można opisać funkcją $P(x)=251x$\n- koszt $K$ (w złotych) produkcji $x$ wiatraków w ciągu jednego tygodnia można określić funkcją $K(x)=x^2+21x+170$.\n\nTygodniowo w zakładzie można wyprodukować co najwyżej $150$ wiatraków.\n\n**Oblicz, ile tygodniowo wiatraków należy sprzedać, aby zysk zakładu w ciągu jednego tygodnia był największy. Oblicz ten największy zysk. Zapisz obliczenia.**\n\nWskazówka: przyjmij, że zysk jest różnicą przychodu i kosztów.',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i oba wyniki: $x=115$ oraz zysk $13\\,055$ zł.'},
           {'pkt': 3, 'kryterium': 'Dziedzina (liczby całkowite od $0$ do $150$), pierwsza współrzędna wierzchołka $115$ i stwierdzenie, że należy ona do dziedziny.'},
           {'pkt': 2, 'kryterium': 'Wzór funkcji zysku: $Z(x)=-x^2+230x-170$.'}, {'pkt': 1, 'kryterium': 'Zapis $Z(x)=P(x)-K(x)$.'}],
  hint=['Zapisz zysk jako $Z(x)=P(x)-K(x)$; pamiętaj o nawiasie przy odejmowaniu.', '$Z(x)=-x^2+230x-170$. Gdzie leży wierzchołek paraboli?'],
  rozwiazanie='$Z(x)=251x-(x^2+21x+170)=-x^2+230x-170$, gdzie $x$ jest liczbą całkowitą od $0$ do $150$. Wierzchołek: $x=\\tfrac{-230}{-2}=115$, należy do dziedziny. $Z(115)=-13\\,225+26\\,450-170=13\\,055$. Należy sprzedać $115$ wiatraków, zysk to $13\\,055$ zł.')

W24 = 'Firma $\\mathcal F$ zatrudnia $160$ osób. Rozkład płac brutto pracowników tej firmy przedstawia poniższy diagram. Na osi poziomej podano – wyrażoną w złotych – miesięczną płacę brutto, a na osi pionowej podano liczbę pracowników firmy $\\mathcal F$, którzy otrzymują płacę miesięczną w danej wysokości.'
t('24.1', 'wybor', 1, 'II', 'XII.2', WYB + '\n\nŚrednia miesięczna płaca brutto w firmie $\\mathcal F$ jest równa', wstep=W24, rysunek=fig24(),
  opcje={'A': '$4\\,593{,}75$ zł', 'B': '$4\\,800{,}00$ zł', 'C': '$5\\,360{,}00$ zł', 'D': '$2\\,399{,}33$ zł'}, poprawna='A',
  bledy={'B': 'To mediana płac.', 'C': 'To średnia pięciu różnych kwot; trzeba uwzględnić, ile osób otrzymuje każdą z nich.', 'D': 'Średnia nie może być mniejsza od najniższej płacy, czyli od $4000$ zł.'},
  hint=['Pomnóż każdą płacę przez liczbę osób, które ją otrzymują.', 'Suma wszystkich płac to $735\\,000$ zł; podziel ją przez liczbę pracowników.'],
  rozwiazanie='Suma płac: $75\\cdot4000+50\\cdot4800+20\\cdot5000+10\\cdot6000+5\\cdot7000=735\\,000$. Średnia: $735\\,000:160=4593{,}75$ (zł).')

t('24.2', 'wybor', 1, 'II', 'XII.2', WYB + '\n\nMediana miesięcznej płacy pracowników firmy $\\mathcal F$ jest równa', wstep=W24, rysunek=fig24(),
  opcje={'A': '$4\\,000$ zł', 'B': '$4\\,800$ zł', 'C': '$5\\,000$ zł', 'D': '$5\\,500$ zł'}, poprawna='B',
  bledy={'A': 'To płaca najczęstsza, czyli dominanta. Otrzymuje ją $75$ osób, a środkowe miejsca to $80$. i $81$.', 'C': 'To środkowa z pięciu różnych kwot; medianę wyznaczamy dla wszystkich $160$ pracowników.', 'D': 'Medianę wyznaczają płace osób na $80$. i $81$. miejscu po uporządkowaniu.'},
  hint=['Pracowników jest $160$, więc mediana to średnia płac na miejscach $80$. i $81$.', 'Pierwsze $75$ osób otrzymuje $4000$ zł, a następne $50$ osób $4800$ zł.'],
  rozwiazanie='Po uporządkowaniu płac miejsca od $76$. do $125$. zajmują osoby z płacą $4800$ zł. Są wśród nich miejsca $80$. i $81$., więc mediana jest równa $4800$ zł.')

t('24.3', 'wybor', 1, 'II', 'I.1', WYB + '\n\nLiczba pracowników firmy $\\mathcal F$, których miesięczna płaca brutto nie przewyższa $5\\,000$ zł, stanowi (w zaokrągleniu do $1\\%)$', wstep=W24, rysunek=fig24(), szerokie=1,
  opcje={'A': '$91\\%$ liczby wszystkich pracowników tej firmy.', 'B': '$78\\%$ liczby wszystkich pracowników tej firmy.', 'C': '$53\\%$ liczby wszystkich pracowników tej firmy.', 'D': '$22\\%$ liczby wszystkich pracowników tej firmy.'}, poprawna='A',
  bledy={'B': 'Pominięte osoby z płacą równą $5000$ zł; „nie przewyższa” oznacza „jest mniejsza lub równa”.', 'C': 'Osób spełniających warunek jest $75+50+20=145$, a to znacznie więcej niż połowa ze $160$.', 'D': 'To odsetek osób, które zarabiają co najmniej $5000$ zł.'},
  hint=['„Nie przewyższa $5000$ zł” obejmuje także płacę równą $5000$ zł.', '$75+50+20=145$ osób ze $160$.'],
  rozwiazanie='$75+50+20=145$, $\\tfrac{145}{160}\\cdot100\\%=90{,}625\\%\\approx91\\%$.')

t('25', 'otwarte', 3, 'IV', 'X.5 VIII.10', 'Każda z krawędzi podstawy trójkątnej ostrosłupa ma długość $10\\sqrt3$, a każda jego krawędź boczna ma długość $15$.\n\n**Oblicz wysokość tego ostrosłupa. Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $H=5\\sqrt5$.'}, {'pkt': 2, 'kryterium': 'Obliczenie promienia i poprawne zastosowanie twierdzenia Pitagorasa: $10^2+H^2=15^2$.'}, {'pkt': 1, 'kryterium': 'Obliczenie promienia okręgu opisanego na podstawie: $R=10$.'}],
  hint=['Spodek wysokości jest środkiem okręgu opisanego na podstawie.', 'W trójkącie równobocznym o boku $a$ promień tego okręgu to $\\tfrac{a\\sqrt3}3$. Zastosuj twierdzenie Pitagorasa.'],
  rozwiazanie='Krawędzie boczne są równe, więc spodek wysokości jest środkiem okręgu opisanego na podstawie: $R=\\tfrac{10\\sqrt3\\cdot\\sqrt3}3=10$. Z twierdzenia Pitagorasa $10^2+H^2=15^2$, $H^2=125$, $H=5\\sqrt5$.')

t('26', 'otwarte', 2, 'IV', 'I.2', '**Wykaż, że dla każdej liczby naturalnej $n$ liczba $10n^2+30n+8$ przy dzieleniu przez $5$ daje resztę $3$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Postać $5(2n^2+6n+1)+3$ i stwierdzenie, że $2n^2+6n+1$ jest liczbą całkowitą.'}, {'pkt': 1, 'kryterium': 'Przekształcenie wyrażenia do postaci $5(2n^2+6n+1)+3$.'}],
  uwagi=['Sprawdzenie tezy tylko dla wybranych $n$ daje $0$ pkt.'],
  hint=['Liczba, która przy dzieleniu przez $5$ daje resztę $3$, ma postać $5k+3$.', 'Zapisz $8$ jako $5+3$.'],
  rozwiazanie='$10n^2+30n+8=10n^2+30n+5+3=5(2n^2+6n+1)+3$. Liczba $2n^2+6n+1$ jest całkowita, więc $5(2n^2+6n+1)$ dzieli się przez $5$, a reszta z dzielenia całej liczby jest równa $3$.')


# ---------- sprawdzenie wyników (klucz CKE) ----------
K = {z['nr']: z for z in A.T}
KLUCZ = dict(zip('1 2 3 4 7 8 9 10.2 10.3 11 12.1 13.1 13.2 14.1 14.2 15 16.2 16.3 17 18 19 20 22 24.1 24.2 24.3'.split(), 'B A B B B C A FP C B B A A A PF B B A C B A B D A B A'.split()))
for nr, p in KLUCZ.items(): assert K[nr]['poprawna'] == p, nr
assert sum(z['pkt'] for z in A.T) == 46 and len(A.T) == 35, (sum(z['pkt'] for z in A.T), len(A.T))
R = [Fr(i, 6) for i in range(-60, 61)]
assert (1 + 3 * Fr(1, 2)) ** -2 == Fr(4, 25) and (1 + Fr(1, 6)) ** -2 == Fr(36, 49) and 5 ** 4 == 625 and 2 + 1 - Fr(4, 2) == 1
assert sum(n % 25 == 0 and n % 2 == 1 for n in range(1000, 10000)) == 9 * 10 * 2 == 180
assert all(2 / (x - 1) - 5 == (-5 * x + 7) / (x - 1) for x in R if x != 1)
W5 = dict(A=lambda x, y: (3 - (x - 2 * y)) ** 2, B=lambda x, y: (3 + x - 2 * y) ** 2, C=lambda x, y: (3 - (x + 2 * y)) ** 2, D=lambda x, y: (3 - (x - y)) * (3 + x - y), E=lambda x, y: (3 - (x + 2 * y)) * (3 + x + 2 * y), F=lambda x, y: -((x - y) - 3) * (x - y + 3))
assert [k for k, h in W5.items() if all(h(x, y) == 9 - (x * x - 2 * x * y + y * y) for x in range(-5, 6) for y in range(-5, 6))] == ['D', 'F'] and 9 - 16 < 0
assert all(3 * x ** 3 - 6 * x * x - 27 * x + 54 == 3 * (x - 2) * (x - 3) * (x + 3) for x in R)
assert [x for x in range(-9, 10) if x * x != 1 and (x * x + x) * (x + 3) * (x - 1) == 0] == [-3, 0]
assert all((abs(x + 2) >= 2) == (x <= -4 or x >= 0) for x in R)
assert 20 * 2 + 50 * 4 + 100 * 8 == 1040 and 2 == 4 - 2
X10 = [Fr(i, 12) for i in range(-60, 48)]
assert min(map(f10, X10)) == -4 and max(map(f10, X10)) == 4 and f10(-4) == f10(0) == 0 and f10(-2) == 1 and f10(4) is None
assert sum(f10(a) * f10(b) < 0 or f10(a) == 0 for a, b in zip(X10, X10[1:])) == 3 and f10(Fr(-7, 3)) == 0 and f10(Fr(-13, 6)) == Fr(1, 2) and min(f10(x) for x in X10 if -4 <= x <= 0) == -2
assert math.dist((8, 11), (3, -1)) == 13 and (8 - 3) ** 2 + (11 - 1) ** 2 == 125 and (8 + 3) ** 2 + (11 + 1) ** 2 == 265
g12 = lambda x: Fr('0.18') * x - Fr('0.9'); assert g12(25) == Fr('3.6') and g12(15) == Fr('1.8') == Fr('0.04') * 15 + Fr('1.2')
assert all(-(x - 1) ** 2 + 2 <= 2 for x in R) and Fr(7 ** 50, 21) == Fr(7 ** 49, 3) and sum(Fr(7 ** n, 21) for n in (1, 2, 3)) == 19
assert 3 * -1 + 6 == 3
a16 = lambda n: 3 * n - 1; assert a16(8) == 23 and a16(9) == 26 and a16(26) == 77 and sum(map(a16, range(1, 7))) == 57 and sum(map(a16, range(1, 6))) == 40 and sum(map(a16, range(1, 12))) == 187
assert Fr(1, 2) * -2 == -1 and Fr(4, 4 + 5) == Fr(4, 9) and (180 - 2 * 50) / 2 == 40 and Fr(36 + 49 - 64, 84) == Fr(1, 4)
assert Fr('3.2') * Fr('4.6') / 4 == Fr(92, 25) and Fr('3.2') * 4 / Fr('4.6') == Fr(64, 23) and 4 * Fr('4.6') / Fr('3.2') == Fr(23, 4)
Z = lambda x: 251 * x - (x * x + 21 * x + 170); assert max(range(151), key=Z) == 115 and Z(115) == 13055 and all(Z(x) == -x * x + 230 * x - 170 for x in range(151))
L = [p for p, n in PL.items() for _ in range(n)]; assert len(L) == 160 and sum(L) == 735000 and mean(L) == 4593.75 and median(L) == 4800 and mean(PL) == 5360
assert round(100 * sum(x <= 5000 for x in L) / 160, 3) == 90.625 and round(100 * 125 / 160) == 78 and round(100 * 35 / 160) == 22
assert abs(10 * math.sqrt(3) * math.sqrt(3) / 3 - 10) < 1e-9 and 15 ** 2 - 10 ** 2 == 125 == 25 * 5
assert all((10 * n * n + 30 * n + 8) % 5 == 3 for n in range(300))

A.zapisz()
