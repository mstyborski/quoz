"""Nagłówek skórki „Plaża”: plaża w późnym popołudniowym słońcu, która u dołu rozsypuje się w ozdobne kafelki, a potem w pojedyncze szkiełka na piasku.
Wynik: ../foto/plaza.webp (telefon, 1000 × 700, na ekranie w skali 1:2) i ../foto/plaza-szeroka.webp (szerszy ekran). Oba obrazy zakotwiczone są z prawej.
Uruchomienie z katalogu narzedzia: python3 plaza.py (numpy, Pillow)."""
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
rng = np.random.default_rng(11)
hexa = lambda s: np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)], float)

def szum(w, h, skala, okt=4):
    o = np.zeros((h, w)); a = 1; s = 0
    for k in range(okt):
        n = max(2, round(w / skala * 2 ** k)); m = max(2, round(h / skala * 2 ** k))
        g = Image.fromarray((rng.random((m + 1, n + 1)) * 255).astype('uint8')).resize((w, h), Image.BICUBIC)
        o += a * np.asarray(g, float) / 255; s += a; a *= .5
    return o / s

def linia(w, y, amp, dl, ost=.15):
    x = np.arange(w); f = rng.random(6) * 6.28
    r = sum(np.sin(x / dl * k * 6.28 + f[k - 1]) / k ** 1.4 for k in range(1, 5))
    return y + amp * r * .6 + ost * amp * (szum(w, 2, 26)[0] - .5) * 2

def pion(h, w, st):
    y = np.linspace(0, 1, h); p = [s[0] for s in st]
    k = np.stack([np.interp(y, p, [hexa(s[1])[c] for s in st]) for c in range(3)], -1)
    return np.repeat(k[:, None], w, 1)

def maska(w, h, rys, roz=0):
    m = Image.new('L', (w * 2, h * 2)); rys(ImageDraw.Draw(m)); m = m.resize((w, h), Image.LANCZOS)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(roz)) if roz else m, float)[..., None] / 255

nal = lambda im, m, k: im * (1 - m) + np.asarray(k, float) * m
def plaza(W, H=620, sl=None, hz=372, br=462):
    Y, X = np.mgrid[0:H, 0:W].astype(float); X0 = X - (W - 780)
    niebo = [(0, '9fbdcb'), (.35, 'd3dcd4'), (.62, 'fbe6bd'), (1, 'fbe6bd')]; sl = sl or (W - 190, 215)   # słońce 95 px (CSS) od prawej, tam stoi liczba osób
    im = pion(H, W, niebo)
    ch = np.clip((szum(W, H, 330) * .3 + np.asarray(Image.fromarray((szum(W // 5, H, 70) * 255).astype('uint8')).resize((W, H), Image.BICUBIC), float) / 255 * .7 - .53) * 5, 0, 1)
    im = nal(im, ch[..., None] * .5, hexa('fffaf0'))
    r = np.hypot(X - sl[0], Y - sl[1]); im = nal(im, (np.exp(-(r / 190) ** 1.3) * .8)[..., None], hexa('fff6da'))
    im = nal(im, np.clip((42 - r) / 2, 0, 1)[..., None], hexa('fffdf2'))
    # morze z pasem odbitego światła
    m = pion(H - hz, W, [(0, '9cc0c4'), (.4, '5f9aa3'), (1, '6ea6aa')])
    gl = H - hz; yy = np.arange(gl)[:, None].astype(float)
    # gładka tafla: tylko poziome, coraz rzadsze kreski światła pod słońcem
    def kreski(d):
        y = 3.
        while y < gl:
            for _ in range(3 if y < 40 else 2):
                sz = (15 + y * .55) * rng.uniform(.35, 1); x = sl[0] + rng.normal(0, 5 + y * .22)
                d.rounded_rectangle([2 * (x - sz), 2 * (hz + y), 2 * (x + sz), 2 * (hz + y + 1.2 + y * .018)], 3, fill=255)
            y += 3.4 + y * .07
    kr = maska(W, H, kreski, .6)[hz:]
    m = nal(m, (np.exp(-((X[:gl] - sl[0]) / (120 + yy)) ** 2) * .28)[..., None], hexa('f4f1da'))
    m = nal(m, kr * .85, hexa('fffbe9'))
    im[hz:] = m
    # dalekie klify i sosny
    for y, a, k in ((hz - 34, 13, 'a9bfc0'), (hz - 14, 11, '7d9c9c')):
        l = linia(W, y, a, 640, .5) + np.clip((X0[0] - (260 if a == 13 else 170)) * .18, 0, 80)
        im = nal(im, (np.clip(Y - l[None], 0, 1) * (Y < hz + 1))[..., None], hexa(k))
    # brzeg: mokry piasek, piana, wydma
    b = linia(W, br, 4, 1500, 0) + -14 * np.tanh((X0[0] - 390) / 400); pi = szum(W, H, 90) * .5 + .25
    im = nal(im, np.clip((Y - b + 9 + pi * 10) / 3, 0, 1)[..., None], hexa('fffdf5'))
    pk = pion(H, W, [(0, 'dcc7a0'), (.74, 'dcc7a0'), (1, 'f0dfba')])
    im = nal(im, np.clip((Y - b + 1 - pi * 7) / 5, 0, 1)[..., None], pk + (szum(W, H, 26) - .5)[..., None] * 16)
    return im

def ziarno(im, s=5): return np.clip(im + (rng.random(im.shape[:2]) - .5)[..., None] * s * 2, 0, 255).astype('uint8')

PIASEK = 'fbf3e3'
PANEL = [('1f4fa3', 'f6f1e4', '6fb1d6'), ('f0a52c', 'fbf0d2', 'd9541e'), ('1d8a78', 'eef3df', '9ccf6a'), ('b4406a', 'fae6dc', 'f2a03d'), ('1a86b0', 'fdf6e6', 'f3c23c'), ('5c4aa0', 'f3e6f0', 'e98ab0'), ('e8702a', 'fff3da', '2a63b0')]

def rozsyp(tlo, y0=470, y1=668, amp=16, q=2, wlk=1):
    """obraz przechodzi w odłamki, odłamki w pojedyncze szkiełka na piasku; nigdzie nie ma linii granicznej"""
    h, w = tlo.shape[:2]; pr = np.asarray(Image.fromarray(np.clip(tlo, 0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(9)), float)
    fala = lambda x: amp * np.sin((x - w) / 780 * 6.2832 * 1.05 + 2.5)
    T = lambda x, y: (y - fala(x) - y0) / (y1 - y0)
    P = []; brak = 0
    while brak < 700 * w / 780:
        p = np.array([rng.uniform(-20, w + 20), rng.uniform(y0 - 130, 800)]); t = np.clip(T(*p), 0, 1); odl = wlk * (20 - 7 * t) * (.72 + .6 * (np.sin(p[0] * .033 + 1) * np.sin(p[1] * .045) * .5 + .5))
        if not P or np.min(np.hypot(*(np.array(P) - p).T)) > odl: P.append(p); brak = 0
        else: brak += 1
    P = np.array(P, 'float32'); N = len(P); t = T(P[:, 0], P[:, 1])
    Y, X = np.mgrid[0:h * q, 0:w * q].astype('float32') / q; d1 = np.full(X.shape, 1e9, 'float32'); d2 = d1.copy(); nr = np.zeros(X.shape, 'int32')
    for i, (a, b) in enumerate(P):
        S = np.s_[max(0, int((b - 48) * q)):min(h * q, int((b + 48) * q)), max(0, int((a - 48) * q)):min(w * q, int((a + 48) * q))]
        d = np.hypot(X[S] - a, Y[S] - b); m = d < d1[S]; d2[S] = np.where(m, d1[S], np.minimum(d2[S], d)); nr[S] = np.where(m, i, nr[S]); d1[S] = np.where(m, d, d1[S])
    # szansa, że odłamek leży w danym miejscu: rośnie z góry, maleje ku dołowi
    sz = np.interp(t, [-.45, -.15, .08, .52, .82, 1.0, 1.02], [0, .25, 1, .97, .55, .22, 0])
    jest = rng.random(N) < sz
    # barwa: u góry ta z obrazu, niżej coraz śmielsza
    pal = np.array([[hexa(k) for k in p] for p in PANEL]); pn = np.floor((P[:, 0] - w) / 780 * 7 + rng.normal(0, .55, N)).astype(int) % 7; o = rng.random(N)
    t1 = np.where(o < .62, 0, np.where(o < .78, 1, 2)); t2 = np.where(t1 == 1, 0, 1); G1 = pal[pn, t1] * rng.uniform(.9, 1.08, (N, 1)); G2 = pal[pn, t2]
    xi = np.clip(P.astype(int), 0, [w - 1, h - 1]); O = pr[xi[:, 1], xi[:, 0]] * rng.uniform(.86, 1.16, (N, 1)); m = np.clip((t - .10 + rng.normal(0, .13, N)) / .30, 0, 1)[:, None]
    A = O * (1 - m) + G1 * m; B = O * (1 - m) + G2 * m
    kat = rng.uniform(0, 3.14, N); c, s_ = np.cos(kat)[nr], np.sin(kat)[nr]; ox, oy = rng.uniform(0, 60, N)[nr], rng.uniform(0, 60, N)[nr]
    a = (X * c + Y * s_ + ox) % 46 - 23; b = (-X * s_ + Y * c + oy) % 46 - 23; r = np.hypot(a, b); th = np.arctan2(b, a)
    wz = np.stack([r < 9 + 7 * np.cos(6 * th), np.abs((a + 23) % 15.3 - 7.6) < 3.6, np.abs(r % 11 - 5.5) < 2.4, np.abs(np.abs(a) - np.abs(b)) < 4, np.zeros_like(r, bool)])
    wyb = rng.choice(5, N, p=[.13, .13, .10, .08, .56]); W1 = np.take_along_axis(wz, wyb[nr][None], 0)[0]
    kol = np.where(W1[..., None], B[nr], A[nr]); pol = rng.normal(0, 1, (N, 2))
    kol *= (1 + .05 * pol[:, 0][nr] + .010 * ((X - P[nr, 0]) * pol[:, 0][nr] + (Y - P[nr, 1]) * pol[:, 1][nr]))[..., None]
    odst = np.interp(t, [-.3, .1, .5, 1.05], [3.5, 1.3, 2.6, 7.5]) + rng.uniform(0, 1.6, N) # im niżej, tym luźniej
    kr = np.clip((d2 - d1 - odst[nr]) / 1.1, 0, 1) * jest[nr]; mocn = np.interp(t, [-.45, 0, .15], [.35, .8, 1])[nr]
    # tło: obraz przechodzi w piasek pod odłamkami, bez krawędzi
    bg = np.asarray(Image.fromarray(np.clip(tlo, 0, 255).astype('uint8')).resize((w * q, h * q), Image.BICUBIC), float); f = np.clip((T(X, Y) - .16) / .42, 0, 1); f = f * f * (3 - 2 * f)
    im = nal(bg, f[..., None], hexa(PIASEK))
    ci = np.asarray(Image.fromarray((kr * 255).astype('uint8')).resize((w, h)).filter(ImageFilter.GaussianBlur(2.2)).resize((w * q, h * q)), float) / 255; ci = np.roll(ci, (5, -3), (0, 1))
    im = nal(im, (ci * .32 * np.clip(f, 0, 1))[..., None], hexa('8a6a48')); im = nal(im, (kr * mocn)[..., None], kol)
    bl = np.clip(1 - np.abs(d2 - d1 - odst[nr] - 2.2) / 1.2, 0, 1) * ((X - P[nr, 0]) - (Y - P[nr, 1]) > 3) * kr * mocn * .45; im = nal(im, bl[..., None], [255, 252, 242])
    return Image.fromarray(np.clip(im, 0, 255).astype('uint8')).resize((w, h), Image.LANCZOS)

def zapisz(w, n, q, skala, jak):
    p = plaza(w); p = np.concatenate([p, np.repeat(p[-1:], 220, 0)])
    im = ImageEnhance.Color(rozsyp(ziarno(p, 3).astype(float), q=q)).enhance(1.3).crop((0, 0, w, 700))
    im = np.asarray(im, float); y = np.clip((np.arange(700) - 660) / 38, 0, 1)[:, None, None]; im = im * (1 - y) + hexa(PIASEK) * y   # dół dokładnie w barwie tła strony
    Image.fromarray(im.round().astype('uint8')).resize((round(w * skala), round(700 * skala)), Image.LANCZOS).save(f'../foto/{n}.webp', quality=jak, method=6)

def galeria():
    """niższy nagłówek skórki „Galeria – plaża”, zakotwiczony pośrodku: słońce między nazwą a ikoną konta, morze i mozaika pod kartą „Od czego zacząć?”"""
    w, h = 4200, 600; p = plaza(w, 560, (w // 2 + 110, 118), 366, 416); p = np.concatenate([p, np.repeat(p[-1:], 140, 0)])
    im = ImageEnhance.Color(rozsyp(ziarno(p, 3).astype(float), 432, 588, 10, 1, 1.5)).enhance(1.3).crop((0, 0, w, h))
    im = np.asarray(im, float); y = np.clip((np.arange(h) - 562) / 36, 0, 1)[:, None, None]; im = im * (1 - y) + hexa(PIASEK) * y
    im = Image.fromarray(im.round().astype('uint8')); im.save('../foto/plaza-galeria-szeroka.webp', quality=78, method=6)
    im.crop((w // 2 - 750, 0, w // 2 + 750, h)).save('../foto/plaza-galeria.webp', quality=84, method=6)

if __name__ == '__main__':
    zapisz(1000, 'plaza', 2, 1, 86)
    zapisz(3200, 'plaza-szeroka', 1, .75, 82)
    galeria()
