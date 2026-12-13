# Q Test: start, punktowanie po stronie serwera, warianty, jedna próba, swobodna nawigacja, zapis na bieżąco, limit czasu,
# wyjścia z aplikacji, panel prowadzącego i ekran telefonu.
# Mock: GS=test/apps_script.gs FIX=tests/test_fixture.json node tests/server.js 8792
# Użycie: python3 tests/e2e_test.py [http://localhost:8792] [katalog_na_zrzuty]
# KATEX=<katalog z katex/dist> podaje KaTeX lokalnie zamiast z CDN (inaczej wzory zostają jako tekst).
import json, os, subprocess, sys, tempfile, time, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8792'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None
KATEX = os.environ.get('KATEX')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIN = '1213'
DENO = os.environ.get('QT_DENO')   # ścieżka do Deno: testy na serwerze Supabase zamiast mocka Apps Script

def api(o, base=None):
    r = urllib.request.Request((base or BASE) + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def cfg(base=None): return json.loads(urllib.request.urlopen((base or BASE) + '/exec?action=config').read())
def sheet(n, base=None): return json.loads(urllib.request.urlopen((base or BASE) + '/__sheet?n=' + urllib.parse.quote(n)).read())
def host(cmd, **k): o = {'type': 'host', 'pin': PIN, 'cmd': cmd}; o.update(k); return api(o)
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

urllib.request.urlopen(BASE + '/__reset').read()
Q = sheet('Pytania')[1:]
BYTEXT = {r[3]: r for r in Q}
def rowOf(q):        # wiersz arkusza po treści i zestawie odpowiedzi (dwie pozycje mają tę samą treść)
    return [r for r in Q if r[3] == q['q'] and (q['kind'] == 'num' or sorted(x for x in r[4:8] if x) == sorted(q['o']))][0]
def frac(s):
    a, _, b = s.partition('/'); return float(a) / float(b) if b else float(a)
def right(q):        # poprawna odpowiedź wyznaczona z arkusza (telefon jej nie zna)
    r = rowOf(q)
    if q['kind'] == 'num': return [v.strip() for v in r[10].split(';')]
    return q['o'].index(r[4 + 'ABCD'.index(r[8])])
def wrong(q):
    if q['kind'] == 'num': return ['999', '999']
    return (right(q) + 1) % len(q['o'])

# --- konfiguracja i okno ---
c = cfg()
ok(c['n'] == 15 and c['time'] == 3600 and c['max'] == 20, 'test: 15 pozycji, 60 minut, 20 pkt')
ok(c['win']['status'] == 'closed', 'test bez terminu jest zamknięty')
ok(api({'type': 'start', 'alb': '111', 'name': 'Jan Kowalski', 'tok': 'tokentoken1'})['ok'] == 0, 'zamknięty test nie startuje')
ok(host('state', pin='0000')['ok'] == 0, 'panel: zły PIN odrzucony')
h = host('open', min=20)
ok(h['ok'] and h['win']['status'] == 'open', 'panel: otwarcie startu na 20 minut')
h = host('code'); code = h['code']
ok(len(code) == 4 and cfg()['needCode'], 'panel: kod dostępu nadany, telefon wie, że jest potrzebny')
ok(api({'type': 'start', 'alb': '111', 'name': 'Jan Kowalski', 'tok': 'tokentoken1', 'code': 'ZZZZ'}).get('error') == 'code', 'błędny kod odrzucony')
def save(att, tok, items, fin=0, **k):
    o = {'type': 'save', 'att': att, 'tok': tok, 'items': items, 'finish': fin}; o.update(k); return api(o)

# --- pełna próba: wszystko poprawnie, odpowiedzi w dowolnej kolejności i ze zmianami ---
r = api({'type': 'start', 'alb': '111', 'name': 'Jan Kowalski', 'tok': 'tokentoken1', 'code': code.lower()})
ok(r['ok'] and len(r['run']['qs']) == 15 and 3590 <= r['run']['left'] <= 3600, 'start z kodem: 15 pytań naraz, 60 minut')
att = r['att']; qs = r['run']['qs']
ok(all('c' not in q and 'vals' not in q and 'row' not in q for q in qs), 'pytania wysłane bez poprawnych odpowiedzi')
r2 = api({'type': 'start', 'alb': '111', 'name': 'Jan Kowalski', 'tok': 'tokentoken1', 'code': code})
ok(r2['ok'] and r2['att'] == att, 'ponowny start z tego samego telefonu wznawia próbę')
ok(api({'type': 'start', 'alb': '111', 'name': 'Jan Kowalski', 'tok': 'innytelefon1', 'code': code}).get('error') == 'taken', 'drugi telefon z tym samym albumem odrzucony')
r = save(att, 'tokentoken1', [{'i': q['i'], 'ans': wrong(q)} for q in reversed(qs)])
ok(r['saved'] == 15 and 'fin' not in r, 'zapis 15 (błędnych) odpowiedzi w odwrotnej kolejności')
items = []
for q in qs:
    a = right(q)
    if q['kind'] == 'num' and q['i'] == 10: a = [a[0], str(round(frac(a[1]), 3)).replace('.', ',')]
    items.append({'i': q['i'], 'ans': a})
r = save(att, 'tokentoken1', items[:8], lv=2, lms=4200); save(att, 'tokentoken1', items[8:])
rs = api({'type': 'resume', 'att': att, 'tok': 'tokentoken1'})['run']
ok(rs['ans'][0] == items[0]['ans'] and rs['ans'][14] == items[14]['ans'], 'wznowienie zwraca zapisane (zmienione) odpowiedzi')
ok(save(att, 'tokentoken1', [{'i': 99, 'ans': 0}, {'i': 0, 'ans': 7}])['saved'] == 1 and api({'type': 'resume', 'att': att, 'tok': 'tokentoken1'})['run']['ans'][0] is None, 'odpowiedź spoza zakresu zapisuje się jako brak')
save(att, 'tokentoken1', items[:1])
r = save(att, 'tokentoken1', [], fin=1)
ok(r['fin']['pts'] == 20 and r['fin']['max'] == 20 and r['fin']['answered'] == 15, 'zakończenie: 20/20 (także ułamek dziesiętny z przecinkiem)')
ok(save(att, 'tokentoken1', [{'i': 0, 'ans': 0}])['fin']['pts'] == 20, 'zmiana po zakończeniu niczego nie zmienia')
ok(api({'type': 'start', 'alb': '111', 'name': 'Jan Kowalski', 'tok': 'innytelefon1', 'code': code}).get('error') == 'done', 'zakończony test nie startuje ponownie')
ok(api({'type': 'resume', 'att': att, 'tok': 'zlytoken0000'})['ok'] == 0, 'wznowienie z cudzym tokenem odrzucone')
if not DENO: ok(not [x for x in sheet('Odpowiedzi')[1:] if x[2] == att], 'żądania uczestnika nie piszą do arkusza (zapis paczkami)')
host('state')   # panel prowadzącego przenosi oznaczone próby do arkusza
A = [x for x in sheet('Próby')[1:] if x[1] == att][0]
ok(A[6] == 20 and A[8] == 2 and A[9] == 4 and A[10] == 'done' and A[11] == '15/15' and A[12] == 'przez uczestnika', 'karta Próby: punkty, wyjścia, odpowiedzi, sposób zakończenia')
N = [x for x in sheet('Odpowiedzi')[1:] if x[2] == att]
ok(len(N) == 15 and all(x[9] == x[10] for x in N), 'karta Odpowiedzi: 15 wierszy (po jednym na pozycję), pełna punktacja')

# --- druga próba: błędne, brak, częściowe ---
r = api({'type': 'start', 'alb': '222', 'name': 'Ewa Nowak', 'tok': 'tokentoken2', 'code': code})
att2 = r['att']; its = []
for q in r['run']['qs']:
    if q['i'] == 0: continue
    elif q['kind'] == 'num' and q['i'] == 11: a = [right(q)[0], 'x']
    elif q['i'] < 5: a = wrong(q)
    else: a = right(q)
    its.append({'i': q['i'], 'ans': a})
r = save(att2, 'tokentoken2', its, fin=1)
ok(r['fin']['pts'] == 14 and r['fin']['answered'] == 14, 'brak 0 pkt, błędne 0 pkt, połowa pól liczbowych 1 z 2 pkt (wynik 14)')
host('state')
N2 = [x for x in sheet('Odpowiedzi')[1:] if x[2] == att2]
ok(N2[0][8] == '(brak)' and ' ; ' in N2[11][8], 'zapis brakującej i liczbowej odpowiedzi')

# --- warianty i kolejność odpowiedzi ---
vers = set(); orders = set()
for k in range(12):
    r = api({'type': 'start', 'alb': 'W%d' % k, 'name': 'Student Wariant', 'tok': 'tokwariant%02d' % k, 'code': code})
    vers.add(r['run']['qs'][0]['q']); orders.add(tuple(r['run']['qs'][0]['o']))
ok(len(vers) == 2, 'pozycja 1: losowane obie wersje')
ok(len(orders) > 2, 'losowa kolejność odpowiedzi A–D')

# --- panel prowadzącego ---
h = host('state')
L = {x['alb']: x for x in h['list']}
ok(L['111']['state'] == 'done' and L['111']['lv'] == 2 and L['W0']['state'] == 'run' and L['W0']['left'] > 3500, 'panel: stany, wyjścia z aplikacji, pozostały czas')
ok(L['222']['got'][0] == 0 and L['222']['got'][11] == 1 and L['222']['i'] == 14, 'panel: punkty za pozycje i liczba odpowiedzi')
h = host('reset', alb='W0')
ok('W0' not in {x['alb'] for x in h['list']}, 'panel: zezwolenie na ponowny start usuwa próbę z bieżącej listy')
ok(api({'type': 'resume', 'att': [x for x in sheet('Próby')[1:] if x[2] == 'W0'][0][1], 'tok': 'tokwariant00'}).get('error') in ('void', 'auth'), 'anulowana próba nie przyjmuje odpowiedzi')
ok(api({'type': 'start', 'alb': 'W0', 'name': 'Student Wariant', 'tok': 'nowytelefon0', 'code': code})['ok'], 'po zezwoleniu ten sam album startuje od nowa')
host('results')
R = sheet('Wyniki')
ok(R[0][:5] == ['Nr albumu', 'Imię i nazwisko', 'Start', 'Koniec', 'Punkty'] and len([x for x in R[0] if x != '']) == 25, 'karta Wyniki: nagłówek z P1–P15')
h = host('close')
ok(h['win']['status'] == 'after' and api({'type': 'start', 'alb': '333', 'name': 'Ola Późna', 'tok': 'tokentoken3', 'code': code})['ok'] == 0, 'zamknięty start: nowe próby odrzucone')
r = api({'type': 'resume', 'att': [x for x in sheet('Próby')[1:] if x[2] == 'W1'][0][1], 'tok': 'tokwariant01'})
ok(r['ok'] and 'run' in r, 'trwająca próba działa dalej po zamknięciu startu')
h = host('session')
ok(h['list'] == [] and h['win']['status'] == 'closed', 'panel: nowy termin zaczyna od pustej listy')

# --- limit czasu: osobny mock z dwiema pozycjami po 1 s ---
fx = json.load(open(os.path.join(ROOT, 'tests', 'test_fixture.json')))
for row in fx['sheets']['Pytania']['data'][1:]:
    row[13] = '1'
    if int(row[0]) > 2: row[14] = 'NIE'
for row in fx['sheets']['Sterowanie']['data']:
    if row[0] == 'Test otwarty od': row[1] = '2020-01-01 00:00'
    if row[0] == 'Test otwarty do': row[1] = '2099-01-01 00:00'
tmp = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False); json.dump(fx, tmp); tmp.close()
PORT2 = 8793; B2 = 'http://localhost:%d' % PORT2
if DENO:   # serwer Q Testu na Postgresie (tests/supabase/uruchom.sh qtest): osobny test 'czas' w tej samej bazie
    srv = subprocess.Popen([DENO, 'run', '--allow-net', '--allow-read', '--allow-env', os.path.join(ROOT, 'tests', 'supabase', 'serwer_qtest.ts'), str(PORT2)],
                           env=dict(os.environ, FIX=tmp.name, KEY='czas'), cwd=ROOT, stdout=subprocess.DEVNULL)
else:
    srv = subprocess.Popen(['node', os.path.join(ROOT, 'tests', 'server.js'), str(PORT2)], env=dict(os.environ, GS='test/apps_script.gs', FIX=tmp.name), cwd=ROOT, stdout=subprocess.DEVNULL)
try:
    for _ in range(60):
        try: urllib.request.urlopen(B2 + '/exec?action=config'); break
        except Exception: time.sleep(0.5)
    r = api({'type': 'start', 'alb': '444', 'name': 'Adam Wolny', 'tok': 'tokentoken4'}, B2); a4 = r['att']; q0 = r['run']['qs'][0]
    ok(r['run']['left'] <= 2, 'czas testu = suma czasów pytań')
    api({'type': 'save', 'att': a4, 'tok': 'tokentoken4', 'items': [{'i': 0, 'ans': right(q0)}]}, B2)
    r = api({'type': 'start', 'alb': '445', 'name': 'Beata Zamknięta', 'tok': 'tokentoken5'}, B2); a5 = r['att']
    time.sleep(10.5)
    r = api({'type': 'save', 'att': a4, 'tok': 'tokentoken4', 'items': [{'i': 1, 'ans': 0}]}, B2)
    ok(r['fin'] and r['late'] == 1 and r['fin']['answered'] == 1, 'po terminie (z zapasem 8 s): zmiany odrzucone, test zakończony z zapisanymi odpowiedziami')
    h = api({'type': 'host', 'pin': PIN, 'cmd': 'state'}, B2)
    ok({x['alb']: x for x in h['list']}['445']['state'] == 'done', 'panel kończy próby porzucone po terminie')
    ok({x['alb']: x for x in h['list']}['445']['why'] == 'czas', 'panel: zakończenie z powodu czasu widoczne w stanie próby')
    A4 = [x for x in sheet('Próby', B2)[1:] if x[1] == a4][0]
    ok(A4[12] == 'koniec czasu', 'karta Próby: zakończenie z powodu czasu')
finally:
    srv.terminate(); os.unlink(tmp.name)

# --- telefon ---
urllib.request.urlopen(BASE + '/__reset').read()
host('open', min=30)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 390, 'height': 844})
    def route(rt):
        u = rt.request.url
        if KATEX and 'katex' in u:
            f = os.path.join(KATEX, u.split('/dist/')[1])
            return rt.fulfill(path=f) if os.path.exists(f) else rt.abort()
        rt.abort()
    pg.route('https://cdn.jsdelivr.net/**', route)
    pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '/test/'); pg.wait_for_selector('#go')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'test_1_start.png'), full_page=True)
    ok(pg.locator('#go').is_disabled(), 'start wymaga potwierdzenia zasad')
    pg.fill('#alb', '555'); pg.fill('#nm', 'Iga Telefon'); pg.check('#ag'); pg.click('#go')
    pg.wait_for_selector('.opt')
    ok(pg.locator('.qnav button').count() == 15 and pg.locator('#pv').is_disabled(), 'nawigator 15 pytań; na pierwszym „Poprzednie” wyłączone')
    if KATEX: ok(pg.locator('.qtext .katex, .opt .katex').count() > 0, 'wzory wyrenderowane przez KaTeX')
    pg.locator('.opt').nth(1).click()
    ok(pg.locator('.qnav button.a').count() == 1, 'wybór odpowiedzi oznacza pytanie w nawigatorze')
    pg.wait_for_function("document.getElementById('sv').innerText.indexOf('zapisane')>=0")
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'test_2_pytanie.png'), full_page=True)
    pg.evaluate("Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>'hidden'});document.dispatchEvent(new Event('visibilitychange'))")
    pg.evaluate("Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>'visible'});document.dispatchEvent(new Event('visibilitychange'))")
    ok('zarejestrowane' in pg.inner_text('#lvw'), 'powrót do aplikacji: ostrzeżenie o zarejestrowanym wyjściu')
    pg.click('.qnav button >> text="12"'); pg.wait_for_selector('#f0')
    ok(pg.inner_text('.qtop >> nth=1').startswith('Pytanie 12'), 'skok do pytania 12 z nawigatora')
    pg.fill('#f0', '3/4')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'test_3_liczby.png'), full_page=True)
    pg.click('#pv'); pg.wait_for_function("document.querySelectorAll('.qtop')[1].innerText.indexOf('Pytanie 11')===0")
    pg.click('#nx'); pg.wait_for_selector('#f0')
    ok(pg.input_value('#f0') == '3/4', 'powrót do pytania zachowuje wpisaną odpowiedź')
    pg.route('**/exec', lambda rt: rt.abort() if rt.request.method == 'POST' else rt.continue_())
    pg.click('.qnav button >> text="1"'); pg.locator('.opt').nth(2).click()
    pg.wait_for_function("document.getElementById('sv').innerText.indexOf('ponawiam')>=0")
    ok(True, 'brak sieci: zmiana czeka i jest ponawiana')
    pg.reload(); pg.wait_for_selector('.qnav')
    ok(pg.locator('.opt.pick').count() == 1 and pg.locator('.opt').nth(2).get_attribute('class').find('pick') > 0, 'odświeżenie bez sieci zachowuje niewysłaną zmianę')
    pg.unroute('**/exec'); pg.wait_for_function("document.getElementById('sv').innerText.indexOf('zapisane')>=0", timeout=15000)
    ok(True, 'po powrocie sieci zmiany wysłane')
    pg.click('.qnav button >> text="5"'); pg.click('#flg')
    ok(pg.locator('.qnav button.f').count() == 1 and 'Oznaczone' in pg.inner_text('#flg'), 'oznaczenie „wrócę do tego” w nawigatorze')
    pg.click('.qnav button >> text="15"'); pg.wait_for_selector('#f0')
    pg.fill('#f0', '3,5'); ok('Odczytano: 3,5' in pg.inner_text('#r0'), 'pole liczbowe pokazuje odczytaną wartość')
    pg.fill('#f0', '3/'); ok('Nie rozpoznano' in pg.inner_text('#r0'), 'pole liczbowe: nierozpoznany wpis')
    pg.fill('#f0', '')
    ok(pg.inner_text('#nx').startswith('Przegląd'), 'na ostatnim pytaniu „Następne” prowadzi do przeglądu')
    pg.click('#nx'); pg.wait_for_selector('#hand')
    ok('Bez odpowiedzi: 2, 3' in pg.inner_text('#rinfo') and 'do powrotu: 5' in pg.inner_text('#rinfo'), 'przegląd: pytania bez odpowiedzi i oznaczone')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'test_3b_przeglad.png'), full_page=True)
    pg.click('.rgrid button >> text="2"'); pg.wait_for_selector('.opt')
    ok(pg.inner_text('.qtop >> nth=1').startswith('Pytanie 2'), 'przegląd: numer wraca do pytania')
    pg.click('#fin'); pg.wait_for_selector('#hand'); pg.click('#hand'); pg.wait_for_selector('text=Test zakończony')
    ok('na 2 z 15' in pg.inner_text('.msg'), 'ekran końcowy: liczba zapisanych odpowiedzi')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'test_4_koniec.png'), full_page=True)
    hp = b.new_page(viewport={'width': 1280, 'height': 800}); hp.route('https://cdn.jsdelivr.net/**', route); hp.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    api({'type': 'start', 'alb': '666', 'name': 'Olek Wtrakcie', 'tok': 'tokentoken6'})
    hp.goto(BASE + '/test/#host'); hp.fill('#pn', PIN); hp.click('#pg'); hp.wait_for_selector('table')
    ok('Iga Telefon' in hp.inner_text('table') and 'Olek Wtrakcie' in hp.inner_text('table'), 'panel: lista uczestników')
    ok(hp.locator('.lv.y').count() == 1, 'panel: wyróżnione wyjście ze strony')
    ok('Start otwarty' in hp.inner_text('.stage') and hp.locator('#hcl').count() == 1 and hp.locator('#hop').count() == 0, 'panel: przy otwartym starcie głównym działaniem jest „Zamknij start”')
    hp.click('[data-f="lv"]'); ok('Iga Telefon' in hp.inner_text('#ptab') and 'Olek' not in hp.inner_text('#ptab'), 'panel: filtr „Z wyjściami”')
    hp.click('[data-f="all"]'); hp.fill('#hq', 'olek'); ok('Olek' in hp.inner_text('#ptab') and 'Iga' not in hp.inner_text('#ptab'), 'panel: wyszukiwanie uczestnika')
    hp.fill('#hq', ''); hp.dispatch_event('#hq', 'input')
    hp.click('tr.row >> text=Olek Wtrakcie'); ok(hp.locator('[data-r="666"]').count() == 1, 'panel: szczegóły uczestnika z ponownym startem')
    hp.check('#hsp'); ok('Pozycja 1' in hp.inner_text('.ana'), 'panel: analiza pytań z zakończonych prób')
    host('code'); hp.wait_for_timeout(9000)
    hp.click('#hroom'); hp.wait_for_selector('#room .rc'); hp.wait_for_function("document.querySelector('#rqr canvas,#rqr img')")
    code = host('state')['code']
    ok(code in hp.inner_text('#room') and 'Iga' not in hp.inner_text('#room'), 'ekran dla sali: kod bez nazwisk, z kodem QR')
    if SHOTS: hp.screenshot(path=os.path.join(SHOTS, 'test_6_rzutnik.png'))
    hp.keyboard.press('Escape'); ok(hp.locator('#room').count() == 0, 'ekran dla sali zamyka Esc')
    pv = host('preview')
    ok(pv['ok'] and len(pv['preview']['qs']) == 15 and all('c' not in q and 'vals' not in q for q in pv['preview']['qs']), 'podgląd: 15 pytań bez kluczy')
    n0 = len(host('state')['list'])
    hp.click('summary'); hp.click('#hpv'); hp.wait_for_selector('.opt')
    ok('nie są zapisywane' in hp.inner_text('#sv'), 'podgląd w widoku uczestnika z informacją, że nic nie jest zapisywane')
    hp.locator('.opt').nth(0).click(); hp.click('#fin'); hp.wait_for_selector('#hand'); hp.click('#hand'); hp.wait_for_selector('#pvb')
    hp.click('#pvb'); hp.wait_for_selector('.stage')
    ok(len(host('state')['list']) == n0, 'podgląd nie zakłada próby, powrót do panelu')
    url0 = hp.url; hp.set_viewport_size({'width': 390, 'height': 844})
    hp.click('summary'); hp.click('#hpv'); hp.wait_for_selector('.opt'); hp.mouse.wheel(0, 3000); hp.wait_for_timeout(200)
    bb = hp.locator('#pvtop').bounding_box()
    ok(bb and 0 <= bb['y'] < 60, 'podgląd na telefonie: przycisk „Wróć do panelu” widoczny u góry po przewinięciu')
    if SHOTS: hp.screenshot(path=os.path.join(SHOTS, 'test_7_podglad_telefon.png'))
    hp.click('#pvtop'); hp.wait_for_selector('.stage')
    ok(hp.url == url0 and '#host' in hp.url, 'powrót z podglądu górnym przyciskiem: ten sam adres panelu')
    hp.click('summary'); hp.click('#hpv'); hp.wait_for_selector('.opt'); hp.go_back(); hp.wait_for_selector('.stage')
    ok(hp.url == url0 and hp.locator('.pvbar').count() == 0, 'gest „wstecz” zamyka podgląd i wraca do panelu')
    hp.set_viewport_size({'width': 1280, 'height': 900})
    ok(cfg().get('paper') is True and 'endMsg' in cfg(), 'konfiguracja: kartka z obliczeniami i komunikat końcowy')
    p2 = b.new_page(viewport={'width': 390, 'height': 844}); p2.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    p2.goto(BASE + '/test/?k=' + code.lower()); p2.wait_for_selector('#cd')
    ok(p2.input_value('#cd') == code and '?k=' not in p2.url, 'kod dostępu z linku wpisany w formularz i usunięty z adresu')
    if SHOTS: hp.screenshot(path=os.path.join(SHOTS, 'test_5_panel.png'), full_page=True)
    ok(not errs, 'brak błędów JavaScript: ' + '; '.join(errs))
    b.close()
print('Wszystkie testy Q Test przeszły.')
