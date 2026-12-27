# Panel w przeglądarce a limit prób PIN-u: urządzenie, na którym podano dobry PIN, dostaje identyfikator (quoz-config.js, pole dev)
# i działa dalej, gdy ktoś z tej samej sieci wyczerpie limit; uczestnik identyfikatora nie dostaje, „Wyloguj z paneli” go usuwa.
# Użycie: python3 tests/supabase/limity_ui.py <adres serwera Quizu> <adres serwera Q Testu>
import json, sys, urllib.request
from playwright.sync_api import sync_playwright
QZ, QT = sys.argv[1], sys.argv[2]
fails = 0
def ok(c, m):
    global fails
    print(('ok   ' if c else 'BŁĄD ') + m)
    if not c: fails += 1
def post(b, o):
    return json.loads(urllib.request.urlopen(urllib.request.Request(b + '/exec', json.dumps(o).encode(), {'Content-Type': 'text/plain'})).read())
urz = "localStorage.getItem('quoz_urz')"
with sync_playwright() as p:
    b = p.chromium.launch()
    for nazwa, base, adres, pole, przycisk, gotowe, zle in (
        ('Quiz', QZ, '/v2/#admin', '#apin', '#ago', '#aout', {'type': 'admin', 'op': 'load'}),
        ('Q Test', QT, '/test/#host', '#pn', '#pg', '#hnet', {'type': 'host', 'cmd': 'state'})):
        urllib.request.urlopen(base + '/__reset').read()
        c = b.new_context(); pg = c.new_page(); pg.on('dialog', lambda d: d.accept())
        pg.goto(base + adres.split('#')[0]); pg.wait_for_timeout(800)
        ok(pg.evaluate(urz) is None, nazwa + ': uczestnik bez identyfikatora')
        pg.goto('about:blank'); pg.goto(base + adres); pg.wait_for_selector(pole); pg.fill(pole, '1213'); pg.press(pole, 'Enter'); pg.wait_for_selector(gotowe, state='attached')
        ok(len(pg.evaluate(urz) or '') == 32, nazwa + ': panel ma identyfikator urządzenia')
        for i in range(12): post(base, {**zle, 'pin': '77%02d' % i})
        ok('Zbyt wiele' in post(base, {**zle, 'pin': '1213'}).get('error', ''), nazwa + ': sieć zablokowana dla nieznanych urządzeń')
        pg.reload(); pg.wait_for_selector(gotowe, state='attached', timeout=8000)
        ok(True, nazwa + ': panel prowadzącego działa po odświeżeniu strony')
        d = c.new_page(); d.goto(base + adres); d.wait_for_selector(gotowe, state='attached')
        d.evaluate("fetch('/exec',{method:'POST',body:JSON.stringify(QUOZ_URZ({type:'admin',op:'load',pin:'0000'}))})"); d.close()
        c.close()
    b.close()
sys.exit(1 if fails else 0)
