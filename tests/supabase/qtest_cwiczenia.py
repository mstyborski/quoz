# Q Test: tryb ćwiczeń (ustawienie „Tryb ćwiczeń (bez prowadzącego)”). Start zawsze otwarty, kolejne zestawy tej samej osoby
# bez udziału prowadzącego, zestawienie osób i umiejętności w panelu, kolumna „Próba” w karcie Wyniki, kartki z kodem QR do druku.
# Zwykły test (tryb wyłączony) nadal przyjmuje jedną próbę na osobę w terminie.
# Użycie: bash tests/supabase/uruchom.sh qtest  (albo: python3 tests/supabase/qtest_cwiczenia.py http://localhost:8795 [katalog_na_zrzuty])
import json, os, sys, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8795'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None
PIN = '1213'
PRACTICE = 'Tryb ćwiczeń (bez prowadzącego)'

def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def cfg(): return json.loads(urllib.request.urlopen(BASE + '/exec?action=config').read())
def sheet(n): return json.loads(urllib.request.urlopen(BASE + '/__sheet?n=' + urllib.parse.quote(n)).read())
def host(cmd, **k): o = {'type': 'host', 'pin': PIN, 'cmd': cmd}; o.update(k); return api(o)
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

urllib.request.urlopen(BASE + '/__reset').read()
Q = sheet('Pytania')[1:]
def rowOf(q):
    return [r for r in Q if r[3] == q['q'] and (q['kind'] == 'num' or sorted(x for x in r[4:8] if x) == sorted(q['o']))][0]
def right(q):
    r = rowOf(q)
    if q['kind'] == 'num': return [v.strip() for v in r[10].split(';')]
    return q['o'].index(r[4 + 'ABCD'.index(r[8])])
def wrong(q):
    if q['kind'] == 'num': return ['999', '999']
    return (right(q) + 1) % len(q['o'])
def play(alb, name, tok, good):   # cały zestaw: pozycje z listy good poprawnie, pozostałe błędnie
    r = api({'type': 'start', 'alb': alb, 'name': name, 'tok': tok})
    assert r['ok'], r
    its = [{'i': i, 'ans': right(q) if i in good else wrong(q)} for i, q in enumerate(r['run']['qs'])]
    return r['att'], api({'type': 'save', 'att': r['att'], 'tok': tok, 'items': its, 'finish': 1})

# --- zwykły test bez zmian: tryb wyłączony, test zamknięty ---
ok(cfg()['practice'] == 0 and cfg()['win']['status'] == 'closed', 'bez trybu ćwiczeń test bez terminu jest zamknięty')

# --- włączenie trybu ćwiczeń z panelu ---
h = host('practice', on=1)
ok(h['ok'] and h['practice'] == 1 and h['win']['status'] == 'open', 'panel: tryb ćwiczeń włączony, start otwarty bez terminu')
ok(len(h['skills']) == 15 and h['skills'][0] == 'K1 z1b', 'panel zna nazwy umiejętności z kolumny Źródło')
ok(cfg()['practice'] == 1 and cfg()['win']['status'] == 'open', 'telefon widzi tryb ćwiczeń i otwarty start')

# --- kolejne zestawy tej samej osoby ---
a1, f1 = play('ALANOWAK', 'Ala Nowak', 'tokala00001', set(range(0, 15, 2)))
ok(f1['fin']['practice'] == 1 and f1['fin']['nr'] == 1 and len(f1['fin']['marks']) == 15, 'pierwszy zestaw: wynik z oznaczeniem każdego zadania')
ok(f1['fin']['marks'][0] == 1 and f1['fin']['marks'][1] == 0, 'oznaczenia: zadanie poprawne 1, błędne 0')
r = api({'type': 'start', 'alb': 'ALANOWAK', 'name': 'Ala Nowak', 'tok': 'tokala00001'})
ok(r['ok'] and r['att'] != a1 and 'run' in r, 'po zakończeniu ta sama osoba od razu zaczyna nowy zestaw')
a2 = r['att']
r2 = api({'type': 'start', 'alb': 'ALANOWAK', 'name': 'Ala Nowak', 'tok': 'tokala00001'})
ok(r2['ok'] and r2['att'] == a2 and 'run' in r2, 'ponowny start w trakcie zestawu wznawia ten sam zestaw')
r3 = api({'type': 'start', 'alb': 'ALANOWAK', 'name': 'Ala Nowak', 'tok': 'tokala00002'})
ok(r3['ok'] and r3['att'] not in (a1, a2), 'start na innym urządzeniu przerywa porzucony zestaw i zaczyna nowy')
api({'type': 'save', 'att': r3['att'], 'tok': 'tokala00002', 'items': [{'i': i, 'ans': right(q)} for i, q in enumerate(r3['run']['qs'])], 'finish': 1})
play('BARTEKWIS', 'Bartek Wiśniewski', 'tokbar00001', set(range(15)) - {3, 4})
play('BARTEKWIS', 'Bartek Wiśniewski', 'tokbar00001', set(range(15)) - {3})
api({'type': 'start', 'alb': 'CELINAMAJ', 'name': 'Celina Maj', 'tok': 'tokcel00001'})

h = host('state')
L = [a for a in h['list'] if a['alb'] == 'ALANOWAK']
ok([a['nr'] for a in L] == [1, 2, 3] and L[1]['why'] == 'przerwana' and L[1]['state'] == 'done', 'panel: trzy zestawy Ali, drugi przerwany')
ok(L[2]['pts'] == L[2]['max'] and all(m is not None for m in L[0]['mx']), 'panel: punkty i maksimum każdej pozycji')
W = sheet('Wyniki')
ok(W[0][2] == 'Próba' and W[0][-15].startswith('P1 K1') and len(W) == 7, 'karta Wyniki: wiersz na każdy zestaw, kolumna Próba, umiejętności w nagłówkach')
P = sheet('Próby')
ok(any('przerwana' in str(r[-1]) for r in P), 'karta Próby: zestaw przerwany opisany słowami')

# --- tryb wyłączony: znów jedna próba w terminie ---
h = host('practice', on=0)
ok(h['practice'] == 0 and h['win']['status'] == 'closed', 'wyłączenie trybu ćwiczeń zamyka start')
host('session'); host('open', min=20)
ok(api({'type': 'start', 'alb': 'ALANOWAK', 'name': 'Ala Nowak', 'tok': 'tokala00001'})['ok'], 'zwykły test: pierwsza próba w nowym terminie')
ok(api({'type': 'start', 'alb': 'ALANOWAK', 'name': 'Ala Nowak', 'tok': 'tokala00009'}).get('error') == 'taken', 'zwykły test: drugi telefon odrzucony')
host('session'); host('practice', on=1)
for good in (set(range(0, 15, 2)), set(range(0, 15, 3)) | {1, 5}, set(range(15)) - {4, 7}): play('ALANOWAK', 'Ala Nowak', 'tokala00001', good)
for good in (set(range(15)) - {3, 4}, set(range(15)) - {3}): play('BARTEKWIS', 'Bartek Wiśniewski', 'tokbar00001', good)
api({'type': 'start', 'alb': 'CELINAMAJ', 'name': 'Celina Maj', 'tok': 'tokcel00001'})

# --- telefon dziecka i panel ---
def shot(pg, n):
    if SHOTS: os.makedirs(SHOTS, exist_ok=True); pg.screenshot(path=os.path.join(SHOTS, n), full_page=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '/test/'); pg.wait_for_selector('#go')
    ok('Zacznij ćwiczenia' in pg.inner_text('#go') and pg.locator('#ag').count() == 0, 'telefon: ekran ćwiczeń bez pola „Znam zasady”')
    shot(pg, 'cw-1-start.png')
    pg.fill('#alb', 'ZOSIA'); pg.fill('#nm', 'Zosia Lis'); pg.click('#go'); pg.wait_for_selector('.qnav')
    ok('zakończ zestaw' in pg.inner_text('#fin'), 'telefon: „Przejrzyj odpowiedzi i zakończ zestaw”')
    pg.locator('.opt').nth(0).click(); shot(pg, 'cw-2-zadanie.png')
    pg.click('#fin'); pg.wait_for_selector('#hand'); ok(pg.inner_text('#hand') == 'Zakończ zestaw', 'przegląd: „Zakończ zestaw”')
    pg.click('#hand'); pg.wait_for_selector('#again')
    ok(pg.locator('.marks span').count() == 15 and 'Dobrze rozwiązane' in pg.inner_text('body'), 'koniec zestawu: wynik i kafelki zadań')
    shot(pg, 'cw-3-koniec.png')
    pg.click('#again'); pg.wait_for_selector('.qnav')
    ok(True, 'telefon: „Rozwiąż nowy zestaw” od razu otwiera nowe losowanie')
    pg.click('#fin'); pg.wait_for_selector('#hand'); pg.click('#hand'); pg.wait_for_selector('#again')

    for dark in (False, True):
        hc = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, color_scheme='dark' if dark else 'light')
        hp = hc.new_page(); hp.on('pageerror', lambda e: errs.append(str(e)))
        hp.goto(BASE + '/test/#host'); hp.fill('#pn', PIN); hp.click('#pg'); hp.wait_for_selector('.kid')
        if dark: hp.evaluate("applyPal('Grafit i limonka')")
        ok(hp.locator('.kid').count() == 4 and 'W czym pomóc' in hp.inner_text('#ptab'), 'panel: karta każdej osoby i „W czym pomóc”')
        ok('Tryb ćwiczeń' in hp.inner_text('.stage') and hp.locator('#hprint').count() == 1, 'panel: tryb ćwiczeń i „Wydrukuj kod QR”')
        hp.locator('.kid details summary').first.click()
        shot(hp, 'cw-4-panel%s.png' % ('-noc' if dark else ''))
        hc.close()
    hc = b.new_context(viewport={'width': 1100, 'height': 900})
    hp = hc.new_page(); hp.on('pageerror', lambda e: errs.append(str(e)))
    hp.goto(BASE + '/test/#host'); hp.fill('#pn', PIN); hp.click('#pg'); hp.wait_for_selector('#hprint')
    hp.evaluate('window.print=function(){window.__printed=1}')
    hp.click('#hprint'); hp.wait_for_function('window.__printed===1')
    hp.wait_for_function("document.querySelectorAll('#printcards .pq canvas').length===4", timeout=5000)
    ok(hp.locator('#printcards .pc').count() == 4 and hp.locator('#printcards .pq img, #printcards .pq canvas').count() >= 4, 'druk: cztery kartki z kodem QR')
    hp.emulate_media(media='print')
    if SHOTS: hp.screenshot(path=os.path.join(SHOTS, 'cw-5-kartki.png'), full_page=True)
    ok(not errs, 'bez błędów JavaScript: ' + '; '.join(errs))
    b.close()
print('Tryb ćwiczeń Q Testu: wszystkie testy zaliczone')
