#!/usr/bin/env python3
"""Egzamin maturalny z matematyki, arkusz II (poziom rozszerzony), maj 2003 → matura/data/arkusze/PR-2003-05X.json.
Treść i schemat punktowania: CKE. Wymagania przypisane do podstawy z 2024 r. Podpowiedzi, rozwiązania skrócone i rysunek: Q Matura."""
import math
from math import comb
from fractions import Fraction as Fr
from wspolne import Arkusz
from rysunki import Graph

A = Arkusz('PR-2003-05X', 'Matura PR (arkusz II), maj 2003', 'CKE, egzamin maturalny z matematyki, arkusz II – poziom rozszerzony, maj 2003, zad. ', poziom='PR', pkt=60, kolejnosc=9.5)
t = A.task
POZA = 'Zagadnienie spoza podstawy programowej z 2024 r.'


def fig18():
    g = Graph(-4, 5, -14, 5, u=16); d = lambda x: x * x * (x - 3) / 4
    g.fn(d, -3, 4, n=200); g.pt((-3, d(-3)), open_=True); g.pt((4, d(4)), open_=True)
    g.text(g.P(2.4, 2.6), "y = f′(x)", italic=True)
    return g.svg()


t('12', 'otwarte', 5, 'II', 'XIII.R1', '**Sprawdź, czy funkcja $f$ określona wzorem** $$f(x)=\\begin{cases}\\dfrac{x(x-1)(x-2)}{x^2-3x+2} & \\text{dla } x\\ne1 \\text{ i } x\\ne2\\\\ 1 & \\text{dla } x=1\\\\ 3 & \\text{dla } x=2\\end{cases}$$ **jest ciągła w punktach $x=1$ i $x=2$. Sformułuj odpowiedź.**',
  schemat=[{'pkt': 5, 'kryterium': 'Odpowiedź: ciągła w $x=1$, nieciągła w $x=2$ (po 1 pkt za każdą część).'}, {'pkt': 3, 'kryterium': 'Granice w $x=1$ i $x=2$: $1$ oraz $2$.'}, {'pkt': 2, 'kryterium': 'Granica w jednym z punktów.'}, {'pkt': 1, 'kryterium': 'Uproszczenie wzoru do $f(x)=x$.'}],
  uwagi=['Pojęcie ciągłości funkcji nie występuje w podstawie z 2024 r.; zadanie sprowadza się do porównania granicy (XIII.R1) z wartością funkcji.'],
  odpowiedz='ciągła w $x=1$, nieciągła w $x=2$', hint=['$x^2-3x+2=(x-1)(x-2)$, więc dla $x\\ne1,2$: $f(x)=x$.', 'Funkcja jest ciągła w punkcie, gdy granica jest równa wartości.'],
  rozwiazanie='$\\lim\\limits_{x\\to1}f(x)=1=f(1)$; $\\lim\\limits_{x\\to2}f(x)=2\\ne3=f(2)$.')

t('13', 'otwarte', 3, 'II', 'XII.R1', 'Niech $\\Omega$ będzie zbiorem wszystkich zdarzeń elementarnych i $A\\subset\\Omega$, $B\\subset\\Omega$. **Oblicz $P(A\\cap B)$, wiedząc, że $P(A\\cup B)=\\frac58$, $P(A)=\\frac12$, $P(B\')=\\frac34$. Sprawdź, czy zdarzenia $A$ i $B$ są niezależne.**',
  schemat=[{'pkt': 3, 'kryterium': '$P(A\\cap B)=\\frac18$ i stwierdzenie niezależności ($\\frac18=\\frac12\\cdot\\frac14$).'}, {'pkt': 2, 'kryterium': '$P(A\\cap B)=\\frac18$.'}, {'pkt': 1, 'kryterium': '$P(B)=\\frac14$.'}],
  odpowiedz='$P(A\\cap B)=\\frac18$; zdarzenia są niezależne', hint=['$P(B)=1-P(B\')$.', '$P(A\\cup B)=P(A)+P(B)-P(A\\cap B)$; niezależność: $P(A\\cap B)=P(A)\\cdot P(B)$.'],
  rozwiazanie='$P(B)=\\frac14$, $P(A\\cap B)=\\frac12+\\frac14-\\frac58=\\frac18=P(A)P(B)$.')

t('14', 'otwarte', 4, 'II', 'IX.2 IX.1', 'Odcinek $CD$ jest obrazem odcinka $AB$ w jednokładności o skali $k\\lt0$. Wiedząc, że $A=(-2,0)$, $B=(0,-2)$, $C=(3,4)$, $D=(7,0)$, **wyznacz:**\n\na) równanie prostej przechodzącej przez punkt $A$ i jego obraz,\n\nb) równanie prostej przechodzącej przez punkt $B$ i jego obraz,\n\nc) współrzędne środka tej jednokładności.',
  schemat=[{'pkt': 4, 'kryterium': 'Środek jednokładności $(1,0)$.'}, {'pkt': 3, 'kryterium': 'Prosta $BC$: $y=2x-2$.'}, {'pkt': 2, 'kryterium': 'Prosta $AD$: $y=0$.'}, {'pkt': 1, 'kryterium': 'Ustalenie, że $D$ jest obrazem $A$, a $C$ – obrazem $B$.'}],
  uwagi=[POZA + ' (jednokładność). Wystarczy wiedzieć, że środek jednokładności leży na każdej prostej łączącej punkt z jego obrazem, a przy $k\\lt0$ – między nimi.'],
  odpowiedz='a) $y=0$, b) $y=2x-2$, c) $(1,0)$', hint=['$\\overrightarrow{DC}=[-4,4]=-2\\cdot\\overrightarrow{AB}$ – przy skali ujemnej obrazem $A$ jest $D$, a obrazem $B$ jest $C$.', 'Środek jednokładności to punkt przecięcia prostych $AD$ i $BC$.'],
  rozwiazanie='$AD$: $y=0$; $BC$: $y=2x-2$; przecięcie $(1,0)$. Sprawdzenie: $(1,0)-2\\cdot[-3,0]=(7,0)=D$.')

t('15', 'otwarte', 5, 'II', 'V.14 V.12', 'Dane są funkcje $f$, $g$ i $h$ określone wzorami $f(x)=2^x$, $g(x)=-x$, $h(x)=x-2$, $x\\in\\mathbb R$.\n\na) **Naszkicuj** wykres funkcji $f$.\n\nb) **Wyznacz wzór i naszkicuj** wykres funkcji $f\\circ g$.\n\nc) **Wyznacz wzór i naszkicuj** wykres funkcji $h\\circ f\\circ g$.',
  schemat=[{'pkt': 5, 'kryterium': 'Wykres $y=2^{-x}-2$.'}, {'pkt': 4, 'kryterium': 'Wzór $(h\\circ f\\circ g)(x)=2^{-x}-2$.'}, {'pkt': 3, 'kryterium': 'Wykres $y=2^{-x}$.'}, {'pkt': 2, 'kryterium': 'Wzór $(f\\circ g)(x)=2^{-x}$.'}, {'pkt': 1, 'kryterium': 'Wykres $y=2^x$.'}],
  uwagi=[POZA + ' (złożenie funkcji). Wykresy to przekształcenia wykresu $y=2^x$: symetria względem $Oy$ i przesunięcie o $2$ w dół (V.12).'],
  odpowiedz='$(f\\circ g)(x)=2^{-x}$, $(h\\circ f\\circ g)(x)=2^{-x}-2$', hint=['$(f\\circ g)(x)=f(g(x))=2^{-x}$ – odbicie wykresu $2^x$ względem osi $Oy$.', 'Potem $h$ odejmuje $2$: przesunięcie w dół; asymptota $y=-2$.'],
  rozwiazanie='$f\\circ g$: $y=\\left(\\frac12\\right)^x$; $h\\circ f\\circ g$: $y=\\left(\\frac12\\right)^x-2$ (miejsce zerowe $x=-1$).')

t('16', 'otwarte', 5, 'III', 'XI.R2 XII.1', 'Zawierając jeden zakład w grze „Expres-Lotek”, zakreślamy $5$ spośród $42$ liczb. **Oblicz prawdopodobieństwo trafienia co najmniej $4$ spośród $5$ wylosowanych liczb.** Wynik podaj w zaokrągleniu do $0{,}00001$.',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $\\frac{186}{850\\,668}\\approx0{,}00022$.'}, {'pkt': 4, 'kryterium': 'Liczba zdarzeń sprzyjających: $186$.'}, {'pkt': 3, 'kryterium': 'Zapis $\\binom54\\binom{37}1+1$.'}, {'pkt': 2, 'kryterium': '$|\\Omega|=850\\,668$.'}, {'pkt': 1, 'kryterium': '$|\\Omega|=\\binom{42}5$.'}],
  odpowiedz='$\\approx0{,}00022$', hint=['$|\\Omega|=\\binom{42}5$.', 'Trafione $4$: $\\binom54\\binom{37}1$; trafione $5$: $1$.'],
  rozwiazanie='$\\frac{5\\cdot37+1}{850\\,668}=\\frac{186}{850\\,668}\\approx0{,}0002186\\approx0{,}00022$.')

t('17', 'otwarte', 5, 'III', 'VII.R6 VII.2', '**Rozwiąż równanie** $2\\cos^2x+5\\sin x-4=0$.',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $x=\\frac\\pi6+2k\\pi$ lub $x=\\frac{5\\pi}6+2k\\pi$, $k\\in\\mathbb Z$.'}, {'pkt': 4, 'kryterium': 'Odrzucenie $\\sin x=2$.'}, {'pkt': 3, 'kryterium': 'Rozwiązania $t=2$, $t=\\frac12$.'}, {'pkt': 2, 'kryterium': 'Równanie $2t^2-5t+2=0$, $t=\\sin x$.'}, {'pkt': 1, 'kryterium': 'Postać $2\\sin^2x-5\\sin x+2=0$.'}],
  odpowiedz='$x=\\frac\\pi6+2k\\pi$ lub $x=\\frac{5\\pi}6+2k\\pi$', hint=['$\\cos^2x=1-\\sin^2x$.', 'Podstaw $t=\\sin x\\in[-1,1]$: $2t^2-5t+2=0$.'],
  rozwiazanie='$t=\\frac12$ (bo $t=2$ odpada), więc $\\sin x=\\frac12$.')

t('18', 'otwarte', 5, 'III', 'XIII.R3 XIII.R5 V.3 V.4', 'W tabeli podane są wartości funkcji $f:(-3,4)\\to\\mathbb R$ dla trzech argumentów.\n\n| $x$ | $-2$ | $0$ | $3$ |\n|---|---|---|---|\n| $f(x)$ | $3\\frac58$ | $\\frac58$ | $-1$ |\n\nRysunek przedstawia wykres pochodnej funkcji $f$.\n\na) **Wyznacz** równanie stycznej do wykresu funkcji $f$ w punkcie o odciętej $x=0$.\n\nb) **Wyznacz** ekstremum funkcji $f$ i argument, dla którego jest osiągane.\n\nc) **Podaj** najmniejszą wartość funkcji $f$.', rysunek=fig18(),
  schemat=[{'pkt': 5, 'kryterium': 'Najmniejsza wartość funkcji: $-1$.'}, {'pkt': 4, 'kryterium': 'Minimum $f(3)=-1$.'}, {'pkt': 3, 'kryterium': 'Minimum dla $x=3$.'}, {'pkt': 2, 'kryterium': 'Styczna $y=\\frac58$.'}, {'pkt': 1, 'kryterium': 'Odczytanie $f\'(0)=0$.'}],
  odpowiedz='a) $y=\\frac58$; b) minimum $-1$ dla $x=3$; c) $-1$', hint=['Współczynnik kierunkowy stycznej to $f\'(0)$ – odczytaj go z wykresu.', 'Pochodna zmienia znak tylko w $x=3$ (z ujemnego na dodatni); w $x=0$ jest zero, ale bez zmiany znaku.'],
  rozwiazanie='$f\'(0)=0$, styczna $y=\\frac58$. $f\'\\le0$ na $(-3,3]$, $f\'\\gt0$ na $(3,4)$: minimum $f(3)=-1$, które jest też najmniejszą wartością.')

t('19', 'otwarte', 4, 'III', 'V.14', 'Funkcja $f$ jest funkcją wykładniczą. **Określ liczbę rozwiązań równania $f(x-1)=m$ w zależności od wartości parametru $m$. Odpowiedź uzasadnij.**',
  schemat=[{'pkt': 4, 'kryterium': 'Odpowiedź ($m\\le0$ – brak, $m\\gt0$ – jedno) z uzasadnieniem: różnowartościowość i zbiór wartości $(0,+\\infty)$.'}, {'pkt': 3, 'kryterium': 'Odpowiedź i jeden element uzasadnienia.'}, {'pkt': 2, 'kryterium': 'Oba przypadki bez uzasadnienia.'}, {'pkt': 1, 'kryterium': 'Jeden przypadek.'}],
  odpowiedz='$m\\le0$: brak rozwiązań; $m\\gt0$: jedno rozwiązanie', hint=['$f(x)=a^x$, $a\\gt0$, $a\\ne1$; przesunięcie o $1$ w prawo nie zmienia zbioru wartości.', 'Funkcja wykładnicza jest różnowartościowa i przyjmuje tylko wartości dodatnie.'],
  rozwiazanie='$g(x)=a^{x-1}$ jest różnowartościowa, $g(\\mathbb R)=(0,+\\infty)$.')

t('20', 'otwarte', 6, 'V', 'VI.5', '**Udowodnij, stosując zasadę indukcji matematycznej, że** dla każdego całkowitego dodatniego $n$ zachodzi równość $$2+5+8+\\ldots+(3n-1)=\\frac32n^2+\\frac12n .$$',
  schemat=[{'pkt': 6, 'kryterium': 'Pełny dowód indukcyjny ze sformułowaniem wniosku.'}, {'pkt': 5, 'kryterium': 'Przeprowadzenie kroku indukcyjnego.'}, {'pkt': 3, 'kryterium': 'Teza indukcyjna dla $k+1$.'}, {'pkt': 2, 'kryterium': 'Założenie indukcyjne.'}, {'pkt': 1, 'kryterium': 'Sprawdzenie dla $n=1$.'}],
  uwagi=[POZA + ' (indukcja matematyczna). Równość wynika też wprost ze wzoru na sumę ciągu arytmetycznego (VI.5).'],
  odpowiedz='dowód', hint=['Dla $n=1$: $2=\\frac32+\\frac12$.', 'Krok: $\\frac32k^2+\\frac12k+(3k+2)=\\frac32(k+1)^2+\\frac12(k+1)$.'],
  rozwiazanie='$\\frac32k^2+\\frac72k+2=\\frac32(k^2+2k+1)+\\frac12k+\\frac12$ – teza dla $k+1$; na mocy zasady indukcji równość zachodzi dla każdego $n\\ge1$.')

t('21', 'otwarte', 8, 'III', 'X.4 X.5 VII.3', 'W trójkącie $ABC$ dane są: $|AC|=8$, $|BC|=3$, $|\\sphericalangle ACB|=60^\\circ$. **Oblicz objętość i pole powierzchni całkowitej bryły powstałej po obrocie trójkąta $ABC$ dookoła boku $BC$.**',
  schemat=[{'pkt': 8, 'kryterium': 'Poprawne wyniki: $V=48\\pi$, $P=60\\sqrt3\\,\\pi$.'}, {'pkt': 6, 'kryterium': '$V=48\\pi$ (i pole boczne jednego stożka – 7 pkt).'}, {'pkt': 5, 'kryterium': '$|CD|=4$ ($D$ – spodek wysokości z $A$).'},
           {'pkt': 4, 'kryterium': '$|AD|=4\\sqrt3$.'}, {'pkt': 3, 'kryterium': '$|AB|=7$ z twierdzenia cosinusów.'}, {'pkt': 2, 'kryterium': 'Opis bryły: stożek z wyciętym stożkiem o tej samej podstawie.'}, {'pkt': 1, 'kryterium': 'Rysunek z oznaczeniami.'}],
  odpowiedz='$V=48\\pi$, $P=60\\sqrt3\\,\\pi$', hint=['Spodek wysokości z $A$ na prostą $BC$ leży za punktem $B$: $|CD|=8\\cos60^\\circ=4\\gt3$.', 'Bryła to stożek o wysokości $4$ bez stożka o wysokości $1$ (wspólna podstawa o promieniu $4\\sqrt3$); powierzchnia – dwie powierzchnie boczne.'],
  rozwiazanie='$V=\\frac13\\pi\\cdot48\\cdot(4-1)=48\\pi$; $P=\\pi\\cdot4\\sqrt3\\cdot8+\\pi\\cdot4\\sqrt3\\cdot7=60\\sqrt3\\,\\pi$.')

t('22', 'otwarte', 10, 'III', 'I.9 I.R', '**Rozwiąż równanie** $\\log_3(\\log_9x)=\\log_9(\\log_3x)$.',
  schemat=[{'pkt': 10, 'kryterium': 'Poprawny wynik z uwzględnieniem dziedziny: $x=81$.'}, {'pkt': 9, 'kryterium': 'Rozwiązania $x=1$ lub $x=81$ bez sprawdzenia dziedziny.'}, {'pkt': 6, 'kryterium': 'Postać $(\\log_9x)^2-2\\log_9x=0$.'},
           {'pkt': 4, 'kryterium': 'Postać $\\log_9(\\log_9x)^2=\\log_9(\\log_3x)$.'}, {'pkt': 2, 'kryterium': 'Dziedzina $x\\in(1,+\\infty)$.'}, {'pkt': 1, 'kryterium': 'Warunki: $x\\gt0$, $\\log_3x\\gt0$, $\\log_9x\\gt0$.'}],
  odpowiedz='$x=81$', hint=['Dziedzina: $\\log_3x\\gt0$ i $\\log_9x\\gt0$, czyli $x\\gt1$. Podstaw $u=\\log_3x$, wtedy $\\log_9x=\\frac u2$.', '$\\log_3\\frac u2=\\frac12\\log_3u\\iff\\frac u2=\\sqrt u$.'],
  rozwiazanie='$u^2=4u$, $u\\gt0$: $u=4$, $x=3^4=81$ ($x=1$ odpada, bo poza dziedziną).')

# ---------- kontrola ----------
assert Fr(1, 2) + Fr(1, 4) - Fr(5, 8) == Fr(1, 8) == Fr(1, 2) * Fr(1, 4)
S, k = (1, 0), -2; assert (S[0] + k * (-2 - S[0]), S[1] + k * (0 - S[1])) == (7, 0) and (S[0] + k * (0 - S[0]), S[1] + k * (-2 - S[1])) == (3, 4)
assert 2 ** -(-1) - 2 == 0
assert comb(42, 5) == 850668 and comb(5, 4) * 37 + 1 == 186 and round(186 / 850668, 5) == .00022
e = lambda x: 2 * math.cos(x) ** 2 + 5 * math.sin(x) - 4; assert abs(e(math.pi / 6)) < 1e-12 and abs(e(5 * math.pi / 6)) < 1e-12
d = lambda x: x * x * (x - 3) / 4; assert d(0) == 0 and d(3) == 0 and d(-1) < 0 and d(1) < 0 and d(3.5) > 0 and math.isclose(d(-3), -13.5) and d(4) == 4
assert all(sum(3 * i - 1 for i in range(1, n + 1)) == Fr(3, 2) * n * n + Fr(1, 2) * n for n in range(1, 40))
AB = math.sqrt(64 + 9 - 2 * 8 * 3 * .5); r = 8 * math.sin(math.radians(60)); assert math.isclose(AB, 7) and math.isclose(math.pi / 3 * r * r * (4 - 1), 48 * math.pi) and math.isclose(math.pi * r * (8 + 7), 60 * 3 ** .5 * math.pi)
x = 81; assert math.isclose(math.log(math.log(x, 9), 3), math.log(math.log(x, 3), 9))

A.zapisz()
