#!/usr/bin/env python3
"""Arkusz PP maj 2023 (termin główny, formuła 2023, wersja A) → matura/data/arkusze/PP-2023-05.json.
Treść i klucz: CKE. Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura. Arkusz miał 46 punktów."""
import math
from fractions import Fraction as Fr
from itertools import product
from statistics import median, mean
from wspolne import Arkusz, luka, WYB, PF
from rysunki import Svg, Graph, GRID, SHADE, INK, arrow_defs, bar_chart

A = Arkusz('PP-2023-05', 'Matura PP, maj 2023', 'CKE, egzamin maturalny z matematyki, poziom podstawowy, maj 2023 (termin główny), zad. ', pkt=46, kolejnosc=6.5)
t = A.task


# ---------- rysunki ----------
def fig1():
    s = Svg(280, 56); y, a, b = 32, 80, 200
    s.add(arrow_defs())
    for x0, x1 in ((14, a), (b, 250)):
        s.add(f'<rect x="{x0}" y="{y - 14}" width="{x1 - x0}" height="14" fill="{SHADE}"/>'); s.line((x0, y - 14), (x1, y - 14), w=1.1)
    s.line((a, y - 14), (a, y), w=1.1); s.line((b, y - 14), (b, y), w=1.1)
    s.add(f'<line x1="8" y1="{y}" x2="266" y2="{y}" stroke="{INK}" stroke-width="1.3" marker-end="url(#ar)"/>')
    s.dot((a, y)); s.dot((b, y))
    s.text((a, y + 18), '−2', italic=False); s.text((b, y + 18), '5', italic=False); s.text((262, y + 18), 'x')
    return s.svg()


def fig10():
    g = Graph(-5, 5, -4, 5, u=24, size=12); g.seg((-3, 5), (5, -3)); g.seg((-1.5, -4), (3, 5))
    return g.svg()


def f12(x):
    """Funkcja z zadania 12."""
    return 2 if -6 <= x < -3 else x if -3 <= x <= 1 else 5 if 1 < x <= 2 else Fr(19, 3) - Fr(2, 3) * x if 2 < x <= 5 else None


def fig12():
    g = Graph(-6, 5, -4, 5, u=24, size=12)
    g.seg((-6, 2), (-3, 2)); g.seg((-3, -3), (1, 1)); g.seg((1, 5), (2, 5)); g.seg((2, 5), (5, 3))
    for p, o in (((-6, 2), 0), ((-3, 2), 1), ((-3, -3), 0), ((1, 1), 0), ((1, 5), 1), ((5, 3), 0)): g.pt(p, bool(o))
    return g.svg()


def fig13():
    g = Graph(-2, 2, -2, 2, u=36, labels=False); g.el = [e for e in g.el if GRID not in e]
    g.seg((-.8, 1.68), (1.1, -1.46)); g.line((g.P(1, 0)[0], g.P(1, 0)[1] - 4), (g.P(1, 0)[0], g.P(1, 0)[1] + 4), w=1.2); g.line((g.P(0, 1)[0] - 4, g.P(0, 1)[1]), (g.P(0, 1)[0] + 4, g.P(0, 1)[1]), w=1.2)
    g.text((g.P(1, 0)[0], g.P(1, 0)[1] + 18), '1', italic=False); g.text((g.P(0, 1)[0] + 12, g.P(0, 1)[1] + 5), '1', italic=False); g.text((g.P(0, 0)[0] - 9, g.P(0, 0)[1] + 16), '0', italic=False)
    g.text(g.P(1.75, -1), 'y = f(x)', size=14)
    return g.svg()


def fig18():
    g = Graph(-4, 3, -1, 3, u=32, size=12, labels=False); O = g.P(0, 0)
    for i in (-3, -2, -1, 1, 2, 3): g.text((g.P(i, 0)[0], O[1] + 15), ('−' if i < 0 else '') + str(abs(i)), italic=False)
    for j in (1, 2): g.text((O[0] + 6, g.P(0, j)[1] + 4), str(j), italic=False, anchor='start')
    g.angle(O, g.P(2, 0), g.P(-3, 1), r=20, fill='none', label='α', lr=11)
    g.seg((0, 0), (-4, Fr(4, 3))); g.seg((0, 0), (3, 0)); g.pt((-3, 1))
    g.text((g.P(-3, 1)[0], g.P(-3, 1)[1] - 12), 'P = (−3, 1)', size=14); g.text((O[0] - 8, O[1] + 16), 'O')
    return g.svg()


def fig21():
    s = Svg(260, 260); c, r = (125, 130), 100
    P = lambda d: (c[0] + r * math.cos(math.radians(d)), c[1] - r * math.sin(math.radians(d)))
    A_, C, B = P(265), P(305), P(30)
    s.circle(c, r); s.angle(C, c, A_, r=36, label='70°', lr=23); s.angle(B, A_, C, r=26)
    s.poly([c, A_, C]); s.poly([A_, B, C], close=False); s.dot(c, r=2.4)
    s.text((A_[0] - 2, A_[1] + 18), 'A'); s.text((C[0] + 8, C[1] + 14), 'C'); s.text((B[0] + 11, B[1] - 3), 'B'); s.text((c[0] - 2, c[1] - 9), 'O')
    return s.svg()


def fig26():
    s = Svg(330, 150); L, R, Q, T = (16, 134), (227, 134), (314, 43), (103, 43)   # przód-lewy, przód-prawy, tył-prawy, tył-lewy
    O = ((L[0] + Q[0]) / 2, (L[1] + Q[1]) / 2); S = (O[0], 14); E = ((R[0] + Q[0]) / 2, (R[1] + Q[1]) / 2)
    s.add(f'<polygon points="{O[0]},{O[1]} {E[0]},{E[1]} {S[0]},{S[1]}" fill="{SHADE}" stroke="none"/>')
    s.angle(E, O, S, r=34, fill='#fff')
    s.text((E[0] - 47, E[1] - 5), '30°', italic=False, size=12); s.text(((S[0] + E[0]) / 2 + 9, (S[1] + E[1]) / 2 - 11), '6', italic=False)
    s.line(L, R); s.line(R, Q); s.line(Q, T, dash=True); s.line(T, L, dash=True); s.line(L, Q, dash=True, w=1); s.line(T, R, dash=True, w=1)
    for p in (L, R, Q): s.line(S, p)
    s.line(S, T, dash=True); s.line(S, O, dash=True); s.line(O, E, dash=True); s.line(S, E, dash=True, w=1.8)
    s.poly([(O[0] + 9, O[1]), (O[0] + 9, O[1] - 9), (O[0], O[1] - 9)], close=False, w=1)
    return s.svg()


# ---------- zadania ----------
t('1', 'wybor', 1, 'II', 'I.7', 'Na osi liczbowej zaznaczono sumę przedziałów.\n\n' + WYB + '\n\nZbiór zaznaczony na osi jest zbiorem wszystkich rozwiązań nierówności', rysunek=fig1(),
  opcje={'A': '$|x-3{,}5|\\ge1{,}5$', 'B': '$|x-1{,}5|\\ge3{,}5$', 'C': '$|x-3{,}5|\\le1{,}5$', 'D': '$|x-1{,}5|\\le3{,}5$'}, poprawna='B',
  bledy={'A': 'Zamienione liczby: środek odcinka o końcach $-2$ i $5$ to $1{,}5$, a połowa jego długości to $3{,}5$.', 'C': 'Zamieniony środek z odległością, a znak $\\le$ opisuje liczby leżące między końcami.', 'D': 'Znak $\\le$ opisuje liczby leżące między $-2$ a $5$; zaznaczono te na zewnątrz.'},
  hint=['$|x-a|$ to odległość liczby $x$ od liczby $a$. Która liczba leży w połowie drogi między $-2$ a $5$?', 'Środek to $\\tfrac{-2+5}2=1{,}5$, a odległość od niego do obu końców wynosi $3{,}5$.'],
  rozwiazanie='Liczby $-2$ i $5$ są równo odległe od $\\tfrac{-2+5}{2}=1{,}5$; odległość wynosi $3{,}5$. Zaznaczono liczby odległe od $1{,}5$ co najmniej o $3{,}5$, czyli rozwiązania nierówności $|x-1{,}5|\\ge3{,}5$.')

t('2', 'wybor', 1, 'I', 'I.3', WYB + '\n\nLiczba $\\sqrt[3]{-\\dfrac{27}{16}}\\cdot\\sqrt[3]{2}$ jest równa',
  opcje={'A': '$\\left(-\\tfrac32\\right)$', 'B': '$\\tfrac32$', 'C': '$\\tfrac23$', 'D': '$\\left(-\\tfrac23\\right)$'}, poprawna='A',
  bledy={'B': 'Zgubiony znak: pierwiastek trzeciego stopnia z liczby ujemnej jest liczbą ujemną.', 'C': 'Odwrócony ułamek i zgubiony znak: $\\sqrt[3]{-\\tfrac{27}8}=-\\tfrac32$.', 'D': 'Odwrócony ułamek: $\\sqrt[3]{27}=3$ jest w liczniku, a $\\sqrt[3]8=2$ w mianowniku.'},
  hint=['Iloczyn pierwiastków tego samego stopnia można zapisać pod jednym pierwiastkiem.', '$-\\tfrac{27}{16}\\cdot2=-\\tfrac{27}8$.'],
  rozwiazanie='$\\sqrt[3]{-\\dfrac{27}{16}}\\cdot\\sqrt[3]2=\\sqrt[3]{-\\dfrac{27}{16}\\cdot2}=\\sqrt[3]{-\\dfrac{27}{8}}=-\\dfrac32$, bo $\\left(-\\tfrac32\\right)^3=-\\tfrac{27}8$.')

t('3', 'otwarte', 2, 'IV', 'I.2', '**Wykaż, że dla każdej liczby naturalnej $n\\ge1$ liczba $(2n+1)^2-1$ jest podzielna przez $8$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie: postać $4n(n+1)$ (lub $4(n^2+n)$) i uzasadnienie, że $n(n+1)$ jest liczbą parzystą; albo postać $2n(2n+2)$ i uwaga, że jedna z dwóch kolejnych liczb parzystych dzieli się przez $4$; albo pełne rozpatrzenie obu przypadków: $n$ parzyste i $n$ nieparzyste.'},
           {'pkt': 1, 'kryterium': 'Przekształcenie do postaci $4n(n+1)$, $4(n^2+n)$ lub $2n(2n+2)$ albo poprawne rozpatrzenie jednego z przypadków: $n$ parzyste lub $n$ nieparzyste.'}],
  uwagi=['Sprawdzenie tezy tylko dla wybranych $n$ daje $0$ pkt.'],
  hint=['Rozwiń kwadrat i wyłącz wspólny czynnik przed nawias.', 'Otrzymasz $4n(n+1)$. Co wiadomo o iloczynie dwóch kolejnych liczb naturalnych?'],
  rozwiazanie='$(2n+1)^2-1=4n^2+4n+1-1=4n(n+1)$. Jedna z dwóch kolejnych liczb naturalnych $n$, $n+1$ jest parzysta, więc $n(n+1)=2k$ dla pewnej liczby naturalnej $k$. Zatem $(2n+1)^2-1=4\\cdot2k=8k$, czyli liczba ta jest podzielna przez $8$.')

t('4', 'wybor', 1, 'I', 'I.9', WYB + '\n\nLiczba $\\log_927+\\log_93$ jest równa',
  opcje={'A': '$81$', 'B': '$9$', 'C': '$4$', 'D': '$2$'}, poprawna='D',
  bledy={'A': 'To iloczyn liczb logarytmowanych. Trzeba jeszcze obliczyć $\\log_981$.', 'B': 'To podstawa logarytmu. Szukamy wykładnika, do którego trzeba ją podnieść, aby otrzymać $81$.', 'C': 'To $\\log_381$; tutaj podstawą jest $9$.'},
  hint=['Suma logarytmów o tej samej podstawie to logarytm iloczynu.', '$\\log_9(27\\cdot3)=\\log_981$.'],
  rozwiazanie='$\\log_927+\\log_93=\\log_9(27\\cdot3)=\\log_981=2$, bo $9^2=81$.')

t('5', 'wybor', 1, 'I', 'II.1', WYB + '\n\nDla każdej liczby rzeczywistej $a$ wyrażenie $(2a-3)^2-(2a+3)^2$ jest równe',
  opcje={'A': '$-24a$', 'B': '$0$', 'C': '$18$', 'D': '$16a^2-24a$'}, poprawna='A',
  bledy={'B': 'Pominięte podwojone iloczyny: $(2a-3)^2$ i $(2a+3)^2$ to różne wyrażenia.', 'C': 'Liczby $9$ się redukują: $9-9=0$.', 'D': 'Wyrazy $4a^2$ się redukują, a podwojone iloczyny dają razem $-24a$.'},
  hint=['Rozwiń oba kwadraty ze wzorów skróconego mnożenia.', '$(4a^2-12a+9)-(4a^2+12a+9)$; pamiętaj o zmianie znaków w drugim nawiasie.'],
  rozwiazanie='$(2a-3)^2-(2a+3)^2=(4a^2-12a+9)-(4a^2+12a+9)=-24a$.')

t('6', 'wybor', 1, 'III', 'III.3', WYB + '\n\nZbiorem wszystkich rozwiązań nierówności $$-2(x+3)\\le\\frac{2-x}3$$ jest przedział',
  opcje={'A': '$(-\\infty,-4]$', 'B': '$(-\\infty,4]$', 'C': '$[-4,\\infty)$', 'D': '$[4,\\infty)$'}, poprawna='C',
  bledy={'A': 'Przy dzieleniu przez liczbę ujemną zwrot nierówności się zmienia.', 'B': 'Błąd znaku i zwrotu: z $-5x\\le20$ wynika $x\\ge-4$.', 'D': 'Błąd znaku: $20:(-5)=-4$.'},
  hint=['Pomnóż obie strony przez $3$, aby pozbyć się ułamka.', '$-6x-18\\le2-x$, czyli $-5x\\le20$.'],
  rozwiazanie='$-6(x+3)\\le2-x$, $-6x-18\\le2-x$, $-5x\\le20$, $x\\ge-4$. Zbiór rozwiązań: $[-4,\\infty)$.')

t('7', 'wybor', 1, 'III', 'III.5', WYB + '\n\nJednym z rozwiązań równania $\\sqrt3\\left(x^2-2\\right)(x+3)=0$ jest liczba',
  opcje={'A': '$3$', 'B': '$2$', 'C': '$\\sqrt3$', 'D': '$\\sqrt2$'}, poprawna='D',
  bledy={'A': 'Czynnik $x+3$ zeruje się dla $x=-3$, a nie dla $x=3$.', 'B': 'Z równania $x^2-2=0$ wynika $x^2=2$, a $2^2=4$.', 'C': 'Stały czynnik $\\sqrt3$ nie wpływa na rozwiązania równania.'},
  hint=['Iloczyn jest równy zero, gdy zerem jest któryś z czynników.', '$x^2-2=0$ lub $x+3=0$.'],
  rozwiazanie='$\\sqrt3\\ne0$, więc $x^2-2=0$ lub $x+3=0$. Rozwiązania: $\\sqrt2$, $-\\sqrt2$, $-3$. Spośród podanych liczb jest to $\\sqrt2$.')

t('8', 'wybor', 1, 'III', 'III.1', WYB + '\n\nRównanie $\\dfrac{(x+1)(x-1)^2}{(x-1)(x+1)^2}=0$ w zbiorze liczb rzeczywistych',
  opcje={'A': 'nie ma rozwiązania.', 'B': 'ma dokładnie jedno rozwiązanie: $-1$.', 'C': 'ma dokładnie jedno rozwiązanie: $1$.', 'D': 'ma dokładnie dwa rozwiązania: $-1$ oraz $1$.'}, poprawna='A',
  bledy={'B': 'Dla $x=-1$ mianownik jest równy zero, więc wyrażenie nie ma sensu.', 'C': 'Dla $x=1$ mianownik jest równy zero, choć po skróceniu ułamka już tego nie widać.', 'D': 'Obie liczby zerują mianownik, więc nie należą do dziedziny.'},
  hint=['Zacznij od dziedziny: dla jakich $x$ mianownik jest równy zero?', 'Dziedzina to $x\\ne1$ i $x\\ne-1$. Dla jakich $x$ zeruje się licznik?'],
  rozwiazanie='Dziedzina: $x\\ne1$ i $x\\ne-1$. Licznik zeruje się tylko dla $x=-1$ i $x=1$, a żadna z tych liczb nie należy do dziedziny. Równanie nie ma rozwiązania.')

t('9', 'otwarte', 3, 'IV', 'III.5', '**Rozwiąż równanie** $$3x^3-2x^2-12x+8=0$$ **Zapisz obliczenia.**',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wszystkie rozwiązania: $-2$, $\\tfrac23$, $2$.'},
           {'pkt': 2, 'kryterium': 'Postać $(3x-2)(x^2-4)=0$ i rozwiązanie jednego z równań: $x=\\tfrac23$ albo $x=\\pm2$; albo rozkład na czynniki liniowe; albo jeden pierwiastek i poprawne dzielenie przez dwumian.'},
           {'pkt': 1, 'kryterium': 'Zapis lewej strony jako iloczynu, np. $(3x-2)(x^2-4)$, albo jedno poprawne rozwiązanie.'}],
  uwagi=['Podanie zbioru rozwiązań w postaci przedziału (jak dla nierówności) kosztuje $1$ pkt.'],
  hint=['Pogrupuj wyrazy: dwa pierwsze i dwa ostatnie.', '$x^2(3x-2)-4(3x-2)=(3x-2)(x^2-4)$.'],
  rozwiazanie='$x^2(3x-2)-4(3x-2)=0$, $(3x-2)(x^2-4)=0$. Stąd $3x-2=0$ lub $x^2=4$, czyli $x=\\tfrac23$, $x=2$ lub $x=-2$.')

UK = lambda a, b: '$\\begin{cases}y=' + a + '\\\\ y=' + b + '\\end{cases}$'
t('10', 'wybor', 1, 'II', 'IV.1 V.5', 'Na rysunku przedstawiono interpretację geometryczną w kartezjańskim układzie współrzędnych $(x,y)$ jednego z niżej zapisanych układów równań A–D.\n\n' + WYB + '\n\nUkładem równań, którego interpretację geometryczną przedstawiono na rysunku, jest', rysunek=fig10(),
  opcje={'A': UK('-x+2', '-2x+1'), 'B': UK('x-2', '-2x-1'), 'C': UK('x-2', '2x+1'), 'D': UK('-x+2', '2x-1')}, poprawna='D',
  bledy={'A': 'Obie te proste opadają, a na rysunku jedna z prostych się wznosi.', 'B': 'Te proste przecinają oś $Oy$ w punktach $(0,-2)$ i $(0,-1)$; na rysunku są to $(0,2)$ i $(0,-1)$.', 'C': 'Obie te proste się wznoszą, a na rysunku jedna z prostych opada.'},
  hint=['Odczytaj, w których punktach proste przecinają oś $Oy$.', 'Prosta opadająca przechodzi przez $(0,2)$, a wznosząca się przez $(0,-1)$.'],
  rozwiazanie='Prosta opadająca przechodzi przez $(0,2)$ i $(2,0)$: $y=-x+2$. Prosta wznosząca się przechodzi przez $(0,-1)$ i $(1,1)$: $y=2x-1$. To układ D, a jego rozwiązaniem jest $x=1$, $y=1$.')

UL = lambda a, b: '$\\begin{cases}' + a + '\\\\ ' + b + '\\end{cases}$'
t('11', 'uzupelnij', 2, 'III', 'IV.2', 'Dany jest prostokąt o bokach długości $a$ i $b$, gdzie $a>b$. Obwód tego prostokąta jest równy $30$. Jeden z boków prostokąta jest o $5$ krótszy od drugiego.\n\n**Uzupełnij zdanie. Wybierz dwie właściwe odpowiedzi spośród oznaczonych literami A–F.**\n\nZależności między długościami boków tego prostokąta zapisano w układach równań oznaczonych literami: … oraz … .\n\n| | |\n|---|---|\n| A. ' + UL('2ab=30', 'a-b=5') + ' | B. ' + UL('2a+b=30', 'a=5b') + ' |\n| C. ' + UL('2(a+b)=30', 'b=a-5') + ' | D. ' + UL('2a+2b=30', 'b=5a') + ' |\n| E. ' + UL('2a+2b=30', 'a-b=5') + ' | F. ' + UL('a+b=30', 'a=b+5') + ' |',
  luki=[luka('Pierwsza litera:', 'C', 'C', 'c', 'E', 'e'), luka('Druga litera:', 'E', 'E', 'e', 'C', 'c')],
  schemat=[{'pkt': 2, 'kryterium': 'Dwie odpowiedzi, obie poprawne: C i E.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
  uwagi=['Kolejność liter nie ma znaczenia; wpisz dwie różne litery.'],
  bledy_luk={str(i): {'A': 'Obwód to suma długości boków $2a+2b$, a nie iloczyn $2ab$.', 'B': 'W obwodzie każdy bok występuje dwa razy, a „o $5$ krótszy” oznacza różnicę, nie iloraz.', 'D': 'Równanie $b=5a$ oznacza „$5$ razy dłuższy”, a boki różnią się o $5$.', 'F': 'Suma $a+b$ to połowa obwodu, czyli $15$.'} for i in (1, 2)},
  hint=['Zapisz obwód prostokąta za pomocą $a$ i $b$.', 'Obwód: $2a+2b=30$. Dłuższy jest bok $a$, więc $b=a-5$, czyli $a-b=5$.'],
  rozwiazanie='Obwód: $2a+2b=30$, czyli $2(a+b)=30$. Krótszy bok $b$ jest o $5$ krótszy od $a$: $b=a-5$, czyli $a-b=5$. Oba warunki zapisano w układach C oraz E.')

W12 = 'W kartezjańskim układzie współrzędnych $(x,y)$ narysowano wykres funkcji $y=f(x)$ (zobacz rysunek).'
t('12.1', 'wybor', 1, 'II', 'V.4', WYB + '\n\nDziedziną funkcji $f$ jest zbiór', wstep=W12, rysunek=fig12(),
  opcje={'A': '$[-6,5]$', 'B': '$(-6,5)$', 'C': '$(-3,5]$', 'D': '$[-3,5]$'}, poprawna='A',
  bledy={'B': 'Kropki na obu końcach wykresu są zamalowane, więc liczby $-6$ i $5$ należą do dziedziny.', 'C': 'Do wykresu należy też odcinek nad przedziałem $[-6,-3)$.', 'D': 'To zakres wartości na osi $Oy$ (od $-3$ do $5$); dziedzinę odczytujemy z osi $Ox$.'},
  hint=['Dziedzinę odczytujemy z osi $Ox$: dla jakich argumentów istnieje punkt wykresu?', 'Sprawdź argumenty $-3$ i $1$: czy w każdym z nich jest jakaś zamalowana kropka?'],
  rozwiazanie='Wykres zaczyna się w $x=-6$ i kończy w $x=5$ (obie kropki zamalowane). W punktach $x=-3$ i $x=1$ funkcja też jest określona: $f(-3)=-3$, $f(1)=1$. Dziedziną jest $[-6,5]$.')

t('12.2', 'wybor', 1, 'II', 'V.4', WYB + '\n\nNajwiększa wartość funkcji $f$ w przedziale $[-4,1]$ jest równa', wstep=W12, rysunek=fig12(),
  opcje={'A': '$0$', 'B': '$1$', 'C': '$2$', 'D': '$5$'}, poprawna='C',
  bledy={'A': 'Wartość $0$ funkcja przyjmuje dla $x=0$, ale na przykład $f(1)=1$ i $f(-4)=2$ są większe.', 'B': 'To $f(1)$. Dla $x$ od $-4$ do $-3$ (bez $-3$) wartości są większe: $f(x)=2$.', 'D': 'Kropka $(1,5)$ jest pusta, więc $f(1)=1$; wartość $5$ funkcja przyjmuje dopiero na prawo od $1$.'},
  hint=['Obejrzyj tylko część wykresu nad argumentami od $-4$ do $1$.', 'Dla $x\\in[-4,-3)$ wartość jest równa $2$, a dla $x\\in[-3,1]$ wartości rosną od $-3$ do $1$.'],
  rozwiazanie='Dla $x\\in[-4,-3)$ mamy $f(x)=2$, a dla $x\\in[-3,1]$ wartości funkcji rosną od $-3$ do $1$. Największą wartością w przedziale $[-4,1]$ jest $2$.')

t('12.3', 'wybor', 1, 'II', 'V.4', WYB + '\n\nFunkcja $f$ jest malejąca w zbiorze', wstep=W12, rysunek=fig12(),
  opcje={'A': '$[-6,-3)$', 'B': '$[-3,1]$', 'C': '$(1,2]$', 'D': '$[2,5]$'}, poprawna='D',
  bledy={'A': 'W tym przedziale funkcja jest stała: $f(x)=2$.', 'B': 'W tym przedziale wykres się wznosi, więc funkcja jest rosnąca.', 'C': 'W tym przedziale funkcja jest stała: $f(x)=5$.'},
  hint=['Funkcja maleje tam, gdzie jej wykres opada, gdy idziemy w prawo.', 'Tylko jeden z czterech fragmentów wykresu opada.'],
  rozwiazanie='Wykres opada tylko nad przedziałem $[2,5]$: od punktu $(2,5)$ do punktu $(5,3)$.')

t('13', 'wybor', 1, 'II', 'V.5', 'Funkcja liniowa $f$ jest określona wzorem $f(x)=ax+b$, gdzie $a$ i $b$ są pewnymi liczbami rzeczywistymi. Na rysunku przedstawiono fragment wykresu funkcji $f$ w kartezjańskim układzie współrzędnych $(x,y)$.\n\n' + WYB + '\n\nLiczba $a$ oraz liczba $b$ we wzorze funkcji $f$ spełniają warunki:', rysunek=fig13(),
  opcje={'A': '$a>0$ i $b>0$', 'B': '$a>0$ i $b<0$', 'C': '$a<0$ i $b>0$', 'D': '$a<0$ i $b<0$'}, poprawna='C',
  bledy={'A': 'Prosta opada, więc współczynnik $a$ jest ujemny.', 'B': 'Prosta opada, więc $a<0$, a oś $Oy$ przecina powyżej zera, więc $b>0$.', 'D': 'Prosta przecina oś $Oy$ powyżej zera, więc $b>0$.'},
  hint=['Znak $a$ mówi, czy prosta się wznosi, czy opada.', '$b=f(0)$ to druga współrzędna punktu przecięcia prostej z osią $Oy$.'],
  rozwiazanie='Prosta opada, więc funkcja jest malejąca i $a<0$. Punkt przecięcia z osią $Oy$, czyli $(0,b)$, leży powyżej osi $Ox$, więc $b>0$.')

t('14', 'wybor', 1, 'II', 'V.11 V.8', 'Jednym z miejsc zerowych funkcji kwadratowej $f$ jest liczba $(-5)$. Pierwsza współrzędna wierzchołka paraboli, będącej wykresem funkcji $f$, jest równa $3$.\n\n' + WYB + '\n\nDrugim miejscem zerowym funkcji $f$ jest liczba',
  opcje={'A': '$11$', 'B': '$1$', 'C': '$(-1)$', 'D': '$(-13)$'}, poprawna='A',
  bledy={'B': 'Drugie miejsce zerowe leży na prawo od $3$.', 'C': 'To średnia liczb $-5$ i $3$. Średnią miejsc zerowych ma być liczba $3$.', 'D': 'Odległość $8$ odmierzona od $-5$ w lewo; trzeba ją odmierzyć od $3$ w prawo.'},
  hint=['Miejsca zerowe leżą symetrycznie po obu stronach osi symetrii paraboli $x=3$.', 'Liczba $-5$ jest odległa od $3$ o $8$.'],
  rozwiazanie='Osią symetrii paraboli jest prosta $x=3$. Liczba $-5$ jest odległa od $3$ o $8$, więc drugie miejsce zerowe to $3+8=11$. Sprawdzenie: $\\tfrac{-5+11}2=3$.')

t('15', 'wybor', 1, 'I', 'VI.1', 'Ciąg $(a_n)$ jest określony wzorem $a_n=2^n\\cdot(n+1)$ dla każdej liczby naturalnej $n\\ge1$.\n\n' + WYB + '\n\nWyraz $a_4$ jest równy',
  opcje={'A': '$64$', 'B': '$40$', 'C': '$48$', 'D': '$80$'}, poprawna='D',
  bledy={'A': 'To $2^4\\cdot4$; drugi czynnik to $n+1=5$.', 'B': 'To $2\\cdot4\\cdot5$, a $2^4=16$.', 'C': 'To $16\\cdot3$; drugi czynnik to $n+1=5$, a nie $n-1$.'},
  hint=['Podstaw $n=4$ w obu miejscach wzoru.', '$2^4\\cdot(4+1)$.'],
  rozwiazanie='$a_4=2^4\\cdot(4+1)=16\\cdot5=80$.')

t('16', 'wybor', 1, 'III', 'VI.7', 'Trzywyrazowy ciąg $(27,\\ 9,\\ a-1)$ jest geometryczny.\n\n' + WYB + '\n\nLiczba $a$ jest równa',
  opcje={'A': '$3$', 'B': '$0$', 'C': '$4$', 'D': '$2$'}, poprawna='C',
  bledy={'A': 'To trzeci wyraz ciągu, czyli $a-1$, a nie $a$.', 'B': 'Dla $a=0$ trzeci wyraz jest równy $-1$, a powinien być równy $3$.', 'D': 'Zamiast dodać $1$, odjęto je: z $a-1=3$ wynika $a=4$.'},
  hint=['Iloraz ciągu to $\\tfrac9{27}=\\tfrac13$.', 'Trzeci wyraz jest równy $9\\cdot\\tfrac13=3$.'],
  rozwiazanie='$q=\\tfrac{9}{27}=\\tfrac13$, więc trzeci wyraz jest równy $3$: $a-1=3$, $a=4$.')

t('17', 'otwarte', 2, 'III', 'VI.5 VI.7', 'Pan Stanisław spłacił pożyczkę w wysokości $8910$ zł w osiemnastu ratach. Każda kolejna rata była mniejsza od poprzedniej o $30$ zł.\n\n**Oblicz kwotę pierwszej raty. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: pierwsza rata to $750$ zł.'},
           {'pkt': 1, 'kryterium': 'Równanie z niewiadomą pierwszą ratą, np. $\\tfrac{2a_1+17\\cdot(-30)}2\\cdot18=8910$, albo zależność między pierwszą i ostatnią ratą, np. $a_{18}=a_1-17\\cdot30$.'}],
  uwagi=['Pomylenie ciągu arytmetycznego z geometrycznym daje $0$ pkt.', 'Potraktowanie kwoty $8910$ zł jako jednej z rat daje $0$ pkt.', 'Sam wynik $750$ zł, bez obliczeń, daje $1$ pkt.'],
  hint=['Raty tworzą ciąg arytmetyczny o różnicy $-30$. Kwota $8910$ to suma jego osiemnastu wyrazów.', '$\\tfrac{2a_1+17\\cdot(-30)}2\\cdot18=8910$.'],
  rozwiazanie='Raty tworzą ciąg arytmetyczny: $r=-30$, $S_{18}=8910$. $\\dfrac{2a_1+17\\cdot(-30)}2\\cdot18=8910$, $(2a_1-510)\\cdot9=8910$, $2a_1-510=990$, $a_1=750$. Pierwsza rata była równa $750$ zł.')

t('18', 'wybor', 1, 'III', 'VII.1', 'W kartezjańskim układzie współrzędnych $(x,y)$ zaznaczono kąt $\\alpha$ o wierzchołku w punkcie $O=(0,0)$. Jedno z ramion tego kąta pokrywa się z dodatnią półosią $Ox$, a drugie przechodzi przez punkt $P=(-3,1)$ (zobacz rysunek).\n\n' + WYB + '\n\nTangens kąta $\\alpha$ jest równy', rysunek=fig18(),
  opcje={'A': '$\\tfrac1{\\sqrt{10}}$', 'B': '$\\left(-\\tfrac3{\\sqrt{10}}\\right)$', 'C': '$\\left(-\\tfrac31\\right)$', 'D': '$\\left(-\\tfrac13\\right)$'}, poprawna='D',
  bledy={'A': 'To sinus kąta $\\alpha$: druga współrzędna podzielona przez odległość $|OP|=\\sqrt{10}$.', 'B': 'To cosinus kąta $\\alpha$: pierwsza współrzędna podzielona przez $|OP|=\\sqrt{10}$.', 'C': 'Odwrócony iloraz: tangens to $\\tfrac yx$, a nie $\\tfrac xy$.'},
  hint=['Dla punktu $P=(x,y)$ na ramieniu kąta: $\\operatorname{tg}\\alpha=\\tfrac yx$.', 'Tutaj $x=-3$, $y=1$.'],
  rozwiazanie='$\\operatorname{tg}\\alpha=\\dfrac yx=\\dfrac1{-3}=-\\dfrac13$. Znak się zgadza: tangens kąta rozwartego jest ujemny.')

t('19', 'wybor', 1, 'IV', 'VII.2', WYB + '\n\nDla każdego kąta ostrego $\\alpha$ wyrażenie $\\sin^4\\alpha+\\sin^2\\alpha\\cdot\\cos^2\\alpha$ jest równe',
  szerokie=1, opcje={'A': '$\\sin^2\\alpha$', 'B': '$\\sin^6\\alpha\\cdot\\cos^2\\alpha$', 'C': '$\\sin^4\\alpha+1$', 'D': '$\\sin^2\\alpha\\cdot(\\sin\\alpha+\\cos\\alpha)\\cdot(\\sin\\alpha-\\cos\\alpha)$'}, poprawna='A',
  bledy={'B': 'Składniki dodajemy, więc wykładników potęg nie wolno dodać.', 'C': 'Jedynce jest równa suma $\\sin^2\\alpha+\\cos^2\\alpha$, a nie iloczyn $\\sin^2\\alpha\\cdot\\cos^2\\alpha$.', 'D': 'W nawiasie zostaje suma $\\sin^2\\alpha+\\cos^2\\alpha$, a ten rozkład dotyczy różnicy kwadratów.'},
  hint=['Wyłącz przed nawias wspólny czynnik $\\sin^2\\alpha$.', 'W nawiasie: $\\sin^2\\alpha+\\cos^2\\alpha=1$.'],
  rozwiazanie='$\\sin^4\\alpha+\\sin^2\\alpha\\cos^2\\alpha=\\sin^2\\alpha\\left(\\sin^2\\alpha+\\cos^2\\alpha\\right)=\\sin^2\\alpha$.')

t('20', 'wybor', 1, 'II', 'VIII.4 VIII.12', 'W rombie o boku długości $6\\sqrt2$ kąt rozwarty ma miarę $150^\\circ$.\n\n' + WYB + '\n\nIloczyn długości przekątnych tego rombu jest równy',
  opcje={'A': '$24$', 'B': '$72$', 'C': '$36$', 'D': '$36\\sqrt2$'}, poprawna='B',
  bledy={'A': 'Sprawdź kwadrat boku: $(6\\sqrt2)^2=36\\cdot2=72$.', 'C': 'To pole rombu. Iloczyn przekątnych jest dwa razy większy.', 'D': 'Źle obliczony kwadrat boku: $(6\\sqrt2)^2=72$, a nie $36\\sqrt2$.'},
  hint=['Pole rombu można obliczyć na dwa sposoby: $a^2\\sin\\alpha$ oraz $\\tfrac12d_1d_2$.', '$P=(6\\sqrt2)^2\\cdot\\sin150^\\circ=72\\cdot\\tfrac12$.'],
  rozwiazanie='$P=(6\\sqrt2)^2\\cdot\\sin150^\\circ=72\\cdot\\tfrac12=36$. Z drugiej strony $P=\\tfrac12d_1d_2$, więc $d_1d_2=2\\cdot36=72$.')

t('21', 'wybor', 1, 'IV', 'VIII.5', 'Punkty $A$, $B$, $C$ leżą na okręgu o środku w punkcie $O$. Kąt $ACO$ ma miarę $70^\\circ$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta ostrego $ABC$ jest równa', rysunek=fig21(),
  opcje={'A': '$10^\\circ$', 'B': '$20^\\circ$', 'C': '$35^\\circ$', 'D': '$40^\\circ$'}, poprawna='B',
  bledy={'A': 'Kąt wpisany to połowa kąta środkowego $40^\\circ$, a nie jego czwarta część.', 'C': 'To połowa kąta $ACO$, który nie jest kątem środkowym.', 'D': 'To miara kąta środkowego $AOC$; kąt wpisany jest dwa razy mniejszy.'},
  hint=['Trójkąt $AOC$ jest równoramienny. Jaką miarę ma kąt $AOC$?', '$|\\sphericalangle AOC|=180^\\circ-2\\cdot70^\\circ$; kąt $ABC$ jest wpisany i oparty na tym samym łuku.'],
  rozwiazanie='$|OA|=|OC|$, więc $|\\sphericalangle OAC|=70^\\circ$ i $|\\sphericalangle AOC|=180^\\circ-140^\\circ=40^\\circ$. Kąt wpisany $ABC$ oparty na tym samym łuku ma miarę $\\tfrac{40^\\circ}2=20^\\circ$.')

t('22', 'otwarte', 2, 'IV', 'VIII.8 VIII.9', 'Trójkąty prostokątne $T_1$ i $T_2$ są podobne. Przyprostokątne trójkąta $T_1$ mają długości $5$ i $12$. Przeciwprostokątna trójkąta $T_2$ ma długość $26$.\n\n**Oblicz pole trójkąta $T_2$. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P_2=120$.'},
           {'pkt': 1, 'kryterium': 'Skala podobieństwa $k=2$ albo długości przyprostokątnych trójkąta $T_2$: $10$ i $24$, albo równanie pozwalające je obliczyć, np. $(12x)^2+(5x)^2=26^2$.'}],
  hint=['Oblicz przeciwprostokątną trójkąta $T_1$ z twierdzenia Pitagorasa.', 'Przeciwprostokątne mają długości $13$ i $26$, więc skala podobieństwa jest równa $2$.'],
  rozwiazanie='Przeciwprostokątna $T_1$: $\\sqrt{5^2+12^2}=13$. Skala podobieństwa: $k=\\tfrac{26}{13}=2$. Przyprostokątne $T_2$: $10$ i $24$, więc $P_2=\\tfrac12\\cdot10\\cdot24=120$.')

t('23', 'krotka', 1, 'IV', 'IX.1', 'W kartezjańskim układzie współrzędnych $(x,y)$ dane są proste $k$ oraz $l$ o równaniach $$k\\colon\\ y=\\frac23x\\qquad l\\colon\\ y=-\\frac32x+13$$\n\n**Dokończ zdanie. Wybierz odpowiedź A albo B oraz odpowiedź 1., 2. albo 3.**\n\nProste $k$ oraz $l$ … i przecinają się w punkcie $P$ o współrzędnych … .\n\n| | |\n|---|---|\n| **A.** są prostopadłe | **1.** $(-6,-4)$ |\n| **B.** nie są prostopadłe | **2.** $(6,4)$ |\n| | **3.** $(-6,4)$ |',
  luki=[luka('Litera (A albo B):', 'A', 'A', 'a'), luka('Numer (1, 2 albo 3):', '2', '2', '2.')],
  schemat=[{'pkt': 1, 'kryterium': 'Obie części odpowiedzi poprawne: A2.'}],
  bledy_luk={'1': {'B': 'Iloczyn współczynników kierunkowych: $\\tfrac23\\cdot\\left(-\\tfrac32\\right)=-1$, więc proste są prostopadłe.'},
             '2': {'1': 'Punkt $(-6,-4)$ leży na prostej $k$, ale nie na $l$: $-\\tfrac32\\cdot(-6)+13=22$.', '3': 'Punkt $(-6,4)$ nie leży na prostej $k$: $\\tfrac23\\cdot(-6)=-4$.'}},
  hint=['Pomnóż współczynniki kierunkowe obu prostych.', 'Punkt przecięcia spełnia oba równania: $\\tfrac23x=-\\tfrac32x+13$. Pomnóż je przez $6$.'],
  rozwiazanie='$\\tfrac23\\cdot\\left(-\\tfrac32\\right)=-1$, więc proste są prostopadłe. $\\tfrac23x=-\\tfrac32x+13\\Rightarrow4x=-9x+78\\Rightarrow x=6$, $y=4$. Odpowiedź A2.')

t('24', 'wybor', 1, 'III', 'IX.1 IX.2', 'W kartezjańskim układzie współrzędnych $(x,y)$ dana jest prosta $k$ o równaniu $y=-\\dfrac13x+2$.\n\n' + WYB + '\n\nProsta o równaniu $y=ax+b$ jest równoległa do prostej $k$ i przechodzi przez punkt $P=(3,5)$, gdy',
  szerokie=1, opcje={'A': '$a=3$ i $b=4$.', 'B': '$a=-\\tfrac13$ i $b=4$.', 'C': '$a=3$ i $b=-4$.', 'D': '$a=-\\tfrac13$ i $b=6$.'}, poprawna='D',
  bledy={'A': 'Liczba $3$ to współczynnik prostej prostopadłej; prosta równoległa ma ten sam współczynnik $-\\tfrac13$.', 'B': 'Błąd znaku: $5=-\\tfrac13\\cdot3+b=-1+b$, więc $b=6$.', 'C': 'To prosta prostopadła do $k$ przechodząca przez punkt $P$.'},
  hint=['Proste równoległe mają równe współczynniki kierunkowe.', 'Podstaw współrzędne punktu $P$: $5=-\\tfrac13\\cdot3+b$.'],
  rozwiazanie='Prosta równoległa do $k$ ma współczynnik $a=-\\tfrac13$. Punkt $P=(3,5)$ leży na niej, więc $5=-1+b$ i $b=6$.')

t('25', 'wybor', 1, 'II', 'X.3 VII.4', 'Dany jest graniastosłup prawidłowy czworokątny, w którym krawędź podstawy ma długość $15$. Przekątna graniastosłupa jest nachylona do płaszczyzny podstawy pod kątem $\\alpha$ takim, że $\\cos\\alpha=\\dfrac{\\sqrt2}3$.\n\n' + WYB + '\n\nDługość przekątnej tego graniastosłupa jest równa',
  opcje={'A': '$15\\sqrt2$', 'B': '$45$', 'C': '$5\\sqrt2$', 'D': '$10$'}, poprawna='B',
  bledy={'A': 'To przekątna podstawy; przekątna graniastosłupa jest od niej dłuższa.', 'C': 'Taka przekątna byłaby krótsza od krawędzi podstawy.', 'D': 'Przekątna podstawy pomnożona przez cosinus zamiast podzielona: $15\\sqrt2\\cdot\\tfrac{\\sqrt2}3=10$.'},
  hint=['Przekątna graniastosłupa, przekątna podstawy i krawędź boczna tworzą trójkąt prostokątny.', '$\\cos\\alpha=\\tfrac{15\\sqrt2}{d}=\\tfrac{\\sqrt2}3$.'],
  rozwiazanie='Podstawą jest kwadrat o boku $15$, więc jego przekątna ma długość $15\\sqrt2$. W trójkącie prostokątnym $\\cos\\alpha=\\dfrac{15\\sqrt2}{d}=\\dfrac{\\sqrt2}{3}$, zatem $d=45$.')

t('26', 'otwarte', 4, 'III', 'X.2 X.5', 'Dany jest ostrosłup prawidłowy czworokątny. Wysokość ściany bocznej tego ostrosłupa jest nachylona do płaszczyzny podstawy pod kątem $30^\\circ$ i ma długość równą $6$ (zobacz rysunek).\n\n**Oblicz objętość i pole powierzchni całkowitej tego ostrosłupa. Zapisz obliczenia.**', rysunek=fig26(),
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna metoda i oba wyniki: $V=108$ oraz $P_c=108+72\\sqrt3$.'},
           {'pkt': 3, 'kryterium': 'Objętość $V=108$ albo pole $P_c=108+72\\sqrt3$ razem z wysokością $H=3$.'},
           {'pkt': 2, 'kryterium': 'Krawędź podstawy $a=6\\sqrt3$ oraz wysokość ostrosłupa $H=3$; albo samo pole $P_c=108+72\\sqrt3$.'},
           {'pkt': 1, 'kryterium': 'Krawędź podstawy $a=6\\sqrt3$ albo wysokość ostrosłupa $H=3$.'}],
  uwagi=['Przyjęcie bez uzasadnienia, że ściana boczna jest trójkątem równobocznym, daje $0$ pkt.'],
  hint=['Narysuj trójkąt prostokątny: wysokość ostrosłupa $H$, odcinek od środka podstawy do środka krawędzi ($\\tfrac a2$) i wysokość ściany bocznej ($6$).', '$H=6\\sin30^\\circ=3$, $\\tfrac a2=6\\cos30^\\circ=3\\sqrt3$.'],
  rozwiazanie='$H=6\\sin30^\\circ=3$, $\\tfrac a2=6\\cos30^\\circ=3\\sqrt3$, więc $a=6\\sqrt3$. $P_p=a^2=108$. $V=\\tfrac13\\cdot108\\cdot3=108$. $P_b=4\\cdot\\tfrac12\\cdot6\\sqrt3\\cdot6=72\\sqrt3$. $P_c=108+72\\sqrt3$.')

t('27', 'wybor', 1, 'II', 'SP-XI.1', 'W pewnym ostrosłupie prawidłowym stosunek liczby $W$ wszystkich wierzchołków do liczby $K$ wszystkich krawędzi jest równy $\\dfrac WK=\\dfrac35$.\n\n' + WYB + '\n\nPodstawą tego ostrosłupa jest',
  opcje={'A': 'kwadrat.', 'B': 'pięciokąt foremny.', 'C': 'sześciokąt foremny.', 'D': 'siedmiokąt foremny.'}, poprawna='B',
  bledy={'A': 'Dla kwadratu $W=5$, $K=8$, a $\\tfrac58\\ne\\tfrac35$.', 'C': 'Dla sześciokąta $W=7$, $K=12$, a $\\tfrac7{12}\\ne\\tfrac35$.', 'D': 'Dla siedmiokąta $W=8$, $K=14$, a $\\tfrac8{14}\\ne\\tfrac35$.'},
  hint=['Ile wierzchołków i ile krawędzi ma ostrosłup, którego podstawą jest $n$-kąt?', '$W=n+1$, $K=2n$.'],
  rozwiazanie='Dla ostrosłupa o podstawie $n$-kąta $W=n+1$, $K=2n$. $\\dfrac{n+1}{2n}=\\dfrac35\\Rightarrow5n+5=6n\\Rightarrow n=5$. Podstawą jest pięciokąt foremny.')

t('28', 'wybor', 1, 'III', 'XI.2', WYB + '\n\nWszystkich liczb naturalnych pięciocyfrowych, w których zapisie dziesiętnym występują tylko cyfry $0$, $5$, $7$ (np. $57\\,075$, $55\\,555$), jest',
  opcje={'A': '$5^3$', 'B': '$2\\cdot4^3$', 'C': '$2\\cdot3^4$', 'D': '$3^5$'}, poprawna='C',
  bledy={'A': 'Zamienione role liczb, a do tego pierwszą cyfrą nie może być $0$.', 'B': 'Na każdym z czterech ostatnich miejsc są $3$ możliwości, więc mnożymy $3\\cdot3\\cdot3\\cdot3=3^4$.', 'D': 'Policzone też zapisy zaczynające się od $0$, a one nie są liczbami pięciocyfrowymi.'},
  hint=['Jakie cyfry mogą stać na pierwszym miejscu?', 'Na pierwszym miejscu $2$ możliwości, na każdym z czterech pozostałych $3$.'],
  rozwiazanie='Pierwszą cyfrą może być $5$ albo $7$ (2 możliwości), a każdą z czterech pozostałych: $0$, $5$ albo $7$ (3 możliwości). Razem $2\\cdot3^4=162$.')

SK, CE = [2, 4, 2, 5, 3], ['5,05', '5,60', '5,70', '6,00', '6,30']
t('29', 'uzupelnij', 2, 'I', 'XII.2', 'Na diagramie poniżej przedstawiono ceny pomidorów w szesnastu wybranych sklepach.\n\n**Uzupełnij zdania.** Wpisz przy każdym z nich właściwą odpowiedź, wybraną spośród oznaczonych literami A–E.\n\nA.\u00a0$5{,}80$\u00a0zł · B.\u00a0$5{,}73$\u00a0zł · C.\u00a0$5{,}85$\u00a0zł · D.\u00a0$6{,}00$\u00a0zł · E.\u00a0$5{,}70$\u00a0zł', rysunek=bar_chart(SK, CE, 6, 'cena za 1 kg pomidorów (w zł)', 'liczba|sklepów'),
  luki=[luka('Mediana ceny kilograma pomidorów w tych wybranych sklepach jest równa', 'C', 'C', 'c'), luka('Średnia cena kilograma pomidorów w tych wybranych sklepach jest równa', 'A', 'A', 'a')],
  schemat=[{'pkt': 2, 'kryterium': 'Dwie poprawne odpowiedzi: C oraz A.'}, {'pkt': 1, 'kryterium': 'Jedna poprawna odpowiedź.'}],
  bledy_luk={'1': {'E': 'To środkowa z pięciu cen na osi albo ósma cena w szeregu. Sklepów jest $16$, więc bierzemy średnią ósmej i dziewiątej ceny.', 'D': 'To najczęstsza cena (dominanta), a zarazem dziewiąta w szeregu. Mediana to średnia ósmej i dziewiątej ceny.', 'A': 'To średnia cena. Medianę znajdujemy w środku uporządkowanego szeregu.', 'B': 'To średnia pięciu cen z osi, a pytanie dotyczy mediany cen w szesnastu sklepach.'},
             '2': {'B': 'To średnia pięciu cen z osi, bez uwzględnienia liczby sklepów.', 'C': 'To mediana. Średnią liczymy, dzieląc sumę wszystkich szesnastu cen przez $16$.', 'D': 'To najczęstsza cena (dominanta).', 'E': 'To środkowa cena na osi diagramu, a nie średnia.'}},
  hint=['Sklepów jest $16$, więc mediana to średnia ósmej i dziewiątej ceny w uporządkowanym szeregu.', 'Średnia ważona: $\\tfrac{2\\cdot5{,}05+4\\cdot5{,}60+2\\cdot5{,}70+5\\cdot6{,}00+3\\cdot6{,}30}{16}$.'],
  rozwiazanie='Narastająco: $2$, $6$, $8$, $13$, $16$, więc ósma cena to $5{,}70$ zł, a dziewiąta $6{,}00$ zł. Mediana: $\\tfrac{5{,}70+6{,}00}2=5{,}85$ zł (C). Średnia: $\\tfrac{10{,}10+22{,}40+11{,}40+30+18{,}90}{16}=\\tfrac{92{,}80}{16}=5{,}80$ zł (A).')

t('30', 'otwarte', 2, 'III', 'XII.1', 'Ze zbioru ośmiu liczb $\\{2,3,4,5,6,7,8,9\\}$ losujemy ze zwracaniem kolejno dwa razy po jednej liczbie.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że iloczyn wylosowanych liczb jest podzielny przez $15$. Zapisz obliczenia.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $P(A)=\\tfrac6{64}$ (czyli $\\tfrac3{32}$).'},
           {'pkt': 1, 'kryterium': 'Liczba wszystkich zdarzeń elementarnych $|\\Omega|=8\\cdot8=64$ (albo ich wypisanie, tabela, pełne drzewo) albo wszystkie zdarzenia sprzyjające: $(3,5),(5,3),(5,6),(6,5),(5,9),(9,5)$.'}],
  uwagi=['Same liczby $6$ lub $64$, bez wyjaśnienia, co oznaczają, dają $0$ pkt.'],
  hint=['Iloczyn dzieli się przez $15$, gdy dzieli się przez $3$ i przez $5$.', 'Jedną z liczb musi być $5$, a drugą wielokrotność trójki: $3$, $6$ albo $9$.'],
  rozwiazanie='$|\\Omega|=8\\cdot8=64$. Iloczyn dzieli się przez $15=3\\cdot5$, gdy jedną z liczb jest $5$, a drugą $3$, $6$ albo $9$: $(3,5),(5,3),(5,6),(6,5),(5,9),(9,5)$. Zatem $|A|=6$ i $P(A)=\\dfrac6{64}=\\dfrac3{32}$.')

W31 = 'Właściciel pewnej apteki przeanalizował dane dotyczące liczby obsługiwanych klientów z $30$ kolejnych dni. Przyjmijmy, że liczbę $L$ obsługiwanych klientów $n$-tego dnia opisuje funkcja $$L(n)=-n^2+22n+279$$ gdzie $n$ jest liczbą naturalną spełniającą warunki $n\\ge1$ i $n\\le30$.'
t('31.1', 'pf', 1, 'I', 'V.2 V.3', PF, wstep=W31,
  stwierdzenia=['Łączna liczba klientów obsłużonych w czasie wszystkich analizowanych dni jest równa $L(30)$.', 'W trzecim dniu analizowanego okresu obsłużono $336$ klientów.'], poprawna='FP',
  bledy_pf={'1': '$L(30)$ to liczba klientów obsłużonych tylko trzydziestego dnia.', '2': '$L(3)=-9+66+279=336$.'},
  hint=['Co oznacza liczba $L(n)$: klientów z jednego dnia czy ze wszystkich dni do $n$-tego?', 'Oblicz $L(3)=-3^2+22\\cdot3+279$.'],
  rozwiazanie='$L(30)$ to liczba klientów obsłużonych trzydziestego dnia, a nie łącznie (F). $L(3)=-9+66+279=336$ (P).')

t('31.2', 'otwarte', 2, 'III', 'XIII V.11', '**Którego dnia analizowanego okresu w aptece obsłużono największą liczbę klientów? Oblicz liczbę klientów obsłużonych tego dnia. Zapisz obliczenia.**', wstep=W31,
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i oba wyniki: jedenasty dzień i $400$ klientów.'},
           {'pkt': 1, 'kryterium': 'Jeden z wyników ($11$ albo $400$) otrzymany poprawną metodą albo postać kanoniczna $L(n)=-(n-11)^2+400$.'}],
  uwagi=['Sam zapis $L(11)=400$, bez uzasadnienia, że to wartość największa, daje $1$ pkt.'],
  hint=['Wykresem funkcji $y=-x^2+22x+279$ jest parabola o ramionach skierowanych w dół. Gdzie przyjmuje wartość największą?', '$p=\\dfrac{-22}{2\\cdot(-1)}=11$; sprawdź, czy $11$ należy do dziedziny.'],
  rozwiazanie='$p=\\dfrac{-22}{2\\cdot(-1)}=11$. Liczba $11$ jest naturalna i leży między $1$ a $30$, a współczynnik przy $n^2$ jest ujemny, więc $L$ ma dla $n=11$ wartość największą: $L(11)=-121+242+279=400$. Najwięcej klientów, $400$, obsłużono jedenastego dnia.')


# ---------- sprawdzenie wyników (klucz CKE, wersja A) ----------
K = {z['nr']: z for z in A.T}
KLUCZ = dict(zip('1 2 4 5 6 7 8 10 12.1 12.2 12.3 13 14 15 16 18 19 20 21 24 25 27 28 31.1'.split(), 'B A D A C D A D A C D C A D C D A B B D B B C FP'.split()))
for nr, p in KLUCZ.items(): assert K[nr]['poprawna'] == p, nr
assert sum(z['pkt'] for z in A.T) == 46 and len(A.T) == 34
R = [Fr(i, 6) for i in range(-60, 61)]
assert all((abs(x - Fr(3, 2)) >= Fr(7, 2)) == (x <= -2 or x >= 5) for x in R)
assert Fr(-3, 2) ** 3 == Fr(-27, 16) * 2
assert all(((2 * n + 1) ** 2 - 1) % 8 == 0 and (2 * n + 1) ** 2 - 1 == 4 * n * (n + 1) for n in range(1, 200))
assert abs(math.log(27, 9) + math.log(3, 9) - 2) < 1e-12
assert all((2 * a - 3) ** 2 - (2 * a + 3) ** 2 == -24 * a for a in R)
assert all((-2 * (x + 3) <= (2 - x) / 3) == (x >= -4) for x in R)
assert abs(math.sqrt(2) ** 2 - 2) < 1e-12 and all((x * x - 2) * (x + 3) != 0 for x in (3, 2)) and abs((3 - 2) * (math.sqrt(3) + 3)) > 1
assert all((x + 1) * (x - 1) ** 2 != 0 for x in R if x not in (1, -1))
W = lambda x: 3 * x ** 3 - 2 * x ** 2 - 12 * x + 8
assert W(-2) == W(Fr(2, 3)) == W(2) == 0 and all(W(x) == (3 * x - 2) * (x * x - 4) for x in range(-5, 6))
assert -1 + 2 == 2 * 1 - 1 == 1
assert 2 * (10 + 5) == 30 and 10 - 5 == 5   # a = 10, b = 5 spełnia C i E, a nie pozostałe układy
assert [n for n, w in dict(A=2 * 50 == 30, B=25 == 30, C=2 * 15 == 30 and 5 == 10 - 5, D=30 == 30 and 5 == 50, E=30 == 30 and 10 - 5 == 5, F=15 == 30).items() if w] == ['C', 'E']
X12 = [Fr(i, 12) for i in range(-96, 97)]
D12 = [x for x in X12 if f12(x) is not None]; assert min(D12) == -6 and max(D12) == 5 and all(-6 <= x <= 5 for x in D12) and len(D12) == 11 * 12 + 1
assert max(f12(x) for x in X12 if -4 <= x <= 1) == 2 and f12(-3) == -3 and f12(1) == 1 and f12(2) == 5 and f12(5) == 3
mal = lambda a, b, la=True, lb=True: all(f12(x) > f12(y) for x, y in zip(*(lambda z: (z, z[1:]))([x for x in X12 if (a <= x if la else a < x) and (x <= b if lb else x < b)])))
assert [mal(-6, -3, lb=False), mal(-3, 1), mal(1, 2, la=False), mal(2, 5)] == [False, False, False, True]
assert Fr(-5 + 11, 2) == 3 and 2 ** 4 * 5 == 80 and 27 * (4 - 1) == 9 * 9
assert sum(750 - 30 * i for i in range(18)) == 8910
assert Fr(1, -3) == Fr(-1, 3)
al = 0.7; assert abs(math.sin(al) ** 4 + (math.sin(al) * math.cos(al)) ** 2 - math.sin(al) ** 2) < 1e-15
a20, h = 6 * math.sqrt(2), math.radians(75); assert abs(2 * a20 * math.sin(h) * 2 * a20 * math.cos(h) - 72) < 1e-9
assert (180 - 2 * 70) / 2 == 20
assert math.hypot(5, 12) == 13 and math.hypot(10, 24) == 26 and 10 * 24 / 2 == 120
assert Fr(2, 3) * Fr(-3, 2) == -1 and Fr(2, 3) * 6 == 4 == Fr(-3, 2) * 6 + 13
assert Fr(-1, 3) * 3 + 6 == 5
assert abs(15 * math.sqrt(2) / 45 - math.sqrt(2) / 3) < 1e-12
H, a = 6 * math.sin(math.pi / 6), 12 * math.cos(math.pi / 6); assert abs(a * a * H / 3 - 108) < 1e-9 and abs(a * a + 4 * a * 6 / 2 - 108 - 72 * math.sqrt(3)) < 1e-9
assert [n for n in range(3, 50) if Fr(n + 1, 2 * n) == Fr(3, 5)] == [5]
assert sum(set(str(n)) <= set('057') for n in range(10000, 100000)) == 2 * 3 ** 4 == 162
ceny = [Fr(c.replace(',', '.')) for c, n in zip(CE, SK) for _ in range(n)]; assert len(ceny) == 16 and median(ceny) == Fr('5.85') and mean(ceny) == Fr('5.80') and mean(Fr(c.replace(',', '.')) for c in CE) == Fr('5.73')
assert [p for p in product(range(2, 10), repeat=2) if p[0] * p[1] % 15 == 0] == [(3, 5), (5, 3), (5, 6), (5, 9), (6, 5), (9, 5)]
L = lambda n: -n * n + 22 * n + 279; assert L(3) == 336 and max(range(1, 31), key=L) == 11 and L(11) == 400 and all(L(n) == -(n - 11) ** 2 + 400 for n in range(1, 31))

A.zapisz()
