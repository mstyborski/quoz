#!/usr/bin/env python3
"""Bliźniaki do arkusza PP-2026-05S. Treść autorska Q Matury; dopisuje zadania do matura/data/arkusze/PP-2026-05S.json."""
import math
from fractions import Fraction as Fr
from wspolne import Blizniaki
from rysunki import Svg, Graph

A = Blizniaki('PP-2026-05S', 'matura PP formuła 2015, maj 2026', dop='matury PP formuła 2015, maj 2026')
tw = A.tw


# ---------- rysunki ----------
def fig8():
    g = Graph(-5, 5, -5, 5, u=22)
    g.seg((-4, 3), (1, -2)); g.seg((1, -1), (4, 2))
    g.pt((-4, 3)); g.pt((1, -2)); g.pt((1, -1), True); g.pt((4, 2), True)
    g.text(g.P(2.7, 3.4), 'y = f(x)')
    return g.svg()


def fig11():
    g = Graph(-5, 5, -5, 5, u=22)
    g.angle(g.P(-3, 0), g.P(0, 0), g.P(0, 2), r=30, label='α', lr=20)
    g.seg((-5, -4 / 3), (4.5, 5))
    g.text(g.P(3.4, 2.7), 'y = f(x)')
    return g.svg()


def fig16():
    s = Svg(330, 250); A_, B, C = (30, 215), (300, 215), (300, 35)
    s.poly([A_, B, C]); s.angle(C, A_, B, r=28, label='γ', lr=17)
    s.add('<path d="M286 215 v-14 h14" fill="none" stroke="#222" stroke-width="0.9"/>'); s.dot((292, 208), r=1.4)
    s.text((20, 230), 'A'); s.text((310, 230), 'B'); s.text((310, 32), 'C')
    s.text((150, 112), '2√13', italic=False); s.text((313, 130), '4', italic=False)
    return s.svg()


def fig18():
    s = Svg(290, 290); c, r = (145, 145), 118
    P = lambda deg: (c[0] + r * math.cos(math.radians(deg)), c[1] - r * math.sin(math.radians(deg)))
    D, A_, B, C = P(90), P(215), P(290), P(335)
    s.circle(c, r); s.angle(c, A_, B, r=26)
    s.line(D, A_); s.line(D, C); s.line(c, A_); s.line(c, B); s.line(c, C, dash=True, w=1.1)
    s.angle(D, A_, C, r=30, fill='none', label='60°', lr=44); s.angle(c, B, C, r=40, fill='none', label='45°', lr=54)
    s.dot(c, r=2.4)
    s.text((D[0], D[1] - 8), 'D'); s.text((A_[0] - 12, A_[1] + 6), 'A'); s.text((B[0] + 2, B[1] + 18), 'B'); s.text((C[0] + 12, C[1] + 8), 'C'); s.text((c[0] - 4, c[1] - 10), 'O')
    return s.svg()


def fig20():
    s = Svg(340, 260); O, k = (172, 130), 7.4
    d1 = (math.cos(math.radians(35)), -math.sin(math.radians(35))); d2 = (math.cos(math.radians(-22)), -math.sin(math.radians(-22)))
    pt = lambda d, m: (O[0] + m * k * d[0], O[1] + m * k * d[1])
    A_, C, B, D = pt(d1, -15), pt(d1, 10), pt(d2, 8), pt(d2, -12)
    ext = lambda p, q, a, b: (((p[0] + (q[0] - p[0]) * a), (p[1] + (q[1] - p[1]) * a)), ((p[0] + (q[0] - p[0]) * b), (p[1] + (q[1] - p[1]) * b)))
    L = {'k': ext(A_, D, -0.35, 1.6), 'l': ext(B, C, -0.65, 1.7), 'm': ext(A_, C, -0.2, 1.3), 'n': ext(D, B, -0.25, 1.4)}
    for e in L.values(): s.line(*e)
    for p, n_, dx, dy in ((A_, 'A', -12, 0), (C, 'C', 10, 14), (B, 'B', 14, -4), (D, 'D', -10, -8), (O, 'O', 0, 20)): s.text((p[0] + dx, p[1] + dy), n_)
    for p, t, dx, dy in ((C, '10', -4, -8), (B, '8', 0, 16), (A_, '15', 9, 15)): s.text(((O[0] + p[0]) / 2 + dx, (O[1] + p[1]) / 2 + dy), t, italic=False)
    for n_, i, dx, dy in (('k', 1, 10, 4), ('l', 1, 10, 4), ('m', 0, -6, 14), ('n', 0, -8, -4)): s.text((L[n_][i][0] + dx, L[n_][i][1] + dy), n_)
    return s.svg()


def fig29():
    s = Svg(340, 146); M = (138, 30); a, b = 140, 190; th = math.atan((a / b + .5) / (math.sqrt(3) / 2)); fi = math.radians(120) - th
    K = (M[0] - a * math.sin(th), M[1] + a * math.cos(th)); L = (M[0] + b * math.sin(fi), M[1] + b * math.cos(fi))
    d = (-(L[1] - M[1]) / b, (L[0] - M[0]) / b); t = ((K[0] - M[0]) * (L[1] - K[1]) - (K[1] - M[1]) * (L[0] - K[0])) / (d[0] * (L[1] - K[1]) - d[1] * (L[0] - K[0]))
    N = (M[0] + t * d[0], M[1] + t * d[1]); u = ((L[0] - M[0]) / b, (L[1] - M[1]) / b)
    s.poly([K, L, M]); s.line(M, N); s.angle(M, K, N, r=30, fill='none', label='30°', lr=46)
    q = [(M[0] + 13 * d[0], M[1] + 13 * d[1]), (M[0] + 13 * (d[0] + u[0]), M[1] + 13 * (d[1] + u[1])), (M[0] + 13 * u[0], M[1] + 13 * u[1])]
    s.poly(q, close=False, w=0.9); s.dot((M[0] + 6.5 * (d[0] + u[0]), M[1] + 6.5 * (d[1] + u[1])), r=1.3)
    s.text((K[0] - 8, K[1] + 14), 'K'); s.text((L[0] + 8, L[1] + 14), 'L'); s.text((M[0], M[1] - 8), 'M'); s.text((N[0], N[1] + 18), 'N')
    s.text(((K[0] + M[0]) / 2 - 11, (K[1] + M[1]) / 2 - 3), 'a'); s.text(((L[0] + M[0]) / 2 + 9, (L[1] + M[1]) / 2 - 6), 'b')
    return s.svg()


# ---------- zadania ----------
tw('1', 1, 'Liczba $\\sqrt{\\dfrac{49}{12}}\\cdot\\sqrt3+2^{-1}$ jest równa',
   opcje={'A': '$3$', 'B': '$\\tfrac72$', 'C': '$4$', 'D': '$\\tfrac{11}2$'}, poprawna='C',
   bledy={'A': 'Potęga $2^{-1}$ jest dodatnia: $2^{-1}=\\tfrac12$.', 'B': 'Pominięto składnik $2^{-1}=\\tfrac12$.', 'D': 'Ujemny wykładnik oznacza odwrotność: $2^{-1}=\\tfrac12$. Do $\\tfrac72$ dodano $2$.'},
   hint=['Połącz pierwiastki: $\\sqrt{\\tfrac{49}{12}}\\cdot\\sqrt3=\\sqrt{\\tfrac{49}4}$.', 'Potęga o wykładniku $-1$ to odwrotność: $2^{-1}=\\tfrac12$.'], rozwiazanie='$\\sqrt{\\tfrac{49}{12}\\cdot3}+\\tfrac12=\\tfrac72+\\tfrac12=4$.')

tw('2', 1, 'Klientka wpłaciła do banku $20\\,000$ zł na lokatę dwuletnią. Po każdym rocznym okresie oszczędzania bank dolicza odsetki w wysokości $5\\%$ od kwoty bieżącego kapitału znajdującego się na lokacie – zgodnie z procentem składanym.\n\nPo dwóch latach oszczędzania łączna wartość doliczonych odsetek na tej lokacie (bez uwzględniania podatków) jest równa',
   opcje={'A': '$1000$ zł', 'B': '$2000$ zł', 'C': '$2050$ zł', 'D': '$22\\,050$ zł'}, poprawna='C',
   bledy={'A': 'To odsetki tylko za pierwszy rok.', 'B': 'Tak byłoby przy procencie prostym; w drugim roku odsetki nalicza się także od odsetek z pierwszego roku.', 'D': 'To cała kwota na lokacie. Pytanie dotyczy samych odsetek.'},
   hint=['Po roku kapitał jest równy $20\\,000\\cdot1{,}05$. W drugim roku odsetki liczy się od tej kwoty.', 'Od kwoty $20\\,000\\cdot1{,}05^2$ odejmij wpłatę.'], rozwiazanie='$20\\,000\\cdot1{,}05^2=22\\,050$ zł, więc odsetki to $2050$ zł.')

tw('3', 1, 'Liczba $\\sqrt{7\\sqrt[3]7}$ jest równa',
   opcje={'A': '$7^{\\frac16}$', 'B': '$7^{\\frac13}$', 'C': '$7^{\\frac23}$', 'D': '$7^{\\frac43}$'}, poprawna='C',
   bledy={'A': 'Pominięto czynnik $7$ pod pierwiastkiem: $7\\sqrt[3]7=7^{\\frac43}$.', 'B': 'Pod pierwiastkiem stoi $7^{1+\\frac13}=7^{\\frac43}$, a połowa liczby $\\tfrac43$ to $\\tfrac23$.', 'D': 'To wartość wyrażenia pod pierwiastkiem kwadratowym; trzeba jeszcze wyciągnąć pierwiastek.'},
   hint=['Zapisz $7\\sqrt[3]7$ jako potęgę liczby $7$.', '$7\\sqrt[3]7=7^{\\frac43}$, a $\\sqrt x=x^{\\frac12}$.'], rozwiazanie='$\\sqrt{7^{\\frac43}}=7^{\\frac43\\cdot\\frac12}=7^{\\frac23}$.')

tw('4', 1, 'Liczba $\\log_4 2-\\log_4 32$ jest równa',
   opcje={'A': '$(-2)$', 'B': '$\\left(-\\tfrac12\\right)$', 'C': '$2$', 'D': '$4$'}, poprawna='A',
   bledy={'B': 'Szukamy wykładnika $x$, dla którego $4^x=\\tfrac1{16}$; dla $x=-\\tfrac12$ potęga ma wartość $\\tfrac12$.', 'C': 'Liczba $\\tfrac2{32}$ jest mniejsza od $1$, więc jej logarytm o podstawie $4$ jest ujemny.', 'D': 'Podstawą logarytmu jest $4$: $16=4^2$, a znak wyniku jest ujemny.'},
   hint=['$\\log_a x-\\log_a y=\\log_a\\tfrac xy$.', '$\\tfrac2{32}=\\tfrac1{16}=4^{-2}$.'], rozwiazanie='$\\log_4\\tfrac2{32}=\\log_4 4^{-2}=-2$.')

tw('5', 1, 'Wartość wyrażenia $x^2-6x+9$ dla $x=\\sqrt5+3$ jest równa',
   opcje={'A': '$\\sqrt5$', 'B': '$5$', 'C': '$5+12\\sqrt5$', 'D': '$41+12\\sqrt5$'}, poprawna='B',
   bledy={'A': 'Wyrażenie jest kwadratem: $(x-3)^2=(\\sqrt5)^2=5$.', 'C': 'Błąd znaku: $-6x=-6\\sqrt5-18$, więc wyrazy z $\\sqrt5$ się redukują.', 'D': 'Tyle jest równe $x^2+6x+9$; w wyrażeniu stoi $-6x$.'},
   hint=['Rozpoznaj wzór skróconego mnożenia: $x^2-6x+9=(x-3)^2$.', 'Dla podanej liczby $x-3=\\sqrt5$.'], rozwiazanie='$x^2-6x+9=(x-3)^2=(\\sqrt5)^2=5$.')

tw('6', 1, 'Dane jest równanie\n$$2(x-4)(x-m)(3x+3)=0$$\ngdzie $x$ jest niewiadomą, natomiast $m$ jest pewną liczbą rzeczywistą. Suma wszystkich rozwiązań tego równania jest równa $0$.\n\nLiczba $m$ jest równa',
   opcje={'A': '$(-7)$', 'B': '$(-5)$', 'C': '$(-3)$', 'D': '$3$'}, poprawna='C',
   bledy={'A': 'Z równania $3x+3=0$ wynika $x=-1$, a nie $x=3$.', 'B': 'Z równania $3x+3=0$ wynika $x=-1$, a nie $x=1$.', 'D': 'Suma liczb $4$ i $-1$ to $3$, więc $m$ musi być liczbą do niej przeciwną.'},
   hint=['Wypisz rozwiązania: z każdego czynnika z niewiadomą jedno.', '$4+m+(-1)=0$.'], rozwiazanie='Rozwiązania: $4$, $m$, $-1$. Z $4+m-1=0$ mamy $m=-3$.')

tw('7', 1, 'Rozwiązaniem równania\n$$\\frac{x-1}{2x+3}=\\frac25$$\njest liczba',
   opcje={'A': '$11$', 'B': '$1$', 'C': '$(-1)$', 'D': '$\\left(-\\tfrac32\\right)$'}, poprawna='A',
   bledy={'B': 'Dla $x=1$ lewa strona jest równa $0$.', 'C': 'Błąd znaku: $2(2x+3)=4x+6$.', 'D': 'Dla $x=-\\tfrac32$ mianownik jest równy zeru, więc ta liczba nie należy do dziedziny.'},
   hint=['Pomnóż na krzyż (dla $x\\ne-\\tfrac32$).', '$5(x-1)=2(2x+3)$.'], rozwiazanie='$5x-5=4x+6\\Rightarrow x=11$; $11\\ne-\\tfrac32$, więc to rozwiązanie.')

W8 = 'Na rysunku, w układzie współrzędnych $(x,y)$, przedstawiono wykres funkcji $f$.'
tw('8', 1, 'Wskaż zdanie prawdziwe.', wstep=W8, rysunek=fig8(), szerokie=True,
   opcje={'A': 'Funkcja $f$ ma dokładnie jedno miejsce zerowe.', 'B': 'Najmniejsza wartość funkcji $f$ w przedziale $\\langle1,2\\rangle$ jest równa $(-1)$.', 'C': 'Funkcja $f$ jest malejąca w przedziale $\\langle-4,2\\rangle$.', 'D': 'Rozwiązaniem równania $f(x)=2$ jest liczba $(-3)$.'}, poprawna='D',
   bledy={'A': 'Wykres ma z osią $Ox$ dwa punkty wspólne: $(-1,0)$ i $(2,0)$.', 'B': 'Punkt $(1,-2)$ jest zamalowany, więc $f(1)=-2$.', 'C': 'W przedziale $(1,2\\rangle$ funkcja rośnie.'},
   hint=['Zamalowane kółko oznacza punkt wykresu, puste – punkt, który do wykresu nie należy.', 'Pierwszy odcinek opisuje wzór $y=-x-1$; sprawdź $x=-3$.'], rozwiazanie='Na pierwszym odcinku $f(x)=-x-1$, więc $f(-3)=2$ (D). Miejsca zerowe to $-1$ i $2$ (A fałszywe), $f(1)=-2$ (B fałszywe), a za argumentem $1$ funkcja rośnie (C fałszywe).')

tw('9', 1, 'Zbiorem wartości funkcji $f$ jest przedział', wstep=W8, rysunek=fig8(),
   opcje={'A': '$\\langle-2,3\\rangle$', 'B': '$(-2,3)$', 'C': '$\\langle-4,4)$', 'D': '$(-4,4\\rangle$'}, poprawna='A',
   bledy={'B': 'Punkty $(1,-2)$ i $(-4,3)$ są zamalowane, więc oba końce należą do zbioru.', 'C': 'To dziedzina, odczytana z osi $Ox$.', 'D': 'Zbiór wartości odczytuje się z osi $Oy$.'},
   hint=['Zbiór wartości to rzut wykresu na oś $Oy$.', 'Najniższy punkt to $(1,-2)$, a najwyższy $(-4,3)$. Oba są zamalowane.'], rozwiazanie='Wartości od $-2$ (dla $x=1$) do $3$ (dla $x=-4$), oba końce osiągane: $\\langle-2,3\\rangle$.')

tw('10', 1, 'Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości ujemne, jest przedział', wstep=W8, rysunek=fig8(),
   opcje={'A': '$\\langle-4,-1)$', 'B': '$\\langle-2,0)$', 'C': '$\\langle-1,2\\rangle$', 'D': '$(-1,2)$'}, poprawna='D',
   bledy={'A': 'Dla tych argumentów wykres leży nad osią $Ox$, więc wartości są dodatnie.', 'B': 'To przedział ujemnych wartości, odczytany z osi $Oy$. Pytanie dotyczy argumentów.', 'C': 'Dla $x=-1$ i $x=2$ wartość jest równa $0$, a zero nie jest liczbą ujemną.'},
   hint=['Szukaj argumentów, dla których wykres leży pod osią $Ox$.', 'Miejsca zerowe to $-1$ i $2$.'], rozwiazanie='Wykres leży pod osią $Ox$ między miejscami zerowymi $-1$ i $2$ (dla $x=1$ wartość to $-2$), więc $x\\in(-1,2)$.')

W11 = 'Funkcja liniowa $f$ jest określona wzorem $f(x)=ax+b$, gdzie $a$ i $b$ są pewnymi liczbami rzeczywistymi. W układzie współrzędnych $(x,y)$ przedstawiono fragment wykresu funkcji $f$. Każdy z punktów przecięcia wykresu funkcji $f$ z osiami układu współrzędnych ma obie współrzędne całkowite. Wykres funkcji $f$ jest nachylony do osi $Ox$ układu współrzędnych pod kątem o mierze $\\alpha$ (zobacz rysunek).'
tw('11', 1, 'Liczba $a$ oraz liczba $b$ we wzorze funkcji $f$ spełniają warunki:', wstep=W11, rysunek=fig11(),
   opcje={'A': '$a>0$ oraz $b>0$.', 'B': '$a>0$ oraz $b<0$.', 'C': '$a<0$ oraz $b>0$.', 'D': '$a<0$ oraz $b<0$.'}, poprawna='A',
   bledy={'B': 'Wykres przecina oś $Oy$ w punkcie $(0,2)$, więc $b=2>0$. Liczba $-3$ to miejsce zerowe.', 'C': 'Funkcja jest rosnąca, więc $a>0$.', 'D': 'Funkcja jest rosnąca, więc $a>0$, a wykres przecina oś $Oy$ powyżej zera.'},
   hint=['Znak liczby $a$ zależy od tego, czy funkcja rośnie, czy maleje.', '$b=f(0)$ – odczytaj punkt przecięcia z osią $Oy$.'], rozwiazanie='Funkcja rośnie, więc $a>0$; wykres przecina oś $Oy$ w $(0,2)$, więc $b=2>0$.')

tw('12', 1, 'Tangens kąta o mierze $\\alpha$ jest równy', wstep=W11, rysunek=fig11(),
   opcje={'A': '$\\tfrac32$', 'B': '$\\tfrac23$', 'C': '$\\left(-\\tfrac23\\right)$', 'D': '$\\left(-\\tfrac32\\right)$'}, poprawna='B',
   bledy={'A': 'Odwrócony iloraz: przyrost wartości $2$ dzielimy przez przyrost argumentów $3$.', 'C': 'Kąt $\\alpha$ jest ostry, więc jego tangens jest dodatni.', 'D': 'Kąt $\\alpha$ jest ostry, więc tangens jest dodatni; ponadto iloraz jest odwrócony.'},
   hint=['$\\operatorname{tg}\\alpha=a$ – współczynnik kierunkowy prostej.', 'Prosta przechodzi przez punkty $(-3,0)$ i $(0,2)$.'], rozwiazanie='$a=\\dfrac{2-0}{0-(-3)}=\\tfrac23$, a $\\operatorname{tg}\\alpha=a$.')

tw('13', 1, 'W chwili $t=0$ z poziomu ziemi wystrzelono pionowo do góry rakietę-zabawkę. Przyjmijmy, że wysokość $h$, na której znajduje się rakieta w danej chwili $t$, jest określona wzorem\n$$h(t)=-4{,}9t^2+19{,}6t$$\ngdzie czas $t$ jest wyrażony w sekundach (s) i zmienia się od $0$ do chwili pierwszego uderzenia rakiety o ziemię, a wysokość $h$ jest wyrażona w metrach i liczona względem poziomu ziemi.\n\nRakieta po raz pierwszy uderzy w ziemię w chwili',
   opcje={'A': '$t=2$ s', 'B': '$t=3$ s', 'C': '$t=4$ s', 'D': '$t=5$ s'}, poprawna='C',
   bledy={'A': 'W tej chwili rakieta jest najwyżej (wierzchołek paraboli).', 'B': 'Rozwiąż równanie $h(t)=0$: $t(-4{,}9t+19{,}6)=0$.', 'D': 'Rozwiąż równanie $h(t)=0$: $t=\\tfrac{19{,}6}{4{,}9}$.'},
   hint=['W chwili uderzenia o ziemię wysokość jest równa $0$.', '$t(-4{,}9t+19{,}6)=0$; rozwiązanie $t=0$ to chwila startu.'], rozwiazanie='$h(t)=0\\Leftrightarrow t=0$ lub $t=\\tfrac{19{,}6}{4{,}9}=4$. Rakieta spada na ziemię po $4$ s.')

tw('14', 1, 'Ciąg arytmetyczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. W tym ciągu $a_1=5$ oraz $a_5=-7$.\n\nDziewiąty wyraz ciągu $(a_n)$ jest równy',
   opcje={'A': '$(-14)$', 'B': '$(-16)$', 'C': '$(-19)$', 'D': '$(-22)$'}, poprawna='C',
   bledy={'A': 'Podwojono $a_5$; tymczasem $a_9=a_5+4r$.', 'B': '$a_9=a_1+8r$, a nie $a_1+7r$.', 'D': '$a_9=a_1+8r$, a nie $a_1+9r$.'},
   hint=['$a_5=a_1+4r$.', '$r=-3$; $a_9=a_1+8r$.'], rozwiazanie='$5+4r=-7\\Rightarrow r=-3$, $a_9=5+8\\cdot(-3)=-19$.')

tw('15', 1, 'Ciąg geometryczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Wyrazy czwarty i siódmy tego ciągu spełniają warunek $a_4\\cdot a_7=15$.\n\nIloczyn $a_3\\cdot a_8$ jest równy',
   opcje={'A': '$15$', 'B': '$24$', 'C': '$30$', 'D': '$225$'}, poprawna='A',
   bledy={'B': 'To iloczyn numerów wyrazów. Zapisz wyrazy przez $a_1$ i $q$.', 'C': 'Oba iloczyny mają postać $a_1^2q^9$, więc są równe.', 'D': 'Oba iloczyny mają postać $a_1^2q^9$; niczego nie podnosimy do kwadratu.'},
   hint=['Zapisz wyrazy przez $a_1$ i $q$: $a_n=a_1q^{n-1}$.', '$a_4a_7=a_1^2q^9$ i $a_3a_8=a_1^2q^9$.'], rozwiazanie='$a_3a_8=a_1q^2\\cdot a_1q^7=a_1^2q^9=a_1q^3\\cdot a_1q^6=a_4a_7=15$.')

tw('16', 1, 'Dany jest trójkąt prostokątny $ABC$, w którym bok $AC$ jest przeciwprostokątną oraz $|BC|=4$ i $|AC|=2\\sqrt{13}$. Oznaczmy kąt $BCA$ przez $\\gamma$ (zobacz rysunek).\n\nSinus kąta $\\gamma$ jest równy', rysunek=fig16(),
   opcje={'A': '$\\dfrac2{\\sqrt{13}}$', 'B': '$\\dfrac3{\\sqrt{13}}$', 'C': '$\\dfrac23$', 'D': '$\\dfrac32$'}, poprawna='B',
   bledy={'A': 'To $\\cos\\gamma$ (przyprostokątna przyległa przez przeciwprostokątną).', 'C': 'To $\\operatorname{ctg}\\gamma$, czyli iloraz przyprostokątnych.', 'D': 'To $\\operatorname{tg}\\gamma$; sinus kąta ostrego jest mniejszy od $1$.'},
   hint=['$\\sin\\gamma=\\dfrac{|AB|}{|AC|}$: przyprostokątna leżąca naprzeciw kąta $\\gamma$ przez przeciwprostokątną.', '$|AB|^2=(2\\sqrt{13})^2-4^2$.'], rozwiazanie='$|AB|=\\sqrt{52-16}=6$, $\\sin\\gamma=\\dfrac6{2\\sqrt{13}}=\\dfrac3{\\sqrt{13}}$.')

tw('17', 1, 'Kąt $\\alpha$ jest ostry i spełnia warunek $\\dfrac{2\\sin\\alpha+5\\cos\\alpha}{5\\cos\\alpha}=3$.\n\nTangens kąta $\\alpha$ jest równy',
   opcje={'A': '$\\tfrac15$', 'B': '$\\tfrac45$', 'C': '$5$', 'D': '$\\tfrac{15}2$'}, poprawna='C',
   bledy={'A': 'Odwrócony wynik: to $\\operatorname{ctg}\\alpha$.', 'B': 'Z równania $\\tfrac25\\operatorname{tg}\\alpha=2$ otrzymujemy tangens przez pomnożenie $2$ przez $\\tfrac52$, a nie przez $\\tfrac25$.', 'D': 'Pominięto składnik $\\tfrac{5\\cos\\alpha}{5\\cos\\alpha}=1$.'},
   hint=['Podziel każdy składnik licznika przez mianownik.', '$\\tfrac25\\operatorname{tg}\\alpha+1=3$.'], rozwiazanie='$\\tfrac{2\\sin\\alpha}{5\\cos\\alpha}+1=3\\Rightarrow\\tfrac25\\operatorname{tg}\\alpha=2\\Rightarrow\\operatorname{tg}\\alpha=5$.')

tw('18', 1, 'Punkty $A$, $B$, $C$ oraz $D$ leżą na okręgu o środku w punkcie $O$. Punkt $B$ leży na krótszym łuku $AC$. Kąt $CDA$ ma miarę $60^\\circ$, a kąt $COB$ ma miarę $45^\\circ$ (zobacz rysunek).\n\nMiara kąta ostrego $BOA$ jest równa', rysunek=fig18(),
   opcje={'A': '$15^\\circ$', 'B': '$60^\\circ$', 'C': '$75^\\circ$', 'D': '$120^\\circ$'}, poprawna='C',
   bledy={'A': 'Kąt środkowy $AOC$ jest dwa razy większy od wpisanego $CDA$, ma więc $120^\\circ$; dopiero od niego odejmujemy $45^\\circ$.', 'B': 'To miara kąta wpisanego $CDA$. Kąt $BOA$ jest częścią kąta środkowego $AOC$.', 'D': 'To cały kąt $AOC$; trzeba odjąć $45^\\circ$.'},
   hint=['Kąty $CDA$ (wpisany) i $COA$ (środkowy) są oparte na tym samym łuku.', '$|\\sphericalangle AOC|=120^\\circ$.'], rozwiazanie='$|\\sphericalangle AOC|=2\\cdot60^\\circ=120^\\circ$, więc $|\\sphericalangle BOA|=120^\\circ-45^\\circ=75^\\circ$.')

tw('19', 1, 'W okrąg $\\mathcal O$ o promieniu $4\\sqrt3$ wpisano trójkąt równoboczny $\\mathcal T$.\n\nBok trójkąta $\\mathcal T$ ma długość',
   opcje={'A': '$6\\sqrt3$', 'B': '$12$', 'C': '$12\\sqrt3$', 'D': '$24$'}, poprawna='B',
   bledy={'A': 'To wysokość trójkąta ($\\tfrac32R$), a nie bok.', 'C': '$a=R\\sqrt3=4\\sqrt3\\cdot\\sqrt3=4\\cdot3$.', 'D': 'Tak byłoby, gdyby okrąg o tym promieniu był wpisany w trójkąt.'},
   hint=['W trójkącie równobocznym promień okręgu opisanego to $R=\\tfrac23h=\\tfrac{a\\sqrt3}3$.', '$a=R\\sqrt3$.'], rozwiazanie='$R=\\tfrac{a\\sqrt3}3\\Rightarrow a=R\\sqrt3=4\\sqrt3\\cdot\\sqrt3=12$.')

tw('20', 1, 'Na płaszczyźnie dane są cztery proste: $k$, $l$, $m$ oraz $n$. Proste $k$ oraz $l$ są równoległe. Prosta $m$ przecina proste $k$ oraz $l$ w punktach – odpowiednio – $A$ oraz $C$. Prosta $n$ przecina proste $k$ oraz $l$ w punktach – odpowiednio – $D$ oraz $B$. Odcinki $AC$ i $BD$ przecinają się w punkcie $O$. Ponadto $|OA|=15$, $|OB|=8$ oraz $|OC|=10$ (zobacz rysunek).\n\nOdcinek $OD$ ma długość', rysunek=fig20(),
   opcje={'A': '$\\tfrac{75}4$', 'B': '$13$', 'C': '$12$', 'D': '$\\tfrac{16}3$'}, poprawna='C',
   bledy={'A': 'Bokowi $OD$ odpowiada $OB$, a bokowi $OA$ – $OC$; w tej proporcji zamieniono $OB$ z $OC$.', 'B': 'Boki trójkątów podobnych mają stały stosunek, a nie stałą różnicę.', 'D': 'Odwrócona proporcja: trójkąt $AOD$ jest większy od trójkąta $COB$.'},
   hint=['Trójkąty $AOD$ i $COB$ są podobne (kąty wierzchołkowe i naprzemianległe).', '$\\dfrac{|OD|}{|OB|}=\\dfrac{|OA|}{|OC|}$.'], rozwiazanie='$\\triangle AOD\\sim\\triangle COB$, więc $\\tfrac{|OD|}8=\\tfrac{15}{10}$ i $|OD|=12$.')

tw('21', 1, 'W układzie współrzędnych $(x,y)$ dana jest prosta $k$ o równaniu $y=-\\frac12x+3$. Prosta $l$ jest równoległa do prostej $k$ i przechodzi przez punkt $(3,1)$.\n\nProsta $l$ przecina oś $Oy$ w punkcie',
   opcje={'A': '$(0,3)$', 'B': '$\\left(0,\\tfrac52\\right)$', 'C': '$(0,1)$', 'D': '$\\left(0,-\\tfrac12\\right)$'}, poprawna='B',
   bledy={'A': 'W tym punkcie oś $Oy$ przecina prosta $k$.', 'C': 'To druga współrzędna punktu $(3,1)$, który nie leży na osi $Oy$.', 'D': 'Błąd znaku: z $1=-\\tfrac32+b$ wynika $b=1+\\tfrac32$.'},
   hint=['Proste równoległe mają ten sam współczynnik kierunkowy: $l:\\ y=-\\tfrac12x+b$.', 'Podstaw punkt $(3,1)$: $1=-\\tfrac32+b$.'], rozwiazanie='$1=-\\tfrac32+b\\Rightarrow b=\\tfrac52$; prosta przecina oś $Oy$ w $\\left(0,\\tfrac52\\right)$.')

tw('22', 1, 'Pole powierzchni całkowitej sześcianu jest równe $30$.\n\nDługość przekątnej tego sześcianu jest równa',
   opcje={'A': '$\\sqrt5$', 'B': '$\\sqrt{10}$', 'C': '$\\sqrt{15}$', 'D': '$5\\sqrt3$'}, poprawna='C',
   bledy={'A': 'To długość krawędzi, a nie przekątnej.', 'B': 'To przekątna ściany ($a\\sqrt2$), a nie sześcianu.', 'D': 'Z równania $6a^2=30$ wynika $a^2=5$, czyli $a=\\sqrt5$, a nie $a=5$.'},
   hint=['Pole powierzchni całkowitej sześcianu: $6a^2$.', 'Przekątna sześcianu: $a\\sqrt3$.'], rozwiazanie='$6a^2=30\\Rightarrow a=\\sqrt5$, przekątna $a\\sqrt3=\\sqrt{15}$.')

tw('23', 1, 'Stożek i walec mają równe wysokości. Promień podstawy stożka jest trzy razy większy od promienia podstawy walca.\n\nStosunek objętości stożka do objętości walca jest równy',
   opcje={'A': '$3$', 'B': '$1$', 'C': '$\\tfrac13$', 'D': '$\\tfrac1{27}$'}, poprawna='A',
   bledy={'B': 'Promień wchodzi do wzoru w kwadracie: $(3r)^2=9r^2$, a nie $3r^2$.', 'C': 'Tak byłoby przy równych promieniach.', 'D': 'Zamieniono promienie: to stożek ma promień trzy razy większy.'},
   hint=['$V_{st}=\\tfrac13\\pi R^2h$, $V_w=\\pi r^2h$.', '$R=3r$, więc $R^2=9r^2$.'], rozwiazanie='$\\dfrac{\\tfrac13\\pi(3r)^2h}{\\pi r^2h}=\\dfrac93=3$.')

tw('24', 1, 'Wszystkich liczb naturalnych trzycyfrowych parzystych, w których zapisie dziesiętnym występują tylko cyfry $0,1,2,3,4,5$ (np.: $312$, $444$), jest',
   opcje={'A': '$6\\cdot6\\cdot6$', 'B': '$6\\cdot6\\cdot3$', 'C': '$5\\cdot6\\cdot3$', 'D': '$5\\cdot6\\cdot6$'}, poprawna='C',
   bledy={'A': 'Pierwsza cyfra nie może być zerem, a ostatnia musi być parzysta.', 'B': 'Pierwsza cyfra nie może być zerem: zostaje $5$ możliwości.', 'D': 'Ostatnia cyfra liczby parzystej to jedna z trzech: $0,2,4$.'},
   hint=['Rozważ kolejno cyfry setek, dziesiątek i jedności.', 'Setki: bez zera ($5$), dziesiątki: dowolna ($6$), jedności: $0$, $2$ lub $4$ ($3$).'], rozwiazanie='Setki: $5$ możliwości (bez $0$), dziesiątki: $6$, jedności: $0,2,4$ – $3$. Razem $5\\cdot6\\cdot3$.')

tw('25', 1, 'Średnia arytmetyczna trzech liczb: $a,b,c$, jest równa $4$. Średnia arytmetyczna pięciu liczb: $d,e,f,g,h$, jest równa $6{,}4$.\n\nŚrednia arytmetyczna ośmiu liczb: $a,b,c,d,e,f,g,h$, jest równa',
   opcje={'A': '$6$', 'B': '$5{,}5$', 'C': '$5{,}2$', 'D': '$5$'}, poprawna='B',
   bledy={'A': 'Suma wszystkich liczb to $3\\cdot4+5\\cdot6{,}4=44$; podziel ją przez $8$.', 'C': 'To średnia dwóch średnich. Grupy mają różną liczebność, więc nie wolno ich tak uśredniać.', 'D': 'Suma wszystkich liczb to $3\\cdot4+5\\cdot6{,}4=44$, a nie $40$.'},
   hint=['Ze średniej odtwórz sumę: suma $=$ średnia $\\cdot$ liczba liczb.', '$a+b+c=12$, $d+e+f+g+h=32$.'], rozwiazanie='$\\dfrac{12+32}8=\\dfrac{44}8=5{,}5$.')

tw('26', 2, '**Rozwiąż nierówność**\n$$2x^2+3x\\le8x+12$$',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $x\\in\\left\\langle-\\tfrac32,4\\right\\rangle$.'}, {'pkt': 1, 'kryterium': 'Obliczenie pierwiastków trójmianu $2x^2-5x-12$: $x_1=-\\tfrac32$, $x_2=4$.'}],
   hint=['Przenieś wszystko na lewą stronę: $2x^2-5x-12\\le0$.', '$\\Delta=25+96=121$.'], rozwiazanie='$2x^2-5x-12\\le0$, $\\Delta=121$, $x_1=\\tfrac{5-11}4=-\\tfrac32$, $x_2=\\tfrac{5+11}4=4$. Ramiona w górę: $x\\in\\left\\langle-\\tfrac32,4\\right\\rangle$.')

tw('27', 2, '**Wykaż, że dla każdej liczby rzeczywistej $a$ i dla każdej liczby rzeczywistej $b$ prawdziwa jest nierówność**\n$$a(a-2b)\\ge b(2a-5b)$$',
   schemat=[{'pkt': 2, 'kryterium': 'Przekształcenie do postaci $(a-2b)^2+b^2\\ge0$ i uzasadnienie (suma liczb nieujemnych) – lub równoważne rozumowanie z wyróżnikiem.'}, {'pkt': 1, 'kryterium': 'Przekształcenie do postaci $(a-2b)^2+b^2\\ge0$ (bez uzasadnienia) albo obliczenie $\\Delta=-4b^2$ dla trójmianu zmiennej $a$.'}],
   hint=['Przenieś wszystko na lewą stronę i uporządkuj: $a^2-4ab+5b^2\\ge0$.', 'Zapisz $5b^2=4b^2+b^2$ i rozpoznaj kwadrat różnicy.'], rozwiazanie='$a^2-2ab\\ge2ab-5b^2\\Leftrightarrow a^2-4ab+4b^2+b^2\\ge0\\Leftrightarrow(a-2b)^2+b^2\\ge0$. Oba składniki są nieujemne, więc nierówność zachodzi dla wszystkich $a,b$.')

tw('28', 2, 'Na koncert w pewnym klubie sprzedawano bilety: normalny – $45$ zł, ulgowy – $30$ zł. Na ten koncert sprzedano łącznie $150$ biletów. Po opłaceniu kosztów związanych z organizacją koncertu w wysokości $20\\%$ wpływów ze sprzedaży biletów organizatorom pozostały $4632$ zł.\n\n**Oblicz liczbę biletów ulgowych sprzedanych na ten koncert.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $64$ bilety ulgowe.'}, {'pkt': 1, 'kryterium': 'Układ równań, np. $x+y=150$ i $0{,}8(45x+30y)=4632$, albo równoważne równanie z jedną niewiadomą.'}],
   hint=['Po odjęciu $20\\%$ kosztów zostało $80\\%$ wpływów: wpływy $=\\tfrac{4632}{0{,}8}$.', 'Oznacz liczbę biletów ulgowych przez $y$: $45(150-y)+30y=5790$.'], rozwiazanie='Wpływy: $\\tfrac{4632}{0{,}8}=5790$ zł. $45(150-y)+30y=5790\\Rightarrow6750-15y=5790\\Rightarrow y=64$.')

tw('29', 2, 'Dany jest trójkąt $KLM$, w którym $|KM|=a$ oraz $|LM|=b$. Punkt $N$ leży na boku $KL$, przy czym $|\\sphericalangle KMN|=30^\\circ$ i $|\\sphericalangle NML|=90^\\circ$ (zobacz rysunek).\n\n**Wykaż, że stosunek pola trójkąta $KNM$ do pola trójkąta $NLM$ jest równy $\\dfrac a{2b}$.**', rysunek=fig29(),
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 1, 'kryterium': 'Zapisanie pól obu trójkątów z użyciem wspólnego boku $MN$: $\\tfrac12\\cdot a\\cdot|MN|\\cdot\\sin30^\\circ$ oraz $\\tfrac12\\cdot b\\cdot|MN|$.'}],
   hint=['Oba trójkąty mają wspólny bok $MN$ i znany kąt przy wierzchołku $M$.', 'Użyj wzoru $P=\\tfrac12xy\\sin\\varphi$; drugi trójkąt jest prostokątny.'], rozwiazanie='$P_{KNM}=\\tfrac12\\cdot a\\cdot|MN|\\cdot\\sin30^\\circ=\\tfrac14a|MN|$, $P_{NLM}=\\tfrac12\\cdot b\\cdot|MN|$, więc $\\dfrac{P_{KNM}}{P_{NLM}}=\\dfrac{\\frac14a}{\\frac12b}=\\dfrac a{2b}$.')

tw('30', 2, 'Dany jest ostrosłup prawidłowy czworokątny, w którym przekątna podstawy ma długość $4\\sqrt3$. Krawędź boczna tego ostrosłupa jest nachylona do płaszczyzny podstawy pod kątem $60^\\circ$.\n\n**Oblicz objętość tego ostrosłupa.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $V=48$.'}, {'pkt': 1, 'kryterium': 'Obliczenie wysokości $H=6$ albo pola podstawy $P=24$.'}],
   hint=['Kąt krawędzi bocznej z podstawą leży w trójkącie: wysokość, krawędź boczna i połowa przekątnej ($2\\sqrt3$).', 'Pole kwadratu przez przekątną: $P=\\tfrac{d^2}2$.'], rozwiazanie='$H=2\\sqrt3\\cdot\\operatorname{tg}60^\\circ=6$, $P=\\tfrac{(4\\sqrt3)^2}2=24$, $V=\\tfrac13\\cdot24\\cdot6=48$.')

tw('31', 2, 'Dane są dwa zbiory cyfr: $X=\\{2,4,6,8\\}$ oraz $Y=\\{1,3,5,7,9\\}$. Losujemy jedną cyfrę ze zbioru $X$, a następnie losujemy jedną cyfrę ze zbioru $Y$. Następnie zapisujemy liczbę dwucyfrową w ten sposób, że cyfra wylosowana ze zbioru $X$ jest cyfrą dziesiątek, a cyfra wylosowana ze zbioru $Y$ jest cyfrą jedności tej liczby dwucyfrowej.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że otrzymana w ten sposób liczba dwucyfrowa będzie podzielna przez $3$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $P(A)=\\tfrac7{20}$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $|\\Omega|=20$ albo wypisanie wszystkich $7$ zdarzeń sprzyjających.'}],
   hint=['$|\\Omega|=4\\cdot5$.', 'Liczba dzieli się przez $3$, gdy dzieli się przez $3$ suma jej cyfr. Sprawdź osobno każdą cyfrę dziesiątek.'], rozwiazanie='$|\\Omega|=4\\cdot5=20$. Liczby podzielne przez $3$: $21,27,45,63,69,81,87$, więc $|A|=7$ i $P(A)=\\tfrac7{20}$.')

tw('32', 4, 'W układzie współrzędnych $(x,y)$ wykresem funkcji kwadratowej $f$ jest parabola o wierzchołku w punkcie $W=(4,6)$. Funkcja kwadratowa $g$ jest określona za pomocą funkcji $f$ wzorem $g(x)=f(x+2)$. Jednym z miejsc zerowych funkcji $g$ jest liczba $0$.\n\n**Wyznacz wzór funkcji $f$ w postaci ogólnej.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $f(x)=-\\tfrac32x^2+12x-18$.'}, {'pkt': 3, 'kryterium': 'Spełnienie kryterium za 2 pkt i obliczenie jednego ze współczynników: $a=-\\tfrac32$ lub $b=12$, lub $c=-18$.'}, {'pkt': 2, 'kryterium': 'Zapis $f(x)=a(x-4)^2+6$ oraz stwierdzenie, że $2$ jest miejscem zerowym $f$ (lub postać $f(x)=a(x-2)(x-6)$).'}, {'pkt': 1, 'kryterium': 'Zapis $f(x)=a(x-4)^2+6$ albo stwierdzenie, że $f(2)=0$.'}],
   hint=['$g(x)=f(x+2)$, więc $g(0)=f(2)$ – liczba $2$ jest miejscem zerowym funkcji $f$.', 'Postać kanoniczna: $f(x)=a(x-4)^2+6$; wykorzystaj $f(2)=0$.'], rozwiazanie='$f(x)=a(x-4)^2+6$. $g(0)=f(2)=4a+6=0\\Rightarrow a=-\\tfrac32$. $f(x)=-\\tfrac32(x-4)^2+6=-\\tfrac32x^2+12x-18$.')

tw('33', 4, 'Ciąg arytmetyczny $(a_n)$ jest określony wzorem $a_n=2n+4$ dla każdej liczby naturalnej $n\\ge1$. Trzywyrazowy ciąg $(a_1,a_7,a_k)$ jest geometryczny.\n\n**Oblicz $k$ oraz sumę $S_k$ początkowych $k$ wyrazów ciągu arytmetycznego $(a_n)$.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawne wyniki: $k=25$, $S_k=750$.'}, {'pkt': 3, 'kryterium': 'Obliczenie $k=25$ albo sumy $S_k=750$.'}, {'pkt': 2, 'kryterium': 'Wyznaczenie wyrazów $(6,18,54)$ albo równanie $18^2=6(2k+4)$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $a_1=6$, $a_7=18$ albo zapis $a_7^2=a_1\\cdot a_k$.'}],
   hint=['$a_1=6$, $a_7=18$; w ciągu geometrycznym $a_7^2=a_1\\cdot a_k$.', '$324=6(2k+4)$; potem $S_k=\\tfrac{a_1+a_k}2\\cdot k$.'], rozwiazanie='$a_1=6$, $a_7=18$, $a_k=2k+4$. $18^2=6(2k+4)\\Rightarrow54=2k+4\\Rightarrow k=25$. $a_{25}=54$, $S_{25}=\\tfrac{6+54}2\\cdot25=750$.')

tw('34', 5, 'W układzie współrzędnych $(x,y)$ punkty $A=(-1,-3)$ i $B=(9,-1)$ są wierzchołkami trójkąta równoramiennego $ABC$, w którym $|AC|=|BC|$. Wierzchołek $C$ leży na osi $Oy$ układu współrzędnych.\n\n**Oblicz współrzędne wierzchołka $C$ oraz pole trójkąta $ABC$.**',
   schemat=[{'pkt': 5, 'kryterium': 'Poprawne wyniki: $C=(0,18)$, $P_{ABC}=104$.'}, {'pkt': 4, 'kryterium': 'Obliczenie $C=(0,18)$ oraz $|AB|=2\\sqrt{26}$ (lub wysokości $|CM|=4\\sqrt{26}$, gdzie $M$ – środek $AB$).'}, {'pkt': 3, 'kryterium': 'Obliczenie współrzędnych $C=(0,18)$.'}, {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą, np. $1+(y+3)^2=81+(y+1)^2$, albo równanie symetralnej odcinka $AB$.'}, {'pkt': 1, 'kryterium': 'Zapis $C=(0,y)$ i wyrażenie $|AC|$ lub $|BC|$ albo wyznaczenie środka $M=(4,-2)$ odcinka $AB$.'}],
   hint=['$C=(0,y)$; z równości $|AC|=|BC|$ ułóż równanie (kwadraty odległości).', 'Pole: $\\tfrac12|AB|\\cdot|CM|$, gdzie $M$ jest środkiem odcinka $AB$.'], rozwiazanie='$1+(y+3)^2=81+(y+1)^2\\Rightarrow4y=72\\Rightarrow C=(0,18)$. $M=(4,-2)$, $|AB|=\\sqrt{100+4}=2\\sqrt{26}$, $|CM|=\\sqrt{16+400}=4\\sqrt{26}$. $P=\\tfrac12\\cdot2\\sqrt{26}\\cdot4\\sqrt{26}=104$.')


# ---------- sprawdzenie wyników ----------
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(B[n]['pkt'] == A.orig[n]['pkt'] and B[n]['typ'] == A.orig[n]['typ'] for n in B)
assert ''.join(B[str(n)]['poprawna'] for n in range(1, 26)) == 'CCCABCADADABCCABCCBCBCACB'
near = lambda a, b: abs(a - b) < 1e-9; s = math.sqrt
assert near(s(49 / 12) * s(3) + .5, 4) and Fr(20000) * Fr(105, 100) ** 2 - 20000 == 2050 and near(s(7 * 7 ** (1 / 3)), 7 ** (2 / 3)) and near(math.log(2, 4) - math.log(32, 4), -2)
x = s(5) + 3; assert near(x * x - 6 * x + 9, 5) and near(x * x + 6 * x + 9, 41 + 12 * s(5)) and near(x * x + 6 * s(5) - 18 + 9, 5 + 12 * s(5))
assert 4 + (-3) + (-1) == 0 and Fr(11 - 1, 2 * 11 + 3) == Fr(2, 5)
f8 = lambda x: -x - 1 if -4 <= x <= 1 else x - 2 if 1 < x < 4 else None
D8 = [Fr(i, 10) for i in range(-60, 61) if f8(Fr(i, 10)) is not None]; assert f8(-3) == 2 and [x for x in D8 if f8(x) == 0] == [-1, 2] and f8(1) == -2 == min(map(f8, D8)) and max(map(f8, D8)) == 3 and all((f8(x) < 0) == (-1 < x < 2) for x in D8)
assert Fr(2, 3) * -3 + 2 == 0 and near(-4.9 * 16 + 19.6 * 4, 0) and 5 + 4 * -3 == -7 and 5 + 8 * -3 == -19 and 3 + 6 == 2 + 7 == 9
assert 52 - 16 == 36 and near(6 / (2 * s(13)), 3 / s(13)) and Fr(2, 5) * 5 + 1 == 3 and 2 * 60 - 45 == 75 and near(12 / s(3), 4 * s(3)) and Fr(8 * 15, 10) == 12 and Fr(-3, 2) + Fr(5, 2) == 1
assert 6 * 5 == 30 and near(s(5) * s(3), s(15)) and Fr(9, 3) == 3 and sum(set(str(n)) <= set('012345') and n % 2 == 0 for n in range(100, 1000)) == 90 == 5 * 6 * 3 and (3 * 4 + 5 * Fr(64, 10)) / 8 == Fr(11, 2)
assert all((2 * x * x + 3 * x <= 8 * x + 12) == (Fr(-3, 2) <= x <= 4) for x in [Fr(i, 4) for i in range(-40, 41)])
assert all(a * (a - 2 * b) - b * (2 * a - 5 * b) == (a - 2 * b) ** 2 + b * b for a in range(-5, 6) for b in range(-5, 6))
assert Fr(8, 10) * (45 * 86 + 30 * 64) == 4632 and 86 + 64 == 150 and near(2 * s(3) * s(3), 6) and Fr(48, 2) * 6 / 3 == 48
assert [10 * a + b for a in (2, 4, 6, 8) for b in (1, 3, 5, 7, 9) if (10 * a + b) % 3 == 0] == [21, 27, 45, 63, 69, 81, 87]
f32 = lambda x: Fr(-3, 2) * x * x + 12 * x - 18; assert f32(4) == 6 and f32(2) == 0 and all(f32(x) == Fr(-3, 2) * (x - 4) ** 2 + 6 for x in range(9))
a33 = lambda n: 2 * n + 4; assert a33(7) ** 2 == a33(1) * a33(25) and sum(map(a33, range(1, 26))) == 750
assert 1 + 21 ** 2 == 81 + 19 ** 2 and Fr(abs(10 * 21 - 2 * 1), 2) == 104
# zad. 29: stosunek pól na współrzędnych (M w początku układu, ML poziomo)
for a, b in ((3, 5), (4, 2)):
    K, L = (a * math.cos(math.radians(240)), a * math.sin(math.radians(240))), (b, 0); t = -K[0] / (b - K[0]); N = (0, K[1] * (1 - t)); assert near((abs(K[0] * N[1]) / 2) / (b * abs(N[1]) / 2), a / (2 * b))

A.zapisz()
