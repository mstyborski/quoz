#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza PP sierpień 2026 → dopisywane do matura/data/arkusze/PP-2026-08.json
(sufiks -B). Ta sama struktura i wymagania co oryginał, inne liczby lub kontekst. Wyniki sprawdzone rachunkiem (asercje)."""
import itertools, math
from fractions import Fraction as Fr
from wspolne import Blizniaki, WYB, PF, UZ, UZP, luka
from rysunki import Svg, Graph

B = Blizniaki('PP-2026-08', 'matura poprawkowa PP, sierpień 2026', dop='matury poprawkowej PP, sierpień 2026')
tw = B.tw
Z = 'Zapisz obliczenia.'
SCH3 = [{'pkt': 3, 'kryterium': 'Poprawne uzupełnienie trzech zdań.'}, {'pkt': 2, 'kryterium': 'Poprawne uzupełnienie dwóch zdań.'},
        {'pkt': 1, 'kryterium': 'Poprawne uzupełnienie jednego zdania.'}]


def g11():
    g = Graph(-6, 6, -3, 4, u=22)
    g.seg((-5, 3), (-2, 3)); g.seg((-2, 3), (2, -1)); g.seg((2, -1), (5, 2))
    g.pt((-5, 3), True); g.pt((5, 2), True); g.pt((-2, 3)); g.pt((2, -1))
    g.text(g.P(3.4, 3.4), 'y = f(x)')
    return g.svg()


def fig18():
    s = Svg(300, 290); c, r = (150, 145), 115
    P = lambda deg: (c[0] + r * math.cos(math.radians(deg)), c[1] - r * math.sin(math.radians(deg)))
    A_, C, D, B_ = P(184), P(4), P(80), P(262)
    s.circle(c, r); s.angle(C, A_, D, r=32, label='γ', lr=20); s.angle(B_, D, C, r=34, label='β', lr=21)
    s.poly([A_, D, C], close=True); s.line(D, B_); s.line(B_, C); s.dot(c, r=2.4)
    s.text((A_[0] - 12, A_[1] + 6), 'A'); s.text((C[0] + 13, C[1] + 5), 'C'); s.text((D[0], D[1] - 8), 'D'); s.text((B_[0], B_[1] + 18), 'B')
    s.text((c[0], c[1] - 9), 'S')
    return s.svg()


tw('1', 1, WYB + '\n\nLiczba $\\sqrt[3]{-64}+\\sqrt[5]{32}$ jest równa',
   opcje={'A': '$(-6)$', 'B': '$(-2)$', 'C': '$2$', 'D': '$6$'}, poprawna='B',
   bledy={'A': 'Błąd znaku: $\\sqrt[5]{32}=2$, a nie $-2$.', 'C': 'Pierwiastek nieparzystego stopnia z liczby ujemnej jest ujemny: $\\sqrt[3]{-64}=-4$.', 'D': 'Błędy znaków w obu pierwiastkach.'},
   hint=['Pierwiastek stopnia nieparzystego z liczby ujemnej jest liczbą ujemną.', '$\\sqrt[3]{-64}=-4$, $\\sqrt[5]{32}=2$.'],
   rozwiazanie='$\\sqrt[3]{-64}+\\sqrt[5]{32}=-4+2=-2$.')

tw('2', 1, WYB + '\n\nLiczba $\\dfrac{2^{-2}\\cdot9^{0{,}5}}{2^{-3}\\cdot3^{-1}}$ jest równa',
   opcje={'A': '$\\tfrac{1}{18}$', 'B': '$18$', 'C': '$\\tfrac{1}{24}$', 'D': '$6$'}, poprawna='B',
   bledy={'A': 'Odwrócony ułamek: licznik $\\tfrac34$ dzieli się przez mianownik $\\tfrac1{24}$.', 'C': 'To sam mianownik ($\\tfrac18\\cdot\\tfrac13$), bez licznika.', 'D': 'Pominięte $9^{0{,}5}=3$ w liczniku.'},
   hint=['$9^{0{,}5}=\\sqrt9=3$, a $a^{-n}=\\tfrac{1}{a^n}$.', 'Licznik: $\\tfrac14\\cdot3=\\tfrac34$; mianownik: $\\tfrac18\\cdot\\tfrac13=\\tfrac1{24}$.'],
   rozwiazanie='$\\dfrac{\\tfrac34}{\\tfrac1{24}}=\\tfrac34\\cdot24=18$.')

tw('3', 1, WYB + '\n\nLiczba $\\log_9 27+\\log_9 6-\\log_9 2$ jest równa',
   opcje={'A': '$\\log_9 31$', 'B': '$\\tfrac32$', 'C': '$2$', 'D': '$81$'}, poprawna='C',
   bledy={'A': 'Logarytmów nie dodaje się przez dodawanie liczb logarytmowanych: $\\log_9 27+\\log_9 6=\\log_9(27\\cdot6)$.', 'B': 'To wartość samego pierwszego składnika, $\\log_9 27$.',
          'D': 'To liczba logarytmowana, a nie wartość logarytmu.'},
   hint=['Suma logarytmów to logarytm iloczynu, różnica – logarytm ilorazu.', '$\\frac{27\\cdot6}{2}=81=9^2$.'],
   rozwiazanie='$\\log_9\\dfrac{27\\cdot6}{2}=\\log_9 81=2$.')

tw('4', 1, WYB + '\n\nLiczba $(\\sqrt2+\\pi)^2-(\\sqrt2-\\pi)^2$ jest równa',
   opcje={'A': '$0$', 'B': '$2\\pi^2$', 'C': '$4\\sqrt2\\pi$', 'D': '$2\\sqrt2\\pi$'}, poprawna='C',
   bledy={'A': 'Kwadraty sumy i różnicy różnią się wyrazem $2ab$, który występuje w nich z przeciwnymi znakami.', 'B': 'Wyrazy $\\pi^2$ redukują się, bo w obu kwadratach mają znak plus.',
          'D': 'Wyraz $2\\sqrt2\\pi$ odejmujemy ze znakiem minus, więc różnica to $2\\cdot2\\sqrt2\\pi$.'},
   hint=['$a^2-b^2=(a-b)(a+b)$ albo rozwiń oba kwadraty.', '$(a+b)^2-(a-b)^2=4ab$.'],
   rozwiazanie='$(\\sqrt2+\\pi-\\sqrt2+\\pi)(\\sqrt2+\\pi+\\sqrt2-\\pi)=2\\pi\\cdot2\\sqrt2=4\\sqrt2\\pi$.')

tw('5', 2, '**Wykaż, że dla każdej nieparzystej liczby całkowitej $n$ liczba $5n^2+10n+25$ jest podzielna przez $20$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Przeprowadzenie pełnego rozumowania.'},
            {'pkt': 1, 'kryterium': 'Zapisanie $5n^2+10n+25=5\\left[(n+1)^2+4\\right]$ albo podstawienie $n=2k+1$ i doprowadzenie do postaci $20k^2+40k+40$.'}],
   odpowiedz='dowód', hint=['$5n^2+10n+25=5\\left[(n+1)^2+4\\right]$.', 'Dla nieparzystego $n$ liczba $n+1=2k$ jest parzysta.'],
   rozwiazanie='$5n^2+10n+25=5\\left[(n+1)^2+4\\right]=5(4k^2+4)=20(k^2+1)$, gdzie $n+1=2k$.')

tw('6', 1, 'Dana jest nierówność\n$$\\frac{5+3x}{4}\\ge\\frac{1}{12}$$\n\n' + WYB + '\n\nNajmniejszą liczbą całkowitą, która spełnia tę nierówność, jest',
   opcje={'A': '$(-3)$', 'B': '$(-2)$', 'C': '$(-1)$', 'D': '$0$'}, poprawna='C',
   bledy={'A': 'Liczba $-3$ jest mniejsza od $-\\frac{14}{9}$, więc nie spełnia nierówności.', 'B': 'Liczba $-2$ jest mniejsza od $-1\\frac59$, więc nie spełnia nierówności.', 'D': 'Liczba $0$ spełnia nierówność, ale spełnia ją też mniejsza liczba $-1$.'},
   hint=['Pomnóż obie strony przez $12$.', '$15+9x\\ge1$.'],
   rozwiazanie='$15+9x\\ge1$, $x\\ge-\\tfrac{14}{9}=-1\\tfrac59$. Najmniejsza liczba całkowita spełniająca nierówność to $-1$.')

tw('7', 1, WYB + '\n\nSuma wszystkich rozwiązań równania $(x^2-16)(x-3)=0$ jest równa',
   opcje={'A': '$(-3)$', 'B': '$0$', 'C': '$3$', 'D': '$11$'}, poprawna='C',
   bledy={'A': 'Rozwiązaniem równania $x-3=0$ jest $3$, a nie $-3$.', 'B': 'Rozwiązania $4$ i $-4$ znoszą się, ale zostaje jeszcze $3$.', 'D': 'Rozwiązanie $-4$ dodajemy ze znakiem minus.'},
   hint=['Iloczyn jest równy zeru, gdy któryś czynnik jest zerem.', '$x^2-16=0\\iff x=\\pm4$.'],
   rozwiazanie='Rozwiązania: $-4,4,3$. Ich suma wynosi $3$.')

tw('8', 1, WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od $(-3)$, $0$ oraz $3$ wartość wyrażenia $\\dfrac{3}{x^2-3x}:\\dfrac{2x}{9-x^2}$ jest równa wartości wyrażenia',
   opcje={'A': '$\\dfrac{3x+9}{2x^2}$', 'B': '$\\dfrac{-3x-9}{2x^2}$', 'C': '$\\dfrac{6}{(x-3)^2\\cdot(x+3)}$', 'D': '$\\dfrac{-6}{(x-3)^2\\cdot(x+3)}$'}, poprawna='B',
   bledy={'A': 'Zgubiony znak: $\\frac{9-x^2}{x-3}=\\frac{(3-x)(3+x)}{x-3}=-(x+3)$.', 'C': 'Dzielenie zamieniono na mnożenie bez odwrócenia drugiego ułamka.', 'D': 'Dzielenie zamieniono na mnożenie bez odwrócenia drugiego ułamka.'},
   hint=['Dzielenie przez ułamek to mnożenie przez jego odwrotność.', '$x^2-3x=x(x-3)$, $9-x^2=(3-x)(3+x)$.'],
   rozwiazanie='$\\dfrac{3}{x(x-3)}\\cdot\\dfrac{(3-x)(3+x)}{2x}=\\dfrac{-3(x+3)}{2x^2}=\\dfrac{-3x-9}{2x^2}$.')

tw('9', 2, '**Rozwiąż nierówność**\n$$x(2x+5)\\le3$$\n**Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny zbiór rozwiązań: $\\left[-3,\\tfrac12\\right]$.'}, {'pkt': 1, 'kryterium': 'Wyznaczenie pierwiastków trójmianu $2x^2+5x-3$: $-3$ i $\\frac12$.'}],
   odpowiedz='$x\\in\\left[-3,\\tfrac12\\right]$', hint=['Przenieś wszystko na lewą stronę: $2x^2+5x-3\\le0$.', '$\\Delta=25+24=49$.'],
   rozwiazanie='$2x^2+5x-3\\le0$, $\\Delta=49$, $x_1=\\dfrac{-5-7}{4}=-3$, $x_2=\\dfrac{-5+7}{4}=\\tfrac12$. Parabola ma ramiona w górę, więc $x\\in\\left[-3,\\tfrac12\\right]$.')

tw('10', 2, 'W pewnym sklepie papierniczym zeszyt kosztuje $x$ złotych, a długopis kosztuje $y$ złotych. Kasia kupiła w tym sklepie $5$ zeszytów oraz $3$ długopisy i zapłaciła za te zakupy $29{,}80$ zł. Tomek kupił w tym sklepie $2$ zeszyty oraz $7$ długopisów i zapłacił za te zakupy $27$ złotych.\n\n**Oblicz cenę $x$ zeszytu. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $x=4{,}40$ zł.'}, {'pkt': 1, 'kryterium': 'Zapisanie układu równań $5x+3y=29{,}8$ i $2x+7y=27$.'}],
   odpowiedz='$4{,}40$ zł', hint=['$5x+3y=29{,}8$ i $2x+7y=27$.', 'Pomnóż pierwsze równanie przez $7$, drugie przez $3$ i odejmij.'],
   rozwiazanie='$35x+21y=208{,}6$ i $6x+21y=81$, więc $29x=127{,}6$, $x=4{,}4$. Zeszyt kosztuje $4{,}40$ zł (długopis $2{,}60$ zł).')

tw('11', 3, UZP, wstep='Funkcja $f$ jest określona następująco:\n$$f(x)=\\begin{cases}3 & \\text{dla } x\\in(-5,-2]\\\\ -x+1 & \\text{dla } x\\in(-2,2]\\\\ x-3 & \\text{dla } x\\in(2,5)\\end{cases}$$\nWykres funkcji $y=f(x)$ przedstawiono na rysunku.', rysunek=g11(), schemat=SCH3,
   luki=[luka('1. Zbiorem wartości funkcji $f$ jest przedział', '[-1,3]', '[-1,3]', '<-1,3>'), luka('2. Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości ujemne, jest przedział', '(1,3)', '(1,3)'),
         luka('3. Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje największą wartość, jest przedział', '(-5,-2]', '(-5,-2]', '(-5,-2>')],
   bledy_luk={'1': {'(-1,3]': 'Wartość $-1$ jest przyjmowana dla $x=2$ (punkt zamalowany).', '[-1,3)': 'Wartość $3$ jest przyjmowana na przedziale $(-5,-2]$.'},
              '2': {'[1,3]': '$f(1)=0$ i $f(3)=0$ – zero nie jest liczbą ujemną.', '(1,2]': 'Na przedziale $(2,3)$ funkcja też przyjmuje wartości ujemne.'}, '3': {'(-5,-2)': '$f(-2)=3$, więc $-2$ też należy do tego zbioru.'}},
   hint=['Odczytaj najniższy i najwyższy punkt wykresu; uważaj na puste kółka.', 'Wartości ujemne: część wykresu pod osią $Ox$, między miejscami zerowymi $1$ i $3$.'],
   rozwiazanie='Najmniejsza wartość $f(2)=-1$, największa $3$, więc zbiór wartości to $[-1,3]$. $f(x)<0$ dla $x\\in(1,3)$. Wartość $3$ jest przyjmowana dla $x\\in(-5,-2]$.')

tw('12', 2, 'Funkcja liniowa $f$ jest określona wzorem $f(x)=-2x+m^2-4m$, gdzie $m$ jest pewną liczbą rzeczywistą. W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $f$ przecina oś $Oy$ w punkcie o współrzędnych $(0,-4)$.\n\n**Oblicz $m$. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $m=2$.'}, {'pkt': 1, 'kryterium': 'Zapisanie równania $m^2-4m=-4$.'}],
   odpowiedz='$m=2$', hint=['Wykres przecina oś $Oy$ w punkcie $(0,f(0))$.', '$m^2-4m+4=(m-2)^2$.'],
   rozwiazanie='$f(0)=m^2-4m=-4$, więc $m^2-4m+4=(m-2)^2=0$ i $m=2$.')

W13 = 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=-3(x+1)^2+6$.'
tw('13.1', 1, PF, wstep=W13,
   stwierdzenia=['Funkcja $f$ ma dwa rzeczywiste miejsca zerowe.', 'W kartezjańskim układzie współrzędnych $(x,y)$ osią symetrii wykresu funkcji $f$ jest prosta o równaniu $x=1$.'], poprawna='PF',
   bledy_pf={'1': 'Wierzchołek $(-1,6)$ leży nad osią $Ox$, a ramiona są skierowane w dół, więc parabola przecina oś $Ox$ dwa razy.', '2': 'Oś symetrii przechodzi przez wierzchołek $(-1,6)$: $x=-1$.'},
   hint=['Postać kanoniczna $a(x-p)^2+q$: wierzchołek $(p,q)$.', 'Tu $p=-1$, $q=6$, $a=-3<0$.'],
   rozwiazanie='Wierzchołek $W=(-1,6)$, ramiona w dół, więc są dwa miejsca zerowe (P). Oś symetrii: $x=-1$ (F).')

tw('13.2', 1, WYB + '\n\nWzorem funkcji $f$ zapisanym w postaci ogólnej jest', wstep=W13,
   opcje={'A': '$f(x)=-3x^2+3$', 'B': '$f(x)=-3x^2-6x+3$', 'C': '$f(x)=-3x^2-6x+7$', 'D': '$f(x)=-3x^2+6x+3$'}, poprawna='B',
   bledy={'A': 'Pominięty wyraz $2x$ w kwadracie sumy $(x+1)^2$.', 'C': 'Liczbę $-3$ mnożymy przez każdy wyraz nawiasu, także przez $1$.', 'D': 'Błąd znaku: $(x+1)^2=x^2+2x+1$.'},
   hint=['$(x+1)^2=x^2+2x+1$.', 'Pomnóż przez $-3$ i dodaj $6$.'],
   rozwiazanie='$-3(x^2+2x+1)+6=-3x^2-6x-3+6=-3x^2-6x+3$.')

W14 = 'Ciąg $(a_n)$ jest określony wzorem $a_n=3\\cdot2^{n-4}$ dla każdej liczby naturalnej $n\\ge1$.'
tw('14.1', 1, WYB + '\n\nDrugi wyraz ciągu $(a_n)$ jest równy', wstep=W14,
   opcje={'A': '$\\tfrac{3}{16}$', 'B': '$\\tfrac34$', 'C': '$\\tfrac32$', 'D': '$12$'}, poprawna='B',
   bledy={'A': 'Wykładnik to $2-4=-2$, a nie $-4$.', 'C': 'Wykładnik to $2-4=-2$, a nie $-1$.', 'D': 'Błąd znaku w wykładniku: $2^{-2}=\\frac14$, a nie $4$.'},
   hint=['Podstaw $n=2$.', '$2^{-2}=\\frac14$.'],
   rozwiazanie='$a_2=3\\cdot2^{-2}=\\tfrac34$.')

tw('14.2', 1, WYB + '\n\nCiąg $(a_n)$ jest', wstep=W14,
   opcje={'A': 'arytmetyczny i rosnący.', 'B': 'arytmetyczny i malejący.', 'C': 'geometryczny i rosnący.', 'D': 'geometryczny i malejący.'}, poprawna='C',
   bledy={'A': 'Różnice kolejnych wyrazów nie są stałe; stały jest iloraz $2$.', 'B': 'Wyrazy rosną, a ciąg nie jest arytmetyczny.', 'D': 'Wyrazy są dodatnie, a iloraz $2>1$, więc ciąg rośnie.'},
   hint=['Policz iloraz $\\frac{a_{n+1}}{a_n}$.', 'Ciąg geometryczny o dodatnich wyrazach i ilorazie większym od $1$ jest rosnący.'],
   rozwiazanie='$\\dfrac{a_{n+1}}{a_n}=2$ – ciąg geometryczny; wyrazy są dodatnie, a iloraz większy od $1$, więc ciąg jest rosnący.')

tw('15', 3, 'Ciąg arytmetyczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Suma $S_8$ ośmiu początkowych kolejnych wyrazów tego ciągu jest równa $100$. Średnia arytmetyczna drugiego, piątego i szóstego wyrazu tego ciągu jest równa $14$.\n\n**Oblicz pierwszy wyraz i różnicę ciągu $(a_n)$. Zapisz obliczenia.**',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawne wyniki: $a_1=44$, $r=-9$.'}, {'pkt': 2, 'kryterium': 'Układ równań $2a_1+7r=25$ i $3a_1+10r=42$ (lub równoważny).'},
            {'pkt': 1, 'kryterium': 'Jedno z równań: $4(2a_1+7r)=100$ albo $a_2+a_5+a_6=42$ zapisane przez $a_1$ i $r$.'}],
   odpowiedz='$a_1=44$, $r=-9$', hint=['$S_8=\\frac{2a_1+7r}{2}\\cdot8$.', '$a_2+a_5+a_6=3a_1+10r=42$.'],
   rozwiazanie='$4(2a_1+7r)=100\\Rightarrow2a_1+7r=25$. $3a_1+10r=42$. Z pierwszego $a_1=\\tfrac{25-7r}{2}$; podstawiając: $75-21r+20r=84$, $r=-9$, $a_1=44$.')

tw('16', 1, 'Trzywyrazowy ciąg $(x,\\ x+6,\\ 3x+18)$, o wszystkich wyrazach dodatnich, jest geometryczny.\n\n' + WYB + '\n\nIloraz tego ciągu jest równy',
   opcje={'A': '$(-6)$', 'B': '$(-1)$', 'C': '$3$', 'D': '$9$'}, poprawna='C',
   bledy={'A': '$-6$ to odrzucona wartość $x$, a nie iloraz.', 'B': 'Iloraz ciągu o wyrazach dodatnich jest dodatni.', 'D': '$9$ to drugi wyraz ciągu $(3,9,27)$, a nie iloraz.'},
   hint=['Warunek: $(x+6)^2=x(3x+18)$.', 'Zauważ, że $3x+18=3(x+6)$.'],
   rozwiazanie='$x^2+12x+36=3x^2+18x\\Rightarrow x^2+3x-18=0$, $x=3$ (wyrazy dodatnie). Ciąg: $3,9,27$, iloraz $q=3$.')

tw('17', 1, 'Kąt $\\alpha$ jest ostry i spełnia warunek $\\sqrt3\\sin\\alpha+\\cos^2\\alpha=\\cos\\alpha-\\sin^2\\alpha+1$.\n\n' + WYB + '\n\nTangens kąta $\\alpha$ jest równy',
   opcje={'A': '$\\tfrac{\\sqrt3}{3}$', 'B': '$\\tfrac{\\sqrt3}{2}$', 'C': '$1$', 'D': '$\\sqrt3$'}, poprawna='A',
   bledy={'B': 'To sinus kąta $60^\\circ$, a nie tangens szukanego kąta.', 'C': 'Po redukcji zostaje $\\sqrt3\\sin\\alpha=\\cos\\alpha$, a nie $\\sin\\alpha=\\cos\\alpha$.', 'D': 'Odwrócony iloraz: $\\operatorname{tg}\\alpha=\\frac{\\sin\\alpha}{\\cos\\alpha}=\\frac1{\\sqrt3}$.'},
   hint=['Przenieś $\\sin^2\\alpha$ na lewą stronę: $\\sin^2\\alpha+\\cos^2\\alpha=1$.', 'Zostaje $\\sqrt3\\sin\\alpha=\\cos\\alpha$.'],
   rozwiazanie='$\\sqrt3\\sin\\alpha+1=\\cos\\alpha+1$, czyli $\\operatorname{tg}\\alpha=\\frac{1}{\\sqrt3}=\\frac{\\sqrt3}3$.')

tw('18', 1, 'Cztery różne punkty: $A$, $B$, $C$ oraz $D$, leżą na okręgu o środku w punkcie $S$. Odcinek $AC$ jest średnicą tego okręgu. Cięciwa $BD$ przecina tę średnicę. Kąt wpisany $DBC$ ma miarę $\\beta=28^\\circ$. Oznaczmy przez $\\gamma$ miarę kąta wpisanego $ACD$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara $\\gamma$ jest równa', rysunek=fig18(),
   opcje={'A': '$28^\\circ$', 'B': '$56^\\circ$', 'C': '$62^\\circ$', 'D': '$152^\\circ$'}, poprawna='C',
   bledy={'A': 'Kąt $DBC$ jest równy kątowi $DAC$, a nie kątowi $ACD$.', 'B': 'To kąt środkowy $DSC$ oparty na łuku $DC$.', 'D': 'Kąty trójkąta $ADC$ sumują się do $180^\\circ$, a kąt przy $D$ jest prosty.'},
   hint=['Kąty wpisane oparte na tym samym łuku $DC$ są równe: $|\\sphericalangle DAC|=\\beta$.', 'Kąt $ADC$ jest oparty na średnicy, więc jest prosty.'],
   rozwiazanie='$|\\sphericalangle DAC|=\\beta=28^\\circ$, kąt $ADC$ prosty, więc $\\gamma=90^\\circ-28^\\circ=62^\\circ$.')

tw('19', 4, 'W trapezie równoramiennym $ABCD$ przekątna $BD$ ma długość $25$ i tworzy z dłuższą podstawą $AB$ taki kąt ostry $\\alpha$, że $\\cos\\alpha=\\frac45$. Różnica długości podstaw $AB$ i $CD$ tego trapezu jest równa $16$.\n\n**Oblicz długość ramienia $AD$ tego trapezu. Zapisz obliczenia.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $|AD|=17$.'}, {'pkt': 3, 'kryterium': 'Obliczenie wysokości $h=15$ i odcinka $|AE|=8$.'},
            {'pkt': 2, 'kryterium': 'Obliczenie wysokości trapezu $h=15$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $\\sin\\alpha=\\frac35$ albo zapis $|AE|=\\frac{|AB|-|CD|}{2}$.'}],
   odpowiedz='$|AD|=17$', hint=['$\\sin\\alpha=\\frac35$, a wysokość $h=|BD|\\sin\\alpha$.', 'W trapezie równoramiennym spodek wysokości $E$ odcina od podstawy $|AE|=\\frac{|AB|-|CD|}{2}$.'],
   rozwiazanie='$\\sin\\alpha=\\tfrac35$, więc $h=25\\cdot\\tfrac35=15$. $|AE|=\\tfrac{16}{2}=8$. $|AD|=\\sqrt{8^2+15^2}=17$.')

tw('20', 1, 'W prostokątnym trójkącie równoramiennym przyprostokątna ma długość $6$.\n\n' + WYB + '\n\nObwód tego trójkąta jest równy',
   opcje={'A': '$6(\\sqrt2+1)$', 'B': '$6(\\sqrt2+2)$', 'C': '$12(\\sqrt2+1)$', 'D': '$18$'}, poprawna='B',
   bledy={'A': 'Uwzględniona tylko jedna przyprostokątna.', 'C': 'Przeciwprostokątna ma długość $6\\sqrt2$, a nie $12\\sqrt2$.', 'D': 'Przeciwprostokątna jest dłuższa od przyprostokątnej: ma długość $6\\sqrt2$.'},
   hint=['Przeciwprostokątna trójkąta prostokątnego równoramiennego: $a\\sqrt2$.', 'Obwód: $2a+a\\sqrt2$.'],
   rozwiazanie='Przeciwprostokątna $6\\sqrt2$. Obwód: $12+6\\sqrt2=6(\\sqrt2+2)$.')

tw('21', 1, 'Trójkąt $ABC$ o bokach długości $|AB|=4$, $|AC|=7$ i $|BC|=9$ jest podobny do trójkąta $KLM$ o obwodzie $30$.\n\n' + WYB + '\n\nNajdłuższy bok trójkąta $KLM$ ma długość',
   opcje={'A': '$6$', 'B': '$10{,}5$', 'C': '$13{,}5$', 'D': '$19$'}, poprawna='C',
   bledy={'A': 'To najkrótszy bok trójkąta $KLM$.', 'B': 'To bok odpowiadający bokowi długości $7$.', 'D': 'Boki mnożymy przez skalę $\\frac32$, a nie zwiększamy o różnicę obwodów.'},
   hint=['Obwód $ABC$: $4+7+9=20$.', 'Skala $k=\\frac{30}{20}$.'],
   rozwiazanie='Skala $k=\\tfrac{30}{20}=\\tfrac32$, najdłuższy bok $KLM$: $9\\cdot\\tfrac32=13{,}5$.')

W22 = 'W kartezjańskim układzie współrzędnych $(x,y)$ punkty $A=(0,-5)$, $B=(3,4)$ oraz $C=(0,5)$ są wierzchołkami trójkąta prostokątnego.'
tw('22.1', 1, WYB + '\n\nBok $AB$ tego trójkąta zawiera się w prostej o równaniu', wstep=W22,
   opcje={'A': '$y=-3x+5$', 'B': '$y=-3x-5$', 'C': '$y=3x+5$', 'D': '$y=3x-5$'}, poprawna='D',
   bledy={'A': 'Prosta $AB$ rośnie: $a=\\frac{4-(-5)}{3}=3$, a wyraz wolny to $-5$.', 'B': 'Współczynnik kierunkowy jest dodatni: $a=3$.', 'C': 'Wyraz wolny to druga współrzędna punktu $A=(0,-5)$.'},
   hint=['$a=\\frac{y_B-y_A}{x_B-x_A}$.', 'Punkt $A$ leży na osi $Oy$, więc $b=-5$.'],
   rozwiazanie='$a=\\tfrac{9}{3}=3$, $b=-5$, więc $y=3x-5$.')

tw('22.2', 1, WYB + '\n\nTangens kąta ostrego $CAB$ jest równy', wstep=W22,
   opcje={'A': '$\\tfrac13$', 'B': '$3$', 'C': '$\\tfrac{\\sqrt{10}}{10}$', 'D': '$\\tfrac{3\\sqrt{10}}{10}$'}, poprawna='A',
   bledy={'B': 'To tangens drugiego kąta ostrego, $ACB$.', 'C': 'To sinus kąta $CAB$, a nie tangens.', 'D': 'To cosinus kąta $CAB$, a nie tangens.'},
   hint=['Sprawdź, przy którym wierzchołku jest kąt prosty: porównaj współczynniki kierunkowe prostych $AB$ i $BC$.', 'Kąt prosty jest przy $B$; $\\operatorname{tg}\\sphericalangle CAB=\\frac{|BC|}{|AB|}$.'],
   rozwiazanie='$a_{AB}=3$, $a_{BC}=\\tfrac{5-4}{0-3}=-\\tfrac13$, więc kąt prosty jest przy $B$. $|BC|=\\sqrt{9+1}=\\sqrt{10}$, $|AB|=\\sqrt{9+81}=3\\sqrt{10}$, $\\operatorname{tg}\\sphericalangle CAB=\\tfrac{\\sqrt{10}}{3\\sqrt{10}}=\\tfrac13$.')

W23 = 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest okrąg $\\mathcal{O}$ o środku w punkcie $S=(5,-2)$. Odcinek $AB$, gdzie $A=(-7,3)$ i $B=(17,y_B)$, jest średnicą okręgu $\\mathcal{O}$.'
tw('23.1', 1, WYB + '\n\nWspółrzędna $y_B$ punktu $B$ jest równa', wstep=W23,
   opcje={'A': '$(-7)$', 'B': '$(-5)$', 'C': '$\\tfrac12$', 'D': '$7$'}, poprawna='A',
   bledy={'B': 'Środek to średnia współrzędnych: $\\frac{3+y_B}{2}=-2$, a nie $3+y_B=-2$.', 'C': 'To średnia drugich współrzędnych punktów $A$ i $S$.', 'D': 'Błąd znaku: $y_B=-4-3$.'},
   hint=['$S$ jest środkiem odcinka $AB$.', '$\\dfrac{3+y_B}{2}=-2$.'],
   rozwiazanie='$\\dfrac{3+y_B}{2}=-2\\Rightarrow y_B=-4-3=-7$.')

tw('23.2', 1, WYB + '\n\nOkrąg $\\mathcal{O}$ jest określony równaniem', wstep=W23,
   opcje={'A': '$(x-5)^2+(y+2)^2=169$', 'B': '$(x-5)^2+(y+2)^2=13$', 'C': '$(x+5)^2+(y-2)^2=169$', 'D': '$(x-5)^2+(y+2)^2=676$'}, poprawna='A',
   bledy={'B': 'Po prawej stronie równania stoi kwadrat promienia: $13^2=169$.', 'C': 'Błędne znaki współrzędnych środka: $S=(5,-2)$.', 'D': '$676=26^2$ to kwadrat średnicy, a nie promienia.'},
   hint=['$r=|SA|$.', '$|SA|=\\sqrt{12^2+5^2}$.'],
   rozwiazanie='$r=|SA|=\\sqrt{144+25}=13$, więc $(x-5)^2+(y+2)^2=169$.')

tw('24', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ proste $k$ oraz $l$ są określone równaniami\n$$k:\\ y=(2m+1)x+(m-2)\\qquad l:\\ y=7x-1$$\n\n' + WYB + '\n\nProste $k$ oraz $l$ są równoległe, gdy liczba $m$ jest równa',
   opcje={'A': '$(-4)$', 'B': '$1$', 'C': '$3$', 'D': '$7$'}, poprawna='C',
   bledy={'A': 'Współczynniki kierunkowe mają być równe, a nie przeciwne.', 'B': 'Przyrównano wyrazy wolne zamiast współczynników kierunkowych.', 'D': '$7$ to współczynnik kierunkowy prostej $l$, a nie wartość $m$.'},
   hint=['Proste równoległe mają równe współczynniki kierunkowe.', '$2m+1=7$.'],
   rozwiazanie='$2m+1=7\\Rightarrow m=3$ (wyrazy wolne $1$ i $-1$ są różne, więc proste się nie pokrywają).')

tw('25', 1, 'Każda z krawędzi graniastosłupa prawidłowego trójkątnego ma długość $6$.\n\n' + WYB + '\n\nObjętość tego graniastosłupa jest równa',
   opcje={'A': '$9\\sqrt3$', 'B': '$18\\sqrt3$', 'C': '$54\\sqrt3$', 'D': '$216$'}, poprawna='C',
   bledy={'A': 'To pole podstawy, a nie objętość.', 'B': 'To objętość ostrosłupa o tej podstawie i wysokości.', 'D': 'To objętość sześcianu o krawędzi $6$.'},
   hint=['Podstawa to trójkąt równoboczny o boku $6$: $P_p=\\frac{a^2\\sqrt3}{4}$.', '$V=P_p\\cdot H$, $H=6$.'],
   rozwiazanie='$P_p=\\tfrac{36\\sqrt3}{4}=9\\sqrt3$, $V=9\\sqrt3\\cdot6=54\\sqrt3$.')

tw('26', 1, 'Krawędź boczna ostrosłupa prawidłowego czworokątnego ma długość $10$ i jest nachylona do płaszczyzny podstawy pod kątem $45^\\circ$.\n\n' + WYB + '\n\nWysokość tego ostrosłupa jest równa',
   opcje={'A': '$5$', 'B': '$5\\sqrt2$', 'C': '$5\\sqrt3$', 'D': '$10$'}, poprawna='B',
   bledy={'A': 'To wysokość przy kącie nachylenia $30^\\circ$.', 'C': 'To wysokość przy kącie nachylenia $60^\\circ$.', 'D': 'To długość krawędzi bocznej, a nie wysokość.'},
   hint=['Krawędź boczna, wysokość i połowa przekątnej podstawy tworzą trójkąt prostokątny.', '$H=10\\sin45^\\circ$.'],
   rozwiazanie='$H=10\\sin45^\\circ=10\\cdot\\tfrac{\\sqrt2}{2}=5\\sqrt2$.')

tw('27', 1, 'W pewnym graniastosłupie liczba wszystkich krawędzi jest o $14$ większa od liczby wszystkich ścian.\n\n' + WYB + '\n\nPodstawą tego graniastosłupa jest',
   opcje={'A': 'sześciokąt.', 'B': 'siedmiokąt.', 'C': 'ośmiokąt.', 'D': 'czternastokąt.'}, poprawna='C',
   bledy={'A': 'Graniastosłup sześciokątny ma $18$ krawędzi i $8$ ścian: różnica $10$.', 'B': 'Liczba ścian to $n+2$, a nie $n$: dla $n=7$ różnica wynosi $12$.', 'D': 'Różnica $14$ to $2n-2$, a nie $n$.'},
   hint=['Graniastosłup o podstawie $n$-kąta ma $3n$ krawędzi i $n+2$ ściany.', '$3n-(n+2)=14$.'],
   rozwiazanie='$3n-(n+2)=2n-2=14$, więc $n=8$: podstawą jest ośmiokąt.')

tw('28', 1, 'Doświadczenie losowe polega na dwukrotnym rzucie symetryczną sześcienną kostką do gry, która na każdej ściance ma inną liczbę oczek – od jednego oczka do sześciu oczek. Zdarzenie $A$ polega na tym, że iloczyn liczb wyrzuconych oczek będzie równy $12$.\n\n' + WYB + '\n\nPrawdopodobieństwo zdarzenia $A$ jest równe',
   opcje={'A': '$\\tfrac{2}{36}$', 'B': '$\\tfrac{3}{36}$', 'C': '$\\tfrac{4}{36}$', 'D': '$\\tfrac{6}{36}$'}, poprawna='C',
   bledy={'A': 'Pary $(2,6)$ i $(6,2)$ to dwa różne wyniki; podobnie $(3,4)$ i $(4,3)$.', 'B': 'Pominięta jedna z par uporządkowanych.', 'D': '$12=1\\cdot12$ nie jest możliwe, bo na kostce nie ma $12$ oczek.'},
   hint=['Rozłóż $12$ na iloczyn dwóch liczb od $1$ do $6$.', 'Wyniki to pary uporządkowane: $(2,6)$ i $(6,2)$ są różne.'],
   rozwiazanie='$(2,6)$, $(6,2)$, $(3,4)$, $(4,3)$. $P(A)=\\tfrac4{36}$.')

W29 = 'Wśród $80$ osób przeprowadzono ankietę, w której zadano pytanie: *Ile godzin snu potrzebujesz, aby być wypoczętym?* Każdy z ankietowanych zaznaczył dokładnie jedną odpowiedź. Wyniki ankiety przedstawiono w tabeli.\n\n| Deklarowana liczba godzin snu | 4 | 5 | 6 | 7 | 8 | 9 | 10 |\n|---|---|---|---|---|---|---|---|\n| Liczba osób | 4 | 6 | 18 | 16 | 14 | 12 | 10 |'
tw('29', 3, UZ, wstep=W29, schemat=SCH3,
   luki=[luka('1. Mediana deklarowanej liczby godzin snu przez osoby uczestniczące w ankiecie jest równa', '7'),
         luka('2. Dominanta deklarowanej liczby godzin snu przez osoby uczestniczące w ankiecie jest równa', '6'),
         luka('3. Prawdopodobieństwo zdarzenia polegającego na tym, że jedna osoba wybrana losowo spośród ankietowanych zadeklarowała $9$ godzin snu, jest równe', '3/20', '3/20', '12/80', '0,15', '15%', '6/40')],
   bledy_luk={'1': {'7,5': 'Osoby na $40.$ i $41.$ miejscu deklarują po $7$ godzin.', '16': 'Mediana to wartość cechy, a nie liczba osób.'}, '2': {'18': 'Dominanta to wartość cechy, a nie liczba osób.'}, '3': {'12': 'Prawdopodobieństwo to liczba z przedziału $[0,1]$: $\\frac{12}{80}$.'}},
   hint=['Mediana przy $80$ odpowiedziach: średnia $40.$ i $41.$ wartości po uporządkowaniu.', 'Liczebności narastająco: $4,10,28,44,\\dots$'],
   rozwiazanie='Narastająco: $4,10,28,44,58,70,80$ – osoby na $40.$ i $41.$ miejscu deklarują $7$ h, mediana $7$. Dominanta: $6$ ($18$ osób). $P=\\tfrac{12}{80}=\\tfrac3{20}$.')

tw('30', 4, 'Rozważamy wszystkie walce, których przekrój osiowy ma obwód równy $24$. Niech $P(r)$ oznacza pole powierzchni bocznej takiego walca w zależności od promienia $r$ podstawy walca.\n\n**Wyznacz wzór i dziedzinę funkcji $P$ zmiennej $r$. Oblicz promień $r$ podstawy tego z rozważanych walców, którego pole powierzchni bocznej jest największe. Zapisz obliczenia.**',
   schemat=[{'pkt': 4, 'kryterium': 'Wzór $P(r)=24\\pi r-8\\pi r^2$, dziedzina $(0,3)$ i wynik $r=\\frac32$.'}, {'pkt': 3, 'kryterium': 'Wzór funkcji i pierwsza współrzędna wierzchołka $r=\\frac32$ (bez dziedziny albo z błędną dziedziną).'},
            {'pkt': 2, 'kryterium': 'Wzór funkcji $P(r)=2\\pi r(12-4r)$ i dziedzina $(0,3)$.'}, {'pkt': 1, 'kryterium': 'Zależność $H=12-4r$.'}],
   odpowiedz='$P(r)=24\\pi r-8\\pi r^2$, $r\\in(0,3)$; $r=\\frac32$', hint=['Przekrój osiowy to prostokąt o bokach $2r$ i $H$: $2(2r+H)=24$.', '$P(r)=2\\pi rH$ to funkcja kwadratowa zmiennej $r$ o ramionach skierowanych w dół.'],
   rozwiazanie='$2(2r+H)=24\\Rightarrow H=12-4r$. $P(r)=2\\pi r(12-4r)=-8\\pi r^2+24\\pi r$, dziedzina: $r>0$ i $H>0$, czyli $r\\in(0,3)$. Wierzchołek w $r=\\dfrac{-24\\pi}{2\\cdot(-8\\pi)}=\\tfrac32\\in(0,3)$ – pole jest największe dla $r=\\tfrac32$.')

# ---------- kontrola rachunków ----------
assert round(-(64 ** (1 / 3)) + 32 ** (1 / 5)) == -2
assert Fr(1, 4) * 3 / (Fr(1, 8) * Fr(1, 3)) == 18 and Fr(1, 4) / Fr(1, 24) == 6
assert math.isclose(math.log(27, 9) + math.log(6, 9) - math.log(2, 9), 2)
assert math.isclose((math.sqrt(2) + math.pi) ** 2 - (math.sqrt(2) - math.pi) ** 2, 4 * math.sqrt(2) * math.pi)
assert all((5 * n * n + 10 * n + 25) % 20 == 0 for n in range(-51, 52, 2))
assert min(x for x in range(-10, 10) if Fr(5 + 3 * x, 4) >= Fr(1, 12)) == -1
assert sum(x for x in range(-10, 10) if (x * x - 16) * (x - 3) == 0) == 3
for x in (-2.5, 1.5, 4.2):
    assert math.isclose((3 / (x * x - 3 * x)) / (2 * x / (9 - x * x)), (-3 * x - 9) / (2 * x * x))
assert [x for x in [i / 2 for i in range(-20, 20)] if x * (2 * x + 5) <= 3] == [-3 + i / 2 for i in range(8)]
x, y = Fr(44, 10), Fr(26, 10); assert 5 * x + 3 * y == Fr(298, 10) and 2 * x + 7 * y == 27
f11 = lambda x: 3 if -5 < x <= -2 else (-x + 1 if -2 < x <= 2 else x - 3)
xs = [i / 100 for i in range(-499, 500)]; assert min(map(f11, xs)) == -1 and max(map(f11, xs)) == 3
assert all((f11(t) < 0) == (1 < t < 3) for t in xs) and all((f11(t) == 3) == (-5 < t <= -2) for t in xs)
assert [m for m in range(-10, 10) if m * m - 4 * m == -4] == [2]
f13 = lambda x: -3 * (x + 1) ** 2 + 6; assert all(f13(x) == -3 * x * x - 6 * x + 3 for x in range(-5, 6)) and f13(-1 + math.sqrt(2)) < 1e-9
a = lambda n: 3 * Fr(2) ** (n - 4); assert a(2) == Fr(3, 4) and all(a(n + 1) / a(n) == 2 for n in range(1, 10))
a1, r = 44, -9; an = lambda n: a1 + (n - 1) * r; assert sum(an(n) for n in range(1, 9)) == 100 and Fr(an(2) + an(5) + an(6), 3) == 14
assert [x for x in range(-20, 20) if (x + 6) ** 2 == x * (3 * x + 18)] == [-6, 3]
al = math.radians(30); assert math.isclose(math.sqrt(3) * math.sin(al) + math.cos(al) ** 2, math.cos(al) - math.sin(al) ** 2 + 1)
assert 90 - 28 == 62
h = 25 * Fr(3, 5); assert h == 15 and 8 ** 2 + 15 ** 2 == 17 ** 2 and 25 * Fr(4, 5) == 20
assert math.isclose(12 + 6 * math.sqrt(2), 6 * (math.sqrt(2) + 2))
assert 9 * Fr(30, 20) == Fr(27, 2)
A_, B_, C_ = (0, -5), (3, 4), (0, 5); assert (B_[1] - A_[1]) * (C_[1] - B_[1]) == -(B_[0] - A_[0]) * (C_[0] - B_[0])
assert math.isclose(math.dist(B_, C_) / math.dist(A_, B_), 1 / 3) and math.dist(A_, C_) == 10
assert (3 + (-7)) / 2 == -2 and (-7 + 17) / 2 == 5 and math.dist((5, -2), (-7, 3)) == 13
assert 2 * 3 + 1 == 7
assert math.isclose(36 * math.sqrt(3) / 4 * 6, 54 * math.sqrt(3))
assert math.isclose(10 * math.sin(math.radians(45)), 5 * math.sqrt(2))
assert [n for n in range(3, 30) if 3 * n - (n + 2) == 14] == [8]
assert sum(1 for p, q in itertools.product(range(1, 7), repeat=2) if p * q == 12) == 4
cnts = [4, 6, 18, 16, 14, 12, 10]; data = sorted(4 + i for i, c in enumerate(cnts) for _ in range(c)); assert len(data) == 80
assert (data[39] + data[40]) / 2 == 7 and 4 + cnts.index(max(cnts)) == 6 and Fr(cnts[5], 80) == Fr(3, 20)
P = lambda r: 2 * math.pi * r * (12 - 4 * r); assert max((i / 1000 for i in range(1, 3000)), key=P) == 1.5

B.zapisz()
