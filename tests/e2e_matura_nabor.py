# Q Matura: publiczny formularz próśb o dostęp próbny (matura/proba/), ochrona przed botami i zakładka „Prośby o dostęp”.
# Serwer: bash tests/supabase/uruchom.sh serwer
# Użycie: python3 tests/e2e_matura_nabor.py [http://localhost:8794] [katalog_na_zrzuty]
import datetime, hashlib, json, os, secrets, sys, time, urllib.request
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
info = lambda: get('/exec?action=nabor')
def pow_(ch, bits):
    n = 0
    while int.from_bytes(hashlib.sha256(f'{ch}:{n}'.encode()).digest()[:4], 'big') >> (32 - bits): n += 1
    return str(n)
def zadanie():
    c = info(); return {'ch': c['ch'], 'pow': pow_(c['ch'], c['bits'])}
def wyslij(name, level='PP', key=None, z=None, **o):
    if z is None: z = zadanie(); time.sleep(3.1)
    return api(dict({'type': 'nabor', 'op': 'wyslij', 'key': key or secrets.token_hex(16), 'name': name, 'level': level}, **z, **o))

get('/__reset')
OW = {'type': 'admin', 'pin': '1213'}
SET = {'on': True, 'do': D(8), 'until': D(40), 'tag': 'Próba FB'}
lista = lambda **o: api(dict(OW, op='nabor', **o))
t = api(dict(OW, op='addTeacher', name='Anna Próbna'))
ok(lista(set=SET)['cfg']['open'] == 1 and info()['open'] == 1, 'właściciel ustawia terminy, formularz otwarty')
ok(api({'type': 'admin', 'login': t['login'], 'pin': t['pin'], 'op': 'nabor'})['ok'] == 0, 'nauczyciel nie widzi próśb')
ok('naborKlucz' not in json.dumps(get('/exec?action=config')) and api({'type': 'admin', 'pin': 'zly', 'op': 'nabor'})['ok'] == 0, 'bez PIN-u nic')

# ochrona przed botami
z = zadanie(); ok(wyslij('Jan Szybki', z=z)['ok'] == 0, 'wysłanie w pierwszych sekundach odrzucone')
time.sleep(3.1)
ok(wyslij('Jan Bezliczenia', z={'ch': z['ch'], 'pow': 'x'})['ok'] == 0, 'bez rozwiązania zadania odrzucone')
ok(wyslij('Jan Bezliczenia', z={})['ok'] == 0, 'bez zadania odrzucone')
f = z['ch'].split('.'); f[0] = format(int(time.time()) - 60, 'x'); ch = '.'.join(f)
ok(wyslij('Jan Podrobiony', z={'ch': ch, 'pow': pow_(ch, 15)})['ok'] == 0, 'podrobione zadanie odrzucone')
ok(wyslij('Jan Automat', z=z, www='http://spam')['ok'] == 0, 'wypełnione pole-pułapka odrzucone')
ok(all(wyslij(n, z=z)['ok'] == 0 for n in ('Jan', 'http://spam.pl kup teraz', 'Jan 123', '<b>Jan</b> Nowak', '')), 'nieprawidłowe imię i nazwisko odrzucone')
ok(wyslij('Jan Nowak', level='XX', z=z)['ok'] == 0, 'bez poziomu odrzucone')
ok(wyslij('Jan Nowak', key='krotki', z=z)['ok'] == 0, 'zbyt krótki klucz odrzucony')
k1 = secrets.token_hex(16); r = wyslij('Łucja  Żółć-Kowalska', 'PR', k1, z)
ok(r['ok'] == 1 and r['st'] == 'czeka' and 'code' not in r and r['name'] == 'Łucja Żółć-Kowalska', 'poprawna prośba czeka, bez kodu')
ok(wyslij('Inna Osoba', z=z)['ok'] == 0, 'to samo zadanie nie działa drugi raz')
ok(wyslij('Łucja Żółć-Kowalska', 'PR', k1, z)['ok'] == 1 and len(lista()['list']) == 1, 'ponowione wysłanie nie dubluje prośby')

# decyzje
stan = lambda k: api({'type': 'nabor', 'op': 'stan', 'key': k})
i1 = lista()['list'][0]['id']; ok(k1 not in json.dumps(lista()), 'panel nie dostaje klucza ucznia')
ok(api(dict(OW, op='load'))['nabn'] == 1, 'Pulpit zna liczbę czekających próśb')
y = lista(yes=1, ids=[i1]); u = next(x for x in y['students'] if x['code'] == y['codes'][0])
ok((u['level'], u['tag'], u['until'], u['teacher']) == ('PR', 'Próba FB', D(40), ''), 'konto z poziomem, oznaczeniem i terminem')
ok(lista(yes=1, ids=[i1])['codes'] == [] and lista(no=1, ids=[i1])['list'][0]['st'] == 'przyjeta', 'drugie zatwierdzenie i odrzucenie po czasie nic nie zmieniają')
ok(lista()['list'][0]['got'] == '', 'kod jeszcze nieodebrany')
s = stan(k1); ok(s['code'] == y['codes'][0] and s['until'] == D(40) and lista()['list'][0]['got'], 'uczeń widzi kod, panel wie, że został odebrany')
ok(api({'type': 'login', 'code': s['code']})['ok'] == 1 and lista()['list'][0]['in'] == 1, 'logowanie kodem, panel widzi, że uczeń korzysta')
ok(stan(secrets.token_hex(16)).get('none') == 1, 'cudzy klucz nic nie pokazuje')
api({'type': 'nabor', 'op': 'wycofaj', 'key': k1}); ok(stan(k1)['ok'] == 1, 'przyjętej prośby nie da się wycofać')
k2 = secrets.token_hex(16); wyslij('łucja żółć-kowalska', key=k2)
ok(lista()['list'][0]['acc'] == s['code'], 'panel ostrzega, że jest już uczeń o tym nazwisku')
api({'type': 'nabor', 'op': 'wycofaj', 'key': k2}); ok(stan(k2)['ok'] == 0 and len(lista()['list']) == 1, 'uczeń wycofuje czekającą prośbę')
ok(api(dict(OW, op='exportStudent', code=s['code']))['request']['poziom'] == 'PR', 'eksport danych ucznia zawiera prośbę')
api(dict(OW, op='delStudent', code=s['code'], confirm=s['code'])); ok(lista()['list'] == [], 'prośba znika razem z kontem')

# terminy
ok(lista(set=dict(SET, until=D(-1)))['ok'] == 0 and lista(set=dict(SET, do=D(50)))['ok'] == 0, 'sprzeczne terminy odrzucone')
z = zadanie(); time.sleep(3.1); lista(set=dict(SET, do=D(-1)))
ok(info()['open'] == 0 and 'ch' not in info() and wyslij('Jan Spóźniony', z=z).get('closed') == 1, 'po terminie formularz zamknięty także na serwerze')
lista(set=dict(SET, on=False)); ok(info()['open'] == 0, 'wyłączony formularz zamknięty'); lista(set=SET)

with sync_playwright() as p:
    br = p.chromium.launch(); errs = []
    def page(url, w=390, h=844, **k):
        pg = br.new_context(viewport={'width': w, 'height': h}, **k).new_page(); pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto(BASE + url); return pg
    shot = lambda pg, n, **k: SHOTS and pg.screenshot(path=os.path.join(SHOTS, n), **k)
    def wypelnij(pg, n, lv):
        pg.wait_for_selector('#im'); pg.fill('#im', n); pg.check('[value=%s]' % lv)
    pg = page('/matura/proba/'); pg.wait_for_selector('#im'); shot(pg, 'formularz.png', full_page=True)
    ok(pg.evaluate('document.documentElement.scrollWidth') <= 390, 'telefon: bez przewijania w bok')
    pg.click('#ws'); ok('imię i nazwisko' in pg.inner_text('#er'), 'puste pole: komunikat')
    pg.fill('#im', 'Ola Formularzowa'); pg.click('#ws'); ok('poziom' in pg.inner_text('#er'), 'brak poziomu: komunikat')
    pg.check('[value=PR]'); pg.route('**/exec', lambda rt: rt.abort()); pg.click('#ws'); pg.wait_for_selector('#er:not([hidden])')
    ok('Brak połączenia' in pg.inner_text('#er') and pg.input_value('#im') == 'Ola Formularzowa', 'brak sieci: dane zostają'); pg.unroute('**/exec')
    pg.click('#ws'); pg.wait_for_selector('#cl'); shot(pg, 'wyslana.png', full_page=True)
    ok('Prośba wysłana' in pg.inner_text('main') and '#' in pg.url, 'prośba wysłana, link z kluczem')
    link = pg.url[len(BASE):]; pg.goto(BASE + '/matura/proba/'); pg.wait_for_selector('#cl'); ok('czeka na zatwierdzenie' in pg.inner_text('main'), 'ta sama przeglądarka pamięta prośbę')
    pn = page('/matura/proba/', color_scheme='dark'); wypelnij(pn, 'Jan Ciemny', 'PP'); shot(pn, 'formularz_noc.png', full_page=True)
    pn.evaluate("info().then(c=>{WORK=Promise.resolve({ch:c.ch+'x',pow:'0'})})"); pn.wait_for_timeout(500); pn.click('#ws'); pn.wait_for_selector('#cl', timeout=20000)
    ok(True, 'nieaktualne zadanie: strona sama pobiera nowe i wysyła')
    pb = page('/matura/proba/'); wypelnij(pb, 'Ewa Zbędna', 'PP'); pb.click('#ws'); pb.wait_for_selector('#cl')
    # właściciel
    pa = page('/matura/#admin', 1280, 900); pa.fill('#pin', '1213'); pa.click('#go'); pa.wait_for_selector('#nabw'); ok('3 prośby' in pa.inner_text('#nabw'), 'Pulpit: karta o prośbach')
    shot(pa, 'pulpit.png'); pa.click('#nabw button'); pa.wait_for_selector('[data-nc]'); ok(pa.locator('.ulr b').first.inner_text() == 'Ola Formularzowa', 'najdłużej czekająca na górze'); shot(pa, 'panel.png', full_page=True)
    pa.locator('.ulr', has_text='Ewa Zbędna').locator('[data-nn]').click(); pa.wait_for_function("document.querySelectorAll('[data-nc]').length===2")
    pa.check('#nball'); pa.once('dialog', lambda d: d.accept()); pa.click('#nbyes'); pa.wait_for_function("document.querySelector('main,#main,body').innerText.includes('Zatwierdzono: 2')")
    pb.reload(); pb.wait_for_selector('#wy'); ok('nie została przyjęta' in pb.inner_text('main'), 'odrzucona prośba: komunikat')
    pa.click('[data-nf="nieodebrany"]'); ok(pa.locator('[data-nk]').count() == 2, 'filtr kodów nieodebranych'); shot(pa, 'panel_zatwierdzone.png', full_page=True)
    pa.locator('[data-nk]').first.click(); pa.wait_for_selector('.modal'); ok('Kod i link logowania' in pa.inner_text('.modal'), 'okno z kodem i wiadomością'); pa.click('.modal [data-x]')
    pg.evaluate('check()'); pg.wait_for_selector('.kod'); shot(pg, 'kod.png', full_page=True)
    pg2 = page(link); pg2.wait_for_selector('.kod'); ok(pg2.inner_text('.kod') == pg.inner_text('.kod'), 'zapisany link działa w innej przeglądarce')
    pg.click('a.btn'); pg.wait_for_selector('#go'); pg.click('#go'); pg.wait_for_function('S&&S.name'); ok('Ola' in pg.evaluate('S.name'), 'przejście z formularza do aplikacji i logowanie')
    pm = page('/matura/#admin'); pm.fill('#pin', '1213'); pm.click('#go'); pm.wait_for_selector('#nav #mb'); pm.wait_for_selector('.pul'); pm.evaluate("NBF='*';go('nabor')"); pm.wait_for_selector('.ulr'); shot(pm, 'panel_telefon.png', full_page=True)
    ok(pm.evaluate('document.documentElement.scrollWidth') <= 390, 'panel na telefonie: bez przewijania w bok')
    lista(set=dict(SET, on=False)); pz = page('/matura/proba/'); pz.wait_for_selector('h1'); ok('zamknięte' in pz.inner_text('h1'), 'zamknięty formularz: komunikat'); shot(pz, 'zamkniety.png')
    ok(not errs, 'brak błędów JS %s' % errs); br.close()
lista(set=SET)

# limit na adres (30 na godzinę) i okres przechowywania
n = 0; Z = [zadanie() for _ in range(32)]; time.sleep(3.1)
for i, z in enumerate(Z): n += wyslij('Test Limitu' + 'abcdefghijklmnopqrstuvwxyz'[i % 26], z=z)['ok']
ok(0 < n < 30 and wyslij('Kolejna Osoba')['ok'] == 0, 'limit próśb z jednego adresu (%d przyjętych po wcześniejszych)' % n)
get('/__nabor?n=29'); get('/__cleanup'); a = len(lista()['list']); get('/__nabor?n=2'); get('/__cleanup'); L = lista()['list']
ok(a > len(L) and {o['st'] for o in L} == {'przyjeta'}, 'prośby bez dostępu znikają po 30 dniach')
print('Prośby o dostęp: wszystkie testy zaliczone')
