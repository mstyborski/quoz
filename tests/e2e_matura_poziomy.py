# Q Matura: uczeń poziomu rozszerzonego – dwa osobne pomiary (PP i PR) i przełącznik poziomu ćwiczeń.
# Serwer: bash tests/supabase/uruchom.sh serwer   (albo mock Apps Script na 8791)
# Użycie: python3 tests/e2e_matura_poziomy.py [http://localhost:8794] [katalog_na_zrzuty]
import json, os, sys, time, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8794'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None

def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

urllib.request.urlopen(BASE + '/__reset').read()
OW = {'type': 'admin', 'pin': '1213'}
code = api(dict(OW, op='add', name='Ewa Rozszerzona', level='PR'))['code']

# zadania CKE z łatwością: PP rozwiązane bezbłędnie, PR bez punktów (kilka dni pracy)
kat = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'matura', 'data', 'katalog.json'), encoding='utf8'))
K = kat['kol']; T = [dict((k, r[i]) for i, k in enumerate(K) if i < len(r)) for r in kat['zadania']]
cke = lambda lv: [t for t in T if t.get('poziom', 'PP') == lv and not t.get('blizniak_od') and t.get('latwosc_cke') is not None][:6]
now = int(time.time() * 1000); items = []
for j, t in enumerate(cke('PP')): items.append({'k': 'attempt', 'uid': 'p%d' % j, 'id': t['id'], 'p': t['pkt'], 'pkt': t['pkt'], 'tr': 'a', 'ts': now - (6 - j) * 864e5})
for j, t in enumerate(cke('PR')): items.append({'k': 'attempt', 'uid': 'r%d' % j, 'id': t['id'], 'p': 0, 'pkt': t['pkt'], 'tr': 'a', 'ts': now - (6 - j) * 864e5 + 3600e3})
ok(api({'type': 'sync', 'code': code, 'items': items})['ok'], 'próby z obu poziomów zapisane')

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 360, 'height': 800})
    pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    pg.goto(BASE + '/matura/?k=' + code.replace('-', '')); pg.wait_for_selector('#code'); pg.click('#go'); pg.wait_for_selector('[data-q="1"]')
    f = pg.evaluate("[forecast('PP'),forecast('PR'),fwObs('PP').length,fwObs('PR').length]")
    ok(f[2] == 6 and f[3] == 6, 'każdy pomiar korzysta tylko z prób swojego poziomu')
    ok(f[0]['ready'] and f[1]['ready'] and f[0]['th'] > 1 and f[1]['th'] < -1 and f[0]['pct'] > f[1]['pct'], 'dwa niezależne pomiary: wysokie θ z PP, niskie z PR %s' % [round(f[0]['th'], 2), round(f[1]['th'], 2)])
    hero = lambda: pg.inner_text('.hero')
    ok('prognoza PR' in hero() and 'Pokaż prognozę z poziomu podstawowego' in hero(), 'Start ucznia PR: domyślnie prognoza z rozszerzenia')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'poziomy_start_PR.png'))
    pg.click('.hero [data-fl="PP"]'); pg.wait_for_timeout(300)
    ok('prognoza PP' in hero() and ('%d%%' % f[0]['pct']) in hero() and pg.evaluate("S.settings.fl") == 'PP', 'przełączenie na prognozę z poziomu podstawowego (zapisane w ustawieniach)')
    if SHOTS: pg.locator('.hero').screenshot(path=os.path.join(SHOTS, 'poziomy_start_PP.png'))
    pg.evaluate("go('mapa')"); pg.wait_for_timeout(300)
    ok(any(k in pg.inner_text('main') for k in ['prognozy z poziomu podstawowego', 'Prognoza PP']) and pg.locator('main [data-fl="PR"]').count() == 1, 'Postępy: „Twoja droga” pokazuje wybrany poziom')
    pg.evaluate("go('start')"); pg.click('.hero [data-fl="PR"]'); pg.wait_for_timeout(300)
    ok('prognoza PR' in hero(), 'powrót do prognozy z rozszerzenia')
    # Ćwicz: przełącznik poziomu
    pg.evaluate("go('cwicz')"); pg.wait_for_selector('.cwsw')
    ok(pg.locator('.cwsw .chip').count() == 3 and pg.locator('.cwsw .chip.on[data-cw=""]').count() == 1, 'Ćwicz: przełącznik poziomu „oba poziomy · podstawowy · rozszerzony”, domyślnie oba')
    both = pg.evaluate("[document.querySelectorAll('.atl .ak.pp').length,document.querySelectorAll('.atl .ak.pr').length]")
    ok(both[0] > 0 and both[1] > 0, 'oba poziomy: arkusze PP i PR')
    pg.click('.cwsw [data-cw="PP"]'); pg.wait_for_selector('.cwsw .chip.on[data-cw="PP"]')
    ok(pg.evaluate("(()=>{const c=[...document.querySelectorAll('.cwsw .chip')].map(e=>e.getBoundingClientRect());return c.every(r=>Math.abs(r.top-c[0].top)<2)&&c[2].right<=document.querySelector('.cwsw').getBoundingClientRect().right+1})()"), 'przełącznik mieści się w jednym wierszu na telefonie 360 px')
    if SHOTS: pg.locator('main .card').first.screenshot(path=os.path.join(SHOTS, 'poziomy_cwicz_PP.png'))
    pg.evaluate("metLoad()")
    r = pg.evaluate("[document.querySelectorAll('.atl .ak.pr').length,MYC().every(t=>(t.poziom||'PP')==='PP'),metMine().every(z=>byId[z.z].poziom!=='PR'),S.settings.cw]")
    ok(r == [0, True, True, 'PP'], 'tylko podstawowy: bez arkuszy PR, zadania i „Rozpoznaj metodę” z PP %s' % r)
    pg.click('#w'); pg.wait_for_selector('#tc')
    ok(pg.evaluate("SES.list.length>0&&SES.list.every(t=>(t.poziom||'PP')==='PP')"), '„Dobrane dla Ciebie” tylko z poziomu podstawowego')
    pg.evaluate("go('cwicz')"); pg.click('.cwsw [data-cw="PR"]'); pg.wait_for_selector('.cwsw .chip.on[data-cw="PR"]')
    pg.locator('.map [data-dz]').first.click(); pg.wait_for_selector('#tc')
    ok(pg.evaluate("SES.list.length>0&&SES.list.every(t=>t.poziom==='PR')"), 'dział tylko z poziomu rozszerzonego')
    ok(pg.evaluate("metMine().length>=10&&metMine().every(z=>MET.P[z.p].poziom==='PR'||byId[z.z].poziom==='PR')"), '„Rozpoznaj metodę”: pary z rozszerzenia')
    pg.evaluate("go('quiz')"); pg.wait_for_timeout(300)
    if pg.locator('#qzok').count(): pg.click('#qzok')
    ok(pg.locator('.cwsw .chip.on[data-cw="PR"]').count() == 1, 'Quiz ABCD: ten sam przełącznik')
    pg.click('.cwsw [data-cw=""]'); pg.wait_for_timeout(300)
    ok(pg.evaluate("S.settings.cw") == '' and pg.evaluate("MYC().length===MYT().length"), 'powrót do obu poziomów')
    # uczeń PP: bez przełączników, bez zmian
    pg2 = b.new_page(viewport={'width': 390, 'height': 860}); pg2.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    pg2.goto(BASE + '/matura/?k=ABC234'); pg2.wait_for_selector('#code'); pg2.click('#go'); pg2.wait_for_selector('[data-q="1"]')
    ok(pg2.locator('.hero [data-fl]').count() == 0 and 'prognoza PP' in pg2.inner_text('.hero') or 'zrób jeszcze' in pg2.inner_text('.hero'), 'uczeń PP: jedna prognoza, bez przełącznika')
    pg2.evaluate("go('cwicz')"); pg2.wait_for_timeout(300)
    ok(pg2.locator('.cwsw').count() == 0, 'uczeń PP: bez przełącznika poziomu ćwiczeń')
    # raport prowadzącego: oba pomiary
    pa = b.new_page(viewport={'width': 1100, 'height': 900}); pa.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    pa.goto(BASE + '/matura/#admin'); pa.wait_for_selector('#pin'); pa.fill('#pin', '1213'); pa.click('#go'); pa.wait_for_timeout(1200)
    pa.evaluate("go('lista')"); pa.click('[data-c="%s"]' % code); pa.wait_for_selector('#disc')
    tx = pa.inner_text('main')
    ok('prognoza PR · PP' in tx and 'Dwa niezależne pomiary' in tx and 'poziom rozszerzony' in tx and 'Szansa na wynik ≥ 30% z poziomu podstawowego' in tx, 'raport prowadzącego: obie prognozy i oba pomiary')
    if SHOTS: pa.screenshot(path=os.path.join(SHOTS, 'poziomy_raport.png'))
    # zmiana poziomu w karcie „Dane ucznia”
    ok(pa.locator('#ulv [data-ulv="PR"].on').count() == 1, 'Dane ucznia: zaznaczony poziom rozszerzony')
    pa.click('#ulv [data-ulv="PP"]'); pa.wait_for_selector('#ulv [data-ulv="PP"].on')
    ok([u for u in api(dict(OW, op='load'))['students'] if u['code'] == code][0]['level'] == 'PP' and 'prognoza PR · PP' not in pa.inner_text('main'), 'prowadzący zmienia poziom ucznia na podstawowy, raport pokazuje jedną prognozę')
    if SHOTS: pa.locator('#dane').screenshot(path=os.path.join(SHOTS, 'poziomy_dane.png'))
    pa.click('#ulv [data-ulv="PR"]'); pa.wait_for_selector('#ulv [data-ulv="PR"].on')
    ok([u for u in api(dict(OW, op='load'))['students'] if u['code'] == code][0]['level'] == 'PR', 'i z powrotem na rozszerzony')
    # zmiana imienia i nazwiska w tej samej karcie
    stu = lambda: [u for u in api(dict(OW, op='load'))['students'] if u['code'] == code][0]
    ok(pa.input_value('#unm') == 'Ewa Rozszerzona', 'Dane ucznia: pole z obecnym imieniem i nazwiskiem')
    pa.fill('#unm', '  Ewa   Nowakowska '); pa.click('#unms'); pa.wait_for_selector('#unms:has-text("Zapisano")')
    ok(stu()['name'] == 'Ewa Nowakowska' and 'Przed spotkaniem: Ewa Nowakowska' in pa.inner_text('.rhd h2') and pa.input_value('#unm') == 'Ewa Nowakowska', 'prowadzący zmienia imię i nazwisko (spacje uporządkowane), nagłówek raportu od razu aktualny')
    r = api(dict(OW, op='set', code=code, name=' '))
    ok(not r['ok'] and stu()['name'] == 'Ewa Nowakowska', 'serwer odrzuca puste imię')
    pa.on('dialog', lambda dl: dl.accept()); pa.fill('#unm', 'E'); pa.click('#unms'); pa.wait_for_timeout(300)
    ok(stu()['name'] == 'Ewa Nowakowska', 'zbyt krótkie imię nie zostaje wysłane')
    ok(api({'type': 'login', 'code': code}).get('ok'), 'uczeń nadal loguje się tym samym kodem')
    if SHOTS: pa.fill('#unm', 'Ewa Nowakowska'); pa.locator('#dane').screenshot(path=os.path.join(SHOTS, 'imie_dane.png'))
    b.close()
print('Poziomy PP i PR: wszystkie testy zaliczone')
