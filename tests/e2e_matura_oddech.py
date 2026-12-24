# Q Matura: „Minuta oddechu” – płynność koła (jedna animacja, bez przeliczania układu strony), napisy zgodne z kołem, koniec, powtórzenie.
# Serwer: bash tests/supabase/uruchom.sh serwer
# Użycie: python3 tests/e2e_matura_oddech.py [http://localhost:8794] [katalog_na_zrzuty]
import os, sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8794'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None

def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

GO = '.qm-br [data-a=go]'
NAPIS = "document.querySelector('.qm-br .lb').innerText.replace(/\\s+/g,' ')"
SKALA = "+getComputedStyle(document.querySelector('.qm-br .ci')).transform.slice(7).split(',')[0]"

with sync_playwright() as p:
    b = p.chromium.launch(); err = []
    def strona(skora, **kw):
        pg = b.new_page(viewport={'width': 390, 'height': 844}, **kw); pg.set_default_timeout(12000); pg.on('pageerror', lambda e: err.append(str(e)))
        pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
        pg.goto(BASE + '/matura/'); pg.wait_for_function('window.QMisa')
        pg.evaluate("s=>{document.documentElement.dataset.theme=s}", skora); pg.wait_for_timeout(300)
        pg.evaluate('QMisa.breathe()'); return pg
    def czas(pg, ms): pg.evaluate("ms=>{document.querySelector('.qm-br .ci').getAnimations()[0].currentTime=ms}", ms)

    pg = strona('misa'); cd = pg.context.new_cdp_session(pg); cd.send('Performance.enable')
    uklad = lambda: {m['name']: m['value'] for m in cd.send('Performance.getMetrics')['metrics']}['LayoutCount']
    pg.click(GO); pg.wait_for_selector('.qm-br.ru'); pg.wait_for_timeout(300)
    n = uklad(); s0 = pg.evaluate(SKALA); pg.wait_for_timeout(2000); n = uklad() - n
    ok(n < 20, 'koło i pasek postępu nie wymagają przeliczania układu strony (%d razy w 2 s)' % n)
    ok(pg.evaluate(SKALA) > s0 + .1 and 'Wdech oddech 1 z 6' in pg.evaluate(NAPIS), 'wdech: koło rośnie')
    ok(pg.evaluate("document.getAnimations().filter(a=>!a.effect.target.closest('.qm-br')&&a.playState==='running').length") == 0, 'ozdoby w tle stoją')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'oddech_wdech.png'))
    # strona zajęta na przełomie wdechu i wydechu: koło idzie dalej według tego samego zegara
    pg.evaluate("()=>{const a=document.querySelector('.qm-br .ci').getAnimations()[0];a.currentTime=3900;const t=performance.now();while(performance.now()-t<500);}")
    pg.wait_for_function(NAPIS + ".includes('Wydech')")
    ok(pg.evaluate("document.querySelector('.qm-br .ci').getAnimations().length") == 1, 'wydech w tej samej animacji, bez nowego startu')
    czas(pg, 13900); pg.wait_for_function(NAPIS + ".includes('Wydech oddech 2 z 6')")
    czas(pg, 59900); pg.wait_for_function(NAPIS + ".includes('Gotowe')")
    ok(abs(pg.evaluate(SKALA) - .55) < .01 and not pg.evaluate("!!document.getElementById('qm-stop')"), 'koniec: koło w położeniu początkowym, tło znów się rusza')
    pg.click(GO); pg.wait_for_function(NAPIS + ".includes('Wdech oddech 1 z 6')"); ok(True, '„Jeszcze raz” zaczyna od początku')
    pg.click('.qm-br [data-a=x]'); ok(pg.locator('.qm-br, #qm-stop').count() == 0, 'zamknięcie w trakcie sprząta okno'); pg.close()

    for s in ('japonia', 'alhambra', 'daltonizm'):
        pg = strona(s); pg.click(GO); pg.wait_for_function(NAPIS + ".includes('Wdech')"); pg.wait_for_timeout(500)
        ok(pg.evaluate(SKALA) > .55, 'skórka %s: koło rusza' % s)
        if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'oddech_%s.png' % s))
        pg.close()
    pg = strona('misa', reduced_motion='reduce'); pg.click(GO); pg.wait_for_function(NAPIS + ".includes('Wdech')")
    pg.wait_for_function(NAPIS + ".includes('Wydech')"); ok(abs(pg.evaluate(SKALA) - .55) < .01, 'ograniczony ruch: koło stoi, napisy prowadzą')
    ok(not err, 'bez błędów na stronie: %s' % err); b.close()
print('Minuta oddechu: wszystko w porządku')
