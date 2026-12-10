#!/usr/bin/env python3
"""Arkusz PP sierpień 2026 (termin poprawkowy, formuła 2023) → matura/data/arkusze/PP-2026-08.json.
Treść i klucz: CKE. Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura."""
import math
from wspolne import Arkusz, luka, WYB, PF, UZ, UZP
from rysunki import Svg, Graph

A = Arkusz('PP-2026-08', 'Matura poprawkowa PP, sierpień 2026', 'CKE, egzamin maturalny z matematyki, poziom podstawowy, sierpień 2026 (termin poprawkowy), zad. ', kolejnosc=1.2)
t = A.task


def fig11():
    g = Graph(-6, 6, -6, 6, u=22)
    g.seg((-5, 1), (-3, 1)); g.seg((-3, 1), (1, -3)); g.seg((1, -3), (5, 1))
    g.pt((-5, 1), True); g.pt((5, 1), True)
    g.text(g.P(2.6, 2.5), 'y = f(x)')
    return g.svg()


def fig18():
    s = Svg(300, 290); c, r = (150, 145), 115
    P = lambda deg: (c[0] + r * math.cos(math.radians(deg)), c[1] - r * math.sin(math.radians(deg)))
    A_, C, D, B = P(184), P(4), P(80), P(262)
    s.circle(c, r); s.angle(C, A_, D, r=32, label='γ', lr=20); s.angle(B, D, C, r=34, label='β', lr=21)
    s.poly([A_, D, C], close=True); s.line(D, B); s.line(B, C); s.dot(c, r=2.4)
    s.text((A_[0] - 12, A_[1] + 6), 'A'); s.text((C[0] + 13, C[1] + 5), 'C'); s.text((D[0], D[1] - 8), 'D'); s.text((B[0], B[1] + 18), 'B')
    s.text((c[0], c[1] - 9), 'S')
    return s.svg()


t('1', 'wybor', 1, 'I', 'I.3', WYB + '\n\nLiczba $\\sqrt[3]{-27}+\\sqrt[5]{-1}$ jest równa',
  opcje={'A': '$(-4)$', 'B': '$(-2)$', 'C': '$2$', 'D': '$4$'}, poprawna='A',
  bledy={'B': 'Błąd znaku: $\\sqrt[5]{-1}=-1$, a nie $1$.', 'C': 'Błędy znaków w obu pierwiastkach: $\\sqrt[3]{-27}=-3$.', 'D': 'Pierwiastek nieparzystego stopnia z liczby ujemnej jest ujemny: $-3+(-1)$.'},
  hint=['Pierwiastek stopnia nieparzystego z liczby ujemnej jest liczbą ujemną.', '$\\sqrt[3]{-27}=-3$, $\\sqrt[5]{-1}=-1$.'],
  rozwiazanie='$\\sqrt[3]{-27}+\\sqrt[5]{-1}=-3+(-1)=-4$.')

t('2', 'wybor', 1, 'I', 'I.1 I.4', WYB + '\n\nLiczba $\\dfrac{3^{-1}\\cdot4^{0{,}5}}{3^{-2}\\cdot2^{-1}}$ jest równa',
  opcje={'A': '$\\tfrac{1}{12}$', 'B': '$12$', 'C': '$\\tfrac{1}{18}$', 'D': '$18$'}, poprawna='B',
  bledy={'A': 'Odwrócony ułamek: licznik $\\tfrac23$ dzieli się przez mianownik $\\tfrac1{18}$.', 'C': 'To sam mianownik ($\\tfrac19\\cdot\\tfrac12$), bez licznika.', 'D': 'Pominięte $4^{0{,}5}=2$ w liczniku albo źle policzone $2^{-1}$.'},
  hint=['$4^{0{,}5}=\\sqrt4=2$, a $a^{-n}=\\tfrac{1}{a^n}$.', 'Licznik: $\\tfrac13\\cdot2=\\tfrac23$; mianownik: $\\tfrac19\\cdot\\tfrac12=\\tfrac1{18}$.'],
  rozwiazanie='$\\dfrac{\\tfrac13\\cdot2}{\\tfrac19\\cdot\\tfrac12}=\\dfrac{\\tfrac23}{\\tfrac1{18}}=\\tfrac23\\cdot18=12$.')

t('3', 'wybor', 1, 'III', 'I.9', WYB + '\n\nLiczba $\\log_8 4+\\log_8 32-\\log_8 2$ jest równa',
  opcje={'A': '$\\log_8 34$', 'B': '$2$', 'C': '$3$', 'D': '$8$'}, poprawna='B',
  bledy={'A': 'Suma logarytmów to logarytm iloczynu, a nie sumy liczb logarytmowanych.', 'C': 'Wynik $\\log_8 64$: $8^2=64$, więc to $2$, nie $3$.', 'D': 'Podana liczba logarytmowana zamiast logarytmu.'},
  hint=['$\\log_a x+\\log_a y-\\log_a z=\\log_a\\dfrac{xy}{z}$.', '$\\dfrac{4\\cdot32}{2}=64$, a $64=8^2$.'],
  rozwiazanie='$\\log_8\\dfrac{4\\cdot32}{2}=\\log_8 64=2$.')

t('4', 'wybor', 1, 'I', 'II.1', WYB + '\n\nLiczba $(\\pi+1)^2-(\\pi-1)^2$ jest równa',
  opcje={'A': '$0$', 'B': '$2$', 'C': '$4\\pi$', 'D': '$4\\pi+2$'}, poprawna='C',
  bledy={'A': 'Kwadraty $\\pi^2$ się redukują, ale wyrazy $\\pm2\\pi$ nie.', 'B': 'Pominięty podwojony iloczyn: $(a\\pm b)^2=a^2\\pm2ab+b^2$.', 'D': 'Jedynki się redukują: $1-1=0$.'},
  hint=['Skorzystaj ze wzoru $a^2-b^2=(a-b)(a+b)$ albo rozwiń oba kwadraty.', '$(\\pi+1-\\pi+1)(\\pi+1+\\pi-1)=2\\cdot2\\pi$.'],
  rozwiazanie='$(\\pi+1)^2-(\\pi-1)^2=(\\pi+1-\\pi+1)(\\pi+1+\\pi-1)=2\\cdot2\\pi=4\\pi$.')

t('5', 'otwarte', 2, 'IV', 'I.2', '**Wykaż, że dla każdej nieparzystej liczby całkowitej $n$ liczba $3n^2+6n+15$ jest podzielna przez $12$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie: podzielność przez $3$ i przez $4$ (np. $3[(n+1)^2+4]$ z $n+1$ parzystym) albo zapis $12(k^2+2k+2)$ dla $n=2k+1$.'},
           {'pkt': 1, 'kryterium': 'Uzasadnienie podzielności przez $3$ albo przez $4$.'}],
  hint=['Wyłącz $3$ i uzupełnij do kwadratu: $n^2+2n+5=(n+1)^2+4$.', 'Dla nieparzystego $n$ liczba $n+1$ jest parzysta, więc $(n+1)^2$ dzieli się przez $4$.'],
  rozwiazanie='$3n^2+6n+15=3\\left[(n+1)^2+4\\right]$. Dla nieparzystego $n$ liczba $n+1=2k$ jest parzysta, więc $(n+1)^2+4=4k^2+4=4(k^2+1)$. Stąd $3n^2+6n+15=12(k^2+1)$, czyli liczba jest podzielna przez $12$.')

t('6', 'wybor', 1, 'III', 'III.3', 'Dana jest nierówność\n$$\\frac{7+2x}{5}\\ge\\frac{4}{15}$$\n\n' + WYB + '\n\nNajmniejszą liczbą całkowitą, która spełnia tę nierówność, jest',
  opcje={'A': '$(-4)$', 'B': '$(-3)$', 'C': '$(-2)$', 'D': '$(-1)$'}, poprawna='C',
  bledy={'B': 'Rozwiązanie to $x\\ge-\\tfrac{17}{6}\\approx-2{,}83$; liczba $-3$ jest mniejsza, więc nie spełnia nierówności.', 'A': 'Liczba $-4$ nie spełnia nierówności $x\\ge-\\tfrac{17}{6}$.', 'D': '$-2$ też spełnia nierówność i jest mniejsza od $-1$.'},
  hint=['Pomnóż obie strony przez $15$.', '$3(7+2x)\\ge4$, czyli $x\\ge-\\tfrac{17}{6}$.'],
  rozwiazanie='$21+6x\\ge4$, $x\\ge-\\tfrac{17}{6}=-2\\tfrac56$. Najmniejsza liczba całkowita spełniająca nierówność to $-2$.')

t('7', 'wybor', 1, 'III', 'III.5 II.1', WYB + '\n\nSuma wszystkich rozwiązań równania $(x^2-4)(x^2-9)=0$ jest równa',
  opcje={'A': '$(-13)$', 'B': '$0$', 'C': '$5$', 'D': '$13$'}, poprawna='B',
  bledy={'C': 'Pominięte rozwiązania ujemne: $x^2=4$ ma dwa rozwiązania, $\\pm2$.', 'D': 'Dodane $4+9$ zamiast samych rozwiązań.', 'A': 'Rozwiązania to $\\pm2$ i $\\pm3$ – ich suma to $0$.'},
  hint=['Iloczyn jest zerem, gdy jeden z czynników jest zerem.', '$x^2=4$ albo $x^2=9$ – każde ma dwa rozwiązania.'],
  rozwiazanie='Rozwiązania: $-2,2,-3,3$. Ich suma wynosi $0$.')

t('8', 'wybor', 1, 'III', 'II.4', WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od $(-2)$, $0$ oraz $2$ wartość wyrażenia $\\dfrac{4}{x^2+2x}:\\dfrac{5x}{4-x^2}$ jest równa wartości wyrażenia',
  opcje={'A': '$\\dfrac{8-4x}{5x^2}$', 'B': '$\\dfrac{4x-8}{5x^2}$', 'C': '$\\dfrac{20}{(x+2)^2\\cdot(x-2)}$', 'D': '$\\dfrac{20}{(x+2)^2\\cdot(2-x)}$'}, poprawna='A',
  bledy={'B': 'Błąd znaku: $4-x^2=(2-x)(2+x)$, a nie $(x-2)(x+2)$.', 'C': 'Dzielenie zamienione na mnożenie bez odwrócenia drugiego ułamka (i błąd znaku).', 'D': 'Przez ułamek dzieli się, mnożąc przez jego odwrotność – tu pomnożono przez sam ułamek.'},
  hint=['Dzielenie przez ułamek to mnożenie przez jego odwrotność.', '$x^2+2x=x(x+2)$, $4-x^2=(2-x)(2+x)$.'],
  rozwiazanie='$\\dfrac{4}{x(x+2)}\\cdot\\dfrac{(2-x)(2+x)}{5x}=\\dfrac{4(2-x)}{5x^2}=\\dfrac{8-4x}{5x^2}$.')

t('9', 'otwarte', 2, 'III', 'III.4', '**Rozwiąż nierówność**\n$$x(3x-2)<1$$\n**Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $x\\in\\left(-\\tfrac13,1\\right)$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie pierwiastków trójmianu $3x^2-2x-1$: $x_1=-\\tfrac13$, $x_2=1$.'}],
  hint=['Przenieś wszystko na jedną stronę: $3x^2-2x-1<0$.', 'Pierwiastki to $-\\tfrac13$ i $1$; ramiona paraboli są skierowane w górę.'],
  rozwiazanie='$3x^2-2x-1<0$, $\\Delta=4+12=16$, $x_1=\\dfrac{2-4}{6}=-\\tfrac13$, $x_2=\\dfrac{2+4}{6}=1$. Parabola ma ramiona w górę, więc $x\\in\\left(-\\tfrac13,1\\right)$.')

t('10', 'otwarte', 2, 'III', 'IV.2', 'W pewnym sklepie czekolada $\\mathcal{C}$ kosztuje $x$ złotych, a baton $\\mathcal{B}$ kosztuje $y$ złotych. Piotr kupił w tym sklepie $8$ czekolad $\\mathcal{C}$ oraz $4$ batony $\\mathcal{B}$ i zapłacił za te zakupy $82$ złote. Natalia kupiła w tym sklepie $3$ czekolady $\\mathcal{C}$ oraz $9$ batonów $\\mathcal{B}$ i zapłaciła za te zakupy $60$ złotych.\n\n**Oblicz cenę $x$ czekolady $\\mathcal{C}$. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $8{,}30$ zł.'},
           {'pkt': 1, 'kryterium': 'Układ równań $8x+4y=82$ oraz $3x+9y=60$.'}],
  hint=['Zapisz dwa równania: jedno dla zakupów Piotra, drugie dla zakupów Natalii.', 'Z pierwszego równania: $y=20{,}5-2x$; podstaw do drugiego.'],
  rozwiazanie='$8x+4y=82$ i $3x+9y=60$. Z pierwszego $y=20{,}5-2x$, więc $3x+184{,}5-18x=60$, czyli $15x=124{,}5$, $x=8{,}3$. Czekolada kosztuje $8{,}30$ zł (baton $3{,}90$ zł).')

t('11', 'uzupelnij', 3, 'II', 'V.4', UZP,
  wstep='Funkcja $f$ jest określona następująco:\n$$f(x)=\\begin{cases}1 & \\text{dla } x\\in(-5,-3]\\\\ -x-2 & \\text{dla } x\\in(-3,1]\\\\ x-4 & \\text{dla } x\\in(1,5)\\end{cases}$$\nWykres funkcji $y=f(x)$ przedstawiono na rysunku.', rysunek=fig11(),
  luki=[luka('1. Zbiorem wartości funkcji $f$ jest przedział', '[-3,1]', '[-3,1]', '<-3,1>'),
        luka('2. Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości ujemne, jest przedział', '(-2,4)'),
        luka('3. Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje największą wartość, jest przedział', '(-5,-3]', '(-5,-3]', '(-5,-3>')],
  bledy_luk={'1': {'[-3,1)': 'Wartość $1$ jest osiągana na całym odcinku $(-5,-3]$, więc należy do zbioru wartości.'},
             '2': {'[-2,4]': 'Wartości ujemne – bez zera, więc miejsca zerowe $-2$ i $4$ nie należą do przedziału.'},
             '3': {'(-5,-3)': 'Punkt $(-3,1)$ jest zamalowany: $f(-3)=1$.', '[-5,-3]': 'W $x=-5$ jest puste kółko – ten argument nie należy do dziedziny.'}},
  hint=['Zbiór wartości odczytasz z rzutu wykresu na oś $Oy$.', 'Miejsca zerowe: $-x-2=0\\Rightarrow x=-2$ oraz $x-4=0\\Rightarrow x=4$; wartość największa to $1$.'],
  rozwiazanie='Najmniejsza wartość $f(1)=-3$, największa $1$, więc zbiór wartości to $[-3,1]$. $f(x)<0$ dla $x\\in(-2,4)$. Wartość $1$ jest przyjmowana dla $x\\in(-5,-3]$ (w $x=5$ jest puste kółko).')

t('12', 'otwarte', 2, 'III', 'V.5 III.4', 'Funkcja liniowa $f$ jest określona wzorem $f(x)=5x+m^2+6m$, gdzie $m$ jest pewną liczbą rzeczywistą. W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $f$ przecina oś $Oy$ w punkcie o współrzędnych $(0,-9)$.\n\n**Oblicz $m$. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $m=-3$.'}, {'pkt': 1, 'kryterium': 'Równanie $m^2+6m=-9$.'}],
  hint=['Punkt przecięcia z osią $Oy$ to $(0,f(0))$, a $f(0)=m^2+6m$.', '$m^2+6m+9=0$ – rozpoznaj wzór skróconego mnożenia.'],
  rozwiazanie='$f(0)=m^2+6m=-9$, więc $m^2+6m+9=(m+3)^2=0$ i $m=-3$.')

W13 = 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=2(x-2)^2+4$.'
t('13.1', 'pf', 1, 'III', 'V.8 V.11', PF, wstep=W13, stwierdzenia=['Funkcja $f$ ma dwa rzeczywiste miejsca zerowe.', 'W kartezjańskim układzie współrzędnych $(x,y)$ osią symetrii wykresu funkcji $f$ jest prosta o równaniu $x=2$.'], poprawna='FP',
  bledy_pf={'1': 'Wierzchołek $(2,4)$ leży nad osią $Ox$, a ramiona idą w górę – brak miejsc zerowych.', '2': 'Z postaci kanonicznej: wierzchołek $(2,4)$, oś symetrii $x=2$.'},
  hint=['Odczytaj wierzchołek z postaci kanonicznej $a(x-p)^2+q$.', 'Wierzchołek $(2,4)$, $a=2>0$: najmniejsza wartość to $4$.'],
  rozwiazanie='Wierzchołek $W=(2,4)$, ramiona w górę, więc $f(x)\\ge4>0$ – brak miejsc zerowych (F). Oś symetrii: $x=2$ (P).')

t('13.2', 'wybor', 1, 'III', 'II.1 V.9', WYB + '\n\nWzorem funkcji $f$ zapisanym w postaci ogólnej jest', wstep=W13,
  opcje={'A': '$f(x)=2x^2-4$', 'B': '$f(x)=2x^2+12$', 'C': '$f(x)=2x^2-4x+12$', 'D': '$f(x)=2x^2-8x+12$'}, poprawna='D',
  bledy={'A': '$(x-2)^2=x^2-4x+4$, a nie $x^2-4$.', 'B': 'Pominięty wyraz $-2\\cdot2\\cdot x$ przy rozwinięciu $(x-2)^2$.', 'C': 'Wyraz $-4x$ trzeba jeszcze pomnożyć przez $2$.'},
  hint=['Rozwiń $(x-2)^2$ ze wzoru skróconego mnożenia.', '$2(x^2-4x+4)+4$.'],
  rozwiazanie='$2(x^2-4x+4)+4=2x^2-8x+8+4=2x^2-8x+12$.')

W14 = 'Ciąg $(a_n)$ jest określony wzorem $a_n=32\\cdot\\left(\\tfrac12\\right)^{n-5}$ dla każdej liczby naturalnej $n\\ge1$.'
t('14.1', 'wybor', 1, 'III', 'VI.1', WYB + '\n\nTrzeci wyraz ciągu $(a_n)$ jest równy', wstep=W14,
  opcje={'A': '$8$', 'B': '$64$', 'C': '$128$', 'D': '$256$'}, poprawna='C',
  bledy={'A': 'Wykładnik $3-5=-2$ jest ujemny: $\\left(\\tfrac12\\right)^{-2}=4$, a nie $\\tfrac14$.', 'B': 'Wykładnik to $3-5=-2$, a nie $-1$.', 'D': 'To drugi wyraz ciągu.'},
  hint=['Podstaw $n=3$: wykładnik wynosi $3-5$.', '$\\left(\\tfrac12\\right)^{-2}=2^2$.'],
  rozwiazanie='$a_3=32\\cdot\\left(\\tfrac12\\right)^{-2}=32\\cdot4=128$.')

t('14.2', 'wybor', 1, 'III', 'VI.3 VI.4', WYB + '\n\nCiąg $(a_n)$ jest', wstep=W14,
  opcje={'A': 'arytmetyczny i rosnący.', 'B': 'arytmetyczny i malejący.', 'C': 'geometryczny i rosnący.', 'D': 'geometryczny i malejący.'}, poprawna='D',
  bledy={'A': 'Iloraz kolejnych wyrazów jest stały ($\\tfrac12$), różnica nie.', 'B': 'Iloraz kolejnych wyrazów jest stały ($\\tfrac12$), różnica nie.', 'C': 'Wyrazy są dodatnie, a iloraz $\\tfrac12<1$ – każdy wyraz jest dwa razy mniejszy od poprzedniego.'},
  hint=['Oblicz $\\dfrac{a_{n+1}}{a_n}$.', 'Stały iloraz $\\tfrac12$ przy dodatnich wyrazach: każdy kolejny wyraz jest mniejszy.'],
  rozwiazanie='$\\dfrac{a_{n+1}}{a_n}=\\tfrac12$ – ciąg geometryczny; wyrazy są dodatnie, a iloraz mniejszy od $1$, więc ciąg jest malejący.')

t('15', 'otwarte', 3, 'IV', 'VI.5 IV.1', 'Ciąg arytmetyczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Suma $S_{10}$ dziesięciu początkowych kolejnych wyrazów tego ciągu jest równa $90$. Średnia arytmetyczna pierwszego, siódmego i ósmego wyrazu tego ciągu jest równa $10$.\n\n**Oblicz pierwszy wyraz i różnicę ciągu $(a_n)$. Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawne wyniki: $a_1=36$ oraz $r=-6$.'},
           {'pkt': 2, 'kryterium': 'Układ równań, np. $\\tfrac{2a_1+9r}{2}\\cdot10=90$ i $\\tfrac{a_1+(a_1+6r)+(a_1+7r)}{3}=10$.'},
           {'pkt': 1, 'kryterium': 'Jedno równanie z niewiadomymi $a_1$ i $r$.'}],
  hint=['$S_{10}=\\dfrac{2a_1+9r}{2}\\cdot10$, a $a_7=a_1+6r$, $a_8=a_1+7r$.', 'Dostaniesz układ $2a_1+9r=18$ i $3a_1+13r=30$.'],
  rozwiazanie='$5(2a_1+9r)=90\\Rightarrow2a_1+9r=18$. $a_1+a_7+a_8=30\\Rightarrow3a_1+13r=30$. Z pierwszego $a_1=9-\\tfrac92r$; podstawiając: $27-\\tfrac{27}{2}r+13r=30$, czyli $-\\tfrac12r=3$, $r=-6$, $a_1=36$.')

t('16', 'wybor', 1, 'III', 'VI.7', 'Trzywyrazowy ciąg $(x,\\ x+4,\\ 2x+8)$, o wszystkich wyrazach dodatnich, jest geometryczny.\n\n' + WYB + '\n\nIloraz tego ciągu jest równy',
  opcje={'A': '$(-4)$', 'B': '$(-1)$', 'C': '$2$', 'D': '$4$'}, poprawna='C',
  bledy={'A': 'To ujemne rozwiązanie równania na $x$, a wyrazy mają być dodatnie; poza tym pytamy o iloraz.', 'B': 'Dla wyrazów dodatnich iloraz jest dodatni.', 'D': 'To wartość $x$, a nie iloraz: ciąg to $4,8,16$.'},
  hint=['W ciągu geometrycznym kwadrat wyrazu środkowego to iloczyn skrajnych.', '$(x+4)^2=x(2x+8)$ daje $x^2=16$.'],
  rozwiazanie='$(x+4)^2=x(2x+8)\\Rightarrow x^2+8x+16=2x^2+8x\\Rightarrow x^2=16$, $x=4$ (wyrazy dodatnie). Ciąg: $4,8,16$, iloraz $q=2$.')

t('17', 'wybor', 1, 'III', 'VII.2', 'Kąt $\\alpha$ jest ostry i spełnia warunek $\\sin\\alpha+\\sin^2\\alpha=\\cos\\alpha-\\cos^2\\alpha+1$.\n\n' + WYB + '\n\nTangens kąta $\\alpha$ jest równy',
  opcje={'A': '$\\tfrac12$', 'B': '$\\tfrac{\\sqrt2}{2}$', 'C': '$1$', 'D': '$2$'}, poprawna='C',
  bledy={'B': 'To $\\sin45^\\circ$, a nie $\\operatorname{tg}45^\\circ$.', 'A': 'Z równania wynika $\\sin\\alpha=\\cos\\alpha$, więc tangens to $1$.', 'D': 'Z równania wynika $\\sin\\alpha=\\cos\\alpha$, więc tangens to $1$.'},
  hint=['Zamień $1-\\cos^2\\alpha$ na $\\sin^2\\alpha$.', 'Zostaje $\\sin\\alpha=\\cos\\alpha$.'],
  rozwiazanie='$1-\\cos^2\\alpha=\\sin^2\\alpha$, więc równanie to $\\sin\\alpha+\\sin^2\\alpha=\\cos\\alpha+\\sin^2\\alpha$, czyli $\\sin\\alpha=\\cos\\alpha$ i $\\operatorname{tg}\\alpha=1$.')

t('18', 'wybor', 1, 'IV', 'VIII.5', 'Cztery różne punkty: $A$, $B$, $C$ oraz $D$, leżą na okręgu o środku w punkcie $S$. Odcinek $AC$ jest średnicą tego okręgu. Cięciwa $BD$ przecina tę średnicę. Oznaczmy przez $\\beta$ miarę kąta wpisanego $DBC$, natomiast przez $\\gamma$ – miarę kąta wpisanego $ACD$ (zobacz rysunek).\n\n' + WYB + '\n\nSuma $\\beta+\\gamma$ jest równa', rysunek=fig18(),
  opcje={'A': '$60^\\circ$', 'B': '$90^\\circ$', 'C': '$120^\\circ$', 'D': '$135^\\circ$'}, poprawna='B',
  bledy={'A': 'Suma nie zależy od położenia punktów: kąt $ADC$ jest oparty na średnicy.', 'C': 'Kąt $ADC$ ma $90^\\circ$, więc pozostałe kąty trójkąta $ADC$ sumują się do $90^\\circ$.', 'D': 'Kąt $ADC$ ma $90^\\circ$, więc pozostałe kąty trójkąta $ADC$ sumują się do $90^\\circ$.'},
  hint=['Kąty $DBC$ i $DAC$ są oparte na tym samym łuku $DC$.', 'Kąt $ADC$ jest oparty na średnicy.'],
  rozwiazanie='$\\beta=|\\sphericalangle DAC|$ (ten sam łuk $DC$). W trójkącie $ADC$ kąt przy $D$ ma $90^\\circ$ (oparty na średnicy), więc $|\\sphericalangle DAC|+|\\sphericalangle ACD|=90^\\circ$, czyli $\\beta+\\gamma=90^\\circ$.')

t('19', 'otwarte', 4, 'IV', 'VIII.12', 'W trapezie równoramiennym $ABCD$ przekątna $BD$ ma długość $39$ i tworzy z dłuższą podstawą $AB$ taki kąt ostry $\\alpha$, że $\\cos\\alpha=\\frac{12}{13}$. Różnica długości podstaw $AB$ i $CD$ tego trapezu jest równa $40$.\n\n**Oblicz długość ramienia $AD$ tego trapezu. Zapisz obliczenia.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $|AD|=25$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie wysokości $h=15$ oraz $|AE|=20$ ($E$ – rzut $D$ na $AB$).'},
           {'pkt': 2, 'kryterium': 'Obliczenie wysokości $h=15$ albo obu odcinków $|EB|=36$ i $|AE|=20$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $|EB|=36$ albo $|AE|=20$.'}],
  hint=['Poprowadź wysokość $DE$; trójkąt $EBD$ jest prostokątny z kątem $\\alpha$ przy $B$.', '$\\sin\\alpha=\\tfrac5{13}$, więc $h=39\\cdot\\tfrac5{13}$; odcinek $AE$ to połowa różnicy podstaw.'],
  rozwiazanie='$\\sin\\alpha=\\sqrt{1-\\tfrac{144}{169}}=\\tfrac5{13}$, więc $h=|DE|=39\\cdot\\tfrac5{13}=15$. W trapezie równoramiennym $|AE|=\\tfrac{|AB|-|CD|}{2}=20$. $|AD|=\\sqrt{20^2+15^2}=25$.')

t('20', 'wybor', 1, 'III', 'VII.4', 'W prostokątnym trójkącie równoramiennym przeciwprostokątna ma długość $8$.\n\n' + WYB + '\n\nObwód tego trójkąta jest równy',
  opcje={'A': '$4(\\sqrt2+2)$', 'B': '$4(\\sqrt2+4)$', 'C': '$8(\\sqrt2+1)$', 'D': '$8(\\sqrt2+2)$'}, poprawna='C',
  bledy={'A': 'Przyprostokątne mają po $4\\sqrt2$, więc obwód to $8+8\\sqrt2$.', 'B': 'Przyprostokątne mają po $4\\sqrt2$, więc obwód to $8+8\\sqrt2$.', 'D': 'Przyjęte przyprostokątne równe $8$; tymczasem przeciwprostokątna to $a\\sqrt2=8$.'},
  hint=['Przeciwprostokątna trójkąta prostokątnego równoramiennego to $a\\sqrt2$.', '$a=\\tfrac{8}{\\sqrt2}=4\\sqrt2$.'],
  rozwiazanie='$a\\sqrt2=8\\Rightarrow a=4\\sqrt2$. Obwód: $8+2\\cdot4\\sqrt2=8+8\\sqrt2=8(\\sqrt2+1)$.')

t('21', 'wybor', 1, 'III', 'VIII.8', 'Trójkąt $ABC$ o bokach długości $|AB|=6$, $|AC|=9$ i $|BC|=12$ jest podobny do trójkąta $KLM$ o obwodzie $36$.\n\n' + WYB + '\n\nNajkrótszy bok trójkąta $KLM$ ma długość',
  opcje={'A': '$4$', 'B': '$4{,}5$', 'C': '$8$', 'D': '$8{,}5$'}, poprawna='C',
  bledy={'A': 'Skala to $\\tfrac{36}{27}=\\tfrac43>1$, więc boki się wydłużają.', 'B': 'Skala to $\\tfrac{36}{27}=\\tfrac43$; najkrótszy bok $6\\cdot\\tfrac43$.', 'D': 'Do boku dodano różnicę obwodów zamiast pomnożyć przez skalę.'},
  hint=['Obwód trójkąta $ABC$ to $27$; skala podobieństwa to stosunek obwodów.', 'Najkrótszy bok: $6\\cdot\\tfrac{36}{27}$.'],
  rozwiazanie='Obwód $ABC$: $6+9+12=27$, skala $k=\\tfrac{36}{27}=\\tfrac43$, najkrótszy bok $KLM$: $6\\cdot\\tfrac43=8$.')

W22 = 'W kartezjańskim układzie współrzędnych $(x,y)$ punkty $A=(0,-6)$, $B=(4,2)$ oraz $C=(0,4)$ są wierzchołkami trójkąta prostokątnego.'
t('22.1', 'wybor', 1, 'III', 'IX.2', WYB + '\n\nBok $AB$ tego trójkąta zawiera się w prostej o równaniu', wstep=W22,
  opcje={'A': '$y=-x+6$', 'B': '$y=-x-6$', 'C': '$y=2x+6$', 'D': '$y=2x-6$'}, poprawna='D',
  bledy={'A': 'Współczynnik kierunkowy to $\\tfrac{2-(-6)}{4-0}=2$.', 'B': 'Współczynnik kierunkowy to $\\tfrac{2-(-6)}{4-0}=2$.', 'C': 'Prosta przechodzi przez $A=(0,-6)$, więc wyraz wolny to $-6$.'},
  hint=['Punkt $A=(0,-6)$ leży na osi $Oy$ – od razu daje wyraz wolny.', '$a=\\dfrac{2-(-6)}{4-0}$.'],
  rozwiazanie='$a=\\tfrac{8}{4}=2$, $b=-6$ (punkt $A$), więc $y=2x-6$.')

t('22.2', 'wybor', 1, 'III', 'IX.3 VII.1', WYB + '\n\nTangens kąta ostrego $CAB$ jest równy', wstep=W22,
  opcje={'A': '$\\tfrac12$', 'B': '$2$', 'C': '$\\tfrac{\\sqrt5}{5}$', 'D': '$\\tfrac{2\\sqrt5}{5}$'}, poprawna='A',
  bledy={'B': 'Odwrócony stosunek: tangens kąta przy $A$ to przyprostokątna naprzeciw ($BC$) przez przyległą ($AB$).', 'C': 'To sinus kąta $CAB$, a nie tangens.', 'D': 'To cosinus kąta $CAB$, a nie tangens.'},
  hint=['Sprawdź, przy którym wierzchołku jest kąt prosty (iloczyn współczynników kierunkowych $-1$).', 'Kąt prosty przy $B$: $|BC|=2\\sqrt5$, $|AB|=4\\sqrt5$.'],
  rozwiazanie='$a_{AB}=2$, $a_{BC}=\\tfrac{4-2}{0-4}=-\\tfrac12$, więc kąt prosty jest przy $B$. $|BC|=\\sqrt{16+4}=2\\sqrt5$, $|AB|=\\sqrt{16+64}=4\\sqrt5$, $\\operatorname{tg}\\sphericalangle CAB=\\tfrac{2\\sqrt5}{4\\sqrt5}=\\tfrac12$.')

W23 = 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest okrąg $\\mathcal{O}$ o środku w punkcie $S=(-8,-6)$. Odcinek $AB$, gdzie $A=(4,-15)$ i $B=(-20,y_B)$, jest średnicą okręgu $\\mathcal{O}$.'
t('23.1', 'wybor', 1, 'III', 'SP-X.4', WYB + '\n\nWspółrzędna $y_B$ punktu $B$ jest równa', wstep=W23,
  opcje={'A': '$3$', 'B': '$8$', 'C': '$\\left(-\\tfrac12\\right)$', 'D': '$\\left(-\\tfrac92\\right)$'}, poprawna='A',
  bledy={'C': 'Środek $S$ to średnia współrzędnych końców: $\\tfrac{-15+y_B}{2}=-6$.', 'D': 'Środek $S$ to średnia współrzędnych końców: $\\tfrac{-15+y_B}{2}=-6$.', 'B': 'Błąd w rachunku: $-15+y_B=-12$.'},
  hint=['$S$ jest środkiem odcinka $AB$.', '$\\dfrac{-15+y_B}{2}=-6$.'],
  rozwiazanie='$\\dfrac{-15+y_B}{2}=-6\\Rightarrow y_B=-12+15=3$.')

t('23.2', 'wybor', 1, 'III', 'IX.3 IX.4', WYB + '\n\nOkrąg $\\mathcal{O}$ jest określony równaniem', wstep=W23,
  opcje={'A': '$(x+8)^2+(y+6)^2=225$', 'B': '$(x+8)^2+(y+6)^2=441$', 'C': '$(x-8)^2+(y-6)^2=225$', 'D': '$(x-8)^2+(y-6)^2=441$'}, poprawna='A',
  bledy={'B': 'Promień to $|SA|=\\sqrt{12^2+9^2}=15$, więc $r^2=225$.', 'C': 'Środek $(-8,-6)$ daje $(x+8)^2+(y+6)^2$.', 'D': 'Środek $(-8,-6)$ daje $(x+8)^2+(y+6)^2$, a $r^2=225$.'},
  hint=['Równanie okręgu: $(x-a)^2+(y-b)^2=r^2$, gdzie $(a,b)$ to środek.', '$r=|SA|=\\sqrt{(4+8)^2+(-15+6)^2}$.'],
  rozwiazanie='$r=|SA|=\\sqrt{144+81}=15$, więc $(x+8)^2+(y+6)^2=225$.')

t('24', 'wybor', 1, 'III', 'IX.2', 'W kartezjańskim układzie współrzędnych $(x,y)$ proste $k$ oraz $l$ są określone równaniami\n$$k:\\ y=(m-3)x+(m+4)\\qquad l:\\ y=-5x+1$$\n\n' + WYB + '\n\nProste $k$ oraz $l$ są równoległe, gdy liczba $m$ jest równa',
  opcje={'A': '$(-5)$', 'B': '$(-3)$', 'C': '$(-2)$', 'D': '$1$'}, poprawna='C',
  bledy={'A': 'Warunek dotyczy całego współczynnika $m-3$, a nie samego $m$.', 'D': 'Porównane wyrazy wolne zamiast współczynników kierunkowych.', 'B': 'Warunek równoległości: $m-3=-5$.'},
  hint=['Proste równoległe mają równe współczynniki kierunkowe.', '$m-3=-5$.'],
  rozwiazanie='$m-3=-5\\Rightarrow m=-2$ (wyrazy wolne $2$ i $1$ są różne, więc proste się nie pokrywają).')

t('25', 'wybor', 1, 'III', 'X.5', 'Każda z krawędzi graniastosłupa prawidłowego sześciokątnego ma długość $3$.\n\n' + WYB + '\n\nObjętość tego graniastosłupa jest równa',
  opcje={'A': '$27$', 'B': '$81$', 'C': '$\\tfrac{27\\sqrt3}{4}$', 'D': '$\\tfrac{81\\sqrt3}{2}$'}, poprawna='D',
  bledy={'A': 'To objętość sześcianu o krawędzi $3$.', 'B': 'Podstawa to sześciokąt foremny, a nie kwadrat.', 'C': 'Policzone pole jednego trójkąta zamiast sześciu i bez mnożenia przez wysokość.'},
  hint=['Sześciokąt foremny to $6$ trójkątów równobocznych o boku $3$.', '$P_p=6\\cdot\\tfrac{9\\sqrt3}{4}$, $V=P_p\\cdot3$.'],
  rozwiazanie='$P_p=6\\cdot\\tfrac{3^2\\sqrt3}{4}=\\tfrac{27\\sqrt3}{2}$, $V=\\tfrac{27\\sqrt3}{2}\\cdot3=\\tfrac{81\\sqrt3}{2}$.')

t('26', 'wybor', 1, 'III', 'X.2 VIII.12', 'Krawędź boczna ostrosłupa prawidłowego czworokątnego ma długość $12$ i jest nachylona do płaszczyzny podstawy pod kątem $60^\\circ$.\n\n' + WYB + '\n\nWysokość tego ostrosłupa jest równa',
  opcje={'A': '$6$', 'B': '$3\\sqrt6$', 'C': '$6\\sqrt2$', 'D': '$6\\sqrt3$'}, poprawna='D',
  bledy={'A': 'To połowa przekątnej podstawy ($12\\cos60^\\circ$), a nie wysokość.', 'C': 'Wysokość to $12\\sin60^\\circ$.', 'B': 'Wysokość to $12\\sin60^\\circ=6\\sqrt3$.'},
  hint=['Krawędź boczna, wysokość i połowa przekątnej tworzą trójkąt prostokątny.', 'Wysokość leży naprzeciw kąta $60^\\circ$: $H=12\\sin60^\\circ$.'],
  rozwiazanie='$H=12\\sin60^\\circ=12\\cdot\\tfrac{\\sqrt3}{2}=6\\sqrt3$.')

t('27', 'wybor', 1, 'III', 'SP-XI.1', 'W pewnym ostrosłupie liczba wszystkich krawędzi jest o $9$ większa od liczby wszystkich wierzchołków.\n\n' + WYB + '\n\nPodstawą tego ostrosłupa jest',
  opcje={'A': 'sześciokąt.', 'B': 'ośmiokąt.', 'C': 'dziewięciokąt.', 'D': 'dziesięciokąt.'}, poprawna='D',
  bledy={'C': 'Ostrosłup ma $n+1$ wierzchołków (wierzchołek ostrosłupa!) i $2n$ krawędzi.', 'A': 'Dla sześciokąta: $12$ krawędzi i $7$ wierzchołków – różnica $5$.', 'B': 'Dla ośmiokąta: $16$ krawędzi i $9$ wierzchołków – różnica $7$.'},
  hint=['Ostrosłup o podstawie $n$-kąta ma $2n$ krawędzi i $n+1$ wierzchołków.', '$2n-(n+1)=9$.'],
  rozwiazanie='$2n-(n+1)=n-1=9$, więc $n=10$: podstawą jest dziesięciokąt.')

t('28', 'wybor', 1, 'III', 'XII.1', 'Doświadczenie losowe polega na dwukrotnym rzucie symetryczną sześcienną kostką do gry, która na każdej ściance ma inną liczbę oczek – od jednego oczka do sześciu oczek. Zdarzenie $A$ polega na tym, że suma liczb wyrzuconych oczek będzie większa od $10$.\n\n' + WYB + '\n\nPrawdopodobieństwo zdarzenia $A$ jest równe',
  opcje={'A': '$\\tfrac{1}{36}$', 'B': '$\\tfrac{2}{36}$', 'C': '$\\tfrac{3}{36}$', 'D': '$\\tfrac{4}{36}$'}, poprawna='C',
  bledy={'A': 'Pominięta suma $11$: pary $(5,6)$ i $(6,5)$.', 'B': 'Pary $(5,6)$ i $(6,5)$ są różne – kolejność rzutów ma znaczenie.', 'D': 'Większa od $10$ – sumy $11$ i $12$, bez sumy $10$.'},
  hint=['$|\\Omega|=36$ – wypisz pary o sumie $11$ i $12$.', 'Pamiętaj, że $(5,6)$ i $(6,5)$ to dwa różne wyniki.'],
  rozwiazanie='Suma $11$: $(5,6)$, $(6,5)$; suma $12$: $(6,6)$. $P(A)=\\tfrac3{36}$.')

t('29', 'uzupelnij', 3, 'II', 'XII.2 XII.1', UZ,
  wstep='Wśród $120$ osób przeprowadzono ankietę, w której zadano pytanie: *Ile godzin snu potrzebujesz, aby być wypoczętym?* Każdy z ankietowanych zaznaczył dokładnie jedną odpowiedź. Wyniki ankiety przedstawiono w tabeli.\n\n| Deklarowana liczba godzin snu | 4 | 5 | 6 | 7 | 8 | 9 | 10 |\n|---|---|---|---|---|---|---|---|\n| Liczba osób | 6 | 4 | 14 | 36 | 38 | 10 | 12 |',
  luki=[luka('1. Mediana deklarowanej liczby godzin snu przez osoby uczestniczące w ankiecie jest równa', '7,5', '7,5', '15/2'),
        luka('2. Dominanta deklarowanej liczby godzin snu przez osoby uczestniczące w ankiecie jest równa', '8'),
        luka('3. Prawdopodobieństwo zdarzenia polegającego na tym, że jedna osoba wybrana losowo spośród ankietowanych zadeklarowała $10$ godzin snu, jest równe', '1/10', '1/10', '12/120', '0,1', '6/60', '10%')],
  bledy_luk={'1': {'7': 'Przy $120$ osobach mediana to średnia $60$. i $61$. wyniku: $7$ i $8$.', '8': 'Przy $120$ osobach mediana to średnia $60$. i $61$. wyniku: $7$ i $8$.'},
             '2': {'38': 'Dominanta to najczęstsza wartość (liczba godzin), a nie liczba osób.'},
             '3': {'12': 'Prawdopodobieństwo to $\\tfrac{12}{120}$, a nie sama liczba osób.'}},
  hint=['Licz narastająco: $6,10,24,60,98,\\dots$ – gdzie wypadają $60$. i $61$. osoba?', 'Dominanta: wartość o największej liczbie osób; prawdopodobieństwo: $\\tfrac{12}{120}$.'],
  rozwiazanie='Narastająco: $6,10,24,60,98,108,120$ – $60$. osoba deklaruje $7$ h, $61$. – $8$ h, mediana $7{,}5$. Dominanta: $8$ ($38$ osób). $P=\\tfrac{12}{120}=\\tfrac1{10}$.')

t('30', 'otwarte', 4, 'III', 'XIII', 'Rozważamy wszystkie walce, w których suma średnicy podstawy walca i wysokości walca jest równa $10$. Niech $P(r)$ oznacza pole powierzchni bocznej takiego walca w zależności od promienia $r$ podstawy walca.\n\n**Wyznacz wzór i dziedzinę funkcji $P$ zmiennej $r$. Oblicz promień $r$ podstawy tego z rozważanych walców, którego pole powierzchni bocznej jest największe. Zapisz obliczenia.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawne wyniki: $P(r)=2\\pi r(10-2r)$, $D=(0,5)$, $r=\\tfrac52$.'},
           {'pkt': 3, 'kryterium': 'Wzór $P(r)=2\\pi r(10-2r)$ i dziedzina $(0,5)$.'},
           {'pkt': 2, 'kryterium': 'Wzór $P(r)=2\\pi r(10-2r)$ (bez dziedziny).'},
           {'pkt': 1, 'kryterium': 'Zależność $2r+H=10$ albo zakres $r\\in(0,5)$.'}],
  hint=['Średnica to $2r$, więc $H=10-2r$; pole boczne walca to $2\\pi rH$.', 'Wysokość musi być dodatnia: $r\\in(0,5)$. Wierzchołek paraboli $-4\\pi r^2+20\\pi r$.'],
  rozwiazanie='$2r+H=10\\Rightarrow H=10-2r$. $P(r)=2\\pi r(10-2r)=-4\\pi r^2+20\\pi r$, dziedzina: $r>0$ i $H>0$, czyli $r\\in(0,5)$. Parabola ma ramiona w dół, wierzchołek w $r=\\dfrac{-20\\pi}{2\\cdot(-4\\pi)}=\\tfrac52\\in(0,5)$ – pole jest największe dla $r=\\tfrac52$.')

A.zapisz()
