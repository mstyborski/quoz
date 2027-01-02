# Gmach z oknem witrażowym do przejścia z Fiszek do QUOZ (nowy/fiszki/budynek.js). Rysunek własny, liczony z geometrii; nawiązuje do
# neorenesansu Gmachu Głównego Politechniki Gdańskiej: cegła z pasami piaskowca, szczyty z wolutami i obeliskami, wieżyczka z zegarem.
# Dwie pory: dzień (późne popołudnie, jasne skórki) i zmierzch (ciemne skórki). Okrągłe okno (środek 1000,600, promień 92) wypełnia mozaika na stronie.
# Użycie: python3 nowy/narzedzia/gmach.py   → nowy/fiszki/gmach-dzien.webp, gmach-zmierzch.webp
import io, math, os, random, sys
import numpy as np
from PIL import Image, ImageChops, ImageFilter
from playwright.sync_api import sync_playwright
W, H, CX = 2000, 1000, 1000
RX, RY, RR = 1000, 600, 92
PORY = {   # barwy rozwodnione, jak w akwareli (uwaga właściciela z 2027-01-02: „kolorystycznie bardziej delikatny. W stronę akwareli”)
 'dzien': dict(niebo=['#a9c9df', '#d3e1e4', '#f6e6cd', '#f8d9b8'], cegla=['#e6b3a0', '#d79f8e'], pas='#f8eedb', pas2='#e6d3b4', cien='#7a5a5c', dach=['#d6a596', '#bd8b85'], miedz=['#b9d8cb', '#8db9ab'], szklo=['#8ba3b8', '#c3d6de'], swiatlo='#fbe7b8', lampy=.16, zloto='#e9c46f', drzewa=['#a9bb92', '#869f83'], ton='#ffd9a0', tono=.12, plac=['#f1e2c6', '#e2cda9'], chmury=('#fffaf0', .8), ziarno=.05, papier=(255, 252, 245)),
 'zmierzch': dict(niebo=['#5f7496', '#93a0b8', '#dcbcb4', '#f5d2b2'], cegla=['#d3a08f', '#b5867f'], pas='#ecd5ba', pas2='#c6a695', cien='#3d3150', dach=['#a07f80', '#80697a'], miedz=['#94bdb0', '#68928f'], szklo=['#59628c', '#8087ab'], swiatlo='#fbdc9a', lampy=.72, zloto='#f3d28a', drzewa=['#7f8dab', '#687699'], ton='#ffc08e', tono=.10, plac=['#8f7d93', '#6a6383'], chmury=('#ffd9c4', .42), ziarno=.06, papier=(226, 214, 224)),
}
def rysuj(P):
    R = random.Random(7); o = []; a = o.append
    f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
    rect = lambda x, y, w, h, c, e='': a(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{c}" {e}/>')
    path = lambda d, c, e='': a(f'<path d="{d}" fill="{c}" {e}/>')
    g = lambda i, K, x=0, y=1: f'<linearGradient id="{i}" x1="0" y1="0" x2="{x}" y2="{y}">' + ''.join(f'<stop offset="{k/(len(K)-1):.2f}" stop-color="{c}"/>' for k, c in enumerate(K)) + '</linearGradient>'
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>')
    a(g('ni', P['niebo']) + g('ce', P['cegla']) + g('da', P['dach']) + g('mi', P['miedz'], 1, 0) + g('sz', P['szklo'], .6, 1) + g('pl', P['plac']) + g('pa', [P['pas'], P['pas2']]) + g('dr', P['drzewa']))
    a(f'<linearGradient id="to" x1="0" x2="1" y1="0" y2=".25"><stop offset="0" stop-color="{P["ton"]}"/><stop offset=".55" stop-color="{P["ton"]}" stop-opacity=".25"/><stop offset="1" stop-color="{P["cien"]}"/></linearGradient>')
    a(f'<pattern id="mur" width="14" height="10" patternUnits="userSpaceOnUse"><path d="M0 .5H14M0 5.5H14M3 .5V5.500M10 5.500V10.500" stroke="{P["cien"]}" stroke-opacity=".24" stroke-width=".8"/><path d="M0 1.300H14" stroke="#fff" stroke-opacity=".07" stroke-width=".7"/></pattern>')
    a(f'<pattern id="dac" width="12" height="9" patternUnits="userSpaceOnUse"><path d="M0 0Q3 7 6 0Q9 7 12 0" fill="none" stroke="{P["cien"]}" stroke-opacity=".38" stroke-width="1.100"/></pattern>')
    a('<filter id="mg" x="-20%" y="-80%" width="140%" height="260%"><feGaussianBlur stdDeviation="16"/></filter><filter id="ml"><feGaussianBlur stdDeviation="7"/></filter><filter id="mc" x="-50%"><feGaussianBlur stdDeviation="9"/></filter></defs>')
    rect(0, 0, W, H, 'url(#ni)')
    for _ in range(16):
        x, y, w = R.uniform(0, W), R.uniform(90, 430), R.uniform(150, 420); a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(w/2)}" ry="{f(w/26)}" fill="{P["chmury"][0]}" opacity="{P["chmury"][1]*R.uniform(.4,1):.2f}" filter="url(#mg)"/>')
    def pas(x, y, w, h=7, wys=3):   # gzyms: światło z góry, cień pod spodem
        rect(x - wys, y, w + 2 * wys, h, 'url(#pa)'); rect(x - wys, y + h, w + 2 * wys, 3.5, P['cien'], 'opacity=".38"')
    def obelisk(x, y, h=34, s=1):
        rect(x - 6 * s, y - 7, 12 * s, 7, 'url(#pa)'); path(f'M{f(x-4*s)} {f(y-7)}L{f(x-1)} {f(y-h)}H{f(x+1)}L{f(x+4*s)} {f(y-7)}Z', 'url(#pa)'); a(f'<circle cx="{f(x)}" cy="{f(y-h-2)}" r="{2.6*s}" fill="{P["pas"]}"/>')
    def mur(d): path(d, 'url(#ce)'); path(d, 'url(#mur)')
    def okno(x, y, w, h, luk=True, pol=2):
        r = w / 2 if luk else 0; L = lambda m: (f'M{f(x-r-m)} {f(y+h+m*.4)}V{f(y+r)}A{f(r+m)} {f(r+m)} 0 0 1 {f(x+r+m)} {f(y+r)}V{f(y+h+m*.4)}Z' if luk else f'M{f(x-w/2-m)} {f(y-m)}H{f(x+w/2+m)}V{f(y+h)}H{f(x-w/2-m)}Z')
        path(L(w * .2), 'url(#pa)')
        if luk:   # kliniec i kamienie łuku
            for t in range(-3, 4):
                al = t * math.pi / 7; q = lambda rr, d: (x + rr * math.sin(al + d), y + r - rr * math.cos(al + d)); p = [q(r, -.10), q(r + w * .30, -.10), q(r + w * .30, .10), q(r, .10)]
                if t % 2 == 0: path('M' + 'L'.join(f'{f(u)} {f(v)}' for u, v in p) + 'Z', P['pas'])
        for k in (.34, .62): rect(x - w / 2 - w * .3, y + h * k, w * 1.6, h * .07, 'url(#pa)')
        lit = R.random() < P['lampy']; path(L(0), 'url(#sz)'); al = R.uniform(.72, 1)
        if lit: path(L(0), P['swiatlo'], f'opacity="{al:.2f}"')
        path(L(0), 'none', f'stroke="{P["cien"]}" stroke-opacity=".65" stroke-width="{max(1.6,w*.05):.1f}"')
        k = P['cien'] if lit else P['pas']; op = .75 if lit else .85
        for i in range(1, pol + 1): rect(x - w / 2 + w * i / (pol + 1) - w * .022, y + (r * .25 if luk else 0), w * .044, h - (r * .25 if luk else 0), k, f'opacity="{op}"')
        for t in (.42, .72): rect(x - w / 2, y + h * t, w, w * .05, k, f'opacity="{op}"')
        path(f'M{f(x-w/2)} {f(y+r)}V{f(y+h)}H{f(x-w/2+w*.10)}V{f(y+r*.6)}Z', P['cien'], 'opacity=".35"'); pas(x - w * .75, y + h, w * 1.5, w * .12, 1)
    def szczyt(x, y, w, poz, sk=1, srodek=None):
        # szczyt niderlandzki: kondygnacje coraz węższe, między nimi woluty, na odsadzkach obeliski
        L, yy, ww, Q = [], y, w, []
        for i, (h, nw) in enumerate(poz):
            n = yy - h; Q.append((yy, n, ww, nw)); d = (ww - nw) / 2
            L.append((ww / 2, yy, ww / 2, yy - h * .24, nw / 2, n, d)); yy, ww = n, nw
        d = f'M{f(x-w/2)} {f(y)}'
        for s, y0, s1, y1, s2, y2, dd in L: d += f'V{f(y1)}h{f(dd*.22)}C{f(x-s1+dd*.95)} {f(y1)} {f(x-s2)} {f(y2+ (y1-y2)*.62)} {f(x-s2)} {f(y2)}'
        d += f'A{f(ww/2)} {f(ww/2)} 0 0 1 {f(x+ww/2)} {f(yy)}'
        for s, y0, s1, y1, s2, y2, dd in reversed(L): d += f'C{f(x+s2)} {f(y2+(y1-y2)*.62)} {f(x+s1-dd*.95)} {f(y1)} {f(x+s1-dd*.22)} {f(y1)}h{f(dd*.22)}V{f(y0)}'
        d += 'Z'; path(d, P['cien'], 'opacity=".3" transform="translate(7 5)"'); mur(d)
        for s, y0, s1, y1, s2, y2, dd in L:
            for z in (-1, 1):   # ślimaki wolut
                u, v, r = x + z * (s1 - dd * .42), y1 - dd * .20, max(4, dd * .20)
                a(f'<circle cx="{f(u)}" cy="{f(v)}" r="{f(r)}" fill="url(#pa)"/><circle cx="{f(u)}" cy="{f(v)}" r="{f(r*.55)}" fill="none" stroke="{P["cien"]}" stroke-opacity=".55" stroke-width="1.400"/>')
                obelisk(x + z * (s1 - 5 * sk), y1, 34 * sk, sk)
        path(d, 'none', f'stroke="url(#pa)" stroke-width="{6*sk}" stroke-linejoin="round"')
        for s, y0, s1, y1, s2, y2, dd in L: pas(x - s, y0 - 6, 2 * s, 7 * sk); rect(x - s2, (y1 + y2) / 2, 2 * s2, 4 * sk, 'url(#pa)')
        for y0, y1, w0, w1 in Q[:srodek if srodek is not None else len(Q)]:
            n = max(1, int(w1 // (58 * sk))); h = (y0 - y1) * .56
            for k in range(n): okno(x + (k - (n - 1) / 2) * w1 / n, y1 + (y0 - y1) * .24, min(26 * sk, w1 / n * .44), h, True, 1)
        pas(x - ww / 2, yy, ww, 6 * sk)
        if sk < 1: obelisk(x, yy - ww / 2, 46 * sk, 1.3 * sk)
    def pasy(x, y0, y1, w, k=34):
        y = y0 + k
        while y < y1 - 6: rect(x, y, w, 5, 'url(#pa)', 'opacity=".9"'); rect(x, y + 5, w, 1.6, P['cien'], 'opacity=".35"'); y += k
    def narozn(x, y0, y1, w=13):
        y = y0
        i = 0
        while y < y1: rect(x - (w if i % 2 else w * .7), y, 2 * (w if i % 2 else w * .7), 14, 'url(#pa)'); rect(x - w * .7, y + 14, w * 1.4, 1.5, P['cien'], 'opacity=".4"'); y += 17; i += 1
    def drzewo(x, y, r):
        rect(x - r * .05, y, r * .1, 926 - y, P['cien'], 'opacity=".8"')   # korona: kępy drobnych liści, od ciemnych w głębi po jasne od strony słońca
        K = [(R.uniform(-.62, .62), R.uniform(-.6, .55), R.uniform(.34, .5)) for _ in range(9)]
        for i, kol in enumerate((P['drzewa'][1], P['drzewa'][1], P['drzewa'][0])):
            for kx, ky, kr in K:
                for _ in range(46):
                    t, q = R.uniform(0, 6.283), kr * math.sqrt(R.random()) * (1 - .22 * i); a(f'<circle cx="{f(x+r*(kx+q*math.cos(t)-.07*i))}" cy="{f(y+r*(ky+q*math.sin(t)-.09*i))}" r="{f(r*R.uniform(.045,.085))}" fill="{kol}"' + (f' opacity="{R.uniform(.35,.9):.2f}"' if i == 2 else '') + '/>')
    for x in range(-20, W + 40, 62):
        if abs(x - CX) > 780: drzewo(x, 840 + R.uniform(-60, 20), 74)
    # wieżyczka z zegarem za szczytem
    X = CX; a('<g transform="translate(0 -20)">')
    mur(f'M{X-50} 350V232H{X+50}V350Z'); narozn(X - 50, 232, 340, 8); narozn(X + 50, 232, 340, 8); pas(X - 54, 222, 108, 10, 5)
    a(f'<circle cx="{X}" cy="279" r="31" fill="url(#pa)"/><circle cx="{X}" cy="279" r="25" fill="{"#fff6dd" if P["lampy"]<.5 else P["swiatlo"]}"/>')
    for t in range(12): a(f'<path d="M{X} 257v5" stroke="{P["cien"]}" stroke-width="2.400" transform="rotate({t*30} {X} 279)"/>')
    a(f'<path d="M{X} 279L{X-11} 267M{X} 279L{X+15} 270" stroke="{P["cien"]}" stroke-width="3.400" stroke-linecap="round"/>')
    path(f'M{X-56} 222C{X-54} 190 {X-22} 190 {X-22} 166H{X+22}C{X+22} 190 {X+54} 190 {X+56} 222Z', 'url(#mi)')
    for z in (-34, -17, 0, 17, 34): a(f'<path d="M{X+z} 222C{X+z*.95} 192 {X+z*.4} 190 {X+z*.4} 166" fill="none" stroke="{P["cien"]}" stroke-opacity=".28" stroke-width="1.500"/>')
    for z in (-18, -6, 6, 18): rect(X + z - 2, 134, 4, 32, 'url(#pa)')
    rect(X - 22, 134, 44, 32, P['swiatlo'], f'opacity="{.25 if P["lampy"]<.5 else .75}"'); rect(X - 25, 162, 50, 6, 'url(#pa)'); rect(X - 25, 130, 50, 5, 'url(#pa)')
    path(f'M{X-25} 130C{X-22} 112 {X-5} 112 {X-4} 62H{X+4}C{X+5} 112 {X+22} 112 {X+25} 130Z', 'url(#mi)'); a(f'<circle cx="{X}" cy="60" r="5" fill="{P["zloto"]}"/>')
    path(f'M{X-5} 56C{X-4} 46 {X-4} 41 {X-3} 36L{X+1} 35L{X+7} 24L{X+9} 26L{X+4} 39C{X+4} 44 {X+5} 50 {X+6} 56Z', P['zloto']); a(f'<circle cx="{X}" cy="31" r="3.400" fill="{P["zloto"]}"/>')
    a('</g>')
    # skrzydła: dach, okna, pasy piaskowca
    for s in (-1, 1):
        x0, x1 = (CX - 720, CX - 250) if s < 0 else (CX + 250, CX + 720)
        d = f'M{x0-6} 548L{x0+34} 400H{x1}V548Z' if s < 0 else f'M{x0} 548V400H{x1-34}L{x1+6} 548Z'
        path(d, 'url(#da)'); path(d, 'url(#dac)'); rect(x0 + (34 if s < 0 else 0), 396, x1 - x0 - 34, 6, 'url(#mi)')
        for k in range(3):
            kx = x0 + (x1 - x0) * (k + .5) / 3 + (8 if s < 0 else -8); kol = f'M{f(kx-26)} 520V470H{f(kx+26)}V520Z'; mur(kol); okno(kx, 484, 20, 30, True, 1); szczyt(kx, 472, 56, [(22, 30)], .5, 0)
        for kx in (x0 + 110, x1 - 110): mur(f'M{kx-9} 404V362H{kx+9}V404Z'); pas(kx - 9, 358, 18, 6, 2)
        mur(f'M{x0} 548H{x1}V910H{x0}Z'); pasy(x0, 556, 860, x1 - x0); pas(x0, 540, x1 - x0, 12, 6); pas(x0, 712, x1 - x0, 9, 2)
        rect(x0, 866, x1 - x0, 60, 'url(#pa)'); [rect(x0, y, x1 - x0, 1.6, P['cien'], 'opacity=".35"') for y in (880, 896)]
        for k in range(5):
            kx = x0 + (x1 - x0) * (k + .5) / 5; okno(kx, 590, 40, 98); okno(kx, 744, 40, 92); rect(kx - 16, 884, 32, 20, 'url(#sz)')
    # ryzality narożne
    for s in (-1, 1):
        x = CX + s * 800; mur(f'M{x-92} 530H{x+92}V920H{x-92}Z'); pasy(x - 92, 540, 860, 184); narozn(x - 92, 540, 866); narozn(x + 92, 540, 866)
        szczyt(x, 528, 196, [(70, 122), (54, 62)], .85); pas(x - 92, 524, 184, 13, 8); pas(x - 92, 712, 184, 9, 3)
        for z in (-42, 42): okno(x + z, 590, 42, 98); okno(x + z, 744, 42, 92)
        rect(x - 96, 866, 192, 60, 'url(#pa)')
    # cienie ryzalitu środkowego na skrzydłach
    path(f'M{CX+250} 490L{CX+284} 540V926H{CX+250}Z', P['cien'], 'opacity=".24"')
    # ryzalit środkowy
    mur(f'M{CX-250} 480H{CX+250}V930H{CX-250}Z'); pasy(CX - 250, 486, 866, 500)
    for z in (-250, 250): narozn(CX + z, 490, 866, 15)
    szczyt(CX, 478, 520, [(74, 330), (48, 176), (26, 84)], 1.15); pas(CX - 250, 470, 500, 16, 12)
    for z in (-186, 186): okno(CX + z, 536, 54, 134); okno(CX + z, 748, 54, 92)
    # rozeta: piaskowiec dookoła witrażu, szkło dorysowuje strona
    a(f'<circle cx="{RX+5}" cy="{RY+6}" r="{RR+27}" fill="{P["cien"]}" opacity=".35"/><circle cx="{RX}" cy="{RY}" r="{RR+25}" fill="url(#pa)"/>')
    for t in range(32):
        al = t * math.pi / 16; u, v = math.sin(al), math.cos(al); a(f'<path d="M{f(RX+u*(RR+13))} {f(RY+v*(RR+13))}L{f(RX+u*(RR+25))} {f(RY+v*(RR+25))}" stroke="{P["cien"]}" stroke-opacity=".35" stroke-width="1.500"/>')
    a(f'<circle cx="{RX}" cy="{RY}" r="{RR+12}" fill="none" stroke="{P["cien"]}" stroke-opacity=".4" stroke-width="2"/><circle cx="{RX}" cy="{RY}" r="{RR+3}" fill="{P["cien"]}"/><circle cx="{RX}" cy="{RY}" r="{RR}" fill="#12132e"/>')
    for z in (-1, 1): a(f'<circle cx="{CX+z*104}" cy="512" r="13" fill="url(#pa)"/><circle cx="{CX+z*104}" cy="512" r="7" fill="{P["cien"]}" opacity=".5"/><circle cx="{CX+z*104}" cy="690" r="13" fill="url(#pa)"/><circle cx="{CX+z*104}" cy="690" r="7" fill="{P["cien"]}" opacity=".5"/>')
    pas(CX - 250, 716, 500, 11, 5); rect(CX - 254, 866, 508, 64, 'url(#pa)')
    # portyk: kolumny, balustrada, trzy arkady
    rect(CX - 132, 760, 264, 180, 'url(#pa)')
    for z in (-82, 0, 82):
        q = f'M{CX+z-28} 936V818A28 28 0 0 1 {CX+z+28} 818V936Z'; path(q, P['cien']); path(q, P['swiatlo'], f'opacity="{.34 if P["lampy"]<.5 else .78}"'); path(f'M{CX+z-28} 936V818A28 28 0 0 1 {CX+z+28} 818V936Z', 'none', f'stroke="{P["cien"]}" stroke-opacity=".5" stroke-width="2"'); rect(CX + z - 1.5, 794, 3, 142, P['cien'], 'opacity=".6"'); rect(CX + z - 28, 820, 56, 3, P['cien'], 'opacity=".6"')
    for z in (-124, -41, 41, 124): rect(CX + z - 8, 786, 16, 150, P['pas']); rect(CX + z + 3, 786, 5, 150, P['cien'], 'opacity=".22"'); rect(CX + z - 11, 780, 22, 8, P['pas']); rect(CX + z - 11, 928, 22, 10, P['pas'])
    pas(CX - 138, 764, 276, 12, 6)
    for k in range(22): rect(CX - 130 + k * 12.1, 744, 5, 17, 'url(#pa)')
    pas(CX - 138, 736, 276, 7, 3); [obelisk(CX + z, 738, 36) for z in (-134, 134)]
    # światło z lewej i plac
    a(f'<g style="mix-blend-mode:soft-light"><rect x="0" y="0" width="{W}" height="{H}" fill="url(#to)" opacity="{P["tono"]*3:.2f}"/></g>')
    rect(0, 926, W, 80, 'url(#pl)')
    for k in range(4): rect(CX - 160 - k * 10, 936 + k * 7, 320 + k * 20, 7, P['pas'], f'opacity="{1-k*.08:.2f}"'); rect(CX - 160 - k * 10, 942 + k * 7, 320 + k * 20, 1.6, P['cien'], 'opacity=".4"')
    for x, r in ((70, 120), (1930, 120), (250, 62), (1750, 62)): drzewo(x, 900 - r * .55, r)
    if P['lampy'] > .5: a(f'<circle cx="{RX}" cy="{RY}" r="150" fill="{P["swiatlo"]}" opacity=".16" filter="url(#mg)"/>')
    a('</svg>'); return ''.join(o)
def szum(w, h, oczko, r):   # gładki szum -1…1 o zadanej wielkości plam
    m = Image.fromarray((r.random((int(h / oczko) + 3, int(w / oczko) + 3)) * 255).astype('uint8')).resize((w, h), Image.BICUBIC); return np.asarray(m, float) / 127.5 - 1
def akwarela(im, P):
    # farba na papierze: nierówne krawędzie, pigment zbierający się na brzegu plam, zacieki, ziarno papieru
    w, h = im.size; r = np.random.default_rng(5); A = np.asarray(im, float)
    dx, dy = (2.2 * szum(w, h, 90, r) + .55 * szum(w, h, 22, r) for _ in range(2)); Y, X = np.mgrid[0:h, 0:w]
    A = A[np.clip(Y + dy, 0, h - 1).astype(int), np.clip(X + dx, 0, w - 1).astype(int)]
    roz = lambda M, s: np.asarray(Image.fromarray(np.clip(M, 0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(s)), float)
    M = .55 * A + .45 * roz(A, 2.2); brzeg = np.clip(roz(M, 7).mean(2) - M.mean(2), 0, 40)[..., None]; M = M - .30 * brzeg
    z = .5 * szum(w, h, 260, r) + .32 * szum(w, h, 90, r) + .18 * szum(w, h, 30, r); t = np.clip(.22 + .55 * z, 0, .58)[..., None]   # miejsca, w których woda rozjaśniła farbę
    M = M * (1 - t) + (np.array(P['papier'], float) * .45 + roz(A, 26) * .55) * t; M *= 1 - .07 * np.clip(-z, 0, 1)[..., None]
    g = .45 * szum(w, h, 5, r) + .3 * r.standard_normal((h, w)).clip(-2, 2) / 2; return Image.fromarray(np.clip(M * (1 + P['ziarno'] * g[..., None]), 0, 255).astype('uint8'))
def zanik(w, h, n0):   # dół i boki obrazu przenikają w tło strony nierówno, jak kraniec lawowania; strona nie liczy maski w ruchu
    r = np.random.default_rng(9); Y, X = np.mgrid[0:h, 0:w]; n = .6 * szum(w, h, 150, r) + .4 * szum(w, h, 45, r)
    gl = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1)); a = gl(np.minimum(X, w - 1 - X) / w / .12 + n0 * n * (np.minimum(X, w - 1 - X) < w * .14)) * gl((h - 1 - Y) / h / .2 + .35 * n0 * n * (Y > h * .78))
    a *= np.clip(np.minimum(np.minimum(X, w - 1 - X), h - 1 - Y) / 60, 0, 1); return Image.fromarray((255 * a).astype('uint8'))
if __name__ == '__main__':
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fiszki')
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1.4)
        for n, P in PORY.items():
            g.set_content('<style>body{margin:0}svg{display:block}</style>' + rysuj(P)); im = Image.open(io.BytesIO(g.screenshot())).convert('RGB'); im = akwarela(im, P); im.putalpha(zanik(*im.size, .28 if n == 'dzien' else .10)); s = os.path.join(d, f'gmach-{n}.webp'); im.save(s, quality=80, method=6); print(n, im.size, os.path.getsize(s) // 1024, 'kB')
            if len(sys.argv) > 1: im.save(f'{sys.argv[1]}/gmach-{n}.png')
