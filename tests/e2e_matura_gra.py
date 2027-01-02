# Q Matura: gra „Gdzie spadnie?” przed działem „Funkcja kwadratowa” – przebieg, wejścia, skórki, bez wpływu na pomiar.
# Serwer: bash tests/supabase/uruchom.sh serwer
# Użycie: python3 tests/e2e_matura_gra.py [http://localhost:8794] [katalog_na_zrzuty]
import json, os, sys, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8794'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None

def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

urllib.request.urlopen(BASE + '/__reset').read()
kod = lambda n, l: api({'type': 'admin', 'pin': '1213', 'op': 'add', 'name': n, 'level': l})['code'].replace('-', '')
K1, K2 = kod('Ola Piłka', 'PP'), kod('Jan Parabola', 'PR')

with sync_playwright() as p:
    b = p.chromium.launch(); err = []
    def wejdz(code, w=390, h=780):
        pg = b.new_context(viewport={'width': w, 'height': h}, reduced_motion='reduce', device_scale_factor=2 if SHOTS else 1).new_page(); pg.set_default_timeout(12000)
        pg.on('pageerror', lambda e: err.append(str(e))); pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
        pg.goto(BASE + '/matura/?k=' + code); pg.wait_for_selector('#code'); pg.click('#go'); pg.wait_for_selector('[data-q="1"]')
        pg.evaluate("window.EV=[];{const q=push;push=x=>{EV.push(x);q(x)}};0"); return pg
    def zrzut(pg, n):
        if SHOTS: pg.wait_for_timeout(350); pg.screenshot(path=os.path.join(SHOTS, n + '.png'))
    def runda(G, v):
        G.locator('#r').evaluate("(r,v)=>{r.value=v;r.dispatchEvent(new Event('input'))}", v); G.click('#ok'); G.wait_for_function("!document.getElementById('ok').disabled && document.getElementById('ster').hidden")
        t = G.inner_text('#txt'); G.click('#ok'); return t
    def ramka(pg):
        pg.wait_for_selector('.sheet.gra iframe'); G = pg.query_selector('.sheet.gra iframe').content_frame(); G.wait_for_selector('#ok'); return G
    mieści = lambda G: G.evaluate("(()=>{const e=document.getElementById('panel');return document.documentElement.scrollWidth<=innerWidth&&document.documentElement.scrollHeight<=innerHeight&&(e.hidden||e.scrollWidth<=e.clientWidth)})()")

    def graj(pg, G, zr=''):
        ok(mieści(G), 'gra mieści się na ekranie'); zr and zrzut(pg, zr + '1_runda')
        ok('o 1,5 za blisko' in runda(G, 5.5), 'pudło: odległość i kierunek'); runda(G, 8); runda(G, 6)
        ok(G.locator('#odp button').count() == 3, 'po trzech rundach pytanie o następną zmianę')
        G.click('#odp button >> nth=0'); ok('Przyrost maleje' in G.inner_text('#txt'), 'błędna odpowiedź: wskazówka, bez końca gry')
        G.click('#odp button >> nth=1'); G.wait_for_selector('#ok:visible'); ok(G.locator('.w2 i').all_inner_texts() == ['−2'] * 6 and mieści(G), 'prawo: druga różnica stała'); zr and zrzut(pg, zr + '2_prawo'); G.click('#ok')
        ok('Trafienie' in runda(G, 9), 'rewanż: trafienie'); ok('Kolejne wysokości: 16, 21, 24, 25, 24, 21, 16, 9, 0.' in runda(G, 7), 'rewanż: po pudle widać cały lot'); runda(G, 7)
        G.click('#dr'); ok(G.locator('#panel .katex').count() == 8 and G.locator('.katex-error').count() == 0 and mieści(G), 'wzór złożony w KaTeX'); zr and zrzut(pg, zr + '3_wzor'); G.click('#ok'); runda(G, 40)
        zr and zrzut(pg, zr + '4_zadanie'); G.click('#odp button >> nth=3'); ok('dalej maleje o 2' in G.inner_text('#txt'), 'zadanie: objaśnienie błędnej odpowiedzi')
        G.click('#odp button >> nth=1'); G.click('#ok'); ok('opór powietrza' in G.inner_text('#panel') and G.locator('.tor path').count() == 3 and mieści(G), 'po grze: prawdziwy tor i opór powietrza'); zr and zrzut(pg, zr + '6_tor'); G.click('#ok'); ok('Prawo dało przewagę' in G.inner_text('#panel') and '1,5' in G.inner_text('.por') and '0,3' in G.inner_text('.por'), 'podsumowanie: średnie odległości'); zr and zrzut(pg, zr + '5_koniec')

    # --- uczeń PP: pytanie przed tematem, cała gra, zadania ---
    pg = wejdz(K1); stan = "JSON.stringify([S.attempts,S.days,forecast(),reqStates()])"; przed = pg.evaluate(stan)
    pg.evaluate("go('cwicz')"); ok(pg.is_visible('#grc'), 'karta gry w „Ćwicz”')
    if SHOTS: pg.locator('#grc').scroll_into_view_if_needed(); zrzut(pg, '0_cwicz')
    pg.evaluate("startTopic('kwadratowa')"); ok(pg.is_visible('#grh'), 'przed pierwszymi zadaniami tematu propozycja gry'); zrzut(pg, '0_pytanie')
    pg.click('#grt'); graj(pg, ramka(pg), 'pp')
    ok(pg.evaluate("S.settings.gr.spadnie") == 1 and pg.evaluate("EV.map(e=>e.k).join()") == 'settings' and pg.evaluate(stan) == przed, 'zapis tylko w ustawieniach: bez prób, prognoza i stany wymagań bez zmian')
    ramka(pg).click('#ok'); pg.wait_for_selector('#tc'); ok(pg.locator('.sheet').count() == 0 and pg.evaluate("SES.title==='Funkcja kwadratowa'&&SES.list.every(graPas)"), 'po grze zadania z funkcji kwadratowej')
    pg.evaluate("flush()"); pg.wait_for_timeout(1200)

    # --- gra z zadania: seria trwa dalej ---
    id0 = pg.evaluate("SES.list[SES.i].id"); pg.click('#pmc [data-pm="a"]'); pg.click('#pmgra'); G = ramka(pg); ok('zad=1' in G.url, 'wejście z zakładki „Animacja” przy zadaniu')
    pg.click('#grx'); ok(pg.evaluate("SES.list[SES.i].id") == id0 and pg.locator('.sheet').count() == 0, 'po zamknięciu to samo zadanie')

    # --- drugie urządzenie pamięta, że gra była; propozycja nie wraca ---
    pg = wejdz(K1); pg.evaluate("startTopic('kwadratowa')"); pg.wait_for_selector('#tc'); ok(pg.locator('#grh').count() == 0, 'po zagraniu propozycja nie wraca, także na innym urządzeniu')
    # --- uczeń PR: pominięcie, zakres rozszerzony ---
    pg = wejdz(K2, 360, 600); pg.evaluate("startTopic('kwadratowa')"); pg.click('#grn'); pg.wait_for_selector('#tc'); ok(pg.evaluate("S.settings.gr.spadnie") == 0, '„Od razu zadania” zapamiętane')
    pg.evaluate("SES=null;S.settings.cw='PR';go('cwicz')"); ok(pg.locator('#grc').count() == 0, 'bez karty, gdy uczeń ćwiczy tylko poziom rozszerzony')
    pg.evaluate("S.settings.cw='';go('cwicz')"); pg.click('#grgo'); graj(pg, ramka(pg)); ramka(pg).press('body', 'Escape'); pg.wait_for_selector('.sheet', state='detached'); ok(pg.locator('.sheet').count() == 0 and pg.inner_text('#grgo') == 'Zagraj jeszcze raz', 'klawisz Escape zamyka grę')
    # --- skórki: kontrast napisów na przyciskach i w panelu ---
    KON = """()=>{const c=document.createElement('canvas').getContext('2d'),v=getComputedStyle(document.documentElement),rgb=n=>{c.fillStyle=v.getPropertyValue(n).trim();const k=c.fillStyle;return [1,3,5].map(i=>parseInt(k.substr(i,2),16)/255)},
      L=n=>{const[r,g,b]=rgb(n).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4);return .2126*r+.7152*g+.0722*b},k=(a,b)=>{const[x,y]=[L(a),L(b)].sort((p,q)=>q-p);return (x+.05)/(y+.05)};return [k('--na','--acc'),k('--ink','--card'),k('--ink','--acc2'),k('--mut','--card'),k('--ink','--bg')]}"""
    for t in pg.evaluate("THEMES.map(x=>x[0])"):
        pg.evaluate("t=>{document.documentElement.dataset.theme=t;gra()}", t); G = ramka(pg); r = G.evaluate(KON)
        ok(min(r) >= 4.4, 'skórka %s: najmniejszy kontrast %.1f' % (t, min(r)))
        if t in ('nokturn', 'morska', 'japonia'):
            for v in (5, 5, 5): runda(G, v)
            zrzut(pg, 'skorka_' + t)
        pg.click('#grx')
    pg = wejdz(K2, 1280, 800); pg.evaluate("go('cwicz')"); pg.click('#grgo'); ok(mieści(ramka(pg)), 'komputer: gra w oknie'); zrzut(pg, 'komputer')
    ok(not err, 'bez błędów strony %s' % err); b.close()
print('Wszystko w porządku.')
