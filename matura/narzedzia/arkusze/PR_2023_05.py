#!/usr/bin/env python3
"""Arkusz PR maj 2023 (termin główny, formuła 2023) → matura/data/arkusze/PR-2023-05.json.
Treść i zasady oceniania: CKE (MMAP-R0-100-2305). Podpowiedzi, rozwiązania skrócone i rysunki: Q Matura."""
import math
from wspolne import Arkusz
from rysunki import Svg

A = Arkusz('PR-2023-05', 'Matura PR, maj 2023', 'CKE, egzamin maturalny z matematyki (formuła 2023), poziom rozszerzony, maj 2023, zad. ', poziom='PR', kolejnosc=8)
t = A.task
Z = 'Zapisz obliczenia.'


def fig5():
    k = 60; P = lambda x, y: (40 + x * k, 210 - y * k)
    B_, A_, C = (0, 0), (0, 4 * .9), (4 * .9 * math.sqrt(3), 0)
    Bp, Ap, Cp = P(*B_), P(*A_), P(*C)
    # spodek wysokości z B na AC
    ax, ay = A_; cx, cy = C; dx, dy = cx - ax, cy - ay; u = -(ax * dx + ay * dy) / (dx * dx + dy * dy); Dd = (ax + u * dx, ay + u * dy)
    K, L = (0, .9), (.9, 0); s = Svg(300, 240)
    s.poly([Ap, Bp, Cp]); s.line(Bp, P(*Dd)); s.line(P(*K), P(*L))
    for p, n_, dx_, dy_ in ((A_, 'A', -10, 0), (B_, 'B', -10, 14), (C, 'C', 10, 14), (Dd, 'D', 8, -6), (K, 'K', -12, 4), (L, 'L', 2, 16)):
        q = P(*p); s.text((q[0] + dx_, q[1] + dy_), n_)
    return s.svg()


def fig7():
    s = Svg(280, 260); a = 150; ox, oy = 40, 220; dx, dy = 60, -45
    A_, B_, C_, D_ = (ox, oy), (ox + a, oy), (ox + a + dx, oy + dy), (ox + dx, oy + dy)
    E, F, G, H = [(p[0], p[1] - a) for p in (A_, B_, C_, D_)]
    S = ((A_[0] + H[0]) / 2, (A_[1] + H[1]) / 2)
    s.poly([A_, B_, F, E]); s.poly([B_, C_, G, F]); s.line(E, H); s.line(H, G)
    s.line(A_, D_, dash=True); s.line(D_, C_, dash=True); s.line(D_, H, dash=True)
    s.line(A_, H, dash=True, w=1); s.line(D_, E, dash=True, w=1); s.line(S, B_, w=1); s.line(B_, H, w=1)
    for p, n_, ddx, ddy in ((A_, 'A', -10, 14), (B_, 'B', 8, 14), (C_, 'C', 10, 4), (D_, 'D', -12, 0), (E, 'E', -10, -4), (F, 'F', 8, -6), (G, 'G', 10, -4), (H, 'H', -4, -8), (S, 'S', -12, 0)):
        s.text((p[0] + ddx, p[1] + ddy), n_)
    return s.svg()


t('1', 'otwarte', 2, 'II', 'V.13',
  'W chwili początkowej ($t=0$) masa substancji jest równa $4$ gramom. Po każdej kolejnej dobie ubywa $19\\%$ masy, jaka była na koniec doby poprzedniej. Dla każdej liczby całkowitej $t\\ge0$ funkcja $m(t)$ określa masę substancji w gramach po $t$ pełnych dobach.\n\n**Wyznacz wzór funkcji $m(t)$. Oblicz, po ilu pełnych dobach masa tej substancji będzie po raz pierwszy mniejsza od $1{,}5$ grama.** ' + Z,
  schemat=[{'pkt': 2, 'kryterium': 'Wzór $m(t)=4\\cdot0{,}81^t$ i wynik: po $5$ dobach.'}, {'pkt': 1, 'kryterium': 'Wzór $m(t)=4\\cdot0{,}81^t$.'}],
  uwagi=['Jedyny błąd to wzór $4\\cdot0{,}81^{t-1}$ z konsekwentnym wynikiem: 1 pkt.'],
  odpowiedz='$m(t)=4\\cdot0{,}81^t$; po $5$ dobach', hint=['Po każdej dobie zostaje $81\\%$ masy: mnożymy przez $0{,}81$.', 'Szukaj najmniejszego $t$, dla którego $0{,}81^t\\lt0{,}375$; policz kolejne potęgi.'],
  rozwiazanie='$m(t)=4\\cdot0{,}81^t$. $m(4)=4\\cdot0{,}4305\\approx1{,}72$, $m(5)=4\\cdot0{,}3487\\approx1{,}39\\lt1{,}5$. Odpowiedź: po $5$ dobach.')

t('2', 'otwarte', 3, 'III', 'XII.R2',
  'Tomek i Romek rozgrywają pięć partii szachów. Prawdopodobieństwo wygrania pojedynczej partii przez Tomka jest równe $\\frac14$.\n\n**Oblicz prawdopodobieństwo wygrania przez Tomka co najmniej czterech z pięciu partii.** Wynik podaj w postaci ułamka zwykłego nieskracalnego. ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $\\frac1{64}$.'}, {'pkt': 2, 'kryterium': 'Zapis $\\binom54\\left(\\frac14\\right)^4\\cdot\\frac34+\\binom55\\left(\\frac14\\right)^5$.'},
           {'pkt': 1, 'kryterium': 'Prawdopodobieństwa sukcesu i porażki w jednej partii: $p=\\frac14$, $q=\\frac34$.'}],
  odpowiedz='$\\frac{1}{64}$', hint=['Schemat Bernoullego: $n=5$, $p=\\frac14$.', '„Co najmniej cztery” to dokładnie cztery albo pięć.'],
  rozwiazanie='$P=5\\cdot\\frac{1}{256}\\cdot\\frac34+\\frac1{1024}=\\frac{15+1}{1024}=\\frac1{64}$.')

t('3', 'otwarte', 3, 'IV', 'XIII.R2 XIII.R3',
  'Funkcja $f$ jest określona wzorem $f(x)=\\dfrac{3x^2-2x}{x^2+2x+8}$ dla każdej liczby rzeczywistej $x$. Punkt $P=(x_0,3)$ należy do wykresu funkcji $f$.\n\n**Oblicz $x_0$ oraz wyznacz równanie stycznej do wykresu funkcji $f$ w punkcie $P$.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $x_0=-3$ oraz $y=-\\frac8{11}x+\\frac9{11}$.'}, {'pkt': 2, 'kryterium': 'Obliczenie $x_0=-3$ i pochodnej funkcji $f$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $x_0=-3$.'}],
  uwagi=['Błędny wzór na pochodną ilorazu: co najwyżej 1 pkt.'],
  odpowiedz='$x_0=-3$, $y=-\\frac8{11}x+\\frac9{11}$', hint=['$f(x_0)=3$: $3x^2-2x=3x^2+6x+24$.', 'Styczna: $y=f\'(x_0)(x-x_0)+3$; licz pochodną ilorazu.'],
  rozwiazanie='$-8x_0=24$, $x_0=-3$. $f\'(-3)=\\frac{(-20)\\cdot11-33\\cdot(-4)}{121}=-\\frac{8}{11}$. Styczna: $y=-\\frac8{11}(x+3)+3=-\\frac8{11}x+\\frac9{11}$.')

t('4', 'otwarte', 3, 'IV', 'II.R3',
  'Liczby rzeczywiste $x$ oraz $y$ spełniają jednocześnie równanie $x+y=4$ i nierówność $$x^3-x^2y\\le xy^2-y^3 .$$\n**Wykaż, że** $x=2$ oraz $y=2$.',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie: postać $(x-y)^2(x+y)\\le0$ (lub równoważna) i wniosek $x=y=2$.'},
           {'pkt': 2, 'kryterium': 'Nierówność kwadratowa z jedną niewiadomą, np. $4(x-2)^2\\le0$ albo $(x-y)^2\\le0$.'},
           {'pkt': 1, 'kryterium': 'Podstawienie $y=4-x$ i nierówność z jedną niewiadomą.'}],
  odpowiedz='dowód', hint=['Przenieś wszystko na lewą stronę i grupuj: $x^2(x-y)-y^2(x-y)$.', '$(x-y)(x^2-y^2)=(x-y)^2(x+y)$, a $x+y=4\\gt0$.'],
  rozwiazanie='$x^3-x^2y-xy^2+y^3=(x-y)^2(x+y)=4(x-y)^2\\le0$, więc $x=y$, a z $x+y=4$: $x=y=2$.')

t('5', 'otwarte', 3, 'IV', 'VIII.R3',
  'Dany jest trójkąt prostokątny $ABC$, w którym $|\\sphericalangle ABC|=90^\\circ$ oraz $|\\sphericalangle CAB|=60^\\circ$. Punkty $K$ i $L$ leżą na bokach – odpowiednio – $AB$ i $BC$ tak, że $|BK|=|BL|=1$. Odcinek $KL$ przecina wysokość $BD$ tego trójkąta w punkcie $N$, a ponadto $|AD|=2$.\n\n**Wykaż, że** $|ND|=\\sqrt3+1$.',
  rysunek=fig5(),
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Obliczenie $|BN|=\\sqrt3-1$.'},
           {'pkt': 1, 'kryterium': 'Równanie z niewiadomą $x=|BN|$, np. $\\frac12x\\sin60^\\circ+\\frac12x\\sin30^\\circ=\\frac12$ (suma pól).'}],
  uwagi=['Przybliżenia dziesiętne nie są akceptowane.'],
  odpowiedz='dowód', hint=['$|AB|=\\frac{|AD|}{\\cos60^\\circ}=4$, $|BD|=|AB|\\sin60^\\circ=2\\sqrt3$.', '$BN$ dzieli trójkąt $KBL$ (pole $\\frac12$) na dwa trójkąty z kątami $30^\\circ$ i $60^\\circ$ przy $B$.'],
  rozwiazanie='$|BD|=2\\sqrt3$. $\\frac12x\\cdot\\frac{\\sqrt3}2+\\frac12x\\cdot\\frac12=\\frac12\\Rightarrow x=\\frac{2}{\\sqrt3+1}=\\sqrt3-1$. $|ND|=2\\sqrt3-(\\sqrt3-1)=\\sqrt3+1$.')

t('6', 'otwarte', 3, 'IV', 'VII.R6',
  '**Rozwiąż równanie**\n$$4\\sin(4x)\\cos(6x)=2\\sin(10x)+1 .$$\n' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $x=-\\frac\\pi{12}+k\\pi$ oraz $x=\\frac{7\\pi}{12}+k\\pi$, $k\\in\\mathbb Z$.'},
           {'pkt': 2, 'kryterium': 'Postać $\\sin2x=-\\frac12$.'}, {'pkt': 1, 'kryterium': 'Wzór na sinus sumy: $\\sin10x=\\sin6x\\cos4x+\\cos6x\\sin4x$.'}],
  odpowiedz='$x=-\\frac\\pi{12}+k\\pi\\ \\vee\\ x=\\frac{7\\pi}{12}+k\\pi$', hint=['$2\\sin4x\\cos6x=\\sin10x-\\sin2x$.', 'Po podstawieniu wyrazy z $\\sin10x$ się skracają.'],
  rozwiazanie='$2(\\sin10x-\\sin2x)=2\\sin10x+1\\iff\\sin2x=-\\frac12\\iff2x=-\\frac\\pi6+2k\\pi\\vee2x=\\frac{7\\pi}6+2k\\pi$.')

t('7', 'otwarte', 4, 'IV', 'X.1 X.R5',
  'Dany jest sześcian $ABCDEFGH$ o krawędzi długości $6$. Punkt $S$ jest punktem przecięcia przekątnych $AH$ i $DE$ ściany bocznej $ADHE$.\n\n**Oblicz wysokość trójkąta $SBH$ poprowadzoną z punktu $S$ na bok $BH$.** ' + Z,
  rysunek=fig7(),
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\sqrt6$.'}, {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą (długością wysokości), np. z podobieństwa trójkątów albo z pola trójkąta $SBH$.'},
           {'pkt': 2, 'kryterium': 'Długości boków trójkąta $SBH$: $|HS|=3\\sqrt2$, $|HB|=6\\sqrt3$, $|SB|=3\\sqrt6$.'}, {'pkt': 1, 'kryterium': 'Długość jednego z odcinków $BH$, $HS$, $BS$.'}],
  odpowiedz='$\\sqrt6$', hint=['$|HB|=6\\sqrt3$ (przekątna sześcianu), $|HS|=3\\sqrt2$; $|SB|$ z trójkąta prostokątnego $SAB$.', 'Sprawdź, czy trójkąt $SBH$ jest prostokątny, albo licz pole na dwa sposoby.'],
  rozwiazanie='$|HS|=3\\sqrt2$, $|HB|=6\\sqrt3$, $|SB|=\\sqrt{36+18}=3\\sqrt6$. $\\cos\\sphericalangle BHS=\\frac{108+18-54}{2\\cdot6\\sqrt3\\cdot3\\sqrt2}=\\frac{2}{\\sqrt6}$, więc $\\sin\\sphericalangle BHS=\\frac1{\\sqrt3}$ i $h=|HS|\\sin\\sphericalangle BHS=\\frac{3\\sqrt2}{\\sqrt3}=\\sqrt6$.')

t('8', 'otwarte', 4, 'III', 'VIII.R1',
  'Czworokąt $ABCD$, w którym $|BC|=4$ i $|CD|=5$, jest opisany na okręgu. Przekątna $AC$ tego czworokąta tworzy z bokiem $BC$ kąt o mierze $60^\\circ$, a z bokiem $AB$ – kąt ostry, którego sinus jest równy $\\frac14$.\n\n**Oblicz obwód czworokąta $ABCD$.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $16\\sqrt3+10$.'}, {'pkt': 3, 'kryterium': 'Obliczenie $|AB|=8\\sqrt3$ i zapis $Ob=2(|AB|+|CD|)$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie $|AB|=8\\sqrt3$.'}, {'pkt': 1, 'kryterium': 'Twierdzenie sinusów dla trójkąta $ABC$, np. $\\frac{|AB|}{\\sin60^\\circ}=\\frac{4}{1/4}$.'}],
  odpowiedz='$16\\sqrt3+10$', hint=['W trójkącie $ABC$ kąt przy $C$ ma $60^\\circ$, a sinus kąta przy $A$ jest równy $\\frac14$ – twierdzenie sinusów.', 'Czworokąt opisany na okręgu: $|AB|+|CD|=|BC|+|AD|$, więc obwód to $2(|AB|+|CD|)$.'],
  rozwiazanie='$\\frac{|AB|}{\\sin60^\\circ}=\\frac{|BC|}{\\sin\\sphericalangle BAC}=16\\Rightarrow|AB|=8\\sqrt3$. Obwód: $2(8\\sqrt3+5)=16\\sqrt3+10$.')

t('9', 'otwarte', 4, 'III', 'II.1 III.R4',
  '**Rozwiąż nierówność**\n$$\\sqrt{x^2+4x+4}\\lt\\frac{25}3-\\sqrt{x^2-6x+9} .$$\n' + Z + ' Wskazówka: $\\sqrt{a^2}=|a|$ dla każdej liczby rzeczywistej $a$.',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x\\in\\left(-\\frac{11}3,\\frac{14}3\\right)$.'}, {'pkt': 3, 'kryterium': 'Rozwiązanie nierówności w dwóch przedziałach.'},
           {'pkt': 2, 'kryterium': 'Zapis nierówności bez wartości bezwzględnej w rozważanych przedziałach.'}, {'pkt': 1, 'kryterium': 'Postać $|x+2|\\lt\\frac{25}3-|x-3|$.'}],
  odpowiedz='$x\\in\\left(-\\frac{11}3,\\frac{14}3\\right)$', hint=['Pod pierwiastkami są kwadraty: $(x+2)^2$ i $(x-3)^2$.', 'Rozważ przedziały wyznaczone przez $-2$ i $3$; w środkowym lewa strona to $5$.'],
  rozwiazanie='$|x+2|+|x-3|\\lt\\frac{25}3$. $x\\lt-2$: $-2x+1\\lt\\frac{25}3$, $x\\gt-\\frac{11}3$. $-2\\le x\\lt3$: $5\\lt\\frac{25}3$ – zawsze. $x\\ge3$: $2x-1\\lt\\frac{25}3$, $x\\lt\\frac{14}3$.')

t('10', 'otwarte', 4, 'III', 'VI.R2',
  'Określamy kwadraty $K_1,K_2,K_3,\\ldots$: $K_1$ jest kwadratem o boku $a$, a dla $n\\ge2$ kwadrat $K_n$ ma każdy wierzchołek na innym boku kwadratu $K_{n-1}$, dzielący ten bok w stosunku $1:3$. Obwody wszystkich kwadratów tworzą nieskończony ciąg geometryczny.\n\n**Oblicz sumę wszystkich wyrazów tego ciągu.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac{8(4+\\sqrt{10})a}{3}$.'}, {'pkt': 3, 'kryterium': 'Zapis $L=4a\\left(1+\\frac{\\sqrt{10}}4+\\frac{10}{16}+\\ldots\\right)$.'},
           {'pkt': 2, 'kryterium': 'Iloraz ciągu: $q=\\frac{\\sqrt{10}}4$.'}, {'pkt': 1, 'kryterium': 'Bok drugiego kwadratu: $a_2=\\frac{\\sqrt{10}}4a$.'}],
  uwagi=['Suma długości boków (po jednym z kwadratu) zamiast obwodów: co najwyżej 3 pkt.'],
  odpowiedz='$\\frac{8(4+\\sqrt{10})}{3}a$', hint=['Bok $K_2$ to przeciwprostokątna trójkąta o przyprostokątnych $\\frac a4$ i $\\frac{3a}4$.', 'Iloraz $q=\\frac{\\sqrt{10}}4\\lt1$; suma szeregu: $\\frac{4a}{1-q}$.'],
  rozwiazanie='$a_2=a\\sqrt{\\frac1{16}+\\frac9{16}}=\\frac{\\sqrt{10}}4a$, $L=\\frac{4a}{1-\\frac{\\sqrt{10}}4}=\\frac{16a}{4-\\sqrt{10}}=\\frac{16(4+\\sqrt{10})a}{6}=\\frac{8(4+\\sqrt{10})a}{3}$.')

t('11', 'otwarte', 5, 'III', 'III.R3 III.R5',
  '**Wyznacz wszystkie wartości parametru $m\\ne2$, dla których równanie** $$x^2+4x-\\frac{m-3}{m-2}=0$$ **ma dwa różne rozwiązania rzeczywiste $x_1$, $x_2$ spełniające warunek** $x_1^3+x_2^3\\gt-28$. ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in\\left(\\frac{11}5,\\frac94\\right)$.'}, {'pkt': 4, 'kryterium': 'Oba warunki poprawnie, błąd w części wspólnej.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie nierówności z warunku $x_1^3+x_2^3\\gt-28$: $m\\in\\left(2,\\frac94\\right)$ (z $\\Delta\\gt0$: 4 pkt).'},
           {'pkt': 2, 'kryterium': 'Nierówność z jedną niewiadomą $m$, np. $-64-12\\cdot\\frac{m-3}{m-2}\\gt-28$.'},
           {'pkt': 1, 'kryterium': 'Rozwiązanie $\\Delta\\gt0$: $m\\in(-\\infty,2)\\cup\\left(\\frac{11}5,+\\infty\\right)$.'}],
  uwagi=['Schemat CKE: $\\Delta\\gt0$ (1 pkt), warunek z pierwiastkami (3 pkt), część wspólna (1 pkt).'],
  odpowiedz='$m\\in\\left(\\frac{11}5,\\frac94\\right)$', hint=['$x_1^3+x_2^3=(x_1+x_2)^3-3x_1x_2(x_1+x_2)$; $x_1+x_2=-4$, $x_1x_2=-\\frac{m-3}{m-2}$.', 'Nierówności z ułamkiem rozwiązuj, mnożąc przez $(m-2)^2$ albo badając znak ilorazu.'],
  rozwiazanie='$\\Delta=\\frac{20m-44}{m-2}\\gt0\\iff m\\lt2\\vee m\\gt\\frac{11}5$. $-64-\\frac{12(m-3)}{m-2}\\gt-28\\iff\\frac{4m-9}{m-2}\\lt0\\iff m\\in\\left(2,\\frac94\\right)$. Część wspólna: $\\left(\\frac{11}5,\\frac94\\right)$.')

W12 = 'Funkcja $f$ jest określona wzorem $f(x)=81^{\\log_3x}+\\dfrac{2\\cdot\\log_2\\sqrt{27}\\cdot\\log_32}{3}\\cdot x^2-6x$ dla każdej liczby dodatniej $x$.'

t('12.1', 'otwarte', 2, 'IV', 'I.R1 I.9',
  '**Wykaż, że** dla każdej liczby dodatniej $x$ wyrażenie $81^{\\log_3x}+\\frac{2\\cdot\\log_2\\sqrt{27}\\cdot\\log_32}{3}\\cdot x^2-6x$ można równoważnie przekształcić do postaci $x^4+x^2-6x$.',
  wstep=W12,
  schemat=[{'pkt': 2, 'kryterium': 'Poprawne przekształcenie do postaci $x^4+x^2-6x$.'}, {'pkt': 1, 'kryterium': 'Zastosowanie $a^{\\log_ab}=b$: $81^{\\log_3x}=x^4$, albo obliczenie współczynnika przy $x^2$.'}],
  odpowiedz='dowód', hint=['$81^{\\log_3x}=\\left(3^{\\log_3x}\\right)^4$.', '$\\log_2\\sqrt{27}=\\frac32\\log_23$, a $\\log_23\\cdot\\log_32=1$.'],
  rozwiazanie='$81^{\\log_3x}=x^4$, $\\frac{2\\cdot\\frac32\\log_23\\cdot\\log_32}{3}=1$, więc $f(x)=x^4+x^2-6x$.')

t('12.2', 'otwarte', 4, 'IV', 'XIII.R3 XIII.R4',
  '**Oblicz najmniejszą wartość funkcji $f$.** ' + Z + ' Wskazówka: przyjmij, że $f(x)=x^4+x^2-6x$ dla $x\\gt0$.',
  wstep=W12,
  schemat=[{'pkt': 4, 'kryterium': 'Uzasadnienie minimum dla $x=1$ i wartość najmniejsza $f(1)=-4$.'}, {'pkt': 3, 'kryterium': 'Uzasadnienie (np. monotoniczność), że minimum jest dla $x=1$.'},
           {'pkt': 2, 'kryterium': 'Rozwiązanie równania $4x^3+2x-6=0$: $x=1$.'}, {'pkt': 1, 'kryterium': 'Pochodna: $f\'(x)=4x^3+2x-6$.'}],
  odpowiedz='$-4$', hint=['$f\'(x)=4x^3+2x-6$; zgadnij pierwiastek.', '$4x^3+2x-6=(x-1)(4x^2+4x+6)$, a drugi czynnik jest dodatni.'],
  rozwiazanie='$f\'(x)=2(x-1)(2x^2+2x+3)$: ujemna dla $x\\in(0,1)$, dodatnia dla $x\\gt1$. Minimum: $f(1)=1+1-6=-4$.')

t('13', 'otwarte', 6, 'IV', 'VII.R5 IX.R3',
  'W kartezjańskim układzie współrzędnych prosta $l$ o równaniu $x-y-2=0$ przecina parabolę $y=4x^2-7x+1$ w punktach $A$ oraz $B$. Odcinek $AB$ jest średnicą okręgu $\\mathcal O$. Punkt $C$ leży na okręgu $\\mathcal O$ nad prostą $l$, a kąt $BAC$ jest ostry i ma miarę $\\alpha$ taką, że $\\operatorname{tg}\\alpha=\\frac13$.\n\n**Oblicz współrzędne punktu $C$.** ' + Z,
  schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik: $C=\\left(\\frac{11}{10},-\\frac3{10}\\right)$.'},
           {'pkt': 5, 'kryterium': 'Układ: równanie prostej $AC$ i równanie okręgu (lub równoważny).'},
           {'pkt': 4, 'kryterium': 'Jedno z tych równań, np. prosta $AC$: $y=2\\left(x-\\frac12\\right)-\\frac32$ albo okrąg $(x-1)^2+(y+1)^2=\\frac12$.'},
           {'pkt': 3, 'kryterium': 'Współczynnik kierunkowy prostej $AC$: $2$, oraz punkty $A$ i $B$.'},
           {'pkt': 2, 'kryterium': 'Punkty $A=\\left(\\frac12,-\\frac32\\right)$, $B=\\left(\\frac32,-\\frac12\\right)$.'},
           {'pkt': 1, 'kryterium': 'Równanie $4x^2-8x+3=0$ dla pierwszych współrzędnych punktów wspólnych.'}],
  odpowiedz='$C=\\left(\\frac{11}{10},-\\frac{3}{10}\\right)$', hint=['Punkty wspólne: $4x^2-7x+1=x-2$. Który z nich to $A$, rozstrzyga rysunek: $A$ leży niżej.', 'Prosta $AB$ ma nachylenie $45^\\circ$; prosta $AC$ tworzy z nią kąt $\\alpha$, $\\operatorname{tg}\\alpha=\\frac13$, więc $\\operatorname{tg}$ jej kąta nachylenia to $\\frac{1+\\frac13}{1-\\frac13}=2$.'],
  rozwiazanie='$A=\\left(\\frac12,-\\frac32\\right)$, $B=\\left(\\frac32,-\\frac12\\right)$, środek $(1,-1)$, $r^2=\\frac12$. Prosta $AC$: $y=2x-\\frac52$. Z okręgiem: $20x^2-32x+11=0$, $x=\\frac{11}{10}$ (drugi pierwiastek to $A$). $C=\\left(\\frac{11}{10},-\\frac3{10}\\right)$.')

# ---------- kontrola rachunków ----------
assert 4 * .81 ** 4 >= 1.5 > 4 * .81 ** 5
from fractions import Fraction as Fr
p = Fr(1, 4); assert 5 * p ** 4 * (1 - p) + p ** 5 == Fr(1, 64)
f = lambda x: (3 * x * x - 2 * x) / (x * x + 2 * x + 8); assert f(-3) == 3 and math.isclose((f(-3 + 1e-6) - f(-3 - 1e-6)) / 2e-6, -8 / 11, rel_tol=1e-6)
assert all((x ** 3 - x * x * (4 - x) <= x * (4 - x) ** 2 - (4 - x) ** 3) == (abs(x - 2) < 1e-12) for x in (0, 1, 2, 3, 2.5))
xx = math.sqrt(3) - 1; assert math.isclose(.5 * xx * math.sqrt(3) / 2 + .5 * xx * .5, .5) and math.isclose(2 * math.sqrt(3) - xx, math.sqrt(3) + 1)
g6 = lambda x: 4 * math.sin(4 * x) * math.cos(6 * x) - 2 * math.sin(10 * x) - 1; assert all(abs(g6(x)) < 1e-9 for x in (-math.pi / 12, 7 * math.pi / 12, 11 * math.pi / 12))
S, Bc, H = (0, 3, 3), (6, 0, 0), (0, 6, 6)
cr = lambda u, v: (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]); sub = lambda u, v: tuple(a - b for a, b in zip(u, v))
assert math.isclose(math.hypot(*cr(sub(Bc, H), sub(S, H))) / math.hypot(*sub(Bc, H)), math.sqrt(6))
assert math.isclose(4 / .25 * math.sqrt(3) / 2, 8 * math.sqrt(3))
s9 = lambda x: abs(x + 2) < 25 / 3 - abs(x - 3); assert all(s9(x) == (-11 / 3 < x < 14 / 3) for x in [i / 7 + .01 for i in range(-60, 60)])
q = math.sqrt(10) / 4; assert math.isclose(4 / (1 - q), 8 * (4 + math.sqrt(10)) / 3)
ok = lambda m: m != 2 and 16 + 4 * (m - 3) / (m - 2) > 0 and -64 - 12 * (m - 3) / (m - 2) > -28
assert all(ok(m) == (2.2 < m < 2.25) for m in [i / 400 for i in range(-400, 2000)] if abs(m - 2.2) > 1e-9 and abs(m - 2.25) > 1e-9)
assert math.isclose(81 ** math.log(2.7, 3), 2.7 ** 4) and math.isclose(2 * math.log2(27 ** .5) * math.log(2, 3) / 3, 1)
f12 = lambda x: x ** 4 + x * x - 6 * x; assert f12(1) == -4 and min(f12(i / 1000) for i in range(1, 4000)) >= -4
C = (1.1, -.3); assert math.isclose((C[0] - 1) ** 2 + (C[1] + 1) ** 2, .5) and C[1] > C[0] - 2
Ap = (.5, -1.5); assert math.isclose(math.atan(2) - math.atan(1), math.atan(1 / 3))

A.zapisz()
