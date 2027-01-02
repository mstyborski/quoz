# Nowy QUOZ (nowy/): Start uczestnika i prowadzącego, okna uruchomienia, „Trwa teraz”, „Mam kod”, Szukaj, skórki.
# Serwery: bash tests/supabase/uruchom.sh qtest serwer (8795), qquiz serwer (8796), moduly serwer (8797–8799),
# każdy na osobnej bazie (QUOZ_DB), razem: bash tests/supabase/nowy.sh
# Użycie: python3 tests/e2e_nowy.py [katalog na zrzuty]
import json, re, sys, urllib.request
from playwright.sync_api import sync_playwright
ROOT = __file__.rsplit('/tests/', 1)[0] if '/tests/' in __file__ else '.'
SHOTS = sys.argv[1] if len(sys.argv) > 1 else ''
T, Q, I, P = ('http://localhost:%d' % p for p in (8795, 8796, 8797, 8798))
BASE = Q + '/nowy/'
bad = 0
def ok(c, m):
    global bad
    print(('ok   ' if c else 'FAIL ') + m); bad += 0 if c else 1
def post(u, o):
    return json.loads(urllib.request.urlopen(urllib.request.Request(u + '/exec', json.dumps(o).encode(), {'Content-Type': 'text/plain'})).read())
for u in (T, Q, I, P): urllib.request.urlopen(u + '/__reset').read()
a, b = (re.search(r'/\^\(pin\|.*?\)\$/', open(ROOT + '/' + f, encoding='utf-8').read()).group(0) for f in ('quoz-nav.js', 'nowy/nowy.js'))
ok(a == b, 'lista PIN-ów paneli zgodna z quoz-nav.js')
with sync_playwright() as p:
    br = p.chromium.launch()
    def kontekst(w=390, h=844):
        c = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if SHOTS else 1)
        c.add_init_script("window.QUOZ_API={v2:'%s/exec',impo:'%s/exec',pytania:'%s/exec',test:'%s/exec'}" % (Q, I, P, T))
        # w rejestrze testów jest kilka adresów; lokalny serwer obsługuje jeden (ariz), pozostałe odpowiadają jak nieistniejące
        def test(r):
            if not r.request.url.split('?')[0].endswith('/ariz'): return r.fulfill(json={'ok': 0, 'error': 'Nie ma takiego testu.'}, headers={'Access-Control-Allow-Origin': '*'})
            q = r.request.url.split('?')
            r.fulfill(response=r.fetch(url=T + '/exec' + ('?' + q[1] if len(q) > 1 else '')))
        c.route('**/functions/v1/qtest/**', test); c.route('https://fonts.g*/**', lambda r: r.abort())
        pg = c.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); return pg
    errs = []
    def shot(pg, n):
        if SHOTS: pg.wait_for_timeout(350); pg.screenshot(path=f'{SHOTS}/{n}.png')
    boki = lambda pg: pg.evaluate('document.documentElement.scrollWidth<=innerWidth')

    # uczestnik
    u = kontekst(); u.goto(BASE); u.wait_for_selector('.live')
    ok(u.evaluate("document.documentElement.dataset.sk") == 'galeria' and u.locator('img.ilu').count() >= 2, 'domyślna skórka: Galeria')
    ok(u.evaluate('document.activeElement===document.body') and u.locator('input').count() == 0, 'Start uczestnika: bez pola tekstowego i bez kursora')
    ok(not u.locator('#bar').is_visible() and u.locator('a[href*="#admin"],a[href*="#host"],a[href*="#panel"]').count() == 0, 'Start uczestnika: bez odnośników do paneli')
    shot(u, 'uczestnik')
    u.goto(BASE + '#okno/quiz'); u.wait_for_timeout(200)
    ok(not u.locator('#dlg').is_visible(), 'uczestnik nie otworzy okna uruchomienia z adresu')
    u.goto(BASE + '#kod'); u.wait_for_selector('#kodp')
    ok(u.evaluate("document.activeElement.id") == 'kodp', '„Mam kod”: kursor dopiero po dotknięciu')
    u.fill('#kodp', 'zz'); u.click('#fk button'); ok('cztery, pięć, sześć albo osiem' in u.inner_text('#kerr'), 'kod za krótki: wyjaśnienie')
    u.fill('#kodp', 'ZZZZ'); u.click('#fk button'); u.wait_for_function("document.querySelector('#kerr').textContent.includes('Nie znaleziono')"); ok(True, 'nieznany kod: wyjaśnienie')

    # prowadzący: pierwsze wejście
    h = kontekst(); h.goto(BASE); h.click('[data-a=wejdz]'); h.wait_for_selector('.bar a')
    ok('Od czego zacząć?' in h.inner_text('.hero'), 'pierwsze wejście prowadzącego: pomoc w wyborze')
    ok(h.evaluate("[...document.querySelectorAll('.live>*,.rows>*')].filter(e=>e.getBoundingClientRect().bottom<=innerHeight-62).length") >= 9, 'telefon: wszystkie moduły na jednym ekranie')
    shot(h, 'start'); h.click('.hero .nx'); h.wait_for_selector('#dlg[open]'); shot(h, 'pomoc')
    h.click('#dlg a[href="#okno/pyt"]'); h.wait_for_selector('#onaz')
    # pytania z sali: zły PIN, potem dobry
    h.fill('#onaz', 'Wykład próbny'); h.fill('#opin', '9999'); h.click('#dlg .go'); h.wait_for_selector('#dlg .err')
    ok('Nieprawidłowy PIN' in h.inner_text('#dlg .err') and h.input_value('#onaz') == 'Wykład próbny' and h.evaluate("localStorage.getItem('qp_pin')") is None, 'zły PIN: komunikat, nazwa zostaje, PIN niezapisany')
    shot(h, 'okno-pytania'); h.fill('#opin', '1213'); h.click('#dlg .go'); h.wait_for_url('**/pytania/#host/*'); kodp = h.url.rsplit('/', 1)[1]
    ok(len(kodp) == 4, 'sesja pytań utworzona, otwarte prowadzenie')
    # impostor
    h.goto(BASE); h.wait_for_selector('.hero .nx h3:has-text("Trwa: Pytania z sali")'); ok(True, 'Start: „Trwa: Pytania z sali” z powrotem do prowadzenia')
    ok(h.get_attribute('.hero .nx', 'href').endswith('pytania/#host/' + kodp), 'powrót prowadzi do właściwej sesji')
    h.click('.live a[href="#okno/impo"]'); h.wait_for_selector('#opin'); h.fill('#opin', '1213'); h.click('#dlg .go'); h.wait_for_url('**/impo/#host/*'); kodi = h.url.rsplit('/', 1)[1]
    ok(len(kodi) == 4, 'gra Impostor utworzona, otwarte prowadzenie')
    # sprawdzian z kodem
    h.goto(BASE + '#okno/test'); h.wait_for_selector('#otst'); h.fill('#opin', '1213'); h.click('[data-a="min:5"]')
    ok(h.input_value('#opin') == '1213' and '20 min' in h.inner_text('#dlg .st'), 'zmiana czasu nie kasuje wpisanego PIN-u')
    h.click('#dlg button.go'); h.wait_for_url('**/test/?t=ariz#host')
    s = post(T, {'type': 'host', 'cmd': 'state', 'pin': '1213'}); ok(s['win']['status'] == 'open' and len(s['code']) == 4, 'start sprawdzianu otwarty, kod ustawiony')
    # quiz: gra na żywo z graczem (przez API)
    h.goto(BASE); h.wait_for_function("document.querySelectorAll('.sec .trwa').length>=3"); t = h.inner_text('#scr')
    ok('Trwa także' in t and t.count('Trwa teraz') == 3, 'trzy rzeczy naraz: wszystkie widoczne na Starcie'); shot(h, 'trwa'); ok(boki(h), 'telefon: bez przewijania w bok')
    # okno i przycisk wstecz
    h.click('.live a[href="#okno/quiz"]'); h.wait_for_selector('#dlg[open]'); h.go_back(); h.wait_for_selector('#dlg:not([open])', state='attached')
    ok(h.url.split('/nowy/')[1] in ('', '#start'), 'krok wstecz w telefonie zamyka okno'); h.click('.live a[href="#okno/quiz"]'); h.wait_for_selector('#dlg[open]'); h.keyboard.press('Escape'); h.wait_for_selector('#dlg:not([open])', state='attached'); ok(True, 'Escape zamyka okno')
    # zakładki i szukanie
    h.click('.bar a:has-text("Treści")'); h.wait_for_selector('h2:has-text("Treści")'); shot(h, 'tresci')
    h.click('.bar a:has-text("Wyniki")'); h.wait_for_selector('text=Wykład próbny'); ok(True, 'Wyniki: lista sesji pytań z serwera'); shot(h, 'wyniki')
    h.click('.bar a:has-text("Szukaj")'); h.fill('#sf', 'analiza rzecz'); ok('Panel kolokwium' in h.inner_text('#sr'), 'Szukaj: sprawdzian po nazwie przedmiotu')
    h.fill('#sf', 'wyklad prob'); ok(kodp in h.inner_text('#sr'), 'Szukaj: sesja bez polskich znaków'); shot(h, 'szukaj'); h.fill('#sf', 'xqxq'); ok('Nic nie pasuje' in h.inner_text('#sr'), 'Szukaj: brak wyników')
    # wszystkie odnośniki prowadzą do istniejących plików
    adr = set()
    for v in ('start', 'tresci', 'wyniki'): h.goto(BASE + '#' + v); h.wait_for_timeout(150); adr |= set(h.eval_on_selector_all('#scr a', 'a=>a.map(x=>x.href)'))
    h.goto(BASE + '#start'); h.wait_for_selector('.rows'); u.goto(BASE + '#start'); u.wait_for_selector('.rows')
    ok(all(g.locator('.rows a[href="../nowy/fiszki/"]').count() == 1 and g.locator('.rows a[href="../fiszki/"],.rows a[href^="../fiszki/#"]').count() == 0 for g in (h, u)), 'Fiszki na Starcie prowadzą do nowych Fiszek, u prowadzącego i u uczestnika')
    h.click('.rows a[href="../nowy/fiszki/"]'); h.wait_for_selector('.marka'); h.click('.marka'); h.wait_for_selector('.live'); ok('/fiszki' not in h.url, 'znak QUOZ w nowych Fiszkach wraca na nowy Start')
    adr = {x.split('#')[0].split('?')[0] for x in adr if '/nowy/#' not in x and not x.endswith('/nowy/')}
    ok(len(adr) >= 8 and all(urllib.request.urlopen(x).status == 200 for x in adr), f'odnośniki do {len(adr)} modułów działają')

    # „Mam kod” rozpoznaje moduł
    for k, w in ((kodi, '/impo/'), (kodp, '/pytania/'), (s['code'], '/test/?t=ariz')):
        u.goto(BASE + '#start'); u.goto(BASE + '#kod'); u.wait_for_selector('#kodp'); u.fill('#kodp', k.lower()); u.click('#fk button'); u.wait_for_url('**' + w.replace('?', '[?]') + '**' if '?' not in w else re.compile(r'/test/\?t=ariz')); ok(True, 'kod prowadzi do ' + w)

    # skórki, widok uczestnika, wylogowanie
    h.goto(BASE); h.wait_for_selector('.sec .trwa'); kontr = """()=>{const c=getComputedStyle(document.documentElement),v=n=>{const e=document.createElement('i');e.style.color=c.getPropertyValue(n);document.body.append(e);const m=getComputedStyle(e).color.match(/[\\d.]+/g).slice(0,3).map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});e.remove();return .2126*m[0]+.7152*m[1]+.0722*m[2]},k=(a,b)=>{a=v(a);b=v(b);return(Math.max(a,b)+.05)/(Math.min(a,b)+.05)};
      return [['--tx','--bg'],['--tx','--card'],['--mu','--bg'],['--mu','--card'],['--btx','--bt'],['--htx','--hero'],['--hmu','--hero'],['--er','--bg'],['--mu','--bar']].filter(x=>k(...x)<4.5).map(x=>x.join('/')+' '+k(...x).toFixed(2))}"""
    h.goto(BASE + '#okno/konto'); h.wait_for_selector('#dlg[open]')
    for k in h.eval_on_selector_all('[data-a^="skin:"]', 'a=>a.map(x=>x.dataset.a.slice(5))'):
        h.click(f'[data-a="skin:{k}"]'); z = h.evaluate(kontr); ok(not z and boki(h), f'skórka {k}: kontrast co najmniej 4,5:1' + (' – ' + ', '.join(z) if z else ''))
        if SHOTS and k in ('notatki', 'dzienna', 'misa', 'alhambra', 'japonia'):
            h.goto(BASE + '#start'); h.wait_for_selector('.sec .trwa'); shot(h, 'sk-' + k); h.goto(BASE + '#okno/konto'); h.wait_for_selector('#dlg[open]')
            if k == 'notatki': shot(h, 'konto')
    # rysunki: znak Q tylko w nazwie, każdy moduł ma własny; scena skórki nie wchodzi pod tekst i podaje liczbę osób
    h.goto(BASE + '#start'); h.wait_for_selector('.sec .trwa')
    ok(h.locator('.qi').count() == 1 and h.evaluate("(a=>a.length>=9&&new Set(a).size>=9)([...document.querySelectorAll('.live .sy,.rows .sy')].map(e=>e.innerHTML))"), 'znak Q tylko w nazwie serwisu, dziewięć różnych rysunków modułów')
    ns = []
    for k in ('misa', 'japonia', 'alhambra'):
        h.evaluate(f"localStorage.setItem('quoz_nowy_sk','{k}')"); h.reload(); h.wait_for_selector('.sec .trwa')
        ns.append(h.locator('.scena svg').count() == 1 and h.locator('.scena text').count() == 1 and h.evaluate("[...document.querySelectorAll('.nx h3,.nx p')].every(e=>e.getBoundingClientRect().right<=innerWidth*.6)")); shot(h, 'trwa-' + k)
    h.evaluate("localStorage.setItem('quoz_nowy_sk','hygge')"); h.reload(); h.wait_for_selector('.sec .trwa')
    ns.append(h.locator('.foto b').count() == 1 and h.evaluate("fetch('foto/hygge.webp').then(r=>r.ok)") and h.evaluate("[...document.querySelectorAll('.nx h3,.nx p')].every(e=>e.getBoundingClientRect().right<=innerWidth*.6)")); shot(h, 'trwa-hygge')
    h.evaluate("localStorage.setItem('quoz_nowy_sk','plaza')"); h.reload(); h.wait_for_selector('.sec .trwa')
    ns.append(h.locator('.plaza b').count() == 1 and h.evaluate("Promise.all(['foto/plaza.webp','foto/plaza-szeroka.webp'].map(u=>fetch(u).then(r=>r.ok))).then(a=>a.every(Boolean))") and h.evaluate("[...document.querySelectorAll('img.sy')].length>=9&&[...document.querySelectorAll('img.sy')].every(i=>i.naturalWidth>0)") and h.evaluate("document.documentElement.scrollWidth<=innerWidth")); shot(h, 'trwa-plaza')
    gs = []   # postęp gry: stan Quizu podstawiony, bo w tym teście żadna gra nie trwa
    h.route('**/*full=1*', lambda r: r.fulfill(status=200, headers={'Access-Control-Allow-Origin': '*'}, content_type='application/json', body='{"mode":"live","phase":"question","i":3,"n":12,"joined":18,"startedAt":1000,"now":2000}'))
    for k in ('galeria', 'galeria-jasna', 'japonia-galeria', 'plaza-galeria'):
        h.evaluate(f"localStorage.setItem('quoz_nowy_sk','{k}')"); h.reload(); h.wait_for_selector('.sec .trwa'); h.wait_for_function("[...document.querySelectorAll('img.ilu')].length>=10&&[...document.querySelectorAll('img.ilu')].every(i=>i.naturalWidth>0)")
        gs.append(boki(h) and 'Pytanie 4 z 12, 18 graczy' in h.inner_text('.nx') and h.get_attribute('.nx .pas', 'style') == '--p:33%' and h.locator('.wm .qi').count() == 1 and h.inner_text('.wm') == 'QUOZ'); shot(h, 'trwa-' + k)
        h.click('.live a[href="#okno/test"]'); h.wait_for_selector('#dlg[open] .hd .ilu'); h.wait_for_timeout(700); gs.append(h.locator('#dlg .go.wide').is_visible()); shot(h, 'okno-' + k)
        h.click('#dlg [data-a=zam]'); h.wait_for_selector('#dlg', state='hidden'); h.wait_for_timeout(600); gs.append(h.evaluate("!location.hash.includes('okno')&&![...document.querySelectorAll('.ilu')].some(e=>e.style.viewTransitionName)"))
    h.unroute('**/*full=1*'); ok(all(gs), 'Galeria ciemna, jasna i japońska: ilustracje, postęp gry, okno otwiera się i zamyka ' + str(gs))
    ok(all(ns), 'Misa, Japonia, Alhambra, Hygge, Plaża: scena z liczbą osób, tekst obok niej'); h.goto(BASE + '#okno/konto'); h.wait_for_selector('#dlg[open]')
    h.click('[data-a="skin:notatki"]'); h.reload(); ok(h.evaluate("document.documentElement.dataset.sk") == 'notatki', 'skórka zostaje po odświeżeniu')
    h.goto(BASE + '#okno/konto'); h.click('[data-a=uczestnik]'); h.wait_for_selector('text=Mam kod'); ok(not h.locator('#bar').is_visible(), 'widok uczestnika bez paska prowadzącego'); shot(h, 'uczestnik-notatki')
    h.click('[data-a=powrot]'); h.wait_for_selector('.bar a'); h.goto(BASE + '#okno/konto'); h.wait_for_selector('#dlg[open]'); h.click('[data-a=wyloguj]'); h.wait_for_selector('text=Mam kod')
    ok(h.evaluate("Object.keys(localStorage).filter(k=>/pin|quoz_prow|quoz_urz/.test(k)).length") == 0, 'wylogowanie usuwa PIN-y')
    # osoba z własnym quizem
    b1 = kontekst(); b1.goto(BASE); b1.evaluate("localStorage.setItem('qz_ab12c_pin','12131213')"); b1.reload(); b1.wait_for_selector('.bar a')
    ok(b1.locator('.live>*').count() == 2 and 'Matura' not in b1.inner_text('body'), 'własny quiz: tylko Quiz i Głosowanie'); b1.click('.live a[href="#okno/quiz"]')
    ok('v2/?q=ab12c#admin/prowadzenie' in b1.get_attribute('#dlg .go', 'href'), 'własny quiz: odnośniki z kodem quizu')
    # komputer i wąski telefon
    d = kontekst(1280, 800); d.goto(BASE); d.evaluate("localStorage.setItem('quoz_prow','1');localStorage.setItem('quoz_nowy_sk','notatki');localStorage.setItem('qp_pin','1213')"); d.reload(); d.wait_for_selector('.trwa'); shot(d, 'komputer'); ok(boki(d), 'komputer: bez przewijania w bok')
    w = kontekst(320, 640); w.goto(BASE); w.evaluate("localStorage.setItem('quoz_prow','1')"); w.reload(); w.wait_for_selector('.bar a')
    ok(all((w.goto(BASE + x), w.wait_for_timeout(120), boki(w))[2] for x in ('#start', '#tresci', '#wyniki', '#szukaj', '#okno/test', '#okno/konto')), '320 px: bez przewijania w bok')
    ok(not errs, 'brak błędów JavaScript: ' + '; '.join(errs)); br.close()
print('Nowy QUOZ: wszystkie testy zaliczone' if not bad else f'Nowy QUOZ: {bad} błędów'); sys.exit(1 if bad else 0)
