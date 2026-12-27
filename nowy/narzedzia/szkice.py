# Szkice matematyczne skórki „Notatki” (nowy/szkice/*.webp): rysunki i wzory jakby kredką świecową.
# Każdy szkic to maska (kreski i pismo Caveat, znaki spoza kroju rysowane ręcznie), lekko pofalowana i przepuszczona przez ziarno papieru.
# Użycie: python3 nowy/narzedzia/szkice.py CAVEAT.ttf   (krój z vendor/fonts/quoz/caveat.woff2 po rozpakowaniu, np. fontTools)
# Wymagania: numpy, Pillow.
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
KAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'szkice'); os.makedirs(KAT, exist_ok=True)
FONT, S = sys.argv[1], 6   # S: nadpróbkowanie względem jednostek rysunku; plik wynikowy ma 3 piksele na jednostkę
rng = np.random.default_rng(7)

def szum(h, w, sy, sx):
    a = Image.fromarray((rng.random((max(2, h // sy + 2), max(2, w // sx + 2))) * 255).astype('uint8'))
    return np.asarray(a.resize((w, h), Image.BICUBIC), dtype='float32') / 255

class Szkic:
    def __init__(s, w, h): s.w, s.h, s.war = w, h, []
    def maska(s, kol, moc):
        m = Image.new('L', (s.w * S, s.h * S)); s.war.append((m, kol, moc)); return ImageDraw.Draw(m)
    def kreska(s, pkt, kol, gr=2.2, moc=1.0, przer=0):
        d = s.maska(kol, moc); p = [(x * S, y * S) for x, y in pkt]; r = gr * S / 2
        if przer:   # linia przerywana: odcinek od pierwszego do ostatniego punktu
            (x0, y0), (x1, y1) = p[0], p[-1]; n = int(math.hypot(x1 - x0, y1 - y0) / (przer * S))
            for i in range(0, n, 2): d.line([(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n), (x0 + (x1 - x0) * (i + 1) / n, y0 + (y1 - y0) * (i + 1) / n)], fill=255, width=int(2 * r))
            return s
        d.line(p, fill=255, width=int(2 * r), joint='curve')
        for x, y in (p[0], p[-1]): d.ellipse((x - r, y - r, x + r, y + r), fill=255)
        return s
    def strzalka(s, a, b, kol, gr=1.8, g=4.5):
        s.kreska([a, b], kol, gr); k = math.atan2(b[1] - a[1], b[0] - a[0])
        return s.kreska([(b[0] - g * math.cos(k + z), b[1] - g * math.sin(k + z)) if z else b for z in (.5, 0, -.5)], kol, gr)
    def tekst(s, x, y, t, kol, r=20):   # y: linia pisma
        s.maska(kol, 1).text((x * S, y * S), t, fill=255, font=ImageFont.truetype(FONT, int(r * S)), anchor='ls'); return s
    # znaki, których nie ma w kroju Caveat
    def calka(s, x, y, h, kol, kolo=0):
        p = [(.2, -.4), (.15, -.48), (.08, -.47), (.045, -.36), (.015, -.12), (-.015, .12), (-.045, .36), (-.08, .47), (-.15, .48), (-.2, .4)]
        for _ in range(3): p = [p[0]] + [((a[0] * k + b[0] * (4 - k)) / 4, (a[1] * k + b[1] * (4 - k)) / 4) for a, b in zip(p, p[1:]) for k in (3, 1)] + [p[-1]]   # wygładzenie łamanej
        s.kreska([(x + h * a, y + h * b) for a, b in p], kol, 2.3)
        if kolo: s.kreska([(x + 4.2 * math.cos(a), y + 4.2 * math.sin(a)) for a in np.linspace(0, 6.4, 40)], kol, 1.6)
        return s
    def theta(s, x, y, r, kol): return s.kreska([(x + .26 * r * math.cos(a) + .06 * r * math.sin(a), y - .36 * r - .36 * r * math.sin(a)) for a in np.linspace(0, 6.4, 40)], kol, 1.7).kreska([(x - .2 * r, y - .36 * r), (x + .2 * r, y - .38 * r)], kol, 1.5)
    def pi(s, x, y, r, kol): return s.kreska([(x, y - .42 * r), (x + .1 * r, y - .5 * r), (x + .62 * r, y - .5 * r)], kol, 1.8).kreska([(x + .2 * r, y - .48 * r), (x + .12 * r, y)], kol, 1.8).kreska([(x + .46 * r, y - .48 * r), (x + .45 * r, y - .08 * r), (x + .55 * r, y)], kol, 1.8)
    def nieskon(s, x, y, r, kol): return s.kreska([(x + r * math.cos(a) / (1 + math.sin(a) ** 2), y + 1.2 * r * math.sin(a) * math.cos(a) / (1 + math.sin(a) ** 2)) for a in np.linspace(0, 6.3, 50)], kol, 1.5)
    def zapisz(s, n):
        W, H = s.w * S, s.h * S; dx, dy = ((szum(H, W, 5 * S, 5 * S) - .5) * 1.3 * S for _ in '12')
        yy, xx = np.mgrid[0:H, 0:W]; iy, ix = np.clip(yy + dy, 0, H - 1).astype(int), np.clip(xx + dx, 0, W - 1).astype(int)
        zi = .55 * szum(H, W, 3, 4) + .45 * szum(H, W, 6, 9); ziarno = np.clip((zi - .36) * 7, 0, 1) * .8 + .2
        rgb, al = np.zeros((H, W, 3), 'float32'), np.zeros((H, W), 'float32')
        for m, kol, moc in s.war:
            a = np.asarray(m.filter(ImageFilter.GaussianBlur(S * .12)), dtype='float32')[iy, ix] / 255 * ziarno * moc
            c = np.array([int(kol[i:i + 2], 16) for i in (1, 3, 5)], 'float32'); rgb += (c - rgb) * (a / np.maximum(al + a - al * a, 1e-4))[..., None]; al = al + a - al * a
        im = Image.fromarray(np.dstack([rgb, al * 215]).clip(0, 255).astype('uint8')).resize((s.w * 3, s.h * 3), Image.LANCZOS)
        im.save(os.path.join(KAT, n + '.webp'), quality=72, alpha_quality=70, method=6)

N, C, Z, B, O, F = '#24519c', '#b8412f', '#1d7a4c', '#8a5a10', '#a8500c', '#6a4aa0'   # granat, czerwień, zieleń, brąz, pomarańcz, fiolet
def osie(s, x0, x1, y, yo, y0, y1, kol): return s.strzalka((x0, y), (x1, y), kol).strzalka((yo, y0), (yo, y1), kol)
kr = lambda f, a, b, n=90: [f(t) for t in np.linspace(a, b, n)]

# 1. układ współrzędnych z krzywą trzeciego stopnia i styczną
s = osie(Szkic(120, 64), 6, 112, 40, 46, 61, 5, N); s.tekst(105, 53, 'x', N, 15).tekst(34, 14, 'y', N, 15)
for i in (-2, -1, 1, 2, 3): s.kreska([(46 + 14 * i, 38), (46 + 14 * i, 42)], N, 1.3)
f = lambda u: .33 * u ** 3 - 1.1 * u
s.kreska(kr(lambda u: (46 + 14 * u, 40 - 14 * f(u)), -2.35, 2.55), C, 2.4).kreska([(46 + 14 * u, 40 - 14 * (f(1.6) + 1.43 * (u - 1.6))) for u in (.5, 2.9)], O, 1.5).zapisz('osie')
# 2. krzywa Gaussa z zakreskowanym polem
s = Szkic(120, 64); g = lambda u: math.exp(-u * u / 2); X = lambda u: 60 + 17 * u; Y = lambda u: 52 - 42 * g(u)
for u in np.arange(-.95, 1.05, .19): s.kreska([(X(u) - 2, 51), (X(u) + 2, max(Y(u) + 3, Y(u + .1) + 3))], O, 1.1, .75)
s.strzalka((5, 52), (115, 52), C).kreska(kr(lambda u: (X(u), Y(u)), -3.1, 3.1), C, 2.4)
for u in (-1, 1): s.kreska([(X(u), 53), (X(u), Y(u))], C, 1.3, przer=3)
s.zapisz('gauss')
# 3. całka Gaussa
s = Szkic(132, 58).calka(14, 31, 42, B); s.kreska([(10.5, 55), (13.5, 55)], B, 1.3).nieskon(19, 55, 3.4, B).nieskon(27, 6, 3.4, B)
s.tekst(30, 37, 'e', B, 26).tekst(41, 26, '−x', B, 14).tekst(52, 20, '2', B, 10).tekst(59, 37, 'dx =', B, 23).kreska([(95, 30), (98, 28), (102, 40), (107, 15), (127, 14)], B, 1.8).pi(110, 38, 26, B).zapisz('calka')
# 4. macierz obrotu
s = Szkic(124, 60); 
for z, x in ((1, 8), (-1, 116)): s.kreska(kr(lambda t: (x + z * 5 * t * t, 30 + 26 * t), -1, 1, 30), Z, 2.2)
s.tekst(17, 25, 'cos', Z, 21).theta(47, 25, 18, Z).tekst(62, 25, '−sin', Z, 21).theta(100, 25, 18, Z).tekst(19, 49, 'sin', Z, 21).theta(47, 49, 18, Z).tekst(70, 49, 'cos', Z, 21).theta(100, 49, 18, Z).zapisz('obrot')
# 5. wykres funkcji gamma Eulera (dokładne wartości, asymptoty w 0, −1, −2, −3)
s = Szkic(132, 72); X = lambda u: 74 + 15 * u; Y = lambda v: 38 - 5.2 * v; osie(s, 5, 128, 38, 74, 70, 3, B)
for k in (-1, -2, -3): s.kreska([(X(k), 5), (X(k), 69)], B, 1, .7, przer=3)
for a, b in ((-3.98, -3.02), (-2.99, -2.005), (-1.98, -1.02), (-.97, -.03), (.03, 3.95)):
    p = [(X(u), Y(math.gamma(u))) for u in np.linspace(a, b, 400) if abs(math.gamma(u)) < 6.2]; s.kreska(p, C, 2.2)
s.kreska([(98, 62), (98, 47), (107, 47)], C, 1.8).tekst(106, 62, '(x)', C, 17).zapisz('gamma')
# 6. okrąg jednostkowy z kątem i rzutami
s = Szkic(96, 72); q = .85; P = (44 + 27 * math.cos(q), 38 - 27 * math.sin(q)); osie(s, 6, 90, 38, 44, 70, 3, F)
s.kreska(kr(lambda t: (44 + 27 * math.cos(t), 38 - 27 * math.sin(t)), 0, 6.35), F, 2.2).kreska([(44, 38), P], C, 2.2).kreska([P, (P[0], 38)], N, 1.6, przer=2.5)
s.kreska(kr(lambda t: (44 + 10 * math.cos(t), 38 - 10 * math.sin(t)), 0, q, 20), C, 1.4).tekst(P[0] + 4, P[1] + 1, 'e', C, 19).tekst(P[0] + 12, P[1] - 7, 'i', C, 13).theta(P[0] + 20, P[1] - 7, 13, C).zapisz('okrag')
# 7. wzór całkowy Cauchy’ego (stopka)
s = Szkic(220, 64).tekst(4, 41, 'f(a) =', N, 26); s.tekst(76, 27, '1', N, 21).kreska([(64, 33), (96, 34)], N, 1.7).tekst(65, 52, '2', N, 20).pi(75, 52, 20, N).tekst(89, 52, 'i', N, 20)
s.calka(114, 33, 48, C, 1).tekst(135, 27, 'f(z)', N, 21).kreska([(128, 33), (170, 34)], N, 1.7).tekst(131, 52, 'z − a', N, 20).tekst(176, 41, 'dz', N, 25).zapisz('cauchy')
print({f: os.path.getsize(os.path.join(KAT, f)) for f in sorted(os.listdir(KAT))})
