#!/usr/bin/env python3
"""Arkusz CKE PP czerwiec 2024 (termin dodatkowy, formuła 2023) → matura/data/arkusze/PP-2024-06.json.
Treść i klucz: CKE (czerwiec 2024). Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura."""
import math
from fractions import Fraction as Fr
from itertools import product
from wspolne import Arkusz, luka, WYB, PF
from rysunki import Svg, Graph, SHADE, bar_chart

A = Arkusz('PP-2024-06', 'Matura PP, czerwiec 2024', 'CKE, egzamin maturalny z matematyki, poziom podstawowy, czerwiec 2024 (termin dodatkowy), zad. ', pkt=46, kolejnosc=5.4)
t = A.task
OCENY = [2, 9, 5, 3, 5, 1]


# ---------- rysunki ----------
def fig11(d=0, n='f'):
    g = Graph(-5, 7, -3, 6, u=22); P = [(-1 - d, 4), (1 - d, 0), (7 - d, 4)]
    g.seg(P[0], P[1]); g.seg(P[1], P[2]); g.pt(P[0]); g.pt(P[2]); g.text(g.P(4.2, 5.2), f'y = {n}(x)')
    return g.svg()


def fig15(a, p, q):
    g = Graph(-5, 5, -5, 5, u=15, size=10); g.fn(lambda x: a * (x - p) ** 2 + q, p - 3, p + 3)
    return g.svg()


def fig20():
    s = Svg(290, 100); k = 30; P = lambda x, y: (28 + x * k, 74 - y * k)
    A_, B, C, D = P(0, 0), P(8, 0), P(5, 3 ** .5), P(0, 3 ** .5)
    s.poly([A_, B, C, D])
    for c, sy in ((A_, -1), (D, 1)): s.poly([(c[0] + 9, c[1]), (c[0] + 9, c[1] + sy * 9), (c[0], c[1] + sy * 9)], close=False, w=1)
    for p, n, dx, dy, it in ((A_, 'A', -10, 7, 1), (B, 'B', 10, 7, 1), (C, 'C', 9, -2, 1), (D, 'D', -10, 0, 1), (P(4, 0), '8', 0, 17, 0), (P(2.5, 3 ** .5), '5', 0, -5, 0), (P(0, .87), '√3', -13, 5, 0)):
        s.text((p[0] + dx, p[1] + dy), n, italic=bool(it))
    return s.svg()


def fig21():
    s = Svg(200, 200); S, r = (100, 98), 78
    P = lambda a: (S[0] + r * math.cos(math.radians(a)), S[1] - r * math.sin(math.radians(a)))
    A_, B, C = P(200), P(272), P(112)
    s.circle(S, r); s.angle(C, A_, B, r=30); s.poly([A_, C, B], close=False); s.dot(S, r=2.2)
    for p, n, dx, dy in ((A_, 'A', -10, 6), (B, 'B', 2, 17), (C, 'C', -3, -7), (S, 'S', 5, -7)): s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


def fig27():
    s = Svg(200, 235); w, h, dx, dy = 102, 146, 34, 34
    A_ = (28, 212); B = (A_[0] + w, 212); C = (B[0] + dx, 212 - dy); D = (A_[0] + dx, 212 - dy)
    E, F, G, H = ((p[0], p[1] - h) for p in (A_, B, C, D))
    s.angle(B, D, H, r=30, label='α', lr=20)
    s.poly([A_, B, F, E]); s.poly([B, C, G, F]); s.poly([E, F, G, H])
    for u, v in ((A_, D), (D, C), (D, H)): s.line(u, v, dash=True)
    s.line(B, D); s.line(B, H); s.text(((A_[0] + B[0]) / 2, 228), '4', italic=False); s.text((B[0] + dx / 2 + 8, 212 - dy / 2 + 9), '4', italic=False)
    return s.svg()


# ---------- zadania ----------
t('1', 'wybor', 1, 'I', 'I.4 I.1', WYB + '\n\nLiczba $2^{-1}\\cdot32^{\\frac35}$ jest równa',
  opcje={'A': '$(-16)$', 'B': '$(-4)$', 'C': '$2$', 'D': '$4$'}, poprawna='D',
  bledy={'A': 'Potęga o podstawie dodatniej jest zawsze dodatnia. $2^{-1}=\\frac12$.', 'B': 'Ujemny wykładnik nie zmienia znaku liczby, tylko oznacza odwrotność: $2^{-1}=\\frac12$.', 'C': 'Wykładniki trzeba dodać: $-1+3=2$, a $2^2=4$.'},
  hint=['Zapisz $32$ jako potęgę dwójki.', '$32^{\\frac35}=\\left(2^5\\right)^{\\frac35}=2^3$.'],
  rozwiazanie='$32^{\\frac35}=\\left(2^5\\right)^{\\frac35}=2^3$, więc $2^{-1}\\cdot2^3=2^2=4$.')

t('2', 'wybor', 1, 'I', 'I.9', WYB + '\n\nLiczba $\\log_3\\left(\\dfrac32\\right)+\\log_3\\left(\\dfrac29\\right)$ jest równa',
  opcje={'A': '$\\log_3\\dfrac{31}{18}$', 'B': '$\\log_3\\dfrac5{11}$', 'C': '$(-1)$', 'D': '$\\dfrac13$'}, poprawna='C',
  bledy={'A': 'Suma logarytmów jest logarytmem iloczynu, a nie sumy liczb.', 'B': 'Suma logarytmów jest logarytmem iloczynu. Ponadto ułamków nie dodaje się przez dodanie liczników i mianowników.', 'D': 'To iloczyn $\\frac32\\cdot\\frac29$. Trzeba jeszcze obliczyć jego logarytm: $\\log_3\\frac13$.'},
  hint=['Suma logarytmów o tej samej podstawie jest logarytmem iloczynu.', '$\\frac32\\cdot\\frac29=\\frac13$.'],
  rozwiazanie='$\\log_3\\left(\\frac32\\cdot\\frac29\\right)=\\log_3\\frac13=-1$.')

t('3', 'wybor', 1, 'I', 'II.1 I.3', WYB + '\n\nLiczba $(2\\sqrt{10}+\\sqrt2)^2$ jest równa',
  opcje={'A': '$22$', 'B': '$42$', 'C': '$42+4\\sqrt5$', 'D': '$42+8\\sqrt5$'}, poprawna='D',
  bledy={'A': '$(2\\sqrt{10})^2=4\\cdot10=40$. Do kwadratu podnosimy też dwójkę. Brakuje także podwojonego iloczynu.', 'B': 'Kwadrat sumy zawiera jeszcze podwojony iloczyn: $2\\cdot2\\sqrt{10}\\cdot\\sqrt2$.', 'C': 'Podwojony iloczyn to $2\\cdot2\\sqrt{10}\\cdot\\sqrt2=4\\sqrt{20}$, a $\\sqrt{20}=2\\sqrt5$.'},
  hint=['Skorzystaj ze wzoru $(a+b)^2=a^2+2ab+b^2$.', '$2\\cdot2\\sqrt{10}\\cdot\\sqrt2=4\\sqrt{20}$, a $\\sqrt{20}=2\\sqrt5$.'],
  rozwiazanie='$(2\\sqrt{10})^2+2\\cdot2\\sqrt{10}\\cdot\\sqrt2+(\\sqrt2)^2=40+4\\sqrt{20}+2=42+8\\sqrt5$.')

t('4', 'wybor', 1, 'II', 'I.8', 'Klient wpłacił do banku na trzyletnią lokatę kwotę w wysokości $K_0$ zł. Po każdym rocznym okresie oszczędzania bank dolicza odsetki w wysokości $6\\%$ od kwoty bieżącego kapitału znajdującego się na lokacie – zgodnie z procentem składanym.\n\n' + WYB + '\n\nPo trzech latach oszczędzania w tym banku kwota na lokacie (bez uwzględniania podatków) jest równa',
  opcje={'A': '$K_0\\cdot(1{,}06)^3$', 'B': '$K_0\\cdot(1{,}02)^3$', 'C': '$K_0\\cdot(1{,}03)^6$', 'D': '$K_0\\cdot1{,}18$'}, poprawna='A',
  bledy={'B': 'Odsetki $6\\%$ są doliczane co roku. Nie dzieli się ich na trzy lata.', 'C': 'Taki wzór opisuje odsetki po $3\\%$ doliczane co pół roku. Tutaj bank dolicza je raz w roku.', 'D': 'To $K_0(1+3\\cdot0{,}06)$, czyli odsetki liczone tylko od kwoty początkowej. W procencie składanym liczy się je od bieżącego kapitału.'},
  hint=['Doliczenie $6\\%$ odpowiada pomnożeniu kwoty przez $1{,}06$.', 'Ile razy bank dolicza odsetki w ciągu trzech lat?'],
  rozwiazanie='Po każdym roku kwota jest mnożona przez $1{,}06$. Po trzech latach: $K_0\\cdot(1{,}06)^3$.')

t('5', 'otwarte', 2, 'IV', 'I.2', '**Wykaż, że dla każdej liczby naturalnej $n\\ge1$ liczba $5n^3-5n$ jest podzielna przez $30$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Postać $5n(n-1)(n+1)$ oraz zapisanie, że wśród trzech kolejnych liczb całkowitych $n-1$, $n$, $n+1$ co najmniej jedna jest podzielna przez $2$ i dokładnie jedna jest podzielna przez $3$.'},
           {'pkt': 1, 'kryterium': 'Przekształcenie wyrażenia do postaci $5n(n-1)(n+1)$.'}],
  uwagi=['Sprawdzenie tezy tylko dla wybranych wartości $n$: $0$ pkt.'], odpowiedz='dowód',
  hint=['Wyłącz $5n$ przed nawias i rozłóż różnicę kwadratów.', 'Co wiadomo o podzielności iloczynu trzech kolejnych liczb całkowitych przez $2$ i przez $3$?'],
  rozwiazanie='$5n^3-5n=5n(n^2-1)=5(n-1)n(n+1)$. Wśród trzech kolejnych liczb całkowitych co najmniej jedna jest parzysta i dokładnie jedna dzieli się przez $3$, więc ich iloczyn dzieli się przez $6$. Zatem liczba $5(n-1)n(n+1)$ dzieli się przez $5\\cdot6=30$.')

t('6', 'wybor', 1, 'I', 'III.3', WYB + '\n\nLiczba wszystkich całkowitych dodatnich rozwiązań nierówności\n$$\\frac{3x-5}{12}\\lt\\frac13$$\njest równa',
  opcje={'A': '$2$', 'B': '$3$', 'C': '$5$', 'D': '$6$'}, poprawna='A',
  bledy={'B': 'Nierówność jest ostra, więc $x=3$ jej nie spełnia. Liczba $0$ także nie jest liczona, bo nie jest dodatnia.', 'C': 'Sprawdź przekształcenia: po pomnożeniu przez $12$ po prawej stronie jest $4$, a nie $12$.', 'D': 'Podstaw na przykład $x=4$: $\\frac7{12}$ nie jest mniejsze od $\\frac13$.'},
  hint=['Pomnóż obie strony przez $12$.', 'Otrzymasz $3x-5\\lt4$. Które liczby całkowite dodatnie spełniają tę nierówność?'],
  rozwiazanie='$3x-5\\lt4$, $3x\\lt9$, $x\\lt3$. Dodatnie liczby całkowite mniejsze od $3$ to $1$ i $2$.')

t('7', 'wybor', 1, 'I', 'IV.1', WYB + '\n\nUkład równań $\\begin{cases}x-2y=3\\\\ -4x+8y=-12\\end{cases}$',
  opcje={'A': 'nie ma rozwiązań.', 'B': 'ma dokładnie jedno rozwiązanie.', 'C': 'ma dokładnie dwa rozwiązania.', 'D': 'ma nieskończenie wiele rozwiązań.'}, poprawna='D',
  bledy={'A': 'Po pomnożeniu pierwszego równania przez $-4$ prawa strona jest równa $-12$, tak jak w drugim. Równania nie są sprzeczne.', 'B': 'Współczynniki przy $x$ i $y$ są proporcjonalne, więc proste nie przecinają się w jednym punkcie.', 'C': 'Dwie proste nie mogą mieć dokładnie dwóch punktów wspólnych.'},
  hint=['Pomnóż pierwsze równanie przez $-4$ i porównaj je z drugim.', 'Jeśli oba równania opisują tę samą prostą, to ile punktów wspólnych mają proste?'],
  rozwiazanie='Pierwsze równanie pomnożone przez $-4$ to $-4x+8y=-12$, czyli drugie równanie. Oba opisują tę samą prostą, więc układ ma nieskończenie wiele rozwiązań.')

t('8', 'wybor', 1, 'I', 'II.4', WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od: $(-1)$, $0$ i $1$, wartość wyrażenia $\\dfrac{2x^2}{x^2-1}\\cdot\\dfrac{x+1}x$ jest równa wartości wyrażenia',
  opcje={'A': '$2x+2$', 'B': '$\\dfrac{2x}{x-1}$', 'C': '$\\dfrac{2x}{x^2-1}$', 'D': '$\\dfrac{2x^3+1}{x^3-1}$'}, poprawna='B',
  bledy={'A': 'W mianowniku zostaje czynnik $x-1$, a czynnik $x+1$ z licznika się skraca.', 'C': 'Czynnik $x+1$ z licznika skraca się z takim samym czynnikiem w mianowniku $x^2-1=(x-1)(x+1)$.', 'D': 'Mnożenie ułamków to mnożenie liczników i mianowników, a nie dodawanie. W sumie nie można mnożyć tylko niektórych składników.'},
  hint=['Rozłóż mianownik: $x^2-1=(x-1)(x+1)$.', 'Skróć $x$ oraz $x+1$.'],
  rozwiazanie='$\\frac{2x^2}{(x-1)(x+1)}\\cdot\\frac{x+1}x=\\frac{2x}{x-1}$.')

t('9', 'uzupelnij', 1, 'III', 'II.2 V.2', 'Wielomian $W(x)=ax^3+bx^2+cx+d$ jest iloczynem wielomianów $F(x)=(2-3x)^2$ oraz $G(x)=3x-2$.\n\n**Uzupełnij zdanie. Wpisz odpowiednią liczbę.**\n\nSuma $a+b+c+d$ współczynników wielomianu $W$ jest równa … .',
  luki=[luka('$a+b+c+d=$', '1')],
  bledy_luk={'1': {'-1': 'Czynnik $(2-3x)^2$ jest kwadratem, więc dla $x=1$ przyjmuje wartość $1$, a nie $-1$.', '-8': 'To wyraz wolny $d=W(0)$. Sumę współczynników otrzymasz dla $x=1$.', '27': 'To współczynnik $a$. Dodaj do niego pozostałe współczynniki.', '125': 'Sprawdź znaki: dla $x=1$ mamy $2-3=-1$ oraz $3-2=1$.'}},
  hint=['Jaka jest wartość wielomianu $W$ dla $x=1$?', '$W(1)=a+b+c+d$, a zarazem $W(1)=F(1)\\cdot G(1)$.'],
  rozwiazanie='$a+b+c+d=W(1)=F(1)\\cdot G(1)=(2-3)^2\\cdot(3-2)=1\\cdot1=1$.')

t('10', 'otwarte', 3, 'III', 'III.5', '**Rozwiąż równanie**\n$$4x^3-12x^2-x+3=0.$$\n**Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-\\frac12$, $\\frac12$, $3$.'},
           {'pkt': 2, 'kryterium': 'Rozkład $(x-3)(4x^2-1)=0$ (albo dwa równania) i rozwiązanie jednego z równań, albo rozkład na czynniki liniowe, albo znalezienie pierwiastka i poprawne podzielenie wielomianu przez dwumian.'},
           {'pkt': 1, 'kryterium': 'Rozkład $(x-3)(4x^2-1)$ albo równania $x-3=0$, $4x^2-1=0$, albo postać $4x^2(x-3)-(x-3)=0$ z rozwiązaniem $x=3$, albo jedno rozwiązanie wraz ze sprawdzeniem.'}],
  uwagi=['Same trzy poprawne rozwiązania bez obliczeń: $1$ pkt.', 'Rozwiązania zapisane jak dla nierówności, w postaci przedziałów: $2$ pkt.'],
  odpowiedz='$x=-\\frac12$, $x=\\frac12$, $x=3$',
  hint=['Pogrupuj wyrazy: dwa pierwsze i dwa ostatnie.', '$4x^2(x-3)-(x-3)=0$. W drugim składniku stoi czynnik $1$.'],
  rozwiazanie='$4x^2(x-3)-(x-3)=0$, $(x-3)(4x^2-1)=0$. Stąd $x=3$ lub $x^2=\\frac14$, czyli $x=-\\frac12$ lub $x=\\frac12$.')

t('11.1', 'uzupelnij', 1, 'II', 'V.4', 'Na rysunku, w kartezjańskim układzie współrzędnych $(x,y)$, przedstawiono wykres funkcji $f$. Każdy z punktów przecięcia wykresu funkcji $f$ z prostą o równaniu $y=2$ ma obie współrzędne całkowite.\n\n**Uzupełnij zdanie. Wpisz odpowiedni przedział.**\n\nZbiorem wszystkich rozwiązań nierówności $f(x)\\le2$ jest przedział … .', rysunek=fig11(),
  luki=[luka('Przedział:', '[0,4]', '[0,4]', '<0,4>')],
  bledy_luk={'1': {'(0,4)': 'Nierówność jest nieostra, a $f(0)=f(4)=2$, więc końce należą do zbioru rozwiązań.', '[0,2]': 'To przedział wartości na osi $Oy$. Rozwiązaniami są argumenty, które odczytujemy na osi $Ox$.', '[-1,7]': 'To dziedzina funkcji. Wybierz te argumenty, dla których wykres leży nie wyżej niż prosta $y=2$.'}},
  hint=['Poprowadź prostą $y=2$ i zaznacz część wykresu, która leży na niej lub poniżej.', 'Odczytaj pierwsze współrzędne punktów przecięcia wykresu z tą prostą.'],
  rozwiazanie='Prosta $y=2$ przecina wykres w punktach $(0,2)$ i $(4,2)$. Między nimi wykres leży poniżej prostej, więc zbiorem rozwiązań jest $[0,4]$.')

t('11.2', 'krotka', 1, 'II', 'V.12 V.4', 'Na rysunku 1. przedstawiono wykres funkcji $f$, a na rysunku 2. wykres funkcji $g$, powstałej w wyniku przesunięcia równoległego wykresu funkcji $f$ wzdłuż osi $Ox$ o $4$ jednostki w lewo.\n\n**Dokończ zdanie. Wybierz odpowiedź A, B albo C oraz odpowiedź 1. albo 2.**\n\nFunkcje $f$ i $g$ są powiązane zależnością\n\n**A.** $g(x)=f(x+4)$\n\n**B.** $g(x)=f(x-4)$\n\n**C.** $g(x)=f(x)-4$\n\noraz mają takie same\n\n**1.** dziedziny.\n\n**2.** zbiory wartości.', rysunek=fig11() + fig11(4, 'g'),
  luki=[luka('Litera (A, B albo C):', 'A', 'A', 'a'), luka('Numer (1 albo 2):', '2', '2', '2.')],
  schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: A2.'}],
  bledy_luk={'1': {'B': 'Wykres funkcji $f(x-4)$ jest przesunięty o $4$ jednostki w prawo.', 'C': 'Odjęcie $4$ od wartości funkcji przesuwa wykres o $4$ jednostki w dół.'},
             '2': {'1': 'Dziedziną funkcji $f$ jest $[-1,7]$, a dziedziną funkcji $g$ jest $[-5,3]$.'}},
  hint=['Porównaj wartości: $g(-3)=0$, a $f(1)=0$.', 'Przesunięcie wzdłuż osi $Ox$ zmienia argumenty. Czy zmienia wartości?'],
  rozwiazanie='Przesunięcie wykresu o $4$ w lewo daje $g(x)=f(x+4)$, np. $g(-3)=f(1)=0$. Dziedziny są różne: $[-1,7]$ i $[-5,3]$, a zbiór wartości obu funkcji to $[0,4]$. Odpowiedź A2.')

t('12', 'pf', 1, 'II', 'V.3', PF, wstep='Funkcja $y=f(x)$ jest określona za pomocą tabeli.\n\n| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |\n|---|---|---|---|---|---|\n| $y$ | $-1$ | $0$ | $1$ | $0$ | $3$ |',
  stwierdzenia=['Funkcja $f$ ma dokładnie jedno miejsce zerowe.', 'W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $f$ jest symetryczny względem osi $Oy$.'], poprawna='FF',
  bledy_pf={'1': 'Wartość $0$ występuje w tabeli dwa razy: $f(-1)=0$ oraz $f(1)=0$.', '2': 'Symetria względem osi $Oy$ wymaga równych wartości dla liczb przeciwnych, a $f(-2)=-1$ i $f(2)=3$.'},
  hint=['Policz zera w dolnym wierszu.', 'Porównaj $f(-1)$ z $f(1)$ oraz $f(-2)$ z $f(2)$.'],
  rozwiazanie='$f(-1)=f(1)=0$, więc są dwa miejsca zerowe (F). $f(-2)=-1\\ne3=f(2)$, więc wykres nie jest symetryczny względem osi $Oy$ (F).')

t('13', 'wybor', 1, 'III', 'V.2', 'Liczba $2$ jest miejscem zerowym funkcji liniowej $f(x)=(3-m)x+4$.\n\n' + WYB + '\n\nLiczba $m$ jest równa',
  opcje={'A': '$0$', 'B': '$3$', 'C': '$4$', 'D': '$5$'}, poprawna='D',
  bledy={'A': 'Dla $m=0$ mamy $f(x)=3x+4$ i $f(2)=10$.', 'B': 'Dla $m=3$ funkcja jest stała, równa $4$, więc nie ma miejsc zerowych.', 'C': 'Dla $m=4$ mamy $f(x)=-x+4$, a miejscem zerowym jest $4$.'},
  hint=['Miejsce zerowe to argument, dla którego $f(x)=0$.', 'Rozwiąż równanie $(3-m)\\cdot2+4=0$.'],
  rozwiazanie='$f(2)=0$: $2(3-m)+4=0$, $3-m=-2$, $m=5$.')

t('14', 'otwarte', 2, 'III', 'V.9', 'Parabola, która jest wykresem funkcji kwadratowej $f$, ma z osiami kartezjańskiego układu współrzędnych $(x,y)$ dokładnie dwa punkty wspólne: $M=(0,18)$ oraz $N=(3,0)$.\n\n**Wyznacz wzór funkcji kwadratowej $f$. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wzór, np. $f(x)=2(x-3)^2$ albo $f(x)=2x^2-12x+18$.'},
           {'pkt': 1, 'kryterium': 'Postać $f(x)=a(x-3)^2$ albo wyraz wolny $c=18$, albo warunek $b^2-4ac=0$, albo $-\\frac b{2a}=3$.'}],
  odpowiedz='$f(x)=2(x-3)^2$',
  hint=['Z osią $Ox$ parabola ma tylko jeden punkt wspólny. Jakim punktem paraboli jest wtedy $N$?', 'Zapisz $f(x)=a(x-3)^2$ i oblicz $a$ z warunku $f(0)=18$.'],
  rozwiazanie='Jedynym punktem wspólnym z osią $Ox$ jest $N$, więc jest on wierzchołkiem: $f(x)=a(x-3)^2$. $f(0)=9a=18$, $a=2$. $f(x)=2(x-3)^2$.')

W15 = 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=-(x+1)^2+4$.'
t('15.1', 'wybor', 1, 'II', 'V.8 V.7', 'Na jednym z rysunków A–D przedstawiono, w kartezjańskim układzie współrzędnych $(x,y)$, fragment wykresu funkcji $y=f(x)$.\n\n' + WYB + '\n\nFragment wykresu funkcji $y=f(x)$ przedstawiono na rysunku', wstep=W15,
  opcje={'A': fig15(1, 1, -4), 'B': fig15(-1, -1, 4), 'C': fig15(1, -1, -4), 'D': fig15(-1, 1, 4)}, poprawna='B',
  bledy={'A': 'Współczynnik przed kwadratem jest ujemny, więc ramiona paraboli są skierowane w dół.', 'C': 'Ramiona paraboli są skierowane w dół, a wierzchołek to $(-1,4)$, a nie $(-1,-4)$.', 'D': 'Wierzchołkiem tej paraboli jest punkt $(1,4)$. We wzorze jest $x+1$, więc $p=-1$.'},
  hint=['Odczytaj wierzchołek z postaci kanonicznej. Uważaj na znak pierwszej współrzędnej.', 'Sprawdź, w którą stronę są skierowane ramiona paraboli.'],
  rozwiazanie='Wierzchołek to $(-1,4)$, a $a=-1\\lt0$, więc ramiona są skierowane w dół. Taki wykres jest na rysunku B.')
t('15.2', 'pf', 1, 'I', 'V.8 V.2', PF, wstep=W15,
  stwierdzenia=['Wykres funkcji $f$ przecina oś $Oy$ kartezjańskiego układu współrzędnych $(x,y)$ w punkcie o współrzędnych $(0,4)$.', 'Miejsca zerowe funkcji $f$ są równe: $(-3)$ oraz $1$.'], poprawna='FP',
  bledy_pf={'1': '$f(0)=-(0+1)^2+4=3$. Liczba $4$ to druga współrzędna wierzchołka.', '2': '$f(-3)=-4+4=0$ oraz $f(1)=-4+4=0$.'},
  hint=['Punkt przecięcia z osią $Oy$ otrzymasz dla $x=0$.', 'Podstaw obie liczby do wzoru funkcji.'],
  rozwiazanie='$f(0)=-1+4=3$, więc wykres przecina oś $Oy$ w punkcie $(0,3)$ (F). $f(-3)=-4+4=0$ i $f(1)=-4+4=0$ (P).')

W16 = 'Ciąg $(a_n)$ jest określony wzorem $a_n=2\\cdot(-1)^{n+1}+5$ dla każdej liczby naturalnej $n\\ge1$.'
t('16.1', 'wybor', 1, 'III', 'VI.1', WYB + '\n\nSuma dziesięciu początkowych kolejnych wyrazów tego ciągu jest równa', wstep=W16,
  opcje={'A': '$3$', 'B': '$7$', 'C': '$50$', 'D': '$100$'}, poprawna='C',
  bledy={'A': 'To wartość dziesiątego wyrazu, a pytanie dotyczy sumy.', 'B': 'To wartość pierwszego wyrazu, a pytanie dotyczy sumy.', 'D': 'Suma dwóch kolejnych wyrazów jest równa $10$, a takich par jest pięć, nie dziesięć.'},
  hint=['Oblicz kilka początkowych wyrazów ciągu.', 'Wyrazy to na przemian $7$ i $3$. Połącz je w pary.'],
  rozwiazanie='$a_1=7$, $a_2=3$, $a_3=7$, $a_4=3$ i tak dalej. Dziesięć wyrazów to pięć par o sumie $10$, razem $50$.')
t('16.2', 'pf', 1, 'II', 'VI.3 VI.7', PF, wstep=W16,
  stwierdzenia=['Ciąg $(a_n)$ jest malejący.', 'Ciąg $(a_n)$ jest geometryczny.'], poprawna='FF',
  bledy_pf={'1': '$a_2=3$, a $a_3=7$, więc trzeci wyraz jest większy od drugiego.', '2': '$\\frac{a_2}{a_1}=\\frac37$, a $\\frac{a_3}{a_2}=\\frac73$. Ilorazy są różne.'},
  hint=['Wypisz trzy początkowe wyrazy.', 'Porównaj $\\frac{a_2}{a_1}$ z $\\frac{a_3}{a_2}$.'],
  rozwiazanie='Początkowe wyrazy: $7,3,7$. $a_3\\gt a_2$, więc ciąg nie jest malejący (F). $\\frac37\\ne\\frac73$, więc nie jest geometryczny (F).')

t('17', 'wybor', 1, 'I', 'VI.5', 'W ciągu arytmetycznym $(a_n)$, określonym dla każdej liczby naturalnej $n\\ge1$, dane są wyrazy: $a_1=7$ oraz $a_2=13$.\n\n' + WYB + '\n\nWyraz $a_{10}$ jest równy',
  opcje={'A': '$(-47)$', 'B': '$52$', 'C': '$61$', 'D': '$67$'}, poprawna='C',
  bledy={'A': 'Różnica ciągu to $a_2-a_1=6$, a nie $-6$.', 'B': 'Od $a_1$ do $a_{10}$ jest dziewięć kroków, więc różnicę dodajemy dziewięć razy: $7+9\\cdot6$.', 'D': 'Tak wychodzi po dodaniu różnicy dziesięć razy. Od $a_1$ do $a_{10}$ jest dziewięć kroków.'},
  hint=['Oblicz różnicę ciągu.', '$a_{10}=a_1+9r$.'],
  rozwiazanie='$r=13-7=6$, $a_{10}=7+9\\cdot6=61$.')

t('18', 'wybor', 1, 'III', 'VI.7', 'Trzywyrazowy ciąg $(-1,\\ 2,\\ x)$ jest arytmetyczny. Trzywyrazowy ciąg $(-1,\\ 2,\\ y)$ jest geometryczny.\n\n' + WYB + '\n\nLiczby $x$ oraz $y$ spełniają warunki',
  opcje={'A': '$x\\gt0$ i $y\\gt0$', 'B': '$x\\gt0$ i $y\\lt0$', 'C': '$x\\lt0$ i $y\\gt0$', 'D': '$x\\lt0$ i $y\\lt0$'}, poprawna='B',
  bledy={'A': 'Iloraz ciągu geometrycznego to $\\frac2{-1}=-2$, więc $y=2\\cdot(-2)=-4$.', 'C': 'Znaki są odwrotne. Oblicz różnicę $2-(-1)$ oraz iloraz $\\frac2{-1}$.', 'D': 'Różnica ciągu arytmetycznego to $2-(-1)=3$, więc $x=5$.'},
  hint=['Oblicz różnicę pierwszego ciągu i iloraz drugiego.', 'Różnica to $3$, a iloraz to $-2$.'],
  rozwiazanie='$r=2-(-1)=3$, więc $x=5\\gt0$. $q=\\frac2{-1}=-2$, więc $y=-4\\lt0$.')

t('19', 'wybor', 1, 'I', 'VII.2', WYB + '\n\nLiczba $1+\\cos^227^\\circ$ jest równa',
  opcje={'A': '$2-\\sin^227^\\circ$', 'B': '$\\sin^227^\\circ$', 'C': '$2+\\sin^227^\\circ$', 'D': '$2$'}, poprawna='A',
  bledy={'B': '$\\sin^227^\\circ=1-\\cos^227^\\circ$. W zadaniu jest znak plus.', 'C': '$\\cos^227^\\circ=1-\\sin^227^\\circ$, więc sinus występuje ze znakiem minus.', 'D': 'Równość $1+\\cos^2\\alpha=2$ zachodziłaby tylko dla $\\cos^2\\alpha=1$.'},
  hint=['Skorzystaj z jedynki trygonometrycznej.', '$\\cos^227^\\circ=1-\\sin^227^\\circ$.'],
  rozwiazanie='$1+\\cos^227^\\circ=1+(1-\\sin^227^\\circ)=2-\\sin^227^\\circ$.')

t('20', 'wybor', 1, 'II', 'VII.4', 'Podstawy trapezu prostokątnego $ABCD$ mają długości: $|AB|=8$ oraz $|CD|=5$. Wysokość $AD$ tego trapezu ma długość $\\sqrt3$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta ostrego $ABC$ jest równa', rysunek=fig20(),
  opcje={'A': '$15^\\circ$', 'B': '$30^\\circ$', 'C': '$45^\\circ$', 'D': '$60^\\circ$'}, poprawna='B',
  bledy={'A': 'Tangens szukanego kąta jest równy $\\frac{\\sqrt3}3$. Odszukaj tę wartość w tabeli.', 'C': 'Kąt miałby $45^\\circ$, gdyby przyprostokątne $\\sqrt3$ i $3$ były równe.', 'D': 'Tangens kąta $60^\\circ$ jest równy $\\sqrt3$. Tutaj naprzeciw kąta leży $\\sqrt3$, a przy nim $3$.'},
  hint=['Poprowadź wysokość trapezu z wierzchołka $C$. Powstanie trójkąt prostokątny.', 'Przyprostokątne tego trójkąta to $\\sqrt3$ oraz $8-5=3$.'],
  rozwiazanie='Wysokość z wierzchołka $C$ odcina trójkąt prostokątny o przyprostokątnych $\\sqrt3$ i $8-5=3$. $\\operatorname{tg}|\\sphericalangle ABC|=\\frac{\\sqrt3}3$, więc kąt ma $30^\\circ$.')

t('21', 'wybor', 1, 'II', 'VIII.5', 'Punkty $A$, $B$ oraz $C$ leżą na okręgu o środku w punkcie $S$. Długość łuku $AB$, na którym jest oparty kąt wpisany $ACB$, jest równa $\\dfrac15$ długości okręgu (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta ostrego $ACB$ jest równa', rysunek=fig21(),
  opcje={'A': '$18^\\circ$', 'B': '$30^\\circ$', 'C': '$36^\\circ$', 'D': '$72^\\circ$'}, poprawna='C',
  bledy={'A': 'Kąt środkowy ma $\\frac15\\cdot360^\\circ=72^\\circ$, a kąt wpisany to jego połowa, nie czwarta część.', 'B': 'Tak byłoby dla łuku równego $\\frac16$ długości okręgu.', 'D': 'To miara kąta środkowego $ASB$. Kąt wpisany jest dwa razy mniejszy.'},
  hint=['Oblicz miarę kąta środkowego opartego na łuku $AB$.', '$\\frac15\\cdot360^\\circ=72^\\circ$. Kąt wpisany jest połową kąta środkowego.'],
  rozwiazanie='Kąt środkowy: $\\frac15\\cdot360^\\circ=72^\\circ$. Kąt wpisany oparty na tym samym łuku: $\\frac12\\cdot72^\\circ=36^\\circ$.')

t('22', 'otwarte', 2, 'IV', 'VIII.8 VIII.1', 'Bok kwadratu $ABCD$ ma długość równą $12$. Punkt $S$ jest środkiem boku $BC$ tego kwadratu. Na odcinku $AS$ leży punkt $P$ taki, że odcinek $BP$ jest prostopadły do odcinka $AS$.\n\n**Oblicz długość odcinka $BP$. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $|BP|=\\frac{12\\sqrt5}5$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $|AS|=6\\sqrt5$ albo sinusa lub cosinusa jednego z kątów ostrych trójkąta $ABP$ lub $BSP$, albo zapisanie $|AP|=2|BP|$ lub $|PS|=\\frac12|BP|$.'}],
  odpowiedz='$|BP|=\\frac{12\\sqrt5}5$',
  hint=['Odcinek $BP$ jest wysokością trójkąta prostokątnego $ABS$.', 'Zapisz pole trójkąta $ABS$ na dwa sposoby: $\\frac12|AB|\\cdot|BS|$ oraz $\\frac12|AS|\\cdot|BP|$.'],
  rozwiazanie='$|BS|=6$, $|AS|=\\sqrt{12^2+6^2}=6\\sqrt5$. Pole trójkąta $ABS$: $\\frac12\\cdot12\\cdot6=\\frac12\\cdot6\\sqrt5\\cdot|BP|$, więc $|BP|=\\frac{12}{\\sqrt5}=\\frac{12\\sqrt5}5$.')

W23 = 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest okrąg $\\mathcal{O}$ o równaniu\n$$(x-1)^2+(y+2)^2=5.$$'
t('23.1', 'pf', 1, 'III', 'IX.4', PF, wstep=W23,
  stwierdzenia=['Do okręgu $\\mathcal{O}$ należy punkt o współrzędnych $(-1,-3)$.', 'Promień okręgu $\\mathcal{O}$ jest równy $5$.'], poprawna='PF',
  bledy_pf={'1': '$(-1-1)^2+(-3+2)^2=4+1=5$, więc współrzędne punktu spełniają równanie.', '2': 'Po prawej stronie równania stoi $r^2$, więc $r=\\sqrt5$.'},
  hint=['Podstaw współrzędne punktu do równania.', 'Jaka wielkość stoi po prawej stronie równania okręgu?'],
  rozwiazanie='$(-1-1)^2+(-3+2)^2=4+1=5$ (P). $r^2=5$, więc $r=\\sqrt5$ (F).')
t('23.2', 'wybor', 1, 'II', 'IX.5 IX.4', 'Okrąg $\\mathcal{K}$ jest obrazem okręgu $\\mathcal{O}$ w symetrii środkowej względem początku układu współrzędnych.\n\n' + WYB + '\n\nOkrąg $\\mathcal{K}$ jest określony równaniem', wstep=W23,
  opcje={'A': '$(x-1)^2+(y+2)^2=5$', 'B': '$(x+1)^2+(y+2)^2=5$', 'C': '$(x-1)^2+(y-2)^2=5$', 'D': '$(x+1)^2+(y-2)^2=5$'}, poprawna='D',
  bledy={'A': 'To równanie okręgu $\\mathcal{O}$. Symetria środkowa zmienia położenie środka $(1,-2)$.', 'B': 'To obraz w symetrii względem osi $Oy$. Symetria środkowa zmienia znaki obu współrzędnych.', 'C': 'To obraz w symetrii względem osi $Ox$. Symetria środkowa zmienia znaki obu współrzędnych.'},
  hint=['Symetria nie zmienia promienia. Znajdź obraz środka okręgu.', 'W symetrii względem początku układu punkt $(a,b)$ przechodzi na $(-a,-b)$.'],
  rozwiazanie='Środek $(1,-2)$ przechodzi na $(-1,2)$, a promień się nie zmienia. Równanie: $(x+1)^2+(y-2)^2=5$.')

t('24', 'otwarte', 4, 'IV', 'IX.2 IX.3', 'W kartezjańskim układzie współrzędnych $(x,y)$ dane są punkty $A=(2,8)$ oraz $B=(10,2)$. Symetralna odcinka $AB$ przecina oś $Ox$ układu współrzędnych w punkcie $P$.\n\n**Oblicz współrzędne punktu $P$ oraz długość odcinka $AP$. Zapisz obliczenia.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wyniki: $P=\\left(\\frac94,0\\right)$, $|AP|=\\frac{5\\sqrt{41}}4$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie współrzędnych punktu $P=\\left(\\frac94,0\\right)$.'},
           {'pkt': 2, 'kryterium': 'Równanie symetralnej $y=\\frac43x-3$ albo układ dwóch równań: $|AP|=|BP|$ zapisane za pomocą współrzędnych oraz $y_P=0$.'},
           {'pkt': 1, 'kryterium': 'Środek odcinka $AB$: $(6,5)$, albo współczynnik kierunkowy prostej $AB$: $-\\frac34$, albo zapis $P=(x_P,0)$, albo równość $|AP|=|BP|$ zapisana za pomocą współrzędnych.'}],
  uwagi=['Błędy wyłącznie rachunkowe, które nie przekreślają poprawności rozumowania: co najwyżej $3$ pkt.'],
  odpowiedz='$P=\\left(\\frac94,0\\right)$, $|AP|=\\frac{5\\sqrt{41}}4$',
  hint=['Symetralna przechodzi przez środek odcinka $AB$ i jest prostopadła do prostej $AB$.', 'Współczynnik kierunkowy prostej $AB$ to $-\\frac34$, więc symetralnej $\\frac43$. Punkt $P$ ma drugą współrzędną równą $0$.'],
  rozwiazanie='Środek $AB$: $(6,5)$. $a_{AB}=\\frac{2-8}{10-2}=-\\frac34$, więc symetralna ma współczynnik $\\frac43$: $y=\\frac43(x-6)+5=\\frac43x-3$. Dla $y=0$: $x=\\frac94$, $P=\\left(\\frac94,0\\right)$. $|AP|=\\sqrt{\\left(\\frac14\\right)^2+8^2}=\\sqrt{\\frac{1025}{16}}=\\frac{5\\sqrt{41}}4$.')

t('25', 'wybor', 1, 'II', 'XI.1', WYB + '\n\nOstrosłup prawidłowy ma $2024$ ściany boczne. Liczba wszystkich krawędzi tego ostrosłupa jest równa',
  opcje={'A': '$2025$', 'B': '$2026$', 'C': '$4048$', 'D': '$4052$'}, poprawna='C',
  bledy={'A': 'To liczba wszystkich ścian, a zarazem wierzchołków tego ostrosłupa.', 'B': 'Krawędzi jest dwa razy więcej niż ścian bocznych: połowa leży w podstawie, a połowa to krawędzie boczne.', 'D': 'Krawędzi podstawy jest $2024$ i krawędzi bocznych także $2024$. Nic więcej nie trzeba doliczać.'},
  hint=['Ile boków ma podstawa tego ostrosłupa?', 'Policz osobno krawędzie podstawy i krawędzie boczne.'],
  rozwiazanie='Podstawa ma $2024$ boki, więc krawędzi podstawy jest $2024$, a krawędzi bocznych też $2024$. Razem $4048$.')

t('26', 'wybor', 1, 'III', 'X.5 X.3', WYB + '\n\nPrzekątna ściany sześcianu ma długość $2\\sqrt2$. Objętość tego sześcianu jest równa',
  opcje={'A': '$8$', 'B': '$24$', 'C': '$\\dfrac{16\\sqrt6}9$', 'D': '$16\\sqrt2$'}, poprawna='A',
  bledy={'B': 'To pole powierzchni całkowitej sześcianu o krawędzi $2$: $6\\cdot2^2$.', 'C': 'Tak wychodzi, gdy $2\\sqrt2$ uzna się za przekątną sześcianu. W zadaniu jest mowa o przekątnej ściany.', 'D': 'To $(2\\sqrt2)^3$, czyli objętość sześcianu o krawędzi $2\\sqrt2$.'},
  hint=['Ściana sześcianu jest kwadratem. Jej przekątna to $a\\sqrt2$.', 'Krawędź sześcianu jest równa $2$.'],
  rozwiazanie='$a\\sqrt2=2\\sqrt2$, więc $a=2$ i $V=2^3=8$.')

t('27', 'wybor', 1, 'II', 'X.2 VII.4', 'Podstawą graniastosłupa prawidłowego czworokątnego jest kwadrat o boku długości $4$. Przekątna tego graniastosłupa jest nachylona do płaszczyzny podstawy pod kątem $\\alpha$ takim, że $\\operatorname{tg}\\alpha=2$ (zobacz rysunek).\n\n' + WYB + '\n\nWysokość tego graniastosłupa jest równa', rysunek=fig27(),
  opcje={'A': '$2$', 'B': '$8$', 'C': '$8\\sqrt2$', 'D': '$16\\sqrt2$'}, poprawna='C',
  bledy={'A': 'Tangens jest ilorazem wysokości i przekątnej podstawy, a nie samą wysokością.', 'B': 'Przy kącie $\\alpha$ leży przekątna podstawy $4\\sqrt2$, a nie bok podstawy.', 'D': 'Przekątna kwadratu o boku $4$ ma długość $4\\sqrt2$, a $2\\cdot4\\sqrt2=8\\sqrt2$.'},
  hint=['Kąt $\\alpha$ leży w trójkącie prostokątnym, którego przyprostokątnymi są wysokość graniastosłupa i przekątna podstawy.', 'Przekątna podstawy ma długość $4\\sqrt2$.'],
  rozwiazanie='Przekątna podstawy: $4\\sqrt2$. $\\operatorname{tg}\\alpha=\\frac H{4\\sqrt2}=2$, więc $H=8\\sqrt2$.')

t('28', 'wybor', 1, 'II', 'XII.2', 'Na diagramie przedstawiono wyniki sprawdzianu z matematyki w pewnej klasie maturalnej. Na osi poziomej podano oceny, które uzyskali uczniowie tej klasy, a na osi pionowej podano liczbę uczniów, którzy otrzymali daną ocenę.\n\n' + WYB + '\n\nŚrednia arytmetyczna ocen uzyskanych z tego sprawdzianu przez uczniów tej klasy jest równa',
  rysunek=bar_chart(OCENY, list('123456'), 10, 'ocena', 'liczba|uczniów'),
  opcje={'A': '$3$', 'B': '$3{,}12$', 'C': '$3{,}5$', 'D': '$4{,}1(6)$'}, poprawna='B',
  bledy={'A': 'To mediana ocen. Średnią obliczamy, dzieląc sumę wszystkich ocen przez liczbę uczniów.', 'C': 'To średnia liczb $1,2,3,4,5,6$. Trzeba uwzględnić, ilu uczniów otrzymało każdą z ocen.', 'D': 'To średnia wysokość słupków: $\\frac{25}6$. Pytanie dotyczy średniej ocen.'},
  hint=['Każdą ocenę pomnóż przez liczbę uczniów, którzy ją otrzymali.', 'Uczniów jest $25$, a suma ocen to $78$.'],
  rozwiazanie='Uczniów jest $2+9+5+3+5+1=25$. Suma ocen: $2+18+15+12+25+6=78$. Średnia: $\\frac{78}{25}=3{,}12$.')

t('29', 'wybor', 1, 'III', 'XI.2', WYB + '\n\nWszystkich liczb naturalnych czterocyfrowych parzystych, w których zapisie dziesiętnym występują tylko cyfry $2$, $4$, $7$ (np. $7272$, $2222$, $7244$), jest',
  opcje={'A': '$16$', 'B': '$27$', 'C': '$54$', 'D': '$81$'}, poprawna='C',
  bledy={'A': 'To liczby zapisane tylko cyframi $2$ i $4$. Cyfra $7$ może stać na każdym miejscu oprócz ostatniego.', 'B': 'To liczba sposobów wyboru trzech pierwszych cyfr. Ostatnią można wybrać na dwa sposoby.', 'D': 'To wszystkie takie liczby, także nieparzyste. Ostatnia cyfra musi być parzysta.'},
  hint=['Która cyfra decyduje o parzystości liczby?', 'Ostatnia cyfra: $2$ albo $4$. Każda z pozostałych: trzy możliwości.'],
  rozwiazanie='Trzy pierwsze cyfry: po $3$ możliwości, ostatnia: $2$ albo $4$. Razem $3\\cdot3\\cdot3\\cdot2=54$.')

t('30', 'wybor', 1, 'III', 'XII.1', 'W pudełku znajdują się wyłącznie kule białe i czarne. Kul czarnych jest $18$. Z tego pudełka w sposób losowy wyciągamy jedną kulę. Prawdopodobieństwo zdarzenia polegającego na tym, że wyciągniemy kulę czarną, jest równe $\\dfrac35$.\n\n' + WYB + '\n\nLiczba kul białych w pudełku, przed wyciągnięciem jednej kuli, była równa',
  opcje={'A': '$9$', 'B': '$12$', 'C': '$15$', 'D': '$30$'}, poprawna='B',
  bledy={'A': 'Dla $9$ kul białych prawdopodobieństwo byłoby równe $\\frac{18}{27}=\\frac23$.', 'C': 'Dla $15$ kul białych prawdopodobieństwo byłoby równe $\\frac{18}{33}=\\frac6{11}$.', 'D': 'To liczba wszystkich kul w pudełku. Trzeba od niej odjąć kule czarne.'},
  hint=['Oznacz liczbę wszystkich kul przez $n$: $\\frac{18}n=\\frac35$.', 'Od liczby wszystkich kul odejmij liczbę kul czarnych.'],
  rozwiazanie='$\\frac{18}n=\\frac35$, więc $n=30$. Kul białych jest $30-18=12$.')

t('31', 'otwarte', 2, 'III', 'XII.1', 'Doświadczenie losowe polega na dwukrotnym rzucie symetryczną sześcienną kostką do gry, która na każdej ściance ma inną liczbę oczek – od jednego oczka do sześciu oczek.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że w pierwszym rzucie wypadnie większa liczba oczek niż w drugim rzucie. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P(A)=\\frac{15}{36}$ (czyli $\\frac5{12}$).'},
           {'pkt': 1, 'kryterium': 'Liczba wszystkich zdarzeń elementarnych $|\\Omega|=36$ (albo ich wypisanie, tabela, pełne drzewo), albo wszystkie zdarzenia sprzyjające i żadne niewłaściwe, albo $|A|=15$, albo sam wynik $\\frac5{12}$ lub $\\frac{15}{36}$.'}],
  uwagi=['Same liczby $5$ i $12$ albo $15$ i $36$ bez wyjaśnienia ich znaczenia: $0$ pkt.'],
  odpowiedz='$P(A)=\\frac5{12}$',
  hint=['Wszystkich par wyników jest $6\\cdot6$.', 'Dla każdego wyniku pierwszego rzutu policz, ile wyników drugiego jest od niego mniejszych.'],
  rozwiazanie='$|\\Omega|=36$. Dla pierwszego wyniku $1,2,3,4,5,6$ mniejszych wyników drugiego rzutu jest kolejno $0,1,2,3,4,5$, więc $|A|=15$. $P(A)=\\frac{15}{36}=\\frac5{12}$.')

t('32', 'uzupelnij', 2, 'III', 'XIII V.11', 'Właściciel sklepu z zabawkami przeprowadził lokalne badanie rynkowe dotyczące wpływu zmiany ceny zestawu klocków na liczbę kupujących ten produkt. Z badania wynika, że dzienny przychód $P$ ze sprzedaży zestawów klocków, w zależności od kwoty obniżki ceny zestawu o $x$ zł, wyraża się wzorem\n$$P(x)=(70-x)(20+x),$$\ngdzie $x$ jest liczbą całkowitą spełniającą warunki $x\\ge0$ i $x\\le60$.\n\n**Uzupełnij zdania.** Wpisz przy każdym z nich właściwą odpowiedź, wybraną spośród oznaczonych literami A–E.\n\nA.\u00a0$25$ · B.\u00a0$30$ · C.\u00a0$45$ · D.\u00a0$50$ · E.\u00a0$60$',
  luki=[luka('Dzienny przychód ze sprzedaży zestawów klocków będzie największy, gdy liczba $x$ jest równa', 'A', 'A', 'a'), luka('Dzienny przychód ze sprzedaży zestawów klocków będzie równy $800$ zł, gdy liczba $x$ jest równa', 'E', 'E', 'e')],
  schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: A oraz E.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
  bledy_luk={'1': {'B': '$P(30)=40\\cdot50=2000$, a $P(25)=45\\cdot45=2025$.', 'C': 'Miejsca zerowe to $70$ i $-20$. Ich średnia to $\\frac{70-20}2=25$, a $45$ jest połową odległości między nimi.', 'D': '$P(50)=20\\cdot70=1400$, a dla mniejszej obniżki przychód jest większy.', 'E': '$P(60)=10\\cdot80=800$. To najmniejszy przychód w podanym zakresie.'},
             '2': {'A': '$P(25)=45\\cdot45=2025$.', 'B': '$P(30)=40\\cdot50=2000$.', 'C': '$P(45)=25\\cdot65=1625$.', 'D': '$P(50)=20\\cdot70=1400$.'}},
  hint=['Wykres funkcji $P$ leży na paraboli o miejscach zerowych $70$ i $-20$. Wierzchołek jest w połowie między nimi.', 'Przychód równy $800$ zł: podstawiaj liczby z odpowiedzi do wzoru.'],
  rozwiazanie='Miejsca zerowe: $70$ i $-20$, więc wierzchołek paraboli ma pierwszą współrzędną $\\frac{70+(-20)}2=25$, a ramiona są skierowane w dół. Przychód jest największy dla $x=25$ (A). $P(60)=10\\cdot80=800$ (E).')

# ---------- kontrola rachunków ----------
near = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
assert near(.5 * 32 ** .6, 4) and Fr(3, 2) * Fr(2, 9) == Fr(1, 3) and near((2 * 10 ** .5 + 2 ** .5) ** 2, 42 + 8 * 5 ** .5)
assert all((5 * n ** 3 - 5 * n) % 30 == 0 for n in range(1, 200)) and sum(Fr(3 * x - 5, 12) < Fr(1, 3) for x in range(1, 99)) == 2
assert [-4 * v for v in (1, -2, 3)] == [-4, 8, -12]
for x in (Fr(5), Fr(-3, 7)): assert 2 * x * x / (x * x - 1) * (x + 1) / x == 2 * x / (x - 1)
assert (2 - 3) ** 2 * (3 - 2) == 1 and all(4 * x ** 3 - 12 * x * x - x + 3 == 0 for x in (Fr(-1, 2), Fr(1, 2), Fr(3)))
f11 = lambda x: 2 - 2 * x if x <= 1 else Fr(2, 3) * (x - 1); assert f11(-1) == 4 == f11(7) and f11(0) == 2 == f11(4) and f11(1) == 0
assert (3 - 5) * 2 + 4 == 0 and 2 * 9 == 18 and [-(x + 1) ** 2 + 4 for x in (0, -3, 1)] == [3, 0, 0]
a16 = [2 * (-1) ** (n + 1) + 5 for n in range(1, 11)]; assert sum(a16) == 50 and a16[:3] == [7, 3, 7] and 7 + 9 * 6 == 61
assert near(1 + math.cos(math.radians(27)) ** 2, 2 - math.sin(math.radians(27)) ** 2) and near(math.degrees(math.atan(3 ** .5 / 3)), 30) and 360 / 5 / 2 == 36
assert near(12 * 6 / math.hypot(12, 6), 12 * 5 ** .5 / 5) and (-1 - 1) ** 2 + (-3 + 2) ** 2 == 5
assert near(math.dist((2, 8), (9 / 4, 0)), math.dist((10, 2), (9 / 4, 0))) and near(math.dist((2, 8), (9 / 4, 0)), 5 * 41 ** .5 / 4) and Fr(4, 3) * Fr(9, 4) == 3
assert 2 * 2024 == 4048 and near(2 * 4 * 2 ** .5, 8 * 2 ** .5) and near((2 * 2 ** .5 / 3 ** .5) ** 3, 16 * 6 ** .5 / 9)
assert sum(OCENY) == 25 and Fr(sum((i + 1) * u for i, u in enumerate(OCENY)), 25) == Fr(312, 100) and sorted(sum(([i + 1] * u for i, u in enumerate(OCENY)), []))[12] == 3
assert sum(c[-1] in '24' for c in product('247', repeat=4)) == 54 and Fr(18, 30) == Fr(3, 5) and sum(a > b for a, b in product(range(6), repeat=2)) == 15
P32 = lambda x: (70 - x) * (20 + x); assert max(range(61), key=P32) == 25 and [x for x in range(61) if P32(x) == 800] == [60] and min(map(P32, range(61))) == 800
assert sum(z['pkt'] for z in A.T) == 46

A.zapisz()
