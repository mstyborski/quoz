# Q Test: zakończenie testu za uczestnika w panelu prowadzącego (polecenie „finish”), gdy uczestnik wyszedł bez „Zakończ test”.
# Zapisane odpowiedzi są oceniane jak po zakończeniu w telefonie, a telefon po powrocie widzi ekran końca z informacją o panelu.
# Użycie: bash tests/supabase/uruchom.sh qtest  (albo: python3 tests/supabase/qtest_zakoncz.py http://localhost:8795)
import json, sys, urllib.request

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8795'
PIN = '1213'

def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def host(cmd, **k): o = {'type': 'host', 'pin': PIN, 'cmd': cmd}; o.update(k); return api(o)
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)
def find(h, alb): return next(a for a in h['list'] if a['alb'] == alb)

urllib.request.urlopen(BASE + '/__reset').read()
host('open', min=30)
TOK = 'tokkoniec001'
r = api({'type': 'start', 'alb': 'KON001', 'name': 'Ola Kończąca', 'tok': TOK})
ok(r['ok'] and 'run' in r, 'uczestnik rozpoczyna test')
att = r['att']
s = api({'type': 'save', 'att': att, 'tok': TOK, 'items': [{'i': 0, 'ans': 0}]})
ok(s['ok'] and s['saved'] == 1, 'jedna odpowiedź zapisana')
api({'type': 'start', 'alb': 'KON002', 'name': 'Ewa Druga', 'tok': 'tokkoniec002'})

h = host('finish', id=att)
a = find(h, 'KON001')
ok(h['ok'] and a['state'] == 'done' and a['why'] == 'prowadzacy' and a['i'] == 1, 'panel kończy próbę, zapisana odpowiedź zostaje')
ok(a['got'][0] is not None and all(g is not None for g in a['got']), 'próba jest oceniona (punkty za każdą pozycję)')
ok(find(h, 'KON002')['state'] == 'run', 'pozostali uczestnicy piszą dalej')

s = api({'type': 'save', 'att': att, 'tok': TOK, 'items': [{'i': 1, 'ans': 0}]})
ok(s['ok'] and s['saved'] == 0 and s['fin']['host'] == 1, 'telefon nie zmieni już odpowiedzi i dostaje ekran końca')
rs = api({'type': 'resume', 'att': att, 'tok': TOK})
ok(rs['ok'] and rs['fin']['host'] == 1 and rs['fin']['answered'] == 1, 'wznowienie pokazuje koniec testu')
r2 = api({'type': 'start', 'alb': 'KON001', 'name': 'Ola Kończąca', 'tok': 'innytelefon01'})
ok(not r2['ok'] and r2['error'] == 'done', 'ponowny start bez zgody prowadzącego jest zablokowany')

h2 = host('finish', id=att)
ok(h2['ok'] and find(h2, 'KON001')['pts'] == a['pts'], 'powtórne polecenie nie zmienia zakończonej próby')
ok(host('finish', id='nieistnieje')['ok'], 'nieznana próba: panel tylko się odświeża')
bad = api({'type': 'host', 'pin': '0000', 'cmd': 'finish', 'id': find(h, 'KON002')['id']})
ok(not bad['ok'] and bad['error'] == 'pin', 'bez PIN-u nie da się zakończyć cudzej próby')

rep = api({'type': 'report', 'token': 'test-qtest-token-0123456789abcdef0123'})
row = next(x for x in rep['sheets']['Próby'][1:] if x[2] == 'KON001')
ok(row[-1] == 'przez prowadzącego', 'raport w arkuszu: zakończony „przez prowadzącego”')
print('Zakończenie testu za uczestnika: wszystkie sprawdzenia przeszły.')
