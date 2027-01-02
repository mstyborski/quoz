# Q Matura: kolumna pomocy przy zadaniu (Wskazówki, Animacja, Wzory) – obok zadania na szerokim ekranie, panel od dołu na telefonie.
# Serwer: bash tests/supabase/uruchom.sh serwer
# Użycie: python3 tests/e2e_matura_kolumna.py [http://localhost:8794] [katalog_na_zrzuty]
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
code = api({'type': 'admin', 'pin': '1213', 'op': 'add', 'name': 'Ola Kolumna', 'level': 'PR'})['code'].replace('-', '')

with sync_playwright() as p:
    b = p.chromium.launch(); err = []
    def strona(w, h):
        pg = b.new_page(viewport={'width': w, 'height': h}); pg.set_default_timeout(12000); pg.on('pageerror', lambda e: err.append(str(e)))
        pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
        pg.goto(BASE + '/matura/?k=' + code); pg.wait_for_selector('#code'); pg.click('#go'); pg.wait_for_selector('[data-q="1"]')
        pg.evaluate("celebrate=()=>{};S.settings.inter=false;S.settings.conf=false;window.EV=[];{const q=push;push=x=>{EV.push(x);q(x)}};0"); return pg
    def zadanie(pg, js, o='{}'):
        pg.evaluate("(async()=>{const L=%s;await need(L.map(t=>t.id));session(L.map(t=>byId[t.id]),'Test',%s)})()" % (js, o)); pg.wait_for_selector('#pmc')
    def zrzut(pg, n):
        if SHOTS: pg.wait_for_timeout(900); pg.screenshot(path=os.path.join(SHOTS, n + '.png'))
    ile = lambda pg, k: pg.evaluate("k=>EV.filter(e=>e.k===k).length", k)
    OTW = "[TASKS.find(t=>t.id==='PP-2026-06-32')]"

    # --- komputer: dwie kolumny ---
    pg = strona(1280, 800); zadanie(pg, OTW)
    r = pg.evaluate("[...document.querySelectorAll('#tc,#pmc')].map(e=>{const r=e.getBoundingClientRect();return [r.left,r.right]})")
    ok(r[0][1] <= r[1][0] and pg.evaluate("document.documentElement.scrollWidth<=innerWidth"), 'komputer: kolumna pomocy po prawej, bez przewijania w bok')
    ok(pg.locator('#pmc .rada').is_visible() and pg.locator('#tc .rada').count() == 0, 'komputer: „Wskazówki” otwarte od razu')
    pg.click('#hb'); pg.click('#hb')
    ok(pg.locator('#hx .wst').count() == 2 and pg.locator('#hb').count() == 0, 'dwie podpowiedzi w kolumnie')
    zrzut(pg, 'kolumna_komputer')
    pg.click('#pmc [data-pm="a"]'); pg.frame_locator('.pmf').locator('#p').wait_for()
    ok(pg.frame_locator('.pmf').locator('header').is_hidden(), 'animacja w kolumnie, bez paska kategorii')
    zrzut(pg, 'kolumna_animacja')
    ok(ile(pg, 'wzor') == 0, 'bez dotknięcia zakładki „Wzory” nie ma zdarzenia')
    pg.wait_for_timeout(2300); pg.click('#wzb'); pg.wait_for_selector('#pmc .wzl'); pg.click('#pmc [data-pm="w"]'); pg.click('#wzb')
    ok(ile(pg, 'wzor') == 1 and pg.locator('.modal').count() == 0, 'wzory w kolumnie, jedno zdarzenie na zadanie')
    pg.wait_for_timeout(2500); pg.click('#tc .sh'); pg.locator('#tc input[name=sc]').first.check(); pg.wait_for_selector('#nx')
    ok(pg.locator('#pmc').is_visible() and pg.locator('#skip').count() == 0, 'po ocenie kolumna zostaje, „Pomiń” znika')
    pg.click('#nx'); pg.wait_for_selector('#hm')
    e = pg.evaluate("EV.filter(e=>e.k==='pom')")
    ok(len(e) == 1 and e[0]['t'] == 'kwadratowa' and e[0]['src'] == 'zadanie' and 2 <= e[0]['s'] <= 4, 'czas animacji liczony tylko wtedy, gdy ją widać %s' % e)
    ok(pg.evaluate("EV.find(e=>e.k==='attempt').h") == 2, 'próba z liczbą podpowiedzi')
    ok(not pg.evaluate("document.body.classList.contains('hasPm')"), 'koniec serii: zwykła szerokość strony')

    # --- ciemne skórki: pusta kropka na wykresie nie może wyglądać jak zamalowana ---
    for sk in ('morska', 'nokturn'):
        pg.evaluate("s=>{S.settings.theme=s;document.documentElement.dataset.theme=s}", sk); zadanie(pg, "[TASKS.find(t=>t.id==='PP-2023-05-12.1')]")
        f = pg.evaluate("[...document.querySelectorAll('#tc .fig circle')].map(c=>[c.getAttribute('fill'),getComputedStyle(c).fill])")
        tlo = pg.evaluate("getComputedStyle(document.querySelector('#tc')).backgroundColor")
        puste = {k for a, k in f if a == 'white'}; pelne = {k for a, k in f if a != 'white'}
        ok(len(f) == 6 and puste == {tlo} and tlo not in pelne, '%s: puste kropki wykresu w kolorze karty, zamalowane w kolorze tuszu' % sk)
        zrzut(pg, 'wykres_' + sk)
        zadanie(pg, "[TASKS.find(t=>t.id==='PP-2026-03-31-B')]")
        k = pg.evaluate("""()=>{const x=document.createElement('canvas').getContext('2d',{willReadFrequently:true}),
          L=c=>{x.fillStyle=c;x.fillRect(0,0,1,1);const v=[...x.getImageData(0,0,1,1).data].slice(0,3).map(a=>(a/=255)<=.03928?a/12.92:((a+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]},
          F=s=>[...document.querySelectorAll('#tc .fig svg '+s)].map(e=>getComputedStyle(e).fill),t=L(F('text')[0]);
          return F('path').map(c=>(t+.05)/(L(c)+.05))}""")
        ok(len(k) == 5 and min(k) >= 4.5 and len({round(x, 1) for x in k}) == 5, '%s: napisy na szarych polach diagramu czytelne, pięć różnych odcieni (kontrast od %.1f)' % (sk, min(k)))
        zrzut(pg, 'diagram_' + sk)

    # --- telefon: panel od dołu ---
    ph = strona(360, 740); zadanie(ph, OTW)
    ok(ph.locator('.pmb').is_hidden() and ph.locator('#tabbar').is_hidden() and ph.locator('#wzb').is_visible(), 'telefon: trzy zakładki w miejscu dolnego paska, panel zamknięty')
    ph.click('#pmc [data-pm="w"]'); ph.click('#hb'); ph.wait_for_timeout(500)
    r = ph.evaluate("[document.getElementById('pmc').getBoundingClientRect().top,document.getElementById('tc').getBoundingClientRect().top,innerHeight]")
    ok(r[1] < 80 and r[0] > r[2] * .3, 'telefon: zadanie widoczne nad otwartym panelem %s' % [round(x) for x in r])
    zrzut(ph, 'telefon_wskazowki'); ph.click('#pmc [data-pm="a"]'); ph.wait_for_selector('.pmf'); zrzut(ph, 'telefon_animacja')
    ph.click('#pmd'); ph.wait_for_selector('.sheet.pom iframe'); ph.click('#pomx')
    ok(ph.locator('.sheet').count() == 0 and ph.locator('.pmf').is_visible(), '„Na cały ekran” i powrót do zadania')
    ph.click('#pmc [data-pm="a"]')
    ok(ph.locator('.pmb').is_hidden(), 'drugie dotknięcie zakładki zamyka panel')
    ph.click('#wzb'); ph.click('#pmz')
    ok(ph.locator('.pmb').is_hidden() and ph.evaluate("document.documentElement.scrollWidth<=innerWidth"), '„Schowaj pomoce” zamyka panel, bez przewijania w bok')
    ph.evaluate("scrollTo(0,document.documentElement.scrollHeight)"); ph.wait_for_timeout(200)
    ok(ph.evaluate("document.getElementById('skip').getBoundingClientRect().bottom<=document.getElementById('pmc').getBoundingClientRect().top"), 'panel nie zasłania ostatnich przycisków zadania')
    ph.evaluate("go('start')")
    ok(ph.locator('#tabbar').is_visible() and ph.locator('#pmc').count() == 0, 'po wyjściu z zadania wraca dolny pasek')

    # --- każdy typ zadania i przykład z luką ---
    for typ in ph.evaluate("[...new Set(TASKS.map(t=>t.typ))]"):
        zadanie(ph, "[TASKS.find(t=>t.typ==='%s')]" % typ)
        n = ph.evaluate("[...document.querySelectorAll('#pmc .pmp')].every(x=>x.dataset.p==='z'||x.textContent.trim().length>0)")
        ok(n and ph.locator('#pmc [data-pm]').count() >= 1, 'typ „%s”: zakładki bez pustych treści' % typ)
    zadanie(ph, OTW, "{fade:{'PP-2026-06-32':1}}")
    ok(ph.locator('.fdk').count() == 1 and ph.locator('#hb').count() == 0 and ph.locator('#pmc').count() == 1, 'przykład z luką: kolumna bez podpowiedzi')
    ph.evaluate("S.settings.focus=true"); zadanie(ph, OTW)
    ok(ph.locator('#pmc [data-pm="a"]').is_hidden() and ph.locator('#wzb').is_visible(), 'tryb skupienia: bez animacji, jak dotąd')
    ok(not err, 'bez błędów JavaScriptu %s' % err[:2])
    b.close()
print('Kolumna pomocy: OK')
