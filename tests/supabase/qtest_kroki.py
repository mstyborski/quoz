# Q Test: zadania z krokami (rodzaj „Liczba – kroki”) i odpowiedzi z π.
# Kroki są zatwierdzane po kolei i nie można ich zmienić; telefon zna treść tylko kroków zatwierdzonych i bieżącego,
# a tekst „Po zatwierdzeniu” dostaje z serwera dopiero po zatwierdzeniu kroku. Punkty liczy serwer za każdy krok osobno.
# Użycie: bash tests/supabase/uruchom.sh qtest  (serwer z FIX=tests/qtest_kroki_fixture.json na porcie 8793)
#         python3 tests/supabase/qtest_kroki.py http://localhost:8793 [katalog_na_zrzuty]
import json, sys, urllib.request

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8793'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else ''
PIN = '1213'

def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def host(cmd, **k): o = {'type': 'host', 'pin': PIN, 'cmd': cmd}; o.update(k); return api(o)
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

urllib.request.urlopen(BASE + '/__reset').read()
host('open', min=30)
TOK = 'tokkroki0001'
r = api({'type': 'start', 'alb': 'KR001', 'name': 'Jan Krokowy', 'tok': TOK})
ok(r['ok'] and 'run' in r, 'start testu z krokami')
att, q0 = r['att'], r['run']['qs'][0]
ok(q0['kind'] == 'step' and q0['n'] == 3 and len(q0['labels']) == 1 and q0['after'] == [], 'telefon zna tylko treść pierwszego kroku')
ok('5/6' not in json.dumps(r) and '0.8333' not in json.dumps(r), 'wartości poprawne nie trafiają do telefonu')

s = api({'type': 'save', 'att': att, 'tok': TOK, 'items': [{'i': 0, 'ans': ['3', '5/6', '1']}]})
ok(s['ok'] and api({'type': 'resume', 'att': att, 'tok': TOK})['run']['ans'][0] is None, 'zwykły zapis nie wpisuje kroków')
e = api({'type': 'step', 'att': att, 'tok': TOK, 'i': 0, 'k': 1, 'v': '5/6'})
ok(not e['ok'] and e['error'] == 'step', 'krok (b) przed (a) jest odrzucany')
e = api({'type': 'step', 'att': att, 'tok': TOK, 'i': 0, 'k': 0, 'v': 'trzy'})
ok(not e['ok'] and e['error'] == 'num', 'wpis, który nie jest liczbą, nie zostaje zatwierdzony')
a = api({'type': 'step', 'att': att, 'tok': TOK, 'i': 0, 'k': 0, 'v': '3'})
ok(a['ok'] and a['ans'] == ['3'] and len(a['q']['labels']) == 2 and a['q']['after'][0].startswith('Wartość z (a): $3$; jest'),
   'po zatwierdzeniu (a): tekst „Po zatwierdzeniu” (ze średnikiem) i treść kroku (b)')
again = api({'type': 'step', 'att': att, 'tok': TOK, 'i': 0, 'k': 0, 'v': '3'})
ok(again['ok'] and again['ans'] == ['3'], 'powtórzone żądanie (zerwane połączenie) niczego nie psuje')
ch = api({'type': 'step', 'att': att, 'tok': TOK, 'i': 0, 'k': 0, 'v': '4'})
ok(not ch['ok'] and ch['ans'] == ['3'], 'zatwierdzonego kroku nie można zmienić')
b = api({'type': 'step', 'att': att, 'tok': TOK, 'i': 0, 'k': 1, 'v': '0,8'})
ok(b['ok'] and b['ans'] == ['3', '0,8'] and len(b['q']['labels']) == 3 and b['q']['after'][1] == '', 'krok (b) zatwierdzony (błędna wartość)')
rs = api({'type': 'resume', 'att': att, 'tok': TOK})['run']
ok(rs['ans'][0] == ['3', '0,8'] and len(rs['qs'][0]['labels']) == 3, 'wznowienie zachowuje zatwierdzone kroki')
api({'type': 'save', 'att': att, 'tok': TOK, 'items': [{'i': 1, 'ans': ['π/2']}, {'i': 2, 'ans': 0}]})
f = api({'type': 'save', 'att': att, 'tok': TOK, 'items': [], 'finish': 1})
ok(f['ok'] and f['fin']['pts'] == 4 and f['fin']['max'] == 6,
   'punkty: (a) 1, (b) 0, (c) bez odpowiedzi 0, π/2 przyjęte (1), forma zupełna (2) – razem 4 z 6')
late = api({'type': 'step', 'att': att, 'tok': TOK, 'i': 0, 'k': 2, 'v': '1'})
ok(late['ok'] and late.get('fin'), 'po zakończeniu kroku nie da się już zatwierdzić')

rep = api({'type': 'report', 'token': 'test-qtest-token-0123456789abcdef0123'})
row = next(x for x in rep['sheets']['Odpowiedzi'][1:] if x[3] == 'KR001' and x[5] == 1)
ok(row[8] == 'a) 3 [1] ; b) 0,8 [0] ; c) (brak) [0]' and row[9] == 1, 'raport: odpowiedź i punkty za każdy krok')

pv = host('preview')['preview']['qs'][0]
ok(len(pv['labels']) == 3 and len(pv['after']) == 3, 'podgląd prowadzącego zna wszystkie kroki i teksty')

# Odczyt liczb z π: te same wartości na serwerze (przez punktację) i w telefonie (sprawdza część z przeglądarką).
for v, good in [('pi/2', 1), ('π/2', 1), ('1/2π', 1), ('0,5pi', 1), ('1.5708', 1), ('1,57', 1), ('3,1416/2', 1), ('(1/2)*pi', 1), ('pi', 0), ('2/pi', 0)]:
    host('reset', alb='KR002')
    t2 = api({'type': 'start', 'alb': 'KR002', 'name': 'Ala Pi', 'tok': 'tokpi' + str(abs(hash(v)))[:8]})
    api({'type': 'save', 'att': t2['att'], 'tok': 'tokpi' + str(abs(hash(v)))[:8], 'items': [{'i': 1, 'ans': [v]}], 'finish': 1})
    p = next(a for a in host('state')['list'] if a['alb'] == 'KR002')
    ok(p['got'][1] == good, f'„{v}” jako π/2: {"tak" if good else "nie"}')

# Interfejs uczestnika: krok po kroku, potwierdzenie, blokada, tekst po zatwierdzeniu, przycisk π.
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={'width': 390, 'height': 844})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '/test/')
    pg.wait_for_selector('#alb')
    pg.fill('#alb', 'KR003'); pg.fill('#nm', 'Ewa Krokowa'); pg.check('#ag')
    pg.click('#go')
    pg.wait_for_selector('#sf')
    ok(pg.locator('.st').count() == 1 and 'Podaj' in pg.inner_text('.st.snow'), 'UI: widać tylko krok (a)')
    pg.fill('#sf', 'x'); pg.click('#sok')
    ok('Nie rozpoznano' in pg.inner_text('.st.snow'), 'UI: wpis bez liczby nie przechodzi do potwierdzenia')
    pg.fill('#sf', '3'); pg.click('#sok')
    ok(pg.is_visible('#syes') and 'nie będzie można' in pg.inner_text('.scf'), 'UI: potwierdzenie przed zatwierdzeniem')
    if SHOTS: pg.screenshot(path=SHOTS + '/kroki-1-potwierdzenie.png', full_page=True)
    pg.click('#syes')
    pg.wait_for_selector('.st.sdone')
    ok(pg.locator('.st').count() == 2 and 'po zatwierdzeniu' in pg.inner_text('.st.sdone').lower() and pg.locator('.st.sdone input').count() == 0,
       'UI: (a) zablokowane, z tekstem po zatwierdzeniu; pojawia się (b)')
    pg.fill('#sf', '5/'); pg.click('#spi')
    ok(pg.input_value('#sf') == '5/π' and 'π' in pg.inner_text('#sr'), 'UI: przycisk π wstawia znak, odczyt pokazuje wielokrotność π')
    pg.fill('#sf', '5/6'); pg.click('#sok'); pg.click('#syes')
    pg.wait_for_function("document.querySelectorAll('.st.sdone').length==2")
    pg.click('[data-g="1"]')
    pg.fill('#f0', '1/2π')
    ok('0,5·π' in pg.inner_text('#r0'), 'UI: zwykłe pole liczbowe odczytuje π')
    pg.click('[data-g="0"]')
    if SHOTS: pg.screenshot(path=SHOTS + '/kroki-2-po-zatwierdzeniu.png', full_page=True)
    pg.click('#fin')
    ok('niezatwierdzonymi krokami: 1' in pg.inner_text('#rinfo'), 'UI: przegląd wskazuje zadanie z niezatwierdzonym krokiem')
    pg.reload(); pg.wait_for_selector('.st.sdone')
    ok(pg.locator('.st.sdone').count() == 2, 'UI: po odświeżeniu strony kroki zostają zablokowane')
    ok(not errs, 'UI: bez błędów JavaScript')
    br.close()
print('Zadania z krokami: wszystkie sprawdzenia przeszły.')
