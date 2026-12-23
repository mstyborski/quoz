#!/usr/bin/env python3
"""Zadania autorskie Q Matury, poziom rozszerzony, zestaw 1 → matura/data/arkusze/PR-2026-Q1.json.
Po jednym zadaniu z każdego działu, który ma wymagania rozszerzone; dział IV ma w podstawie z 2024 r. tylko wymagania
podstawowe, dlatego dział III ma dwa zadania. Pierwszeństwo miały wymagania słabo obsadzone w arkuszach CKE.
Treści własne (nie są wzorowane na konkretnym zadaniu CKE). Wyniki sprawdzone rachunkiem (asercje na końcu)."""
import itertools, math
from fractions import Fraction as Fr
from wspolne import Arkusz
from rysunki import Svg

A = Arkusz('PR-2026-Q1', 'Zadania autorskie Q Matury PR, zestaw 1', 'Q Matura – zadanie autorskie (PR, zestaw 1), zad. ', poziom='PR', pkt=46, kolejnosc=91)
A.meta['autorskie'] = 1
t = A.task
Z = 'Zapisz obliczenia.'


def fig10():
    s = Svg(270, 250); q = 150; o = (30, 220); d = (62, -48)
    P = lambda x, y, z: (o[0] + q * x + d[0] * y, o[1] + d[1] * y - q * z)
    V = {'A': (0, 0, 0), 'B': (1, 0, 0), 'C': (1, 1, 0), 'D': (0, 1, 0), 'E': (0, 0, 1), 'F': (1, 0, 1), 'G': (1, 1, 1), 'H': (0, 1, 1)}
    for a, b in ('AB', 'BC', 'EF', 'FG', 'GH', 'HE', 'AE', 'BF', 'CG'): s.line(P(*V[a]), P(*V[b]))
    for a, b in ('AD', 'DC', 'DH'): s.line(P(*V[a]), P(*V[b]), dash=True)
    off = {'A': (-10, 12), 'B': (6, 16), 'C': (13, 6), 'D': (-10, -4), 'E': (-11, 2), 'F': (-10, 16), 'G': (12, 0), 'H': (-4, -7)}
    for n, v in V.items(): p = P(*v); s.text((p[0] + off[n][0], p[1] + off[n][1]), n)
    for n, v, dx, dy in (('K', (.5, 0, 0), 0, 17), ('L', (1, .5, 0), 12, 10), ('M', (1, 1, .5), 14, 5)):
        p = P(*v); s.dot(p); s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


t('1', 'otwarte', 3, 'IV', 'I.R I.9', 'Dla każdej liczby naturalnej $n\\ge2$ określamy iloczyn\n$$P_n=\\log_23\\cdot\\log_34\\cdot\\ldots\\cdot\\log_n(n+1).$$\n**Oblicz, dla ilu liczb naturalnych $n$ spełniających warunek $2\\le n\\le1000$ iloczyn $P_n$ jest liczbą całkowitą.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $8$.'}, {'pkt': 2, 'kryterium': 'Stwierdzenie, że $P_n$ jest liczbą całkowitą dokładnie wtedy, gdy $n+1$ jest potęgą dwójki o wykładniku całkowitym.'}, {'pkt': 1, 'kryterium': 'Uproszczenie iloczynu: $P_n=\\log_2(n+1)$.'}],
  odpowiedz='$8$',
  hint=['Zapisz każdy czynnik za pomocą logarytmów o podstawie $2$ i zobacz, co się skraca.', '$P_n=\\log_2(n+1)$. Kiedy ten logarytm jest liczbą całkowitą?'],
  rozwiazanie='$P_n=\\log_23\\cdot\\frac{\\log_24}{\\log_23}\\cdot\\ldots\\cdot\\frac{\\log_2(n+1)}{\\log_2n}=\\log_2(n+1)$. Jest to liczba całkowita, gdy $n+1=2^k$. Z $3\\le n+1\\le1001$ mamy $k\\in\\{2,3,\\ldots,9\\}$, czyli $8$ liczb.')

t('2', 'otwarte', 3, 'III', 'II.R2', 'Reszta z dzielenia wielomianu $W(x)$ przez dwumian $x-1$ jest równa $3$, a reszta z dzielenia tego wielomianu przez dwumian $x+2$ jest równa $-6$.\n\n**Wyznacz resztę z dzielenia wielomianu $W(x)$ przez wielomian $(x-1)(x+2)$.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $R(x)=3x$.'}, {'pkt': 2, 'kryterium': 'Układ równań $a+b=3$, $-2a+b=-6$.'}, {'pkt': 1, 'kryterium': 'Zapis $W(x)=(x-1)(x+2)\\cdot Q(x)+ax+b$ albo równości $W(1)=3$, $W(-2)=-6$.'}],
  odpowiedz='$R(x)=3x$',
  hint=['Dzielimy przez wielomian stopnia $2$, więc reszta ma postać $ax+b$.', 'Podstaw $x=1$ oraz $x=-2$ do równości $W(x)=(x-1)(x+2)Q(x)+ax+b$.'],
  rozwiazanie='$W(1)=3$, $W(-2)=-6$. Z $W(x)=(x-1)(x+2)Q(x)+ax+b$: $a+b=3$, $-2a+b=-6$, stąd $a=3$, $b=0$. Reszta: $3x$.')

t('3', 'otwarte', 4, 'I', 'III.R6 III.R2', '**Rozwiąż nierówność**\n$$\\frac{3}{x-1}\\ge x+1.$$\n' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x\\in(-\\infty,-2]\\cup(1,2]$.'}, {'pkt': 3, 'kryterium': 'Postać iloczynowa, np. $(2-x)(2+x)(x-1)\\ge0$, z poprawnymi pierwiastkami $-2$, $1$, $2$.'}, {'pkt': 2, 'kryterium': 'Postać $\\frac{4-x^2}{x-1}\\ge0$ albo rozważenie obu przypadków: $x>1$ i $x<1$.'}, {'pkt': 1, 'kryterium': 'Założenie $x\\ne1$ i przeniesienie wszystkich wyrażeń na jedną stronę albo pomnożenie nierówności przez $(x-1)^2$.'}],
  odpowiedz='$x\\in(-\\infty,-2]\\cup(1,2]$',
  hint=['Nie znamy znaku wyrażenia $x-1$, dlatego nie mnożymy przez nie obu stron. Przenieś wszystko na jedną stronę.', 'Po sprowadzeniu do wspólnego mianownika otrzymasz $\\frac{4-x^2}{x-1}\\ge0$.'],
  rozwiazanie='$x\\ne1$. $\\frac{3-(x+1)(x-1)}{x-1}\\ge0\\iff\\frac{4-x^2}{x-1}\\ge0\\iff(2-x)(2+x)(x-1)\\ge0$ i $x\\ne1$. Stąd $x\\in(-\\infty,-2]\\cup(1,2]$.')

t('4', 'otwarte', 4, 'III', 'III.R5', '**Wyznacz wszystkie wartości parametru $m$, dla których równanie**\n$$x^2-2mx+m+2=0$$\n**ma dwa różne rozwiązania rzeczywiste, z których każde jest większe od $1$.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $m\\in(2,3)$.'}, {'pkt': 3, 'kryterium': 'Poprawne rozwiązanie dwóch warunków, w tym warunku $\\Delta>0$.'}, {'pkt': 2, 'kryterium': 'Komplet warunków, np. $\\Delta>0$, $p>1$, $f(1)>0$.'}, {'pkt': 1, 'kryterium': 'Rozwiązanie warunku $\\Delta>0$: $m\\in(-\\infty,-1)\\cup(2,+\\infty)$.'}],
  uwagi=['Zastąpienie warunku „oba rozwiązania są większe od $1$” warunkami $x_1+x_2>2$ i $x_1x_2>1$ jest błędem: spełniają je na przykład liczby $\\frac12$ i $4$.'],
  odpowiedz='$m\\in(2,3)$',
  hint=['Narysuj parabolę o ramionach skierowanych w górę, której oba miejsca zerowe leżą na prawo od $1$. Gdzie jest jej wierzchołek i jaki znak ma $f(1)$?', 'Warunki: $\\Delta>0$, $p=m>1$ oraz $f(1)=3-m>0$.'],
  rozwiazanie='$f(x)=x^2-2mx+m+2$. $\\Delta>0\\iff m^2-m-2>0\\iff m<-1$ lub $m>2$; $p=m>1$; $f(1)=3-m>0\\iff m<3$. Część wspólna: $m\\in(2,3)$.')

t('5', 'otwarte', 3, 'III', 'V.13 V.12 II.4', 'Funkcja $f$ jest określona wzorem $f(x)=\\dfrac{x+1}{x-3}$ dla każdej liczby rzeczywistej $x\\ne3$.\n\n**Wyznacz wszystkie punkty wykresu funkcji $f$, których obie współrzędne są liczbami całkowitymi.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Wszystkie sześć punktów: $(-1,0)$, $(1,-1)$, $(2,-3)$, $(4,5)$, $(5,3)$, $(7,2)$.'}, {'pkt': 2, 'kryterium': 'Stwierdzenie, że $x-3$ musi być dzielnikiem liczby $4$.'}, {'pkt': 1, 'kryterium': 'Przekształcenie wzoru do postaci $f(x)=1+\\frac4{x-3}$.'}],
  odpowiedz='$(-1,0)$, $(1,-1)$, $(2,-3)$, $(4,5)$, $(5,3)$, $(7,2)$',
  hint=['Zapisz licznik jako $(x-3)+4$ i rozdziel ułamek.', '$f(x)=1+\\frac4{x-3}$. Dla jakich całkowitych $x$ ułamek $\\frac4{x-3}$ jest liczbą całkowitą? Pamiętaj o dzielnikach ujemnych.'],
  rozwiazanie='$f(x)=\\frac{(x-3)+4}{x-3}=1+\\frac4{x-3}$, więc $x-3\\in\\{-4,-2,-1,1,2,4\\}$. Punkty: $(-1,0)$, $(1,-1)$, $(2,-3)$, $(4,5)$, $(5,3)$, $(7,2)$.')

t('6', 'otwarte', 3, 'I', 'VI.R1 VI.5', 'Dla każdej liczby naturalnej $n\\ge1$ określamy\n$$a_n=\\frac{1+3+5+\\ldots+(2n-1)}{2+5+8+\\ldots+(3n-1)}.$$\n**Oblicz granicę ciągu $(a_n)$.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $\\frac23$.'}, {'pkt': 2, 'kryterium': 'Postać $a_n=\\frac{2n^2}{3n^2+n}$ albo równoważna.'}, {'pkt': 1, 'kryterium': 'Suma w liczniku $n^2$ albo suma w mianowniku $\\frac{n(3n+1)}2$.'}],
  odpowiedz='$\\frac23$',
  hint=['W liczniku i w mianowniku stoją sumy ciągów arytmetycznych, każda ma $n$ składników.', 'Licznik jest równy $n^2$, a mianownik $\\frac{(2+3n-1)n}2$.'],
  rozwiazanie='$a_n=\\frac{n^2}{\\frac{(3n+1)n}2}=\\frac{2n}{3n+1}=\\frac{2}{3+\\frac1n}\\to\\frac23$.')

t('7', 'otwarte', 4, 'III', 'VII.R7 VII.R5 VII.R8', 'W trójkącie $ABC$ dane są $|BC|=4$ i $|AC|=6$. Kąt $ABC$ jest dwa razy większy od kąta $BAC$.\n\n**Oblicz długość boku $AB$.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $5$, z uzasadnieniem odrzucenia liczby $4$.'}, {'pkt': 3, 'kryterium': 'Rozwiązania równania kwadratowego: $4$ oraz $5$.'}, {'pkt': 2, 'kryterium': 'Obliczenie $\\cos\\alpha=\\frac34$, gdzie $\\alpha=|\\sphericalangle BAC|$.'}, {'pkt': 1, 'kryterium': 'Równość z twierdzenia sinusów: $\\frac4{\\sin\\alpha}=\\frac6{\\sin2\\alpha}$.'}],
  odpowiedz='$|AB|=5$',
  hint=['Oznacz $|\\sphericalangle BAC|=\\alpha$ i zapisz twierdzenie sinusów. Przyda się wzór $\\sin2\\alpha=2\\sin\\alpha\\cos\\alpha$.', 'Gdy znasz $\\cos\\alpha$, zapisz twierdzenie cosinusów dla boku $BC$. Oba rozwiązania sprawdź z warunkiem o kątach.'],
  rozwiazanie='$\\frac4{\\sin\\alpha}=\\frac6{2\\sin\\alpha\\cos\\alpha}$, $\\cos\\alpha=\\frac34$. Dla $c=|AB|$: $16=36+c^2-9c$, $c^2-9c+20=0$, $c=4$ lub $c=5$. Gdy $c=4=|BC|$, kąty przy $A$ i $C$ są równe $\\alpha$, więc $4\\alpha=180^\\circ$ i $\\cos\\alpha=\\frac{\\sqrt2}2\\ne\\frac34$. Zatem $|AB|=5$.')

t('8', 'otwarte', 3, 'IV', 'VIII.R1 VIII.11', 'W trapez równoramienny o podstawach długości $a$ i $b$, gdzie $a>b$, wpisano okrąg.\n\n**Wykaż, że promień tego okręgu jest równy** $\\dfrac{\\sqrt{ab}}2$.',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Obliczenie wysokości trapezu: $h^2=ab$.'}, {'pkt': 1, 'kryterium': 'Długość ramienia $\\frac{a+b}2$ z warunku opisania czworokąta na okręgu.'}],
  odpowiedz='dowód',
  hint=['W czworokącie opisanym na okręgu sumy długości przeciwległych boków są równe. Oblicz stąd długość ramienia.', 'Poprowadź wysokość z końca krótszej podstawy: odcina ona odcinek długości $\\frac{a-b}2$. Średnica okręgu jest równa wysokości trapezu.'],
  rozwiazanie='Ramię $c$ spełnia $2c=a+b$, więc $c=\\frac{a+b}2$. Z twierdzenia Pitagorasa $h^2=\\left(\\frac{a+b}2\\right)^2-\\left(\\frac{a-b}2\\right)^2=ab$. Okrąg jest styczny do obu podstaw, więc $2r=h=\\sqrt{ab}$, czyli $r=\\frac{\\sqrt{ab}}2$.')

t('9', 'otwarte', 4, 'III', 'IX.R2 IX.3 IX.4', 'Dane są okręgi $\\mathcal O_1:\\ x^2+y^2=25$ oraz $\\mathcal O_2:\\ (x-4)^2+(y-2)^2=5$.\n\n**Oblicz współrzędne punktów wspólnych tych okręgów i wykaż, że odcinek łączący te punkty jest średnicą okręgu $\\mathcal O_2$.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Punkty $(3,4)$ i $(5,0)$ oraz pełne uzasadnienie, że łączy je średnica okręgu $\\mathcal O_2$.'}, {'pkt': 3, 'kryterium': 'Oba punkty wspólne: $(3,4)$ i $(5,0)$.'}, {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą, np. $x^2-8x+15=0$.'}, {'pkt': 1, 'kryterium': 'Równanie prostej przechodzącej przez punkty wspólne: $2x+y=10$.'}],
  odpowiedz='Punkty $(3,4)$ i $(5,0)$; dowód',
  hint=['Rozwiń drugie równanie i odejmij równania stronami. Zostanie równanie prostej.', 'Po podstawieniu $y=10-2x$ otrzymasz $x^2-8x+15=0$. Porównaj środek odcinka ze środkiem okręgu $\\mathcal O_2$.'],
  rozwiazanie='$x^2+y^2-8x-4y+15=0$ i $x^2+y^2=25$ dają $2x+y=10$. Stąd $x^2+(10-2x)^2=25\\iff x^2-8x+15=0$, czyli $x=3$, $y=4$ lub $x=5$, $y=0$. Środkiem odcinka jest $\\left(\\frac{3+5}2,\\frac{4+0}2\\right)=(4,2)$, czyli środek okręgu $\\mathcal O_2$, więc ta cięciwa jest średnicą.')

t('10', 'otwarte', 4, 'III', 'X.R5 X.5', 'Dany jest sześcian $ABCDEFGH$ o krawędzi długości $6$. Punkty $K$, $L$, $M$ są środkami krawędzi $AB$, $BC$ i $CG$ (zobacz rysunek). Sześcian przecięto płaszczyzną $KLM$.\n\n**Narysuj otrzymany przekrój, uzasadnij, że jest on sześciokątem foremnym, i oblicz jego pole.** ' + Z, rysunek=fig10(),
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny rysunek, uzasadnienie i pole $27\\sqrt3$.'}, {'pkt': 3, 'kryterium': 'Uzasadnienie, że przekrój jest sześciokątem foremnym o boku $3\\sqrt2$.'}, {'pkt': 2, 'kryterium': 'Równe boki przekroju długości $3\\sqrt2$, bez uzasadnienia równości kątów.'}, {'pkt': 1, 'kryterium': 'Poprawny przekrój: sześciokąt, którego wierzchołki są środkami krawędzi $AB$, $BC$, $CG$, $GH$, $HE$, $EA$.'}],
  odpowiedz='$27\\sqrt3$',
  hint=['Płaszczyzna przecina przeciwległe ściany sześcianu wzdłuż odcinków równoległych. Zacznij od odcinków $KL$ i $LM$.', 'Wierzchołki przekroju są środkami sześciu krawędzi. Każdy bok jest połową przekątnej ściany.'],
  rozwiazanie='Przekrój ma wierzchołki w środkach krawędzi $AB$, $BC$, $CG$, $GH$, $HE$, $EA$. Każdy bok jest równy $\\frac12\\cdot6\\sqrt2=3\\sqrt2$, a każdy wierzchołek jest odległy od środka sześcianu o $3\\sqrt2$. Sześciokąt składa się więc z sześciu trójkątów równobocznych o boku $3\\sqrt2$, czyli jest foremny. $P=6\\cdot\\frac{(3\\sqrt2)^2\\sqrt3}4=27\\sqrt3$.')

t('11', 'otwarte', 3, 'IV', 'XI.R1 XI.R2', 'Rozważamy liczby naturalne pięciocyfrowe, w których każda cyfra, począwszy od drugiej, jest większa od poprzedniej (na przykład $13\\,479$), oraz takie, w których każda cyfra, począwszy od drugiej, jest mniejsza od poprzedniej (na przykład $97\\,430$).\n\n**Oblicz, ile jest wszystkich takich liczb.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $378$.'}, {'pkt': 2, 'kryterium': 'Poprawna liczba liczb jednego rodzaju: $\\binom95=126$ (cyfry rosnące) albo $\\binom{10}5=252$ (cyfry malejące).'}, {'pkt': 1, 'kryterium': 'Spostrzeżenie, że wybór pięciu różnych cyfr wyznacza dokładnie jedną liczbę o cyfrach rosnących albo malejących.'}],
  odpowiedz='$378$',
  hint=['Wybierz pięć różnych cyfr. Na ile sposobów można je ustawić rosnąco?', 'Sprawdź, w którym z dwóch rodzajów liczb może wystąpić cyfra $0$.'],
  rozwiazanie='Rosnące: zero nie może wystąpić, więc wybieramy $5$ z $9$ cyfr: $\\binom95=126$. Malejące: zero może stać na końcu, więc wybieramy $5$ z $10$ cyfr: $\\binom{10}5=252$. Razem $378$.')

t('12', 'otwarte', 4, 'III', 'XII.R2', 'Ada i Bruno grają w tenisa stołowego. Mecz wygrywa osoba, która pierwsza wygra trzy sety. Ada wygrywa każdy set z prawdopodobieństwem $\\frac23$, niezależnie od wyników pozostałych setów. Seta nie można zremisować.\n\n**Oblicz prawdopodobieństwo zdarzenia polegającego na tym, że Ada wygra mecz.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac{64}{81}$.'}, {'pkt': 3, 'kryterium': 'Poprawne prawdopodobieństwa wygranej w trzech, czterech i pięciu setach: $\\frac8{27}$, $\\frac8{27}$, $\\frac{16}{81}$.'}, {'pkt': 2, 'kryterium': 'Poprawne prawdopodobieństwo wygranej w czterech albo w pięciu setach.'}, {'pkt': 1, 'kryterium': 'Podział na przypadki według liczby setów albo prawdopodobieństwo wygranej w trzech setach: $\\frac8{27}$.'}],
  odpowiedz='$\\frac{64}{81}$',
  hint=['Mecz może trwać trzy, cztery albo pięć setów. Kto wygrywa ostatni set, jeśli mecz wygrywa Ada?', 'Gdy mecz kończy się w czwartym secie, Ada wygrywa dokładnie dwa z trzech pierwszych setów, a potem czwarty.'],
  rozwiazanie='$\\left(\\frac23\\right)^3+\\binom32\\left(\\frac23\\right)^2\\frac13\\cdot\\frac23+\\binom42\\left(\\frac23\\right)^2\\left(\\frac13\\right)^2\\cdot\\frac23=\\frac8{27}+\\frac8{27}+\\frac{16}{81}=\\frac{64}{81}$.')

t('13', 'otwarte', 4, 'IV', 'XIII.R2 XIII.R4 XIII.R5', 'Funkcja $f$ jest określona wzorem $f(x)=x^3+x-3$ dla każdej liczby rzeczywistej $x$.\n\n**Wykaż, że funkcja $f$ ma dokładnie jedno miejsce zerowe $x_0$. Wyznacz dwie liczby różniące się o $0{,}1$, zapisane z jedną cyfrą po przecinku, między którymi leży $x_0$.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Pełne rozumowanie oraz wynik $1{,}2<x_0<1{,}3$.'}, {'pkt': 3, 'kryterium': 'Pełny dowód, że miejsce zerowe jest dokładnie jedno.'}, {'pkt': 2, 'kryterium': 'Uzasadnienie istnienia miejsca zerowego: ciągłość funkcji w całym przedziale i wartości różnych znaków na jego końcach, np. w $[1,2]$: $f(1)<0<f(2)$.'}, {'pkt': 1, 'kryterium': 'Uzasadnienie, że $f$ jest rosnąca, np. $f\'(x)=3x^2+1>0$, albo wskazanie dwóch argumentów, dla których $f$ ma wartości różnych znaków.'}],
  odpowiedz='$1{,}2<x_0<1{,}3$; dowód',
  hint=['Są tu dwie sprawy: istnienie miejsca zerowego (własność Darboux) i jego jedyność (monotoniczność).', 'Oblicz $f(1)$ i $f(2)$, a potem sprawdzaj znaki wartości w punktach pośrednich, np. $f(1{,}2)$ i $f(1{,}3)$.'],
  rozwiazanie='$f\'(x)=3x^2+1>0$, więc $f$ jest rosnąca i ma najwyżej jedno miejsce zerowe. Wielomian $f$ jest określony i ciągły w całym zbiorze $\\mathbb{R}$, więc także w przedziale $[1{,}2;\\,1{,}3]$. Ponadto $f(1{,}2)=-0{,}072<0$ i $f(1{,}3)=0{,}497>0$. Z własności Darboux wynika, że istnieje $x_0\\in(1{,}2;\\,1{,}3)$, dla którego $f(x_0)=0$.')

# ---------- sprawdzenie wyników ----------
n1, p = [], 1.0
for n in range(2, 1001):
    p *= math.log(n + 1) / math.log(n)
    if abs(p - round(p)) < 1e-9: n1.append(n)
assert n1 == [2 ** k - 1 for k in range(2, 10)] and len(n1) == 8
assert 3 * 1 == 3 and 3 * -2 == -6
for i in range(-600, 601):
    x = Fr(i, 100)
    if x != 1: assert (3 / (x - 1) >= x + 1) == (x <= -2 or 1 < x <= 2)
for i in range(-1000, 1001):
    m = Fr(i, 100); D = m * m - m - 2; ok = D > 0 and float(m) - math.sqrt(float(D)) > 1 + 1e-12
    assert ok == (2 < m < 3), m
assert [(x, (x + 1) // (x - 3)) for x in range(-500, 500) if x != 3 and (x + 1) % (x - 3) == 0] == [(-1, 0), (1, -1), (2, -3), (4, 5), (5, 3), (7, 2)]
for n in (1, 2, 7, 50): assert Fr(sum(range(1, 2 * n, 2)), sum(range(2, 3 * n, 3))) == Fr(2 * n, 3 * n + 1)
kat = lambda a, b, c: math.acos((b * b + c * c - a * a) / (2 * b * c))   # kąt naprzeciw boku a
assert math.isclose(kat(6, 4, 5), 2 * kat(4, 6, 5)) and not math.isclose(kat(6, 4, 4), 2 * kat(4, 6, 4), rel_tol=1e-3)
for a, b in ((8, 2), (9, 4), (7, 3)): assert math.isclose(math.sqrt(((a + b) / 2) ** 2 - ((a - b) / 2) ** 2) / 2, math.sqrt(a * b) / 2)
for x, y in ((3, 4), (5, 0)): assert x * x + y * y == 25 and (x - 4) ** 2 + (y - 2) ** 2 == 5
W = [(3, 0, 0), (6, 3, 0), (6, 6, 3), (3, 6, 6), (0, 3, 6), (0, 0, 3)]
for i in range(6):
    assert W[i][0] - W[i][1] + W[i][2] == 3 and math.isclose(math.dist(W[i], W[i - 1]), 3 * math.sqrt(2)) and math.isclose(math.dist(W[i], (3, 3, 3)), 3 * math.sqrt(2))
assert math.isclose(6 * 18 * math.sqrt(3) / 4, 27 * math.sqrt(3))
s = [str(n) for n in range(10000, 100000)]
assert sum(all(a < b for a, b in zip(q, q[1:])) for q in s) == 126 and sum(all(a > b for a, b in zip(q, q[1:])) for q in s) == 252
assert sum((Fr(2, 3) ** sum(q)) * (Fr(1, 3) ** (5 - sum(q))) for q in itertools.product((0, 1), repeat=5) if sum(q) >= 3) == Fr(64, 81)
f13 = lambda x: x ** 3 + x - 3
assert f13(Fr(12, 10)) == Fr(-72, 1000) and f13(Fr(13, 10)) == Fr(497, 1000)
A.zapisz()
