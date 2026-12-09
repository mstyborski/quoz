#!/usr/bin/env python3
"""Egzamin maturalny z matematyki, arkusz II (poziom rozszerzony), maj 2002 → matura/data/arkusze/PR-2002-05X.json.
Treść i schemat punktowania: CKE. Wymagania przypisane do podstawy z 2024 r. Podpowiedzi i rozwiązania skrócone: Q Matura."""
import math
from fractions import Fraction as Fr
from wspolne import Arkusz

A = Arkusz('PR-2002-05X', 'Matura PR (arkusz II), maj 2002', 'CKE, egzamin maturalny z matematyki, arkusz II – poziom rozszerzony, maj 2002, zad. ', poziom='PR', pkt=60, kolejnosc=9.7)
t = A.task
POZA = 'Zagadnienie spoza podstawy programowej z 2024 r.'

t('11', 'otwarte', 4, 'III', 'III.R5', '**Wyznacz wszystkie wartości parametru $m$, dla których równanie** $$mx^2-3(m+1)x+m=0$$ **nie ma rozwiązania w zbiorze liczb rzeczywistych.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna odpowiedź: $m\\in\\left(-3,-\\frac35\\right)$.'}, {'pkt': 3, 'kryterium': 'Rozwiązanie nierówności $\\Delta\\lt0$ bez sformułowania odpowiedzi.'},
           {'pkt': 2, 'kryterium': 'Rozpatrzenie $m=0$ i układ warunków $m\\ne0$, $\\Delta\\lt0$.'}, {'pkt': 1, 'kryterium': 'Sprawdzenie, że dla $m=0$ równanie ma rozwiązanie.'}],
  odpowiedz='$m\\in\\left(-3,-\\frac35\\right)$', hint=['Najpierw $m=0$: równanie liniowe $-3x=0$ ma rozwiązanie.', 'Dla $m\\ne0$: $\\Delta=9(m+1)^2-4m^2=(m+3)(5m+3)\\lt0$.'],
  rozwiazanie='$m=0$ odpada; $(m+3)(5m+3)\\lt0\\iff m\\in\\left(-3,-\\frac35\\right)$.')

t('12', 'otwarte', 4, 'V', 'XII.R1', '$A$ i $B$ są zdarzeniami losowymi i $P(B)\\gt0$. **Wykaż, że** $$P(A\\,|\\,B)\\le\\frac{1-P(A\')}{P(B)} .$$',
  schemat=[{'pkt': 4, 'kryterium': 'Pełny dowód z wykorzystaniem $P(B)\\gt0$.'}, {'pkt': 3, 'kryterium': 'Zapis $P(A|B)\\cdot P(B)\\le1-P(A\')$.'},
           {'pkt': 2, 'kryterium': 'Zapis $P(A\\cap B)\\le1-P(A\')$.'}, {'pkt': 1, 'kryterium': 'Wykorzystanie $A\\cap B\\subset A$: $P(A\\cap B)\\le P(A)$.'}],
  odpowiedz='dowód', hint=['$A\\cap B\\subset A$, więc $P(A\\cap B)\\le P(A)=1-P(A\')$.', 'Z definicji: $P(A|B)=\\frac{P(A\\cap B)}{P(B)}$.'],
  rozwiazanie='$P(A|B)=\\frac{P(A\\cap B)}{P(B)}\\le\\frac{P(A)}{P(B)}=\\frac{1-P(A\')}{P(B)}$ (dzielimy przez $P(B)\\gt0$).')

t('13', 'otwarte', 5, 'II', 'IX.3 IX.4', '**Sprawdź, że przekształcenie $P$ płaszczyzny dane wzorem $P((x,y))=(x+1,-y)$ jest izometrią. Wyznacz równanie obrazu okręgu o równaniu $x^2+y^2-2x=0$ w przekształceniu $P$.**',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny dowód izometrii i równanie obrazu: $(x-2)^2+y^2=1$ (np. $x^2+y^2-4x+3=0$).'}, {'pkt': 4, 'kryterium': 'Dowód izometrii i środek obrazu $(2,0)$ albo błąd rachunkowy w równaniu.'},
           {'pkt': 3, 'kryterium': 'Sprawdzenie, że $|A\'B\'|=|AB|$ dla dowolnych punktów.'}, {'pkt': 2, 'kryterium': 'Obrazy dwóch dowolnych punktów $A$, $B$.'}, {'pkt': 1, 'kryterium': 'Powołanie się na definicję izometrii.'}],
  uwagi=[POZA + ' Izometrie i ich wzory nie są już wymagane; obraz okręgu można uzyskać z przesunięcia i symetrii względem osi $Ox$.'],
  odpowiedz='$(x-2)^2+y^2=1$', hint=['Dla $A=(x_1,y_1)$, $B=(x_2,y_2)$ porównaj $|AB|$ i $|P(A)P(B)|$.', 'Okrąg: $(x-1)^2+y^2=1$; środek przechodzi na $(2,0)$, promień się nie zmienia.'],
  rozwiazanie='$|P(A)P(B)|^2=(x_2-x_1)^2+(-y_2+y_1)^2=|AB|^2$. Obraz środka $(1,0)$ to $(2,0)$: $(x-2)^2+y^2=1$.')

t('14', 'otwarte', 6, 'III', 'I.9 III.R4', '**Zaznacz na płaszczyźnie zbiór** $$F=\\left\\{(x,y):\\ x\\in\\mathbb R\\wedge y\\in\\mathbb R\\wedge\\log_{\\frac12}(|x|-1)\\ge-2\\wedge|y|\\gt0\\right\\}.$$ **Napisz równania osi symetrii figury $F$.**',
  schemat=[{'pkt': 6, 'kryterium': 'Szkic figury i osie symetrii: $x=0$, $y=0$.'}, {'pkt': 5, 'kryterium': 'Poprawny szkic figury $F$.'}, {'pkt': 4, 'kryterium': 'Rozwiązanie $|y|\\gt0$: $y\\ne0$.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie $|x|-1\\le4$ z dziedziną: $x\\in[-5,-1)\\cup(1,5]$.'}, {'pkt': 2, 'kryterium': 'Wykorzystanie monotoniczności: $|x|-1\\le4$.'}, {'pkt': 1, 'kryterium': 'Dziedzina: $|x|\\gt1$.'}],
  odpowiedz='$F$: $x\\in[-5,-1)\\cup(1,5]$, $y\\ne0$; osie symetrii $x=0$ i $y=0$', hint=['Dziedzina: $|x|-1\\gt0$. Funkcja $\\log_{\\frac12}$ jest malejąca, a $-2=\\log_{\\frac12}4$.', '$|y|\\gt0$ oznacza $y\\ne0$ – z pasów usuwamy oś $Ox$.'],
  rozwiazanie='$1\\lt|x|\\le5$, $y\\ne0$: dwa pionowe pasy bez osi $Ox$ i bez prostych $x=\\pm1$. Osie symetrii: $x=0$, $y=0$.')

t('15', 'otwarte', 6, 'III', 'X.5 XIII.R6', 'Objętość walca jest równa $250\\pi\\ \\text{cm}^3$. **Przedstaw pole powierzchni całkowitej tego walca jako funkcję długości promienia jego podstawy i określ dziedzinę tej funkcji. Wyznacz długość promienia walca, którego pole powierzchni całkowitej jest najmniejsze.**',
  schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik $r=5$ cm z uzasadnieniem minimum.'}, {'pkt': 5, 'kryterium': 'Rozwiązanie $P\'(r)=0$: $r=5$.'}, {'pkt': 4, 'kryterium': 'Pochodna $P\'(r)=\\frac{4\\pi r^3-500\\pi}{r^2}$.'},
           {'pkt': 3, 'kryterium': 'Dziedzina $r\\in(0,+\\infty)$.'}, {'pkt': 2, 'kryterium': '$P(r)=2\\pi r^2+\\frac{500\\pi}r$.'}, {'pkt': 1, 'kryterium': '$h=\\frac{250}{r^2}$.'}],
  odpowiedz='$P(r)=2\\pi r^2+\\frac{500\\pi}r$, $r\\gt0$; $r=5$ cm', hint=['$\\pi r^2h=250\\pi\\Rightarrow h=\\frac{250}{r^2}$.', '$P\'(r)=4\\pi r-\\frac{500\\pi}{r^2}$; zbadaj jej znak.'],
  rozwiazanie='$P\'(r)\\lt0$ dla $r\\in(0,5)$, $P\'(r)\\gt0$ dla $r\\gt5$, więc minimum w $r=5$ (wtedy $h=10$).')

t('16', 'otwarte', 7, 'III', 'V.14 V.12 V.13', '**Naszkicuj w jednym układzie współrzędnych wykresy funkcji $f(x)=2^{x+1}$ oraz $g(x)=\\left|\\frac{x+1}x\\right|$. Na podstawie rysunku określ liczbę ujemnych rozwiązań równania $f(x)=g(x)$.**',
  schemat=[{'pkt': 7, 'kryterium': 'Poprawne wykresy i odpowiedź: $2$ rozwiązania ujemne.'}, {'pkt': 6, 'kryterium': 'Wykres $g(x)=\\left|\\frac1x+1\\right|$.'}, {'pkt': 5, 'kryterium': 'Wykres $y=\\frac1x+1$.'},
           {'pkt': 4, 'kryterium': 'Wykres $y=\\frac1x$.'}, {'pkt': 3, 'kryterium': 'Postać $\\frac{x+1}x=1+\\frac1x$.'}, {'pkt': 2, 'kryterium': 'Wykres $y=2^{x+1}$.'}, {'pkt': 1, 'kryterium': 'Wykres $y=2^x$.'}],
  odpowiedz='$2$', hint=['$g(x)=\\left|1+\\frac1x\\right|$ – przesuń hiperbolę $y=\\frac1x$ o $1$ w górę i odbij część pod osią.', 'Dla $x\\lt-1$ wykres $g$ maleje od $1$ do $0$, a $f$ rośnie od $0$ do $1$; na $(-1,0)$ $g$ rośnie od $0$ do $\\infty$.'],
  rozwiazanie='Jedno przecięcie na $(-\\infty,-1)$ (jest to $x=-2$: $f(-2)=g(-2)=\\frac12$) i jedno na $(-1,0)$: dwa rozwiązania ujemne.')

t('17', 'otwarte', 8, 'III', 'VII.R6 XII.1', '**Rozwiąż równanie** $2\\sin2x+\\operatorname{ctg}x=4\\cos x$ **dla $x\\in\\langle0,2\\pi\\rangle$. Ze zbioru rozwiązań tego równania losujemy bez zwracania dwie liczby. Oblicz prawdopodobieństwo zdarzenia, że co najmniej jedno z wylosowanych rozwiązań jest wielokrotnością liczby $\\frac\\pi2$.**',
  schemat=[{'pkt': 8, 'kryterium': 'Poprawny wynik: $P(A)=\\frac56$.'}, {'pkt': 7, 'kryterium': '$|\\Omega|=6$, $|A|=5$.'}, {'pkt': 6, 'kryterium': '$|\\Omega|=6$.'},
           {'pkt': 5, 'kryterium': 'Rozwiązania $\\frac\\pi6$, $\\frac{5\\pi}6$.'}, {'pkt': 4, 'kryterium': 'Rozwiązania $\\frac\\pi2$, $\\frac{3\\pi}2$.'}, {'pkt': 3, 'kryterium': 'Postać $\\cos x(4\\sin^2x-4\\sin x+1)=0$.'},
           {'pkt': 2, 'kryterium': 'Postać $4\\sin x\\cos x+\\frac{\\cos x}{\\sin x}=4\\cos x$.'}, {'pkt': 1, 'kryterium': 'Dziedzina: $x\\in(0,2\\pi)\\setminus\\{\\pi\\}$.'}],
  uwagi=['Funkcja cotangens nie występuje w podstawie z 2024 r.; $\\operatorname{ctg}x=\\frac{\\cos x}{\\sin x}$.'],
  odpowiedz='$x\\in\\left\\{\\frac\\pi6,\\frac\\pi2,\\frac{5\\pi}6,\\frac{3\\pi}2\\right\\}$; $P=\\frac56$', hint=['$\\sin2x=2\\sin x\\cos x$, $\\operatorname{ctg}x=\\frac{\\cos x}{\\sin x}$; dziedzina $\\sin x\\ne0$.', 'Wyłącz $\\cos x$: $\\cos x\\cdot\\frac{(2\\sin x-1)^2}{\\sin x}=0$.'],
  rozwiazanie='Rozwiązania: $\\frac\\pi6,\\frac\\pi2,\\frac{5\\pi}6,\\frac{3\\pi}2$. $|\\Omega|=\\binom42=6$, zdarzenie przeciwne: $\\left\\{\\frac\\pi6,\\frac{5\\pi}6\\right\\}$, więc $P=1-\\frac16=\\frac56$.')

t('18', 'otwarte', 10, 'III', 'VI.R2 V.14', '**Rozwiąż nierówność** $$\\frac1{2^x}+\\frac1{4^x}+\\frac1{8^x}+\\ldots\\gt2^x-0{,}(9),$$ gdzie lewa strona nierówności jest sumą nieskończonego ciągu geometrycznego.',
  schemat=[{'pkt': 10, 'kryterium': 'Poprawny wynik: $x\\in(0,1)$.'}, {'pkt': 8, 'kryterium': 'Rozwiązanie nierówności względem $t=\\left(\\frac12\\right)^x$: $t\\in\\left(\\frac12,1\\right)$.'},
           {'pkt': 6, 'kryterium': 'Nierówność $\\frac t{1-t}\\gt\\frac1t-1$ (po podstawieniu i zamianie $0{,}(9)=1$).'}, {'pkt': 4, 'kryterium': 'Suma $S=\\frac{(1/2)^x}{1-(1/2)^x}$ i $0{,}(9)=1$.'},
           {'pkt': 2, 'kryterium': 'Warunek zbieżności: $x\\gt0$.'}, {'pkt': 1, 'kryterium': '$a_1=q=\\left(\\frac12\\right)^x$.'}],
  odpowiedz='$x\\in(0,1)$', hint=['$a_1=q=2^{-x}$; szereg jest zbieżny dla $|q|\\lt1$, czyli $x\\gt0$. Pamiętaj: $0{,}(9)=1$.', 'Suma: $\\frac{2^{-x}}{1-2^{-x}}=\\frac1{2^x-1}$; podstaw $u=2^x-1\\gt0$.'],
  rozwiazanie='$\\frac1u\\gt u$ dla $u\\gt0\\iff u\\lt1\\iff2^x\\lt2\\iff x\\lt1$. Z warunkiem $x\\gt0$: $x\\in(0,1)$.')

t('19', 'otwarte', 10, 'III', 'VII.3 VI.5 VIII.10', 'W trójkącie jeden z kątów ma miarę $120^\\circ$. Długości boków tego trójkąta są kolejnymi wyrazami ciągu arytmetycznego, którego suma wynosi $30$. **Wyznacz stosunek długości promienia okręgu opisanego na tym trójkącie do długości promienia okręgu wpisanego w ten trójkąt.**',
  schemat=[{'pkt': 10, 'kryterium': 'Poprawny wynik: $\\frac Rr=\\frac{14}3$.'}, {'pkt': 8, 'kryterium': 'Obliczenie $R=\\frac{14\\sqrt3}3$ i $r=\\sqrt3$ (jeden z błędem).'},
           {'pkt': 6, 'kryterium': 'Boki $6$, $10$, $14$.'}, {'pkt': 4, 'kryterium': 'Twierdzenie cosinusów dla kąta $120^\\circ$ naprzeciw najdłuższego boku.'},
           {'pkt': 2, 'kryterium': 'Środkowy bok $10$ (z sumy $30$).'}, {'pkt': 1, 'kryterium': 'Oznaczenie boków $a-r$, $a$, $a+r$.'}],
  odpowiedz='$\\frac{14}3$', hint=['Boki $10-d$, $10$, $10+d$; kąt $120^\\circ$ leży naprzeciw najdłuższego boku.', '$(10+d)^2=(10-d)^2+100+10(10-d)$. Potem $R=\\frac{c}{2\\sin120^\\circ}$, $r=\\frac{P}{p}$.'],
  rozwiazanie='$d=4$: boki $6,10,14$. $R=\\frac{14}{\\sqrt3}$, $P=15\\sqrt3$, $p=15$, $r=\\sqrt3$; $\\frac Rr=\\frac{14}3$.')

# ---------- kontrola ----------
def nosol(m):
    if m == 0: return False
    return 9 * (m + 1) ** 2 - 4 * m * m < 0
assert all(nosol(m) == (-3 < m < -.6) for m in [i / 23 + .001 for i in range(-120, 60)])
c = lambda x, y: (x - 1) ** 2 + y ** 2 - 1; img = lambda x, y: (x - 2) ** 2 + y ** 2 - 1
assert all(abs(img(x + 1, -y)) < 1e-12 for x, y in ((0, 0), (2, 0), (1, 1), (1 + math.cos(1), math.sin(1))))
inF = lambda x: abs(x) > 1 and math.log(abs(x) - 1, .5) >= -2 - 1e-12; assert all(inF(x) == (1 < abs(x) <= 5) for x in [i / 7 + .001 for i in range(-50, 50)])
P = lambda r: 2 * math.pi * r * r + 500 * math.pi / r; assert min(P(.5 + i / 1000) for i in range(20000)) >= P(5) - 1e-9
f, g = lambda x: 2 ** (x + 1), lambda x: abs((x + 1) / x); xs = [-20 + i / 1000 for i in range(19999)]
assert f(-2) == g(-2) and sum(1 for a, b in zip(xs, xs[1:]) if a != 0 and b < 0 and (f(a) - g(a)) * (f(b) - g(b)) < 0) == 1  # drugi pierwiastek: x = -2 (węzeł siatki)
e = lambda x: 2 * math.sin(2 * x) + math.cos(x) / math.sin(x) - 4 * math.cos(x)
assert all(abs(e(x)) < 1e-9 for x in (math.pi / 6, math.pi / 2, 5 * math.pi / 6, 3 * math.pi / 2)) and Fr(5, 6) == 1 - Fr(1, 6)
n18 = lambda x: x > 0 and 1 / (2 ** x - 1) > 2 ** x - 1; assert all(n18(x) == (0 < x < 1) for x in [i / 19 + .003 for i in range(-40, 60)])
assert 14 ** 2 == 36 + 100 + 60 and math.isclose((14 / (2 * math.sin(math.radians(120)))) / (15 * 3 ** .5 / 15), 14 / 3)

A.zapisz()
