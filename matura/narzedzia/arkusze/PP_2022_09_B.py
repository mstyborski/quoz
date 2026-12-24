#!/usr/bin/env python3
"""Bliźniaki do arkusza PP-2022-09. Treść autorska Q Matury; dopisuje zadania do matura/data/arkusze/PP-2022-09.json.
Zadanie 22 (twierdzenie o dwusiecznej kąta, sekcja „Powrót do przeszłości”) celowo nie ma bliźniaka."""
import math
from fractions import Fraction as Fr
from statistics import mean, median
from wspolne import Blizniaki, luka, WYB, PF
from rysunki import Svg, Graph, GRID, SHADE, INK

A = Blizniaki('PP-2022-09', 'matura PP, wrzesień 2022', dop='matury PP, wrzesień 2022')
tw = A.tw


# ---------- rysunki ----------
def fig8():
    s = Svg(330, 74, 13); X = lambda x: 24 + (x + 4) * 27; y = 34
    s.add(f'<rect x="8" y="{y - 13}" width="{X(-1) - 8}" height="13" fill="{SHADE}" stroke="none"/><rect x="{X(5)}" y="{y - 13}" width="{312 - X(5)}" height="13" fill="{SHADE}" stroke="none"/>')
    s.line((8, y), (320, y), w=1.2); s.poly([(312, y - 4), (320, y), (312, y + 4)], fill=INK, w=1)
    for x, k in ((-1, -1), (5, 1)):
        s.line((X(x), y), (X(x), y - 13), w=1.4); s.line((X(x), y - 13), (8 if k < 0 else 312, y - 13), w=1.4); s.dot((X(x), y), r=3.6)
    for x in range(-4, 7): s.line((X(x), y - 3), (X(x), y + 3), w=1); s.text((X(x), y + 19), ('−' if x < 0 else '') + str(abs(x)), italic=False)
    s.text((318, y + 19), 'x')
    return s.svg()


P10 = [(-3, -2), (-1, 2), (1, -4), (4, 5), (6, 1)]


def f10(x):
    for (a, b), (c, d) in zip(P10, P10[1:]):
        if a <= x <= c and x > -3: return b + Fr(d - b, c - a) * (Fr(x) - a)


def fig10():
    g = Graph(-4, 7, -5, 6, u=25, size=12, labels=False)
    for p, q in zip(P10, P10[1:]): g.seg(p, q, w=2)
    for p in ((-2, 0), (-1, 2), (0, -1), (1, -4), (2, -1), (3, 2), (4, 5), (5, 3), (6, 1)): g.pt(p)
    g.pt((-3, -2), open_=True)
    for i, dx in ((-3, 0), (-2, 7), (-1, 0), (1, 0), (2, -5), (3, 0), (4, 0), (5, 0), (6, 0)): g.text((g.P(i, 0)[0] + dx, g.P(0, 0)[1] + 15), ('−' if i < 0 else '') + str(abs(i)), italic=False)
    for j in (-4, -3, -2, -1, 1, 2, 3, 4, 5): g.text((g.P(0, 0)[0] + (-5 if j < 0 else 6), g.P(0, j)[1] + 4), ('−' if j < 0 else '') + str(abs(j)), italic=False, anchor='end' if j < 0 else 'start')
    g.text((g.P(0, 0)[0] - 5, g.P(0, 0)[1] + 15), '0', italic=False, anchor='end'); g.text(g.P(6, 3.7), 'y = f(x)', size=14)
    return g.svg()


def fig12():
    s = Svg(320, 170); u = 4.8; v = 24; X = lambda x, y: (62 + x * u, 34 + y * v)
    s.poly([X(0, 0), X(50, 0), X(50, 3.6), X(20, 1.8), X(0, 1.4)], fill=SHADE)

    def strz(p, q):
        s.line(p, q, w=1); L = math.dist(p, q); d = ((q[0] - p[0]) / L, (q[1] - p[1]) / L)
        for (a, b), k in ((p, 1), (q, -1)): s.poly([(a + k * 7 * d[0] - 3.4 * d[1], b + k * 7 * d[1] + 3.4 * d[0]), (a, b), (a + k * 7 * d[0] + 3.4 * d[1], b + k * 7 * d[1] - 3.4 * d[0])], fill=INK, w=.8)
    x0, y0 = X(0, 0); strz((x0 - 9, y0), (x0 - 9, y0 + 1.4 * v)); s.text((x0 - 36, y0 + .7 * v + 5), '1,4 m', italic=False, size=13)
    strz((x0, y0 - 10), (X(18, 0)[0], y0 - 10)); s.text((X(9, 0)[0], y0 - 16), 'x'); strz(X(18, 0), X(18, 1.76)); s.text((X(18, 0)[0] + 11, y0 + 22), 'y')
    b = X(0, 3.6)[1] + 20; strz((x0, b), (X(50, 0)[0], b)); s.text((X(25, 0)[0], b - 7), '50 m', italic=False, size=13)
    s.line(X(0, 1.4), (x0, b + 6), dash=True, w=.9); s.line(X(50, 3.6), (X(50, 0)[0], b + 6), dash=True, w=.9)
    return s.svg()


def fig20():
    s = Svg(260, 250); c, r = (130, 126), 98; P = lambda d, q=r: (c[0] + q * math.cos(math.radians(d)), c[1] - q * math.sin(math.radians(d)))
    A_, B, C = P(216), P(320), P(106); s.circle(c, r); s.poly([A_, B, C])
    for q in (A_, B, C): s.line(c, q)
    s.dot(c, r=2.4); s.text((c[0], c[1] + 18), 'O'); s.text((B[0] - 40, B[1] - 9), '38°', italic=False, size=12); w = (B[0] - 38 * math.cos(math.radians(48.5)), B[1] - 38 * math.sin(math.radians(48.5))); s.line(w, (w[0] + 20, w[1] - 26), w=.8); s.text((w[0] + 23, w[1] - 30), '17°', italic=False, size=12)
    s.text((A_[0] - 9, A_[1] + 12), 'A'); s.text((B[0] + 9, B[1] + 12), 'B'); s.text((C[0] - 6, C[1] - 6), 'C')
    return s.svg()


PL = {4800: 45, 5200: 25, 5600: 15, 6400: 10, 8000: 5}


def fig24():
    s = Svg(330, 260, 13); left, bottom, top, right = 34, 200, 38, 322; ux = (right - left) / 5; uy = (bottom - top) / 50
    s.text((left - 26, 16), 'liczba pracowników', italic=False, anchor='start')
    for j in range(0, 51, 10): s.line((left, bottom - j * uy), (right, bottom - j * uy), w=.6, color=GRID); s.text((left - 6, bottom - j * uy + 4), str(j), italic=False, anchor='end')
    for i, (p, n) in enumerate(PL.items()):
        x = left + i * ux + ux * .25; s.add(f'<rect x="{x:.1f}" y="{bottom - n * uy:.1f}" width="{ux * .5:.1f}" height="{n * uy:.1f}" fill="{SHADE}" stroke="{INK}" stroke-width="1.1"/>')
        s.text((x + ux * .25, bottom - n * uy - 5), str(n), italic=False); s.text((x + ux * .25, bottom + 17), str(p), italic=False)
    s.line((left, top), (left, bottom), w=1.2); s.line((left, bottom), (right, bottom), w=1.2); s.text(((left + right) / 2, 242), 'płaca miesięczna brutto (w złotych)', italic=False)
    return s.svg()


# ---------- zadania ----------
tw('1', 1, WYB + '\n\nWartość wyrażenia $\\left(1+2\\cdot3^{-1}\\right)^{-2}$ jest równa',
   opcje={'A': '$\\tfrac9{25}$', 'B': '$\\tfrac{25}9$', 'C': '$\\tfrac{36}{49}$', 'D': '$\\tfrac{13}4$'}, poprawna='A',
   bledy={'B': 'To kwadrat liczby $\\tfrac53$; ujemny wykładnik oznacza jeszcze odwrotność.', 'C': 'To $\\left(\\tfrac76\\right)^{-2}$: potraktowano $2\\cdot3^{-1}$ jak $\\tfrac16$, a jest to $\\tfrac23$.', 'D': 'To $1+\\left(\\tfrac23\\right)^{-2}$; do potęgi trzeba podnieść cały nawias.'},
   hint=['Zacznij od potęgi w nawiasie: $3^{-1}$ to odwrotność trójki.', 'W nawiasie jest $\\tfrac53$. Potęga o wykładniku $-2$ to kwadrat odwrotności.'],
   rozwiazanie='$\\left(1+2\\cdot\\tfrac13\\right)^{-2}=\\left(\\tfrac53\\right)^{-2}=\\left(\\tfrac35\\right)^2=\\tfrac9{25}$.')

tw('2', 1, WYB + '\n\nWartość wyrażenia $3\\log_22+2-\\frac12\\log_264$ jest równa',
   opcje={'A': '$(-1)$', 'B': '$2$', 'C': '$5$', 'D': '$8$'}, poprawna='B',
   bledy={'A': 'Pominięty czynnik $\\tfrac12$ przed ostatnim logarytmem.', 'C': 'Błędna wartość pierwszego logarytmu: $\\log_22=1$, bo $2^1=2$.', 'D': 'Ostatni składnik odejmujemy: $3+2-3$, a nie dodajemy.'},
   hint=['Oblicz osobno każdy z dwóch logarytmów.', '$\\log_22=1$, a $64=2^6$.'],
   rozwiazanie='$3\\cdot1+2-\\tfrac12\\cdot6=3+2-3=2$.')

tw('3', 1, WYB + '\n\nWszystkich różnych liczb naturalnych pięciocyfrowych, które są nieparzyste i podzielne przez $25$, jest',
   opcje={'A': '$9\\cdot9\\cdot8\\cdot2$', 'B': '$9\\cdot10\\cdot10\\cdot4$', 'C': '$9\\cdot10\\cdot10\\cdot2$', 'D': '$10\\cdot10\\cdot10\\cdot2$'}, poprawna='C',
   bledy={'A': 'Cyfry mogą się powtarzać, więc na drugim i trzecim miejscu jest po $10$ możliwości.', 'B': 'Końcówki $00$ i $50$ dają liczby parzyste; zostają $25$ i $75$.', 'D': 'Pierwszą cyfrą nie może być $0$, więc jest dla niej $9$ możliwości.'},
   hint=['O podzielności przez $25$ decydują dwie ostatnie cyfry. Które końcówki są nieparzyste?', 'Dwie ostatnie cyfry tworzą jeden wybór. Zostają trzy pierwsze miejsca.'],
   rozwiazanie='Końcówka to $25$ lub $75$ ($2$ możliwości), pierwsza cyfra: $9$ możliwości, druga i trzecia: po $10$. Razem $9\\cdot10\\cdot10\\cdot2=1800$.')

tw('4', 1, WYB + '\n\nDla każdej liczby rzeczywistej $x\\ne2$ wyrażenie $\\dfrac3{x-2}-4$ jest równe',
   opcje={'A': '$\\dfrac{-4x-5}{x-2}$', 'B': '$\\dfrac{-4x+8}{x-2}$', 'C': '$\\dfrac{-4x+5}{x-2}$', 'D': '$\\dfrac{-4x+11}{x-2}$'}, poprawna='D',
   bledy={'A': 'Minus przed nawiasem zmienia oba znaki: $-4(x-2)=-4x+8$.', 'B': 'Pominięta liczba $3$ z licznika pierwszego ułamka.', 'C': 'Przez $-4$ mnożymy cały nawias, więc wyraz wolny to $3+8=11$.'},
   hint=['Sprowadź obie części do mianownika $x-2$.', 'W liczniku otrzymasz $3-4(x-2)$. Opuść nawias i zredukuj wyrazy.'],
   rozwiazanie='$\\dfrac3{x-2}-\\dfrac{4(x-2)}{x-2}=\\dfrac{3-4x+8}{x-2}=\\dfrac{-4x+11}{x-2}$.')

tw('5', 2, '**Dokończ zdanie. Wybierz dwie właściwe odpowiedzi spośród podanych.**\n\nDla każdej liczby rzeczywistej $x$ i dla każdej liczby rzeczywistej $y$ wyrażenie $16-(x^2+2xy+y^2)$ jest równe\n\nA. $[4-(x+2y)]^2$\n\nB. $-[(x+y)-4]\\cdot[(x+y)+4]$\n\nC. $[4+(x+2y)]^2$\n\nD. $[4-(x+2y)]\\cdot[4+(x+2y)]$\n\nE. $[4-(x+y)]\\cdot[4+(x+y)]$\n\nF. $[4-(x-2y)]^2$',
   luki=[luka('Pierwsza litera:', 'B', 'B', 'b', 'E', 'e'), luka('Druga litera:', 'E', 'E', 'e', 'B', 'b')],
   schemat=[{'pkt': 2, 'kryterium': 'Dwie odpowiedzi, obie poprawne: B i E.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
   uwagi=['Kolejność liter nie ma znaczenia; wpisz dwie różne litery.'],
   bledy_luk={str(i): {**{k: 'To kwadrat, czyli liczba nieujemna, a dane wyrażenie bywa ujemne, na przykład dla $x=5$, $y=0$.' for k in 'ACF'}, 'D': 'Po wymnożeniu otrzymujemy $16-(x+2y)^2$, a nie $16-(x+y)^2$.'} for i in (1, 2)},
   hint=['Trzy składniki w nawiasie tworzą kwadrat pewnej sumy. Jakiej?', 'Masz różnicę kwadratów: $4^2-(x+y)^2$. Drugą postać otrzymasz, zmieniając znak w jednym z czynników.'],
   rozwiazanie='$16-(x^2+2xy+y^2)=4^2-(x+y)^2=[4-(x+y)]\\cdot[4+(x+y)]$ (E). Ponieważ $4-(x+y)=-[(x+y)-4]$, jest to także $-[(x+y)-4]\\cdot[(x+y)+4]$ (B).')

tw('6', 3, '**Rozwiąż równanie** $$2x^3-10x^2-8x+40=0$$\n\n**Zapisz obliczenia.**',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-2$, $2$, $5$.'},
            {'pkt': 2, 'kryterium': 'Postać iloczynowa i rozwiązanie jednego z równań: $x^2-4=0$ albo $x-5=0$.'},
            {'pkt': 1, 'kryterium': 'Zapis lewej strony jako iloczynu wielomianów stopnia co najwyżej drugiego, np. $(x-5)(2x^2-8)$.'}],
   hint=['Wszystkie współczynniki są parzyste, więc zacznij od prostszego równania.', '$x^3-5x^2-4x+20=0$. Z pierwszych dwóch wyrazów wyłącz $x^2$, a z następnych $-4$.'],
   rozwiazanie='$x^3-5x^2-4x+20=0$, $x^2(x-5)-4(x-5)=0$, $(x-5)(x^2-4)=0$, $(x-5)(x-2)(x+2)=0$. Rozwiązania: $x=-2$, $x=2$, $x=5$.')

tw('7', 1, WYB + '\n\nRównanie $$\\frac{(x^2-2x)(x+4)(x+2)}{x^2-4}=0$$ ma w zbiorze liczb rzeczywistych dokładnie', szerokie=1,
   opcje={'A': 'cztery rozwiązania: $x=-4$, $x=-2$, $x=0$, $x=2$.', 'B': 'trzy rozwiązania: $x=-4$, $x=0$, $x=2$.', 'C': 'dwa rozwiązania: $x=-4$, $x=0$.', 'D': 'jedno rozwiązanie: $x=-4$.'}, poprawna='C',
   bledy={'A': 'Liczby $-2$ i $2$ zerują mianownik, więc nie należą do dziedziny.', 'B': 'Liczba $2$ zeruje mianownik, więc nie należy do dziedziny.', 'D': 'Pominięte rozwiązanie $x=0$: $x^2-2x=x(x-2)$ zeruje się także dla $0$.'},
   hint=['Dla jakich $x$ to wyrażenie nie ma sensu?', 'Rozłóż $x^2-2x$ na czynniki i wypisz wszystkie miejsca zerowe licznika. Potem usuń te spoza dziedziny.'],
   rozwiazanie='Dziedzina: $x\\ne-2$ i $x\\ne2$. Licznik $x(x-2)(x+4)(x+2)$ zeruje się dla $x\\in\\{-4,-2,0,2\\}$. Do dziedziny należą $-4$ i $0$.')

tw('8', 1, 'Spośród nierówności A–D wybierz tę, której zbiór wszystkich rozwiązań zaznaczono na osi liczbowej.', rysunek=fig8(),
   opcje={'A': '$|x+2|\\ge3$', 'B': '$|x-2|\\le3$', 'C': '$|x+2|\\le3$', 'D': '$|x-2|\\ge3$'}, poprawna='D',
   bledy={'A': 'Tu środkiem byłaby liczba $-2$, a końcami $-5$ i $1$.', 'B': 'To przedział $[-1,5]$, czyli część osi, której nie zaznaczono (poza końcami).', 'C': 'To przedział $[-5,1]$.'},
   hint=['Znajdź liczbę równo odległą od $-1$ i $5$.', 'Liczba $2$ leży w odległości $3$ od obu końców. Zaznaczono liczby bliższe czy dalsze?'],
   rozwiazanie='Końce przedziałów, $-1$ i $5$, leżą w odległości $3$ od liczby $2$. Zaznaczono liczby odległe od $2$ o co najmniej $3$, a więc $|x-2|\\ge3$.')

UK = lambda a, b: '$\\begin{cases}' + a + '\\\\ ' + b + '\\end{cases}$'
tw('9', 1, 'Zosia wyjęła ze skarbonki $105$ zł. Były to monety o nominałach $1$ zł, $2$ zł oraz $5$ zł. Monet pięciozłotowych było trzy razy więcej niż dwuzłotowych, a monet jednozłotowych było o $3$ mniej niż dwuzłotowych.\n\nNiech $x$ oznacza liczbę monet dwuzłotowych, a $y$ – liczbę monet jednozłotowych, które wyjęła Zosia.\n\n' + WYB + '\n\nPoprawny układ równań prowadzący do obliczenia liczb $x$ i $y$ to', szerokie=1,
   opcje={'A': UK('y+2x+2x\\cdot3=105', 'y=x-3'), 'B': UK('y+2x+5\\cdot3x=105', 'y=x-3'), 'C': UK('y+2x+5\\cdot3x=105', 'x=y-3'), 'D': UK('y+2x+2x\\cdot3=105', 'x=y-3')}, poprawna='B',
   bledy={'A': 'Monet pięciozłotowych jest $3x$, więc ich wartość to $5\\cdot3x$.', 'C': 'Monet jednozłotowych jest o $3$ mniej niż dwuzłotowych: $y=x-3$.', 'D': 'Wartość monet pięciozłotowych to $5\\cdot3x$, a drugie równanie powinno mieć postać $y=x-3$.'},
   hint=['Odróżnij liczbę monet od ich wartości. Wartość to liczba monet razy nominał.', 'Monet pięciozłotowych jest $3x$. Ile są warte?'],
   rozwiazanie='Monet pięciozłotowych jest $3x$. Wartość: $y+2x+5\\cdot3x=105$. Liczba monet jednozłotowych: $y=x-3$. To układ B; jego rozwiązanie to $x=6$, $y=3$.')

W10 = 'Na rysunku, w kartezjańskim układzie współrzędnych $(x,y)$, przedstawiono wykres funkcji $f$ określonej dla każdego $x\\in(-3,6]$. Na tym wykresie zaznaczono punkty o współrzędnych całkowitych.'
tw('10.1', 1, '**Zapisz zbiór wartości funkcji $f$.**', wstep=W10, rysunek=fig10(),
   luki=[luka('Zbiorem wartości funkcji $f$ jest', '[-4,5]', '[-4,5]', '<-4,5>')],
   bledy_luk={'1': {'(-4,5]': 'Wartość $-4$ jest przyjmowana: $f(1)=-4$.', '(-3,6]': 'To dziedzina funkcji. Zbiór wartości odczytujemy z osi $Oy$.', '[-4,1]': 'Najwyższym punktem wykresu jest $(4,5)$, a nie jego prawy koniec.'}},
   hint=['Zobacz, jak nisko i jak wysoko sięga wykres.', 'Najniżej leży punkt $(1,-4)$. Który punkt leży najwyżej?'],
   rozwiazanie='Najniższy punkt wykresu to $(1,-4)$, a najwyższy $(4,5)$. Funkcja przyjmuje wszystkie wartości pomiędzy, więc zbiorem wartości jest $[-4,5]$.')

tw('10.2', 1, PF, wstep=W10, rysunek=fig10(),
   stwierdzenia=['Dla każdego argumentu z przedziału $(0,2)$ funkcja $f$ przyjmuje wartości ujemne.', 'Funkcja $f$ ma cztery miejsca zerowe.'], poprawna='PF',
   bledy_pf={'1': 'Między argumentami $0$ i $2$ wykres leży w całości pod osią $Ox$; na obu końcach wartość jest równa $-1$.', '2': 'Wykres ma z osią $Ox$ trzy punkty wspólne: dla $x=-2$, jeden między $-1$ a $0$ i jeden między $2$ a $3$.'},
   hint=['Przesuń palcem po osi $Ox$ od $0$ do $2$. Po której stronie osi leży wtedy wykres?', 'Miejsca zerowe to punkty wspólne wykresu i osi $Ox$. Policz je od lewej strony.'],
   rozwiazanie='Między argumentami $0$ i $2$ wartości funkcji leżą od $-4$ do $-1$, więc są ujemne (P). Miejsca zerowe: $-2$, jedno między $-1$ a $0$ oraz jedno między $2$ a $3$, razem trzy (F).')

tw('10.3', 1, WYB + '\n\nNajwiększa wartość funkcji $f$ w przedziale $[-2,2]$ jest równa', wstep=W10, rysunek=fig10(),
   opcje={'A': '$(-4)$', 'B': '$(-1)$', 'C': '$2$', 'D': '$5$'}, poprawna='C',
   bledy={'A': 'To najmniejsza wartość funkcji w tym przedziale.', 'B': 'To argument, dla którego funkcja ma tu wartość największą. Pytanie dotyczy wartości.', 'D': 'Tę wartość funkcja przyjmuje dla $x=4$, a ta liczba nie należy do $[-2,2]$.'},
   hint=['Zakryj część wykresu na lewo od $-2$ i na prawo od $2$.', 'W pozostałej części najwyżej leży punkt o pierwszej współrzędnej $-1$. Jaka jest jego druga współrzędna?'],
   rozwiazanie='W przedziale $[-2,2]$ najwyższym punktem wykresu jest $(-1,2)$, więc największą wartością jest $2$.')

tw('11', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ dane są: punkt $A=(6,9)$ oraz okrąg o równaniu $(x+2)^2+(y-3)^2=49$.\n\n' + WYB + '\n\nOdległość punktu $A$ od środka tego okręgu jest równa',
   opcje={'A': '$49$', 'B': '$\\sqrt{52}$', 'C': '$10$', 'D': '$\\sqrt{208}$'}, poprawna='C',
   bledy={'A': 'To kwadrat promienia okręgu.', 'B': 'Błędna pierwsza współrzędna środka: $x+2=x-(-2)$, więc jest to $-2$. Dla środka $(2,3)$ wyszłoby $\\sqrt{52}$.', 'D': 'Błędna druga współrzędna środka: z $y-3$ odczytujemy $3$. Dla środka $(-2,-3)$ wyszłoby $\\sqrt{208}$.'},
   hint=['Porównaj równanie z postacią $(x-a)^2+(y-b)^2=r^2$. Ile są równe $a$ i $b$?', 'Środek to $S=(-2,3)$. Oblicz różnice współrzędnych punktów $A$ i $S$.'],
   rozwiazanie='$S=(-2,3)$. $|AS|=\\sqrt{(6+2)^2+(9-3)^2}=\\sqrt{64+36}=\\sqrt{100}=10$.')

W12 = 'Basen olimpijski ma długość $50$ m. W najpłytszym miejscu jego głębokość jest równa $1{,}4$ m. Przekrój podłużny tego basenu przedstawiono poglądowo na rysunku. Głębokość $y$ basenu zmienia się wraz z odległością $x$ od brzegu w sposób opisany funkcją:\n\n- $y=ax+b$ dla $0\\le x\\le20$ m\n- $y=0{,}06x+0{,}6$ dla $20\\text{ m}\\le x\\le50$ m.\n\nOdległość $x$ jest mierzona od płytszego brzegu w poziomie na powierzchni wody (zobacz rysunek). Wielkości $x$ i $y$ są wyrażone w metrach.'
tw('12.1', 1, WYB + '\n\nNajwiększa głębokość basenu jest równa', wstep=W12, rysunek=fig12(),
   opcje={'A': '$1{,}8$ m', 'B': '$2{,}4$ m', 'C': '$3{,}0$ m', 'D': '$3{,}6$ m'}, poprawna='D',
   bledy={'A': 'To głębokość w odległości $20$ m od brzegu, gdzie łączą się dwie części dna.', 'B': 'Wyraz wolny $0{,}6$ dodajemy: $3{,}0+0{,}6$.', 'C': 'To sam iloczyn $0{,}06\\cdot50$; trzeba jeszcze dodać $0{,}6$.'},
   hint=['Dla jakiego $x$ głębokość jest największa? Który wzór tam obowiązuje?', 'Oblicz wartość wyrażenia $0{,}06x+0{,}6$ dla $x=50$.'],
   rozwiazanie='Basen jest najgłębszy przy drugim brzegu, dla $x=50$: $y=0{,}06\\cdot50+0{,}6=3+0{,}6=3{,}6$ (m).')

tw('12.2', 2, '**Oblicz wartość współczynnika $a$ oraz wartość współczynnika $b$. Zapisz obliczenia.**', wstep=W12, rysunek=fig12(),
   schemat=[{'pkt': 2, 'kryterium': 'Oba współczynniki: $b=1{,}4$ i $a=0{,}02$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $b=1{,}4$.'}],
   hint=['Podstaw $x=0$ do wzoru $y=ax+b$ i porównaj wynik z głębokością przy brzegu.', 'Dno nie ma uskoku, więc dla $x=20$ oba wzory dają tę samą liczbę.'],
   rozwiazanie='Dla $x=0$ głębokość jest równa $1{,}4$, więc $b=1{,}4$. Dla $x=20$: $y=0{,}06\\cdot20+0{,}6=1{,}8$. Zatem $20a+1{,}4=1{,}8$, $20a=0{,}4$, $a=0{,}02$.')

W13 = 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=2(x+3)^2-5$.'
tw('13.1', 1, WYB + '\n\nWykresem funkcji $f$ jest parabola, której wierzchołek ma współrzędne', wstep=W13,
   opcje={'A': '$(3,-5)$', 'B': '$(-3,-5)$', 'C': '$(-3,5)$', 'D': '$(3,5)$'}, poprawna='B',
   bledy={'A': 'We wzorze $a(x-p)^2+q$ przed $p$ stoi minus, więc $x+3$ oznacza $p=-3$.', 'C': 'Drugą współrzędną odczytujemy bez zmiany znaku: $q=-5$.', 'D': 'Porównaj wzór z $a(x-p)^2+q$: $p=-3$, $q=-5$.'},
   hint=['Dla jakiego $x$ wyrażenie $(x+3)^2$ jest najmniejsze?', 'Zapisz $x+3$ jako $x-(-3)$ i porównaj z postacią kanoniczną.'],
   rozwiazanie='W postaci kanonicznej $f(x)=a(x-p)^2+q$ wierzchołkiem jest $(p,q)$. Tutaj $p=-3$ i $q=-5$, więc wierzchołek to $(-3,-5)$.')

tw('13.2', 1, WYB + '\n\nZbiorem wartości funkcji $f$ jest przedział', wstep=W13,
   opcje={'A': '$(-\\infty,-5]$', 'B': '$(-\\infty,-5)$', 'C': '$(-5,+\\infty)$', 'D': '$[-5,+\\infty)$'}, poprawna='D',
   bledy={'A': 'Współczynnik przy kwadracie jest dodatni, więc $-5$ jest wartością najmniejszą.', 'B': 'Ramiona paraboli są skierowane w górę, więc $-5$ jest wartością najmniejszą.', 'C': 'Wartość $-5$ jest przyjmowana: $f(-3)=-5$, więc przedział jest domknięty.'},
   hint=['Kwadrat liczby jest nieujemny. Jaka jest więc najmniejsza wartość wyrażenia $2(x+3)^2-5$?', 'Dla $x=-3$ funkcja ma wartość $-5$, a dla każdego innego argumentu większą.'],
   rozwiazanie='$a=2>0$, więc ramiona są skierowane w górę, a wierzchołek $(-3,-5)$ jest najniższym punktem. Zbiorem wartości jest $[-5,+\\infty)$.')

W14 = 'Dany jest ciąg $(a_n)$ określony wzorem $a_n=\\dfrac{5^n}{20}$ dla każdej liczby naturalnej $n\\ge1$.'
tw('14.1', 1, WYB + '\n\nTrzydziestym wyrazem ciągu $(a_n)$ jest', wstep=W14,
   opcje={'A': '$\\dfrac{5^{28}}4$', 'B': '$\\dfrac{5^{29}}4$', 'C': '$\\dfrac{5^{30}}4$', 'D': '$\\dfrac{5^{31}}4$'}, poprawna='B',
   bledy={'A': 'W liczniku jest $5^{30}$, a skrócenie przez $5$ daje $5^{29}$.', 'C': 'Mianownik $20$ podzielono przez $5$, a licznik nie; po skróceniu wykładnik maleje o $1$.', 'D': 'Dzielenie przez $5$ zmniejsza wykładnik, a nie zwiększa.'},
   hint=['Zapisz trzydziesty wyraz i rozłóż mianownik na czynniki.', '$20=4\\cdot5$, więc ułamek można skrócić przez $5$. Co się dzieje z wykładnikiem?'],
   rozwiazanie='$a_{30}=\\dfrac{5^{30}}{20}=\\dfrac{5^{30}}{4\\cdot5}=\\dfrac{5^{29}}4$.')

tw('14.2', 1, PF, wstep=W14,
   stwierdzenia=['Ciąg $(a_n)$ jest arytmetyczny.', 'Suma trzech początkowych wyrazów ciągu $(a_n)$ jest równa $\\tfrac{31}4$.'], poprawna='FP',
   bledy_pf={'1': '$a_2-a_1=1$, a $a_3-a_2=5$, więc różnica nie jest stała. Stały jest iloraz, równy $5$.', '2': '$\\tfrac14+\\tfrac54+\\tfrac{25}4=\\tfrac{31}4$.'},
   hint=['Wypisz trzy pierwsze wyrazy i porównaj różnice sąsiednich.', 'Po skróceniu $a_1=\\tfrac14$, $a_2=\\tfrac54$. Oblicz $a_3$ i dodaj te liczby.'],
   rozwiazanie='$a_1=\\tfrac14$, $a_2=\\tfrac54$, $a_3=\\tfrac{25}4$. Różnice sąsiednich wyrazów to $1$ i $5$, więc ciąg nie jest arytmetyczny (F). $\\tfrac14+\\tfrac54+\\tfrac{25}4=\\tfrac{31}4$ (P).')

tw('15', 1, 'Na płaszczyźnie, w kartezjańskim układzie współrzędnych $(x,y)$, dana jest prosta $k$ o równaniu $y=-2x+b$, przechodząca przez punkt $A=(3,-1)$.\n\n' + WYB + '\n\nWspółczynnik $b$ w równaniu tej prostej jest równy',
   opcje={'A': '$5$', 'B': '$1$', 'C': '$(-5)$', 'D': '$(-7)$'}, poprawna='A',
   bledy={'B': 'Zamienione współrzędne: $x=3$, $y=-1$.', 'C': 'Błąd znaku: z $-1=-6+b$ wynika $b=5$.', 'D': 'Po przeniesieniu na drugą stronę $-6$ zmienia znak: $b=-1+6$.'},
   hint=['Punkt leży na prostej, więc po podstawieniu jego współrzędnych równanie musi być prawdziwe.', '$-1=-2\\cdot3+b$.'],
   rozwiazanie='$-1=-2\\cdot3+b$, więc $b=-1+6=5$.')

W16 = 'Dany jest ciąg $(a_n)$ określony wzorem $a_n=-4n+30$ dla każdej liczby naturalnej $n\\ge1$.'
tw('16.1', 1, '**Dokończ zdanie tak, aby było prawdziwe. Wybierz odpowiedź A, B albo C oraz jej uzasadnienie 1., 2. albo 3.**\n\nCiąg $(a_n)$ jest\n\n**A.** rosnący, **B.** malejący, **C.** stały,\n\nponieważ dla każdej liczby naturalnej $n\\ge1$\n\n**1.** $a_{n+1}-a_n=26$\n\n**2.** $a_{n+1}-a_n=-4$\n\n**3.** $a_{n+1}-a_n=0$', wstep=W16,
   luki=[luka('Litera (A, B albo C):', 'B', 'B', 'b'), luka('Numer (1, 2 albo 3):', '2', '2', '2.')],
   schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: B2.'}],
   bledy_luk={'1': {'A': '$a_1=26$, $a_2=22$: wyrazy maleją.', 'C': '$a_1=26$, $a_2=22$: wyrazy nie są równe.'}, '2': {'1': 'Liczba $26$ to pierwszy wyraz ciągu; różnica kolejnych wyrazów jest równa $-4$.', '3': 'Różnica równa $0$ oznaczałaby ciąg stały.'}},
   hint=['Wyraz $a_{n+1}$ otrzymasz, wstawiając do wzoru $n+1$ w miejsce $n$.', 'Znak różnicy $a_{n+1}-a_n$ rozstrzyga, czy ciąg rośnie, czy maleje.'],
   rozwiazanie='$a_{n+1}-a_n=-4(n+1)+30-(-4n+30)=-4<0$, więc ciąg jest malejący. Odpowiedź B2.')

tw('16.2', 1, WYB + '\n\nNajwiększą wartością $n$, dla której wyraz $a_n$ jest większy od $3$, jest', wstep=W16,
   opcje={'A': '$6$', 'B': '$7$', 'C': '$5$', 'D': '$8$'}, poprawna='A',
   bledy={'B': '$a_7=2$, a to mniej niż $3$.', 'C': '$a_5=10$ jest większy od $3$, ale warunek spełnia też następny wyraz: $a_6=6$.', 'D': '$a_8=-2$, a to mniej niż $3$.'},
   hint=['Zapisz warunek z zadania jako nierówność z niewiadomą $n$.', '$-4n>-27$. Pamiętaj o zmianie zwrotu przy dzieleniu przez liczbę ujemną.'],
   rozwiazanie='$-4n+30>3$, $-4n>-27$, $n<\\tfrac{27}4=6\\tfrac34$. Największa liczba naturalna spełniająca ten warunek to $6$; $a_6=6$.')

tw('16.3', 1, WYB + '\n\nSuma $n$ początkowych wyrazów ciągu $(a_n)$ jest równa $98$ dla $n$ równego', wstep=W16,
   opcje={'A': '$4$', 'B': '$5$', 'C': '$7$', 'D': '$10$'}, poprawna='C',
   bledy={'A': 'Suma czterech wyrazów to $26+22+18+14=80$.', 'B': 'Suma pięciu wyrazów to $26+22+18+14+10=90$.', 'D': 'Od ósmego wyrazu ciąg jest ujemny i suma maleje; suma dziesięciu wyrazów to $80$.'},
   hint=['Zapisz kilka pierwszych wyrazów i dodawaj je po kolei.', '$S_n=\\dfrac{26+(-4n+30)}2\\cdot n$. Sprawdź podane liczby.'],
   rozwiazanie='$26+22+18+14+10+6+2=98$, czyli $n=7$. Ze wzoru: $S_7=\\tfrac{26+2}2\\cdot7=98$.')

tw('17', 1, 'Na płaszczyźnie, w kartezjańskim układzie współrzędnych $(x,y)$, dane są:\n\n- prosta $k$ o równaniu $y=\\frac13x+2$\n- prosta $l$ o równaniu $3y-6=x$.\n\n' + WYB + '\n\nProste $k$ i $l$', szerokie=1,
   opcje={'A': 'przecinają się pod kątem $60^\\circ$.', 'B': 'się pokrywają.', 'C': 'są prostopadłe.', 'D': 'nie mają punktów wspólnych.'}, poprawna='B',
   bledy={'A': 'Proste mają równe współczynniki kierunkowe, więc nie mogą się przecinać pod kątem $60^\\circ$.', 'C': 'Iloczyn współczynników kierunkowych prostych prostopadłych jest równy $-1$, a tutaj to $\\tfrac19$.', 'D': 'Proste są równoległe, ale mają też ten sam wyraz wolny, więc wszystkie ich punkty są wspólne.'},
   hint=['Wyznacz $y$ z równania prostej $l$.', '$3y=x+6$. Podziel obie strony przez $3$ i porównaj wynik z równaniem prostej $k$.'],
   rozwiazanie='$l$: $3y=x+6$, czyli $y=\\tfrac13x+2$. To samo równanie opisuje prostą $k$, więc proste się pokrywają.')

tw('18', 1, WYB + '\n\nWartość wyrażenia $(1-\\sin35^\\circ)\\cdot(1+\\sin35^\\circ)+\\sin^235^\\circ$ jest równa',
   opcje={'A': '$0$', 'B': '$2$', 'C': '$1$', 'D': '$35$'}, poprawna='C',
   bledy={'A': 'Do $1-\\sin^235^\\circ$ dodajemy $\\sin^235^\\circ$; redukują się kwadraty sinusa, a jedynka zostaje.', 'B': 'Iloczyn nawiasów to $1-\\sin^235^\\circ$, a więc mniej niż $1$.', 'D': 'Miara kąta nie jest wartością wyrażenia; wykonaj mnożenie nawiasów.'},
   hint=['Wymnóż nawiasy. Jaki wzór skróconego mnożenia tu pasuje?', 'Po wymnożeniu masz $1-\\sin^235^\\circ+\\sin^235^\\circ$.'],
   rozwiazanie='$(1-\\sin^235^\\circ)+\\sin^235^\\circ=1$. Można też zauważyć, że to $\\cos^235^\\circ+\\sin^235^\\circ$.')

tw('19', 1, 'W pewnej klasie stosunek liczby dziewcząt do liczby chłopców jest równy $7:4$. Z tej klasy losujemy jedną osobę.\n\n' + WYB + '\n\nPrawdopodobieństwo wylosowania chłopca jest równe',
   opcje={'A': '$\\tfrac47$', 'B': '$\\tfrac7{11}$', 'C': '$\\tfrac1{11}$', 'D': '$\\tfrac4{11}$'}, poprawna='D',
   bledy={'A': 'To stosunek liczby chłopców do liczby dziewcząt; dzielimy przez liczbę wszystkich osób.', 'B': 'To prawdopodobieństwo wylosowania dziewczyny.', 'C': 'Na $11$ osób przypada $4$ chłopców, a nie $1$.'},
   hint=['Oznacz liczbę dziewcząt przez $7n$. Ilu jest wtedy chłopców, a ile wszystkich osób?', 'Chłopców jest $4n$ spośród $11n$ osób.'],
   rozwiazanie='Dziewcząt jest $7n$, chłopców $4n$, wszystkich osób $11n$. $P=\\tfrac{4n}{11n}=\\tfrac4{11}$.')

tw('20', 1, 'Punkty $A$, $B$ oraz $C$ leżą na okręgu o środku w punkcie $O$. Kąt $ABO$ ma miarę $38^\\circ$, a kąt $OBC$ ma miarę $17^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta $ACO$ jest równa', rysunek=fig20(),
   opcje={'A': '$55^\\circ$', 'B': '$38^\\circ$', 'C': '$21^\\circ$', 'D': '$35^\\circ$'}, poprawna='D',
   bledy={'A': 'To miara kąta $ABC$. Kąt środkowy $AOC$ ma $110^\\circ$, a w trójkącie $AOC$ zostaje po $35^\\circ$.', 'B': 'To miara kątów przy podstawie trójkąta $AOB$, a kąt $ACO$ leży w trójkącie $AOC$.', 'C': 'To różnica $38^\\circ-17^\\circ$; tych kątów nie odejmujemy, tylko dodajemy.'},
   hint=['Kąt $ABC$ jest wpisany. Oblicz jego miarę, a potem kąt środkowy oparty na tym samym łuku.', '$|\\sphericalangle AOC|=2\\cdot55^\\circ=110^\\circ$. Ile zostaje na dwa równe kąty trójkąta $AOC$?'],
   rozwiazanie='Kąt wpisany $ABC$ ma $38^\\circ+17^\\circ=55^\\circ$, więc kąt środkowy $AOC$ oparty na tym samym łuku ma $110^\\circ$. Trójkąt $AOC$ jest równoramienny ($|OA|=|OC|$), zatem $|\\sphericalangle ACO|=\\tfrac{180^\\circ-110^\\circ}2=35^\\circ$.')

tw('21', 2, 'Dany jest trójkąt $ABC$ o bokach długości $5$, $6$ oraz $7$.\n\n**Oblicz cosinus największego kąta tego trójkąta. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Zastosowanie twierdzenia cosinusów i wynik: $\\cos\\alpha=\\tfrac15$.'}, {'pkt': 1, 'kryterium': 'Zapis równania $7^2=5^2+6^2-2\\cdot5\\cdot6\\cdot\\cos\\alpha$.'}],
   hint=['Między którymi bokami leży największy kąt trójkąta?', 'Bok $7$ leży naprzeciw szukanego kąta, więc to jego kwadrat stoi po lewej stronie wzoru cosinusów.'],
   rozwiazanie='Największy kąt $\\alpha$ leży naprzeciw boku $7$. $7^2=5^2+6^2-2\\cdot5\\cdot6\\cos\\alpha$, $49=61-60\\cos\\alpha$, $\\cos\\alpha=\\tfrac{12}{60}=\\tfrac15$.')

tw('23', 4, 'Pracownia ceramiczna produkuje ręcznie malowane wazony. Na podstawie analizy rzeczywistych wpływów i wydatków stwierdzono, że:\n\n- przychód $P$ (w złotych) z tygodniowej sprzedaży $x$ wazonów można opisać funkcją $P(x)=184x$\n- koszt $K$ (w złotych) produkcji $x$ wazonów w ciągu jednego tygodnia można określić funkcją $K(x)=x^2+24x+300$.\n\nTygodniowo w pracowni można wyprodukować co najwyżej $120$ wazonów.\n\n**Oblicz, ile tygodniowo wazonów należy sprzedać, aby zysk pracowni w ciągu jednego tygodnia był największy. Oblicz ten największy zysk. Zapisz obliczenia.**\n\nWskazówka: przyjmij, że zysk jest różnicą przychodu i kosztów.',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i oba wyniki: $x=80$ oraz zysk $6100$ zł.'},
            {'pkt': 3, 'kryterium': 'Dziedzina (liczby całkowite od $0$ do $120$), pierwsza współrzędna wierzchołka $80$ i stwierdzenie, że należy ona do dziedziny.'},
            {'pkt': 2, 'kryterium': 'Wzór funkcji zysku: $Z(x)=-x^2+160x-300$.'}, {'pkt': 1, 'kryterium': 'Zapis $Z(x)=P(x)-K(x)$.'}],
   hint=['Od przychodu odejmij cały koszt. Uważaj na znaki przy opuszczaniu nawiasu.', 'Zysk opisuje funkcja kwadratowa $Z(x)=-x^2+160x-300$. Dla jakiego $x$ ma wartość największą?'],
   rozwiazanie='$Z(x)=184x-(x^2+24x+300)=-x^2+160x-300$, gdzie $x$ jest liczbą całkowitą od $0$ do $120$. Wierzchołek: $x=\\tfrac{-160}{-2}=80$, należy do dziedziny. $Z(80)=-6400+12\\,800-300=6100$. Należy sprzedać $80$ wazonów, zysk to $6100$ zł.')

W24 = 'Firma $\\mathcal F$ zatrudnia $100$ osób. Rozkład płac brutto pracowników tej firmy przedstawia poniższy diagram. Na osi poziomej podano – wyrażoną w złotych – miesięczną płacę brutto, a na osi pionowej podano liczbę pracowników firmy $\\mathcal F$, którzy otrzymują płacę miesięczną w danej wysokości.'
tw('24.1', 1, WYB + '\n\nŚrednia miesięczna płaca brutto w firmie $\\mathcal F$ jest równa', wstep=W24, rysunek=fig24(),
   opcje={'A': '$4\\,560$ zł', 'B': '$5\\,200$ zł', 'C': '$5\\,340$ zł', 'D': '$6\\,000$ zł'}, poprawna='C',
   bledy={'A': 'Średnia nie może być mniejsza od najniższej płacy, czyli od $4800$ zł.', 'B': 'To mediana płac.', 'D': 'To średnia pięciu różnych kwot; trzeba uwzględnić, ile osób otrzymuje każdą z nich.'},
   hint=['Ile złotych firma wypłaca łącznie wszystkim pracownikom?', 'Łączna kwota to $45\\cdot4800+25\\cdot5200+15\\cdot5600+10\\cdot6400+5\\cdot8000$.'],
   rozwiazanie='Suma płac: $45\\cdot4800+25\\cdot5200+15\\cdot5600+10\\cdot6400+5\\cdot8000=534\\,000$. Średnia: $534\\,000:100=5340$ (zł).')

tw('24.2', 1, WYB + '\n\nMediana miesięcznej płacy pracowników firmy $\\mathcal F$ jest równa', wstep=W24, rysunek=fig24(),
   opcje={'A': '$5\\,200$ zł', 'B': '$4\\,800$ zł', 'C': '$5\\,600$ zł', 'D': '$6\\,000$ zł'}, poprawna='A',
   bledy={'B': 'To płaca najczęstsza, czyli dominanta. Otrzymuje ją $45$ osób, a środkowe miejsca to $50$. i $51$.', 'C': 'To środkowa z pięciu różnych kwot; medianę wyznaczamy dla wszystkich $100$ pracowników.', 'D': 'To średnia pięciu różnych kwot, a nie wartość środkowa.'},
   hint=['Ustaw w myślach płace od najniższej do najwyższej. Które miejsca są w środku?', 'Liczą się miejsca $50$. i $51$. Dodawaj wysokości słupków od lewej strony.'],
   rozwiazanie='Po uporządkowaniu płac miejsca od $46$. do $70$. zajmują osoby z płacą $5200$ zł. Są wśród nich miejsca $50$. i $51$., więc mediana jest równa $5200$ zł.')

tw('24.3', 1, WYB + '\n\nLiczba pracowników firmy $\\mathcal F$, których miesięczna płaca brutto nie przewyższa $5\\,600$ zł, stanowi', wstep=W24, rysunek=fig24(), szerokie=1,
   opcje={'A': '$15\\%$ liczby wszystkich pracowników tej firmy.', 'B': '$30\\%$ liczby wszystkich pracowników tej firmy.', 'C': '$70\\%$ liczby wszystkich pracowników tej firmy.', 'D': '$85\\%$ liczby wszystkich pracowników tej firmy.'}, poprawna='D',
   bledy={'A': 'To odsetek osób, które zarabiają dokładnie $5600$ zł.', 'B': 'To odsetek osób, które zarabiają co najmniej $5600$ zł.', 'C': 'Pominięte osoby z płacą równą $5600$ zł; „nie przewyższa” oznacza „jest mniejsza lub równa”.'},
   hint=['Które z pięciu płac są mniejsze od $5600$ zł lub równe $5600$ zł?', 'Dodaj liczby osób z trzech pierwszych słupków.'],
   rozwiazanie='$45+25+15=85$, $\\tfrac{85}{100}\\cdot100\\%=85\\%$.')

tw('25', 3, 'Każda z krawędzi podstawy trójkątnej ostrosłupa ma długość $6\\sqrt3$, a każda jego krawędź boczna ma długość $10$.\n\n**Oblicz wysokość tego ostrosłupa. Zapisz obliczenia.**',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $H=8$.'}, {'pkt': 2, 'kryterium': 'Obliczenie promienia i poprawne zastosowanie twierdzenia Pitagorasa: $6^2+H^2=10^2$.'}, {'pkt': 1, 'kryterium': 'Obliczenie promienia okręgu opisanego na podstawie: $R=6$.'}],
   hint=['Wierzchołek ostrosłupa jest równo odległy od wierzchołków podstawy. Gdzie leży spodek wysokości?', 'Oblicz promień okręgu opisanego na trójkącie równobocznym o boku $6\\sqrt3$. To jedna z przyprostokątnych potrzebnego trójkąta.'],
   rozwiazanie='Krawędzie boczne są równe, więc spodek wysokości jest środkiem okręgu opisanego na podstawie: $R=\\tfrac{6\\sqrt3\\cdot\\sqrt3}3=6$. Z twierdzenia Pitagorasa $6^2+H^2=10^2$, $H^2=64$, $H=8$.')

tw('26', 2, '**Wykaż, że dla każdej liczby naturalnej $n$ liczba $12n^2+18n+11$ przy dzieleniu przez $6$ daje resztę $5$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Postać $6(2n^2+3n+1)+5$ i stwierdzenie, że $2n^2+3n+1$ jest liczbą całkowitą.'}, {'pkt': 1, 'kryterium': 'Przekształcenie wyrażenia do postaci $6(2n^2+3n+1)+5$.'}],
   uwagi=['Sprawdzenie tezy tylko dla wybranych $n$ daje $0$ pkt.'],
   hint=['Jak zapisać ogólnie liczbę, która przy dzieleniu przez $6$ daje resztę $5$?', 'Rozdziel $11$ na dwa składniki tak, aby jeden dzielił się przez $6$.'],
   rozwiazanie='$12n^2+18n+11=12n^2+18n+6+5=6(2n^2+3n+1)+5$. Liczba $2n^2+3n+1$ jest całkowita, więc $6(2n^2+3n+1)$ dzieli się przez $6$, a reszta z dzielenia całej liczby jest równa $5$.')


# ---------- sprawdzenie wyników ----------
B = {z['nr']: z for z in A.B}
assert set(A.orig) - {'22'} == set(B) and all(B[n]['pkt'] == A.orig[n]['pkt'] for n in B) and sum(z['pkt'] for z in A.B) == 45
KLUCZ = dict(zip('1 2 3 4 7 8 9 10.2 10.3 11 12.1 13.1 13.2 14.1 14.2 15 16.2 16.3 17 18 19 20 24.1 24.2 24.3'.split(), 'A B C D C D B PF C C D B D B FP A A C B C D D C A D'.split()))
for nr, p in KLUCZ.items(): assert B[nr]['poprawna'] == p, nr
R = [Fr(i, 6) for i in range(-60, 61)]
assert (1 + 2 * Fr(1, 3)) ** -2 == Fr(9, 25) and (1 + Fr(1, 6)) ** -2 == Fr(36, 49) and 1 + Fr(2, 3) ** -2 == Fr(13, 4) and 2 ** 6 == 64 and 3 + 2 - Fr(6, 2) == 2
assert sum(n % 25 == 0 and n % 2 == 1 for n in range(10000, 100000)) == 9 * 10 * 10 * 2 == 1800
assert all(3 / (x - 2) - 4 == (-4 * x + 11) / (x - 2) for x in R if x != 2)
W5 = dict(A=lambda x, y: (4 - (x + 2 * y)) ** 2, B=lambda x, y: -((x + y) - 4) * (x + y + 4), C=lambda x, y: (4 + x + 2 * y) ** 2, D=lambda x, y: (4 - (x + 2 * y)) * (4 + x + 2 * y), E=lambda x, y: (4 - (x + y)) * (4 + x + y), F=lambda x, y: (4 - (x - 2 * y)) ** 2)
assert [k for k, h in W5.items() if all(h(x, y) == 16 - (x * x + 2 * x * y + y * y) for x in range(-5, 6) for y in range(-5, 6))] == ['B', 'E'] and 16 - 25 < 0
assert all(2 * x ** 3 - 10 * x * x - 8 * x + 40 == 2 * (x - 5) * (x - 2) * (x + 2) for x in R)
assert [x for x in range(-9, 10) if x * x != 4 and (x * x - 2 * x) * (x + 4) * (x + 2) == 0] == [-4, 0]
assert all((abs(x - 2) >= 3) == (x <= -1 or x >= 5) for x in R)
assert 3 + 2 * 6 + 5 * 18 == 105 and 3 == 6 - 3
X10 = [Fr(i, 12) for i in range(-35, 73)]
assert min(map(f10, X10)) == -4 and max(map(f10, X10)) == 5 and f10(1) == -4 and f10(4) == 5 and f10(6) == 1 and f10(-3) is None
assert [x for x in X10 if f10(x) == 0] == [-2, Fr(-1, 3), Fr(7, 3)] and sum(f10(a) * f10(b) < 0 for a, b in zip(X10, X10[1:])) == 0
assert all(f10(x) < 0 for x in X10 if 0 < x < 2) and f10(0) == f10(2) == -1 and max((f10(x), x) for x in X10 if -2 <= x <= 2) == (2, -1)
assert math.dist((6, 9), (-2, 3)) == 10 and (6 - 2) ** 2 + (9 - 3) ** 2 == 52 and (6 + 2) ** 2 + (9 + 3) ** 2 == 208
g12 = lambda x: Fr('0.06') * x + Fr('0.6'); assert g12(50) == Fr('3.6') and g12(20) == Fr('1.8') == Fr('0.02') * 20 + Fr('1.4')
assert all(2 * (x + 3) ** 2 - 5 >= -5 for x in R) and Fr(5 ** 30, 20) == Fr(5 ** 29, 4) and sum(Fr(5 ** n, 20) for n in (1, 2, 3)) == Fr(31, 4)
assert -2 * 3 + 5 == -1
a16 = lambda n: -4 * n + 30; S16 = lambda n: sum(map(a16, range(1, n + 1)))
assert max(n for n in range(1, 99) if a16(n) > 3) == 6 and [a16(n) for n in (5, 6, 7, 8)] == [10, 6, 2, -2] and [n for n in range(1, 99) if S16(n) == 98] == [7] and (S16(4), S16(5), S16(10)) == (80, 90, 80)
assert all((x + 6) / 3 == Fr(1, 3) * x + 2 for x in R) and Fr(4, 7 + 4) == Fr(4, 11) and (180 - 2 * 55) / 2 == 35 and Fr(25 + 36 - 49, 60) == Fr(1, 5)
Z = lambda x: 184 * x - (x * x + 24 * x + 300); assert max(range(121), key=Z) == 80 and Z(80) == 6100 and all(Z(x) == -x * x + 160 * x - 300 for x in range(121))
L = [p for p, n in PL.items() for _ in range(n)]; assert len(L) == 100 and sum(L) == 534000 and mean(L) == 5340 and median(L) == 5200 and mean(PL) == 6000
assert (sum(x <= 5600 for x in L), sum(x < 5600 for x in L), sum(x >= 5600 for x in L)) == (85, 70, 30)
assert abs(6 * math.sqrt(3) * math.sqrt(3) / 3 - 6) < 1e-9 and 10 ** 2 - 6 ** 2 == 64
assert all((12 * n * n + 18 * n + 11) % 6 == 5 for n in range(300))

A.zapisz()
