"""Q Impreza: test e2e panelu gospodarza, strony gościa na telefonie i ekranu sali (lokalny serwer tests/supabase/serwer_qimpreza.ts).

Panel: właściciel zakłada wydarzenie, dodaje 20 gości, kopiuje osobisty link, dodaje zadania, zatwierdza pytanie i pobiera plik do Quizu.
Gość (iPhone): zaproszenie z imieniem, plik .ics, odpowiedź i jej zmiana, rozpoznanie bez kodu w adresie, zadanie, pytanie z podglądem,
blokada po terminie. Ekran sali: powitanie z kodem QR i odliczanie do północy.
Użycie: python3 tests/e2e_impreza.py http://localhost:8801 [katalog_na_zrzuty]
"""
import json, os, re, sys, urllib.request, urllib.parse
from datetime import datetime, timedelta
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8801'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else ''
fails = 0


def ok(c, m):
    global fails
    if not c:
        fails += 1
        print('  BŁĄD: ' + m)


def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), headers={'Content-Type': 'text/plain'})
    return json.load(urllib.request.urlopen(r))


def shot(page, name):
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True)
        page.screenshot(path=os.path.join(SHOTS, name + '.png'), full_page=True)


urllib.request.urlopen(BASE + '/__reset').read()
start = (datetime.now() + timedelta(days=9)).strftime('%Y-%m-%dT20:00')
NAMES = ['Ania K.', 'Bartek N.', 'Celina W.', 'Darek P.', 'Ewa S.', 'Filip M.', 'Gosia L.', 'Henryk Z.', 'Iza B.', 'Janek R.',
         'Kasia T.', 'Leszek O.', 'Marta J.', 'Norbert C.', 'Ola D.', 'Piotr G.', 'Renata H.', 'Szymon F.', 'Tola E.', 'Wojtek A.']

with sync_playwright() as p:
    br = p.chromium.launch()
    FONTS = re.compile(r'^https://fonts\.(googleapis|gstatic)\.com/')   # bez sieci zewnętrznej: czcionki zastępcze
    # ---------- panel gospodarza (komputer) ----------
    ctx = br.new_context(viewport={'width': 1200, 'height': 900}, accept_downloads=True, device_scale_factor=2 if SHOTS else 1)
    ctx.route(FONTS, lambda r: r.abort())
    ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=BASE)
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '/impreza/#admin', wait_until='domcontentloaded')
    pg.fill('#lp', '1213')
    pg.click('#lgo')
    pg.wait_for_selector('#enew')
    pg.click('#enew')
    pg.fill('#fn', 'Sylwester w przystani')
    pg.fill('#fm', 'Przystań, ul. Wodna 1, Gdańsk')
    pg.fill('#ft', start)
    pg.fill('#fd', 'elegancko, coś złotego')
    pg.select_option('#fs', 'gatsby')
    pg.fill('#fe', 'Żegnamy rok razem. Będzie Quiz z pytaniami od gości!')
    pg.fill('#fr', '20:00 kolacja\n22:00 Quiz\n24:00 toast i fajerwerki')
    pg.fill('#fpin', '24682468')
    pg.click('#fsave')
    pg.wait_for_selector('.atab.on[data-t=goscie]')
    kod = pg.evaluate('A.w')
    ok(len(kod) == 8, 'kod wydarzenia: ' + kod)
    pg.fill('#gadd', '\n'.join(NAMES))
    pg.click('#gaddb')
    pg.wait_for_function('document.querySelectorAll(".grow").length >= 20')
    ok(pg.locator('.grow').count() == 20, '20 gości na liście')
    pg.locator('[data-share]').first.click()
    pg.wait_for_timeout(300)
    clip = pg.evaluate('navigator.clipboard.readText()')
    ok('Ania K.' in clip and '#g=' in clip and '?w=' + kod in clip, 'tekst zaproszenia z osobistym linkiem: ' + clip)
    link = clip[clip.index('http'):].split()[0]
    # zadania
    pg.click('.atab[data-t=zadania]')
    pg.fill('#zn', 'Sałatka')
    pg.fill('#zl', '1')
    pg.click('#zs')
    pg.wait_for_selector('text=obsada 0 z 1')
    pg.fill('#zn', 'Ciasto')
    pg.fill('#zl', '2')
    pg.click('#zs')
    pg.wait_for_selector('text=obsada 0 z 2')
    pg.fill('#zn', 'Szampan i fajerwerki')
    pg.click('#zk button[data-v=inne]')
    pg.check('#zg')
    pg.click('#zs')
    pg.wait_for_selector('text=zapewnia gospodarz')
    ok(pg.locator('text=Braki:').count() == 1, 'panel pokazuje braki w obsadzie')
    # jedzenie od gości i powiadomienia e-mailem
    pg.click('.atab[data-t=wydarzenie]')
    pg.wait_for_selector('#fjp')
    pg.check('#fjp')
    pg.fill('#fjl', 'sałatka\nciasto\nprzekąski na zimno\nowoce')
    pg.fill('#fmail', 'gospodarz@example.com')
    pg.click('#fsave')
    pg.wait_for_selector('text=Wysyłka działa.')
    ok(pg.locator('#fjp').is_checked() and 'owoce' in pg.input_value('#fjl'), 'ustawienia jedzenia zapisane')
    P0 = api({'type': 'admin', 'pin': '1213', 'w': kod, 'op': 'zestawienie'})
    cel = [x for x in P0['goscie'] if x['imie'] == 'Celina W.'][0]
    api({'type': 'gosc', 'w': kod, 'g': cel['kod'], 'op': 'odpowiedz', 'odp': 'tak', 'osoby': 1, 'jedzenie': 'Pierogi z kapustą'})
    urllib.request.urlopen(BASE + '/__maile').read()
    # logo (SVG)
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="18" fill="#0b3d5c"/><path d="M20 70 L50 20 L80 70 Z" fill="#f2c94c"/><path d="M15 78 Q50 90 85 78" stroke="#fff" stroke-width="5" fill="none"/></svg>'
    with pg.expect_file_chooser() as fc:
        pg.click('#lup')
    open('/tmp/qimpreza_logo.svg', 'w').write(svg)
    fc.value.set_files('/tmp/qimpreza_logo.svg')
    pg.wait_for_selector('img.logoprev')
    shot(pg, 'panel-wydarzenie')

    # ---------- gość na telefonie ----------
    ph = br.new_context(**p.devices['iPhone 13'], accept_downloads=True)
    ph.route(FONTS, lambda r: r.abort())
    g = ph.new_page()
    g.on('pageerror', lambda e: errs.append(str(e)))
    g.goto(link, wait_until='domcontentloaded')
    g.wait_for_selector('.greet')
    ok('Witaj, Ania K.!' in g.inner_text('.greet'), 'powitanie imieniem')
    ok('#g=' not in g.url, 'osobisty kod usunięty z paska adresu')
    ok(g.locator('.hero img').count() == 1, 'logo na zaproszeniu')
    ok('Przystań' in g.inner_text('.facts') and '20:00' in g.inner_text('.facts'), 'miejsce i godzina')
    ok(g.evaluate("document.documentElement.getAttribute('data-qskin')") == 'gatsby', 'motyw wydarzenia (Gatsby)')
    ok(g.evaluate("getComputedStyle(document.body).backgroundImage").startswith('url('), 'Gatsby: ornament w tle')
    shot(g, 'gosc-zaproszenie')
    with g.expect_download() as dl:
        g.click('#bics')
    icsf = dl.value.path()
    ics = open(icsf, encoding='utf-8').read()
    ok('BEGIN:VEVENT' in ics and 'DTSTART:' in ics and 'Sylwester w przystani' in ics and 'Przystań' in ics, 'plik .ics')
    g.click('.choice button[data-o=tak]')
    g.click('#op')
    g.fill('#ou', 'wegetariańskie')
    ok('Pierogi z kapustą' in g.inner_text('.pj.done') and 'Ania' not in g.inner_text('.pjs >> nth=1'), 'gość widzi, co już zgłoszono (bez imion)')
    g.click('[data-pj=ciasto]')
    ok(g.input_value('#oj') == 'ciasto', 'podpowiedź wpisuje się w pole')
    g.fill('#oj', 'Sernik')
    shot(g, 'gosc-jedzenie')
    g.click('#osave')
    g.wait_for_selector('.status.tak')
    ok('2 osoby' in g.inner_text('.card:has(h2:text("Twoja odpowiedź"))') and 'Sernik' in g.inner_text('.card:has(h2:text("Twoja odpowiedź")) .sub'), 'odpowiedź na 2 osoby z jedzeniem zapisana')
    g.wait_for_timeout(300)
    M = json.load(urllib.request.urlopen(BASE + '/__maile'))
    ok(len(M) == 1 and 'Ania K. (Będę)' in M[0]['subject'] and 'Przyniesie: Sernik.' in M[0]['text'] and M[0]['to'] == ['gospodarz@example.com'], 'powiadomienie e-mailem: ' + json.dumps(M, ensure_ascii=False)[:300])
    g.click('.choice button[data-o=moze]')
    g.click('#osave')
    g.wait_for_selector('.status.moze')
    ok(True, 'zmiana odpowiedzi')
    g.click('.choice button[data-o=tak]')
    g.click('#osave')
    g.wait_for_selector('.status.tak')
    # ponowne wejście bez kodu w adresie
    g.goto(BASE + '/impreza/?w=' + kod, wait_until='domcontentloaded')
    g.wait_for_selector('.greet')
    ok('Ania K.' in g.inner_text('.greet'), 'urządzenie pamięta gościa')
    g.click('.task:has-text("Sałatka") [data-take]')
    g.wait_for_selector('.task.mine')
    ok('Sałatka' in g.inner_text('.task.mine'), 'zadanie wzięte')
    ok(g.locator('.task:has-text("Szampan") button').count() == 0, 'zadanie gospodarza bez przycisku')
    # pytanie
    g.click('#qnew')
    g.fill('#qtr', 'Ile razy w tym roku wypływaliśmy razem?')
    g.click('[data-qt=liczba]')
    g.fill('#qtr', 'Ile razy w tym roku wypływaliśmy razem?')
    g.fill('#qnum', '7')
    g.fill('#qtol', '1')
    g.fill('#qci', 'Najdłuższy rejs trwał trzy dni.')
    g.wait_for_timeout(200)
    ok('Pytanie od: Ania K.' in g.inner_text('#qprev'), 'podgląd z autorem')
    shot(g, 'gosc-pytanie-formularz')
    g.click('#qsave')
    g.wait_for_selector('.status.nowe')
    ok('wypływaliśmy' in g.inner_text('.qcard'), 'pytanie zapisane')
    shot(g, 'gosc-po-odpowiedzi')

    # drugi gość: pytanie A–D przez stronę, potem odmowa drugiego przez API
    P = api({'type': 'admin', 'pin': '1213', 'w': kod, 'op': 'zestawienie'})
    bart = [x for x in P['goscie'] if x['imie'] == 'Bartek N.'][0]
    g2 = ph.new_page()
    g2.goto(BASE + '/impreza/?w=' + kod + '#g=' + bart['kod'], wait_until='domcontentloaded')
    g2.wait_for_selector('.greet')
    g2.click('#qnew')
    g2.fill('#qtr', 'Gdzie spędziliśmy majówkę?')
    for i, v in enumerate(['Hel', 'Bieszczady', 'Mazury', 'Praga']):
        g2.fill('#qv%d' % i, v)
    g2.check('input[name=qok][value=C]')
    g2.click('#qsave')
    g2.wait_for_selector('.status.nowe')
    r = api({'type': 'gosc', 'w': kod, 'g': bart['kod'], 'op': 'zapiszPytanie', 'typ': 'pf', 'tresc': 'Drugie', 'poprawna': 'P'})
    ok(r['ok'] == 0, 'drugie pytanie odrzucone')
    g2.close()

    # ---------- panel: moderacja i eksport ----------
    pg.click('.atab[data-t=pytania]')
    pg.wait_for_selector('text=Pytanie dodało')
    ok('2' in pg.inner_text('.card >> nth=0'), 'licznik pytań')
    pg.locator('[data-qs$=":zatwierdzone"]').first.click()
    pg.wait_for_timeout(400)
    pg.locator('[data-qs$=":zatwierdzone"]').first.click()
    pg.wait_for_timeout(400)
    pg.wait_for_selector('text=Zatwierdzone (2)')
    with pg.expect_download() as dl:
        pg.click('#xqc')
    csv = open(dl.value.path(), encoding='utf-8-sig').read()
    ok('Pytanie od: Ania K. Najdłuższy rejs trwał trzy dni.' in csv and 'Runda 1' in csv and 'Liczba' in csv, 'CSV do Quizu z autorem i ciekawostką')
    with pg.expect_download() as dl:
        pg.click('#xq')
    ok(dl.value.suggested_filename.endswith('.xlsx'), 'plik XLSX do Quizu')
    shot(pg, 'panel-pytania')
    pg.click('.atab[data-t=goscie]')
    pg.wait_for_selector('.sum')
    ok('3' in pg.inner_text('.sum div >> nth=0'), 'zestawienie: 3 osoby potwierdziły')
    ok('Pierogi z kapustą' in pg.inner_text('.card:has(h2:text("Jedzenie od gości"))'), 'panel: jedzenie od gości z imionami')
    with pg.expect_download() as dl:
        pg.click('#gcsv')
    gcsv = open(dl.value.path(), encoding='utf-8-sig').read()
    ok('Ania K.;będzie;2;wegetariańskie;Sernik;;Sałatka' in gcsv, 'CSV zestawienia: ' + gcsv.split('\n')[1])
    shot(pg, 'panel-goscie')

    # ---------- termin odpowiedzi minął ----------
    past = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%dT12:00')
    ev = P['ev']
    api({'type': 'admin', 'pin': '24682468', 'w': kod, 'op': 'zapiszWydarzenie', 'ev': {'nazwa': ev['nazwa'], 'termin': start, 'miejsce': ev['miejsce'], 'motyw': 'gatsby', 'dress': ev['dress'], 'program': ev['program'], 'opis': ev['opis'], 'termin_odp': past}})
    g.reload(wait_until='domcontentloaded')
    g.wait_for_selector('.greet')
    ok(g.locator('.choice button[disabled]').count() == 3 and 'Termin odpowiedzi minął' in g.inner_text('body'), 'po terminie odpowiedź zablokowana')

    # ---------- ekran sali ----------
    tv = br.new_context(viewport={'width': 1280, 'height': 720}, device_scale_factor=2 if SHOTS else 1)
    tv.route(FONTS, lambda r: r.abort())
    s = tv.new_page()
    s.on('pageerror', lambda e: errs.append(str(e)))
    s.goto(BASE + '/impreza/#sala/' + kod, wait_until='domcontentloaded')
    s.wait_for_selector('#qr img', state='attached'); s.wait_for_timeout(500)
    ok('Ania' not in s.inner_text('body'), 'ekran sali bez imion')
    shot(s, 'sala-powitanie')
    api({'type': 'admin', 'pin': '1213', 'w': kod, 'op': 'trybSali', 'tryb': 'odliczanie'})
    s.reload(wait_until='domcontentloaded')
    s.wait_for_selector('.clock')
    sd = s.evaluate('S.d')
    hhmm = s.evaluate("new Intl.DateTimeFormat('pl',{timeZone:'Europe/Warsaw',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).format(new Date(S.d.cel))")
    ok(hhmm == '00:00', 'odliczanie do północy czasu polskiego: ' + sd['cel'])
    shot(s, 'sala-odliczanie')
    # po zerze: życzenia
    soon = (datetime.now() + timedelta(seconds=3)).strftime('%Y-%m-%dT%H:%M')
    api({'type': 'admin', 'pin': '1213', 'w': kod, 'op': 'trybSali', 'cel': (datetime.now() - timedelta(minutes=1)).strftime('%Y-%m-%dT%H:%M'), 'zyczenia': 'Szczęśliwego Nowego Roku!'})
    s.reload(wait_until='domcontentloaded')
    s.wait_for_selector('.wish')
    ok('Szczęśliwego' in s.inner_text('.wish'), 'plansza z życzeniami po zerze')

    # ---------- usunięcie wydarzenia z panelu ----------
    pg.click('.atab[data-t=wydarzenie]')
    pg.click('#edel')
    pg.fill('#qo-in', kod)
    pg.click('#qo-ok')
    pg.wait_for_selector('text=Wydarzenia')
    ok(api({'type': 'gosc', 'w': kod, 'g': bart['kod'], 'op': 'ja'})['ok'] == 0, 'po usunięciu link gościa nie działa')
    ok(not errs, 'błędy JavaScriptu: ' + '; '.join(errs))
    br.close()

print('Q Impreza e2e: ' + ('wszystkie sprawdzenia zaliczone.' if not fails else '%d błędów.' % fails))
sys.exit(1 if fails else 0)
