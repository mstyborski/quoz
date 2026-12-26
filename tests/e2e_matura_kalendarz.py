# Q Matura: kalendarz właściciela z linią czasu (przeszłość, teraz, plany).
# Serwer: bash tests/supabase/uruchom.sh serwer
# Użycie: python3 tests/e2e_matura_kalendarz.py [http://localhost:8794] [katalog_na_zrzuty] [plik_ze_zdarzeniami]
import datetime, json, sys, tempfile, urllib.request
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
K = lambda **o: api(dict({'type': 'admin', 'pin': '1213', 'op': 'kalendarz'}, **o))
t = api({'type': 'admin', 'pin': '1213', 'op': 'addTeacher', 'name': 'Anna Próbna'})
ok(api({'type': 'admin', 'login': t['login'], 'pin': t['pin'], 'op': 'kalendarz'})['ok'] == 0, 'nauczyciel nie ma dostępu do kalendarza')
for o in K()['list']:   # /__reset nie rusza kalendarza, bo jego historia pochodzi z migracji
    if o['tytul'].startswith(('Post próbny', 'Post z', 'Trwający okres', 'Nowe spotkanie', 'Zmienione spotkanie')): K(**{'del': o['id']})
A = K()['list']
ok(any(o['tytul'] == 'Pierwsza wersja Q Matury' and o['data'] == '2026-12-01' and o['wazne'] for o in A), 'historia Q Matury jest w bazie po migracji')
z = {'data': D(3), 'tytul': 'Test', 'kat': 'post'}
ok(all(K(set=dict(z, **x))['ok'] == 0 for x in ({'data': '2027-02-30'}, {'data': ''}, {'koniec': D(2)}, {'tytul': ' '}, {'kat': 'inne'}, {'link': 'javascript:alert(1)'})), 'serwer odrzuca błędne wpisy')
ok(K(wczytaj=[dict(z, klucz='t-1'), dict(z, klucz='t-2', tytul='')])['ok'] == 0 and len(K()['list']) == len(A), 'plik z błędem nie zmienia kalendarza')
P = [dict(z, klucz='t-1', stan='propozycja', tytul='Post próbny', godz='18:00'), dict(z, klucz='t-2', data=D(-2), tytul='Post z <b>przedwczoraj</b>'), dict(z, klucz='t-3', data=D(-1), koniec=D(5), tytul='Trwający okres', kat='dostep')]
K(wczytaj=P)
ok(len(K(wczytaj=P)['list']) == len(A) + 3, 'ponowne wczytanie pliku nie powiela zdarzeń')

with sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    def panel(w, h, theme=None):
        pg = b.new_context(viewport={'width': w, 'height': h}, locale='pl-PL').new_page()
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('dialog', lambda d: d.accept())
        pg.goto(BASE + '/matura/#admin'); pg.fill('#pin', '1213'); pg.click('#go'); pg.wait_for_function("ROSTER&&TASKS.length")
        if theme: pg.evaluate("t=>ls('adminTheme',t)", theme)
        pg.evaluate("go('kal')"); pg.wait_for_selector('#klnow'); return pg
    pg = panel(390, 844)
    ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"), 'telefon: strona mieści się na szerokość')
    ok('Trwający okres' in pg.inner_text('#klnow'), 'trwające zdarzenie jest w części „Teraz”')
    ok(pg.evaluate("""()=>{const y=t=>[...document.querySelectorAll('.kll>li')].findIndex(e=>e.textContent.includes(t)),n=y('Teraz:');return y('przedwczoraj')<n&&n<y('Post próbny')&&y('Post próbny')<y('Wyniki matury poprawkowej')}"""), 'kolejność: przeszłość, teraz, przyszłość')
    ok(pg.locator('.kll b b').count() == 0, 'znaczniki HTML w nazwie są tekstem')
    ok(pg.evaluate("""()=>{const p=document.getElementById('klpas').getBoundingClientRect(),n=document.querySelector('.kln').getBoundingClientRect();return n.x>p.x&&n.x<p.right}"""), 'pas otwiera się na dzisiejszym dniu')
    e = pg.locator('li[data-kid]', has_text='Post próbny'); ok('(propozycja)' in e.inner_text(), 'propozycja jest oznaczona')
    e.get_by_text('Zatwierdź termin').click(); pg.wait_for_selector('.fb.g'); ok('(propozycja)' not in pg.locator('li[data-kid]', has_text='Post próbny').inner_text(), 'termin można zatwierdzić')
    e = pg.locator('li[data-kid]', has_text='przedwczoraj'); ok('do potwierdzenia' in e.inner_text(), 'miniony plan czeka na potwierdzenie')
    e.get_by_text('Potwierdź').click(); pg.wait_for_function("![...document.querySelectorAll('li[data-kid]')].find(e=>e.textContent.includes('przedwczoraj')).textContent.includes('do potwierdzenia')"); ok(True, 'miniony plan można potwierdzić')
    pg.click('#klnew'); pg.fill('[name=tytul]', 'Nowe spotkanie'); pg.fill('[name=data]', D(10)); pg.fill('[name=godz]', '09:05'); pg.select_option('[name=kat]', 'webinar'); pg.check('[name=wazne]'); pg.click('.klf .btn:not(.sec)')
    e = pg.locator('li.waz[data-kid]', has_text='Nowe spotkanie'); e.wait_for(); ok('9:05' in e.inner_text(), 'dodawanie zdarzenia')
    e.get_by_text('Zmień').click(); ok(pg.input_value('[name=godz]') == '09:05', 'formularz pamięta godzinę'); pg.fill('[name=tytul]', 'Zmienione spotkanie'); pg.click('.klf .btn:not(.sec)')
    e = pg.locator('li[data-kid]', has_text='Zmienione spotkanie'); e.wait_for(); ok(pg.locator('.sheet').count() == 0, 'zmiana zdarzenia')
    pg.click('[data-kf=webinar]'); ok(pg.locator('li[data-kid]').count() == 1, 'filtr rodzaju')
    e.get_by_text('Zmień').click(); pg.click('[data-del]'); pg.wait_for_function("!document.querySelector('.sheet')"); ok(not any('spotkanie' in o['tytul'] for o in K()['list']), 'usuwanie zdarzenia')
    pg.click('[data-kf=""]'); pg.check('#klw'); ok(pg.locator('li[data-kid]:not(.waz)').count() == 0, 'filtr kroków przełomowych'); pg.uncheck('#klw')
    # dotknięcie punktu na pasie otwiera starsze zdarzenia i pokazuje właściwe
    pg.evaluate("document.getElementById('klpas').scrollLeft=0"); c = pg.locator('.klw circle').first.bounding_box(); pg.mouse.click(c['x'] + c['width'] / 2, c['y'] + c['height'] / 2)
    ok('Początek QUOZ' in pg.inner_text('.fl'), 'punkt na pasie prowadzi do zdarzenia')
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f: json.dump({'zdarzenia': [dict(P[0], tytul='Post z pliku')]}, f)
    pg.click('#klimp'); pg.set_input_files('.klf input', f.name); pg.click('.klf .btn:not(.sec)'); pg.locator('li[data-kid]', has_text='Post z pliku').wait_for(); ok(pg.get_by_text('Post próbny').count() == 0, 'plik wczytany w panelu poprawia istniejący wpis')
    if SHOTS:
        for o in K()['list']:
            if o['kat'] in ('post', 'dostep') and (o['tytul'].startswith('Post z') or o['tytul'] == 'Trwający okres'): K(**{'del': o['id']})
        if len(sys.argv) > 3: r = K(wczytaj=json.load(open(sys.argv[3]))['zdarzenia']); ok(r['ok'] == 1, 'plik z planami: %s' % r.get('error', r.get('n')))
        for n, a in (('telefon', (390, 844)), ('komputer', (1200, 900)), ('nokturn', (390, 844, 'nokturn'))):
            q = panel(*a); q.wait_for_timeout(300); q.screenshot(path='%s/kalendarz_%s.png' % (SHOTS, n), full_page=n != 'telefon'); q.evaluate("document.getElementById('klnow').scrollIntoView({block:'center'})")
            if n == 'telefon': q.wait_for_timeout(200); q.screenshot(path=SHOTS + '/kalendarz_telefon_teraz.png'); q.click('#klnew'); q.wait_for_timeout(400); q.screenshot(path=SHOTS + '/kalendarz_formularz.png')
    ok(not errs, 'bez błędów w konsoli: %s' % errs)
print('Kalendarz: wszystkie testy zaliczone')
