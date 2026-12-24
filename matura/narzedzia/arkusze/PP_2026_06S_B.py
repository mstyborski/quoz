#!/usr/bin/env python3
"""Bliźniaki do arkusza PP-2026-06S. Treść autorska Q Matury; dopisuje zadania do matura/data/arkusze/PP-2026-06S.json."""
import itertools, math
from fractions import Fraction as Fr
from statistics import median
from wspolne import Blizniaki
from rysunki import Svg, Graph, bar_chart

A = Blizniaki('PP-2026-06S', 'matura PP formuła 2015, czerwiec 2026', dop='matury PP formuła 2015, czerwiec 2026')
tw = A.tw


# ---------- rysunki ----------
def fig7():
    g = Graph(-5, 5, -4, 4, u=22)
    g.seg((-4, 2), (-1, -1)); g.seg((-1, 0), (1, -2)); g.seg((1, -2), (5, 2))
    g.pt((-4, 2), True); g.pt((-1, -1)); g.pt((-1, 0), True); g.pt((5, 2))
    g.text(g.P(2.6, 2.4), 'y = f(x)')
    return g.svg()


def fig16():
    s = Svg(280, 280); c, r = (140, 140), 110
    P = lambda deg: (c[0] + r * math.cos(math.radians(deg)), c[1] - r * math.sin(math.radians(deg)))
    B, D, A_, C = P(103), P(283), P(333), P(208)
    s.circle(c, r); s.angle(C, B, A_, r=24)
    s.line(B, D); s.line(B, A_); s.line(B, C); s.line(C, A_)
    s.angle(B, D, A_, r=36, fill='none', label='25°', lr=52); s.dot(c, r=2.4)
    s.text((B[0] - 2, B[1] - 8), 'B'); s.text((D[0] + 2, D[1] + 18), 'D'); s.text((A_[0] + 11, A_[1] + 6), 'A'); s.text((C[0] - 11, C[1] + 8), 'C'); s.text((c[0] - 12, c[1] + 4), 'S')
    return s.svg()


def fig18():
    s = Svg(350, 220); u, th = 21, math.radians(25); A_ = (24, 180)
    P = lambda x, y: (A_[0] + x * u, A_[1] - y * u)
    L = 6 * math.cos(th) + math.sqrt((6 * math.cos(th)) ** 2 - 11); E_l = L * 9 / 6
    B, D = P(6, 0), P(9, 0); C, E = P(L * math.cos(th), L * math.sin(th)), P(E_l * math.cos(th), E_l * math.sin(th))
    s.line(A_, P(14.5, 0)); s.line(A_, P(16 * math.cos(th), 16 * math.sin(th)))
    for p, q in ((B, C), (D, E)):
        d = (q[0] - p[0], q[1] - p[1]); s.line((p[0] - 0.2 * d[0], p[1] - 0.2 * d[1]), (q[0] + 0.2 * d[0], q[1] + 0.2 * d[1]))
    for p, n_, dx, dy in ((A_, 'A', -6, 16), (B, 'B', -10, -6), (D, 'D', -10, -6), (C, 'C', -10, -6), (E, 'E', -10, -6)):
        s.text((p[0] + dx, p[1] + dy), n_)
    s.text(((A_[0] + B[0]) / 2, A_[1] + 18), '6', italic=False); s.text(((B[0] + D[0]) / 2 + 2, A_[1] + 18), '3', italic=False)
    s.text(((B[0] + C[0]) / 2 + 10, (B[1] + C[1]) / 2 + 6), '5', italic=False)
    s.text((C[0] + (C[0] - B[0]) * 0.2 + 9, C[1] + (C[1] - B[1]) * 0.2 + 4), 'k'); s.text((E[0] + (E[0] - D[0]) * 0.2 + 9, E[1] + (E[1] - D[1]) * 0.2 + 4), 'l')
    return s.svg()


def fig30():
    s = Svg(280, 210); K, P, M = (36, 185), (136, 185), (136, 35); R = ((K[0] + M[0]) / 2, (K[1] + M[1]) / 2); L = (P[0] + math.dist(P, R), 185)
    s.angle(L, K, R, r=32); s.angle(R, L, M, r=20)
    s.poly([K, L, M]); s.line(M, P, dash=True, w=1); s.line(R, P, w=2.4); s.line(R, L, dash=True, w=1); s.dot(R, r=2)
    s.add(f'<path d="M{P[0]} {P[1] - 12} h12 v12" fill="none" stroke="#222" stroke-width="0.9"/>')
    for p, n_, dx, dy in ((K, 'K', -8, 16), (L, 'L', 8, 16), (M, 'M', 0, -8), (P, 'P', 0, 18), (R, 'R', -12, -2)): s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


def fig33():
    s = Svg(230, 280); rx, ry, h = 60, 13, 208; c1, c2 = (110, 34), (110, 34 + h)
    A_, B = (51, c2[1] + 3), (169, c2[1] - 3); D = (A_[0], A_[1] - h)
    s.add(f'<polygon points="{D[0]},{D[1]} {A_[0]},{A_[1]} {B[0]},{B[1]}" fill="#e6e6e6" stroke="none"/>')
    s.ellipse(c1, rx, ry); s.ellipse(c2, rx, ry, dash_back=True)
    s.line((c1[0] - rx, c1[1]), (c2[0] - rx, c2[1])); s.line((c1[0] + rx, c1[1]), (c2[0] + rx, c2[1]))
    s.line(D, A_, w=1.6); s.line(A_, B, w=1.6); s.line(D, B, w=1.6); s.angle(B, D, A_, r=24, fill='none', label='60°', lr=40)
    s.text((D[0] - 13, D[1] + 2), 'D'); s.text((A_[0] - 12, A_[1] + 12), 'A'); s.text((B[0] + 14, B[1] + 8), 'B'); s.text((122, 128), '8', italic=False)
    return s.svg()


OCENY = [2, 4, 6, 7, 4, 1]

# ---------- zadania ----------
tw('1', 1, 'Liczba $\\dfrac{\\sqrt[3]{-125}+\\sqrt[3]8}{\\sqrt[5]{-32}}$ jest równa',
   opcje={'A': '$\\left(-\\tfrac32\\right)$', 'B': '$\\tfrac23$', 'C': '$\\tfrac32$', 'D': '$\\tfrac72$'}, poprawna='C',
   bledy={'A': 'Licznik $-3$ i mianownik $-2$ są ujemne, więc iloraz jest dodatni.', 'B': 'Odwrócony iloraz: licznik to $-5+2=-3$, a mianownik $-2$.', 'D': 'Pierwiastek $\\sqrt[3]8=2$ jest dodatni, więc licznik to $-5+2=-3$.'},
   hint=['Pierwiastek nieparzystego stopnia z liczby ujemnej jest ujemny.', '$\\sqrt[3]{-125}=-5$, $\\sqrt[3]8=2$, $\\sqrt[5]{-32}=-2$.'], rozwiazanie='$\\dfrac{-5+2}{-2}=\\dfrac{-3}{-2}=\\dfrac32$.')

tw('2', 1, 'Liczba $\\dfrac{25^3}{5^{-12}}$ jest równa',
   opcje={'A': '$25^{-3}$', 'B': '$25^9$', 'C': '$25^{15}$', 'D': '$25^{18}$'}, poprawna='B',
   bledy={'A': 'Dzielenie przez $5^{-12}$ to mnożenie przez $5^{12}$, więc wykładnik rośnie.', 'C': 'Dodano wykładniki potęg o różnych podstawach; $5^{12}=25^6$.', 'D': 'To wykładnik potęgi liczby $5$: $5^{18}=25^9$.'},
   hint=['Sprowadź do jednej podstawy: $25=5^2$.', '$\\dfrac{5^6}{5^{-12}}=5^{18}$; zapisz wynik jako potęgę liczby $25$.'], rozwiazanie='$\\dfrac{5^6}{5^{-12}}=5^{18}=25^9$.')

tw('3', 1, 'Liczba $\\log_3\\sqrt[4]{27}$ jest równa',
   opcje={'A': '$12$', 'B': '$\\tfrac43$', 'C': '$\\tfrac34$', 'D': '$\\tfrac1{12}$'}, poprawna='C',
   bledy={'A': 'Pierwiastek czwartego stopnia to potęga o wykładniku $\\tfrac14$, a nie $4$.', 'B': 'Odwrócony wykładnik: $\\sqrt[4]{27}=27^{\\frac14}=3^{\\frac34}$.', 'D': '$27=3^3$, więc wykładnik $\\tfrac14$ mnożymy przez $3$.'},
   hint=['Zapisz $\\sqrt[4]{27}$ jako potęgę liczby $3$.', '$\\sqrt[4]{27}=3^{\\frac34}$, a $\\log_3 3^x=x$.'], rozwiazanie='$\\sqrt[4]{27}=3^{\\frac34}$, więc $\\log_3\\sqrt[4]{27}=\\tfrac34$.')

tw('4', 1, 'Dla każdej liczby rzeczywistej $x$ wartość wyrażenia $x^3-6x^2+9x$ jest równa wartości wyrażenia',
   opcje={'A': '$x(x-3)(x+3)$', 'B': '$(x+3)(x-3)^2$', 'C': '$(x-3)(x^2+9)$', 'D': '$x(x-3)^2$'}, poprawna='D',
   bledy={'A': '$(x-3)(x+3)=x^2-9$, a w nawiasie po wyłączeniu $x$ zostaje $x^2-6x+9$.', 'B': 'Dla $x=0$ dane wyrażenie ma wartość $0$, a to ma wartość $27$.', 'C': 'Dla $x=0$ dane wyrażenie ma wartość $0$, a to ma wartość $-27$.'},
   hint=['Wyłącz $x$ przed nawias.', '$x^2-6x+9$ to kwadrat różnicy.'], rozwiazanie='$x^3-6x^2+9x=x(x^2-6x+9)=x(x-3)^2$.')

tw('5', 1, 'Zbiorem wszystkich rozwiązań nierówności\n$$-3(x-4)(x+1)>0$$\njest przedział',
   opcje={'A': '$(-1,4)$', 'B': '$\\langle-1,4\\rangle$', 'C': '$(-4,1)$', 'D': '$\\langle-4,1\\rangle$'}, poprawna='A',
   bledy={'B': 'Nierówność jest ostra, więc końce nie należą do zbioru.', 'C': 'Błąd znaków pierwiastków: z $x-4=0$ wynika $x=4$, a z $x+1=0$ wynika $x=-1$.', 'D': 'Pierwiastki to $-1$ i $4$, a nierówność jest ostra.'},
   hint=['Pierwiastki to $-1$ i $4$, a współczynnik przy $x^2$ jest ujemny (ramiona w dół).', 'Trójmian jest dodatni między pierwiastkami.'], rozwiazanie='Pierwiastki $-1$ i $4$, ramiona w dół, więc wartości dodatnie są dla $x\\in(-1,4)$.')

tw('6', 1, 'Na parkingu stoją samochody ciężarowe i samochody osobowe. Wszystkich samochodów łącznie jest $130$. Gdyby na tym parkingu stało o $10$ samochodów ciężarowych więcej niż teraz, to wtedy samochodów osobowych byłoby tam $4$ razy więcej niż samochodów ciężarowych.\n\nPrzyjmijmy oznaczenia: $x$ – liczba samochodów ciężarowych, $y$ – liczba samochodów osobowych.\n\nUkładem równań, którego poprawne rozwiązanie prowadzi do obliczenia liczb $x$ i $y$, jest',
   opcje={'A': '$\\begin{cases}x+y=130\\\\ 4(x+10)=y\\end{cases}$', 'B': '$\\begin{cases}x+y=130\\\\ 4x+10=y\\end{cases}$', 'C': '$\\begin{cases}x+y=130\\\\ x+10=4y\\end{cases}$', 'D': '$\\begin{cases}x+y=130\\\\ \\tfrac14x+10=y\\end{cases}$'}, poprawna='A',
   bledy={'B': 'Przez $4$ trzeba pomnożyć całą powiększoną liczbę samochodów ciężarowych: $4(x+10)$.', 'C': 'Odwrócona zależność: to osobowych ma być $4$ razy więcej, więc $y=4(x+10)$.', 'D': 'Osobowych ma być więcej, więc powiększoną liczbę ciężarowych mnożymy przez $4$.'},
   hint=['Samochodów ciężarowych byłoby wtedy $x+10$.', '„Osobowych $4$ razy więcej niż ciężarowych” oznacza $y=4\\cdot(\\text{ciężarowe})$.'], rozwiazanie='Ciężarowych byłoby $x+10$, a osobowych $4$ razy więcej: $y=4(x+10)$; ponadto $x+y=130$.')

W7 = 'Na rysunku, w układzie współrzędnych $(x,y)$, przedstawiono wykres funkcji $f$.'
tw('7', 1, 'Funkcja $f$ ma dokładnie', wstep=W7, rysunek=fig7(),
   opcje={'A': 'jedno miejsce zerowe.', 'B': 'dwa miejsca zerowe.', 'C': 'trzy miejsca zerowe.', 'D': 'cztery miejsca zerowe.'}, poprawna='B',
   bledy={'A': 'Wykres przecina oś $Ox$ w dwóch miejscach: dla $x=-2$ i dla $x=3$.', 'C': 'Punkt $(-1,0)$ jest niezamalowany, więc nie należy do wykresu; $f(-1)=-1$.', 'D': 'Policz punkty wykresu na osi $Ox$. Są dwa: $(-2,0)$ i $(3,0)$.'},
   hint=['Miejsce zerowe to pierwsza współrzędna punktu wspólnego wykresu z osią $Ox$.', 'Sprawdź każdy odcinek osobno i zwróć uwagę na kółka.'], rozwiazanie='Wykres przecina oś $Ox$ dla $x=-2$ i $x=3$. Punkt $(-1,0)$ do wykresu nie należy, więc miejsca zerowe są dwa.')

tw('8', 1, 'Funkcja $f$ osiąga najmniejszą wartość dla argumentu', wstep=W7, rysunek=fig7(),
   opcje={'A': '$(-2)$', 'B': '$(-1)$', 'C': '$1$', 'D': '$3$'}, poprawna='C',
   bledy={'A': 'To najmniejsza wartość, a pytanie dotyczy argumentu.', 'B': '$f(-1)=-1$, a funkcja przyjmuje także wartość $-2$.', 'D': 'Dla $x=3$ wartość jest równa $0$; to miejsce zerowe.'},
   hint=['Znajdź najniżej położony punkt wykresu.', 'Odczytaj jego pierwszą współrzędną.'], rozwiazanie='Najniższy punkt wykresu to $(1,-2)$, więc najmniejsza wartość $-2$ jest dla argumentu $1$.')

tw('9', 1, 'Dziedziną funkcji $f$ jest przedział', wstep=W7, rysunek=fig7(),
   opcje={'A': '$\\langle-4,5)$', 'B': '$(-4,5\\rangle$', 'C': '$(-2,2)$', 'D': '$\\langle-2,2\\rangle$'}, poprawna='B',
   bledy={'A': 'Zamienione końce: punkt $(-4,2)$ jest niezamalowany, a $(5,2)$ zamalowany.', 'C': 'Dziedzinę odczytuje się z osi $Ox$.', 'D': 'To zbiór wartości, odczytany z osi $Oy$.'},
   hint=['Dziedzina to rzut wykresu na oś $Ox$.', 'Lewy koniec to $-4$ (puste kółko), a prawy $5$ (zamalowane).'], rozwiazanie='Argumenty od $-4$ (nie należy) do $5$ (należy): $(-4,5\\rangle$.')

tw('10', 1, 'Funkcja liniowa $f$ jest określona wzorem $f(x)=-2x+5$.\n\nWskaż zdanie prawdziwe.', szerokie=True,
   opcje={'A': 'Funkcja $f$ jest rosnąca i jej wykres przecina oś $Oy$ w punkcie $(0,-5)$.', 'B': 'Funkcja $f$ jest rosnąca i jej wykres przecina oś $Oy$ w punkcie $(0,5)$.', 'C': 'Funkcja $f$ jest malejąca i jej wykres przecina oś $Oy$ w punkcie $(0,-5)$.', 'D': 'Funkcja $f$ jest malejąca i jej wykres przecina oś $Oy$ w punkcie $(0,5)$.'}, poprawna='D',
   bledy={'A': 'Współczynnik $a=-2$ jest ujemny, więc funkcja maleje, a $f(0)=5$.', 'B': 'Współczynnik $a=-2$ jest ujemny, więc funkcja maleje.', 'C': '$f(0)=5$, a nie $-5$.'},
   hint=['O monotoniczności decyduje znak współczynnika przy $x$.', 'Punkt przecięcia z osią $Oy$ to $(0,f(0))$.'], rozwiazanie='$a=-2<0$, więc funkcja jest malejąca; $f(0)=5$, więc wykres przecina oś $Oy$ w $(0,5)$.')

tw('11', 1, 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=2x^2+kx-12$, gdzie $k$ jest pewną liczbą rzeczywistą. Liczba $4$ jest miejscem zerowym funkcji $f$.\n\nLiczba $k$ jest równa',
   opcje={'A': '$(-13)$', 'B': '$(-5)$', 'C': '$1$', 'D': '$5$'}, poprawna='B',
   bledy={'A': 'Do kwadratu podnosimy tylko $x$: $2\\cdot4^2=32$, a nie $8^2=64$.', 'C': '$2\\cdot4^2=32$, a nie $8$.', 'D': 'Błąd znaku: z $32+4k-12=0$ wynika $4k=-20$.'},
   hint=['Miejsce zerowe: $f(4)=0$.', '$2\\cdot16+4k-12=0$.'], rozwiazanie='$f(4)=32+4k-12=0\\Rightarrow k=-5$.')

tw('12', 1, 'Ciąg arytmetyczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. W tym ciągu $a_1=-3$ oraz $a_4-a_3=5$.\n\nSiódmy wyraz ciągu $(a_n)$ jest równy',
   opcje={'A': '$32$', 'B': '$27$', 'C': '$22$', 'D': '$2$'}, poprawna='B',
   bledy={'A': '$a_7=a_1+6r$, a nie $a_1+7r$.', 'C': '$a_7=a_1+6r$, a nie $a_1+5r$.', 'D': 'To drugi wyraz; do siódmego prowadzi jeszcze pięć kroków.'},
   hint=['Różnica kolejnych wyrazów to $r$, więc $r=5$.', '$a_7=a_1+6r$.'], rozwiazanie='$r=5$, $a_7=-3+6\\cdot5=27$.')

tw('13', 1, 'Pięciowyrazowy ciąg $(a_1,a_2,3,a_4,a_5)$ jest geometryczny.\n\nIloczyn $a_1\\cdot a_2\\cdot3\\cdot a_4\\cdot a_5$ jest równy',
   opcje={'A': '$15$', 'B': '$81$', 'C': '$243$', 'D': '$729$'}, poprawna='C',
   bledy={'A': 'Pięć trójek trzeba pomnożyć, a nie dodać: $3^5$.', 'B': '$a_1a_5=a_2a_4=9$, więc iloczyn czterech wyrazów to $81$; trzeba go jeszcze pomnożyć przez $3$.', 'D': 'Środkowy wyraz występuje raz: $9\\cdot9\\cdot3=243$.'},
   hint=['Zapisz wyrazy przez $a_3=3$ i $q$: $\\tfrac3{q^2},\\tfrac3q,3,3q,3q^2$.', 'W iloczynie iloraz $q$ się skraca.'], rozwiazanie='$\\tfrac3{q^2}\\cdot\\tfrac3q\\cdot3\\cdot3q\\cdot3q^2=3^5=243$.')

tw('14', 1, 'Dany jest trójkąt prostokątny o takim kącie $\\alpha$, że $\\sin\\alpha=\\frac13$. Przeciwprostokątna tego trójkąta ma długość $12$.\n\nKrótsza przyprostokątna tego trójkąta ma długość',
   opcje={'A': '$4$', 'B': '$6$', 'C': '$8$', 'D': '$8\\sqrt2$'}, poprawna='A',
   bledy={'B': 'Tak byłoby dla $\\sin\\alpha=\\tfrac12$.', 'C': 'Długości drugiej przyprostokątnej nie daje odejmowanie $12-4$; ponadto pytanie dotyczy krótszej.', 'D': 'To dłuższa przyprostokątna: $8\\sqrt2\\approx11{,}3$.'},
   hint=['$\\sin\\alpha$ to iloraz przyprostokątnej leżącej naprzeciw kąta $\\alpha$ i przeciwprostokątnej.', 'Oblicz drugą przyprostokątną z twierdzenia Pitagorasa i porównaj obie.'], rozwiazanie='Przyprostokątna naprzeciw $\\alpha$: $12\\cdot\\tfrac13=4$, druga: $\\sqrt{144-16}=8\\sqrt2>4$. Krótsza ma długość $4$.')

tw('15', 1, 'Kąt $\\alpha$ jest ostry oraz $\\sin\\alpha=\\frac5{13}$.\n\nTangens kąta $\\alpha$ jest równy',
   opcje={'A': '$\\tfrac{12}{13}$', 'B': '$\\tfrac{13}{12}$', 'C': '$\\tfrac5{12}$', 'D': '$\\tfrac{12}5$'}, poprawna='C',
   bledy={'A': 'To $\\cos\\alpha$.', 'B': 'To $\\tfrac1{\\cos\\alpha}$.', 'D': 'To $\\operatorname{ctg}\\alpha$; $\\operatorname{tg}\\alpha=\\tfrac{\\sin\\alpha}{\\cos\\alpha}$.'},
   hint=['$\\cos\\alpha=\\sqrt{1-\\sin^2\\alpha}$, bo kąt jest ostry.', '$\\cos\\alpha=\\tfrac{12}{13}$; $\\operatorname{tg}\\alpha=\\tfrac{\\sin\\alpha}{\\cos\\alpha}$.'], rozwiazanie='$\\cos\\alpha=\\sqrt{1-\\tfrac{25}{169}}=\\tfrac{12}{13}$, $\\operatorname{tg}\\alpha=\\tfrac{5/13}{12/13}=\\tfrac5{12}$.')

tw('16', 1, 'Punkty $A$, $B$, $C$ oraz $D$ leżą na okręgu o środku w punkcie $S$. Odcinek $BD$ jest średnicą tego okręgu oraz $|\\sphericalangle ABD|=25^\\circ$. Punkt $D$ leży na krótszym łuku $CA$ (zobacz rysunek).\n\nMiara kąta ostrego $BCA$ jest równa', rysunek=fig16(),
   opcje={'A': '$75^\\circ$', 'B': '$65^\\circ$', 'C': '$50^\\circ$', 'D': '$25^\\circ$'}, poprawna='B',
   bledy={'A': 'Kąt $BAD$ jest prosty, więc kąt $BDA$ ma $90^\\circ-25^\\circ$.', 'C': 'To kąt środkowy $ASD$, dwa razy większy od kąta $ABD$.', 'D': 'Kąty $BCA$ i $ABD$ są oparte na różnych łukach.'},
   hint=['Kąt wpisany oparty na średnicy jest prosty: $|\\sphericalangle BAD|=90^\\circ$.', 'Kąty $BCA$ i $BDA$ są wpisane i oparte na tym samym łuku $AB$.'], rozwiazanie='$|\\sphericalangle BAD|=90^\\circ$, więc $|\\sphericalangle BDA|=65^\\circ$. Kąt $BCA$ jest oparty na tym samym łuku, więc też ma $65^\\circ$.')

tw('17', 1, 'Długość okręgu opisanego na trójkącie równobocznym jest równa $20$.\n\nWysokość tego trójkąta jest równa',
   opcje={'A': '$\\dfrac{10}\\pi$', 'B': '$\\dfrac{15}\\pi$', 'C': '$\\dfrac{30}\\pi$', 'D': '$15$'}, poprawna='B',
   bledy={'A': 'To promień okręgu; wysokość jest od niego półtora raza większa.', 'C': 'Z równania $2\\pi R=20$ wynika $R=\\tfrac{10}\\pi$, a nie $\\tfrac{20}\\pi$.', 'D': 'Pominięto $\\pi$: $R=\\tfrac{20}{2\\pi}=\\tfrac{10}\\pi$.'},
   hint=['$2\\pi R=20\\Rightarrow R=\\tfrac{10}\\pi$.', 'W trójkącie równobocznym $R=\\tfrac23h$.'], rozwiazanie='$R=\\tfrac{10}\\pi$, $h=\\tfrac32R=\\tfrac{15}\\pi$.')

tw('18', 1, 'Ramiona kąta o wierzchołku w punkcie $A$ przecięto dwiema prostymi równoległymi $k$ oraz $l$. Prosta $k$ przecina ramiona tego kąta w punktach $B$ oraz $C$. Prosta $l$ przecina ramiona tego kąta w punktach $D$ oraz $E$. Punkty $B$ oraz $D$ leżą na jednym ramieniu tego kąta, a punkty $C$ oraz $E$ leżą na drugim ramieniu tego kąta. Ponadto $|AB|=6$, $|BC|=5$ oraz $|BD|=3$ (zobacz rysunek).\n\nOdcinek $DE$ ma długość', rysunek=fig18(),
   opcje={'A': '$\\tfrac52$', 'B': '$\\tfrac{10}3$', 'C': '$\\tfrac{15}2$', 'D': '$8$'}, poprawna='C',
   bledy={'A': 'W proporcji użyto $|BD|$ zamiast $|AD|=9$.', 'B': 'Odwrócona proporcja: odcinek $DE$ leży dalej od wierzchołka $A$, więc jest dłuższy od $BC$.', 'D': 'Długości odcinków na prostych równoległych wyznacza proporcja, a nie dodawanie.'},
   hint=['Trójkąty $ABC$ i $ADE$ są podobne.', '$|AD|=6+3=9$; $\\tfrac{|DE|}{|BC|}=\\tfrac{|AD|}{|AB|}$.'], rozwiazanie='$\\triangle ABC\\sim\\triangle ADE$: $\\tfrac{|DE|}5=\\tfrac96$, więc $|DE|=\\tfrac{15}2$.')

tw('19', 1, 'W układzie współrzędnych $(x,y)$ punkty $A=(-2,3)$ oraz $B=(4,1)$ są kolejnymi wierzchołkami kwadratu $ABCD$.\n\nObwód kwadratu $ABCD$ jest równy',
   opcje={'A': '$40$', 'B': '$32$', 'C': '$8\\sqrt{10}$', 'D': '$2\\sqrt{10}$'}, poprawna='C',
   bledy={'A': 'To pole kwadratu, a nie obwód.', 'B': 'Bok ma długość $\\sqrt{6^2+2^2}$, a nie $6+2$.', 'D': 'To długość boku, a nie obwód.'},
   hint=['$|AB|=\\sqrt{(x_B-x_A)^2+(y_B-y_A)^2}$.', 'Obwód $=4|AB|$.'], rozwiazanie='$|AB|=\\sqrt{36+4}=2\\sqrt{10}$, obwód $8\\sqrt{10}$.')

tw('20', 1, 'W układzie współrzędnych $(x,y)$ punkty $A=(-2,5)$ oraz $B=(4,y_B)$ leżą na prostej $l$. Współczynnik kierunkowy prostej $l$ jest równy $(-2)$.\n\nLiczba $y_B$ jest równa',
   opcje={'A': '$17$', 'B': '$2$', 'C': '$1$', 'D': '$(-7)$'}, poprawna='D',
   bledy={'A': 'Współczynnik kierunkowy jest ujemny, więc druga współrzędna maleje.', 'B': 'Przyrost argumentów $6$ mnożymy przez $-2$; tu podzielono go przez $-2$.', 'C': 'Przyrost argumentów to $4-(-2)=6$, a nie $2$.'},
   hint=['$a=\\dfrac{y_B-y_A}{x_B-x_A}$.', '$\\dfrac{y_B-5}6=-2$.'], rozwiazanie='$\\dfrac{y_B-5}{4+2}=-2\\Rightarrow y_B=-7$.')

tw('21', 1, 'Każda z krawędzi ostrosłupa prawidłowego czworokątnego ma długość $8$.\n\nWysokość tego ostrosłupa jest równa',
   opcje={'A': '$4\\sqrt2$', 'B': '$4\\sqrt3$', 'C': '$8\\sqrt2$', 'D': '$4\\sqrt6$'}, poprawna='A',
   bledy={'B': 'To wysokość ściany bocznej; w trójkącie z krawędzią boczną leży połowa przekątnej podstawy.', 'C': 'To przekątna podstawy.', 'D': 'Krawędź boczna jest przeciwprostokątną, więc kwadraty trzeba odjąć: $64-32$.'},
   hint=['Rozważ trójkąt prostokątny: wysokość, krawędź boczna i połowa przekątnej podstawy.', 'Przekątna podstawy: $8\\sqrt2$.'], rozwiazanie='$H^2=8^2-(4\\sqrt2)^2=64-32=32$, $H=4\\sqrt2$.')

tw('22', 1, 'Tworząca stożka o promieniu podstawy $3$ ma długość $8$.\n\nPowierzchnia boczna tego stożka po rozłożeniu na płaszczyznę jest wycinkiem koła o kącie środkowym o mierze',
   opcje={'A': '$45^\\circ$', 'B': '$67{,}5^\\circ$', 'C': '$120^\\circ$', 'D': '$135^\\circ$'}, poprawna='D',
   bledy={'A': 'Pominięto promień podstawy: kąt to $\\tfrac38$ kąta pełnego, a nie $\\tfrac18$.', 'B': 'Kąt to $\\tfrac38$ kąta pełnego, czyli $360^\\circ$, a nie $180^\\circ$.', 'C': 'Stosunek promienia do tworzącej to $\\tfrac38$, a nie $\\tfrac13$.'},
   hint=['Łuk wycinka (promień $8$) ma długość równą obwodowi podstawy ($6\\pi$).', '$\\tfrac\\alpha{360^\\circ}\\cdot2\\pi\\cdot8=6\\pi$.'], rozwiazanie='$\\tfrac\\alpha{360^\\circ}\\cdot16\\pi=6\\pi\\Rightarrow\\alpha=\\tfrac38\\cdot360^\\circ=135^\\circ$.')

tw('23', 1, 'Wszystkich liczb naturalnych czterocyfrowych nieparzystych, w których zapisie dziesiętnym cyfry tysięcy i jedności są równe, jest',
   opcje={'A': '$2500$', 'B': '$900$', 'C': '$500$', 'D': '$450$'}, poprawna='C',
   bledy={'A': 'Cyfra jedności jest wyznaczona przez cyfrę tysięcy, więc nie wybieramy jej osobno.', 'B': 'Liczba ma być nieparzysta, więc cyfra jedności, a z nią cyfra tysięcy, jest nieparzysta.', 'D': 'Cyfra setek może być zerem: jest $10$ możliwości.'},
   hint=['Cyfra jedności jest nieparzysta, a cyfra tysięcy jest jej równa.', 'Cyfra tysięcy: $1,3,5,7,9$; dwie środkowe są dowolne.'], rozwiazanie='Cyfra tysięcy (równa cyfrze jedności): $5$ możliwości, setki i dziesiątki: po $10$. Razem $5\\cdot10\\cdot10=500$.')

tw('24', 1, 'Pewna firma ma dwa oddziały. W pierwszym z nich jest cztery razy więcej pracowników niż w drugim. Średni staż pracy w pierwszym oddziale to $6$ lat, a średni staż pracy w drugim oddziale to $16$ lat.\n\nŚredni staż pracy wszystkich pracowników obu oddziałów, wyrażony w latach, jest równy',
   opcje={'A': '$8$', 'B': '$10$', 'C': '$11$', 'D': '$14$'}, poprawna='A',
   bledy={'B': 'To różnica średnich. Oblicz średnią ważoną: $\\tfrac{4\\cdot6+1\\cdot16}5$.', 'C': 'To zwykła średnia liczb $6$ i $16$, a oddziały mają różną liczebność.', 'D': 'Odwrócone wagi: więcej osób pracuje w oddziale ze średnią $6$.'},
   hint=['Pracowników jest $4n$ w pierwszym oddziale i $n$ w drugim.', '$\\dfrac{4n\\cdot6+n\\cdot16}{5n}$.'], rozwiazanie='$\\dfrac{24n+16n}{5n}=8$.')

tw('25', 1, 'Na diagramie przedstawiono wyniki sprawdzianu z fizyki w pewnej klasie maturalnej. Na osi poziomej podano oceny, a na osi pionowej – liczbę uczniów, którzy otrzymali daną ocenę.\n\nMediana ocen uzyskanych z tego sprawdzianu przez uczniów tej klasy jest równa', rysunek=bar_chart(OCENY, ['1', '2', '3', '4', '5', '6'], 8, 'ocena', 'liczba|uczniów'),
   opcje={'A': '$3$', 'B': '$3{,}5$', 'C': '$4$', 'D': '$7$'}, poprawna='B',
   bledy={'A': 'To $12.$ wynik; przy $24$ wynikach mediana jest średnią $12.$ i $13.$', 'C': 'To dominanta, a zarazem $13.$ wynik; mediana jest średnią $12.$ i $13.$ wyniku.', 'D': 'To liczba uczniów z oceną $4$, a nie ocena.'},
   hint=['Policz uczniów: $2+4+6+7+4+1=24$.', 'Mediana to średnia $12.$ i $13.$ wyniku po uporządkowaniu.'], rozwiazanie='Uczniów jest $24$. Narastająco: ocena $1$ – $2$, $2$ – $6$, $3$ – $12$, $4$ – $19$. Wynik $12.$ to $3$, a $13.$ to $4$, więc mediana jest równa $3{,}5$.')

tw('26', 2, '**Rozwiąż równanie**\n$$(8x^3-27)(x^2-25)=0$$\n**w zbiorze liczb rzeczywistych.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawne rozwiązania: $x=-5$, $x=\\tfrac32$, $x=5$.'}, {'pkt': 1, 'kryterium': 'Zapis dwóch równań $8x^3-27=0$ oraz $x^2-25=0$ (lub rozkład na czynniki).'}],
   hint=['Iloczyn jest zerem, gdy któryś czynnik jest zerem.', '$8x^3=27\\Rightarrow x^3=\\tfrac{27}8$.'], rozwiazanie='$8x^3-27=0\\Rightarrow x=\\tfrac32$; $x^2-25=0\\Rightarrow x=-5$ lub $x=5$. Rozwiązania: $-5$, $\\tfrac32$, $5$.')

tw('27', 2, '**Rozwiąż równanie**\n$$\\frac{5x-2}{x+1}=\\frac{x+4}{2x},\\quad\\text{gdzie } x\\ne-1 \\text{ i } x\\ne0.$$',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawne rozwiązania: $x=-\\tfrac13$ oraz $x=\\tfrac43$.'}, {'pkt': 1, 'kryterium': 'Przekształcenie do równania kwadratowego, np. $(5x-2)\\cdot2x=(x+1)(x+4)$.'}],
   hint=['Pomnóż na krzyż: $(5x-2)\\cdot2x=(x+1)(x+4)$.', 'Otrzymasz $9x^2-9x-4=0$.'], rozwiazanie='$10x^2-4x=x^2+5x+4\\Rightarrow9x^2-9x-4=0$, $\\Delta=225$, $x=\\tfrac{9\\pm15}{18}$: $x=-\\tfrac13$ lub $x=\\tfrac43$ (obie liczby należą do dziedziny).')

tw('28', 2, '**Wykaż, że dla każdej liczby całkowitej $n\\ge0$ liczba $9^n+9^{n+1}+9^{n+2}$ jest podzielna przez $13$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie: $9^n\\cdot91=13\\cdot7\\cdot9^n$.'}, {'pkt': 1, 'kryterium': 'Zapis $9^n(1+9+9^2)$.'}],
   hint=['Wyłącz $9^n$ przed nawias.', '$1+9+81=91=7\\cdot13$.'], rozwiazanie='$9^n+9^{n+1}+9^{n+2}=9^n(1+9+81)=91\\cdot9^n=13\\cdot7\\cdot9^n$, a $7\\cdot9^n$ jest liczbą całkowitą.')

tw('29', 2, 'Czterowyrazowy ciąg $(4,a_2,a_3,a_4)$ jest arytmetyczny. Suma wszystkich wyrazów tego ciągu jest równa $30$.\n\n**Oblicz drugi wyraz tego ciągu.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $a_2=\\tfrac{19}3$.'}, {'pkt': 1, 'kryterium': 'Równanie z jedną niewiadomą, np. $4+(4+r)+(4+2r)+(4+3r)=30$.'}],
   hint=['Zapisz wyrazy przez $r$: $4$, $4+r$, $4+2r$, $4+3r$.', '$16+6r=30$.'], rozwiazanie='$16+6r=30\\Rightarrow r=\\tfrac73$, $a_2=4+\\tfrac73=\\tfrac{19}3$.')

tw('30', 2, 'W trójkącie ostrokątnym $KLM$ punkt $P$ leży na boku $KL$ i odcinek $MP$ jest wysokością tego trójkąta. Punkt $R$ jest środkiem boku $KM$. Ponadto odcinki $PL$ oraz $PR$ mają równe długości (zobacz rysunek).\n\n**Wykaż, że $|\\sphericalangle LRM|=3\\cdot|\\sphericalangle KLR|$.**', rysunek=fig30(),
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 1, 'kryterium': 'Zapis $|KR|=|PR|$ (lub równości kątów w jednym z trójkątów równoramiennych $KPR$, $RPL$) albo zależności $|\\sphericalangle RPK|=2|\\sphericalangle KLR|$.'}],
   hint=['Trójkąt $KPM$ jest prostokątny, a $R$ to środek jego przeciwprostokątnej, więc $|KR|=|PR|$.', 'Kąt $RPK$ jest zewnętrzny dla trójkąta równoramiennego $RPL$, a kąt $LRM$ – dla trójkąta $KLR$.'], rozwiazanie='Oznaczmy $|\\sphericalangle KLR|=\\beta$. Trójkąt $RPL$ jest równoramienny ($|PL|=|PR|$), więc $|\\sphericalangle PRL|=\\beta$, a kąt zewnętrzny $RPK$ ma miarę $2\\beta$. Punkt $R$ jest środkiem przeciwprostokątnej trójkąta $KPM$, więc $|KR|=|PR|$ i $|\\sphericalangle RKP|=|\\sphericalangle RPK|=2\\beta$. Kąt $LRM$ jest zewnętrzny dla trójkąta $KLR$: $|\\sphericalangle LRM|=2\\beta+\\beta=3\\beta$.')

tw('31', 2, 'Dany jest sześcioelementowy zbiór $K=\\{3,4,5,6,7,8\\}$. Ze zbioru $K$ losujemy bez zwracania kolejno dwa razy po jednej liczbie i zapisujemy je w kolejności losowania.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że liczba wylosowana za pierwszym razem będzie nieparzysta i jednocześnie iloczyn obu wylosowanych liczb będzie większy od $20$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $P(A)=\\tfrac{10}{30}=\\tfrac13$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $|\\Omega|=6\\cdot5=30$ albo wypisanie wszystkich $10$ zdarzeń sprzyjających.'}],
   hint=['Losowanie bez zwracania z kolejnością: $|\\Omega|=6\\cdot5$.', 'Pierwsza liczba to $3$, $5$ albo $7$. Sprawdź każdy przypadek osobno.'], rozwiazanie='$|\\Omega|=30$. Pierwsza $3$: $(3,7),(3,8)$. Pierwsza $5$: $(5,6),(5,7),(5,8)$. Pierwsza $7$: $(7,3),(7,4),(7,5),(7,6),(7,8)$. $|A|=10$, $P(A)=\\tfrac{10}{30}=\\tfrac13$.')

tw('32', 4, 'W układzie współrzędnych $(x,y)$ dany jest równoległobok $ABCD$, w którym $D=(5,12)$. Bok $AB$ tego równoległoboku zawiera się w prostej o równaniu $y=\\frac13x+5$, a bok $AD$ zawiera się w prostej o równaniu $y=3x-3$. Punkt $K=(9,8)$ jest środkiem odcinka $AB$. Przekątne równoległoboku $ABCD$ przecinają się w punkcie $S$.\n\n**Oblicz odległość punktu $S$ od początku układu współrzędnych.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $|OS|=\\sqrt{221}$.'}, {'pkt': 3, 'kryterium': 'Obliczenie współrzędnych $S=(10,11)$.'}, {'pkt': 2, 'kryterium': 'Obliczenie współrzędnych $B=(15,10)$.'}, {'pkt': 1, 'kryterium': 'Obliczenie współrzędnych $A=(3,6)$.'}],
   hint=['Punkt $A$ to przecięcie prostych $AB$ i $AD$.', 'Punkt $K$ jest środkiem odcinka $AB$; wyznacz $B$. Punkt $S$ to środek przekątnej $BD$.'], rozwiazanie='$\\tfrac13x+5=3x-3\\Rightarrow A=(3,6)$. $K$ jest środkiem $AB$: $B=(15,10)$. $S$ jest środkiem $BD$: $S=(10,11)$. $|OS|=\\sqrt{100+121}=\\sqrt{221}$.')

tw('33', 4, 'Odcinek $AD$ jest wysokością walca, a odcinek $AB$ jest średnicą podstawy walca. Odcinek $BD$ ma długość $8$. Miara kąta $ABD$ jest równa $60^\\circ$ (zobacz rysunek).\n\n**Oblicz objętość i pole powierzchni całkowitej tego walca.**', rysunek=fig33(),
   schemat=[{'pkt': 4, 'kryterium': 'Poprawne wyniki: $V=16\\pi\\sqrt3$, $P_c=8\\pi+16\\pi\\sqrt3$.'}, {'pkt': 3, 'kryterium': 'Obliczenie objętości albo pola powierzchni całkowitej.'}, {'pkt': 2, 'kryterium': 'Obliczenie $r=2$ oraz $H=4\\sqrt3$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $|AB|=4$ albo $H=4\\sqrt3$.'}],
   hint=['Trójkąt $ABD$ jest prostokątny (kąt prosty przy $A$).', '$|AB|=8\\cos60^\\circ$, $|AD|=8\\sin60^\\circ$.'], rozwiazanie='$|AB|=8\\cdot\\tfrac12=4$, $r=2$; $H=8\\cdot\\tfrac{\\sqrt3}2=4\\sqrt3$. $V=\\pi\\cdot4\\cdot4\\sqrt3=16\\pi\\sqrt3$, $P_c=2\\pi\\cdot4+2\\pi\\cdot2\\cdot4\\sqrt3=8\\pi+16\\pi\\sqrt3$.')

tw('34', 5, 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=ax^2+bx+c$. Najmniejsza wartość funkcji $f$ jest równa $(-32)$. Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości ujemne, jest przedział $(-3,5)$.\n\n**Oblicz wartości współczynników $a$, $b$ oraz $c$.**',
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $a=2$, $b=-4$, $c=-30$.'}, {'pkt': 4, 'kryterium': 'Kryterium za 3 pkt i obliczenie jednego ze współczynników.'}, {'pkt': 3, 'kryterium': 'Zapis $f(x)=a(x+3)(x-5)$ i wierzchołek $W=(1,-32)$.'}, {'pkt': 2, 'kryterium': 'Zapis $f(x)=a(x+3)(x-5)$ albo wyznaczenie $p=1$ i $q=-32$.'}, {'pkt': 1, 'kryterium': 'Stwierdzenie, że $-3$ i $5$ są miejscami zerowymi (lub $p=1$).'}],
   hint=['Wartości ujemne na $(-3,5)$: miejsca zerowe $-3$ i $5$, ramiona w górę.', 'Wierzchołek leży w połowie: $p=1$, $q=f(1)=-32$.'], rozwiazanie='$f(x)=a(x+3)(x-5)$, $f(1)=a\\cdot4\\cdot(-4)=-16a=-32\\Rightarrow a=2$. $f(x)=2(x^2-2x-15)=2x^2-4x-30$: $a=2$, $b=-4$, $c=-30$.')


# ---------- sprawdzenie wyników ----------
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(B[n]['pkt'] == A.orig[n]['pkt'] and B[n]['typ'] == A.orig[n]['typ'] for n in B)
assert ''.join(B[str(n)]['poprawna'] for n in range(1, 26)) == 'CBCDAABCBDBBCACBBCCDADCAB'
near = lambda a, b: abs(a - b) < 1e-9; s = math.sqrt; Q = [Fr(i, 4) for i in range(-40, 41)]
assert Fr((-5) + 2, -2) == Fr(3, 2) and (-5) ** 3 == -125 and (-2) ** 5 == -32 and 25 ** 3 * 5 ** 12 == 25 ** 9 and near(math.log(27 ** .25, 3), .75)
assert all(x ** 3 - 6 * x * x + 9 * x == x * (x - 3) ** 2 and (-3 * (x - 4) * (x + 1) > 0) == (-1 < x < 4) for x in Q) and 18 + 112 == 130 and 4 * (18 + 10) == 112
f7 = lambda x: -x - 2 if -4 < x <= -1 else -x - 1 if -1 < x <= 1 else x - 3 if 1 < x <= 5 else None
D7 = [x for x in Q if f7(x) is not None]; assert [x for x in D7 if f7(x) == 0] == [-2, 3] and min(D7, key=f7) == 1 and f7(1) == -2 and max(map(f7, D7)) == 2 == f7(5) and f7(-4) is None
assert 2 * 16 + 4 * -5 - 12 == 0 and 64 + 4 * -13 - 12 == 0 and 8 + 4 * 1 - 12 == 0 and -3 + 6 * 5 == 27 and all(near(3 / q ** 2 * 3 / q * 3 * 3 * q * 3 * q * q, 243) for q in (2, .5, 3))
assert 144 - 16 == 128 and near(s(128), 8 * s(2)) and 25 + 144 == 169 and 90 - 25 == 65 and near(1.5 * 20 / (2 * math.pi), 15 / math.pi) and Fr(5 * 9, 6) == Fr(15, 2) and Fr(5 * 6, 9) == Fr(10, 3)
assert near(4 * math.dist((-2, 3), (4, 1)), 8 * s(10)) and 5 - 2 * 6 == -7 and 64 - 32 == 32 and near(s(64 - 16), 4 * s(3)) and near(s(96), 4 * s(6)) and Fr(3, 8) * 360 == 135
assert sum(n % 2 == 1 and n // 1000 == n % 10 for n in range(1000, 10000)) == 500 and Fr(4 * 6 + 16, 5) == 8 and Fr(6 + 4 * 16, 5) == 14 and sum(OCENY) == 24 and median([i + 1 for i, n in enumerate(OCENY) for _ in range(n)]) == 3.5
assert 8 * Fr(3, 2) ** 3 == 27 and all((5 * x - 2) / (x + 1) == (x + 4) / (2 * x) for x in (Fr(-1, 3), Fr(4, 3))) and 9 * 16 + 81 == 225
assert 1 + 9 + 81 == 7 * 13 and 4 * 4 + 6 * Fr(7, 3) == 30 and 4 + Fr(7, 3) == Fr(19, 3)
S31 = [(a, b) for a, b in itertools.permutations(range(3, 9), 2) if a % 2 and a * b > 20]; assert len(S31) == 10 and len(list(itertools.permutations(range(3, 9), 2))) == 30
assert Fr(3, 3) + 5 == 6 == 3 * 3 - 3 and Fr(9, 3) + 5 == 8 and 3 * 5 - 3 == 12 and ((3 + 15) / 2, (6 + 10) / 2) == (9, 8) and ((15 + 5) / 2, (10 + 12) / 2) == (10, 11) and 100 + 121 == 221
assert near(math.pi * 4 * 4 * s(3), 16 * math.pi * s(3)) and near(4 ** 2 + (4 * s(3)) ** 2, 64) and all(2 * x * x - 4 * x - 30 == 2 * (x + 3) * (x - 5) for x in Q) and 2 - 4 - 30 == -32
# zad. 30: kąty na współrzędnych
for h in (1.2, 1.5, 2):
    K, P, M = (-1, 0), (0, 0), (0, h); R = (-.5, h / 2); L = (math.hypot(*R), 0); ang = lambda v, a, b: math.acos(((a[0] - v[0]) * (b[0] - v[0]) + (a[1] - v[1]) * (b[1] - v[1])) / math.dist(v, a) / math.dist(v, b))
    assert near(ang(R, L, M), 3 * ang(L, K, R)) and max(ang(K, L, M), ang(L, K, M), ang(M, K, L)) < math.pi / 2

A.zapisz()
