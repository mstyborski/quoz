#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza CKE PP czerwiec 2024 → dopisywane do PP-2024-06.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from fractions import Fraction as Fr
from itertools import product
from statistics import median
from wspolne import Blizniaki, luka, WYB, PF
from rysunki import Svg, Graph, bar_chart

A = Blizniaki('PP-2024-06', 'matura PP, czerwiec 2024', dop='matury PP, czerwiec 2024')
tw = A.tw
KSIAZKI = [1, 3, 5, 6, 3, 2]


# ---------- rysunki ----------
def fig11(d=0, n='f'):
    g = Graph(-5, 7, -5, 4, u=22); P = [(-4, -1 - d), (0, 3 - d), (6, -d)]
    g.seg(P[0], P[1]); g.seg(P[1], P[2]); g.pt(P[0]); g.pt(P[2]); g.text(g.P(3.9, .5 if d else 2.4), f'y = {n}(x)')
    return g.svg()


def fig15(a, p, q):
    g = Graph(-5, 5, -5, 5, u=15, size=10); g.fn(lambda x: a * (x - p) ** 2 + q, p - 3, p + 3)
    return g.svg()


def fig20():
    s = Svg(285, 155); k = 32; P = lambda x, y: (32 + x * k, 128 - y * k); h = 2 * 3 ** .5
    A_, B, C, D = P(0, 0), P(7, 0), P(5, h), P(0, h)
    s.poly([A_, B, C, D])
    for c, sy in ((A_, -1), (D, 1)): s.poly([(c[0] + 9, c[1]), (c[0] + 9, c[1] + sy * 9), (c[0], c[1] + sy * 9)], close=False, w=1)
    for p, n, dx, dy, it in ((A_, 'A', -10, 7, 1), (B, 'B', 10, 7, 1), (C, 'C', 9, -2, 1), (D, 'D', -10, 0, 1), (P(3.5, 0), '7', 0, 17, 0), (P(2.5, h), '5', 0, -5, 0), (P(0, h / 2), '2√3', -17, 5, 0)):
        s.text((p[0] + dx, p[1] + dy), n, italic=bool(it))
    return s.svg()


def fig21():
    s = Svg(200, 200); S, r = (100, 98), 78
    P = lambda a: (S[0] + r * math.cos(math.radians(a)), S[1] - r * math.sin(math.radians(a)))
    A_, B, C = P(215), P(295), P(80)
    s.circle(S, r); s.angle(C, A_, B, r=30); s.poly([A_, C, B], close=False); s.dot(S, r=2.2)
    for p, n, dx, dy in ((A_, 'A', -10, 10), (B, 'B', 7, 15), (C, 'C', 3, -7), (S, 'S', -8, -5)): s.text((p[0] + dx, p[1] + dy), n)
    return s.svg()


def fig27():
    s = Svg(200, 235); w, h, dx, dy = 102, 146, 34, 34
    A_ = (28, 212); B = (A_[0] + w, 212); C = (B[0] + dx, 212 - dy); D = (A_[0] + dx, 212 - dy)
    E, F, G, H = ((p[0], p[1] - h) for p in (A_, B, C, D))
    s.angle(B, D, H, r=30, label='α', lr=20)
    s.poly([A_, B, F, E]); s.poly([B, C, G, F]); s.poly([E, F, G, H])
    for u, v in ((A_, D), (D, C), (D, H)): s.line(u, v, dash=True)
    s.line(B, D); s.line(B, H); s.text(((A_[0] + B[0]) / 2, 228), '6', italic=False); s.text((B[0] + dx / 2 + 8, 212 - dy / 2 + 9), '6', italic=False)
    return s.svg()


# ---------- zadania ----------
tw('1', 1, WYB + '\n\nLiczba $3^{-2}\\cdot27^{\\frac43}$ jest równa',
   opcje={'A': '$(-729)$', 'B': '$3$', 'C': '$9$', 'D': '$729$'}, poprawna='C',
   bledy={'A': 'Ujemny wykładnik oznacza odwrotność: $3^{-2}=\\frac19$, a nie $-9$.', 'B': '$27^{\\frac43}=\\left(3^3\\right)^{\\frac43}=3^4$, a nie $3^3$.', 'D': 'Wykładnik potęgi $3^{-2}$ jest ujemny, więc $-2+4=2$, a nie $6$.'},
   hint=['Jaką potęgą trójki jest liczba $27$?', 'Zapisz obie liczby jako potęgi trójki i dodaj wykładniki.'],
   rozwiazanie='$27^{\\frac43}=\\left(3^3\\right)^{\\frac43}=3^4$, więc $3^{-2}\\cdot3^4=3^2=9$.')

tw('2', 1, WYB + '\n\nLiczba $\\log_2\\left(\\dfrac53\\right)+\\log_2\\left(\\dfrac3{40}\\right)$ jest równa',
   opcje={'A': '$(-3)$', 'B': '$\\dfrac18$', 'C': '$\\log_2\\dfrac{209}{120}$', 'D': '$\\log_2\\dfrac8{43}$'}, poprawna='A',
   bledy={'B': 'To iloczyn $\\frac53\\cdot\\frac3{40}$. Trzeba jeszcze obliczyć jego logarytm: $\\log_2\\frac18$.', 'C': 'Suma logarytmów jest logarytmem iloczynu, a nie sumy liczb.', 'D': 'Suma logarytmów jest logarytmem iloczynu. Ponadto ułamków nie dodaje się przez dodanie liczników i mianowników.'},
   hint=['Zapisz sumę jako jeden logarytm.', 'Do jakiej potęgi trzeba podnieść $2$, aby otrzymać $\\frac18$?'],
   rozwiazanie='$\\log_2\\left(\\frac53\\cdot\\frac3{40}\\right)=\\log_2\\frac18=-3$.')

tw('3', 1, WYB + '\n\nLiczba $(3\\sqrt6-\\sqrt2)^2$ jest równa',
   opcje={'A': '$20-12\\sqrt3$', 'B': '$56-12\\sqrt3$', 'C': '$52$', 'D': '$56-6\\sqrt3$'}, poprawna='B',
   bledy={'A': '$(3\\sqrt6)^2=9\\cdot6=54$. Do kwadratu podnosimy też trójkę. Liczba $20-12\\sqrt3$ jest zresztą ujemna, więc nie może być kwadratem.', 'C': 'To różnica kwadratów $54-2$. Kwadrat różnicy zawiera jeszcze podwojony iloczyn, a $(\\sqrt2)^2$ dodajemy.', 'D': 'Podwojony iloczyn to $2\\cdot3\\sqrt6\\cdot\\sqrt2=6\\sqrt{12}$, a $\\sqrt{12}=2\\sqrt3$.'},
   hint=['Skorzystaj ze wzoru $(a-b)^2=a^2-2ab+b^2$.', 'Iloczyn $\\sqrt6\\cdot\\sqrt2$ zapisz w postaci $k\\sqrt3$.'],
   rozwiazanie='$(3\\sqrt6)^2-2\\cdot3\\sqrt6\\cdot\\sqrt2+(\\sqrt2)^2=54-6\\sqrt{12}+2=56-12\\sqrt3$.')

tw('4', 1, 'Klientka wpłaciła do banku na czteroletnią lokatę kwotę w wysokości $K_0$ zł. Po każdym rocznym okresie oszczędzania bank dolicza odsetki w wysokości $5\\%$ od kwoty bieżącego kapitału znajdującego się na lokacie – zgodnie z procentem składanym.\n\n' + WYB + '\n\nPo czterech latach oszczędzania w tym banku kwota na lokacie (bez uwzględniania podatków) jest równa',
   opcje={'A': '$K_0\\cdot1{,}2$', 'B': '$K_0\\cdot(1{,}025)^8$', 'C': '$K_0\\cdot(1{,}0125)^4$', 'D': '$K_0\\cdot(1{,}05)^4$'}, poprawna='D',
   bledy={'A': 'To $K_0(1+4\\cdot0{,}05)$, czyli odsetki liczone tylko od kwoty początkowej. W procencie składanym liczy się je od bieżącego kapitału.', 'B': 'Taki wzór opisuje odsetki po $2{,}5\\%$ doliczane co pół roku. Tutaj bank dolicza je raz w roku.', 'C': 'Odsetki $5\\%$ są doliczane co roku. Nie dzieli się ich na cztery lata.'},
   hint=['Przez jaką liczbę trzeba pomnożyć kwotę, aby powiększyć ją o $5\\%$?', 'Takie mnożenie powtarza się po każdym roku oszczędzania.'],
   rozwiazanie='Po każdym roku kwota jest mnożona przez $1{,}05$. Po czterech latach: $K_0\\cdot(1{,}05)^4$.')

tw('5', 2, '**Wykaż, że dla każdej liczby naturalnej $n\\ge1$ liczba $4n^3-4n$ jest podzielna przez $24$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Postać $4n(n-1)(n+1)$ oraz zapisanie, że wśród trzech kolejnych liczb całkowitych $n-1$, $n$, $n+1$ co najmniej jedna jest podzielna przez $2$ i dokładnie jedna jest podzielna przez $3$.'},
            {'pkt': 1, 'kryterium': 'Przekształcenie wyrażenia do postaci $4n(n-1)(n+1)$.'}],
   uwagi=['Sprawdzenie tezy tylko dla wybranych wartości $n$: $0$ pkt.'], odpowiedz='dowód',
   hint=['Wyłącz wspólny czynnik przed nawias. W nawiasie zostanie różnica kwadratów.', 'Jak położone są na osi liczbowej liczby $n-1$, $n$ i $n+1$? Zbadaj podzielność ich iloczynu przez $6$.'],
   rozwiazanie='$4n^3-4n=4n(n^2-1)=4(n-1)n(n+1)$. Wśród trzech kolejnych liczb całkowitych co najmniej jedna jest parzysta i dokładnie jedna dzieli się przez $3$, więc ich iloczyn dzieli się przez $6$. Zatem liczba $4(n-1)n(n+1)$ dzieli się przez $4\\cdot6=24$.')

tw('6', 1, WYB + '\n\nLiczba wszystkich całkowitych dodatnich rozwiązań nierówności\n$$\\frac{2x-7}{15}\\lt\\frac13$$\njest równa',
   opcje={'A': '$3$', 'B': '$5$', 'C': '$6$', 'D': '$10$'}, poprawna='B',
   bledy={'A': 'Liczby $4$ i $5$ też są rozwiązaniami. Dla $x=5$ lewa strona jest równa $\\frac3{15}=\\frac15$, a to mniej niż $\\frac13$.', 'C': 'Nierówność jest ostra, więc $x=6$ jej nie spełnia. Liczba $0$ także nie jest liczona, bo nie jest dodatnia.', 'D': 'Sprawdź przekształcenia: po pomnożeniu przez $15$ po prawej stronie jest $5$, a nie $15$.'},
   hint=['Usuń mianowniki: pomnóż obie strony przez $15$.', 'Rozwiąż nierówność $2x-7\\lt5$ i wypisz pasujące liczby całkowite dodatnie.'],
   rozwiazanie='$2x-7\\lt5$, $2x\\lt12$, $x\\lt6$. Dodatnie liczby całkowite mniejsze od $6$ to $1,2,3,4,5$.')

tw('7', 1, WYB + '\n\nUkład równań $\\begin{cases}3x-y=2\\\\ -6x+2y=4\\end{cases}$',
   opcje={'A': 'nie ma rozwiązań.', 'B': 'ma dokładnie jedno rozwiązanie.', 'C': 'ma dokładnie dwa rozwiązania.', 'D': 'ma nieskończenie wiele rozwiązań.'}, poprawna='A',
   bledy={'B': 'Współczynniki przy $x$ i $y$ są proporcjonalne, więc proste są równoległe i nie przecinają się w jednym punkcie.', 'C': 'Dwie proste nie mogą mieć dokładnie dwóch punktów wspólnych.', 'D': 'Po pomnożeniu pierwszego równania przez $-2$ prawa strona jest równa $-4$, a w drugim równaniu stoi $4$. To nie jest ta sama prosta.'},
   hint=['Pomnóż pierwsze równanie tak, aby lewe strony obu równań były jednakowe.', 'Porównaj prawe strony. Czy jedno wyrażenie może być równe dwóm różnym liczbom?'],
   rozwiazanie='Pierwsze równanie pomnożone przez $-2$ to $-6x+2y=-4$. Drugie mówi, że $-6x+2y=4$. Równania są sprzeczne, więc układ nie ma rozwiązań.')

tw('8', 1, WYB + '\n\nDla każdej liczby rzeczywistej $x$ różnej od: $(-2)$, $0$ i $2$, wartość wyrażenia $\\dfrac{3x^2}{x^2-4}\\cdot\\dfrac{x-2}x$ jest równa wartości wyrażenia',
   opcje={'A': '$3x-6$', 'B': '$\\dfrac{3x}{x^2-4}$', 'C': '$\\dfrac{3x}{x+2}$', 'D': '$\\dfrac{3x^3-2}{x^3-4}$'}, poprawna='C',
   bledy={'A': 'W mianowniku zostaje czynnik $x+2$, a czynnik $x-2$ z licznika się skraca.', 'B': 'Czynnik $x-2$ z licznika skraca się z takim samym czynnikiem w mianowniku $x^2-4=(x-2)(x+2)$.', 'D': 'Przy mnożeniu różnicy przez liczbę trzeba pomnożyć oba jej składniki: $(x^2-4)\\cdot x=x^3-4x$.'},
   hint=['Zapisz mianownik $x^2-4$ jako iloczyn dwóch czynników.', 'Które czynniki powtarzają się w liczniku i w mianowniku?'],
   rozwiazanie='$\\frac{3x^2}{(x-2)(x+2)}\\cdot\\frac{x-2}x=\\frac{3x}{x+2}$.')

tw('9', 1, 'Wielomian $W(x)=ax^3+bx^2+cx+d$ jest iloczynem wielomianów $F(x)=(3-2x)^2$ oraz $G(x)=x-4$.\n\n**Uzupełnij zdanie. Wpisz odpowiednią liczbę.**\n\nSuma $a+b+c+d$ współczynników wielomianu $W$ jest równa … .',
   luki=[luka('$a+b+c+d=$', '-3')],
   bledy_luk={'1': {'3': 'Sprawdź znak: dla $x=1$ mamy $G(1)=1-4=-3$, a $F(1)=1$.', '-36': 'To wyraz wolny $d=W(0)$. Sumę współczynników otrzymasz dla $x=1$.', '4': 'To współczynnik $a$. Dodaj do niego pozostałe współczynniki.', '-75': 'Dla $x=1$ mamy $3-2=1$, a nie $3+2$.'}},
   hint=['Dla jakiej liczby $x$ wartość $W(x)$ jest równa sumie współczynników?', 'Oblicz $F(1)$ oraz $G(1)$. Wykonywanie mnożenia wielomianów nie jest potrzebne.'],
   rozwiazanie='$a+b+c+d=W(1)=F(1)\\cdot G(1)=(3-2)^2\\cdot(1-4)=1\\cdot(-3)=-3$.')

tw('10', 3, '**Rozwiąż równanie**\n$$9x^3+18x^2-x-2=0.$$\n**Zapisz obliczenia.**',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-2$, $-\\frac13$, $\\frac13$.'},
            {'pkt': 2, 'kryterium': 'Rozkład $(x+2)(9x^2-1)=0$ (albo dwa równania) i rozwiązanie jednego z równań, albo rozkład na czynniki liniowe, albo znalezienie pierwiastka i poprawne podzielenie wielomianu przez dwumian.'},
            {'pkt': 1, 'kryterium': 'Rozkład $(x+2)(9x^2-1)$ albo równania $x+2=0$, $9x^2-1=0$, albo postać $9x^2(x+2)-(x+2)=0$ z rozwiązaniem $x=-2$, albo jedno rozwiązanie wraz ze sprawdzeniem.'}],
   uwagi=['Same trzy poprawne rozwiązania bez obliczeń: $1$ pkt.', 'Rozwiązania zapisane jak dla nierówności, w postaci przedziałów: $2$ pkt.'],
   odpowiedz='$x=-2$, $x=-\\frac13$, $x=\\frac13$',
   hint=['Połącz wyrazy w dwie pary i z pierwszej wyłącz $9x^2$ przed nawias.', 'Z drugiej pary wyłącz $-1$. Oba nawiasy powinny być jednakowe.'],
   rozwiazanie='$9x^2(x+2)-(x+2)=0$, $(x+2)(9x^2-1)=0$. Stąd $x=-2$ lub $x^2=\\frac19$, czyli $x=-\\frac13$ lub $x=\\frac13$.')

tw('11.1', 1, 'Na rysunku, w kartezjańskim układzie współrzędnych $(x,y)$, przedstawiono wykres funkcji $f$. Każdy z punktów przecięcia wykresu funkcji $f$ z prostą o równaniu $y=1$ ma obie współrzędne całkowite.\n\n**Uzupełnij zdanie. Wpisz odpowiedni przedział.**\n\nZbiorem wszystkich rozwiązań nierówności $f(x)\\ge1$ jest przedział … .', rysunek=fig11(),
   luki=[luka('Przedział:', '[-2,4]', '[-2,4]', '<-2,4>')],
   bledy_luk={'1': {'(-2,4)': 'Nierówność jest nieostra, a $f(-2)=f(4)=1$, więc końce należą do zbioru rozwiązań.', '[1,3]': 'To przedział wartości na osi $Oy$. Rozwiązaniami są argumenty, które odczytujemy na osi $Ox$.', '[-4,6]': 'To dziedzina funkcji. Wybierz te argumenty, dla których wykres leży nie niżej niż prosta $y=1$.'}},
   hint=['Narysuj prostą $y=1$. Która część wykresu leży na niej lub powyżej?', 'Dla jakich argumentów wykres przecina tę prostą?'],
   rozwiazanie='Prosta $y=1$ przecina wykres w punktach $(-2,1)$ i $(4,1)$. Między nimi wykres leży powyżej prostej, więc zbiorem rozwiązań jest $[-2,4]$.')

tw('11.2', 1, 'Na rysunku 1. przedstawiono wykres funkcji $f$, a na rysunku 2. wykres funkcji $g$, powstałej w wyniku przesunięcia równoległego wykresu funkcji $f$ wzdłuż osi $Oy$ o $3$ jednostki w dół.\n\n**Dokończ zdanie. Wybierz odpowiedź A, B albo C oraz odpowiedź 1. albo 2.**\n\nFunkcje $f$ i $g$ są powiązane zależnością\n\n**A.** $g(x)=f(x+3)$\n\n**B.** $g(x)=f(x-3)$\n\n**C.** $g(x)=f(x)-3$\n\noraz mają takie same\n\n**1.** dziedziny.\n\n**2.** zbiory wartości.', rysunek=fig11() + fig11(3, 'g'),
   luki=[luka('Litera (A, B albo C):', 'C', 'C', 'c'), luka('Numer (1 albo 2):', '1', '1', '1.')],
   schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: C1.'}],
   bledy_luk={'1': {'A': 'Wykres funkcji $f(x+3)$ jest przesunięty o $3$ jednostki w lewo.', 'B': 'Wykres funkcji $f(x-3)$ jest przesunięty o $3$ jednostki w prawo.'},
              '2': {'2': 'Zbiorem wartości funkcji $f$ jest $[-1,3]$, a zbiorem wartości funkcji $g$ jest $[-4,0]$.'}},
   hint=['Porównaj wartości obu funkcji dla tego samego argumentu, na przykład dla $x=0$.', 'Przesunięcie w dół zmienia wartości. Czy zmienia argumenty?'],
   rozwiazanie='Każda wartość funkcji $g$ jest o $3$ mniejsza od wartości funkcji $f$ dla tego samego argumentu, np. $g(0)=0=f(0)-3$. Zatem $g(x)=f(x)-3$. Obie funkcje mają dziedzinę $[-4,6]$, a ich zbiory wartości są różne: $[-1,3]$ i $[-4,0]$. Odpowiedź C1.')

tw('12', 1, PF, wstep='Funkcja $y=f(x)$ jest określona za pomocą tabeli.\n\n| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |\n|---|---|---|---|---|---|\n| $y$ | $3$ | $0$ | $-1$ | $0$ | $3$ |',
   stwierdzenia=['Funkcja $f$ ma dokładnie jedno miejsce zerowe.', 'W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $f$ jest symetryczny względem osi $Oy$.'], poprawna='FP',
   bledy_pf={'1': 'Miejsce zerowe to argument, dla którego wartość jest równa $0$. W tabeli są dwa takie argumenty: $-1$ oraz $1$.', '2': 'Dla liczb przeciwnych wartości są równe: $f(-2)=f(2)=3$ oraz $f(-1)=f(1)=0$.'},
   hint=['Miejsc zerowych szukaj w dolnym wierszu tabeli.', 'Porównaj wartości funkcji dla argumentów $-1$ i $1$, a potem dla $-2$ i $2$.'],
   rozwiazanie='$f(-1)=f(1)=0$, więc są dwa miejsca zerowe (F). $f(-2)=f(2)=3$ oraz $f(-1)=f(1)=0$, więc wykres jest symetryczny względem osi $Oy$ (P).')

tw('13', 1, 'Liczba $(-3)$ jest miejscem zerowym funkcji liniowej $f(x)=(m-1)x+6$.\n\n' + WYB + '\n\nLiczba $m$ jest równa',
   opcje={'A': '$3$', 'B': '$2$', 'C': '$1$', 'D': '$(-1)$'}, poprawna='A',
   bledy={'B': 'Dla $m=2$ mamy $f(x)=x+6$, a miejscem zerowym jest $-6$.', 'C': 'Dla $m=1$ funkcja jest stała, równa $6$, więc nie ma miejsc zerowych.', 'D': 'Dla $m=-1$ mamy $f(x)=-2x+6$, a miejscem zerowym jest $3$. Sprawdź znak przy mnożeniu przez $-3$.'},
   hint=['Podstaw $-3$ w miejsce $x$ i przyrównaj wartość funkcji do zera.', 'Rozwiąż równanie $-3(m-1)+6=0$.'],
   rozwiazanie='$f(-3)=0$: $-3(m-1)+6=0$, $m-1=2$, $m=3$.')

tw('14', 2, 'Parabola, która jest wykresem funkcji kwadratowej $f$, ma z osiami kartezjańskiego układu współrzędnych $(x,y)$ dokładnie dwa punkty wspólne: $M=(0,-12)$ oraz $N=(-2,0)$.\n\n**Wyznacz wzór funkcji kwadratowej $f$. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wzór, np. $f(x)=-3(x+2)^2$ albo $f(x)=-3x^2-12x-12$.'},
            {'pkt': 1, 'kryterium': 'Postać $f(x)=a(x+2)^2$ albo wyraz wolny $c=-12$, albo warunek $b^2-4ac=0$, albo $-\\frac b{2a}=-2$.'}],
   odpowiedz='$f(x)=-3(x+2)^2$',
   hint=['Ile punktów wspólnych ma ta parabola z osią $Ox$? Co z tego wynika dla punktu $N$?', 'Zapisz wzór w postaci kanonicznej z jedną niewiadomą $a$ i wykorzystaj punkt $M$.'],
   rozwiazanie='Jedynym punktem wspólnym z osią $Ox$ jest $N$, więc jest on wierzchołkiem: $f(x)=a(x+2)^2$. $f(0)=4a=-12$, $a=-3$. $f(x)=-3(x+2)^2$.')

W15 = 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=(x-1)^2-4$.'
tw('15.1', 1, 'Na jednym z rysunków A–D przedstawiono, w kartezjańskim układzie współrzędnych $(x,y)$, fragment wykresu funkcji $y=f(x)$.\n\n' + WYB + '\n\nFragment wykresu funkcji $y=f(x)$ przedstawiono na rysunku', wstep=W15,
   opcje={'A': fig15(1, -1, -4), 'B': fig15(-1, 1, 4), 'C': fig15(-1, -1, 4), 'D': fig15(1, 1, -4)}, poprawna='D',
   bledy={'A': 'Wierzchołkiem tej paraboli jest punkt $(-1,-4)$. We wzorze jest $x-1$, więc $p=1$.', 'B': 'Współczynnik przed kwadratem jest dodatni, więc ramiona paraboli są skierowane w górę.', 'C': 'Ramiona paraboli są skierowane w górę, a wierzchołek to $(1,-4)$, a nie $(-1,4)$.'},
   hint=['Jakie współrzędne ma wierzchołek paraboli $y=(x-p)^2+q$?', 'Znak współczynnika przed kwadratem decyduje o kierunku ramion.'],
   rozwiazanie='Wierzchołek to $(1,-4)$, a $a=1\\gt0$, więc ramiona są skierowane w górę. Taki wykres jest na rysunku D.')
tw('15.2', 1, PF, wstep=W15,
   stwierdzenia=['Wykres funkcji $f$ przecina oś $Oy$ kartezjańskiego układu współrzędnych $(x,y)$ w punkcie o współrzędnych $(0,-3)$.', 'Miejsca zerowe funkcji $f$ są równe: $(-3)$ oraz $1$.'], poprawna='PF',
   bledy_pf={'1': '$f(0)=(0-1)^2-4=1-4=-3$.', '2': '$f(1)=0-4=-4$, więc $1$ nie jest miejscem zerowym. Miejsca zerowe to $-1$ oraz $3$.'},
   hint=['Jaką pierwszą współrzędną mają punkty osi $Oy$?', 'Miejsca zerowe można sprawdzić przez podstawienie do wzoru funkcji.'],
   rozwiazanie='$f(0)=1-4=-3$, więc wykres przecina oś $Oy$ w punkcie $(0,-3)$ (P). $f(1)=-4\\ne0$, a miejscami zerowymi są $-1$ i $3$ (F).')

W16 = 'Ciąg $(a_n)$ jest określony wzorem $a_n=3\\cdot(-1)^n+4$ dla każdej liczby naturalnej $n\\ge1$.'
tw('16.1', 1, WYB + '\n\nSuma dwunastu początkowych kolejnych wyrazów tego ciągu jest równa', wstep=W16,
   opcje={'A': '$48$', 'B': '$96$', 'C': '$7$', 'D': '$1$'}, poprawna='A',
   bledy={'B': 'Suma dwóch kolejnych wyrazów jest równa $8$, a takich par jest sześć, nie dwanaście.', 'C': 'To wartość dwunastego wyrazu, a pytanie dotyczy sumy.', 'D': 'To wartość pierwszego wyrazu, a pytanie dotyczy sumy.'},
   hint=['Podstaw do wzoru kolejno $n=1,2,3,4$. Co się powtarza?', 'Ile jest równa suma dwóch sąsiednich wyrazów i ile takich par tworzy dwanaście wyrazów?'],
   rozwiazanie='$a_1=1$, $a_2=7$, $a_3=1$, $a_4=7$ i tak dalej. Dwanaście wyrazów to sześć par o sumie $8$, razem $48$.')
tw('16.2', 1, PF, wstep=W16,
   stwierdzenia=['Ciąg $(a_n)$ nie jest monotoniczny.', 'Ciąg $(a_n)$ jest arytmetyczny.'], poprawna='PF',
   bledy_pf={'1': '$a_1=1$, $a_2=7$, $a_3=1$. Wyrazy najpierw rosną, a potem maleją, więc ciąg nie jest ani rosnący, ani malejący, ani stały.', '2': '$a_2-a_1=6$, a $a_3-a_2=-6$. Różnice są różne.'},
   hint=['Oblicz trzy początkowe wyrazy i opisz, jak się zmieniają.', 'W ciągu arytmetycznym różnica kolejnych wyrazów jest stała. Porównaj $a_2-a_1$ z $a_3-a_2$.'],
   rozwiazanie='Początkowe wyrazy: $1,7,1$. $a_2\\gt a_1$ oraz $a_3\\lt a_2$, więc ciąg nie jest monotoniczny (P). $a_2-a_1=6\\ne-6=a_3-a_2$, więc nie jest arytmetyczny (F).')

tw('17', 1, 'W ciągu arytmetycznym $(a_n)$, określonym dla każdej liczby naturalnej $n\\ge1$, dane są wyrazy: $a_1=20$ oraz $a_2=16$.\n\n' + WYB + '\n\nWyraz $a_{12}$ jest równy',
   opcje={'A': '$(-28)$', 'B': '$(-24)$', 'C': '$(-20)$', 'D': '$64$'}, poprawna='B',
   bledy={'A': 'Tak wychodzi po dodaniu różnicy dwanaście razy. Od $a_1$ do $a_{12}$ jest jedenaście kroków.', 'C': 'To wyraz $a_{11}$. Od $a_1$ do $a_{12}$ jest jedenaście kroków.', 'D': 'Różnica ciągu to $a_2-a_1=-4$, a nie $4$.'},
   hint=['O ile zmienia się wyraz ciągu w jednym kroku?', 'Policz, ile kroków dzieli wyraz pierwszy od dwunastego.'],
   rozwiazanie='$r=16-20=-4$, $a_{12}=20+11\\cdot(-4)=-24$.')

tw('18', 1, 'Trzywyrazowy ciąg $(3,\\ -1,\\ x)$ jest arytmetyczny. Trzywyrazowy ciąg $(3,\\ -1,\\ y)$ jest geometryczny.\n\n' + WYB + '\n\nLiczby $x$ oraz $y$ spełniają warunki',
   opcje={'A': '$x\\gt0$ i $y\\gt0$', 'B': '$x\\gt0$ i $y\\lt0$', 'C': '$x\\lt0$ i $y\\gt0$', 'D': '$x\\lt0$ i $y\\lt0$'}, poprawna='C',
   bledy={'A': 'Różnica ciągu arytmetycznego to $-1-3=-4$, więc $x=-5$.', 'B': 'Znaki są odwrotne. Oblicz różnicę $-1-3$ oraz iloraz $\\frac{-1}3$.', 'D': 'Iloraz ciągu geometrycznego to $-\\frac13$, więc $y=-1\\cdot\\left(-\\frac13\\right)=\\frac13$.'},
   hint=['O ile różni się drugi wyraz od pierwszego? Ile razy?', 'Dodaj różnicę do $-1$, a potem pomnóż $-1$ przez iloraz.'],
   rozwiazanie='$r=-1-3=-4$, więc $x=-5\\lt0$. $q=\\frac{-1}3=-\\frac13$, więc $y=\\frac13\\gt0$.')

tw('19', 1, WYB + '\n\nLiczba $3-\\sin^235^\\circ$ jest równa',
   opcje={'A': '$2-\\cos^235^\\circ$', 'B': '$2+\\cos^235^\\circ$', 'C': '$\\cos^235^\\circ$', 'D': '$2$'}, poprawna='B',
   bledy={'A': 'Po odjęciu $1-\\cos^235^\\circ$ przed cosinusem pojawia się plus.', 'C': '$\\cos^235^\\circ=1-\\sin^235^\\circ$. W zadaniu od $3$ odejmujemy kwadrat sinusa.', 'D': 'Równość $3-\\sin^2\\alpha=2$ zachodziłaby tylko dla $\\sin^2\\alpha=1$.'},
   hint=['Zapisz $\\sin^235^\\circ$ za pomocą cosinusa tego samego kąta.', 'Odejmujesz całe wyrażenie $1-\\cos^235^\\circ$, więc wstaw nawias.'],
   rozwiazanie='$3-\\sin^235^\\circ=3-(1-\\cos^235^\\circ)=2+\\cos^235^\\circ$.')

tw('20', 1, 'Podstawy trapezu prostokątnego $ABCD$ mają długości: $|AB|=7$ oraz $|CD|=5$. Wysokość $AD$ tego trapezu ma długość $2\\sqrt3$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta ostrego $ABC$ jest równa', rysunek=fig20(),
   opcje={'A': '$30^\\circ$', 'B': '$45^\\circ$', 'C': '$60^\\circ$', 'D': '$75^\\circ$'}, poprawna='C',
   bledy={'A': 'Tangens kąta $30^\\circ$ jest równy $\\frac{\\sqrt3}3$. Tutaj naprzeciw kąta leży $2\\sqrt3$, a przy nim $2$.', 'B': 'Kąt miałby $45^\\circ$, gdyby przyprostokątne $2\\sqrt3$ i $2$ były równe.', 'D': 'Tangens szukanego kąta jest równy $\\sqrt3$. Odszukaj tę wartość w tabeli.'},
   hint=['Z wierzchołka $C$ poprowadź odcinek prostopadły do podstawy $AB$.', 'Jakie przyprostokątne ma odcięty trójkąt? Oblicz tangens kąta przy wierzchołku $B$.'],
   rozwiazanie='Wysokość z wierzchołka $C$ odcina trójkąt prostokątny o przyprostokątnych $2\\sqrt3$ i $7-5=2$. $\\operatorname{tg}|\\sphericalangle ABC|=\\frac{2\\sqrt3}2=\\sqrt3$, więc kąt ma $60^\\circ$.')

tw('21', 1, 'Punkty $A$, $B$ oraz $C$ leżą na okręgu o środku w punkcie $S$. Długość łuku $AB$, na którym jest oparty kąt wpisany $ACB$, jest równa $\\dfrac29$ długości okręgu (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta ostrego $ACB$ jest równa', rysunek=fig21(),
   opcje={'A': '$20^\\circ$', 'B': '$40^\\circ$', 'C': '$45^\\circ$', 'D': '$80^\\circ$'}, poprawna='B',
   bledy={'A': 'Kąt środkowy ma $\\frac29\\cdot360^\\circ=80^\\circ$, a kąt wpisany to jego połowa, nie czwarta część.', 'C': 'Tak byłoby dla łuku równego $\\frac14$ długości okręgu.', 'D': 'To miara kąta środkowego $ASB$. Kąt wpisany jest dwa razy mniejszy.'},
   hint=['Jaką część kąta pełnego stanowi kąt środkowy oparty na łuku $AB$?', 'Kąt wpisany i kąt środkowy są oparte na tym samym łuku. Jak mają się do siebie ich miary?'],
   rozwiazanie='Kąt środkowy: $\\frac29\\cdot360^\\circ=80^\\circ$. Kąt wpisany oparty na tym samym łuku: $\\frac12\\cdot80^\\circ=40^\\circ$.')

tw('22', 2, 'Bok kwadratu $ABCD$ ma długość równą $20$. Punkt $S$ leży na boku $BC$ tego kwadratu, a odcinek $BS$ ma długość $15$. Na odcinku $AS$ leży punkt $P$ taki, że odcinek $BP$ jest prostopadły do odcinka $AS$.\n\n**Oblicz długość odcinka $BP$. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $|BP|=12$.'},
            {'pkt': 1, 'kryterium': 'Obliczenie $|AS|=25$ albo sinusa lub cosinusa jednego z kątów ostrych trójkąta $ABP$ lub $BSP$, albo zapisanie $|AP|=\\frac43|BP|$ lub $|PS|=\\frac34|BP|$.'}],
   odpowiedz='$|BP|=12$',
   hint=['W trójkącie $ABS$ kąt przy wierzchołku $B$ jest prosty. Czym jest w tym trójkącie odcinek $BP$?', 'Oblicz $|AS|$ z twierdzenia Pitagorasa, a potem zapisz pole trójkąta $ABS$ na dwa sposoby.'],
   rozwiazanie='$|AS|=\\sqrt{20^2+15^2}=25$. Pole trójkąta $ABS$: $\\frac12\\cdot20\\cdot15=\\frac12\\cdot25\\cdot|BP|$, więc $|BP|=\\frac{300}{25}=12$.')

W23 = 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest okrąg $\\mathcal{O}$ o równaniu\n$$(x+3)^2+(y-1)^2=10.$$'
tw('23.1', 1, PF, wstep=W23,
   stwierdzenia=['Do okręgu $\\mathcal{O}$ należy punkt o współrzędnych $(-2,4)$.', 'Promień okręgu $\\mathcal{O}$ jest równy $\\sqrt{10}$.'], poprawna='PP',
   bledy_pf={'1': '$(-2+3)^2+(4-1)^2=1+9=10$, więc współrzędne punktu spełniają równanie.', '2': 'Po prawej stronie równania stoi $r^2$, więc $r^2=10$ i $r=\\sqrt{10}$.'},
   hint=['Kiedy punkt o danych współrzędnych należy do okręgu?', 'Porównaj równanie z postacią $(x-a)^2+(y-b)^2=r^2$.'],
   rozwiazanie='$(-2+3)^2+(4-1)^2=1+9=10$ (P). $r^2=10$, więc $r=\\sqrt{10}$ (P).')
tw('23.2', 1, 'Okrąg $\\mathcal{K}$ jest obrazem okręgu $\\mathcal{O}$ w symetrii osiowej względem osi $Oy$ układu współrzędnych.\n\n' + WYB + '\n\nOkrąg $\\mathcal{K}$ jest określony równaniem', wstep=W23,
   opcje={'A': '$(x+3)^2+(y+1)^2=10$', 'B': '$(x-3)^2+(y+1)^2=10$', 'C': '$(x-3)^2+(y-1)^2=10$', 'D': '$(x+3)^2+(y-1)^2=10$'}, poprawna='C',
   bledy={'A': 'To obraz w symetrii względem osi $Ox$. Symetria względem osi $Oy$ zmienia znak pierwszej współrzędnej.', 'B': 'To obraz w symetrii środkowej względem początku układu. Symetria względem osi $Oy$ nie zmienia drugiej współrzędnej.', 'D': 'To równanie okręgu $\\mathcal{O}$. Środek $(-3,1)$ nie leży na osi $Oy$, więc symetria zmienia jego położenie.'},
   hint=['Odczytaj z równania współrzędne środka okręgu $\\mathcal{O}$.', 'Która współrzędna punktu zmienia znak w symetrii względem osi $Oy$?'],
   rozwiazanie='Środek $(-3,1)$ przechodzi na $(3,1)$, a promień się nie zmienia. Równanie: $(x-3)^2+(y-1)^2=10$.')

tw('24', 4, 'W kartezjańskim układzie współrzędnych $(x,y)$ dane są punkty $A=(-2,1)$ oraz $B=(4,5)$. Symetralna odcinka $AB$ przecina oś $Oy$ układu współrzędnych w punkcie $P$.\n\n**Oblicz współrzędne punktu $P$ oraz długość odcinka $AP$. Zapisz obliczenia.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i wyniki: $P=\\left(0,\\frac92\\right)$, $|AP|=\\frac{\\sqrt{65}}2$.'},
            {'pkt': 3, 'kryterium': 'Obliczenie współrzędnych punktu $P=\\left(0,\\frac92\\right)$.'},
            {'pkt': 2, 'kryterium': 'Równanie symetralnej $y=-\\frac32x+\\frac92$ albo układ dwóch równań: $|AP|=|BP|$ zapisane za pomocą współrzędnych oraz $x_P=0$.'},
            {'pkt': 1, 'kryterium': 'Środek odcinka $AB$: $(1,3)$, albo współczynnik kierunkowy prostej $AB$: $\\frac23$, albo zapis $P=(0,y_P)$, albo równość $|AP|=|BP|$ zapisana za pomocą współrzędnych.'}],
   uwagi=['Błędy wyłącznie rachunkowe, które nie przekreślają poprawności rozumowania: co najwyżej $3$ pkt.'],
   odpowiedz='$P=\\left(0,\\frac92\\right)$, $|AP|=\\frac{\\sqrt{65}}2$',
   hint=['Przez jaki punkt odcinka $AB$ przechodzi jego symetralna i pod jakim kątem?', 'Napisz równanie symetralnej. Pierwsza współrzędna punktu $P$ jest równa $0$.'],
   rozwiazanie='Środek $AB$: $(1,3)$. $a_{AB}=\\frac{5-1}{4-(-2)}=\\frac23$, więc symetralna ma współczynnik $-\\frac32$: $y=-\\frac32(x-1)+3=-\\frac32x+\\frac92$. Dla $x=0$: $y=\\frac92$, $P=\\left(0,\\frac92\\right)$. $|AP|=\\sqrt{2^2+\\left(\\frac72\\right)^2}=\\sqrt{\\frac{65}4}=\\frac{\\sqrt{65}}2$.')

tw('25', 1, WYB + '\n\nOstrosłup prawidłowy ma $2026$ wierzchołków. Liczba wszystkich krawędzi tego ostrosłupa jest równa',
   opcje={'A': '$4052$', 'B': '$4050$', 'C': '$2026$', 'D': '$2025$'}, poprawna='B',
   bledy={'A': 'Jeden z $2026$ wierzchołków jest wierzchołkiem ostrosłupa i nie leży w podstawie. Podstawa ma $2025$ wierzchołków.', 'C': 'To liczba wierzchołków, a zarazem ścian. Krawędzi jest więcej.', 'D': 'To liczba samych krawędzi podstawy. Tyle samo jest krawędzi bocznych.'},
   hint=['Ile wierzchołków ostrosłupa leży w jego podstawie?', 'Policz osobno krawędzie podstawy i krawędzie boczne.'],
   rozwiazanie='Jeden wierzchołek leży poza podstawą, więc podstawa ma $2025$ wierzchołków i $2025$ boków. Krawędzi bocznych też jest $2025$. Razem $4050$.')

tw('26', 1, WYB + '\n\nPrzekątna sześcianu ma długość $3\\sqrt3$. Objętość tego sześcianu jest równa',
   opcje={'A': '$81\\sqrt3$', 'B': '$\\dfrac{81\\sqrt6}4$', 'C': '$54$', 'D': '$27$'}, poprawna='D',
   bledy={'A': 'To $(3\\sqrt3)^3$, czyli objętość sześcianu o krawędzi $3\\sqrt3$.', 'B': 'Tak wychodzi, gdy $3\\sqrt3$ uzna się za przekątną ściany. W zadaniu jest mowa o przekątnej sześcianu.', 'C': 'To pole powierzchni całkowitej sześcianu o krawędzi $3$: $6\\cdot3^2$.'},
   hint=['Wyraź przekątną sześcianu przez długość krawędzi $a$.', 'Skorzystaj z równości $a\\sqrt3=3\\sqrt3$ i oblicz objętość.'],
   rozwiazanie='$a\\sqrt3=3\\sqrt3$, więc $a=3$ i $V=3^3=27$.')

tw('27', 1, 'Podstawą graniastosłupa prawidłowego czworokątnego jest kwadrat o boku długości $6$. Przekątna tego graniastosłupa jest nachylona do płaszczyzny podstawy pod kątem $\\alpha$ takim, że $\\operatorname{tg}\\alpha=3$ (zobacz rysunek).\n\n' + WYB + '\n\nWysokość tego graniastosłupa jest równa', rysunek=fig27(),
   opcje={'A': '$18$', 'B': '$18\\sqrt2$', 'C': '$3$', 'D': '$2\\sqrt2$'}, poprawna='B',
   bledy={'A': 'Przy kącie $\\alpha$ leży przekątna podstawy $6\\sqrt2$, a nie bok podstawy.', 'C': 'Tangens jest ilorazem wysokości i przekątnej podstawy, a nie samą wysokością.', 'D': 'Z równości $\\frac H{6\\sqrt2}=3$ wynika, że przekątną podstawy trzeba pomnożyć przez $3$, a nie podzielić.'},
   hint=['Wskaż trójkąt prostokątny z kątem $\\alpha$. Który jego bok leży w podstawie?', 'Oblicz przekątną kwadratu o boku $6$, a potem użyj tangensa.'],
   rozwiazanie='Przekątna podstawy: $6\\sqrt2$. $\\operatorname{tg}\\alpha=\\frac H{6\\sqrt2}=3$, więc $H=18\\sqrt2$.')

tw('28', 1, 'Uczniów pewnej klasy zapytano, ile książek przeczytali w czasie wakacji. Wyniki przedstawiono na diagramie. Na osi poziomej podano liczbę przeczytanych książek, a na osi pionowej podano liczbę uczniów, którzy przeczytali tyle książek.\n\n' + WYB + '\n\nŚrednia arytmetyczna liczby książek przeczytanych przez ucznia tej klasy jest równa',
   rysunek=bar_chart(KSIAZKI, list('123456'), 7, 'liczba książek', 'liczba|uczniów'),
   opcje={'A': '$3{,}(3)$', 'B': '$3{,}5$', 'C': '$3{,}65$', 'D': '$4$'}, poprawna='C',
   bledy={'A': 'To średnia wysokość słupków: $\\frac{20}6$. Pytanie dotyczy średniej liczby książek.', 'B': 'To średnia liczb $1,2,3,4,5,6$. Trzeba uwzględnić, ilu uczniów podało każdą z odpowiedzi.', 'D': 'To mediana. Średnią obliczamy, dzieląc liczbę wszystkich przeczytanych książek przez liczbę uczniów.'},
   hint=['Odczytaj z diagramu, ilu uczniów wzięło udział w badaniu.', 'Oblicz, ile książek przeczytali wszyscy uczniowie razem. Każdą wartość z osi poziomej pomnóż przez wysokość słupka.'],
   rozwiazanie='Uczniów jest $1+3+5+6+3+2=20$. Książek razem: $1+6+15+24+15+12=73$. Średnia: $\\frac{73}{20}=3{,}65$.')

tw('29', 1, WYB + '\n\nWszystkich liczb naturalnych czterocyfrowych nieparzystych, w których zapisie dziesiętnym występują tylko cyfry $1$, $3$, $6$, $8$ (np. $1363$, $3333$, $8861$), jest',
   opcje={'A': '$256$', 'B': '$128$', 'C': '$64$', 'D': '$16$'}, poprawna='B',
   bledy={'A': 'To wszystkie takie liczby, także parzyste. Ostatnia cyfra musi być nieparzysta.', 'C': 'To liczba sposobów wyboru trzech pierwszych cyfr. Ostatnią można wybrać na dwa sposoby.', 'D': 'To liczby zapisane tylko cyframi $1$ i $3$. Cyfry $6$ i $8$ mogą stać na każdym miejscu oprócz ostatniego.'},
   hint=['Po której cyfrze poznajesz liczbę nieparzystą? Od niej zacznij wybór.', 'Policz możliwości dla każdego z czterech miejsc i pomnóż je przez siebie.'],
   rozwiazanie='Trzy pierwsze cyfry: po $4$ możliwości, ostatnia: $1$ albo $3$. Razem $4\\cdot4\\cdot4\\cdot2=128$.')

tw('30', 1, 'Na loterii przygotowano wyłącznie losy wygrywające i puste. Losów wygrywających jest $14$. W sposób losowy wyciągamy jeden los. Prawdopodobieństwo zdarzenia polegającego na tym, że wyciągniemy los wygrywający, jest równe $\\dfrac27$.\n\n' + WYB + '\n\nLiczba losów pustych, przed wyciągnięciem jednego losu, była równa',
   opcje={'A': '$49$', 'B': '$42$', 'C': '$35$', 'D': '$28$'}, poprawna='C',
   bledy={'A': 'To liczba wszystkich losów. Trzeba od niej odjąć losy wygrywające.', 'B': 'Dla $42$ losów pustych prawdopodobieństwo byłoby równe $\\frac{14}{56}=\\frac14$.', 'D': 'Dla $28$ losów pustych prawdopodobieństwo byłoby równe $\\frac{14}{42}=\\frac13$.'},
   hint=['Zapisz prawdopodobieństwo jako iloraz liczby losów wygrywających i liczby wszystkich losów.', 'Najpierw oblicz liczbę wszystkich losów, a potem liczbę pustych.'],
   rozwiazanie='$\\frac{14}n=\\frac27$, więc $n=49$. Losów pustych jest $49-14=35$.')

tw('31', 2, 'Doświadczenie losowe polega na dwukrotnym rzucie symetryczną sześcienną kostką do gry, która na każdej ściance ma inną liczbę oczek – od jednego oczka do sześciu oczek.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że w drugim rzucie wypadnie liczba oczek większa co najmniej o $2$ od liczby oczek w pierwszym rzucie. Zapisz obliczenia.**',
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P(A)=\\frac{10}{36}$ (czyli $\\frac5{18}$).'},
            {'pkt': 1, 'kryterium': 'Liczba wszystkich zdarzeń elementarnych $|\\Omega|=36$ (albo ich wypisanie, tabela, pełne drzewo), albo wszystkie zdarzenia sprzyjające i żadne niewłaściwe, albo $|A|=10$, albo sam wynik $\\frac5{18}$ lub $\\frac{10}{36}$.'}],
   uwagi=['Same liczby $5$ i $18$ albo $10$ i $36$ bez wyjaśnienia ich znaczenia: $0$ pkt.'],
   odpowiedz='$P(A)=\\frac5{18}$',
   hint=['Ile jest wszystkich par wyników dwóch rzutów?', 'Ustal wynik pierwszego rzutu i policz pasujące wyniki drugiego. Dla jedynki będą to $3,4,5,6$.'],
   rozwiazanie='$|\\Omega|=36$. Dla pierwszego wyniku $1$ pasują $3,4,5,6$, dla $2$: $4,5,6$, dla $3$: $5,6$, dla $4$: $6$, a dla $5$ i $6$ żaden wynik. $|A|=4+3+2+1=10$. $P(A)=\\frac{10}{36}=\\frac5{18}$.')

tw('32', 2, 'Właścicielka wypożyczalni rowerów sprawdziła, jak zmiana ceny za dzień wypożyczenia wpływa na liczbę klientów. Z jej obserwacji wynika, że dzienny przychód $P$ wypożyczalni, w zależności od kwoty obniżki ceny o $x$ zł, wyraża się wzorem\n$$P(x)=(60-x)(24+x),$$\ngdzie $x$ jest liczbą całkowitą spełniającą warunki $x\\ge0$ i $x\\le50$.\n\n**Uzupełnij zdania.** Wpisz przy każdym z nich właściwą odpowiedź, wybraną spośród oznaczonych literami A–E.\n\nA.\u00a0$12$ · B.\u00a0$18$ · C.\u00a0$36$ · D.\u00a0$42$ · E.\u00a0$50$',
   luki=[luka('Dzienny przychód wypożyczalni będzie największy, gdy liczba $x$ jest równa', 'B', 'B', 'b'), luka('Dzienny przychód wypożyczalni będzie równy $1188$ zł, gdy liczba $x$ jest równa', 'D', 'D', 'd')],
   schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: B oraz D.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
   bledy_luk={'1': {'A': '$P(12)=48\\cdot36=1728$, a $P(18)=42\\cdot42=1764$.', 'C': '$P(36)=24\\cdot60=1440$, tyle samo co bez obniżki.', 'D': 'Miejsca zerowe to $60$ i $-24$. Ich średnia to $\\frac{60-24}2=18$, a $42$ jest połową odległości między nimi.', 'E': '$P(50)=10\\cdot74=740$. To najmniejszy przychód w podanym zakresie.'},
              '2': {'A': '$P(12)=48\\cdot36=1728$.', 'B': '$P(18)=42\\cdot42=1764$.', 'C': '$P(36)=24\\cdot60=1440$.', 'E': '$P(50)=10\\cdot74=740$.'}},
   hint=['Dla jakich $x$ iloczyn $(60-x)(24+x)$ jest równy zeru? Wierzchołek paraboli leży w połowie drogi między tymi liczbami.', 'Drugie zdanie: oblicz przychód dla liczb podanych w odpowiedziach.'],
   rozwiazanie='Miejsca zerowe: $60$ i $-24$, więc wierzchołek paraboli ma pierwszą współrzędną $\\frac{60+(-24)}2=18$, a ramiona są skierowane w dół. Przychód jest największy dla $x=18$ (B). $P(42)=18\\cdot66=1188$ (D).')

# ---------- kontrola rachunków ----------
near = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
r2, r3 = 2 ** .5, 3 ** .5
assert near(3 ** -2 * 27 ** (4 / 3), 9) and -9 * 81 == -729 and Fr(5, 3) * Fr(3, 40) == Fr(1, 8) and Fr(5, 3) + Fr(3, 40) == Fr(209, 120) and near((3 * 6 ** .5 - r2) ** 2, 56 - 12 * r3) and 20 - 12 * r3 < 0
assert all((4 * n ** 3 - 4 * n) % 24 == 0 for n in range(1, 200)) and [x for x in range(1, 99) if Fr(2 * x - 7, 15) < Fr(1, 3)] == [1, 2, 3, 4, 5] and sum(2 * x - 7 < 15 for x in range(1, 99)) == 10
assert [-2 * v for v in (3, -1, 2)] == [-6, 2, -4]
for x in (Fr(5), Fr(-3, 7)): assert 3 * x * x / (x * x - 4) * (x - 2) / x == 3 * x / (x + 2)
assert (3 - 2) ** 2 * (1 - 4) == -3 and 9 * -4 == -36 and 25 * -3 == -75 and all(9 * x ** 3 + 18 * x * x - x - 2 == 0 for x in (Fr(-2), Fr(-1, 3), Fr(1, 3)))
f11 = lambda x: x + 3 if x <= 0 else 3 - Fr(x, 2); assert f11(-4) == -1 and f11(-2) == 1 == f11(4) and f11(6) == 0 and f11(0) == 3
assert (3 - 1) * -3 + 6 == 0 and [6 / (1 - m) for m in (2, -1)] == [-6, 3] and -3 * 4 == -12 and [(x - 1) ** 2 - 4 for x in (0, -1, 3, 1)] == [-3, 0, 0, -4]
a16 = [3 * (-1) ** n + 4 for n in range(1, 13)]; assert sum(a16) == 48 and a16[:3] == [1, 7, 1] and a16[-1] == 7 and 20 - 4 * 11 == -24 and 20 - 4 * 12 == -28 and 20 + 4 * 11 == 64
assert -1 - 4 == -5 and Fr(-1, 3) * -1 == Fr(1, 3) and near(3 - math.sin(math.radians(35)) ** 2, 2 + math.cos(math.radians(35)) ** 2)
assert near(math.degrees(math.atan(2 * r3 / 2)), 60) and Fr(2, 9) * 360 / 2 == 40 and near(20 * 15 / math.hypot(20, 15), 12) and near(16, 12 * Fr(4, 3)) and near(9, 12 * Fr(3, 4)) and 16 + 9 == 25
assert (-2 + 3) ** 2 + (4 - 1) ** 2 == 10 and near(math.dist((-2, 1), (0, 4.5)), math.dist((4, 5), (0, 4.5))) and near(math.dist((-2, 1), (0, 4.5)), 65 ** .5 / 2) and Fr(-3, 2) * (0 - 1) + 3 == Fr(9, 2)
assert 2 * (2026 - 1) == 4050 and near((3 * r3 / r2) ** 3, 81 * 6 ** .5 / 4) and near((3 * r3) ** 3, 81 * r3) and near(3 * 6 * r2, 18 * r2) and near(6 * r2 / 3, 2 * r2)
assert sum(KSIAZKI) == 20 and Fr(sum((i + 1) * u for i, u in enumerate(KSIAZKI)), 20) == Fr(365, 100) and median([i + 1 for i, u in enumerate(KSIAZKI) for _ in range(u)]) == 4
assert sum(c[-1] in '13' for c in product('1368', repeat=4)) == 128 and Fr(14, 49) == Fr(2, 7) and sum(b >= a + 2 for a, b in product(range(6), repeat=2)) == 10
P32 = lambda x: (60 - x) * (24 + x); assert max(range(51), key=P32) == 18 and P32(18) == 1764 and [x for x in range(51) if P32(x) == 1188] == [42] and min(map(P32, range(51))) == 740 and P32(36) == 1440 == P32(0) and P32(12) == 1728
B = {z['nr']: z for z in A.B}
assert set(A.orig) == set(B) and all(z['pkt'] == A.orig[n]['pkt'] for n, z in B.items())

A.zapisz()
