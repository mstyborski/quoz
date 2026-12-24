#!/usr/bin/env python3
"""Arkusz CKE PR czerwiec 2024 (termin dodatkowy, formuła 2023) → matura/data/arkusze/PR-2024-06.json.
Treść i klucz: CKE (MMAP-R0-100-2406, 11 czerwca 2024). Podpowiedzi i rozwiązania: Q Matura."""
import math
from fractions import Fraction as Fr
from itertools import product
from wspolne import Arkusz
from rysunki import Svg, INK, arrow_defs

A = Arkusz('PR-2024-06', 'Matura PR, czerwiec 2024', 'CKE, egzamin maturalny z matematyki, poziom rozszerzony, czerwiec 2024 (termin dodatkowy), zad. ', poziom='PR', kolejnosc=7.8)
t = A.task
Z = '**Zapisz obliczenia.**'


def fig1():
    s = Svg(270, 185); X, Y = (lambda v: 44 + v), (lambda m: 156 - 118 * m); s.add(arrow_defs())
    s.add(f'<line x1="30" y1="156" x2="262" y2="156" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/><line x1="44" y1="168" x2="44" y2="10" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/>')
    s.line((44, Y(1 / 9)), (250, Y(1 / 9)), dash=True, w=1)
    s.poly([(X(v), Y(8 / 9 * 2 ** (-v / 30) + 1 / 9)) for v in range(0, 205, 4)], close=False, w=2)
    s.dot((44, Y(1)), r=2.6); s.text((27, Y(1) + 5), 'm₀'); s.text((22, Y(1 / 9) + 5), 'm₀/9'); s.text((36, 171), '0', italic=False); s.text((256, 173), 't'); s.text((57, 18), 'm')
    return s.svg()


t('1', 'otwarte', 2, 'II', 'V.14',
  'W chwili początkowej ($t=0$) zainicjowano pewną reakcję chemiczną, w której brał udział związek $A$. W wyniku tej reakcji masa $m$ związku $A$ zmieniała się w czasie zgodnie z zależnością\n$$m(t)=a\\cdot2^{-0{,}05\\cdot t}+b\\quad\\text{dla }t\\ge0,$$\ngdzie:\n\n$m$ – masa związku $A$ wyrażona w gramach,\n\n$t$ – czas wyrażony w sekundach (liczony od chwili $t=0$),\n\n$a$, $b$ – współczynniki liczbowe.\n\nMasa początkowa związku $A$ (tj. masa w chwili $t=0$) była równa $m_0$ gramów. Po osiągnięciu stanu równowagi (tj. gdy $t\\to\\infty$) masa tego związku była równa $\\frac19$ jego masy początkowej (zobacz rysunek).\n\n**Oblicz, po ilu sekundach (licząc od chwili zainicjowania tej reakcji) przereagowało $87{,}5\\%$ masy początkowej tego związku.** ' + Z, rysunek=fig1(),
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $120$ sekund.'},
           {'pkt': 1, 'kryterium': 'Wyznaczenie współczynnika $b=\\frac19m_0$ albo zapisanie związku $a+b=m_0$.'}],
  odpowiedz='$120$ sekund',
  hint=['Gdy $t\\to\\infty$, składnik $a\\cdot2^{-0{,}05t}$ dąży do zera. Co mówi to o liczbie $b$?', 'Skoro przereagowało $87{,}5\\%$ masy, zostało $12{,}5\\%$, czyli $\\frac18m_0$.'],
  rozwiazanie='$b=\\frac19m_0$, $m(0)=a+b=m_0$, więc $a=\\frac89m_0$. $\\frac18m_0=\\frac89m_0\\cdot2^{-0{,}05t}+\\frac19m_0$, stąd $\\frac1{72}=\\frac89\\cdot2^{-0{,}05t}$, $2^{-0{,}05t}=\\frac1{64}=2^{-6}$, $t=120$.')

t('2', 'otwarte', 2, 'III', 'XIII.R1', '**Oblicz granicę**\n$$\\lim_{x\\to3^-}\\frac{|x-3|}{x^2-9}.$$\n' + Z,
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $-\\frac16$.'}, {'pkt': 1, 'kryterium': 'Zapisanie wyrażenia w postaci $\\frac{-1}{x+3}$ dla $x\\in(-3,3)$.'}],
  odpowiedz='$-\\frac16$',
  hint=['Dla $x$ mniejszych od $3$ liczba $x-3$ jest ujemna. Zapisz $|x-3|$ bez wartości bezwzględnej.', 'Rozłóż mianownik: $x^2-9=(x-3)(x+3)$, i skróć.'],
  rozwiazanie='Dla $x\\lt3$ mamy $|x-3|=-(x-3)$, więc $\\frac{|x-3|}{x^2-9}=\\frac{-(x-3)}{(x-3)(x+3)}=\\frac{-1}{x+3}$. Granica lewostronna w punkcie $3$ jest równa $-\\frac16$.')

t('3', 'otwarte', 3, 'III', 'XIII.R3 XIII.R4', 'Funkcja $f$ jest określona wzorem $f(x)=\\dfrac{2x+1}{x-4}$ dla każdej liczby rzeczywistej $x\\ne4$. W kartezjańskim układzie współrzędnych $(x,y)$ punkt $P=(x_0,5)$ należy do wykresu funkcji $f$.\n\n**Oblicz $x_0$ oraz wyznacz równanie stycznej do wykresu funkcji $f$ w punkcie $P$.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wyniki: $x_0=7$ oraz $y=-x+12$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie $x_0=7$ i wyznaczenie pochodnej $f\'(x)=\\frac{2(x-4)-(2x+1)\\cdot1}{(x-4)^2}$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $x_0=7$ albo wyznaczenie pochodnej funkcji $f$.'}],
  uwagi=['Błędne zastosowanie wzoru na pochodną ilorazu: co najwyżej $1$ pkt.'],
  odpowiedz='$x_0=7$, $y=-x+12$',
  hint=['Rozwiąż równanie $f(x_0)=5$.', 'Współczynnik kierunkowy stycznej to $f\'(x_0)$. Skorzystaj ze wzoru na pochodną ilorazu.'],
  rozwiazanie='$\\frac{2x_0+1}{x_0-4}=5$, więc $2x_0+1=5x_0-20$ i $x_0=7$. $f\'(x)=\\frac{2(x-4)-(2x+1)}{(x-4)^2}=\\frac{-9}{(x-4)^2}$, $f\'(7)=-1$. Styczna: $y=-(x-7)+5=-x+12$.')

t('4', 'otwarte', 3, 'III', 'XII.R1 XI.R2', 'Doświadczenie losowe polega na dziesięciokrotnym rzucie symetryczną monetą.\n\n**Oblicz prawdopodobieństwo zdarzenia polegającego na tym, że w tym doświadczeniu losowym orzeł wypadł dokładnie trzy razy z rzędu, jeśli wiadomo, że wypadł dokładnie trzy razy.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $\\frac1{15}$.'},
           {'pkt': 2, 'kryterium': 'Zapisanie $|A\\cap B|=8$ i $|B|=\\binom{10}3$ albo prawdopodobieństw $P(A\\cap B)=\\frac8{2^{10}}$ i $P(B)=\\binom{10}3:2^{10}$.'},
           {'pkt': 1, 'kryterium': 'Zapisanie $|A\\cap B|=8$ albo $|B|=\\binom{10}3$, albo jednego z prawdopodobieństw $P(B)$, $P(A\\cap B)$.'}],
  uwagi=['Prawdopodobieństwo zdarzenia $B$ można obliczyć także ze schematu Bernoullego.'],
  odpowiedz='$\\frac1{15}$',
  hint=['To prawdopodobieństwo warunkowe. Warunek „orzeł wypadł dokładnie trzy razy” ogranicza zbiór rozważanych wyników.', 'Ile jest ciągów dziesięciu rzutów z trzema orłami? W ilu z nich orły stoją obok siebie?'],
  rozwiazanie='$B$ – wypadły dokładnie trzy orły, $A$ – trzy orły wypadły z rzędu. $|B|=\\binom{10}3=120$. Blok trzech orłów może zacząć się w rzucie od $1.$ do $8.$, więc $|A\\cap B|=8$. $P(A|B)=\\frac{8}{120}=\\frac1{15}$.')

t('5', 'otwarte', 3, 'IV', 'III.R6 II.4', '**Wykaż, że dla każdej liczby dodatniej $a$ i każdej liczby dodatniej $b$ takich, że $a+b=1$, prawdziwa jest nierówność**\n$$\\frac1{2a+b}+\\frac1{a+2b}\\ge\\frac43.$$',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 2, 'kryterium': 'Wykorzystanie założenia i przekształcenie nierówności do postaci $4a^2-4a+1\\ge0$ albo $4b^2-4b+1\\ge0$, albo $a^2-2ab+b^2\\ge0$, albo nierówność między średnimi przekształcona do postaci, z której bezpośrednio wynika teza.'},
           {'pkt': 1, 'kryterium': 'Równoważna nierówność wymierna postaci $\\frac{P(a,b)}{Q(a,b)}\\ge0$ albo wielomianowa, np. $3(1+b)+3(a+1)\\ge4(a+1)(1+b)$, albo nierówność z jedną niewiadomą, albo nierówność między średnią harmoniczną i arytmetyczną odpowiednich liczb.'}],
  odpowiedz='dowód',
  hint=['Skoro $a+b=1$, to $2a+b=a+1$ oraz $a+2b=b+1$.', 'Podstaw $b=1-a$, pomnóż przez dodatnie mianowniki i doprowadź nierówność do postaci z kwadratem.'],
  rozwiazanie='$2a+b=1+a$, $a+2b=1+b=2-a$. Nierówność $\\frac1{1+a}+\\frac1{2-a}\\ge\\frac43$ po pomnożeniu przez $3(1+a)(2-a)\\gt0$ jest równoważna $9\\ge4(2+a-a^2)$, czyli $4a^2-4a+1\\ge0$, tj. $(2a-1)^2\\ge0$. Ostatnia nierówność jest prawdziwa, więc prawdziwa jest też teza.')

t('6', 'otwarte', 3, 'IV', 'VIII.R1 VIII.11', 'Długości podstaw trapezu równoramiennego są równe $a$ oraz $b$, przy czym $a>b$. W ten trapez można wpisać okrąg.\n\n**Wykaż, że pole tego trapezu jest większe od $a\\cdot b$.**',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 2, 'kryterium': 'Wyznaczenie pola trapezu w zależności od długości podstaw: $P=\\frac{a+b}2\\cdot\\sqrt{ab}$.'},
           {'pkt': 1, 'kryterium': 'Równanie, z którego można wyznaczyć wysokość, np. $\\left(\\frac{a-b}2\\right)^2+h^2=\\left(\\frac{a+b}2\\right)^2$, albo promień okręgu $r=\\sqrt{\\frac a2\\cdot\\frac b2}$, albo zapisanie, że wysokość jest średnią geometryczną podstaw.'}],
  uwagi=['Powołanie się na nierówność między średnią arytmetyczną i geometryczną różnych liczb dodatnich $a$ i $b$ kończy dowód.'], odpowiedz='dowód',
  hint=['W czworokącie opisanym na okręgu sumy długości przeciwległych boków są równe. Ile wynosi ramię?', 'Oblicz wysokość z twierdzenia Pitagorasa. Różnica kwadratów uprości się do $ab$.'],
  rozwiazanie='Ramię: $2c=a+b$, $c=\\frac{a+b}2$. $h^2=\\left(\\frac{a+b}2\\right)^2-\\left(\\frac{a-b}2\\right)^2=ab$, więc $P=\\frac{a+b}2\\sqrt{ab}$. Skoro $a\\ne b$, to $(\\sqrt a-\\sqrt b)^2\\gt0$, czyli $\\frac{a+b}2\\gt\\sqrt{ab}$. Zatem $P\\gt\\sqrt{ab}\\cdot\\sqrt{ab}=ab$.')

t('7', 'otwarte', 4, 'III', 'VI.R2 VI.6', 'Nieskończony ciąg geometryczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Suma wszystkich wyrazów ciągu $(a_n)$ o numerach nieparzystych jest równa $16$, tj. $a_1+a_3+a_5+\\ldots=16$. Ponadto $a_1+a_3=\\frac52\\cdot a_2$.\n\n**Wyznacz wzór ogólny na $n$-ty wyraz ciągu $(a_n)$.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $a_n=12\\cdot\\left(\\frac12\\right)^{n-1}$ albo $a_n=24\\cdot\\left(\\frac12\\right)^n$.'},
           {'pkt': 3, 'kryterium': 'Odrzucenie $q=2$ i równanie z jedną niewiadomą $a_1$: $\\frac{a_1}{1-\\left(\\frac12\\right)^2}=16$.'},
           {'pkt': 2, 'kryterium': 'Równanie z niewiadomą $q$ i jego rozwiązania, np. $2q^2-5q+2=0$, $q=\\frac12$ oraz $q=2$, albo oba równania: $a_1+a_1q^2=\\frac52a_1q$ i $\\frac{a_1}{1-q^2}=16$.'},
           {'pkt': 1, 'kryterium': 'Jedno z równań: $a_1+a_1q^2=\\frac52a_1q$ albo $\\frac{a_1}{1-q^2}=16$.'}],
  uwagi=['Zapisanie sumy jako $\\frac{a_1}{1-q}$ i konsekwentne rozwiązanie do końca: $3$ pkt.', 'Pomylenie ciągu geometrycznego z arytmetycznym: $0$ pkt.'],
  odpowiedz='$a_n=12\\cdot\\left(\\frac12\\right)^{n-1}$',
  hint=['Z warunku $a_1+a_3=\\frac52a_2$ otrzymasz równanie z samym ilorazem.', 'Wyrazy o numerach nieparzystych też tworzą ciąg geometryczny. Jego iloraz to $q^2$, a szereg ma sumę tylko dla $|q|\\lt1$.'],
  rozwiazanie='$a_1\\ne0$ (suma jest równa $16$), więc $1+q^2=\\frac52q$, $2q^2-5q+2=0$, $q=\\frac12$ lub $q=2$. Szereg $a_1+a_1q^2+a_1q^4+\\ldots$ jest zbieżny tylko dla $|q|\\lt1$, zatem $q=\\frac12$. $\\frac{a_1}{1-\\frac14}=16$, $a_1=12$. $a_n=12\\cdot\\left(\\frac12\\right)^{n-1}$.')

t('8', 'otwarte', 4, 'IV', 'VII.R7 VII.R8 VII.3', 'W okrąg o promieniu $4$ wpisano trójkąt $ABC$. Długość boku $AB$ jest równa $6$. Bok $BC$ ma długość $4\\sqrt3$ i jest najdłuższym bokiem tego trójkąta.\n\n**Oblicz długość boku $AC$ trójkąta $ABC$.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $|AC|=\\sqrt{21}-3$.'},
           {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą $|AC|$, np. $(4\\sqrt3)^2=|AC|^2+6^2-2\\cdot6\\cdot|AC|\\cdot\\left(-\\frac12\\right)$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie miary kąta $BAC$: $120^\\circ$, albo cosinusa kąta $ACB$: $\\frac{\\sqrt7}4$.'},
           {'pkt': 1, 'kryterium': 'Równanie, w którym jedyną niewiadomą jest miara kąta $BAC$ albo $ACB$, np. $\\frac{4\\sqrt3}{\\sin|\\sphericalangle BAC|}=8$.'}],
  uwagi=['Rozważenie kątów $60^\\circ$ i $120^\\circ$ bez odrzucenia wyniku $3+\\sqrt{21}$: co najwyżej $3$ pkt.'],
  odpowiedz='$|AC|=\\sqrt{21}-3$',
  hint=['Z twierdzenia sinusów obliczysz sinus kąta $BAC$. Odpowiadają mu dwa kąty: ostry i rozwarty.', 'Sprawdź oba przypadki twierdzeniem cosinusów i wykorzystaj informację, że $BC$ jest najdłuższym bokiem.'],
  rozwiazanie='$\\frac{4\\sqrt3}{\\sin\\alpha}=8$, więc $\\sin\\alpha=\\frac{\\sqrt3}2$ i $\\alpha=60^\\circ$ lub $\\alpha=120^\\circ$, gdzie $\\alpha=|\\sphericalangle BAC|$. Niech $x=|AC|$. Dla $60^\\circ$: $48=x^2+36-6x$, $x=3+\\sqrt{21}\\gt4\\sqrt3$, sprzeczność z tym, że $BC$ jest najdłuższy. Dla $120^\\circ$: $48=x^2+36+6x$, $x^2+6x-12=0$, $x=-3+\\sqrt{21}$.')

t('9', 'otwarte', 4, 'IV', 'VII.R6 VII.R5', '**Rozwiąż równanie**\n$$\\sin(6x)+\\sqrt3\\cdot\\sin(5x)+\\sin(4x)=0.$$\n' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $x=\\frac{k\\pi}5$ oraz $x=-\\frac56\\pi+2k\\pi$, oraz $x=\\frac56\\pi+2k\\pi$, gdzie $k\\in\\mathbb{Z}$.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie w zbiorze liczb rzeczywistych jednego z równań: $\\sin(5x)=0$ albo $\\cos x=-\\frac{\\sqrt3}2$.'},
           {'pkt': 2, 'kryterium': 'Alternatywa równań: $\\sin(5x)=0$ lub $\\cos x=-\\frac{\\sqrt3}2$.'},
           {'pkt': 1, 'kryterium': 'Zastosowanie wzoru na sumę sinusów: $2\\sin(5x)\\cos x+\\sqrt3\\sin(5x)=0$, albo wzorów na sinus sumy i różnicy kątów.'}],
  odpowiedz='$x=\\frac{k\\pi}5$ lub $x=-\\frac56\\pi+2k\\pi$, lub $x=\\frac56\\pi+2k\\pi$, gdzie $k\\in\\mathbb{Z}$',
  hint=['Zastosuj wzór na sumę sinusów do $\\sin(6x)+\\sin(4x)$.', 'Wyłącz $\\sin(5x)$ przed nawias. Nie dziel przez to wyrażenie, bo może być równe zeru.'],
  rozwiazanie='$\\sin6x+\\sin4x=2\\sin5x\\cos x$, więc $\\sin5x\\,(2\\cos x+\\sqrt3)=0$. $\\sin5x=0$ daje $x=\\frac{k\\pi}5$, a $\\cos x=-\\frac{\\sqrt3}2$ daje $x=\\pm\\frac56\\pi+2k\\pi$, gdzie $k\\in\\mathbb{Z}$.')

t('10', 'otwarte', 4, 'III', 'X.3 X.5 VII.3', 'Długość krawędzi podstawy graniastosłupa prawidłowego trójkątnego jest równa $a$. Sinus kąta między przekątnymi ścian bocznych wychodzącymi z jednego wierzchołka graniastosłupa jest równy $\\dfrac{\\sqrt{11}}6$.\n\n**Wyznacz pole powierzchni całkowitej tego graniastosłupa.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $\\frac{\\sqrt3a^2}2+3\\sqrt2a^2$.'},
           {'pkt': 3, 'kryterium': 'Wyznaczenie wysokości graniastosłupa: $a\\sqrt2$.'},
           {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą (wysokością $H$), np. $(H^2+a^2)+(H^2+a^2)-2(H^2+a^2)\\cdot\\frac56=a^2$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie cosinusa kąta między przekątnymi: $\\frac56$, albo zastosowanie twierdzenia cosinusów do trójkąta wyznaczonego przez te przekątne i krawędź podstawy.'}],
  odpowiedz='$P=\\frac{\\sqrt3a^2}2+3\\sqrt2a^2$',
  hint=['Obie przekątne i krawędź podstawy tworzą trójkąt równoramienny o podstawie $a$. Oblicz cosinus jego kąta między ramionami.', 'Kwadrat ramienia to $H^2+a^2$. Zastosuj twierdzenie cosinusów.'],
  rozwiazanie='Kąt $\\alpha$ między przekątnymi jest ostry (podstawa $a$ jest krótsza od ramienia), więc $\\cos\\alpha=\\sqrt{1-\\frac{11}{36}}=\\frac56$. Dla $d^2=H^2+a^2$: $a^2=2d^2-2d^2\\cdot\\frac56=\\frac13d^2$, więc $d^2=3a^2$ i $H=a\\sqrt2$. $P=2\\cdot\\frac{a^2\\sqrt3}4+3a\\cdot a\\sqrt2=\\frac{\\sqrt3a^2}2+3\\sqrt2a^2$.')

t('11', 'otwarte', 6, 'IV', 'IX.3 IX.2', 'W kartezjańskim układzie współrzędnych $(x,y)$ prosta o równaniu $3x+y+2=0$ przecina parabolę o równaniu $y=x^2-2x-8$ w punktach $A$ oraz $B$, które są kolejnymi wierzchołkami równoległoboku $ABCD$. Wierzchołek $A$ ma pierwszą współrzędną ujemną. Wierzchołek $C$ leży na prostej o równaniu $y=-\\frac12x+1$ i ma pierwszą współrzędną dodatnią. Odległość punktu $C$ od prostej zawierającej bok $AB$ równoległoboku jest równa $\\dfrac{9\\sqrt{10}}5$.\n\n**Oblicz długość boku $BC$ tego równoległoboku.** ' + Z,
  schemat=[{'pkt': 6, 'kryterium': 'Pełne rozwiązanie: $A=(-3,7)$, $B=(2,-8)$, $C=(6,-2)$ i $|BC|=2\\sqrt{13}$. Punkty są sumą trzech etapów: współrzędne $A$ i $B$ (0–2), współrzędne $C$ (0–3), długość $BC$ (0–1).'},
           {'pkt': 5, 'kryterium': 'Pełne wykonanie dwóch pierwszych etapów.'},
           {'pkt': 4, 'kryterium': 'Współrzędne $A$ i $B$ oraz równanie z jedną niewiadomą, z którego można obliczyć współrzędną punktu $C$.'},
           {'pkt': 3, 'kryterium': 'Współrzędne $A$ i $B$ oraz zapis $C=\\left(c,-\\frac12c+1\\right)$, albo same współrzędne punktu $C$.'},
           {'pkt': 2, 'kryterium': 'Współrzędne $A=(-3,7)$ i $B=(2,-8)$, albo równanie $\\frac{\\left|3c-\\frac12c+1+2\\right|}{\\sqrt{10}}=\\frac{9\\sqrt{10}}5$.'},
           {'pkt': 1, 'kryterium': 'Równanie z jedną niewiadomą prowadzące do współrzędnych $A$ i $B$, np. $x^2+x-6=0$, albo zapis $C=\\left(c,-\\frac12c+1\\right)$.'}],
  odpowiedz='$|BC|=2\\sqrt{13}$',
  hint=['Punkty $A$ i $B$ znajdziesz z układu równań prostej i paraboli.', 'Zapisz $C=\\left(c,-\\frac12c+1\\right)$ i użyj wzoru na odległość punktu od prostej $3x+y+2=0$.'],
  rozwiazanie='$x^2-2x-8=-3x-2$, $x^2+x-6=0$, $x=-3$ lub $x=2$: $A=(-3,7)$, $B=(2,-8)$. $C=\\left(c,-\\frac12c+1\\right)$, $\\frac{|2{,}5c+3|}{\\sqrt{10}}=\\frac{9\\sqrt{10}}5$, $|2{,}5c+3|=18$, $c\\gt0$, więc $c=6$ i $C=(6,-2)$. $|BC|=\\sqrt{4^2+6^2}=\\sqrt{52}=2\\sqrt{13}$.')

t('12', 'otwarte', 6, 'III', 'III.R5 III.R3 III.R2', '**Wyznacz wszystkie wartości parametru $m$, dla których równanie**\n$$(3-m)x^2+(m+1)x-(m+1)^2=0$$\n**ma dwa różne rozwiązania rzeczywiste $x_1$, $x_2$ spełniające warunek**\n$$x_1^2+x_2^2=x_1\\cdot x_2+7.$$\n' + Z,
  schemat=[{'pkt': 6, 'kryterium': 'Pełne rozwiązanie: $m=1$ oraz $m=\\frac{-3-2\\sqrt{42}}3$. Punkty są sumą trzech etapów: warunek $\\Delta\\gt0$ (0–1), warunek na rozwiązania (0–4), część wspólna (0–1).'},
           {'pkt': 5, 'kryterium': 'Poprawne wykonanie dwóch etapów wartych razem $5$ pkt.'},
           {'pkt': 4, 'kryterium': 'Etap drugi w całości: $m=1$, $m=\\frac{-3-2\\sqrt{42}}3$, $m=\\frac{-3+2\\sqrt{42}}3$.'},
           {'pkt': 3, 'kryterium': 'W drugim etapie: równanie $3m^3+3m^2-59m+53=0$ i jego rozkład, np. $(m-1)(3m^2+6m-53)=0$.'},
           {'pkt': 2, 'kryterium': 'W drugim etapie: równanie z niewiadomą $m$, np. $\\left(-\\frac{m+1}{3-m}\\right)^2-2\\cdot\\frac{-(m+1)^2}{3-m}=\\frac{-(m+1)^2}{3-m}+7$.'},
           {'pkt': 1, 'kryterium': 'Rozwiązanie warunku $\\Delta\\gt0$: $m\\in(-\\infty,-1)\\cup\\left(-1,\\frac{13}4\\right)$, albo postać $(x_1+x_2)^2-2x_1x_2=x_1x_2+7$.'}],
  uwagi=['Rozwiązywanie warunku $\\Delta\\ge0$ zamiast $\\Delta\\gt0$: $0$ pkt za pierwszy etap.'],
  odpowiedz='$m=1$ lub $m=\\frac{-3-2\\sqrt{42}}3$',
  hint=['Równanie musi być kwadratowe i mieć dodatni wyróżnik. Wyłącz $(m+1)^2$ przed nawias.', 'Zapisz warunek jako $(x_1+x_2)^2-3x_1x_2=7$ i użyj wzorów Viète’a.'],
  rozwiazanie='$m\\ne3$ i $\\Delta=(m+1)^2+4(3-m)(m+1)^2=(m+1)^2(13-4m)\\gt0$, więc $m\\lt\\frac{13}4$, $m\\ne-1$, $m\\ne3$. Warunek: $(x_1+x_2)^2-3x_1x_2=7$, czyli $\\frac{(m+1)^2}{(3-m)^2}+\\frac{3(m+1)^2}{3-m}=7$. Po pomnożeniu przez $(3-m)^2$: $3m^3+3m^2-59m+53=0$, $(m-1)(3m^2+6m-53)=0$, $m=1$ lub $m=\\frac{-3\\pm2\\sqrt{42}}3$. Liczba $\\frac{-3+2\\sqrt{42}}3\\approx3{,}32$ jest większa od $\\frac{13}4$, więc odpada.')

W13 = 'Rozważamy wszystkie ostrosłupy prawidłowe trójkątne, w których suma wysokości $H$ ostrosłupa oraz promienia $R$ okręgu opisanego na podstawie tego ostrosłupa jest równa $6$.'
t('13.1', 'otwarte', 2, 'IV', 'X.5 VIII.3', '**Wykaż, że objętość $V$ każdego z takich ostrosłupów w zależności od długości $R$ promienia okręgu opisanego na podstawie ostrosłupa jest określona wzorem**\n$$V(R)=\\frac{\\sqrt3}4\\cdot(6R^2-R^3).$$', wstep=W13,
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 1, 'kryterium': 'Wyznaczenie pola podstawy w zależności od $R$: $\\frac{(R\\sqrt3)^2\\cdot\\sqrt3}4$.'}], odpowiedz='dowód',
  hint=['Podstawa jest trójkątem równobocznym. Jak długość jego boku zależy od promienia okręgu opisanego?', 'Bok ma długość $R\\sqrt3$, a wysokość ostrosłupa to $H=6-R$.'],
  rozwiazanie='$R=\\frac{a\\sqrt3}3$, więc $a=R\\sqrt3$ i $P_p=\\frac{a^2\\sqrt3}4=\\frac{3\\sqrt3R^2}4$. $H=6-R$, zatem $V=\\frac13\\cdot\\frac{3\\sqrt3R^2}4\\cdot(6-R)=\\frac{\\sqrt3}4(6R^2-R^3)$.')
t('13.2', 'otwarte', 4, 'III', 'XIII.R6 XIII.R5 XIII.R4', 'Objętość $V$ ostrosłupa w zależności od długości $R$ promienia okręgu opisanego na podstawie ostrosłupa jest określona wzorem\n$$V(R)=\\frac{\\sqrt3}4\\cdot(6R^2-R^3)$$\ndla $R\\in(0,6)$.\n\n**Wyznacz długość promienia okręgu opisanego na podstawie tego z rozważanych ostrosłupów, którego objętość jest największa. Oblicz tę największą objętość.** ' + Z, wstep=W13,
  schemat=[{'pkt': 4, 'kryterium': 'Uzasadnienie, że funkcja $V$ przyjmuje wartość największą dla $R=4$, i obliczenie tej wartości: $8\\sqrt3$.'},
           {'pkt': 3, 'kryterium': 'Uzasadnienie (np. przez badanie monotoniczności), że funkcja $V$ przyjmuje wartość największą dla $R=4$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie miejsca zerowego pochodnej: $R=4$.'},
           {'pkt': 1, 'kryterium': 'Wyznaczenie pochodnej: $V\'(R)=\\frac{\\sqrt3}4(12R-3R^2)$, albo nierówność między średnimi liczb $R$, $R$ oraz $12-2R$.'}],
  uwagi=['Uzasadnieniem jest zbadanie znaku pochodnej i opisanie monotoniczności funkcji $V$ (słownie albo strzałkami) albo wskazanie, że jedyne maksimum lokalne jest zarazem wartością największą.'],
  odpowiedz='$R=4$, $V_{max}=8\\sqrt3$',
  hint=['Oblicz pochodną i znajdź jej miejsca zerowe w przedziale $(0,6)$.', 'Zbadaj znak pochodnej na lewo i na prawo od $R=4$.'],
  rozwiazanie='$V\'(R)=\\frac{\\sqrt3}4(12R-3R^2)=\\frac{3\\sqrt3}4R(4-R)$. W przedziale $(0,6)$ pochodna zeruje się dla $R=4$, jest dodatnia dla $R\\in(0,4)$ i ujemna dla $R\\in(4,6)$. Funkcja $V$ rośnie w $(0,4]$ i maleje w $[4,6)$, więc największą wartość przyjmuje dla $R=4$: $V(4)=\\frac{\\sqrt3}4(96-64)=8\\sqrt3$.')

# ---------- kontrola rachunków ----------
near = lambda a, b, e=1e-9: math.isclose(a, b, rel_tol=e, abs_tol=e)
assert near(8 / 9 * 2 ** (-.05 * 120) + 1 / 9, 1 / 8) and near(abs(2.9999999 - 3) / (2.9999999 ** 2 - 9), -1 / 6, 1e-6)
f3 = lambda x: (2 * x + 1) / (x - 4); assert f3(7) == 5 and near((f3(7 + 1e-5) - f3(7 - 1e-5)) / 2e-5, -1, 1e-6) and -7 + 12 == 5
B4 = [r for r in product('or', repeat=10) if r.count('o') == 3]; assert len(B4) == 120 and sum('ooo' in ''.join(r) for r in B4) == 8 and Fr(8, 120) == Fr(1, 15)
assert all(1 / (1 + a) + 1 / (2 - a) >= 4 / 3 - 1e-12 for a in (i / 100 for i in range(1, 100))) and near(1 / 1.5 + 1 / 1.5, 4 / 3)
for a, b in ((5, 2), (9, 4), (3, 2.9)):
    c = (a + b) / 2; h = math.sqrt(c * c - ((a - b) / 2) ** 2); assert near(h, math.sqrt(a * b)) and (a + b) / 2 * h > a * b
assert near(sum(12 * .5 ** (n - 1) for n in range(1, 99, 2)), 16) and 12 + 3 == Fr(5, 2) * 6
x8 = math.sqrt(21) - 3; assert near(x8 ** 2 + 36 + 6 * x8, 48) and near(4 * math.sqrt(3) / math.sin(math.radians(120)), 8) and 3 + math.sqrt(21) > 4 * math.sqrt(3) > 6 > x8
g9 = lambda x: math.sin(6 * x) + math.sqrt(3) * math.sin(5 * x) + math.sin(4 * x)
r9 = sorted({round(v % (2 * math.pi), 9) for v in [k * math.pi / 5 for k in range(10)] + [5 / 6 * math.pi, 7 / 6 * math.pi]})
assert all(near(g9(x), 0, 1e-7) for x in r9) and len(r9) == 12
N9 = 200003; assert sum(g9(2 * math.pi * (i + .3) / N9) * g9(2 * math.pi * (i + 1.3) / N9) < 0 for i in range(N9)) == 12
H10 = math.sqrt(2); d2 = H10 ** 2 + 1; ca = (2 * d2 - 1) / (2 * d2); assert near(math.sqrt(1 - ca * ca), math.sqrt(11) / 6)
assert all(y == x * x - 2 * x - 8 and 3 * x + y + 2 == 0 for x, y in ((-3, 7), (2, -8))) and near(abs(3 * 6 - 2 + 2) / math.sqrt(10), 9 * math.sqrt(10) / 5) and -6 / 2 + 1 == -2 and near(math.dist((2, -8), (6, -2)), 2 * math.sqrt(13))
def w12(m):
    a, b, c = 3 - m, m + 1, -(m + 1) ** 2; D = b * b - 4 * a * c
    if D <= 0: return None
    p, q = (-b - math.sqrt(D)) / 2 / a, (-b + math.sqrt(D)) / 2 / a; return p * p + q * q - p * q - 7
assert near(w12(1), 0) and near(w12((-3 - 2 * math.sqrt(42)) / 3), 0) and w12((-3 + 2 * math.sqrt(42)) / 3) is None
assert all(3 * m ** 3 + 3 * m * m - 59 * m + 53 == (m - 1) * (3 * m * m + 6 * m - 53) for m in range(-5, 6))
V13 = lambda R: math.sqrt(3) / 4 * (6 * R * R - R ** 3); assert near(V13(4), 8 * math.sqrt(3)) and max(range(1, 600), key=lambda i: V13(i / 100)) == 400
assert near((2.5 * math.sqrt(3)) ** 2 * math.sqrt(3) / 4 * 3.5 / 3, V13(2.5))
assert sum(z['pkt'] for z in A.T) == 50

A.zapisz()
