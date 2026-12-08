#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza PP czerwiec 2025 → dopisywane do matura/data/arkusze/PP-2025-06.json
(sufiks -B). Ta sama struktura i wymagania co oryginał, inne liczby lub kontekst. Wyniki sprawdzone rachunkiem (asercje)."""
import itertools, math
from fractions import Fraction as Fr
from wspolne import Blizniaki, WYB, PF, UZ, UZP, luka
from rysunki import Svg, Graph

B = Blizniaki('PP-2025-06', 'matura PP, czerwiec 2025')
tw = B.tw
Z = 'Zapisz obliczenia.'
SCH4 = [{'pkt': 4, 'kryterium': 'Poprawne uzupełnienie czterech zdań.'}, {'pkt': 3, 'kryterium': 'Poprawne uzupełnienie trzech zdań.'},
        {'pkt': 2, 'kryterium': 'Poprawne uzupełnienie dwóch zdań.'}, {'pkt': 1, 'kryterium': 'Poprawne uzupełnienie jednego zdania.'}]
SCH3 = [{'pkt': 3, 'kryterium': 'Poprawne uzupełnienie trzech zdań.'}, {'pkt': 2, 'kryterium': 'Poprawne uzupełnienie dwóch zdań.'},
        {'pkt': 1, 'kryterium': 'Poprawne uzupełnienie jednego zdania.'}]


# ---------- rysunki ----------
def g10():
    g = Graph(-5, 4, -3, 3, u=24)
    g.seg((-4, 0), (-2, 2)); g.seg((-2, 2), (1, 2)); g.seg((1, 2), (3, -2))
    g.pt((-4, 0)); g.pt((1, 2)); g.pt((3, -2), True); g.pt((1, 2))
    g.text(g.P(-3.6, 2.5), 'y = f(x)')
    return g.svg()


def fig18():
    s = Svg(280, 200); A_, B_, C = (30, 170), (250, 170), (30, 40)
    s.poly([A_, B_, C]); s.poly([(30, 156), (44, 156), (44, 170)], w=1)
    s.angle(B_, A_, C, r=34, label='α', lr=48); s.angle(C, B_, A_, r=26, label='β', lr=40)
    return s.svg()


def fig19():
    s = Svg(300, 200); A_, B_, C = (30, 170), (270, 170), (30, 42)
    s.poly([A_, B_, C]); s.poly([(30, 156), (44, 156), (44, 170)], w=1)
    s.text((150, 188), '15', italic=False); s.text((16, 110), '8', italic=False); s.text((160, 96), '17', italic=False)
    return s.svg()


def fig20():
    s = Svg(280, 280); c, r = (140, 140), 110
    L = 'ABCDEFGHIJKL'
    P = lambda i: (c[0] + r * math.cos(math.radians(90 + 30 * i)), c[1] - r * math.sin(math.radians(90 + 30 * i)))
    s.circle(c, r); s.poly([P(i) for i in range(12)])
    s.line(P(6), P(0), w=1); s.line(P(6), P(4), w=1); s.dot(c, r=2.4); s.text((c[0] + 10, c[1] + 4), 'S')
    for i in range(12):
        q = P(i); dx, dy = (q[0] - c[0]) / r * 14, (q[1] - c[1]) / r * 14
        s.text((q[0] + dx, q[1] + dy + 5), L[i])
    return s.svg()


def fig21():
    s = Svg(300, 190); s.poly([(20, 160), (56, 160), (56, 124), (20, 124)]); s.poly([(90, 172), (198, 172), (198, 64), (90, 64)])
    s.text((38, 115), 'K₁'); s.text((144, 55), 'K₂')
    return s.svg()


# ---------- zadania ----------
tw('1', 1, 'Liczby $x_1$ i $x_2$ są różnymi rozwiązaniami równania $|x+3|=5$.\n\n' + WYB + '\n\nIloczyn $x_1\\cdot x_2$ jest równy',
   opcje={'A': '$(-16)$', 'B': '$(-6)$', 'C': '$16$', 'D': '$25$'}, poprawna='A',
   bledy={'B': 'To suma rozwiązań, a nie ich iloczyn.', 'C': 'Błąd znaku: rozwiązania to $2$ i $-8$.', 'D': 'To kwadrat prawej strony równania, a nie iloczyn rozwiązań.'},
   hint=['$|x+3|=5$ oznacza, że odległość liczby $x$ od $-3$ jest równa $5$.', '$x+3=5$ albo $x+3=-5$.'],
   rozwiazanie='$x_1=2$, $x_2=-8$, iloczyn $-16$.')

tw('2', 1, WYB + '\n\nLiczba $243\\cdot\\sqrt[3]{27^2}$ jest równa',
   opcje={'A': '$3^5$', 'B': '$3^7$', 'C': '$3^{11}$', 'D': '$3^{30}$'}, poprawna='B',
   bledy={'A': 'Pominięty czynnik $\\sqrt[3]{27^2}=9$.', 'C': 'Pominięty pierwiastek: $27^2=3^6$, a $\\sqrt[3]{3^6}=3^2$.', 'D': 'Przy mnożeniu potęg o tej samej podstawie wykładniki dodajemy, a nie mnożymy.'},
   hint=['$243=3^5$, $27=3^3$.', '$\\sqrt[3]{27^2}=\\left(\\sqrt[3]{27}\\right)^2=9=3^2$.'],
   rozwiazanie='$3^5\\cdot3^2=3^7$.')

tw('3', 1, PF, typ='pf',
   stwierdzenia=['Iloczyn $3\\cdot\\log_2 5$ jest równy $\\log_2 15$.', 'Suma $3+\\log_2 5$ jest równa $\\log_2 40$.'], poprawna='FP',
   bledy_pf={'1': '$3\\log_2 5=\\log_2 5^3=\\log_2 125$, a nie $\\log_2 15$.', '2': '$3=\\log_2 8$, więc suma to $\\log_2(8\\cdot5)=\\log_2 40$.'},
   hint=['$k\\cdot\\log_a b=\\log_a b^k$.', 'Zapisz $3$ jako logarytm o podstawie $2$: $3=\\log_2 8$.'],
   rozwiazanie='$3\\log_2 5=\\log_2 125$ – fałsz; $3+\\log_2 5=\\log_2 8+\\log_2 5=\\log_2 40$ – prawda.')

tw('4', 1, WYB + '\n\nLiczba $\\left(\\sqrt5-2\\right)^2+\\sqrt{80}$ jest równa',
   opcje={'A': '$9-8\\sqrt5$', 'B': '$1+4\\sqrt5$', 'C': '$9$', 'D': '$9+4\\sqrt5$'}, poprawna='C',
   bledy={'A': '$\\sqrt{80}=4\\sqrt5$ dodajemy, więc wyrazy z pierwiastkiem się redukują.', 'B': 'Kwadrat różnicy to $5-4\\sqrt5+4$, a nie $5-4$.',
          'D': 'Pominięty wyraz $-2\\cdot2\\cdot\\sqrt5$ w kwadracie różnicy.'},
   hint=['$(a-b)^2=a^2-2ab+b^2$.', '$\\sqrt{80}=\\sqrt{16\\cdot5}=4\\sqrt5$.'],
   rozwiazanie='$5-4\\sqrt5+4+4\\sqrt5=9$.')

tw('5', 3, '**Wykaż, że dla każdej liczby całkowitej $a$, która przy dzieleniu przez $7$ daje resztę $2$, i dla każdej liczby całkowitej $b$, która przy dzieleniu przez $7$ daje resztę $5$, liczba $a^2-b^2$ jest podzielna przez $7$.**',
   schemat=[{'pkt': 3, 'kryterium': 'Przeprowadzenie pełnego rozumowania.'},
            {'pkt': 2, 'kryterium': 'Zapisanie $a=7k+2$, $b=7l+5$ i różnicy $a^2-b^2$ w postaci rozwiniętej albo iloczynowej $(a-b)(a+b)$; albo zauważenie, że $a+b$ jest podzielne przez $7$.'},
            {'pkt': 1, 'kryterium': 'Zapisanie $a=7k+2$ albo $b=7l+5$ (z $k,l\\in\\mathbb Z$).'}],
   odpowiedz='dowód', hint=['$a^2-b^2=(a-b)(a+b)$.', 'Ile wynosi $a+b$ przy $a=7k+2$, $b=7l+5$?'],
   rozwiazanie='$a+b=7k+7l+7=7(k+l+1)$, więc $a^2-b^2=(a-b)(a+b)$ jest podzielne przez $7$.')

tw('6', 1, 'Dana jest nierówność $$4-\\frac{3-2x}{5}\\ge x.$$\n\n' + WYB + '\n\nNajwiększą liczbą całkowitą, która spełnia tę nierówność, jest',
   opcje={'A': '$2$', 'B': '$4$', 'C': '$5$', 'D': '$6$'}, poprawna='C',
   bledy={'A': 'Błąd znaku przy opuszczaniu nawiasu: $-(3-2x)=-3+2x$.', 'B': 'Liczba $4$ spełnia nierówność, ale spełnia ją też większa liczba $5$.',
          'D': 'Liczba $6$ nie spełnia nierówności, bo $x\\le\\frac{17}{3}\\approx5{,}67$.'},
   hint=['Pomnóż obie strony przez $5$.', '$20-3+2x\\ge5x$.'],
   rozwiazanie='$17+2x\\ge5x\\Rightarrow x\\le\\frac{17}{3}$; największa liczba całkowita to $5$.')

tw('7', 1, WYB + '\n\nRównanie $x(x-2)^2(x^2+4)=0$ w zbiorze liczb rzeczywistych ma dokładnie',
   opcje={'A': 'dwa rozwiązania.', 'B': 'trzy rozwiązania.', 'C': 'cztery rozwiązania.', 'D': 'pięć rozwiązań.'}, poprawna='A',
   bledy={'B': 'Czynnik $(x-2)^2$ daje jedno rozwiązanie $x=2$, a nie dwa.', 'C': 'Równanie $x^2+4=0$ nie ma rozwiązań rzeczywistych.', 'D': 'To stopień wielomianu, a nie liczba różnych rozwiązań.'},
   hint=['Iloczyn jest równy zeru, gdy któryś czynnik jest równy zeru.', 'Czy $x^2+4$ może być równe $0$?'],
   rozwiazanie='$x=0$ lub $x=2$; $x^2+4>0$. Dwa rozwiązania.')

tw('8', 2, 'W kwietniu 2025 roku w dwóch szkółkach leśnych posadzono łącznie $1250$ sadzonek. Po roku okazało się, że nie przyjęło się $10\\%$ sadzonek w pierwszej szkółce i $20\\%$ sadzonek w drugiej. Sadzonki, które się nie przyjęły, usunięto, a nowych nie dosadzano. Liczba sadzonek, które pozostały w drugiej szkółce, stanowiła $50\\%$ liczby sadzonek, które pozostały w pierwszej szkółce.\n\n**Oblicz, ile sadzonek posadzono w pierwszej szkółce w kwietniu 2025 roku.** ' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $800$.'}, {'pkt': 1, 'kryterium': 'Zapisanie układu równań, np. $x+y=1250$ i $0{,}8y=0{,}5\\cdot0{,}9x$, albo równania z jedną niewiadomą.'}],
   odpowiedz='$800$', hint=['Pozostało $0{,}9x$ sadzonek w pierwszej szkółce i $0{,}8y$ w drugiej.', '$0{,}8(1250-x)=0{,}45x$.'],
   rozwiazanie='$1000-0{,}8x=0{,}45x\\Rightarrow1{,}25x=1000\\Rightarrow x=800$.')

tw('9', 2, '**Rozwiąż nierówność** $$x(x+2)\\le4x+3.$$ ' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny zbiór rozwiązań: $[-1,3]$.'}, {'pkt': 1, 'kryterium': 'Wyznaczenie pierwiastków trójmianu $x^2-2x-3$: $-1$ i $3$.'}],
   odpowiedz='$x\\in[-1,3]$', hint=['Przenieś wszystko na lewą stronę: $x^2-2x-3\\le0$.', '$x^2-2x-3=(x+1)(x-3)$; ramiona paraboli skierowane w górę.'],
   rozwiazanie='$(x+1)(x-3)\\le0\\Rightarrow x\\in[-1,3]$.')

F10 = 'Funkcja $f$ jest określona następująco:\n$$f(x)=\\begin{cases} x+4 & \\text{dla } x\\in[-4,-2]\\\\ 2 & \\text{dla } x\\in(-2,1]\\\\ -2x+4 & \\text{dla } x\\in(1,3)\\end{cases}$$\nWykres funkcji $y=f(x)$ przedstawiono na rysunku.'
tw('10', 4, F10 + '\n\n' + UZP, rysunek=g10(), schemat=SCH4,
   luki=[luka('1. Dziedziną funkcji $f$ jest przedział', '[-4,3)', '[-4,3)', '<-4,3)'), luka('2. Zbiorem wartości funkcji $f$ jest przedział', '(-2,2]', '(-2,2]', '(-2,2>'),
         luka('3. Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje największą wartość, jest przedział', '[-2,1]', '[-2,1]', '<-2,1>'),
         luka('4. Zbiorem wszystkich rozwiązań nierówności $f(x)\\gt f(2)$ jest przedział', '(-4,2)', '(-4,2)')],
   bledy_luk={'1': {'[-4,3]': 'W $x=3$ jest puste kółko – ten argument nie należy do dziedziny.'}, '2': {'[-2,2]': 'Wartość $-2$ nie jest przyjmowana (puste kółko w punkcie $(3,-2)$).'},
              '3': {'(-2,1]': '$f(-2)=2$ z pierwszego wzoru, więc $-2$ też należy do tego zbioru.'}, '4': {'[-4,2)': '$f(-4)=0$, a $0$ nie jest większe od $f(2)=0$.', '(-4,2]': '$f(2)=0$ nie jest większe od samego siebie.'}},
   hint=['Najpierw oblicz $f(2)$.', 'Puste kółka wykluczają punkt; sprawdź oba końce każdego kawałka.'],
   rozwiazanie='Dziedzina $[-4,3)$; wartości $(-2,2]$; wartość największa $2$ dla $x\\in[-2,1]$; $f(2)=0$, więc $f(x)\\gt0$ dla $x\\in(-4,2)$.')

tw('11', 1, 'Funkcja liniowa $f$ jest określona wzorem $f(x)=-3x+k$, gdzie $k$ jest liczbą rzeczywistą. Miejsce zerowe funkcji $f$ jest liczbą mniejszą od $(-1)$.\n\n' + WYB + '\n\nLiczba $k$ należy do przedziału',
   opcje={'A': '$(-\\infty,-3)$', 'B': '$(-3,0)$', 'C': '$(0,3)$', 'D': '$(3,+\\infty)$'}, poprawna='A',
   bledy={'B': 'Warunek $\\frac k3<-1$ daje $k<-3$.', 'C': 'Miejsce zerowe ujemne wymaga ujemnego $k$, bo $x_0=\\frac k3$.', 'D': 'Miejsce zerowe to $\\frac k3$, a nie $-\\frac k3$.'},
   hint=['Miejsce zerowe: $-3x+k=0$.', '$x_0=\\frac k3<-1$.'],
   rozwiazanie='$x_0=\\frac k3<-1\\Rightarrow k<-3$.')

tw('12', 1, 'Funkcja liniowa $f$ jest określona wzorem $f(x)=-3x$. Wykres funkcji $f$ przesunięto o dwie jednostki w lewo wzdłuż osi $Ox$ i otrzymano wykres funkcji liniowej $g$.\n\n' + WYB + '\n\nFunkcja $g$ jest określona wzorem',
   opcje={'A': '$g(x)=-3x+6$', 'B': '$g(x)=-3x+2$', 'C': '$g(x)=-3x-2$', 'D': '$g(x)=-3x-6$'}, poprawna='D',
   bledy={'A': 'To przesunięcie w prawo: $-3(x-2)$.', 'B': 'To przesunięcie w górę, a nie w lewo.', 'C': 'To przesunięcie w dół, a nie w lewo.'},
   hint=['Przesunięcie o $2$ w lewo: $g(x)=f(x+2)$.', '$g(x)=-3(x+2)$.'],
   rozwiazanie='$g(x)=-3(x+2)=-3x-6$.')

tw('13', 3, 'W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji kwadratowej $f$ przechodzi przez punkt $(0,10)$. Osią symetrii tego wykresu jest prosta o równaniu $x=2$. Jednym z miejsc zerowych funkcji $f$ jest liczba $5$.\n\n**Wyznacz wzór funkcji $f$ w postaci kanonicznej.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wzór: $f(x)=-2(x-2)^2+18$.'}, {'pkt': 2, 'kryterium': 'Wyznaczenie $a=-2$ (np. z postaci iloczynowej $f(x)=a(x-5)(x+1)$).'},
            {'pkt': 1, 'kryterium': 'Wyznaczenie drugiego miejsca zerowego $-1$ albo zapis $f(x)=a(x-2)^2+q$ z dwoma równaniami.'}],
   odpowiedz='$f(x)=-2(x-2)^2+18$', hint=['Miejsca zerowe są symetryczne względem prostej $x=2$: drugie to $-1$.', '$f(x)=a(x-5)(x+1)$, $f(0)=10$.'],
   rozwiazanie='$f(0)=a\\cdot(-5)\\cdot1=10\\Rightarrow a=-2$; $f(2)=-2\\cdot(-3)\\cdot3=18$, więc $f(x)=-2(x-2)^2+18$.')

W14 = 'Ciąg $(a_n)$ jest określony wzorem $a_n=2n^2+2n$ dla każdej liczby naturalnej $n\\ge1$.'
tw('14.1', 1, WYB + '\n\nSuma $S_3$ trzech początkowych kolejnych wyrazów ciągu $(a_n)$ jest równa', wstep=W14,
   opcje={'A': '$24$', 'B': '$36$', 'C': '$40$', 'D': '$76$'}, poprawna='C',
   bledy={'A': 'To trzeci wyraz ciągu, a nie suma trzech wyrazów.', 'B': 'Pominięty pierwszy wyraz $a_1=4$.', 'D': 'To suma wyrazów od $a_2$ do $a_4$, a nie od $a_1$.'},
   hint=['Oblicz $a_1$, $a_2$, $a_3$ ze wzoru.', '$a_1=4$, $a_2=12$, $a_3=24$.'],
   rozwiazanie='$4+12+24=40$.')

tw('14.2', 1, PF, wstep=W14,
   stwierdzenia=['Ciąg $(a_n)$ jest arytmetyczny.', 'Wszystkie wyrazy ciągu $(a_n)$ są liczbami podzielnymi przez $4$.'], poprawna='FP',
   bledy_pf={'1': 'Różnice kolejnych wyrazów to $8$, $12$, … – nie są stałe.', '2': '$a_n=2n(n+1)$, a iloczyn $n(n+1)$ dwóch kolejnych liczb jest parzysty.'},
   hint=['Policz kilka różnic $a_{n+1}-a_n$.', '$a_n=2n(n+1)$; wśród dwóch kolejnych liczb jedna jest parzysta.'],
   rozwiazanie='Różnice $8,12,\\dots$ – ciąg nie jest arytmetyczny (F). $n(n+1)$ jest parzyste, więc $2n(n+1)$ dzieli się przez $4$ (P).')

W15 = 'W ciągu arytmetycznym $(a_n)$, określonym dla każdej liczby naturalnej $n\\ge1$, dane są wyrazy: $a_1=30$ oraz $a_{16}=5$.'
tw('15.1', 1, WYB + '\n\nRóżnica ciągu $(a_n)$ jest równa', wstep=W15,
   opcje={'A': '$\\left(-\\frac{25}{16}\\right)$', 'B': '$\\left(-\\frac53\\right)$', 'C': '$\\left(-\\frac35\\right)$', 'D': '$\\frac53$'}, poprawna='B',
   bledy={'A': 'Od $a_1$ do $a_{16}$ jest $15$ kroków, a nie $16$.', 'C': 'Odwrócony iloraz: $r=\\frac{-25}{15}$.', 'D': 'Wyrazy maleją, więc różnica jest ujemna.'},
   hint=['$a_{16}=a_1+15r$.', '$15r=5-30$.'],
   rozwiazanie='$r=\\frac{-25}{15}=-\\frac53$.')

tw('15.2', 1, WYB + '\n\nSuma $S_{16}$ szesnastu początkowych kolejnych wyrazów ciągu $(a_n)$ jest równa', wstep=W15,
   opcje={'A': '$200$', 'B': '$262{,}5$', 'C': '$280$', 'D': '$560$'}, poprawna='C',
   bledy={'A': 'W liczniku jest suma $a_1+a_{16}$, a nie różnica.', 'B': 'Mnożymy przez liczbę wyrazów $16$, a nie $15$.', 'D': 'Pominięte dzielenie przez $2$.'},
   hint=['$S_n=\\frac{a_1+a_n}{2}\\cdot n$.', '$S_{16}=\\frac{30+5}{2}\\cdot16$.'],
   rozwiazanie='$\\frac{35}{2}\\cdot16=280$.')

tw('16', 1, WYB + '\n\nTrzywyrazowy ciąg $(8,\\ m,\\ m-2)$ jest geometryczny, gdy liczba $m$ jest równa',
   opcje={'A': '$(-4)$', 'B': '$(-2)$', 'C': '$2$', 'D': '$4$'}, poprawna='D',
   bledy={'A': 'Błąd znaku: $m^2-8m+16=(m-4)^2$.', 'B': 'Dla $m=-2$ ciąg $(8,-2,-4)$ nie jest geometryczny.', 'C': 'Dla $m=2$ trzeci wyraz jest równy $0$, a ciąg $(8,2,0)$ nie jest geometryczny.'},
   hint=['Warunek: $m^2=8(m-2)$.', '$m^2-8m+16=0$.'],
   rozwiazanie='$(m-4)^2=0\\Rightarrow m=4$; ciąg $(8,4,2)$.')

tw('17', 1, WYB + '\n\nLiczba $\\dfrac{\\cos^3 40^\\circ+\\cos40^\\circ\\cdot\\sin^2 40^\\circ}{\\sin40^\\circ}$ jest równa',
   opcje={'A': '$\\sin40^\\circ$', 'B': '$\\cos40^\\circ$', 'C': '$\\dfrac{1}{\\operatorname{tg}40^\\circ}$', 'D': '$\\operatorname{tg}40^\\circ$'}, poprawna='C',
   bledy={'A': 'Po wyłączeniu $\\cos40^\\circ$ zostaje $\\frac{\\cos40^\\circ}{\\sin40^\\circ}$.', 'B': 'Pominięty mianownik $\\sin40^\\circ$.', 'D': 'Odwrócony iloraz: cosinus jest w liczniku.'},
   hint=['Wyłącz $\\cos40^\\circ$ przed nawias w liczniku.', '$\\sin^2\\alpha+\\cos^2\\alpha=1$.'],
   rozwiazanie='$\\frac{\\cos40^\\circ(\\cos^2 40^\\circ+\\sin^2 40^\\circ)}{\\sin40^\\circ}=\\frac{\\cos40^\\circ}{\\sin40^\\circ}=\\frac{1}{\\operatorname{tg}40^\\circ}$.')

tw('18', 1, 'Dany jest trójkąt prostokątny o kątach ostrych $\\alpha$ oraz $\\beta$ (zobacz rysunek). Cosinus kąta $\\alpha$ jest równy $\\frac58$.\n\n' + PF, rysunek=fig18(),
   stwierdzenia=['Sinus kąta $\\beta$ jest równy $\\frac58$.', 'Sinus kąta $\\alpha$ jest równy $\\frac38$.'], poprawna='PF',
   bledy_pf={'1': '$\\beta=90^\\circ-\\alpha$, więc $\\sin\\beta=\\cos\\alpha=\\frac58$.', '2': '$\\sin\\alpha=\\sqrt{1-\\frac{25}{64}}=\\frac{\\sqrt{39}}{8}$; sinus i cosinus nie sumują się do $1$.'},
   hint=['Kąty ostre trójkąta prostokątnego sumują się do $90^\\circ$.', '$\\sin^2\\alpha+\\cos^2\\alpha=1$.'],
   rozwiazanie='$\\sin\\beta=\\cos\\alpha=\\frac58$ (P); $\\sin\\alpha=\\frac{\\sqrt{39}}8$ (F).')

W19 = 'Dany jest trójkąt prostokątny o bokach długości $8$, $15$, $17$ (zobacz rysunek).'
tw('19.1', 1, WYB + '\n\nDługość promienia okręgu wpisanego w ten trójkąt jest równa', wstep=W19, rysunek=fig19(),
   opcje={'A': '$\\frac32$', 'B': '$3$', 'C': '$\\frac{120}{17}$', 'D': '$\\frac{17}{2}$'}, poprawna='B',
   bledy={'A': 'Pole dzielimy przez połowę obwodu, a nie przez cały obwód.', 'C': 'To wysokość opuszczona na przeciwprostokątną.', 'D': 'To promień okręgu opisanego.'},
   hint=['W trójkącie prostokątnym $r=\\frac{a+b-c}{2}$.', 'Albo: $r=\\frac{P}{p}$, gdzie $p$ – połowa obwodu.'],
   rozwiazanie='$r=\\frac{8+15-17}{2}=3$.')

tw('19.2', 1, WYB + '\n\nDługość promienia okręgu opisanego na tym trójkącie jest równa', wstep=W19, rysunek=fig19(),
   opcje={'A': '$\\frac{120}{17}$', 'B': '$\\frac{15}{2}$', 'C': '$\\frac{17}{2}$', 'D': '$17$'}, poprawna='C',
   bledy={'A': 'To wysokość opuszczona na przeciwprostokątną.', 'B': 'To połowa dłuższej przyprostokątnej.', 'D': 'Przeciwprostokątna jest średnicą, a nie promieniem.'},
   hint=['Środek okręgu opisanego na trójkącie prostokątnym leży w środku przeciwprostokątnej.', '$R=\\frac c2$.'],
   rozwiazanie='$R=\\frac{17}{2}$.')

tw('20', 1, 'Na dwunastokącie foremnym $ABCDEFGHIJKL$ opisano okrąg o środku w punkcie $S$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta wpisanego $AGE$ jest równa', rysunek=fig20(),
   opcje={'A': '$30^\\circ$', 'B': '$60^\\circ$', 'C': '$90^\\circ$', 'D': '$120^\\circ$'}, poprawna='B',
   bledy={'A': 'To kąt środkowy oparty na jednym boku dwunastokąta.', 'C': 'Łuk $AE$ obejmuje cztery boki, a nie sześć.', 'D': 'To kąt środkowy $ASE$; kąt wpisany jest dwa razy mniejszy.'},
   hint=['Każdy bok dwunastokąta foremnego wyznacza łuk $30^\\circ$.', 'Kąt wpisany jest połową kąta środkowego opartego na tym samym łuku.'],
   rozwiazanie='Łuk $AE$ ma $4\\cdot30^\\circ=120^\\circ$, kąt wpisany $60^\\circ$.')

tw('21', 1, 'Kwadrat $\\mathcal K_2$ jest podobny do kwadratu $\\mathcal K_1$ w skali $3$ (zobacz rysunek). Suma pól tych kwadratów jest równa $40$.\n\n' + WYB + '\n\nDługość boku kwadratu $\\mathcal K_1$ jest równa', rysunek=fig21(),
   opcje={'A': '$2$', 'B': '$4$', 'C': '$\\sqrt{10}$', 'D': '$6$'}, poprawna='A',
   bledy={'B': 'To pole kwadratu $\\mathcal K_1$, a nie długość jego boku.', 'C': 'Pola zmieniają się w skali $3^2=9$, a nie $3$.', 'D': 'To bok kwadratu $\\mathcal K_2$.'},
   hint=['Stosunek pól figur podobnych to kwadrat skali.', '$a^2+9a^2=40$.'],
   rozwiazanie='$10a^2=40\\Rightarrow a=2$.')

tw('22', 2, 'W kartezjańskim układzie współrzędnych $(x,y)$ dana jest prosta $k$ o równaniu $y=-3x+2$. Prosta $l$ jest równoległa do prostej $k$ i przecina oś $Oy$ w punkcie $(0,5)$. Punkt o współrzędnych $(p,-2)$ należy do prostej $l$.\n\n**Oblicz $p$.** ' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $p=\\frac73$.'}, {'pkt': 1, 'kryterium': 'Równanie prostej $l$: $y=-3x+5$.'}],
   odpowiedz='$p=\\frac73$', hint=['Proste równoległe mają ten sam współczynnik kierunkowy.', '$l:\\ y=-3x+5$; podstaw $(p,-2)$.'],
   rozwiazanie='$-2=-3p+5\\Rightarrow p=\\frac73$.')

tw('23', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest okrąg $\\mathcal O:\\ (x-3)^2+(y+4)^2=16$. Okrąg $\\mathcal K$ jest obrazem okręgu $\\mathcal O$ w symetrii osiowej względem osi $Ox$.\n\n' + WYB + '\n\nOkrąg $\\mathcal K$ jest określony równaniem',
   opcje={'A': '$(x+3)^2+(y+4)^2=16$', 'B': '$(x-3)^2+(y-4)^2=16$', 'C': '$(x+3)^2+(y-4)^2=16$', 'D': '$(x-3)^2+(y+4)^2=16$'}, poprawna='B',
   bledy={'A': 'To symetria względem osi $Oy$.', 'C': 'To symetria względem początku układu.', 'D': 'To równanie okręgu $\\mathcal O$.'},
   hint=['Środek okręgu $\\mathcal O$: $(3,-4)$.', 'Symetria względem osi $Ox$ zmienia znak drugiej współrzędnej.'],
   rozwiazanie='Środek $(3,4)$, promień $4$.')

tw('24', 4, 'Pole powierzchni całkowitej prostopadłościanu jest równe $175$. Długości trzech krawędzi wychodzących z tego samego wierzchołka prostopadłościanu tworzą ciąg geometryczny o ilorazie równym $2$.\n\n**Oblicz objętość tego prostopadłościanu.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik $V=125$.'}, {'pkt': 3, 'kryterium': 'Obliczenie długości jednej krawędzi, np. $a=\\frac52$ (lub $a^2=\\frac{25}{4}$).'},
            {'pkt': 2, 'kryterium': 'Równanie $175=2(a\\cdot2a+a\\cdot4a+2a\\cdot4a)$ albo $V=8a^3$.'}, {'pkt': 1, 'kryterium': 'Zapisanie krawędzi jako $a$, $2a$, $4a$.'}],
   uwagi=['Pomylenie ciągu geometrycznego z arytmetycznym daje co najwyżej 2 pkt.'],
   odpowiedz='$V=125$', hint=['Krawędzie: $a$, $2a$, $4a$.', '$2(2a^2+4a^2+8a^2)=28a^2=175$.'],
   rozwiazanie='$a^2=\\frac{25}4$, $a=\\frac52$, $V=8a^3=8\\cdot\\frac{125}{8}=125$.')

tw('25', 1, 'Pole powierzchni całkowitej ostrosłupa prawidłowego czworokątnego jest równe $72$. Pole powierzchni bocznej tego ostrosłupa jest trzy razy większe od pola jego podstawy.\n\n' + WYB + '\n\nDługość krawędzi podstawy tego ostrosłupa jest równa',
   opcje={'A': '$3$', 'B': '$3\\sqrt2$', 'C': '$2\\sqrt6$', 'D': '$6$'}, poprawna='B',
   bledy={'A': 'Pole podstawy jest równe $18$, a nie $9$.', 'C': 'Całe pole to podstawa i trzy podstawy, czyli $4P_p$, a nie $3P_p$.', 'D': 'Pole podstawy to $\\frac{72}{4}=18$, a nie $36$.'},
   hint=['$P_c=P_p+3P_p=4P_p$.', '$P_p=18=a^2$.'],
   rozwiazanie='$P_p=18$, $a=\\sqrt{18}=3\\sqrt2$.')

tw('26', 1, 'Tworząca stożka ma długość $10$. Kąt rozwarcia tego stożka ma miarę $120^\\circ$.\n\n' + WYB + '\n\nWysokość tego stożka jest równa',
   opcje={'A': '$5$', 'B': '$5\\sqrt2$', 'C': '$5\\sqrt3$', 'D': '$10$'}, poprawna='A',
   bledy={'B': 'To wysokość przy kącie rozwarcia $90^\\circ$.', 'C': 'To promień podstawy: naprzeciw kąta $60^\\circ$ leży promień.', 'D': 'To długość tworzącej, a nie wysokość.'},
   hint=['Wysokość dzieli kąt rozwarcia na połowy: tworząca tworzy z wysokością kąt $60^\\circ$.', '$H=l\\cos60^\\circ$.'],
   rozwiazanie='$H=10\\cdot\\frac12=5$.')

tw('27', 2, 'Dane są dwa zbiory: $X=\\{-2,-1,0,1,2,3\\}$ oraz $Y=\\{-3,-2,-1,0,1\\}$. Losujemy jedną liczbę ze zbioru $X$, a następnie jedną liczbę ze zbioru $Y$ i tworzymy uporządkowaną parę $(x,y)$.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że wylosujemy parę $(x,y)$ spełniającą warunek $x\\cdot y\\gt0$.** ' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik $P(A)=\\frac{3}{10}$.'}, {'pkt': 1, 'kryterium': '$|\\Omega|=30$ (lub pełna tabela) albo poprawne wypisanie zdarzeń sprzyjających, albo $|A|=9$.'}],
   odpowiedz='$\\frac{3}{10}$', hint=['Iloczyn jest dodatni, gdy obie liczby mają ten sam znak (i żadna nie jest zerem).', 'Policz osobno: obie ujemne, obie dodatnie.'],
   rozwiazanie='$|\\Omega|=6\\cdot5=30$. Obie ujemne: $2\\cdot3=6$; obie dodatnie: $3\\cdot1=3$. $P(A)=\\frac{9}{30}=\\frac3{10}$.')

tw('28', 1, WYB + '\n\nWszystkich liczb naturalnych trzycyfrowych nieparzystych, w których zapisie dziesiętnym występuje dokładnie jeden raz cyfra $5$, jest',
   opcje={'A': '$68$', 'B': '$72$', 'C': '$140$', 'D': '$162$'}, poprawna='C',
   bledy={'A': 'To tylko liczby, które nie kończą się piątką.', 'B': 'To tylko liczby zakończone piątką.', 'D': 'To liczby, w których piątka występuje co najmniej raz.'},
   hint=['Rozważ osobno liczby zakończone cyfrą $5$ i pozostałe.', 'Kończy się na $5$: $8\\cdot9$; inaczej: ostatnia z $\\{1,3,7,9\\}$, a piątka na miejscu setek albo dziesiątek.'],
   rozwiazanie='$8\\cdot9+(9\\cdot4+8\\cdot4)=72+68=140$.')

tw('29', 1, 'Średnia arytmetyczna czterech liczb: $a,b,c,d$, jest równa $8$.\n\n' + WYB + '\n\nŚrednia arytmetyczna ośmiu liczb: $a-1,\\ a+5,\\ b-1,\\ b+5,\\ c-1,\\ c+5,\\ d-1,\\ d+5$, jest równa',
   opcje={'A': '$8$', 'B': '$10$', 'C': '$12$', 'D': '$20$'}, poprawna='B',
   bledy={'A': 'Zmiany $-1$ i $+5$ nie znoszą się: średnio każda liczba rośnie o $2$.', 'C': 'Do średniej dodajemy średnią ze zmian $\\frac{-1+5}{2}=2$, a nie $4$.', 'D': 'Suma ośmiu liczb, czyli $80$, dzielimy przez $8$, a nie przez $4$.'},
   hint=['$a+b+c+d=32$.', 'Suma ośmiu liczb: $2\\cdot32+4\\cdot4$.'],
   rozwiazanie='$\\frac{64+16}{8}=10$.')

tw('30', 3, 'W tabeli zestawiono liczbę punktów uzyskanych przez $30$ uczniów pewnej klasy za rozwiązanie jednego z zadań ze sprawdzianu z matematyki.\n\n| Liczba punktów | 0 | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|---|\n| Liczba uczniów | 3 | 4 | 5 | 7 | 8 | 3 |\n\n' + UZ, schemat=SCH3,
   luki=[luka('1. Wynik niższy od średniej arytmetycznej liczby punktów uzyskało dokładnie … uczniów tej klasy:', '12'), luka('2. Mediana liczby punktów jest równa', '3'), luka('3. Dominanta liczby punktów jest równa', '4')],
   bledy_luk={'1': {'19': 'Średnia jest równa około $2{,}73$, więc wynik $3$ nie jest od niej niższy.'}, '2': {'2,5': 'Mediana to średnia $15.$ i $16.$ wyniku po uporządkowaniu; oba są równe $3$.', '3,5': 'Mediana to średnia $15.$ i $16.$ wyniku; oba są równe $3$.'}, '3': {'8': 'Dominanta to wartość, a nie liczba uczniów.'}},
   hint=['Średnia: $\\frac{0\\cdot3+1\\cdot4+2\\cdot5+3\\cdot7+4\\cdot8+5\\cdot3}{30}$.', 'Mediana przy $30$ wynikach: średnia $15.$ i $16.$ wyniku.'],
   rozwiazanie='Średnia $\\frac{82}{30}\\approx2{,}73$, poniżej: $3+4+5=12$; $15.$ i $16.$ wynik to $3$, mediana $3$; dominanta $4$.')

tw('31', 1, 'Producent plecaków ustalił, że roczny zysk $\\mathcal Z$ ze sprzedaży plecaków P10 wyraża się wzorem $$\\mathcal Z(x)=(300+20x)(25-x),$$ gdzie $x$ to kwota obniżki ceny plecaka (w pełnych złotych), $1\\le x\\le20$, a $\\mathcal Z$ – roczny zysk w złotych.\n\n' + WYB + '\n\nRoczny zysk $\\mathcal Z$ będzie największy dla $x$ równego',
   opcje={'A': '$1$', 'B': '$5$', 'C': '$10$', 'D': '$20$'}, poprawna='B',
   bledy={'A': 'Zysk rośnie aż do $x=5$, więc najmniejsza obniżka nie daje największego zysku.', 'C': 'Dla $x=10$ zysk wynosi $7500$ zł, a dla $x=5$ – $8000$ zł.', 'D': 'Pierwsze miejsce zerowe to $-15$, a nie $15$.'},
   hint=['Miejsca zerowe funkcji $\\mathcal Z$: $-15$ i $25$.', 'Parabola ma ramiona w dół; wierzchołek leży w środku między miejscami zerowymi.'],
   rozwiazanie='$p=\\frac{-15+25}{2}=5\\in[1,20]$.')

# ---------- kontrola rachunków ----------
assert sorted(x for x in range(-20, 20) if abs(x + 3) == 5) == [-8, 2] and -8 * 2 == -16
assert math.isclose(243 * 27 ** (2 / 3), 3 ** 7)
assert math.isclose(3 * math.log2(5), math.log2(125)) and math.isclose(3 + math.log2(5), math.log2(40))
assert math.isclose((math.sqrt(5) - 2) ** 2 + math.sqrt(80), 9)
assert all(((7 * k + 2) ** 2 - (7 * l + 5) ** 2) % 7 == 0 for k in range(-5, 6) for l in range(-5, 6))
assert max(x for x in range(-50, 50) if 4 - Fr(3 - 2 * x, 5) >= x) == 5
assert sorted(x for x in range(-20, 20) if x * (x - 2) ** 2 * (x * x + 4) == 0) == [0, 2]
x = 800; y = 1250 - x; assert Fr(8, 10) * y == Fr(1, 2) * Fr(9, 10) * x
assert [x for x in range(-10, 10) if x * (x + 2) <= 4 * x + 3] == [-1, 0, 1, 2, 3]
f10 = lambda x: x + 4 if -4 <= x <= -2 else (2 if -2 < x <= 1 else -2 * x + 4)
xs = [i / 100 for i in range(-400, 300)]; assert min(f10(t) for t in xs) > -2 and max(f10(t) for t in xs) == 2 and f10(2) == 0
assert all((f10(t) > 0) == (-4 < t < 2) for t in xs) and all((f10(t) == 2) == (-2 <= t <= 1) for t in xs)
assert all(((k / 3) < -1) == (k < -3) for k in range(-10, 10))
fq = lambda x: -2 * (x - 2) ** 2 + 18; assert fq(0) == 10 and fq(5) == 0 and fq(-1) == 0
a = lambda n: 2 * n * n + 2 * n; assert a(1) + a(2) + a(3) == 40 and a(2) + a(3) + a(4) == 76 and all(a(n) % 4 == 0 for n in range(1, 100))
r = Fr(5 - 30, 15); assert r == Fr(-5, 3) and Fr(30 + 5, 2) * 16 == 280
assert [m for m in range(-10, 10) if m * m == 8 * (m - 2)] == [4]
d = math.radians(40); assert math.isclose((math.cos(d) ** 3 + math.cos(d) * math.sin(d) ** 2) / math.sin(d), 1 / math.tan(d))
assert math.isclose(math.sqrt(1 - 25 / 64), math.sqrt(39) / 8)
assert (8 + 15 - 17) / 2 == 3 == Fr(60, 20) and 8 * 8 + 15 * 15 == 17 * 17
assert 4 * 30 / 2 == 60
assert 10 * 2 ** 2 == 40
assert Fr(-2 - 5, -3) == Fr(7, 3)
a24 = Fr(5, 2); assert 28 * a24 ** 2 == 175 and 8 * a24 ** 3 == 125
assert 4 * 18 == 72
assert math.isclose(10 * math.cos(math.radians(60)), 5)
X, Y = [-2, -1, 0, 1, 2, 3], [-3, -2, -1, 0, 1]; assert Fr(sum(1 for p in X for q in Y if p * q > 0), 30) == Fr(3, 10)
cnt = sum(1 for n in range(100, 1000) if n % 2 and str(n).count('5') == 1); assert cnt == 140
assert sum(1 for n in range(100, 1000) if n % 2 and str(n).count('5') >= 1) == 162 and sum(1 for n in range(100, 1000) if n % 10 == 5 and str(n).count('5') == 1) == 72
v = [3, 1, 4, 1]; assert Fr(sum(t - 1 + t + 5 for t in v), 8) == Fr(sum(v), 4) + 2
cnts = [3, 4, 5, 7, 8, 3]; data = sorted(p for p, c in enumerate(cnts) for _ in range(c)); mean = Fr(sum(data), 30)
assert len(data) == 30 and sum(1 for t in data if t < mean) == 12 and (data[14] + data[15]) / 2 == 3 and cnts.index(max(cnts)) == 4
Zf = lambda x: (300 + 20 * x) * (25 - x); assert max(range(1, 21), key=Zf) == 5 and Zf(5) == 8000 and Zf(10) == 7500

B.zapisz()
