#!/usr/bin/env python3
"""Arkusz PR maj 2022 (formuła 2015) → matura/data/arkusze/PR-2022-05S.json.
Treść i zasady oceniania: CKE (EMAP-R0-100-2205). Wymagania przypisane do podstawy z 2024 r. (w kluczu CKE – numeracja
podstawy z 2012 r., np. R1.2). Podpowiedzi, diagnozy błędów, rozwiązania skrócone i rysunki: Q Matura."""
import math
from fractions import Fraction as Fr
from wspolne import Arkusz, luka, WYB
from rysunki import Svg

A = Arkusz('PR-2022-05S', 'Matura PR formuła 2015, maj 2022', 'CKE, egzamin maturalny z matematyki (formuła 2015), poziom rozszerzony, maj 2022, zad. ', poziom='PR', kolejnosc=9)
t = A.task


def fig13():
    s = Svg(280, 250); ox, oy, a, b, dx, dy, h = 40, 220, 150, 0, 70, -50, 140
    D, A_, B_, C = (ox, oy), (ox + a, oy), (ox + a + dx, oy + dy), (ox + dx, oy + dy)
    H, E, F, G = [(p[0], p[1] - h) for p in (D, A_, B_, C)]
    s.poly([D, A_, E, H]); s.poly([A_, B_, F, E]); s.line(H, G); s.line(G, F)
    s.line(D, C, dash=True); s.line(C, B_, dash=True); s.line(C, G, dash=True)
    s.line(A_, H, w=1); s.line(A_, F, w=1); s.line(H, F, dash=True, w=1)
    for p, n_, ddx, ddy in ((D, 'D', -10, 14), (A_, 'A', 6, 14), (B_, 'B', 10, 4), (C, 'C', -12, 0), (H, 'H', -10, -4), (E, 'E', 6, -6), (F, 'F', 8, -6), (G, 'G', -6, -8)):
        s.text((p[0] + ddx, p[1] + ddy), n_)
    s.text((A_[0] - 22, A_[1] - 24), 'α'); s.text((ox - 10, oy - h / 2), 'h')
    return s.svg()


t('1', 'wybor', 1, 'II', 'I.9 I.R', 'Liczba $\\log_3\\sqrt{27}-\\log_{27}\\sqrt3$ jest równa',
  opcje={'A': '$\\frac43$', 'B': '$\\frac12$', 'C': '$\\frac{11}{12}$', 'D': '$3$'}, poprawna='A',
  bledy={'B': '$\\log_3\\sqrt{27}=\\frac32$, a $\\log_{27}\\sqrt3=\\frac16$ – policz każdy osobno.', 'C': '$\\log_{27}\\sqrt3=\\frac{1/2}{3}=\\frac16$, nie $\\frac{7}{12}$.', 'D': 'To byłoby $\\log_3\\sqrt{27}\\cdot2$; odejmujemy $\\frac16$.'},
  hint=['Zapisz obie liczby jako potęgi trójki: $\\sqrt{27}=3^{3/2}$, $27=3^3$.', '$\\log_{27}\\sqrt3=\\frac{\\log_3\\sqrt3}{\\log_327}$.'],
  rozwiazanie='$\\frac32-\\frac{1/2}{3}=\\frac32-\\frac16=\\frac43$.')

t('2', 'wybor', 1, 'II', 'XIII.R4', 'Funkcja $f$ jest określona wzorem $f(x)=\\dfrac{x^3-8}{x-2}$ dla każdej liczby rzeczywistej $x\\ne2$. Wartość pochodnej tej funkcji dla argumentu $x=\\frac12$ jest równa',
  opcje={'A': '$\\frac34$', 'B': '$\\frac94$', 'C': '$3$', 'D': '$\\frac{54}8$'}, poprawna='C',
  bledy={'A': 'Po skróceniu $f(x)=x^2+2x+4$, więc $f\'(x)=2x+2$; podstaw $x=\\frac12$.', 'B': 'Sprawdź, czy liczysz pochodną: $f\'(x)=2x+2$, a nie wartość wyrażenia.', 'D': 'Przy wzorze na pochodną ilorazu łatwo o błąd w znaku; prościej najpierw skrócić ułamek.'},
  hint=['$x^3-8=(x-2)(x^2+2x+4)$, więc $f(x)=x^2+2x+4$ dla $x\\ne2$.', '$f\'(x)=2x+2$.'],
  rozwiazanie='$f(x)=x^2+2x+4$, $f\'(x)=2x+2$, $f\'\\left(\\frac12\\right)=3$.')

t('3', 'wybor', 1, 'II', 'VII.R5', 'Jeżeli $\\cos\\beta=-\\frac13$ i $\\beta\\in\\left(\\pi,\\frac32\\pi\\right)$, to wartość wyrażenia $\\sin\\left(\\beta-\\frac13\\pi\\right)$ jest równa',
  opcje={'A': '$\\frac{-2\\sqrt2+\\sqrt3}6$', 'B': '$\\frac{2\\sqrt6+1}6$', 'C': '$\\frac{2\\sqrt2+\\sqrt3}6$', 'D': '$\\frac{1-2\\sqrt6}6$'}, poprawna='A',
  bledy={'B': 'Sprawdź wzór: $\\sin(\\beta-\\gamma)=\\sin\\beta\\cos\\gamma-\\cos\\beta\\sin\\gamma$; $\\cos\\frac\\pi3=\\frac12$, $\\sin\\frac\\pi3=\\frac{\\sqrt3}2$.', 'C': 'W III ćwiartce $\\sin\\beta\\lt0$: $\\sin\\beta=-\\frac{2\\sqrt2}3$.', 'D': 'Zamieniono role $\\sin\\frac\\pi3$ i $\\cos\\frac\\pi3$.'},
  hint=['W przedziale $\\left(\\pi,\\frac32\\pi\\right)$ sinus jest ujemny: $\\sin\\beta=-\\frac{2\\sqrt2}3$.', '$\\sin\\left(\\beta-\\frac\\pi3\\right)=\\sin\\beta\\cdot\\frac12-\\cos\\beta\\cdot\\frac{\\sqrt3}2$.'],
  rozwiazanie='$-\\frac{2\\sqrt2}3\\cdot\\frac12+\\frac13\\cdot\\frac{\\sqrt3}2=\\frac{-2\\sqrt2+\\sqrt3}6$.')

t('4', 'wybor', 1, 'II', 'XII.R1', 'Dane są dwie urny, w każdej po siedem kul: w pierwszej jedna biała i sześć czarnych, w drugiej cztery białe i trzy czarne. Rzucamy symetryczną monetą: jeśli wypadnie reszka, losujemy kulę z pierwszej urny, w przeciwnym razie – z drugiej. Prawdopodobieństwo wylosowania kuli białej jest równe',
  opcje={'A': '$\\frac5{14}$', 'B': '$\\frac9{14}$', 'C': '$\\frac57$', 'D': '$\\frac67$'}, poprawna='A',
  bledy={'B': 'To prawdopodobieństwo wylosowania kuli czarnej.', 'C': 'Pominięto prawdopodobieństwa $\\frac12$ wyboru urny: $\\frac17+\\frac47$ trzeba pomnożyć przez $\\frac12$.', 'D': 'Policz białe kule: w obu urnach razem jest ich $5$, nie $6$; i uwzględnij wybór urny.'},
  hint=['Prawdopodobieństwo całkowite: $P(B)=\\frac12P(B|U_1)+\\frac12P(B|U_2)$.', '$P(B|U_1)=\\frac17$, $P(B|U_2)=\\frac47$.'],
  rozwiazanie='$\\frac12\\cdot\\frac17+\\frac12\\cdot\\frac47=\\frac5{14}$.')

t('5', 'krotka', 2, 'II', 'VI.R1', 'Ciąg $(a_n)$ jest określony dla $n\\ge1$ wzorem $$a_n=\\frac{(7p-1)n^3+5pn-3}{(p+1)n^3+n^2+p},$$ gdzie $p$ jest liczbą rzeczywistą dodatnią.\n\n**Oblicz wartość $p$, dla której granica ciągu $(a_n)$ jest równa $\\frac43$.** Wpisz kolejno pierwszą, drugą i trzecią cyfrę po przecinku nieskończonego rozwinięcia dziesiętnego wyniku.',
  luki=[luka('Trzy cyfry po przecinku:', '411', '411', '0,411')],
  bledy_luk={'1': {'333': 'Granica to $\\frac{7p-1}{p+1}$, a nie $7p-1$.', '571': '$\\frac47$ to nie wynik – rozwiąż $3(7p-1)=4(p+1)$.'}},
  schemat=[{'pkt': 2, 'kryterium': 'Poprawne cyfry: $4$, $1$, $1$ ($p=\\frac7{17}=0{,}4117\\ldots$).'}],
  hint=['Granica ilorazu wielomianów tego samego stopnia to iloraz współczynników przy $n^3$.', '$\\frac{7p-1}{p+1}=\\frac43$.'],
  rozwiazanie='$3(7p-1)=4(p+1)\\Rightarrow17p=7$, $p=\\frac7{17}\\approx0{,}41176$. Cyfry: $4$, $1$, $1$.')

t('6', 'otwarte', 3, 'IV', 'II.R3', '**Wykaż, że** dla każdej liczby rzeczywistej $x$ i każdej liczby rzeczywistej $y$ takich, że $2x\\gt y$, spełniona jest nierówność $$7x^3+4x^2y\\ge y^3+2xy^2-x^3 .$$',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie: postać $(2x-y)(2x+y)^2\\ge0$ i uzasadnienie znaków czynników.'},
           {'pkt': 2, 'kryterium': 'Postać $(2x-y)(2x+y)^2\\ge0$ lub równoważna z czynnikiem $(2x-y)$.'},
           {'pkt': 1, 'kryterium': 'Postać $8x^3-y^3+4x^2y-2xy^2\\ge0$ i zastosowanie wzoru na różnicę sześcianów lub grupowanie.'}],
  uwagi=['Sprawdzenie nierówności tylko dla wybranych $x$, $y$: 0 pkt.'],
  odpowiedz='dowód', hint=['Przenieś wszystko na lewą stronę: $8x^3+4x^2y-2xy^2-y^3\\ge0$.', 'Grupuj: $4x^2(2x+y)-y^2(2x+y)=(2x+y)(2x-y)(2x+y)$.'],
  rozwiazanie='$8x^3+4x^2y-2xy^2-y^3=(2x+y)(4x^2-y^2)=(2x-y)(2x+y)^2\\ge0$, bo $2x-y\\gt0$ i $(2x+y)^2\\ge0$.')

t('7', 'otwarte', 3, 'II', 'III.R4', '**Rozwiąż równanie** $$|x-3|=2x+11 .$$',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $x=-\\frac83$.'}, {'pkt': 2, 'kryterium': 'Rozwiązanie w jednym przypadku i zapis drugiego przypadku bez wartości bezwzględnej.'},
           {'pkt': 1, 'kryterium': 'Rozważenie dwóch przypadków ($x\\ge3$, $x\\lt3$) i zapis jednego z równań bez wartości bezwzględnej.'}],
  uwagi=['Opuszczenie wartości bezwzględnej bez uwzględnienia przedziału: 0 pkt za ten przypadek.'],
  odpowiedz='$x=-\\frac83$', hint=['Rozważ przypadki $x\\ge3$ i $x\\lt3$.', 'Sprawdź, czy otrzymane rozwiązanie należy do rozważanego przedziału (prawa strona musi być nieujemna).'],
  rozwiazanie='$x\\ge3$: $x-3=2x+11$, $x=-14$ – poza przedziałem. $x\\lt3$: $3-x=2x+11$, $x=-\\frac83$.')

t('8', 'otwarte', 3, 'IV', 'VII.R7 VIII.11', 'Punkt $P$ jest punktem przecięcia przekątnych trapezu $ABCD$. Długość podstawy $CD$ jest o $2$ mniejsza od długości podstawy $AB$. Promień okręgu opisanego na trójkącie ostrokątnym $CPD$ jest o $3$ mniejszy od promienia okręgu opisanego na trójkącie $APB$.\n\n**Wykaż, że** $$|DP|^2+|CP|^2-|CD|^2=\\frac{4\\sqrt2}3\\cdot|DP|\\cdot|CP| .$$',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Obliczenie $\\sin\\varphi=\\frac13$ ($\\varphi=|\\sphericalangle DPC|=|\\sphericalangle APB|$) albo $\\cos\\varphi=\\frac{2\\sqrt2}3$.'},
           {'pkt': 1, 'kryterium': 'Twierdzenie sinusów dla obu trójkątów: $|CD|=2r\\sin\\varphi$, $|AB|=2R\\sin\\varphi$.'}],
  odpowiedz='dowód', hint=['Kąty $DPC$ i $APB$ są wierzchołkowe; z twierdzenia sinusów $|CD|=2r\\sin\\varphi$ i $|AB|=2R\\sin\\varphi$.', 'Odejmij: $2=6\\sin\\varphi$. Lewa strona tezy to z twierdzenia cosinusów $2|DP||CP|\\cos\\varphi$.'],
  rozwiazanie='$|AB|-|CD|=2(R-r)\\sin\\varphi=6\\sin\\varphi=2$, $\\sin\\varphi=\\frac13$, trójkąt $CPD$ ostrokątny, więc $\\cos\\varphi=\\frac{2\\sqrt2}3$. Z twierdzenia cosinusów: $|DP|^2+|CP|^2-|CD|^2=2|DP||CP|\\cos\\varphi=\\frac{4\\sqrt2}3|DP||CP|$.')

t('9', 'otwarte', 4, 'II', 'II.R2 III.R2', 'Reszta z dzielenia wielomianu $W(x)=4x^3-6x^2-(5m+1)x-2m$ przez dwumian $x+2$ jest równa $(-30)$.\n\n**Oblicz $m$ i dla wyznaczonej wartości $m$ rozwiąż nierówność** $W(x)\\ge0$.',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $m=3$, $x\\in\\left[-1,-\\frac12\\right]\\cup[3,+\\infty)$.'}, {'pkt': 3, 'kryterium': 'Rozkład $W(x)=2(x+1)(2x+1)(x-3)$ (wszystkie pierwiastki).'},
           {'pkt': 2, 'kryterium': 'Obliczenie $m=3$ i jednego pierwiastka wielomianu (np. $-1$).'}, {'pkt': 1, 'kryterium': 'Równanie $W(-2)=-30$.'}],
  odpowiedz='$m=3$; $x\\in\\left[-1,-\\frac12\\right]\\cup[3,+\\infty)$', hint=['Twierdzenie o reszcie: $W(-2)=-30$.', 'Dla $m=3$: $W(x)=4x^3-6x^2-16x-6$; szukaj pierwiastka wśród dzielników – sprawdź $x=-1$.'],
  rozwiazanie='$W(-2)=8m-54=-30$, $m=3$. $W(x)=2(2x^3-3x^2-8x-3)=2(x+1)(2x+1)(x-3)\\ge0\\iff x\\in\\left[-1,-\\frac12\\right]\\cup[3,\\infty)$.')

t('10', 'otwarte', 4, 'III', 'VI.R2 VI.6', 'Ciąg $(a_n)$, określony dla $n\\ge1$, jest geometryczny i ma wszystkie wyrazy dodatnie. Ponadto $a_1=675$ i $a_{22}=\\frac54a_{23}+\\frac15a_{21}$. Ciąg $(b_n)$, określony dla $n\\ge1$, jest arytmetyczny. Suma wszystkich wyrazów ciągu $(a_n)$ jest równa sumie dwudziestu pięciu początkowych wyrazów ciągu $(b_n)$. Ponadto $a_3=b_4$.\n\n**Oblicz $b_1$.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $b_1=129$.'}, {'pkt': 3, 'kryterium': 'Obliczenie $S=1125$, $a_3=108$ i układ $b_1+3r=108$, $b_1+12r=45$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie $q=\\frac25$.'}, {'pkt': 1, 'kryterium': 'Równanie $q=\\frac54q^2+\\frac15$ (lub równoważne).'}],
  uwagi=['Pomylenie własności ciągu arytmetycznego i geometrycznego: 0 pkt.'],
  odpowiedz='$b_1=129$', hint=['Podziel warunek przez $a_{21}\\ne0$: $q=\\frac54q^2+\\frac15$.', 'Suma szeregu $S=\\frac{675}{1-q}$; dla ciągu arytmetycznego $S_{25}=\\frac{2b_1+24r}{2}\\cdot25$.'],
  rozwiazanie='$25q^2-20q+4=0$, $q=\\frac25$. $S=\\frac{675}{3/5}=1125$, $a_3=675\\cdot\\frac4{25}=108$. $b_1+3r=108$, $b_1+12r=45$: $r=-7$, $b_1=129$.')

t('11', 'otwarte', 4, 'III', 'VII.R5 VII.R6', '**Rozwiąż równanie** $\\sin x+\\sin2x+\\sin3x=0$ **w przedziale** $\\langle0,\\pi\\rangle$.',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $0,\\frac\\pi2,\\frac{2\\pi}3,\\pi$.'}, {'pkt': 3, 'kryterium': 'Alternatywa $\\sin2x=0$ lub $\\cos x=-\\frac12$ i rozwiązanie jednego z równań w przedziale.'},
           {'pkt': 2, 'kryterium': 'Postać $\\sin2x(2\\cos x+1)=0$.'}, {'pkt': 1, 'kryterium': 'Wzór na sumę sinusów: $\\sin x+\\sin3x=2\\sin2x\\cos x$.'}],
  odpowiedz='$0,\\ \\frac\\pi2,\\ \\frac{2\\pi}3,\\ \\pi$', hint=['Pogrupuj $\\sin x+\\sin3x$ i zamień na iloczyn.', 'Wyłącz $\\sin2x$ przed nawias.'],
  rozwiazanie='$2\\sin2x\\cos x+\\sin2x=\\sin2x(2\\cos x+1)=0$: $\\sin2x=0$ ($0,\\frac\\pi2,\\pi$) lub $\\cos x=-\\frac12$ ($\\frac{2\\pi}3$).')

t('12', 'otwarte', 5, 'III', 'III.R3 III.R5', '**Wyznacz wszystkie wartości parametru $m$, dla których równanie** $$x^2-(m+1)x+m=0$$ **ma dwa różne rozwiązania rzeczywiste $x_1$, $x_2$ spełniające warunki** $x_1\\ne0$, $x_2\\ne0$ oraz $$\\frac1{x_1}+\\frac1{x_2}+2=\\frac1{x_1^2}+\\frac1{x_2^2}.$$',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m=-1$ lub $m=\\frac12$.'}, {'pkt': 4, 'kryterium': 'Rozwiązanie równania $2m^2+m-1=0$ bez sprawdzenia warunków albo z błędem w ich uwzględnieniu.'},
           {'pkt': 3, 'kryterium': 'Równanie z niewiadomą $m$ wynikające z warunku (np. przez wzory Viète’a).'}, {'pkt': 2, 'kryterium': 'Warunki $\\Delta\\gt0$ ($m\\ne1$) i $x_1x_2\\ne0$ ($m\\ne0$) oraz zapis warunku przez sumę i iloczyn pierwiastków.'},
           {'pkt': 1, 'kryterium': 'Jeden z warunków $m\\ne1$ albo $m\\ne0$.'}],
  uwagi=['Dodatkowe założenie (np. $x_1+x_2\\ne0$) bez uzasadnienia: co najwyżej 4 pkt.'],
  odpowiedz='$m=-1$ lub $m=\\frac12$', hint=['Pierwiastki można zgadnąć: $1$ i $m$ (suma $m+1$, iloczyn $m$).', 'Podstaw $x_1=1$, $x_2=m$: $3+\\frac1m=1+\\frac1{m^2}$.'],
  rozwiazanie='Pierwiastki: $1$ i $m$, $m\\ne1$, $m\\ne0$. $3+\\frac1m=1+\\frac1{m^2}\\iff2m^2+m-1=0\\iff m=\\frac12\\vee m=-1$.')

t('13', 'otwarte', 5, 'III', 'X.3 VII.3', 'Dany jest graniastosłup prosty $ABCDEFGH$ o podstawie prostokątnej $ABCD$. Przekątne $AH$ i $AF$ ścian bocznych tworzą kąt ostry o mierze $\\alpha$ takiej, że $\\sin\\alpha=\\frac{12}{13}$. Pole trójkąta $AFH$ jest równe $26{,}4$.\n\n**Oblicz wysokość $h$ tego graniastosłupa.**',
  rysunek=fig13(),
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $h=\\sqrt{22}$.'}, {'pkt': 4, 'kryterium': 'Równanie z jedną niewiadomą $h$, np. $2h^2=2\\cdot57{,}2\\cdot\\frac5{13}$.'},
           {'pkt': 3, 'kryterium': 'Twierdzenie cosinusów dla trójkąta $AFH$ z $|FH|^2=a^2+b^2$ i $|AF|\\cdot|AH|=57{,}2$.'}, {'pkt': 2, 'kryterium': 'Obliczenie $|AF|\\cdot|AH|=57{,}2$ i $\\cos\\alpha=\\frac5{13}$.'},
           {'pkt': 1, 'kryterium': 'Wzór na pole trójkąta $AFH$ albo $\\cos\\alpha=\\frac5{13}$.'}],
  odpowiedz='$h=\\sqrt{22}$', hint=['$|AF|^2=a^2+h^2$, $|AH|^2=b^2+h^2$, $|FH|^2=a^2+b^2$ ($a$, $b$ – krawędzie podstawy).', 'Z pola: $|AF||AH|=\\frac{2\\cdot26{,}4}{\\sin\\alpha}$; twierdzenie cosinusów w trójkącie $AFH$ eliminuje $a$ i $b$.'],
  rozwiazanie='$|AF||AH|=\\frac{52{,}8\\cdot13}{12}=57{,}2$. $a^2+b^2=a^2+b^2+2h^2-2\\cdot57{,}2\\cdot\\frac5{13}\\Rightarrow2h^2=44$, $h=\\sqrt{22}$.')

t('14', 'otwarte', 6, 'IV', 'IX.2 IX.3', 'Punkt $A=(-3,2)$ jest wierzchołkiem trójkąta równoramiennego $ABC$, w którym $|AC|=|BC|$. Pole tego trójkąta jest równe $15$. Bok $BC$ zawarty jest w prostej o równaniu $y=x-1$.\n\n**Oblicz współrzędne wierzchołków $B$ i $C$ tego trójkąta.**',
  schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik: $C=(4,3)$ i $B=(9,8)$ lub $B=(-1,-2)$; $C=(-4,-5)$ i $B=(1,0)$ lub $B=(-9,-10)$.'},
           {'pkt': 5, 'kryterium': 'Obie możliwości dla $C$ i jedna para $(B,C)$, albo wszystkie z jednym błędem rachunkowym.'},
           {'pkt': 4, 'kryterium': 'Współrzędne $C$: $(4,3)$ i $(-4,-5)$.'}, {'pkt': 3, 'kryterium': 'Równanie z niewiadomą – pierwszą współrzędną $C$: $(t+3)^2+(t-3)^2=50$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie $|BC|=5\\sqrt2$.'}, {'pkt': 1, 'kryterium': 'Odległość $A$ od prostej $BC$: $3\\sqrt2$.'}],
  odpowiedz='$C=(4,3)$, $B\\in\\{(9,8),(-1,-2)\\}$ albo $C=(-4,-5)$, $B\\in\\{(1,0),(-9,-10)\\}$', hint=['Wysokość z $A$ to odległość $A$ od prostej $x-y-1=0$: $3\\sqrt2$; stąd $|BC|=5\\sqrt2$.', '$|AC|=|BC|=5\\sqrt2$ i $C=(t,t-1)$; potem $B$ na prostej w odległości $5\\sqrt2$ od $C$.'],
  rozwiazanie='$d(A,BC)=\\frac{|-3-2-1|}{\\sqrt2}=3\\sqrt2$, $|BC|=\\frac{30}{3\\sqrt2}=5\\sqrt2$. $(t+3)^2+(t-3)^2=50$, $t=\\pm4$. $B=C\\pm(5,5)$.')

t('15', 'otwarte', 7, 'III', 'XIII.R4 XIII.R5 XIII.R6', 'Rozpatrujemy wszystkie trójkąty równoramienne o obwodzie równym $18$.\n\na) **Wykaż, że** pole $P$ każdego z tych trójkątów, jako funkcja długości $b$ ramienia, wyraża się wzorem $P(b)=\\dfrac{(18-2b)\\cdot\\sqrt{18b-81}}{2}$.\n\nb) **Wyznacz dziedzinę funkcji $P$.**\n\nc) **Oblicz długości boków tego z rozpatrywanych trójkątów, który ma największe pole.**',
  schemat=[{'pkt': 7, 'kryterium': 'Wykazanie wzoru, dziedzina $\\left(\\frac92,9\\right)$, uzasadnienie maksimum i wynik: boki $6$, $6$, $6$.'},
           {'pkt': 6, 'kryterium': 'Jak wyżej bez podania długości boków albo z błędem rachunkowym w części c).'},
           {'pkt': 5, 'kryterium': 'Wzór, dziedzina i miejsce zerowe pochodnej w dziedzinie: $b=6$.'}, {'pkt': 4, 'kryterium': 'Wzór, dziedzina i pochodna funkcji $P$ (lub $P^2$).'},
           {'pkt': 3, 'kryterium': 'Wzór i dziedzina.'}, {'pkt': 2, 'kryterium': 'Wykazanie wzoru (albo dziedzina i wysokość w zależności od $b$).'}, {'pkt': 1, 'kryterium': 'Wysokość: $h=\\sqrt{b^2-(9-b)^2}$ albo dziedzina.'}],
  uwagi=['CKE punktuje części osobno: a) 1 pkt, b) 1 pkt, c) 5 pkt.'],
  odpowiedz='a) dowód; b) $\\left(\\frac92,9\\right)$; c) $6$, $6$, $6$', hint=['Podstawa ma długość $18-2b$, a wysokość opuszczona na podstawę: $\\sqrt{b^2-(9-b)^2}=\\sqrt{18b-81}$.', 'Maksymalizuj $f(b)=P(b)^2=(9-b)^2(18b-81)$ – łatwiej różniczkować.'],
  rozwiazanie='a) $P=\\frac12(18-2b)\\sqrt{18b-81}$. b) $18b-81\\gt0$ i $18-2b\\gt0$: $b\\in\\left(\\frac92,9\\right)$. c) $\\left[(9-b)^2(18b-81)\\right]\'=-54(9-b)(b-6)$: dodatnia na $\\left(\\frac92,6\\right)$, ujemna na $(6,9)$. Maksimum dla $b=6$: trójkąt równoboczny o boku $6$.')

# ---------- kontrola rachunków ----------
assert math.isclose(math.log(27 ** .5, 3) - math.log(3 ** .5, 27), 4 / 3)
assert 2 * .5 + 2 == 3
be = math.pi + math.acos(1 / 3); assert math.isclose(math.cos(be), -1 / 3) and math.isclose(math.sin(be - math.pi / 3), (-2 * math.sqrt(2) + math.sqrt(3)) / 6)
assert Fr(1, 2) * Fr(1, 7) + Fr(1, 2) * Fr(4, 7) == Fr(5, 14)
p = Fr(7, 17); assert (7 * p - 1) / (p + 1) == Fr(4, 3) and str(float(p))[2:5] == '411'
assert all(7 * x ** 3 + 4 * x * x * y >= y ** 3 + 2 * x * y * y - x ** 3 for x in range(-5, 6) for y in range(-12, 12) if 2 * x > y)
assert abs(Fr(-8, 3) - 3) == 2 * Fr(-8, 3) + 11
fi = math.asin(1 / 3); assert math.isclose(2 * math.cos(fi), 4 * math.sqrt(2) / 3)
W = lambda x, m=3: 4 * x ** 3 - 6 * x * x - (5 * m + 1) * x - 2 * m; assert W(-2) == -30 and all((W(x) >= 0) == (-1 <= x <= -.5 or x >= 3) for x in [i / 8 for i in range(-40, 40)])
q = Fr(2, 5); assert q == Fr(5, 4) * q * q + Fr(1, 5) and 675 / (1 - q) == 1125 and 675 * q * q == 108 and 129 + 3 * -7 == 108 and 129 + 12 * -7 == 45
f11 = lambda x: math.sin(x) + math.sin(2 * x) + math.sin(3 * x); assert all(abs(f11(x)) < 1e-12 for x in (0, math.pi / 2, 2 * math.pi / 3, math.pi))
for m in (Fr(-1), Fr(1, 2)): assert 1 + 1 / m + 2 == 1 + 1 / (m * m)
h2 = 2 * 57.2 * 5 / 13 / 2; assert math.isclose(h2, 22) and math.isclose(26.4 * 2 * 13 / 12, 57.2)
A_ = (-3, 2)
for C in ((4, 3), (-4, -5)):
    for s in (1, -1):
        B_ = (C[0] + 5 * s, C[1] + 5 * s); area = abs((B_[0] - A_[0]) * (C[1] - A_[1]) - (C[0] - A_[0]) * (B_[1] - A_[1])) / 2
        assert B_[1] == B_[0] - 1 and C[1] == C[0] - 1 and math.isclose(math.dist(A_, C), math.dist(B_, C)) and area == 15
P15 = lambda b: (18 - 2 * b) * math.sqrt(18 * b - 81) / 2; assert max(P15(4.5 + i / 1000) for i in range(1, 4500)) <= P15(6) + 1e-9 and math.isclose(P15(6), 9 * math.sqrt(3))

A.zapisz()
