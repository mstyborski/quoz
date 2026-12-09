#!/usr/bin/env python3
"""Przykładowy arkusz CKE PR (formuła 2023, opublikowany w 2022 r.) → matura/data/arkusze/PR-2023-P.json.
Treść i zasady oceniania: CKE. Wymagania przypisane do podstawy z 2024 r. (w arkuszu CKE – numeracja bez „R”).
Podpowiedzi, rozwiązania skrócone i rysunki: Q Matura. Łatwości: szacunek (narzedzia/latwosc.py)."""
import math
from math import comb
from wspolne import Arkusz
from rysunki import Svg, Graph

A = Arkusz('PR-2023-P', 'Przykładowy arkusz CKE PR (formuła 2023)', 'CKE, przykładowy arkusz egzaminacyjny z matematyki (formuła 2023), poziom rozszerzony, zad. ', poziom='PR', kolejnosc=8.5)
t = A.task
Z = 'Zapisz obliczenia.'


def fig6():
    g = Graph(-2, 3, -1, 5, u=40); f = lambda x: x * x; gg = lambda x: -.5 * (x - .5) ** 2 + 4
    x1, x2 = (1 - math.sqrt(94)) / 6, (1 + math.sqrt(94)) / 6
    g.fn(f, x1, x2); g.fn(gg, x1, x2); g.pt((-1, 1)); q = g.P(-1, 1); g.text((q[0] - 10, q[1] - 6), 'P')
    q = g.P(1.3, f(1.3)); g.text((q[0] + 26, q[1] + 4), 'y = f(x)', italic=True, size=11)
    q = g.P(.5, 4); g.text((q[0], q[1] - 8), 'y = g(x)', italic=True, size=11)
    return g.svg()


def fig8():
    s = Svg(300, 200); h = 140; a, b = 240, 100; y0 = 175; cx = 150
    A_, B_, C, D = (cx - a / 2, y0), (cx + a / 2, y0), (cx + b / 2, y0 - h), (cx - b / 2, y0 - h)
    s.poly([A_, B_, C, D]); s.line(A_, C, w=1); s.circle((cx, y0 - h / 2), h / 2, w=1)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B_, 'B', 10, 14), (C, 'C', 8, -6), (D, 'D', -8, -6)):
        s.text((p[0] + dx, p[1] + dy), n_)
    s.text(((A_[0] + C[0]) / 2 + 4, (A_[1] + C[1]) / 2 - 8), 'd')
    return s.svg()


t('1', 'otwarte', 3, 'I', 'I.9 I.R',
  'Dane są liczby $a=\\log_23$ oraz $b=\\log_37$.\n\n**Wyraź $\\log_449$ za pomocą liczb $a$ oraz $b$.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $\\log_449=ab$.'}, {'pkt': 2, 'kryterium': 'Postać $\\frac{2b}{\\log_34}$ i $\\log_34=\\frac2a$ (zamiana podstawy).'},
           {'pkt': 1, 'kryterium': 'Zapis $\\log_449=\\frac{\\log_349}{\\log_34}$.'}],
  odpowiedz='$\\log_449=ab$', hint=['Przejdź do podstawy $3$: $\\log_449=\\frac{\\log_349}{\\log_34}$.', '$\\log_349=2b$, a $\\log_34=2\\log_32=\\frac{2}{\\log_23}=\\frac2a$.'],
  rozwiazanie='$\\log_449=\\frac{2b}{2/a}=ab$.')

t('2', 'otwarte', 3, 'III', 'XIII.R3 XIII.R4',
  'Funkcja $f$ jest określona wzorem $f(x)=\\dfrac{x^2+3}{x-1}$ dla każdej liczby rzeczywistej $x\\ne1$.\n\n**Wyznacz równanie stycznej do wykresu tej funkcji w punkcie $P=(-3,-3)$.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $y=\\frac34x-\\frac34$.'}, {'pkt': 2, 'kryterium': '$f\'(-3)=\\frac34$ jako współczynnik kierunkowy stycznej.'},
           {'pkt': 1, 'kryterium': 'Pochodna: $f\'(x)=\\frac{x^2-2x-3}{(x-1)^2}$.'}],
  odpowiedz='$y=\\frac34x-\\frac34$', hint=['Pochodna ilorazu: $f\'(x)=\\frac{2x(x-1)-(x^2+3)}{(x-1)^2}$.', 'Styczna: $y=f\'(-3)(x+3)-3$.'],
  rozwiazanie='$f\'(-3)=\\frac{9+6-3}{16}=\\frac34$, $y=\\frac34(x+3)-3=\\frac34x-\\frac34$.')

t('3', 'otwarte', 4, 'III', 'VI.R2',
  'Dany jest nieskończony ciąg geometryczny $(a_n)$, określony dla $n\\ge1$. Suma trzech początkowych wyrazów jest równa $7$, a suma $S$ wszystkich wyrazów jest równa $8$.\n\n**Wyznacz wszystkie wartości $n$, dla których spełniona jest nierówność** $$\\left|\\frac{S-S_n}{S_n}\\right|\\lt0{,}001,$$ gdzie $S_n$ oznacza sumę $n$ początkowych wyrazów ciągu $(a_n)$. ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $n\\ge10$ ($n\\in\\mathbb N$).'}, {'pkt': 3, 'kryterium': 'Zauważenie, że $0\\lt1-q^n\\lt1$, i postać nierówności $\\frac{q^n}{1-q^n}\\lt0{,}001$ (z $q=\\frac12$).'},
           {'pkt': 2, 'kryterium': 'Iloraz ciągu: $q=\\frac12$.'}, {'pkt': 1, 'kryterium': 'Wzory na $S_n$ i na sumę szeregu w zapisie warunków zadania.'}],
  odpowiedz='$n\\ge10$', hint=['Podziel stronami: $\\frac{S_3}{S}=1-q^3=\\frac78$, więc $q=\\frac12$, $a_1=4$.', '$\\frac{S-S_n}{S_n}=\\frac{q^n}{1-q^n}$; dla $q=\\frac12$ nierówność sprowadza się do $2^n\\gt1001$.'],
  rozwiazanie='$q=\\frac12$, $\\frac{q^n}{1-q^n}=\\frac{1}{2^n-1}\\lt\\frac1{1000}\\iff2^n\\gt1001\\iff n\\ge10$.')

t('4', 'otwarte', 5, 'III', 'III.R3 III.R5',
  'Dane jest równanie $$(x-6)\\cdot\\left[(m-2)x^2-4(m+3)x+m+1\\right]=0$$ z niewiadomą $x$ i parametrem $m\\in\\mathbb R$.\n\n**Wyznacz wszystkie wartości parametru $m$, dla których to równanie ma trzy różne rozwiązania rzeczywiste tego samego znaku.** ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in\\left(-\\infty,-\\frac{19}3\\right)\\cup(2,11)\\cup(11,+\\infty)$.'},
           {'pkt': 4, 'kryterium': 'Rozwiązanie wszystkich warunków: $m\\ne2$, $\\Delta\\gt0$, $x_1x_2\\gt0$, $x_1+x_2\\gt0$, $6$ nie jest pierwiastkiem trójmianu ($m\\ne11$).'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie warunków $\\Delta\\gt0$: $m\\lt-\\frac{19}3\\vee m\\gt-2$; $x_1x_2\\gt0$: $m\\lt-1\\vee m\\gt2$; $x_1+x_2\\gt0$: $m\\lt-3\\vee m\\gt2$.'},
           {'pkt': 2, 'kryterium': 'Zapis, że $m=2$ nie spełnia warunków, i zapis układu warunków.'},
           {'pkt': 1, 'kryterium': 'Zauważenie, że trójmian musi mieć dwa różne pierwiastki dodatnie, różne od $6$.'}],
  odpowiedz='$m\\in\\left(-\\infty,-\\frac{19}3\\right)\\cup(2,11)\\cup(11,+\\infty)$', hint=['Jednym rozwiązaniem jest $6\\gt0$, więc trójmian w nawiasie musi mieć dwa różne pierwiastki dodatnie różne od $6$.', 'Warunki: $m\\ne2$, $\\Delta\\gt0$, $x_1x_2\\gt0$, $x_1+x_2\\gt0$ i wartość trójmianu w $6$ różna od $0$.'],
  rozwiazanie='$\\frac\\Delta4=3m^2+25m+38\\gt0\\iff m\\lt-\\frac{19}3\\vee m\\gt-2$; $\\frac{m+1}{m-2}\\gt0$; $\\frac{4(m+3)}{m-2}\\gt0$; trójmian w $6$: $13m-143\\ne0\\iff m\\ne11$. Część wspólna jak w odpowiedzi.')

t('5', 'otwarte', 3, 'IV', 'SP-I.2',
  '**Udowodnij, że** suma sześcianów trzech kolejnych liczb całkowitych niepodzielnych przez $4$ jest liczbą podzielną przez $36$.',
  schemat=[{'pkt': 3, 'kryterium': 'Pełny dowód.'}, {'pkt': 2, 'kryterium': 'Postać $3a(a^2+2)$, gdzie $a$ jest liczbą parzystą niepodzielną przez $4$ (środkowa z liczb).'},
           {'pkt': 1, 'kryterium': 'Zapis sumy w postaci $(a-1)^3+a^3+(a+1)^3$ z właściwym $a$ (albo $(4k+1)^3+(4k+2)^3+(4k+3)^3$).'}],
  odpowiedz='dowód', hint=['Trzy kolejne liczby niepodzielne przez $4$ to $4k+1$, $4k+2$, $4k+3$ – środkowa $a=4k+2$.', '$(a-1)^3+a^3+(a+1)^3=3a^3+6a=3a(a^2+2)$; zbadaj podzielność przez $4$ i przez $9$.'],
  rozwiazanie='Suma $=3a(a^2+2)$, $a=2u$, $u$ nieparzyste: $3\\cdot2u\\cdot(4u^2+2)=12u(2u^2+1)$. Jeśli $3\\mid u$ – koniec; w przeciwnym razie $u^2\\equiv1\\pmod3$ i $3\\mid2u^2+1$. Zatem $36$ dzieli sumę.')

W6 = 'Kształt linii brzegowej jeziora wymodelowano w układzie współrzędnych za pomocą fragmentów wykresów funkcji $f(x)=x^2$ oraz $g(x)=-\\frac12\\left(x-\\frac12\\right)^2+4$ (między ich punktami przecięcia). Początek toru regatowego znajduje się w punkcie brzegu $P=(-1,1)$.'

t('6.1', 'otwarte', 2, 'II', 'IX.3',
  'Niech $R$ będzie punktem leżącym na wykresie funkcji $g$.\n\n**Wykaż, że** odległość punktu $R$ od punktu $P$ wyraża się wzorem $$|PR|=\\sqrt{\\frac14x^4-\\frac12x^3-\\frac{13}8x^2+\\frac{39}8x+\\frac{593}{64}},$$ gdzie $x$ jest pierwszą współrzędną punktu $R$.',
  wstep=W6, rysunek=fig6(),
  schemat=[{'pkt': 2, 'kryterium': 'Doprowadzenie wyrażenia do podanej postaci.'}, {'pkt': 1, 'kryterium': 'Przyjęcie $R=(x,g(x))$ i zapis wzoru na odległość punktów.'}],
  odpowiedz='dowód', hint=['$|PR|^2=(x+1)^2+(g(x)-1)^2$.', '$g(x)-1=-\\frac12x^2+\\frac12x+\\frac{23}8$; podnieś do kwadratu i uporządkuj.'],
  rozwiazanie='$(x+1)^2+\\left(-\\frac12x^2+\\frac12x+\\frac{23}8\\right)^2=\\frac14x^4-\\frac12x^3-\\frac{13}8x^2+\\frac{39}8x+\\frac{593}{64}$.')

t('6.2', 'otwarte', 6, 'III', 'XIII.R4 XIII.R5 XIII.R6',
  'Koniec toru regatowego należy umieścić na linii brzegowej.\n\n**Oblicz współrzędne punktu $K$, w którym należy zlokalizować koniec toru, aby długość toru (odległość $K$ od $P$) była możliwie największa. Oblicz długość najdłuższego toru.** ' + Z + ' Wskazówka: dla punktu $R$ na wykresie $g$: $|PR|=\\sqrt{\\frac14x^4-\\frac12x^3-\\frac{13}8x^2+\\frac{39}8x+\\frac{593}{64}}$.',
  wstep=W6,
  schemat=[{'pkt': 6, 'kryterium': 'Uzasadnienie, że $K$ leży na wykresie $g$, uzasadnienie maksimum i wynik: $K=\\left(\\frac32,\\frac72\\right)$, $|PK|=\\frac{5\\sqrt2}2$.'},
           {'pkt': 5, 'kryterium': 'Jak wyżej bez długości toru albo z błędem rachunkowym w wyniku.'},
           {'pkt': 4, 'kryterium': 'Miejsca zerowe pochodnej $h(x)=|PR|^2$: $\\frac32$, $\\pm\\frac{\\sqrt{13}}2$, i dziedzina $\\left[\\frac{1-\\sqrt{94}}6,\\frac{1+\\sqrt{94}}6\\right]$.'},
           {'pkt': 3, 'kryterium': 'Pochodna $h\'(x)=x^3-\\frac32x^2-\\frac{13}4x+\\frac{39}8$ i dziedzina.'},
           {'pkt': 2, 'kryterium': 'Dziedzina: pierwsze współrzędne punktów wspólnych wykresów $f$ i $g$.'},
           {'pkt': 1, 'kryterium': 'Uzasadnienie, że $K$ musi leżeć na wykresie $g$ (np. punkty na wykresie $f$ są bliżej $P$).'}],
  odpowiedz='$K=\\left(\\frac32,\\frac72\\right)$, $|PK|=\\frac{5\\sqrt2}{2}$', hint=['Maksymalizuj kwadrat odległości $h(x)$; dziedzina to przedział między punktami wspólnymi $f$ i $g$: $12x^2-4x-31=0$.', '$h\'(x)=\\left(x-\\frac32\\right)\\left(x^2-\\frac{13}4\\right)$; pierwiastki $\\pm\\frac{\\sqrt{13}}2$ leżą poza dziedziną.'],
  rozwiazanie='Dziedzina $\\left[\\frac{1-\\sqrt{94}}6,\\frac{1+\\sqrt{94}}6\\right]$. $h\'\\gt0$ dla $x\\lt\\frac32$ i $h\'\\lt0$ dla $x\\gt\\frac32$ w dziedzinie, więc maksimum w $x=\\frac32$: $K=\\left(\\frac32,\\frac72\\right)$, $|PK|=\\sqrt{\\frac{25}4+\\frac{25}4}=\\frac{5\\sqrt2}2$.')

t('7', 'otwarte', 4, 'III', 'VII.R5 VII.R6',
  '**Rozwiąż równanie** $\\sin(3x)=2\\sin x$ **w zbiorze** $[0,\\pi]$. ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x\\in\\left\\{0,\\frac\\pi6,\\frac{5\\pi}6,\\pi\\right\\}$.'}, {'pkt': 3, 'kryterium': 'Alternatywa $\\sin x=\\frac12$, $\\sin x=-\\frac12$, $\\sin x=0$ i rozwiązanie dwóch z nich w $[0,\\pi]$.'},
           {'pkt': 2, 'kryterium': 'Alternatywa: $1-4\\sin^2x=0$ lub $\\sin x=0$.'}, {'pkt': 1, 'kryterium': 'Postać z jedną funkcją, np. $3\\sin x-4\\sin^3x=2\\sin x$.'}],
  odpowiedz='$0,\\ \\frac\\pi6,\\ \\frac{5\\pi}6,\\ \\pi$', hint=['$\\sin3x=3\\sin x-4\\sin^3x$.', 'Wyłącz $\\sin x$ przed nawias: $\\sin x(1-4\\sin^2x)=0$.'],
  rozwiazanie='$\\sin x(1-4\\sin^2x)=0$: $\\sin x=0$ ($0$, $\\pi$) lub $\\sin x=\\pm\\frac12$ (w $[0,\\pi]$: $\\frac\\pi6$, $\\frac{5\\pi}6$).')

t('8', 'otwarte', 4, 'IV', 'VIII.R1 VIII.11',
  'Dany jest trapez równoramienny $ABCD$ o obwodzie $l$ i podstawach $AB$ oraz $CD$, $|AB|\\gt|CD|$. Trapez jest opisany na okręgu i wpisany w okrąg, a przekątna $AC$ ma długość $d$.\n\n**Wykaż, że** promień $R$ okręgu opisanego na trapezie $ABCD$ jest równy $$R=\\frac{d\\cdot l}{2\\sqrt{16d^2-l^2}}.$$',
  rysunek=fig8(),
  schemat=[{'pkt': 4, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 3, 'kryterium': 'Twierdzenie sinusów dla trójkąta $ABC$: $2R=\\frac{d}{\\sin\\alpha}$ i $\\sin\\alpha=\\frac{h}{c}$ z obliczonymi $c$, $h$.'},
           {'pkt': 2, 'kryterium': 'Wysokość trapezu: $h=\\frac{\\sqrt{16d^2-l^2}}4$.'}, {'pkt': 1, 'kryterium': 'Ramię $c=\\frac l4$ (czworokąt opisany na okręgu) albo $h^2=d^2-\\left(\\frac{a+b}2\\right)^2$.'}],
  odpowiedz='dowód', hint=['Opisany na okręgu: $a+b=2c$, więc $c=\\frac l4$ i $\\frac{a+b}2=\\frac l4$.', 'Rzut przekątnej na dłuższą podstawę ma długość $\\frac{a+b}2$: $h^2=d^2-\\frac{l^2}{16}$. Okrąg opisany na trapezie jest opisany na trójkącie $ABC$.'],
  rozwiazanie='$c=\\frac l4$, $h=\\frac{\\sqrt{16d^2-l^2}}4$, $\\sin\\sphericalangle ABC=\\frac hc$. Z twierdzenia sinusów: $R=\\frac{d}{2\\sin\\sphericalangle ABC}=\\frac{dc}{2h}=\\frac{dl}{2\\sqrt{16d^2-l^2}}$.')

t('9', 'otwarte', 6, 'IV', 'IX.R1 IX.R4 IX.3',
  'Punkt $A=(9,12)$ jest wierzchołkiem trójkąta $ABC$. Prosta $k$ o równaniu $y=\\frac12x$ zawiera dwusieczną kąta $ABC$. Okrąg $\\mathcal O$ o równaniu $(x-8)^2+(y-4)^2=16$ jest wpisany w ten trójkąt.\n\n**Oblicz współrzędne punktu styczności prostej $BC$ z okręgiem $\\mathcal O$.** ' + Z,
  schemat=[{'pkt': 6, 'kryterium': 'Prosta $BC$: $y=0$ i punkt styczności $(8,0)$.'}, {'pkt': 5, 'kryterium': 'Uzasadnienie, że prosta $y=-\\frac{12}5x+\\frac{168}5$ nie przechodzi przez $B$, i współrzędne $B$ (albo równoważny krok).'},
           {'pkt': 4, 'kryterium': 'Współrzędne punktu $B=(0,0)$.'}, {'pkt': 3, 'kryterium': 'Równania stycznych do $\\mathcal O$ przechodzących przez $A$: $y=\\frac43x$ i $y=-\\frac{12}5x+\\frac{168}5$.'},
           {'pkt': 2, 'kryterium': 'Równanie z niewiadomą – współczynnikiem kierunkowym stycznej przez $A$.'}, {'pkt': 1, 'kryterium': 'Warunek styczności: odległość środka od prostej równa $4$.'}],
  odpowiedz='$(8,0)$', hint=['Prosta $AB$ jest styczna do $\\mathcal O$ i przechodzi przez $A$; $B$ leży na $y=\\frac12x$.', 'Gdy znasz $B$, prosta $BC$ to druga styczna z $B$ do okręgu.'],
  rozwiazanie='Styczne przez $A$: $y=\\frac43x$ (przez $(0,0)$) i $y=-\\frac{12}5x+\\frac{168}5$. Pierwsza przecina $y=\\frac12x$ w $B=(0,0)$. Druga styczna z $B$: $y=0$ (odległość środka od osi $Ox$ to $4$). Punkt styczności: $(8,0)$.')

t('10', 'otwarte', 6, 'IV', 'X.4 X.5',
  'Dany jest ostrosłup prawidłowy czworokątny $ABCDS$ o polu powierzchni bocznej równym $P$. Kąt między wysokościami sąsiednich ścian bocznych poprowadzonymi z wierzchołka $S$ ma miarę $2\\alpha$. Objętość ostrosłupa jest równa $\\sqrt{k\\cdot P^3\\cdot\\sin\\alpha\\cdot\\cos(2\\alpha)}$, gdzie $k$ jest stałym współczynnikiem.\n\n**Oblicz współczynnik $k$.** ' + Z,
  schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik: $k=\\frac{\\sqrt2}{36}$.'}, {'pkt': 5, 'kryterium': 'Wysokość ostrosłupa: $H^2=\\frac{P\\cos2\\alpha}{4\\sqrt2\\sin\\alpha}$.'},
           {'pkt': 4, 'kryterium': '$a^2=\\sqrt2P\\sin\\alpha$ i kwadrat wysokości ściany bocznej $h^2=\\frac{P}{4\\sqrt2\\sin\\alpha}$.'}, {'pkt': 3, 'kryterium': '$a^2=\\sqrt2P\\sin\\alpha$.'},
           {'pkt': 2, 'kryterium': 'Związek $a=2\\sqrt2h\\sin\\alpha$ oraz $P=2ah$.'}, {'pkt': 1, 'kryterium': 'Jeden z tych związków.'}],
  odpowiedz='$k=\\frac{\\sqrt2}{36}$', hint=['Spodki wysokości sąsiednich ścian są odległe o $\\frac{a\\sqrt2}2$, więc $\\sin\\alpha=\\frac{a\\sqrt2/4}{h}$.', 'Wyraź $a^2$ i $H^2=h^2-\\frac{a^2}4$ przez $P$ i $\\alpha$, potem $V^2=\\frac19a^4H^2$.'],
  rozwiazanie='$a=2\\sqrt2h\\sin\\alpha$, $P=2ah=4\\sqrt2h^2\\sin\\alpha$, $a^2=\\sqrt2P\\sin\\alpha$, $H^2=\\frac{P\\cos2\\alpha}{4\\sqrt2\\sin\\alpha}$. $V^2=\\frac19\\cdot2P^2\\sin^2\\alpha\\cdot\\frac{P\\cos2\\alpha}{4\\sqrt2\\sin\\alpha}=\\frac{\\sqrt2}{36}P^3\\sin\\alpha\\cos2\\alpha$.')

t('11', 'otwarte', 4, 'III', 'XII.R2',
  'Egzamin składa się z $15$ zadań zamkniętych; w każdym są cztery odpowiedzi, z których tylko jedna jest poprawna. Zdający zalicza egzamin, jeśli udzieli poprawnych odpowiedzi w co najmniej $11$ zadaniach. Pewien student w każdym zadaniu wybierał losowo odpowiedź (każdą z jednakowym prawdopodobieństwem).\n\n**Oblicz prawdopodobieństwo, że ten student zaliczył egzamin.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac{123\\,841}{4^{15}}$.'}, {'pkt': 3, 'kryterium': 'Wzór Bernoullego dla $k=11,\\ldots,15$ i addytywność.'},
           {'pkt': 2, 'kryterium': 'Zaliczenie jako suma zdarzeń $S_{15}=k$, $k\\in\\{11,\\ldots,15\\}$.'}, {'pkt': 1, 'kryterium': 'Prawdopodobieństwo sukcesu $\\frac14$ i porażki $\\frac34$.'}],
  odpowiedz='$\\frac{123\\,841}{4^{15}}\\approx0{,}000115$', hint=['Schemat Bernoullego: $n=15$, $p=\\frac14$.', '$P=\\sum_{k=11}^{15}\\binom{15}{k}\\left(\\frac14\\right)^k\\left(\\frac34\\right)^{15-k}=\\frac{\\sum\\binom{15}k3^{15-k}}{4^{15}}$.'],
  rozwiazanie='$\\binom{15}{11}3^4+\\binom{15}{12}3^3+\\binom{15}{13}3^2+\\binom{15}{14}\\cdot3+1=110\\,565+12\\,285+945+45+1=123\\,841$, więc $P=\\frac{123\\,841}{4^{15}}$.')

# ---------- kontrola rachunków ----------
assert math.isclose(math.log(49, 4), math.log2(3) * math.log(7, 3))
f2 = lambda x: (x * x + 3) / (x - 1); assert f2(-3) == -3 and math.isclose((f2(-3 + 1e-6) - f2(-3 - 1e-6)) / 2e-6, .75, rel_tol=1e-6)
q, a1 = .5, 4; assert a1 * (1 + q + q * q) == 7 and a1 / (1 - q) == 8 and min(n for n in range(1, 40) if abs((8 - a1 * (1 - q ** n) / (1 - q)) / (a1 * (1 - q ** n) / (1 - q))) < .001) == 10
def ok4(m):
    if m == 2: return False
    a, b, c = m - 2, -4 * (m + 3), m + 1; D = b * b - 4 * a * c
    if D <= 0: return False
    r = [(-b + s * math.sqrt(D)) / (2 * a) for s in (1, -1)]; return all(x > 0 and abs(x - 6) > 1e-9 for x in r)
assert all(ok4(m) == (m < -19 / 3 or (m > 2 and m != 11)) for m in [i / 7 + .001 for i in range(-100, 120)]) and not ok4(11)
assert all(sum(x ** 3 for x in (4 * k + 1, 4 * k + 2, 4 * k + 3)) % 36 == 0 for k in range(-50, 50))
g = lambda x: -.5 * (x - .5) ** 2 + 4; h = lambda x: (x + 1) ** 2 + (g(x) - 1) ** 2
lo, hi = (1 - math.sqrt(94)) / 6, (1 + math.sqrt(94)) / 6; xs = [lo + (hi - lo) * i / 10000 for i in range(10001)]
xm = max(xs, key=h); assert abs(xm - 1.5) < 1e-3 and math.isclose(math.sqrt(h(1.5)), 5 * math.sqrt(2) / 2) and max((x + 1) ** 2 + (x * x - 1) ** 2 for x in xs) < h(1.5)
assert all(abs(math.sin(3 * x) - 2 * math.sin(x)) < 1e-12 for x in (0, math.pi / 6, 5 * math.pi / 6, math.pi))
a, b = 9.0, 1.0; c = (a + b) / 2; hh = math.sqrt(c * c - ((a - b) / 2) ** 2); d = math.hypot((a + b) / 2, hh); l = a + b + 2 * c
R = d / (2 * hh / c); assert math.isclose(R, d * l / (2 * math.sqrt(16 * d * d - l * l)))
for (m_, b_) in ((4 / 3, 0), (-12 / 5, 168 / 5)): assert math.isclose(abs(m_ * 8 - 4 + b_) / math.hypot(m_, 1), 4) and math.isclose(m_ * 9 + b_, 12)
P, al = 10.0, .5; hs = math.sqrt(P / (4 * math.sqrt(2) * math.sin(al))); aa = 2 * math.sqrt(2) * hs * math.sin(al); H = math.sqrt(hs * hs - aa * aa / 4)
assert math.isclose(2 * aa * hs, P) and math.isclose((aa * aa * H / 3) ** 2, math.sqrt(2) / 36 * P ** 3 * math.sin(al) * math.cos(2 * al))
assert sum(comb(15, k) * 3 ** (15 - k) for k in range(11, 16)) == 123841

A.zapisz()
