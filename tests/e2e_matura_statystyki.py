# Q Matura: zbieranie danych do statystyk (wejścia, serie, czytanie rozwiązań, wzory, wybrana odpowiedź) i panele właściciela.
# Serwer: bash tests/supabase/uruchom.sh serwer
# Użycie: python3 tests/e2e_matura_statystyki.py [http://localhost:8794] [katalog_na_zrzuty]
import datetime, json, os, sys, time, urllib.request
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
stats = lambda dni=0: api(dict(OW, op='stats', dni=dni))['stats']
HERE = os.path.dirname(__file__)
kat = json.load(open(os.path.join(HERE, '..', 'matura', 'data', 'katalog.json'), encoding='utf8'))
T = [dict(zip(kat['kol'], r)) for r in kat['zadania']]; BY = {t['id']: t for t in T}
ark = json.load(open(os.path.join(HERE, '..', 'matura', 'data', 'arkusze', 'PP-2026-05.json'), encoding='utf8'))
W = [t for t in ark['tasks'] if t['typ'] == 'wybor' and t.get('bledy')][:4]          # zadania zamknięte z diagnozami
TW = next(t for t in T if t.get('blizniak_od') and BY[t['blizniak_od']]['poziom'] == 'PP')   # bliźniak i jego oryginał
PR = next(t for t in T if t['poziom'] == 'PR' and not t.get('blizniak_od') and t.get('latwosc_cke') is not None)

# --- dane: 6 uczniów, trudne zadanie W[0] (5 z 6 bez punktu), łatwe W[1] ---
K = [api(dict(OW, op='add', name='Uczeń %d' % i, level='PR' if i > 3 else 'PP', tag='Próba FB' if i % 2 else ''))['code'] for i in range(6)]
now = int(time.time() * 1000); D = 864e5; dz = lambda ts: datetime.datetime.fromtimestamp(ts / 1000).strftime('%Y-%m-%d')
def att(i, u, id, p, pkt=1, dni=1, **x):
    ts = now - dni * D; return dict({'k': 'attempt', 'uid': 'a%d_%s' % (i, u), 'id': id, 'p': p, 'pkt': pkt, 'ts': ts, 'd': dz(ts), 'dt': 60 + 10 * i}, **x)
zle = next(k for k in W[0]['bledy'])
for i, k in enumerate(K):
    L = [att(i, 1, W[0]['id'], int(i == 5), diag=None if i == 5 else W[0]['bledy'][zle], o=W[0]['poprawna'] if i == 5 else zle, c=3), att(i, 2, W[1]['id'], 1, c=3)]
    if i < 5: L.append(att(i, 3, W[0]['id'], 1, dni=0.5))                              # druga próba nie zmienia oceny trudności
    if i < 2: L.append(att(i, 4, TW['id'], 0, TW['pkt']))
    if i == 2: L.append(att(i, 4, TW['blizniak_od'], 0, BY[TW['blizniak_od']]['pkt']))
    if i > 3: L.append(att(i, 5, PR['id'], 0, PR['pkt'], h=1))
    L.append(att(i, 6, W[2]['id'], 0, dni=40))
    if i == 0: L += [{'k': 'feel', 'uid': 'f0', 'id': W[0]['id'], 'f': 'talk', 'r': ['start'], 'p': 0, 'pkt': 1}, {'k': 'skip', 'uid': 's0', 'id': W[3]['id'], 'typ': 'wybor'}]
    api({'type': 'sync', 'code': k, 'items': L})

# --- serwer: nowe zdarzenia i sprawdzanie danych ---
r = api({'type': 'sync', 'code': K[0], 'items': [
    {'k': 'sesja', 'uid': 'x1', 't': 'dobrane', 'n': 5, 'z': 5, 'got': 3, 'max': 5, 's': 600, 'w': 'k'}, {'k': 'sesja', 'uid': 'x2', 't': 'nieznana', 'n': 5},
    {'k': 'rozw', 'uid': 'x3', 'id': W[0]['id'], 's': 99999, 'src': 'zadanie'}, {'k': 'rozw', 'uid': 'x4', 'id': 'zły', 's': 5}, {'k': 'wzor', 'uid': 'x5', 'id': W[0]['id']},
    att(0, 7, W[3]['id'], 0, o='Jan Kowalski'), att(0, 8, W[2]['id'], 0, o='-3; 1/2')]})
ok(r['saved'] == 5, 'serwer przyjmuje serię, czytanie rozwiązania i wzory, a nieznany rodzaj serii i złe zadanie odrzuca')
s = stats(); z = {(a[0], a[1]): a for a in s['zad']}; me = [i for i, u in enumerate(s['u']) if u[1:3] == ['PP', '']]
i0 = next(a[0] for a in s['ses'])
ok(s['ses'] == [[i0, 'dobrane', 5, 5, 600, 'k']] and s['rozw'] == [[i0, W[0]['id'], 1, 1800, 0]] and s['wzor'] == [[i0, W[0]['id'], 1]], 'statystyki: seria, czytanie (najwyżej 30 minut), wzory')
ok(z[(i0, W[3]['id'])][10] == '' and z[(i0, W[0]['id'])][10] == zle, 'odpowiedź ze słowami nie jest zapisywana, litera tak')
ok(z[(i0, W[0]['id'])][2:4] == [2, 0], 'zestawienie: dwie próby, wynik z pierwszej')
flat = json.dumps(s, ensure_ascii=False)
ok(not any(k in flat for k in K) and 'Uczeń' not in flat, 'statystyki nie zawierają kodów ani imion')
s7 = stats(7)
ok(not any(a[1] == W[2]['id'] and a[0] != i0 for a in s7['zad']) and any(a[1] == W[2]['id'] and a[0] != i0 for a in s['zad']) and len(s7['akt']) == len(s['akt']), 'okres zawęża zadania, a aktywność do trendów zostaje w całości')
w0 = sum(a[7] for a in s['akt']); api({'type': 'login', 'code': K[1]}); api({'type': 'login', 'code': K[1]})
ok(sum(a[7] for a in stats()['akt']) == w0 + 1, 'dwa logowania w ciągu 30 minut to jedno wejście')
urllib.request.urlopen(BASE + '/__przerwa').read(); api({'type': 'login', 'code': K[1]})
ok(sum(a[7] for a in stats()['akt']) == w0 + 2, 'logowanie po przerwie to następne wejście')
ex = api(dict(OW, op='exportStudent', code=K[1]))['events']
ok(sum(e['rodzaj'] == 'wejscie' for e in ex) == 2, 'eksport danych ucznia obejmuje wejścia')

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}); pg.set_default_timeout(12000); err = []
    pg.on('pageerror', lambda e: err.append(str(e))); pg.on('dialog', lambda d: d.accept())
    pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    # --- uczeń: aplikacja sama wysyła serię, czytanie, wzory i odpowiedź ---
    kod = K[2].replace('-', '')
    pg.goto(BASE + '/matura/?k=' + kod); pg.wait_for_selector('#code'); pg.click('#go'); pg.wait_for_selector('[data-q="1"]'); pg.evaluate("celebrate=()=>{}")
    ids = [W[3]['id'], W[1]['id']]
    pg.evaluate("ids=>{S.settings.inter=false;S.settings.conf=false;session(ids.map(i=>byId[i]),'Dobrane dla Ciebie')}", ids); pg.wait_for_selector('#tc button.o')
    pg.click('#wzb'); pg.wait_for_timeout(200); pg.evaluate("document.querySelectorAll('.modal,.sheet').forEach(e=>e.remove())")
    bad = next(k for k in W[3]['opcje'] if k != W[3]['poprawna'])
    pg.click('#tc button.o[data-k="%s"]' % bad); pg.wait_for_selector('#rozw'); pg.click('#rozw > summary'); pg.wait_for_timeout(3300); pg.click('#nx')
    pg.wait_for_selector('#tc button.o'); pg.click('#tc button.o[data-k="%s"]' % W[1]['poprawna']); pg.wait_for_selector('#nx'); pg.click('#nx'); pg.wait_for_selector('#hm')
    pg.wait_for_function("queue().length===0", timeout=15000)
    ev = api(dict(OW, op='exportStudent', code=K[2]))['events']; g = lambda r: [e for e in ev if e['rodzaj'] == r]
    ok(g('sesja')[-1]['dane'] | {'s': 0} == {'t': 'dobrane', 'n': 2, 'z': 2, 'got': 1, 'max': 2, 's': 0, 'w': 'k'}, 'uczeń: ukończona seria w dzienniku')
    ok(len(g('rozw')) == 1 and g('rozw')[0]['zadanie'] == W[3]['id'] and 3 <= g('rozw')[0]['dane']['s'] <= 8, 'uczeń: czas czytania rozwiązania')
    ok([e['zadanie'] for e in g('wzor')] == [W[3]['id']] and g('attempt')[-2]['dane'].get('o') == bad, 'uczeń: wzory przy zadaniu i wybrana odpowiedź')
    pg.evaluate("ids=>session(ids.map(i=>byId[i]),'Szybka sesja')", ids); pg.wait_for_selector('#tc button.o'); pg.click('#tc button.o[data-k="%s"]' % bad); pg.wait_for_selector('#nx')
    pg.reload(); pg.wait_for_selector('[data-q="1"]'); pg.wait_for_function("queue().length===0", timeout=15000)
    se = [e['dane'] for e in api(dict(OW, op='exportStudent', code=K[2]))['events'] if e['rodzaj'] == 'sesja'][-1]
    ok(se['t'] == 'szybka' and se['w'] == 'z' and se['z'] == 1, 'seria przerwana zamknięciem aplikacji trafia do dziennika jako porzucona')

    # --- właściciel: panele ---
    pg.evaluate("localStorage.setItem('qm_pin','1213')"); pg.goto('about:blank'); pg.goto(BASE + '/matura/#admin'); pg.wait_for_selector('#mb'); pg.wait_for_function("ROSTER&&TASKS.length"); pg.evaluate("go('stat')"); pg.wait_for_selector('#stf')
    main = lambda: pg.inner_text('main')
    def tab(t):
        pg.click('[data-st="%s"]' % t); pg.wait_for_timeout(150)
        ok(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"), 'panel „%s” mieści się na telefonie' % t)
        if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'stat_%s.png' % t), full_page=True)
    tab('prz'); ok('6 z ' in main() and 'poprzednio 0' in main() and 'Najwięcej uczniów miało trudność' in main() and '5 z 6' in main(), 'Przegląd: uczniowie, porównanie z poprzednim okresem, najważniejsze wnioski')
    tab('web'); first = pg.inner_text('.stz')
    ok('Trudność miało 5 z 6 uczniów' in first and '83%' in first and '1 chce omówić' in first and 'Najczęstszy błąd (5 uczniów)' in first, 'Na webinar: na górze zadanie, które sprawiło trudność największej liczbie uczniów')
    fam = pg.evaluate("STF.webL.find(x=>x.id===%s)" % json.dumps(TW['blizniak_od']) + "&&{n:STF.webL.find(x=>x.id===%s).n,w:STF.webL.find(x=>x.id===%s).w.size}" % ((json.dumps(TW['blizniak_od']),) * 2))
    ok(fam == {'n': 3, 'w': 2}, 'zadanie i jego bliźniak liczą się razem')
    ok(not pg.evaluate("STF.webL.some(x=>x.n<3)"), 'zadania rozwiązywane przez mniej niż trzech uczniów są domyślnie ukryte')
    pg.check('#sta'); pg.wait_for_timeout(100); pg.select_option('#stlvl', 'PR'); pg.wait_for_timeout(200)
    ok(pg.evaluate("STF.webL.length===1&&STF.webL[0].id===%s" % json.dumps(PR['id'])), 'filtr poziomu zadań: tylko rozszerzony')
    pg.select_option('#stlvl', ''); pg.wait_for_timeout(150); pg.uncheck('#sta'); pg.wait_for_timeout(100)
    pg.click('.stz [data-web]'); ok('Wybrane zadania: 1' in pg.inner_text('#stw'), 'wybór zadania na webinar')
    pg.click('.stz [data-zad]'); pg.wait_for_selector('.modal #stx'); ok('Rozwiązanie' in pg.inner_text('.modal'), 'podgląd zadania z rozwiązaniem'); pg.click('#stx')
    tab('umi'); ok('Działy' in main() and 'Najsłabsze umiejętności' in main() and pg.locator('.stbt u').count() > 0, 'Umiejętności: wynik na tle maturzystów')
    tab('ble'); ok('Najczęstsze błędy' in main() and 'Nie wiem, jak zacząć' in main() and '„na pewno”' in main(), 'Błędy: diagnozy, powody zgłoszeń, pewność')
    tab('akt'); ok('Od konta do regularnej pracy' in main() and 'Dobrane dla Ciebie' in main() and pg.locator('.stk td').count() == 28, 'Aktywność: lejek, serie, pory pracy')
    tab('mat'); ok('Czytanie rozwiązań' in main() and 'Sięganie po wzory' in main(), 'Materiały: rozwiązania, wzory, animacje')
    tab('gru'); tab('ank')
    pg.click('[data-st="prz"]'); pg.select_option('#stg', 'Próba FB'); pg.wait_for_timeout(200); ok('3 z 3' in main(), 'filtr oznaczenia zawęża uczniów')
    pg.select_option('#stdni', '0'); pg.wait_for_function("ST.dni===0&&document.querySelector('#stp').children.length>0"); ok('Cały okres' in main(), 'zmiana okresu pobiera dane ponownie')
    ok(not err, 'bez błędów w konsoli %s' % err)
    if SHOTS:
        pg.evaluate("setTheme('nokturn');adminTheme=()=>'nokturn';stDraw()"); pg.click('[data-st="akt"]'); pg.screenshot(path=os.path.join(SHOTS, 'stat_noc.png'), full_page=True)
    b.close()
print('\nStatystyki Q Matury: wszystko działa.')
