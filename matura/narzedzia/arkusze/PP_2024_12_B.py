#!/usr/bin/env python3
"""Bliźniaki do arkusza PP-2024-12. Treść autorska Q Matury; dopisuje zadania do matura/data/arkusze/PP-2024-12.json."""
import math
from fractions import Fraction as Fr
from statistics import mean, median
from wspolne import Blizniaki, luka, WYB, PF, UZ, UZP, SCH_LUKI
from rysunki import Svg, Graph

A = Blizniaki('PP-2024-12', 'próbna matura PP, grudzień 2024', dop='próbnej matury PP, grudzień 2024')
tw = A.tw


# ---------- rysunki ----------
def fig10():
    g = Graph(-5, 6, -3, 4, u=24)
    g.seg((-4, -2), (0, 2)); g.seg((0, 2), (3, 2)); g.seg((3, 2), (5, 0))
    g.pt((-4, -2)); g.pt((0, 2)); g.pt((3, 2)); g.pt((5, 0), open_=True); g.text(g.P(4.2, 2.6), 'y = f(x)', size=14)
    return g.svg()


def fig11():
    g = Graph(-6, 4, -3, 5, u=26); g.seg((-6, -1), (4, 4)); g.text(g.P(2, 4.2), 'y = f(x)', size=14)
    return g.svg()


def prosty(s, v, a, b, k=11):
    """Znak kąta prostego przy wierzchołku v między ramionami va i vb."""
    e = [((p[0] - v[0]) / math.dist(p, v) * k, (p[1] - v[1]) / math.dist(p, v) * k) for p in (a, b)]
    s.poly([(v[0] + e[0][0], v[1] + e[0][1]), (v[0] + e[0][0] + e[1][0], v[1] + e[0][1] + e[1][1]), (v[0] + e[1][0], v[1] + e[1][1])], close=False, w=1)


def fig17():
    s = Svg(320, 216, 15); u = 50; A_, B, C, D = (46, 186), (46 + 5 * u, 186), (46, 186 - u * math.sqrt(11)), (46 + 2 * u, 186)
    s.poly([A_, B, C]); s.line(C, D); prosty(s, A_, B, C)
    s.text((A_[0] - 6, 204), 'A'); s.text((B[0] + 4, 204), 'B'); s.text((C[0], C[1] - 7), 'C'); s.text((D[0], 204), 'D')
    s.text((A_[0] - 22, 110), '√11', italic=False); s.text(((B[0] + C[0]) / 2 + 12, 98), '6', italic=False); s.text(((B[0] + D[0]) / 2, 204), '3', italic=False)
    return s.svg()


def fig19():
    s = Svg(320, 184, 15); u = 22; P = lambda x, y: (24 + x * u, 156 - y * u); A_, B, C, D = P(0, 0), P(12.5, 0), P(4.5, 6), P(0, 6)
    s.poly([A_, B, C, D]); s.line(A_, C); prosty(s, D, A_, C); prosty(s, C, A_, B)
    s.text((A_[0] - 7, 174), 'A'); s.text((B[0] + 6, 174), 'B'); s.text((C[0] + 4, C[1] - 7), 'C'); s.text((D[0] - 5, D[1] - 7), 'D')
    s.text((P(6.25, 0)[0], 174), '12,5', italic=False); s.text((P(2.25, 3)[0] + 16, P(0, 3)[1] + 8), '7,5', italic=False)
    return s.svg()


def fig20():
    s = Svg(270, 262, 15); c, r = (135, 130), 108; P = lambda d: (c[0] + r * math.cos(math.radians(d)), c[1] - r * math.sin(math.radians(d)))
    A_, B, C = P(-125), P(-45), P(80); s.circle(c, r); s.angle(C, A_, B, r=30, label='40°', lr=46); s.line(C, A_); s.line(C, B); s.dot(c, r=2.6)
    s.text((c[0] - 13, c[1] + 2), 'S'); s.text((A_[0] - 8, A_[1] + 14), 'A'); s.text((B[0] + 10, B[1] + 12), 'B'); s.text((C[0] + 3, C[1] - 7), 'C')
    return s.svg()


def fig30():
    s = Svg(230, 250, 15); a, h, d = 84, 168, (58, -44); A_ = (34, 222); B = (A_[0] + a, A_[1]); C = (B[0] + d[0], B[1] + d[1]); D = (A_[0] + d[0], A_[1] + d[1]); up = lambda p: (p[0], p[1] - h)
    E, F, G, H = map(up, (A_, B, C, D)); s.poly([A_, B, F, E]); s.poly([E, F, G, H]); s.poly([F, B, C, G], close=False)
    for q in (A_, C, H): s.line(D, q, dash=True)
    for p, t, dx, dy in ((A_, 'A', -8, 14), (B, 'B', 4, 16), (C, 'C', 11, 5), (D, 'D', -10, 1), (E, 'E', -11, 2), (F, 'F', 11, 9), (G, 'G', 9, -4), (H, 'H', -6, -6)): s.text((p[0] + dx, p[1] + dy), t)
    s.text((A_[0] + a / 2, 238), 'x')
    return s.svg()


# ---------- zadania ----------
tw('1', 1, 'Liczby $x_1$ i $x_2$ są różnymi rozwiązaniami równania $|x-3|=8$.\n\n' + WYB + '\n\nSuma $x_1+x_2$ jest równa',
   opcje={'A': '$(-6)$', 'B': '$6$', 'C': '$11$', 'D': '$16$'}, poprawna='B',
   bledy={'A': 'To suma rozwiązań równania $|x+3|=8$; sprawdź znak w środku wartości bezwzględnej.', 'C': 'To tylko jedno z dwóch rozwiązań.', 'D': 'Drugim rozwiązaniem jest $-5$; dodano liczbę $5$.'},
   hint=['Których liczb szukamy na osi, skoro ich odległość od $3$ jest równa $8$?', '$x-3=8$ albo $x-3=-8$.'],
   rozwiazanie='$x=11$ lub $x=-5$; $11+(-5)=6$.')

tw('2', 1, WYB + '\n\nLiczba $\\left(\\sqrt[4]{3}\\cdot\\frac13\\right)^{-4}$ jest równa',
   opcje={'A': '$3^{-5}$', 'B': '$3^{-3}$', 'C': '$3$', 'D': '$3^{3}$'}, poprawna='D',
   bledy={'A': 'Ułamek $\\tfrac13$ to $3^{-1}$; potraktowano go jak $3$.', 'B': 'Iloczyn $\\left(-\\tfrac34\\right)\\cdot(-4)$ jest dodatni.', 'C': 'Wykładniki w nawiasie pomnożono, a przy mnożeniu potęg trzeba je dodać.'},
   hint=['Zapisz oba czynniki jako potęgi trójki.', 'W nawiasie jest $3^{\\frac14}\\cdot3^{-1}=3^{-\\frac34}$.'],
   rozwiazanie='$\\left(3^{\\frac14-1}\\right)^{-4}=\\left(3^{-\\frac34}\\right)^{-4}=3^3$.')

tw('3', 2, '**Wykaż, że liczba $3^{100}+9^{49}+81^{24}$ jest podzielna przez $91$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Przekształcenie do postaci $91\\cdot n$, $n\\in\\mathbb N$, np. $91\\cdot3^{96}$.'}, {'pkt': 1, 'kryterium': 'Zapisanie $3^{100}+3^{98}+3^{96}$ albo wyłączenie wspólnego czynnika.'}],
   hint=['Zapisz wszystkie składniki jako potęgi trójki.', 'Wyłącz przed nawias najmniejszą z tych potęg, $3^{96}$.'],
   rozwiazanie='$3^{100}+3^{98}+3^{96}=3^{96}(3^4+3^2+1)=91\\cdot3^{96}$.')

tw('4', 1, WYB + '\n\nDla każdej dodatniej liczby rzeczywistej $x$ i każdej dodatniej liczby rzeczywistej $y$ wartość wyrażenia $\\log_5x-3\\log_5y$ jest równa wartości wyrażenia',
   opcje={'A': '$\\log_5\\frac{x}{y^3}$', 'B': '$\\log_5\\frac{x}{3y}$', 'C': '$\\log_5\\left(\\frac xy\\right)^3$', 'D': '$\\log_5(xy^3)$'}, poprawna='A',
   bledy={'B': 'Współczynnik $3$ przed logarytmem staje się wykładnikiem liczby $y$; wpisano go jako czynnik.', 'C': 'Trójka stoi tylko przed $\\log_5y$, więc do trzeciej potęgi podnosimy samo $y$.', 'D': 'Różnica logarytmów to logarytm ilorazu; tu zapisano iloczyn.'},
   hint=['Przenieś współczynnik $3$ do wykładnika: $3\\log_5y=\\log_5y^3$.', 'Różnica logarytmów o tej samej podstawie to logarytm ilorazu.'],
   rozwiazanie='$\\log_5x-\\log_5y^3=\\log_5\\tfrac{x}{y^3}$.')

tw('5', 1, 'Pan Tomasz wpłacił do banku $40\\,000$ zł na lokatę dwuletnią z rocznym oprocentowaniem $p\\%$ (procent składany). Na koniec okresu oszczędzania na lokacie było $43\\,681$ zł (bez podatków).\n\n' + WYB + '\n\nOprocentowanie lokaty w skali roku było równe',
   opcje={'A': '$4\\%$', 'B': '$4{,}5\\%$', 'C': '$4{,}6\\%$', 'D': '$5\\%$'}, poprawna='B',
   bledy={'A': 'Przy $4\\%$ byłoby $40\\,000\\cdot1{,}04^2=43\\,264$ zł.', 'C': 'Przyrost podzielono równo na dwa lata, a w drugim roku odsetki nalicza się także od odsetek.', 'D': 'Przy $5\\%$ byłoby $40\\,000\\cdot1{,}05^2=44\\,100$ zł.'},
   hint=['Kapitał co roku mnoży się przez tę samą liczbę $q$, więc $40\\,000\\cdot q^2=43\\,681$.', '$q^2=1{,}092025$. Możesz też sprawdzić odpowiedzi po kolei.'],
   rozwiazanie='$q^2=1{,}092025$, $q=1{,}045$, czyli $4{,}5\\%$.')

tw('6', 1, WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od $(-2)$, $0$ oraz $2$ wartość wyrażenia $\\dfrac{x^2}{x^2-4}:\\dfrac{2x}{x-2}$ jest równa wartości wyrażenia',
   opcje={'A': '$\\frac{x}{2x-4}$', 'B': '$\\frac{1}{2x+4}$', 'C': '$\\frac{x}{2x+4}$', 'D': '$\\frac{x}{2x+2}$'}, poprawna='C',
   bledy={'A': 'Skraca się czynnik $x-2$, a w mianowniku zostaje $x+2$.', 'B': 'W liczniku było $x^2$; po skróceniu przez $x$ zostaje jeszcze $x$.', 'D': 'Dwójkę mnożymy przez oba składniki sumy: $2(x+2)=2x+4$.'},
   hint=['Dzielenie przez ułamek to mnożenie przez jego odwrotność.', 'Rozłóż mianownik: $x^2-4=(x-2)(x+2)$.'],
   rozwiazanie='$\\frac{x^2}{(x-2)(x+2)}\\cdot\\frac{x-2}{2x}=\\frac{x}{2(x+2)}=\\frac{x}{2x+4}$.')

tw('7', 1, 'Para liczb $x=2$ i $y=-3$ jest rozwiązaniem układu równań $$\\begin{cases} ax+2y=4\\\\ 3x+by=12\\end{cases}$$ gdzie $a$ oraz $b$ są liczbami rzeczywistymi.\n\n' + WYB + '\n\nWartość wyrażenia $a\\cdot b$ jest równa',
   opcje={'A': '$(-10)$', 'B': '$2$', 'C': '$3$', 'D': '$10$'}, poprawna='A',
   bledy={'B': 'W pierwszym równaniu $2y=-6$, więc $2a-6=4$ i $a=5$.', 'C': 'To suma $a+b$; pytanie dotyczy iloczynu.', 'D': 'W drugim równaniu $6-3b=12$, więc $b=-2$; zgubiono minus.'},
   hint=['Podstaw $x=2$ i $y=-3$ do obu równań.', '$2a-6=4$ oraz $6-3b=12$.'],
   rozwiazanie='$a=5$, $b=-2$, $ab=-10$.')

tw('8', 3, '**Rozwiąż równanie** $$\\frac{x-4}{x+2}=\\frac{x}{3x+6}.$$ Zapisz konieczne założenie i obliczenia.',
   schemat=[{'pkt': 3, 'kryterium': 'Założenie $x\\ne-2$ i wynik $x=6$.'}, {'pkt': 2, 'kryterium': 'Przekształcenie do równania liniowego $3(x-4)=x$ i rozwiązanie $x=6$ (bez założenia).'}, {'pkt': 1, 'kryterium': 'Zapisanie założenia $x\\ne-2$ albo przekształcenie do równania liniowego.'}],
   odpowiedz='$x=6$', hint=['Porównaj mianowniki: $3x+6=3(x+2)$.', 'Pomnóż obie strony przez $3(x+2)$.'],
   rozwiazanie='$x\\ne-2$; $3(x-4)=x\\Rightarrow 2x=12\\Rightarrow x=6$.')

tw('9', 2, '**Rozwiąż nierówność** $$x(x+2)\\le15.$$ Zapisz obliczenia.',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik $x\\in[-5,3]$.'}, {'pkt': 1, 'kryterium': 'Pierwiastki trójmianu $x^2+2x-15$: $-5$ i $3$.'}],
   odpowiedz='$x\\in[-5,3]$', hint=['Przenieś wszystko na lewą stronę: $x^2+2x-15\\le0$.', '$\\Delta=64$.'],
   rozwiazanie='$(x+5)(x-3)\\le0\\Rightarrow x\\in[-5,3]$.')

tw('10', 4, 'Funkcja $f$ jest określona następująco:\n$$f(x)=\\begin{cases} x+2 & \\text{dla } x\\in[-4,0]\\\\ 2 & \\text{dla } x\\in(0,3]\\\\ -x+5 & \\text{dla } x\\in(3,5)\\end{cases}$$\nWykres funkcji $y=f(x)$ przedstawiono na rysunku.\n\n' + UZP, rysunek=fig10(),
   luki=[luka('1. Dziedziną funkcji $f$ jest przedział', '[-4,5)'), luka('2. Zbiorem wartości funkcji $f$ jest przedział', '[-2,2]'), luka('3. Zbiorem argumentów, dla których $f$ przyjmuje wartości ujemne, jest przedział', '[-4,-2)'), luka('4. Zbiorem argumentów, dla których $f$ przyjmuje największą wartość, jest przedział', '[0,3]')],
   bledy_luk={'1': {'[-4,5]': 'Przy $x=5$ jest puste kółko, więc $5$ nie należy do dziedziny.', '(-4,5)': 'Przy $x=-4$ kółko jest pełne, więc $-4$ należy do dziedziny.'}, '2': {'[-2,2)': 'Wartość $2$ funkcja przyjmuje, np. dla $x=1$.'}, '3': {'[-4,-2]': 'Dla $x=-2$ funkcja ma wartość $0$, która nie jest ujemna.', '(-4,-2)': 'Dla $x=-4$ kółko jest pełne, a $f(-4)=-2$.'}, '4': {'(0,3]': 'Dla $x=0$ pierwszy wzór też daje $0+2=2$.'}},
   hint=['Wartości ujemne to części wykresu pod osią $Ox$.', 'Największa wartość to $2$. Sprawdź, czy przyjmuje ją także dla $x=0$.'],
   rozwiazanie='$[-4,5)$; $[-2,2]$; $[-4,-2)$; $[0,3]$.',
   schemat=[{'pkt': k, 'kryterium': f'Poprawne uzupełnienie {s}.'} for k, s in ((4, 'czterech zdań'), (3, 'trzech zdań'), (2, 'dwóch zdań'), (1, 'jednego zdania'))])

tw('11', 1, 'Miejscem zerowym funkcji liniowej $f$ jest liczba $(-4)$, a wykres funkcji $f$ przecina oś $Oy$ w punkcie $(0,2)$ (zobacz rysunek).\n\n' + PF, rysunek=fig11(),
   stwierdzenia=['Współczynnik kierunkowy prostej, która jest wykresem funkcji $f$, jest równy $2$.', 'Pole trójkąta ograniczonego osiami układu współrzędnych oraz wykresem funkcji $f$ jest równe $4$.'], poprawna='FP',
   bledy_pf={'1': 'Przyrost wartości $2$ dzielimy przez przyrost argumentu $4$: $a=\\tfrac12$. Liczba $2$ to wyraz wolny.', '2': 'Przyprostokątne mają długości $4$ i $2$, więc $P=\\tfrac12\\cdot4\\cdot2=4$.'},
   hint=['O ile rośnie wartość funkcji, gdy argument zmienia się od $-4$ do $0$?', 'Trójkąt jest prostokątny, a jego przyprostokątne leżą na osiach.'],
   rozwiazanie='$a=\\frac{2-0}{0-(-4)}=\\frac12$; $P=\\frac12\\cdot4\\cdot2=4$.')

W12 = 'W kartezjańskim układzie współrzędnych $(x,y)$ wykresem funkcji kwadratowej $f$ jest parabola, której wierzchołkiem jest punkt $(-2,0)$. Ta parabola przechodzi przez punkt $(0,8)$.'
tw('12.1', 1, WYB + '\n\nFunkcja $f$ jest malejąca w przedziale', wstep=W12,
   opcje={'A': '$(-\\infty,-2]$', 'B': '$(-\\infty,0]$', 'C': '$[-2,+\\infty)$', 'D': '$[0,+\\infty)$'}, poprawna='A',
   bledy={'B': 'Funkcja przestaje maleć w wierzchołku, czyli dla $x=-2$; w przedziale $[-2,0]$ już rośnie.', 'C': 'Ramiona paraboli są skierowane w górę, więc na prawo od wierzchołka funkcja rośnie.', 'D': 'Na prawo od wierzchołka funkcja rośnie.'},
   hint=['Wierzchołek leży na osi $Ox$, a punkt $(0,8)$ powyżej niej. Dokąd skierowane są ramiona?', 'Taka funkcja maleje aż do wierzchołka.'],
   rozwiazanie='$a\\gt 0$, więc $f$ jest malejąca w $(-\\infty,-2]$.')

tw('12.2', 2, 'Uzupełnij zdanie. Wybierz dwie właściwe odpowiedzi spośród oznaczonych literami A–F i wpisz te litery w wykropkowanych miejscach.\n\nWzór funkcji $f$ zapisano w odpowiedziach oznaczonych literami: … oraz … .\n\nA. $f(x)=2x^2+8$  B. $f(x)=2(x-2)^2$  C. $f(x)=2x^2+8x+8$\n\nD. $f(x)=x^2+4x+4$  E. $f(x)=2(x+2)^2$  F. $f(x)=2x^2-8x+8$', wstep=W12,
   luki=[luka('Pierwsza litera:', 'C', 'C', 'c', 'E', 'e'), luka('Druga litera:', 'E', 'E', 'e', 'C', 'c')],
   schemat=[{'pkt': 2, 'kryterium': 'Wskazanie obu wzorów: C i E.'}, {'pkt': 1, 'kryterium': 'Wskazanie jednego poprawnego wzoru.'}], uwagi=['Kolejność liter nie ma znaczenia; wpisz dwie różne litery.'], rozne=1,
   hint=['Postać kanoniczna: $f(x)=a(x+2)^2$. Współczynnik $a$ obliczysz z punktu $(0,8)$.', 'Rozwiń $2(x+2)^2$.'],
   rozwiazanie='$4a=8$, $a=2$, $f(x)=2(x+2)^2=2x^2+8x+8$: C i E.')

tw('12.3', 1, 'Funkcja kwadratowa $g$ jest określona wzorem $g(x)=f(x)-2$.\n\n' + PF, wstep=W12,
   stwierdzenia=['Funkcja $g$ ma dwa miejsca zerowe.', 'Osią symetrii wykresu funkcji $g$ jest prosta o równaniu $x=-4$.'], poprawna='PF',
   bledy_pf={'1': 'Po przesunięciu o $2$ w dół wierzchołek leży pod osią $Ox$, a ramiona są skierowane w górę, więc parabola przecina oś dwa razy.', '2': 'Przesunięcie w pionie nie zmienia osi symetrii: jest nią nadal prosta $x=-2$.'},
   hint=['Wykres $g$ to wykres $f$ przesunięty o $2$ jednostki w dół.', 'Wierzchołek wykresu $g$: $(-2,-2)$.'],
   rozwiazanie='$2(x+2)^2=2$ dla $x=-3$ i $x=-1$; oś symetrii $x=-2$.')

tw('13', 1, 'Funkcja $f$ jest określona wzorem $f(x)=\\log_5x$ dla każdej dodatniej liczby rzeczywistej $x$.\n\n' + PF,
   stwierdzenia=['Wartość funkcji $f$ dla argumentu $125$ jest równa $3$.', 'Funkcja $f$ jest malejąca.'], poprawna='PF',
   bledy_pf={'1': '$\\log_5125=3$, bo $5^3=125$.', '2': 'Podstawa $5$ jest większa od $1$, więc funkcja jest rosnąca.'},
   hint=['Do jakiej potęgi trzeba podnieść $5$, aby otrzymać $125$?', 'Porównaj wartości $\\log_51$, $\\log_55$ i $\\log_525$.'],
   rozwiazanie='$f(125)=3$; podstawa większa od $1$, więc $f$ jest rosnąca.')

tw('14', 1, 'Ciąg $(a_n)$ jest określony wzorem $a_n=4\\cdot(-1)^n+5$ dla każdej liczby naturalnej $n\\ge1$.\n\n' + PF,
   stwierdzenia=['Ciąg $(a_n)$ jest arytmetyczny.', 'Suma dziesięciu początkowych kolejnych wyrazów ciągu $(a_n)$ jest równa $50$.'], poprawna='FP',
   bledy_pf={'1': 'Różnice kolejnych wyrazów to na przemian $8$ i $-8$.', '2': 'Dziesięć wyrazów to pięć par $1$ i $9$, a $5\\cdot10=50$.'},
   hint=['Wypisz kilka początkowych wyrazów: $1,9,1,9,\\dots$', 'Pogrupuj wyrazy w pary.'],
   rozwiazanie='Różnice są na przemian równe $8$ i $-8$, więc ciąg nie jest arytmetyczny; $5\\cdot(1+9)=50$.')

tw('15', 1, WYB + '\n\nTrzywyrazowy ciąg $(m,\\ 3m-4,\\ 2m+1)$ jest arytmetyczny, gdy liczba $m$ jest równa',
   opcje={'A': '$(-3)$', 'B': '$1$', 'C': '$\\frac53$', 'D': '$3$'}, poprawna='D',
   bledy={'A': 'Błąd znaku przy przenoszeniu wyrazów: $6m-3m=1+8$.', 'B': 'Dla $m=1$ ciąg to $1,-1,3$, a jego różnice $-2$ i $4$ nie są równe.', 'C': 'Przez $2$ trzeba pomnożyć cały środkowy wyraz: $2(3m-4)=6m-8$.'},
   hint=['Środkowy wyraz jest średnią arytmetyczną wyrazów skrajnych.', '$2(3m-4)=m+(2m+1)$.'],
   rozwiazanie='$6m-8=3m+1\\Rightarrow m=3$.')

tw('16', 1, 'Dany jest ciąg geometryczny $(a_n)$, w którym $a_2=\\frac14$ oraz $a_3=\\frac1{10}$.\n\n' + WYB + '\n\nPiąty wyraz ciągu $(a_n)$ jest równy',
   opcje={'A': '$\\left(-\\frac15\\right)$', 'B': '$\\frac4{625}$', 'C': '$\\frac2{125}$', 'D': '$\\frac1{25}$'}, poprawna='C',
   bledy={'A': 'Dodawano stałą różnicę, a w ciągu geometrycznym mnożymy przez stały iloraz.', 'B': 'To szósty wyraz ciągu.', 'D': 'To czwarty wyraz ciągu.'},
   hint=['Iloraz ciągu to $q=\\frac{a_3}{a_2}$.', 'Od trzeciego wyrazu do piątego są dwa kroki: $a_5=a_3q^2$.'],
   rozwiazanie='$q=\\frac25$, $a_5=\\frac1{10}\\cdot\\frac4{25}=\\frac2{125}$.')

W17 = 'Dany jest trójkąt prostokątny $ABC$, w którym $|AC|=\\sqrt{11}$ i $|BC|=6$. Na przyprostokątnej $AB$ leży taki punkt $D$, że $|BD|=3$ (zobacz rysunek).'
tw('17.1', 1, WYB + '\n\nSinus kąta ostrego $ABC$ jest równy', wstep=W17, rysunek=fig17(),
   opcje={'A': '$\\frac12$', 'B': '$\\frac{\\sqrt{11}}6$', 'C': '$\\frac{\\sqrt{11}}5$', 'D': '$\\frac56$'}, poprawna='B',
   bledy={'A': 'Odcinek $BD$ to tylko część przyprostokątnej; do sinusa potrzebny jest bok $AC$.', 'C': 'To tangens kąta $ABC$.', 'D': 'To cosinus kąta $ABC$.'},
   hint=['Która przyprostokątna leży naprzeciw kąta $ABC$?', 'Przeciwprostokątną jest $BC$.'],
   rozwiazanie='$\\sin\\angle ABC=\\frac{|AC|}{|BC|}=\\frac{\\sqrt{11}}6$.')

tw('17.2', 1, WYB + '\n\nTangens kąta ostrego $ADC$ jest równy', wstep=W17, rysunek=fig17(),
   opcje={'A': '$\\frac{\\sqrt{11}}5$', 'B': '$\\frac{\\sqrt{11}}3$', 'C': '$\\frac{\\sqrt{11}}2$', 'D': '$\\frac{2\\sqrt{11}}{11}$'}, poprawna='C',
   bledy={'A': 'To tangens kąta $ABC$.', 'B': 'Użyto odcinka $BD$; kąt $ADC$ leży w trójkącie $ADC$, więc potrzebny jest odcinek $AD$.', 'D': 'To odwrotność szukanej liczby: podzielono $|AD|$ przez $|AC|$.'},
   hint=['Oblicz $|AB|$ z twierdzenia Pitagorasa, a potem $|AD|$.', '$|AB|=\\sqrt{36-11}=5$, więc $|AD|=2$.'],
   rozwiazanie='$|AB|=5$, $|AD|=2$, $\\operatorname{tg}\\angle ADC=\\frac{\\sqrt{11}}2$.')

tw('18', 1, 'Kąt o mierze $\\alpha$ jest rozwarty oraz $\\sin\\alpha=\\frac{\\sqrt5}3$.\n\n' + WYB + '\n\nCosinus kąta o mierze $\\alpha$ jest równy',
   opcje={'A': '$\\left(-\\frac23\\right)$', 'B': '$\\left(-\\frac49\\right)$', 'C': '$\\frac49$', 'D': '$\\frac23$'}, poprawna='A',
   bledy={'B': 'Liczba $\\tfrac49$ to $\\cos^2\\alpha$; trzeba jeszcze obliczyć pierwiastek.', 'C': 'To $\\cos^2\\alpha$.', 'D': 'Cosinus kąta rozwartego jest ujemny.'},
   hint=['Skorzystaj z jedynki trygonometrycznej: $\\cos^2\\alpha=1-\\frac59$.', 'Jaki znak ma cosinus kąta rozwartego?'],
   rozwiazanie='$\\cos^2\\alpha=\\frac49$ i $\\cos\\alpha\\lt 0$, więc $\\cos\\alpha=-\\frac23$.')

tw('19', 4, 'W trapezie prostokątnym $ABCD$ dłuższa podstawa $AB$ ma długość $12{,}5$. Krótsza przekątna $AC$ ma długość $7{,}5$ i dzieli trapez na dwa trójkąty prostokątne (zobacz rysunek).\n\n**Oblicz pole trapezu $ABCD$.** Zapisz obliczenia.', rysunek=fig19(),
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik $P=51$.'}, {'pkt': 3, 'kryterium': '$|AD|=6$ i $|CD|=4{,}5$ albo pola trójkątów $37{,}5$ i $13{,}5$.'}, {'pkt': 2, 'kryterium': '$|BC|=10$ i wysokość $6$ albo równoważny postęp (np. podobieństwo trójkątów).'}, {'pkt': 1, 'kryterium': '$|BC|=10$ albo zauważenie podobieństwa trójkątów $ACD$ i $BAC$.'}],
   odpowiedz='$51$', hint=['Trójkąt $ABC$ jest prostokątny przy wierzchołku $C$. Oblicz $|BC|$.', 'Wysokość trapezu jest zarazem wysokością trójkąta $ABC$ opuszczoną z $C$. Pole tego trójkąta zapisz na dwa sposoby.'],
   rozwiazanie='$|BC|=\\sqrt{12{,}5^2-7{,}5^2}=10$; $h=\\frac{7{,}5\\cdot10}{12{,}5}=6$; $|CD|=\\sqrt{56{,}25-36}=4{,}5$; $P=\\frac{12{,}5+4{,}5}2\\cdot6=51$.')

tw('20', 1, 'Dany jest okrąg o środku w punkcie $S$ i promieniu $9$. Miara kąta wpisanego $ACB$ jest równa $40^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nDługość łuku $AB$, na którym oparty jest kąt wpisany $ACB$, jest równa', rysunek=fig20(),
   opcje={'A': '$2\\pi$', 'B': '$4\\pi$', 'C': '$14\\pi$', 'D': '$18\\pi$'}, poprawna='B',
   bledy={'A': 'Długość łuku wyznacza kąt środkowy; ma on $80^\\circ$, dwa razy więcej niż wpisany.', 'C': 'To długość drugiego łuku $AB$, na którym leży punkt $C$.', 'D': 'To długość całego okręgu.'},
   hint=['Kąt środkowy oparty na tym samym łuku jest dwa razy większy od wpisanego.', 'Łuk stanowi $\\frac{80}{360}$ okręgu o promieniu $9$.'],
   rozwiazanie='$\\frac{80}{360}\\cdot2\\pi\\cdot9=4\\pi$.')

tw('21', 1, 'Punkty $A=(-1,-2)$ oraz $C=(5,0)$ są przeciwległymi wierzchołkami kwadratu $ABCD$.\n\n' + WYB + '\n\nDługość boku kwadratu $ABCD$ jest równa',
   opcje={'A': '$\\sqrt{10}$', 'B': '$2\\sqrt5$', 'C': '$2\\sqrt{10}$', 'D': '$20$'}, poprawna='B',
   bledy={'A': 'To połowa przekątnej.', 'C': 'To długość przekątnej $AC$.', 'D': 'To pole kwadratu, czyli kwadrat długości boku.'},
   hint=['Czym w kwadracie jest odcinek $AC$?', 'Przekątna kwadratu o boku $a$ ma długość $a\\sqrt2$.'],
   rozwiazanie='$|AC|=\\sqrt{36+4}=\\sqrt{40}$, $a=\\frac{\\sqrt{40}}{\\sqrt2}=\\sqrt{20}=2\\sqrt5$.')

tw('22', 1, 'Prosta $k$ ma równanie $y=4x-5$. Prosta $l$ jest równoległa do prostej $k$ i przecina oś $Oy$ w punkcie $(0,-2)$. Punkt $(3,p)$ należy do prostej $l$.\n\n' + WYB + '\n\nLiczba $p$ jest równa',
   opcje={'A': '$(-14)$', 'B': '$7$', 'C': '$10$', 'D': '$12$'}, poprawna='C',
   bledy={'A': 'Proste równoległe mają ten sam współczynnik kierunkowy: $4$.', 'B': 'Punkt podstawiono do równania prostej $k$.', 'D': 'Pominięto wyraz wolny $-2$.'},
   hint=['Zapisz równanie prostej $l$: współczynnik kierunkowy jak w prostej $k$, wyraz wolny z punktu na osi $Oy$.', 'Podstaw $x=3$ do $y=4x-2$.'],
   rozwiazanie='$l:\\ y=4x-2$, $p=4\\cdot3-2=10$.')

tw('23', 1, 'Dane są okręgi: $o_1:(x+3)^2+(y-5)^2=4$, $o_2:(x-2)^2+(y-3)^2=4$, $o_3:(x+4)^2+(y-1)^2=9$, $o_4:(x-5)^2+(y+2)^2=16$.\n\n' + WYB + '\n\nOkręgiem, który nie ma żadnego punktu wspólnego z osiami układu współrzędnych, jest',
   opcje={'A': '$o_1$', 'B': '$o_2$', 'C': '$o_3$', 'D': '$o_4$'}, poprawna='A',
   bledy={'B': 'Środek leży w odległości $2$ od osi $Oy$, a promień jest równy $2$, więc okrąg jest styczny do tej osi.', 'C': 'Środek leży w odległości $1$ od osi $Ox$, a promień jest równy $3$.', 'D': 'Środek leży w odległości $2$ od osi $Ox$, a promień jest równy $4$.'},
   hint=['Odczytaj środek i promień każdego okręgu.', 'Odległości środka $(a,b)$ od osi to $|b|$ i $|a|$. Obie muszą być większe od promienia.'],
   rozwiazanie='$o_1$: środek $(-3,5)$, $r=2$, a $2\\lt3$ i $2\\lt5$.')

tw('24', 1, 'Podstawą ostrosłupa prawidłowego czworokątnego jest kwadrat o boku $6$. Ściana boczna jest nachylona do płaszczyzny podstawy pod kątem $\\alpha$, takim że $\\operatorname{tg}\\alpha=4$.\n\n' + WYB + '\n\nWysokość tego ostrosłupa jest równa',
   opcje={'A': '$\\frac34$', 'B': '$12$', 'C': '$12\\sqrt2$', 'D': '$24$'}, poprawna='B',
   bledy={'A': 'Podzielono przez tangens; wysokość to $3\\cdot\\operatorname{tg}\\alpha$.', 'C': 'Użyto połowy przekątnej; kąt nachylenia ściany leży w trójkącie z połową boku podstawy.', 'D': 'Użyto całego boku; spodek wysokości leży w odległości połowy boku od krawędzi podstawy.'},
   hint=['Narysuj trójkąt prostokątny: wysokość ostrosłupa, odcinek od środka podstawy do środka boku i wysokość ściany bocznej.', '$\\operatorname{tg}\\alpha=\\frac H3$.'],
   rozwiazanie='$\\frac H3=4$, $H=12$.')

tw('25', 1, 'Długości trzech krawędzi wychodzących z jednego wierzchołka prostopadłościanu są trzema kolejnymi nieparzystymi liczbami naturalnymi. Najkrótsza z nich ma długość $p$.\n\n' + WYB + '\n\nObjętość tego prostopadłościanu jest równa',
   opcje={'A': '$p^3+3p^2+2p$', 'B': '$p^3-6p^2+8p$', 'C': '$p^3+6p+8$', 'D': '$p^3+6p^2+8p$'}, poprawna='D',
   bledy={'A': 'Tak byłoby dla kolejnych liczb naturalnych $p$, $p+1$, $p+2$; kolejne liczby nieparzyste różnią się o $2$.', 'B': 'Tak byłoby, gdyby $p$ oznaczało najdłuższą krawędź.', 'C': 'Przez $p$ trzeba pomnożyć każdy składnik sumy $p^2+6p+8$.'},
   hint=['O ile różnią się kolejne liczby nieparzyste?', 'Krawędzie mają długości $p$, $p+2$, $p+4$.'],
   rozwiazanie='$p(p+2)(p+4)=p(p^2+6p+8)=p^3+6p^2+8p$.')

tw('26', 2, 'Objętość stożka o wysokości $6$ jest równa $24\\pi$.\n\n**Oblicz miarę kąta rozwarcia tego stożka.** Zapisz obliczenia.',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik $60^\\circ$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $r^2=12$.'}], odpowiedz='$60^\\circ$',
   hint=['Oblicz promień podstawy: $\\frac13\\pi r^2\\cdot6=24\\pi$.', 'Wysokość dzieli kąt rozwarcia na połowy: $\\operatorname{tg}\\frac\\alpha2=\\frac rH$.'],
   rozwiazanie='$r=2\\sqrt3$, $\\operatorname{tg}\\frac\\alpha2=\\frac{2\\sqrt3}6=\\frac{\\sqrt3}3$, $\\frac\\alpha2=30^\\circ$, $\\alpha=60^\\circ$.')

tw('27', 1, WYB + '\n\nWszystkich liczb naturalnych czterocyfrowych parzystych, w których zapisie występują wyłącznie cyfry $0,1,2,3,4$, jest',
   opcje={'A': '$200$', 'B': '$300$', 'C': '$375$', 'D': '$500$'}, poprawna='B',
   bledy={'A': 'Pominięto liczby zakończone zerem; one też są parzyste.', 'C': 'Dopuszczono zero na pierwszym miejscu.', 'D': 'To liczba wszystkich takich liczb, także nieparzystych.'},
   hint=['Którą cyfrą nie może zaczynać się liczba czterocyfrowa? Na jakie cyfry kończy się liczba parzysta?', 'Pierwsza cyfra: $4$ możliwości; ostatnia: $3$; każda z dwóch środkowych: $5$.'],
   rozwiazanie='$4\\cdot5\\cdot5\\cdot3=300$.')

tw('28', 2, 'Dane są zbiory $C=\\{1,2,3,4,5\\}$ oraz $D=\\{6,7,8,9\\}$. Losujemy jedną liczbę ze zbioru $C$, a następnie jedną ze zbioru $D$.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że iloczyn wylosowanych liczb będzie podzielny przez $6$.** Zapisz obliczenia.',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik $P(A)=\\frac25$.'}, {'pkt': 1, 'kryterium': '$|\\Omega|=20$ albo poprawne zdarzenia sprzyjające, albo $|A|=8$.'}], odpowiedz='$\\frac25$',
   hint=['Rozważ osobno każdą liczbę ze zbioru $D$.', '$6$: zawsze; $8$: gdy liczba z $C$ dzieli się przez $3$; $9$: gdy jest parzysta.'],
   rozwiazanie='$5+0+1+2=8$; $P(A)=\\frac8{20}=\\frac25$.')

tw('29', 2, 'Do szkolnego koła filmowego należy $40$ uczniów. Liczby filmów obejrzanych w październiku 2026 roku przedstawia tabela.\n\n| Liczba obejrzanych filmów | 2 | 3 | 4 | 5 | 6 |\n|---|---|---|---|---|---|\n| Liczba uczniów | 4 | 8 | 8 | 14 | 6 |\n\n' + UZ,
   luki=[luka('1. Średnia arytmetyczna liczby obejrzanych filmów jest równa', '4,25'), luka('2. Mediana liczby obejrzanych filmów jest równa', '4,5')],
   bledy_luk={'1': {'4': 'To średnia liczb $2,3,4,5,6$ bez uwzględnienia, ilu uczniów odpowiada każdej z nich.', '4,3': 'To zaokrąglenie; podaj wynik dokładny.'}, '2': {'4': 'To tylko $20.$ wynik; przy $40$ wynikach mediana jest średnią $20.$ i $21.$', '5': 'To tylko $21.$ wynik; przy $40$ wynikach mediana jest średnią $20.$ i $21.$'}},
   hint=['Do średniej: $2\\cdot4+3\\cdot8+4\\cdot8+5\\cdot14+6\\cdot6$.', 'Do mediany zsumuj liczby uczniów od lewej: $4,12,20,34,40$.'],
   rozwiazanie='$\\frac{170}{40}=4{,}25$; mediana $\\frac{4+5}2=4{,}5$.', schemat=SCH_LUKI[2])

tw('30', 4, 'Rozważamy wszystkie prostopadłościany $ABCDEFGH$, w których krawędź $AE$ jest $2$ razy dłuższa od krawędzi $AB$, a suma długości wszystkich dwunastu krawędzi jest równa $56$ (zobacz rysunek). Niech $P(x)$ oznacza pole powierzchni całkowitej takiego prostopadłościanu w zależności od długości $x$ krawędzi $AB$.\n\n**Wyznacz wzór i dziedzinę funkcji $P$. Oblicz długość $x$ krawędzi $AB$ tego z prostopadłościanów, którego pole powierzchni całkowitej jest największe.** Zapisz obliczenia.', rysunek=fig30(),
   schemat=[{'pkt': 4, 'kryterium': '$P(x)=-14x^2+84x$, $D=\\left(0,\\frac{14}3\\right)$ oraz $x=3$.'}, {'pkt': 3, 'kryterium': 'Wzór i dziedzina albo wzór i $x=3$.'}, {'pkt': 2, 'kryterium': 'Poprawny wzór $P(x)=-14x^2+84x$.'}, {'pkt': 1, 'kryterium': '$|AD|=14-3x$ albo wzór pola w zależności od krawędzi.'}],
   odpowiedz='$x=3$', hint=['$4(x+2x+|AD|)=56$, więc $|AD|=14-3x$. Wszystkie krawędzie mają dodatnie długości.', 'Pole to podwojona suma pól trzech różnych ścian: $P=2\\left(2x^2+x(14-3x)+2x(14-3x)\\right)$.'],
   rozwiazanie='$P(x)=-14x^2+84x$, $x\\in\\left(0,\\frac{14}3\\right)$; maksimum dla $x=\\frac{84}{28}=3$.')


# ---------- sprawdzenie wyników ----------
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(B[n]['pkt'] == A.orig[n]['pkt'] and B[n]['typ'] == A.orig[n]['typ'] for n in B)
KLUCZ = dict(zip('1 2 4 5 6 7 11 12.1 12.3 13 14 15 16 17.1 17.2 18 20 21 22 23 24 25 27'.split(), 'B D A B C A FP A PF PF FP D C B C A B B C A B D B'.split()))
for nr, p in KLUCZ.items(): assert B[nr]['poprawna'] == p, nr
R = [Fr(i, 6) for i in range(-60, 61)]
assert [x for x in range(-20, 21) if abs(x - 3) == 8] == [-5, 11] and [x for x in range(-20, 21) if abs(x + 3) == 8] == [-11, 5]
assert abs((3 ** .25 / 3) ** -4 - 27) < 1e-9 and 3 ** 100 + 9 ** 49 + 81 ** 24 == 91 * 3 ** 96
assert all(abs(math.log(x, 5) - 3 * math.log(y, 5) - math.log(x / y ** 3, 5)) < 1e-9 for x in (1, 2, 7) for y in (2, 3, 5))
assert 40000 * Fr('1.045') ** 2 == 43681 and Fr('1.045') ** 2 == Fr('1.092025') and round(3681 / 800, 1) == 4.6 and 40000 * Fr('1.04') ** 2 == 43264 and 40000 * Fr('1.05') ** 2 == 44100
assert all(x * x / (x * x - 4) / (2 * x / (x - 2)) == x / (2 * x + 4) for x in R if x not in (-2, 0, 2))
assert 5 * 2 + 2 * -3 == 4 and 3 * 2 + -2 * -3 == 12
assert [x for x in R if x != -2 and (x - 4) / (x + 2) == x / (3 * x + 6)] == [6] and all((x * (x + 2) <= 15) == (-5 <= x <= 3) for x in R)
f10 = lambda x: x + 2 if -4 <= x <= 0 else 2 if 0 < x <= 3 else 5 - x if 3 < x < 5 else None
D10 = [x for x in R if f10(x) is not None]; V = [f10(x) for x in D10]
assert D10[0] == -4 and f10(5) is None and (min(V), max(V)) == (-2, 2) and [x for x in D10 if f10(x) < 0] == [x for x in R if -4 <= x < -2] and [x for x in D10 if f10(x) == 2] == [x for x in R if 0 <= x <= 3]
f12 = lambda x: 2 * (x + 2) ** 2
assert f12(0) == 8 and all(f12(x) == 2 * x * x + 8 * x + 8 for x in R) and [x for x in R if f12(x) == 2] == [-3, -1] and all(f12(a) > f12(b) for a, b in zip(R, R[1:]) if b <= -2) and f12(-1) < f12(0)
for h in (lambda x: 2 * x * x + 8, lambda x: 2 * (x - 2) ** 2, lambda x: x * x + 4 * x + 4, lambda x: 2 * x * x - 8 * x + 8): assert any(h(x) != f12(x) for x in R)
a14 = [4 * (-1) ** n + 5 for n in range(1, 11)]; assert a14[:4] == [1, 9, 1, 9] and sum(a14) == 50 and 5 ** 3 == 125
assert [m for m in R if 2 * (3 * m - 4) == m + 2 * m + 1] == [3] and 6 * Fr(5, 3) - 4 == 3 * Fr(5, 3) + 1
q = Fr(1, 10) / Fr(1, 4); assert [Fr(1, 10) * q ** k for k in (1, 2, 3)] == [Fr(1, 25), Fr(2, 125), Fr(4, 625)] and Fr(1, 10) + 2 * (Fr(1, 10) - Fr(1, 4)) == Fr(-1, 5)
assert 6 ** 2 - 11 == 5 ** 2 and 5 - 3 == 2 and 1 - Fr(5, 9) == Fr(4, 9)
assert Fr('12.5') ** 2 - Fr('7.5') ** 2 == 100 and Fr('7.5') * 10 / Fr('12.5') == 6 and Fr('7.5') ** 2 - 36 == Fr('4.5') ** 2 and (Fr('12.5') + Fr('4.5')) / 2 * 6 == 51 == Fr('37.5') + Fr('13.5')
assert Fr(80, 360) * 18 == 4 and (5 + 1) ** 2 + (0 + 2) ** 2 == 40 and 4 * 3 - 2 == 10 and -4 * 3 - 2 == -14 and 4 * 3 - 5 == 7
O = [(-3, 5, 2), (2, 3, 2), (-4, 1, 3), (5, -2, 4)]; assert [r < min(abs(a), abs(b)) for a, b, r in O] == [True, False, False, False]
assert 3 * 4 == 12 and all(p * (p + 2) * (p + 4) == p ** 3 + 6 * p * p + 8 * p for p in range(1, 40, 2))
assert 12 * 6 / 3 == 24 and abs(2 * math.degrees(math.atan(2 * math.sqrt(3) / 6)) - 60) < 1e-9
L27 = [n for n in range(1000, 10000) if set(str(n)) <= set('01234')]; assert len(L27) == 500 and sum(n % 2 == 0 for n in L27) == 300 and sum(n % 10 in (2, 4) for n in L27) == 200 and 5 * 5 * 5 * 3 == 375
assert [sum(c * d % 6 == 0 for c in range(1, 6)) for d in (6, 7, 8, 9)] == [5, 0, 1, 2]
L29 = [w for w, n in zip((2, 3, 4, 5, 6), (4, 8, 8, 14, 6)) for _ in range(n)]; assert len(L29) == 40 and sum(L29) == 170 and mean(L29) == 4.25 and median(L29) == 4.5
P30 = lambda x: 2 * (2 * x * x + x * (14 - 3 * x) + 2 * x * (14 - 3 * x)); assert all(P30(x) == -14 * x * x + 84 * x for x in R) and max((x for x in R if 0 < x < Fr(14, 3)), key=P30) == 3 and P30(3) == 126

A.zapisz()
