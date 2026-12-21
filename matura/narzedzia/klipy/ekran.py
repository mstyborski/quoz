# Film „Q Matura na ekranie” do wysłania uczniom i nauczycielom: iPhone, iPad i Android po kolei (1080×1350, 30 kl./s).
# Rysunek pochodzi z matura/ekran.js, więc film pokazuje dokładnie te same kroki co aplikacja.
# Użycie (w katalogu repozytorium):  python3 matura/narzedzia/klipy/ekran.py wynik.mp4 [iphone ipad android]
import os, subprocess, sys
from playwright.sync_api import sync_playwright

FPS = 30
wynik = sys.argv[1]; systemy = sys.argv[2:] or ['iphone', 'ipad', 'android']
KAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
STRONA = """<!DOCTYPE html><meta charset="utf-8"><style>
body{margin:0;width:1080px;height:1350px;background:#04253f;color:#fff;font-family:'Segoe UI',Roboto,Inter,Arial,sans-serif;overflow:hidden;text-align:center}
h1{font-size:44px;margin:0;padding-top:44px;font-weight:700}h1 b{color:#f2c862}
#r{height:940px;display:flex;align-items:center;justify-content:center;margin-top:26px}#r svg{height:930px;width:auto;max-width:none;max-height:none}
#k{height:180px;margin:22px 70px 0;display:flex;align-items:center;justify-content:center;gap:26px;font-size:40px;line-height:1.3;text-align:left}
#k b{flex:none;width:72px;height:72px;border-radius:50%;background:#f2c862;color:#04253f;display:flex;align-items:center;justify-content:center}
#h{display:none}</style><h1>Q Matura na ekranie: <b id="n"></b></h1><div id="r"></div><div id="k"><b></b><span></span></div><div id="h"></div>"""
KLATKA = """([os,ms])=>{if(window.os!==os){window.os=os;const h=document.getElementById('h');window.p=QEkran.pokaz(h,{os,spokojnie:true});
 document.getElementById('r').replaceChildren(h.querySelector('svg'));document.getElementById('n').textContent={iphone:'iPhone',ipad:'iPad',android:'Android'}[os]}
 p.czas(ms);const c=document.querySelector('#h [aria-current]');document.querySelector('#k b').textContent=+c.dataset.k+1;document.querySelector('#k span').textContent=c.querySelector('span').textContent}"""

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    pg.set_content(STRONA); pg.add_script_tag(path=os.path.join(KAT, 'ekran.js'))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                           '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', wynik], stdin=subprocess.PIPE)
    ost = None; obraz = b''
    for s in systemy:
        pg.evaluate(KLATKA, [s, 0]); razem = pg.evaluate('p.razem()')
        for i in range(int(razem * FPS / 1000)):
            pg.evaluate(KLATKA, [s, i * 1000 / FPS])
            stan = s + pg.evaluate("document.querySelector('#r svg').innerHTML+document.getElementById('k').textContent")
            if stan != ost: obraz = pg.screenshot(type='jpeg', quality=93); ost = stan   # nieruchome klatki powtarzamy
            ff.stdin.write(obraz)
    ff.stdin.close(); b.close(); sys.exit(ff.wait())
