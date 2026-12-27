# Wspólna nawigacja QUOZ (quoz-nav.js): tryb uczestnika i tryb prowadzącego.
# Mock: GS=test/apps_script.gs FIX=tests/test_fixture.json node tests/server.js 8792
# Użycie: python3 tests/e2e_nav.py [http://localhost:8792]
import sys
from playwright.sync_api import sync_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8792'
bad = 0
def ok(c, m):
    global bad
    print(('ok   ' if c else 'FAIL ') + m); bad += 0 if c else 1
# Mock pod „/” podaje stronę modułu, więc stronę główną otwieramy jako /index.html.
HOST = ('#host', '#admin', '#tv', '#gp', '#historia')
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('https://fonts.googleapis.com/**', lambda r: r.abort())
    def menu():
        pg.evaluate('QNav.open()'); pg.wait_for_selector('.qn-pane')
        t = pg.inner_text('.qn-pane'); hrefs = pg.eval_on_selector_all('.qn-pane [data-go]', 'a=>a.map(x=>x.dataset.go)')
        pg.click('.qn-x'); return t, hrefs
    # uczestnik
    pg.goto(BASE + '/index.html'); pg.wait_for_selector('.qn-fab', state='attached')
    ok(not pg.locator('.links').first.is_visible(), 'uczestnik: przy kafelkach nie ma odnośników do paneli')
    ok(pg.locator('.qn-bar').count() == 0, 'uczestnik: bez dolnego paska z panelami')
    ok(pg.locator('input, textarea').count() == 0 and pg.evaluate('document.activeElement === document.body'), 'strona główna: bez pól tekstowych i bez kursora po wejściu')
    t, hrefs = menu()
    ok(not any(h in x for x in hrefs for h in HOST) and 'prowadzenie' not in t.lower() and 'Wyloguj' not in t, 'uczestnik: menu prowadzi tylko do stron uczestnika')
    for m, par in (('impo', 'g'), ('pytania', 's')):
        pg.goto(BASE + '/index.html'); pg.click(f'a.btn[href="{m}/"]'); pg.wait_for_selector('#gc')
        ok(pg.evaluate("document.activeElement.id") == 'gc', f'{m}: po wejściu z kafelka kursor czeka w polu kodu')
        pg.fill('#gc', 'abcd'); pg.click('#go'); pg.wait_for_url(f'**{par}=ABCD*')
        ok(True, f'{m}: wpisany kod prowadzi pod adres z kodem')
    pg.goto(BASE + '/impo/'); pg.wait_for_timeout(600)
    ok('Jestem prowadzącym' not in pg.inner_text('body'), 'Impo: ekran uczestnika bez odnośnika do panelu')
    ok(pg.locator('.qn-fab').count() == 0, 'uczestnik: w widoku uczestnika nie ma menu')
    pg.goto(BASE + '/pytania/'); pg.wait_for_timeout(600)
    ok('Jestem prowadzącym' not in pg.inner_text('body'), 'Pytania: ekran uczestnika bez odnośnika do panelu')
    pg.evaluate("localStorage.setItem('qf_pin','1234');localStorage.setItem('qm_login','x')")
    ok(not pg.evaluate('QNav.isHost()'), 'PIN uczestnika fiszek i kod ucznia nie włączają trybu prowadzącego')
    # wejście dla prowadzących
    pg.goto(BASE + '/index.html'); pg.click('#qn-door'); pg.wait_for_selector('.qn-pane')
    t = pg.inner_text('.qn-pane'); pg.click('.qn-x')
    ok('prowadzenie' in t.lower() and pg.evaluate("localStorage.getItem('quoz_prow')") == '1', '„Wejście dla prowadzących” włącza tryb prowadzącego')
    ok(pg.locator('.links').first.is_visible() and not pg.locator('#qn-door').is_visible(), 'prowadzący: odnośniki do paneli przy kafelkach, bez „Wejścia”')
    ok(pg.locator('.qn-bar').is_visible(), 'prowadzący: dolny pasek na telefonie')
    # panel → widok uczestnika → panel
    pg.goto(BASE + '/test/#host'); pg.wait_for_selector('#pn')
    t, hrefs = menu()
    ok('Widok uczestnika' in t and 'test/' in hrefs, 'prowadzący: w panelu testu przejście do widoku uczestnika')
    pg.evaluate('QNav.open()'); pg.click('.qn-sub >> text=Widok uczestnika'); pg.wait_for_timeout(800)
    ok(pg.evaluate('location.hash') == '' and pg.locator('.qn-fab').count() == 1, 'prowadzący: w widoku uczestnika dyskretny przycisk menu')
    pg.evaluate('QNav.open()'); pg.click('.qn-sub >> text=Panel'); pg.wait_for_selector('#pn')
    ok(pg.evaluate('location.hash') == '#host', 'prowadzący: powrót do panelu jednym dotknięciem')
    # wylogowanie
    pg.evaluate("localStorage.setItem('qt_pin','1213')"); pg.goto(BASE + '/index.html')
    pg.evaluate('QNav.open()'); pg.click('#qn-out'); pg.wait_for_timeout(800)
    ok(not pg.evaluate('QNav.isHost()') and pg.evaluate("localStorage.getItem('qf_pin')") == '1234', 'wylogowanie z paneli przywraca tryb uczestnika i nie rusza PIN-u fiszek uczestnika')
    ok(not errs, 'brak błędów JavaScript: ' + '; '.join(errs))
    b.close()
print('Nawigacja QUOZ: wszystkie testy zaliczone' if not bad else f'Nawigacja QUOZ: {bad} błędów'); sys.exit(1 if bad else 0)
