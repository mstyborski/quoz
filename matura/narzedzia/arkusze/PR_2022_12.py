#!/usr/bin/env python3
"""Test diagnostyczny CKE PR, grudzień 2022 (formuła 2023) → matura/data/arkusze/PR-2022-12.json.
Treść i zasady oceniania: CKE. Podpowiedzi, rozwiązania skrócone i rysunki: Q Matura."""
import math
from math import comb
from fractions import Fraction as Fr
from wspolne import Arkusz
from rysunki import Svg, Graph

A = Arkusz('PR-2022-12', 'Diagnostyczna CKE PR, grudzień 2022', 'CKE, test diagnostyczny z matematyki (formuła 2023), poziom rozszerzony, grudzień 2022, zad. ', poziom='PR', kolejnosc=8.6)
t = A.task
Z = 'Zapisz obliczenia.'


def fig2():
    g = Graph(-1, 12, -1, 6, u=24); f = lambda x: abs(-x * x / 4 + 3 * x - 5)
    g.fn(f, -0.3, 11.6, n=300); g.text(g.P(7.2, 4.6), 'y = g(x)', italic=True)
    return g.svg()


def fig10():
    s = Svg(290, 270); A_, B, C, D = (30, 235), (185, 235), (255, 170), (100, 170); S = (142, 22)
    F, E = [(S[0] + .8 * (P[0] - S[0]), S[1] + .8 * (P[1] - S[1])) for P in (A_, D)]
    s.poly([B, C, E, F], fill='#e3ebf7', w=0)
    s.line(A_, B); s.line(B, C); s.line(A_, D, dash=True); s.line(D, C, dash=True)
    for P in (A_, B, C): s.line(S, P)
    s.line(S, D, dash=True); s.line(F, B, w=1.6); s.line(F, E, dash=True); s.line(E, C, dash=True)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B, 'B', 6, 16), (C, 'C', 12, 4), (D, 'D', -10, 14), (S, 'S', 0, -8), (F, 'F', -12, 0), (E, 'E', -12, 2)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


t('1', 'otwarte', 2, 'II', 'I.9 I.R', '**Oblicz** $$\\frac{\\log_35\\cdot\\log_{25}27}{\\log_7\\sqrt[6]{49}} .$$ ' + Z,
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $\\frac92$.'}, {'pkt': 1, 'kryterium': 'Zamiana podstawy logarytmu, np. $\\log_{25}27=\\frac{\\log_327}{\\log_325}$.'}],
  odpowiedz='$\\frac92$', hint=['$\\log_{25}27=\\frac{3\\log_53}{2}$, więc $\\log_35\\cdot\\log_{25}27=\\frac32$.', '$\\sqrt[6]{49}=7^{\\frac26}=7^{\\frac13}$.'],
  rozwiazanie='Licznik: $\\log_35\\cdot\\frac{3}{2\\log_35}=\\frac32$; mianownik: $\\frac13$. Wynik: $\\frac92$.')

T2 = 'Funkcja $g$ jest określona wzorem $g(x)=\\left|-\\frac14x^2+3x-5\\right|$ dla każdego $x\\in\\mathbb R$. Fragment wykresu funkcji $g$ przedstawiono na rysunku.\n\n'
t('2.1', 'otwarte', 2, 'II', 'III.R4', T2 + '**Wyznacz zbiór wszystkich wartości, jakie funkcja $g$ przyjmuje w przedziale $[9,11]$.** ' + Z, rysunek=fig2(),
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $\\left[0,\\frac94\\right]$.'}, {'pkt': 1, 'kryterium': 'Miejsce zerowe $x=10$ i jedna z wartości $g(9)=\\frac74$, $g(11)=\\frac94$.'}],
  odpowiedz='$\\left[0,\\frac94\\right]$', hint=['Miejsca zerowe trójmianu: $x^2-12x+20=0$, czyli $2$ i $10$ – a $10\\in[9,11]$.', 'Oblicz $g(9)$ i $g(11)$; na $[9,10]$ funkcja maleje, na $[10,11]$ rośnie.'],
  rozwiazanie='$g(10)=0$, $g(9)=\\frac74$, $g(11)=\\frac94$, więc zbiór wartości to $\\left[0,\\frac94\\right]$.')

t('2.2', 'otwarte', 2, 'III', 'III.R4 III.R5', T2 + '**Wyznacz zbiór wszystkich wartości parametru $m$, dla których równanie $g(x)=|m|$ ma dokładnie dwa rozwiązania dodatnie.**', rysunek=fig2(),
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $m\\in(-5,-4)\\cup\\{0\\}\\cup(4,5)$.'}, {'pkt': 1, 'kryterium': 'Warunek $|m|\\in\\{0\\}\\cup(4,5)$ albo wyznaczenie jednego z przedziałów.'}],
  odpowiedz='$m\\in(-5,-4)\\cup\\{0\\}\\cup(4,5)$', hint=['Wierzchołek „garbu”: $g(6)=4$; a $g(0)=5$ – ale $x=0$ nie jest dodatnie.', 'Policz punkty przecięcia prostej $y=c$ z wykresem dla $x\\gt0$: dwa są dla $c=0$ oraz dla $c\\in(4,5)$.'],
  rozwiazanie='Dla $x\\gt0$: $c=0$ – dwa rozwiązania ($2$ i $10$), $c\\in(0,4)$ – cztery, $c=4$ – trzy, $c\\in(4,5)$ – dwa, $c\\ge5$ – jedno. Stąd $|m|\\in\\{0\\}\\cup(4,5)$.')

t('3', 'otwarte', 3, 'V', 'II.R3', '**Wykaż, że** dla każdej liczby rzeczywistej $x$ oraz dla każdej liczby rzeczywistej $y$, spełniających warunek $x+y\\ge1$, prawdziwa jest nierówność $$x^3+2xy+y^3\\ge x^2+xy(x+y)+y^2 .$$',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie: $(x-y)^2(x+y-1)\\ge0$ z uzasadnieniem.'}, {'pkt': 2, 'kryterium': 'Postać $(x+y)(x-y)^2-(x-y)^2\\ge0$.'}, {'pkt': 1, 'kryterium': 'Zapis $x^3+y^3-xy(x+y)=(x+y)(x-y)^2$ albo $x^2-2xy+y^2=(x-y)^2$.'}],
  odpowiedz='dowód', hint=['$x^3+y^3-x^2y-xy^2=(x+y)(x^2-xy+y^2)-xy(x+y)=(x+y)(x-y)^2$.', 'Pozostałe wyrazy: $2xy-x^2-y^2=-(x-y)^2$.'],
  rozwiazanie='Różnica stron: $(x+y)(x-y)^2-(x-y)^2=(x-y)^2(x+y-1)\\ge0$, bo $(x-y)^2\\ge0$ i $x+y-1\\ge0$.')

t('4', 'otwarte', 3, 'III', 'XII.R2', 'Maszyna napełnia torebki herbatą; każda ma zawierać $200$ g. Torebkę z mniejszą masą nazywamy torebką z niedowagą. Prawdopodobieństwo, że pojedyncza torebka jest z niedowagą, jest równe $0{,}1$. Do kontroli wybrano losowo $20$ torebek.\n\n**Oblicz prawdopodobieństwo zdarzenia polegającego na tym, że wśród tych $20$ torebek znajdą się co najwyżej dwie torebki z niedowagą.** ' + Z + ' Wynik zapisz w zaokrągleniu do drugiego miejsca po przecinku.',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $\\approx0{,}68$.'}, {'pkt': 2, 'kryterium': 'Zapis $0{,}9^{20}+\\binom{20}1\\cdot0{,}1\\cdot0{,}9^{19}+\\binom{20}2\\cdot0{,}1^2\\cdot0{,}9^{18}$.'}, {'pkt': 1, 'kryterium': 'Schemat Bernoullego dla $k=0$, $1$ lub $2$ sukcesów.'}],
  odpowiedz='$\\approx0{,}68$', hint=['Schemat Bernoullego: $n=20$, $p=0{,}1$, sukcesów $k\\in\\{0,1,2\\}$.', '$P=0{,}9^{18}\\left(0{,}81+20\\cdot0{,}1\\cdot0{,}9+190\\cdot0{,}01\\right)$.'],
  rozwiazanie='$P=0{,}9^{18}(0{,}81+1{,}8+1{,}9)=4{,}51\\cdot0{,}9^{18}\\approx0{,}68$.')

t('5', 'otwarte', 4, 'III', 'VII.R6', '**Rozwiąż równanie** $$6\\sin x+2\\sqrt3\\cos x+3\\operatorname{tg}x+\\sqrt3=0 .$$ ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x=-\\frac\\pi6+k\\pi$ lub $x=\\pm\\frac{2\\pi}3+2k\\pi$, $k\\in\\mathbb Z$.'}, {'pkt': 3, 'kryterium': 'Rozwiązanie jednego z równań elementarnych $\\operatorname{tg}x=-\\frac{\\sqrt3}3$ lub $\\cos x=-\\frac12$.'},
           {'pkt': 2, 'kryterium': 'Postać iloczynowa $(2\\cos x+1)(3\\operatorname{tg}x+\\sqrt3)=0$ z dziedziną.'}, {'pkt': 1, 'kryterium': 'Dziedzina $\\cos x\\ne0$ i grupowanie wyrazów.'}],
  odpowiedz='$x=-\\frac\\pi6+k\\pi$ lub $x=\\pm\\frac{2\\pi}3+2k\\pi$', hint=['$6\\sin x=3\\operatorname{tg}x\\cdot2\\cos x$ – pogrupuj wyrazy parami.', '$(2\\cos x+1)(3\\operatorname{tg}x+\\sqrt3)=0$, $\\cos x\\ne0$.'],
  rozwiazanie='$3\\operatorname{tg}x(2\\cos x+1)+\\sqrt3(2\\cos x+1)=0$: $\\cos x=-\\frac12$ lub $\\operatorname{tg}x=-\\frac{\\sqrt3}3$.')

t('6', 'otwarte', 4, 'V', 'VIII.R1 VIII.11', 'W trójkącie $ABC$ poprowadzono dwusieczne kątów przecinające boki $BC$, $AC$ i $AB$ w punktach – odpowiednio – $K$, $L$ oraz $M$. Punkt $P$ jest punktem przecięcia tych dwusiecznych. Na czworokątach $CLPK$ oraz $BKPM$ można opisać okrąg.\n\n**Udowodnij, że** trójkąt $ABC$ jest równoboczny.',
  schemat=[{'pkt': 4, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 3, 'kryterium': 'Obliczenie $\\gamma=60^\\circ$ (albo $\\beta=60^\\circ$) z jednego czworokąta i zapis analogii dla drugiego.'},
           {'pkt': 2, 'kryterium': 'Równanie $90^\\circ+\\frac\\gamma2=180^\\circ-\\gamma$ (lub analogiczne).'}, {'pkt': 1, 'kryterium': '$|\\sphericalangle LPK|=|\\sphericalangle APB|=180^\\circ-\\frac\\alpha2-\\frac\\beta2$ albo warunek $|\\sphericalangle LPK|+\\gamma=180^\\circ$.'}],
  odpowiedz='dowód', hint=['Czworokąt jest wpisany w okrąg, gdy sumy przeciwległych kątów wynoszą $180^\\circ$.', '$|\\sphericalangle LPK|=|\\sphericalangle APB|=180^\\circ-\\frac{\\alpha+\\beta}2=90^\\circ+\\frac\\gamma2$.'],
  rozwiazanie='$90^\\circ+\\frac\\gamma2+\\gamma=180^\\circ\\Rightarrow\\gamma=60^\\circ$; analogicznie z $BKPM$: $\\beta=60^\\circ$. Zatem $\\alpha=60^\\circ$.')

t('7', 'otwarte', 4, 'III', 'XIII.R4 XIII.R5 XIII.R6', 'Olejarnia wytwarza olej ekologiczny. Aby produkcja była opłacalna, dzienna produkcja musi wynosić co najmniej $480$ litrów i nie może przekroczyć $530$ litrów. Przy produkcji $(480+x)$ litrów dziennie przeciętny koszt $K$ (w złotych) wytworzenia jednego litra jest równy $$K(x)=\\frac{22x^2-621{,}5x+23\\,430}{480+x},\\quad x\\in[0,50].$$ **Oblicz, ile litrów oleju dziennie powinna wytworzyć olejarnia, aby przeciętny koszt produkcji jednego litra był najmniejszy. Oblicz ten najmniejszy przeciętny koszt.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $495$ litrów, koszt $38{,}50$ zł.'}, {'pkt': 3, 'kryterium': 'Uzasadnienie minimum w $x=15$ (znak pochodnej).'},
           {'pkt': 2, 'kryterium': 'Miejsce zerowe pochodnej $x=15$.'}, {'pkt': 1, 'kryterium': 'Pochodna: $K\'(x)=\\frac{22x^2+21\\,120x-321\\,750}{(480+x)^2}$.'}],
  odpowiedz='$495$ litrów; $38{,}50$ zł', hint=['Pochodna ilorazu; licznik po uproszczeniu: $22(x^2+960x-14\\,625)$.', '$\\Delta=960^2+4\\cdot14\\,625=990^2$.'],
  rozwiazanie='$K\'(x)=0\\iff x=15$; $K\'\\lt0$ na $[0,15)$, $K\'\\gt0$ na $(15,50]$. $K(15)=\\frac{19\\,057{,}5}{495}=38{,}5$.')

t('8', 'otwarte', 5, 'II', 'III.R6', '**Rozwiąż nierówność** $$\\frac{x-1}{x^2-4}-\\frac1{2-x}\\ge\\frac3{2+x}+2 .$$ ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $x\\in[-3,-2)\\cup\\left(2,\\frac52\\right]$.'}, {'pkt': 4, 'kryterium': 'Rozwiązanie nierówności wielomianowej $-2\\left(x-\\frac52\\right)(x+3)(x-2)(x+2)\\ge0$ z jednym błędem.'},
           {'pkt': 3, 'kryterium': 'Postać $\\frac{-2x^2-x+15}{x^2-4}\\ge0$ (lub równoważna iloczynowa).'}, {'pkt': 2, 'kryterium': 'Sprowadzenie do wspólnego mianownika.'}, {'pkt': 1, 'kryterium': 'Dziedzina: $x\\ne\\pm2$.'}],
  odpowiedz='$x\\in[-3,-2)\\cup\\left(2,\\frac52\\right]$', hint=['$-\\frac1{2-x}=\\frac1{x-2}$; wspólny mianownik to $x^2-4$.', 'Licznik: $-2x^2-x+15=-(2x-5)(x+3)$.'],
  rozwiazanie='$\\frac{2x+1}{x^2-4}-\\frac{3(x-2)+2(x^2-4)}{x^2-4}\\ge0\\iff\\frac{(2x-5)(x+3)}{(x-2)(x+2)}\\le0$.')

t('9', 'otwarte', 5, 'III', 'III.R3 III.R5', '**Wyznacz wszystkie wartości parametru $m$, dla których równanie** $$x^2-(m-4)x+m^2-7m+12=0$$ **ma dwa różne rozwiązania rzeczywiste $x_1$, $x_2$ spełniające warunek** $$x_1^3+x_2^3\\lt5x_1^2x_2+5x_1x_2^2 .$$ ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in\\left(\\frac{20}7,4\\right)$.'}, {'pkt': 4, 'kryterium': '$\\Delta\\gt0$: $m\\in\\left(\\frac83,4\\right)$ i rozwiązanie nierówności z warunku.'},
           {'pkt': 3, 'kryterium': '$\\Delta\\gt0$ i nierówność $(m-4)^3-8(m-4)^2(m-3)\\lt0$.'}, {'pkt': 2, 'kryterium': '$\\Delta\\gt0$ i zapis warunku przez $x_1+x_2$ oraz $x_1x_2$.'}, {'pkt': 1, 'kryterium': '$\\Delta\\gt0$: $m\\in\\left(\\frac83,4\\right)$.'}],
  odpowiedz='$m\\in\\left(\\frac{20}7,4\\right)$', hint=['$\\Delta=(m-4)(8-3m)$; wyraz wolny to $(m-3)(m-4)$.', '$x_1^3+x_2^3=s^3-3ps$, a prawa strona to $5ps$: warunek $s(s^2-8p)\\lt0$.'],
  rozwiazanie='$s=m-4\\lt0$, więc $s^2-8p=(m-4)(20-7m)\\gt0\\iff m\\gt\\frac{20}7$. Część wspólna z $\\left(\\frac83,4\\right)$: $\\left(\\frac{20}7,4\\right)$.')

t('10', 'otwarte', 5, 'IV', 'X.R5', 'Dany jest ostrosłup prawidłowy czworokątny $ABCDS$ o podstawie $ABCD$. Krawędź podstawy ma długość $a$. Ściana boczna jest nachylona do płaszczyzny podstawy pod kątem $\\alpha$ takim, że $\\cos\\alpha=\\frac{\\sqrt{10}}{10}$. Przez krawędź $BC$ poprowadzono płaszczyznę $\\pi$ prostopadłą do ściany bocznej $SAD$.\n\n**Sporządź rysunek, zaznacz przekrój wyznaczony przez płaszczyznę $\\pi$ i nazwij figurę, która jest tym przekrojem. Oblicz pole przekroju.** ' + Z, rysunek=fig10(),
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: trapez równoramienny o polu $\\frac{27\\sqrt{10}}{100}a^2$.'}, {'pkt': 4, 'kryterium': 'Obliczenie podstawy $|EF|=\\frac45a$ i wysokości $\\frac{3\\sqrt{10}}{10}a$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie wysokości trapezu albo długości $|EF|$.'}, {'pkt': 2, 'kryterium': 'Poprawny rysunek przekroju (trapez $BCEF$) i kąt $\\alpha$ w trójkącie przekroju osiowego.'}, {'pkt': 1, 'kryterium': 'Rysunek ostrosłupa z zaznaczonym kątem $\\alpha$.'}],
  uwagi=['Bez nazwania figury – co najwyżej 4 pkt.'],
  odpowiedz='trapez równoramienny, $P=\\frac{27\\sqrt{10}}{100}a^2$', hint=['Przekrój przez środki $G$ krawędzi $AD$ i $H$ krawędzi $BC$: trójkąt $SGH$ z kątami $\\alpha$ przy podstawie; wysokość trapezu to odcinek z $H$ prostopadły do $SG$.', 'Ta wysokość: $a\\sin\\alpha=\\frac{3a}{\\sqrt{10}}$; spodek dzieli $SG$ w stosunku $4:1$, więc $|EF|=\\frac45a$.'],
  rozwiazanie='$|SG|=\\frac{a}{2\\cos\\alpha}=\\frac{\\sqrt{10}}2a$, $|GQ|=a\\cos\\alpha$, $\\frac{|SQ|}{|SG|}=\\frac45$. $P=\\frac{a+\\frac45a}2\\cdot\\frac{3a}{\\sqrt{10}}=\\frac{27\\sqrt{10}}{100}a^2$.')

t('11', 'otwarte', 5, 'III', 'VII.R7 VII.R5', 'Dany jest trapez $ABCD$ o podstawach $AB$ i $CD$, w którym $|AB|\\gt|CD|$ oraz ramię $BC$ ma długość $6$. Na tym trapezie opisano okrąg o promieniu $R=5$. Miary kątów $BAC$ i $ABC$ spełniają warunek $$\\frac{\\sin|\\sphericalangle BAC|}{\\sin|\\sphericalangle ABC|}=\\frac58 .$$ **Oblicz pole i obwód trapezu $ABCD$.** ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $P=\\frac{27\\,648}{625}=44{,}2368$, $L=\\frac{684}{25}=27{,}36$.'}, {'pkt': 4, 'kryterium': 'Obliczenie $|AB|=\\frac{234}{25}$ i $|CD|=6$ (lub wysokości).'},
           {'pkt': 3, 'kryterium': 'Obliczenie $\\sin|\\sphericalangle ACB|=\\frac{117}{125}$ albo $|AB|$.'}, {'pkt': 2, 'kryterium': '$\\sin|\\sphericalangle ABC|=\\frac{24}{25}$ i $\\cos$ obu kątów.'}, {'pkt': 1, 'kryterium': 'Twierdzenie sinusów: $\\sin|\\sphericalangle BAC|=\\frac35$.'}],
  odpowiedz='$P=\\frac{27\\,648}{625}$, $L=\\frac{684}{25}$', hint=['W trójkącie $ABC$: $\\frac{|BC|}{\\sin|\\sphericalangle BAC|}=2R$, więc $\\sin|\\sphericalangle BAC|=\\frac35$, a $\\sin|\\sphericalangle ABC|=\\frac{24}{25}$.', 'Kąt $ABC$ jest ostry (dłuższa podstawa), $\\cos=\\frac7{25}$; $|AB|=2R\\sin(\\alpha+\\beta)$.'],
  rozwiazanie='$|AB|=10\\left(\\frac35\\cdot\\frac7{25}+\\frac45\\cdot\\frac{24}{25}\\right)=\\frac{234}{25}$, $h=6\\cdot\\frac{24}{25}=\\frac{144}{25}$, $|CD|=\\frac{234}{25}-2\\cdot\\frac{42}{25}=6$.')

t('12', 'otwarte', 6, 'III', 'IX.R1 IX.R4', 'Prosta $k$ o równaniu $x+y-9=0$ przecina parabolę o równaniu $y=\\frac14x^2-\\frac32x+\\frac14$ w punktach $A$ oraz $B$. Pierwsza współrzędna punktu $A$ jest dodatnia, punktu $B$ – ujemna. Prosta $l$ jest równoległa do prostej $k$ i styczna do paraboli w punkcie $C$.\n\n**Oblicz odległość punktu $C$ od prostej $k$ oraz pole trójkąta $ABC$.** ' + Z,
  schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik: $\\frac{9\\sqrt2}2$ i $P=54$.'}, {'pkt': 5, 'kryterium': 'Odległość $\\frac{9\\sqrt2}{2}$ i $|AB|=12\\sqrt2$.'},
           {'pkt': 4, 'kryterium': 'Punkt $C=(1,-1)$ i jeden z wyników.'}, {'pkt': 3, 'kryterium': 'Punkt $C=(1,-1)$.'}, {'pkt': 2, 'kryterium': 'Punkty $A=(7,2)$, $B=(-5,14)$.'}, {'pkt': 1, 'kryterium': 'Równanie $x^2-2x-35=0$.'}],
  odpowiedz='$d=\\frac{9\\sqrt2}2$, $P=54$', hint=['Punkty wspólne: $\\frac14x^2-\\frac32x+\\frac14=9-x$, czyli $x^2-2x-35=0$.', 'Styczna równoległa do $k$ ma współczynnik $-1$: $\\frac12x-\\frac32=-1$.'],
  rozwiazanie='$A=(7,2)$, $B=(-5,14)$, $C=(1,-1)$; $d=\\frac{|1-1-9|}{\\sqrt2}=\\frac{9\\sqrt2}2$, $P=\\frac12\\cdot12\\sqrt2\\cdot\\frac{9\\sqrt2}2=54$.')

# ---------- kontrola ----------
assert math.isclose(math.log(5, 3) * math.log(27, 25) / math.log(49 ** (1 / 6), 7), 4.5)
g = lambda x: abs(-x * x / 4 + 3 * x - 5)
assert math.isclose(g(9), 7 / 4) and math.isclose(g(11), 9 / 4) and g(10) == 0 and max(g(9 + i / 100) for i in range(201)) == g(11)
def npos(c):
    xs = [i / 1000 for i in range(1, 20000)]; return sum(1 for a, b in zip(xs, xs[1:]) if (g(a) - c) * (g(b) - c) <= 0 and g(a) != c or g(b) == c)
assert npos(4.5) == 2 and npos(2) == 4 and npos(5.5) == 1
f3 = lambda x, y: x ** 3 + 2 * x * y + y ** 3 - x * x - x * y * (x + y) - y * y
assert all(abs(f3(x, y) - (x - y) ** 2 * (x + y - 1)) < 1e-9 for x in (-2, .3, 4) for y in (1, -3, 2.5))
P4 = sum(comb(20, k) * .1 ** k * .9 ** (20 - k) for k in range(3)); assert round(P4, 2) == .68
f5 = lambda x: 6 * math.sin(x) + 2 * 3 ** .5 * math.cos(x) + 3 * math.tan(x) + 3 ** .5
assert all(abs(f5(x)) < 1e-9 for x in (-math.pi / 6, 5 * math.pi / 6, 2 * math.pi / 3, -2 * math.pi / 3))
K = lambda x: (22 * x * x - 621.5 * x + 23430) / (480 + x); assert math.isclose(K(15), 38.5) and min(K(i / 100) for i in range(5001)) >= 38.5 - 1e-9
n8 = lambda x: (x - 1) / (x * x - 4) - 1 / (2 - x) >= 3 / (2 + x) + 2
assert all(n8(x) == (-3 <= x < -2 or 2 < x <= 2.5) for x in [i / 17 + .003 for i in range(-120, 120)])
def ok9(m):
    D = (m - 4) ** 2 - 4 * (m * m - 7 * m + 12)
    if D <= 0: return False
    r = D ** .5; x1, x2 = ((m - 4) - r) / 2, ((m - 4) + r) / 2; return x1 ** 3 + x2 ** 3 < 5 * x1 * x1 * x2 + 5 * x1 * x2 * x2
assert all(ok9(m) == (20 / 7 < m < 4) for m in [i / 97 + .001 for i in range(0, 600)])
a = 1.0; ca = 10 ** .5 / 10; sa = (1 - ca * ca) ** .5; SG = a / 2 / ca; GQ = a * ca; EF = a * (SG - GQ) / SG
assert math.isclose(EF, .8) and math.isclose((a + EF) / 2 * a * sa, 27 * 10 ** .5 / 100)
sA, sB, cA, cB = 3 / 5, 24 / 25, 4 / 5, 7 / 25; AB = 10 * (sA * cB + cA * sB); h = 6 * sB; CD = AB - 2 * 6 * cB
assert math.isclose(AB, 234 / 25) and math.isclose(CD, 6) and math.isclose((AB + CD) / 2 * h, 27648 / 625) and math.isclose(AB + CD + 12, 27.36)
assert math.isclose(10 * sA, 6) and math.isclose(sA / sB, 5 / 8) and math.isclose(2 * 5 * sB, 48 / 5)
par = lambda x: x * x / 4 - 1.5 * x + .25; assert par(7) == 2 and par(-5) == 14 and par(1) == -1 and math.isclose(.5 * 12 * 2 ** .5 * 9 / 2 ** .5, 54)

A.zapisz()
