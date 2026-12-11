# Q Matura: odświeżanie przeciągnięciem w dół (matura/odswiez.js).
# Uruchomienie (serwer jak dla e2e_matura.py):
#   GS=matura/apps_script.gs FIX=tests/matura_fixture.json node tests/server.js 8791
#   MARKED=vendor/marked.min.js KATEX=vendor/katex python3 tests/e2e_matura_odswiez.py http://localhost:8791
import os, sys, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8791'
MARKED = os.environ.get('MARKED'); KATEX = os.environ.get('KATEX')
fails = 0
def ok(c, m):
    global fails
    print(('OK   ' if c else 'BŁĄD ') + m)
    if not c: fails += 1

# tryb aplikacji zainstalowanej: display-mode: standalone
STANDALONE = """(()=>{const mm=window.matchMedia.bind(window);window.matchMedia=q=>/display-mode: *standalone/.test(q)?
  {matches:true,media:q,addListener(){},removeListener(){},addEventListener(){},removeEventListener(){}}:mm(q)})()"""

urllib.request.urlopen(BASE + '/__reset').read()
with sync_playwright() as p:
    b = p.chromium.launch()
    def strona(standalone):
        ctx = b.new_context(viewport={'width': 390, 'height': 800}, has_touch=True, is_mobile=True)
        if standalone: ctx.add_init_script(STANDALONE)
        pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        def route(rt):
            u = rt.request.url
            if MARKED and 'marked' in u: return rt.fulfill(path=MARKED, content_type='text/javascript')
            if KATEX and 'katex' in u:
                f = os.path.join(KATEX, u.split('/dist/')[1].split('?')[0])
                return rt.fulfill(path=f) if os.path.exists(f) else rt.abort()
            rt.abort()
        pg.route('https://cdn.jsdelivr.net/**', route)
        pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
        pg.goto(BASE + '/matura/?k=ABC234'); pg.wait_for_selector('#code'); pg.click('#go'); pg.wait_for_selector('[data-q="1"]')
        pg.wait_for_timeout(300)
        cdp = ctx.new_cdp_session(pg)
        return pg, cdp, errs

    def przeciagnij(pg, cdp, x, y, dy, kroki=12, typ=None):
        """Przeciągnięcie jednym palcem; zwraca True, jeśli strona się przeładowała."""
        pg.evaluate("window.__znacznik=1")
        pt = lambda yy: dict({'x': x, 'y': yy}, **({'touchType': typ} if typ else {}))
        cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [pt(y)]})
        for i in range(1, kroki + 1):
            cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [pt(y + dy * i / kroki)]})
            pg.wait_for_timeout(15)
        cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
        pg.wait_for_timeout(900)
        try: pg.wait_for_selector('main', timeout=5000)
        except Exception: pass
        return pg.evaluate("window.__znacznik!==1")

    def punkt_tla(pg):
        # miejsce na karcie bez przycisków, rysunków i pól (nagłówek pierwszej karty)
        return pg.evaluate("""(()=>{const h=document.querySelector('main .card h2, main .card b, main .card');const r=h.getBoundingClientRect();
          let x=r.left+8,y=r.top+r.height/2;const e=document.elementFromPoint(x,y);return [x,y,e?e.tagName:'']})()""")

    # 1. zwykła karta przeglądarki: gest należy do przeglądarki, aplikacja nic nie robi
    pg, cdp, errs = strona(False)
    x, y, _ = punkt_tla(pg)
    ok(not przeciagnij(pg, cdp, x, y, 300), 'zwykła karta: przeciągnięcie nie przeładowuje strony')
    pg.context.close()

    # 2. aplikacja zainstalowana
    pg, cdp, errs = strona(True)
    x, y, tag = punkt_tla(pg)
    ok(not przeciagnij(pg, cdp, x, y, 60), 'aplikacja: krótkie przeciągnięcie nie odświeża')
    ok(pg.evaluate("!document.querySelector('.qptr')||getComputedStyle(document.querySelector('.qptr')).opacity==='0'"), 'aplikacja: wskaźnik chowa się po krótkim ruchu')
    # rysika (touchType 'stylus', pointerType 'pen') Chromium nie pozwala zasymulować; sprawdzić na iPadzie
    # stan ucznia zapisany przed przeładowaniem
    pg.evaluate("S.settings.__ptr='zapisane';localStorage.removeItem('qm_set')")
    ok(przeciagnij(pg, cdp, x, y, 300), 'aplikacja: długie przeciągnięcie na górze strony odświeża')
    pg.wait_for_selector('[data-q="1"]')
    ok('zapisane' in (pg.evaluate("localStorage.getItem('qm_set')") or ''), 'aplikacja: ustawienia ucznia zapisane przed przeładowaniem')
    # strona przewinięta niżej
    pg.evaluate("document.body.style.minHeight='3000px';scrollTo(0,200)"); pg.wait_for_timeout(100)
    x, y, _ = punkt_tla(pg)
    ok(not przeciagnij(pg, cdp, x, max(y, 100), 300), 'aplikacja: strona przewinięta w dół – bez odświeżania')
    pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(100)
    # otwarte okno
    pg.evaluate("const d=document.createElement('div');d.className='sheet';d.style.pointerEvents='none';document.body.appendChild(d)")
    x, y, _ = punkt_tla(pg)
    ok(not przeciagnij(pg, cdp, x, y, 300), 'aplikacja: przy otwartym oknie – bez odświeżania')
    pg.evaluate("document.querySelector('.sheet').remove()")
    # rysunek (SVG) pod palcem
    pg.evaluate("""const s=document.createElementNS('http://www.w3.org/2000/svg','svg');s.id='tsvg';s.setAttribute('width','300');s.setAttribute('height','200');
      s.style.cssText='position:absolute;left:10px;top:120px;z-index:30;background:#eee';document.body.appendChild(s)""")
    ok(not przeciagnij(pg, cdp, 60, 160, 300), 'aplikacja: przeciągnięcie po rysunku – bez odświeżania')
    pg.evaluate("document.getElementById('tsvg').remove()")
    # zadanie w toku
    pg.click('[data-q="1"]'); pg.wait_for_timeout(500)
    ok(pg.evaluate("document.body.dataset.zadanie==='1'"), 'aplikacja: zadanie w toku jest oznaczone')
    pg.evaluate("scrollTo(0,0)")
    x, y, _ = punkt_tla(pg)
    ok(not przeciagnij(pg, cdp, x, y, 300), 'aplikacja: w trakcie zadania – bez odświeżania')
    pg.evaluate("go('start')"); pg.wait_for_selector('[data-q="1"]')
    ok(pg.evaluate("!document.body.dataset.zadanie"), 'aplikacja: po powrocie na Start gest znów działa')
    ok(not errs, 'brak błędów JS %s' % errs[:3])
    pg.context.close()
    b.close()

print('BŁĘDY: %d' % fails if fails else 'Wszystkie testy przeszły.')
sys.exit(1 if fails else 0)
