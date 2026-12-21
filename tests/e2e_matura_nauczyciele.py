# Q Matura: konta nauczycieli z dostępem próbnym (oznaczenie, termin, limit 10 uczniów) i zakładka „Nauczyciele”.
# Serwer: bash tests/supabase/uruchom.sh serwer
# Użycie: python3 tests/e2e_matura_nauczyciele.py [http://localhost:8794] [katalog_na_zrzuty]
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
def D(n): return (datetime.date.today() + datetime.timedelta(days=n)).isoformat()

urllib.request.urlopen(BASE + '/__reset').read()
OW = {'type': 'admin', 'pin': '1213'}

# konto nauczyciela od razu z oznaczeniem, terminem, limitem, szkołą i notatką
a = api(dict(OW, op='addTeacher', name='Justyna Próbna', email='j@x.pl', school='LO Gdynia', tag='Próba FB', until=D(40), limit='10', note='komentarz pod postem'))
t = next(x for x in a['teachers'] if x['login'] == a['login'])
ok(t['tag'] == 'Próba FB' and t['until'] == D(40) and t['limit'] == 10 and t['school'] == 'LO Gdynia' and t['note'] == 'komentarz pod postem' and t['del'] == D(70), 'konto nauczyciela z oznaczeniem, terminem, limitem i szkołą')
ok(api(dict(OW, op='addTeacher', name='Zła Wartość', limit='abc'))['ok'] == 0, 'niepoprawny limit przy zakładaniu odrzucony')
TL = {'type': 'admin', 'login': a['login'], 'pin': a['pin']}
L = api(dict(TL, op='load'))
ok(L['ok'] == 1 and L['me']['until'] == D(40) and L['me']['tag'] == 'Próba FB' and L['limit'] == 10, 'nauczyciel zna swój termin, oznaczenie i limit')

# uczniowie dziedziczą oznaczenie i termin; nauczyciel nie przedłuży ucznia poza swój termin
s1 = api(dict(TL, op='add', name='Uczeń Pierwszy'))
u1 = next(x for x in s1['students'] if x['code'] == s1['code'])
ok(u1['tag'] == 'Próba FB' and u1['until'] == D(40), 'uczeń nauczyciela dostaje jego oznaczenie i termin')
s2 = api(dict(TL, op='add', name='Uczeń Drugi', until=D(90), tag='Klasa 3b'))
u2 = next(x for x in s2['students'] if x['code'] == s2['code'])
ok(u2['until'] == D(40) and u2['tag'] == 'Klasa 3b', 'termin ucznia najwyżej do dnia nauczyciela, własne oznaczenie zostaje')
s3 = api(dict(TL, op='add', name='Uczeń Trzeci', until=D(10)))
ok(next(x for x in s3['students'] if x['code'] == s3['code'])['until'] == D(10), 'krótszy termin ucznia zostaje')
r = api(dict(TL, op='set', code=s1['code'], until=''))
ok(next(x for x in r['students'] if x['code'] == s1['code'])['until'] == D(40), 'nauczyciel nie zdejmie terminu ucznia')
# przeniesienie ucznia właściciela do nauczyciela z terminem
w = api(dict(OW, op='add', name='Uczeń Właściciela'))
r = api(dict(OW, op='set', code=w['code'], teacher=a['login']))
uw = next(x for x in r['students'] if x['code'] == w['code'])
ok(uw['until'] == D(40) and uw['tag'] == 'Próba FB', 'przeniesiony uczeń dostaje termin i oznaczenie nauczyciela')

# przedłużenie terminu nauczyciela przedłuża uczniów z jego terminem; krótszy własny zostaje
r = api(dict(OW, op='setTeacher', tlogin=a['login'], until=D(60), tag='Próba FB 2', school='LO Sopot', name='Justyna Próbna-Nowak'))
st = {x['code']: x for x in r['students']}
ok(st[s1['code']]['until'] == D(60) and st[w['code']]['until'] == D(60) and st[s3['code']]['until'] == D(10), 'przedłużenie terminu nauczyciela obejmuje jego uczniów')
ok(st[s1['code']]['tag'] == 'Próba FB 2' and st[s2['code']]['tag'] == 'Klasa 3b', 'zmiana oznaczenia nauczyciela obejmuje uczniów z dawnym oznaczeniem')
t = next(x for x in r['teachers'] if x['login'] == a['login'])
ok(t['name'] == 'Justyna Próbna-Nowak' and t['school'] == 'LO Sopot', 'edycja danych nauczyciela')
ok(api(dict(OW, op='setTeacher', tlogin=a['login'], email='zły'))['ok'] == 0, 'niepoprawny e-mail odrzucony')

# limit 10: jedenasty uczeń odrzucony
for i in range(6): api(dict(TL, op='add', name='Uczeń %d' % (i + 5)))
ok(len(api(dict(TL, op='load'))['students']) == 10, 'dziesięciu uczniów na koncie')
ok(api(dict(TL, op='add', name='Uczeń Jedenasty'))['ok'] == 0, 'jedenasty uczeń ponad limit odrzucony')

# po terminie nauczyciel się nie zaloguje; 31 dni po terminie serwer usuwa konto
b = api(dict(OW, op='addTeacher', name='Tomasz Dawny', tag='Próba FB', until=D(5), limit='10'))
TB = {'type': 'admin', 'login': b['login'], 'pin': b['pin']}
sb = api(dict(TB, op='add', name='Uczeń Dawny'))
api(dict(OW, op='setTeacher', tlogin=b['login'], until=D(-1)))
e = api(dict(TB, op='load'))
ok(e['ok'] == 0 and 'był ważny do' in e['error'] and 'zostaną usunięte' in e['error'], 'nauczyciel po terminie nie loguje się: ' + e.get('error', ''))
ok(api({'type': 'login', 'code': sb['code']})['ok'] == 0, 'jego uczeń po terminie też nie')
ok(next(x for x in api(dict(OW, op='load'))['teachers'] if x['login'] == b['login'])['ended'] == 1, 'właściciel widzi koniec dostępu nauczyciela')
api(dict(OW, op='setTeacher', tlogin=b['login'], until=D(-31)))
n = json.loads(urllib.request.urlopen(BASE + '/__cleanup').read())['n']
L = api(dict(OW, op='load'))
ok(b['login'] not in [x['login'] for x in L['teachers']] and sb['code'] not in [x['code'] for x in L['students']], 'po 30 dniach serwer usuwa konto nauczyciela i jego ucznia')
ok(a['login'] in [x['login'] for x in L['teachers']], 'nauczyciel w terminie zostaje')
N = json.loads(urllib.request.urlopen(BASE + '/__sheet?n=Nauczyciele').read())
row = next(x for x in N if x[0] == a['login'])
ok(N[0][-4:] == ['Oznaczenie', 'Szkoła lub miasto', 'Dostęp do (puste = bez terminu)', 'Limit uczniów (puste = bez limitu)'] and row[-4:] == ['Próba FB 2', 'LO Sopot', D(60), 10], 'raport: kolumny nauczyciela')
c = api(dict(OW, op='addTeacher', name='Ewa Bez Terminu'))

with sync_playwright() as p:
    br = p.chromium.launch()
    pa = br.new_page(viewport={'width': 390, 'height': 900}); pa.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    errs = []; pa.on('pageerror', lambda e: errs.append(str(e)))
    pa.goto(BASE + '/matura/#admin'); pa.wait_for_selector('#pin'); pa.fill('#pin', '1213'); pa.click('#go'); pa.wait_for_timeout(1200)
    pa.evaluate("go('naucz_t')"); pa.wait_for_selector('#tl .ulr')
    tx = pa.inner_text('main')
    ok('Próba FB 2: 1' in tx and 'Zajęte miejsca na kontach z limitem: 10 z 10' in tx, 'podsumowanie: oznaczenia i zajęte miejsca')
    ok(pa.locator('#tl .ulr').count() == 2 and 'Uczniowie 10 / 10' in pa.inner_text('#tl'), 'karty kont z liczbą uczniów i limitem')
    pa.select_option('#ttf', 'Próba FB 2'); pa.wait_for_timeout(150)
    ok(pa.locator('#tl .ulr').count() == 1, 'filtr oznaczenia')
    pa.select_option('#ttf', '*'); pa.select_option('#tsf', 'brak'); pa.wait_for_timeout(150)
    ok(pa.locator('#tl .ulr').count() == 1 and 'Ewa' in pa.inner_text('#tl'), 'filtr „bez logowania”')
    pa.select_option('#tsf', '*'); pa.fill('#tq', 'sopot'); pa.wait_for_timeout(150)
    ok(pa.locator('#tl .ulr').count() == 1 and 'Justyna' in pa.inner_text('#tl'), 'wyszukiwanie po szkole')
    pa.fill('#tq', ''); pa.wait_for_timeout(150)
    if SHOTS: pa.screenshot(path=os.path.join(SHOTS, 'nauczyciele_lista.png'), full_page=True)
    # szczegóły i edycja: przedłużenie terminu
    pa.click('[data-ted="%s"]' % a['login']); pa.wait_for_selector('.tedit')
    if SHOTS: pa.locator('.ulr.tch', has=pa.locator('.tedit')).screenshot(path=os.path.join(SHOTS, 'nauczyciele_edycja.png'))
    pa.fill('.tedit [data-f="until"]', D(70)); pa.once('dialog', lambda d: d.accept()); pa.click('[data-tsv]'); pa.wait_for_timeout(700)
    ok(api({'type': 'login', 'code': s1['code']})['state']['until'] == D(70), 'edycja w panelu przedłuża też uczniów')
    # nowe konto z formularza: wiadomość zawiera limit i termin, formularz pamięta ustawienia
    pa.fill('#tn', 'Marek Nowy'); pa.fill('#ttg', 'Próba FB'); pa.fill('#tdo', D(40)); pa.fill('#tli', '10'); pa.click('#tadd'); pa.wait_for_selector('.modal')
    msg = pa.evaluate("[...document.querySelectorAll('.modal [data-cpy]')].map(b=>b.dataset.cpy).find(x=>x.includes('PIN:'))")
    ok('do 10 uczniów' in msg and 'Dostęp działa do' in msg and 'zostaną usunięte' in msg, 'wiadomość z PIN-em podaje limit i termin')
    pa.click('.modal [data-x]'); pa.wait_for_timeout(200)
    ok(pa.input_value('#ttg') == 'Próba FB' and pa.input_value('#tdo') == D(40) and pa.input_value('#tli') == '10', 'formularz pamięta oznaczenie, termin i limit')
    # przejście do uczniów nauczyciela
    pa.click('[data-tst="%s"]' % a['login']); pa.wait_for_selector('#tgo')
    ok(pa.locator('.ul .ulr').count() == 10 and '10 z 10' in pa.inner_text('main'), 'lista uczniów wybranego nauczyciela z paskiem miejsc')
    if SHOTS: pa.screenshot(path=os.path.join(SHOTS, 'nauczyciele_uczniowie.png'))
    ok(not errs, 'brak błędów JS (właściciel) %s' % errs)
    # panel nauczyciela: informacja o terminie i formularz z jego datą
    pt = br.new_page(viewport={'width': 390, 'height': 900}); pt.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    nm = api(dict(OW, op='load'))['teachers']; mk = next(x for x in nm if x['name'] == 'Marek Nowy')
    pin = api(dict(OW, op='setTeacher', tlogin=mk['login'], newPin=1))['pin']
    pt.goto(BASE + '/matura/#admin'); pt.wait_for_selector('#pin'); pt.fill('#lg', mk['login']); pt.fill('#pin', pin); pt.click('#go'); pt.wait_for_timeout(1200)
    pt.evaluate("go('lista')"); pt.wait_for_selector('#ndo')
    ok('działa do' in pt.inner_text('main') and pt.input_value('#ndo') == D(40) and pt.input_value('#ntg') == 'Próba FB', 'nauczyciel widzi swój termin, a formularz ucznia ma jego datę i oznaczenie')
    if SHOTS: pt.screenshot(path=os.path.join(SHOTS, 'nauczyciele_panel_nauczyciela.png'))
    br.close()
print('Konta nauczycieli z dostępem próbnym: wszystkie testy zaliczone')
