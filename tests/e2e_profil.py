# Wspólny profil wyglądu QUOZ (/profil/, quoz-profil.js) i jego działanie w Q Test.
# Mock: GS=test/apps_script.gs FIX=tests/test_fixture.json node tests/server.js 8792
# Użycie: python3 tests/e2e_profil.py [http://localhost:8792]
import sys, json
from playwright.sync_api import sync_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8792'
bad = 0
def ok(c, m):
    global bad
    print(('ok   ' if c else 'FAIL ') + m); bad += 0 if c else 1
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('https://fonts.googleapis.com/**', lambda r: r.abort()); pg.route('https://cdn.jsdelivr.net/**', lambda r: r.abort())
    pg.goto(BASE + '/test/'); pg.wait_for_selector('.skl')
    ok(pg.evaluate("[getComputedStyle(document.documentElement).getPropertyValue('--bg').trim(),document.documentElement.dataset.qskin]") == ['#0F2A43', 'morska'], 'bez profilu Q Test w skórce Morskiej')
    pg.goto(BASE + '/profil/?wroc=/test/'); pg.wait_for_selector('.sk')
    ks = pg.eval_on_selector_all('.sk', "e=>e.map(x=>x.dataset.k)")
    ok(ks == ['morska', 'daltonizm', 'stokrotki', 'maki', 'japonia', 'misa', 'alhambra', 'nokturn', 'gatsby'], 'Morska, skórki Q Matury i Gatsby, bez „Jak ustawił prowadzący”: ' + ','.join(ks))
    pg.click('.sk[data-k=misa]'); pg.wait_for_timeout(200)
    ok(pg.locator('.qm-scene').count() == 1, 'Misa: scena z misą i chorągiewkami')
    pg.click('.sk[data-k=nokturn]')
    ok(pg.evaluate("getComputedStyle(document.documentElement).colorScheme") == 'dark', 'Nokturn: ciemny schemat przeglądarki')
    pg.evaluate("localStorage.setItem('quoz_profil', JSON.stringify({skin:'noc'}))"); pg.reload(); pg.wait_for_selector('.sk')
    ok(pg.locator('.sk.on[data-k=nokturn]').count() == 1, 'dawna Nocna przechodzi do Nokturnu')
    pg.evaluate("localStorage.setItem('quoz_profil', JSON.stringify({skin:'brazylia'}))"); pg.reload(); pg.wait_for_selector('.sk')
    ok(pg.locator('.sk.on[data-k=morska]').count() == 1, 'dawna Brazylia przechodzi do Morskiej')
    pg.evaluate("localStorage.setItem('quoz_profil', JSON.stringify({skin:''}))"); pg.reload(); pg.wait_for_selector('.sk')
    ok(pg.locator('.sk.on[data-k=morska]').count() == 1, 'dawne „Jak ustawił prowadzący” przechodzi do Morskiej')
    pg.click('.sk[data-k=maki]'); pg.click('#font button[data-v=a]'); pg.click('#size button[data-v="1.3"]'); pg.check('#calm'); pg.uncheck('#hap')
    pr = json.loads(pg.evaluate("localStorage.getItem('quoz_profil')"))
    ok({k: pr.get(k) for k in ('skin', 'font', 'size', 'calm')} == {'skin': 'maki', 'font': 'a', 'size': 1.3, 'calm': True}, 'profil zapisany w przeglądarce')
    ok(pg.evaluate("localStorage.getItem('quoz_haptyka')") == '0', 'haptyka wyłączona we wspólnym ustawieniu')
    ok(pg.locator('.sk.on[data-k=maki]').count() == 1, 'wybrana skórka zaznaczona')
    pg.click('text=Gotowe, wracam'); pg.wait_for_selector('.skl')
    st = pg.evaluate("[getComputedStyle(document.documentElement).getPropertyValue('--bg').trim(),getComputedStyle(document.documentElement).getPropertyValue('--accent').trim(),document.documentElement.dataset.qskin,document.documentElement.classList.contains('q-calm'),document.documentElement.classList.contains('q-read'),getComputedStyle(document.body).zoom]")
    ok(st[0] == '#F4EFE4' and st[1] == '#A8321F', 'Q Test w skórce Maki mimo palety prowadzącego')
    ok(st[2] == 'maki' and st[3] and st[4], 'Q Test: czytelna czcionka i spokojny tryb')
    ok(str(st[5]) == '1.3', 'Q Test: tekst powiększony do 130%')
    pg.goto(BASE + '/test/#host'); pg.wait_for_selector('#pn')
    ok(pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--bg').trim()") == '#F4EFE4', 'panel prowadzącego też w skórce z profilu')
    pg.goto(BASE + '/profil/'); pg.click('.sk[data-k=morska]'); pg.goto(BASE + '/test/'); pg.wait_for_selector('.skl')
    ok(pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--bg').trim()") == '#0F2A43', 'powrót do Morskiej')
    ok(not errs, 'brak błędów JavaScript: ' + '; '.join(errs))
    b.close()
print('Profil QUOZ: wszystkie testy zaliczone' if not bad else f'Profil QUOZ: {bad} błędów'); sys.exit(1 if bad else 0)
