# Q Matura: trzy krótkie pytania dla ucznia, prośba o opinię nauczyciela (dostęp próbny) i zakładka „Opinie”.
# Serwer: bash tests/supabase/uruchom.sh serwer
# Użycie: python3 tests/e2e_matura_opinie.py [http://localhost:8794] [katalog_na_zrzuty]
import datetime, json, os, sys, urllib.request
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
OW = {'type': 'admin', 'pin': '1213'}
t = api(dict(OW, op='addTeacher', name='Anna Próbna', limit='10'))
TL = {'type': 'admin', 'login': t['login'], 'pin': t['pin']}
u = api(dict(OW, op='add', name='Ola Próbna', until=D(40)))['code']
g = api(dict(OW, op='add', name='Jan Oznaczony', tag='Próba FB'))['code']
z = api(dict(OW, op='add', name='Ewa Kursowa'))['code']
def wejdz(k):
    get('/__przerwa'); return api({'type': 'login', 'code': k})['state']['opn']

# liczenie wejść i warunki prośby
ok([api({'type': 'login', 'code': u})['state']['opn'] for _ in range(6)] == [0] * 6, 'odświeżanie strony nie liczy się jako kolejne wejście')
ok([wejdz(u) for _ in range(3)] == [0, 0, 1], 'uczeń z terminem dostępu: prośba przy czwartym wejściu')
ok([wejdz(g) for _ in range(4)] == [0, 0, 0, 1], 'uczeń z samym oznaczeniem: tak samo')
ok([wejdz(z) for _ in range(6)] == [0] * 6, 'uczeń kursu bez terminu i oznaczenia: bez prośby')
def nwejdz():
    get('/__przerwa'); return api(dict(TL, op='load'))['opn']
ok([nwejdz() for _ in range(4)] == [0, 0, 0, 1], 'nauczyciel bez terminu i oznaczenia: prośba przy czwartym wejściu')
ok('opn' not in api(dict(OW, op='load')), 'właściciel nie dostaje prośby')

# kolejność i terminy pytań ucznia
Q = lambda k, **o: api(dict({'type': 'opinia', 'code': k}, **o))
def dni(n): get('/__dni?n=%d' % n)
ok(Q(g, q=1, later=1)['ok'] == 1 and [wejdz(g) for _ in range(5)] == [0] * 5, '„Nie teraz” zamyka pytanie na stałe')
dni(13); ok(wejdz(g) == 0, 'po 13 dniach jeszcze cisza')
dni(1); ok(wejdz(g) == 2, 'drugie pytanie po 14 dniach')
ok(Q(g, q=2, a='anim')['ok'] == 1 and wejdz(g) == 0, 'po odpowiedzi cisza')
dni(14); ok(wejdz(g) == 3, 'uczeń bez terminu: trzecie pytanie 14 dni po drugim')
Q(g, q=3, a='tak'); dni(60); ok(wejdz(g) == 0, 'po trzecim pytaniu aplikacja już nie pyta')
k = api(dict(OW, op='add', name='Iga Krótka', until=D(14)))['code']
ok([wejdz(k) for _ in range(5)] == [0] * 5, 'dwa tygodnie przed końcem dostępu: bez pierwszego pytania')
api(dict(OW, op='set', code=k, until=D(7))); ok(wejdz(k) == 0, 'osiem ostatnich dni: jeszcze nie')
api(dict(OW, op='set', code=k, until=D(6))); ok(wejdz(k) == 3, 'ostatni tydzień dostępu: trzecie pytanie')
Q(k, q=3, a='nie', t='pierwsza'); Q(k, q=3, a='niewiem', t='druga')
L = [o for o in api(dict(OW, op='opinie'))['list'] if o['code'] == k]
ok(len(L) == 1 and L[0]['a'] == 'niewiem' and L[0]['t'] == 'druga', 'zmiana odpowiedzi zastępuje poprzednią')
api(dict(OW, op='delStudent', code=k, confirm=k))

# nauczyciel: „Nie teraz” odkłada o trzy wejścia, drugie kończy
t2 = api(dict(OW, op='addTeacher', name='Piotr Drugi')); T2 = {'type': 'admin', 'login': t2['login'], 'pin': t2['pin']}
def n2():
    get('/__przerwa'); return api(dict(T2, op='load'))['opn']
[n2() for _ in range(4)]; api(dict(T2, op='opinia', later=1))
ok([n2() for _ in range(3)] == [0, 0, 1], 'nauczyciel: „Nie teraz” odkłada prośbę o trzy wejścia')
api(dict(T2, op='opinia', later=1)); ok([n2() for _ in range(6)] == [0] * 6, 'nauczyciel: po drugim „Nie teraz” prośba nie wraca')

# uprawnienia i sprawdzanie danych
ok(api({'type': 'opinia', 'code': 'ZZZ-999', 'q': 1, 'a': 'nic'})['ok'] == 0, 'nieznany kod odrzucony')
ok(all(api(dict(TL, op='opinia', r=r))['ok'] == 0 for r in (0, 6, 2.5, 'x', None)), 'ocena spoza 1–5 odrzucona')
ok(all(Q(z, **o)['ok'] == 0 for o in ({'q': 1, 'a': 'tak'}, {'q': 4, 'a': 'nic'}, {'q': 1}, {'t': '  '}, {})), 'nieznane pytanie, odpowiedź albo pusty wpis odrzucone')
ok(api(dict(TL, op='opinie'))['ok'] == 0, 'nauczyciel nie widzi opinii')
ok(api(dict(OW, op='opinia', r=5))['ok'] == 0, 'właściciel nie wysyła opinii')

with sync_playwright() as p:
    br = p.chromium.launch(); errs = []
    def page(url, w=390, h=844):
        pg = br.new_context(viewport={'width': w, 'height': h}).new_page(); pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto(BASE + url); return pg
    shot = lambda pg, n, **k: SHOTS and pg.screenshot(path=os.path.join(SHOTS, n), **k)
    # uczeń
    get('/__przerwa'); pg = page('/matura/?k=' + u); pg.click('#go'); pg.wait_for_selector('.hero')
    ok(pg.locator('#pytc').count() == 0, 'na Starcie nie ma pytania')
    seria = "async(ts,i)=>{const L=TASKS.slice(0,3);SES=null;session(L,'Próba');while(!SES)await new Promise(r=>setTimeout(r,20));await new Promise(r=>setTimeout(r,150));SES.i=i;if(ts)L.forEach(t=>{(S.attempts[t.id]=S.attempts[t.id]||[]).push({p:t.pkt,d:today(),ts:Date.now()+5})});finish();document.querySelectorAll('.celebrate').forEach(x=>x.remove())}"
    pg.evaluate('(' + seria + ')(1,0)'); ok(pg.locator('#hm').count() == 1 and pg.locator('#pytc').count() == 0, 'przerwana seria: bez pytania')
    pg.evaluate("SES.list.forEach(t=>delete S.attempts[t.id])"); pg.evaluate('(' + seria + ')(0,3)'); ok(pg.locator('#pytc').count() == 0, 'seria bez rozwiązań: bez pytania')
    pg.evaluate('(' + seria + ')(1,3)'); pg.wait_for_selector('#pytc'); ok('przeszkadzało' in pg.inner_text('#pytc'), 'po skończonej serii: pierwsze pytanie')
    pg.locator('#pytc').scroll_into_view_if_needed(); shot(pg, 'opinie_uczen_pytanie.png')
    pg.route('**/exec', lambda rt: rt.abort()); pg.click('[data-a="rozw"]'); pg.wait_for_selector('#pyte:not([hidden])')
    ok('Brak połączenia' in pg.inner_text('#pyte') and pg.is_enabled('[data-a="rozw"]'), 'brak sieci: można ponowić'); pg.unroute('**/exec')
    pg.click('[data-a="rozw"]'); pg.wait_for_selector('#pytt')
    ok([(o['q'], o['a']) for o in api(dict(OW, op='opinie'))['list'] if o['code'] == u] == [(1, 'rozw')], 'jedno dotknięcie wystarcza do zapisania odpowiedzi')
    pg.click('[data-a="blad"]'); pg.wait_for_function("document.querySelector('#pytm').innerText.includes('urządzeniu')")
    pg.fill('#pytt', 'Brakuje mi\n<b>trybu</b> offline.'); pg.locator('#pytc').scroll_into_view_if_needed(); shot(pg, 'opinie_uczen_komentarz.png'); pg.click('#pyts'); pg.wait_for_function("document.querySelector('#pytc').innerText.includes('Twoje słowa')")
    pg.evaluate('(' + seria + ')(1,3)'); ok(pg.locator('#pytc').count() == 0 and wejdz(u) == 0, 'po odpowiedzi pytanie nie wraca')
    pg.click('#hm'); pg.click('#tbm'); pg.click('#dopn'); ok(pg.is_disabled('#opns') and pg.locator('[data-r]').count() == 0, 'z menu: jedno pole, bez oceny')
    pg.fill('#opn1', 'Więcej animacji.'); pg.click('#opns'); pg.wait_for_selector('#opnk'); pg.click('#opnk')
    # nauczyciel
    pt = page('/matura/#admin'); pt.fill('#lg', t['login']); pt.fill('#pin', t['pin']); pt.click('#go'); pt.wait_for_selector('#opnc'); shot(pt, 'opinie_nauczyciel_prosba.png')
    pt.click('#opng'); pt.click('.modal [data-r="5"]'); pt.click('#opns'); pt.wait_for_selector('#opnk'); pt.click('#opnk')
    ok(pt.locator('#opnc').count() == 0 and nwejdz() == 0, 'nauczyciel wysłał opinię, prośba znika')
    # właściciel
    pa = page('/matura/#admin'); pa.fill('#pin', '1213'); pa.click('#go'); pa.wait_for_selector('#opnw')
    ok('3 nowe opinie' in pa.inner_text('#opnw'), 'Pulpit: karta o nowych opiniach')
    pa.click('#opnw button'); pa.wait_for_selector('.opn'); tx = pa.inner_text('main'); shot(pa, 'opinie_wlasciciel.png', full_page=True)
    ok('Ola Próbna' in tx and 'Anna Próbna' in tx and 'Średnia ocena: 5,0' in tx and 'Więcej animacji.' in tx and 'Coś nie działało' in tx and '<b>trybu</b> offline' in tx, 'lista opinii z autorami i średnią, tekst bez HTML')
    ok('„Nie teraz”: 1' in pa.locator('.pyt').first.inner_text() and pa.locator('.pyt').count() == 3, 'zestawienie odpowiedzi na trzy pytania')
    pa.click('[data-of="nauczyciel"]'); ok(pa.locator('.opn').count() == 1, 'filtr nauczycieli')
    ok(api(dict(OW, op='load'))['opnew'] == 0, 'po przeczytaniu opinie nie są już nowe')
    pa.once('dialog', lambda d: d.accept()); pa.click('[data-od]'); pa.wait_for_timeout(700)
    ok(not [o for o in api(dict(OW, op='opinie'))['list'] if o['role'] == 'nauczyciel'], 'usunięcie opinii')
    ok(not errs, 'brak błędów JS %s' % errs); br.close()

# eksport, usunięcie na żądanie i po końcu dostępu
ok(len(api(dict(OW, op='exportStudent', code=u))['opinions']) == 2, 'eksport danych ucznia zawiera opinię')
Q(z, t='z menu')
api(dict(OW, op='delStudent', code=z, confirm=z))
ok({o['name'] for o in api(dict(OW, op='opinie'))['list']} == {'Ola Próbna', 'Jan Oznaczony'}, 'usunięcie ucznia na żądanie usuwa jego opinię')
api(dict(OW, op='set', code=u, until=D(-31))); get('/__cleanup')
L = [o for o in api(dict(OW, op='opinie'))['list'] if o['name'] != 'Jan Oznaczony']
ok(len(L) == 2 and all(o['name'] == '' and o['code'] == '' for o in L) and {o['t'] for o in L} == {'Więcej animacji.', 'Brakuje mi\n<b>trybu</b> offline.'}, 'po końcu dostępu opinia zostaje bez nazwiska i kodu')
print('Opinie: wszystkie testy zaliczone')
