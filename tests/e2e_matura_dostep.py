# Q Matura: oznaczenie ucznia (np. „Próba FB”) i termin dostępu (np. dostęp próbny do 31 stycznia).
# Serwer: bash tests/supabase/uruchom.sh serwer
# Użycie: python3 tests/e2e_matura_dostep.py [http://localhost:8794] [katalog_na_zrzuty]
import datetime, json, os, sys, urllib.request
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
dzis = datetime.date.today()
wczoraj, jutro = (dzis - datetime.timedelta(days=1)).isoformat(), (dzis + datetime.timedelta(days=30)).isoformat()

# serwer: dodanie z oznaczeniem i terminem, logowanie do ostatniego dnia włącznie, potem odmowa
a = api(dict(OW, op='add', name='Ola Próbna', level='PR', tag='  Próba   FB ', until=jutro))
u = next(x for x in a['students'] if x['code'] == a['code'])
ok(u['tag'] == 'Próba FB' and u['until'] == jutro and not u['ended'] and u['del'] == (dzis + datetime.timedelta(days=60)).isoformat(), 'dodanie ucznia z oznaczeniem i terminem dostępu')
La = api({'type': 'login', 'code': a['code']})
ok(La['ok'] == 1 and La['state']['until'] == jutro and La['state']['del'] == (dzis + datetime.timedelta(days=60)).isoformat(), 'logowanie przed końcem dostępu; uczeń zna termin i datę usunięcia')
b2 = api(dict(OW, op='add', name='Igor Próbny', tag='Próba FB', until=dzis.isoformat()))
ok(api({'type': 'login', 'code': b2['code']})['ok'] == 1, 'ostatni dzień dostępu działa w całości')
r = api(dict(OW, op='set', code=b2['code'], until=wczoraj))
ok(next(x for x in r['students'] if x['code'] == b2['code'])['ended'] == 1, 'po terminie lista uczniów pokazuje koniec dostępu')
L = api({'type': 'login', 'code': b2['code']})
ok(L['ok'] == 0 and 'był ważny do' in L['error'] and 'zostaną usunięte' in L['error'] and 'napisz do prowadzącego' in L['error'], 'po terminie serwer odmawia logowania: ' + L.get('error', ''))
S = api({'type': 'sync', 'code': b2['code'], 'items': []})
ok(S['ok'] == 0, 'po terminie serwer nie przyjmuje wyników')
api(dict(OW, op='set', code=b2['code'], until=''))
ok(api({'type': 'login', 'code': b2['code']})['ok'] == 1, 'puste pole daty przywraca dostęp bez terminu')
api(dict(OW, op='set', code=b2['code'], until=wczoraj))
zw = api(dict(OW, op='add', name='Zenon Zwykły'))
ok(next(x for x in zw['students'] if x['code'] == zw['code'])['tag'] == '' and api({'type': 'login', 'code': zw['code']})['ok'] == 1, 'uczeń bez oznaczenia i terminu jak dotąd')
d30, d31 = (dzis - datetime.timedelta(days=30)).isoformat(), (dzis - datetime.timedelta(days=31)).isoformat()
c30 = api(dict(OW, op='add', name='Ewa Trzydzieści', until=d30))['code']
c31 = api(dict(OW, op='add', name='Adam Trzydzieści Jeden', until=d31))['code']
ok(api({'type': 'sync', 'code': a['code'], 'items': [{'k': 'attempt', 'uid': 'x1', 'id': 'PP-2024-12-1', 'p': 1, 'pkt': 1}]})['ok'] == 1, 'wynik ucznia z dostępem w terminie')
n = json.loads(urllib.request.urlopen(BASE + '/__cleanup').read())['n']
kody = [x['code'] for x in api(dict(OW, op='load'))['students']]
ok(n == 1 and c31 not in kody and c30 in kody and a['code'] in kody and b2['code'] in kody, 'serwer usuwa ucznia 31 dni po końcu dostępu, 30. dzień jeszcze nie')
api(dict(OW, op='delStudent', code=c30, confirm=c30))
U = json.loads(urllib.request.urlopen(BASE + '/__sheet?n=Uczniowie').read())
ok(U[0][-2:] == ['Oznaczenie', 'Dostęp do (puste = bez terminu)'] and next(x for x in U if x[0] == a['code'])[-2:] == ['Próba FB', jutro], 'raport: kolumny „Oznaczenie” i „Dostęp do”')

with sync_playwright() as p:
    br = p.chromium.launch()
    # uczeń po terminie widzi zrozumiały komunikat
    pg = br.new_page(viewport={'width': 360, 'height': 800}); pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    pg.goto(BASE + '/matura/?k=' + b2['code'].replace('-', '')); pg.wait_for_selector('#code'); pg.click('#go'); pg.wait_for_timeout(1200)
    ok('był ważny do' in pg.inner_text('body') and 'zostaną usunięte' in pg.inner_text('body'), 'uczeń po terminie widzi komunikat o końcu dostępu i dacie usunięcia')
    ok('30 dni po jego zakończeniu' in pg.inner_text('body'), 'ekran logowania uprzedza o usuwaniu danych przy dostępie czasowym')
    p3 = br.new_page(viewport={'width': 360, 'height': 800}); p3.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    p3.goto(BASE + '/matura/?k=' + a['code'].replace('-', '')); p3.wait_for_selector('#code'); p3.click('#go'); p3.wait_for_selector('#dostep')
    ok('Twój dostęp trwa do' in p3.inner_text('#dostep') and 'zostaną usunięte' in p3.inner_text('#dostep'), 'Start: karta powitalna podaje termin dostępu i datę usunięcia')
    if SHOTS: p3.locator('.hero').first.screenshot(path=os.path.join(SHOTS, 'dostep_start.png'))
    zw_p = br.new_page(); zw_p.goto(BASE + '/matura/?k=' + zw['code'].replace('-', '')); zw_p.wait_for_selector('#code'); zw_p.click('#go'); zw_p.wait_for_selector('.hero')
    ok(zw_p.locator('#dostep').count() == 0, 'uczeń bez terminu nie widzi tej informacji')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'dostep_koniec.png'))
    # panel: oznaczenie na liście, filtr, formularz, karta „Dane ucznia”
    pa = br.new_page(viewport={'width': 390, 'height': 900}); pa.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    errs = []; pa.on('pageerror', lambda e: errs.append(str(e)))
    pa.goto(BASE + '/matura/#admin'); pa.wait_for_selector('#pin'); pa.fill('#pin', '1213'); pa.click('#go'); pa.wait_for_timeout(1200)
    pa.evaluate("go('lista')"); pa.wait_for_selector('#gf')
    tx = pa.inner_text('main')
    ok(pa.locator('.utag').count() == 2 and 'dostęp zakończony' in tx and 'dostęp do' in tx, 'lista: oznaczenie i termin przy uczniach')
    pa.select_option('#gf', 'Próba FB'); pa.wait_for_timeout(200)
    ok(pa.locator('.ulr').count() == 2, 'filtr „Oznaczenie: Próba FB” pokazuje tylko uczestników próby')
    ok(pa.locator('.ulr .unr').all_inner_texts() == ['1.', '2.'], 'po zawężeniu listy numery liczą się od 1')
    if SHOTS: pa.screenshot(path=os.path.join(SHOTS, 'dostep_lista.png'), full_page=True)
    pa.select_option('#gf', ''); pa.wait_for_timeout(200)
    ok(pa.locator('.utag').count() == 0 and 'Zenon' in pa.inner_text('.ul') and 'Ola Próbna' not in pa.inner_text('.ul'), 'filtr „bez oznaczenia”')
    pa.select_option('#gf', '*'); pa.wait_for_timeout(200)
    # dodanie kolejnej osoby: oznaczenie i termin zostają w formularzu
    pa.fill('#nn', 'Ala Trzecia'); pa.fill('#ntg', 'Próba FB'); pa.fill('#ndo', jutro); pa.click('#add'); pa.wait_for_selector('.modal')
    msg = pa.evaluate("[...document.querySelectorAll('.modal [data-cpy]')].map(b=>b.dataset.cpy).find(x=>x.includes('Twój kod'))")
    ok('Dostęp działa do' in msg and 'zostaną usunięte' in msg, 'wiadomość z kodem podaje termin dostępu')
    pa.click('.modal [data-x]'); pa.wait_for_timeout(200)
    ok(pa.input_value('#ntg') == 'Próba FB' and pa.input_value('#ndo') == jutro, 'formularz pamięta oznaczenie i termin')
    st = api(dict(OW, op='load'))['students']
    ok(sum(1 for x in st if x['tag'] == 'Próba FB' and x['until'] == jutro) == 2, 'trzecia osoba dodana z oznaczeniem i terminem')
    # karta „Dane ucznia”: przedłużenie dostępu
    pa.click('[data-c="%s"]' % b2['code']); pa.wait_for_selector('#utg')
    ok(pa.input_value('#utg') == 'Próba FB' and pa.input_value('#udo') == wczoraj and 'zakończył się' in pa.inner_text('#utgm'), 'Dane ucznia: oznaczenie i koniec dostępu')
    pa.fill('#udo', jutro); pa.click('#utgs'); pa.wait_for_timeout(600)
    ok('działa do' in pa.inner_text('#utgm') and api({'type': 'login', 'code': b2['code']})['ok'] == 1, 'przedłużenie dostępu w karcie „Dane ucznia”')
    if SHOTS: pa.locator('#dane').screenshot(path=os.path.join(SHOTS, 'dostep_dane.png'))
    ok(not errs, 'brak błędów JS %s' % errs)
    br.close()
print('Oznaczenie i termin dostępu: wszystkie testy zaliczone')
