#!/usr/bin/env python3
"""Arkusz CKE PP sierpień 2024 (termin poprawkowy, formuła 2023) → matura/data/arkusze/PP-2024-08.json.
Treść i klucz: CKE (MMAP-P0-100-2408, 20 sierpnia 2024). Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura."""
import math
from fractions import Fraction as Fr
from itertools import product
from wspolne import Arkusz, luka, WYB, PF
from rysunki import Svg, Graph, SHADE

A = Arkusz('PP-2024-08', 'Matura poprawkowa PP, sierpień 2024', 'CKE, egzamin maturalny z matematyki, poziom podstawowy, sierpień 2024 (termin poprawkowy), zad. ', pkt=46, kolejnosc=5.2)
t = A.task
ND = '**Uzupełnij zdanie. Wybierz dwie właściwe odpowiedzi spośród oznaczonych literami A–F.**'


# ---------- rysunki ----------
def fig8():
    g = Graph(-5, 5, -5, 5, u=24); g.seg((-3.3, 5.3), (5.3, -3.3)); g.seg((-1.15, -5.3), (4.15, 5.3))
    return g.svg()


def fig12():
    g = Graph(-3, 5, -3, 6, u=24); g.fn(lambda x: .5 * (x - 1) ** 2 - 2, -3, 5); g.pt((-1, 0)); g.pt((3, 0)); g.pt((1, -2)); g.text(g.P(2.6, 5.3), 'y = f(x)')
    return g.svg()


def fig19():
    s = Svg(210, 205); S, r = (105, 102), 80
    P = lambda a: (S[0] + r * math.cos(math.radians(a)), S[1] - r * math.sin(math.radians(a)))
    M, K, L = P(70), P(230), P(165)
    s.circle(S, r); s.angle(S, M, K, r=24, label='160°', lr=43); s.poly([M, S, K], close=False); s.poly([M, L, K], close=False); s.dot(S, r=2.2)
    for p, n, dx, dy in ((M, 'M', 6, -7), (K, 'K', -9, 14), (L, 'L', -11, 3), (S, 'S', 10, 14)): s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


def fig20():
    s = Svg(190, 245); k = 8.6; P = lambda x, y: (38 + x * k, 225 - y * k)
    A_, B, C, D, E = P(0, 0), P(12, 0), P(6, 24), P(0, 24), P(0, 16)
    for v, a, b, r in ((E, A_, B, 17), (E, A_, B, 21), (E, C, D, 17), (E, C, D, 21)): s.angle(v, a, b, r=r, fill='none')
    s.poly([A_, B, C, D]); s.poly([B, E, C], close=False)
    for c, sx, sy in ((A_, 1, -1), (D, 1, 1)): s.poly([(c[0] + 9, c[1]), (c[0] + 9, c[1] + sy * 9), (c[0], c[1] + sy * 9)], close=False, w=1)
    for p, n, dx, dy in ((A_, 'A', -11, 5), (B, 'B', 11, 5), (C, 'C', 11, 3), (D, 'D', -11, 5), (E, 'E', -11, 5)): s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


def fig26():
    s = Svg(215, 220); w, h, dx, dy = 104, 120, 44, 34
    A_ = (28, 195); B = (A_[0] + w, 195); C = (B[0] + dx, 195 - dy); D = (A_[0] + dx, 195 - dy)
    E, F, G, H = ((p[0], p[1] - h) for p in (A_, B, C, D))
    s.poly([A_, B, F, E]); s.poly([B, C, G, F]); s.poly([E, F, G, H])
    s.line(A_, D, dash=True); s.line(D, C, dash=True); s.line(D, H, dash=True)
    s.angle(H, A_, B, r=52, fill=SHADE); s.line(A_, H); s.line(B, H); s.text((H[0] + 11, H[1] + 66), '30°', italic=False, size=11)
    for p, n, x, y in ((A_, 'A', -11, 8), (B, 'B', 5, 16), (C, 'C', 11, 5), (D, 'D', 10, -5), (E, 'E', -11, 4), (F, 'F', 10, 13), (G, 'G', 10, -2), (H, 'H', -4, -7)): s.text((p[0] + x, p[1] + y), n)
    s.text(((A_[0] + B[0]) / 2, 211), '6', italic=False); s.text((B[0] + dx / 2 + 8, 195 - dy / 2 + 9), '6', italic=False)
    return s.svg()


# ---------- zadania ----------
t('1', 'wybor', 1, 'III', 'I.7', WYB + '\n\nLiczba wszystkich całkowitych rozwiązań nierówności $|x+1|\\lt3$ jest równa',
  opcje={'A': '$2$', 'B': '$3$', 'C': '$5$', 'D': '$7$'}, poprawna='C',
  bledy={'A': 'Tyle jest rozwiązań nieujemnych: $0$ i $1$. Są też ujemne. Wypisz wszystkie liczby całkowite z przedziału $(-4,2)$.', 'B': 'Liczba $3$ to największa dopuszczalna odległość. Pytamy, ile liczb całkowitych leży w przedziale $(-4,2)$.', 'D': 'Końce przedziału $(-4,2)$ nie należą do rozwiązań, bo nierówność jest ostra.'},
  hint=['$|x+1|\\lt3$ oznacza, że $-3\\lt x+1\\lt3$.', 'Wypisz liczby całkowite z przedziału $(-4,2)$.'],
  rozwiazanie='$-3\\lt x+1\\lt3$, więc $-4\\lt x\\lt2$. Liczby całkowite: $-3,-2,-1,0,1$, czyli $5$.')

t('2', 'wybor', 1, 'I', 'I.1', WYB + '\n\nLiczba $\\left(\\dfrac4{25}\\right)^{-0{,}5}$ jest równa',
  opcje={'A': '$0{,}04$', 'B': '$0{,}8$', 'C': '$2{,}5$', 'D': '$0{,}4$'}, poprawna='C',
  bledy={'A': 'To $\\frac1{25}$. Wykładnik $-0{,}5$ oznacza odwrotność i pierwiastek kwadratowy.', 'B': 'Potęgowanie nie jest mnożeniem przez $0{,}5$. Wykładnik $0{,}5$ oznacza pierwiastek kwadratowy.', 'D': 'To $\\left(\\frac4{25}\\right)^{0{,}5}$. Minus w wykładniku oznacza jeszcze odwrotność.'},
  hint=['Minus w wykładniku oznacza odwrotność podstawy.', '$\\left(\\frac{25}4\\right)^{0{,}5}=\\sqrt{\\frac{25}4}$.'],
  rozwiazanie='$\\left(\\frac4{25}\\right)^{-0{,}5}=\\left(\\frac{25}4\\right)^{0{,}5}=\\sqrt{\\frac{25}4}=\\frac52=2{,}5$.')

t('3', 'otwarte', 2, 'IV', 'I.2', '**Wykaż, że dla każdej liczby naturalnej $n\\ge1$ liczba $(2n+5)^2+3$ jest podzielna przez $4$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Postać $4(n^2+5n+7)$ albo $4n^2+20n+28$ z zapisem, że wszystkie składniki są podzielne przez $4$, albo $(2n+4)(2n+6)+4$ z zapisem, że iloczyn dwóch liczb parzystych jest podzielny przez $4$.'},
           {'pkt': 1, 'kryterium': 'Postać $4n^2+20n+25+3$ albo $(2n+4)(2n+6)+4$.'}],
  uwagi=['Sprawdzenie tezy tylko dla wybranych wartości $n$: $0$ pkt.', 'Rozpatrywanie przypadków według reszt: $2$ pkt za pełne rozumowanie we wszystkich przypadkach, $1$ pkt, gdy obejmuje co najmniej połowę z nich.'], odpowiedz='dowód',
  hint=['Podnieś do kwadratu wyrażenie w nawiasie i dodaj $3$.', 'Wyłącz $4$ przed nawias i sprawdź, czy w nawiasie została liczba całkowita.'],
  rozwiazanie='$(2n+5)^2+3=4n^2+20n+25+3=4n^2+20n+28=4(n^2+5n+7)$. Liczba $n^2+5n+7$ jest naturalna, więc dana liczba jest podzielna przez $4$.')

t('4', 'uzupelnij', 2, 'III', 'I.9 I.1', ND + '\n\nPrawdziwe są równości: … oraz … .\n\nA. $\\log_216+\\log_29=\\log_225$\n\nB. $\\log_216+\\log_29=2\\cdot\\log_25$\n\nC. $\\log_216+\\log_29=\\log_2144$\n\nD. $\\log_216+\\log_29=\\log_4144$\n\nE. $\\log_216+\\log_29=4+2\\cdot\\log_23$\n\nF. $\\log_216+\\log_29=2\\cdot\\log_412$',
  luki=[luka('Pierwsza litera:', 'C', 'C', 'c', 'E', 'e'), luka('Druga litera:', 'E', 'E', 'e', 'C', 'c')],
  schemat=[{'pkt': 2, 'kryterium': 'Dwie odpowiedzi, obie poprawne: C i E.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
  uwagi=['Kolejność liter nie ma znaczenia; wpisz dwie różne litery.'],
  bledy_luk={str(i): {'A': 'Suma logarytmów jest logarytmem iloczynu, a nie sumy: $16\\cdot9=144$.', 'B': '$2\\log_25=\\log_225$, a suma logarytmów jest równa $\\log_2(16\\cdot9)$.', 'D': 'Podstawa logarytmu nie zmienia się przy dodawaniu. $\\log_4144$ jest dwa razy mniejszy od $\\log_2144$.', 'F': '$2\\log_412=\\log_4144$, a to połowa liczby $\\log_2144$.'} for i in (1, 2)},
  hint=['Suma logarytmów o tej samej podstawie jest logarytmem iloczynu.', 'Oblicz też oba składniki osobno: $\\log_216=4$, a $\\log_29=\\log_23^2$.'],
  rozwiazanie='$\\log_216+\\log_29=\\log_2(16\\cdot9)=\\log_2144$ (C). Osobno: $\\log_216=4$ i $\\log_29=2\\log_23$, więc suma to $4+2\\log_23$ (E).')

t('5', 'wybor', 1, 'III', 'III.3', WYB + '\n\nZbiorem wszystkich rozwiązań nierówności\n$$\\frac{3(6-x)}{17}\\le3$$\njest przedział',
  opcje={'A': '$(-\\infty,-11)$', 'B': '$(-\\infty,-11]$', 'C': '$(-11,+\\infty)$', 'D': '$[-11,+\\infty)$'}, poprawna='D',
  bledy={'A': 'Przy dzieleniu przez liczbę ujemną zwrot nierówności się zmienia. Ponadto nierówność jest nieostra.', 'B': 'Przy dzieleniu przez liczbę ujemną zwrot nierówności się zmienia: z $-x\\le11$ wynika $x\\ge-11$.', 'C': 'Nierówność jest nieostra, więc liczba $-11$ też jest rozwiązaniem.'},
  hint=['Pomnóż obie strony przez $17$ i podziel przez $3$.', 'Z $6-x\\le17$ otrzymasz $-x\\le11$. Uważaj na zwrot.'],
  rozwiazanie='$3(6-x)\\le51$, $6-x\\le17$, $-x\\le11$, $x\\ge-11$: przedział $[-11,+\\infty)$.')

t('6', 'wybor', 1, 'III', 'III.1', WYB + '\n\nRównanie $\\dfrac{x(x+5)(2-x)}{2x+4}=0$ w zbiorze liczb rzeczywistych ma dokładnie',
  opcje={'A': 'dwa rozwiązania: $(-5)$ oraz $2$.', 'B': 'dwa rozwiązania: $(-5)$ oraz $0$.', 'C': 'trzy rozwiązania: $(-5)$, $0$ oraz $2$.', 'D': 'cztery rozwiązania: $(-5)$, $(-2)$, $0$ oraz $2$.'}, poprawna='C',
  bledy={'A': 'Czynnik $x$ też może być równy zeru. Dla $x=0$ mianownik jest równy $4$, więc $0$ jest rozwiązaniem.', 'B': 'Czynnik $2-x$ zeruje się dla $x=2$, a mianownik jest wtedy równy $8$.', 'D': 'Dla $x=-2$ zeruje się mianownik, więc ta liczba nie należy do dziedziny równania.'},
  hint=['Ułamek jest równy zeru, gdy licznik jest równy zeru, a mianownik jest różny od zera.', 'Miejsca zerowe licznika: $0$, $-5$, $2$. Sprawdź, czy któreś z nich zeruje mianownik.'],
  rozwiazanie='Założenie: $2x+4\\ne0$, czyli $x\\ne-2$. Licznik zeruje się dla $x=0$, $x=-5$ i $x=2$. Żadna z tych liczb nie jest równa $-2$, więc są trzy rozwiązania.')

t('7', 'otwarte', 3, 'IV', 'III.5', '**Rozwiąż równanie**\n$$x^3+5x^2-2x-10=0.$$\n**Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-5$, $-\\sqrt2$, $\\sqrt2$.'},
           {'pkt': 2, 'kryterium': 'Rozkład $(x+5)(x^2-2)=0$ (albo dwa równania) i rozwiązanie jednego z równań, albo rozkład na czynniki liniowe, albo znalezienie pierwiastka i poprawne podzielenie wielomianu przez dwumian.'},
           {'pkt': 1, 'kryterium': 'Rozkład $(x+5)(x^2-2)$ albo równania $x+5=0$, $x^2-2=0$, albo postać $x^2(x+5)-2(x+5)=0$ z rozwiązaniem $x=-5$, albo jedno rozwiązanie wraz ze sprawdzeniem.'}],
  uwagi=['Same trzy poprawne rozwiązania bez obliczeń: $1$ pkt.', 'Rozwiązania zapisane jak dla nierówności, w postaci przedziałów: $2$ pkt.', 'Podzielenie równania przez $x+5$ bez założenia i podanie tylko $\\pm\\sqrt2$: $1$ pkt; z założeniem: $2$ pkt.'],
  odpowiedz='$x=-5$, $x=-\\sqrt2$, $x=\\sqrt2$',
  hint=['Pogrupuj wyrazy: dwa pierwsze i dwa ostatnie.', '$x^2(x+5)-2(x+5)=0$. Wyłącz wspólny czynnik $x+5$.'],
  rozwiazanie='$x^2(x+5)-2(x+5)=0$, $(x+5)(x^2-2)=0$. Stąd $x=-5$ lub $x^2=2$, czyli $x=-\\sqrt2$ lub $x=\\sqrt2$.')

uk = lambda a, b: '$\\begin{cases}' + a + '\\\\ ' + b + '\\end{cases}$'
t('8', 'wybor', 1, 'II', 'IV.1', 'Na rysunku, w kartezjańskim układzie współrzędnych $(x,y)$, przedstawiono interpretację geometryczną jednego z poniższych układów równań A–D.\n\n' + WYB + '\n\nUkładem równań, którego interpretację geometryczną przedstawiono na rysunku, jest', rysunek=fig8(),
  opcje={'A': uk('y=x+2', 'y=2x-3'), 'B': uk('y=-x+2', 'y=2x-3'), 'C': uk('y=x+2', 'y=-2x-3'), 'D': uk('y=-x+2', 'y=2x+3')}, poprawna='B',
  bledy={'A': 'Prosta przechodząca przez $(0,2)$ opada, więc jej współczynnik kierunkowy jest ujemny.', 'C': 'Znaki współczynników kierunkowych są zamienione: prosta przez $(0,2)$ opada, a prosta przez $(0,-3)$ wznosi się.', 'D': 'Prosta wznosząca się przecina oś $Oy$ w punkcie $(0,-3)$, a nie $(0,3)$.'},
  hint=['Odczytaj, w jakich punktach proste przecinają oś $Oy$.', 'Sprawdź, która z prostych opada, a która się wznosi.'],
  rozwiazanie='Jedna prosta przechodzi przez $(0,2)$ i $(2,0)$: $y=-x+2$. Druga przechodzi przez $(0,-3)$ i $(1,-1)$: $y=2x-3$.')

t('9', 'uzupelnij', 2, 'II', 'V.3', 'Funkcja $y=f(x)$ jest określona za pomocą tabeli.\n\n| $x$ | $-6$ | $-4$ | $-2$ | $0$ | $2$ | $4$ | $6$ |\n|---|---|---|---|---|---|---|---|\n| $y$ | $-3$ | $-4$ | $4$ | $1$ | $5$ | $0$ | $2$ |\n\n**Uzupełnij zdania.** Wpisz przy każdym z nich właściwą odpowiedź, wybraną spośród oznaczonych literami A–E.\n\nA.\u00a0$1$ · B.\u00a0$2$ · C.\u00a0$4$ · D.\u00a0$5$ · E.\u00a0$6$',
  luki=[luka('Największa wartość funkcji $f$ jest równa', 'D', 'D', 'd'), luka('Miejsce zerowe funkcji $f$ jest równe', 'C', 'C', 'c')],
  schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: D oraz C.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
  bledy_luk={'1': {'E': 'Liczba $6$ to największy argument. Wartości funkcji są w dolnym wierszu.', 'B': 'To argument, dla którego funkcja przyjmuje największą wartość, a zarazem $f(6)$. Pytamy o samą wartość.', 'C': 'Liczba $4$ jest w dolnym wierszu, ale jest tam też liczba większa.', 'A': 'To $f(0)$. W dolnym wierszu są większe liczby.'},
             '2': {'A': 'To $f(0)$, czyli wartość dla argumentu $0$. Miejsce zerowe to argument, dla którego wartość jest równa $0$.', 'B': '$f(2)=5$, więc $2$ nie jest miejscem zerowym.', 'E': '$f(6)=2$, więc $6$ nie jest miejscem zerowym.', 'D': 'Liczba $5$ jest wartością funkcji, a nie argumentem z tabeli.'}},
  hint=['Wartości funkcji są w dolnym wierszu, argumenty w górnym.', 'Miejsce zerowe to liczba z górnego wiersza, pod którą stoi $0$.'],
  rozwiazanie='Największa liczba w dolnym wierszu to $5$ (D). Wartość $0$ stoi pod argumentem $4$, więc miejscem zerowym jest $4$ (C).')

t('10', 'uzupelnij', 1, 'III', 'V.11 IX.2', 'Funkcja liniowa $f$ jest określona wzorem $f(x)=\\dfrac{\\sqrt3}3x-3$. W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $y=f(x)$ jest prostą nachyloną do osi $Ox$ pod kątem ostrym $\\alpha$.\n\n**Uzupełnij zdanie. Wpisz odpowiednią liczbę.**\n\nSinus kąta $\\alpha$ jest równy … .',
  luki=[luka('$\\sin\\alpha=$', '1/2', '1/2', '0,5')],
  bledy_luk={'1': {'√3/2': 'To cosinus kąta $30^\\circ$. Tangens jest równy $\\frac{\\sqrt3}3$ dla $\\alpha=30^\\circ$, a $\\sin30^\\circ=\\frac12$.', '√3/3': 'To tangens kąta $\\alpha$, czyli współczynnik kierunkowy prostej. Pytamy o sinus.', '30': 'To miara kąta $\\alpha$ w stopniach. Oblicz jeszcze jej sinus.'}},
  hint=['Współczynnik kierunkowy prostej jest tangensem kąta jej nachylenia do osi $Ox$.', 'Dla jakiego kąta ostrego $\\operatorname{tg}\\alpha=\\frac{\\sqrt3}3$?'],
  rozwiazanie='$\\operatorname{tg}\\alpha=\\frac{\\sqrt3}3$, więc $\\alpha=30^\\circ$ i $\\sin\\alpha=\\frac12$.')

W11 = 'Pusta bańka na mleko o pojemności $10$ litrów ma masę $6{,}5$ kg. Jeden litr mleka ma masę $1{,}03$ kg.\n\nNiech $x$ oznacza liczbę litrów mleka w tej bańce, a $f(x)$ oznacza wyrażoną w kilogramach masę bańki wraz z mlekiem, gdzie $x\\in[0,10]$.'
t('11.1', 'pf', 1, 'II', 'V.11 V.3', PF, wstep=W11,
  stwierdzenia=['Funkcja $f$ jest malejąca.', 'Funkcja $f$ nie ma miejsc zerowych.'], poprawna='FP',
  bledy_pf={'1': 'Im więcej mleka w bańce, tym większa jest jej masa, więc funkcja jest rosnąca.', '2': 'Nawet pusta bańka ma masę $6{,}5$ kg, więc $f(x)\\ge6{,}5$ i funkcja nie przyjmuje wartości $0$.'},
  hint=['Co się dzieje z masą, gdy dolewamy mleka?', 'Jaka jest najmniejsza możliwa masa bańki?'],
  rozwiazanie='Masa rośnie wraz z ilością mleka, więc $f$ jest rosnąca (F). Najmniejsza wartość to $f(0)=6{,}5\\gt0$, więc miejsc zerowych nie ma (P).')
t('11.2', 'wybor', 1, 'II', 'V.11 V.2', WYB + '\n\nNajwiększa wartość funkcji $f$ jest równa', wstep=W11,
  opcje={'A': '$16{,}8$', 'B': '$15{,}8$', 'C': '$11{,}3$', 'D': '$10{,}3$'}, poprawna='A',
  bledy={'B': 'To o $1$ za mało. Dodaj jeszcze raz: $6{,}5+10{,}3=16{,}8$.', 'C': 'Dziesięć litrów mleka ma masę $10\\cdot1{,}03=10{,}3$ kg, a do tego dochodzi cała masa bańki, czyli $6{,}5$ kg.', 'D': 'To masa samego mleka. Funkcja $f$ podaje masę bańki razem z mlekiem.'},
  hint=['Bańka jest najcięższa, gdy jest pełna.', 'Oblicz masę $10$ litrów mleka i dodaj masę pustej bańki.'],
  rozwiazanie='Funkcja jest rosnąca, więc największą wartość przyjmuje dla $x=10$: $f(10)=10\\cdot1{,}03+6{,}5=16{,}8$.')
t('11.3', 'wybor', 1, 'II', 'V.6', WYB + '\n\nFunkcja $f$ jest określona wzorem', wstep=W11,
  opcje={'A': '$f(x)=6{,}5x+1{,}03$', 'B': '$f(x)=1{,}03x+10$', 'C': '$f(x)=10x+1{,}03$', 'D': '$f(x)=1{,}03x+6{,}5$'}, poprawna='D',
  bledy={'A': 'Liczby zostały zamienione miejscami. Od liczby litrów zależy masa mleka, a masa bańki jest stała.', 'B': 'Liczba $10$ to pojemność bańki. Do masy mleka dodajemy masę pustej bańki, czyli $6{,}5$ kg.', 'C': 'Masa jednego litra to $1{,}03$ kg, a liczba $10$ jest pojemnością bańki.'},
  hint=['Jaka jest masa $x$ litrów mleka?', 'Wartość $f(0)$ powinna być masą pustej bańki.'],
  rozwiazanie='$x$ litrów mleka ma masę $1{,}03x$ kg, a pusta bańka $6{,}5$ kg, więc $f(x)=1{,}03x+6{,}5$.')

W12 = 'W kartezjańskim układzie współrzędnych $(x,y)$ przedstawiono fragment paraboli, która jest wykresem funkcji kwadratowej $f$ (zobacz rysunek). Wierzchołek tej paraboli oraz punkty przecięcia paraboli z osią $Ox$ układu współrzędnych mają obie współrzędne całkowite.'
t('12.1', 'wybor', 1, 'II', 'V.4', WYB + '\n\nZbiorem wartości funkcji $f$ jest przedział', wstep=W12, rysunek=fig12(),
  opcje={'A': '$(-\\infty,-2]$', 'B': '$[1,+\\infty)$', 'C': '$[-1,3]$', 'D': '$[-2,+\\infty)$'}, poprawna='D',
  bledy={'A': 'Ramiona paraboli są skierowane w górę, więc $-2$ jest najmniejszą wartością.', 'B': 'Liczba $1$ to pierwsza współrzędna wierzchołka. Wartości odczytujemy na osi $Oy$.', 'C': 'Liczby $-1$ i $3$ to miejsca zerowe funkcji.'},
  hint=['Znajdź najniższy punkt paraboli.', 'Wartości funkcji odczytujemy na osi $Oy$.'],
  rozwiazanie='Najniższym punktem paraboli jest wierzchołek $(1,-2)$, a ramiona są skierowane w górę. Zbiór wartości: $[-2,+\\infty)$.')
t('12.2', 'wybor', 1, 'II', 'V.11 V.8', WYB + '\n\nOsią symetrii wykresu funkcji $f$ jest prosta o równaniu', wstep=W12, rysunek=fig12(),
  opcje={'A': '$x=1$', 'B': '$y=1$', 'C': '$x=-2$', 'D': '$y=-2$'}, poprawna='A',
  bledy={'B': 'Prosta $y=1$ jest pozioma, a oś symetrii paraboli jest pionowa.', 'C': 'Liczba $-2$ to druga współrzędna wierzchołka. Oś symetrii wyznacza pierwsza.', 'D': 'Prosta $y=-2$ jest pozioma. Dotyka paraboli w wierzchołku, ale nie jest jej osią symetrii.'},
  hint=['Oś symetrii paraboli przechodzi przez wierzchołek.', 'Jest to prosta pionowa, więc ma równanie postaci $x=p$.'],
  rozwiazanie='Oś symetrii jest prostą pionową przechodzącą przez wierzchołek $(1,-2)$: $x=1$.')
t('12.3', 'wybor', 1, 'I', 'V.9', WYB + '\n\nFunkcja $f$ jest określona wzorem', wstep=W12, rysunek=fig12(),
  opcje={'A': '$f(x)=\\frac12(x-1)^2+2$', 'B': '$f(x)=\\frac12(x+1)^2+2$', 'C': '$f(x)=\\frac12(x-1)^2-2$', 'D': '$f(x)=\\frac12(x+1)^2-2$'}, poprawna='C',
  bledy={'A': 'Wierzchołkiem tej paraboli jest punkt $(1,2)$, a na rysunku $(1,-2)$.', 'B': 'Wierzchołkiem tej paraboli jest punkt $(-1,2)$, a na rysunku $(1,-2)$.', 'D': 'Wierzchołkiem tej paraboli jest punkt $(-1,-2)$. W postaci $(x-p)^2$ liczba $p$ występuje z przeciwnym znakiem.'},
  hint=['Postać kanoniczna to $f(x)=a(x-p)^2+q$, gdzie $(p,q)$ jest wierzchołkiem.', 'Wierzchołek to $(1,-2)$, czyli $p=1$ i $q=-2$.'],
  rozwiazanie='Wierzchołek $(1,-2)$, więc $f(x)=a(x-1)^2-2$. Z $f(3)=0$ mamy $4a=2$, $a=\\frac12$. Wzór C.')

t('13', 'wybor', 1, 'III', 'VI.1 VI.5', 'Ciąg $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Suma $n$ początkowych wyrazów tego ciągu wyraża się wzorem $S_n=n^2+2n$ dla każdej liczby naturalnej $n\\ge1$.\n\n' + WYB + '\n\nTrzeci wyraz ciągu $(a_n)$ jest równy',
  opcje={'A': '$5$', 'B': '$7$', 'C': '$13$', 'D': '$15$'}, poprawna='B',
  bledy={'A': 'To drugi wyraz: $S_2-S_1=8-3$.', 'C': 'Od $S_3=15$ trzeba odjąć $S_2=8$.', 'D': 'To $S_3$, czyli suma trzech początkowych wyrazów.'},
  hint=['Czym różnią się sumy $S_3$ i $S_2$?', '$a_3=S_3-S_2$.'],
  rozwiazanie='$S_3=9+6=15$, $S_2=4+4=8$, więc $a_3=S_3-S_2=7$.')

t('14', 'wybor', 1, 'III', 'VI.6', 'Dany jest ciąg geometryczny $(a_n)$ określony dla każdej liczby naturalnej $n\\ge1$, w którym $a_2=2$ oraz $a_5=54$.\n\n' + WYB + '\n\nIloraz ciągu $(a_n)$ jest równy',
  opcje={'A': '$3$', 'B': '$9$', 'C': '$\\dfrac{52}3$', 'D': '$27$'}, poprawna='A',
  bledy={'B': 'Od drugiego do piątego wyrazu są trzy kroki, więc $q^3=27$. Pierwiastek trzeciego stopnia z $27$ to $3$.', 'C': 'To $\\frac{54-2}3$, czyli różnica ciągu arytmetycznego.', 'D': 'To $\\frac{a_5}{a_2}=q^3$. Trzeba jeszcze obliczyć pierwiastek trzeciego stopnia.'},
  hint=['Ile razy trzeba pomnożyć $a_2$ przez iloraz, aby otrzymać $a_5$?', '$q^3=\\frac{54}2$.'],
  rozwiazanie='$a_5=a_2q^3$, więc $q^3=\\frac{54}2=27$ i $q=3$.')

t('15', 'krotka', 1, 'III', 'VI.7 VI.3', 'Trzywyrazowy ciąg $(2m-5,\\ 4,\\ 9)$ jest arytmetyczny.\n\n**Dokończ zdanie. Wybierz odpowiedź A albo B oraz odpowiedź 1., 2. albo 3.**\n\nTen ciąg jest\n\n| | | |\n|---|---|---|\n| **A.** rosnący | oraz | **1.** $m=-1$ |\n| **B.** malejący | | **2.** $m=2$ |\n| | | **3.** $m=3$ |',
  luki=[luka('Litera (A albo B):', 'A', 'A', 'a'), luka('Numer (1, 2 albo 3):', '2', '2', '2.')],
  schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: A2.'}],
  bledy_luk={'1': {'B': 'Trzeci wyraz ($9$) jest większy od drugiego ($4$), więc ciąg rośnie.'},
             '2': {'1': 'Dla $m=-1$ pierwszy wyraz jest równy $-7$, a różnica między drugim i pierwszym wynosi $11$ zamiast $5$.', '3': 'Dla $m=3$ pierwszy wyraz jest równy $1$, a różnica między drugim i pierwszym wynosi $3$ zamiast $5$.'}},
  hint=['Różnica ciągu to $9-4=5$.', 'Pierwszy wyraz jest równy $4-5=-1$, więc $2m-5=-1$.'],
  rozwiazanie='$r=9-4=5\\gt0$, więc ciąg jest rosnący. Pierwszy wyraz to $4-5=-1$: $2m-5=-1$, $m=2$. Odpowiedź A2.')

t('16', 'wybor', 1, 'III', 'VII.2', 'Kąt $\\alpha$ jest ostry oraz $\\cos\\alpha=\\dfrac{24}{25}$.\n\n' + WYB + '\n\nTangens kąta $\\alpha$ jest równy',
  opcje={'A': '$\\dfrac7{18}$', 'B': '$\\dfrac7{24}$', 'C': '$\\dfrac7{25}$', 'D': '$\\dfrac{18}{25}$'}, poprawna='B',
  bledy={'A': 'W mianowniku powinna być przyprostokątna przyległa do kąta $\\alpha$, czyli $24$.', 'C': 'To sinus kąta $\\alpha$. Tangens jest ilorazem sinusa i cosinusa.', 'D': 'Tangens to $\\frac{\\sin\\alpha}{\\cos\\alpha}$, a $\\sin\\alpha=\\frac7{25}$.'},
  hint=['Oblicz sinus z jedynki trygonometrycznej albo narysuj trójkąt prostokątny o przyprostokątnej $24$ i przeciwprostokątnej $25$.', 'Druga przyprostokątna to $\\sqrt{25^2-24^2}=7$.'],
  rozwiazanie='$\\sin\\alpha=\\sqrt{1-\\frac{576}{625}}=\\sqrt{\\frac{49}{625}}=\\frac7{25}$, więc $\\operatorname{tg}\\alpha=\\frac7{25}:\\frac{24}{25}=\\frac7{24}$.')

t('17', 'wybor', 1, 'IV', 'VII.4', 'W trójkącie prostokątnym $ABC$ sinus kąta $CAB$ jest równy $\\dfrac35$, a przeciwprostokątna $AB$ jest o $8$ dłuższa od przyprostokątnej $BC$.\n\n' + WYB + '\n\nDługość przeciwprostokątnej $AB$ tego trójkąta jest równa',
  opcje={'A': '$18$', 'B': '$20$', 'C': '$24$', 'D': '$25$'}, poprawna='B',
  bledy={'A': 'Dla $|AB|=18$ mamy $|BC|=10$ i $\\frac{10}{18}\\ne\\frac35$.', 'C': 'Dla $|AB|=24$ mamy $|BC|=16$ i $\\frac{16}{24}=\\frac23$.', 'D': 'Dla $|AB|=25$ mamy $|BC|=17$ i $\\frac{17}{25}\\ne\\frac35$.'},
  hint=['Bok $BC$ leży naprzeciw kąta $CAB$, więc $\\frac{|BC|}{|AB|}=\\frac35$.', 'Oznacz $|BC|=3x$ i $|AB|=5x$. Ich różnica jest równa $8$.'],
  rozwiazanie='$\\frac{|BC|}{|AB|}=\\frac35$, więc $|BC|=3x$, $|AB|=5x$. Z $5x-3x=8$ mamy $x=4$ i $|AB|=20$.')

t('18', 'wybor', 1, 'III', 'VII.3', 'Dany jest trójkąt $ABC$, w którym $|AB|=5$, $|AC|=2$ oraz $\\cos|\\sphericalangle BAC|=\\dfrac35$.\n\n' + WYB + '\n\nDługość boku $BC$ tego trójkąta jest równa',
  opcje={'A': '$\\sqrt{17}$', 'B': '$\\sqrt{23}$', 'C': '$\\sqrt{35}$', 'D': '$\\sqrt{41}$'}, poprawna='A',
  bledy={'B': 'We wzorze cosinusów iloczyn boków jest pomnożony przez $2$: odejmujemy $2\\cdot5\\cdot2\\cdot\\frac35=12$, a nie $6$.', 'C': 'Iloczyn odejmujemy, a nie dodajemy. Występuje w nim też czynnik $2$.', 'D': 'Składnik $2ab\\cos\\gamma$ odejmujemy: $29-12$, a nie $29+12$.'},
  hint=['Znasz dwa boki i kąt między nimi. Które twierdzenie pasuje?', '$|BC|^2=5^2+2^2-2\\cdot5\\cdot2\\cdot\\frac35$.'],
  rozwiazanie='Z twierdzenia cosinusów $|BC|^2=25+4-2\\cdot5\\cdot2\\cdot\\frac35=29-12=17$, więc $|BC|=\\sqrt{17}$.')

t('19', 'wybor', 1, 'IV', 'VIII.5', 'Punkty $K$, $L$ oraz $M$ leżą na okręgu o środku w punkcie $S$. Miara kąta $KSM$ jest równa $160^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta wpisanego $KLM$ jest równa', rysunek=fig19(),
  opcje={'A': '$80^\\circ$', 'B': '$90^\\circ$', 'C': '$100^\\circ$', 'D': '$110^\\circ$'}, poprawna='C',
  bledy={'A': 'Tyle miałby kąt wpisany o wierzchołku na dłuższym łuku $KM$. Punkt $L$ leży na krótszym, więc kąt $KLM$ jest oparty na dłuższym łuku.', 'B': 'Kąt wpisany jest prosty, gdy opiera się na średnicy, a $KM$ nie jest średnicą.', 'D': 'Kąt środkowy oparty na dłuższym łuku ma $360^\\circ-160^\\circ=200^\\circ$. Połowa to $100^\\circ$.'},
  hint=['Kąt $KLM$ jest oparty na tym łuku $KM$, na którym nie leży punkt $L$.', 'Kąt środkowy oparty na tym łuku ma $360^\\circ-160^\\circ$.'],
  rozwiazanie='Kąt $KLM$ jest oparty na dłuższym łuku $KM$. Kąt środkowy oparty na tym łuku ma $360^\\circ-160^\\circ=200^\\circ$, więc $|\\sphericalangle KLM|=100^\\circ$.')

t('20', 'otwarte', 2, 'IV', 'VIII.8', 'Podstawy trapezu prostokątnego $ABCD$ mają długości: $|AB|=12$ oraz $|CD|=6$. Wysokość $AD$ tego trapezu ma długość $24$. Na odcinku $AD$ leży punkt $E$ taki, że $|\\sphericalangle BEA|=|\\sphericalangle CED|$ (zobacz rysunek).\n\n**Oblicz długość odcinka $BE$. Zapisz obliczenia.**', rysunek=fig20(),
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $|BE|=20$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $|DE|=8$ albo $|AE|=16$.'}],
  uwagi=['Sam wynik $|BE|=20$ albo wynik otrzymany błędną metodą: $0$ pkt.'],
  odpowiedz='$|BE|=20$',
  hint=['Trójkąty $ABE$ i $DCE$ mają po dwa równe kąty. Jaka jest skala ich podobieństwa?', '$\\frac{|AE|}{|DE|}=\\frac{12}6=2$, a $|AE|+|DE|=24$.'],
  rozwiazanie='Trójkąty prostokątne $ABE$ i $DCE$ są podobne (kąty prosty i równe kąty przy $E$), więc $\\frac{|AE|}{|DE|}=\\frac{12}6=2$. Z $|AE|+|DE|=24$ mamy $|DE|=8$, $|AE|=16$. $|BE|=\\sqrt{12^2+16^2}=20$.')

t('21', 'otwarte', 4, 'IV', 'IX.2 IX.1 IX.3', 'W kartezjańskim układzie współrzędnych $(x,y)$ przekątne równoległoboku $ABCD$ przecinają się w punkcie $S=(9,11)$. Bok $AB$ tego równoległoboku zawiera się w prostej o równaniu $y=\\frac12x-1$, a bok $AD$ zawiera się w prostej o równaniu $y=2x-4$.\n\n**Oblicz współrzędne punktu $B$. Zapisz obliczenia.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $B=(6,2)$.'},
           {'pkt': 3, 'kryterium': 'Równanie prostej $BC$: $y=2x-10$, albo $D=(12,20)$, albo $A$ i środek boku $AB$: $(4,1)$, albo $C$ i środek boku $BC$: $(11,12)$, albo układ równań pozwalający obliczyć jedną ze współrzędnych punktu $B$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie $C=(16,22)$ albo środka boku $AB$ lub $BC$, albo $A=(2,0)$ i równania prostej przechodzącej przez $S$ i środek boku $AB$, albo zależności między współrzędnymi $B$, $D$ i $S$ wraz z zapisem $B$ za pomocą jednej zmiennej.'},
           {'pkt': 1, 'kryterium': 'Obliczenie współrzędnych punktu $A=(2,0)$ albo inny pierwszy istotny krok, np. warunek na środek przekątnej $BD$.'}],
  odpowiedz='$B=(6,2)$',
  hint=['Punkt $A$ jest przecięciem podanych prostych, a $S$ jest środkiem przekątnej $AC$.', 'Prosta $BC$ jest równoległa do $AD$ i przechodzi przez $C$. Punkt $B$ to jej przecięcie z prostą $AB$.'],
  rozwiazanie='$\\frac12x-1=2x-4$, więc $x=2$ i $A=(2,0)$. $S$ jest środkiem $AC$: $C=(16,22)$. Prosta $BC$: $y=2x+b$, $22=32+b$, $b=-10$. $\\frac12x-1=2x-10$ daje $x=6$, $y=2$: $B=(6,2)$.')

t('22', 'wybor', 1, 'III', 'IX.2', 'W kartezjańskim układzie współrzędnych $(x,y)$ proste $k$ oraz $l$ są określone równaniami\n$$\\begin{aligned}k&:\\ y=(3m-2)x-2\\\\ l&:\\ y=(2m+4)x+2\\end{aligned}$$\n' + WYB + '\n\nProste $k$ oraz $l$ są równoległe, gdy liczba $m$ jest równa',
  opcje={'A': '$(-6)$', 'B': '$(-2)$', 'C': '$2$', 'D': '$6$'}, poprawna='D',
  bledy={'A': 'Błąd znaku przy przenoszeniu wyrazów: $3m-2m=4+2$.', 'B': 'Dla $m=-2$ współczynniki kierunkowe są równe $-8$ i $0$.', 'C': 'Dla $m=2$ współczynniki kierunkowe są równe $4$ i $8$. Przy przenoszeniu $-2$ na drugą stronę zmienia się znak.'},
  hint=['Proste równoległe mają równe współczynniki kierunkowe.', '$3m-2=2m+4$.'],
  rozwiazanie='$3m-2=2m+4$, więc $m=6$. Obie proste mają wtedy współczynnik kierunkowy $16$.')

t('23', 'wybor', 1, 'III', 'IX.4 IX.3', 'W kartezjańskim układzie współrzędnych $(x,y)$ odcinek o końcach $A=(-4,7)$ oraz $B=(6,-1)$ jest średnicą okręgu $\\mathcal{O}$.\n\n' + WYB + '\n\nOkrąg $\\mathcal{O}$ jest określony równaniem',
  opcje={'A': '$(x-1)^2+(y-3)^2=41$', 'B': '$(x-5)^2+(y+4)^2=41$', 'C': '$(x-1)^2+(y+3)^2=41$', 'D': '$(x-5)^2+(y-4)^2=41$'}, poprawna='A',
  bledy={'B': 'Punkt $(5,-4)$ to połowa różnicy współrzędnych. Środek odcinka otrzymujemy z połowy sumy.', 'C': 'To okrąg o środku $(1,-3)$. Druga współrzędna środka to $\\frac{7+(-1)}2=3$, a w równaniu występuje $y-3$.', 'D': 'Punkt $(5,4)$ nie jest środkiem odcinka $AB$. Współrzędne środka to średnie współrzędnych końców.'},
  hint=['Środek okręgu jest środkiem średnicy.', 'Współrzędne środka: $\\frac{-4+6}2$ oraz $\\frac{7+(-1)}2$.'],
  rozwiazanie='Środek: $\\left(\\frac{-4+6}2,\\frac{7-1}2\\right)=(1,3)$. $r^2=(6-1)^2+(-1-3)^2=25+16=41$. Równanie: $(x-1)^2+(y-3)^2=41$.')

t('24', 'wybor', 1, 'II', 'XI.1', WYB + '\n\nLiczba wszystkich ścian ostrosłupa prawidłowego jest równa $12$. Liczba wszystkich wierzchołków tego ostrosłupa jest równa',
  opcje={'A': '$10$', 'B': '$11$', 'C': '$12$', 'D': '$13$'}, poprawna='C',
  bledy={'A': 'To wynik dla podstawy o dziewięciu bokach. Ścian bocznych jest $12-1=11$.', 'B': 'To liczba wierzchołków samej podstawy. Jest jeszcze wierzchołek ostrosłupa.', 'D': 'Spośród $12$ ścian jedna jest podstawą, więc ścian bocznych jest $11$, a nie $12$.'},
  hint=['Jedna ze ścian jest podstawą. Ile jest ścian bocznych?', 'Podstawa ma tyle wierzchołków, ile jest ścian bocznych. Dolicz wierzchołek ostrosłupa.'],
  rozwiazanie='Ścian bocznych jest $12-1=11$, więc podstawą jest jedenastokąt. Wierzchołków jest $11+1=12$.')

t('25', 'wybor', 1, 'II', 'X.5', 'Długości trzech wychodzących z jednego wierzchołka krawędzi prostopadłościanu są trzema kolejnymi liczbami naturalnymi parzystymi. Najdłuższa krawędź tego prostopadłościanu ma długość $10$.\n\n' + WYB + '\n\nPole powierzchni całkowitej tego prostopadłościanu jest równe',
  opcje={'A': '$376$', 'B': '$466$', 'C': '$480$', 'D': '$720$'}, poprawna='A',
  bledy={'B': 'Sprawdź długości krawędzi: kolejne liczby parzyste kończące się na $10$ to $6$, $8$, $10$.', 'C': 'To objętość prostopadłościanu: $6\\cdot8\\cdot10$.', 'D': 'To objętość prostopadłościanu o krawędziach $8,9,10$, czyli o kolejnych liczbach naturalnych.'},
  hint=['Kolejne liczby parzyste różnią się o $2$.', 'Krawędzie mają długości $6,8,10$. Zsumuj pola trzech par ścian.'],
  rozwiazanie='Krawędzie: $6,8,10$. $P=2(6\\cdot8+6\\cdot10+8\\cdot10)=2(48+60+80)=376$.')

t('26', 'wybor', 1, 'III', 'X.3 VII.4', 'Dany jest prostopadłościan $ABCDEFGH$, w którym podstawy $ABCD$ i $EFGH$ są kwadratami o boku długości $6$. Przekątna $BH$ tego prostopadłościanu tworzy z przekątną $AH$ ściany bocznej $ADHE$ kąt o mierze $30^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nPrzekątna $BH$ tego prostopadłościanu ma długość równą', rysunek=fig26(),
  opcje={'A': '$4\\sqrt3$', 'B': '$6\\sqrt3$', 'C': '$12$', 'D': '$12\\sqrt2$'}, poprawna='C',
  bledy={'A': 'Tak wychodzi, gdy krawędź $AB$ uzna się za przyległą do kąta $30^\\circ$. Leży ona naprzeciw tego kąta.', 'B': 'To długość przekątnej $AH$ ściany bocznej.', 'D': 'Naprzeciw kąta $30^\\circ$ leży krawędź $AB$ o długości $6$, a nie przekątna kwadratu $6\\sqrt2$.'},
  hint=['Krawędź $AB$ jest prostopadła do ściany $ADHE$, więc trójkąt $ABH$ ma kąt prosty przy $A$.', '$\\sin30^\\circ=\\frac{|AB|}{|BH|}$.'],
  rozwiazanie='$AB\\perp AH$, więc w trójkącie prostokątnym $ABH$ mamy $\\sin30^\\circ=\\frac6{|BH|}$. Stąd $|BH|=12$.')

t('27', 'wybor', 1, 'III', 'XI.1', WYB + '\n\nWszystkich liczb naturalnych dwucyfrowych, w których zapisie dziesiętnym cyfra dziesiątek jest o $3$ większa od cyfry jedności, jest',
  opcje={'A': '$3$', 'B': '$6$', 'C': '$7$', 'D': '$13$'}, poprawna='C',
  bledy={'A': 'Wypisz wszystkie takie liczby, zaczynając od $30$.', 'B': 'Pominięto jedną z liczb, najczęściej $30$. Cyfra jedności może być zerem.', 'D': 'To liczby dwucyfrowe, w których cyfry różnią się o $3$ w dowolną stronę. Cyfra dziesiątek ma być większa.'},
  hint=['Wypisz takie liczby po kolei.', 'Najmniejsza to $30$, a największa $96$.'],
  rozwiazanie='$30,41,52,63,74,85,96$, czyli $7$ liczb.')

t('28', 'wybor', 1, 'I', 'XII.2', 'W tabeli zestawiono liczbę punktów uzyskanych przez $32$ uczniów pewnej klasy za rozwiązanie jednego z zadań testu z matematyki.\n\n| Liczba punktów | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |\n|---|---|---|---|---|---|---|\n| Liczba uczniów | $2$ | $2$ | $5$ | $6$ | $11$ | $6$ |\n\n' + WYB + '\n\nŚrednia arytmetyczna liczby punktów uzyskanych za rozwiązanie tego zadania przez uczniów tej klasy jest równa',
  opcje={'A': '$2{,}5$', 'B': '$3{,}25$', 'C': '$3{,}31$', 'D': '$4$'}, poprawna='B',
  bledy={'A': 'To średnia liczb $0,1,2,3,4,5$. Trzeba uwzględnić, ilu uczniów otrzymało każdy z wyników.', 'C': 'Sprawdź sumę punktów: $2+10+18+44+30=104$.', 'D': 'To najczęstszy wynik, czyli dominanta.'},
  hint=['Suma punktów całej klasy to suma iloczynów: liczba punktów razy liczba uczniów.', 'Podziel sumę $104$ przez liczbę uczniów.'],
  rozwiazanie='Suma punktów: $0\\cdot2+1\\cdot2+2\\cdot5+3\\cdot6+4\\cdot11+5\\cdot6=104$. Średnia: $\\frac{104}{32}=3{,}25$.')

t('29', 'otwarte', 2, 'III', 'XII.1', 'Dane są dwa zbiory: $C=\\{0,4,5,7,9\\}$ oraz $D=\\{1,2,3\\}$. Losujemy jedną liczbę ze zbioru $C$, a następnie losujemy jedną liczbę ze zbioru $D$.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że suma wylosowanych liczb będzie większa od $9$. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P(A)=\\frac4{15}$.'},
           {'pkt': 1, 'kryterium': 'Liczba wszystkich zdarzeń elementarnych $|\\Omega|=15$ (albo ich wypisanie, tabela, pełne drzewo), albo wszystkie zdarzenia sprzyjające i żadne niewłaściwe, albo $|A|=4$, albo sam wynik $\\frac4{15}$.'}],
  uwagi=['Same liczby $4$ lub $15$ bez wyjaśnienia ich znaczenia: $0$ pkt.'],
  odpowiedz='$P(A)=\\frac4{15}$',
  hint=['Ile jest wszystkich par (liczba ze zbioru $C$, liczba ze zbioru $D$)?', 'Sprawdź po kolei każdą liczbę ze zbioru $C$: ile trzeba do niej dodać, aby suma przekroczyła $9$?'],
  rozwiazanie='$|\\Omega|=5\\cdot3=15$. Suma jest większa od $9$ dla par $(7,3),(9,1),(9,2),(9,3)$, więc $|A|=4$ i $P(A)=\\frac4{15}$.')

t('30', 'otwarte', 3, 'III', 'XIII V.10', 'Suma dwóch nieujemnych liczb rzeczywistych $x$ oraz $y$ jest równa $12$.\n\n**Wyznacz $x$ oraz $y$, dla których wartość wyrażenia $2x^2+y^2$ jest najmniejsza. Oblicz tę najmniejszą wartość. Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wyniki: $x=4$, $y=8$, najmniejsza wartość $96$.'},
           {'pkt': 2, 'kryterium': 'Poprawny wzór funkcji jednej zmiennej, np. $f(x)=2x^2+(12-x)^2$, oraz obliczenie argumentu, dla którego wartość jest najmniejsza, albo samej najmniejszej wartości.'},
           {'pkt': 1, 'kryterium': 'Poprawny wzór funkcji jednej zmiennej, np. $f(x)=2x^2+(12-x)^2$ albo $f(y)=2(12-y)^2+y^2$.'}],
  uwagi=['Gdy obliczona pierwsza współrzędna wierzchołka leży poza przedziałem $[0,12]$: co najwyżej $1$ pkt.'],
  odpowiedz='$x=4$, $y=8$, najmniejsza wartość: $96$',
  hint=['Wyraź $y$ za pomocą $x$: $y=12-x$, i podstaw do wyrażenia.', 'Otrzymasz funkcję $f(x)=3x^2-24x+144$ dla $x\\in[0,12]$. Gdzie parabola ma wierzchołek?'],
  rozwiazanie='$y=12-x$, więc $f(x)=2x^2+(12-x)^2=3x^2-24x+144$ dla $x\\in[0,12]$. Wierzchołek: $x=\\frac{24}6=4\\in[0,12]$, ramiona w górę. $y=8$, najmniejsza wartość: $f(4)=32+64=96$.')

# ---------- kontrola rachunków ----------
near = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
assert sum(abs(x + 1) < 3 for x in range(-50, 50)) == 5 and near((4 / 25) ** -.5, 2.5) and all(((2 * n + 5) ** 2 + 3) % 4 == 0 for n in range(1, 99))
L4 = math.log2(16) + math.log2(9); V4 = dict(A=math.log2(25), B=2 * math.log2(5), C=math.log2(144), D=math.log(144, 4), E=4 + 2 * math.log2(3), F=2 * math.log(12, 4))
assert [k for k, v in V4.items() if near(v, L4)] == ['C', 'E']
assert all((Fr(3 * (6 - x), 17) <= 3) == (x >= -11) for x in range(-40, 40)) and [x for x in range(-9, 9) if x != -2 and x * (x + 5) * (2 - x) == 0] == [-5, 0, 2]
assert all(near(x ** 3 + 5 * x * x - 2 * x - 10, 0) for x in (-5, 2 ** .5, -2 ** .5)) and -2 + 2 == 0 and 2 * 1 - 3 == -1
T9 = {-6: -3, -4: -4, -2: 4, 0: 1, 2: 5, 4: 0, 6: 2}; assert max(T9.values()) == 5 and [k for k, v in T9.items() if v == 0] == [4]
assert near(math.tan(math.pi / 6), 3 ** .5 / 3) and near(math.sin(math.pi / 6), .5) and near(1.03 * 10 + 6.5, 16.8)
f12 = lambda x: Fr(1, 2) * (x - 1) ** 2 - 2; assert f12(-1) == f12(3) == 0 and f12(1) == -2
Sn = lambda n: n * n + 2 * n; assert Sn(3) - Sn(2) == 7 and 2 * 3 ** 3 == 54 and 9 - 4 == 4 - (2 * 2 - 5) and near(math.tan(math.acos(24 / 25)), 7 / 24)
assert Fr(20 - 8, 20) == Fr(3, 5) and 25 + 4 - 2 * 10 * Fr(3, 5) == 17 and (360 - 160) / 2 == 100
assert Fr(16, 8) == Fr(12, 6) and 16 + 8 == 24 and math.hypot(12, 16) == 20
A21, C21, B21, D21 = (2, 0), (16, 22), (6, 2), (12, 20)
assert Fr(1, 2) * 2 - 1 == 2 * 2 - 4 == 0 and Fr(1, 2) * 6 - 1 == 2 and 2 * 12 - 4 == 20 and all((P[i] + Q[i]) == 2 * (9, 11)[i] for P, Q in ((A21, C21), (B21, D21)) for i in (0, 1)) and (C21[0] - B21[0]) * 2 == C21[1] - B21[1]
assert 3 * 6 - 2 == 2 * 6 + 4 and (1 + 4) ** 2 + (3 - 7) ** 2 == 41 == (6 - 1) ** 2 + (-1 - 3) ** 2 and 2 * (6 * 8 + 6 * 10 + 8 * 10) == 376
assert near(6 / math.sin(math.pi / 6), 12) and sum(n // 10 == n % 10 + 3 for n in range(10, 100)) == 7
U = [2, 2, 5, 6, 11, 6]; assert sum(U) == 32 and Fr(sum(i * u for i, u in enumerate(U)), 32) == Fr(13, 4)
assert sum(c + d > 9 for c, d in product((0, 4, 5, 7, 9), (1, 2, 3))) == 4
f30 = lambda x: 2 * x * x + (12 - x) ** 2; assert min((f30(Fr(i, 10)), Fr(i, 10)) for i in range(121)) == (96, 4) and f30(0) == 144 and f30(12) == 288
assert sum(z['pkt'] for z in A.T) == 46

A.zapisz()
