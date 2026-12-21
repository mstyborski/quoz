# Q Matura: animacja „Q Matura na ekranie” (matura/ekran.js, ekran.html).
# Uruchomienie: bash tests/supabase/uruchom.sh  albo na działającym serwerze (uruchom.sh serwer):
#   python3 tests/e2e_matura_ekran.py http://localhost:8794 [katalog na zrzuty]
import sys, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8794'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else ''
IPHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Mobile/15E148 Safari/604.1'
IPAD = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Safari/605.1.15'
ANDROID = 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36'
fails = 0
def ok(c, m):
    global fails
    print(('OK   ' if c else 'BŁĄD ') + m)
    if not c: fails += 1

urllib.request.urlopen(BASE + '/__reset').read()
with sync_playwright() as p:
    b = p.chromium.launch()
    def strona(ua=None, w=390, h=800, dotyk=True, init='', adres='/matura/?k=ABC234', ruch='no-preference'):
        ctx = b.new_context(viewport={'width': w, 'height': h}, has_touch=dotyk, reduced_motion=ruch, **({'user_agent': ua} if ua else {}))
        if init: ctx.add_init_script(init)
        pg = ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)))
        pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
        pg.goto(BASE + adres); return pg
    def zaloguj(pg): pg.wait_for_selector('#code'); pg.click('#go'); pg.wait_for_selector('[data-q="1"]')
    def zrzut(pg, n):
        if SHOTS: pg.screenshot(path=f'{SHOTS}/{n}.png')
    wybrany = "document.querySelector('.qe-tabs [aria-pressed=true]').dataset.os"
    krok = "document.querySelector('.qe-kroki [aria-current]').dataset.k"

    # iPhone: odnośnik przy logowaniu, karta na Starcie, kod ucznia, menu
    pg = strona(IPHONE, h=660)
    pg.wait_for_selector('#ekrl'); zrzut(pg, 'ekran_logowanie'); pg.click('#ekrl')
    ok(pg.evaluate(wybrany) == 'iphone' and 'Twój kod' not in pg.inner_text('.sheet'), 'logowanie: animacja dla iPhone’a, bez kodu')
    pg.keyboard.press('Escape'); ok(pg.locator('.sheet').count() == 0, 'Escape zamyka okno')
    pg.evaluate("localStorage.removeItem('qm_ekran')"); zaloguj(pg)
    ok(pg.locator('#ekrc').count() == 0, 'Start: karta czeka, aż uczeń zamknie wcześniejsze karty')
    pg.evaluate("S.settings.kartAsk=S.settings.metAsk=true;vStart()")
    pg.wait_for_selector('#ekrc'); pg.locator('#ekrc').scroll_into_view_if_needed(); zrzut(pg, 'ekran_karta'); pg.click('#ekrGo')
    ok('ABC-234' in pg.inner_text('.sheet'), 'uczeń widzi swój kod do ponownego logowania')
    ok(pg.locator('.qe-kroki li').count() == 6 and 'Do ekranu głównego' in pg.text_content('.qe-kroki'), 'iPhone: sześć kroków')
    pg.wait_for_timeout(4200); ok(pg.evaluate(krok) == '1', 'animacja sama przechodzi do następnego kroku')
    pg.click('[data-k="2"]'); ok(pg.evaluate(krok) == '2' and pg.inner_text('[data-gra]') == 'Odtwórz', 'stuknięcie w krok pokazuje go i zatrzymuje ruch')
    pg.wait_for_timeout(400); ok(pg.evaluate(krok) == '2', 'zatrzymana animacja stoi'); zrzut(pg, 'ekran_iphone')
    ok(pg.evaluate("(()=>{const x=document.querySelector('.sheet .box');return x.scrollWidth<=x.clientWidth+1})()"), 'okno mieści się w szerokości telefonu')
    ok(pg.evaluate("document.querySelector('[data-gra]').getBoundingClientRect().bottom<=innerHeight"), 'telefon: rysunek, krok i przycisk widoczne bez przewijania')
    pg.click('[data-os=android]'); ok(pg.locator('.qe-kroki li').count() == 5, 'zmiana systemu zmienia kroki')
    pg.click('[data-zamknij]'); pg.evaluate("go('start')"); ok(pg.locator('#ekrc').count() == 0, 'po obejrzeniu karta nie wraca')
    pg.click('#tbm'); pg.wait_for_selector('#dekr'); zrzut(pg, 'ekran_menu'); pg.click('#dekr'); ok(pg.locator('.sheet .qe-svg').count() == 1, 'menu otwiera animację')
    ok(not pg.errs, 'iPhone: brak błędów JS %s' % pg.errs[:3]); pg.context.close()

    # iPad, tablet w pionie, skórka ciemna, bez animacji w ustawieniach
    pg = strona(IPAD, 820, 1180, init="Object.defineProperty(navigator,'maxTouchPoints',{get:()=>5})"); zaloguj(pg)
    pg.evaluate("S.settings.calm=true;S.settings.theme='nokturn';applySettings();ekran()")
    ok(pg.evaluate(wybrany) == 'ipad', 'iPad rozpoznany mimo podpisu Maca')
    k0 = pg.evaluate("document.querySelector('.qe-svg').innerHTML"); pg.wait_for_timeout(500)
    ok(k0 == pg.evaluate("document.querySelector('.qe-svg').innerHTML"), 'ustawienie „Bez animacji”: rysunek stoi')
    pg.click('[data-k="1"]'); zrzut(pg, 'ekran_ipad'); ok(not pg.errs, 'iPad: brak błędów JS %s' % pg.errs[:3]); pg.context.close()

    # Android: przycisk instalacji, gdy przeglądarka na to pozwala
    pg = strona(ANDROID); zaloguj(pg)
    pg.evaluate("(()=>{const e=new Event('beforeinstallprompt',{cancelable:true});e.prompt=()=>{window.__inst=1};dispatchEvent(e);ekran()})()")
    ok(pg.evaluate(wybrany) == 'android' and 'własne logowanie' not in pg.inner_text('.sheet'), 'Android: własne kroki, bez uwagi o logowaniu')
    pg.click('[data-instal]'); ok(pg.evaluate('window.__inst===1'), 'Android: „Zainstaluj teraz” wywołuje okno przeglądarki'); pg.context.close()

    # przeglądarka Facebooka
    pg = strona(IPHONE + ' [FBAN/FBIOS]', adres='/matura/ekran.html')
    ok('Otwórz ją najpierw w Safari' in pg.inner_text('#tu'), 'Facebook: wskazówka, żeby otworzyć stronę w Safari'); pg.context.close()

    # aplikacja z ikony i komputer
    pg = strona(IPHONE, init="Object.defineProperty(navigator,'standalone',{get:()=>true})")
    pg.wait_for_selector('#code'); ok(pg.locator('#ekrl').count() == 0, 'aplikacja z ikony: bez odnośnika przy logowaniu'); zaloguj(pg)
    pg.evaluate("S.settings.kartAsk=S.settings.metAsk=true;vStart()"); ok(pg.locator('#ekrc').count() == 0, 'aplikacja z ikony: bez karty')
    pg.click('#tbm'); ok(pg.locator('#dekr').count() == 0, 'aplikacja z ikony: bez pozycji w menu'); pg.context.close()
    pg = strona(None, 1200, 800, False); zaloguj(pg)
    pg.evaluate("S.settings.kartAsk=S.settings.metAsk=true;vStart()"); ok(pg.locator('#ekrc').count() == 0, 'komputer: bez karty')
    pg.click('#mb'); ok(pg.locator('#dekr').count() == 1, 'komputer: pozycja w menu jest'); pg.context.close()

    # panel prowadzącego na telefonie
    pg = strona(IPHONE, init="localStorage.setItem('qm_pin','1213')", adres='/matura/#admin')
    pg.wait_for_selector('#ekrc', timeout=15000); zrzut(pg, 'ekran_panel'); pg.click('#ekrGo')
    ok('Twój kod' not in pg.inner_text('.sheet'), 'panel: karta na Pulpicie i animacja bez kodu ucznia')
    ok(not pg.errs, 'panel: brak błędów JS %s' % pg.errs[:3]); pg.context.close()

    # samodzielna strona, ograniczony ruch
    pg = strona(ANDROID, adres='/matura/ekran.html?os=ipad', ruch='reduce')
    ok(pg.evaluate(wybrany) == 'ipad' and pg.inner_text('[data-gra]') == 'Odtwórz', 'ekran.html: wybór z adresu, przy ograniczonym ruchu animacja czeka')
    zrzut(pg, 'ekran_strona'); ok(not pg.errs, 'ekran.html: brak błędów JS %s' % pg.errs[:3]); pg.context.close()
    b.close()

print('BŁĘDY: %d' % fails if fails else 'Wszystkie testy przeszły.')
sys.exit(1 if fails else 0)
