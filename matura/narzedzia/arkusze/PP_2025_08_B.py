#!/usr/bin/env python3
"""Bliźniaki do arkusza PP-2025-08. Treść autorska Q Matury; dopisuje zadania do matura/data/arkusze/PP-2025-08.json."""
import itertools, math
from fractions import Fraction as Fr
from wspolne import Blizniaki, luka, WYB, PF, UZ, UZP, SCH_LUKI
from rysunki import Svg, Graph, GRID, SHADE, INK

A = Blizniaki('PP-2025-08', 'matura PP, sierpień 2025', dop='matury PP, sierpień 2025')
tw = A.tw


# ---------- rysunki ----------
def fig12():
    g = Graph(-4, 6, -3, 5, u=26)
    g.seg((-3, 0), (-1, 4)); g.seg((-1, 4), (5, -2)); g.pt((-3, 0), open_=True); g.pt((5, -2)); g.text(g.P(2.6, 2.4), 'y = f(x)', size=14)
    return g.svg()


def fig21():
    s = Svg(270, 276, 15); c, r = (135, 138), 112; P = lambda d: (c[0] + r * math.cos(math.radians(d)), c[1] - r * math.sin(math.radians(d)))
    A_, B, C, D = P(-160), P(-90), P(-50), P(90); s.circle(c, r)
    s.angle(D, A_, B, r=30, fill='none', label='35°', lr=46); s.angle(B, D, C, r=24, fill='none', label='70°', lr=38); s.angle(c, A_, B, r=20)
    s.poly([A_, B, C, D]); s.line(B, D); s.line(c, A_); s.dot(c, r=2.6)
    s.text((c[0] + 12, c[1] - 4), 'S'); s.text((A_[0] - 11, A_[1] + 6), 'A'); s.text((B[0], B[1] + 18), 'B'); s.text((C[0] + 11, C[1] + 10), 'C'); s.text((D[0], D[1] - 8), 'D')
    m = ((c[0] + A_[0]) / 2, (c[1] + A_[1]) / 2); s.text((m[0] - 4, m[1] - 8), '18', italic=False, size=13)
    return s.svg()


def fig22():
    s = Svg(310, 190, 15); u = 33; A_, B, C = (24, 164), (24 + 8 * u, 164), (24 + 2.5 * u, 164 - 5 * u * math.sin(math.pi / 3))
    s.angle(A_, B, C, r=26, fill='none', label='60°', lr=42); s.poly([A_, B, C])
    s.text((A_[0] - 6, 182), 'A'); s.text((B[0] + 5, 182), 'B'); s.text((C[0], C[1] - 8), 'C'); s.text(((A_[0] + B[0]) / 2, 182), '8', italic=False); s.text(((A_[0] + C[0]) / 2 - 11, (A_[1] + C[1]) / 2), '5', italic=False)
    return s.svg()


def fig23():
    s = Svg(320, 176, 15); A_, B, C, D = (20, 152), (302, 152), (186, 28), (92, 28); s.poly([A_, B, C, D]); s.line(A_, C); s.line(B, D)
    E = tuple(C[i] + (A_[i] - C[i]) / 4 for i in (0, 1))
    s.text((A_[0] - 6, 170), 'A'); s.text((B[0] + 6, 170), 'B'); s.text((C[0] + 6, 21), 'C'); s.text((D[0] - 6, 21), 'D'); s.text((E[0], E[1] - 10), 'E')
    return s.svg()


def fig26():
    s = Svg(270, 214, 15); h = 104; A_, B, C = (30, 184), (220, 184), (148, 140); up = lambda p: (p[0], p[1] - h); D, E, F = map(up, (A_, B, C)); M = ((A_[0] + B[0]) / 2, 184)
    s.angle(A_, B, E, r=32, label='30°', lr=72); s.line(A_, C, dash=True); s.line(B, C, dash=True); s.line(C, F, dash=True); s.line(M, C, w=1); s.poly([(M[0] + 9, 184), (M[0] + 13, 178), (M[0] + 4, 178)], close=False, w=.9)
    s.poly([A_, B, E, D]); s.line(D, F); s.line(E, F); s.line(A_, E)
    s.text((M[0] + 34, 168), '3√3', italic=False, size=13)
    for p, t, dx, dy in ((A_, 'A', -6, 18), (B, 'B', 6, 18), (C, 'C', 11, 0), (D, 'D', -11, 2), (E, 'E', 11, 4), (F, 'F', 0, -8)): s.text((p[0] + dx, p[1] + dy), t)
    return s.svg()


DG = {1: 8, 2: 20, 3: 6, 4: 4, 5: 2}


def fig30():
    s = Svg(330, 262, 13); left, bottom, top, right = 34, 204, 34, 322; ux = (right - left) / 5; uy = (bottom - top) / 20
    s.text((left - 26, 16), 'liczba uczniów', italic=False, anchor='start')
    for j in range(0, 21, 2): s.line((left, bottom - j * uy), (right, bottom - j * uy), w=.6, color=GRID); s.text((left - 6, bottom - j * uy + 4), str(j), italic=False, anchor='end')
    for i, (p, n) in enumerate(DG.items()):
        x = left + i * ux + ux * .25; s.add(f'<rect x="{x:.1f}" y="{bottom - n * uy:.1f}" width="{ux * .5:.1f}" height="{n * uy:.1f}" fill="{SHADE}" stroke="{INK}" stroke-width="1.1"/>'); s.text((x + ux * .25, bottom + 17), str(p), italic=False)
    s.line((left, top - 6), (left, bottom), w=1.2); s.line((left, bottom), (right, bottom), w=1.2); s.text(((left + right) / 2, 246), 'liczba wypożyczonych książek', italic=False)
    return s.svg()


# ---------- zadania ----------
tw('1', 1, WYB + '\n\nLiczba $|\\sqrt{10}-5|+|\\sqrt{10}-2|$ jest równa',
   opcje={'A': '$2\\sqrt{10}-7$', 'B': '$3$', 'C': '$7$', 'D': '$2\\sqrt{10}+7$'}, poprawna='B',
   bledy={'A': 'Liczba $\\sqrt{10}-5$ jest ujemna, więc przy opuszczaniu wartości bezwzględnej zmienia znak.', 'C': 'W drugim składniku jest $-2$: $5-\\sqrt{10}+\\sqrt{10}-2=3$.', 'D': 'Wartość bezwzględna różnicy to odległość dwóch liczb; minusów w środku nie zamieniamy na plusy.'},
   hint=['Liczba $\\sqrt{10}$ leży między $3$ a $4$. Jaki znak ma każda z różnic?', '$|\\sqrt{10}-5|=5-\\sqrt{10}$.'],
   rozwiazanie='$5-\\sqrt{10}+\\sqrt{10}-2=3$.')

tw('2', 1, WYB + '\n\nLiczba $\\dfrac{9^{-3}}{27^{-4}}$ jest równa',
   opcje={'A': '$3^{-18}$', 'B': '$3^{-6}$', 'C': '$3$', 'D': '$3^6$'}, poprawna='D',
   bledy={'A': 'Przy dzieleniu wykładniki odejmujemy: $-6-(-12)=6$.', 'B': 'Odjęto wykładniki w złej kolejności: od wykładnika licznika odejmujemy wykładnik mianownika i jest to $-6-(-12)$.', 'C': 'Odjęto $-3-(-4)$ bez zamiany $9$ i $27$ na potęgi trójki.'},
   hint=['Zapisz $9$ i $27$ jako potęgi trójki.', '$\\frac{3^{-6}}{3^{-12}}$.'],
   rozwiazanie='$\\frac{3^{-6}}{3^{-12}}=3^{-6-(-12)}=3^6$.')

tw('3', 1, WYB + '\n\nLiczba $\\sqrt[3]{54}+\\sqrt[3]{250}$ jest równa',
   opcje={'A': '$\\sqrt[3]{304}$', 'B': '$8\\sqrt[3]2$', 'C': '$8\\sqrt[3]4$', 'D': '$15\\sqrt[3]2$'}, poprawna='B',
   bledy={'A': 'Sumy pierwiastków nie można zapisać jako pierwiastka z sumy.', 'C': 'Dodajemy tylko liczby przed pierwiastkiem; pod pierwiastkiem zostaje $2$.', 'D': 'Liczby $3$ i $5$ dodajemy: $3\\sqrt[3]2+5\\sqrt[3]2=8\\sqrt[3]2$.'},
   hint=['Pod każdym pierwiastkiem znajdź czynnik, który jest sześcianem liczby naturalnej.', '$54=27\\cdot2$, $250=125\\cdot2$.'],
   rozwiazanie='$3\\sqrt[3]2+5\\sqrt[3]2=8\\sqrt[3]2$.')

tw('4', 1, WYB + '\n\nLiczba $\\log_23-\\log_224$ jest równa',
   opcje={'A': '$(-3)$', 'B': '$\\left(-\\frac13\\right)$', 'C': '$\\frac13$', 'D': '$3$'}, poprawna='A',
   bledy={'B': 'Pod logarytmem jest $\\tfrac18=2^{-3}$, więc wykładnik to $-3$.', 'C': 'Pod logarytmem jest $\\tfrac18=2^{-3}$, więc wykładnik to $-3$.', 'D': 'Odwrócono iloraz: to wartość $\\log_2\\tfrac{24}3$.'},
   hint=['Różnica logarytmów o tej samej podstawie to logarytm ilorazu.', '$\\log_2\\frac3{24}=\\log_2\\frac18$.'],
   rozwiazanie='$\\log_2\\frac18=\\log_22^{-3}=-3$.')

tw('5', 2, '**Wykaż, że liczba $27^{40}-3^{116}$ jest podzielna przez $80$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawne przekształcenia i pełne rozumowanie.'}, {'pkt': 1, 'kryterium': 'Przekształcenie do postaci $3^{120}-3^{116}$.'}],
   hint=['Zapisz $27$ jako potęgę trójki.', 'Wyłącz $3^{116}$ przed nawias.'],
   rozwiazanie='$3^{120}-3^{116}=3^{116}(3^4-1)=80\\cdot3^{116}$.')

tw('6', 1, WYB + '\n\nDla każdej liczby rzeczywistej $x$ i każdej liczby rzeczywistej $y$ wartość wyrażenia $(2x+5y)^2-(2x-5y)^2$ jest równa wartości wyrażenia',
   opcje={'A': '$(-40xy)$', 'B': '$20xy$', 'C': '$40xy$', 'D': '$50y^2$'}, poprawna='C',
   bledy={'A': 'Odejmujemy $-20xy$, więc wyraz ten zmienia znak na plus.', 'B': 'Iloczyn $20xy$ pojawia się w obu kwadratach, więc po odjęciu nawiasu mamy $20xy+20xy$.', 'D': 'Wyrazy $25y^2$ się redukują, a zostają podwojone iloczyny.'},
   hint=['Rozwiń oba kwadraty albo użyj wzoru $a^2-b^2=(a-b)(a+b)$.', 'Różnica nawiasów to $10y$, a suma to $4x$.'],
   rozwiazanie='$10y\\cdot4x=40xy$.')

tw('7', 1, WYB + '\n\nZbiorem wszystkich rozwiązań nierówności $4-x\\le\\dfrac{3x-2}2$ jest przedział',
   opcje={'A': '$(-\\infty,2]$', 'B': '$\\left(-\\infty,\\frac52\\right]$', 'C': '$[2,+\\infty)$', 'D': '$\\left[\\frac52,+\\infty\\right)$'}, poprawna='C',
   bledy={'A': 'Przy dzieleniu przez liczbę ujemną znak nierówności się odwraca.', 'B': 'Przez $2$ trzeba pomnożyć całą lewą stronę, także $-x$; zwrot nierówności też jest odwrócony.', 'D': 'Przez $2$ trzeba pomnożyć całą lewą stronę, także $-x$.'},
   hint=['Pomnóż obie strony przez $2$. Lewą stronę weź w nawias.', '$8-2x\\le3x-2$.'],
   rozwiazanie='$8-2x\\le3x-2\\Rightarrow10\\le5x\\Rightarrow x\\ge2$.')

tw('8', 3, 'Dane jest równanie $$\\frac2{2x-5}=\\frac{3x}{x-5},\\quad x\\ne\\tfrac52,\\ x\\ne5.$$ **Wyznacz wszystkie rozwiązania tego równania należące do przedziału $(-\\infty,1)$.** Zapisz obliczenia.',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawne rozwiązanie i wskazanie $x=\\frac56$.'}, {'pkt': 2, 'kryterium': 'Rozwiązanie równania: $x=\\frac56$ oraz $x=2$.'}, {'pkt': 1, 'kryterium': 'Przekształcenie do równania kwadratowego, np. $2(x-5)=3x(2x-5)$.'}],
   odpowiedz='$x=\\frac56$', hint=['Pomnóż obie strony przez iloczyn mianowników.', '$6x^2-17x+10=0$.'],
   rozwiazanie='$\\Delta=289-240=49$, $x=\\frac{17\\pm7}{12}$: $2$ albo $\\frac56$; do przedziału należy tylko $\\frac56$.')

tw('9', 2, '**Rozwiąż nierówność** $$-2x^2\\gt4x-16.$$ Zapisz obliczenia.',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik $x\\in(-4,2)$.'}, {'pkt': 1, 'kryterium': 'Pierwiastki trójmianu: $-4$ i $2$.'}], odpowiedz='$x\\in(-4,2)$',
   hint=['Przenieś wszystko na jedną stronę.', '$-2x^2-4x+16\\gt 0$, czyli $x^2+2x-8\\lt 0$.'],
   rozwiazanie='$(x+4)(x-2)\\lt 0\\Rightarrow x\\in(-4,2)$.')

tw('10', 1, WYB + '\n\nSuma wszystkich rozwiązań równania $(2x-10)(6+3x)(x-4)=0$ jest równa',
   opcje={'A': '$(-7)$', 'B': '$3$', 'C': '$7$', 'D': '$11$'}, poprawna='C',
   bledy={'A': 'Wszystkie trzy rozwiązania mają zły znak; np. $2x-10=0$ dla $x=5$.', 'B': 'Pominięto rozwiązanie $x=4$.', 'D': 'Równanie $6+3x=0$ ma rozwiązanie $x=-2$.'},
   hint=['Iloczyn jest równy zeru, gdy którykolwiek czynnik jest równy zeru.', '$x=5$, $x=-2$, $x=4$.'],
   rozwiazanie='$5+(-2)+4=7$.')

tw('11', 2, 'Właścicielka cukierni kupiła $60$ kg owoców: $x$ kg truskawek po $12$ zł za kilogram oraz $y$ kg borówek po $21{,}50$ zł za kilogram. Za owoce zapłaciła łącznie $929$ zł.\n\n**Oblicz, ile kilogramów truskawek kupiła właścicielka cukierni.** Zapisz obliczenia.',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $38$ kg.'}, {'pkt': 1, 'kryterium': 'Układ $x+y=60$, $12x+21{,}5y=929$ albo równanie z jedną niewiadomą.'}], odpowiedz='$38$ kg',
   hint=['Zapisz masę borówek za pomocą $x$.', '$12x+21{,}5(60-x)=929$.'],
   rozwiazanie='$1290-9{,}5x=929\\Rightarrow9{,}5x=361\\Rightarrow x=38$.')

W12 = 'Funkcja $f$ jest określona następująco:\n$$f(x)=\\begin{cases} 2x+6 & \\text{dla } x\\in(-3,-1]\\\\ -x+3 & \\text{dla } x\\in(-1,5]\\end{cases}$$\nWykres funkcji $y=f(x)$ przedstawiono na rysunku.'
tw('12.1', 2, UZ, wstep=W12, rysunek=fig12(),
   luki=[luka('1. Miejscem zerowym funkcji $f$ jest liczba', '3'), luka('2. Wartość wyrażenia $f(-2)-3\\cdot f(4)$ jest równa', '5')],
   bledy_luk={'1': {'-3': 'Przy $x=-3$ jest puste kółko, więc ta liczba nie należy do dziedziny.'}, '2': {'-1': 'Wartość $f(4)=-1$ jest ujemna, więc odejmujemy $-3$, czyli dodajemy $3$.', '8': 'Liczba $-2$ należy do przedziału $(-3,-1]$, więc $f(-2)$ liczymy z pierwszego wzoru.'}},
   hint=['Sprawdź, do którego przedziału należy każdy argument.', '$f(-2)=2$, $f(4)=-1$.'], rozwiazanie='Miejsce zerowe $3$; $2-3\\cdot(-1)=5$.', schemat=SCH_LUKI[2])

tw('12.2', 2, UZP, wstep=W12, rysunek=fig12(),
   luki=[luka('1. Zbiorem wartości funkcji $f$ jest przedział', '[-2,4]'), luka('2. Zbiorem wszystkich rozwiązań nierówności $f(x)\\gt 2$ jest przedział', '(-2,1)')],
   bledy_luk={'1': {'(-2,4]': 'Punkt $(5,-2)$ jest zamalowany, więc wartość $-2$ jest przyjmowana.', '[-2,4)': 'Punkt $(-1,4)$ należy do wykresu, więc wartość $4$ jest przyjmowana.'}, '2': {'[-2,1]': 'Dla $x=-2$ i $x=1$ wartość jest równa $2$, a nierówność jest ostra.', '(-2,-1]': 'Uwzględnij też drugi wzór: $-x+3\\gt 2$ dla $x\\lt 1$.'}},
   hint=['Najwyższy punkt wykresu to $(-1,4)$, a najniższy $(5,-2)$.', 'Narysuj w myślach poziomą prostą $y=2$ i odczytaj, gdzie wykres leży nad nią.'],
   rozwiazanie='Wartości $[-2,4]$; $2x+6\\gt 2\\Rightarrow x\\gt -2$ oraz $-x+3\\gt 2\\Rightarrow x\\lt 1$: $(-2,1)$.', schemat=SCH_LUKI[2])

tw('13', 1, 'Miejscem zerowym funkcji liniowej $g$ jest liczba $(-6)$. Dla argumentu $0$ funkcja $g$ przyjmuje wartość $4$.\n\n' + WYB + '\n\nFunkcja $g$ jest określona wzorem',
   opcje={'A': '$g(x)=-\\frac23x-4$', 'B': '$g(x)=-\\frac23x+4$', 'C': '$g(x)=\\frac23x-4$', 'D': '$g(x)=\\frac23x+4$'}, poprawna='D',
   bledy={'A': 'Miejsce zerowe się zgadza, ale $g(0)=-4$.', 'B': 'Ta funkcja ma miejsce zerowe $6$; sprawdź znak współczynnika kierunkowego.', 'C': 'Dla argumentu $0$ ta funkcja przyjmuje wartość $-4$.'},
   hint=['Wyraz wolny to wartość funkcji dla argumentu $0$.', '$g(-6)=0$, czyli $-6a+4=0$.'],
   rozwiazanie='$b=4$, $a=\\frac23$.')

W14 = 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=\\frac14x^2+bx+c$, gdzie $b$ oraz $c$ są liczbami rzeczywistymi. Jednym z miejsc zerowych funkcji $f$ jest liczba $(-8)$. Prosta o równaniu $x=-2$ jest osią symetrii wykresu funkcji $f$.'
tw('14.1', 1, WYB + '\n\nFunkcja $f$ jest określona wzorem', wstep=W14,
   opcje={'A': '$f(x)=\\frac14(x+8)(x+4)$', 'B': '$f(x)=\\frac14(x+8)(x-4)$', 'C': '$f(x)=\\frac14(x-8)(x+4)$', 'D': '$f(x)=\\frac14(x-8)(x-4)$'}, poprawna='B',
   bledy={'A': 'Drugie miejsce zerowe leży po drugiej stronie osi symetrii: $-2+6=4$.', 'C': 'Miejsca zerowe tej funkcji to $8$ i $-4$; w postaci iloczynowej odejmujemy miejsce zerowe.', 'D': 'Dla miejsca zerowego $-8$ czynnik ma postać $x-(-8)=x+8$.'},
   hint=['Miejsca zerowe leżą symetrycznie względem prostej $x=-2$.', 'Liczba $-8$ jest odległa od $-2$ o $6$, więc drugie miejsce zerowe to $4$.'],
   rozwiazanie='Miejsca zerowe $-8$ i $4$: $f(x)=\\frac14(x+8)(x-4)$.')

tw('14.2', 1, PF, wstep=W14,
   stwierdzenia=['Współczynnik $b$ we wzorze funkcji $f$ jest liczbą dodatnią.', 'Współczynnik $c$ we wzorze funkcji $f$ jest liczbą dodatnią.'], poprawna='PF',
   bledy_pf={'1': 'Po wymnożeniu $b=1$. Ogólnie: przy $a\\gt 0$ i osi symetrii $x=-2$ współczynnik $b$ jest dodatni.', '2': 'Liczba $0$ leży między miejscami zerowymi, a ramiona są skierowane w górę, więc $c=f(0)\\lt 0$.'},
   hint=['Wymnóż $\\frac14(x+8)(x-4)$.', '$\\frac14(x^2+4x-32)$.'], rozwiazanie='$f(x)=\\frac14x^2+x-8$: $b=1$, $c=-8$.')

tw('14.3', 1, 'Funkcja $g$ jest określona wzorem $g(x)=f(x+5)$.\n\n' + WYB + '\n\nOsią symetrii wykresu funkcji $g$ jest prosta o równaniu', wstep=W14,
   opcje={'A': '$x=-7$', 'B': '$x=-5$', 'C': '$x=-2$', 'D': '$x=3$'}, poprawna='A',
   bledy={'B': 'Od $-2$ przesuwamy się o $5$ w lewo: $-2-5=-7$.', 'C': 'To oś symetrii wykresu funkcji $f$; przesunięcie w poziomie przesuwa też oś.', 'D': 'Wykres $f(x+5)$ powstaje przez przesunięcie w lewo.'},
   hint=['Wykres funkcji $f(x+5)$ to wykres $f$ przesunięty o $5$ jednostek w lewo.', 'Oś symetrii przesuwa się razem z wykresem.'], rozwiazanie='$x=-2-5=-7$.')

tw('15', 1, 'Ciąg $(a_n)$ jest określony wzorem $a_n=\\dfrac{81\\cdot(-1)^n}{3^{n-1}}$ dla każdej liczby naturalnej $n\\ge1$.\n\n' + WYB + '\n\nPiąty wyraz ciągu $(a_n)$ jest równy',
   opcje={'A': '$(-3)$', 'B': '$(-1)$', 'C': '$1$', 'D': '$3$'}, poprawna='B',
   bledy={'A': 'W mianowniku jest $3^{5-1}=3^4=81$.', 'C': 'Wykładnik $5$ jest nieparzysty, więc $(-1)^5=-1$.', 'D': 'W mianowniku jest $3^4=81$, a $(-1)^5=-1$.'},
   hint=['Podstaw $n=5$ w liczniku i w mianowniku.', '$\\frac{81\\cdot(-1)}{3^4}$.'], rozwiazanie='$\\frac{-81}{81}=-1$.')

tw('16', 1, 'Ciąg arytmetyczny $(a_n)$ ma różnicę $(-3)$ oraz $a_{12}=-20$.\n\n' + WYB + '\n\nSiódmy wyraz ciągu $(a_n)$ jest równy',
   opcje={'A': '$(-35)$', 'B': '$(-8)$', 'C': '$(-5)$', 'D': '$(-2)$'}, poprawna='C',
   bledy={'A': 'Cofając się w ciągu, różnicę odejmujemy: $-20-5\\cdot(-3)$.', 'B': 'Od wyrazu dwunastego do siódmego jest $5$ kroków; policzono $4$.', 'D': 'Od wyrazu dwunastego do siódmego jest $5$ kroków; policzono $6$.'},
   hint=['Ile kroków dzieli wyraz siódmy od dwunastego?', '$a_{12}=a_7+5r$.'], rozwiazanie='$a_7=-20-5\\cdot(-3)=-5$.')

tw('17', 1, 'Ciąg geometryczny $(a_n)$ o wyrazach różnych od $0$ spełnia warunek $a_5=-27\\cdot a_2$.\n\n' + WYB + '\n\nIloraz ciągu $(a_n)$ jest równy',
   opcje={'A': '$(-3)$', 'B': '$\\left(-\\frac13\\right)$', 'C': '$\\frac13$', 'D': '$3$'}, poprawna='A',
   bledy={'B': 'Odwrócono zależność; tak byłoby dla $a_2=-27a_5$.', 'C': 'Sześcian ilorazu jest równy $-27$, więc iloraz jest ujemny.', 'D': 'Sześcian ilorazu jest równy $-27$, więc iloraz jest ujemny.'},
   hint=['Od drugiego wyrazu do piątego są trzy kroki: $a_5=a_2q^3$.', '$q^3=-27$.'], rozwiazanie='$a_2q^3=-27a_2\\Rightarrow q^3=-27\\Rightarrow q=-3$.')

tw('18', 1, 'Trzywyrazowy ciąg $(\\sqrt7,\\ 2,\\ x)$ jest arytmetyczny. Trzywyrazowy ciąg $(\\sqrt7,\\ 2,\\ y)$ jest geometryczny.\n\n' + WYB + '\n\nLiczby $x$ oraz $y$ spełniają warunki',
   opcje={'A': '$x\\lt 0$ i $y\\lt 0$', 'B': '$x\\lt 0$ i $y\\gt 0$', 'C': '$x\\gt 0$ i $y\\lt 0$', 'D': '$x\\gt 0$ i $y\\gt 0$'}, poprawna='D',
   bledy={'A': 'Obie liczby są dodatnie: $x=4-\\sqrt7$, a $\\sqrt7\\lt 3$, oraz $y=\\tfrac4{\\sqrt7}$.', 'B': 'Porównaj: $\\sqrt7\\lt \\sqrt9=3$, więc $4-\\sqrt7\\gt 0$.', 'C': 'Iloraz $\\tfrac2{\\sqrt7}$ jest dodatni, więc wszystkie wyrazy ciągu geometrycznego są dodatnie.'},
   hint=['W ciągu arytmetycznym $x=2\\cdot2-\\sqrt7$.', 'W ciągu geometrycznym $y=\\frac{2^2}{\\sqrt7}$.'], rozwiazanie='$x=4-\\sqrt7\\gt 0$, $y=\\frac4{\\sqrt7}\\gt 0$.')

tw('19', 1, 'Kąt $\\alpha$ jest ostry oraz $\\cos\\alpha=\\frac8{17}$.\n\n' + WYB + '\n\nTangens kąta $\\alpha$ jest równy',
   opcje={'A': '$\\frac8{15}$', 'B': '$\\frac{15}{17}$', 'C': '$\\frac{17}{15}$', 'D': '$\\frac{15}8$'}, poprawna='D',
   bledy={'A': 'Odwrócono iloraz; tangens to sinus podzielony przez cosinus.', 'B': 'To sinus kąta $\\alpha$.', 'C': 'To odwrotność sinusa.'},
   hint=['Oblicz sinus z jedynki trygonometrycznej albo narysuj trójkąt o przyprostokątnej $8$ i przeciwprostokątnej $17$.', '$\\sqrt{17^2-8^2}=15$.'], rozwiazanie='$\\sin\\alpha=\\frac{15}{17}$, $\\operatorname{tg}\\alpha=\\frac{15}8$.')

tw('20', 1, WYB + '\n\nLiczba $\\sin60^\\circ\\cdot\\cos30^\\circ-\\sin30^\\circ\\cdot\\cos60^\\circ$ jest równa',
   opcje={'A': '$0$', 'B': '$\\frac12$', 'C': '$\\frac{\\sqrt3}2$', 'D': '$1$'}, poprawna='B',
   bledy={'A': 'Iloczyny są różne: pierwszy to $\\tfrac34$, a drugi $\\tfrac14$.', 'C': 'Iloczyn $\\tfrac{\\sqrt3}2\\cdot\\tfrac{\\sqrt3}2$ jest równy $\\tfrac34$.', 'D': 'Iloczyny dodano; w wyrażeniu jest odejmowanie.'},
   hint=['Odczytaj cztery wartości z tablic i podstaw.', '$\\frac{\\sqrt3}2\\cdot\\frac{\\sqrt3}2-\\frac12\\cdot\\frac12$.'], rozwiazanie='$\\frac34-\\frac14=\\frac12$.')

W21 = 'Punkty $A$, $B$, $C$ oraz $D$ leżą na okręgu o środku w punkcie $S$ i o promieniu $18$. Punkt $S$ leży na odcinku $BD$. Kąt $BDA$ ma miarę $35^\\circ$, a kąt $DBC$ ma miarę $70^\\circ$ (zobacz rysunek).'
tw('21.1', 1, WYB + '\n\nMiara kąta ostrego $BSA$ jest równa', wstep=W21, rysunek=fig21(),
   opcje={'A': '$17{,}5^\\circ$', 'B': '$35^\\circ$', 'C': '$55^\\circ$', 'D': '$70^\\circ$'}, poprawna='D',
   bledy={'A': 'Kąt środkowy jest dwa razy większy od wpisanego; tu podzielono przez $2$.', 'B': 'To miara kąta wpisanego; kąt środkowy jest dwa razy większy.', 'C': 'To miara kąta $DBA$ w trójkącie prostokątnym $ABD$.'},
   hint=['Kąt $BSA$ jest środkowy. Znajdź kąt wpisany oparty na tym samym łuku.', '$|\\angle BSA|=2\\cdot|\\angle BDA|$.'], rozwiazanie='$2\\cdot35^\\circ=70^\\circ$.')

tw('21.2', 1, WYB + '\n\nDługość łuku $BC$, na którym jest oparty kąt wpisany $CDB$, jest równa', wstep=W21, rysunek=fig21(),
   opcje={'A': '$2\\pi$', 'B': '$4\\pi$', 'C': '$7\\pi$', 'D': '$14\\pi$'}, poprawna='B',
   bledy={'A': 'Kąt wpisany $CDB$ ma $20^\\circ$, a długość łuku wyznacza kąt środkowy, czyli $40^\\circ$.', 'C': 'To długość łuku $AB$.', 'D': 'To długość łuku $CD$.'},
   hint=['Kąt $BCD$ jest oparty na średnicy, więc jest prosty. Oblicz kąt $CDB$.', 'Łukowi $BC$ odpowiada kąt środkowy $40^\\circ$.'], rozwiazanie='$|\\angle CDB|=20^\\circ$; $\\frac{40}{360}\\cdot2\\pi\\cdot18=4\\pi$.')

W22 = 'Dany jest trójkąt $ABC$, w którym $|AB|=8$, $|AC|=5$ oraz $|\\angle CAB|=60^\\circ$ (zobacz rysunek).'
tw('22.1', 1, WYB + '\n\nPole trójkąta $ABC$ jest równe', wstep=W22, rysunek=fig22(),
   opcje={'A': '$10$', 'B': '$10\\sqrt3$', 'C': '$20$', 'D': '$20\\sqrt3$'}, poprawna='B',
   bledy={'A': 'Pomnożono przez $\\tfrac12$, czyli przez cosinus kąta $60^\\circ$; we wzorze na pole występuje sinus.', 'C': 'Pominięto sinus kąta.', 'D': 'Pominięto czynnik $\\tfrac12$ we wzorze na pole.'},
   hint=['Pole trójkąta to połowa iloczynu dwóch boków i sinusa kąta między nimi.', '$\\sin60^\\circ=\\frac{\\sqrt3}2$.'], rozwiazanie='$\\frac12\\cdot8\\cdot5\\cdot\\frac{\\sqrt3}2=10\\sqrt3$.')

tw('22.2', 1, WYB + '\n\nDługość boku $BC$ trójkąta $ABC$ jest równa', wstep=W22, rysunek=fig22(),
   opcje={'A': '$3$', 'B': '$7$', 'C': '$\\sqrt{89}$', 'D': '$\\sqrt{129}$'}, poprawna='B',
   bledy={'A': 'To różnica długości dwóch danych boków; trzeci bok trójkąta musi być od niej dłuższy.', 'C': 'Twierdzenie Pitagorasa działa tylko dla kąta prostego; tu kąt ma $60^\\circ$.', 'D': 'W twierdzeniu cosinusów wyraz z cosinusem odejmujemy.'},
   hint=['Znasz dwa boki i kąt między nimi, więc skorzystaj z twierdzenia cosinusów.', '$|BC|^2=64+25-2\\cdot8\\cdot5\\cdot\\frac12$.'], rozwiazanie='$|BC|^2=49$, $|BC|=7$.')

tw('23', 1, 'Dany jest trapez $ABCD$ o podstawach $AB$ i $CD$, przy czym $|AB|=3\\cdot|CD|$. Przekątne $AC$ i $BD$ przecinają się w punkcie $E$ (zobacz rysunek).\n\n' + PF, rysunek=fig23(),
   stwierdzenia=['Pole trójkąta $ABE$ jest trzy razy większe od pola trójkąta $CDE$.', 'Pola trójkątów $ABD$ oraz $ABC$ są równe.'], poprawna='FP',
   bledy_pf={'1': 'Trójkąty $ABE$ i $CDE$ są podobne w skali $3$, więc ich pola pozostają w stosunku $3^2=9$.', '2': 'Oba trójkąty mają podstawę $AB$, a ich wysokości są równe wysokości trapezu.'},
   hint=['Trójkąty $ABE$ i $CDE$ są podobne. W jakiej skali?', 'Porównaj podstawy i wysokości trójkątów $ABD$ i $ABC$.'], rozwiazanie='$\\frac{P_{ABE}}{P_{CDE}}=3^2=9$; $P_{ABD}=P_{ABC}$, bo podstawa i wysokość są wspólne.')

tw('24', 1, 'Proste $k:\\ y=(2m-1)x+3$ oraz $l:\\ y=(5-m)x-2$.\n\nUzupełnij zdanie. Wpisz odpowiednią liczbę w wykropkowanym miejscu, aby zdanie było prawdziwe.',
   luki=[luka('Proste $k$ oraz $l$ są równoległe, gdy liczba $m$ jest równa', '2')], hint=['Proste równoległe mają równe współczynniki kierunkowe.', '$2m-1=5-m$.'], rozwiazanie='$3m=6$, $m=2$.')

tw('25', 1, 'Dany jest okrąg $\\mathcal O:\\ (x+2)^2+(y-4)^2=9$.\n\n' + PF,
   stwierdzenia=['Okrąg $\\mathcal O$ ma z osią $Ox$ dokładnie jeden punkt wspólny.', 'Okrąg $\\mathcal O$ ma z osią $Oy$ dokładnie dwa punkty wspólne.'], poprawna='FP',
   bledy_pf={'1': 'Środek leży w odległości $4$ od osi $Ox$, a promień jest równy $3$, więc punktów wspólnych nie ma.', '2': 'Środek leży w odległości $2$ od osi $Oy$, a to mniej niż promień $3$.'},
   hint=['Środkiem okręgu jest punkt $(-2,4)$, a promień jest równy $3$.', 'Porównaj odległość środka od każdej osi z promieniem.'], rozwiazanie='Odległość od $Ox$: $4\\gt 3$, brak punktów wspólnych; od $Oy$: $2\\lt 3$, dwa punkty wspólne.')

tw('26', 4, 'Dany jest graniastosłup prawidłowy trójkątny $ABCDEF$. Wysokość podstawy $ABC$ jest równa $3\\sqrt3$. Przekątna $AE$ ściany bocznej $ABED$ tworzy z krawędzią $AB$ kąt o mierze $30^\\circ$ (zobacz rysunek).\n\n**Oblicz objętość i pole powierzchni całkowitej tego graniastosłupa.** Zapisz obliczenia.', rysunek=fig26(),
   schemat=[{'pkt': 4, 'kryterium': '$V=54$ i $P_c=54\\sqrt3$.'}, {'pkt': 3, 'kryterium': '$V=54$ albo $P_c=54\\sqrt3$.'}, {'pkt': 2, 'kryterium': '$a=6$ oraz $H=2\\sqrt3$ albo wzory na $V$ i $P_c$ w zależności od jednej zmiennej.'}, {'pkt': 1, 'kryterium': '$a=6$ albo zależność $H=\\frac{a\\sqrt3}3$.'}],
   odpowiedz='$V=54$, $P_c=54\\sqrt3$', hint=['Wysokość trójkąta równobocznego o boku $a$ to $\\frac{a\\sqrt3}2$. Oblicz $a$.', 'W trójkącie prostokątnym $ABE$: $H=a\\operatorname{tg}30^\\circ$.'],
   rozwiazanie='$a=6$, $H=2\\sqrt3$; $P_p=9\\sqrt3$, $V=54$; $P_c=2\\cdot9\\sqrt3+3\\cdot6\\cdot2\\sqrt3=54\\sqrt3$.')

tw('27', 1, 'Objętość walca o promieniu podstawy $3$ jest równa $18\\pi^2$.\n\n' + WYB + '\n\nWysokość tego walca jest równa',
   opcje={'A': '$2$', 'B': '$6$', 'C': '$2\\pi$', 'D': '$6\\pi$'}, poprawna='C',
   bledy={'A': 'Po podzieleniu $18\\pi^2$ przez $9\\pi$ zostaje jeszcze jeden czynnik $\\pi$.', 'B': 'Promień we wzorze jest w kwadracie, a po dzieleniu zostaje czynnik $\\pi$.', 'D': 'Promień we wzorze jest w kwadracie: pole podstawy to $9\\pi$.'},
   hint=['Objętość walca to pole podstawy razy wysokość.', '$9\\pi\\cdot H=18\\pi^2$.'], rozwiazanie='$H=\\frac{18\\pi^2}{9\\pi}=2\\pi$.')

tw('28', 1, WYB + '\n\nWszystkich trzycyfrowych liczb naturalnych mniejszych od $600$, w których zapisie dziesiętnym występują tylko cyfry parzyste, jest',
   opcje={'A': '$32$', 'B': '$50$', 'C': '$75$', 'D': '$100$'}, poprawna='B',
   bledy={'A': 'Pominięto zero; na miejscu dziesiątek i jedności może ono stać.', 'C': 'Dopuszczono zero na miejscu setek.', 'D': 'Policzono też liczby zaczynające się od $6$ i $8$.'},
   hint=['Jakie cyfry mogą stać na miejscu setek?', 'Cyfra setek to $2$ albo $4$, a pozostałe cyfry: $0,2,4,6,8$.'], rozwiazanie='$2\\cdot5\\cdot5=50$.')

tw('29', 2, 'Doświadczenie losowe polega na dwukrotnym rzucie symetryczną sześcienną kostką do gry. Pierwsza wyrzucona liczba oczek jest cyfrą dziesiątek, a druga – cyfrą jedności liczby dwucyfrowej.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że otrzymana liczba będzie podzielna przez $4$.** Zapisz obliczenia.',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik $P(A)=\\frac9{36}$.'}, {'pkt': 1, 'kryterium': '$|\\Omega|=36$ albo poprawne wypisanie zdarzeń sprzyjających, albo $|A|=9$.'}], odpowiedz='$\\frac9{36}=\\frac14$',
   hint=['Wszystkich wyników jest $36$. Wypisz te, które dają liczbę podzielną przez $4$.', 'Sprawdzaj kolejno cyfrę dziesiątek $1,2,\\dots,6$. Cyfry są nie większe niż $6$.'],
   rozwiazanie='$12,16,24,32,36,44,52,56,64$: $|A|=9$, $P(A)=\\frac9{36}=\\frac14$.')

tw('30', 3, 'W szkolnej bibliotece zapisano, ile książek wypożyczyli uczniowie w pierwszym tygodniu września 2026 roku. Wyniki przedstawiono na diagramie (na osi poziomej – liczba wypożyczonych książek, na pionowej – liczba uczniów).\n\n' + UZ, rysunek=fig30(),
   luki=[luka('1. Dominanta liczby wypożyczonych książek jest równa', '2'), luka('2. Średnia arytmetyczna liczby wypożyczonych książek jest równa', '2,3'), luka('3. Liczba uczniów, którzy wypożyczyli co najmniej trzy książki, stanowi … procent liczby uczniów, którzy wypożyczyli dokładnie dwie książki:', '60', '60', '60%')],
   bledy_luk={'1': {'20': 'To liczba uczniów; dominantą jest najczęstsza liczba książek.'}, '2': {'3': 'To średnia liczb od $1$ do $5$ bez uwzględnienia, ilu uczniów odpowiada każdej z nich.', '8': 'To średnia wysokość słupka, czyli średnia liczba uczniów.'}, '3': {'30': 'Porównujemy z liczbą uczniów, którzy wypożyczyli dwie książki, czyli z $20$.', '40': '„Co najmniej trzy” oznacza trzy, cztery lub pięć: $6+4+2=12$ uczniów.'}},
   hint=['Odczytaj wysokości słupków: $8,20,6,4,2$.', 'Średnia: $\\frac{1\\cdot8+2\\cdot20+3\\cdot6+4\\cdot4+5\\cdot2}{40}$.'], rozwiazanie='Dominanta $2$; średnia $\\frac{92}{40}=2{,}3$; $\\frac{12}{20}=60\\%$.', schemat=SCH_LUKI[3])

tw('31', 2, 'Kemping ma $90$ miejsc na namioty. Przy cenie $60$ zł za dobę wszystkie są zajęte, a każdy wzrost ceny o $2$ zł zmniejsza liczbę zajętych miejsc o $1$. Dobowy przychód przy podwyżce o $2x$ złotych opisuje funkcja $$P(x)=(90-x)(60+2x),$$ gdzie $x$ jest liczbą całkowitą, $0\\le x\\le90$.\n\n**Oblicz, jaka powinna być cena miejsca za dobę, aby dobowy przychód kempingu był największy.** Zapisz obliczenia.',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $120$ zł.'}, {'pkt': 1, 'kryterium': 'Obliczenie $x=30$.'}], odpowiedz='$120$ zł',
   hint=['Odczytaj miejsca zerowe funkcji $P$ z postaci iloczynowej: $90$ i $-30$.', 'Wierzchołek leży w połowie między nimi. Pamiętaj, że pytanie dotyczy ceny.'], rozwiazanie='$x=\\frac{90-30}2=30$, cena $60+2\\cdot30=120$ zł.')


# ---------- sprawdzenie wyników ----------
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(B[n]['pkt'] == A.orig[n]['pkt'] and B[n]['typ'] == A.orig[n]['typ'] for n in B)
KLUCZ = dict(zip('1 2 3 4 6 7 10 13 14.1 14.2 14.3 15 16 17 18 19 20 21.1 21.2 22.1 22.2 23 25 27 28'.split(), 'B D B A C C C D B PF A B C A D D B D B B B FP FP C B'.split()))
for nr, p in KLUCZ.items(): assert B[nr]['poprawna'] == p, nr
R = [Fr(i, 6) for i in range(-60, 61)]; near = lambda a, b: abs(a - b) < 1e-9
assert near(abs(10 ** .5 - 5) + abs(10 ** .5 - 2), 3) and Fr(1, 9 ** 3) / Fr(1, 27 ** 4) == 3 ** 6 and near(54 ** (1 / 3) + 250 ** (1 / 3), 8 * 2 ** (1 / 3)) and near(math.log2(3) - math.log2(24), -3) and 54 + 250 == 304
assert 27 ** 40 - 3 ** 116 == 80 * 3 ** 116
assert all((2 * x + 5 * y) ** 2 - (2 * x - 5 * y) ** 2 == 40 * x * y for x in range(-4, 5) for y in range(-4, 5))
assert all((4 - x <= (3 * x - 2) / 2) == (x >= 2) for x in R) and all((8 - x <= 3 * x - 2) == (x >= Fr(5, 2)) for x in R)
assert [x for x in R if x not in (Fr(5, 2), 5) and 2 / (2 * x - 5) == 3 * x / (x - 5)] == [Fr(5, 6), 2] and 17 ** 2 - 4 * 6 * 10 == 49
assert all((-2 * x * x > 4 * x - 16) == (-4 < x < 2) for x in R) and [x for x in R if (2 * x - 10) * (6 + 3 * x) * (x - 4) == 0] == [-2, 4, 5]
assert 12 * 38 + Fr('21.5') * 22 == 929 and 38 + 22 == 60
f12 = lambda x: 2 * x + 6 if -3 < x <= -1 else 3 - x if -1 < x <= 5 else None
D12 = [x for x in R if f12(x) is not None]; V = [f12(x) for x in D12]
assert [x for x in D12 if f12(x) == 0] == [3] and f12(-2) - 3 * f12(4) == 5 and (3 + 2) + 3 == 8 and (min(V), max(V)) == (-2, 4) and f12(-3) is None and [x for x in D12 if f12(x) > 2] == [x for x in R if -2 < x < 1]
assert Fr(2, 3) * -6 + 4 == 0 and all(Fr(1, 4) * (x + 8) * (x - 4) == x * x / 4 + x - 8 for x in R) and Fr(-8 + 4, 2) == -2
f14 = lambda x: Fr(1, 4) * (x + 8) * (x - 4); assert all(f14(-7 + t + 5) == f14(-7 - t + 5) for t in R)
assert 81 * (-1) ** 5 / 3 ** 4 == -1 and -5 + 5 * -3 == -20 and (-3) ** 3 == -27 and 4 - 7 ** .5 > 0
assert 8 * 8 + 15 * 15 == 17 * 17 and Fr(3, 4) - Fr(1, 4) == Fr(1, 2)
assert 180 - 90 - 70 == 20 and Fr(40 * 36, 360) == 4 and Fr(70 * 36, 360) == 7 and Fr(140 * 36, 360) == 14 and 64 + 25 - 40 == 7 ** 2
assert [m for m in R if 2 * m - 1 == 5 - m] == [2] and near(6 * 3 ** .5 / 2, 3 * 3 ** .5) and near(9 * 3 ** .5 * 2 * 3 ** .5, 54) and near(6 / 3 ** .5, 2 * 3 ** .5) and 18 + 36 == 54
assert sum(set(str(n)) <= set('02468') for n in range(100, 600)) == 50 and sum(set(str(n)) <= set('02468') for n in range(100, 1000)) == 100
assert [10 * a + b for a, b in itertools.product(range(1, 7), repeat=2) if (10 * a + b) % 4 == 0] == [12, 16, 24, 32, 36, 44, 52, 56, 64]
assert sum(DG.values()) == 40 and sum(k * v for k, v in DG.items()) == 92 and Fr(6 + 4 + 2, 20) == Fr(60, 100) and max(DG, key=DG.get) == 2
assert max(range(91), key=lambda x: (90 - x) * (60 + 2 * x)) == 30

A.zapisz()
