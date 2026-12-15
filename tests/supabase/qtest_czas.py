# Q Test: czas na cały test ustawiony w minutach (pole „Czas na cały test (min; puste = suma czasów pytań)” w Sterowaniu
# albo panel → Więcej → „Czas na cały test…”). Puste pole: suma czasów wylosowanych pytań. Trwające próby zachowują swój czas.
# Użycie: bash tests/supabase/uruchom.sh qtest  (albo: python3 tests/supabase/qtest_czas.py http://localhost:8795)
import json, sys, urllib.request

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8795'
PIN = '1213'
LIMIT = 'Czas na cały test (min; puste = suma czasów pytań)'

def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def cfg(): return json.loads(urllib.request.urlopen(BASE + '/exec?action=config').read())
def host(cmd, **k): o = {'type': 'host', 'pin': PIN, 'cmd': cmd}; o.update(k); return api(o)
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

urllib.request.urlopen(BASE + '/__reset').read()
SUM = cfg()['time']
ok(SUM > 0 and SUM != 4500, 'bez ustawienia czas testu to suma czasów pytań (%d s)' % SUM)

h = host('limit', min=75)
ok(h['ok'] and h['sum']['time'] == 4500 and h['sum']['limit'] == 75 and h['sum']['qtime'] == SUM, 'panel: czas na cały test 75 min')
ok(cfg()['time'] == 4500, 'telefon widzi 75 min na cały test')
host('open', min=30)
r = api({'type': 'start', 'alb': 'CZAS001', 'name': 'Ala Czasowa', 'tok': 'tokczas0001'})
ok(r['ok'] and r['run']['total'] == 4500 and 4490 <= r['run']['left'] <= 4500, 'próba dostaje 75 minut (%s s zostało)' % r['run']['left'])
pv = host('preview')
ok(pv['ok'] and pv['preview']['total'] == 4500, 'podgląd testu ma ten sam czas')

for bad in (0.2, 601, 'abc'):
    h = host('limit', min=bad)
    ok(h['ok'] and h['sum']['time'] == SUM and h['sum']['limit'] == 0, 'wartość spoza 1–600 (%r) przywraca sumę czasów pytań' % (bad,))
host('limit', min=75); h = host('limit', min=0)
ok(h['sum']['time'] == SUM and cfg()['time'] == SUM, 'puste pole (0) przywraca sumę czasów pytań')
r = api({'type': 'start', 'alb': 'CZAS001', 'name': 'Ala Czasowa', 'tok': 'tokczas0001'})
ok(r['ok'] and r['run']['total'] == 4500, 'trwająca próba zachowuje swoje 75 minut')

host('limit', min=90)
rep = api({'type': 'report', 'token': 'test-qtest-token-0123456789abcdef0123'})
ok(str(rep['panel'].get(LIMIT)) == '90', 'raport odsyła ustawienie z panelu do karty Sterowanie')
host('limit', min=0)
print('Czas na cały test: wszystkie sprawdzenia przeszły.')
