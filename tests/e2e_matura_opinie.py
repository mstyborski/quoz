# Q Matura: prośba o opinię po kilku wejściach (uczeń i nauczyciel z dostępem próbnym) i zakładka „Opinie”.
# Serwer: bash tests/supabase/uruchom.sh serwer
# Użycie: python3 tests/e2e_matura_opinie.py [http://localhost:8794] [katalog_na_zrzuty]
import datetime, json, os, sys, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8794'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None

def get(p): return json.loads(urllib.request.urlopen(BASE + p).read())
def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)
def D(n): return (datetime.date.today() + datetime.timedelta(days=n)).isoformat()

get('/__reset')
OW = {'type': 'admin', 'pin': '1213'}
t = api(dict(OW, op='addTeacher', name='Anna Próbna', limit='10'))
TL = {'type': 'admin', 'login': t['login'], 'pin': t['pin']}
u = api(dict(OW, op='add', name='Ola Próbna', until=D(40)))['code']
g = api(dict(OW, op='add', name='Jan Oznaczony', tag='Próba FB'))['code']
z = api(dict(OW, op='add', name='Ewa Kursowa'))['code']
def wejdz(k):
    get('/__przerwa'); return api({'type': 'login', 'code': k})['state']['opn']

# liczenie wejść i warunki prośby
ok([api({'type': 'login', 'code': u})['state']['opn'] for _ in range(6)] == [0] * 6, 'odświeżanie strony nie liczy się jako kolejne wejście')
ok([wejdz(u) for _ in range(3)] == [0, 0, 1], 'uczeń z terminem dostępu: prośba przy czwartym wejściu')
ok([wejdz(g) for _ in range(4)] == [0, 0, 0, 1], 'uczeń z samym oznaczeniem: tak samo')
ok([wejdz(z) for _ in range(6)] == [0] * 6, 'uczeń kursu bez terminu i oznaczenia: bez prośby')
def nwejdz():
    get('/__przerwa'); return api(dict(TL, op='load'))['opn']
ok([nwejdz() for _ in range(4)] == [0, 0, 0, 1], 'nauczyciel bez terminu i oznaczenia: prośba przy czwartym wejściu')
ok('opn' not in api(dict(OW, op='load')), 'właściciel nie dostaje prośby')

# „Nie teraz”
ok(api({'type': 'opinia', 'code': g, 'later': 1})['ok'] == 1 and [wejdz(g) for _ in range(3)] == [0, 0, 1], '„Nie teraz” odkłada prośbę o trzy wejścia')
api({'type': 'opinia', 'code': g, 'later': 1})
ok([wejdz(g) for _ in range(6)] == [0] * 6, 'po drugim „Nie teraz” prośba nie wraca')

# uprawnienia i sprawdzanie danych
ok(api({'type': 'opinia', 'code': 'ZZZ-999', 'r': 5})['ok'] == 0, 'nieznany kod odrzucony')
ok(all(api({'type': 'opinia', 'code': z, 'r': r})['ok'] == 0 for r in (0, 6, 2.5, 'x', None)), 'ocena spoza 1–5 odrzucona')
ok(api(dict(TL, op='opinie'))['ok'] == 0, 'nauczyciel nie widzi opinii')
ok(api(dict(OW, op='opinia', r=5))['ok'] == 0, 'właściciel nie wysyła opinii')

with sync_playwright() as p:
    br = p.chromium.launch(); errs = []
    def page(url, w=390, h=844):
        pg = br.new_context(viewport={'width': w, 'height': h}).new_page(); pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto(BASE + url); return pg
    shot = lambda pg, n, **k: SHOTS and pg.screenshot(path=os.path.join(SHOTS, n), **k)
    # uczeń
    pg = page('/matura/?k=' + u); pg.click('#go'); pg.wait_for_selector('#opnc'); shot(pg, 'opinie_uczen_prosba.png')
    pg.click('#opng'); ok(pg.is_disabled('#opns'), 'wysyłka wymaga oceny')
    pg.click('.modal [data-r="4"]'); pg.fill('#opn1', 'Rozwiązania opowiedziane krok po kroku.'); pg.fill('#opn2', 'Brakuje mi\n<b>trybu</b> offline.'); shot(pg, 'opinie_uczen_formularz.png')
    pg.route('**/exec', lambda rt: rt.abort()); pg.click('#opns'); pg.wait_for_selector('#opne:not([hidden])')
    ok(pg.input_value('#opn1') != '' and pg.is_enabled('#opns'), 'brak sieci: tekst zostaje, można ponowić'); pg.unroute('**/exec')
    pg.click('#opns'); pg.wait_for_selector('#opnk'); pg.click('#opnk')
    ok(pg.locator('#opnc').count() == 0 and pg.locator('.modal').count() == 0, 'po wysłaniu prośba znika')
    pg.reload(); pg.wait_for_selector('.hero'); ok(pg.locator('#opnc').count() == 0 and wejdz(u) == 0, 'po wysłaniu opinii aplikacja już nie prosi')
    pg.click('#tbm'); pg.click('#dopn'); ok(pg.locator('#opn1').count() == 1, 'opinię można napisać z menu')
    # nauczyciel
    pt = page('/matura/#admin'); pt.fill('#lg', t['login']); pt.fill('#pin', t['pin']); pt.click('#go'); pt.wait_for_selector('#opnc'); shot(pt, 'opinie_nauczyciel_prosba.png')
    pt.click('#opng'); pt.click('.modal [data-r="5"]'); pt.click('#opns'); pt.wait_for_selector('#opnk'); pt.click('#opnk')
    ok(pt.locator('#opnc').count() == 0 and nwejdz() == 0, 'nauczyciel wysłał opinię, prośba znika')
    # właściciel
    pa = page('/matura/#admin'); pa.fill('#pin', '1213'); pa.click('#go'); pa.wait_for_selector('#opnw')
    ok('2 nowe opinie' in pa.inner_text('#opnw'), 'Pulpit: karta o nowych opiniach')
    pa.click('#opnw button'); pa.wait_for_selector('.opn'); tx = pa.inner_text('main'); shot(pa, 'opinie_wlasciciel.png', full_page=True)
    ok('Ola Próbna' in tx and 'Anna Próbna' in tx and 'średnia ocena: 4,5' in tx and '<b>trybu</b> offline' in tx, 'lista opinii z autorami i średnią, tekst bez HTML')
    ok('zobaczyły prośbę: 3, z opinią: 2' in tx, 'liczba osób z prośbą i z opinią')
    pa.click('[data-of="nauczyciel"]'); ok(pa.locator('.opn').count() == 1, 'filtr nauczycieli')
    ok(api(dict(OW, op='load'))['opnew'] == 0, 'po przeczytaniu opinie nie są już nowe')
    pa.once('dialog', lambda d: d.accept()); pa.click('[data-od]'); pa.wait_for_timeout(700)
    ok(len(api(dict(OW, op='opinie'))['list']) == 1, 'usunięcie opinii')
    ok(not errs, 'brak błędów JS %s' % errs); br.close()

# eksport, usunięcie na żądanie i po końcu dostępu
ok(len(api(dict(OW, op='exportStudent', code=u))['opinions']) == 1, 'eksport danych ucznia zawiera opinię')
api({'type': 'opinia', 'code': z, 'r': 3, 't1': 'z menu'})
api(dict(OW, op='delStudent', code=z, confirm=z))
ok([o['name'] for o in api(dict(OW, op='opinie'))['list']] == ['Ola Próbna'], 'usunięcie ucznia na żądanie usuwa jego opinię')
api(dict(OW, op='set', code=u, until=D(-31))); get('/__cleanup')
L = api(dict(OW, op='opinie'))['list']
ok(len(L) == 1 and L[0]['name'] == '' and L[0]['code'] == '' and L[0]['r'] == 4, 'po końcu dostępu opinia zostaje bez nazwiska i kodu')
print('Opinie: wszystkie testy zaliczone')
