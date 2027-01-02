# Nowa strona główna (nowy/strona/): nieruchoma scena, znak z piłeczką, style, dzień i noc, kod, tryb prowadzącego, ukrywanie Kolokwium. Bez serwera: odpowiedzi API są podstawione.
# Użycie: python3 tests/e2e_strona.py [katalog na zrzuty]
import functools, http.server, os, re, sys, threading
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SHOTS = next((a for a in sys.argv[1:] if not a.startswith('http')), '')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def copyfile(self, a, b):
        try: super().copyfile(a, b)
        except (BrokenPipeError, ConnectionResetError): pass   # przeglądarka przerwała wczytywanie przy zmianie strony
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=ROOT)); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_port}/nowy/strona/'; bad = 0
def ok(c, m):
    global bad
    print(('ok   ' if c else 'FAIL ') + m); bad += 0 if c else 1
with sync_playwright() as p:
    br = p.chromium.launch(); errs = []
    def strona(w, h, init='', ust='', spokoj=True):
        c = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if SHOTS and w < 800 else 1, reduced_motion='reduce' if spokoj else 'no-preference')
        if init: c.add_init_script(f"if(!sessionStorage.__t){{sessionStorage.__t=1;{init}}}")
        pg = c.new_page(); pg.set_default_timeout(8000); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('response', lambda r: r.status > 399 and errs.append(f'{r.status} {r.url}'))
        def api(r):
            u = r.request.url; j = {'ok': 0}
            if 'qimpo' in u and 'g=ABCD' in u or 'qpytania' in u and 's=WXYZ' in u: j = {'ok': 1}
            if 'qtest/ariz' in u and proba['test']: j = {'ok': 1, 'needCode': 1, 'win': {'status': 'open'}}
            r.fulfill(json=j, headers={'Access-Control-Allow-Origin': '*'})
        c.route('**/functions/v1/**', api)
        if ust: c.route('**/ustawienia.js*', lambda r: r.fulfill(body=open(ROOT + '/nowy/strona/ustawienia.js', encoding='utf-8').read().replace(*ust), content_type='text/javascript'))
        pg.goto(URL); return pg
    proba = {'test': 0}
    sz = lambda pg: pg.evaluate('document.documentElement.scrollWidth - innerWidth')
    def przewin(pg):
        pg.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}await Promise.all([...document.images].filter(i=>i.src).map(i=>{i.loading='eager';return i.decode().catch(()=>{})}));scrollTo(0,0)}")

    for w, h in ((320, 568), (390, 844), (820, 1180), (1440, 900)):
        for s in 'saz':
            pg = strona(w, h, f"localStorage.quoz_styl='{s}';sessionStorage.quoz_pora='{'noc' if s != 'z' else 'dzien'}'")
            przewin(pg); zle = pg.evaluate('[...document.images].filter(i=>i.src&&!i.naturalWidth).map(i=>i.src)')
            box = pg.evaluate("(()=>{const r=q=>document.querySelector(q).getBoundingClientRect();return [r('.sct').top>=r('.sce').top, r('.sce .wys.gosc').bottom<=innerHeight+1 && r('.sck').top<innerHeight]})()")
            ok(sz(pg) <= 0 and not zle and box[0], f'{w}px, styl {s}: bez przewijania w bok, obrazy wczytane, napis mieści się w scenie {zle or ""}')
            if h > 600: ok(box[1], f'{w}px, styl {s}: główny przycisk i kafelki widać od razu')
            if SHOTS and w in (390, 1440): pg.screenshot(path=f'{SHOTS}/strona-{w}-{s}.png', full_page=True)
            pg.context.close()

    pg = strona(390, 844)
    ok(pg.evaluate("document.documentElement.dataset.styl") == 's', 'domyślny styl: Smart')
    ok(pg.locator('input,textarea').count() == 0 and pg.evaluate('document.activeElement===document.body'), 'bez pól tekstowych i bez kursora po wejściu')
    h = pg.eval_on_selector_all('a', 'a=>a.filter(x=>x.offsetParent).map(x=>x.getAttribute("href"))')
    ok(not any(x for x in h if '#host' in x or '#admin' in x or 'podrecznik' in x) and not pg.locator('[data-a=panel]').first.is_visible(), 'uczestnik nie widzi odnośników do paneli')
    ok(not re.search(r'\d\s*zł', pg.inner_text('main')), 'bez cen do czasu sprzedaży')
    ok(not pg.locator('[data-l=test]').is_visible() and 'Kolokwium' not in pg.inner_text('body'), 'Kolokwium ukryte')
    ok(pg.locator('[data-l=matura]').get_attribute('href') == 'https://qmatura.pl/', 'Q Matura prowadzi na osobną stronę')
    pg.click('button[data-styl=a]'); ok('a-quiz1' in pg.get_attribute('[data-o=quiz1]', 'src'), 'wybór stylu zmienia obrazy')
    pg.reload(); ok(pg.evaluate("document.documentElement.dataset.styl") == 'a', 'styl zostaje po odświeżeniu')
    a = pg.evaluate("document.documentElement.dataset.pora"); pg.click('#pora'); ok(pg.evaluate("document.documentElement.dataset.pora") != a, 'przełącznik dnia i nocy')
    pg.click('.sce [data-a=kod]'); ok(pg.evaluate('document.activeElement.id') == 'kodp', 'po dotknięciu kursor czeka w polu kodu')
    if SHOTS: pg.screenshot(path=f'{SHOTS}/strona-kod.png')
    pg.fill('#kodp', 'AB'); pg.press('#kodp', 'Enter'); ok('cztery, pięć, sześć albo osiem' in pg.inner_text('#kerr'), 'za krótki kod')
    pg.fill('#kodp', 'QQQQ'); pg.press('#kodp', 'Enter'); pg.wait_for_selector('#kerr.err:has-text("Nie ma trwającej gry")'); ok(True, 'nieznany kod')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100); ok(pg.locator('input').count() == 0, 'zamknięte okno nie zostawia pola')
    proba['test'] = 1
    for kod, cel in (('abcd', '/impo/?g=ABCD'), ('WXYZ', '/pytania/?s=WXYZ'), ('QQQQ', '/test/?t=ariz&k=QQQQ'), ('a1b2c', '/v2/?q=a1b2c'), ('abc234', '/nowy/gra/?g=ABC234'), ('ABCDEFGH', '/impreza/?w=ABCDEFGH')):
        pg.goto(URL); pg.click('.sce [data-a=kod]'); pg.fill('#kodp', kod)
        with pg.expect_navigation(wait_until='commit'): pg.press('#kodp', 'Enter')
        ok(pg.url.endswith(cel), f'kod {kod} → {cel}')
    errs[:] = []   # błędy podstawionych odpowiedzi w innych modułach nie należą do tej strony
    pg.context.close()

    pg = strona(390, 844); pg.click('#qn-door'); pg.wait_for_selector('.qn-pane')
    if SHOTS: pg.screenshot(path=f'{SHOTS}/strona-menu.png')
    pg.click('.qn-x'); pg.evaluate('scrollTo(0,0)'); ok(pg.locator('.sce [data-a=panel]').is_visible() and not pg.locator('.sce [data-a=kod]').is_visible() and sz(pg) <= 0, 'prowadzący: główny przycisk „Prowadzę grę”')
    pg.click('.sce [data-a=panel]'); hr = pg.eval_on_selector_all('.qn-pane [data-go]', 'a=>a.map(x=>x.dataset.go)'); ok('v2/#admin' in hr, 'menu prowadzi do paneli')
    with pg.expect_navigation(wait_until='commit'): pg.click('.qn-pane [data-go="impo/#host"]')
    ok(pg.url.endswith('/impo/#host'), 'panel otwiera się pod właściwym adresem'); errs[:] = [e for e in errs if '/nowy/strona/' in e]; pg.context.close()

    pg = strona(1440, 900, ust=('kolokwium: false', 'kolokwium: true')); ok(pg.locator('[data-l=test]').is_visible(), 'jedno ustawienie pokazuje Kolokwium')
    if SHOTS: pg.locator('#nauka').screenshot(path=f'{SHOTS}/strona-kolokwium.png')
    pg.context.close()
    # scena: zdjęcie zmienia wyłącznie dotknięcie kafelka, a przycisk i kafelki nie zmieniają położenia
    for w, h in ((390, 844), (1440, 900)):
        pg = strona(w, h, spokoj=False); foto = lambda: pg.evaluate("document.querySelector('.scz .on').currentSrc.split('/').pop().split('-')[0]")
        y = lambda: pg.evaluate("[...document.querySelectorAll('.sce .wys.gosc,[data-sc]')].map(e=>Math.round(e.getBoundingClientRect().top+scrollY))")
        pg.wait_for_selector('.scz .on'); f0, y0 = foto(), y(); pg.wait_for_timeout(6500); ok(foto() == f0, f'{w}px: zdjęcie samo się nie zmienia')
        pg.click('[data-sc=bar]'); pg.wait_for_timeout(1300)
        ok(foto() == 'bar' and pg.locator('.scz img').count() == 1 and y() == y0 and pg.get_attribute('[data-sc=bar]', 'aria-pressed') == 'true', f'{w}px: kafelek zmienia scenę, a przycisk zostaje na miejscu')
        # znak: piłeczka odbija się po literach, a przycisk zmienia się w kropkę i wskakuje w krąg
        pg.evaluate('scrollTo(0,0)'); pg.reload(); pg.wait_for_function("document.querySelector('#logo circle').getAnimations().length"); pg.wait_for_timeout(4200)
        ok(pg.evaluate("document.querySelector('#logo circle').getAnimations().length") == 0, f'{w}px: piłeczka w nagłówku siada na miejscu')
        pg.click('.sce [data-a=kod]'); ok(pg.evaluate('document.activeElement.id') == 'kodp' and pg.locator('.lot').count() == 1, f'{w}px: okno i kursor nie czekają na ruch kropki')
        pg.wait_for_function("!document.querySelector('.lot')"); ok(pg.evaluate("getComputedStyle(document.querySelector('.znak circle')).opacity") == '1', f'{w}px: kropka siada w kręgu')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(100); pg.click('.sce [data-a=kod]'); pg.wait_for_timeout(350); pg.keyboard.press('Escape'); pg.wait_for_timeout(1500)
        ok(pg.locator('.sce [data-a=kod]').is_visible() and pg.locator('.lot').count() == 0, f'{w}px: zamknięcie okna w trakcie ruchu przywraca przycisk'); pg.context.close()
    pg = strona(390, 844); pg.wait_for_timeout(900); ruch = pg.evaluate("document.querySelector('#logo circle').getAnimations().length"); pg.click('.sce [data-a=kod]')
    ok(not ruch and pg.locator('.lot').count() == 0, 'ograniczenie animacji w systemie wyłącza ruch kropki'); pg.context.close()
    ok(not errs, f'bez błędów strony {errs[:3] or ""}'); br.close()
print('RAZEM:', 'OK' if not bad else f'{bad} błędów'); sys.exit(1 if bad else 0)
