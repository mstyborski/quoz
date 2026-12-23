#!/usr/bin/env python3
"""Zadania autorskie Q Matury, poziom podstawowy, zestaw 1 → matura/data/arkusze/PP-2026-Q1.json.
Po jednym zadaniu z każdego działu (numer zadania = numer działu), z wymagań słabo obsadzonych w arkuszach CKE.
Treści własne (nie są wzorowane na konkretnym zadaniu CKE). Wyniki sprawdzone rachunkiem (asercje na końcu)."""
import itertools, math
from fractions import Fraction as Fr
from wspolne import Arkusz, WYB, luka
from rysunki import Svg

A = Arkusz('PP-2026-Q1', 'Zadania autorskie Q Matury PP, zestaw 1', 'Q Matura – zadanie autorskie (PP, zestaw 1), zad. ', pkt=30, kolejnosc=90)
A.meta['autorskie'] = 1
t = A.task
Z = 'Zapisz obliczenia.'


def fig8():
    s = Svg(300, 190); O = (150, 165); R, r = 135, 45
    P = lambda q, a: (O[0] + q * math.cos(math.radians(a)), O[1] - q * math.sin(math.radians(a)))
    a, b, c, d = P(R, 150), P(R, 30), P(r, 30), P(r, 150); g = lambda p: f'{p[0]:.1f} {p[1]:.1f}'
    s.add(f'<path d="M{g(a)} A{R} {R} 0 0 1 {g(b)} L{g(c)} A{r} {r} 0 0 0 {g(d)} Z" fill="#d9d9d9" stroke="#222" stroke-width="1.4"/>')
    s.line(O, d, dash=True, w=1); s.line(O, c, dash=True, w=1); s.line(c, b, w=3.4)
    s.angle(O, c, d, r=16, fill='none'); s.dot(O)
    s.text((150, 142), '120°', italic=False); s.text((150, 183), 'O')
    s.text((P(22, 30)[0] + 18, P(22, 30)[1] + 12), '20 cm', italic=False, size=12); s.text((P(90, 30)[0] + 24, P(90, 30)[1] + 12), '40 cm', italic=False, size=12)
    return s.svg()


def fig10():
    s = Svg(220, 210); cx, top, bot = 110, 35, 190; R, ry = 75, 16; m = (top + bot) / 2
    s.add(f'<path d="M{cx - R / 2} {m} A{R / 2} {ry / 2} 0 0 0 {cx + R / 2} {m} L{cx} {bot} Z" fill="#d9d9d9" stroke="none"/>')
    s.ellipse((cx, top), R, ry); s.line((cx - R, top), (cx, bot)); s.line((cx + R, top), (cx, bot))
    s.ellipse((cx, m), R / 2, ry / 2, dash_back=True)
    s.line((205, top), (205, bot), w=1); s.line((201, top), (209, top), w=1); s.line((201, bot), (209, bot), w=1); s.line((201, m), (209, m), w=1)
    s.text((194, (top + m) / 2 + 4), '½h', size=12); s.text((194, (m + bot) / 2 + 4), '½h', size=12)
    return s.svg()


t('1', 'otwarte', 2, 'II', 'I.8 II.1', 'Bank przygotował dwie oferty lokaty na dwa lata. W obu odsetki dopisuje się do lokaty po każdym roku.\n\n- Oferta A: oprocentowanie wynosi $6\\%$ w pierwszym i $6\\%$ w drugim roku.\n- Oferta B: oprocentowanie wynosi $5\\%$ w pierwszym i $7\\%$ w drugim roku.\n\nKlient wpłaca $10\\,000$ zł. Podatek od odsetek pomijamy.\n\n**Oblicz, która oferta da po dwóch latach większą kwotę i o ile złotych większą.** ' + Z,
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: oferta A, o $1$ zł.'}, {'pkt': 1, 'kryterium': 'Poprawna kwota końcowa dla jednej z ofert: $11\\,236$ zł (A) albo $11\\,235$ zł (B).'}],
  odpowiedz='Oferta A, o $1$ zł.',
  hint=['Wzrost o $6\\%$ to mnożenie przez $1{,}06$. Dwa kolejne lata to dwa mnożenia.', 'Porównaj $10\\,000\\cdot1{,}06^2$ z $10\\,000\\cdot1{,}05\\cdot1{,}07$.'],
  rozwiazanie='A: $10\\,000\\cdot1{,}06^2=11\\,236$ zł. B: $10\\,000\\cdot1{,}05\\cdot1{,}07=11\\,235$ zł. Oferta A daje o $1$ zł więcej.')

t('2', 'wybor', 1, 'I', 'II.3', WYB + '\n\nPole prostokąta jest równe $12a^2b+8ab^2+4ab$, gdzie $a>0$ i $b>0$. Jeden z boków tego prostokąta ma długość $4ab$. Drugi bok ma długość',
  opcje={'A': '$3a+2b$', 'B': '$3a+2b+1$', 'C': '$3a+2b+4ab$', 'D': '$8a+4b$'}, poprawna='B',
  bledy={'A': 'Zginął ostatni składnik: iloraz $4ab:4ab$ jest równy $1$.', 'C': 'Ostatni składnik też trzeba podzielić przez $4ab$: $4ab:4ab=1$.', 'D': 'Współczynniki zostały odjęte ($12-4$, $8-4$), a trzeba je podzielić.'},
  hint=['Drugi bok to pole podzielone przez $4ab$. Wyłącz $4ab$ przed nawias.', 'Każdy z trzech składników dzielisz przez $4ab$, także ostatni.'],
  rozwiazanie='$12a^2b+8ab^2+4ab=4ab(3a+2b+1)$, więc drugi bok ma długość $3a+2b+1$.')

t('3', 'otwarte', 3, 'I', 'III.1 III.4', '**Rozwiąż równanie**\n$$\\frac{x}{x-3}=\\frac{x+6}{x^2-3x}.$$\n' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $x=-2$, z odrzuceniem liczby $3$.'}, {'pkt': 2, 'kryterium': 'Rozwiązania równania kwadratowego: $x=-2$ oraz $x=3$.'}, {'pkt': 1, 'kryterium': 'Założenia $x\\ne0$ i $x\\ne3$ albo równanie $x^2=x+6$.'}],
  odpowiedz='$x=-2$',
  hint=['Zacznij od dziedziny: $x^2-3x=x(x-3)$.', 'Pomnóż obie strony przez $x(x-3)$ i sprawdź, które rozwiązania należą do dziedziny.'],
  rozwiazanie='$x\\ne0$, $x\\ne3$. Po pomnożeniu przez $x(x-3)$: $x^2=x+6$, czyli $(x-3)(x+2)=0$. Liczba $3$ nie należy do dziedziny, więc $x=-2$.')

t('4', 'otwarte', 3, 'III', 'IV.2 IV.1', 'Pociąg jedzie ze stałą prędkością. Obok słupa stojącego przy torze przejeżdża w ciągu $8$ sekund. Przez most o długości $300$ m przejeżdża w ciągu $20$ sekund, licząc od chwili, gdy na most wjeżdża czoło pociągu, do chwili, gdy zjeżdża z niego koniec ostatniego wagonu.\n\n**Oblicz długość pociągu oraz jego prędkość w kilometrach na godzinę.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $200$ m oraz $90$ km/h.'}, {'pkt': 2, 'kryterium': 'Rozwiązanie układu: $d=200$ m, $v=25$ m/s (bez zamiany jednostki albo z błędem w zamianie).'}, {'pkt': 1, 'kryterium': 'Poprawny układ równań, np. $d=8v$ i $d+300=20v$.'}],
  odpowiedz='$200$ m, $90$ km/h',
  hint=['Obok słupa pociąg pokonuje drogę równą własnej długości. Jaką drogę pokonuje czoło pociągu podczas przejazdu przez most?', 'Oznacz długość przez $d$, a prędkość w metrach na sekundę przez $v$: $d=8v$, $d+300=20v$.'],
  rozwiazanie='$d=8v$, $d+300=20v$, stąd $12v=300$, $v=25$ m/s $=90$ km/h, $d=200$ m.')

t('5', 'otwarte', 3, 'III', 'V.10 V.7', 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=-x^2+6x+c$. Największa wartość tej funkcji w przedziale $[0,2]$ jest równa $5$.\n\n**Oblicz współczynnik $c$ oraz najmniejszą wartość funkcji $f$ w przedziale $[0,2]$.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $c=-3$, najmniejsza wartość $-3$.'}, {'pkt': 2, 'kryterium': 'Równanie $f(2)=5$, czyli $8+c=5$, z uzasadnieniem wyboru $x=2$.'}, {'pkt': 1, 'kryterium': 'Pierwsza współrzędna wierzchołka $p=3$ i stwierdzenie, że nie należy ona do przedziału $[0,2]$.'}],
  odpowiedz='$c=-3$, najmniejsza wartość: $-3$',
  hint=['Sprawdź najpierw, czy wierzchołek paraboli leży nad przedziałem $[0,2]$.', 'Wierzchołek ma pierwszą współrzędną $3$, więc w przedziale $[0,2]$ funkcja rośnie.'],
  rozwiazanie='$p=3\\notin[0,2]$, ramiona w dół, więc $f$ rośnie w $[0,2]$. $f(2)=8+c=5$, $c=-3$. Najmniejsza wartość: $f(0)=-3$.')

t('6', 'krotka', 2, 'III', 'VI.1 VI.3', 'Ciąg $(a_n)$ jest określony wzorem $a_n=n^2-9n$ dla każdej liczby naturalnej $n\\ge1$.\n\n**Uzupełnij zdania.** Wpisz odpowiednie liczby w wykropkowanych miejscach, aby zdania były prawdziwe.',
  luki=[luka('1. Najmniejszy wyraz tego ciągu jest równy', '-20'), luka('2. Liczba wszystkich $n\\ge1$, dla których $a_{n+1}<a_n$, jest równa', '3')],
  bledy_luk={'1': {'-20,25': 'To najmniejsza wartość funkcji $x^2-9x$, przyjmowana dla $x=4{,}5$. Numer wyrazu jest liczbą naturalną.', '4': 'To numer najmniejszego wyrazu, a pytamy o jego wartość.'}, '2': {'4': 'Dla $n=4$ wyrazy $a_4$ i $a_5$ są równe, więc nierówność $a_5<a_4$ nie zachodzi.'}},
  schemat=[{'pkt': 2, 'kryterium': 'Poprawne obie liczby: $-20$ oraz $3$.'}],
  hint=['Oblicz kilka pierwszych wyrazów albo zbadaj znak różnicy $a_{n+1}-a_n$.', '$a_{n+1}-a_n=2n-8$. Dla jakich $n$ ta różnica jest ujemna, a dla jakich równa zeru?'],
  rozwiazanie='$a_{n+1}-a_n=2n-8<0$ dla $n\\in\\{1,2,3\\}$, a dla $n=4$ różnica jest równa $0$. Najmniejsze wyrazy: $a_4=a_5=-20$.')

t('7', 'otwarte', 4, 'III', 'VII.3', 'W trójkącie $ABC$ dane są $|AC|=5$ i $|BC|=8$. Pole tego trójkąta jest równe $10\\sqrt3$.\n\n**Oblicz długość boku $AB$. Rozważ wszystkie możliwe przypadki.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawne oba wyniki: $7$ oraz $\\sqrt{129}$.'}, {'pkt': 3, 'kryterium': 'Poprawna długość boku $AB$ w jednym z przypadków.'}, {'pkt': 2, 'kryterium': 'Obie miary kąta: $60^\\circ$ oraz $120^\\circ$ (albo $\\cos\\gamma=\\pm\\frac12$).'}, {'pkt': 1, 'kryterium': 'Obliczenie $\\sin\\gamma=\\frac{\\sqrt3}{2}$, gdzie $\\gamma=|\\sphericalangle ACB|$.'}],
  odpowiedz='$|AB|=7$ albo $|AB|=\\sqrt{129}$',
  hint=['Ze wzoru $P=\\frac12ab\\sin\\gamma$ obliczysz sinus kąta $ACB$.', 'Ten sam sinus mają kąt ostry i kąt rozwarty: $60^\\circ$ i $120^\\circ$. W każdym przypadku użyj twierdzenia cosinusów.'],
  rozwiazanie='$\\frac12\\cdot5\\cdot8\\sin\\gamma=10\\sqrt3$, $\\sin\\gamma=\\frac{\\sqrt3}2$, $\\gamma=60^\\circ$ albo $\\gamma=120^\\circ$. $|AB|^2=89-80\\cos\\gamma$, czyli $49$ albo $129$. Stąd $|AB|=7$ albo $|AB|=\\sqrt{129}$.')

t('8', 'otwarte', 2, 'III', 'VIII.6', 'Ramię wycieraczki samochodowej obraca się wokół punktu $O$ o kąt $120^\\circ$. Pióro wycieraczki ma długość $40$ cm i leży na przedłużeniu ramienia. Koniec pióra bliższy punktowi $O$ jest od niego oddalony o $20$ cm (zobacz rysunek).\n\n**Oblicz pole powierzchni szyby, którą wyciera pióro.** ' + Z, rysunek=fig8(),
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $\\frac{3200\\pi}{3}$ cm².'}, {'pkt': 1, 'kryterium': 'Pole wycinka o promieniu $60$ cm ($1200\\pi$ cm²) albo wycinka o promieniu $20$ cm ($\\frac{400\\pi}3$ cm²).'}],
  odpowiedz='$\\frac{3200\\pi}{3}$ cm²',
  hint=['Wytarta część szyby to większy wycinek koła bez mniejszego wycinka.', 'Promienie wycinków to $60$ cm i $20$ cm, a kąt $120^\\circ$ to jedna trzecia kąta pełnego.'],
  rozwiazanie='$P=\\frac{120}{360}\\pi\\cdot60^2-\\frac{120}{360}\\pi\\cdot20^2=\\frac13\\pi(3600-400)=\\frac{3200\\pi}3$ cm².')

t('9', 'wybor', 1, 'I', 'IX.5 IX.4', WYB + '\n\nOkrąg $\\mathcal O$ ma równanie $(x-3)^2+(y+2)^2=5$. Obrazem okręgu $\\mathcal O$ w symetrii względem osi $Oy$ jest okrąg o równaniu',
  opcje={'A': '$(x-3)^2+(y-2)^2=5$', 'B': '$(x+3)^2+(y-2)^2=5$', 'C': '$(x+3)^2+(y+2)^2=5$', 'D': '$(x+3)^2+(y+2)^2=25$'}, poprawna='C',
  bledy={'A': 'To obraz w symetrii względem osi $Ox$: zmieniła się druga współrzędna środka.', 'B': 'Zmieniły się obie współrzędne środka. Tak działa symetria względem początku układu współrzędnych.', 'D': 'Środek jest poprawny, ale symetria nie zmienia promienia, a po prawej stronie stoi już $r^2=5$.'},
  hint=['Odczytaj środek okręgu $\\mathcal O$ i znajdź jego obraz.', 'Symetria względem osi $Oy$ zmienia znak pierwszej współrzędnej: $(3,-2)\\to(-3,-2)$.'],
  rozwiazanie='Środek $(3,-2)$ przechodzi na $(-3,-2)$, a promień się nie zmienia, więc obraz ma równanie $(x+3)^2+(y+2)^2=5$.')

t('10', 'wybor', 1, 'III', 'X.6', WYB + '\n\nPuste naczynie ma kształt stożka ustawionego wierzchołkiem w dół. Gdy wlano do niego $3$ pełne szklanki wody, jej powierzchnia znalazła się dokładnie w połowie wysokości naczynia (zobacz rysunek). Aby wypełnić naczynie po brzegi, trzeba dolać jeszcze', rysunek=fig10(),
  opcje={'A': '$3$ takie szklanki wody.', 'B': '$9$ takich szklanek wody.', 'C': '$21$ takich szklanek wody.', 'D': '$24$ takie szklanki wody.'}, poprawna='C',
  bledy={'A': 'Połowa wysokości nie oznacza połowy objętości: naczynie rozszerza się ku górze.', 'B': 'Skala $2$ podniesiona do kwadratu opisuje stosunek pól. Stosunek objętości to $2^3=8$.', 'D': 'Tyle szklanek mieści całe naczynie, a trzy już w nim są.'},
  hint=['Woda ma kształt stożka podobnego do całego naczynia. Jaka jest skala podobieństwa?', 'Skala jest równa $2$, więc objętość naczynia jest $2^3=8$ razy większa od objętości wody.'],
  rozwiazanie='Skala podobieństwa naczynia do stożka wody jest równa $2$, więc naczynie mieści $2^3\\cdot3=24$ szklanki. Trzeba dolać $24-3=21$ szklanek.')

t('11', 'otwarte', 2, 'IV', 'XI.1', 'W portmonetce jest dużo monet o nominałach $1$ zł, $2$ zł i $5$ zł.\n\n**Oblicz, na ile sposobów można zapłacić tymi monetami dokładnie $10$ zł.** Dwa sposoby są różne, jeśli różnią się liczbą monet któregoś nominału. Nie trzeba używać wszystkich nominałów. Zapisz obliczenia lub rozumowanie.',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $10$, z pełnym rozumowaniem.'}, {'pkt': 1, 'kryterium': 'Uporządkowane zliczanie z poprawną liczbą sposobów w co najmniej dwóch z trzech przypadków, np. względem liczby pięciozłotówek ($6$, $3$, $1$).'}],
  odpowiedz='$10$',
  hint=['Uporządkuj zliczanie: zacznij od największego nominału.', 'Przy ustalonej liczbie pięciozłotówek wystarczy wybrać liczbę dwuzłotówek, bo resztę dopełnią monety jednozłotowe.'],
  rozwiazanie='Bez pięciozłotówek: od $0$ do $5$ dwuzłotówek, $6$ sposobów. Jedna pięciozłotówka: zostaje $5$ zł, od $0$ do $2$ dwuzłotówek, $3$ sposoby. Dwie pięciozłotówki: $1$ sposób. Razem $6+3+1=10$.')

t('12', 'otwarte', 2, 'IV', 'XII.1 XI.2', 'Ścianki symetrycznej kostki w kształcie ośmiościanu foremnego są ponumerowane liczbami od $1$ do $8$. Rzucamy tą kostką dwa razy.\n\n**Oblicz prawdopodobieństwo zdarzenia polegającego na tym, że w drugim rzucie wypadnie większa liczba niż w pierwszym.** ' + Z,
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $\\frac7{16}$.'}, {'pkt': 1, 'kryterium': 'Liczba wszystkich zdarzeń elementarnych $64$ albo liczba zdarzeń sprzyjających $28$.'}],
  odpowiedz='$\\frac{7}{16}$',
  hint=['Wszystkich par wyników jest $8\\cdot8$. W ilu z nich obie liczby są równe?', 'Par z większą drugą liczbą jest tyle samo co par z większą pierwszą.'],
  rozwiazanie='$|\\Omega|=64$. Remisów jest $8$, a pozostałe $56$ par dzieli się po równo: $|A|=28$. $P(A)=\\frac{28}{64}=\\frac7{16}$.')

t('13', 'otwarte', 4, 'III', 'XIII V.11', 'Gdy bilet do małego kina kosztuje $30$ zł, na seans przychodzi $120$ widzów. Właściciel zauważył, że każda obniżka ceny o $1$ zł zwiększa liczbę widzów o $6$. Cenę biletu można obniżyć **tylko o wielokrotność $2$ zł**, bo na takie ceny pozwala automat biletowy. W sali jest $300$ miejsc.\n\n**Wyznacz wszystkie ceny biletu, przy których przychód ze sprzedaży biletów na seans jest największy. Oblicz ten przychód.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $26$ zł i $24$ zł, przychód $3744$ zł.'}, {'pkt': 3, 'kryterium': 'Pierwsza współrzędna wierzchołka $p=5$ oraz stwierdzenie, że obniżka musi być liczbą parzystą.'}, {'pkt': 2, 'kryterium': 'Pierwsza współrzędna wierzchołka $p=5$ albo miejsca zerowe $30$ i $-20$.'}, {'pkt': 1, 'kryterium': 'Wzór na przychód: $P(x)=(30-x)(120+6x)$, gdzie $x$ to obniżka w złotych.'}],
  odpowiedz='$26$ zł i $24$ zł; przychód $3744$ zł',
  hint=['Oznacz obniżkę przez $x$. Cena to $30-x$, a liczba widzów to $120+6x$.', 'Wierzchołek paraboli wypada dla $x=5$, ale $x$ musi być liczbą parzystą. Skorzystaj z symetrii paraboli.'],
  rozwiazanie='$P(x)=(30-x)(120+6x)=6(30-x)(20+x)$, $p=\\frac{30-20}2=5$. Obniżka jest parzysta, a najbliżej $5$ leżą $4$ i $6$, tak samo odległe od osi symetrii: $P(4)=26\\cdot144=3744$, $P(6)=24\\cdot156=3744$. Ceny: $26$ zł i $24$ zł.')

# ---------- sprawdzenie wyników ----------
assert 10000 * Fr(106, 100) ** 2 == 11236 and 10000 * Fr(105, 100) * Fr(107, 100) == 11235
for a, b in ((2, 3), (5, 7)): assert (12 * a * a * b + 8 * a * b * b + 4 * a * b) == 4 * a * b * (3 * a + 2 * b + 1)
assert [x for x in range(-50, 51) if x not in (0, 3) and Fr(x, x - 3) == Fr(x + 6, x * x - 3 * x)] == [-2]
assert 200 == 8 * 25 and 200 + 300 == 20 * 25 and Fr(25 * 3600, 1000) == 90
f5 = [-(Fr(i, 100)) ** 2 + 6 * Fr(i, 100) - 3 for i in range(201)]; assert max(f5) == 5 and min(f5) == -3
a6 = [n * n - 9 * n for n in range(1, 100)]; assert min(a6) == -20 and sum(a6[i + 1] < a6[i] for i in range(98)) == 3
for c2, cos in ((49, .5), (129, -.5)): assert math.isclose(c2, 25 + 64 - 80 * cos)
assert math.isclose(.5 * 5 * 8 * math.sqrt(1 - .25), 10 * math.sqrt(3))
assert Fr(1, 3) * (60 ** 2 - 20 ** 2) == Fr(3200, 3)
for k in range(12):   # punkty okręgu z zad. 9 odbite względem Oy
    x, y = 3 + math.sqrt(5) * math.cos(k), -2 + math.sqrt(5) * math.sin(k); assert math.isclose((-x + 3) ** 2 + (y + 2) ** 2, 5)
assert 3 * 2 ** 3 - 3 == 21
assert sum(a + 2 * b + 5 * c == 10 for a in range(11) for b in range(6) for c in range(3)) == 10
assert Fr(sum(b > a for a, b in itertools.product(range(1, 9), repeat=2)), 64) == Fr(7, 16)
P13 = {x: (30 - x) * (120 + 6 * x) for x in range(0, 31, 2) if 120 + 6 * x <= 300}; assert max(P13.values()) == 3744 and [30 - x for x in P13 if P13[x] == 3744] == [26, 24]
A.zapisz()
