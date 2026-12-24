#!/usr/bin/env python3
"""Arkusz CKE PR czerwiec 2023 (termin dodatkowy, formuła 2023) → matura/data/arkusze/PR-2023-06.json.
Treść i klucz: CKE (czerwiec 2023). Podpowiedzi i rozwiązania: Q Matura."""
import math
from fractions import Fraction as Fr
from wspolne import Arkusz
from rysunki import Svg

A = Arkusz('PR-2023-06', 'Matura PR, czerwiec 2023', 'CKE, egzamin maturalny z matematyki, poziom rozszerzony, czerwiec 2023 (termin dodatkowy), zad. ', poziom='PR', kolejnosc=7.9)
t = A.task
Z = '**Zapisz obliczenia.**'


# ---------- rysunki ----------
def fig6():
    s = Svg(290, 200); k = 32; al = math.acos(2 / 3); P = lambda x, y: (30 + x * k, 170 - y * k); u = (math.cos(al), math.sin(al))
    r = 5 ** .5; A_, B, Pp = (0, 0), (4, 0), (5, 0); C, Q = (3 * u[0], 3 * u[1]), (5 * u[0], 5 * u[1]); D = (B[0] + (C[0] - B[0]) / 3, C[1] / 3)
    s.circle(P(5, r), r * k)
    s.line(P(-.5, 0), P(6.6, 0)); s.line(P(-.4 * u[0], -.4 * u[1]), P(6.2 * u[0], 6.2 * u[1]))
    e = ((C[0] - B[0]) / 3, C[1] / 3); s.line(P(B[0] - .45 * e[0], -.45 * e[1]), P(C[0] + .7 * e[0], C[1] + .7 * e[1])); s.line(P(*A_), P(*D), w=1)
    for p, n, dx, dy in ((A_, 'A', 4, 17), (B, 'B', -5, 17), (Pp, 'P', 2, 17), (C, 'C', -14, 3), (D, 'D', 14, -1), (Q, 'Q', -12, -2)):
        s.dot(P(*p), r=2.2); q = P(*p); s.text((q[0] + dx, q[1] + dy), n)
    s.text((P(5, r)[0], P(5, r)[1] + 5), 'okrąg O', italic=False)
    return s.svg()


V12 = {'D': (-4, 0), 'B': (4, 0), 'E': (-2, 0), 'A': (-1, -15 ** .5), 'C': (-2.75, .75 * 15 ** .5)}
def fig12():
    s = Svg(230, 216); k = 22; P = lambda n: (115 + V12[n][0] * k, 106 - V12[n][1] * k)
    s.circle((115, 106), 4 * k); s.poly([P(n) for n in 'ABCD']); s.line(P('A'), P('C')); s.line(P('B'), P('D'))
    for v, a, b in (('A', 'B', 'D'), ('C', 'D', 'B')):
        p = P(v); w = []
        for q in (P(a), P(b)): d = math.dist(p, q); w.append(((q[0] - p[0]) / d * 9, (q[1] - p[1]) / d * 9))
        s.poly([(p[0] + w[0][0], p[1] + w[0][1]), (p[0] + w[0][0] + w[1][0], p[1] + w[0][1] + w[1][1]), (p[0] + w[1][0], p[1] + w[1][1])], close=False, w=1)
    for n, dx, dy in (('A', -2, 17), ('B', 11, 5), ('C', -8, -5), ('D', -11, 5), ('E', 10, -6)): p = P(n); s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


def fig13():
    s = Svg(210, 260); a, h, dx, dy = 96, 172, 34, 34
    A_ = (30, 232); B = (A_[0] + a, 232); C = (B[0] + dx, 232 - dy); D = (A_[0] + dx, 232 - dy); O = ((A_[0] + C[0]) / 2, (A_[1] + C[1]) / 2)
    E, F, G, H = ((p[0], p[1] - h) for p in (A_, B, C, D))
    s.poly([A_, B, F, E]); s.poly([B, C, G, F]); s.poly([E, F, G, H])
    for u, v in ((A_, D), (D, C), (D, H)): s.line(u, v, dash=True)
    s.line(A_, C, w=1); s.line(B, D, w=1); s.line(O, H)
    for p, n, x, y in ((A_, 'A', -9, 12), (B, 'B', 7, 14), (C, 'C', 11, 6), (D, 'D', 9, -6), (E, 'E', -10, 3), (F, 'F', 9, 14), (G, 'G', 9, -3), (H, 'H', -8, -5), (O, 'O', 1, 14), ((O[0], (O[1] + H[1]) / 2), 'd', -4, 0)):
        s.text((p[0] + x, p[1] + y), n)
    return s.svg()


# ---------- zadania ----------
t('1', 'otwarte', 2, 'I', 'I.R I.9 I.4', 'Dane są liczby\n$$a=4^{\\log_245}\\quad\\text{oraz}\\quad b=\\frac{\\log_32023}{\\log_92023}.$$\n**Oblicz $a-b$.** ' + Z,
  schemat=[{'pkt': 2, 'kryterium': 'Poprawne obliczenie: $a-b=2023$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $a=45^2$ albo $b=2$.'}], odpowiedz='$a-b=2023$',
  hint=['Zapisz $4$ jako $2^2$ i skorzystaj z równości $2^{\\log_2x}=x$.', 'W liczniku i mianowniku ułamka przejdź do tej samej podstawy: $\\log_92023=\\frac{\\log_32023}{\\log_39}$.'],
  rozwiazanie='$a=\\left(2^2\\right)^{\\log_245}=\\left(2^{\\log_245}\\right)^2=45^2=2025$. $\\log_92023=\\frac{\\log_32023}{\\log_39}$, więc $b=\\log_39=2$. $a-b=2023$.')

t('2', 'otwarte', 3, 'III', 'XI.R1', 'Wśród $n$ osób są Ania i jej dwaj znajomi. Wszystkie te $n$ osób ustawiamy w kolejkę jedna za drugą. Liczba wszystkich takich ustawień jest $12$ razy większa od liczby wszystkich takich ustawień tych $n$ osób w kolejkę, w których Ania i jej dwaj znajomi zajmują trzy kolejne miejsca (w dowolnej kolejności).\n\n**Oblicz $n$.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $n=9$.'}, {'pkt': 2, 'kryterium': 'Równanie z niewiadomą $n$, np. $n!=12\\cdot(n-2)!\\cdot3!$.'},
           {'pkt': 1, 'kryterium': 'Liczba wszystkich ustawień $n!$ albo liczba $n-2$ sposobów wyboru trzech kolejnych miejsc, albo potraktowanie trójki znajomych jak jednej osoby i liczba ustawień $(n-2)!$.'}],
  odpowiedz='$n=9$', hint=['Potraktuj Anię i jej znajomych jak jeden blok. Ile „osób” ustawiasz wtedy w kolejce?', 'W samym bloku trzy osoby można ustawić na $3!$ sposobów. Porównaj $n!$ z $12\\cdot(n-2)!\\cdot3!$.'],
  rozwiazanie='$n!=12\\cdot(n-2)!\\cdot3!$. Po podzieleniu przez $(n-2)!$: $n(n-1)=72$, $n^2-n-72=0$, $(n-9)(n+8)=0$. Ponieważ $n\\ge3$, mamy $n=9$.')

t('3', 'otwarte', 3, 'II', 'XII.R2', 'Prawdopodobieństwo wystąpienia awarii sieci ciepłowniczej na pewnym osiedlu mieszkaniowym w godzinach porannych pojedynczego dnia jest równe $0{,}1$.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że w okresie siedmiu dni wystąpią co najwyżej dwa takie dni, w których nastąpi awaria tej sieci na tym osiedlu w godzinach porannych. Wynik podaj w ułamku dziesiętnym w zaokrągleniu do części setnych.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $0{,}97$.'}, {'pkt': 2, 'kryterium': 'Zapisanie prawdopodobieństwa jako sumy trzech składników ze wzoru Bernoullego dla $k=0$, $k=1$, $k=2$.'},
           {'pkt': 1, 'kryterium': 'Ustalenie danych schematu Bernoullego: $n=7$, $k\\le2$, $p=\\frac1{10}$, $q=\\frac9{10}$.'}],
  uwagi=['Trzy poprawne prawdopodobieństwa, z których nie wynika, że trzeba je dodać: co najwyżej $1$ pkt.'], odpowiedz='$P(A)\\approx0{,}97$',
  hint=['To schemat Bernoullego: siedem prób, a sukcesem jest awaria danego dnia.', '„Co najwyżej dwa” oznacza zero, jeden albo dwa dni z awarią. Dodaj trzy prawdopodobieństwa.'],
  rozwiazanie='$n=7$, $p=0{,}1$, $q=0{,}9$. $P(A)=0{,}9^7+7\\cdot0{,}1\\cdot0{,}9^6+21\\cdot0{,}1^2\\cdot0{,}9^5=0{,}9^5(0{,}81+0{,}63+0{,}21)=1{,}65\\cdot0{,}59049\\approx0{,}97$.')

t('4', 'otwarte', 3, 'II', 'XIII.R3 XIII.R4 III.R2', 'Funkcja $f$ jest określona wzorem $f(x)=2x^3-4x^2+9x$ dla każdego $x\\in\\mathbb R$. Punkt $P=(x_0,18)$ należy do wykresu funkcji $f$.\n\n**Oblicz $x_0$ oraz wyznacz równanie stycznej do wykresu funkcji $f$ w punkcie $P$.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $x_0=2$ oraz $y=17x-16$.'}, {'pkt': 2, 'kryterium': 'Obliczenie $x_0=2$ i wyznaczenie pochodnej $f\'(x)=6x^2-8x+9$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $x_0=2$ albo wyznaczenie pochodnej.'}],
  odpowiedz='$x_0=2$, $y=17x-16$', hint=['Rozwiąż równanie $f(x_0)=18$. Po przeniesieniu wszystkiego na jedną stronę pogrupuj wyrazy.', 'Współczynnik kierunkowy stycznej to $f\'(x_0)$. Styczna przechodzi przez punkt $(x_0,18)$.'],
  rozwiazanie='$2x_0^3-4x_0^2+9x_0-18=0$, $(x_0-2)(2x_0^2+9)=0$, a $2x_0^2+9\\gt0$, więc $x_0=2$. $f\'(x)=6x^2-8x+9$, $f\'(2)=17$. $18=17\\cdot2+b$, $b=-16$. Styczna: $y=17x-16$.')

t('5', 'otwarte', 3, 'IV', 'III.R6 III.R2', '**Wykaż, że dla każdej liczby rzeczywistej dodatniej $a$ prawdziwa jest nierówność**\n$$a^2+\\frac{16}a\\ge12.$$',
  schemat=[{'pkt': 3, 'kryterium': 'Pełny dowód: postać $(a-2)^2(a+4)\\ge0$ (albo równoważna) i uzasadnienie jej prawdziwości z powołaniem się na założenie $a\\gt0$; albo zastosowanie nierówności między średnimi doprowadzone do tezy; albo wykazanie, że $f(a)=a^2+\\frac{16}a$ ma dla $a=2$ wartość najmniejszą równą $12$.'},
           {'pkt': 2, 'kryterium': 'Postać $(a-2)^2(a+4)\\ge0$ albo $\\frac{(a-2)^2(a+4)}a\\ge0$; albo nierówność między średnimi dla dodatnich liczb $a^2$, $\\frac8a$, $\\frac8a$; albo uzasadnienie, że funkcja $f$ osiąga wartość najmniejszą dla $a=2$.'},
           {'pkt': 1, 'kryterium': 'Istotny postęp, np. nierówność równoważna $a^3-12a+16\\ge0$ (z powołaniem się na $a\\gt0$) albo pochodna $f\'(a)=2a-\\frac{16}{a^2}$ i jej miejsce zerowe.'}],
  odpowiedz='dowód', hint=['Pomnóż obie strony przez $a$. Dlaczego zwrot nierówności się nie zmieni?', 'Wielomian $a^3-12a+16$ ma pierwiastek $2$. Rozłóż go na czynniki.'],
  rozwiazanie='$a\\gt0$, więc nierówność jest równoważna nierówności $a^3-12a+16\\ge0$. Ponieważ $a^3-12a+16=(a-2)(a^2+2a-8)=(a-2)^2(a+4)$, a dla $a\\gt0$ mamy $(a-2)^2\\ge0$ i $a+4\\gt0$, iloczyn jest nieujemny. Nierówność jest prawdziwa.')

t('6', 'otwarte', 3, 'IV', 'VIII.11 VIII.5', 'Dany jest okrąg $\\mathcal{O}$. Przez punkt $A$ poprowadzono dwie proste, które są styczne do tego okręgu w punktach – odpowiednio – $P$ oraz $Q$. Przez punkt $B$ leżący na odcinku $AP$ poprowadzono styczną do tego okręgu w punkcie $D$, która przecięła odcinek $AQ$ w punkcie $C$ (zobacz rysunek).\n\n**Wykaż, że jeżeli $|AQ|=5\\cdot|BP|$ oraz $|CD|=2\\cdot|BD|$, to trójkąt $ABC$ jest równoramienny.**', rysunek=fig6(),
  schemat=[{'pkt': 3, 'kryterium': 'Pełny dowód: uzasadnienie, że $|AC|=|BC|$.'}, {'pkt': 2, 'kryterium': 'Wyrażenie długości odcinków $AP$, $AQ$, $BD$, $CD$, $CQ$ za pomocą tej samej zmiennej, np. $5x$, $5x$, $x$, $2x$, $2x$.'},
           {'pkt': 1, 'kryterium': 'Równość wynikająca z twierdzenia o odcinkach stycznych: $|BD|=|BP|$ albo $|AP|=|AQ|$, albo $|CQ|=|CD|$.'}],
  odpowiedz='dowód', hint=['Odcinki stycznych poprowadzonych do okręgu z jednego punktu są równe. Zastosuj to do punktów $A$, $B$ i $C$.', 'Oznacz $|BP|=x$ i wyraź za pomocą $x$ długości $AC$ oraz $BC$.'],
  rozwiazanie='Niech $|BP|=x$. Z twierdzenia o odcinkach stycznych $|BD|=|BP|=x$, a z założenia $|CD|=2x$, więc $|CQ|=|CD|=2x$. $|AQ|=5x$, więc $|AC|=5x-2x=3x$. $|BC|=|BD|+|DC|=x+2x=3x$. Zatem $|AC|=|BC|$ i trójkąt $ABC$ jest równoramienny.')

t('7', 'otwarte', 4, 'III', 'VI.R2 III.R4 III.R6', 'Dany jest nieskończony szereg geometryczny\n$$\\begin{aligned}2x&-\\frac{6x}{x-1}+\\frac{18x}{(x-1)^2}\\\\&-\\frac{54x}{(x-1)^3}+\\ldots\\end{aligned}$$\n**Wyznacz wszystkie wartości zmiennej $x$ (różnej od $0$ i od $1$), dla których suma tego szeregu istnieje i jest równa $\\dfrac{15}2$.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Zbiór wartości $x$, dla których suma istnieje: $(-\\infty,-2)\\cup(4,+\\infty)$, oraz wynik $x=6$.'},
           {'pkt': 3, 'kryterium': 'Wyznaczenie zbioru $(-\\infty,-2)\\cup(4,+\\infty)$ i zapisanie równania na sumę; albo zapisanie warunku $|q|\\lt1$ i rozwiązanie równania: $x=-\\frac54$, $x=6$.'},
           {'pkt': 2, 'kryterium': 'Wyznaczenie zbioru $(-\\infty,-2)\\cup(4,+\\infty)$ albo zapisanie warunku $|q|\\lt1$ i równania $\\frac{2x}{1+\\frac3{x-1}}=\\frac{15}2$.'}, {'pkt': 1, 'kryterium': 'Zapisanie ilorazu $q=-\\frac3{x-1}$.'}],
  uwagi=['Rozwiązanie równania i sprawdzenie ilorazu dla każdej z otrzymanych liczb: $4$ pkt.', 'Rozwiązanie bez rozważenia warunku $|q|\\lt1$: co najwyżej $2$ pkt.'], odpowiedz='$x=6$',
  hint=['Wyznacz iloraz szeregu. Dla jakich ilorazów suma istnieje?', '$|q|\\lt1$ oznacza $|x-1|\\gt3$. Suma to $\\frac{2x}{1-q}$.'],
  rozwiazanie='$q=-\\frac3{x-1}$. Suma istnieje, gdy $|x-1|\\gt3$, czyli $x\\in(-\\infty,-2)\\cup(4,+\\infty)$. $S=\\frac{2x}{1+\\frac3{x-1}}=\\frac{2x(x-1)}{x+2}=\\frac{15}2$, stąd $4x^2-19x-30=0$, $\\Delta=841$, $x=-\\frac54$ lub $x=6$. Warunek spełnia tylko $x=6$.')

t('8', 'otwarte', 4, 'III', 'VII.R6 VII.R5', '**Rozwiąż równanie**\n$$\\sin(5x)+\\cos x=0$$\n**w zbiorze $\\left[-\\dfrac\\pi2,\\dfrac\\pi2\\right]$.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $-\\frac{5\\pi}{12}$, $-\\frac\\pi8$, $-\\frac\\pi{12}$, $\\frac\\pi4$, $\\frac{3\\pi}8$.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie w zbiorze liczb rzeczywistych: $x=-\\frac\\pi8+\\frac{k\\pi}2$ lub $x=\\frac\\pi4+\\frac{k\\pi}3$, albo rozwiązanie jednego z równań alternatywy w podanym przedziale.'},
           {'pkt': 2, 'kryterium': 'Równość sinusów albo cosinusów, np. $\\sin(5x)=\\sin\\left(x-\\frac\\pi2\\right)$, albo iloczyn równy zeru otrzymany ze wzoru na sumę sinusów.'},
           {'pkt': 1, 'kryterium': 'Przekształcenie do równania z jedną funkcją trygonometryczną, np. $\\sin(5x)+\\sin\\left(\\frac\\pi2-x\\right)=0$.'}],
  odpowiedz='$-\\frac{5\\pi}{12}$, $-\\frac\\pi8$, $-\\frac\\pi{12}$, $\\frac\\pi4$, $\\frac{3\\pi}8$',
  hint=['Zamień $-\\cos x$ na sinus: $-\\cos x=\\sin\\left(x-\\frac\\pi2\\right)$.', 'Jeśli $\\sin\\alpha=\\sin\\beta$, to $\\alpha=\\beta+2k\\pi$ lub $\\alpha=\\pi-\\beta+2k\\pi$. Potem wybierz rozwiązania z przedziału.'],
  rozwiazanie='$\\sin5x=-\\cos x=\\sin\\left(x-\\frac\\pi2\\right)$. Zatem $5x=x-\\frac\\pi2+2k\\pi$, czyli $x=-\\frac\\pi8+\\frac{k\\pi}2$, lub $5x=\\frac{3\\pi}2-x+2k\\pi$, czyli $x=\\frac\\pi4+\\frac{k\\pi}3$. W przedziale leżą: $-\\frac\\pi8$, $\\frac{3\\pi}8$ oraz $-\\frac{5\\pi}{12}$, $-\\frac\\pi{12}$, $\\frac\\pi4$.')

t('9', 'otwarte', 4, 'III', 'IX.4 VIII.5 VIII.8', 'W okrąg o równaniu $(x-1)^2+(y-2)^2=25$ wpisano trójkąt $ABC$. Bok $AB$ tego trójkąta jest zawarty w prostej o równaniu $4x-3y+2=0$. Wysokość $CD$ tego trójkąta dzieli bok $AB$ tak, że $|AD|=4\\cdot|DB|$.\n\n**Oblicz pole trójkąta $ABC$.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wynik: $P=20$.'}, {'pkt': 3, 'kryterium': 'Wysokość $|CD|=4$ albo współrzędne wierzchołka $C$: $(6,2)$ lub $\\left(-\\frac25,\\frac{34}5\\right)$.'},
           {'pkt': 2, 'kryterium': 'Długości $|AD|=8$ i $|DB|=2$ albo współrzędne punktu $D$.'}, {'pkt': 1, 'kryterium': 'Zapisanie, że $AB$ jest średnicą okręgu (albo że środek $(1,2)$ leży na prostej $AB$), albo współrzędne punktów $A$ i $B$.'}],
  uwagi=['Błąd merytoryczny albo błędnie odgadnięte długości odcinków $AD$ i $DB$: co najwyżej $2$ pkt.'], odpowiedz='$P=20$',
  hint=['Sprawdź, czy środek okręgu leży na prostej $4x-3y+2=0$. Czym jest wtedy bok $AB$?', 'Kąt $ACB$ jest prosty, więc $|CD|^2=|AD|\\cdot|DB|$.'],
  rozwiazanie='Środek $(1,2)$ spełnia równanie prostej: $4-6+2=0$, więc $AB$ jest średnicą i $|AB|=10$. Stąd $|AD|=8$, $|DB|=2$. Kąt $ACB$ jest prosty, więc $|CD|^2=8\\cdot2=16$, $|CD|=4$. $P=\\frac12\\cdot10\\cdot4=20$.')

t('10', 'otwarte', 5, 'III', 'III.R5 III.R3 III.R6', '**Wyznacz wszystkie wartości parametru $m$, dla których równanie**\n$$mx^2-(m+1)x-2m+3=0$$\n**ma dokładnie dwa różne rozwiązania rzeczywiste $x_1$ oraz $x_2$, spełniające warunki:**\n$$x_1\\ne0,\\;\\;x_2\\ne0\\;\\text{ oraz }\\;\\frac1{x_1^2}+\\frac1{x_2^2}\\lt1.$$\n' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Pełne rozwiązanie: $m\\in(-4-2\\sqrt6,0)\\cup\\left(0,\\frac19\\right)$.'},
           {'pkt': 4, 'kryterium': 'Etap I i pełny etap II bez poprawnej części wspólnej.'},
           {'pkt': 3, 'kryterium': 'Suma punktów za etapy równa $3$, np. rozwiązanie nierówności z etapu II: $m\\in(-4-2\\sqrt6,0)\\cup(0,-4+2\\sqrt6)$.'},
           {'pkt': 2, 'kryterium': 'Suma punktów za etapy równa $2$, np. nierówność z jedną niewiadomą $m$ z etapu II.'},
           {'pkt': 1, 'kryterium': 'Etap I: $\\Delta\\gt0$ dla $m\\in\\left(-\\infty,\\frac19\\right)\\cup(1,+\\infty)$ ($1$ pkt); albo początek etapu II: zapis $\\frac{(x_1+x_2)^2-2x_1x_2}{(x_1x_2)^2}\\lt1$ ($1$ pkt).'}],
  uwagi=['Etap I (warunek $\\Delta\\gt0$): $1$ pkt. Etap II (nierówność z odwrotnościami): $3$ pkt. Etap III (część wspólna): $1$ pkt.', 'Warunek $\\Delta\\ge0$ zamiast $\\Delta\\gt0$: $0$ pkt za etap I.', 'Brak warunku $m\\ne0$ albo $m\\ne\\frac32$: co najwyżej $4$ pkt.'],
  odpowiedz='$m\\in(-4-2\\sqrt6,0)\\cup\\left(0,\\frac19\\right)$',
  hint=['Dwa różne rozwiązania: $m\\ne0$ i $\\Delta\\gt0$. Rozwiązania różne od zera: iloczyn $x_1x_2$ jest różny od zera.', '$\\frac1{x_1^2}+\\frac1{x_2^2}=\\frac{(x_1+x_2)^2-2x_1x_2}{(x_1x_2)^2}$. Teraz skorzystaj ze wzorów Viète’a.'],
  rozwiazanie='$m\\ne0$, $\\Delta=(m+1)^2-4m(3-2m)=9m^2-10m+1\\gt0$, więc $m\\in\\left(-\\infty,\\frac19\\right)\\cup(1,+\\infty)$. $x_1x_2=\\frac{3-2m}m\\ne0$, więc $m\\ne\\frac32$. Warunek: $\\frac{5m^2-4m+1}{(3-2m)^2}\\lt1$, czyli $m^2+8m-8\\lt0$, $m\\in(-4-2\\sqrt6,-4+2\\sqrt6)$. Ponieważ $\\frac19\\lt-4+2\\sqrt6\\lt1$, część wspólna to $(-4-2\\sqrt6,0)\\cup\\left(0,\\frac19\\right)$.')

t('11', 'otwarte', 5, 'III', 'VI.7 III.R2', 'Ciąg $(a,b,c)$ jest trzywyrazowym ciągiem geometrycznym o wyrazach dodatnich. Ciąg $(2a,2b,c+1)$ jest trzywyrazowym ciągiem arytmetycznym. Ponadto spełniony jest warunek $c-b=6$.\n\n**Oblicz $a$, $b$ oraz $c$.** ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $a=1$, $b=3$, $c=9$.'}, {'pkt': 4, 'kryterium': 'Rozwiązanie równania z jedną niewiadomą, np. $a=1$ oraz $a=-\\frac{49}2$ albo $q=3$ oraz $q=\\frac47$.'},
           {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą, np. $\\left(\\frac23a+\\frac73\\right)^2=a\\left(\\frac23a+\\frac{25}3\\right)$.'},
           {'pkt': 2, 'kryterium': 'Układ warunków prowadzący do rozwiązania, np. $b^2=ac$, $2b=\\frac{2a+c+1}2$, $c-b=6$.'}, {'pkt': 1, 'kryterium': 'Zapisanie równania z własności jednego z ciągów: $2b=\\frac{2a+c+1}2$ albo $b^2=ac$.'}],
  odpowiedz='$a=1$, $b=3$, $c=9$', hint=['Zapisz dwa warunki: $b^2=ac$ oraz $2\\cdot2b=2a+(c+1)$.', 'Podstaw $c=b+6$ do drugiego warunku i wyraź $b$ oraz $c$ za pomocą $a$.'],
  rozwiazanie='$c=b+6$, $4b=2a+b+7$, więc $b=\\frac{2a+7}3$, $c=\\frac{2a+25}3$. Z $b^2=ac$: $(2a+7)^2=3a(2a+25)$, $2a^2+47a-49=0$, $a=1$ lub $a=-\\frac{49}2$. Wyrazy są dodatnie, więc $a=1$, $b=3$, $c=9$.')

t('12', 'otwarte', 5, 'IV', 'VIII.R1 VIII.8 VII.3', 'Czworokąt wypukły $ABCD$ jest wpisany w okrąg o promieniu $4$. Kąty $BAD$ i $BCD$ są proste (zobacz rysunek). Przekątne $AC$ i $BD$ tego czworokąta przecinają się w punkcie $E$ tak, że $|BE|=3\\cdot|DE|$ oraz $|BD|=2\\cdot|AE|$.\n\n**Oblicz długości boków czworokąta $ABCD$.** ' + Z, rysunek=fig12(),
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $|AB|=2\\sqrt{10}$, $|BC|=3\\sqrt6$, $|CD|=\\sqrt{10}$, $|AD|=2\\sqrt6$.'},
           {'pkt': 4, 'kryterium': 'Obliczenie $|AB|=2\\sqrt{10}$ i $|AD|=2\\sqrt6$ oraz długości $|CE|=3$ albo skali podobieństwa $\\frac12$ trójkątów $DEC$ i $AEB$.'}, {'pkt': 3, 'kryterium': 'Obliczenie $|AB|=2\\sqrt{10}$ i $|AD|=2\\sqrt6$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie wysokości $\\sqrt{15}$ trójkąta $ASE$ ($S$ – środek okręgu) albo $|CE|=3$, albo skali podobieństwa $\\frac12$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $|DE|=2$, $|BE|=6$, $|AE|=4$ albo zapisanie podobieństwa trójkątów $DEC$ i $AEB$, albo równości $|AE|\\cdot|CE|=|BE|\\cdot|DE|$.'}],
  odpowiedz='$|AB|=2\\sqrt{10}$, $|BC|=3\\sqrt6$, $|CD|=\\sqrt{10}$, $|AD|=2\\sqrt6$',
  hint=['Kąt $BAD$ jest prosty i wpisany w okrąg. Czym jest odcinek $BD$?', 'Niech $S$ będzie środkiem okręgu. W trójkącie $ASE$ znasz wszystkie boki: $4$, $4$ i $2$. Boki $BC$ i $CD$ znajdziesz z podobieństwa trójkątów.'],
  rozwiazanie='$BD$ jest średnicą, $|BD|=8$, więc $|DE|=2$, $|BE|=6$, $|AE|=4$. Niech $S$ – środek okręgu: $|SE|=2$, $|SA|=|AE|=4$. Wysokość $AP$ trójkąta $ASE$: $\\sqrt{16-1}=\\sqrt{15}$, a $|DP|=3$, $|PB|=5$. $|AD|=\\sqrt{9+15}=2\\sqrt6$, $|AB|=\\sqrt{25+15}=2\\sqrt{10}$. $\\triangle DEC\\sim\\triangle AEB$ w skali $\\frac24=\\frac12$: $|CD|=\\sqrt{10}$. $|BC|=\\sqrt{64-10}=3\\sqrt6$.')

t('13', 'otwarte', 6, 'III', 'XIII.R6 XIII.R5 XIII.R4 X.5', 'Rozważamy wszystkie graniastosłupy prawidłowe czworokątne $ABCDEFGH$, w których odcinek łączący punkt $O$ przecięcia przekątnych $AC$ i $BD$ podstawy $ABCD$ z dowolnym wierzchołkiem podstawy $EFGH$ ma długość $d$ (zobacz rysunek).\n\n**a) Wyznacz zależność objętości $V$ graniastosłupa od jego wysokości $h$ i podaj dziedzinę funkcji $V(h)$.**\n\n**b) Wyznacz wysokość tego z rozważanych graniastosłupów, którego objętość jest największa.**\n\n' + Z, rysunek=fig13(),
  schemat=[{'pkt': 6, 'kryterium': 'Wzór $V(h)=2(d^2-h^2)h$, dziedzina $(0,d)$ i wysokość $h=\\frac{\\sqrt3}3d$ wraz z uzasadnieniem, że objętość jest wtedy największa.'},
           {'pkt': 5, 'kryterium': 'Obliczenie miejsca zerowego pochodnej: $h=\\frac{\\sqrt3}3d$.'}, {'pkt': 4, 'kryterium': 'Wyznaczenie pochodnej, np. $V\'(h)=2(d^2-3h^2)$.'}, {'pkt': 3, 'kryterium': 'Podanie dziedziny $(0,d)$.'},
           {'pkt': 2, 'kryterium': 'Wzór $V(h)=2(d^2-h^2)\\cdot h$.'}, {'pkt': 1, 'kryterium': 'Długość krawędzi podstawy: $a=\\sqrt2\\cdot\\sqrt{d^2-h^2}$.'}],
  odpowiedz='a) $V(h)=2(d^2-h^2)h$ dla $h\\in(0,d)$; b) $h=\\frac{\\sqrt3}3d$',
  hint=['Zastosuj twierdzenie Pitagorasa w trójkącie $ODH$. Odcinek $OD$ jest połową przekątnej podstawy.', 'Pole kwadratu o przekątnej $p$ to $\\frac12p^2$. Potem oblicz pochodną funkcji $V(h)=2d^2h-2h^3$. Liczba $d$ jest tu stałą.'],
  rozwiazanie='a) $|OD|^2=d^2-h^2$, przekątna podstawy to $2|OD|$, więc pole podstawy: $\\frac12\\cdot4(d^2-h^2)=2(d^2-h^2)$. $V(h)=2(d^2-h^2)h$, $h\\in(0,d)$. b) $V\'(h)=2(d^2-3h^2)=0$ dla $h=\\frac{\\sqrt3}3d\\in(0,d)$. $V\'\\gt0$ w $\\left(0,\\frac{\\sqrt3}3d\\right)$ i $V\'\\lt0$ w $\\left(\\frac{\\sqrt3}3d,d\\right)$, więc dla $h=\\frac{\\sqrt3}3d$ objętość jest największa.')

# ---------- kontrola rachunków ----------
near = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
assert near(4 ** math.log2(45) - math.log(2023, 3) / math.log(2023, 9), 2023)
assert [n for n in range(3, 60) if math.factorial(n) == 12 * math.factorial(n - 2) * 6] == [9]
P3 = sum(math.comb(7, k) * Fr(1, 10) ** k * Fr(9, 10) ** (7 - k) for k in range(3)); assert P3 == Fr(9743085, 10 ** 7) and round(float(P3), 2) == .97 and near(1.65 * .59049, float(P3))
f = lambda x: 2 * x ** 3 - 4 * x * x + 9 * x; assert f(2) == 18 == 17 * 2 - 16 and 6 * 4 - 16 + 9 == 17
for a in (Fr(1, 7), Fr(2), Fr(9)): assert a ** 3 - 12 * a + 16 == (a - 2) ** 2 * (a + 4) == a * (a * a + 16 / a - 12)
# zad. 6: rysunek ma |AP| = |AQ| = 5, |BP| = |BD| = 1, |CD| = |CQ| = 2; prosta BC styczna do okręgu
C6 = (2, 5 ** .5); assert near(math.hypot(*C6), 3) and near(math.dist(C6, (4, 0)), 3) and near(abs(5 ** .5 * (5 - 4) + 2 * 5 ** .5) / 3, 5 ** .5)
S7 = lambda x: 2 * x / (1 + 3 / (x - 1)); assert near(S7(6), 7.5) and near(S7(-5 / 4), 7.5) and 3 / 5 < 1 < 3 / abs(-5 / 4 - 1) and 19 ** 2 + 480 == 29 ** 2
R8 = sorted([-math.pi / 8, 3 * math.pi / 8, -5 * math.pi / 12, -math.pi / 12, math.pi / 4]); g8 = lambda x: math.sin(5 * x) + math.cos(x)
assert all(near(g8(x), 0) for x in R8); N = 20001; xs = [-math.pi / 2 + (i + .37) * math.pi / N for i in range(N)]
zn = sum(g8(a) * g8(b) < 0 for a, b in zip(xs, xs[1:])); assert zn in (4, 5, 6), zn
assert 4 * 1 - 3 * 2 + 2 == 0 and near(math.dist((6, 2), (1, 2)), 5) and near(abs(4 * 6 - 3 * 2 + 2) / 5, 4) and near(math.dist((14 / 5, 22 / 5), (4, 6)), 2)
def war10(m):
    D = (m + 1) ** 2 - 4 * m * (3 - 2 * m)
    if abs(m) < 1e-12 or D <= 1e-12 or abs(3 - 2 * m) < 1e-12: return False
    r = [(m + 1 + e * D ** .5) / (2 * m) for e in (-1, 1)]; return 1 / r[0] ** 2 + 1 / r[1] ** 2 < 1
for i in range(-2000, 800):
    m = i / 100 + .0013; assert war10(m) == (-4 - 2 * 6 ** .5 < m < 0 or 0 < m < 1 / 9), m
a, b, c = 1, 3, 9; assert b * b == a * c and 4 * b == 2 * a + c + 1 and c - b == 6 and 2 * Fr(-49, 2) ** 2 + 47 * Fr(-49, 2) - 49 == 0
D12 = lambda p, q: math.dist(V12[p], V12[q])
assert all(near(math.hypot(*V12[p]), 4) for p in 'ABCD') and [near(D12(*k), v) for k, v in (('AB', 2 * 10 ** .5), ('BC', 3 * 6 ** .5), ('CD', 10 ** .5), ('AD', 2 * 6 ** .5), ('AE', 4), ('CE', 3))] == [True] * 6
V13 = lambda h: 2 * (1 - h * h) * h; assert near(max((V13(i / 3000), i / 3000) for i in range(1, 3000))[1], 1732 / 3000) and near(V13(3 ** -.5), 4 * 3 ** .5 / 9)
assert sum(z['pkt'] for z in A.T) == 50

A.zapisz()
