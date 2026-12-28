# Q Matura: logowanie przez Google, Apple i link z wiadomości e-mail (Supabase Auth) obok kodu ucznia.
# Serwer: tests/supabase/serwer.ts (atrapa Supabase Auth pod /auth/v1 na tym samym porcie).
# Użycie: bash tests/supabase/uruchom.sh logowanie   albo   python3 tests/e2e_matura_logowanie.py http://localhost:8794 [katalog_na_zrzuty]
import json, os, sys, urllib.request, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8794'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None
OWN = {'type': 'admin', 'pin': '1213', 'login': ''}

def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def adm(**o): return api({**OWN, **o})
def get(path): return json.loads(urllib.request.urlopen(BASE + path).read())
def who(email, prov='google'): return get('/__auth?' + urllib.parse.urlencode({'email': email, 'prov': prov}))
def tok(email, prov='google'): return get('/__auth/token?' + urllib.parse.urlencode({'email': email, 'prov': prov}))['access_token']
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

urllib.request.urlopen(BASE + '/__reset').read()

# --- API: domyślnie wyłączone, kod działa jak dotąd ---
c = get('/exec?action=config')
ok(c['ok'] and c['auth'] is None, 'bez włączenia przez właściciela strona nie dostaje danych Supabase Auth')
ok(api({'type': 'login', 'auth': tok('ola@example.com')})['ok'] == 0, 'logowanie tokenem odrzucone, gdy sposoby logowania są wyłączone')
ok(api({'type': 'login', 'code': 'ABC-234'})['ok'] == 1, 'kod ucznia działa')
r = api({'type': 'admin', 'pin': '1', 'login': '', 'op': 'logowanie', 'providers': ['google']})
ok(r['ok'] == 0, 'sposoby logowania wymagają PIN-u właściciela')
r = adm(op='logowanie', providers=['google', 'apple', 'email', 'facebook'])
ok(r['ok'] and r['auth']['p'] == ['google', 'apple', 'email'] and r['auth']['ready'], 'właściciel włącza Google, Apple i e-mail (nieznany dostawca pominięty)')
c = get('/exec?action=config')
ok(c['auth']['url'].startswith('http') and c['auth']['key'] == 'test-anon-key' and c['auth']['p'] == ['google', 'apple', 'email'], 'konfiguracja podaje adres i klucz publiczny Supabase Auth')

# dodatkowi uczniowie
b = adm(op='add', name='Bartek Testowy', level='PR')['code']
k = adm(op='add', name='Kasia Testowa')['code']
ok(adm(op='set', code=k, email='zly adres')['ok'] == 0, 'nieprawidłowy adres e-mail ucznia odrzucony')
ok(adm(op='set', code=k, email=' Kasia@Example.com ')['ok'] == 1, 'prowadzący zapisuje adres e-mail ucznia')
ok(next(u for u in adm(op='load')['students'] if u['code'] == k)['email'] == 'kasia@example.com', 'adres zapisany małymi literami')

ok(api({'type': 'login', 'auth': 'tok-falszywy-' + 'x' * 30})['ok'] == 0, 'fałszywy token odrzucony')
r = api({'type': 'login', 'auth': tok('nikt@example.com')})
ok(r['ok'] == 0 and r.get('unknown') == 1 and r['email'] == 'nikt@example.com', 'nieznane konto: serwer prosi o kod (bez danych ucznia)')
r = api({'type': 'login', 'auth': tok('nikt@example.com'), 'code': 'XYZ-789'})
ok(r['ok'] == 0, 'połączenie z wyłączonym uczniem odrzucone')
r = api({'type': 'login', 'auth': tok('kasia@example.com', 'apple'), 'via': 'apple'})
ok(r['ok'] == 1 and r['state']['name'] == 'Kasia Testowa', 'konto z adresem wpisanym przez prowadzącego łączy się samo')
r = api({'type': 'konta', 'code': k, 'op': 'list'})
ok(r['ok'] and len(r['accounts']) == 1 and r['accounts'][0]['p'] == 'apple', 'uczeń widzi połączone konto Apple')
t_b = tok('bartek@example.com')
ok(api({'type': 'konta', 'code': b, 'op': 'link', 'auth': t_b, 'via': 'google'})['ok'] == 1, 'uczeń zalogowany kodem łączy konto Google')
r = api({'type': 'konta', 'code': k, 'op': 'link', 'auth': tok('bartek@example.com'), 'via': 'google'})
ok(r['ok'] == 0 and 'innym uczniem' in r['error'], 'konto połączone z innym uczniem nie przechodzi do drugiego')
ok(api({'type': 'konta', 'code': 'ZZZ-999', 'op': 'list'})['ok'] == 0, 'lista kont wymaga prawidłowego kodu')
r = api({'type': 'login', 'auth': tok('bartek@example.com')})
ok(r['ok'] == 1 and r['state']['name'] == 'Bartek Testowy', 'logowanie połączonym kontem Google')
acc_b = api({'type': 'konta', 'code': b, 'op': 'list'})['accounts']
ok(api({'type': 'konta', 'code': k, 'op': 'unlink', 'id': acc_b[0]['id']})['accounts'] != [] and len(api({'type': 'konta', 'code': b, 'op': 'list'})['accounts']) == 1,
   'uczeń nie odłączy cudzego konta')

# --- przeglądarka ---
with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2 if SHOTS else 1)
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    def shot(n, theme=None):
        if not SHOTS: return
        if theme: pg.evaluate("t=>document.documentElement.dataset.theme=t", theme)
        pg.screenshot(path=os.path.join(SHOTS, n + '.png'), full_page=True)
    def logout():
        pg.evaluate("Object.keys(localStorage).filter(k=>k.startsWith('qm_')||k==='quoz_auth').forEach(k=>localStorage.removeItem(k))")
        pg.goto(BASE + '/matura/'); pg.locator('#code').wait_for()

    # 0) Uczeń zalogowany kodem przed włączeniem nowych sposobów: włączenie i wyłączenie niczego mu nie zmienia
    adm(op='logowanie', providers=[])
    ctx0 = br.new_context(viewport={'width': 390, 'height': 844}); pg0 = ctx0.new_page()
    pg0.goto(BASE + '/matura/'); pg0.locator('#code').wait_for()
    ok(pg0.locator('.qk-btn').count() == 0, 'przed włączeniem: samo logowanie kodem')
    pg0.fill('#code', 'ABC-234'); pg0.click('#go'); pg0.locator('#tabbar button').first.wait_for()
    for prov in (['google', 'apple', 'email'], [], ['google', 'apple', 'email']):
        adm(op='logowanie', providers=prov); pg0.reload(); pg0.locator('#tabbar button').first.wait_for()
        ok(pg0.evaluate("localStorage.getItem('qm_code')") == 'ABC234' and not pg0.locator('#code').count(),
           'uczeń zalogowany wcześniej kodem pozostaje zalogowany (sposoby: ' + (', '.join(prov) or 'żadne') + ')')
    ctx0.close()

    pg.goto(BASE + '/matura/'); pg.locator('#code').wait_for()
    pg.locator('.qk-btn').first.wait_for()
    ok(pg.locator('.qk-btn').count() == 3, 'ekran logowania: trzy przyciski (Google, Apple, e-mail)')
    ok('Zaloguj się przez Google' in pg.inner_text('#qk') and 'Zaloguj się przez e-mail' in pg.inner_text('#qk'), 'opisy przycisków')
    ok(pg.locator('[data-qk=google]').bounding_box()['y'] < pg.locator('#code').bounding_box()['y'], 'przyciski nad polem kodu')
    pg.goto(BASE + '/matura/?k=ABC234'); pg.locator('.qk-btn').first.wait_for()
    ok(pg.input_value('#code') == 'ABC234' and pg.locator('#go').bounding_box()['y'] < pg.locator('[data-qk=google]').bounding_box()['y'], 'link z kodem: kod wpisany i nad przyciskami')
    pg.goto(BASE + '/matura/'); pg.locator('.qk-btn').first.wait_for()
    shot('logowanie-ekran')
    shot('logowanie-ekran-noc', 'nokturn')

    # 1) Google, konto jeszcze nieznane: raz kod, potem jednym przyciskiem
    who('ola.google@example.com', 'google')
    pg.click('[data-qk=google]')
    pg.locator('#lcode').wait_for()
    ok('ola.google@example.com' in pg.inner_text('#main') if pg.locator('#main').count() else 'ola.google@example.com' in pg.content(), 'nieznane konto: ekran z prośbą o kod i z adresem')
    ok('code=' not in pg.url, 'kod autoryzacji usunięty z adresu strony')
    shot('logowanie-polacz')
    pg.fill('#lcode', 'ABC-000'); pg.click('#lgo')
    pg.locator('.fb.r').wait_for()
    ok('Nie znam tego kodu' in pg.content(), 'błędny kod: komunikat i ponowna próba na tym samym ekranie')
    pg.fill('#lcode', 'abc-234'); pg.click('#lgo')
    pg.wait_for_function("localStorage.getItem('qm_code')==='ABC234'")
    ok(True, 'po wpisaniu kodu konto Google połączone, uczeń zalogowany')
    logout()
    pg.click('[data-qk=google]')
    pg.wait_for_function("localStorage.getItem('qm_code')==='ABC234'")
    ok(not pg.locator('#lcode').count(), 'drugie logowanie przez Google bez kodu')

    # 2) Przerwane logowanie u dostawcy
    logout(); who('', 'cancel')
    pg.click('[data-qk=apple]'); pg.locator('#qk .fb.r, .card .fb.r').first.wait_for()
    ok('przerwane' in pg.content(), 'przerwane logowanie: spokojny komunikat na ekranie logowania')

    # 3) Kod z wiadomości e-mail; uczeń z adresem wpisanym przez prowadzącego
    logout()
    pg.click('[data-qk=email]'); pg.fill('#qke', 'Kasia@example.com'); pg.click('#qkego')
    pg.locator('#qkc').wait_for()
    ok(not pg.locator('#code').is_visible(), 'przy kodzie z wiadomości nie widać pola na kod od prowadzącego')
    ok('kasia@example.com' in pg.inner_text('#qk'), 'po wysłaniu: adres i pole na kod z wiadomości')
    shot('logowanie-kod-z-maila')
    m = get('/__auth/mail?email=kasia%40example.com')
    pg.fill('#qkc', '000000'); pg.click('#qkcgo'); pg.locator('#qk .fb.r').wait_for()
    ok('wygasł' in pg.inner_text('#qk'), 'błędny kod z wiadomości: komunikat')
    pg.fill('#qkc', m['otp']); pg.click('#qkcgo')
    pg.wait_for_function(f"localStorage.getItem('qm_code')==='{k.replace('-', '')}'")
    ok(True, 'kod z wiadomości loguje ucznia z adresem wpisanym przez prowadzącego')

    # 4) Link z wiadomości w tej samej przeglądarce
    logout()
    pg.click('[data-qk=email]'); pg.fill('#qke', 'kasia@example.com'); pg.click('#qkego'); pg.locator('#qkc').wait_for()
    pg.reload(); pg.locator('#qkc').wait_for()
    ok(True, 'po odświeżeniu strony ekran czeka na kod z wiadomości')
    pg.goto(BASE + '/matura/?k=ABC234'); pg.locator('.qk-btn').first.wait_for()
    ok(pg.locator('#code').is_visible(), 'link z kodem pokazuje pole kodu także wtedy, gdy czekała wiadomość e-mail')
    pg.goto(BASE + '/matura/'); pg.locator('#qkinny').click(); pg.locator('#code').wait_for()
    ok(pg.locator('.qk-btn').count() == 3, '„Zaloguj się inaczej” przywraca pole kodu i przyciski')
    pg.click('[data-qk=email]'); pg.fill('#qke', 'kasia@example.com'); pg.click('#qkego'); pg.locator('#qkc').wait_for()
    m = get('/__auth/mail?email=kasia%40example.com')
    pg.goto(m['link'])
    pg.wait_for_function(f"localStorage.getItem('qm_code')==='{k.replace('-', '')}'")
    ok('code=' not in pg.url, 'link z wiadomości loguje ucznia, adres bez kodu autoryzacji')

    # 5) Link otwarty w innej przeglądarce (bez weryfikatora): komunikat z radą
    logout()
    pg.click('[data-qk=email]'); pg.fill('#qke', 'kasia@example.com'); pg.click('#qkego'); pg.locator('#qkc').wait_for()
    m = get('/__auth/mail?email=kasia%40example.com')
    ctx2 = br.new_context(viewport={'width': 390, 'height': 844}); pg2 = ctx2.new_page()
    pg2.goto(m['link']); pg2.locator('#code').wait_for(); pg2.locator('.fb.r').first.wait_for()
    ok('innej przeglądarce' in pg2.content(), 'link w innej przeglądarce: rada, by wpisać kod z wiadomości')
    ctx2.close()

    # 6) Ustawienia: połączone konta, łączenie Apple, odłączanie
    logout(); pg.fill('#code', b); pg.click('#go'); pg.wait_for_function("!!localStorage.getItem('qm_code')")
    pg.evaluate("go('ust')"); pg.locator('#qkset [data-unl]').first.wait_for()
    ok('Google' in pg.inner_text('#qkset') and 'bartek@example.com' in pg.inner_text('#qkset'), 'Ustawienia: połączone konto Google z adresem')
    ok(pg.locator('#qkset .qk-btn').count() == 3, 'Ustawienia: przyciski łączenia kont')
    who('bartek.apple@privaterelay.appleid.com', 'apple')
    pg.click('#qkset [data-qk=apple]')
    pg.locator('#qkset .fb.g').wait_for()
    ok('Połączono: Apple' in pg.inner_text('#qkset') and pg.locator('#qkset [data-unl]').count() == 2, 'połączenie konta Apple z Ustawień, powrót do Ustawień z potwierdzeniem')
    shot('logowanie-ustawienia')
    pg.on('dialog', lambda d: d.accept())
    pg.locator('#qkset [data-unl]').first.click()
    pg.wait_for_function("document.querySelectorAll('#qkset [data-unl]').length===1")
    ok(len(get('/__auth/deleted')) == 1, 'odłączenie konta usuwa je także z Supabase Auth')

    # 7) Panel prowadzącego: adres ucznia, połączone konta, sposoby logowania
    pg.goto(BASE + '/matura/#admin'); pg.locator('#pin').wait_for()
    pg.fill('#pin', '1213'); pg.click('#go'); pg.locator('[data-c]').first.wait_for()
    pg.evaluate("go('ludzie')"); pg.locator('#qklog').wait_for()
    ok(pg.locator('#qklog [data-lp]:checked').count() == 3, 'Konta: trzy sposoby logowania włączone')
    shot('logowanie-panel-wlasciciel')
    pg.evaluate(f"openStudent('{b}')"); pg.locator('#uacc .sw').first.wait_for()
    ok('Apple' in pg.inner_text('#uacc'), 'raport ucznia: połączone konto widoczne dla prowadzącego')
    pg.fill('#uem', 'bartek@example.com'); pg.click('#uems'); pg.wait_for_function("document.getElementById('uems').textContent.includes('Zapisano')")
    ok(next(u for u in adm(op='load')['students'] if u['code'] == b)['email'] == 'bartek@example.com', 'prowadzący zapisuje adres ucznia w raporcie')
    pg.evaluate("go('ludzie')"); pg.locator('#qklog').wait_for()
    with pg.expect_response(lambda r: r.url.endswith('/exec') and r.request.method == 'POST'):
        pg.locator('#qklog [data-lp=apple]').uncheck()
    ok(get('/exec?action=config')['auth']['p'] == ['google', 'email'], 'właściciel wyłącza Apple')
    ok(not errs, 'bez błędów JavaScript: ' + '; '.join(errs))
    br.close()

# --- konta, których nikt nie połączył z uczniem ---
def cofnij(email, dni, prov='google'): return get('/__auth/cofnij?' + urllib.parse.urlencode({'email': email, 'prov': prov, 'dni': dni}))['id']
stare, swieze = cofnij('dawno@example.com', 31), cofnij('niedawno@example.com', 29)
inne, polaczone = cofnij('inne@example.com', 90, 'phone'), cofnij('kasia@example.com', 90, 'apple')
get('/__cleanup'); usun = get('/__auth/deleted')
ok(stare in usun, 'konto bez ucznia znika 30 dni po ostatnim logowaniu')
ok(swieze not in usun and inne not in usun, 'młodsze konto i konto innego pochodzenia zostają')
ok(polaczone not in usun and api({'type': 'login', 'auth': tok('kasia@example.com', 'apple')})['ok'] == 1, 'konto połączone z uczniem zostaje, także po 90 dniach bez logowania')

# --- eksport i usunięcie ucznia ---
r = adm(op='exportStudent', code=b)
ok(len(r['accounts']) == 1 and r['student']['email'] == 'bartek@example.com', 'eksport danych ucznia obejmuje połączone konta i adres')
n0 = len(get('/__auth/deleted'))
r = adm(op='delStudent', code=b, confirm=b)
ok(r['ok'] and r['removed']['Połączone konta'] == 1 and len(get('/__auth/deleted')) == n0 + 1, 'usunięcie ucznia usuwa połączone konta (także w Supabase Auth)')
adm(op='logowanie', providers=[])
ok(get('/exec?action=config')['auth'] is None and api({'type': 'login', 'code': 'ABC-234'})['ok'] == 1, 'po wyłączeniu wszystkich sposobów zostaje logowanie kodem')
print('Wszystkie testy logowania przeszły.')
