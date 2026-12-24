#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza CKE PP maj 2023 → dopisywane do PP-2023-05.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from fractions import Fraction as Fr
from itertools import product
from statistics import median, mean
from wspolne import Blizniaki, luka, WYB, PF
from rysunki import Svg, Graph, GRID, SHADE, INK, arrow_defs, bar_chart

A = Blizniaki('PP-2023-05', 'matura PP, maj 2023', dop='matury PP, maj 2023')
tw = A.tw
Z = '**Zapisz obliczenia.**'


# ---------- rysunki ----------
def fig1():
    s = Svg(280, 56); y, a, b = 32, 70, 200
    s.add(arrow_defs()); s.add(f'<rect x="{a}" y="{y - 14}" width="{b - a}" height="14" fill="{SHADE}"/>'); s.line((a, y - 14), (b, y - 14), w=1.1)
    s.line((a, y - 14), (a, y), w=1.1); s.line((b, y - 14), (b, y), w=1.1)
    s.add(f'<line x1="8" y1="{y}" x2="266" y2="{y}" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/>')
    s.dot((a, y)); s.dot((b, y)); s.text((a, y + 18), '−4', italic=False); s.text((b, y + 18), '3', italic=False); s.text((262, y + 18), 'x')
    return s.svg()


def fig10():
    g = Graph(-5, 5, -4, 5, u=24, size=12); g.seg((-5, -4), (4, 5)); g.seg((-.5, 5), (4, -4))
    return g.svg()


def f12(x):
    """Funkcja z zadania 12."""
    return -1 - x if -5 <= x <= -2 else -2 if -2 < x <= 1 else 2 * (x - 1) if 1 < x <= 3 else 4 if 3 < x <= 6 else None


def fig12():
    g = Graph(-6, 7, -3, 5, u=22, size=12)
    g.seg((-5, 4), (-2, 1)); g.seg((-2, -2), (1, -2)); g.seg((1, 0), (3, 4)); g.seg((3, 4), (6, 4))
    for p, o in (((-5, 4), 0), ((-2, 1), 0), ((-2, -2), 1), ((1, -2), 0), ((1, 0), 1), ((6, 4), 0)): g.pt(p, bool(o))
    return g.svg()


def fig13():
    g = Graph(-2, 2, -2, 2, u=36, labels=False); g.el = [e for e in g.el if GRID not in e]
    g.seg((-.7, -1.65), (1.5, 1.65)); g.line((g.P(1, 0)[0], g.P(1, 0)[1] - 4), (g.P(1, 0)[0], g.P(1, 0)[1] + 4), w=1.2); g.line((g.P(0, 1)[0] - 4, g.P(0, 1)[1]), (g.P(0, 1)[0] + 4, g.P(0, 1)[1]), w=1.2)
    g.text((g.P(1, 0)[0], g.P(1, 0)[1] + 18), '1', italic=False); g.text((g.P(0, 1)[0] - 11, g.P(0, 1)[1] + 5), '1', italic=False); g.text((g.P(0, 0)[0] - 9, g.P(0, 0)[1] + 16), '0', italic=False)
    g.text(g.P(1.45, -1), 'y = f(x)', size=14)
    return g.svg()


def fig18():
    g = Graph(-4, 3, -1, 4, u=30, size=12, labels=False); O = g.P(0, 0)
    for i in (-3, -2, -1, 1, 2, 3): g.text((g.P(i, 0)[0], O[1] + 15), ('−' if i < 0 else '') + str(abs(i)), italic=False)
    for j in (1, 2, 3): g.text((O[0] + 6, g.P(0, j)[1] + 4), str(j), italic=False, anchor='start')
    g.angle(O, g.P(2, 0), g.P(-2, 3), r=22, fill='none', label='α', lr=12)
    g.seg((0, 0), (-Fr(8, 3), 4)); g.seg((0, 0), (3, 0)); g.pt((-2, 3))
    g.text((g.P(-2, 3)[0] - 38, g.P(-2, 3)[1] + 4), 'P = (−2, 3)', size=14); g.text((O[0] - 8, O[1] + 16), 'O')
    return g.svg()


def fig21():
    s = Svg(260, 260); c, r = (125, 130), 100
    P = lambda d: (c[0] + r * math.cos(math.radians(d)), c[1] - r * math.sin(math.radians(d)))
    A_, C, B = P(255), P(305), P(50)
    s.circle(c, r); s.angle(A_, c, C, r=26); s.angle(B, A_, C, r=44, label='25°', lr=58)
    s.poly([c, A_, C]); s.poly([A_, B, C], close=False); s.dot(c, r=2.4)
    s.text((A_[0] - 4, A_[1] + 18), 'A'); s.text((C[0] + 8, C[1] + 14), 'C'); s.text((B[0] + 9, B[1] - 5), 'B'); s.text((c[0] - 9, c[1] - 7), 'O')
    return s.svg()


def fig26():
    s = Svg(220, 200); L, R, Q, T = (14, 184), (138, 184), (192, 130), (68, 130)
    O = ((L[0] + Q[0]) / 2, (L[1] + Q[1]) / 2); E = ((R[0] + Q[0]) / 2, (R[1] + Q[1]) / 2); S = (O[0], O[1] - (E[0] - O[0]) * 3 ** .5)
    s.add(f'<polygon points="{O[0]},{O[1]} {E[0]},{E[1]} {S[0]},{S[1]}" fill="{SHADE}" stroke="none"/>')
    s.angle(E, O, S, r=26, fill='#fff', label='60°', lr=16)
    s.text(((S[0] + E[0]) / 2 - 7, (S[1] + E[1]) / 2 + 8), '8', italic=False)
    s.line(L, R); s.line(R, Q); s.line(Q, T, dash=True); s.line(T, L, dash=True); s.line(L, Q, dash=True, w=1); s.line(T, R, dash=True, w=1)
    for p in (L, R, Q): s.line(S, p)
    s.line(S, T, dash=True); s.line(S, O, dash=True); s.line(O, E, dash=True); s.line(S, E, dash=True, w=1.8)
    s.poly([(O[0] + 9, O[1]), (O[0] + 9, O[1] - 9), (O[0], O[1] - 9)], close=False, w=1)
    return s.svg()


# ---------- zadania ----------
tw('1', 1, 'Na osi liczbowej zaznaczono przedział.\n\n' + WYB + '\n\nZbiór zaznaczony na osi jest zbiorem wszystkich rozwiązań nierówności', rysunek=fig1(),
   opcje={'A': '$|x+0{,}5|\\le3{,}5$', 'B': '$|x-0{,}5|\\le3{,}5$', 'C': '$|x+0{,}5|\\ge3{,}5$', 'D': '$|x+3{,}5|\\le0{,}5$'}, poprawna='A',
   bledy={'B': 'Błąd znaku: odległość liczby $x$ od $-0{,}5$ to $|x-(-0{,}5)|=|x+0{,}5|$.', 'C': 'Znak $\\ge$ opisuje liczby leżące na zewnątrz odcinka, a zaznaczono te między końcami.', 'D': 'Zamienione liczby: środek przedziału to $-0{,}5$, a połowa jego długości to $3{,}5$.'},
   hint=['Znajdź środek zaznaczonego odcinka. Jak daleko od niego leżą oba końce?', 'Środkiem jest $\\tfrac{-4+3}2=-0{,}5$. Zapisz odległość liczby $x$ od tego środka i uważaj na znak.'],
   rozwiazanie='Środkiem przedziału $[-4,3]$ jest $\\tfrac{-4+3}2=-0{,}5$, a jego końce są odległe od środka o $3{,}5$. Zaznaczono liczby odległe od $-0{,}5$ co najwyżej o $3{,}5$, czyli rozwiązania nierówności $|x+0{,}5|\\le3{,}5$.')

tw('2', 1, WYB + '\n\nLiczba $\\sqrt[3]{-\\dfrac{2}{27}}\\cdot\\sqrt[3]{4}$ jest równa',
   opcje={'A': '$\\tfrac23$', 'B': '$\\left(-\\tfrac32\\right)$', 'C': '$\\left(-\\tfrac23\\right)$', 'D': '$\\tfrac32$'}, poprawna='C',
   bledy={'A': 'Zgubiony znak: sześcian liczby dodatniej jest dodatni, a pod pierwiastkiem jest $-\\tfrac8{27}$.', 'B': 'Odwrócony ułamek: $\\sqrt[3]8=2$ jest w liczniku, a $\\sqrt[3]{27}=3$ w mianowniku.', 'D': 'Odwrócony ułamek i zgubiony znak: $\\sqrt[3]{-\\tfrac8{27}}=-\\tfrac23$.'},
   hint=['Osobno żaden z pierwiastków nie jest liczbą wymierną. Co otrzymasz, gdy zapiszesz je razem?', 'Pod wspólnym pierwiastkiem stoi $-\\tfrac8{27}$. Sześcianem jakiej liczby jest ten ułamek?'],
   rozwiazanie='$\\sqrt[3]{-\\dfrac2{27}}\\cdot\\sqrt[3]4=\\sqrt[3]{-\\dfrac8{27}}=-\\dfrac23$, bo $\\left(-\\tfrac23\\right)^3=-\\tfrac8{27}$.')

tw('3', 2, '**Wykaż, że dla każdej liczby naturalnej $n\\ge1$ liczba $(2n+3)^2-1$ jest podzielna przez $8$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie: postać $4(n+1)(n+2)$ i uzasadnienie, że $(n+1)(n+2)$ jest liczbą parzystą; albo postać $(2n+2)(2n+4)$ i uwaga, że jedna z dwóch kolejnych liczb parzystych dzieli się przez $4$; albo pełne rozpatrzenie obu przypadków: $n$ parzyste i $n$ nieparzyste.'},
            {'pkt': 1, 'kryterium': 'Przekształcenie do postaci $4(n+1)(n+2)$, $4(n^2+3n+2)$ lub $(2n+2)(2n+4)$ albo poprawne rozpatrzenie jednego z przypadków: $n$ parzyste lub $n$ nieparzyste.'}],
   uwagi=['Sprawdzenie tezy tylko dla wybranych $n$ daje $0$ pkt.'], odpowiedz='dowód',
   hint=['Możesz zastosować wzór na różnicę kwadratów, bo $1=1^2$.', 'Dąż do postaci $4(n+1)(n+2)$. Co można powiedzieć o parzystości liczb $n+1$ i $n+2$?'],
   rozwiazanie='$(2n+3)^2-1=(2n+2)(2n+4)=4(n+1)(n+2)$. Jedna z dwóch kolejnych liczb naturalnych $n+1$, $n+2$ jest parzysta, więc $(n+1)(n+2)=2k$ dla pewnej liczby naturalnej $k$. Zatem $(2n+3)^2-1=8k$, czyli liczba ta jest podzielna przez $8$.')

tw('4', 1, WYB + '\n\nLiczba $\\log_432+\\log_42$ jest równa',
   opcje={'A': '$64$', 'B': '$3$', 'C': '$6$', 'D': '$4$'}, poprawna='B',
   bledy={'A': 'To iloczyn liczb logarytmowanych. Trzeba jeszcze obliczyć $\\log_464$.', 'C': 'To $\\log_264$; tutaj podstawą jest $4$.', 'D': 'To podstawa logarytmu. Szukamy wykładnika, do którego trzeba ją podnieść, aby otrzymać $64$.'},
   hint=['Oba logarytmy mają tę samą podstawę. Jak zapisać ich sumę jednym logarytmem?', 'Ile czwórek trzeba pomnożyć, aby otrzymać $64$?'], rozwiazanie='$\\log_432+\\log_42=\\log_4(32\\cdot2)=\\log_464=3$, bo $4^3=64$.')

tw('5', 1, WYB + '\n\nDla każdej liczby rzeczywistej $a$ wyrażenie $(3a+2)^2-(3a-2)^2$ jest równe',
   opcje={'A': '$0$', 'B': '$8$', 'C': '$24a$', 'D': '$18a^2+24a$'}, poprawna='C',
   bledy={'A': 'Pominięte podwojone iloczyny: $(3a+2)^2$ i $(3a-2)^2$ to różne wyrażenia.', 'B': 'Liczby $4$ się redukują: $4-4=0$.', 'D': 'Wyrazy $9a^2$ się redukują: po odjęciu nawiasu mają przeciwne znaki.'},
   hint=['Podnieś do kwadratu każdy nawias osobno.', 'Odejmujesz całe drugie wyrażenie, więc zmieniają się znaki wszystkich jego składników.'],
   rozwiazanie='$(3a+2)^2-(3a-2)^2=(9a^2+12a+4)-(9a^2-12a+4)=24a$.')

tw('6', 1, WYB + '\n\nZbiorem wszystkich rozwiązań nierówności $$-3(x-2)\\ge\\frac{x+5}2$$ jest przedział',
   opcje={'A': '$(-\\infty,-1]$', 'B': '$(-\\infty,1]$', 'C': '$[-1,\\infty)$', 'D': '$[1,\\infty)$'}, poprawna='B',
   bledy={'A': 'Błąd znaku: $-7:(-7)=1$.', 'C': 'Błąd znaku i zwrotu: z $-7x\\ge-7$ wynika $x\\le1$.', 'D': 'Przy dzieleniu przez liczbę ujemną zwrot nierówności się zmienia.'},
   hint=['Pozbądź się ułamka, mnożąc obie strony przez jego mianownik.', 'Po uporządkowaniu otrzymasz $-7x\\ge-7$. Co się dzieje ze znakiem nierówności przy dzieleniu przez $-7$?'],
   rozwiazanie='$-6(x-2)\\ge x+5$, $-6x+12\\ge x+5$, $-7x\\ge-7$, $x\\le1$. Zbiór rozwiązań: $(-\\infty,1]$.')

tw('7', 1, WYB + '\n\nJednym z rozwiązań równania $\\sqrt2\\left(x^2-3\\right)(x-5)=0$ jest liczba',
   opcje={'A': '$\\sqrt3$', 'B': '$\\sqrt2$', 'C': '$3$', 'D': '$(-5)$'}, poprawna='A',
   bledy={'B': 'Stały czynnik $\\sqrt2$ nie wpływa na rozwiązania równania.', 'C': 'Z równania $x^2-3=0$ wynika $x^2=3$, a $3^2=9$.', 'D': 'Czynnik $x-5$ zeruje się dla $x=5$, a nie dla $x=-5$.'},
   hint=['Który z trzech czynników nigdy nie jest równy zero?', 'Przyrównaj do zera pozostałe dwa czynniki i porównaj rozwiązania z odpowiedziami.'],
   rozwiazanie='$\\sqrt2\\ne0$, więc $x^2-3=0$ lub $x-5=0$. Rozwiązania: $\\sqrt3$, $-\\sqrt3$, $5$. Spośród podanych liczb jest to $\\sqrt3$.')

tw('8', 1, WYB + '\n\nRównanie $\\dfrac{(x-2)^2(x+3)}{(x-2)(x-5)}=0$ w zbiorze liczb rzeczywistych',
   opcje={'A': 'nie ma rozwiązania.', 'B': 'ma dokładnie jedno rozwiązanie: $2$.', 'C': 'ma dokładnie jedno rozwiązanie: $-3$.', 'D': 'ma dokładnie dwa rozwiązania: $2$ oraz $-3$.'}, poprawna='C',
   bledy={'A': 'Dla $x=-3$ licznik jest równy zero, a mianownik nie: $(-5)\\cdot(-8)=40$.', 'B': 'Dla $x=2$ mianownik jest równy zero, więc wyrażenie nie ma sensu.', 'D': 'Liczba $2$ zeruje także mianownik, więc nie należy do dziedziny.'},
   hint=['Wypisz liczby, które trzeba wykluczyć z dziedziny, zanim cokolwiek skrócisz.', 'Znajdź miejsca zerowe licznika. Które z nich pozostają po uwzględnieniu dziedziny?'],
   rozwiazanie='Dziedzina: $x\\ne2$ i $x\\ne5$. Licznik zeruje się dla $x=2$ i $x=-3$, ale $2$ nie należy do dziedziny. Jedynym rozwiązaniem jest $-3$.')

tw('9', 3, '**Rozwiąż równanie** $$2x^3-3x^2-18x+27=0$$ ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-3$, $\\tfrac32$, $3$.'},
            {'pkt': 2, 'kryterium': 'Postać $(2x-3)(x^2-9)=0$ i rozwiązanie jednego z równań: $x=\\tfrac32$ albo $x=\\pm3$; albo rozkład na czynniki liniowe; albo jeden pierwiastek i poprawne dzielenie przez dwumian.'},
            {'pkt': 1, 'kryterium': 'Zapis lewej strony jako iloczynu, np. $(2x-3)(x^2-9)$, albo jedno poprawne rozwiązanie.'}],
   uwagi=['Podanie zbioru rozwiązań w postaci przedziału (jak dla nierówności) kosztuje $1$ pkt.'], odpowiedz='$x=-3$, $x=\\tfrac32$, $x=3$',
   hint=['Podziel cztery wyrazy na dwie pary i z każdej wyłącz to, co wspólne.', 'W obu parach powinien pojawić się nawias $2x-3$. Z drugiej pary wyłącz $-9$.'],
   rozwiazanie='$x^2(2x-3)-9(2x-3)=0$, $(2x-3)(x^2-9)=0$. Stąd $2x-3=0$ lub $x^2=9$, czyli $x=\\tfrac32$, $x=3$ lub $x=-3$.')

UK = lambda a, b: '$\\begin{cases}y=' + a + '\\\\ y=' + b + '\\end{cases}$'
tw('10', 1, 'Na rysunku przedstawiono interpretację geometryczną w kartezjańskim układzie współrzędnych $(x,y)$ jednego z niżej zapisanych układów równań A–D.\n\n' + WYB + '\n\nUkładem równań, którego interpretację geometryczną przedstawiono na rysunku, jest', rysunek=fig10(),
   opcje={'A': UK('-x+1', '2x+4'), 'B': UK('x+1', '2x+4'), 'C': UK('-x+1', '-2x+4'), 'D': UK('x+1', '-2x+4')}, poprawna='D',
   bledy={'A': 'Przez punkt $(0,1)$ przechodzi na rysunku prosta, która się wznosi, a przez $(0,4)$ prosta, która opada. Tutaj jest odwrotnie.', 'B': 'Obie te proste się wznoszą, a na rysunku jedna z prostych opada.', 'C': 'Obie te proste opadają, a na rysunku jedna z prostych się wznosi.'},
   hint=['Wszystkie układy mają te same wyrazy wolne. Czym się różnią?', 'Sprawdź, która z prostych się wznosi: ta przechodząca przez $(0,1)$ czy ta przez $(0,4)$.'],
   rozwiazanie='Prosta wznosząca się przechodzi przez $(0,1)$ i $(1,2)$: $y=x+1$. Prosta opadająca przechodzi przez $(0,4)$ i $(1,2)$: $y=-2x+4$. To układ D, a jego rozwiązaniem jest $x=1$, $y=2$.')

UL = lambda a, b: '$\\begin{cases}' + a + '\\\\ ' + b + '\\end{cases}$'
tw('11', 2, 'Dany jest prostokąt o bokach długości $a$ i $b$, gdzie $a>b$. Obwód tego prostokąta jest równy $48$. Jeden z boków prostokąta jest $3$ razy dłuższy od drugiego.\n\n**Uzupełnij zdanie. Wybierz dwie właściwe odpowiedzi spośród oznaczonych literami A–F.**\n\nZależności między długościami boków tego prostokąta zapisano w układach równań oznaczonych literami: … oraz … .\n\n| | |\n|---|---|\n| A. ' + UL('a+b=48', 'a=3b') + ' | B. ' + UL('2a+2b=48', 'a=3b') + ' |\n| C. ' + UL('2ab=48', 'a=3b') + ' | D. ' + UL('2(a+b)=48', 'a-3b=0') + ' |\n| E. ' + UL('2a+2b=48', 'a=b+3') + ' | F. ' + UL('2(a+b)=48', 'b=3a') + ' |',
   luki=[luka('Pierwsza litera:', 'B', 'B', 'b', 'D', 'd'), luka('Druga litera:', 'D', 'D', 'd', 'B', 'b')],
   schemat=[{'pkt': 2, 'kryterium': 'Dwie odpowiedzi, obie poprawne: B i D.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}], uwagi=['Kolejność liter nie ma znaczenia; wpisz dwie różne litery.'],
   bledy_luk={str(i): {'A': 'Suma $a+b$ to połowa obwodu, czyli $24$.', 'C': 'Obwód to suma długości boków $2a+2b$, a nie iloczyn $2ab$.', 'E': 'Równanie $a=b+3$ oznacza „o $3$ dłuższy”, a bok jest $3$ razy dłuższy.', 'F': 'Z równania $b=3a$ wynika, że dłuższy jest bok $b$, a z treści $a>b$.'} for i in (1, 2)},
   hint=['Który bok jest dłuższy: $a$ czy $b$? Zapisz zdanie „$3$ razy dłuższy” jako równanie.', 'To samo równanie można zapisać na różne sposoby. Sprawdź, czy $a-3b=0$ mówi to samo co $a=3b$.'],
   rozwiazanie='Obwód: $2a+2b=48$, czyli $2(a+b)=48$. Dłuższy bok $a$ jest $3$ razy dłuższy od $b$: $a=3b$, czyli $a-3b=0$. Oba warunki zapisano w układach B oraz D.')

W12 = 'W kartezjańskim układzie współrzędnych $(x,y)$ narysowano wykres funkcji $y=f(x)$ (zobacz rysunek).'
tw('12.1', 1, WYB + '\n\nDziedziną funkcji $f$ jest zbiór', wstep=W12, rysunek=fig12(),
   opcje={'A': '$(-5,6)$', 'B': '$[-2,4]$', 'C': '$[-5,6]$', 'D': '$(-2,6]$'}, poprawna='C',
   bledy={'A': 'Kropki na obu końcach wykresu są zamalowane, więc liczby $-5$ i $6$ należą do dziedziny.', 'B': 'To zakres wartości na osi $Oy$ (od $-2$ do $4$); dziedzinę odczytujemy z osi $Ox$.', 'D': 'Do wykresu należy też odcinek nad przedziałem $[-5,-2]$.'},
   hint=['Od którego do którego argumentu rozciąga się cały wykres?', 'W miejscach przerw, dla $x=-2$ i $x=1$, sprawdź, czy choć jedna z dwóch kropek jest zamalowana.'],
   rozwiazanie='Wykres zaczyna się w $x=-5$ i kończy w $x=6$ (obie kropki zamalowane). W punktach $x=-2$ i $x=1$ funkcja też jest określona: $f(-2)=1$, $f(1)=-2$. Dziedziną jest $[-5,6]$.')

tw('12.2', 1, WYB + '\n\nNajmniejsza wartość funkcji $f$ w przedziale $[1,6]$ jest równa', wstep=W12, rysunek=fig12(),
   opcje={'A': '$(-2)$', 'B': '$0$', 'C': '$1$', 'D': '$4$'}, poprawna='A',
   bledy={'B': 'Kropka $(1,0)$ jest pusta. Dla $x=1$ funkcja ma wartość $-2$.', 'C': 'Liczba $1$ jest argumentem, a nie wartością. Odczytaj $f(1)$.', 'D': 'To największa wartość funkcji w tym przedziale.'},
   hint=['Liczba $1$ należy do przedziału $[1,6]$. Która z dwóch kropek nad i pod tym argumentem jest zamalowana?', 'Porównaj $f(1)$ z wartościami dla argumentów większych od $1$.'],
   rozwiazanie='$f(1)=-2$, bo zamalowana jest kropka $(1,-2)$. Dla $x\\in(1,6]$ wartości funkcji są dodatnie. Najmniejszą wartością w przedziale $[1,6]$ jest więc $-2$.')

tw('12.3', 1, WYB + '\n\nFunkcja $f$ jest rosnąca w zbiorze', wstep=W12, rysunek=fig12(),
   opcje={'A': '$[-5,-2]$', 'B': '$(1,3]$', 'C': '$(-2,1]$', 'D': '$[3,6]$'}, poprawna='B',
   bledy={'A': 'W tym przedziale wykres opada, więc funkcja jest malejąca.', 'C': 'W tym przedziale funkcja jest stała: $f(x)=-2$.', 'D': 'W tym przedziale funkcja jest stała: $f(x)=4$.'},
   hint=['Prześledź wykres od lewej do prawej. Na którym fragmencie wartości rosną?', 'Dwa fragmenty wykresu są poziome, a jeden opada. Zostaje jeden.'],
   rozwiazanie='Wykres wznosi się tylko nad przedziałem $(1,3]$: dochodzi do punktu $(3,4)$.')

tw('13', 1, 'Funkcja liniowa $f$ jest określona wzorem $f(x)=ax+b$, gdzie $a$ i $b$ są pewnymi liczbami rzeczywistymi. Na rysunku przedstawiono fragment wykresu funkcji $f$ w kartezjańskim układzie współrzędnych $(x,y)$.\n\n' + WYB + '\n\nLiczba $a$ oraz liczba $b$ we wzorze funkcji $f$ spełniają warunki:', rysunek=fig13(),
   opcje={'A': '$a>0$ i $b>0$', 'B': '$a>0$ i $b<0$', 'C': '$a<0$ i $b>0$', 'D': '$a<0$ i $b<0$'}, poprawna='B',
   bledy={'A': 'Prosta przecina oś $Oy$ poniżej zera, więc $b<0$.', 'C': 'Prosta się wznosi, więc $a>0$, a oś $Oy$ przecina poniżej zera, więc $b<0$.', 'D': 'Prosta się wznosi, więc współczynnik $a$ jest dodatni.'},
   hint=['Czy wartości funkcji rosną, gdy rośnie $x$? Co to mówi o liczbie $a$?', 'Znajdź punkt wykresu na osi $Oy$. Jego druga współrzędna to $b$.'],
   rozwiazanie='Prosta się wznosi, więc funkcja jest rosnąca i $a>0$. Punkt przecięcia z osią $Oy$, czyli $(0,b)$, leży poniżej osi $Ox$, więc $b<0$.')

tw('14', 1, 'Jednym z miejsc zerowych funkcji kwadratowej $f$ jest liczba $7$. Pierwsza współrzędna wierzchołka paraboli, będącej wykresem funkcji $f$, jest równa $2$.\n\n' + WYB + '\n\nDrugim miejscem zerowym funkcji $f$ jest liczba',
   opcje={'A': '$12$', 'B': '$4{,}5$', 'C': '$(-3)$', 'D': '$(-5)$'}, poprawna='C',
   bledy={'A': 'Odległość $5$ odmierzona od $7$ w prawo; trzeba ją odmierzyć od $2$ w lewo.', 'B': 'To średnia liczb $2$ i $7$. Średnią miejsc zerowych ma być liczba $2$.', 'D': 'To różnica $2-7$. Od liczby $2$ trzeba odjąć odległość, czyli $5$.'},
   hint=['Gdzie leży oś symetrii tej paraboli? Jak względem niej są położone miejsca zerowe?', 'Oblicz odległość liczby $7$ od $2$ i odłóż ją po drugiej stronie osi.'],
   rozwiazanie='Osią symetrii paraboli jest prosta $x=2$. Liczba $7$ jest odległa od $2$ o $5$, więc drugie miejsce zerowe to $2-5=-3$. Sprawdzenie: $\\tfrac{-3+7}2=2$.')

tw('15', 1, 'Ciąg $(a_n)$ jest określony wzorem $a_n=3^n\\cdot(n-1)$ dla każdej liczby naturalnej $n\\ge1$.\n\n' + WYB + '\n\nWyraz $a_3$ jest równy',
   opcje={'A': '$108$', 'B': '$81$', 'C': '$54$', 'D': '$18$'}, poprawna='C',
   bledy={'A': 'To $27\\cdot4$; drugi czynnik to $n-1=2$, a nie $n+1$.', 'B': 'To $3^3\\cdot3$; drugi czynnik to $n-1=2$.', 'D': 'To $3\\cdot3\\cdot2$, a $3^3=27$.'},
   hint=['W ilu miejscach wzoru występuje $n$? W każdym wpisz $3$.', 'Najpierw oblicz potęgę, potem nawias, a na końcu iloczyn.'], rozwiazanie='$a_3=3^3\\cdot(3-1)=27\\cdot2=54$.')

tw('16', 1, 'Trzywyrazowy ciąg $(32,\\ 8,\\ a+3)$ jest geometryczny.\n\n' + WYB + '\n\nLiczba $a$ jest równa',
   opcje={'A': '$(-1)$', 'B': '$2$', 'C': '$5$', 'D': '$(-19)$'}, poprawna='A',
   bledy={'B': 'To trzeci wyraz ciągu, czyli $a+3$, a nie $a$.', 'C': 'Zamiast odjąć $3$, dodano je: z $a+3=2$ wynika $a=-1$.', 'D': 'Tak wychodzi dla ciągu arytmetycznego o różnicy $-24$. Ten ciąg jest geometryczny.'},
   hint=['Przez jaką liczbę mnożymy $32$, aby otrzymać $8$?', 'Pomnóż $8$ przez ten sam iloraz i przyrównaj wynik do $a+3$.'], rozwiazanie='$q=\\tfrac8{32}=\\tfrac14$, więc trzeci wyraz jest równy $2$: $a+3=2$, $a=-1$.')

tw('17', 2, 'Pani Hanna oszczędzała przez szesnaście miesięcy i odłożyła łącznie $7400$ zł. Każda kolejna miesięczna wpłata była większa od poprzedniej o $25$ zł.\n\n**Oblicz kwotę pierwszej wpłaty. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: pierwsza wpłata to $275$ zł.'},
            {'pkt': 1, 'kryterium': 'Równanie z niewiadomą pierwszą wpłatą, np. $\\tfrac{2a_1+15\\cdot25}2\\cdot16=7400$, albo zależność między pierwszą i ostatnią wpłatą, np. $a_{16}=a_1+15\\cdot25$.'}],
   uwagi=['Pomylenie ciągu arytmetycznego z geometrycznym daje $0$ pkt.', 'Potraktowanie kwoty $7400$ zł jako jednej z wpłat daje $0$ pkt.', 'Sam wynik $275$ zł, bez obliczeń, daje $1$ pkt.'], odpowiedz='$275$ zł',
   hint=['Jaki ciąg tworzą wpłaty i czym w tym ciągu jest kwota $7400$ zł?', 'Zapisz wzór na sumę szesnastu wyrazów. Jedyną niewiadomą jest w nim $a_1$.'],
   rozwiazanie='Wpłaty tworzą ciąg arytmetyczny: $r=25$, $S_{16}=7400$. $\\dfrac{2a_1+15\\cdot25}2\\cdot16=7400$, $(2a_1+375)\\cdot8=7400$, $2a_1+375=925$, $a_1=275$. Pierwsza wpłata była równa $275$ zł.')

tw('18', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ zaznaczono kąt $\\alpha$ o wierzchołku w punkcie $O=(0,0)$. Jedno z ramion tego kąta pokrywa się z dodatnią półosią $Ox$, a drugie przechodzi przez punkt $P=(-2,3)$ (zobacz rysunek).\n\n' + WYB + '\n\nTangens kąta $\\alpha$ jest równy', rysunek=fig18(),
   opcje={'A': '$\\tfrac3{\\sqrt{13}}$', 'B': '$\\left(-\\tfrac32\\right)$', 'C': '$\\left(-\\tfrac23\\right)$', 'D': '$\\left(-\\tfrac2{\\sqrt{13}}\\right)$'}, poprawna='B',
   bledy={'A': 'To sinus kąta $\\alpha$: druga współrzędna podzielona przez odległość $|OP|=\\sqrt{13}$.', 'C': 'Odwrócony iloraz: tangens to $\\tfrac yx$, a nie $\\tfrac xy$.', 'D': 'To cosinus kąta $\\alpha$: pierwsza współrzędna podzielona przez $|OP|=\\sqrt{13}$.'},
   hint=['Tangens kąta można odczytać ze współrzędnych punktu na jego ramieniu. Którą współrzędną dzielimy przez którą?', 'Do obliczenia tangensa nie potrzeba odległości $|OP|$. Wystarczą liczby $3$ i $-2$.'],
   rozwiazanie='$\\operatorname{tg}\\alpha=\\dfrac yx=\\dfrac3{-2}=-\\dfrac32$. Znak się zgadza: tangens kąta rozwartego jest ujemny.')

tw('19', 1, WYB + '\n\nDla każdego kąta ostrego $\\alpha$ wyrażenie $\\sin^2\\alpha-\\sin^4\\alpha$ jest równe',
   opcje={'A': '$\\cos^2\\alpha$', 'B': '$-\\sin^2\\alpha$', 'C': '$\\sin^4\\alpha\\cdot\\cos^2\\alpha$', 'D': '$\\sin^2\\alpha\\cdot\\cos^2\\alpha$'}, poprawna='D',
   bledy={'A': 'To tylko wyrażenie z nawiasu: $1-\\sin^2\\alpha$. Przed nawiasem stoi jeszcze $\\sin^2\\alpha$.', 'B': 'Przy odejmowaniu potęg nie odejmuje się wykładników. Wyłącz wspólny czynnik przed nawias.', 'C': 'Wspólnym czynnikiem jest $\\sin^2\\alpha$, bo tylko tyle jest w pierwszym składniku.'},
   hint=['Zapisz $\\sin^4\\alpha$ jako $\\sin^2\\alpha\\cdot\\sin^2\\alpha$. Co można wyłączyć przed nawias?', 'W nawiasie zostaje $1-\\sin^2\\alpha$. Zamień tę różnicę, korzystając z jedynki trygonometrycznej.'],
   rozwiazanie='$\\sin^2\\alpha-\\sin^4\\alpha=\\sin^2\\alpha\\left(1-\\sin^2\\alpha\\right)=\\sin^2\\alpha\\cdot\\cos^2\\alpha$.')

tw('20', 1, 'W rombie o boku długości $4\\sqrt3$ kąt rozwarty ma miarę $120^\\circ$.\n\n' + WYB + '\n\nIloczyn długości przekątnych tego rombu jest równy',
   opcje={'A': '$48\\sqrt3$', 'B': '$24\\sqrt3$', 'C': '$48$', 'D': '$96\\sqrt3$'}, poprawna='A',
   bledy={'B': 'To pole rombu. Iloczyn przekątnych jest dwa razy większy.', 'C': 'Tak wychodzi dla sinusa równego $\\tfrac12$, a $\\sin120^\\circ=\\tfrac{\\sqrt3}2$.', 'D': 'Pole rombu to $24\\sqrt3$, a iloczyn przekątnych jest od niego większy dwa razy, nie cztery.'},
   hint=['Zapisz dwa różne wzory na pole rombu: jeden z bokiem i kątem, drugi z przekątnymi.', 'Oblicz pole z boku i kąta: $(4\\sqrt3)^2=48$, a $\\sin120^\\circ=\\sin60^\\circ$. Potem skorzystaj z drugiego wzoru.'],
   rozwiazanie='$P=(4\\sqrt3)^2\\cdot\\sin120^\\circ=48\\cdot\\tfrac{\\sqrt3}2=24\\sqrt3$. Z drugiej strony $P=\\tfrac12d_1d_2$, więc $d_1d_2=2\\cdot24\\sqrt3=48\\sqrt3$.')

tw('21', 1, 'Punkty $A$, $B$, $C$ leżą na okręgu o środku w punkcie $O$. Kąt ostry $ABC$ ma miarę $25^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta $OAC$ jest równa', rysunek=fig21(),
   opcje={'A': '$25^\\circ$', 'B': '$50^\\circ$', 'C': '$65^\\circ$', 'D': '$130^\\circ$'}, poprawna='C',
   bledy={'A': 'To miara kąta wpisanego $ABC$. Kąt $OAC$ jest kątem przy podstawie trójkąta równoramiennego $AOC$.', 'B': 'To miara kąta środkowego $AOC$.', 'D': 'To suma kątów $OAC$ i $OCA$. Są one równe, więc każdy ma połowę tej miary.'},
   hint=['Jaką miarę ma kąt środkowy oparty na tym samym łuku co kąt $ABC$?', 'Odcinki $OA$ i $OC$ są promieniami. Jaki jest trójkąt $AOC$ i jakie ma kąty przy podstawie?'],
   rozwiazanie='Kąt środkowy oparty na tym samym łuku: $|\\sphericalangle AOC|=2\\cdot25^\\circ=50^\\circ$. $|OA|=|OC|$, więc $|\\sphericalangle OAC|=\\tfrac{180^\\circ-50^\\circ}2=65^\\circ$.')

tw('22', 2, 'Trójkąty prostokątne $T_1$ i $T_2$ są podobne. Przyprostokątne trójkąta $T_1$ mają długości $8$ i $15$. Przeciwprostokątna trójkąta $T_2$ ma długość $51$.\n\n**Oblicz pole trójkąta $T_2$. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P_2=540$.'},
            {'pkt': 1, 'kryterium': 'Skala podobieństwa $k=3$ albo długości przyprostokątnych trójkąta $T_2$: $24$ i $45$, albo równanie pozwalające je obliczyć, np. $(8x)^2+(15x)^2=51^2$.'}], odpowiedz='$540$',
   hint=['Aby porównać trójkąty, potrzebujesz odpowiadających sobie boków. Którego boku trójkąta $T_1$ brakuje?', 'Podziel przeciwprostokątne i pomnóż przyprostokątne trójkąta $T_1$ przez otrzymaną skalę.'],
   rozwiazanie='Przeciwprostokątna $T_1$: $\\sqrt{8^2+15^2}=17$. Skala podobieństwa: $k=\\tfrac{51}{17}=3$. Przyprostokątne $T_2$: $24$ i $45$, więc $P_2=\\tfrac12\\cdot24\\cdot45=540$.')

tw('23', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ dane są proste $k$ oraz $l$ o równaniach $$k\\colon\\ y=\\frac12x+2\\qquad l\\colon\\ y=2x-4$$\n\n**Dokończ zdanie. Wybierz odpowiedź A albo B oraz odpowiedź 1., 2. albo 3.**\n\nProste $k$ oraz $l$ … i przecinają się w punkcie $P$ o współrzędnych … .\n\n| | |\n|---|---|\n| **A.** są prostopadłe | **1.** $(4,4)$ |\n| **B.** nie są prostopadłe | **2.** $(-4,0)$ |\n| | **3.** $(3,2)$ |',
   luki=[luka('Litera (A albo B):', 'B', 'B', 'b'), luka('Numer (1, 2 albo 3):', '1', '1', '1.')], schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: B1.'}],
   bledy_luk={'1': {'A': 'Iloczyn współczynników kierunkowych: $\\tfrac12\\cdot2=1$, a dla prostych prostopadłych powinien być równy $-1$.'},
              '2': {'2': 'Punkt $(-4,0)$ leży na prostej $k$, ale nie na $l$: $2\\cdot(-4)-4=-12$.', '3': 'Punkt $(3,2)$ leży na prostej $l$, ale nie na $k$: $\\tfrac12\\cdot3+2=3{,}5$.'}},
   hint=['Czy iloczyn współczynników kierunkowych jest równy $-1$?', 'Każdy z trzech punktów możesz sprawdzić przez podstawienie. Musi spełniać oba równania.'],
   rozwiazanie='$\\tfrac12\\cdot2=1\\ne-1$, więc proste nie są prostopadłe. $\\tfrac12x+2=2x-4\\Rightarrow x+4=4x-8\\Rightarrow x=4$, $y=4$. Odpowiedź B1.')

tw('24', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ dana jest prosta $k$ o równaniu $y=\\dfrac34x-1$.\n\n' + WYB + '\n\nProsta o równaniu $y=ax+b$ jest równoległa do prostej $k$ i przechodzi przez punkt $P=(4,-2)$, gdy', szerokie=1,
   opcje={'A': '$a=\\tfrac34$ i $b=-5$.', 'B': '$a=\\tfrac34$ i $b=1$.', 'C': '$a=-\\tfrac43$ i $b=\\tfrac{10}3$.', 'D': '$a=\\tfrac34$ i $b=-1$.'}, poprawna='A',
   bledy={'B': 'Błąd znaku: $-2=\\tfrac34\\cdot4+b=3+b$, więc $b=-5$.', 'C': 'To prosta prostopadła do $k$ przechodząca przez punkt $P$.', 'D': 'To prosta $k$. Punkt $P$ na niej nie leży: $\\tfrac34\\cdot4-1=2$.'},
   hint=['Który współczynnik mają wspólny proste równoległe?', 'Wyraz wolny wyznaczysz z tego, że punkt $P$ spełnia równanie szukanej prostej.'],
   rozwiazanie='Prosta równoległa do $k$ ma współczynnik $a=\\tfrac34$. Punkt $P=(4,-2)$ leży na niej, więc $-2=3+b$ i $b=-5$.')

tw('25', 1, 'Dany jest graniastosłup prawidłowy czworokątny, w którym krawędź podstawy ma długość $10$. Przekątna graniastosłupa jest nachylona do płaszczyzny podstawy pod kątem $\\alpha$ takim, że $\\cos\\alpha=\\dfrac{\\sqrt2}5$.\n\n' + WYB + '\n\nDługość przekątnej tego graniastosłupa jest równa',
   opcje={'A': '$4$', 'B': '$10\\sqrt2$', 'C': '$25\\sqrt2$', 'D': '$50$'}, poprawna='D',
   bledy={'A': 'Przekątna podstawy pomnożona przez cosinus zamiast podzielona: $10\\sqrt2\\cdot\\tfrac{\\sqrt2}5=4$.', 'B': 'To przekątna podstawy; przekątna graniastosłupa jest od niej dłuższa.', 'C': 'Zamiast przekątnej podstawy wzięto jej krawędź: $10:\\tfrac{\\sqrt2}5=25\\sqrt2$.'},
   hint=['Kąt $\\alpha$ leży między przekątną graniastosłupa a jej rzutem na podstawę. Czym jest ten rzut?', 'Cosinus to iloraz przekątnej podstawy i przekątnej graniastosłupa. Wyznacz z tej równości szukaną długość.'],
   rozwiazanie='Podstawą jest kwadrat o boku $10$, więc jego przekątna ma długość $10\\sqrt2$. W trójkącie prostokątnym $\\cos\\alpha=\\dfrac{10\\sqrt2}d=\\dfrac{\\sqrt2}5$, zatem $d=50$.')

tw('26', 4, 'Dany jest ostrosłup prawidłowy czworokątny. Wysokość ściany bocznej tego ostrosłupa jest nachylona do płaszczyzny podstawy pod kątem $60^\\circ$ i ma długość równą $8$ (zobacz rysunek).\n\n**Oblicz objętość i pole powierzchni całkowitej tego ostrosłupa. Zapisz obliczenia.**', rysunek=fig26(),
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i oba wyniki: $V=\\tfrac{256\\sqrt3}3$ oraz $P_c=192$.'}, {'pkt': 3, 'kryterium': 'Objętość $V=\\tfrac{256\\sqrt3}3$ albo pole $P_c=192$ razem z wysokością $H=4\\sqrt3$.'},
            {'pkt': 2, 'kryterium': 'Krawędź podstawy $a=8$ oraz wysokość ostrosłupa $H=4\\sqrt3$; albo samo pole $P_c=192$.'}, {'pkt': 1, 'kryterium': 'Krawędź podstawy $a=8$ albo wysokość ostrosłupa $H=4\\sqrt3$.'}],
   uwagi=['Przyjęcie bez uzasadnienia, że ściana boczna jest trójkątem równobocznym, daje $0$ pkt.'], odpowiedz='$V=\\tfrac{256\\sqrt3}3$, $P_c=192$',
   hint=['Przyjrzyj się zacieniowanemu trójkątowi. Czym w ostrosłupie są jego przyprostokątne?', 'Przyprostokątne to $H=8\\sin60^\\circ$ i $\\tfrac a2=8\\cos60^\\circ$. Pole całkowite składa się z kwadratu i czterech trójkątów o wysokości $8$.'],
   rozwiazanie='$H=8\\sin60^\\circ=4\\sqrt3$, $\\tfrac a2=8\\cos60^\\circ=4$, więc $a=8$. $P_p=a^2=64$. $V=\\tfrac13\\cdot64\\cdot4\\sqrt3=\\tfrac{256\\sqrt3}3$. $P_b=4\\cdot\\tfrac12\\cdot8\\cdot8=128$. $P_c=64+128=192$.')

tw('27', 1, 'W pewnym ostrosłupie prawidłowym stosunek liczby $W$ wszystkich wierzchołków do liczby $K$ wszystkich krawędzi jest równy $\\dfrac WK=\\dfrac47$.\n\n' + WYB + '\n\nPodstawą tego ostrosłupa jest',
   opcje={'A': 'pięciokąt foremny.', 'B': 'sześciokąt foremny.', 'C': 'siedmiokąt foremny.', 'D': 'ośmiokąt foremny.'}, poprawna='C',
   bledy={'A': 'Dla pięciokąta $W=6$, $K=10$, a $\\tfrac6{10}\\ne\\tfrac47$.', 'B': 'Dla sześciokąta $W=7$, $K=12$, a $\\tfrac7{12}\\ne\\tfrac47$.', 'D': 'Dla ośmiokąta $W=9$, $K=16$, a $\\tfrac9{16}\\ne\\tfrac47$.'},
   hint=['Policz wierzchołki i krawędzie dla jednego z podanych wielokątów. Jaką widzisz regułę?', 'Dla $n$-kąta w podstawie są $n+1$ wierzchołki oraz $2n$ krawędzi. Ułóż równanie.'],
   rozwiazanie='Dla ostrosłupa o podstawie $n$-kąta $W=n+1$, $K=2n$. $\\dfrac{n+1}{2n}=\\dfrac47\\Rightarrow7n+7=8n\\Rightarrow n=7$. Podstawą jest siedmiokąt foremny.')

tw('28', 1, WYB + '\n\nWszystkich liczb naturalnych sześciocyfrowych, w których zapisie dziesiętnym występują tylko cyfry $0$, $2$, $4$, $8$ (np. $240\\,084$, $222\\,222$), jest',
   opcje={'A': '$3\\cdot4^5$', 'B': '$4^6$', 'C': '$3\\cdot5^4$', 'D': '$6^4$'}, poprawna='A',
   bledy={'B': 'Policzone też zapisy zaczynające się od $0$, a one nie są liczbami sześciocyfrowymi.', 'C': 'Zamieniona podstawa z wykładnikiem: na każdym z pięciu ostatnich miejsc są $4$ możliwości, więc mnożymy $4\\cdot4\\cdot4\\cdot4\\cdot4=4^5$.', 'D': 'Zamienione role liczb, a do tego pierwszą cyfrą nie może być $0$.'},
   hint=['Wyobraź sobie sześć miejsc na cyfry. Na którym miejscu wybór jest mniejszy?', 'Pomnóż liczbę możliwości na pierwszym miejscu przez liczby możliwości na pięciu pozostałych.'],
   rozwiazanie='Pierwszą cyfrą może być $2$, $4$ albo $8$ (3 możliwości), a każdą z pięciu pozostałych: $0$, $2$, $4$ albo $8$ (4 możliwości). Razem $3\\cdot4^5=3072$.')

SK, CE = [2, 5, 3, 6, 4], ['3,40', '3,80', '4,00', '4,20', '4,50']
tw('29', 2, 'Na diagramie poniżej przedstawiono ceny jabłek w dwudziestu wybranych sklepach.\n\n**Uzupełnij zdania.** Wpisz przy każdym z nich właściwą odpowiedź, wybraną spośród oznaczonych literami A–E.\n\nA.\u00a0$3{,}98$\u00a0zł · B.\u00a0$4{,}00$\u00a0zł · C.\u00a0$4{,}05$\u00a0zł · D.\u00a0$4{,}10$\u00a0zł · E.\u00a0$4{,}20$\u00a0zł', rysunek=bar_chart(SK, CE, 7, 'cena za 1 kg jabłek (w zł)', 'liczba|sklepów'),
   luki=[luka('Mediana ceny kilograma jabłek w tych wybranych sklepach jest równa', 'D', 'D', 'd'), luka('Średnia cena kilograma jabłek w tych wybranych sklepach jest równa', 'C', 'C', 'c')],
   schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: D oraz C.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
   bledy_luk={'1': {'B': 'To środkowa z pięciu cen na osi, a zarazem dziesiąta w szeregu. Sklepów jest $20$, więc bierzemy średnią dziesiątej i jedenastej ceny.', 'E': 'To najczęstsza cena (dominanta), a zarazem jedenasta w szeregu. Mediana to średnia dziesiątej i jedenastej ceny.', 'C': 'To średnia cena. Medianę znajdujemy w środku uporządkowanego szeregu.', 'A': 'To średnia pięciu cen z osi, a pytanie dotyczy mediany cen w dwudziestu sklepach.'},
              '2': {'A': 'To średnia pięciu cen z osi, bez uwzględnienia liczby sklepów.', 'D': 'To mediana. Średnią liczymy, dzieląc sumę wszystkich dwudziestu cen przez $20$.', 'E': 'To najczęstsza cena (dominanta).', 'B': 'To środkowa cena na osi diagramu, a nie średnia.'}},
   hint=['Zsumuj wysokości słupków po kolei, od najniższej ceny. W którym słupku jest dziesiąta cena, a w którym jedenasta?', 'Do średniej każdą cenę weź tyle razy, w ilu sklepach występuje. Sumę podziel przez liczbę sklepów.'],
   rozwiazanie='Narastająco: $2$, $7$, $10$, $16$, $20$, więc dziesiąta cena to $4{,}00$ zł, a jedenasta $4{,}20$ zł. Mediana: $\\tfrac{4{,}00+4{,}20}2=4{,}10$ zł (D). Średnia: $\\tfrac{6{,}80+19+12+25{,}20+18}{20}=\\tfrac{81}{20}=4{,}05$ zł (C).')

tw('30', 2, 'Ze zbioru siedmiu liczb $\\{1,2,3,4,5,6,7\\}$ losujemy ze zwracaniem kolejno dwa razy po jednej liczbie.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że iloczyn wylosowanych liczb jest podzielny przez $10$. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P(A)=\\tfrac6{49}$.'},
            {'pkt': 1, 'kryterium': 'Liczba wszystkich zdarzeń elementarnych $|\\Omega|=7\\cdot7=49$ (albo ich wypisanie, tabela, pełne drzewo) albo wszystkie zdarzenia sprzyjające: $(2,5),(5,2),(4,5),(5,4),(5,6),(6,5)$.'}],
   uwagi=['Same liczby $6$ lub $49$, bez wyjaśnienia, co oznaczają, dają $0$ pkt.'], odpowiedz='$P(A)=\\tfrac6{49}$',
   hint=['Rozłóż $10$ na czynniki pierwsze. Które liczby ze zbioru dzielą się przez większy z nich?', 'Jedna z liczb musi być piątką. Jaka musi być druga? Uwzględnij obie kolejności.'],
   rozwiazanie='$|\\Omega|=7\\cdot7=49$. Iloczyn dzieli się przez $10=2\\cdot5$, gdy jedną z liczb jest $5$, a drugą $2$, $4$ albo $6$: $(2,5),(5,2),(4,5),(5,4),(5,6),(6,5)$. Zatem $|A|=6$ i $P(A)=\\dfrac6{49}$.')

W31 = 'Właścicielka kawiarni przeanalizowała dane dotyczące liczby obsługiwanych gości z $20$ kolejnych dni. Przyjmijmy, że liczbę $L$ obsługiwanych gości $n$-tego dnia opisuje funkcja $$L(n)=-n^2+16n+136$$ gdzie $n$ jest liczbą naturalną spełniającą warunki $n\\ge1$ i $n\\le20$.'
tw('31.1', 1, PF, wstep=W31, stwierdzenia=['W piątym dniu analizowanego okresu obsłużono $191$ gości.', 'Łączna liczba gości obsłużonych w dwóch pierwszych dniach jest równa $L(2)$.'], poprawna='PF',
   bledy_pf={'1': '$L(5)=-25+80+136=191$.', '2': '$L(2)$ to liczba gości z samego drugiego dnia. Łączna liczba to $L(1)+L(2)$.'},
   hint=['Podstaw $n=5$. Pamiętaj, że w wyrażeniu $-n^2$ najpierw podnosimy do kwadratu, a potem zmieniamy znak.', 'Funkcja $L$ każdemu dniowi przypisuje liczbę gości z tego jednego dnia. Jak obliczyć wynik z dwóch dni?'],
   rozwiazanie='$L(5)=-25+80+136=191$ (P). $L(2)$ to liczba gości tylko drugiego dnia, a łączna liczba z dwóch dni to $L(1)+L(2)$ (F).')
tw('31.2', 2, '**Którego dnia analizowanego okresu w kawiarni obsłużono największą liczbę gości? Oblicz liczbę gości obsłużonych tego dnia. Zapisz obliczenia.**', wstep=W31,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i oba wyniki: ósmy dzień i $200$ gości.'}, {'pkt': 1, 'kryterium': 'Jeden z wyników ($8$ albo $200$) otrzymany poprawną metodą albo postać kanoniczna $L(n)=-(n-8)^2+200$.'}],
   uwagi=['Sam zapis $L(8)=200$, bez uzasadnienia, że to wartość największa, daje $1$ pkt.'], odpowiedz='ósmego dnia, $200$ gości',
   hint=['Wzór opisuje parabolę. Dlaczego funkcja ma wartość największą, a nie najmniejszą?', 'Oblicz pierwszą współrzędną wierzchołka i sprawdź, czy może być numerem dnia. Potem oblicz wartość funkcji.'],
   rozwiazanie='$p=\\dfrac{-16}{2\\cdot(-1)}=8$. Liczba $8$ jest naturalna i leży między $1$ a $20$, a współczynnik przy $n^2$ jest ujemny, więc $L$ ma dla $n=8$ wartość największą: $L(8)=-64+128+136=200$. Najwięcej gości, $200$, obsłużono ósmego dnia.')

# ---------- kontrola rachunków ----------
near = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
R = [Fr(i, 6) for i in range(-60, 61)]
assert all((abs(x + Fr(1, 2)) <= Fr(7, 2)) == (-4 <= x <= 3) for x in R) and Fr(-2, 3) ** 3 == Fr(-2, 27) * 4
assert all((2 * n + 3) ** 2 - 1 == 4 * (n + 1) * (n + 2) and ((2 * n + 3) ** 2 - 1) % 8 == 0 for n in range(1, 200)) and near(math.log(32, 4) + math.log(2, 4), 3)
assert all((3 * a + 2) ** 2 - (3 * a - 2) ** 2 == 24 * a for a in R) and all((-3 * (x - 2) >= (x + 5) / 2) == (x <= 1) for x in R)
assert [x for x in R if (x * x - 3) * (x - 5) == 0] == [5] and [x for x in R if x not in (2, 5) and (x - 2) ** 2 * (x + 3) == 0] == [-3]
assert [x for x in R if 2 * x ** 3 - 3 * x * x - 18 * x + 27 == 0] == [-3, Fr(3, 2), 3] and 1 + 1 == -2 + 4 == 2
a, b = 18, 6; assert [n for n, w in dict(A=a + b == 48 and a == 3 * b, B=2 * a + 2 * b == 48 and a == 3 * b, C=2 * a * b == 48, D=2 * (a + b) == 48 and a - 3 * b == 0, E=a == b + 3, F=b == 3 * a).items() if w] == ['B', 'D']
X12 = [Fr(i, 12) for i in range(-96, 97)]; D12 = [x for x in X12 if f12(x) is not None]; assert D12 == [x for x in X12 if -5 <= x <= 6]
assert min(f12(x) for x in X12 if 1 <= x <= 6) == -2 and f12(-2) == 1 and f12(1) == -2 and f12(3) == 4 and max(map(f12, D12)) == 4 and min(map(f12, D12)) == -2
ros = lambda a, b, la, lb: all(f12(x) < f12(y) for x, y in zip(*(lambda z: (z, z[1:]))([x for x in X12 if (a <= x if la else a < x) and (x <= b if lb else x < b)])))
assert [ros(-5, -2, 1, 1), ros(1, 3, 0, 1), ros(-2, 1, 0, 1), ros(3, 6, 1, 1)] == [False, True, False, False]
assert Fr(-3 + 7, 2) == 2 and 27 * 2 == 54 and 32 * (-1 + 3) == 64 and sum(275 + 25 * i for i in range(16)) == 7400 and near(math.sin(.7) ** 2 - math.sin(.7) ** 4, (math.sin(.7) * math.cos(.7)) ** 2)
h = math.radians(60); assert near(4 * (4 * 3 ** .5) ** 2 * math.sin(h) * math.cos(h), 48 * 3 ** .5) and (180 - 50) / 2 == 65
assert math.hypot(8, 15) == 17 and math.hypot(24, 45) == 51 and 24 * 45 / 2 == 540 and Fr(4, 2) + 2 == 4 == 2 * 4 - 4 and Fr(3, 4) * 4 - 5 == -2 and Fr(-4, 3) * 4 + Fr(10, 3) == -2
assert near(10 * 2 ** .5 / 50, 2 ** .5 / 5) and near(10 / (2 ** .5 / 5), 25 * 2 ** .5)
H, a = 8 * math.sin(h), 16 * math.cos(h); assert near(a * a * H / 3, 256 * 3 ** .5 / 3) and near(a * a + 4 * a * 8 / 2, 192)
assert [n for n in range(3, 50) if Fr(n + 1, 2 * n) == Fr(4, 7)] == [7] and sum(set(str(n)) <= set('0248') for n in range(100000, 1000000)) == 3 * 4 ** 5 == 3072
ceny = [Fr(c.replace(',', '.')) for c, n in zip(CE, SK) for _ in range(n)]; assert len(ceny) == 20 and median(ceny) == Fr('4.10') and mean(ceny) == Fr('4.05') and mean(Fr(c.replace(',', '.')) for c in CE) == Fr('3.98')
assert sum(p[0] * p[1] % 10 == 0 for p in product(range(1, 8), repeat=2)) == 6
L = lambda n: -n * n + 16 * n + 136; assert L(5) == 191 and max(range(1, 21), key=L) == 8 and L(8) == 200 and all(L(n) == -(n - 8) ** 2 + 200 and L(n) > 0 for n in range(1, 21))
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(z['pkt'] == A.orig[n]['pkt'] for n, z in B.items()) and sum(z['pkt'] for z in A.B) == 46

A.zapisz()
