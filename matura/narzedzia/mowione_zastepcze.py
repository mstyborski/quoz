"""Nagranie zastępcze rozwiązania mówionego (prototyp, matura/mowione/).

Pismo powstaje ze szkieletu glifów (matplotlib mathtext -> bitmapa -> szkielet -> linie),
głos czyta syntezator mowy w przeglądarce na podstawie pola „napis”.
Prawdziwe nagranie autora zastępuje to w całości (narzędzie matura/mowione/nagraj.html).

Uruchomienie: python3 matura/narzedzia/mowione_zastepcze.py
Wymaga: matplotlib, scikit-image, numpy.
"""
import json, math, os, io
import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from skimage.morphology import skeletonize

matplotlib.rcParams['mathtext.fontset'] = 'dejavusans'
TU = os.path.dirname(os.path.abspath(__file__))
WY = os.path.join(TU, '..', 'mowione', 'dane', 'PP-2025-05-15.json')

W, H = 1000, 1400           # strona w jednostkach logicznych
PX = 0.46                   # jednostki strony na piksel rysunku pomocniczego
INK, RED = 0, 1             # kolory z palety odtwarzacza


def bitmapa(tekst, rozmiar=64):
    fig = plt.figure(figsize=(1, 1), dpi=100)
    fig.text(0, 0, tekst, fontsize=rozmiar, color='black')
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=100, bbox_inches='tight', pad_inches=0.05, transparent=False, facecolor='white')
    plt.close(fig)
    buf.seek(0)
    img = plt.imread(buf)[..., :3].mean(axis=2)
    return img < 0.5


SAS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def sciezki(maska):
    sk = skeletonize(maska)
    pts = set(zip(*np.nonzero(sk)))
    def sasiedzi(p):
        return [(p[0] + a, p[1] + b) for a, b in SAS if (p[0] + a, p[1] + b) in pts]
    uzyte = set()
    wynik = []
    def krawedz(a, b):
        return (a, b) if a < b else (b, a)
    def wolne(p):
        return [q for q in sasiedzi(p) if krawedz(p, q) not in uzyte]
    while True:
        kandydaci = [p for p in pts if wolne(p)]
        if not kandydaci:
            break
        konce = [p for p in kandydaci if len(sasiedzi(p)) == 1]
        start = min(konce or kandydaci, key=lambda p: (p[1], p[0]))
        sc = [start]
        p = start
        kier = None
        while True:
            nast = wolne(p)
            if not nast:
                break
            if kier is not None:
                nast.sort(key=lambda q: -((q[0] - p[0]) * kier[0] + (q[1] - p[1]) * kier[1]))
            q = nast[0]
            uzyte.add(krawedz(p, q))
            kier = (q[0] - p[0], q[1] - p[1])
            p = q
            sc.append(p)
        if len(sc) >= 2:
            wynik.append(sc)
    return wynik


def wygladz(sc, krok=3):
    a = np.array(sc, dtype=float)
    if len(a) > 5:
        k = np.ones(5) / 5
        a = np.stack([np.convolve(np.pad(a[:, i], 2, mode='edge'), k, mode='valid') for i in range(2)], axis=1)
    a = a[::krok] if len(a) > krok * 2 else a
    return a


def linia(tekst, x0, y0, kolor=INK, skala=1.0):
    """Zwraca (ślady bez czasu, wysokość w jednostkach strony). Punkty (x, y)."""
    m = bitmapa(tekst)
    h = m.shape[0] * PX * skala
    sl = []
    for sc in sciezki(m):
        a = wygladz(sc)
        xy = [(x0 + c * PX * skala, y0 + r * PX * skala) for r, c in a]
        sl.append({'k': kolor, 'xy': xy})
    sl.sort(key=lambda s: min(p[0] for p in s['xy']))
    return sl, h


def kreska(pkt, kolor=INK):
    xy = []
    for (xa, ya), (xb, yb) in zip(pkt, pkt[1:]):
        n = max(2, int(math.hypot(xb - xa, yb - ya) / 6))
        xy += [(xa + (xb - xa) * i / n, ya + (yb - ya) * i / n) for i in range(n)]
    xy.append(pkt[-1])
    return {'k': kolor, 'xy': xy}


def czasy(slady, start_ms, koniec_ms):
    """Rozkłada pisanie równomiernie w czasie [start, koniec] z przerwami na podniesienie pióra."""
    dl = [sum(math.dist(a, b) for a, b in zip(s['xy'], s['xy'][1:])) for s in slady]
    przerwy = 110 * (len(slady) - 1)
    v = sum(dl) / max(1, (koniec_ms - start_ms - przerwy))
    v = min(max(v, 0.25), 1.4)
    t = start_ms
    out = []
    for s, d in zip(slady, dl):
        p = []
        prev = s['xy'][0]
        for xy in s['xy']:
            t += math.dist(prev, xy) / v
            prev = xy
            p += [round(xy[0]), round(xy[1]), round(t)]
        out.append({'k': s['k'], 'p': p})
        t += 110
    return out, t


def czas_mowy(napis):
    return len(napis) / 14.0 * 1000


def krok(linie, napis, **reszta):
    """linie: lista (tekst, x, y, kolor) albo gotowych śladów ('kreska', punkty, kolor)."""
    sl = []
    for el in linie:
        if el[0] == 'kreska':
            sl.append(kreska(el[1], el[2] if len(el) > 2 else INK))
        else:
            s, _ = linia(*el)
            sl += s
    mowa = czas_mowy(napis)
    p, kon = czasy(sl, 900, max(2500, 0.72 * mowa))
    return {'slady': p, 'czas': round(max(mowa, kon) + 600), 'audio': None}


def wysokosc(tekst):
    return bitmapa(tekst).shape[0] * PX


def main():
    X = 60
    y = 40
    G = 22   # odstęp między liniami
    S = 40   # dodatkowy odstęp między krokami

    def nast(tekst):
        nonlocal y
        y0 = y
        y += wysokosc(tekst) + G
        return y0

    L1 = r'$2(m^2+3)=(2m+11)+(5-m)$'
    L2a, L2b = r'$2m^2+6=m+16$', r'$2m^2-m-10=0$'
    L3a = r'$\Delta=1+80=81,\quad \sqrt{\Delta}=9$'
    L3b = r'$m=\dfrac{1-9}{4}=-2\quad$ lub $\quad m=\dfrac{1+9}{4}=\dfrac{5}{2}$'
    L4 = r'$m=-2:\ \ (7,\ 7,\ 7)$  stały, odrzucamy'
    L5a = r'$m=\dfrac{5}{2}:\ \ (16;\ 9{,}25;\ 2{,}5)$'
    L5b = r'$r=-6{,}75<0$  malejący'
    L6 = r'Odp. $m=\dfrac{5}{2}$'

    y1 = nast(L1); y += S
    y2a = nast(L2a); y2b = nast(L2b); y += S
    y3a = nast(L3a); y3b = nast(L3b); y += S
    y4 = nast(L4); y += S
    y5a = nast(L5a); y5b = nast(L5b); y += S
    y6 = nast(L6)
    assert y < H - 20, y
    h6 = wysokosc(L6)
    w6 = bitmapa(L6).shape[1] * PX
    w4 = bitmapa(r'$m=-2$').shape[1] * PX
    h4 = wysokosc(L4)
    B1 = r'$(m^2+3)^2=(2m+11)(5-m)$'
    wb1, hb1 = bitmapa(B1).shape[1] * PX, wysokosc(B1)

    kroki = [
        dict(
            pytanie='Od czego zaczniesz? Jaki warunek spełniają trzy kolejne wyrazy ciągu arytmetycznego?',
            zapis=[r'2\left(m^2+3\right)=(2m+11)+(5-m)'],
            napis='Zacznijmy od warunku, który zapewnia, że ciąg jest arytmetyczny. Środkowy wyraz takiego ciągu jest średnią arytmetyczną wyrazów skrajnych. Zapiszmy to bez ułamka: podwojony środkowy wyraz jest równy sumie skrajnych.',
            linie=[(L1, X, y1)],
            odg=dict(
                tytul='Warunek jak dla ciągu geometrycznego',
                napis='Częsta pomyłka w tym miejscu to warunek, w którym kwadrat środkowego wyrazu jest równy iloczynowi skrajnych. Tak wygląda warunek dla ciągu geometrycznego. Prowadzi do równania czwartego stopnia, które spełnia wprawdzie m równe minus dwa, bo ciąg stały jest zarazem arytmetyczny i geometryczny, ale nie spełnia go m równe pięć drugich. W ciągu arytmetycznym środkowy wyraz jest średnią skrajnych, więc porównujemy sumy.',
                linie=[(B1, X, y1, RED),
                       ('kreska', [(X - 10, y1 + hb1 * 0.75), (X + wb1 + 10, y1 + hb1 * 0.3)], RED)],
            ),
        ),
        dict(
            pytanie='Jak uporządkujesz to równanie?',
            zapis=[r'2m^2+6=m+16', r'2m^2-m-10=0'],
            napis='Wymnóżmy lewą stronę i dodajmy wyrazy po prawej. Otrzymujemy dwa m kwadrat plus sześć równa się m plus szesnaście. Po przeniesieniu wszystkiego na lewą stronę mamy równanie kwadratowe: dwa m kwadrat minus m minus dziesięć równa się zero.',
            linie=[(L2a, X, y2a), (L2b, X, y2b)],
        ),
        dict(
            pytanie='Jak rozwiążesz to równanie kwadratowe?',
            zapis=[r'\Delta=1+80=81,\quad \sqrt{\Delta}=9', r'm=\frac{1-9}{4}=-2\quad\text{lub}\quad m=\frac{1+9}{4}=\frac52'],
            napis='Obliczmy wyróżnik: jeden plus osiemdziesiąt, czyli osiemdziesiąt jeden. Jego pierwiastek to dziewięć. Stąd m jest równe minus dwa albo pięć drugich.',
            linie=[(L3a, X, y3a), (L3b, X, y3b)],
        ),
        dict(
            pytanie='Mamy dwie wartości m. Czy obie spełniają warunki zadania?',
            zapis=[r'm=-2:\ (7,\ 7,\ 7)\ \text{– ciąg stały, odrzucamy}'],
            napis='Teraz najważniejsze miejsce tego zadania. Sprawdźmy m równe minus dwa. Wszystkie trzy wyrazy są wtedy równe siedem. Ciąg jest arytmetyczny, ale stały, więc nie maleje. Tę wartość odrzucamy.',
            linie=[(L4, X, y4)],
            odg=dict(
                tytul='Obie wartości w odpowiedzi',
                napis='Wiele osób kończy w tym miejscu i podaje obie wartości m. Zobaczmy, co się wtedy dzieje dla m równego minus dwa. Otrzymujemy ciąg siedem, siedem, siedem. Jest arytmetyczny, ale nie jest malejący. Polecenie stawia dwa warunki, więc trzeba sprawdzić oba.',
                linie=[(r'Odp. $m=-2$  lub  $m=\dfrac{5}{2}\ \ ?$', X, y4, RED)],
            ),
        ),
        dict(
            pytanie='Sprawdź drugą wartość. Jakie wyrazy otrzymasz?',
            zapis=[r'm=\frac52:\ (16;\ 9{,}25;\ 2{,}5)', r'r=-6{,}75<0\ \text{– ciąg malejący}'],
            napis='Dla m równego pięć drugich wyrazy ciągu to szesnaście, dziewięć i jedna czwarta oraz dwa i pół. Różnica ciągu wynosi minus sześć i trzy czwarte. Jest ujemna, więc ciąg maleje.',
            linie=[(L5a, X, y5a), (L5b, X, y5b)],
        ),
        dict(
            pytanie='Jak brzmi odpowiedź?',
            zapis=[r'\text{Odpowiedź: } m=\frac52'],
            napis='Odpowiedź: m jest równe pięć drugich. Zapamiętajmy, że warunek arytmetyczności to dopiero połowa pracy. To, czy ciąg maleje, trzeba sprawdzić osobno.',
            linie=[(L6, X, y6), ('kreska', [(X - 12, y6 - 10), (X + w6 + 14, y6 - 12), (X + w6 + 12, y6 + h6 + 10),
                                             (X - 10, y6 + h6 + 12), (X - 12, y6 - 10)])],
        ),
    ]

    wynik = []
    for k in kroki:
        rec = krok(k['linie'], k['napis'])
        el = dict(pytanie=k['pytanie'], zapis=k['zapis'], napis=k['napis'], nagranie=rec)
        if 'odg' in k:
            o = k['odg']
            el['odgalezienie'] = dict(tytul=o['tytul'], napis=o['napis'], nagranie=krok(o['linie'], o['napis']))
        wynik.append(el)

    dane = dict(
        format='qm-mowione/1',
        id='PP-2025-05-15',
        zastepcze=True,
        autor='nagranie zastępcze',
        strona=dict(w=W, h=round(y + 50)),
        zadanie=dict(
            zrodlo='CKE, egzamin maturalny z matematyki, poziom podstawowy, maj 2025, zad. 15 (0–3 pkt)',
            tresc=r'**Wyznacz wartość $m$, dla której trzywyrazowy ciąg $(2m+11,\ m^2+3,\ 5-m)$ jest arytmetyczny i malejący.** Zapisz obliczenia.',
        ),
        kroki=wynik,
    )

    # Asercje matematyczne (zasada repozytorium: każdy wynik sprawdzony)
    for m, ciag in ((-2, (7, 7, 7)), (2.5, (16, 9.25, 2.5))):
        c = (2 * m + 11, m * m + 3, 5 - m)
        assert c == ciag, (m, c)
        assert 2 * c[1] == c[0] + c[2]
        assert 2 * m * m - m - 10 == 0
    assert (1 + 80) == 81 and (1 - 9) / 4 == -2 and (1 + 9) / 4 == 2.5
    assert 9.25 - 16 == -6.75 and 2.5 - 9.25 == -6.75
    # odgałęzienie: warunek geometryczny (m^2+3)^2=(2m+11)(5-m) spełnia m=-2 (ciąg stały), ale nie m=5/2
    assert (4 + 3) ** 2 == (-4 + 11) * (5 + 2)
    assert (6.25 + 3) ** 2 != (5 + 11) * (5 - 2.5)

    with open(WY, 'w', encoding='utf-8') as f:
        json.dump(dane, f, ensure_ascii=False, separators=(',', ':'))
    n = sum(len(s['p']) // 3 for k in wynik for s in k['nagranie']['slady'])
    print('zapisano', WY, os.path.getsize(WY), 'B,', n, 'punktów, dół strony', round(y))


if __name__ == '__main__':
    main()
