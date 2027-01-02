# Nowe Fiszki (nowy/fiszki/): logowanie, mozaika, nauka, zapis na tym samym serwerze co dawna strona, cofanie, luki, wyniki, terminy, Czwórki.
# Tylko serwer Supabase: bash tests/supabase/uruchom.sh moduly (albo „moduly serwer” i ten plik osobno).
# Użycie: python3 tests/e2e_fiszki_nowe.py [http://localhost:8799] [katalog_na_zrzuty]
import json, re, sys, urllib.parse, urllib.request
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8799'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None
def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def adm(**o): return api({'type': 'admin', 'pin': '1213', **o})
def sheet(n): return json.loads(urllib.request.urlopen(BASE + '/__sheet?n=' + urllib.parse.quote(n)).read())
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)
urllib.request.urlopen(BASE + '/__reset').read()
today = datetime.now(ZoneInfo('Europe/Warsaw')).date()   # serwer liczy dni według czasu polskiego
AM, AR = 'Analiza matematyczna 3', 'Analiza rzeczywista i zespolona'
for w in (2, 1, 10):
    for i in range(3): adm(op='csave', deck=f'{AM} / W{w}', f=f'Pytanie {w}.{i} o $x^{i}$?', b=f'Odpowiedź {w}.{i}', h='Wskazówka')
adm(op='csave', deck=f'{AR} / W1', f='Pojęcie: szereg geometryczny', b='Suma')
pid = [r[5] for r in sheet('Karty')[1:] if r[1].startswith('Pojęcie')][0]
adm(op='csave', deck=f'{AR} / KP5', f='Oblicz $2+3$\n===\nOblicz $4+5$', b='Wynik $5$\n---\nKrok A1\n---\nKrok A2\n===\nWynik $9$\n---\nKrok B1\n---\nKrok B2\n@pojecia: ' + pid)
adm(op='csave', deck=f'{AR} / KP6', f='Oblicz (a) $1+1$, (b) $\\pi/2$', b='Wyniki\n@liczby: 2; π/2')
adm(op='gset', name='Studenci', decks=[AM + ' / *', AR + ' / *'])
adm(op='tset', terms=[{'name': 'Kolokwium 3', 'date': str(today + timedelta(5)), 'decks': [AM + ' / W10']}])
POST = lambda n: {r[1]: r for r in sheet('Postępy')[1:] if r[0] == n}
ID = {r[1]: r[5] for r in sheet('Karty')[1:]}

with sync_playwright() as p:
    b = p.chromium.launch(); er = []
    def strona(w=390, h=844, kod='', gmach=False):
        c = b.new_context(viewport={'width': w, 'height': h}, locale='pl-PL'); gmach and c.add_init_script('window.QUOZ_GMACH=1'); g = c.new_page()
        g.on('pageerror', lambda e: er.append(str(e))); g.on('console', lambda m: er.append(m.text) if m.type == 'error' and 'ERR_' not in m.text else None)
        g.goto(BASE + '/nowy/fiszki/' + kod); return g
    def zrzut(g, n):
        ok(g.evaluate('document.documentElement.scrollWidth<=innerWidth'), n + ': bez przewijania w poziomie')
        if SHOTS: g.wait_for_timeout(300); g.screenshot(path=f'{SHOTS}/{n}.png', full_page=True)
    puste = lambda g: g.wait_for_function('JSON.parse(localStorage.getItem("qf_pend")||"[]").length===0')
    g = strona(kod='?k=abc234'); g.wait_for_selector('#lf'); zrzut(g, 'logowanie')
    ok('Co zyskujesz' in g.inner_text('.okon') and 'Co trzeba wiedzieć' in g.inner_text('.okon') and '30 września 2027' in g.inner_text('.okon'), 'pierwsze wejście: plusy i minusy konta')
    ok(g.input_value('#kc') == 'ABC234', 'kod z linku zaproszenia w formularzu')
    g.fill('#nm', 'Ola'); g.fill('#pn', '1234'); g.fill('#pn2', '1235'); g.click('#lb'); ok('różnią' in g.inner_text('#le'), 'dwa różne PIN-y zatrzymane')
    g.fill('#pn2', '1234'); g.click('#lb'); g.wait_for_selector('.k')
    ok(g.locator('.k').count() == 9 and g.locator('.prz button').count() == 2, 'mozaika: kafelek na każdą kartę przedmiotu, dwa przedmioty')
    ok(g.locator('.wyk b').all_inner_texts() == ['W1', 'W2', 'W10'], 'części w kolejności W1, W2, W10')
    ok('Kolokwium 3' in g.inner_text('.term') and 'W10' in g.inner_text('.term'), 'termin kolokwium z zakresem')
    ok('3 karty' in g.inner_text('#uc'), 'limit nowych kart w serii'); zrzut(g, 'mozaika')
    LIN = lambda: g.locator('.sch .li').all_text_contents(); ok(LIN() == ['9', '0', '0', '0', '0', '0'] and '0 z 3 kart' in g.inner_text('.term'), 'linia pudełek: wszystkie karty nowe, w terminie liczba kart w planie')
    g.click(f'[data-c="{AM} / W2"]'); ok(g.locator('.k.cicho').count() == 6, 'wybór W2: pozostałe kafelki przygaszone'); ok('Wybrane: W2' in g.inner_text('.wybr') and g.locator('.wybor [aria-pressed=false]').count() == 2, 'wybrana część nazwana na pasku, pozostałe przygaszone')
    g.click('#caly'); ok(g.locator('.wyk [aria-pressed=true]').count() == 3 and g.locator('.k.cicho').count() == 0 and 'Wybrane wszystkie: 3' in g.inner_text('.wybr'), '„Wszystkie” zaznacza każdą część')
    g.reload(); g.wait_for_selector('.k'); ok(g.locator('.wyk [aria-pressed=true]').count() == 3, 'zaznaczenie wszystkich zapamiętane'); g.click(f'[data-c="{AM} / W2"]'); ok(g.locator('.wyk [aria-pressed=true]').count() == 2, 'dotknięcie odznacza jedną część'); g.click(f'[data-c="{AM} / W2"]')
    ok(g.locator('.wyk [aria-pressed=true]').count() == 3, 'zaznaczanie po jednej aż do wszystkich: wszystkie mają ramkę'); g.click('#caly'); ok(g.locator('.wyk [aria-pressed=true]').count() == 0 and 'Cały przedmiot' in g.inner_text('.wybr'), '„Wyczyść” wraca do całego przedmiotu bez zaznaczeń'); g.click(f'[data-c="{AM} / W2"]')
    ok(json.loads(g.evaluate(f'localStorage.getItem("qf_off|{AM}")')) == ['W1', 'W10'], 'wybór części zapisany tak jak w dawnych Fiszkach')
    # nauka z W2: wiem, zgaduję i wiem, nie wiem
    g.click('#uc'); g.wait_for_selector('#cf'); ok(g.inner_text('#czk') == 'W2' and g.inner_text('#lic') == '1 z 3', 'seria z wybranej części'); zrzut(g, 'pytanie')
    pyt = lambda: re.search(r'Pytanie \d+\.\d', g.inner_text('.fc .face >> nth=0')).group()
    q1 = pyt(); g.click('#hb'); ok('Wskazówka' in g.inner_text('.hint'), 'podpowiedź'); g.click('#cf [data-p="2"]'); g.wait_for_selector('[data-r]'); zrzut(g, 'odpowiedz')
    ok('za 2 dni' in g.inner_text('[data-r=ok]'), 'termin powrotu przy ocenie „Wiem”')
    g.click('[data-r=ok]'); g.wait_for_selector('#un'); ok('do pudełka 2' in g.inner_text('.ruch'), 'po ocenie widać, dokąd trafiła karta')
    ok(g.evaluate('JSON.parse(localStorage.qf_pend).length') == 1, 'ocena czeka w kolejce, dopóki można ją cofnąć')
    g.click('#un'); g.wait_for_selector('[data-r]'); ok(pyt() == q1 and g.evaluate('JSON.parse(localStorage.qf_pend).length') == 0, 'cofnięcie oceny')
    g.click('[data-r=ok]'); g.wait_for_selector('#cf'); q2 = pyt(); g.click('#cf [data-p="0"]'); ok('jutro' in g.inner_text('[data-r=ok]'), '„Zgaduję” i „Wiem”: karta wróci jutro')
    g.click('[data-r=ok]'); g.wait_for_selector('#cf'); q3 = pyt(); g.keyboard.press('3'); g.wait_for_selector('[data-r]'); g.keyboard.press('1')
    g.wait_for_selector('#od'); ok('jeszcze raz' in g.inner_text('.tag'), 'nieznana karta wraca w tej samej serii'); g.click('#od'); g.click('[data-r=ok]')
    g.wait_for_selector('.pole3'); ok(g.locator('.pole3 b').all_inner_texts() == ['2', '0', '1'], 'podsumowanie: 2 wiem, 0 prawie, 1 nie wiem')
    ok(LIN() == ['0', '2', '1', '0', '0', '0'] and 'Nowe w planie: 3' in g.inner_text('main'), 'koniec serii: miejsce kart na linii pudełek')
    ok('Do powtórzenia' in g.inner_text('main') and 'pewność była większa' in g.inner_text('main'), 'karty do powtórzenia i pewność bez pokrycia'); zrzut(g, 'koniec')
    puste(g); P = POST('ola'); full = {k.split(' o ')[0]: v for k, v in ID.items()}
    ok(P[full[q1]][3] == 2 and P[full[q1]][4] == str(today + timedelta(2)), 'serwer: „Wiem” daje pudełko 2 i powtórkę za 2 dni')
    ok(P[full[q2]][3] == 1 and P[full[q2]][4] == str(today + timedelta(1)) and P[full[q3]][6] == 1, 'serwer: zgadnięte wraca jutro, pomyłka policzona')
    lok = g.evaluate('document.querySelector("#bk").click(),[...document.querySelectorAll(".k:not(.cicho)")].map(x=>x.getAttribute("fill"))'); g.reload(); g.wait_for_selector('.k')
    ok(lok == g.evaluate('[...document.querySelectorAll(".k:not(.cicho)")].map(x=>x.getAttribute("fill"))') and len(set(lok)) >= 2, 'barwy kafelków po serii takie same jak po wczytaniu z serwera')
    ok('Na dziś zrobione' in g.inner_text('#uc') and g.is_disabled('#uc'), 'po serii nic nie zostało na dziś')
    # pojedynczy kafelek poza planem: „Wiem” nie zmienia terminu
    k = g.evaluate('[...document.querySelectorAll(".k:not(.cicho)")][0].dataset.k'); g.click(f'.k[data-k="{k}"]'); g.wait_for_selector('#cf'); g.click('#cf [data-p="2"]')
    ok('bez zmian' in g.inner_text('[data-r=ok]'), 'karta otwarta z kafelka przed terminem: plan bez zmian'); g.click('[data-r=ok]'); g.wait_for_selector('.pole3'); puste(g)
    ok({k: v[4] for k, v in POST('ola').items()} == {k: v[4] for k, v in P.items()}, 'serwer: terminy bez zmian')
    # przerwana seria i brak sieci: ocena zostaje na urządzeniu, dawna strona ją zapisuje
    g.click('#bk'); g.click(f'[data-c="{AM} / W2"]'); g.wait_for_selector('#mi'); g.click('#mi'); g.wait_for_selector('#cf')
    g.context.set_offline(True); g.click('#cf [data-p="1"]'); g.click('[data-r=almost]'); g.wait_for_selector('#un'); g.go_back(); g.wait_for_selector('.k'); g.wait_for_timeout(300)
    cz = g.evaluate('JSON.parse(localStorage.qf_pend)'); przed = POST('ola')
    ok(len(cz) == 1, 'bez sieci odpowiedź czeka na urządzeniu'); g.context.set_offline(False)
    g.goto(BASE + '/fiszki/'); g.wait_for_selector('.subj'); puste(g)
    # seria przeplatana jest losowa, więc karta mogła być już wcześniej oceniona: sprawdzamy tę właśnie odpowiedź, nie liczbę kart
    po = POST('ola')[cz[0]['id']]; ok(po[8] == cz[0]['sid'] and po[5] == (przed[cz[0]['id']][5] if cz[0]['id'] in przed else 0) + 1, 'dawne Fiszki: to samo konto bez logowania, odpowiedź sprzed utraty sieci zapisana dokładnie raz')
    g.goto(BASE + '/nowy/fiszki/'); g.wait_for_selector('.k')
    # dwie otwarte karty przeglądarki bez sieci: żadna nie nadpisuje odpowiedzi drugiej
    g2 = g.context.new_page(); g2.goto(BASE + '/nowy/fiszki/'); g2.wait_for_selector('.k'); g.context.set_offline(True)
    for x, n in ((g, 0), (g2, 1)):
        x.bring_to_front(); x.locator('.k').nth(n).click(); x.wait_for_selector('#cf'); x.click('#cf [data-p="1"]'); x.click('[data-r=almost]'); x.wait_for_selector('.pole3')
    cz = g.evaluate('JSON.parse(localStorage.qf_pend)'); ok(len(cz) == 2 and len({c['sid'] for c in cz}) == 2, 'dwie karty przeglądarki: obie odpowiedzi czekają')
    g.context.set_offline(False); g2.close(); g.bring_to_front(); g.reload(); g.wait_for_selector('.k'); puste(g); po = POST('ola')
    ok(all(po[c['id']][8] == c['sid'] for c in cz), 'dwie karty przeglądarki: obie odpowiedzi zapisane na serwerze')
    g.goto(BASE + '/nowy/fiszki/'); g.wait_for_selector('.k')
    # ARiZ: grupy części, kroki z luką, pojęcie po błędzie, wyniki liczbowe
    g.click('.prz button >> nth=1'); g.wait_for_selector('[data-g]'); ok(g.locator('.gru h2').all_inner_texts() == ['Karty pracy', 'Wykłady'], 'części w grupach'); zrzut(g, 'ariz')
    g.click('[data-g="Karty pracy"]'); ok(g.locator('.wyk [aria-pressed=true]').count() == 2, '„tylko te” zaznacza karty pracy')
    g.click(f'[data-c="{AR} / KP6"]'); g.click('#uc'); g.wait_for_selector('#wa'); ok('wariant' in g.inner_text('.tag'), 'karta z wariantami i polem na wynik')
    g.fill('#wa', '5'); g.click('#cf [data-p="1"]'); ok('Twój wynik' in g.inner_text('.fc') and 'Krok' in g.inner_text('.fc'), 'wynik obok odpowiedzi i kroki'); g.click('[data-r=bad]')
    ok('Pojęcie' in g.inner_text('.tag'), 'po błędzie karta pojęcia'); g.click('#cf [data-p="1"]'); g.click('[data-r=ok]')
    ok('samodzielnie' in g.inner_text('.hole'), 'karta wraca z luką'); g.click('#od'); g.click('[data-r=ok]'); g.wait_for_selector('.pole3'); g.click('#bk')
    g.click(f'[data-c="{AR} / KP5"]'); g.click(f'[data-c="{AR} / KP6"]'); g.click('#uc'); g.wait_for_selector('[data-wn]'); g.click('#cf [data-p="2"]')
    ok('Wpisz liczbę' in g.inner_text('#wnm') and g.locator('[data-r]').count() == 0, 'bez wyników kroków odpowiedź się nie odsłania')
    g.fill('[data-wn="0"]', '2'); g.fill('[data-wn="1"]', '3π/2'); zrzut(g, 'wyniki'); g.click('#cf [data-p="2"]'); ok(g.locator('.nck.y').count() == 1 and g.locator('.nck.n').count() == 1, 'sprawdzenie wyników kroków'); g.click('#ex')
    # Czwórki
    g.goto(BASE + '/nowy/fiszki/#czworki'); g.reload(); g.wait_for_selector('.gra'); ok(g.locator('.gra').count() == 6, 'zagadki do przedmiotów uczestnika'); zrzut(g, 'czworki')
    for z in g.evaluate('ZAG.map(z=>z.id)'):
        g.evaluate(f'location.hash="czworki-{z}"'); g.wait_for_selector('[data-t]'); g.wait_for_timeout(120)
        zle = g.evaluate('[...document.querySelectorAll(".cz button")].filter(b=>{const s=b.firstElementChild.getBoundingClientRect(),r=b.getBoundingClientRect();return s.left<r.left||s.right>r.right||s.top<r.top||s.bottom>r.bottom}).length')
        ok(g.locator('[data-t]').count() == 16 and zle == 0 and g.locator('.katex-error').count() == 0, f'Czwórki „{z}”: 16 kafelków, treść się mieści'); zrzut(g, 'czworki-' + z)
    for j in (0, 1, 2, 4): g.click(f'[data-t="{j}"]')
    g.click('#sp'); ok('Trzy z tych' in g.inner_text('#ko'), 'trzy z czterech: podpowiedź bez kary')
    g.click('[data-t="4"]'); g.click('[data-t="3"]'); g.click('#sp'); g.wait_for_selector('.rz'); ok(g.locator('[data-t]').count() == 12, 'grupa znaleziona')
    for k in (1, 2, 3):
        for j in range(4): g.click(f'[data-t="{4*k+j}"]')
        g.click('#sp')
    ok('Wszystkie cztery' in g.inner_text('#ko'), 'zagadka rozwiązana'); zrzut(g, 'czworki-koniec'); g.click('text=Inne zagadki'); g.wait_for_selector('.gra em')
    ok(g.locator('.gra em').count() == 1, 'rozwiązana zagadka oznaczona na liście')
    # Jak działa plan: schemat, próba przesuwania karty, wyłącznik linii
    g.click('#n a >> nth=0'); g.wait_for_selector('.lin'); g.click('.lin a'); g.wait_for_selector('#proba'); ok('wpisuje prowadzący' in g.inner_text('.termin'), 'plan: kto wpisuje kolokwium')
    for o, t in (('ok', 'Pudełko 2. Karta wróci za 2 dni'), ('ok', 'Pudełko 3. Karta wróci za 4 dni'), ('almost', 'Pudełko 3, bez zmian. Karta wróci jutro'), ('bad', 'Pudełko 1. Karta wróci jutro')):
        g.click(f'[data-o={o}]'); ok(t in g.inner_text('#wynik'), 'plan, próba: ' + t)
    zrzut(g, 'plan'); g.click('#n a >> nth=2'); g.wait_for_selector('#lpo'); g.uncheck('#lpo'); g.click('#n a >> nth=0'); g.wait_for_selector('.k'); ok(g.locator('.lin').count() == 0 and g.locator('a[href="#plan"]').count() == 1, 'linię pudełek można wyłączyć, schemat zostaje')
    g.click('#n a >> nth=2'); g.check('#lpo'); g.click('#n a >> nth=0'); g.wait_for_selector('.lin')
    # Przejście do QUOZ: mozaika jako witraż w gmachu, powrót w to samo miejsce
    cisza = lambda q: q.wait_for_function('!document.querySelector("#bud.jedzie,.duch")')
    ok(g.locator('.dobud').count() == 0 and g.get_attribute('.marka', 'href') == '../', 'przejście do QUOZ wyłączone: bez przycisku, znak QUOZ jak dotąd')
    g.evaluate('location.hash="budynek"'); g.wait_for_timeout(200); ok(g.locator('#bud').count() == 0 and g.locator('.k').count() > 0, 'przejście wyłączone: adres budynku pokazuje karty')
    g.context.add_init_script('window.QUOZ_GMACH=1'); g.evaluate('location.hash="karty"'); g.reload(); g.wait_for_selector('.dobud')   # dalej przejście włączone
    ok(g.get_attribute('.marka', 'href') == '#budynek', 'znak QUOZ uczestnika pokazuje budynek'); g.evaluate('document.querySelector(".dobud").addEventListener("click",()=>window.YK=scrollY)'); g.evaluate('scrollTo(0,document.documentElement.scrollHeight-innerHeight-60)'); g.wait_for_timeout(150); g.click('.dobud'); g.wait_for_selector('#bud'); y = g.evaluate('YK')   # przewinięcie z chwili dotknięcia
    if SHOTS:
        for i in range(4): g.screenshot(path=f'{SHOTS}/budynek-ruch{i}.png'); g.wait_for_timeout(300)
    cisza(g); zrzut(g, 'budynek'); adr = g.eval_on_selector_all('.pok a', 'e=>e.map(a=>a.href)')
    ok(len(adr) == 8 and g.evaluate('document.querySelector("#gma img").naturalWidth') > 2000 and g.locator('#wit .k').count() > 0 and not g.is_visible('#n'), 'budynek: gmach z mozaiką studenta w witrażu i osiem pokojów'); ok(not any(re.search('#(admin|host)', a) for a in adr), 'budynek nie prowadzi do paneli')
    for a in adr:
        ok(g.request.get(a).status == 200, 'pokój istnieje: ' + a.split('/', 3)[3])
    g.click('.wro .go'); g.wait_for_selector('.dobud'); ok(abs(g.evaluate('scrollY') - y) < 3, 'powrót do kart w to samo miejsce'); cisza(g); g.evaluate('scrollTo(0,0)')
    g.click('.marka'); g.wait_for_selector('#bud'); g.go_back(); g.wait_for_selector('.dobud'); ok(True, 'Wstecz w przeglądarce wraca do kart')
    cisza(g); g.emulate_media(reduced_motion='reduce'); g.click('.dobud'); g.wait_for_selector('#bud'); ok(g.locator('.jedzie,.duch').count() == 0 and g.evaluate('document.getAnimations().length') == 0, 'ograniczenie ruchu: budynek od razu, bez animacji')
    g.reload(); g.wait_for_selector('#bud'); g.click('#wit'); g.wait_for_selector('.dobud'); ok(True, 'budynek działa po odświeżeniu strony'); g.emulate_media(reduced_motion='no-preference')
    # Postępy, wylogowanie, wygląd
    rysunek = lambda z: g.evaluate(f'(()=>{{const e=document.querySelector(".mot"),d=document.createElement("div");d.innerHTML=`<svg>${{{z}[e.dataset.m]()}}</svg>`;return d.firstChild.innerHTML===e.innerHTML}})()')
    g.click('#n a >> nth=2'); g.wait_for_selector('#pwo'); zrzut(g, 'postepy'); ok(LIN()[2] != '0' or LIN()[1] != '0', 'Postępy: linia pudełek przedmiotu'); g.uncheck('#pwo'); g.click('#tlo'); ok(g.locator('#wyg [aria-pressed=true]').inner_text() == 'Smart', 'Smart jest skórką domyślną')
    g.click('[data-w=ciemne]'); ok(rysunek('MOT') and g.evaluate('localStorage.qf_tlo') == 'ciemne', 'Galeria do wyboru, z własnymi rysunkami'); g.click('[data-w=smart]')
    ok(rysunek('SMART'), 'Smart: rysunki zmieniają się od razu'); ok(g.evaluate('Object.keys(MOT).every(k=>SMART[k])&&SMART_OG.every(k=>SMART[k])'), 'Smart: rysunek każdego motywu')
    g.click('[data-w=morska]'); zrzut(g, 'wyglad'); g.click('h1'); ok(not g.is_visible('#wyg'), 'wybór wyglądu zamyka się po dotknięciu obok')
    g.click('#n a >> nth=0'); g.wait_for_selector('.k'); a = g.get_attribute('.k', 'fill'); zrzut(g, 'morska-mozaika'); g.click('.marka'); g.wait_for_selector('#bud'); cisza(g); zrzut(g, 'morska-budynek'); g.click('#wit'); g.wait_for_selector('.dobud'); cisza(g); g.click('#ws'); g.wait_for_selector('#od'); zrzut(g, 'morska-pytanie'); g.click('#od'); zrzut(g, 'morska-odpowiedz'); g.click('#ex')
    g.goto(BASE + '/nowy/fiszki/#czworki-wymiar'); g.reload(); g.wait_for_selector('[data-t]'); ok(g.evaluate('document.documentElement.dataset.tlo') == 'morska', 'Morska zapamiętana na urządzeniu'); zrzut(g, 'morska-czworki')
    g.click('.kolko'); g.wait_for_selector('.gra'); zrzut(g, 'morska-lista'); g.click('#n a >> nth=0'); g.wait_for_selector('.k'); g.click('#tlo'); g.click('[data-w=jasne]')
    ok(g.get_attribute('.k', 'fill') != a and g.evaluate('document.documentElement.dataset.tlo') == 'jasne', 'Galeria jasna: kafelki od razu w nowych barwach'); g.click('h1'); g.click('#n a >> nth=2'); g.wait_for_selector('#pwo')
    g.click('#n a >> nth=0'); g.wait_for_selector('.k'); zrzut(g, 'mozaika-jasna'); g.click('#ws'); g.wait_for_selector('#od'); ok(g.locator('#cf').count() == 0, 'bez oceny pewności, gdy jest wyłączona'); g.click('#ex')
    g.click('#n a >> nth=2'); g.click('#lo'); g.wait_for_selector('#lf'); ok(g.evaluate('!localStorage.qf_pin'), 'wylogowanie usuwa PIN z urządzenia')
    g.fill('#nm', 'Ola'); g.fill('#pn', '9999'); g.click('#lb'); g.wait_for_function("document.getElementById('le').textContent.length>0"); ok('PIN jest błędny' in g.inner_text('#le'), 'zły PIN odrzucony')
    d = strona(1280, 860, gmach=True); d.fill('#nm', 'Ola'); d.fill('#pn', '1234'); d.click('#lb'); d.wait_for_selector('.k'); zrzut(d, 'komputer'); d.click('.marka'); d.wait_for_selector('#bud'); cisza(d); zrzut(d, 'komputer-budynek'); d.click('#wit'); d.wait_for_selector('.dobud'); cisza(d)
    # Prowadzący: sam PIN panelu, bez pseudonimu i bez zapisu
    ok(d.locator('#jp').count() == 0, 'uczestnik nie widzi wejścia prowadzącego'); przed = len(sheet('Postępy')), len(adm(op='access')['users'])
    h = strona(); h.wait_for_selector('#lf'); ok(h.locator('#jp').count() == 0 and h.locator('#pf').count() == 0, 'formularz logowania bez wejścia prowadzącego poza jego urządzeniem')
    h.evaluate('localStorage.quoz_prow="1"'); h.reload(); h.wait_for_selector('#pf'); ok(h.locator('#nm').count() == 0, 'urządzenie prowadzącego: pyta tylko o PIN'); zrzut(h, 'prowadzacy-pin')
    h.fill('#ap', '99999999'); h.click('#pb'); h.wait_for_function("document.getElementById('pe').textContent.length>0"); ok('Błędny PIN' in h.inner_text('#pe') and h.evaluate('!localStorage.qf_apin'), 'zły PIN odrzucony i niezapamiętany')
    h.click('#ju'); h.wait_for_selector('#lf'); h.click('#jp'); h.fill('#ap', '1213'); h.click('#pb'); h.wait_for_selector('.k'); ok(h.get_attribute('.marka', 'href') == '../', 'znak QUOZ prowadzącego wraca na stronę startową'); ok('Podgląd prowadzącego' in h.inner_text('.tyt') and h.locator('#wtal').count() == 1, 'podgląd wszystkich przedmiotów'); zrzut(h, 'prowadzacy-mozaika')
    h.click('#uc'); h.wait_for_selector('#cf'); h.click('#cf [data-p="2"]'); h.click('[data-r=ok]'); h.wait_for_selector('#un'); h.click('#un'); h.wait_for_selector('[data-r]'); h.click('[data-r=bad]'); h.click('#ex'); h.wait_for_selector('#bk')
    ok(h.evaluate('!Object.keys(localStorage).some(k=>/^qf_(pend|name|gap|var|czw)/.test(k))'), 'podgląd nie zostawia odpowiedzi na urządzeniu'); h.click('#n a >> nth=2'); h.wait_for_selector('#ku'); zrzut(h, 'prowadzacy-postepy')
    h.reload(); h.wait_for_selector('#ku'); ok(True, 'zapamiętany PIN: podgląd bez ponownego pytania')
    h.click('#ku'); h.fill('#nm', 'Ola'); h.fill('#pn', '1234'); h.click('#lb'); h.wait_for_selector('.k'); ok('Podgląd' not in h.inner_text('.tyt'), 'z podglądu można przejść na konto uczestnika')
    h.evaluate('localStorage.removeItem("qf_name");localStorage.qf_apin="99999999"'); h.reload(); h.wait_for_selector('#pf'); ok(h.evaluate('!localStorage.qf_apin'), 'nieaktualny PIN skasowany, bez ponawiania')
    h.goto(BASE + '/nowy/fiszki/?k=abc234'); h.wait_for_selector('#kc'); ok(True, 'link zaproszenia otwiera zakładanie konta także u prowadzącego')
    ok((len(sheet('Postępy')), len(adm(op='access')['users'])) == przed, 'podgląd nie zmienia danych na serwerze')
    # Wybór talii przy wielu przedmiotach: okno z listą, bez przewijania w bok; telefon z dotykiem, potem mysz i klawiatura
    for w in range(11, 23): adm(op='csave', deck=f'{AM} / W{w}', f=f'Pytanie {w}?', b='Odpowiedź')
    for t in ('Żeglarstwo', 'Rachunek prawdopodobieństwa', 'Przewodnik po najdłuższych nazwach talii / Część pierwsza', 'Algebra liniowa', 'Angielski', 'Mechanika', 'Topologia'): adm(op='csave', deck=t, f='Pytanie?', b='Odpowiedź')
    TAL, WYB = '.tal button', lambda q: q.inner_text('#wtal b')
    def prowadzacy(w, h, dotyk):
        c = b.new_context(viewport={'width': w, 'height': h}, locale='pl-PL', has_touch=dotyk, is_mobile=dotyk); c.add_init_script('localStorage.quoz_prow="1"'); q = c.new_page(); q.on('pageerror', lambda e: er.append(str(e)))
        q.goto(BASE + '/nowy/fiszki/'); q.fill('#ap', '1213'); q.click('#pb'); q.wait_for_selector('#wtal'); q.wait_for_selector('.k'); return q
    WBOK = '[...document.querySelectorAll("main *,dialog,dialog *")].filter(e=>e.scrollWidth>e.clientWidth+1&&/auto|scroll/.test(getComputedStyle(e).overflowX)).length'
    t = prowadzacy(320, 568, True); zrzut(t, 'talie-telefon'); t.tap('#wtal'); N = t.locator(TAL).count(); ok(N >= 9 and t.evaluate(WBOK) == 0, f'wybór talii: {N} pozycji w oknie, nic nie przewija się w bok')
    if SHOTS: t.screenshot(path=f'{SHOTS}/talie-okno-telefon.png')
    for n in range(N):
        if n: t.tap('#wtal')
        x = t.locator(TAL).nth(n); nz = x.locator('b').inner_text(); x.tap(); t.wait_for_function('!document.querySelector("dialog")') if n else t.keyboard.press('Escape'); t.wait_for_selector('.k'); ok(WYB(t) == nz, 'dotyk: wybrana talia ' + nz)
    t.tap('#wtal'); ok(t.evaluate('(r=>r.top>=0&&r.bottom<=innerHeight)(document.querySelector(".tal [aria-pressed=true]").getBoundingClientRect())'), 'okno otwiera się na wybranej talii, także ostatniej'); t.tap('dialog .kolko'); t.wait_for_selector('dialog', state='detached'); ok(True, 'okno zamyka się krzyżykiem')
    t.tap('#wtal'); t.locator(TAL, has_text='AM3').tap(); t.wait_for_function('document.querySelectorAll(".wyk button").length===15'); ok(t.evaluate(WBOK) == 0, 'wykłady do W22 w siatce, bez przewijania w bok'); zrzut(t, 'wyklady-telefon')
    t = prowadzacy(1280, 800, False); t.click('#wtal'); t.locator(TAL, has_text='Topologia').click(); t.wait_for_function('!document.querySelector("dialog")'); ok(WYB(t) == 'Topologia' and t.evaluate('document.activeElement.id') == 'wtal', 'mysz: wybrana talia, fokus wraca na przycisk')
    t.keyboard.press('Enter'); t.wait_for_selector('dialog'); ok(t.evaluate('document.activeElement.getAttribute("aria-pressed")') == 'true', 'klawiatura: okno zaczyna od wybranej talii'); t.wait_for_timeout(100)
    if SHOTS: t.screenshot(path=f'{SHOTS}/talie-okno-komputer.png')
    t.keyboard.press('Shift+Tab'); nz = t.evaluate('document.activeElement.querySelector("b").textContent'); t.keyboard.press('Enter'); t.wait_for_function('!document.querySelector("dialog")'); ok(WYB(t) == nz != 'Topologia', 'klawiatura: wybrana talia ' + nz)
    t.click('#wtal'); t.locator(TAL, has_text='AM3').click(); t.wait_for_selector('.wyk button'); t.locator('.wyk button').nth(2).focus(); t.keyboard.press('Enter'); ok(t.evaluate('document.activeElement.dataset.c&&document.activeElement.getAttribute("aria-pressed")') == 'true', 'klawiatura: po wyborze wykładu fokus zostaje na nim'); nz = WYB(t)
    t.click('#wtal'); t.mouse.click(8, 8); t.wait_for_selector('dialog', state='detached'); ok(WYB(t) == nz, 'dotknięcie obok okna niczego nie zmienia')
    ok(not er, 'bez błędów w konsoli: ' + '; '.join(er)); b.close()
print('Nowe Fiszki: wszystkie sprawdzenia przeszły.')
