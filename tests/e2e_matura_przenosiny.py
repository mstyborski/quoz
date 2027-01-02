# Q Matura: przeprowadzka na app.qmatura.pl (matura/przenosiny.js, matura/narzedzia/domena/buduj.mjs).
# Oba adresy podstawia przeglądarka testowa: stary z repozytorium, nowy z dist/, serwer z uruchom.sh. Nic nie łączy się z internetem.
# Uruchomienie: bash tests/supabase/uruchom.sh  albo na działającym serwerze:  python3 tests/e2e_matura_przenosiny.py http://localhost:8794 [katalog na zrzuty]
import base64, json, mimetypes, os, re, subprocess, sys, urllib.request
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8794'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else ''
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STARY, NOWY, STRONA = 'https://mstyborski.github.io/quoz/', 'https://app.qmatura.pl/', 'https://qmatura.pl/'
fails = 0
def ok(c, m):
    global fails
    print(('OK   ' if c else 'BŁĄD ') + m)
    if not c: fails += 1

subprocess.run(['node', R + '/matura/narzedzia/domena/buduj.mjs'], check=True, stdout=subprocess.DEVNULL)
urllib.request.urlopen(BASE + '/__reset').read()
WL = {'on': True, 'siec': True, 'api': True}; braki = []

def obsluga(rt):
    u = rt.request.url; s = urlsplit(u)
    if '/functions/v1/qmatura' in u:
        if not WL['api']: return rt.abort()
        r = urllib.request.Request(BASE + '/exec' + ('?' + s.query if s.query else ''), data=rt.request.post_data_buffer, method=rt.request.method)
        return rt.fulfill(status=200, body=urllib.request.urlopen(r).read(), headers={'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'})
    if u.startswith(STARY): f = R + '/' + s.path[len('/quoz/'):]
    elif u.startswith(NOWY) and WL['siec']: f = R + '/dist/aplikacja' + s.path
    elif u.startswith(STRONA): f = R + '/dist/strona' + s.path
    else: return rt.abort()
    if f.endswith('/'): f += 'index.html'
    if not os.path.isfile(f): braki.append(u); return rt.fulfill(status=404, body='')
    b = open(f, 'rb').read()
    if f.endswith('przenosiny.js'): b = re.sub(rb"var NOWY = '[^']*'", b"var NOWY = '" + (NOWY.encode() if WL['on'] else b'') + b"'", b)
    if f.endswith('konfiguracja.js'): b = re.sub(rb"nowyAdres: '[^']*'", b"nowyAdres: '" + (STRONA.encode() if WL['on'] else b'') + b"'", b)
    rt.fulfill(status=200, body=b, headers={'Content-Type': mimetypes.guess_type(f)[0] or 'application/octet-stream'})

with sync_playwright() as p:
    b = p.chromium.launch()
    def nowa(init=''):
        ctx = b.new_context(viewport={'width': 390, 'height': 800}); ctx.route('**/*', obsluga)
        if init: ctx.add_init_script(init)
        pg = ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e))); return pg
    def czekaj(pg, adres, ms=8000):
        try: pg.wait_for_url(adres, timeout=ms); return True
        except Exception: return False
    ma = lambda pg, k: pg.evaluate('k=>localStorage.getItem(k)', k)
    def zaloguj(pg, adres):
        pg.goto(adres + '?k=ABC234'); pg.wait_for_selector('#code'); pg.click('#go'); pg.wait_for_selector('[data-q="1"]')

    # wyłączone: stary adres działa jak dotąd
    WL['on'] = False; pg = nowa(); zaloguj(pg, STARY + 'matura/'); pg.wait_for_timeout(800)
    ok(pg.url == STARY + 'matura/', 'bez wpisanego adresu nic się nie zmienia')

    # uczeń w przeglądarce: niewysłany wynik czeka, potem przenosi się kod, ustawienia i zakreślenia
    pg.evaluate("""()=>{localStorage.setItem('qm_hl_ABC234_PP-2025-05-01','{"h":"x","r":[[1,5,"1"]]}');localStorage.setItem('qm_pin','tajny-pin');localStorage.setItem('qm_login','x')}""")
    pg.evaluate("postJ=()=>Promise.reject(new Error('siec'));S.settings.big=true;syncSettings()")
    WL.update(on=True, api=False); pg.reload(); pg.wait_for_timeout(2500)
    ok(pg.url.startswith(STARY), 'niewysłane wyniki zatrzymują przeniesienie')
    WL['api'] = True; pg.reload(); ok(czekaj(pg, NOWY + '**'), 'po wysłaniu wyników uczeń trafia pod nowy adres')
    pg.wait_for_selector('[data-q="1"]')
    ok(pg.url == NOWY and pg.locator('#code').count() == 0, 'uczeń jest zalogowany, a dane znikają z adresu')
    ok(ma(pg, 'qm_hl_ABC234_PP-2025-05-01') is not None and ma(pg, 'qm_pin') is None and ma(pg, 'qm_login') is None, 'zakreślenia przeniesione, PIN i login nie')
    ok(pg.evaluate('S.settings.big===true') and ma(pg, 'qm_q_ABC234') in (None, '[]'), 'ustawienie zapisane tuż przed przeniesieniem jest pod nowym adresem')
    ok(not pg.errs, 'brak błędów JS %s' % pg.errs[:3])
    pg.goto(STARY + 'matura/#temat=w:I.8'); czekaj(pg, NOWY + '**'); pg.wait_for_function("document.body&&document.body.dataset.zadanie==='1'", timeout=8000)
    ok(pg.url.startswith(NOWY) and 'przenosiny' not in pg.url, 'link do tematu ze starego adresu działa'); pg.context.close()

    # obcy nadawca: danych nie przyjmujemy, kod trafia najwyżej do pola logowania
    pg = nowa()
    ladunek = lambda d: base64.urlsafe_b64encode(json.dumps(d).encode()).decode().rstrip('=')
    pg.goto(NOWY + '#przenosiny=' + ladunek({'h': '', 'd': {'qm_code': 'ABC234', 'qm_set': '{"big":true}', 'qm_pin': '1'}})); pg.wait_for_selector('#code')
    ok(pg.input_value('#code') == 'ABC234' and ma(pg, 'qm_code') is None and ma(pg, 'qm_set') is None, 'link od kogoś innego tylko podpowiada kod')
    pg.goto(NOWY + 'pomoce.html#przenosiny=%%%'); ok(not pg.errs, 'uszkodzony adres nie psuje strony %s' % pg.errs[:2]); pg.context.close()

    # nowy adres nie odpowiada: zostajemy
    WL['siec'] = False; pg = nowa(); pg.goto(STARY + 'matura/?k=ABC234'); pg.wait_for_selector('#code'); pg.wait_for_timeout(1000)
    ok(pg.url.startswith(STARY), 'gdy nowy adres nie odpowiada, działa stary'); WL['siec'] = True; pg.context.close()

    # linki z postów i wiadomości
    pg = nowa(); K = 'a' * 32
    for z, na in [('matura/?k=ABC234', '?k=ABC234'), ('matura/proba/', 'proba/'), ('matura/proba/#' + K, 'proba/#' + K), ('matura/#admin', '#admin'),
                  ('matura/pomoce.html', 'pomoce.html'), ('matura/ekran.html?os=ipad', 'ekran.html?os=ipad')]:
        pg.goto('about:blank'); pg.goto(STARY + z); ok(czekaj(pg, NOWY + na), 'przekierowanie: ' + z.replace(K, 'KLUCZ'))
        if 'proba' in z: pg.wait_for_function("document.querySelector('#tu').innerText.length>40")
    pg.goto(STARY + 'strona-qmatura/jak-to-dziala.html?od=abc123#cennik'); ok(czekaj(pg, STRONA + 'jak-to-dziala.html?od=abc123#cennik'), 'strona sprzedażowa: podstrona, znacznik polecenia i kotwica zostają')
    pg.context.close()

    # klucz prośby zapamiętany tylko na urządzeniu (link z postu, bez #)
    pg = nowa(); WL['on'] = False; pg.goto(STARY + 'matura/proba/'); pg.evaluate("k=>localStorage.setItem('qm_proba_klucz',k)", K); WL['on'] = True
    WL['api'] = False   # klucz jest zmyślony: po odpowiedzi serwera formularz usunąłby go z adresu, zanim test zdąży sprawdzić
    pg.goto(STARY + 'matura/proba/?x'); ok(czekaj(pg, NOWY + 'proba/?x#' + K), 'formularz: zapamiętana prośba przechodzi razem z uczniem'); pg.context.close(); WL['api'] = True

    # aplikacja z ikony: wiadomość, bez samoczynnego przeniesienia
    WL['on'] = False; pg = nowa("Object.defineProperty(navigator,'standalone',{get:()=>true})"); zaloguj(pg, STARY + 'matura/'); WL['on'] = True
    pg.reload(); pg.wait_for_selector('#przen'); t = pg.inner_text('#przen')
    if SHOTS: pg.wait_for_timeout(800); pg.screenshot(path=SHOTS + '/przenosiny_ikona.png')
    ok('app.qmatura.pl' in t and 'ABC234' in t and pg.url.startswith(STARY), 'aplikacja z ikony pokazuje nowy adres i kod')
    pg.click('#przp'); ok(pg.locator('#przen').count() == 0 and pg.locator('[data-q="1"]').count() > 0, '„Później” wraca do aplikacji')
    pg.reload(); pg.wait_for_selector('#przo'); pg.click('#przo'); ok(czekaj(pg, NOWY), '„Otwórz nowy adres” przenosi z zalogowaniem'); pg.wait_for_selector('[data-q="1"]'); pg.context.close()
    ok(not braki, 'wszystkie pliki są pod nowym adresem %s' % braki[:3])
    b.close()
print('Przeprowadzka: ' + ('wszystko działa' if not fails else f'błędów: {fails}')); sys.exit(1 if fails else 0)
