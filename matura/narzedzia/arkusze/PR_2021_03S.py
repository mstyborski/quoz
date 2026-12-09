#!/usr/bin/env python3
"""Test diagnostyczny CKE PR, marzec 2021 (formuła 2015) → matura/data/arkusze/PR-2021-03S.json.
Treść i zasady oceniania: CKE. Wymagania przypisane do podstawy z 2024 r.
Podpowiedzi, diagnozy błędów, rozwiązania skrócone i rysunki: Q Matura."""
import math
from math import comb
from fractions import Fraction as Fr
from wspolne import Arkusz, luka
from rysunki import Svg, Graph

A = Arkusz('PR-2021-03S', 'Test diagnostyczny CKE PR, marzec 2021 (formuła 2015)', 'CKE, test diagnostyczny z matematyki (formuła 2015), poziom rozszerzony, marzec 2021, zad. ', poziom='PR', kolejnosc=9.2)
t = A.task


def fig8():
    s = Svg(240, 270); A_, B_ = (50, 110), (190, 110); C = (100, 30)
    E, D = (50, 250), (190, 250)
    s.poly([A_, B_, C]); s.poly([A_, B_, D, E])
    for p, n_, dx, dy in ((A_, 'A', -12, 0), (B_, 'B', 12, 0), (C, 'C', 0, -8), (D, 'D', 10, 12), (E, 'E', -10, 12)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


def fig11():
    s = Svg(240, 270); A_, B_, C = (40, 240), (180, 240), (130, 195); h = 160
    D, E, F = (A_[0], A_[1] - h), (B_[0], B_[1] - h), (C[0], C[1] - h)
    s.poly([A_, B_]); s.line(A_, C, dash=True); s.line(C, B_, dash=True); s.poly([D, E, F]); s.line(A_, D); s.line(B_, E); s.line(C, F, dash=True)
    s.line(A_, F, w=1); s.line(B_, F, w=1)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B_, 'B', 10, 14), (C, 'C', 12, 4), (D, 'D', -12, 0), (E, 'E', 12, 0), (F, 'F', 0, -8)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


def fig15():
    g = Graph(-4, 4, -1, 4, u=32); f = lambda x: 9 / x ** 4
    g.fn(f, .9, 4); g.fn(f, -4, -.9); a = 2.2; A_, B_, C = (a, f(a)), (-a, f(a)), (0, -1 / 3)
    g.poly([g.P(*A_), g.P(*B_), g.P(*C)])
    for p, n_, dx, dy in ((A_, 'A', 8, -6), (B_, 'B', -8, -6), (C, 'C', 10, 10)):
        q = g.P(*p); g.text((q[0] + dx, q[1] + dy), n_)
    return g.svg()


t('1', 'wybor', 1, 'II', 'I.R', 'Liczba $\\log_29$ jest równa',
  opcje={'A': '$\\frac{1}{\\log_34}$', 'B': '$\\log_34$', 'C': '$\\frac1{\\log_3\\sqrt2}$', 'D': '$\\log_3\\sqrt2$'}, poprawna='C',
  bledy={'A': '$\\frac1{\\log_34}=\\log_43=\\frac12\\log_23$, a $\\log_29=2\\log_23$.', 'B': 'Zamiana podstawy odwraca role liczb: $\\log_ab=\\frac1{\\log_ba}$.', 'D': 'To odwrotność poprawnej odpowiedzi.'},
  hint=['$\\log_29=\\frac{\\log_39}{\\log_32}=\\frac{2}{\\log_32}$.', '$2\\cdot\\frac1{\\log_32}=\\frac1{\\frac12\\log_32}$.'], rozwiazanie='$\\log_29=\\frac2{\\log_32}=\\frac1{\\log_3\\sqrt2}$.')

t('2', 'wybor', 1, 'II', 'XII.R1', 'W pierwszej urnie jest $10$ kul: $8$ białych i $2$ czarne, w drugiej – $8$ kul: $5$ białych i $3$ czarne. Wylosowanie każdej z urn jest jednakowo prawdopodobne. Wylosowano urnę i wyciągnięto z niej kulę – okazała się czarna. Prawdopodobieństwo, że pochodziła z pierwszej urny, jest równe',
  opcje={'A': '$\\frac2{18}$', 'B': '$\\frac{15}{23}$', 'C': '$\\frac8{23}$', 'D': '$\\frac5{18}$'}, poprawna='C',
  bledy={'A': 'Kul nie można łączyć w jedną urnę – urny mają różne liczby kul.', 'B': 'To prawdopodobieństwo, że kula pochodziła z drugiej urny.', 'D': 'Potrzebny jest wzór Bayesa: $\\frac{P(U_1)P(C|U_1)}{P(C)}$.'},
  hint=['$P(C)=\\frac12\\cdot\\frac2{10}+\\frac12\\cdot\\frac38$.', 'Wzór Bayesa: $P(U_1|C)=\\frac{\\frac12\\cdot\\frac2{10}}{P(C)}$.'], rozwiazanie='$P(C)=\\frac1{10}+\\frac3{16}=\\frac{23}{80}$, $P(U_1|C)=\\frac{8/80}{23/80}=\\frac8{23}$.')

t('3', 'wybor', 1, 'II', 'XIII.R3 XIII.R4', 'Prosta $y=\\frac12x+\\frac32$ jest prostopadła do stycznej do wykresu funkcji $f(x)=x^4-3x^3+x^2+x+5$ w punkcie',
  opcje={'A': '$(-1,6)$', 'B': '$(0,5)$', 'C': '$(1,5)$', 'D': '$(2,3)$'}, poprawna='C',
  bledy={'A': '$f(-1)=1+3+1-1+5=9$, więc ten punkt nie leży nawet na wykresie.', 'B': '$f\'(0)=1$, a potrzebny jest współczynnik $-2$.', 'D': '$f\'(2)=32-36+4+1=1\\ne-2$.'},
  hint=['Prostopadła do prostej o współczynniku $\\frac12$ ma współczynnik $-2$.', 'Rozwiąż $f\'(x)=4x^3-9x^2+2x+1=-2$ albo sprawdź podane punkty.'], rozwiazanie='$f\'(1)=4-9+2+1=-2$ i $f(1)=5$.')

t('4', 'wybor', 1, 'II', 'VI.R2', 'Liczba $x$ jest sumą wszystkich wyrazów nieskończonego ciągu geometrycznego o pierwszym wyrazie $1$ i ilorazie $\\frac1{\\sqrt3}$. Liczba $y$ jest sumą wszystkich wyrazów nieskończonego ciągu geometrycznego o pierwszym wyrazie $1$ i ilorazie $\\left(-\\frac1{\\sqrt3}\\right)$. Liczba $x-y$ jest równa',
  opcje={'A': '$0$', 'B': '$\\sqrt3$', 'C': '$\\frac2{\\sqrt3-1}$', 'D': '$3$'}, poprawna='B',
  bledy={'A': 'Sumy różnią się, bo w drugim szeregu wyrazy nieparzyste mają ujemny znak.', 'C': 'To $x$ pomnożone przez $\\frac2{\\sqrt3}$ – odejmij $y$.', 'D': 'Sprawdź usuwanie niewymierności: $x-y=\\frac{2\\sqrt3}{2}$.'},
  hint=['$x=\\frac{1}{1-\\frac1{\\sqrt3}}=\\frac{\\sqrt3}{\\sqrt3-1}$, $y=\\frac{\\sqrt3}{\\sqrt3+1}$.', 'Sprowadź do wspólnego mianownika $(\\sqrt3)^2-1=2$.'], rozwiazanie='$x-y=\\sqrt3\\cdot\\frac{(\\sqrt3+1)-(\\sqrt3-1)}{2}=\\sqrt3$.')

t('5', 'krotka', 2, 'II', 'XI.R1', '**Oblicz, ile jest liczb dziesięciocyfrowych takich, że suma cyfr w każdej z nich jest równa $13$ i żadna cyfra nie jest zerem.** Wpisz kolejno cyfrę setek, dziesiątek i jedności wyniku.',
  luki=[luka('Cyfry setek, dziesiątek, jedności:', '220', '220')], bledy_luk={'1': {'120': 'Uwzględnij też układ „jedna cyfra $4$”: $10$ liczb.', '210': 'Zapomniano o $10$ liczbach z jedną czwórką.'}},
  schemat=[{'pkt': 2, 'kryterium': 'Poprawne cyfry: $2$, $2$, $0$.'}],
  hint=['Każda cyfra jest co najmniej $1$, więc „nadwyżka” ponad jedynki wynosi $3$.', 'Rozłóż $3$: jedna czwórka ($10$), trójka i dwójka ($10\\cdot9$), trzy dwójki ($\\binom{10}3$).'],
  rozwiazanie='$10+90+120=220$.')

t('6', 'otwarte', 3, 'IV', 'II.1', '**Wykaż, że** dla każdej liczby rzeczywistej $x$ większej od $2$ i dla każdej liczby rzeczywistej $y$ prawdziwa jest nierówność $$5x^2-6xy+3y^2-2x-4\\gt0 .$$',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie, np. postać $(\\sqrt3y-\\sqrt3x)^2+2x^2-2x-4\\gt0$ z uzasadnieniem dodatniości $2(x-2)(x+1)$ dla $x\\gt2$.'},
           {'pkt': 2, 'kryterium': 'Postać z kwadratem i trójmianem $2x^2-2x-4$ (albo wyróżnik trójmianu względem $y$: $\\Delta=-24(x^2-x-2)$).'},
           {'pkt': 1, 'kryterium': 'Wyodrębnienie kwadratu $3(y-x)^2$ albo potraktowanie lewej strony jako trójmianu zmiennej $y$.'}],
  odpowiedz='dowód', hint=['Potraktuj lewą stronę jako trójmian zmiennej $y$: $3y^2-6xy+(5x^2-2x-4)$.', 'Uzupełnij do kwadratu: $3(y-x)^2+2x^2-2x-4$, a $2x^2-2x-4=2(x-2)(x+1)$.'],
  rozwiazanie='$5x^2-6xy+3y^2-2x-4=3(y-x)^2+2(x-2)(x+1)$. Dla $x\\gt2$ drugi składnik jest dodatni, a pierwszy nieujemny.')

t('7', 'otwarte', 4, 'III', 'VII.R5 VII.R6', '**Rozwiąż równanie** $$\\sin\\left(x+\\frac14\\pi\\right)\\cdot\\cos\\left(x+\\frac14\\pi\\right)=\\frac{\\sqrt2}4 .$$',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x=\\frac\\pi8+k\\pi$ lub $x=-\\frac\\pi8+k\\pi$, $k\\in\\mathbb Z$.'}, {'pkt': 3, 'kryterium': 'Postać $\\cos2x=\\frac{\\sqrt2}2$ i rozwiązanie z jednym błędem.'},
           {'pkt': 2, 'kryterium': 'Postać $\\sin\\left(2x+\\frac\\pi2\\right)=\\frac{\\sqrt2}2$ albo $\\cos2x=\\frac{\\sqrt2}2$.'}, {'pkt': 1, 'kryterium': 'Zastosowanie wzoru na $\\sin2\\alpha$.'}],
  odpowiedz='$x=\\pm\\frac\\pi8+k\\pi$', hint=['$\\sin\\alpha\\cos\\alpha=\\frac12\\sin2\\alpha$.', '$\\sin\\left(2x+\\frac\\pi2\\right)=\\cos2x$.'],
  rozwiazanie='$\\frac12\\sin\\left(2x+\\frac\\pi2\\right)=\\frac{\\sqrt2}4\\iff\\cos2x=\\frac{\\sqrt2}2\\iff2x=\\pm\\frac\\pi4+2k\\pi$.')

t('8', 'otwarte', 4, 'IV', 'VII.4 VIII.11', 'Na przeciwprostokątnej $AB$ trójkąta prostokątnego $ABC$ zbudowano kwadrat $ABDE$. Stosunek pola trójkąta do pola kwadratu jest równy $k$.\n\n**Wykaż, że** suma tangensów kątów ostrych tego trójkąta jest równa $\\frac1{2k}$.', rysunek=fig8(),
  schemat=[{'pkt': 4, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 3, 'kryterium': 'Postać $\\operatorname{tg}\\alpha+\\operatorname{tg}\\beta=\\frac{c^2}{ab}$ i $k=\\frac{ab}{2c^2}$.'},
           {'pkt': 2, 'kryterium': 'Zapis $k=\\frac{ab}{2c^2}$.'}, {'pkt': 1, 'kryterium': 'Zapis $\\operatorname{tg}\\alpha=\\frac ab$, $\\operatorname{tg}\\beta=\\frac ba$.'}],
  odpowiedz='dowód', hint=['$\\operatorname{tg}\\alpha+\\operatorname{tg}\\beta=\\frac ab+\\frac ba=\\frac{a^2+b^2}{ab}$.', 'Twierdzenie Pitagorasa: $a^2+b^2=c^2$, a $k=\\frac{ab/2}{c^2}$.'],
  rozwiazanie='$\\frac{a^2+b^2}{ab}=\\frac{c^2}{ab}=\\frac{1}{2\\cdot\\frac{ab}{2c^2}}=\\frac1{2k}$.')

t('9', 'otwarte', 4, 'III', 'VIII.R1 VII.R7', 'Czworokąt $ABCD$ jest wpisany w okrąg o promieniu $R=5\\sqrt2$. Przekątna $BD$ ma długość $10$. Kąty wewnętrzne $BAD$ i $ADC$ są ostre, a iloczyn sinusów wszystkich kątów wewnętrznych czworokąta jest równy $\\frac38$.\n\n**Oblicz miary kątów wewnętrznych tego czworokąta.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $|\\sphericalangle A|=45^\\circ$, $|\\sphericalangle B|=120^\\circ$, $|\\sphericalangle C|=135^\\circ$, $|\\sphericalangle D|=60^\\circ$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie $\\sin^2\\beta=\\frac34$ (lub $\\sin\\delta=\\frac{\\sqrt3}2$) z $\\alpha=45^\\circ$, $\\gamma=135^\\circ$.'}, {'pkt': 2, 'kryterium': 'Obliczenie $\\alpha=45^\\circ$ i $\\gamma=135^\\circ$.'},
           {'pkt': 1, 'kryterium': 'Twierdzenie sinusów: $\\sin\\alpha=\\frac{|BD|}{2R}=\\frac{\\sqrt2}2$.'}],
  odpowiedz='$45^\\circ$, $120^\\circ$, $135^\\circ$, $60^\\circ$', hint=['Twierdzenie sinusów w trójkącie $ABD$: $\\sin\\sphericalangle A=\\frac{10}{2\\cdot5\\sqrt2}$.', 'Kąty przeciwległe sumują się do $180^\\circ$, więc ich sinusy są równe.'],
  rozwiazanie='$\\alpha=45^\\circ$, $\\gamma=135^\\circ$; $\\frac{\\sqrt2}2\\cdot\\frac{\\sqrt2}2\\sin^2\\delta=\\frac38$, $\\sin\\delta=\\frac{\\sqrt3}2$, $\\delta$ ostry: $60^\\circ$, $\\beta=120^\\circ$.')

t('10', 'otwarte', 4, 'II', 'II.R2', 'Reszty z dzielenia wielomianu $W(x)=x^4+bx^3+cx^2$ przez dwumiany $(x-2)$ i $(x-3)$ są odpowiednio równe $(-8)$ oraz $(-18)$.\n\n**Oblicz resztę z dzielenia wielomianu $W$ przez dwumian $(x-4)$.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $0$.'}, {'pkt': 3, 'kryterium': 'Obliczenie $b=-5$ i $c=4$.'}, {'pkt': 2, 'kryterium': 'Układ $16+8b+4c=-8$, $81+27b+9c=-18$.'}, {'pkt': 1, 'kryterium': 'Twierdzenie o reszcie: $W(2)=-8$ albo $W(3)=-18$.'}],
  odpowiedz='$0$', hint=['Twierdzenie o reszcie: $W(2)=-8$, $W(3)=-18$.', 'Po wyznaczeniu $b$ i $c$ oblicz $W(4)$.'],
  rozwiazanie='$2b+c=-6$, $3b+c=-11$: $b=-5$, $c=4$; $W(4)=256-320+64=0$.')

t('11', 'otwarte', 4, 'III', 'X.3 VII.3', 'Dany jest graniastosłup prawidłowy trójkątny $ABCDEF$. Krawędź podstawy ma długość $4$, a wysokość graniastosłupa jest równa $6$.\n\n**Oblicz sinus kąta $AFB$.**', rysunek=fig11(),
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac{4\\sqrt3}{13}$.'}, {'pkt': 3, 'kryterium': 'Obliczenie $\\cos\\sphericalangle AFB=\\frac{11}{13}$ albo sinusa i cosinusa połowy kąta.'},
           {'pkt': 2, 'kryterium': 'Obliczenie $|AF|=|BF|=2\\sqrt{13}$.'}, {'pkt': 1, 'kryterium': 'Zauważenie, że trójkąt $ABF$ jest równoramienny, albo długość jednej z przekątnych ścian.'}],
  odpowiedz='$\\frac{4\\sqrt3}{13}$', hint=['$F$ leży nad $C$: $|AF|=|BF|=\\sqrt{4^2+6^2}$.', 'Twierdzenie cosinusów w trójkącie $ABF$ albo połowa kąta w trójkącie prostokątnym.'],
  rozwiazanie='$|AF|=2\\sqrt{13}$; $\\cos\\sphericalangle AFB=\\frac{52+52-16}{104}=\\frac{11}{13}$, $\\sin=\\frac{\\sqrt{169-121}}{13}=\\frac{4\\sqrt3}{13}$.')

t('12', 'otwarte', 5, 'III', 'VI.5 VI.6', 'Czterowyrazowy ciąg $(a,b,c,d)$ jest rosnący i arytmetyczny. Kwadrat największego wyrazu jest równy podwojonej sumie kwadratów pozostałych wyrazów. Ponadto ciąg $(a+100,b,c)$ jest geometryczny.\n\n**Oblicz wyrazy ciągu $(a,b,c,d)$.**',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $(-36,144,324,504)$ (z odrzuceniem przypadku $b=0$).'}, {'pkt': 4, 'kryterium': 'Obliczenie $r=180$ albo rozpatrzenie obu przypadków z błędem w jednym.'},
           {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą dla przypadku $a=-\\frac r5$: $\\left(\\frac45r\\right)^2=\\left(100-\\frac r5\\right)\\cdot\\frac95r$.'},
           {'pkt': 2, 'kryterium': 'Zależność $a=-\\frac r5$ lub $a=-r$.'}, {'pkt': 1, 'kryterium': 'Równanie $(a+3r)^2=2(a^2+(a+r)^2+(a+2r)^2)$.'}],
  uwagi=['Przypadek $a=-r$ daje $b=0$, a ciąg $(100-r,0,r)$ z $r=100$ nie jest geometryczny – trzeba go odrzucić.'],
  odpowiedz='$(-36,\\ 144,\\ 324,\\ 504)$', hint=['Wyraź wszystko przez $a$ i $r\\gt0$: $5a^2+6ar+r^2=0$, czyli $(5a+r)(a+r)=0$.', 'W ciągu geometrycznym o wyrazie zerowym iloraz nie istnieje – odrzuć przypadek $b=0$.'],
  rozwiazanie='$a=-\\frac r5$: $b=\\frac45r$, $c=\\frac95r$; $\\frac{16}{25}r^2=\\left(100-\\frac r5\\right)\\frac95r\\Rightarrow r=180$. Ciąg: $(-36,144,324,504)$; $(64,144,324)$ – geometryczny z ilorazem $\\frac94$.')

t('13', 'otwarte', 5, 'III', 'IX.1 IX.2', 'Dany jest równoległobok, którego boki zawierają się w prostych $y=x+b$, $y=x+2b$, $y=b$, $y=2$, gdzie $b\\ne2$ i $b\\ne0$.\n\n**Wyznacz wszystkie wartości parametru $b$, dla których pole tego równoległoboku jest równe $1$.**',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $b\\in\\{1-\\sqrt2,\\ 1,\\ 1+\\sqrt2\\}$.'}, {'pkt': 4, 'kryterium': 'Równanie $|b|\\cdot|2-b|=1$ i rozwiązanie jednego z przypadków.'},
           {'pkt': 3, 'kryterium': 'Pole w zależności od $b$: $P=|b|\\cdot|2-b|$.'}, {'pkt': 2, 'kryterium': 'Wierzchołki równoległoboku albo długość boku poziomego $|b|$ i wysokość $|2-b|$.'},
           {'pkt': 1, 'kryterium': 'Współrzędne jednego wierzchołka.'}],
  odpowiedz='$b\\in\\{1-\\sqrt2,\\ 1,\\ 1+\\sqrt2\\}$', hint=['Boki poziome leżą na $y=b$ i $y=2$: wysokość to $|2-b|$.', 'Na prostej $y=2$ proste ukośne przecinają ją w $x=2-b$ i $x=2-2b$ – długość boku to $|b|$.'],
  rozwiazanie='$P=|b|\\,|2-b|=1\\iff b(2-b)=\\pm1$: $b=1$ lub $b^2-2b-1=0$, $b=1\\pm\\sqrt2$.')

t('14', 'otwarte', 5, 'III', 'III.R3 III.R5', '**Wyznacz wszystkie wartości parametru $a$, dla których równanie** $x^2-2ax+a^3-2a=0$ **ma dwa różne rozwiązania dodatnie.**',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $a\\in(\\sqrt2,2)$.'}, {'pkt': 4, 'kryterium': 'Rozwiązane wszystkie trzy warunki, błąd w części wspólnej.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie warunku $\\Delta\\gt0$: $a\\in(-\\infty,-1)\\cup(0,2)$ i jednego z warunków Viète’a.'}, {'pkt': 2, 'kryterium': 'Rozwiązanie $\\Delta\\gt0$.'},
           {'pkt': 1, 'kryterium': 'Zapis warunków: $\\Delta\\gt0$, $x_1+x_2\\gt0$, $x_1x_2\\gt0$.'}],
  odpowiedz='$a\\in(\\sqrt2,2)$', hint=['Trzy warunki: $\\Delta\\gt0$, $x_1+x_2=2a\\gt0$, $x_1x_2=a^3-2a\\gt0$.', '$\\frac\\Delta4=a^2-a^3+2a=-a(a-2)(a+1)$.'],
  rozwiazanie='$\\Delta\\gt0\\iff a\\in(-\\infty,-1)\\cup(0,2)$; $a\\gt0$; $a(a^2-2)\\gt0\\iff a\\in(-\\sqrt2,0)\\cup(\\sqrt2,\\infty)$. Część wspólna: $(\\sqrt2,2)$.')

t('15', 'otwarte', 6, 'III', 'XIII.R4 XIII.R5 XIII.R6', 'Rozpatrujemy wszystkie trójkąty $ABC$, których wierzchołki $A$ i $B$ leżą na wykresie funkcji $f(x)=\\dfrac{9}{x^4}$ ($x\\ne0$), są położone symetrycznie względem osi $Oy$, a $C=\\left(0,-\\frac13\\right)$.\n\n**Oblicz współrzędne wierzchołków $A$ i $B$, dla których pole trójkąta $ABC$ jest najmniejsze. Oblicz to najmniejsze pole.**', rysunek=fig15(),
  schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik: $A=\\left(3,\\frac19\\right)$, $B=\\left(-3,\\frac19\\right)$, $P_{\\min}=\\frac43$ (z uzasadnieniem minimum).'},
           {'pkt': 5, 'kryterium': 'Uzasadnienie minimum dla $a=3$ i błąd w obliczeniu pola lub współrzędnych.'}, {'pkt': 4, 'kryterium': 'Miejsce zerowe pochodnej $a=3$ i badanie znaku.'},
           {'pkt': 3, 'kryterium': 'Pochodna: $P\'(a)=\\frac{a^4-81}{3a^4}$.'}, {'pkt': 2, 'kryterium': 'Funkcja pola $P(a)=\\frac9{a^3}+\\frac a3$ z dziedziną $a\\gt0$.'}, {'pkt': 1, 'kryterium': 'Podstawa $2a$ i wysokość $\\frac9{a^4}+\\frac13$.'}],
  uwagi=['CKE: etap modelowania (2 pkt), analiza (4 pkt).'],
  odpowiedz='$A=\\left(3,\\frac19\\right)$, $B=\\left(-3,\\frac19\\right)$, $P_{\\min}=\\frac43$', hint=['$A=\\left(a,\\frac9{a^4}\\right)$, $B=\\left(-a,\\frac9{a^4}\\right)$, $a\\gt0$; wysokość to $\\frac9{a^4}+\\frac13$.', '$P(a)=\\frac9{a^3}+\\frac a3$; zbadaj znak pochodnej.'],
  rozwiazanie='$P\'(a)=-\\frac{27}{a^4}+\\frac13=\\frac{a^4-81}{3a^4}$: ujemna na $(0,3)$, dodatnia dla $a\\gt3$. $P(3)=\\frac13+1=\\frac43$.')

# ---------- kontrola rachunków ----------
assert math.isclose(math.log2(9), 1 / math.log(2 ** .5, 3))
assert Fr(1, 2) * Fr(2, 10) / (Fr(1, 2) * Fr(2, 10) + Fr(1, 2) * Fr(3, 8)) == Fr(8, 23)
fp = lambda x: 4 * x ** 3 - 9 * x * x + 2 * x + 1; assert fp(1) == -2 and 1 - 3 + 1 + 1 + 5 == 5 and fp(0) != -2 and fp(2) != -2
x, y = 1 / (1 - 3 ** -.5), 1 / (1 + 3 ** -.5); assert math.isclose(x - y, 3 ** .5)
import itertools
assert 10 + 90 + comb(10, 3) == 220
g6 = lambda x, y: 5 * x * x - 6 * x * y + 3 * y * y - 2 * x - 4; assert all(g6(x, y) > 0 for x in [2 + i / 10 for i in range(1, 40)] for y in [j / 5 for j in range(-40, 40)])
f7 = lambda x: math.sin(x + math.pi / 4) * math.cos(x + math.pi / 4) - 2 ** .5 / 4; assert all(abs(f7(x)) < 1e-12 for x in (math.pi / 8, -math.pi / 8, 9 * math.pi / 8))
a, b = 3.0, 5.0; c2 = a * a + b * b; k = a * b / 2 / c2; assert math.isclose(a / b + b / a, 1 / (2 * k))
assert math.isclose(10 / (2 * 5 * 2 ** .5), 2 ** .5 / 2) and math.isclose(math.sin(math.radians(45)) ** 2 * math.sin(math.radians(60)) ** 2, 3 / 8)
W = lambda x: x ** 4 - 5 * x ** 3 + 4 * x * x; assert W(2) == -8 and W(3) == -18 and W(4) == 0
AF2 = 16 + 36; cs = (2 * AF2 - 16) / (2 * AF2); assert math.isclose(cs, 11 / 13) and math.isclose(math.sqrt(1 - cs * cs), 4 * 3 ** .5 / 13)
s = (-36, 144, 324, 504); assert all(s[i + 1] - s[i] == 180 for i in range(3)) and s[3] ** 2 == 2 * sum(v * v for v in s[:3]) and 144 ** 2 == (s[0] + 100) * 324
for bb in (1, 1 - 2 ** .5, 1 + 2 ** .5): assert math.isclose(abs(bb) * abs(2 - bb), 1)
ok = lambda a: a * a - (a ** 3 - 2 * a) > 0 and 2 * a > 0 and a ** 3 - 2 * a > 0; assert all(ok(a) == (2 ** .5 < a < 2) for a in [i / 50 + .001 for i in range(-150, 150)])
P = lambda a: 9 / a ** 3 + a / 3; assert math.isclose(P(3), 4 / 3) and min(P(.5 + i / 1000) for i in range(6000)) >= 4 / 3 - 1e-9

A.zapisz()
