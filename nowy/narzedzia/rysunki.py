"""Rysunki modułów do skórki „Plaża”: ołówek i rozcieńczona farba, każdy moduł w swojej barwie. Wynik: ../rys/*.webp.
Uruchomienie z katalogu narzedzia: python3 rysunki.py (numpy, Pillow)."""
import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
rng = np.random.default_rng(11); S = 6; OUT = '../rys/'
def szum(h, w, s):
    a = Image.fromarray((rng.random((h // s + 2, w // s + 2)) * 255).astype('uint8')); return np.asarray(a.resize((w, h), Image.BICUBIC), 'float32') / 255
def krz(p, n=14):   # Catmull-Rom
    p = [np.array(a, float) for a in p]; q = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]; o = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1:i + 3]
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o + [p[-1]]
def elp(x, y, a, b, t0=0, t1=360, k=0):
    k = math.radians(k); return [(x + a * math.cos(t) * math.cos(k) - b * math.sin(t) * math.sin(k), y + a * math.cos(t) * math.sin(k) + b * math.sin(t) * math.cos(k)) for t in np.radians(np.linspace(t0, t1, 60))]
BARWY = dict(quiz=(224, 138, 30), glos=(47, 111, 192), pyt=(194, 63, 98), test=(31, 143, 134), impo=(106, 79, 176), impr=(226, 98, 43), mat=(36, 88, 168), fisz=(79, 154, 74), kolo=(176, 72, 124))
class R:
    def __init__(s, w=110, h=110): s.w, s.h = w, h; s.m = Image.new('F', (w * S, h * S)); s.a = np.zeros((h * S, w * S), 'float32'); s.t = np.zeros_like(s.a)
    def l(s, p, g=1.15, moc=.85, raz=2):   # kreska: kilka lekko rozbieżnych przejść ołówka, nacisk zmienny
        p = [np.array(a, float) for a in p]
        seg = [p[0]]
        for a, b in zip(p, p[1:]):
            n = max(1, int(np.hypot(*(b - a)) / 1.5)); seg += [a + (b - a) * i / n for i in range(1, n + 1)]
        for r in range(raz):
            im = Image.new('L', (s.w * S, s.h * S)); d = ImageDraw.Draw(im); f = rng.random(4) * 6.28; j = .32 + .22 * r; N = len(seg)
            q = [(x + j * math.sin(i * .11 + f[0]) + .1 * math.sin(i * .5 + f[1]), y + j * math.sin(i * .09 + f[2]) + .1 * math.sin(i * .43 + f[3])) for i, (x, y) in enumerate(seg)]
            for i in range(N - 1):
                k = i / max(1, N - 1); w = g * (.62 + .38 * math.sin(math.pi * min(1, .12 + k * .9)) + .12 * math.sin(i * .2 + f[1])) * (1 if r == 0 else .6)
                d.line([(q[i][0] * S, q[i][1] * S), (q[i + 1][0] * S, q[i + 1][1] * S)], fill=int(255 * moc * (1 if r == 0 else .55)), width=max(1, int(w * S)))
            s.a = np.maximum(s.a, np.asarray(im, 'float32') / 255) if r == 0 else s.a + (1 - s.a) * np.asarray(im, 'float32') / 255 * .6
        return s
    def z(s, p): return s.l(list(p) + [p[0]])
    def c(s, poly, kat=52, co=2.3, moc=.42):   # kreskowanie cienia przycięte do wielokąta
        m = Image.new('L', (s.w * S, s.h * S)); ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in poly], fill=255); keep = s.a.copy(); s.a = np.zeros_like(s.a)
        k = math.radians(kat); u = np.array([math.cos(k), -math.sin(k)]); v = np.array([math.sin(k), math.cos(k)]); o = np.array([s.w / 2, s.h / 2])
        for t in np.arange(-90, 90, co): s.l([o + v * (t + rng.normal(0, .25)) - u * 90, o + v * t + u * 90], .7, moc, 1)
        b = s.a * (np.asarray(m, 'float32') / 255); s.a = keep + (1 - keep) * b; return s
    def tint(s, poly, moc=1.0):   # plama jednej barwy (atrament rozcieńczony wodą)
        m = Image.new('L', (s.w * S, s.h * S)); ImageDraw.Draw(m).polygon([(x * S + 5, y * S + 4) for x, y in poly], fill=255); s.t = np.maximum(s.t, np.asarray(m.filter(ImageFilter.GaussianBlur(S * .5)), 'float32') / 255 * moc); return s
    def wyt(s, poly):   # zasłonięcie tego, co z tyłu
        m = Image.new('L', (s.w * S, s.h * S)); ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in poly], fill=255); k = 1 - np.asarray(m, 'float32') / 255; s.a *= k; s.t *= k; return s
    def zapisz(s, n, gra=(43, 44, 48)):
        bar = BARWY[n]
        H, W = s.a.shape; z = .55 * szum(H, W, 4) + .45 * szum(H, W, 9); ziar = np.clip((z - .3) * 4.5, .28, 1)
        a = np.asarray(Image.fromarray((np.clip(s.a, 0, 1) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1)), 'float32') / 255 * ziar
        t = 1.35 * s.t * (.20 + .16 * szum(H, W, 60) + .05 * szum(H, W, 12)); al = a + t * (1 - a)
        rgb = (np.array(gra) * a[..., None] + np.array(bar) * (t * (1 - a))[..., None]) / np.maximum(al, 1e-4)[..., None]
        Image.fromarray(np.dstack([rgb, al * 255]).clip(0, 255).astype('uint8')).resize((s.w * 3, s.h * 3), Image.LANCZOS).save(OUT + n + '.webp', quality=78, alpha_quality=80, method=6)

# dzwonek na biurko (Quiz)
r = R(); kop = krz([(22, 74), (25, 52), (39, 36), (55, 32), (71, 36), (85, 52), (88, 74)]); r.tint(kop).l(kop); r.l(elp(55, 74, 33, 6, 0, 180)).l(elp(55, 74, 33, 6, 180, 360), .7, .4, 1)
r.l(krz([(16, 80), (30, 87), (55, 90), (80, 87), (94, 80)])).l([(22, 76), (16, 80)]).l([(88, 76), (94, 80)]).l(elp(55, 25, 7, 4)).l([(52, 29), (52, 33)]).l([(58, 29), (58, 33)])
r.c(krz([(66, 35), (84, 52), (87, 73), (72, 78), (73, 55)])).l(krz([(33, 62), (36, 51), (43, 44)]), .8, .35, 1); r.zapisz('quiz')
# urna (Głosowanie)
r = R(); A, B, C, D = (20, 50), (68, 56), (68, 96), (20, 88); E, F = (92, 44), (92, 82); G = (45, 39)
kar = [(42, 14), (64, 17), (61, 50), (39, 47)]; r.tint([A, B, C, D]).tint([B, E, F, C], .8).z([A, B, C, D]).l([B, E, F, C]).l([A, G, E]).c([B, E, F, C]).l([(38, 46.5), (68, 50)], 1.7).wyt([(42, 14), (64, 17), (61, 49), (39, 46)]).l([(39, 46.5), (42, 14), (64, 17), (61, 49)]).l([(47, 24), (59, 25.6)], .8, .6).l([(46.5, 30), (55, 31.2)], .8, .6); r.zapisz('glos')
# list ze znakiem zapytania (Pytania)
r = R(); L = [(17, 50), (83, 42), (92, 88), (26, 98)]; r.tint(L, .8).z(L).l([(17, 50), (57, 72), (83, 42)]).l([(26, 98), (49, 68)], .8, .55).l([(92, 88), (62, 66.5)], .8, .55).c([(26, 98), (92, 88), (91, 83), (25, 93)])
r.l(krz([(41, 14), (44, 7), (52, 4), (59, 9), (58, 17), (51, 22), (50, 29)]), 2, .95).l(elp(50, 36, 1, 1), 1.8, .95); r.zapisz('pyt')
# kartka z ołówkiem (Sprawdzian)
r = R(); K = [(24, 18), (74, 14), (82, 90), (32, 95)]; r.z(K)
for i, k in enumerate((40, 30, 36, 24)):
    y = 32 + i * 13; r.l([(34 + i * 1.4, y), (34 + i * 1.4 + k, y - 3)], .8, .5).l([(28 + i * 1.3, y - 1), (30 + i * 1.3, y + 1.5), (33.4 + i * 1.3, y - 4)], .9, .7)
o1 = [(92, 38), (97, 42), (60, 84), (52, 88), (55, 79.5)]; r.wyt(o1).tint([(92, 38), (97, 42), (60, 84), (55, 79.5)], 1).z(o1).l([(94.5, 40), (57.5, 82)], .7, .5).l([(55, 79.5), (57.5, 81), (60, 84)], .8).l([(52, 88), (54, 85.6)], 2.2).c([(94.5, 40), (97, 42), (60, 84), (57.5, 82)], 20, 1.8); r.zapisz('test')
# maska (Impostor)
r = R(); M = krz([(14, 40), (30, 33), (46, 38), (55, 43), (64, 38), (80, 33), (96, 40), (94, 58), (84, 71), (68, 70), (58, 60), (55, 57), (52, 60), (42, 70), (26, 71), (16, 58), (14, 40)])
r.tint(M).l(M)
for q in (elp(34, 53, 10, 6.5, 0, 360, 8), elp(76, 53, 10, 6.5, 0, 360, -8)): r.wyt(q).l(q)
r.c(krz([(96, 40), (94, 58), (84, 71), (70, 70), (80, 66), (90, 55)])).l(krz([(14, 42), (5, 48), (9, 62), (3, 78), (8, 90)])).l(krz([(96, 42), (104, 50), (99, 64), (106, 78), (100, 92)])).l(krz([(47, 42), (55, 47), (63, 42)]), .8, .5); r.zapisz('impo')
# lampiony (Impreza)
r = R(); r.l(krz([(4, 14), (30, 24), (55, 27), (82, 23), (106, 12)]))
for x, y, a, b, t in ((27, 48, 13, 15, .8), (58, 60, 16, 19, 1), (87, 44, 11, 13, .8)):
    yo = 24 if x < 60 else 23; yo = 27 if x == 58 else yo - (1 if x > 80 else 0); e = elp(x, y, a, b); r.tint(e, t).l(e).l([(x, yo), (x, y - b - 2)]).l([(x - 4, y - b - 1), (x + 4, y - b - 1)], 1.8).l([(x - 4, y + b + 1), (x + 4, y + b + 1)], 1.6).l(elp(x, y, a * .55, b, 90, 270), .7, .45, 1).l(elp(x, y, a * .55, b, -90, 90), .7, .45, 1).l([(x, y + b + 2), (x + .6, y + b + 9)], .8, .7).c(elp(x + a * .1, y, a * .88, b * .95, -75, 75), 60, 2.4)
r.zapisz('impr')
# cyrkiel (Matura)
r = R(); r.l(elp(38, 88, 46.7, 46.7, -37, 6), 1.1, .9).l([(38, 88), (84, 88)], .7, .4, 1).l(elp(56, 14, 4.5, 4.5)).l([(56, 9.5), (56, 3)], 2.2)
n1 = [(52, 17), (56.4, 19), (41, 78), (38, 88), (37, 77)]; n2 = [(56.4, 19), (60, 16.5), (72.5, 44), (75.4, 60), (67, 47)]; r.tint(n1).tint(n2).z(n1).z(n2).l([(72, 50), (76, 59.5)], 2).l(elp(54.5, 36, 13, 4, 20, 160), .9, .7).c(n2, 15, 1.8).l(elp(38, 88, 1, 1), 1.6); r.zapisz('mat')
# talia kart przewiązana sznurkiem (Fiszki)
r = R(); T = [(16, 52), (58, 34), (94, 50), (52, 72)]
for i in range(6, 0, -1):
    q = [(x + (.8 if i % 2 else -.6), y + i * 3.6) for x, y in T]; r.wyt(q).l([q[0], q[3], q[2]], .95, .8, 1)
r.wyt(T).tint(T, .7).z(T).c([(52, 72), (94, 50), (94, 71), (52, 93)], 60, 2.2, .35).l([(16, 52), (16, 73)]).l([(52, 72), (52, 94)], .8, .5).l([(94, 50), (94, 71)])
r.l([(37, 43), (73, 61), (73, 82.5)], 1.3).l([(76, 42), (34, 62), (34, 83)], 1.3).l(krz([(55, 52), (44, 42), (38, 47), (46, 53), (55, 52), (66, 43), (71, 49), (63, 54), (55, 52)]), 1.2).l(krz([(55, 52), (50, 60), (52, 66)]), 1.1).l(krz([(55, 52), (61, 60), (60, 67)]), 1.1); r.zapisz('fisz')
# dwudziestościan (Kółko)
r = R(); f = (1 + 5 ** .5) / 2; V = [np.array(p, float) for a in (-1, 1) for b in (-f, f) for p in ((0, a, b), (a, b, 0), (b, 0, a))]
ax, ay = .42, .3; Rx = np.array([[1, 0, 0], [0, math.cos(ax), -math.sin(ax)], [0, math.sin(ax), math.cos(ax)]]); Ry = np.array([[math.cos(ay), 0, math.sin(ay)], [0, 1, 0], [-math.sin(ay), 0, math.cos(ay)]]); V = [Rx @ Ry @ v for v in V]
P = [(55 + v[0] * 22.5, 54 + v[1] * 22.5) for v in V]; ed = [(i, j) for i in range(12) for j in range(i) if abs(np.linalg.norm(V[i] - V[j]) - 2) < .01]; fr = set()
for i in range(12):
    for j in range(i):
        for k in range(j):
            if all((a, b) in ed for a, b in ((i, j), (i, k), (j, k))):
                n = np.cross(V[j] - V[i], V[k] - V[i]); n = n * np.sign(n @ V[i]); n /= np.linalg.norm(n)
                if n[2] > 0:
                    fr |= {(i, j), (i, k), (j, k)}; j0 = float(n @ np.array([-.5, -.65, .57])); T = [P[i], P[j], P[k]]
                    r.tint(T, .55 + .45 * (1 - max(0, j0)))
                    if j0 < .55: r.c(T, 50 + 20 * j0, 2.6 - 1 * (.55 - j0), .3 + .25 * (.55 - j0))
for e in ed: r.l([P[e[0]], P[e[1]]], 1.2 if e in fr else .6, .9 if e in fr else .22, 2 if e in fr else 1)
r.zapisz('kolo')
