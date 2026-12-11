#!/usr/bin/env python3
"""Arkusz PP maj 2026, formuła 2015 („stara matura”) → matura/data/arkusze/PP-2026-05S.json.
Treść i klucz: CKE. Wymagania przypisane do podstawy z 2023 r. (najbliższe odpowiedniki), żeby zadania
zasilały tę samą mapę umiejętności. Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura."""
import math
from wspolne import Arkusz
from rysunki import Svg, Graph

A = Arkusz('PP-2026-05S', 'Matura PP formuła 2015, maj 2026', 'CKE, egzamin maturalny z matematyki (formuła 2015), poziom podstawowy, maj 2026, zad. ', kolejnosc=2.5)
t = A.task


def fig8():
    g = Graph(-5, 5, -5, 5, u=22)
    g.seg((-4, -2), (2, 4)); g.seg((2, 3), (5, 0))
    g.pt((-4, -2)); g.pt((2, 4)); g.pt((2, 3), True); g.pt((5, 0), True)
    g.text(g.P(-2.6, 3.4), 'y = f(x)')
    return g.svg()


def fig11():
    g = Graph(-5, 5, -5, 5, u=22)
    g.angle(g.P(-2, 0), g.P(0, 0), g.P(-4, 3), r=20, label='α', lr=11)
    g.seg((-16 / 3, 5), (4 / 3, -5))
    g.text(g.P(-3.3, 4.3), 'y = f(x)')
    return g.svg()


def fig16():
    s = Svg(360, 175); A_, B, C = (30, 150), (330, 150), (330, 45)
    s.poly([A_, B, C]); s.angle(C, A_, B, r=26, label='γ', lr=16)
    s.add('<path d="M316 150 v-14 h14" fill="none" stroke="#222" stroke-width="0.9"/>'); s.dot((322, 143), r=1.4)
    s.text((20, 165), 'A'); s.text((340, 165), 'B'); s.text((340, 42), 'C')
    s.text((185, 88), '2√10', italic=False); s.text((343, 102), '2', italic=False)
    return s.svg()


def fig18():
    s = Svg(290, 290); c, r = (145, 145), 118
    P = lambda deg: (c[0] + r * math.cos(math.radians(deg)), c[1] - r * math.sin(math.radians(deg)))
    D, A_, B, C = P(90), P(230), P(300), P(330)
    s.circle(c, r); s.angle(c, A_, B, r=26)
    s.line(D, A_); s.line(D, C); s.line(c, A_); s.line(c, B); s.line(c, C, dash=True, w=1.1)
    s.angle(D, A_, C, r=30, fill='none', label='50°', lr=44); s.angle(c, B, C, r=40, fill='none', label='30°', lr=54)
    s.dot(c, r=2.4)
    s.text((D[0], D[1] - 8), 'D'); s.text((A_[0] - 10, A_[1] + 8), 'A'); s.text((B[0] + 2, B[1] + 18), 'B'); s.text((C[0] + 12, C[1] + 8), 'C'); s.text((c[0] - 4, c[1] - 10), 'O')
    return s.svg()


def fig20():
    s = Svg(340, 260); O, k = (175, 130), 9
    d1 = (math.cos(math.radians(35)), -math.sin(math.radians(35))); d2 = (math.cos(math.radians(-22)), -math.sin(math.radians(-22)))
    pt = lambda d, m: (O[0] + m * k * d[0], O[1] + m * k * d[1])
    A_, C, B, D = pt(d1, -12), pt(d1, 8), pt(d2, 6), pt(d2, -9)
    ext = lambda p, q, a, b: (((p[0] + (q[0] - p[0]) * a), (p[1] + (q[1] - p[1]) * a)), ((p[0] + (q[0] - p[0]) * b), (p[1] + (q[1] - p[1]) * b)))
    for (p, q, a, b) in ((A_, C, -0.25, 1.35), (D, B, -0.3, 1.45), (A_, D, -0.45, 1.7), (B, C, -0.75, 1.9)):
        e1, e2 = ext(p, q, a, b); s.line(e1, e2)
    for p, n_, dx, dy in ((A_, 'A', -12, 10), (C, 'C', 10, -4), (B, 'B', 12, 10), (D, 'D', -12, -6), (O, 'O', 0, 20)):
        s.text((p[0] + dx, p[1] + dy), n_)
    s.text(((O[0] + C[0]) / 2 - 2, (O[1] + C[1]) / 2 - 8), '8', italic=False); s.text(((O[0] + B[0]) / 2 + 2, (O[1] + B[1]) / 2 + 16), '6', italic=False)
    s.text(((O[0] + A_[0]) / 2 + 8, (O[1] + A_[1]) / 2 + 16), '12', italic=False)
    e1, e2 = ext(A_, D, -0.45, 1.7); s.text((e2[0] + 10, e2[1] + 4), 'k'); e1, e2 = ext(B, C, -0.75, 1.9); s.text((e2[0] + 10, e2[1] + 4), 'l')
    e1, e2 = ext(A_, C, -0.25, 1.35); s.text((e1[0] - 6, e1[1] + 14), 'm'); e1, e2 = ext(D, B, -0.3, 1.45); s.text((e1[0] - 8, e1[1] - 4), 'n')
    return s.svg()


def fig29():
    s = Svg(340, 190); K, L, M = (25, 165), (320, 165), (120, 30)
    a, b = math.dist(K, M), math.dist(L, M); N = (K[0] + (L[0] - K[0]) * a / (a + b), 165)
    s.poly([K, L, M]); s.line(M, N)
    s.angle(M, K, N, r=26, fill='none'); s.angle(M, N, L, r=31, fill='none')
    s.text((K[0] - 8, K[1] + 16), 'K'); s.text((L[0] + 8, L[1] + 16), 'L'); s.text((M[0], M[1] - 8), 'M'); s.text((N[0], N[1] + 18), 'N')
    s.text(((K[0] + M[0]) / 2 - 12, (K[1] + M[1]) / 2), 'a'); s.text(((L[0] + M[0]) / 2 + 12, (L[1] + M[1]) / 2 - 2), 'b')
    return s.svg()


t('1', 'wybor', 1, 'I', 'I.3 I.4', 'Liczba $\\sqrt{\\dfrac{25}{8}}\\cdot\\sqrt2+2^{-1}$ jest równa',
  opcje={'A': '$1$', 'B': '$2$', 'C': '$3$', 'D': '$4$'}, poprawna='C',
  bledy={'A': '$2^{-1}=\\tfrac12$, a nie $-2$; iloczyn pierwiastków to $\\tfrac52$.', 'B': 'Pominięty składnik $2^{-1}=\\tfrac12$ albo błąd w $\\sqrt{\\tfrac{25}{4}}=\\tfrac52$.', 'D': '$2^{-1}=\\tfrac12$, a nie $2$ ani $\\tfrac32$.'},
  hint=['Połącz pierwiastki: $\\sqrt{\\tfrac{25}{8}}\\cdot\\sqrt2=\\sqrt{\\tfrac{25}{4}}$.', '$2^{-1}=\\tfrac12$.'],
  rozwiazanie='$\\sqrt{\\tfrac{25}{8}\\cdot2}+\\tfrac12=\\tfrac52+\\tfrac12=3$.')

t('2', 'wybor', 1, 'II', 'I.8', 'Klient wpłacił do banku $10\\,000$ zł na lokatę dwuletnią. Po każdym rocznym okresie oszczędzania bank dolicza odsetki w wysokości $6\\%$ od kwoty bieżącego kapitału znajdującego się na lokacie – zgodnie z procentem składanym.\n\nPo dwóch latach oszczędzania łączna wartość doliczonych odsetek na tej lokacie (bez uwzględniania podatków) jest równa',
  opcje={'A': '$1200$ zł', 'B': '$1236$ zł', 'C': '$1836$ zł', 'D': '$3600$ zł'}, poprawna='B',
  bledy={'A': 'To procent prosty ($2\\cdot600$); w drugim roku odsetki liczy się też od odsetek z pierwszego roku.', 'C': 'Błąd rachunku: $10\\,000\\cdot1{,}06^2=11\\,236$.', 'D': 'To odsetki po sześciu latach procentu prostego.'},
  hint=['Uwaga na pytanie: chodzi o same odsetki, więc kwota na lokacie po dwóch latach to jeszcze nie odpowiedź. Po roku kapitał wynosi $10\\,000\\cdot1{,}06$.', 'Po dwóch latach: $10\\,000\\cdot1{,}06^2$; odsetki to nadwyżka ponad wpłatę.'],
  rozwiazanie='$10\\,000\\cdot1{,}06^2=11\\,236$ zł, więc odsetki to $1236$ zł.')

t('3', 'wybor', 1, 'I', 'I.3 I.4', 'Liczba $\\sqrt{5\\sqrt5}$ jest równa',
  opcje={'A': '$5^{\\frac14}$', 'B': '$5^{\\frac12}$', 'C': '$5^{\\frac34}$', 'D': '$5$'}, poprawna='C',
  bledy={'A': 'Zgubiony czynnik $5$ pod pierwiastkiem: $5\\sqrt5=5^{\\frac32}$.', 'B': '$5\\sqrt5=5^{1+\\frac12}=5^{\\frac32}$, a nie $5^1$.', 'D': 'Pierwiastek kwadratowy to potęga $\\tfrac12$: $\\left(5^{\\frac32}\\right)^{\\frac12}=5^{\\frac34}$.'},
  hint=['Zapisz $5\\sqrt5$ jako potęgę liczby $5$.', '$5\\sqrt5=5^{\\frac32}$, a $\\sqrt{x}=x^{\\frac12}$.'],
  rozwiazanie='$\\sqrt{5^{\\frac32}}=5^{\\frac32\\cdot\\frac12}=5^{\\frac34}$.')

t('4', 'wybor', 1, 'I', 'I.9', 'Liczba $\\log_8 4-\\log_8 32$ jest równa',
  opcje={'A': '$(-2)$', 'B': '$(-1)$', 'C': '$1$', 'D': '$2$'}, poprawna='B',
  bledy={'A': 'Różnica logarytmów to logarytm ilorazu: $\\log_8\\tfrac{4}{32}=\\log_8\\tfrac18$.', 'C': 'Znak: $\\tfrac4{32}<1$, więc logarytm jest ujemny.', 'D': 'Logarytm ilorazu, nie iloraz liczb: $\\log_8\\tfrac18=-1$.'},
  hint=['$\\log_a x-\\log_a y=\\log_a\\tfrac{x}{y}$.', '$\\tfrac{4}{32}=\\tfrac18=8^{-1}$.'],
  rozwiazanie='$\\log_8\\tfrac{4}{32}=\\log_8 8^{-1}=-1$.')

t('5', 'wybor', 1, 'I', 'II.1', 'Wartość wyrażenia $x^2+10x+25$ dla $x=\\sqrt2-5$ jest równa',
  opcje={'A': '$2$', 'B': '$\\sqrt2$', 'C': '$2-20\\sqrt2$', 'D': '$62-10\\sqrt2$'}, poprawna='A',
  bledy={'B': '$(x+5)^2=(\\sqrt2)^2=2$ – zapomniany kwadrat.', 'C': 'Błąd przy podstawianiu; łatwiej: $x^2+10x+25=(x+5)^2$.', 'D': 'Błąd znaku przy $10x$; łatwiej: $(x+5)^2$.'},
  hint=['Rozpoznaj wzór skróconego mnożenia: $x^2+10x+25=(x+5)^2$.', '$x+5=\\sqrt2$.'],
  rozwiazanie='$x^2+10x+25=(x+5)^2=(\\sqrt2)^2=2$.')

t('6', 'wybor', 1, 'III', 'III.5', 'Dane jest równanie\n$$3(x+3)(x-m)(2x+4)=0$$\ngdzie $x$ jest niewiadomą, natomiast $m$ jest pewną liczbą rzeczywistą. Suma wszystkich rozwiązań tego równania jest równa $0$.\n\nLiczba $m$ jest równa',
  opcje={'A': '$(-7)$', 'B': '$2$', 'C': '$5$', 'D': '$7$'}, poprawna='C',
  bledy={'A': 'Pierwiastki to $-3$ i $-2$ (nie $3$ i $4$); $m$ musi zrównoważyć sumę $-5$.', 'B': 'Z czynnika $2x+4$ wynika $x=-2$, a nie $x=-4$ ani $2$.', 'D': 'Z czynnika $2x+4$ wynika $x=-2$, a nie $x=-4$.'},
  hint=['Wypisz rozwiązania: z każdego czynnika jedno.', '$-3+m+(-2)=0$.'],
  rozwiazanie='Rozwiązania: $-3$, $m$, $-2$. Z $-3+m-2=0$ mamy $m=5$.')

t('7', 'wybor', 1, 'I', 'III.1', 'Rozwiązaniem równania\n$$\\frac{x+2}{3x-1}=\\frac25$$\njest liczba',
  opcje={'A': '$\\tfrac13$', 'B': '$\\tfrac{8}{11}$', 'C': '$3$', 'D': '$12$'}, poprawna='D',
  bledy={'A': 'Dla $x=\\tfrac13$ mianownik jest zerem – to liczba wyłączona z dziedziny.', 'B': 'Błąd znaku przy mnożeniu na krzyż: $5(x+2)=2(3x-1)$.', 'C': 'Sprawdź: $\\tfrac{5}{8}\\ne\\tfrac25$.'},
  hint=['Pomnóż na krzyż (dla $x\\ne\\tfrac13$).', '$5(x+2)=2(3x-1)$.'],
  rozwiazanie='$5x+10=6x-2\\Rightarrow x=12$; $12\\ne\\tfrac13$, więc to rozwiązanie.')

W8 = 'Na rysunku, w układzie współrzędnych $(x,y)$, przedstawiono wykres funkcji $f$.'
F8 = fig8()
t('8', 'wybor', 1, 'III', 'V.3 V.4', 'Wskaż zdanie prawdziwe.', wstep=W8, rysunek=F8, szerokie=True,
  opcje={'A': 'Rozwiązaniem równania $f(x)=3$ jest liczba $1$.', 'B': 'Największa wartość funkcji $f$ w przedziale $\\langle2,3\\rangle$ jest równa $3$.', 'C': 'Funkcja $f$ jest malejąca w przedziale $\\langle0,3\\rangle$.', 'D': 'Funkcja $f$ ma dwa miejsca zerowe.'}, poprawna='A',
  bledy={'B': 'Punkt $(2,4)$ jest zamalowany, więc $f(2)=4$.', 'C': 'Na $\\langle0,2\\rangle$ funkcja rośnie.', 'D': 'Punkt $(5,0)$ jest niezamalowany – $5$ nie należy do dziedziny; jedyne miejsce zerowe to $-2$.'},
  hint=['Zamalowane kółko – punkt należy do wykresu, puste – nie należy.', 'Pierwszy odcinek to $y=x+2$; sprawdź $x=1$.'],
  rozwiazanie='Na pierwszym odcinku $f(x)=x+2$, więc $f(1)=3$ (A). $f(2)=4$, więc B fałszywe; na $\\langle0,2\\rangle$ $f$ rośnie (C fałszywe); jedyne miejsce zerowe to $-2$ (D fałszywe).')

t('9', 'wybor', 1, 'III', 'V.4 I.6', 'Zbiorem wartości funkcji $f$ jest przedział', wstep=W8, rysunek=F8,
  opcje={'A': '$\\langle-4,5)$', 'B': '$(-4,5\\rangle$', 'C': '$\\langle-2,4\\rangle$', 'D': '$(-2,4)$'}, poprawna='C',
  bledy={'A': 'To dziedzina (odczyt z osi $Ox$), a nie zbiór wartości.', 'B': 'Zbiór wartości odczytuje się z osi $Oy$.', 'D': 'Punkty $(-4,-2)$ i $(2,4)$ są zamalowane – końce należą do zbioru.'},
  hint=['Zbiór wartości – rzut wykresu na oś $Oy$.', 'Najniższy punkt $(-4,-2)$, najwyższy $(2,4)$ – oba zamalowane.'],
  rozwiazanie='Wartości od $-2$ (dla $x=-4$) do $4$ (dla $x=2$), oba końce osiągane: $\\langle-2,4\\rangle$.')

t('10', 'wybor', 1, 'III', 'V.4', 'Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości ujemne, jest przedział', wstep=W8, rysunek=F8,
  opcje={'A': '$\\langle-4,-2)$', 'B': '$(-4,-2)$', 'C': '$\\langle-4,0)$', 'D': '$\\langle-2,2)$'}, poprawna='A',
  bledy={'B': '$f(-4)=-2<0$ – punkt $(-4,-2)$ jest zamalowany, więc $-4$ należy do zbioru.', 'C': 'Miejsce zerowe to $-2$, nie $0$; dla $x\\in(-2,0)$ wartości są dodatnie.', 'D': 'To argumenty, dla których wartości są nieujemne (część przedziału).'},
  hint=['Szukasz $x$, dla których wykres leży pod osią $Ox$.', 'Pierwszy odcinek: $x+2<0$ dla $x<-2$.'],
  rozwiazanie='$f(x)<0$ tylko na pierwszym odcinku, dla $x\\in\\langle-4,-2)$ ($f(-2)=0$ nie jest ujemne).')

W11 = 'Funkcja liniowa $f$ jest określona wzorem $f(x)=ax+b$, gdzie $a$ i $b$ są pewnymi liczbami rzeczywistymi. W układzie współrzędnych $(x,y)$ przedstawiono fragment wykresu funkcji $f$. Każdy z punktów przecięcia wykresu funkcji $f$ z osiami układu współrzędnych ma obie współrzędne całkowite. Wykres funkcji $f$ jest nachylony do osi $Ox$ układu współrzędnych pod kątem o mierze $\\alpha$ (zobacz rysunek).'
F11 = fig11()
t('11', 'wybor', 1, 'III', 'V.5', 'Liczba $a$ oraz liczba $b$ we wzorze funkcji $f$ spełniają warunki:', wstep=W11, rysunek=F11,
  opcje={'A': '$a>0$ oraz $b>0$.', 'B': '$a>0$ oraz $b<0$.', 'C': '$a<0$ oraz $b>0$.', 'D': '$a<0$ oraz $b<0$.'}, poprawna='D',
  bledy={'A': 'Prosta opada (funkcja malejąca), więc $a<0$; przecina oś $Oy$ w $(0,-3)$, więc $b<0$.', 'B': 'Funkcja jest malejąca, więc $a<0$.', 'C': '$b$ to rzędna punktu przecięcia z osią $Oy$: tu $-3$.'},
  hint=['Znak $a$: czy funkcja rośnie, czy maleje?', '$b=f(0)$ – odczytaj punkt przecięcia z osią $Oy$.'],
  rozwiazanie='Funkcja maleje, więc $a<0$; wykres przecina oś $Oy$ w $(0,-3)$, więc $b=-3<0$.')

t('12', 'wybor', 1, 'III', 'V.5 VII.1', 'Tangens kąta o mierze $\\alpha$ jest równy', wstep=W11, rysunek=F11,
  opcje={'A': '$\\left(-\\tfrac32\\right)$', 'B': '$\\left(-\\tfrac23\\right)$', 'C': '$\\tfrac23$', 'D': '$\\tfrac32$'}, poprawna='A',
  bledy={'B': 'Odwrócony iloraz: $a=\\tfrac{\\Delta y}{\\Delta x}=\\tfrac{-3}{2}$.', 'C': 'Kąt $\\alpha$ jest rozwarty (funkcja malejąca), więc tangens jest ujemny.', 'D': 'Kąt $\\alpha$ jest rozwarty, więc $\\operatorname{tg}\\alpha<0$.'},
  hint=['$\\operatorname{tg}\\alpha=a$ – współczynnik kierunkowy prostej.', 'Prosta przechodzi przez $(-2,0)$ i $(0,-3)$.'],
  rozwiazanie='$a=\\dfrac{-3-0}{0-(-2)}=-\\tfrac32$, a $\\operatorname{tg}\\alpha=a$.')

t('13', 'wybor', 1, 'III', 'V.11', 'W chwili $t=0$ z poziomu ziemi wyrzucono piłeczkę pionowo do góry. Przyjmijmy, że wysokość $h$, na której znajduje się piłeczka w danej chwili $t$, jest określona wzorem\n$$h(t)=-4{,}9t^2+14{,}7t$$\ngdzie czas $t$ jest wyrażony w sekundach (s) i zmienia się od $0$ do chwili pierwszego uderzenia piłeczki o ziemię, a wysokość $h$ jest wyrażona w metrach i liczona względem poziomu ziemi.\n\nWyrzucona piłeczka po raz pierwszy uderzy w ziemię w chwili',
  opcje={'A': '$t=1{,}5$ s', 'B': '$t=2$ s', 'C': '$t=2{,}5$ s', 'D': '$t=3$ s'}, poprawna='D',
  bledy={'A': 'To chwila, w której piłeczka jest najwyżej (wierzchołek paraboli), a nie upadek.', 'B': 'Rozwiąż $h(t)=0$: $t(-4{,}9t+14{,}7)=0$.', 'C': 'Rozwiąż $h(t)=0$: $t=\\tfrac{14{,}7}{4{,}9}$.'},
  hint=['Uderzenie o ziemię: wysokość równa $0$.', '$t(-4{,}9t+14{,}7)=0$ – rozwiązanie $t=0$ to chwila wyrzutu.'],
  rozwiazanie='$h(t)=0\\Leftrightarrow t=0$ lub $t=\\tfrac{14{,}7}{4{,}9}=3$. Piłeczka upada po $3$ s.')

t('14', 'wybor', 1, 'I', 'VI.5', 'Ciąg arytmetyczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. W tym ciągu $a_1=1$ oraz $a_5=17$.\n\nDziewiąty wyraz ciągu $(a_n)$ jest równy',
  opcje={'A': '$29$', 'B': '$33$', 'C': '$34$', 'D': '$37$'}, poprawna='B',
  bledy={'C': 'Podwojony $a_5$; tymczasem $a_9=a_5+4r$.', 'D': '$a_9=a_1+8r$, a nie $a_1+9r$.', 'A': 'Różnica $r=\\tfrac{17-1}{4}=4$.'},
  hint=['$a_5=a_1+4r$.', '$r=4$; $a_9=a_1+8r$.'],
  rozwiazanie='$1+4r=17\\Rightarrow r=4$, $a_9=1+8\\cdot4=33$.')

t('15', 'wybor', 1, 'IV', 'VI.6', 'Ciąg geometryczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Wyrazy trzeci i szósty tego ciągu spełniają warunek $a_3\\cdot a_6=18$.\n\nIloczyn $a_2\\cdot a_7$ jest równy',
  opcje={'A': '$9$', 'B': '$14$', 'C': '$18$', 'D': '$36$'}, poprawna='C',
  bledy={'A': 'Oba iloczyny mają postać $a_1^2q^7$ – są równe.', 'B': 'To nie jest ciąg arytmetyczny; $a_2a_7=a_1^2q^{1+6}=a_1^2q^7=a_3a_6$.', 'D': 'Oba iloczyny mają postać $a_1^2q^7$ – są równe.'},
  hint=['Zapisz wyrazy przez $a_1$ i $q$: $a_n=a_1q^{n-1}$.', '$a_3a_6=a_1^2q^7$ i $a_2a_7=a_1^2q^7$.'],
  rozwiazanie='$a_2a_7=a_1q\\cdot a_1q^6=a_1^2q^7=a_1q^2\\cdot a_1q^5=a_3a_6=18$.')

t('16', 'wybor', 1, 'I', 'VII.4', 'Dany jest trójkąt prostokątny $ABC$, w którym bok $AC$ jest przeciwprostokątną oraz $|BC|=2$ i $|AC|=2\\sqrt{10}$. Oznaczmy kąt $BCA$ przez $\\gamma$ (zobacz rysunek).\n\nSinus kąta $\\gamma$ jest równy', rysunek=fig16(),
  opcje={'A': '$\\dfrac{1}{\\sqrt{10}}$', 'B': '$\\dfrac13$', 'C': '$\\dfrac{3}{\\sqrt{10}}$', 'D': '$\\dfrac{\\sqrt{10}}{\\sqrt{11}}$'}, poprawna='C',
  bledy={'A': 'To $\\cos\\gamma$ (przyprostokątna przyległa przez przeciwprostokątną).', 'B': 'To $\\operatorname{ctg}\\gamma$ lub $\\tfrac{|BC|}{|AB|}$; sinus to przyprostokątna naprzeciw przez przeciwprostokątną.', 'D': 'Najpierw oblicz $|AB|=\\sqrt{40-4}=6$.'},
  hint=['$\\sin\\gamma=\\dfrac{\\text{przyprostokątna naprzeciw }\\gamma}{\\text{przeciwprostokątna}}=\\dfrac{|AB|}{|AC|}$.', '$|AB|^2=(2\\sqrt{10})^2-2^2$.'],
  rozwiazanie='$|AB|=\\sqrt{40-4}=6$, $\\sin\\gamma=\\dfrac{6}{2\\sqrt{10}}=\\dfrac{3}{\\sqrt{10}}$.')

t('17', 'wybor', 1, 'I', 'VII.2', 'Kąt $\\alpha$ jest ostry i spełnia warunek $\\dfrac{3\\sin\\alpha+4\\cos\\alpha}{4\\cos\\alpha}=6$.\n\nTangens kąta $\\alpha$ jest równy',
  opcje={'A': '$\\tfrac58$', 'B': '$\\tfrac83$', 'C': '$\\tfrac{32}{5}$', 'D': '$\\tfrac{20}{3}$'}, poprawna='D',
  bledy={'B': 'Pominięty składnik $\\tfrac{4\\cos\\alpha}{4\\cos\\alpha}=1$.', 'C': 'Błąd przy dzieleniu: $\\tfrac34\\operatorname{tg}\\alpha=5$.', 'A': 'Odwrócony wynik.'},
  hint=['Podziel licznik przez mianownik wyraz po wyrazie.', '$\\tfrac34\\operatorname{tg}\\alpha+1=6$.'],
  rozwiazanie='$\\tfrac{3\\sin\\alpha}{4\\cos\\alpha}+1=6\\Rightarrow\\tfrac34\\operatorname{tg}\\alpha=5\\Rightarrow\\operatorname{tg}\\alpha=\\tfrac{20}{3}$.')

t('18', 'wybor', 1, 'IV', 'VIII.5', 'Punkty $A$, $B$, $C$ oraz $D$ leżą na okręgu o środku w punkcie $O$. Punkt $B$ leży na krótszym łuku $AC$. Kąt $CDA$ ma miarę $50^\\circ$, a kąt $COB$ ma miarę $30^\\circ$ (zobacz rysunek).\n\nMiara kąta ostrego $BOA$ jest równa', rysunek=fig18(),
  opcje={'A': '$50^\\circ$', 'B': '$60^\\circ$', 'C': '$70^\\circ$', 'D': '$100^\\circ$'}, poprawna='C',
  bledy={'A': 'Kąt środkowy jest dwa razy większy od wpisanego opartego na tym samym łuku: $|\\sphericalangle AOC|=100^\\circ$.', 'D': 'To cały kąt $AOC$; trzeba odjąć $30^\\circ$.', 'B': '$|\\sphericalangle AOC|=2\\cdot50^\\circ=100^\\circ$, a $100^\\circ-30^\\circ=70^\\circ$.'},
  hint=['Kąt $CDA$ jest wpisany, a $COA$ – środkowy, oparty na tym samym łuku.', '$|\\sphericalangle AOC|=100^\\circ$.'],
  rozwiazanie='$|\\sphericalangle AOC|=2\\cdot50^\\circ=100^\\circ$, więc $|\\sphericalangle BOA|=100^\\circ-30^\\circ=70^\\circ$.')

t('19', 'wybor', 1, 'I', 'VIII.10 VIII.3', 'W okrąg $\\mathcal O$ o promieniu $9\\sqrt3$ wpisano trójkąt równoboczny $\\mathcal T$.\n\nBok trójkąta $\\mathcal T$ ma długość',
  opcje={'A': '$\\tfrac{27}{2}$', 'B': '$\\tfrac{27\\sqrt3}{2}$', 'C': '$27$', 'D': '$27\\sqrt3$'}, poprawna='C',
  bledy={'A': 'Promień okręgu opisanego to $\\tfrac23$ wysokości: $R=\\tfrac{a\\sqrt3}{3}$.', 'B': 'To wysokość trójkąta ($\\tfrac32R$), a nie bok.', 'D': '$a=R\\sqrt3=9\\sqrt3\\cdot\\sqrt3=27$.'},
  hint=['W trójkącie równobocznym $R=\\tfrac23h=\\tfrac{a\\sqrt3}{3}$.', '$a=R\\sqrt3$.'],
  rozwiazanie='$R=\\tfrac{a\\sqrt3}{3}\\Rightarrow a=R\\sqrt3=9\\sqrt3\\cdot\\sqrt3=27$.')

t('20', 'wybor', 1, 'IV', 'VIII.8 VIII.7', 'Na płaszczyźnie dane są cztery proste: $k$, $l$, $m$ oraz $n$. Proste $k$ oraz $l$ są równoległe. Prosta $m$ przecina proste $k$ oraz $l$ w punktach – odpowiednio – $A$ oraz $C$. Prosta $n$ przecina proste $k$ oraz $l$ w punktach – odpowiednio – $D$ oraz $B$. Odcinki $AC$ i $BD$ przecinają się w punkcie $O$. Ponadto $|OA|=12$, $|OB|=6$ oraz $|OC|=8$ (zobacz rysunek).\n\nOdcinek $OD$ ma długość', rysunek=fig20(),
  opcje={'A': '$4$', 'B': '$9$', 'C': '$10$', 'D': '$16$'}, poprawna='B',
  bledy={'A': 'Odwrócona proporcja: odpowiadają sobie $OA$ i $OC$ oraz $OD$ i $OB$.', 'D': 'Trójkąty $AOD$ i $COB$ są podobne w skali $\\tfrac{12}{8}$: $|OD|=\\tfrac32\\cdot6$.', 'C': 'To nie różnica długości; trójkąty są podobne: $\\tfrac{|OD|}{6}=\\tfrac{12}{8}$.'},
  hint=['Trójkąty $AOD$ i $COB$ są podobne (kąty wierzchołkowe i naprzemianległe).', '$\\dfrac{|OD|}{|OB|}=\\dfrac{|OA|}{|OC|}$.'],
  rozwiazanie='$\\triangle AOD\\sim\\triangle COB$, więc $\\tfrac{|OD|}{6}=\\tfrac{12}{8}$ i $|OD|=9$.')

t('21', 'wybor', 1, 'II', 'IX.2', 'W układzie współrzędnych $(x,y)$ dana jest prosta $k$ o równaniu $y=-\\frac13x+2$. Prosta $l$ jest równoległa do prostej $k$ i przechodzi przez punkt $(2,-2)$.\n\nProsta $l$ przecina oś $Oy$ w punkcie',
  opcje={'A': '$(0,-3)$', 'B': '$\\left(0,-\\tfrac12\\right)$', 'C': '$(0,-1)$', 'D': '$\\left(0,-\\tfrac43\\right)$'}, poprawna='D',
  bledy={'A': 'Prosta równoległa ma ten sam współczynnik $-\\tfrac13$; podstaw punkt $(2,-2)$.', 'B': 'Błąd w rachunku: $-2=-\\tfrac23+b$.', 'C': 'Błąd znaku: $-\\tfrac13\\cdot2=-\\tfrac23$.'},
  hint=['Proste równoległe mają ten sam współczynnik kierunkowy: $l:\\ y=-\\tfrac13x+b$.', 'Podstaw $(2,-2)$: $-2=-\\tfrac23+b$.'],
  rozwiazanie='$-2=-\\tfrac23+b\\Rightarrow b=-\\tfrac43$; prosta przecina oś $Oy$ w $\\left(0,-\\tfrac43\\right)$.')

t('22', 'wybor', 1, 'I', 'X.3', 'Pole powierzchni całkowitej sześcianu jest równe $12$.\n\nDługość przekątnej tego sześcianu jest równa',
  opcje={'A': '$\\sqrt2$', 'B': '$2$', 'C': '$2\\sqrt2$', 'D': '$\\sqrt6$'}, poprawna='D',
  bledy={'A': 'To długość krawędzi, a nie przekątnej.', 'B': 'To przekątna ściany ($a\\sqrt2$), a nie sześcianu.', 'C': 'Przyjęto $a=2$ ($4a^2=12$?); pole całkowite to $6a^2$.'},
  hint=['Pole powierzchni całkowitej sześcianu: $6a^2$.', 'Przekątna sześcianu: $a\\sqrt3$.'],
  rozwiazanie='$6a^2=12\\Rightarrow a=\\sqrt2$, przekątna $a\\sqrt3=\\sqrt6$.')

t('23', 'wybor', 1, 'IV', 'X.5', 'Stożek i walec mają równe wysokości. Promień podstawy stożka jest dwa razy większy od promienia podstawy walca.\n\nStosunek objętości stożka do objętości walca jest równy',
  opcje={'A': '$\\tfrac1{12}$', 'B': '$\\tfrac16$', 'C': '$\\tfrac23$', 'D': '$\\tfrac43$'}, poprawna='D',
  bledy={'A': 'Odwrócone promienie: to promień walca jest dwa razy mniejszy.', 'B': 'Promień wchodzi do wzoru w kwadracie: $(2r)^2=4r^2$.', 'C': 'Promień wchodzi do wzoru w kwadracie: $(2r)^2=4r^2$, nie $2r^2$.'},
  hint=['$V_{st}=\\tfrac13\\pi R^2h$, $V_w=\\pi r^2h$.', '$R=2r$, więc $R^2=4r^2$.'],
  rozwiazanie='$\\dfrac{\\tfrac13\\pi(2r)^2h}{\\pi r^2h}=\\dfrac{4}{3}$.')

t('24', 'wybor', 1, 'III', 'XI.2', 'Wszystkich liczb naturalnych trzycyfrowych nieparzystych, w których zapisie dziesiętnym występują tylko cyfry $0,1,2,3,4,5,6$ (np.: $321$, $555$), jest',
  opcje={'A': '$6\\cdot7\\cdot3$', 'B': '$6\\cdot7\\cdot7$', 'C': '$7\\cdot7\\cdot3$', 'D': '$7\\cdot7\\cdot7$'}, poprawna='A',
  bledy={'B': 'Ostatnia cyfra liczby nieparzystej: tylko $1,3,5$.', 'C': 'Pierwsza cyfra nie może być zerem: $6$ możliwości.', 'D': 'Pierwsza cyfra nie może być zerem, a ostatnia musi być nieparzysta.'},
  hint=['Rozważ kolejno: setki, dziesiątki, jedności.', 'Setki: bez zera ($6$), dziesiątki: dowolna ($7$), jedności: nieparzysta ($3$).'],
  rozwiazanie='Setki: $6$ możliwości (bez $0$), dziesiątki: $7$, jedności: $1,3,5$ – $3$. Razem $6\\cdot7\\cdot3$.')

t('25', 'wybor', 1, 'II', 'XII.2', 'Średnia arytmetyczna trzech liczb: $a,b,c$, jest równa $2$. Średnia arytmetyczna czterech liczb: $d,e,f,g$, jest równa $5{,}5$.\n\nŚrednia arytmetyczna siedmiu liczb: $a,b,c,d,e,f,g$, jest równa',
  opcje={'A': '$3{,}5$', 'B': '$3{,}75$', 'C': '$4$', 'D': '$4{,}25$'}, poprawna='C',
  bledy={'B': 'Nie wolno uśredniać średnich, gdy grupy mają różną liczebność.', 'A': 'Suma liczb: $3\\cdot2+4\\cdot5{,}5=28$.', 'D': 'Suma liczb: $3\\cdot2+4\\cdot5{,}5=28$, podziel przez $7$.'},
  hint=['Z średniej odtwórz sumę: suma $=$ średnia $\\cdot$ liczba liczb.', '$a+b+c=6$, $d+e+f+g=22$.'],
  rozwiazanie='$\\dfrac{6+22}{7}=\\dfrac{28}{7}=4$.')

t('26', 'otwarte', 2, 'I', 'III.4', '**Rozwiąż nierówność**\n$$3x^2+4x\\ge6x+8$$',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $x\\in\\left(-\\infty,-\\tfrac43\\right\\rangle\\cup\\langle2,+\\infty)$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie pierwiastków trójmianu $3x^2-2x-8$: $x_1=-\\tfrac43$, $x_2=2$.'}],
  hint=['Przenieś wszystko na lewą stronę: $3x^2-2x-8\\ge0$.', '$\\Delta=4+96=100$.'],
  rozwiazanie='$3x^2-2x-8\\ge0$, $\\Delta=100$, $x_1=\\tfrac{2-10}{6}=-\\tfrac43$, $x_2=\\tfrac{2+10}{6}=2$. Ramiona w górę: $x\\in\\left(-\\infty,-\\tfrac43\\right\\rangle\\cup\\langle2,+\\infty)$.')

t('27', 'otwarte', 2, 'IV', 'II.1 II.2', '**Wykaż, że dla każdej liczby rzeczywistej $a$ i dla każdej liczby rzeczywistej $b$ prawdziwa jest nierówność**\n$$a(a-b)\\ge b(a-3b)$$',
  schemat=[{'pkt': 2, 'kryterium': 'Przekształcenie do postaci $(a-b)^2+2b^2\\ge0$ i uzasadnienie (suma liczb nieujemnych) – lub równoważne rozumowanie z wyróżnikiem.'},
           {'pkt': 1, 'kryterium': 'Przekształcenie do postaci $(a-b)^2+2b^2\\ge0$ (bez uzasadnienia) albo obliczenie $\\Delta=-8b^2$ dla trójmianu zmiennej $a$.'}],
  hint=['Przenieś wszystko na lewą stronę i uporządkuj: $a^2-2ab+3b^2\\ge0$.', 'Rozbij $3b^2=b^2+2b^2$ i rozpoznaj kwadrat różnicy.'],
  rozwiazanie='$a^2-ab\\ge ab-3b^2\\Leftrightarrow a^2-2ab+b^2+2b^2\\ge0\\Leftrightarrow(a-b)^2+2b^2\\ge0$. Obie składowe są nieujemne, więc nierówność zachodzi dla wszystkich $a,b$.')

t('28', 'otwarte', 2, 'II', 'IV.2 I.8', 'Na przedstawienie w pewnym teatrze sprzedawano bilety: normalny – $35$ zł, ulgowy – $25$ zł. Na to przedstawienie sprzedano łącznie $200$ biletów. Po opłaceniu kosztów związanych z organizacją przedstawienia w wysokości $25\\%$ wpływów ze sprzedaży biletów organizatorom pozostało $4665$ zł.\n\n**Oblicz liczbę biletów ulgowych sprzedanych na to przedstawienie.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $78$ biletów ulgowych.'},
           {'pkt': 1, 'kryterium': 'Układ równań, np. $x+y=200$ i $0{,}75(35x+25y)=4665$, albo równoważne równanie z jedną niewiadomą.'}],
  hint=['Po odjęciu $25\\%$ kosztów zostało $75\\%$ wpływów: wpływy $=\\tfrac{4665}{0{,}75}$.', 'Oznacz liczbę biletów ulgowych przez $y$: $35(200-y)+25y=6220$.'],
  rozwiazanie='Wpływy: $\\tfrac{4665}{0{,}75}=6220$ zł. $35(200-y)+25y=6220\\Rightarrow7000-10y=6220\\Rightarrow y=78$.')

t('29', 'otwarte', 2, 'IV', 'VIII.11 VII.3', 'Dany jest trójkąt $KLM$, w którym $|KM|=a$ oraz $|LM|=b$. Dwusieczna kąta $LMK$ przecina bok $KL$ w punkcie $N$ (zobacz rysunek).\n\n**Wykaż, że stosunek pola trójkąta $KNM$ do pola trójkąta $NLM$ jest równy $\\dfrac ab$.**', rysunek=fig29(),
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 1, 'kryterium': 'Zapisanie pól obu trójkątów wzorem $P=\\tfrac12\\cdot a\\cdot|MN|\\sin\\alpha$ i $P=\\tfrac12\\cdot b\\cdot|MN|\\sin\\alpha$ albo uzasadnienie równości wysokości poprowadzonych z $N$.'}],
  hint=['Oznacz połowę kąta $LMK$ przez $\\alpha$ – oba trójkąty mają przy $M$ kąt $\\alpha$.', 'Użyj wzoru $P=\\tfrac12xy\\sin\\alpha$ ze wspólnym bokiem $MN$.'],
  rozwiazanie='$P_{KNM}=\\tfrac12\\cdot a\\cdot|MN|\\cdot\\sin\\alpha$, $P_{NLM}=\\tfrac12\\cdot b\\cdot|MN|\\cdot\\sin\\alpha$, więc $\\dfrac{P_{KNM}}{P_{NLM}}=\\dfrac ab$.')

t('30', 'otwarte', 2, 'III', 'X.2 X.5', 'Dany jest ostrosłup prawidłowy czworokątny, w którym przekątna podstawy ma długość $8\\sqrt3$. Krawędź boczna tego ostrosłupa jest nachylona do płaszczyzny podstawy pod kątem $30^\\circ$.\n\n**Oblicz objętość tego ostrosłupa.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $V=128$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie wysokości $H=4$ albo pola podstawy $P=96$.'}],
  hint=['Kąt krawędzi bocznej z podstawą leży w trójkącie: wysokość, krawędź boczna i połowa przekątnej ($4\\sqrt3$).', 'Pole kwadratu przez przekątną: $P=\\tfrac{d^2}{2}$.'],
  rozwiazanie='$H=4\\sqrt3\\cdot\\operatorname{tg}30^\\circ=4$, $P=\\tfrac{(8\\sqrt3)^2}{2}=96$, $V=\\tfrac13\\cdot96\\cdot4=128$.')

t('31', 'otwarte', 2, 'II', 'XII.1 XI.2', 'Dane są dwa zbiory cyfr: $X=\\{1,3,5,7,9\\}$ oraz $Y=\\{0,2,4,6,8\\}$. Losujemy jedną cyfrę ze zbioru $X$, a następnie losujemy jedną cyfrę ze zbioru $Y$. Następnie zapisujemy liczbę dwucyfrową w ten sposób, że cyfra wylosowana ze zbioru $X$ jest cyfrą dziesiątek, a cyfra wylosowana ze zbioru $Y$ jest cyfrą jedności tej liczby dwucyfrowej.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że otrzymana w ten sposób liczba dwucyfrowa będzie podzielna przez $6$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $P(A)=\\tfrac{9}{25}$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $|\\Omega|=25$ albo wypisanie wszystkich $9$ zdarzeń sprzyjających.'}],
  hint=['Każda otrzymana liczba jest parzysta – wystarczy sprawdzić podzielność przez $3$.', 'Suma cyfr podzielna przez $3$: np. $12$, $18$, $30$, $36$, …'],
  rozwiazanie='$|\\Omega|=5\\cdot5=25$. Liczby są parzyste, więc wystarczy podzielność przez $3$: $12,18,30,36,54,72,78,90,96$ – $|A|=9$. $P(A)=\\tfrac{9}{25}$.')

t('32', 'otwarte', 4, 'III', 'V.8 V.9 V.12', 'W układzie współrzędnych $(x,y)$ wykresem funkcji kwadratowej $f$ jest parabola o wierzchołku w punkcie $W=(3,-2)$. Funkcja kwadratowa $g$ jest określona za pomocą funkcji $f$ wzorem $g(x)=f(x+1)$. Jednym z miejsc zerowych funkcji $g$ jest liczba $0$.\n\n**Wyznacz wzór funkcji $f$ w postaci ogólnej.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $f(x)=\\tfrac12x^2-3x+\\tfrac52$.'},
           {'pkt': 3, 'kryterium': 'Spełnienie kryterium za 2 pkt i obliczenie jednego ze współczynników: $a=\\tfrac12$ lub $b=-3$, lub $c=\\tfrac52$.'},
           {'pkt': 2, 'kryterium': 'Zapis $f(x)=a(x-3)^2-2$ oraz stwierdzenie, że $1$ jest miejscem zerowym $f$ (lub postać $f(x)=a(x-1)(x-5)$).'},
           {'pkt': 1, 'kryterium': 'Zapis $f(x)=a(x-3)^2-2$ albo stwierdzenie, że $f(1)=0$.'}],
  hint=['$g(x)=f(x+1)$, więc $g(0)=f(1)$ – liczba $1$ jest miejscem zerowym $f$.', 'Postać kanoniczna: $f(x)=a(x-3)^2-2$; podstaw $f(1)=0$.'],
  rozwiazanie='$f(x)=a(x-3)^2-2$. $g(0)=f(1)=4a-2=0\\Rightarrow a=\\tfrac12$. $f(x)=\\tfrac12(x-3)^2-2=\\tfrac12x^2-3x+\\tfrac52$.')

t('33', 'otwarte', 4, 'III', 'VI.1 VI.5 VI.7', 'Ciąg arytmetyczny $(a_n)$ jest określony wzorem $a_n=3n+5$ dla każdej liczby naturalnej $n\\ge1$. Trzywyrazowy ciąg $(a_1,a_9,a_k)$ jest geometryczny.\n\n**Oblicz $k$ oraz sumę $S_k$ początkowych $k$ wyrazów ciągu arytmetycznego $(a_n)$.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawne wyniki: $k=41$, $S_k=2788$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie $k=41$ albo sumy $S_k=2788$.'},
           {'pkt': 2, 'kryterium': 'Wyznaczenie wyrazów $(8,32,128)$ albo równanie $32^2=8(3k+5)$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $a_1=8$, $a_9=32$ albo zapis $a_9^2=a_1\\cdot a_k$.'}],
  hint=['$a_1=8$, $a_9=32$; w ciągu geometrycznym $a_9^2=a_1\\cdot a_k$.', '$1024=8(3k+5)$; potem $S_k=\\tfrac{a_1+a_k}{2}\\cdot k$.'],
  rozwiazanie='$a_1=8$, $a_9=32$, $a_k=3k+5$. $32^2=8(3k+5)\\Rightarrow128=3k+5\\Rightarrow k=41$. $a_{41}=128$, $S_{41}=\\tfrac{8+128}{2}\\cdot41=2788$.')

t('34', 'otwarte', 5, 'IV', 'IX.3 IX.2', 'W układzie współrzędnych $(x,y)$ punkty $A=(-4,-2)$ i $B=(-2,10)$ są wierzchołkami trójkąta równoramiennego $ABC$, w którym $|AC|=|BC|$. Wierzchołek $C$ leży na osi $Ox$ układu współrzędnych.\n\n**Oblicz współrzędne wierzchołka $C$ oraz pole trójkąta $ABC$.**',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawne wyniki: $C=(21,0)$, $P_{ABC}=148$.'},
           {'pkt': 4, 'kryterium': 'Obliczenie $C=(21,0)$ oraz $|AB|=2\\sqrt{37}$ (lub wysokości $|CM|=4\\sqrt{37}$, gdzie $M$ – środek $AB$).'},
           {'pkt': 3, 'kryterium': 'Obliczenie współrzędnych $C=(21,0)$.'},
           {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą, np. $(x+4)^2+4=(x+2)^2+100$, albo równanie symetralnej odcinka $AB$.'},
           {'pkt': 1, 'kryterium': 'Zapis $C=(x,0)$ i wyrażenie $|AC|$ lub $|BC|$ albo wyznaczenie środka $M=(-3,4)$ odcinka $AB$.'}],
  hint=['$C=(x,0)$; z $|AC|=|BC|$ ułóż równanie (kwadraty odległości).', 'Pole: $\\tfrac12|AB|\\cdot|CM|$, gdzie $M$ – środek $AB$, albo wzór z wyznacznikiem.'],
  rozwiazanie='$(x+4)^2+4=(x+2)^2+100\\Rightarrow4x=84\\Rightarrow C=(21,0)$. $M=(-3,4)$, $|AB|=\\sqrt{4+144}=2\\sqrt{37}$, $|CM|=\\sqrt{576+16}=4\\sqrt{37}$. $P=\\tfrac12\\cdot2\\sqrt{37}\\cdot4\\sqrt{37}=148$.')

A.zapisz()
