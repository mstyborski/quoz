# Q Test: link ogólny (test/ bez ?t=). Bez wskazania prowadzącego uczestnik widzi „W tej chwili nie ma żadnego testu”;
# „Pokaż pod linkiem ogólnym” w panelu przenosi link do testu (z kodem z ?k=), „Zdejmij z linku ogólnego” przywraca stan bez testu.
# Użycie: bash tests/supabase/uruchom.sh qtest  (albo: python3 tests/supabase/qtest_link_ogolny.py http://localhost:8795 [katalog_na_zrzuty])
import json, sys, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8795'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None
PIN = '1213'

def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def get(q): return json.loads(urllib.request.urlopen(BASE + '/exec?' + q).read())
def host(cmd, **k): o = {'type': 'host', 'pin': PIN, 'cmd': cmd}; o.update(k); return api(o)
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

urllib.request.urlopen(BASE + '/__reset').read()
ok(get('action=ogolny')['t'] == 'test', 'serwer testowy: test pod linkiem ogólnym')
h = host('ogolny', on=0)
ok(h['ok'] and h['ogolny'] == '' and get('action=ogolny')['t'] == '', 'panel zdejmuje test z linku ogólnego')
ok(host('ogolny', pin='0000', on=1)['ok'] == 0 and get('action=ogolny')['t'] == '', 'bez PIN-u nie da się wskazać testu')

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 390, 'height': 800})
    pg.goto(BASE + '/test/'); pg.wait_for_selector('h1')
    ok('nie ma żadnego testu' in pg.inner_text('h1'), 'uczestnik: „W tej chwili nie ma żadnego testu”')
    if SHOTS: pg.screenshot(path=SHOTS + '/link_ogolny_brak.png')
    pg.goto(BASE + '/test/#host'); pg.wait_for_selector('h1')
    ok('bez testu' in pg.inner_text('h1') and pg.locator('.tlist .tp').count() >= 1, 'prowadzący: lista paneli testów')
    if SHOTS: pg.screenshot(path=SHOTS + '/link_ogolny_panel_brak.png')

    h = host('ogolny', on=1); host('open', min=20); code = host('code')['code']
    ok(h['ogolny'] == 'test', 'panel wskazuje test pod linkiem ogólnym')
    pg.goto(BASE + '/test/?k=' + code.lower()); pg.wait_for_selector('#go')
    ok('t=test' in pg.url and pg.input_value('#cd') == code, 'link ogólny prowadzi do testu, kod z linku przechodzi')

    hp = b.new_page(viewport={'width': 1200, 'height': 900})
    hp.goto(BASE + '/test/?t=test#host'); hp.fill('#pn', PIN); hp.click('#pg'); hp.wait_for_selector('#hmore')
    hp.click('#hmore summary')
    ok(hp.inner_text('#hgen') == 'Zdejmij z linku ogólnego…', 'menu „Więcej”: zdjęcie z linku ogólnego')
    hp.once('dialog', lambda d: d.accept()); hp.click('#hgen')
    hp.wait_for_function("document.getElementById('hgen')&&document.getElementById('hgen').textContent.indexOf('Pokaż')===0")
    ok(get('action=ogolny')['t'] == '', 'po zdjęciu link ogólny jest bez testu')
    hp.click('#hmore summary'); hp.click('#htst'); hp.wait_for_selector('.tlist')
    ok('teraz bez testu' in hp.inner_text('.tlist'), 'lista testów pokazuje stan linku ogólnego')
    if SHOTS: hp.screenshot(path=SHOTS + '/link_ogolny_menu.png')
    b.close()
host('ogolny', on=1)
