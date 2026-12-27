"""Q Regaty: test e2e pamiętnika i mapy na telefonie (serwer tests/supabase/serwer_qregaty.ts). Osoby i wyniki są zmyślone.

Logowanie, wczytanie pliku z podglądem zmian, dodanie, poprawka i usunięcie startu, odliczanie, notatka i jej szkic, mapa z sezonami
i wskazaniem nowego miejsca, osoba, wyszukiwanie, praca bez sieci, wylogowanie, brak poziomego przewijania, skórki.
Użycie: python3 tests/e2e_regaty.py http://localhost:8802 [katalog_na_zrzuty]
"""
import os, sys, urllib.request
from datetime import date, timedelta
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8802'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else ''
fails = 0


def ok(c, m):
    global fails
    if not c:
        fails += 1
        print('  BŁĄD: ' + m)


M = ['Giżycko', 'Puck', 'Sława', 'Mikołajki', 'Giżycko', 'Olsztyn', 'Puck', 'Giżycko']
W = ['klucz;data_od;data_do;nazwa;miejscowosc;akwen;flota;ranga;rola;sternik;zaloga;miejsce;liczba_zalog;wyscigi;punkty_pp;uwagi']
for i, m in enumerate(M):
    r = 2020 + i // 2
    mc = 5 + 3 * (i % 2)
    W.append(f'{r}-0{i % 2 + 1};{r}-0{mc}-10;{r}-0{mc}-11;Regaty {"Wiosenne" if mc == 5 else "Letnie"};{m};Jezioro Próbne;Sport;PP;sternik;Ewa Próbna;'
             f'"Jan Testowy, {"Ola Wzorcowa" if i % 3 else "Iga Przykładowa"}";{[1, 5, 2, 7, 1, 3, 9, ""][i]};{[8, 12, 10, 14, 9, 11, 16, ""][i]};{"1, (4), 2, DNF" if i < 7 else ""};{90 + i};"uwaga; ze średnikiem"')
CSV = '\n'.join(W).encode()

urllib.request.urlopen(BASE + '/__reset').read()
with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True, device_scale_factor=2 if SHOTS else 1, accept_downloads=True)
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'ERR_INTERNET' not in m.text else None)

    def shot(n, full=True):
        if SHOTS:
            os.makedirs(SHOTS, exist_ok=True)
            pg.screenshot(path=os.path.join(SHOTS, n + '.png'), full_page=full)

    def szer(n):
        ok(pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'poziome przewijanie: ' + n)

    pg.goto(BASE + '/regaty/')
    shot('01-logowanie')
    pg.fill('#pin', '55555555')
    pg.click('text=Otwórz pamiętnik')
    pg.wait_for_selector('.err:visible')
    ok('błędny' in pg.inner_text('.err') and pg.evaluate("localStorage.getItem('qr_pin')") is None, 'błędny PIN znika z urządzenia')
    pg.fill('#pin', '1213')
    pg.click('text=Otwórz pamiętnik')
    pg.wait_for_selector('text=Pamiętnik jest pusty')
    # plik
    pg.click('text=Wczytaj starty z pliku')
    pg.set_input_files('#pl', files=[{'name': 'zly.csv', 'mimeType': 'text/csv', 'buffer': b'a;b\n1;2'}])
    pg.wait_for_selector('#dlg .err:visible')
    ok('klucz' in pg.inner_text('#dlg .err') and pg.is_disabled('#pz'), 'plik bez kolumn')
    pg.set_input_files('#pl', files=[{'name': 'starty.csv', 'mimeType': 'text/csv', 'buffer': CSV}])
    pg.wait_for_selector('text=Nowe: 8, zmienione: 0')
    shot('02-plik', False)
    pg.click('#pz')
    pg.wait_for_selector('text=Ostatni start')
    ok('8' in pg.inner_text('.licz') and pg.locator('[data-a^=popraw]').count() == 1, 'po wczytaniu: osiem startów, jeden bez wyniku')
    szer('start')
    # następne regaty
    za = date.today() + timedelta(days=12)
    pg.click('text=Dodaj następne regaty')
    ok(pg.input_value('#sternik') == 'Ewa Próbna' and pg.input_value('#klasa') == 'Omega Sport', 'podpowiedziany sternik i klasa')
    pg.fill('#nazwa', 'Regaty o Puchar <b>Próby</b>')
    pg.fill('#data_od', za.isoformat())
    ok(pg.input_value('#data_do') == za.isoformat(), 'data zakończenia podąża za początkiem')
    pg.fill('#data_do', (za + timedelta(days=1)).isoformat())
    pg.fill('#miejscowosc', 'Zatoczka Próbna')
    pg.keyboard.press('Escape')
    ok(pg.is_visible('text=Zmiany nie są zapisane'), 'okno z wpisanymi danymi nie zamyka się samo')
    shot('03-formularz', False)
    pg.click('#dlg .stopka button.wide')
    pg.wait_for_selector('text=za 12 dni')
    ok(pg.locator('#scr b b').count() == 0, 'treść z pola nie staje się znacznikiem HTML')
    pg.click('#bar >> text=Start')
    ok('12' in pg.inner_text('.licz') and 'dni' in pg.inner_text('.licz'), 'odliczanie na Starcie')
    shot('04-start')
    # notatka i szkic
    pg.click('section >> text=Zapisz notatkę')
    pg.fill('#tresc', 'Wiatr odkręca w prawo po południu.')
    pg.reload()
    pg.click('section >> text=Zapisz notatkę')
    ok(pg.input_value('#tresc').startswith('Wiatr'), 'szkic notatki przetrwał odświeżenie')
    pg.click('#dlg .stopka button')
    pg.wait_for_selector('.nt')
    ok(pg.evaluate("localStorage.getItem('qr_szkic')") is None, 'szkic znika po zapisaniu')
    # pamiętnik i karta startu
    pg.click('#bar >> text=Pamiętnik')
    pg.wait_for_selector('.kk')
    ok(pg.locator('.kk b').all_inner_texts() == ['8', '2', '4'], 'statystyki: ' + str(pg.locator('.kk b').all_inner_texts()))
    ok(pg.locator('.pas i').count() == 7, 'słupki tylko dla startów z wynikiem')
    shot('05-pamietnik')
    szer('pamiętnik')
    pg.fill('#sf', 'gizycko iga')
    ok(pg.locator('#wyn a.w').count() == 1, 'szukanie bez polskich znaków: ' + str(pg.locator('#wyn a.w').count()))
    pg.fill('#sf', 'odkręca')
    ok(pg.locator('#wyn .nt').count() == 1, 'szukanie w notatkach')
    pg.fill('#sf', '')
    ok(pg.locator('.kk').count() == 1, 'po wyczyszczeniu wraca pamiętnik')
    pg.locator('a.w', has_text='sierpnia 2023').click()
    pg.wait_for_selector('.mce.d')
    ok(pg.locator('text=Wcześniej w tym miejscu').count() == 1 and pg.locator('.wys').count() == 0, 'karta: wcześniejsze starty w miejscu')
    pg.click('text=Popraw dane startu')
    pg.fill('#miejsce', '4')
    pg.fill('#liczba_zalog', '3')
    pg.click('#dlg .stopka button.wide')
    pg.wait_for_selector('#dlg .err:visible')
    ok('większe' in pg.inner_text('#dlg .err'), 'błąd z serwera w oknie')
    pg.fill('#liczba_zalog', '13')
    pg.fill('#wyscigi', '3, (9), 4, dnf')
    pg.click('#dlg .stopka button.wide')
    pg.wait_for_selector('.wys')
    ok(pg.locator('.wys .od').inner_text() == '9' and pg.inner_text('.mce.d') == '4.', 'wynik po poprawce')
    pg.click('text=Zapisz pierwszą notatkę')
    pg.fill('#tresc', 'Prąd przy <i>brzegu</i>.\nDruga linia.')
    pg.select_option('#poziom', 'zaloga')
    pg.click('#dlg .stopka button')
    pg.wait_for_selector('.nt')
    ok('dla załogi' in pg.inner_text('.nt') and '<i>' in pg.inner_text('.nt'), 'notatka przy starcie')
    shot('06-karta')
    szer('karta startu')
    # osoba
    pg.locator('.lista button', has_text='Jan').click()
    ok('8 wspólnych startów' in pg.inner_text('#dlg'), 'starty osoby')
    pg.click('text=Popraw pisownię albo usuń')
    pg.fill('#na', 'Jan Testowski')
    pg.click('#dlg form .go')
    pg.wait_for_selector('.lista >> text=Jan Testowski')
    # mapa
    pg.click('#bar >> text=Mapa')
    pg.wait_for_selector('.map')
    ok(pg.locator('.map g').count() == 5 and pg.is_visible('text=Miejsca bez położenia'), 'pięć punktów i miejsce bez położenia')
    shot('07-mapa')
    szer('mapa')
    pg.click('[data-a="wskaz:Zatoczka Próbna"]')
    bx = pg.locator('#wsvg').bounding_box()
    pg.mouse.click(bx['x'] + bx['width'] * .6, bx['y'] + bx['height'] * .3)
    pg.wait_for_selector('#wod')
    bx = pg.locator('#wsvg').bounding_box()
    pg.mouse.click(bx['x'] + bx['width'] * .5, bx['y'] + bx['height'] * .5)
    shot('08-wskaz', False)
    pg.click('#wz')
    pg.wait_for_selector('.map g[aria-label^="Zatoczka"]')
    pg.locator('.map g[aria-label^="Giżycko"]').dispatch_event('click')
    ok(pg.inner_text('#mt') == 'Giżycko: 3 starty', 'punkt na mapie: ' + pg.inner_text('#mt'))
    pg.click('.zoom')
    ok(pg.locator('.map').get_attribute('viewBox').endswith('150 137'), 'przybliżenie')
    shot('09-punkt', False)
    pg.click('[data-a="rok:2021"]')
    ok(pg.locator('.map g').count() == 2, 'filtr sezonu')
    # eksport wraca tym samym plikiem
    pg.click('[data-a=menu]')
    with pg.expect_download() as d:
        pg.click('text=Pobierz starty')
    plik = d.value.path()
    pg.click('text=Wczytaj starty z pliku')
    pg.set_input_files('#pl', files=[{'name': 'e.csv', 'mimeType': 'text/csv', 'buffer': open(plik, 'rb').read()}])
    pg.wait_for_selector('text=Nowe: 0, zmienione: 0, bez zmian: 9')
    pg.click('#dlg .x')
    # skórki
    for sk in ('notatki', 'nokturn', 'tablica', 'morska', 'daltonizm', 'stokrotki', 'maki', 'japonia', 'misa', 'alhambra', 'gatsby'):
        pg.evaluate("s => { document.documentElement.dataset.sk = s }", sk)
        for v in ('start', 'mapa', 'pamietnik'):
            pg.evaluate("v => { location.hash = v }", v)
            pg.wait_for_timeout(150)
            szer(sk + ' ' + v)
            if v != 'pamietnik' or sk == 'notatki':
                shot(f'10-{sk}-{v}', False)
    pg.evaluate("document.documentElement.dataset.sk = 'dzienna'")
    pg.set_viewport_size({'width': 320, 'height': 640})
    for v in ('start', 'mapa', 'pamietnik'):
        pg.evaluate("v => { location.hash = v }", v)
        pg.wait_for_timeout(100)
        szer('320 px ' + v)
    pg.set_viewport_size({'width': 1280, 'height': 900})
    pg.evaluate("location.hash = 'mapa'")
    pg.click('[data-a="rok:wszystkie"]')
    shot('11-komputer-mapa', False)
    pg.evaluate("location.hash = 'start'")
    pg.wait_for_timeout(100)
    shot('12-komputer-start', False)
    pg.set_viewport_size({'width': 390, 'height': 844})
    # bez sieci
    pg.route('**/exec', lambda r: r.abort())
    pg.reload()
    pg.wait_for_selector('.siec')
    ok('Brak połączenia' in pg.inner_text('.siec') and pg.locator('.licz').count() == 1, 'pamiętnik bez sieci z kopii')
    pg.click('section >> text=Zapisz notatkę')
    pg.fill('#tresc', 'Notatka bez zasięgu')
    pg.click('#dlg .stopka button')
    pg.wait_for_selector('#dlg .err:visible')
    ok(pg.input_value('#tresc') == 'Notatka bez zasięgu', 'bez sieci treść notatki zostaje')
    pg.unroute('**/exec')
    pg.click('#dlg .stopka button')
    pg.wait_for_selector('.nt >> text=Notatka bez zasięgu')
    # usunięcie startu i wylogowanie
    pg.click('text=Zobacz szczegóły')
    pg.click('text=Popraw dane startu')
    pg.click('text=Usuń start z pamiętnika')
    pg.click('text=Usuń start razem z notatkami')
    pg.wait_for_selector('.kk')
    ok(pg.locator('text=Próby').count() == 0, 'start usunięty')
    pg.click('[data-a=menu]')
    pg.click('text=Wyloguj na tym urządzeniu')
    pg.wait_for_selector('#pin')
    ok(pg.evaluate("Object.keys(localStorage).filter(k => k.startsWith('qr_')).length") == 0, 'po wylogowaniu nic nie zostaje na urządzeniu')
    # pamięć przeglądarki pełna albo zablokowana: logowanie i praca mimo to działają
    p2 = br.new_context(viewport={'width': 390, 'height': 844}).new_page()
    p2.add_init_script("Storage.prototype.setItem = () => { throw new DOMException('pełna', 'QuotaExceededError') }")
    p2.goto(BASE + '/regaty/')
    p2.fill('#pin', '1213')
    p2.click('text=Otwórz pamiętnik')
    p2.wait_for_selector('.licz', timeout=5000)
    p2.click('#bar >> text=Pamiętnik')
    p2.wait_for_selector('.kk')
    errs = [e for e in errs if 'Failed to load resource' not in e]
    ok(not errs, 'błędy strony: ' + str(errs))
    br.close()
print('Q Regaty e2e: ' + ('wszystko zaliczone.' if not fails else f'{fails} błędów.'))
sys.exit(1 if fails else 0)
