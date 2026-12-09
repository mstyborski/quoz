#!/usr/bin/env python3
"""Arkusz PR maj 2021 (formuła 2015) → matura/data/arkusze/PR-2021-05S.json.
Treść i zasady oceniania: CKE (EMAP-R0-100-2105). Wymagania przypisane do podstawy z 2024 r.
Podpowiedzi, diagnozy błędów, rozwiązania skrócone i rysunki: Q Matura."""
import math
from fractions import Fraction as Fr
from wspolne import Arkusz, luka
from rysunki import Svg, Graph

A = Arkusz('PR-2021-05S', 'Matura PR formuła 2015, maj 2021', 'CKE, egzamin maturalny z matematyki (formuła 2015), poziom rozszerzony, maj 2021, zad. ', poziom='PR', kolejnosc=9.1)
t = A.task


def fig2():
    g = Graph(-10, 10, -1, 3, u=16, labels=False); f = lambda x: (abs(math.cos(x)) - 2) / (math.cos(x) - 2)
    g.fn(f, -10, 10, n=400)
    for k, lab in ((-3, '−3π'), (-2, '−2π'), (-1, '−π'), (1, 'π'), (2, '2π'), (3, '3π')):
        q = g.P(k * math.pi, 0); g.text((q[0], q[1] + 14), lab, italic=False, size=10)
    for y in (1, 2, 3):
        q = g.P(0, y); g.text((q[0] - 8, q[1] + 4), str(y), italic=False, size=10)
    return g.svg()


def fig8():
    s = Svg(260, 230); A_, B_, C = (25, 205), (235, 205), (130, 23)
    D = (A_[0] + 2 / 3 * (B_[0] - A_[0]), 205); E = (A_[0] + 1 / 3 * (C[0] - A_[0]), A_[1] + 1 / 3 * (C[1] - A_[1]))
    s.poly([A_, B_, C]); s.line(C, D); s.line(B_, E)
    # P – przecięcie CD i BE
    def inter(p1, p2, p3, p4):
        x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4; d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        tt = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d; return (x1 + tt * (x2 - x1), y1 + tt * (y2 - y1))
    P = inter(C, D, B_, E)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B_, 'B', 10, 14), (C, 'C', 0, -8), (D, 'D', 0, 16), (E, 'E', -12, 0), (P, 'P', 8, -6)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


t('1', 'wybor', 1, 'II', 'VII.R5', 'Różnica $\\cos^2165^\\circ-\\sin^2165^\\circ$ jest równa',
  opcje={'A': '$-1$', 'B': '$-\\frac{\\sqrt3}2$', 'C': '$-\\frac12$', 'D': '$\\frac{\\sqrt3}2$'}, poprawna='D',
  bledy={'A': 'To byłoby $\\cos180^\\circ$; tymczasem $2\\cdot165^\\circ=330^\\circ$.', 'B': '$\\cos330^\\circ=\\cos30^\\circ\\gt0$ (IV ćwiartka).', 'C': 'Wzór $\\cos^2\\alpha-\\sin^2\\alpha=\\cos2\\alpha$; $\\cos330^\\circ=\\frac{\\sqrt3}2$.'},
  hint=['$\\cos^2\\alpha-\\sin^2\\alpha=\\cos2\\alpha$.', '$\\cos330^\\circ=\\cos(360^\\circ-30^\\circ)$.'], rozwiazanie='$\\cos330^\\circ=\\cos30^\\circ=\\frac{\\sqrt3}2$.')

t('2', 'wybor', 1, 'II', 'VII.R2', 'Na rysunku przedstawiono fragment wykresu funkcji $f$ określonej dla każdej liczby rzeczywistej $x$. Jeden spośród podanych wzorów jest wzorem tej funkcji. Wskaż wzór funkcji $f$.', rysunek=fig2(),
  opcje={'A': '$f(x)=\\dfrac{\\cos x+1}{|\\cos x|+1}$', 'B': '$f(x)=\\dfrac{\\sin x+1}{|\\sin x|+1}$', 'C': '$f(x)=\\dfrac{|\\cos x|-2}{\\cos x-2}$', 'D': '$f(x)=\\dfrac{|\\sin x|-2}{\\sin x-2}$'}, poprawna='C',
  bledy={'A': 'Dla $\\cos x=-1$ ta funkcja ma wartość $0$, a na wykresie najmniejsza wartość jest dodatnia.', 'B': 'Wykres jest symetryczny względem osi $Oy$ (stały przy $x=0$), a ta funkcja ma wartość $1$ dla $\\sin x\\ge0$ – przedziały $[0,\\pi]$.', 'D': 'Funkcja z $\\sin x$ byłaby stała na $[0,\\pi]$, a wykres jest stały na przedziałach wokół $0$, $2\\pi$, …'},
  hint=['Gdzie funkcja jest stała i równa $1$? Wokół $x=0$, czyli tam, gdzie $\\cos x\\ge0$.', 'Sprawdź wartość w $x=\\pi$: na wykresie około $\\frac13$.'],
  rozwiazanie='Dla $\\cos x\\ge0$: $\\frac{\\cos x-2}{\\cos x-2}=1$; dla $\\cos x=-1$: $\\frac{1-2}{-3}=\\frac13$ – zgodnie z wykresem.')

t('3', 'wybor', 1, 'II', 'II.1', 'Wielomian $W(x)=x^4+81$ jest podzielny przez',
  opcje={'A': '$x-3$', 'B': '$x^2+9$', 'C': '$x^2-3\\sqrt2x+9$', 'D': '$x^2+3\\sqrt2x-9$'}, poprawna='C',
  bledy={'A': '$W(3)=162\\ne0$, więc $3$ nie jest pierwiastkiem.', 'B': '$(x^2+9)^2=x^4+18x^2+81$ – to nie $W$.', 'D': 'Wyraz wolny czynnika musi być dodatni ($9\\cdot9=81$).'},
  hint=['Uzupełnij do kwadratu: $x^4+81=(x^2+9)^2-18x^2$.', 'Różnica kwadratów: $(x^2+9)^2-(3\\sqrt2x)^2$.'], rozwiazanie='$x^4+81=(x^2-3\\sqrt2x+9)(x^2+3\\sqrt2x+9)$.')

t('4', 'wybor', 1, 'II', 'III.R4', 'Liczba różnych pierwiastków równania $3x+|x-4|=0$ jest równa',
  opcje={'A': '$0$', 'B': '$1$', 'C': '$2$', 'D': '$3$'}, poprawna='B',
  bledy={'A': 'Dla $x\\lt4$: $3x+4-x=0$, $x=-2$ – to jest rozwiązanie.', 'C': 'Dla $x\\ge4$ dostajemy $x=1$, które nie należy do przedziału.', 'D': 'Równanie liniowe w każdym przedziale ma co najwyżej jedno rozwiązanie.'},
  hint=['Rozważ $x\\ge4$ i $x\\lt4$.', 'Sprawdź, czy rozwiązanie należy do rozważanego przedziału.'], rozwiazanie='$x\\ge4$: $4x-4=0$, $x=1$ – odpada. $x\\lt4$: $2x+4=0$, $x=-2$. Jeden pierwiastek.')

t('5', 'krotka', 2, 'II', 'VI.R1', '**Oblicz granicę** $$\\lim_{n\\to\\infty}\\frac{(3n+2)^2-(1-2n)^2}{(2n-1)^2}.$$ Wpisz kolejno cyfrę jedności i pierwsze dwie cyfry po przecinku skończonego rozwinięcia dziesiętnego wyniku.',
  luki=[luka('Cyfra jedności i dwie cyfry po przecinku:', '125', '125', '1,25')], bledy_luk={'1': {'225': 'Odejmujemy kwadraty: $9-4=5$, nie $9+4$.', '325': 'Licznik ma współczynnik $9-4=5$ przy $n^2$.'}},
  schemat=[{'pkt': 2, 'kryterium': 'Poprawne cyfry: $1$, $2$, $5$ (granica $\\frac54$).'}],
  hint=['Rozwiń kwadraty i porównaj współczynniki przy $n^2$.', 'Licznik: $5n^2+\\ldots$, mianownik: $4n^2+\\ldots$.'], rozwiazanie='$\\frac{5n^2+16n+3}{4n^2-4n+1}\\to\\frac54=1{,}25$.')

t('6', 'otwarte', 3, 'IV', 'I.9 I.R', 'Niech $\\log_218=c$. **Wykaż, że** $\\log_34=\\dfrac{4}{c-1}$.',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Postać $\\log_34=\\frac{4}{\\log_29}$ (lub $\\frac{2}{\\log_23}$) oraz $\\log_29=c-1$.'}, {'pkt': 1, 'kryterium': 'Zamiana podstawy: $\\log_34=\\frac{\\log_24}{\\log_23}$.'}],
  odpowiedz='dowód', hint=['$\\log_34=\\frac{2}{\\log_23}=\\frac{4}{\\log_29}$.', '$\\log_29=\\log_218-\\log_22=c-1$.'], rozwiazanie='$\\log_34=\\frac{\\log_24}{\\log_23}=\\frac4{2\\log_23}=\\frac4{\\log_29}=\\frac4{c-1}$.')

t('7', 'otwarte', 3, 'II', 'III.R6', '**Rozwiąż nierówność** $$\\frac{2x-1}{1-x}\\le\\frac{2+2x}{5x}.$$',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $x\\in\\left(-\\infty,-\\frac14\\right]\\cup\\left(0,\\frac23\\right]\\cup(1,+\\infty)$.'}, {'pkt': 2, 'kryterium': 'Postać $\\frac{12x^2-5x-2}{5x(1-x)}\\le0$ (lub iloczynowa) z dziedziną.'},
           {'pkt': 1, 'kryterium': 'Dziedzina $x\\ne0$, $x\\ne1$ i sprowadzenie do wspólnego mianownika.'}],
  uwagi=['Mnożenie nierówności przez wyrażenie o nieznanym znaku: 0 pkt.'],
  odpowiedz='$x\\in\\left(-\\infty,-\\frac14\\right]\\cup\\left(0,\\frac23\\right]\\cup(1,+\\infty)$', hint=['Przenieś wszystko na lewą stronę i sprowadź do wspólnego mianownika $5x(1-x)$ – nie mnóż przez wyrażenie o nieznanym znaku.', 'Licznik: $12x^2-5x-2=12\\left(x-\\frac23\\right)\\left(x+\\frac14\\right)$.'],
  rozwiazanie='$\\frac{12x^2-5x-2}{5x(1-x)}\\le0\\iff12\\left(x-\\frac23\\right)\\left(x+\\frac14\\right)\\cdot5x(1-x)\\le0$, $x\\ne0,1$.')

t('8', 'otwarte', 3, 'IV', 'VIII.11 VII.3', 'Dany jest trójkąt równoboczny $ABC$. Na bokach $AB$ i $AC$ wybrano punkty – odpowiednio – $D$ i $E$ takie, że $|BD|=|AE|=\\frac13|AB|$. Odcinki $CD$ i $BE$ przecinają się w punkcie $P$.\n\n**Wykaż, że** pole trójkąta $DBP$ jest $21$ razy mniejsze od pola trójkąta $ABC$.', rysunek=fig8(),
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Podobieństwo trójkątów $DBP$ i $DCB$ ze skalą $\\frac1{\\sqrt7}$ albo $|DP|=\\frac{|CD|}7$.'},
           {'pkt': 1, 'kryterium': 'Przystawanie trójkątów $ABE$ i $BCD$ albo $|CD|=\\sqrt7\\,|BD|$.'}],
  odpowiedz='dowód', hint=['Trójkąty $ABE$ i $BCD$ są przystające (bkb), więc $|\\sphericalangle DBP|=|\\sphericalangle DCB|$.', 'Trójkąt $DBP$ jest podobny do $DCB$; $|CD|^2=a^2+9a^2-3a^2=7a^2$ przy $|BD|=a$.'],
  rozwiazanie='Skala podobieństwa $DBP\\sim DCB$: $\\frac{a}{\\sqrt7a}$, więc $P_{DBP}=\\frac17P_{DCB}=\\frac17\\cdot\\frac13P_{ABC}=\\frac1{21}P_{ABC}$.')

t('9', 'otwarte', 4, 'III', 'XII.R1', 'Ze zbioru wszystkich liczb naturalnych czterocyfrowych losujemy jedną liczbę.\n\n**Oblicz prawdopodobieństwo, że wylosowana liczba jest podzielna przez $15$, jeśli wiadomo, że jest podzielna przez $18$.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac15$.'}, {'pkt': 3, 'kryterium': 'Obliczenie $|B|=500$ i $|A\\cap B|=100$.'}, {'pkt': 2, 'kryterium': 'Zauważenie, że $A\\cap B$ to liczby podzielne przez $90$, i jedna z liczebności.'},
           {'pkt': 1, 'kryterium': 'Zapis prawdopodobieństwa warunkowego $P(A|B)=\\frac{|A\\cap B|}{|B|}$ albo $|\\Omega|=9000$.'}],
  odpowiedz='$\\frac15$', hint=['Podzielne przez $15$ i przez $18$ to podzielne przez $\\text{NWW}(15,18)=90$.', 'Policz wielokrotności $18$ i $90$ wśród liczb od $1000$ do $9999$.'],
  rozwiazanie='Wielokrotności $18$: od $1008$ do $9990$ – $500$ liczb. Wielokrotności $90$: od $1080$ do $9990$ – $100$ liczb. $P=\\frac{100}{500}=\\frac15$.')

t('10', 'otwarte', 4, 'III', 'IX.R1 IX.R4', 'Prosta przechodząca przez punkty $A=(8,-6)$ i $B=(5,15)$ jest styczna do okręgu o środku $O=(0,0)$.\n\n**Oblicz promień tego okręgu i współrzędne punktu styczności okręgu z prostą $AB$.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $r=5\\sqrt2$, punkt styczności $(7,1)$.'}, {'pkt': 3, 'kryterium': 'Promień i równanie prostej prostopadłej przez $O$: $y=\\frac17x$.'},
           {'pkt': 2, 'kryterium': 'Promień $r=5\\sqrt2$.'}, {'pkt': 1, 'kryterium': 'Równanie prostej $AB$: $7x+y-50=0$.'}],
  odpowiedz='$r=5\\sqrt2$, punkt $(7,1)$', hint=['Promień to odległość $O$ od prostej $AB$.', 'Punkt styczności to rzut $O$ na prostą $AB$.'],
  rozwiazanie='$AB$: $y=-7x+50$, $r=\\frac{50}{\\sqrt{50}}=5\\sqrt2$. Prosta $y=\\frac17x$ przecina $AB$ w $(7,1)$.')

t('11', 'otwarte', 5, 'III', 'III.R3 III.R5', '**Wyznacz wszystkie wartości parametru $m$, dla których trójmian kwadratowy** $4x^2-2(m+1)x+m$ **ma dwa różne pierwiastki rzeczywiste $x_1$, $x_2$ spełniające warunki** $x_1\\ne0$, $x_2\\ne0$ oraz $$x_1+x_2\\le\\frac1{x_1}+\\frac1{x_2}.$$',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in(-\\infty,-1]\\cup(0,1)\\cup(1,4]$.'}, {'pkt': 4, 'kryterium': 'Wszystkie warunki rozwiązane, błąd w części wspólnej.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie nierówności $\\frac{m+1}2\\le\\frac{2(m+1)}m$: $m\\in(-\\infty,-1]\\cup(0,4]$.'}, {'pkt': 2, 'kryterium': 'Warunki $m\\ne1$ ($\\Delta\\gt0$) i $m\\ne0$ oraz nierówność z $m$ przez wzory Viète’a.'},
           {'pkt': 1, 'kryterium': 'Warunek $\\Delta\\gt0$: $m\\ne1$.'}],
  odpowiedz='$m\\in(-\\infty,-1]\\cup(0,1)\\cup(1,4]$', hint=['$\\Delta=4(m-1)^2$; $x_1x_2=\\frac m4$.', '$\\frac1{x_1}+\\frac1{x_2}=\\frac{x_1+x_2}{x_1x_2}$; nierówność z ułamkiem rozwiązuj, nie mnożąc przez $m$ o nieznanym znaku.'],
  rozwiazanie='$\\frac{m+1}2\\le\\frac{(m+1)/2}{m/4}\\iff(m+1)\\left(\\frac12-\\frac2m\\right)\\le0\\iff\\frac{(m+1)(m-4)}{2m}\\le0\\iff m\\in(-\\infty,-1]\\cup(0,4]$; z $m\\ne1$ – wynik.')

t('12', 'otwarte', 5, 'III', 'VII.R5 VII.R6', '**Rozwiąż równanie** $\\cos2x=\\frac{\\sqrt2}2(\\cos x-\\sin x)$ **w przedziale** $\\langle0,\\pi\\rangle$.',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $\\frac\\pi4$ oraz $\\frac{7\\pi}{12}$.'}, {'pkt': 4, 'kryterium': 'Rozwiązania w $\\mathbb R$ i jedno z rozwiązań w przedziale.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie w $\\mathbb R$: $x=\\frac\\pi4+2k\\pi$ lub $x=-\\frac\\pi{12}+\\frac{2k\\pi}3$.'}, {'pkt': 2, 'kryterium': 'Postać $\\cos2x=\\cos\\left(x+\\frac\\pi4\\right)$ albo $(\\cos x-\\sin x)\\left(\\cos x+\\sin x-\\frac{\\sqrt2}2\\right)=0$.'},
           {'pkt': 1, 'kryterium': 'Zastosowanie wzoru na $\\cos2x$ albo na cosinus sumy.'}],
  odpowiedz='$\\frac\\pi4,\\ \\frac{7\\pi}{12}$', hint=['$\\frac{\\sqrt2}2(\\cos x-\\sin x)=\\cos\\left(x+\\frac\\pi4\\right)$.', '$\\cos\\alpha=\\cos\\beta\\iff\\alpha=\\pm\\beta+2k\\pi$.'],
  rozwiazanie='$2x=x+\\frac\\pi4+2k\\pi$ lub $2x=-x-\\frac\\pi4+2k\\pi$: $x=\\frac\\pi4+2k\\pi$ lub $x=-\\frac\\pi{12}+\\frac{2k\\pi}3$. W $\\langle0,\\pi\\rangle$: $\\frac\\pi4$, $\\frac{7\\pi}{12}$.')

t('13', 'otwarte', 4, 'III', 'VII.4', 'Dany jest trójkąt prostokątny $ABC$. Promień okręgu wpisanego w ten trójkąt jest pięć razy krótszy od przeciwprostokątnej.\n\n**Oblicz sinus tego z kątów ostrych trójkąta $ABC$, który ma większą miarę.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac45$.'}, {'pkt': 3, 'kryterium': 'Wyznaczenie przyprostokątnych przez $c$: $\\frac35c$ i $\\frac45c$.'},
           {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą, np. $25a^2-35ac+12c^2=0$.'}, {'pkt': 1, 'kryterium': 'Zapis $r=\\frac{a+b-c}2=\\frac c5$.'}],
  odpowiedz='$\\frac45$', hint=['W trójkącie prostokątnym $r=\\frac{a+b-c}2$.', 'Z $r=\\frac c5$: $a+b=\\frac75c$; razem z $a^2+b^2=c^2$ to układ równań.'],
  rozwiazanie='$a+b=\\frac75c$, $a^2+b^2=c^2\\Rightarrow ab=\\frac{12}{25}c^2$, więc $a,b$ to $\\frac35c$ i $\\frac45c$. Większy kąt leży naprzeciw $\\frac45c$: $\\sin=\\frac45$.')

t('14', 'otwarte', 6, 'IV', 'IX.2 IX.3 IX.R3', 'Dane są parabola o równaniu $y=x^2$ oraz punkty $A=(0,2)$ i $B=(1,3)$. Rozpatrujemy wszystkie trójkąty $ABC$, których wierzchołek $C$ leży na tej paraboli; $m$ – pierwsza współrzędna punktu $C$.\n\na) **Wyznacz pole $P$ trójkąta $ABC$ jako funkcję zmiennej $m$.**\n\nb) **Wyznacz wszystkie wartości $m$, dla których trójkąt $ABC$ jest ostrokątny.**',
  schemat=[{'pkt': 6, 'kryterium': 'a) $P(m)=\\frac12|m^2-m-2|$ dla $m\\ne-1$, $m\\ne2$; b) $m\\in\\left(\\frac{-1-\\sqrt{17}}2,-2\\right)\\cup\\left(1,\\frac{-1+\\sqrt{17}}2\\right)$.'},
           {'pkt': 5, 'kryterium': 'Część a) i warunki dla wszystkich trzech kątów w b), błąd w części wspólnej.'}, {'pkt': 4, 'kryterium': 'Część a) i rozwiązane warunki dla dwóch kątów.'},
           {'pkt': 3, 'kryterium': 'Część a) i jeden warunek rozwiązany.'}, {'pkt': 2, 'kryterium': 'Część a) (z wykluczeniem $m=-1$, $m=2$).'}, {'pkt': 1, 'kryterium': 'Wysokość $h_C=\\frac{|m-m^2+2|}{\\sqrt2}$ albo $|AB|=\\sqrt2$.'}],
  uwagi=['CKE: a) 2 pkt, b) 4 pkt.'],
  odpowiedz='a) $P(m)=\\frac12|m^2-m-2|$, $m\\ne-1,2$; b) $m\\in\\left(\\frac{-1-\\sqrt{17}}2,-2\\right)\\cup\\left(1,\\frac{-1+\\sqrt{17}}2\\right)$', hint=['$C=(m,m^2)$, prosta $AB$: $y=x+2$; pole $=\\frac12|AB|\\cdot d(C,AB)$.', 'Kąt jest ostry, gdy iloczyn skalarny wektorów wychodzących z wierzchołka jest dodatni; sprawdź trzy wierzchołki.'],
  rozwiazanie='a) $P=\\frac12\\sqrt2\\cdot\\frac{|m-m^2+2|}{\\sqrt2}$. b) Przy $A$: $m^2+m-2\\gt0$ ($m\\lt-2\\vee m\\gt1$); przy $B$: $m^2+m-4\\lt0$; przy $C$: $m^4-4m^2-m+6\\gt0$ – zawsze. Część wspólna jak w odpowiedzi.')

t('15', 'otwarte', 7, 'III', 'XIII.R4 XIII.R5 XIII.R6', 'Zakład ma wykonać prostopadłościenny zbiornik (otwarty od góry) o pojemności $144\\ \\text{m}^3$. Dno ma być kwadratem, a żaden wymiar zbiornika nie może przekraczać $9$ m. Koszt: $100$ zł za $1\\ \\text{m}^2$ dna i $75$ zł za $1\\ \\text{m}^2$ ściany bocznej.\n\n**Oblicz wymiary zbiornika, dla którego koszt wykonania będzie najmniejszy.**',
  schemat=[{'pkt': 7, 'kryterium': 'Funkcja kosztu z dziedziną $[4,9]$, uzasadnienie minimum i wynik: $6\\times6\\times4$ m.'}, {'pkt': 6, 'kryterium': 'Jak wyżej bez wysokości albo z błędem rachunkowym w wyniku.'},
           {'pkt': 5, 'kryterium': 'Miejsce zerowe pochodnej $x=6$ z uzasadnieniem minimum.'}, {'pkt': 4, 'kryterium': 'Pochodna $f\'(x)=200x-\\frac{43\\,200}{x^2}$ i dziedzina.'},
           {'pkt': 3, 'kryterium': 'Funkcja $f(x)=100x^2+\\frac{43\\,200}x$ z dziedziną $[4,9]$.'}, {'pkt': 2, 'kryterium': 'Funkcja kosztu bez dziedziny albo dziedzina z wysokością.'}, {'pkt': 1, 'kryterium': 'Zależność $h=\\frac{144}{x^2}$.'}],
  uwagi=['CKE: etap modelowania (3 pkt), etap analizy (4 pkt).'],
  odpowiedz='$6$ m $\\times$ $6$ m $\\times$ $4$ m', hint=['$x$ – krawędź dna, $h=\\frac{144}{x^2}$; koszt $f(x)=100x^2+75\\cdot4xh$.', 'Dziedzina: $x\\le9$ i $h\\le9$, czyli $x\\ge4$.'],
  rozwiazanie='$f(x)=100x^2+\\frac{43\\,200}x$, $x\\in[4,9]$; $f\'(x)=0\\iff x^3=216$, $x=6$; $f$ maleje na $[4,6]$, rośnie na $[6,9]$. Wymiary: $6\\times6\\times4$ m.')

# ---------- kontrola rachunków ----------
assert math.isclose(math.cos(math.radians(330)), math.sqrt(3) / 2)
f2 = lambda x: (abs(math.cos(x)) - 2) / (math.cos(x) - 2); assert f2(0) == 1 and math.isclose(f2(math.pi), 1 / 3)
assert all(abs((x ** 2 - 3 * 2 ** .5 * x + 9) * (x ** 2 + 3 * 2 ** .5 * x + 9) - (x ** 4 + 81)) < 1e-9 for x in (-2, .5, 3))
assert [x for x in range(-10, 10) if 3 * x + abs(x - 4) == 0] == [-2]
n = 10 ** 6; assert abs(((3 * n + 2) ** 2 - (1 - 2 * n) ** 2) / (2 * n - 1) ** 2 - 1.25) < 1e-5
c = math.log2(18); assert math.isclose(math.log(4, 3), 4 / (c - 1))
s7 = lambda x: (2 * x - 1) / (1 - x) <= (2 + 2 * x) / (5 * x); assert all(s7(x) == (x <= -.25 or 0 < x <= 2 / 3 or x > 1) for x in [i / 13 + .001 for i in range(-40, 40)] if abs(x) > 1e-6 and abs(x - 1) > 1e-6)
assert sum(1 for k in range(1000, 10000) if k % 18 == 0) == 500 and sum(1 for k in range(1000, 10000) if k % 90 == 0) == 100
assert math.isclose(50 / math.sqrt(50), 5 * math.sqrt(2)) and 7 * 7 + 1 - 50 == 0 and math.isclose(math.hypot(7, 1), 5 * math.sqrt(2))
ok11 = lambda m: m != 1 and m != 0 and (m + 1) / 2 <= (m + 1) / 2 / (m / 4); assert all(ok11(m) == (m <= -1 or 0 < m <= 4) and m != 1 for m in [i / 7 + .001 for i in range(-50, 50)] if m != 1)
f12 = lambda x: math.cos(2 * x) - 2 ** .5 / 2 * (math.cos(x) - math.sin(x)); assert all(abs(f12(x)) < 1e-12 for x in (math.pi / 4, 7 * math.pi / 12))
vals = [f12(i / 10000 * math.pi) for i in range(1, 10000)]; assert sum(1 for u, v in zip(vals, vals[1:]) if u * v < 0) == 2
a, b, cc = 3, 4, 5; assert (a + b - cc) / 2 == cc / 5
def acute(m):
    A_, B_, C = (0, 2), (1, 3), (m, m * m); d = lambda p, q, r: (q[0] - p[0]) * (r[0] - p[0]) + (q[1] - p[1]) * (r[1] - p[1])
    return d(A_, B_, C) > 0 and d(B_, A_, C) > 0 and d(C, A_, B_) > 0
lo, hi = (-1 - 17 ** .5) / 2, (-1 + 17 ** .5) / 2; assert all(acute(m) == (lo < m < -2 or 1 < m < hi) for m in [i / 50 + .003 for i in range(-200, 200)])
f15 = lambda x: 100 * x * x + 43200 / x; assert min(f15(4 + i / 1000) for i in range(5001)) >= f15(6) - 1e-9 and 144 / 36 == 4

A.zapisz()
