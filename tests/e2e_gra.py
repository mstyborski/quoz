# Gra dla bliskich (nowy/gra/): cała droga z czterema telefonami i ekranem sali, od zaproszenia linkiem po karty i „Gramy dalej?”.
# Użycie: bash tests/supabase/uruchom.sh qgra; drugi argument to katalog na zrzuty.
import sys, urllib.request
from playwright.sync_api import sync_playwright, expect
B = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8803'; ZR = sys.argv[2] if len(sys.argv) > 2 else ''; zle = 0
get = lambda p: urllib.request.urlopen(B + p).read()
def ok(w, n, x=''):
    global zle; print(('ok   ' if w else 'BŁĄD ') + n + ('' if w else ' ' + str(x))); zle += not w
get('/__reset')
with sync_playwright() as pw:
    br = pw.chromium.launch(); bl = []
    def nowy(w=390, h=780, **k):
        c = br.new_context(viewport={'width': w, 'height': h}, **k); p = c.new_page(); p.set_default_timeout(9000); p.on('pageerror', lambda e: bl.append(str(e))); p.on('console', lambda m: bl.append(m.text) if m.type == 'error' else None); return p
    def zr(p, n):
        if ZR: p.screenshot(path=f'{ZR}/{n}.png')
    def szer(p, n):
        d = p.evaluate('document.documentElement.scrollWidth-innerWidth'); ok(d <= 0, f'{n}: bez przewijania w bok', d)
    h = nowy(permissions=['clipboard-read', 'clipboard-write']); h.add_init_script('delete Navigator.prototype.share'); h.goto(B + '/nowy/gra/')
    ok(h.locator('.sty [aria-pressed=true]').inner_text() == 'Smart', 'domyślnie styl Smart'); ok(h.evaluate("document.activeElement.tagName") != 'INPUT', 'kursor nie wchodzi sam do pola')
    import re; ok(not re.search(r'\d\s*zł', h.inner_text('body')), 'bez cen'); szer(h, 'start'); zr(h, '01-start')
    h.click('text=Zaproś do gry'); ok('Wpisz swoje imię' in h.inner_text('.err'), 'puste imię ma komunikat')
    h.fill('#imie', 'Kuba'); h.click('text=Zaproś do gry'); h.wait_for_selector('text=Zaproś graczy'); h.wait_for_selector('.qr img'); K = h.url.split('g=')[1]
    h.click('text=Wyślij link na grupę'); h.wait_for_selector('text=Link jest skopiowany'); link = h.evaluate('navigator.clipboard.readText()'); ok(link.endswith('?g=' + K), 'link z zaproszeniem', link); zr(h, '02-zaproszenie')
    G = []
    for i, n in enumerate(['Ania', 'Babcia Ela', 'Dziadek Staś']):
        p = nowy(*[(390, 780), (320, 568), (412, 915)][i]); p.goto(link[link.index('http'):]); p.wait_for_selector('text=Kuba zaprasza do gry')
        if not i: zr(p, '03-gosc')
        p.fill('#imie', n); p.click('text=Wchodzę'); p.wait_for_selector('text=Jesteś w grze'); szer(p, n); G.append(p)
    tv = nowy(1280, 720); tv.goto(B + '/nowy/gra/'); tv.click('text=Mam kod gry'); tv.fill('#kod', K.lower()); tv.click('text=To jest duży ekran'); expect(tv.locator('.gracze span')).to_have_count(4); zr(tv, '04-tv-wejscie')
    zr(G[0], '05-czeka'); h.wait_for_selector('text=Zaczynamy, są 4 osoby'); ekr = [h, *G, tv]
    def gra(n, typ, zd=False):   # typ: numer odpowiedzi kolejnych osób (None – bez odpowiedzi)
        for p in ekr: p.wait_for_selector(f'text=Pytanie {n} z')
        if zd: zr(h, '07-czytanie')
        get('/__czas?s=6')
        for p, o in zip([h, *G], typ): p.wait_for_selector('.to'); 
        for p, o in zip([h, *G][:-1], typ): o is None or p.click(f'.to.o{o}')
        if zd: h.wait_for_selector('text=jest zapisana'); tv.wait_for_selector('text=Odpowiedzi: 3 z 4'); [zr(p, x) for p, x in [(h, '08-pytanie'), (G[1], '08-pytanie-male'), (G[2], '08-pytanie-wolne'), (tv, '08-tv')]]
        G[-1].click(f'.to.o{typ[-1]}')
        for p in ekr: p.wait_for_selector('.srodek h2, .pyt.odk')
    h.click('text=Zaczynamy, są 4 osoby')
    for p in ekr: p.wait_for_selector('.sta')
    h.wait_for_timeout(1200); zr(h, '06-start'); zr(tv, '06-tv-start'); get('/__czas?s=5')
    gra(1, [1, 1, 0, 1], True); ok('Dobrze!' in G[0].inner_text('.tel') and '+' in G[0].inner_text('.pkt'), 'dobra odpowiedź i punkty'); ok('Tym razem nie' in G[1].inner_text('.tel'), 'błędna odpowiedź'); ok('miejsc' not in G[1].inner_text('.tel') and 'Prowadzą' not in G[1].inner_text('.tel'), 'telefon nie pokazuje miejsca w trakcie gry')
    for p in [*G]: szer(p, 'odpowiedź')
    zr(G[0], '09-odpowiedz'); zr(G[1], '09-odpowiedz-male'); zr(tv, '09-tv'); zr(h, '09-prowadzacy')
    h.click('text=Następne pytanie'); G[0].reload(); gra(2, [0, 1, 1, 1]); ok(True, 'po odświeżeniu telefonu gra trwa dalej')
    h.click('text=Zakończ wcześniej'); h.click('text=Tak, kończymy'); [p.wait_for_selector('text=Wygrywa') for p in [h, *G]]; h.wait_for_timeout(4300); zr(G[0], '10-podium'); zr(tv, '10-tv-podium'); szer(G[1], 'podium')
    ok('Twoje punkty' in G[1].inner_text('.tel'), 'własne punkty na koniec'); h.click('text=Rozdaj karty'); [p.wait_for_selector('#karta') for p in [h, *G]]
    tv.wait_for_selector('.kts canvas'); expect(tv.locator('.kts canvas')).to_have_count(4); h.wait_for_timeout(8500); zr(G[0], '11-karta'); zr(h, '11-prowadzacy'); zr(G[1], '11-karta-male'); zr(tv, '11-tv-karty')
    op = {p.locator('#karta').get_attribute('aria-label') for p in [h, *G]}; ok(len(op) == 4, 'cztery różne karty', op); print('     ' + '\n     '.join(op))
    with G[0].expect_download() as d: G[0].evaluate("Object.defineProperty(navigator,'canShare',{value:undefined})"); G[0].click('text=Pokaż kartę innym')
    ok(d.value.suggested_filename == 'karta-quoz.png', 'karta jako obraz');  ZR and d.value.save_as(ZR + '/12-karta-plik.png')
    h.click('text=Tak, jeszcze 10 pytań'); [p.wait_for_selector('.sta') for p in ekr]; get('/__czas?s=5'); gra(1, [1, 0, 0, 1]); ok(True, '„Gramy dalej” wraca do pytań na wszystkich ekranach')
    h.click('text=Zakończ wcześniej'); h.click('text=Tak, kończymy'); h.click('text=Rozdaj karty'); h.click('text=Kończymy'); G[1].wait_for_selector('text=Dziękujemy za wspólną grę'); zr(G[0], '13-koniec')
    # style Art i Żart: te same ekrany, bez błędów strony
    for z, n in [('a', 'Art'), ('z', 'Żart')]:
        h = nowy(reduced_motion='no-preference'); h.goto(B + '/nowy/gra/'); h.click(f'.sty >> text={n}'); h.fill('#imie', 'Ola'); h.click('text=Zaproś do gry'); h.wait_for_selector('text=Zaproś graczy'); K = h.url.split('g=')[1]; zr(h, f'{z}-zaproszenie')
        g = nowy(); g.goto(B + '/nowy/gra/?g=' + K); g.fill('#imie', 'Tomek'); g.click('text=Wchodzę'); tv = nowy(1280, 720); tv.goto(B + f'/nowy/gra/?g={K}&ekran=1'); G = [g]; ekr = [h, g, tv]; tv.wait_for_selector('text=Tomek')
        h.wait_for_selector('text=są 2 osoby'); h.click('text=Zaczynamy'); [p.wait_for_selector('.sta') for p in ekr]; h.wait_for_timeout(700); zr(tv, f'{z}-tv-start'); zr(h, f'{z}-start'); get('/__czas?s=11'); [p.wait_for_selector('#zeg .zeg') for p in ekr]; h.wait_for_timeout(300); zr(h, f'{z}-pytanie'); zr(tv, f'{z}-tv')
        h.click('.to.o1'); g.click('.to.o0'); h.click('text=Zakończ wcześniej'); zr(tv, f'{z}-tv-odp'); h.click('text=Tak, kończymy'); h.wait_for_selector('text=Wygrywa Ola'); h.wait_for_timeout(4300); zr(h, f'{z}-podium'); zr(tv, f'{z}-tv-podium'); h.click('text=Rozdaj karty'); g.wait_for_selector('#karta'); tv.wait_for_selector('.kts canvas'); g.wait_for_timeout(7000); zr(g, f'{z}-karta'); zr(tv, f'{z}-tv-karty'); ok(True, f'styl {n}: cała gra')
    p = nowy(); p.goto(B + '/nowy/gra/?g=ABCDEF'); p.wait_for_selector('text=Nie ma gry z takim kodem'); ok(True, 'nieznany kod ma komunikat')
    ok(not bl, 'bez błędów strony', bl); br.close()
print('RAZEM: ' + (f'{zle} błędów' if zle else 'OK')); sys.exit(1 if zle else 0)
