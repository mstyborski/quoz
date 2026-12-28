# Q Matura: treści arkuszy wydaje tylko serwer – uczniowi z czynnym dostępem i prowadzącemu; pakiety, pamięć urządzenia, wylogowanie.
# Serwer testowy nie udostępnia plików matura/data/arkusze/, tak jak strony po ich usunięciu z publicznych adresów.
# Serwer: bash tests/supabase/uruchom.sh serwer
# Użycie: python3 tests/e2e_matura_ochrona.py [http://localhost:8794]
import datetime, json, os, sys, urllib.error, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8794'
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'matura', 'data')

def get(p): return urllib.request.urlopen(BASE + p).read()
def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

get('/__reset')
OW = {'type': 'admin', 'pin': '1213'}
PLIKI = json.load(open(os.path.join(DATA, 'katalog.json'), encoding='utf8'))['pliki']
plik = lambda i: json.load(open(os.path.join(DATA, 'arkusze', i + '.json'), encoding='utf8'))
def odmowa(o, msg):
    r = api(o); ok(r['ok'] == 0 and 'ark' not in r, msg + ': ' + r.get('error', '')); return r

# serwer: kto dostaje treść
pp = api(dict(OW, op='add', name='Ola Podstawowa', level='PP'))['code']
pr = api(dict(OW, op='add', name='Jan Rozszerzony', level='PR'))['code']
for i, h in PLIKI.items():
    r = api({'type': 'arkusz', 'id': i, 'code': pr})
    if not (r['ok'] and r['h'] == h and r['ark'] == plik(i)): raise AssertionError('arkusz ' + i + ' różni się od pliku')
ok(True, f'uczeń z dostępem dostaje wszystkie arkusze ({len(PLIKI)}), zgodne z plikami')
ok(api({'type': 'arkusz', 'id': 'PR-2025-05', 'code': pp})['ok'] == 1, 'dotychczasowy uczeń PP zachowuje zadania „Zmierz się z poziomem rozszerzonym”')
ok(odmowa({'type': 'arkusz', 'id': 'PP-2025-05'}, 'bez kodu')['odm'] == 1, 'odmowa jest oznaczona, więc strona nie szuka innego źródła')
odmowa({'type': 'arkusz', 'id': 'PP-2025-05', 'code': 'ZZZ-999'}, 'nieznany kod')
odmowa({'type': 'arkusz', 'id': 'PP-2025-05', 'code': 'XYZ-789'}, 'wyłączony uczeń')
odmowa(dict(OW, op='arkusz', id='PP-2025-05', pin='0000'), 'błędny PIN')
odmowa({'type': 'admin', 'op': 'arkusz', 'id': 'PP-2025-05'}, 'panel bez PIN-u')
for z in ['../PP-2025-05', "PP-2025-05' or '1'='1", 'PP-1900-01', None]: odmowa({'type': 'arkusz', 'id': z, 'code': pr}, 'nazwa spoza bazy %r' % z)
ok(api(dict(OW, op='arkusz', id='PR-2025-05'))['ok'] == 1, 'właściciel dostaje arkusz na PIN')
t = api(dict(OW, op='addTeacher', name='Anna Nowak'))
ok(api({'type': 'admin', 'op': 'arkusz', 'id': 'PR-2025-05', 'login': t['login'], 'pin': t['pin']})['ok'] == 1, 'nauczyciel dostaje arkusz na swój PIN')
wczoraj = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
u3 = api(dict(OW, op='add', name='Ewa Próbna', level='PP', until=datetime.date.today().isoformat()))['code']
ok(api({'type': 'arkusz', 'id': 'PP-2025-05', 'code': u3})['ok'] == 1, 'dostęp próbny: ostatni dzień działa w całości')
api(dict(OW, op='set', code=u3, until=wczoraj)); odmowa({'type': 'arkusz', 'id': 'PP-2025-05', 'code': u3}, 'dostęp próbny po terminie')

# pakiet: PP bez rozszerzenia, PR obejmuje oba poziomy
get(f'/__pakiet?kod={pp}&p=PP')
ok(api({'type': 'arkusz', 'id': 'PP-2025-05', 'code': pp})['ok'] == 1, 'pakiet PP: arkusz podstawowy')
odmowa({'type': 'arkusz', 'id': 'PR-2025-05', 'code': pp}, 'pakiet PP: arkusz rozszerzony')
get(f'/__pakiet?kod={pr}&p=PR')
ok(all(api({'type': 'arkusz', 'id': i, 'code': pr})['ok'] for i in ['PP-2025-05', 'PR-2025-05']), 'pakiet PR: oba poziomy')

try: get('/matura/data/arkusze/PP-2025-05.json'); jest = True
except urllib.error.HTTPError: jest = False
ok(not jest, 'publicznego pliku arkusza nie ma')

with sync_playwright() as p:
    b = p.chromium.launch(); cx = b.new_context(viewport={'width': 390, 'height': 844}); pg = cx.new_page()
    pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    prosby = []; pg.on('request', lambda q: prosby.append(q.post_data) if q.url.endswith('/exec') and '"arkusz"' in (q.post_data or '') else None)
    def loguj(kod): pg.goto(BASE + '/matura/?k=' + kod.replace('-', '')); pg.wait_for_selector('#code'); pg.click('#go'); pg.wait_for_selector('[data-q="1"]')
    zad = "session(TASKS.filter(t=>t.arkusz==='PP-2025-05').slice(0,2),'Arkusz')"
    ile = "caches.open('qm-arkusze').then(c=>c.keys()).then(k=>k.length)"
    loguj(pp); pg.evaluate("go('cwicz')")
    ok(pg.locator('#prc').count() == 0, 'pakiet PP: bez karty z zadaniem rozszerzonym')
    pg.evaluate(zad); pg.wait_for_selector('#tc')
    ok(len(prosby) == 1 and pg.evaluate("byId['PP-2025-05-1'].opowiesc.length>50"), 'zadanie z serwera, razem z opowieścią')
    ok(pp.replace('-', '') not in ''.join(pg.evaluate("performance.getEntriesByType('resource').map(r=>r.name)")), 'kod ucznia nie trafia do adresów')
    pg.wait_for_function(ile + '.then(n=>n===1)')
    pg.goto(BASE + '/matura/'); pg.wait_for_selector('[data-q="1"]'); pg.evaluate(zad); pg.wait_for_selector('#tc')
    ok(len(prosby) == 1, 'drugie otwarcie: arkusz z pamięci urządzenia, bez pobierania')
    # brak połączenia i nowsza wersja w katalogu: starsza zapamiętana treść zamiast błędu
    pg.goto(BASE + '/matura/'); pg.wait_for_selector('[data-q="1"]'); pg.route('**/exec', lambda rt: rt.abort())
    pg.evaluate("KAT.pliki['PP-2025-05']='nowsza'"); pg.evaluate(zad); pg.wait_for_selector('#tc')
    ok(True, 'bez połączenia działa zapamiętany arkusz')
    pg.unroute('**/exec')
    pg.evaluate("session(TASKS.filter(t=>t.arkusz==='PR-2025-05').slice(0,1),'Arkusz')"); pg.wait_for_selector('text=należy do pakietu')
    ok(True, 'odmowa serwera z wyjaśnieniem dla ucznia')
    pg.evaluate('logout()'); pg.wait_for_function(ile + '.then(n=>n===0)')
    ok(True, 'wylogowanie kasuje zapamiętane arkusze')
    # serwer sprzed wdrożenia: strona korzysta z plików, dopóki są publiczne
    def stary(rt):
        d = json.loads(rt.request.post_data or '{}')
        rt.fulfill(json={'ok': 0, 'error': 'unknown type'}) if d.get('type') == 'arkusz' else rt.continue_()
    pg.route('**/exec', stary); pg.route('**/data/arkusze/*.json*', lambda rt: rt.fulfill(json=plik(rt.request.url.split('/')[-1].split('.json')[0])))
    loguj(pr); pg.evaluate(zad); pg.wait_for_selector('#tc')
    ok(True, 'okres przejściowy: starszy serwer i publiczny plik')
    # próba przed przełączeniem: „?serwer” omija plik i pamięć urządzenia
    pg.goto(BASE + '/matura/?serwer'); pg.wait_for_selector('[data-q="1"]'); pg.evaluate(zad); pg.wait_for_selector('text=Nie udało się wczytać zadań')
    ok(True, 'adres z „?serwer”: bez serwera widać błąd mimo publicznego pliku')
    pg.unroute('**/exec'); n = len(prosby); pg.click('#rt'); pg.wait_for_selector('#tc'); ok(len(prosby) == n + 1, 'adres z „?serwer”: zadanie z serwera')
    pg.unroute('**/data/arkusze/*.json*'); pg.evaluate('logout()'); pg.wait_for_function(ile + '.then(n=>n===0)')
    # podgląd ucznia: z PIN-em panelu działa, bez niego nie
    pg.evaluate("localStorage.clear()"); pg.goto('about:blank'); pg.goto(BASE + '/matura/#podglad'); pg.wait_for_selector('#pvbar'); pg.evaluate(zad)
    pg.wait_for_selector('text=Nie udało się wczytać zadań'); ok(True, 'podgląd bez PIN-u nie pokazuje zadań')
    pg.evaluate("localStorage.setItem('qm_pin','1213')"); pg.goto('about:blank'); pg.goto(BASE + '/matura/#podglad'); pg.wait_for_selector('#pvbar')
    pg.evaluate(zad); pg.wait_for_selector('#tc'); ok(True, 'podgląd z panelu prowadzącego działa')
    # generator kartki do nagrań korzysta z PIN-u panelu
    pg.goto(BASE + '/matura/mowione/pisz.html'); pg.fill('#zadId', 'PP-2025-05-15'); pg.on('dialog', lambda d: d.accept()); pg.click('#wczytaj')
    pg.wait_for_selector('text=Wczytano zadanie PP-2025-05-15'); ok(True, 'kartka do nagrań wczytuje zadanie na PIN')
    b.close()
print('Ochrona treści: wszystko w porządku.')
