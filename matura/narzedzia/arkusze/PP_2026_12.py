#!/usr/bin/env python3
"""Arkusz próbny CKE PP grudzień 2026 (formuła 2023) → matura/data/arkusze/PP-2026-12.json.
Treść i klucz: CKE (materiał diagnostyczny, 18 grudnia 2026). Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura."""
import math
from fractions import Fraction as Fr
from itertools import product
from statistics import median
from wspolne import Arkusz, luka, WYB, PF, UZ, UZP
from rysunki import Svg, Graph, SHADE, INK, arrow_defs, bar_chart

A = Arkusz('PP-2026-12', 'Próbna CKE PP, grudzień 2026', 'CKE, próbny egzamin maturalny z matematyki, poziom podstawowy, grudzień 2026, zad. ', kolejnosc=0.9)
t = A.task
OCENY = [3, 5, 5, 5, 6, 4]


# ---------- rysunki ----------
def fig7():
    g = Graph(-5, 5, -5, 5, u=24); g.seg((-5.3, -4.3), (4.3, 5.3)); g.seg((2, -5.3), (2, 5.3))
    return g.svg()


def fig21():
    s = Svg(230, 190); cx, rx, ry, yt, yb = 115, 90, 15, 34, 146
    A_, B, S_ = (47, yb + 9.8), (47, yt + 9.8), (cx, yb)
    s.poly([A_, B, S_], fill=SHADE); s.angle(S_, A_, B, r=36, fill='white', label='45°', lr=23)
    s.ellipse((cx, yt), rx, ry); s.ellipse((cx, yb), rx, ry, dash_back=True)
    s.line((cx - rx, yt), (cx - rx, yb)); s.line((cx + rx, yt), (cx + rx, yb)); s.dot(S_, r=2.2)
    s.text((A_[0], A_[1] + 17), 'A'); s.text((B[0] + 9, B[1] - 6), 'B'); s.text((S_[0] + 11, S_[1] + 5), 'S'); s.text((A_[0] - 9, 104), 'h')
    return s.svg()


def fig28():
    g = Graph(-5, 5, -5, 5, u=24)
    g.seg((-5, 5), (1, -5)); g.seg((1, -5), (3, 0)); g.pt((-5, 5)); g.pt((3, 0), True); g.text(g.P(-2.2, 3.4), 'y = f(x)')
    return g.svg()


def fig31():
    s = Svg(330, 150); u = 11.6; P = lambda x, y: (26 + x * u, 122 - y * u); s.add(arrow_defs())
    s.poly([P(24, 0), P(0, 8), P(0, 2), P(6, 0)], fill=SHADE)
    s.add(f'<line x1="8" y1="122" x2="324" y2="122" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/><line x1="26" y1="146" x2="26" y2="8" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/>')
    s.line(P(1, -.3), P(1, .3)); s.line((22.5, P(0, 1)[1]), (29.5, P(0, 1)[1]))
    for p, n, dx, dy, it in ((P(24, 0), 'A', 0, 17, 1), (P(0, 8), 'B', -12, 4, 1), (P(0, 2), 'C', -12, 1, 1), (P(6, 0), 'D', 0, 17, 1), (P(1, 0), '1', 2, 17, 0), (P(0, 1), '1', -11, 5, 0), (P(0, 0), '0', -9, 16, 0)):
        s.text((p[0] + dx, p[1] + dy), n, italic=bool(it))
    s.text((318, 140), 'x'); s.text((14, 14), 'y')
    return s.svg()


def fig34():
    s = Svg(230, 225); k = 14.2; P = lambda x, y: (30 + x * k, 196 - y * k); x = 2.6
    K, L, M = P(0, x), P(12, 12 - 3 * x), P(2 * x, 12)
    s.poly([K, L, M], fill=SHADE); s.poly([P(0, 0), P(12, 0), P(12, 12), P(0, 12)])
    for p, n, dx, dy in ((P(0, 0), 'A', -10, 14), (P(12, 0), 'B', 10, 14), (P(12, 12), 'C', 10, -5), (P(0, 12), 'D', -10, -5), (K, 'K', -13, 5), (L, 'L', 12, 5), (M, 'M', 0, -8), (P(0, x / 2), 'x', -11, 5)):
        s.text((p[0] + dx, p[1] + dy), n)
    s.text((P(6, 0)[0], P(0, 0)[1] + 18), '12', italic=False)
    return s.svg()


# ---------- zadania ----------
t('1', 'wybor', 1, 'I', 'I.1', WYB + '\n\nLiczba $\\sqrt{\\dfrac19+\\dfrac1{16}}$ jest równa',
  opcje={'A': '$\\dfrac15$', 'B': '$\\dfrac17$', 'C': '$\\dfrac5{12}$', 'D': '$\\dfrac7{12}$'}, poprawna='C',
  bledy={'A': 'Ułamków nie dodaje się przez dodanie mianowników: $\\frac19+\\frac1{16}\\ne\\frac1{25}$.', 'B': 'Suma $3+4$ w mianowniku nie wynika z żadnego działania na tych ułamkach. Trzeba je sprowadzić do wspólnego mianownika.', 'D': 'To $\\frac13+\\frac14$, czyli suma pierwiastków. Pierwiastek z sumy nie jest sumą pierwiastków.'},
  hint=['Najpierw wykonaj dodawanie pod pierwiastkiem.', 'Wspólnym mianownikiem jest $9\\cdot16=144$.'],
  rozwiazanie='$\\frac19+\\frac1{16}=\\frac{16+9}{144}=\\frac{25}{144}$, więc $\\sqrt{\\frac{25}{144}}=\\frac5{12}$.')

t('2', 'wybor', 1, 'I', 'I.7', WYB + '\n\nLiczba $\\left|2-|1-7|\\right|$ jest równa',
  opcje={'A': '$4$', 'B': '$6$', 'C': '$8$', 'D': '$10$'}, poprawna='A',
  bledy={'B': 'To wartość $|1-7|$. Trzeba ją jeszcze odjąć od $2$.', 'C': 'To $2+6$, a w wyrażeniu jest odejmowanie: $2-6$.', 'D': 'To $2+8$. Tymczasem $|1-7|=6$, a tę liczbę odejmujemy.'},
  hint=['Zacznij od wewnętrznej wartości bezwzględnej.', '$|1-7|=6$, więc zostaje $|2-6|$.'],
  rozwiazanie='$|1-7|=|-6|=6$, zatem $|2-6|=|-4|=4$.')

t('3', 'wybor', 1, 'I', 'I.4', WYB + '\n\nLiczba $\\dfrac{4^9\\cdot6^9\\cdot3^{10}}{8^9}$ jest równa',
  opcje={'A': '$3^{18}$', 'B': '$3^{19}$', 'C': '$3^{90}$', 'D': '$3^{180}$'}, poprawna='B',
  bledy={'A': 'Czynnik $3^{10}$ ma wykładnik $10$, więc suma wykładników to $9+10$.', 'C': 'Przy mnożeniu potęg wykładniki dodajemy: $9+10$, zamiast mnożyć $9\\cdot10$.', 'D': 'Przy mnożeniu potęg o tej samej podstawie wykładniki dodajemy.'},
  hint=['Potęgi o wykładniku $9$ zbierz razem: $\\left(\\frac{4\\cdot6}{8}\\right)^9$.', '$\\frac{4\\cdot6}{8}=3$.'],
  rozwiazanie='$\\frac{4^9\\cdot6^9}{8^9}=\\left(\\frac{24}8\\right)^9=3^9$, więc cała liczba to $3^9\\cdot3^{10}=3^{19}$.')

t('4', 'wybor', 1, 'III', 'I.9', WYB + '\n\nJeżeli $\\log_23=m$, to liczba $\\log_212$ jest równa',
  opcje={'A': '$3m$', 'B': '$4m$', 'C': '$m+2$', 'D': '$m+4$'}, poprawna='C',
  bledy={'A': '$3m=\\log_23^3=\\log_227$.', 'B': '$4m=\\log_23^4=\\log_281$. Logarytm iloczynu jest sumą logarytmów.', 'D': 'Składnikiem jest $\\log_24=2$, a nie sama liczba $4$.'},
  hint=['Rozłóż $12=3\\cdot4$.', 'Logarytm iloczynu jest sumą logarytmów, a $\\log_24=2$.'],
  rozwiazanie='$\\log_212=\\log_2(3\\cdot4)=\\log_23+\\log_24=m+2$.')

t('5', 'wybor', 1, 'III', 'II.1', WYB + '\n\nDla każdej liczby rzeczywistej $x$ wartość wyrażenia $9x^2-(x-1)^2$ jest równa wartości wyrażenia',
  opcje={'A': '$(2x-1)(4x-1)$', 'B': '$(2x-1)(4x+1)$', 'C': '$(2x+1)(4x-1)$', 'D': '$(2x+1)(4x+1)$'}, poprawna='C',
  bledy={'A': 'W pierwszym czynniku $3x-(x-1)=2x+1$: minus przed nawiasem zmienia znak jedynki.', 'B': 'Znaki jedynek są zamienione. $3x-(x-1)=2x+1$, a $3x+(x-1)=4x-1$.', 'D': 'W drugim czynniku $3x+(x-1)=4x-1$.'},
  hint=['To różnica kwadratów: $(3x)^2-(x-1)^2$.', 'Skorzystaj ze wzoru $a^2-b^2=(a-b)(a+b)$, gdzie $a=3x$, $b=x-1$.'],
  rozwiazanie='$(3x)^2-(x-1)^2=\\left(3x-(x-1)\\right)\\left(3x+(x-1)\\right)=(2x+1)(4x-1)$.')

t('6', 'wybor', 1, 'III', 'II.4', WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od $(-3)$, $0$ oraz $1$ wartość wyrażenia\n$$\\frac{x^2+6x+9}{x^2-x}:\\frac{2x+6}{x}$$\njest równa wartości wyrażenia',
  opcje={'A': '$\\dfrac1{2x-2}$', 'B': '$\\dfrac{x+3}{2x-2}$', 'C': '$\\dfrac{x+9}{2x}$', 'D': '$\\dfrac{6x+9}{2x+6}$'}, poprawna='B',
  bledy={'A': 'W liczniku jest $(x+3)^2$, a skraca się tylko jeden czynnik $x+3$.', 'C': 'Skracać można tylko wspólne czynniki całego licznika i mianownika, a nie pojedyncze składniki sumy.', 'D': 'Z licznika i mianownika nie wolno usuwać $x^2$, które jest składnikiem sumy.'},
  hint=['Dzielenie zamień na mnożenie przez odwrotność i rozłóż wyrażenia na czynniki.', '$x^2+6x+9=(x+3)^2$, $x^2-x=x(x-1)$, $2x+6=2(x+3)$.'],
  rozwiazanie='$\\frac{(x+3)^2}{x(x-1)}\\cdot\\frac{x}{2(x+3)}=\\frac{x+3}{2(x-1)}=\\frac{x+3}{2x-2}$.')

uk = lambda a, b: '$\\begin{cases}' + a + '\\\\ ' + b + '\\end{cases}$'
t('7', 'wybor', 1, 'II', 'IV.1', 'Na rysunku, w kartezjańskim układzie współrzędnych $(x,y)$, przedstawiono interpretację geometryczną jednego z poniższych układów równań A–D.\n\n' + WYB + '\n\nUkładem równań, którego interpretację geometryczną przedstawiono na rysunku, jest', rysunek=fig7(),
  opcje={'A': uk('x-y=1', 'x=2'), 'B': uk('-x+y=1', 'x=2'), 'C': uk('x-y=1', 'y=2'), 'D': uk('-x+y=1', 'y=2')}, poprawna='B',
  bledy={'A': 'Równanie $x-y=1$ to prosta $y=x-1$, która przecina oś $Oy$ w punkcie $(0,-1)$.', 'C': 'Prosta $y=2$ jest pozioma, a na rysunku druga prosta jest pionowa. Ponadto $x-y=1$ to $y=x-1$.', 'D': 'Prosta $y=2$ jest pozioma, a na rysunku druga prosta jest pionowa.'},
  hint=['Pionowa prosta przecina oś $Ox$ w punkcie $(2,0)$. Jakie ma równanie?', 'Prosta ukośna przechodzi przez punkty $(0,1)$ i $(-1,0)$. Podstaw je do równań.'],
  rozwiazanie='Prosta pionowa ma równanie $x=2$. Prosta ukośna przechodzi przez $(0,1)$ i $(-1,0)$, więc ma równanie $y=x+1$, czyli $-x+y=1$.')

t('8', 'pf', 1, 'II', 'V.3 V.4', PF, wstep='Funkcja $f$ zmiennej $x$ jest określona za pomocą tabeli.\n\n| $x$ | $0$ | $2$ | $4$ | $6$ | $8$ | $10$ | $12$ |\n|---|---|---|---|---|---|---|---|\n| $f(x)$ | $-3$ | $0$ | $4$ | $5$ | $7$ | $8$ | $10$ |',
  stwierdzenia=['Funkcja $f$ ma dwa miejsca zerowe.', 'Funkcja $f$ jest rosnąca.'], poprawna='FP',
  bledy_pf={'1': 'Miejsce zerowe to argument, dla którego $f(x)=0$. Taki jest tylko $x=2$. Liczba $f(0)=-3$ jest różna od zera.', '2': 'Każdemu większemu argumentowi z tabeli odpowiada większa wartość.'},
  hint=['Szukaj zera w dolnym wierszu tabeli.', 'Porównaj kolejne wartości w dolnym wierszu.'],
  rozwiazanie='$f(x)=0$ tylko dla $x=2$, więc jest jedno miejsce zerowe (F). Wartości $-3<0<4<5<7<8<10$ rosną wraz z argumentami (P).')

t('9', 'wybor', 1, 'III', 'V.2', 'Funkcja liniowa $f$ jest określona wzorem $f(x)=2x-7$. W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $f$ przechodzi przez punkt $P=(3k+1,\\ k)$, gdzie $k$ jest pewną liczbą rzeczywistą.\n\n' + WYB + '\n\nLiczba $k$ jest równa',
  opcje={'A': '$(-8)$', 'B': '$\\left(-\\dfrac57\\right)$', 'C': '$1$', 'D': '$\\dfrac65$'}, poprawna='C',
  bledy={'A': 'To wynik po zamianie współrzędnych: $3k+1=2k-7$. Argumentem jest pierwsza współrzędna.', 'B': 'To rozwiązanie równania $k=-6k-5$. Znak przy $6k$ powinien być dodatni.', 'D': 'To rozwiązanie równania $k=6k+1-7$. Liczbę $2$ trzeba pomnożyć przez oba składniki sumy $3k+1$.'},
  hint=['Punkt leży na wykresie, gdy jego druga współrzędna jest wartością funkcji dla pierwszej.', 'Rozwiąż równanie $k=2(3k+1)-7$.'],
  rozwiazanie='$k=2(3k+1)-7=6k-5$, więc $5k=5$ i $k=1$. Punkt $P=(4,1)$ leży na wykresie, bo $2\\cdot4-7=1$.')

t('10', 'wybor', 1, 'III', 'V.8 V.4', 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=-2(x-7)^2+4$.\n\n' + WYB + '\n\nZbiorem wartości funkcji $f$ jest przedział',
  opcje={'A': '$(-\\infty,4]$', 'B': '$(-\\infty,7]$', 'C': '$[4,+\\infty)$', 'D': '$[7,+\\infty)$'}, poprawna='A',
  bledy={'B': 'Liczba $7$ to pierwsza współrzędna wierzchołka. O zbiorze wartości decyduje druga, czyli $4$.', 'C': 'Współczynnik $-2$ jest ujemny, więc ramiona paraboli są skierowane w dół, a $4$ jest wartością największą.', 'D': 'Liczba $7$ to pierwsza współrzędna wierzchołka, a ramiona paraboli są skierowane w dół.'},
  hint=['Odczytaj współrzędne wierzchołka z postaci kanonicznej.', 'Sprawdź znak współczynnika przed kwadratem.'],
  rozwiazanie='Wierzchołek paraboli to $(7,4)$, a $a=-2\\lt0$, więc $4$ jest największą wartością. Zbiór wartości: $(-\\infty,4]$.')

t('11', 'wybor', 1, 'II', 'V.14 V.2', 'Podczas ładowania pewnego kondensatora ładunek $Q$ znajdujący się na tym kondensatorze zmienia się w czasie zgodnie z zależnością\n$$Q(t)=300-100\\cdot2^{-0{,}1t}\\quad\\text{dla }t\\ge0,$$\ngdzie:\n\n$t$ – czas (w sekundach), liczony od chwili $t=0$,\n\n$Q$ – ładunek (w milikulombach) na kondensatorze w chwili $t$.\n\n' + WYB + '\n\nŁadunek (w milikulombach) na tym kondensatorze w chwili $t=20$ s jest równy',
  opcje={'A': '$200$', 'B': '$225$', 'C': '$250$', 'D': '$275$'}, poprawna='D',
  bledy={'A': 'To ładunek w chwili $t=0$.', 'B': 'Odejmujemy $100\\cdot2^{-2}=25$, a nie $75$.', 'C': 'To ładunek w chwili $t=10$ s, gdy wykładnik jest równy $-1$.'},
  hint=['Podstaw $t=20$ i oblicz wykładnik.', '$2^{-2}=\\frac14$.'],
  rozwiazanie='$Q(20)=300-100\\cdot2^{-2}=300-100\\cdot\\frac14=275$.')

t('12', 'wybor', 1, 'III', 'VI.7 VI.4', WYB + '\n\nTrzywyrazowy ciąg $(2m,\\ m,\\ 2)$ jest geometryczny, gdy liczba $m$ jest równa',
  opcje={'A': '$0$', 'B': '$\\dfrac12$', 'C': '$2$', 'D': '$4$'}, poprawna='D',
  bledy={'A': 'Ciąg $(0,0,2)$ nie jest geometryczny: mnożąc $0$ przez dowolny iloraz, nie otrzymamy $2$.', 'B': 'Dla $m=\\frac12$ ciąg to $\\left(1,\\frac12,2\\right)$. Pierwszy iloraz jest równy $\\frac12$, a drugi $4$.', 'C': 'Dla $m=2$ ciąg to $(4,2,2)$. Pierwszy iloraz jest równy $\\frac12$, a drugi $1$.'},
  hint=['Drugi wyraz jest połową pierwszego. Jaki jest iloraz ciągu?', 'Trzeci wyraz to $m\\cdot\\frac12=2$.'],
  rozwiazanie='Dla $m\\ne0$ iloraz jest równy $\\frac m{2m}=\\frac12$, więc $2=\\frac12m$ i $m=4$. Ciąg $(8,4,2)$ jest geometryczny. Dla $m=0$ ciąg $(0,0,2)$ nie jest geometryczny.')

t('13', 'wybor', 1, 'III', 'VI.2', 'Ciąg $(a_n)$ jest określony następująco:\n$$\\begin{cases}a_1=2\\\\ a_2=3\\\\ a_{n+2}=n\\cdot a_n\\cdot a_{n+1}\\end{cases}$$\ndla każdej liczby naturalnej $n\\ge1$.\n\n' + WYB + '\n\nCzwarty wyraz ciągu $(a_n)$ jest równy',
  opcje={'A': '$5$', 'B': '$36$', 'C': '$216$', 'D': '$139\\,968$'}, poprawna='B',
  bledy={'A': 'To suma $a_1+a_2$. We wzorze jest iloczyn $n\\cdot a_n\\cdot a_{n+1}$.', 'C': 'Tak wychodzi, gdy za $n$ podstawi się numer obliczanego wyrazu. Dla $a_3$ mamy $n=1$, a dla $a_4$ mamy $n=2$.', 'D': 'Czwarty wyraz otrzymujemy po dwóch krokach: $a_3=1\\cdot2\\cdot3$, a potem $a_4=2\\cdot3\\cdot6$.'},
  hint=['Trzeci wyraz otrzymasz dla $n=1$: $a_3=1\\cdot a_1\\cdot a_2$.', 'Czwarty wyraz otrzymasz dla $n=2$.'],
  rozwiazanie='$a_3=1\\cdot2\\cdot3=6$, $a_4=2\\cdot a_2\\cdot a_3=2\\cdot3\\cdot6=36$.')

t('14', 'wybor', 1, 'III', 'VII.2', 'Kąt $\\alpha$ jest ostry i spełnia warunek $4\\sin^2\\alpha+4\\cos^2\\alpha=\\dfrac{\\sin\\alpha}{2\\cos\\alpha}$.\n\n' + WYB + '\n\nTangens kąta $\\alpha$ jest równy',
  opcje={'A': '$\\dfrac12$', 'B': '$2$', 'C': '$4$', 'D': '$8$'}, poprawna='D',
  bledy={'A': 'Prawa strona to $\\frac12\\operatorname{tg}\\alpha$, a lewa jest równa $4$.', 'B': 'Lewa strona jest równa $4$, a nie $1$, bo oba składniki są pomnożone przez $4$.', 'C': 'Prawa strona to połowa tangensa, więc $\\operatorname{tg}\\alpha$ jest dwa razy większy od $4$.'},
  hint=['Wyłącz $4$ przed nawias i skorzystaj z jedynki trygonometrycznej.', 'Prawa strona to $\\frac12\\operatorname{tg}\\alpha$.'],
  rozwiazanie='$4(\\sin^2\\alpha+\\cos^2\\alpha)=4$, a $\\frac{\\sin\\alpha}{2\\cos\\alpha}=\\frac12\\operatorname{tg}\\alpha$. Stąd $\\operatorname{tg}\\alpha=8$.')

t('15', 'pf', 1, 'IV', 'VIII.5', PF, wstep='W okręgu $\\mathcal{O}$ kąt środkowy $\\alpha$ oraz kąt wpisany $\\beta$ są oparte na tym samym łuku. Suma miar kątów $\\alpha$ oraz $\\beta$ jest równa $135^\\circ$.',
  stwierdzenia=['Kąt $\\alpha$ jest prosty.', 'Kąt $\\beta$ ma miarę $45^\\circ$.'], poprawna='PP',
  bledy_pf={'1': 'Z $\\alpha=2\\beta$ i $\\alpha+\\beta=135^\\circ$ wynika $\\alpha=90^\\circ$.', '2': '$3\\beta=135^\\circ$, więc $\\beta=45^\\circ$.'},
  hint=['Kąt środkowy jest dwa razy większy od kąta wpisanego opartego na tym samym łuku.', 'Podstaw $\\alpha=2\\beta$ do sumy.'],
  rozwiazanie='$\\alpha=2\\beta$, więc $3\\beta=135^\\circ$. Stąd $\\beta=45^\\circ$ (P) i $\\alpha=90^\\circ$ (P).')

t('16', 'wybor', 1, 'III', 'VII.3', 'Pole trójkąta równoramiennego jest równe $36$. Kąt między ramionami tego trójkąta ma miarę $30^\\circ$.\n\n' + WYB + '\n\nDługość ramienia tego trójkąta jest równa',
  opcje={'A': '$6$', 'B': '$6\\sqrt2$', 'C': '$12$', 'D': '$12\\sqrt2$'}, poprawna='C',
  bledy={'A': 'To rozwiązanie równania $a^2=36$. We wzorze na pole są jeszcze czynniki $\\frac12$ oraz $\\sin30^\\circ$.', 'B': 'Tak wychodzi z równania $\\frac12a^2=36$. Pominięto jeden z czynników: $\\frac12$ albo $\\sin30^\\circ=\\frac12$.', 'D': 'Tak wychodzi z równania $\\frac18a^2=36$. We wzorze są tylko dwa czynniki równe $\\frac12$.'},
  hint=['Skorzystaj ze wzoru $P=\\frac12ab\\sin\\gamma$, gdzie oba boki to ramiona.', '$\\frac12a^2\\sin30^\\circ=36$.'],
  rozwiazanie='$\\frac12a^2\\sin30^\\circ=\\frac14a^2=36$, więc $a^2=144$ i $a=12$.')

t('17', 'wybor', 1, 'IV', 'VIII.9', 'Trapez $\\mathcal{T}_1$, o polu równym $10$ i obwodzie równym $20$, jest podobny do trapezu $\\mathcal{T}_2$. Pole trapezu $\\mathcal{T}_2$ jest równe $90$.\n\n' + WYB + '\n\nObwód trapezu $\\mathcal{T}_2$ jest równy',
  opcje={'A': '$60$', 'B': '$100$', 'C': '$180$', 'D': '$1620$'}, poprawna='A',
  bledy={'B': 'Obwód zwiększono o tyle, o ile wzrosło pole. W figurach podobnych stały jest stosunek długości, a nie różnica.', 'C': 'Pole wzrosło $9$ razy, ale obwód zmienia się w skali $k=\\sqrt9=3$.', 'D': 'Stosunek pól to $9=k^2$, więc obwód mnożymy przez $k=3$, a nie przez $9^2$.'},
  hint=['Stosunek pól figur podobnych jest równy $k^2$.', '$k^2=\\frac{90}{10}=9$, a obwody mają się do siebie jak $k$.'],
  rozwiazanie='$k^2=\\frac{90}{10}=9$, więc $k=3$. Obwód $\\mathcal{T}_2$: $3\\cdot20=60$.')

W18 = 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest okrąg $\\mathcal{O}$ o równaniu\n$$x^2+(y-1)^2=12.$$'
t('18.1', 'wybor', 1, 'III', 'IX.4', WYB + '\n\nDługość okręgu $\\mathcal{O}$ jest równa', wstep=W18,
  opcje={'A': '$4\\sqrt3\\pi$', 'B': '$12\\pi$', 'C': '$24\\pi$', 'D': '$144\\pi$'}, poprawna='A',
  bledy={'B': 'To pole koła: $\\pi r^2=12\\pi$. Długość okręgu to $2\\pi r$.', 'C': 'Liczba $12$ jest kwadratem promienia. Promień jest równy $\\sqrt{12}=2\\sqrt3$.', 'D': 'To pole koła o promieniu $12$. Tutaj $r^2=12$, a pytamy o długość okręgu.'},
  hint=['Po prawej stronie równania okręgu stoi $r^2$.', '$r=\\sqrt{12}=2\\sqrt3$, a długość okręgu to $2\\pi r$.'],
  rozwiazanie='$r^2=12$, więc $r=2\\sqrt3$. Długość okręgu: $2\\pi\\cdot2\\sqrt3=4\\sqrt3\\pi$.')

t('18.2', 'wybor', 1, 'III', 'IX.5 IX.4', 'Okrąg $\\mathcal{K}$ jest obrazem okręgu $\\mathcal{O}$ w symetrii osiowej względem osi $Ox$ układu współrzędnych.\n\n' + WYB + '\n\nOkrąg $\\mathcal{K}$ jest określony równaniem', wstep=W18,
  opcje={'A': '$x^2+(y-1)^2=12$', 'B': '$x^2+(y+1)^2=12$', 'C': '$(x-1)^2+y^2=12$', 'D': '$(x+1)^2+y^2=12$'}, poprawna='B',
  bledy={'A': 'To okrąg $\\mathcal{O}$. Byłby on swoim obrazem w symetrii względem osi $Oy$, bo jego środek na niej leży.', 'C': 'To okrąg o środku $(1,0)$. Symetria względem osi $Ox$ nie zamienia współrzędnych miejscami.', 'D': 'To okrąg o środku $(-1,0)$. Symetria względem osi $Ox$ zmienia tylko znak drugiej współrzędnej.'},
  hint=['Symetria nie zmienia promienia. Wystarczy znaleźć obraz środka.', 'Środek $(0,1)$ przechodzi na $(0,-1)$.'],
  rozwiazanie='Środek $(0,1)$ przechodzi w symetrii względem osi $Ox$ na $(0,-1)$, a promień się nie zmienia. Równanie: $x^2+(y+1)^2=12$.')

t('19', 'wybor', 1, 'III', 'IX.2', 'W kartezjańskim układzie współrzędnych $(x,y)$ punkty $A=(-2,-4)$ oraz $B=(5,\\ y_B)$ leżą na prostej $l$.\n\n' + WYB + '\n\nWspółczynnik kierunkowy prostej $l$ jest równy $3$, gdy',
  opcje={'A': '$y_B=-20$', 'B': '$y_B=10$', 'C': '$y_B=15$', 'D': '$y_B=17$'}, poprawna='D',
  bledy={'A': 'Dla $y_B=-20$ prosta opada, a współczynnik kierunkowy jest ujemny.', 'B': 'Dla $y_B=10$ współczynnik jest równy $\\frac{10+4}{7}=2$.', 'C': 'To $3\\cdot5$. Prosta $y=3x$ nie przechodzi przez punkt $A$.'},
  hint=['Współczynnik kierunkowy to $\\frac{y_B-y_A}{x_B-x_A}$.', '$\\frac{y_B+4}{5+2}=3$.'],
  rozwiazanie='$\\frac{y_B-(-4)}{5-(-2)}=\\frac{y_B+4}{7}=3$, więc $y_B+4=21$ i $y_B=17$.')

t('20', 'wybor', 1, 'IV', 'X.5 VIII.6', 'Tworząca stożka o promieniu podstawy $1$ ma długość $2$.\n\n' + WYB + '\n\nPowierzchnia boczna tego stożka po rozłożeniu na płaszczyźnie jest wycinkiem koła o kącie środkowym o mierze',
  opcje={'A': '$60^\\circ$', 'B': '$90^\\circ$', 'C': '$120^\\circ$', 'D': '$180^\\circ$'}, poprawna='D',
  bledy={'A': 'To kąt rozwarcia tego stożka, bo jego przekrój osiowy jest trójkątem równobocznym. Pytanie dotyczy kąta wycinka.', 'B': 'Łuk wycinka o kącie $90^\\circ$ i promieniu $2$ ma długość $\\pi$, a obwód podstawy to $2\\pi$.', 'C': 'Łuk wycinka o kącie $120^\\circ$ i promieniu $2$ ma długość $\\frac43\\pi$, a obwód podstawy to $2\\pi$.'},
  hint=['Promieniem wycinka jest tworząca, a jego łuk ma długość obwodu podstawy.', 'Porównaj $2\\pi\\cdot1$ z obwodem koła o promieniu $2$.'],
  rozwiazanie='Łuk wycinka ma długość $2\\pi\\cdot1=2\\pi$. Okrąg o promieniu $2$ ma długość $4\\pi$, więc wycinek jest połową koła i ma kąt $180^\\circ$.')

t('21', 'wybor', 1, 'IV', 'X.5', 'Odcinek $AB$ jest wysokością walca i ma długość $h$, a odcinek $AS$ jest promieniem podstawy walca. Miara kąta $ASB$ jest równa $45^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nPole powierzchni całkowitej tego walca jest równe', rysunek=fig21(),
  opcje={'A': '$4\\pi h^2$', 'B': '$4\\pi h^3$', 'C': '$4\\sqrt2\\pi h^2$', 'D': '$4\\sqrt2\\pi h^3$'}, poprawna='A',
  bledy={'B': 'Pole powierzchni zależy od kwadratu długości. Sześcian długości pojawia się we wzorach na objętość.', 'C': 'Długość $h\\sqrt2$ ma odcinek $SB$. Promień podstawy jest równy $h$.', 'D': 'Pole powierzchni zależy od kwadratu długości, a promień podstawy jest równy $h$.'},
  hint=['Trójkąt $SAB$ jest prostokątny i ma kąt $45^\\circ$. Jaką długość ma $AS$?', 'Do wzoru $P=2\\pi r(r+h)$ podstaw $r=h$.'],
  rozwiazanie='Trójkąt $SAB$ ma kąt prosty przy $A$ i kąt $45^\\circ$ przy $S$, więc $r=|AS|=|AB|=h$. $P=2\\pi r(r+h)=2\\pi h\\cdot2h=4\\pi h^2$.')

t('22', 'wybor', 1, 'III', 'XI.2', WYB + '\n\nWszystkich liczb naturalnych trzycyfrowych parzystych, w których zapisie dziesiętnym cyfry setek i jedności są równe, jest',
  opcje={'A': '$40$', 'B': '$50$', 'C': '$160$', 'D': '$200$'}, poprawna='A',
  bledy={'B': 'Cyfra jedności $0$ wymagałaby cyfry setek $0$, a wtedy liczba nie jest trzycyfrowa.', 'C': 'Cyfry setek i jedności nie wybieramy osobno. Wybór jednej wyznacza drugą.', 'D': 'Cyfry setek i jedności są równe, więc wybieramy jedną z nich, i to spośród czterech cyfr.'},
  hint=['Cyfra jedności jest parzysta i równa cyfrze setek. Czy może być zerem?', 'Cyfrę skrajną wybierasz spośród $2,4,6,8$, a środkową dowolnie.'],
  rozwiazanie='Skrajne cyfry są równe, parzyste i różne od $0$: $4$ możliwości. Cyfra dziesiątek: $10$ możliwości. Razem $4\\cdot10=40$.')

t('23', 'wybor', 1, 'III', 'XII.1', 'Doświadczenie losowe polega na trzykrotnym rzucie symetryczną sześcienną kostką do gry, która na każdej ściance ma inną liczbę oczek – od jednego do sześciu oczek. Zdarzenie $A$ polega na tym, że w trzecim rzucie otrzymamy parzystą liczbę oczek.\n\n' + WYB + '\n\nPrawdopodobieństwo zdarzenia $A$ jest równe',
  opcje={'A': '$\\dfrac12$', 'B': '$\\dfrac16$', 'C': '$\\dfrac1{12}$', 'D': '$\\dfrac1{72}$'}, poprawna='A',
  bledy={'B': 'To prawdopodobieństwo jednego konkretnego wyniku w trzecim rzucie. Wyników parzystych jest trzy.', 'C': 'Wyniki pierwszych dwóch rzutów są dowolne, więc nie zmniejszają prawdopodobieństwa.', 'D': 'To $\\frac3{6^3}$. W liczniku zabrakło wszystkich możliwości dla dwóch pierwszych rzutów: $6\\cdot6\\cdot3$.'},
  hint=['Czy wyniki dwóch pierwszych rzutów mają wpływ na zdarzenie $A$?', '$|\\Omega|=6^3$, $|A|=6\\cdot6\\cdot3$.'],
  rozwiazanie='$|\\Omega|=6^3=216$, $|A|=6\\cdot6\\cdot3=108$, więc $P(A)=\\frac{108}{216}=\\frac12$.')

t('24', 'pf', 1, 'II', 'XII.2 XII.1', PF, wstep='Na diagramie przedstawiono wyniki sprawdzianu z matematyki w pewnej klasie maturalnej. Na osi poziomej podano oceny, które uzyskali uczniowie tej klasy, a na osi pionowej podano liczbę uczniów, którzy otrzymali daną ocenę.',
  rysunek=bar_chart(OCENY, list('123456'), 7, 'ocena', 'liczba|uczniów'),
  stwierdzenia=['Dominanta ocen uzyskanych z tego sprawdzianu przez uczniów tej klasy jest równa $6$.', 'Prawdopodobieństwo zdarzenia polegającego na tym, że wybrany losowo uczeń z tej klasy otrzymał z tego sprawdzianu szóstkę, jest równe $\\dfrac17$.'], poprawna='FP',
  bledy_pf={'1': 'Dominanta to ocena, która wystąpiła najczęściej, czyli $5$. Liczba $6$ mówi, ile osób ją otrzymało.', '2': 'Uczniów jest $3+5+5+5+6+4=28$, a szóstkę otrzymało $4$ z nich: $\\frac4{28}=\\frac17$.'},
  hint=['Dominanta to ocena pod najwyższym słupkiem.', 'Dodaj wysokości wszystkich słupków, aby obliczyć liczbę uczniów.'],
  rozwiazanie='Najwyższy słupek ma ocena $5$, więc dominanta to $5$ (F). Uczniów jest $28$, szóstek $4$, prawdopodobieństwo: $\\frac4{28}=\\frac17$ (P).')

t('25', 'otwarte', 2, 'IV', 'I.2', '**Wykaż, że dla każdej liczby całkowitej $k$, która przy dzieleniu przez $5$ daje resztę $4$, liczba $2k^2+8$ jest podzielna przez $10$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawne przekształcenia i pełne rozumowanie.'},
           {'pkt': 1, 'kryterium': 'Postać $2(5n+4)^2+8$ albo $2(5n-1)^2+8$, albo $2(k-1)(k+1)+10$, albo zapisanie, że liczba $k^2$ przy dzieleniu przez $5$ daje resztę $1$.'}],
  uwagi=['Sprawdzenie tezy tylko dla wybranych wartości $k$: $0$ pkt.'], odpowiedz='dowód',
  hint=['Zapisz $k$ w postaci $5n+4$, gdzie $n$ jest liczbą całkowitą.', 'Podstaw, podnieś do kwadratu i wyłącz $10$ przed nawias.'],
  rozwiazanie='$k=5n+4$, $n\\in\\mathbb{Z}$. $2(5n+4)^2+8=50n^2+80n+40=10(5n^2+8n+4)$. Liczba $5n^2+8n+4$ jest całkowita, więc $2k^2+8$ dzieli się przez $10$.')

t('26', 'otwarte', 2, 'III', 'III.5 II.1', '**Rozwiąż równanie**\n$$3(x^2-5)(4x^2-20x+25)=0.$$\n**Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i rozwiązania: $x=-\\sqrt5$, $x=\\sqrt5$, $x=\\frac52$.'},
           {'pkt': 1, 'kryterium': 'Zapisanie dwóch równań $x^2-5=0$ oraz $4x^2-20x+25=0$ albo postaci $3(x-\\sqrt5)(x+\\sqrt5)(2x-5)^2=0$, albo rozwiązanie jednego z tych równań.'}],
  uwagi=['Trzy poprawne rozwiązania zapisane w postaci przedziału lub sumy przedziałów, jak dla nierówności: $1$ pkt.'],
  odpowiedz='$x=-\\sqrt5$, $x=\\sqrt5$, $x=\\frac52$',
  hint=['Iloczyn jest równy zeru, gdy co najmniej jeden z czynników jest równy zeru.', '$4x^2-20x+25=(2x-5)^2$.'],
  rozwiazanie='$x^2-5=0$ lub $4x^2-20x+25=0$. Z pierwszego: $x=-\\sqrt5$ lub $x=\\sqrt5$. Drugie to $(2x-5)^2=0$, więc $x=\\frac52$.')

INF1 = ['(-∞,1)', '(-oo,1)', '(-inf,1)', '(−∞,1)']
t('27', 'uzupelnij', 2, 'III', 'III.3 III.4', UZP + '\n\n1. Zbiorem wszystkich rozwiązań nierówności $\\dfrac{1-3x}{2}\\gt\\dfrac{x-4}{3}$ jest przedział … .\n\n2. Zbiorem wszystkich rozwiązań nierówności $x^2\\le9$ jest przedział … .',
  luki=[luka('1. Przedział (nieskończoność możesz wpisać jako oo):', '(-∞,1)', *INF1), luka('2. Przedział:', '[-3,3]', '[-3,3]', '<-3,3>')],
  bledy_luk={'1': {'(1,+∞)': 'Przy dzieleniu nierówności przez liczbę ujemną zmienia się jej zwrot.', '(1,∞)': 'Przy dzieleniu nierówności przez liczbę ujemną zmienia się jej zwrot.', '(-∞,1]': 'Nierówność jest ostra, więc liczba $1$ do niej nie należy.'},
             '2': {'(-3,3)': 'Nierówność jest nieostra: $(-3)^2=3^2=9$, więc końce należą do zbioru.', '(-∞,3]': 'Liczby mniejsze od $-3$ nie spełniają nierówności, na przykład $(-4)^2=16$.'}},
  uwagi=['Przedział z zamienionymi końcami, np. $[3,-3]$, CKE uznaje tylko przy dostosowaniu kryteriów do specyficznych trudności w uczeniu się matematyki.'],
  hint=['Pomnóż obie strony pierwszej nierówności przez $6$.', 'Druga nierówność mówi, że $|x|\\le3$.'],
  rozwiazanie='1. $3(1-3x)\\gt2(x-4)$, $3-9x\\gt2x-8$, $-11x\\gt-11$, $x\\lt1$: przedział $(-\\infty,1)$. 2. $(x-3)(x+3)\\le0$: przedział $[-3,3]$.')

t('28', 'uzupelnij', 3, 'II', 'V.4 V.2 V.12', 'Funkcje $f$ oraz $h$ są określone następująco:\n$$f(x)=\\begin{cases}-\\frac53x-\\frac{10}3&\\text{dla }x\\in[-5,1]\\\\[4pt] \\frac52x-\\frac{15}2&\\text{dla }x\\in(1,3)\\end{cases}$$\n$$h(x)=f(x-3)\\quad\\text{dla }x\\in[-2,6)$$\nWykres funkcji $f$ przedstawiono w kartezjańskim układzie współrzędnych $(x,y)$ na rysunku.\n\n' + UZ + '\n\n1. Największa wartość funkcji $f$ jest równa … .\n\n2. Funkcja $f$ przyjmuje wartość $4$ dla argumentu … .\n\n3. Miejscem zerowym funkcji $h$ jest liczba … .', rysunek=fig28(),
  luki=[luka('1. Największa wartość funkcji $f$:', '5'), luka('2. Argument, dla którego $f(x)=4$:', '-22/5', '-22/5', '-4,4', '-4 2/5', '-4i2/5', '(-22/5)', '(-4,4)'), luka('3. Miejsce zerowe funkcji $h$:', '1')],
  bledy_luk={'1': {'-5': 'To najmniejsza wartość funkcji. Największą odczytasz w najwyższym punkcie wykresu.'}, '2': {'-4,5': 'Odczyt z rysunku jest tu za mało dokładny. Rozwiąż równanie $-\\frac53x-\\frac{10}3=4$.', '-10': 'To wartość $f(4)$ z pierwszego wzoru. Szukamy argumentu, dla którego wartość jest równa $4$.'},
             '3': {'-5': 'Wykres $y=f(x-3)$ powstaje przez przesunięcie wykresu $f$ o $3$ jednostki w prawo.', '-2': 'To miejsce zerowe funkcji $f$. Wykres funkcji $h$ jest przesunięty o $3$ jednostki w prawo.', '6': 'Punkt $(3,0)$ nie należy do wykresu $f$, więc $6$ nie należy do dziedziny funkcji $h$.'}},
  hint=['Największa wartość to druga współrzędna najwyższego punktu wykresu. Argument, dla którego $f(x)=4$, oblicz z pierwszego wzoru.', 'Wykres funkcji $h$ to wykres funkcji $f$ przesunięty o $3$ jednostki w prawo.'],
  rozwiazanie='1. $f(-5)=5$. 2. $-\\frac53x-\\frac{10}3=4$, więc $-5x=22$ i $x=-\\frac{22}5$. 3. $f(x)=0$ tylko dla $x=-2$ (liczba $3$ nie należy do dziedziny), więc $h(x)=0$ dla $x-3=-2$, czyli $x=1$.')

t('29', 'otwarte', 2, 'III', 'V.9 V.8', 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=-2x^2+bx+c$, gdzie $b$ oraz $c$ są pewnymi liczbami rzeczywistymi. Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości dodatnie, jest przedział $(-2,8)$.\n\n**Oblicz współczynniki $b$ oraz $c$. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wyniki: $b=12$ oraz $c=32$.'},
           {'pkt': 1, 'kryterium': 'Postać iloczynowa $f(x)=-2(x+2)(x-8)$ albo układ dwóch niezależnych równań z niewiadomymi $b$ i $c$, albo obliczenie jednego ze współczynników.'}],
  odpowiedz='$b=12$, $c=32$',
  hint=['Końce przedziału $(-2,8)$ są miejscami zerowymi funkcji $f$.', 'Zapisz wzór w postaci iloczynowej $f(x)=-2(x+2)(x-8)$ i wymnóż nawiasy.'],
  rozwiazanie='Miejsca zerowe to $-2$ i $8$, więc $f(x)=-2(x+2)(x-8)=-2(x^2-6x-16)=-2x^2+12x+32$. Stąd $b=12$, $c=32$.')

t('30', 'otwarte', 2, 'III', 'VI.5', 'Pewien ciąg arytmetyczny ma dokładnie $100$ wyrazów, a suma wszystkich jego wyrazów jest równa $21\\,000$. Ostatni wyraz tego ciągu jest $34$ razy większy od pierwszego wyrazu tego ciągu.\n\n**Oblicz pierwszy wyraz tego ciągu. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $a_1=12$.'},
           {'pkt': 1, 'kryterium': 'Równanie z niewiadomą $a_1$, np. $\\frac{a_1+34a_1}{2}\\cdot100=21\\,000$, albo układ równań pozwalający obliczyć $a_1$.'}],
  uwagi=['Pomylenie ciągu arytmetycznego z geometrycznym, uznanie $21\\,000$ za setny wyraz albo zapis $a_{100}=a_1+34$: $0$ pkt.', 'Sam wynik $a_1=12$ bez obliczeń: $0$ pkt.'],
  odpowiedz='$a_1=12$',
  hint=['Zapisz ostatni wyraz za pomocą pierwszego: $a_{100}=34a_1$.', 'Skorzystaj ze wzoru $S_n=\\frac{a_1+a_n}{2}\\cdot n$ dla $n=100$.'],
  rozwiazanie='$a_{100}=34a_1$, więc $\\frac{a_1+34a_1}{2}\\cdot100=21\\,000$, $35a_1=420$ i $a_1=12$.')

t('31', 'otwarte', 4, 'IV', 'IX.2 VIII.9 IX.3', 'Wierzchołki trapezu $ABCD$ o polu równym $90$ leżą na dodatnich półosiach kartezjańskiego układu współrzędnych $(x,y)$ (zobacz rysunek). Końce krótszej podstawy $CD$ trapezu leżą na prostej o równaniu $y=-\\frac13x+2$.\n\n**Oblicz współrzędne wierzchołków trapezu $ABCD$ oraz wysokość tego trapezu. Zapisz obliczenia.**', rysunek=fig31(),
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wyniki: $A=(24,0)$, $B=(0,8)$, $C=(0,2)$, $D=(6,0)$ oraz $h=\\frac{9\\sqrt{10}}5$.'},
           {'pkt': 3, 'kryterium': 'Współrzędne wszystkich wierzchołków albo wysokość trapezu, albo równanie z jedną niewiadomą, z którego bezpośrednio wynikają współrzędne punktów $A$ i $B$ oraz wysokość.'},
           {'pkt': 2, 'kryterium': 'Skala podobieństwa trójkątów $OAB$ i $ODC$: $k=4$, albo $A=(3b,0)$, $B=(0,b)$ i pole trójkąta $OAB$ równe $96$, albo $A=(3b,0)$, $B=(0,b)$ i wysokość trapezu zapisana za pomocą $b$.'},
           {'pkt': 1, 'kryterium': 'Współrzędne $C=(0,2)$ i $D=(6,0)$ albo podobieństwo trójkątów $OAB$ i $ODC$, albo zapis $A=(3b,0)$ i $B=(0,b)$.'}],
  uwagi=['Jeden błąd z listy CKE (np. zły związek współczynników prostych równoległych albo błędny wzór na odległość) i rozwiązanie doprowadzone konsekwentnie do końca: $2$ pkt.'],
  odpowiedz='$A=(24,0)$, $B=(0,8)$, $C=(0,2)$, $D=(6,0)$, $h=\\frac{9\\sqrt{10}}5$',
  hint=['Punkty $C$ i $D$ to przecięcia danej prostej z osiami. Prosta $AB$ jest do niej równoległa, więc $A=(3b,0)$ i $B=(0,b)$.', 'Pole trapezu to różnica pól trójkątów $OAB$ i $ODC$. Z tego obliczysz $b$, a potem wysokość ze wzoru na pole trapezu.'],
  rozwiazanie='$C=(0,2)$, $D=(6,0)$. $AB\\parallel CD$, więc $A=(3b,0)$, $B=(0,b)$. $\\frac12\\cdot3b\\cdot b-\\frac12\\cdot6\\cdot2=90$, $b^2=64$, $b=8$: $A=(24,0)$, $B=(0,8)$. $|CD|=2\\sqrt{10}$, $|AB|=8\\sqrt{10}$, więc $\\frac{10\\sqrt{10}}2\\cdot h=90$ i $h=\\frac{18}{\\sqrt{10}}=\\frac{9\\sqrt{10}}5$.')

t('32', 'otwarte', 3, 'III', 'X.5 X.2 VII.4', 'Wysokość ostrosłupa prawidłowego czworokątnego jest równa $12$. Ściana boczna tego ostrosłupa jest nachylona do płaszczyzny podstawy pod takim kątem $\\alpha$, że $\\cos\\alpha=\\dfrac{\\sqrt7}4$.\n\n**Oblicz objętość tego ostrosłupa. Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $V=1792$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie połowy krawędzi podstawy ($4\\sqrt7$), krawędzi podstawy ($8\\sqrt7$) albo jej kwadratu ($448$).'},
           {'pkt': 1, 'kryterium': 'Równanie z jedną niewiadomą, np. $(\\sqrt7x)^2+12^2=(4x)^2$, albo równoważny układ dwóch równań, albo $\\operatorname{tg}\\alpha=\\frac3{\\sqrt7}$.'}],
  odpowiedz='$V=1792$',
  hint=['Kąt $\\alpha$ leży w trójkącie prostokątnym, którego bokami są wysokość ostrosłupa, połowa krawędzi podstawy i wysokość ściany bocznej.', 'Oznacz połowę krawędzi podstawy przez $\\sqrt7x$, a wysokość ściany bocznej przez $4x$.'],
  rozwiazanie='Połowa krawędzi podstawy to $\\sqrt7x$, wysokość ściany bocznej $4x$. $7x^2+144=16x^2$, więc $x=4$. Krawędź podstawy $a=2\\cdot4\\sqrt7=8\\sqrt7$, $a^2=448$. $V=\\frac13\\cdot448\\cdot12=1792$.')

t('33', 'otwarte', 2, 'III', 'XII.2', 'Sześciowyrazowy ciąg $(-11,\\ 0,\\ x,\\ 2x+1,\\ 3x,\\ 100)$ jest rosnący. Mediana wyrazów tego ciągu jest równa $5$.\n\n**Oblicz liczbę $x$ oraz średnią arytmetyczną wszystkich wyrazów tego ciągu. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wyniki: $x=3$, średnia $18$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $x=3$ albo zapisanie średniej w postaci $x+15$.'}],
  odpowiedz='$x=3$, średnia $18$',
  hint=['Ciąg jest rosnący, więc wyrazy są już uporządkowane. Mediana to średnia trzeciego i czwartego.', 'Rozwiąż równanie $\\frac{x+(2x+1)}2=5$.'],
  rozwiazanie='$\\frac{x+2x+1}2=5$, więc $3x=9$ i $x=3$. Ciąg $(-11,0,3,7,9,100)$ jest rosnący. Średnia: $\\frac{-11+0+3+7+9+100}6=\\frac{108}6=18$.')

t('34', 'otwarte', 3, 'III', 'XIII V.10', 'Dany jest kwadrat $ABCD$ o boku długości $12$. Rozważamy wszystkie trójkąty $KLM$ spełniające jednocześnie następujące warunki:\n\n- punkty $K$, $L$ oraz $M$ leżą na bokach – odpowiednio – $AD$, $BC$ oraz $CD$ kwadratu $ABCD$,\n- $|DM|=2\\cdot|AK|$ oraz $|CL|=3\\cdot|AK|$ (zobacz rysunek).\n\nOznaczmy długość odcinka $AK$ przez $x$, gdzie $x\\in(0,4)$. Niech $P(x)$ oznacza pole trójkąta $KLM$ w zależności od $x$.\n\n**Wyznacz wzór funkcji $P$ zmiennej $x$, gdzie $x\\in(0,4)$. Oblicz długość $x$ odcinka $AK$, dla której pole trójkąta $KLM$ jest najmniejsze. Zapisz obliczenia.**', rysunek=fig34(),
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wyniki: $P(x)=4x^2-18x+72$ oraz $x=\\frac94$.'},
           {'pkt': 2, 'kryterium': 'Wyznaczenie wzoru na pole trójkąta $KLM$ w zależności od $x$ albo suma pól pozostałych figur $-4x^2+18x+72$ wraz z argumentem $x=\\frac94$, dla którego jest ona największa.'},
           {'pkt': 1, 'kryterium': 'Pola co najmniej dwóch spośród figur $KMD$, $LCM$, $ABLK$ w zależności od $x$ albo współrzędne punktów $K$, $L$, $M$.'}],
  uwagi=['Sam zapis $x=\\frac94$ albo obliczenie pola tylko dla wybranych wartości $x$: $0$ pkt.', 'Rozwiązanie z pochodną bez uzasadnienia, że w jej miejscu zerowym pole jest najmniejsze: co najwyżej $2$ pkt.'],
  odpowiedz='$P(x)=4x^2-18x+72$, $x=\\frac94$',
  hint=['Od pola kwadratu odejmij pola trójkątów $KDM$ i $MCL$ oraz trapezu $ABLK$.', '$|DK|=12-x$, $|DM|=2x$, $|CM|=12-2x$, $|CL|=3x$, $|BL|=12-3x$.'],
  rozwiazanie='$P_{KDM}=\\frac12\\cdot2x(12-x)=12x-x^2$, $P_{MCL}=\\frac12\\cdot3x(12-2x)=18x-3x^2$, $P_{ABLK}=\\frac{x+12-3x}2\\cdot12=72-12x$. $P(x)=144-(72+18x-4x^2)=4x^2-18x+72$. Ramiona paraboli są skierowane w górę, a jej wierzchołek ma pierwszą współrzędną $\\frac{18}8=\\frac94\\in(0,4)$, więc pole jest najmniejsze dla $x=\\frac94$.')

# ---------- kontrola rachunków ----------
near = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
assert Fr(1, 9) + Fr(1, 16) == Fr(5, 12) ** 2 and abs(2 - abs(1 - 7)) == 4 and 4 ** 9 * 6 ** 9 * 3 ** 10 == 3 ** 19 * 8 ** 9 and near(math.log2(12), math.log2(3) + 2)
for x in (Fr(5), Fr(-7, 3), Fr(2, 9)):
    assert 9 * x ** 2 - (x - 1) ** 2 == (2 * x + 1) * (4 * x - 1) and (x * x + 6 * x + 9) / (x * x - x) / ((2 * x + 6) / x) == (x + 3) / (2 * x - 2)
assert all(-x + (x + 1) == 1 for x in range(5)) and [k for k in range(-20, 20) if k == 2 * (3 * k + 1) - 7] == [1]
T8 = [-3, 0, 4, 5, 7, 8, 10]; assert T8.count(0) == 1 and T8 == sorted(set(T8))
assert max(-2 * (x / 10 - 7) ** 2 + 4 for x in range(200)) == 4 and 300 - 100 * 2 ** -2 == 275
assert Fr(4, 8) == Fr(2, 4); a13 = [2, 3]; [a13.append((n) * a13[n - 1] * a13[n]) for n in (1, 2)]; assert a13 == [2, 3, 6, 36] and 4 * 3 * (3 * 2 * 3) == 216
al = math.atan(8); assert near(4, math.sin(al) / (2 * math.cos(al))) and 90 == 2 * 45 and 90 + 45 == 135
assert near(.5 * 144 * math.sin(math.pi / 6), 36) and 3 ** 2 * 10 == 90 and near(2 * math.sqrt(12), 4 * math.sqrt(3)) and Fr(17 + 4, 7) == 3 and 360 * Fr(1, 2) == 180
assert sum(n % 2 == 0 and str(n)[0] == str(n)[2] for n in range(100, 1000)) == 40 and Fr(sum(r[2] % 2 == 0 for r in product(range(1, 7), repeat=3)), 216) == Fr(1, 2)
assert sum(OCENY) == 28 and Fr(OCENY[5], 28) == Fr(1, 7) and OCENY.index(max(OCENY)) + 1 == 5
assert all((2 * k * k + 8) % 10 == 0 for k in range(-96, 100, 5)) and all(k % 5 == 4 for k in range(-96, 100, 5))
assert all(near(3 * (x * x - 5) * (4 * x * x - 20 * x + 25), 0) for x in (5 ** .5, -5 ** .5, 2.5))
assert all((Fr(1 - 3 * x, 2) > Fr(x - 4, 3)) == (x < 1) for x in [Fr(i, 4) for i in range(-20, 20)]) and all((x * x <= 9) == (-3 <= x <= 3) for x in range(-9, 9))
f28 = lambda x: -Fr(5, 3) * x - Fr(10, 3) if x <= 1 else Fr(5, 2) * x - Fr(15, 2)
assert f28(-5) == 5 and f28(1) == -5 and f28(3) == 0 and f28(Fr(-22, 5)) == 4 and f28(1 - 3) == 0 and Fr(5, 2) - Fr(15, 2) == -5
assert all(-2 * x * x + 12 * x + 32 == -2 * (x + 2) * (x - 8) for x in range(5)) and Fr(12 + 34 * 12, 2) * 100 == 21000
assert 24 * 8 / 2 - 6 * 2 / 2 == 90 and near((2 + 8) * math.sqrt(10) / 2 * 9 * math.sqrt(10) / 5, 90) and near(math.dist((24, 0), (0, 8)), 8 * math.sqrt(10)) and near(-24 / 3 + 8, 0)
assert near(4 * math.sqrt(7) / math.hypot(4 * math.sqrt(7), 12), math.sqrt(7) / 4) and near((8 * math.sqrt(7)) ** 2 * 12 / 3, 1792)
D33 = [-11, 0, 3, 7, 9, 100]; assert D33 == sorted(D33) and median(D33) == 5 and Fr(sum(D33), 6) == 18
sh = lambda a, b, c: abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) / Fr(2)
P34 = lambda x: 4 * x * x - 18 * x + 72; assert all(sh((0, x), (12, 12 - 3 * x), (2 * x, 12)) == P34(x) for x in (Fr(1, 2), Fr(9, 4), Fr(7, 2)))
assert min(P34(Fr(i, 100)) for i in range(1, 400)) == P34(Fr(9, 4)) == Fr(207, 4) and P34(0) == 72 and P34(4) == 64
assert sum(z['pkt'] for z in A.T) == 50

A.zapisz()
