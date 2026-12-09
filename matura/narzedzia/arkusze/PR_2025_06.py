#!/usr/bin/env python3
"""Arkusz PR czerwiec 2025 (termin dodatkowy, formuła 2023) → matura/data/arkusze/PR-2025-06.json.
Treść i zasady oceniania: CKE (MMAP-R0-100-2506). Łatwości CKE nie są publikowane dla terminu dodatkowego –
szacunek dopisuje narzedzia/latwosc.py. Podpowiedzi, rozwiązania skrócone i rysunki: Q Matura."""
import itertools, math
from wspolne import Arkusz
from rysunki import Svg

A = Arkusz('PR-2025-06', 'Matura PR, czerwiec 2025', 'CKE, egzamin maturalny z matematyki, poziom rozszerzony, czerwiec 2025 (termin dodatkowy), zad. ', poziom='PR', kolejnosc=7.1)
t = A.task
Z = 'Zapisz obliczenia.'


def fig4(k=2):
    """Prostokąt ABCD (|AB| = k·|AD|), trapez prostokątny KLMN z wysokością LM ∥ BD."""
    a = 1.0; m = .8 / k; bk = m / k ** 2
    P = (lambda x, y: (25 + x * 230 / k, 175 - y * 230 / k / a))
    A_, B, C, D = P(0, 0), P(k, 0), P(k, a), P(0, a)
    M, N, K, L = P(m, a), P(0, a - k * m), P(k - bk, 0), P(k, k * bk)
    s = Svg(int(50 + 230), int(200)); s.poly([A_, B, C, D]); s.poly([K, L, M, N], fill='#e6e6e6')
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B, 'B', 10, 14), (C, 'C', 10, -4), (D, 'D', -10, -4), (M, 'M', 0, -8), (N, 'N', -12, 4), (K, 'K', 0, 16), (L, 'L', 12, 4)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


t('1', 'otwarte', 3, 'III', 'XII.R2',
  'Prawdopodobieństwo uszkodzenia podczas transportu pralki wysłanej przez pewien sklep do klienta jest równe $0{,}02$.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że spośród $10$ pralek wysłanych dziesięciu klientom co najwyżej jedna ulegnie uszkodzeniu podczas transportu.** Wynik zapisz w postaci ułamka dziesiętnego w zaokrągleniu do części tysięcznych. ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $0{,}984$.'},
           {'pkt': 2, 'kryterium': 'Prawdopodobieństwo co najwyżej jednego sukcesu w schemacie Bernoullego: $\\binom{10}{0}0{,}98^{10}+\\binom{10}{1}0{,}02\\cdot0{,}98^9$.'},
           {'pkt': 1, 'kryterium': 'Prawdopodobieństwo sukcesu i porażki w jednej próbie: $p=0{,}02$, $q=0{,}98$.'}],
  odpowiedz='$P(A)\\approx0{,}984$', hint=['To schemat Bernoullego: $n=10$ prób, sukces (uszkodzenie) z prawdopodobieństwem $p=0{,}02$.', '„Co najwyżej jedna” to zero albo jedna: $P(S_{10}=0)+P(S_{10}=1)$.'],
  rozwiazanie='$P(A)=0{,}98^{10}+10\\cdot0{,}02\\cdot0{,}98^9=0{,}98^9(0{,}98+0{,}2)\\approx0{,}8337\\cdot1{,}18\\approx0{,}984$.')

t('2', 'otwarte', 3, 'IV', 'I.9',
  '**Wykaż, że** jeżeli $a=\\log_2 14$ oraz $b=\\log_{\\sqrt2}27$, to $$\\log_7 54=\\frac{b+2}{2a-2}.$$',
  schemat=[{'pkt': 3, 'kryterium': 'Poprawne przekształcenia i pełne rozumowanie.'},
           {'pkt': 2, 'kryterium': 'Przekształcenie $\\frac{b+2}{2a-2}$ lub $\\log_754$ (albo obu) do postaci, z której jednym zastosowaniem wzoru otrzymuje się tezę.'},
           {'pkt': 1, 'kryterium': 'Zastosowanie wzoru na zamianę podstawy logarytmu albo na logarytm iloczynu lub ilorazu, np. $\\log_754=\\frac{\\log_254}{\\log_27}$.'}],
  odpowiedz='dowód', hint=['$b=\\log_{\\sqrt2}27=\\frac{\\log_2 27}{\\log_2\\sqrt2}=6\\log_23$, a $a=1+\\log_27$.', 'Zamień $\\log_754$ na logarytmy o podstawie $2$: $\\log_254=1+3\\log_23$.'],
  rozwiazanie='$\\frac{b+2}{2a-2}=\\frac{6\\log_23+2}{2\\log_27}=\\frac{1+3\\log_23}{\\log_27}=\\frac{\\log_254}{\\log_27}=\\log_754$.')

t('3', 'otwarte', 3, 'IV', 'XI.R1',
  'Rozważamy wszystkie liczby naturalne sześciocyfrowe, w których zapisie dziesiętnym iloczyn cyfr jest liczbą parzystą mniejszą od $5$.\n\n**Oblicz, ile jest wszystkich takich liczb sześciocyfrowych.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $368\\,586$.'},
           {'pkt': 2, 'kryterium': 'Liczba liczb o iloczynie cyfr $4$ ($\\binom62+6$) i o iloczynie $2$ ($6$) oraz zapis liczby liczb o iloczynie $0$, np. $9\\cdot10^5-9^6$.'},
           {'pkt': 1, 'kryterium': 'Liczba liczb o iloczynie cyfr $4$ albo poprawny zapis liczby liczb o iloczynie cyfr $0$.'}],
  odpowiedz='$368\\,586$', hint=['Iloczyn parzysty mniejszy od $5$: $0$, $2$ albo $4$.', 'Iloczyn $0$ – liczba ma co najmniej jedno zero: wszystkie sześciocyfrowe minus te bez zera. Iloczyn $4$ – jedna czwórka albo dwie dwójki, reszta jedynki.'],
  rozwiazanie='Iloczyn $0$: $900\\,000-9^6=368\\,559$. Iloczyn $2$: $6$. Iloczyn $4$: $6+\\binom62=21$. Razem $368\\,586$.')

t('4', 'otwarte', 3, 'IV', 'VIII.11',
  'Dany jest prostokąt $ABCD$, w którym $|AB|=2\\cdot|AD|$. Na bokach $AB$, $BC$, $CD$ oraz $DA$ obrano punkty – odpowiednio – $K$, $L$, $M$ oraz $N$. Czworokąt $KLMN$ jest trapezem prostokątnym, a wysokość $LM$ tego trapezu jest równoległa do przekątnej $BD$ prostokąta.\n\n**Wykaż, że** stosunek pola trójkąta $MDN$ do pola trójkąta $KBL$ jest równy $16$.',
  rysunek=fig4(),
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 2, 'kryterium': 'Wyznaczenie $|CL|$ (lub $|LB|$) w zależności od $|DM|$ oraz uzasadnienie podobieństwa trójkątów $MDN$ i $KBL$.'},
           {'pkt': 1, 'kryterium': 'Uzasadnienie, że trójkąty $MDN$ i $KBL$ są podobne.'}],
  odpowiedz='dowód', hint=['Podstawy trapezu $MN$ i $KL$ są prostopadłe do $LM$, czyli do $BD$. Trójkąty $MDN$ i $KBL$ są prostokątne i podobne do trójkąta o przyprostokątnych w stosunku $1:2$.', 'Z $LM\\parallel BD$ trójkąt $MCL$ jest podobny do $DCB$: $|CL|=\\frac12|CM|$. Wyraź $|BL|$ przez $|DM|$.'],
  rozwiazanie='Niech $|AD|=a$, $|DM|=m$. Z $MN\\perp BD$: $|DN|=2m$; z $KL\\perp BD$: $|BL|=2|BK|$. Z $LM\\parallel BD$: $|CL|=\\frac12(2a-m)$, więc $|BL|=a-|CL|=\\frac m2$, $|BK|=\\frac m4$. Stosunek pól $=\\frac{m\\cdot2m}{\\frac m4\\cdot\\frac m2}=16$.')

t('5', 'otwarte', 4, 'III', 'III.R3 III.R5',
  '**Wyznacz wszystkie wartości parametru $m$, dla których równanie** $$x^2+2mx+2m-1=0$$ **ma dwa różne rozwiązania rzeczywiste $x_1$, $x_2$ spełniające warunek** $$m\\left(x_1^2+x_2^2\\right)=3m\\cdot x_1\\cdot x_2+2 .$$\n' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $m=2$ (warunek $\\Delta\\gt0$: $m\\ne1$; warunek z pierwiastkami: $m=2$).'},
           {'pkt': 3, 'kryterium': '$\\Delta\\gt0$: $m\\in\\mathbb R\\setminus\\{1\\}$ oraz równanie z $m$, np. $m[4m^2-2(2m-1)]=3m(2m-1)+2$.'},
           {'pkt': 2, 'kryterium': '$\\Delta\\gt0$ oraz postać warunku pozwalająca zastosować wzory Viète’a.'},
           {'pkt': 1, 'kryterium': 'Rozwiązanie warunku $\\Delta\\gt0$: $m\\ne1$.'}],
  odpowiedz='$m=2$', hint=['$\\Delta=4m^2-8m+4=4(m-1)^2$.', '$x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2$; po podstawieniu dostaniesz równanie trzeciego stopnia: $4m^3-10m^2+5m-2=0$.'],
  rozwiazanie='$\\Delta\\gt0\\iff m\\ne1$. $m(4m^2-4m+2)=3m(2m-1)+2\\iff4m^3-10m^2+5m-2=0\\iff(m-2)(4m^2-2m+1)=0$; drugi czynnik nie ma pierwiastków, więc $m=2$.')

t('6', 'otwarte', 4, 'IV', 'VII.R6',
  '**Rozwiąż równanie**\n$$\\cos(2x)+2\\cos^2(3x)+\\cos(4x)=0$$\nw przedziale $[0,\\pi]$. ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac\\pi6,\\frac\\pi4,\\frac\\pi2,\\frac{3\\pi}4,\\frac{5\\pi}6$.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie w $\\mathbb R$: $x=\\frac\\pi6+\\frac{k\\pi}3$ lub $x=\\frac\\pi4+\\frac{k\\pi}2$ lub $x=\\frac\\pi2+k\\pi$.'},
           {'pkt': 2, 'kryterium': 'Alternatywa równań elementarnych, np. $\\cos3x=0$ lub $\\cos2x=0$ lub $\\cos x=0$.'},
           {'pkt': 1, 'kryterium': 'Postać $2\\cos3x\\cos x+2\\cos^23x=0$.'}],
  odpowiedz='$\\frac\\pi6,\\ \\frac\\pi4,\\ \\frac\\pi2,\\ \\frac{3\\pi}4,\\ \\frac{5\\pi}6$', hint=['Wzór na sumę cosinusów: $\\cos2x+\\cos4x=2\\cos3x\\cos x$.', 'Wyłącz $2\\cos3x$ i znów zamień sumę cosinusów na iloczyn: $\\cos x+\\cos3x=2\\cos2x\\cos x$.'],
  rozwiazanie='$2\\cos3x(\\cos x+\\cos3x)=4\\cos3x\\cos2x\\cos x=0$. W $[0,\\pi]$: $\\cos3x=0$: $\\frac\\pi6,\\frac\\pi2,\\frac{5\\pi}6$; $\\cos2x=0$: $\\frac\\pi4,\\frac{3\\pi}4$; $\\cos x=0$: $\\frac\\pi2$.')

t('7', 'otwarte', 4, 'IV', 'VIII.R1',
  'Na czworokącie wypukłym $ABCD$ o bokach długości $|AB|=3$, $|BC|=3$, $|CD|=5$ oraz $|DA|=8$ opisano okrąg.\n\n**Oblicz promień tego okręgu.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $R=\\frac{7\\sqrt3}{3}$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie długości jednej z przekątnych, np. $|BD|=7$ (albo $|AC|=\\frac{39}7$).'},
           {'pkt': 2, 'kryterium': 'Równania $d^2=3^2+8^2-2\\cdot3\\cdot8\\cos\\alpha$ oraz $d^2=3^2+5^2+2\\cdot3\\cdot5\\cos\\alpha$.'},
           {'pkt': 1, 'kryterium': 'Twierdzenie cosinusów dla jednego trójkąta i warunek $\\alpha+\\gamma=180^\\circ$.'}],
  odpowiedz='$R=\\frac{7\\sqrt3}3$', hint=['W czworokącie wpisanym w okrąg $|\\sphericalangle A|+|\\sphericalangle C|=180^\\circ$, więc $\\cos C=-\\cos A$.', 'Policz $|BD|^2$ z trójkątów $ABD$ i $CBD$ i przyrównaj; potem $R=\\frac{|BD|}{2\\sin A}$.'],
  rozwiazanie='$73-48\\cos A=34+30\\cos A\\Rightarrow\\cos A=\\frac12$, $A=60^\\circ$, $|BD|=7$. $R=\\frac{7}{2\\sin60^\\circ}=\\frac{7\\sqrt3}3$.')

t('8', 'otwarte', 4, 'II', 'XIII.R3',
  'Wielomian $f$ jest określony wzorem $f(x)=x^3+ax^2+bx+c$, gdzie $a,b,c\\in\\mathbb R$. Liczba $(-2)$ jest miejscem zerowym tego wielomianu. Styczna do wykresu $f$ w punkcie $A$ o pierwszej współrzędnej $(-2)$ przecina ten wykres w punkcie $P=(1,9)$.\n\n**Wyznacz wzór wielomianu $f$.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $f(x)=x^3+3x^2+3x+2$.'},
           {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą $a$ wynikające z $f(-2)=0$, $f(1)=9$ i $f\'(-2)=3$.'},
           {'pkt': 2, 'kryterium': 'Wyznaczenie $b$ i $c$ w zależności od $a$: $b=4a-9$, $c=4a-10$.'},
           {'pkt': 1, 'kryterium': 'Współczynnik kierunkowy stycznej: $3$.'}],
  odpowiedz='$f(x)=x^3+3x^2+3x+2$', hint=['Styczna przechodzi przez $A=(-2,0)$ i $P=(1,9)$, więc jej współczynnik kierunkowy to $3=f\'(-2)$.', 'Masz trzy równania: $f(-2)=0$, $f(1)=9$, $f\'(-2)=3$.'],
  rozwiazanie='$f\'(-2)=12-4a+b=3\\Rightarrow b=4a-9$; $f(-2)=-8+4a-2b+c=0\\Rightarrow c=4a-10$; $f(1)=1+a+b+c=9\\Rightarrow9a-18=9$, $a=3$, $b=3$, $c=2$.')

t('9', 'otwarte', 5, 'III', 'VI.R2',
  'Ciąg $(a_n)$, określony dla $n\\ge1$, jest arytmetyczny i rosnący. W tym ciągu $a_6=15$ oraz $a_{15}=a_3\\cdot(a_8-6)$. Ciąg $(b_n)$, określony dla $n\\ge1$, jest geometryczny i $b_1=a_{11}$ oraz $b_2=a_6$.\n\n**Oblicz sumę wszystkich wyrazów ciągu $(b_n)$.** ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $\\frac{245}4$.'},
           {'pkt': 4, 'kryterium': 'Obliczenie $b_1=35$ oraz $q=\\frac37$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie różnicy $r=4$ i odrzucenie $r=-5$.'},
           {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą, np. $15+9r=(15-3r)(15+2r-6)$.'},
           {'pkt': 1, 'kryterium': 'Układ $a_1+14r=(a_1+2r)(a_1+7r-6)$ i $a_1+5r=15$.'}],
  odpowiedz='$\\frac{245}{4}$', hint=['Wyraź wszystko przez $r$: $a_n=15+(n-6)r$.', 'Po wyznaczeniu $r$: $b_1=a_{11}$, $q=\\frac{a_6}{a_{11}}$; sprawdź, czy $|q|\\lt1$.'],
  rozwiazanie='$15+9r=(15-3r)(9+2r)\\iff6r^2+6r-120=0\\iff r=4$ (rosnący; $r=-5$ odpada). $b_1=a_{11}=35$, $q=\\frac{15}{35}=\\frac37$, $S=\\frac{35}{1-\\frac37}=\\frac{245}4$.')

t('10', 'otwarte', 5, 'IV', 'X.5 X.R2',
  'Dany jest ostrosłup prawidłowy trójkątny $ABCD$ o podstawie $ABC$. Płaszczyzna zawierająca krawędź $AB$ podstawy i prostopadła do krawędzi bocznej $CD$ przecina tę krawędź w punkcie $E$, przy czym $\\frac{|CE|}{|DE|}=\\frac{3}{11}$.\n\n**Oblicz stosunek pola powierzchni całkowitej tego ostrosłupa do pola podstawy $ABC$.** ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $6$.'},
           {'pkt': 4, 'kryterium': 'Wyznaczenie w zależności od jednej zmiennej czterech z wielkości: wysokość ściany bocznej, krawędź boczna, krawędź podstawy, $|AE|$.'},
           {'pkt': 3, 'kryterium': 'Wyznaczenie trzech z tych wielkości.'},
           {'pkt': 2, 'kryterium': 'Wyznaczenie dwóch z tych wielkości.'},
           {'pkt': 1, 'kryterium': 'Wyznaczenie jednej z nich, np. $|CD|=14x$ i $|AE|$ z twierdzenia Pitagorasa.'}],
  odpowiedz='$6$', hint=['$AE\\perp CD$ i $BE\\perp CD$. Niech $|CE|=3x$, $|DE|=11x$, więc krawędź boczna ma długość $14x$.', 'Z trójkątów prostokątnych $AEC$ i $AED$: $a^2-9x^2=196x^2-121x^2$, skąd $a^2=84x^2$.'],
  rozwiazanie='$a^2=84x^2$, krawędź boczna $14x$, wysokość ściany bocznej $h=\\sqrt{196x^2-21x^2}=5\\sqrt7x$. $\\frac{P_c}{P_p}=1+\\frac{3\\cdot\\frac12a h}{\\frac{\\sqrt3}4a^2}=1+\\frac{6h}{\\sqrt3a}=1+\\frac{30\\sqrt7}{\\sqrt3\\cdot2\\sqrt{21}}=6$.')

t('11', 'otwarte', 6, 'IV', 'IX.R1 IX.R4 VIII.4',
  'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest równoległobok $ABCD$ o wierzchołkach $A=(-8,-1)$ i $D=(-13,9)$ oraz środku symetrii $M=\\left(-\\frac92,1\\right)$. Okrąg $\\mathcal O$ przechodzi przez początek układu współrzędnych i jest styczny do prostych zawierających boki $AB$ i $BC$ tego równoległoboku. Druga współrzędna środka okręgu $\\mathcal O$ jest ujemna.\n\n**Wyznacz równanie okręgu $\\mathcal O$.** ' + Z,
  schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik: $(x+1)^2+(y+2)^2=5$.'},
           {'pkt': 5, 'kryterium': 'Równanie z jedną niewiadomą – współrzędną środka $S$ okręgu.'},
           {'pkt': 4, 'kryterium': 'Równanie dwusiecznej kąta $ABC$: $y=-x-3$.'},
           {'pkt': 3, 'kryterium': 'Punkt na ramieniu $BC$ w odległości $|AB|$ od $B$ (lub inny krok do dwusiecznej), np. $E=(-2,5)$.'},
           {'pkt': 2, 'kryterium': 'Równanie prostej $BC$: $y=-2x+1$ oraz $|AB|=\\sqrt{180}$.'},
           {'pkt': 1, 'kryterium': 'Współrzędne wierzchołka $B=(4,-7)$.'}],
  odpowiedz='$(x+1)^2+(y+2)^2=5$', hint=['$M$ jest środkiem przekątnej $BD$: $B=2M-D=(4,-7)$, $C=2M-A=(-1,3)$.', 'Środek okręgu stycznego do obu ramion kąta $ABC$ leży na jego dwusiecznej; drugi warunek: odległość od prostej $AB$ równa odległości od $O$.'],
  rozwiazanie='$B=(4,-7)$, prosta $AB$: $x+2y+10=0$, prosta $BC$: $2x+y-1=0$, dwusieczna kąta $ABC$: $y=-x-3$. $S=(s,-s-3)$: $\\frac{|s-2s-6+10|^2}{5}=s^2+(s+3)^2\\iff9s^2+38s+29=0$, $s=-1$ (bo $s=-\\frac{29}9$ daje $y_S\\gt0$). $S=(-1,-2)$, $r^2=5$.')

W12 = 'Rozważamy wszystkie graniastosłupy prawidłowe trójkątne o polu powierzchni całkowitej równym $24\\sqrt3$.'

t('12.1', 'otwarte', 2, 'IV', 'X.5',
  '**Wykaż, że** objętość $V$ graniastosłupa w zależności od długości $a$ krawędzi podstawy jest określona wzorem $$V(a)=6a-\\frac18a^3 .$$',
  wstep=W12,
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 1, 'kryterium': 'Wysokość graniastosłupa w zależności od $a$: $H=\\frac{48\\sqrt3-a^2\\sqrt3}{6a}$.'}],
  odpowiedz='dowód', hint=['$P_c=2\\cdot\\frac{a^2\\sqrt3}4+3aH=24\\sqrt3$.', 'Wyznacz $H$ i podstaw do $V=\\frac{a^2\\sqrt3}4\\cdot H$.'],
  rozwiazanie='$H=\\frac{\\sqrt3(48-a^2)}{6a}$, $V=\\frac{a^2\\sqrt3}4\\cdot\\frac{\\sqrt3(48-a^2)}{6a}=\\frac{a(48-a^2)}{8}=6a-\\frac18a^3$.')

t('12.2', 'otwarte', 4, 'IV', 'XIII.R4 XIII.R5 XIII.R6',
  'Objętość $V$ graniastosłupa w zależności od długości $a$ krawędzi podstawy jest określona wzorem $V(a)=6a-\\frac18a^3$ dla $a\\in(0,4\\sqrt3)$.\n\n**Wyznacz długość krawędzi podstawy tego z rozważanych graniastosłupów, którego objętość jest największa. Oblicz tę największą objętość.** ' + Z,
  wstep=W12,
  schemat=[{'pkt': 4, 'kryterium': 'Uzasadnienie maksimum dla $a=4$ i $V(4)=16$.'},
           {'pkt': 3, 'kryterium': 'Uzasadnienie (np. monotoniczność), że maksimum jest dla $a=4$.'},
           {'pkt': 2, 'kryterium': 'Miejsce zerowe pochodnej: $a=4$.'},
           {'pkt': 1, 'kryterium': 'Pochodna: $V\'(a)=6-\\frac38a^2$.'}],
  odpowiedz='$a=4$, $V=16$', hint=['$V\'(a)=6-\\frac38a^2$.', 'Pochodna jest dodatnia dla $a\\in(0,4)$ i ujemna dla $a\\in(4,4\\sqrt3)$.'],
  rozwiazanie='$V\'(a)=0\\iff a^2=16$, $a=4$; $V$ rośnie na $(0,4]$ i maleje na $[4,4\\sqrt3)$. $V(4)=24-8=16$.')

# ---------- kontrola rachunków ----------
assert round(.98 ** 10 + 10 * .02 * .98 ** 9, 3) == .984
a, b = math.log2(14), 6 * math.log2(3); assert math.isclose(math.log(54, 7), (b + 2) / (2 * a - 2))
cnt = 900000 - 9 ** 6 + sum(1 for d in itertools.product(range(1, 10), repeat=6) if math.prod(d) in (2, 4)); assert cnt == 368586
m = 1.0; bk = m / 4; aa = 1.0; L = (2, 2 * bk); M = (m, aa); assert math.isclose((L[0] - M[0]) * (-1) - (L[1] - M[1]) * 2, 0) and math.isclose((m * 2 * m) / (bk * 2 * bk), 16)
r5 = lambda m: 4 * m ** 3 - 10 * m * m + 5 * m - 2; assert r5(2) == 0 and all(r5(x / 10) != 0 for x in range(-50, 50) if x != 20)
f6 = lambda x: math.cos(2 * x) + 2 * math.cos(3 * x) ** 2 + math.cos(4 * x); assert all(abs(f6(x)) < 1e-9 for x in (math.pi / 6, math.pi / 4, math.pi / 2, 3 * math.pi / 4, 5 * math.pi / 6))
assert math.isclose(9 + 64 - 48 * .5, 49) and math.isclose(9 + 25 + 30 * .5, 49)
f8 = lambda x: x ** 3 + 3 * x * x + 3 * x + 2; assert f8(-2) == 0 and f8(1) == 9 and 3 * 4 - 12 + 3 == 3
r = 4; an = lambda n: 15 + (n - 6) * r; assert an(15) == an(3) * (an(8) - 6) and math.isclose(35 / (1 - 3 / 7), 245 / 4)
x = 1; a2 = 84; h = math.sqrt(196 - 21); assert math.isclose(1 + 6 * h / (math.sqrt(3) * math.sqrt(a2)), 6) and math.isclose(a2 - 9, 196 - 121)
B, C = (4, -7), (-1, 3); S = (-1, -2); dAB = abs(S[0] + 2 * S[1] + 10) / math.sqrt(5); dBC = abs(2 * S[0] + S[1] - 1) / math.sqrt(5)
assert 9 - 38 + 29 == 0 and (-8 + 2 * -1 + 10) == 0 and (4 + 2 * -7 + 10) == 0 and (2 * -1 + 3 - 1) == 0 and math.isclose(dAB, math.sqrt(5)) and math.isclose(dBC, math.sqrt(5))
V = lambda a: 6 * a - a ** 3 / 8; assert V(4) == 16 and max(V(i / 100) for i in range(1, 693)) <= 16

A.zapisz()
