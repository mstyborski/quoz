# Źródła wejść (quoz-zrodla.js) i zestawienie nowy/zrodla/. Uruchamia je: bash tests/supabase/uruchom.sh qgra; drugi argument to katalog na zrzuty.
import re, sys, urllib.request
from playwright.sync_api import sync_playwright, expect
B = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8803'; ZR = sys.argv[2] if len(sys.argv) > 2 else ''; zle = 0
def ok(w, n, x=''):
    global zle; print(('ok   ' if w else 'BŁĄD ') + n + ('' if w else ' ' + str(x))); zle += not w
urllib.request.urlopen(B + '/__reset').read()
with sync_playwright() as pw:
    br = pw.chromium.launch(); bl = []; kr = []
    def nowy(w=390, init=''):
        c = br.new_context(viewport={'width': w, 'height': 800}, device_scale_factor=2); p = c.new_page(); p.set_default_timeout(9000); p.on('pageerror', lambda e: bl.append(str(e)))
        if init: c.add_init_script(init)
        p.on('request', lambda r: kr.append(re.sub(r'.*"k":"(\w+)","z":"([\w-]*)".*', r'\1:\2', r.post_data)) if r.method == 'POST' and '"krok"' in (r.post_data or '') else None); return p
    def nowe(f): kr.clear(); f(); p.wait_for_timeout(500); return list(kr)
    p = nowy(); ok(nowe(lambda: p.goto(B + '/index.html?z=Uczelnia')) == ['strona:uczelnia'], 'obecna strona główna liczy wejście z plakatu', kr); ok('z=' not in p.url, 'dopisek znika z paska adresu', p.url)
    ok(p.evaluate("Object.keys(localStorage).concat(Object.keys(sessionStorage)).filter(k=>/zrod|^z$/i.test(k)).length===0&&!document.cookie"), 'pomiar niczego nie zapisuje na urządzeniu')
    ok(nowe(p.reload) == [], 'odświeżenie się nie liczy', kr)
    p = nowy(); p.goto(B + '/index.html?z=uczelnia'); p.wait_for_timeout(300); ok(nowe(lambda: p.click('a.btn[href="fiszki/"]')) == [], 'Fiszki poza pomiarem', kr)
    p = nowy(); p.goto(B + '/index.html?z=uczelnia'); p.wait_for_timeout(300); ok(nowe(lambda: p.click('a.btn[href="v2/"]')) == ['wybor:uczelnia'], 'wybór gry', kr)
    p = nowy(); ok(nowe(lambda: p.goto(B + '/nowy/strona/?z=bar')) == ['strona:bar'], 'nowa strona główna', kr)
    def okno(): p.click('.wys.gosc'); p.keyboard.press('Escape'); p.wait_for_timeout(100); p.click('.wys.gosc')
    ok(nowe(okno) == ['wybor:bar'], 'etap liczy się raz na otwarcie strony', kr)
    p = nowy(init="localStorage.quoz_prow='1'"); ok(nowe(lambda: p.goto(B + '/nowy/strona/?z=bar')) == [], 'urządzenie prowadzącego jest pominięte', kr)
    p = nowy(); ok(nowe(lambda: p.goto(B + '/nowy/gra/?z=karta')) == ['quiz:karta'], 'otwarcie quizu z karty', kr); p.fill('#imie', 'Ola'); p.click('text=Zaproś do gry'); p.wait_for_selector('text=Zaproś graczy'); K = p.url
    g = nowy(); kr.clear(); g.goto(K); g.wait_for_selector('#imie'); ok(not kr, 'wejście gościa do gry nie jest otwarciem quizu', kr)
    for w in (390, 1100):
        p = nowy(w); p.goto(B + '/nowy/zrodla/'); p.fill('#pin', '0000'); p.click('text=Pokaż'); expect(p.locator('#wej .err')).to_have_text('PIN jest błędny.'); p.fill('#pin', '1213'); p.click('text=Pokaż'); p.wait_for_selector('.l li')
        t = p.inner_text('.l'); ok('uczelnia' in t and 'Karta po grze' in t, 'zestawienie źródeł', t); ok(re.sub(r'\s+', ' ', p.locator('.l li', has_text='uczelnia').inner_text()).startswith('uczelnia otwarcia strony 3 wybór gry 1'), 'liczby przy źródle', p.locator('.l li', has_text='uczelnia').inner_text())
        p.fill('#nz', 'Bar „Żółty Łoś”'); ok(p.inner_text('#ad').endswith('/?z=bar-zolty-los'), 'adres z nazwy miejsca', p.inner_text('#ad')); p.wait_for_selector('#qr img[src]')
        ok(p.evaluate('document.documentElement.scrollWidth-innerWidth') <= 0, f'{w}px: bez przewijania w bok'); ZR and p.screenshot(path=f'{ZR}/zrodla-{w}.png', full_page=True)
    p.fill('#lim', '7'); p.fill('#od', '2027-01-22T08:00'); p.fill('#do', '2027-01-22T20:00'); p.click('text=Zapisz'); expect(p.locator('#ust .err')).to_have_text('Zapisano.'); ok(p.input_value('#od') == '2027-01-22T08:00' and p.input_value('#lim') == '7', 'ochrona serwera zapisana')
    p.fill('#do', ''); p.click('text=Zapisz'); expect(p.locator('#ust .err')).to_contain_text('początek i koniec'); ok(not bl, 'bez błędów strony', bl)
urllib.request.urlopen(B + '/__reset').read(); print(f'RAZEM: {zle} błędów' if zle else 'RAZEM: OK'); sys.exit(bool(zle))
