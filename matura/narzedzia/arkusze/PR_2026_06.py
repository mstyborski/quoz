#!/usr/bin/env python3
"""Arkusz PR czerwiec 2026 (termin dodatkowy, formuła 2023) → matura/data/arkusze/PR-2026-06.json.
Treść i zasady oceniania: CKE (MMAP-R0-100-2606, 3 czerwca 2026 r.). Podpowiedzi i rozwiązania skrócone: Q Matura.
Łatwości CKE nie są publikowane dla terminu dodatkowego – szacunek dopisuje narzedzia/latwosc.py."""
import math
from wspolne import Arkusz
from rysunki import Svg

A = Arkusz('PR-2026-06', 'Matura PR, czerwiec 2026', 'CKE, egzamin maturalny z matematyki, poziom rozszerzony, czerwiec 2026 (termin dodatkowy), zad. ', poziom='PR', kolejnosc=6.2)
t = A.task
DOW = 'Zapisz obliczenia.'


def fig5():
    s = Svg(280, 240); A_, B, C = (30, 210), (250, 210), (140, 25); D = (140, 210)
    # prosta p ⊥ BC przez K na CD; L na BC
    bc = (B[0] - C[0], B[1] - C[1]); n = math.hypot(*bc); u = (bc[0] / n, bc[1] / n)
    K = (140, 150); tl = (K[0] - C[0]) * u[0] + (K[1] - C[1]) * u[1]; L = (C[0] + tl * u[0], C[1] + tl * u[1])
    s.poly([A_, B, C]); s.line(C, D, dash=True); s.line(A_, K, w=1); s.line(D, L, w=1); s.line(K, L)
    far = (K[0] - 1.5 * (L[0] - K[0]), K[1] - 1.5 * (L[1] - K[1])); s.line(K, far, w=1)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B, 'B', 10, 14), (C, 'C', 0, -8), (D, 'D', 0, 16), (K, 'K', 12, 4), (L, 'L', 12, 0), (far, 'p', -8, -4)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


def fig12():
    s = Svg(300, 260)
    A_, B, C, D, S = (40, 215), (200, 215), (260, 160), (100, 160), (150, 25)
    K, L = ((A_[0] + D[0]) / 2, (A_[1] + D[1]) / 2), ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    M = (C[0] + .25 * (S[0] - C[0]), C[1] + .25 * (S[1] - C[1])); N = (D[0] + .25 * (S[0] - D[0]), D[1] + .25 * (S[1] - D[1]))
    s.poly([A_, B, C], close=False); s.line(A_, D, dash=True); s.line(D, C, dash=True)
    for p in (A_, B, C): s.line(p, S)
    s.line(D, S, dash=True); s.poly([K, L, M, N], fill='#e6e6e6', dash=False)
    for p in (A_, B): s.line(p, S)  # krawędzie przednie nad przekrojem
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B, 'B', 8, 14), (C, 'C', 12, 4), (D, 'D', -12, 0), (S, 'S', 0, -8), (K, 'K', -12, 2), (L, 'L', 12, 6), (M, 'M', 12, 0), (N, 'N', -12, -2)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


t('1', 'otwarte', 2, 'III', 'I.9 I.R',
  'Dane są liczby rzeczywiste $a$ oraz $b$:\n$$a=16^{\\frac12\\log_4 36-2\\log_4 3},\\qquad b=\\log_2 9\\cdot\\log_3 5\\cdot\\log_5 8 .$$\n**Oblicz wartość ilorazu** $\\dfrac{a}{2b}$. Wynik zapisz w postaci $3^k$, gdzie $k\\in\\mathbb Z$. ' + DOW,
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $3^{-3}$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $a=\\frac{36}{81}$ (wzory na logarytm potęgi i różnicę logarytmów) albo obliczenie $b=6$ (zamiana podstawy logarytmu).'}],
  odpowiedz='$3^{-3}$', hint=['$16^{x}=4^{2x}$, więc $a=4^{\\log_4 36-4\\log_4 3}=4^{\\log_4\\frac{36}{81}}$.', 'Zamień podstawy w $b$ na $3$: $\\log_2 9=\\frac{2}{\\log_3 2}$, $\\log_5 8=\\frac{\\log_3 8}{\\log_3 5}$.'],
  rozwiazanie='$a=4^{\\log_4\\frac{36}{81}}=\\frac{4}{9}$, $b=\\frac{2}{\\log_3 2}\\cdot3\\log_3 2=6$, $\\frac{a}{2b}=\\frac{4}{9}:12=\\frac{1}{27}=3^{-3}$.')

t('2', 'otwarte', 3, 'IV', 'XI.R1',
  'Rozważamy wszystkie dziewięciocyfrowe kody, które spełniają jednocześnie następujące warunki:\n\n- na pierwszym miejscu kodu znajduje się cyfra $2$,\n- cyfra $4$ występuje w kodzie dokładnie trzy razy,\n- cyfra $8$ występuje dokładnie dwa razy,\n- pozostałe cyfry kodu są parami różnymi liczbami nieparzystymi.\n\n**Oblicz liczbę wszystkich takich kodów.** ' + DOW,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $33\\,600$.'},
           {'pkt': 2, 'kryterium': 'Zapis liczby kodów, np. $\\binom83\\cdot\\binom52\\cdot5\\cdot4\\cdot3$.'},
           {'pkt': 1, 'kryterium': 'Liczba ustawień czwórek i ósemek: $\\binom83$ oraz $\\binom52$ albo liczba ustawień cyfr nieparzystych: $\\binom83\\cdot5\\cdot4\\cdot3$.'}],
  odpowiedz='$33\\,600$', hint=['Pierwsza pozycja jest zajęta przez $2$; zostaje $8$ pozycji: $3$ czwórki, $2$ ósemki, $3$ różne cyfry nieparzyste.', 'Wybierz miejsca dla czwórek ($\\binom83$), potem dla ósemek ($\\binom52$), a pozostałe trzy obsadź wariacją $5\\cdot4\\cdot3$.'],
  rozwiazanie='$\\binom83\\cdot\\binom52\\cdot5\\cdot4\\cdot3=56\\cdot10\\cdot60=33\\,600$.')

t('3', 'otwarte', 3, 'III', 'XIII.R4',
  'Funkcja $f$ jest określona wzorem $f(x)=\\dfrac{ax^2+x}{x-1}$ dla każdej liczby rzeczywistej $x\\ne1$.\n\n**Wyznacz wszystkie wartości $a$, dla których pochodna funkcji $f$ w punkcie $x=a$ jest równa $\\left(-\\frac12a\\right)$.** ' + DOW,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $a=2$.'},
           {'pkt': 2, 'kryterium': 'Równanie z niewiadomą $a$, np. $\\frac{(2a^2+1)(a-1)-(a^3+a)}{(a-1)^2}=-\\frac12a$.'},
           {'pkt': 1, 'kryterium': 'Pochodna: $f\'(x)=\\frac{(2ax+1)(x-1)-(ax^2+x)}{(x-1)^2}$.'}],
  odpowiedz='$a=2$', hint=['Pochodna ilorazu: $f\'(x)=\\frac{ax^2-2ax-1}{(x-1)^2}$.', 'Podstaw $x=a$, pomnóż przez $2(a-1)^2$ i rozłóż wielomian $3a^3-6a^2+a-2$ przez grupowanie.'],
  rozwiazanie='$\\frac{a^3-2a^2-1}{(a-1)^2}=-\\frac a2\\iff3a^3-6a^2+a-2=0\\iff(3a^2+1)(a-2)=0$, $a\\ne1$, więc $a=2$.')

t('4', 'otwarte', 3, 'IV', 'II.1',
  '**Wykaż, że** dla każdej liczby rzeczywistej $x$ i dla każdej liczby rzeczywistej $y$ prawdziwa jest nierówność\n$$xy+x+y\\le x^2+y^2+1 .$$',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawne przekształcenia i pełne rozumowanie.'},
           {'pkt': 2, 'kryterium': 'Postać, z której wynika teza, np. $0\\le(x-y)^2+(x-1)^2+(y-1)^2$, albo analiza znaku wyróżnika $\\Delta=-3(y-1)^2$.'},
           {'pkt': 1, 'kryterium': 'Pomnożenie przez $2$ i postać z co najmniej jednym z kwadratów $(x-y)^2$, $(x-1)^2$, $(y-1)^2$, albo trójmian względem $x$ z wyróżnikiem $\\Delta=-3y^2+6y-3$.'}],
  odpowiedz='dowód', hint=['Pomnóż obie strony przez $2$ i przenieś wszystko na jedną stronę.', 'Szukaj sumy trzech kwadratów: $(x-y)^2+(x-1)^2+(y-1)^2$.'],
  rozwiazanie='$2x^2+2y^2+2-2xy-2x-2y=(x-y)^2+(x-1)^2+(y-1)^2\\ge0$, co kończy dowód.')

t('5', 'otwarte', 3, 'IV', 'VIII.11 VIII.R1',
  'Odcinek $CD$ jest wysokością trójkąta równoramiennego $ABC$, w którym $|AC|=|BC|$. Prosta $p$ jest prostopadła do boku $BC$ i przecina ten bok w punkcie $L$. Ta prosta przecina wysokość $CD$ w punkcie $K$ oraz przecina bok $AC$ w punkcie różnym od $A$.\n\n**Wykaż, że** $|\\sphericalangle CAK|=|\\sphericalangle KDL|$.',
  rysunek=fig5(),
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 2, 'kryterium': '$|\\sphericalangle KAC|=|\\sphericalangle KBC|$ oraz uzasadnienie, że na czworokącie $DBLK$ można opisać okrąg, albo okrąg na $DBLK$ i $|\\sphericalangle KBL|=|\\sphericalangle KDL|$.'},
           {'pkt': 1, 'kryterium': '$|\\sphericalangle KAC|=|\\sphericalangle KBC|$ albo uzasadnienie, że na czworokącie $DBLK$ można opisać okrąg.'}],
  odpowiedz='dowód', hint=['$CD$ jest osią symetrii trójkąta, a $K$ leży na niej: $|\\sphericalangle KAC|=|\\sphericalangle KBC|$.', 'Kąty $KDB$ i $KLB$ są proste, więc na czworokącie $DBLK$ można opisać okrąg; porównaj kąty wpisane oparte na łuku $KL$.'],
  rozwiazanie='Z symetrii $|\\sphericalangle KAC|=|\\sphericalangle KBL|$. Kąty $KDB$ i $BLK$ są proste, więc $DBLK$ jest wpisany w okrąg i kąty $KDL$, $KBL$ są oparte na tym samym łuku. Stąd $|\\sphericalangle CAK|=|\\sphericalangle KBL|=|\\sphericalangle KDL|$.')

t('6', 'otwarte', 4, 'III', 'XII.R1',
  'Chleb sprzedawany w pewnym supermarkecie pochodzi z trzech piekarni: $\\mathcal P_1$, $\\mathcal P_2$, $\\mathcal P_3$. Stosunek liczby bochenków dostarczonych przez piekarnie $\\mathcal P_1$, $\\mathcal P_2$ oraz $\\mathcal P_3$ jest – odpowiednio – równy $2:3:4$. Chleb razowy stanowi $10\\%$ bochenków z piekarni $\\mathcal P_1$, $12\\%$ – z piekarni $\\mathcal P_2$ i $15\\%$ – z piekarni $\\mathcal P_3$.\n\n**Oblicz prawdopodobieństwo zdarzenia polegającego na tym, że bochenek losowo wybrany w tym supermarkecie pochodzi z piekarni $\\mathcal P_1$, jeśli wiadomo, że ten chleb jest razowy.** ' + DOW,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac{5}{29}$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie $P(B)=\\frac{116}{900}$ (prawdopodobieństwo całkowite) albo liczb $0{,}2n$ i $1{,}16n$.'},
           {'pkt': 2, 'kryterium': '$P(A_i)=\\frac29,\\frac39,\\frac49$ oraz $P(B|A_i)=0{,}10;\\ 0{,}12;\\ 0{,}15$.'},
           {'pkt': 1, 'kryterium': 'Prawdopodobieństwa $P(A_1),P(A_2),P(A_3)$ albo $P(B|A_1),P(B|A_2),P(B|A_3)$.'}],
  odpowiedz='$\\frac{5}{29}$', hint=['$P(A_1)=\\frac29$, $P(A_2)=\\frac39$, $P(A_3)=\\frac49$; $B$ – chleb razowy.', 'Prawdopodobieństwo całkowite daje $P(B)$, a wzór Bayesa: $P(A_1|B)=\\frac{P(A_1)P(B|A_1)}{P(B)}$.'],
  rozwiazanie='$P(B)=\\frac29\\cdot0{,}1+\\frac39\\cdot0{,}12+\\frac49\\cdot0{,}15=\\frac{1{,}16}{9}$, $P(A_1|B)=\\frac{0{,}2/9}{1{,}16/9}=\\frac{5}{29}$.')

t('7', 'otwarte', 4, 'III', 'VI.R2',
  'Nieskończony ciąg geometryczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Suma wszystkich wyrazów tego ciągu jest równa $14$. Suma sześcianów wszystkich wyrazów ciągu $(a_n)$ jest równa $392$.\n\n**Wyznacz wzór ogólny na $n$-ty wyraz ciągu $(a_n)$.** ' + DOW,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $a_n=7\\cdot\\left(\\frac12\\right)^{n-1}$.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie równania z jedną niewiadomą $q$ (lub $a_1$).'},
           {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą, np. $\\frac{[14(1-q)]^3}{1-q^3}=392$.'},
           {'pkt': 1, 'kryterium': '$a_1=14(1-q)$ albo układ $\\frac{a_1}{1-q}=14$, $\\frac{a_1^3}{1-q^3}=392$.'}],
  uwagi=['Rozwiązanie oparte na sumie $n$ początkowych wyrazów zamiast sumy szeregu: 0 pkt.'],
  odpowiedz='$a_n=7\\cdot\\left(\\frac12\\right)^{n-1}$', hint=['Sześciany wyrazów tworzą ciąg geometryczny o ilorazie $q^3$; obie sumy istnieją, bo $|q|<1$.', 'Podstaw $a_1=14(1-q)$ i skróć $1-q^3=(1-q)(1+q+q^2)$.'],
  rozwiazanie='$\\frac{14^3(1-q)^3}{1-q^3}=392\\Rightarrow7(1-q)^2=1+q+q^2\\Rightarrow2q^2-5q+2=0$, $q=\\frac12$ ($q=2$ odpada), $a_1=7$.')

t('8', 'otwarte', 4, 'III', 'VI.5 VI.6',
  'Trzywyrazowy ciąg $(x,y,z)$ jest geometryczny. Jeżeli w tym ciągu pomniejszymy trzeci wyraz o $4$, a pozostałe wyrazy pozostawimy bez zmian, to otrzymamy ciąg arytmetyczny. Jeżeli drugi i trzeci wyraz tak otrzymanego ciągu arytmetycznego pomniejszymy o $1$, to otrzymamy nowy ciąg geometryczny.\n\n**Oblicz $x$, $y$ oraz $z$.** ' + DOW,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $(1,3,9)$ oraz $\\left(\\frac19,\\frac79,\\frac{49}{9}\\right)$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie $r=2$ i $r=\\frac23$ albo $q=3$ i $q=7$, albo równanie z jedną niewiadomą $x$ (lub $y$, $z$).'},
           {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą $r$ lub $q$ albo układ dwóch niezależnych równań z dwiema niewiadomymi.'},
           {'pkt': 1, 'kryterium': 'Układ równań wynikający z warunków zadania albo zależność, np. $x=r^2-2r+1$.'}],
  uwagi=['Przyjęcie $y=\\sqrt{xz}$: co najwyżej 3 pkt.', 'Pomylenie ciągu geometrycznego z arytmetycznym: 0 pkt.'],
  odpowiedz='$(1,3,9)$ lub $\\left(\\frac19,\\frac79,\\frac{49}9\\right)$', hint=['Zapisz trzy warunki: $y^2=xz$, $2y=x+z-4$, $(y-1)^2=x(z-5)$.', 'Odejmij pierwsze równanie od trzeciego: $-2y+1=-5x$, czyli $y=\\frac{5x+1}{2}$; potem $z=4x+5$.'],
  rozwiazanie='$y=\\frac{5x+1}2$, $z=4x+5$, $\\left(\\frac{5x+1}2\\right)^2=x(4x+5)\\iff9x^2-10x+1=0$, $x=1$ lub $x=\\frac19$. Oba ciągi spełniają warunki: $(1,3,9)$ i $\\left(\\frac19,\\frac79,\\frac{49}9\\right)$.')

t('9', 'otwarte', 4, 'IV', 'VIII.R1',
  'Pole czworokąta $ABCD$ wpisanego w okrąg jest równe $18$. Boki $AB$ i $BC$ są prostopadłe, a ponadto $|AB|=4$ oraz $|BC|=7$.\n\n**Oblicz obwód tego czworokąta.** ' + DOW,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $20$.'},
           {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą, np. $c^2+\\left(\\frac8c\\right)^2=65$, albo $(c+d)^2=81$.'},
           {'pkt': 2, 'kryterium': 'Układ $\\frac12cd=4$ oraz $c^2+d^2=65$.'},
           {'pkt': 1, 'kryterium': 'Pole trójkąta $ACD$ równe $4$ i zauważenie, że trójkąt $ACD$ jest prostokątny.'}],
  odpowiedz='$20$', hint=['Kąt $ABC$ jest prosty i wpisany, więc $AC$ jest średnicą; kąt $ADC$ też jest prosty.', '$P_{ABC}=14$, więc $P_{ACD}=4$: $cd=8$ i $c^2+d^2=|AC|^2=65$. Policz $(c+d)^2$.'],
  rozwiazanie='$|AC|^2=65$, $cd=8$, $(c+d)^2=65+16=81$, $c+d=9$. Obwód: $4+7+9=20$.')

t('10', 'otwarte', 4, 'IV', 'VII.R6',
  '**Rozwiąż równanie**\n$$\\sin x+\\sin(2x)-\\cos x=\\frac12 .$$\n' + DOW,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x=\\frac\\pi6+2k\\pi$, $x=\\frac{5\\pi}6+2k\\pi$, $x=\\frac{2\\pi}3+2k\\pi$, $x=-\\frac{2\\pi}3+2k\\pi$, $k\\in\\mathbb Z$.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie w $\\mathbb R$ jednego z równań: $\\sin x=\\frac12$ albo $\\cos x=-\\frac12$.'},
           {'pkt': 2, 'kryterium': 'Alternatywa: $\\sin x=\\frac12$ lub $\\cos x=-\\frac12$.'},
           {'pkt': 1, 'kryterium': 'Zastosowanie wzoru na $\\sin2x$: $\\sin x+2\\sin x\\cos x-\\cos x=\\frac12$.'}],
  odpowiedz='$x=\\frac\\pi6+2k\\pi\\ \\vee\\ x=\\frac{5\\pi}6+2k\\pi\\ \\vee\\ x=\\pm\\frac{2\\pi}3+2k\\pi$', hint=['Rozpisz $\\sin2x=2\\sin x\\cos x$ i przenieś $\\frac12$ na lewą stronę.', 'Grupuj: $\\sin x(1+2\\cos x)-\\frac12(1+2\\cos x)=0$.'],
  rozwiazanie='$\\left(\\sin x-\\frac12\\right)(2\\cos x+1)=0$, więc $\\sin x=\\frac12$ albo $\\cos x=-\\frac12$.')

t('11', 'otwarte', 5, 'III', 'III.R3 III.R5',
  '**Wyznacz wszystkie wartości parametru $m$, dla których równanie** $$x^2+mx+m=0$$ **ma dwa różne rozwiązania rzeczywiste $x_1$ oraz $x_2$ spełniające warunek**\n$$x_1^4+x_2^4+4\\cdot x_1^3\\cdot x_2^3\\ge3 .$$\n' + DOW,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in(-\\infty,-1]\\cup(4,+\\infty)$.'},
           {'pkt': 4, 'kryterium': 'Rozwiązanie nierówności $m^4+2m^2-3\\ge0$: $m\\in(-\\infty,-1]\\cup[1,+\\infty)$ oraz warunku $\\Delta>0$.'},
           {'pkt': 3, 'kryterium': 'Nierówność z niewiadomą $m$, np. $[(-m)^2-2m]^2-2m^2+4m^3\\ge3$, oraz $\\Delta>0$.'},
           {'pkt': 2, 'kryterium': 'Postać do wzorów Viète’a: $[(x_1+x_2)^2-2x_1x_2]^2-2(x_1x_2)^2+4(x_1x_2)^3\\ge3$ oraz $\\Delta>0$.'},
           {'pkt': 1, 'kryterium': 'Rozwiązanie warunku $\\Delta>0$: $m\\in(-\\infty,0)\\cup(4,+\\infty)$.'}],
  uwagi=['Schemat CKE ma trzy etapy: $\\Delta>0$ (1 pkt), warunek z pierwiastkami (3 pkt), część wspólna (1 pkt). Warunek $\\Delta\\ge0$ zamiast $\\Delta>0$: 0 pkt za I etap.'],
  odpowiedz='$m\\in(-\\infty,-1]\\cup(4,+\\infty)$', hint=['Dwa różne pierwiastki: $\\Delta=m^2-4m>0$.', '$x_1^4+x_2^4=\\big((x_1+x_2)^2-2x_1x_2\\big)^2-2(x_1x_2)^2$; podstaw $x_1+x_2=-m$, $x_1x_2=m$.'],
  rozwiazanie='$\\Delta>0\\iff m\\in(-\\infty,0)\\cup(4,\\infty)$. Warunek: $(m^2-2m)^2-2m^2+4m^3\\ge3\\iff m^4+2m^2-3\\ge0\\iff(m^2-1)(m^2+3)\\ge0\\iff|m|\\ge1$. Część wspólna: $(-\\infty,-1]\\cup(4,\\infty)$.')

t('12', 'otwarte', 5, 'IV', 'X.2 X.R2',
  'Ostrosłup prawidłowy czworokątny $ABCDS$ o podstawie $ABCD$ ma objętość równą $36\\sqrt3$. Ten ostrosłup przecięto płaszczyzną $\\pi$, która:\n\n- jest prostopadła do ściany bocznej $CDS$,\n- przechodzi przez środek $K$ krawędzi $AD$ oraz środek $L$ krawędzi $BC$,\n- przecina krawędź $CS$ w punkcie $M$ oraz krawędź $DS$ w punkcie $N$,\n- tworzy z płaszczyzną podstawy kąt o mierze $30^\\circ$.\n\nPrzekrój $KLMN$ jest trapezem równoramiennym.\n\n**Oblicz pole trapezu $KLMN$.** ' + DOW,
  rysunek=fig12(),
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $\\frac{63\\sqrt3}{8}$.'},
           {'pkt': 4, 'kryterium': 'Obliczenie $a=6$ oraz $|MN|=\\frac34a$ i wysokości trapezu $\\frac{a\\sqrt3}{4}$ (lub $\\frac{18}{4}$ i $\\frac{6\\sqrt3}{4}$).'},
           {'pkt': 3, 'kryterium': 'Obliczenie $a=6$ oraz jednej z wielkości: $|MN|$ albo wysokości trapezu.'},
           {'pkt': 2, 'kryterium': 'Obliczenie krawędzi podstawy $a=6$ (albo $|MN|$ i wysokości trapezu w zależności od $a$).'},
           {'pkt': 1, 'kryterium': 'Wysokość ostrosłupa w zależności od krawędzi podstawy: $H=\\frac{a\\sqrt3}{2}$.'}],
  uwagi=['Schemat CKE ma trzy etapy: krawędź podstawy (2 pkt), krótsza podstawa i wysokość trapezu (2 pkt), pole (1 pkt).'],
  odpowiedz='$\\frac{63\\sqrt3}{8}$', hint=['Narysuj przekrój przez $S$, środek $P$ odcinka $KL$ i środek $Q$ krawędzi $CD$: płaszczyzna $\\pi$ to prosta $PR\\perp SQ$, nachylona pod kątem $30^\\circ$.', 'W trójkącie $PQR$ kąt przy $Q$ ma $60^\\circ$, więc ściana boczna jest nachylona pod kątem $60^\\circ$: $H=\\frac{a\\sqrt3}2$.'],
  rozwiazanie='$V=\\frac13a^2\\cdot\\frac{a\\sqrt3}2=36\\sqrt3\\Rightarrow a=6$. $|PR|=\\frac{a\\sqrt3}4=\\frac{3\\sqrt3}2$, $|QR|=\\frac a4$, $|QS|=a$, więc $\\frac{|MN|}{a}=\\frac34$, $|MN|=\\frac92$. $P=\\frac12\\left(6+\\frac92\\right)\\cdot\\frac{3\\sqrt3}2=\\frac{63\\sqrt3}8$.')

W13 = 'W kartezjańskim układzie współrzędnych $(x,y)$ rozważamy wszystkie trójkąty prostokątne $ABC$, w których $C=(0,0)$, wierzchołek $B$ leży na dodatniej półosi $Oy$, wierzchołek $A$ leży na dodatniej półosi $Ox$, natomiast bok $AB$ jest zawarty w prostej przechodzącej przez punkt $K=(1,2)$.'

t('13.1', 'otwarte', 2, 'IV', 'IX.1 IX.2',
  '**Wykaż, że** pole $P$ trójkąta $ABC$ w zależności od współczynnika kierunkowego $a$ prostej $AB$ jest określone wzorem $$P(a)=\\frac{-a^2+4a-4}{2a}.$$',
  wstep=W13,
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 1, 'kryterium': 'Wyznaczenie $x_A=\\frac{a-2}{a}$ oraz $y_B=2-a$.'}],
  odpowiedz='dowód', hint=['Prosta przez $K$: $y=a(x-1)+2$. Znajdź jej punkty przecięcia z osiami.', '$B=(0,\\,2-a)$, $A=\\left(\\frac{a-2}{a},\\,0\\right)$; pole to połowa iloczynu przyprostokątnych.'],
  rozwiazanie='$P=\\frac12\\cdot\\frac{a-2}{a}\\cdot(2-a)=\\frac{-(a-2)^2}{2a}=\\frac{-a^2+4a-4}{2a}$ (przy czym $a<0$).')

t('13.2', 'otwarte', 4, 'IV', 'XIII.R4 XIII.R5 XIII.R6',
  'Funkcja $P$ jest określona wzorem $P(a)=\\dfrac{-a^2+4a-4}{2a}$ dla $a\\in(-\\infty,0)$.\n\n**Wyznacz równanie prostej zawierającej przeciwprostokątną $AB$ tego z rozważanych trójkątów, który ma najmniejsze pole.** Zapisz obliczenia.',
  wstep=W13,
  schemat=[{'pkt': 4, 'kryterium': 'Uzasadnienie minimum dla $a=-2$ i równanie prostej: $y=-2x+4$.'},
           {'pkt': 3, 'kryterium': 'Uzasadnienie (np. badanie monotoniczności), że $P$ przyjmuje wartość najmniejszą dla $a=-2$, albo nierówność między średnimi z warunkiem równości.'},
           {'pkt': 2, 'kryterium': 'Obliczenie miejsca zerowego pochodnej: $a=-2$.'},
           {'pkt': 1, 'kryterium': 'Pochodna funkcji $P$, np. $P\'(a)=\\frac{-2a^2+8}{(2a)^2}$, albo zapis nierówności między średnimi liczb $-\\frac a2$ i $-\\frac2a$.'}],
  uwagi=['Pochodna ilorazu liczona jako iloraz pochodnych: 0 pkt.', 'Brak uzasadnienia, że w $a=-2$ jest wartość najmniejsza: co najwyżej 2 pkt.'],
  odpowiedz='$y=-2x+4$', hint=['$P(a)=-\\frac a2+2-\\frac2a$; licz pochodną albo użyj nierówności między średnimi dla dodatnich $-\\frac a2$ i $-\\frac2a$.', '$P\'(a)=-\\frac12+\\frac2{a^2}$; zbadaj znak w $(-\\infty,0)$.'],
  rozwiazanie='$P\'(a)=\\frac{8-2a^2}{4a^2}<0$ dla $a<-2$ i $>0$ dla $-2<a<0$, więc minimum w $a=-2$ ($P=4$). Prosta: $y=-2(x-1)+2=-2x+4$.')

A.zapisz()
