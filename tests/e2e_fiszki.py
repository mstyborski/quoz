# Q Fiszki: logowanie, sesja nauki, zapis postępów (Leitner), odporność na zerwane połączenie,
# panel prowadzącego i import z quizu. Mock: GS=fiszki/apps_script.gs FIX=tests/fiszki_fixture.json node tests/server.js 8789
# Użycie: python3 tests/e2e_fiszki.py [http://localhost:8789] [katalog_na_zrzuty]
# KATEX=<katalog z katex/dist> podaje KaTeX lokalnie zamiast z CDN (inaczej wzory zostają jako tekst).
import json, os, sys, urllib.request
from datetime import date, timedelta
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8789'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None
KATEX = os.environ.get('KATEX')
QQ = os.environ.get('QQ_DENO')   # serwer Supabase (redakcja talii w panelu)

def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def sheet(n): return json.loads(urllib.request.urlopen(BASE + '/__sheet?n=' + urllib.parse.quote(n)).read())
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

import urllib.parse
urllib.request.urlopen(BASE + '/__reset').read()
today = date.today()

# --- API ---
ok(api({'type': 'login', 'name': 'Ala', 'pin': '12'})['ok'] == 0, 'za krótki PIN odrzucony')
r = api({'type': 'login', 'create': 1, 'name': 'Ala', 'pin': '1234', 'uid': 's123'})
ok(r['ok'] == 0 and r.get('needCode') == 1, 'nowe konto bez kodu zaproszenia odrzucone')
ok(api({'type': 'login', 'create': 1, 'name': 'Ala', 'pin': '1234', 'code': 'ZZZ999'})['ok'] == 0, 'błędny kod zaproszenia odrzucony')
r = api({'type': 'login', 'create': 1, 'name': 'Ala', 'pin': '1234', 'uid': 's123', 'code': 'abc-234'})
ok(r['ok'] and r['created'] == 1, 'konto zakładane z kodem grupy (wielkość liter i myślniki bez znaczenia)')
ok([d['name'] for d in r['decks']] == ['RR2'] and r['decks'][0]['n'] == 4, 'grupa widzi tylko swoje talie, bez kart wyłączonych')
ok(api({'type': 'load', 'name': 'Ala', 'pin': '1234', 'deck': 'Inna'})['ok'] == 0, 'talia innej grupy niedostępna')
ok(sheet('Uczestnicy')[1][6:8] == ['Studenci', 'TAK'], 'uczestnik zapisany z grupą')
ok(api({'type': 'login', 'create': 1, 'name': ' ala ', 'pin': '9999'})['ok'] == 0, 'zajęty pseudonim z innym PIN-em odrzucony')
ok(all(row[5] for row in sheet('Karty')[1:]), 'karty dostały identyfikatory w arkuszu')
ok('1234' not in json.dumps(sheet('Uczestnicy')), 'PIN nie jest zapisany jawnie')

L = api({'type': 'load', 'name': 'Ala', 'pin': '1234', 'deck': 'RR2'})
ids = [c['id'] for c in L['cards']]
s = api({'type': 'sync', 'name': 'Ala', 'pin': '1234', 'items': [{'id': ids[0], 'r': 'ok', 'sid': 'A'}, {'id': ids[1], 'r': 'bad', 'sid': 'A'}, {'id': ids[2], 'r': 'almost', 'sid': 'A'}]})
ok(s['saved'] == 3, 'zapis trzech odpowiedzi')
s = api({'type': 'sync', 'name': 'Ala', 'pin': '1234', 'items': [{'id': ids[0], 'r': 'ok', 'sid': 'A'}]})
ok(s['saved'] == 0, 'ponowne wysłanie tej samej sesji ignorowane')
P = {row[1]: row for row in sheet('Postępy')[1:]}
ok(P[ids[0]][3] == 2 and P[ids[0]][4] == str(today + timedelta(2)), 'wiem: nowa karta do pudełka 2, powtórka za 2 dni')
ok(P[ids[1]][3] == 1 and P[ids[1]][4] == str(today + timedelta(1)) and P[ids[1]][6] == 1, 'nie wiem: pudełko 1, pomyłka policzona')
ok(P[ids[2]][3] == 1 and P[ids[2]][4] == str(today + timedelta(1)), 'prawie: powtórka jutro')
api({'type': 'sync', 'name': 'Ala', 'pin': '1234', 'items': [{'id': ids[0], 'r': 'ok', 'sid': 'B'}]})
P = {row[1]: row for row in sheet('Postępy')[1:]}
ok(P[ids[0]][3] == 3 and P[ids[0]][4] == str(today + timedelta(4)), 'druga sesja: pudełko 3, powtórka za 4 dni')
api({'type': 'sync', 'name': 'Ala', 'pin': '1234', 'items': [{'id': ids[0], 'r': 'ok', 'sid': 'F', 'free': 1}]})
P = {row[1]: row for row in sheet('Postępy')[1:]}
ok(P[ids[0]][3] == 3 and P[ids[0]][4] == str(today + timedelta(4)) and P[ids[0]][5] == 3, 'nauka dowolna, wiem: pudełko i termin bez zmian, odpowiedź policzona')
ok(api({'type': 'sync', 'name': 'Ala', 'pin': '0000', 'items': []}).get('relogin') == 1, 'zły PIN przy zapisie wymaga logowania')

A = api({'type': 'admin', 'pin': '1213', 'op': 'stats', 'deck': 'RR2'})['stats']
ala = A['people'][0]
ok(ala['name'] == 'Ala' and ala['uid'] == 's123' and ala['seen'] == 3 and ala['fresh'] == 1, 'statystyki uczestnika')
ok(A['hard'][0]['id'] == ids[1] and A['hard'][0]['err'] == 100, 'najtrudniejsza karta na górze')
api({'type': 'sync', 'name': 'Ala', 'pin': '1234', 'items': [{'id': ids[3], 'r': 'ok', 'sid': 'F', 'free': 1}, {'id': ids[0], 'r': 'bad', 'sid': 'G', 'free': 1}]})
P = {row[1]: row for row in sheet('Postępy')[1:]}
ok(P[ids[3]][3] == 1 and P[ids[3]][4] == str(today + timedelta(1)), 'nauka dowolna: nowa karta do pudełka 1')
ok(P[ids[0]][3] == 1 and P[ids[0]][4] == str(today + timedelta(1)), 'nauka dowolna, nie wiem: pudełko 1')
ok(api({'type': 'admin', 'pin': 'zly', 'op': 'load'})['error'] == 'pin', 'panel wymaga PIN-u')
A2 = api({'type': 'admin', 'pin': '1213', 'op': 'uset', 'key': 'ala', 'on': False})
ok(A2['ok'] and not A2['users'][0]['on'], 'panel: blokada uczestnika')
ok(api({'type': 'login', 'name': 'Ala', 'pin': '1234'})['ok'] == 0 and api({'type': 'load', 'name': 'Ala', 'pin': '1234', 'deck': 'RR2'}).get('relogin') == 1, 'zablokowany uczestnik nie wejdzie ani nie wczyta talii')
api({'type': 'admin', 'pin': '1213', 'op': 'uset', 'key': 'ala', 'on': True})
ok(api({'type': 'login', 'name': 'Ala', 'pin': '1234'})['ok'] == 1, 'odblokowanie przywraca dostęp')
api({'type': 'admin', 'pin': '1213', 'op': 'gset', 'name': 'Rodzina', 'on': False})
ok(api({'type': 'login', 'create': 1, 'name': 'Ola', 'pin': '1111', 'code': 'XYZ789'})['ok'] == 0, 'kod nieaktywnej grupy nie działa')
api({'type': 'admin', 'pin': '1213', 'op': 'gset', 'name': 'Rodzina', 'on': True})
G = api({'type': 'admin', 'pin': '1213', 'op': 'gset', 'name': 'Rodzina', 'newCode': 1})
newc = [g['code'] for g in G['groups'] if g['name'] == 'Rodzina'][0]
ok(newc != 'XYZ789' and api({'type': 'login', 'create': 1, 'name': 'Ola', 'pin': '1111', 'code': 'XYZ789'})['ok'] == 0, 'nowy kod unieważnia stary')
r = api({'type': 'login', 'create': 1, 'name': 'Ola', 'pin': '1111', 'code': newc})
ok(r['ok'] and [d['name'] for d in r['decks']] == ['Inna'], 'rodzina z nowym kodem widzi swoją talię')
G = api({'type': 'admin', 'pin': '1213', 'op': 'gadd', 'name': 'Rocznik 2026'})
ok(any(g['name'] == 'Rocznik 2026' and len(g['code']) == 6 for g in G['groups']), 'panel: nowa grupa z kodem')
ok(api({'type': 'admin', 'pin': '1213', 'op': 'uset', 'key': 'ola', 'group': ''})['users'][-1]['group'] == '', 'konto bez grupy (wszystkie talie)')
ok([d['name'] for d in api({'type': 'login', 'name': 'Ola', 'pin': '1111'})['decks']] == ['RR2', 'Inna'], 'konto bez grupy widzi wszystkie talie')
# usunięcie uczestnika w panelu: konto i postępy znikają, można założyć konto od nowa
if QQ:
    rz = api({'type': 'login', 'create': 1, 'name': 'Zenon', 'pin': '5555', 'code': newc})
    lz = api({'type': 'load', 'name': 'Zenon', 'pin': '5555', 'deck': 'Inna'})
    api({'type': 'sync', 'name': 'Zenon', 'pin': '5555', 'items': [{'id': lz['cards'][0]['id'], 'r': 'ok', 'sid': 'z1'}]})
    U = api({'type': 'admin', 'pin': '1213', 'op': 'udel', 'key': 'zenon'})
    ok(U.get('ok') == 1 and not any(u['key'] == 'zenon' for u in U['users']) and 'Zenon' in U['msg'], 'panel: usunięcie uczestnika')
    ok(api({'type': 'login', 'name': 'Zenon', 'pin': '5555'})['ok'] == 0, 'usunięte konto nie loguje się')
    ok(api({'type': 'admin', 'pin': '1213', 'op': 'udel', 'key': 'zenon'})['ok'] == 0, 'ponowne usunięcie: komunikat o braku uczestnika')
    rz = api({'type': 'login', 'create': 1, 'name': 'Zenon', 'pin': '6666', 'code': newc})
    ok(rz['ok'] and rz['decks'][0]['boxes'][1] == 0, 'konto założone od nowa bez dawnych postępów')
# grupa z listą numerów albumu (studenci przedmiotu): konto bez kodu, pseudonim = numer albumu z listy
if QQ:
    G = api({'type': 'admin', 'pin': '1213', 'op': 'gset', 'name': 'Rocznik 2026', 'albums': '100101\n 100 102 \n100103;abc', 'decks': ['RR2']})
    g26 = [g for g in G['groups'] if g['name'] == 'Rocznik 2026'][0]
    ok(G['ok'] and g26['albums'] == ['100101', '100102', '100103'] and '3 numerów' in G['msg'], 'panel: lista numerów albumu wklejona z kolumny arkusza')
    r = api({'type': 'login', 'create': 1, 'name': '100 102', 'pin': '2468'})
    ok(r['ok'] and r['name'] == '100102' and [d['name'] for d in r['decks']] == ['RR2'], 'student z listy zakłada konto numerem albumu bez kodu')
    ok(api({'type': 'login', 'name': '100102', 'pin': '2468'})['ok'] == 1, 'student z listy loguje się numerem albumu i PIN-em')
    r = api({'type': 'login', 'create': 1, 'name': '999999', 'pin': '2468'})
    ok(r['ok'] == 0 and 'liście' in r['error'], 'numer spoza listy odrzucony')
    r = api({'type': 'login', 'create': 1, 'name': '999999', 'pin': '2468', 'code': g26['code']})
    ok(r['ok'] == 0 and 'liście' in r['error'], 'kod grupy z listą nie wpuszcza numeru spoza listy')
    ok(api({'type': 'login', 'create': 1, 'name': 'Kasia', 'pin': '2468', 'code': g26['code']})['ok'] == 0, 'w grupie z listą pseudonim musi być numerem albumu')
    r = api({'type': 'login', 'create': 1, 'name': '100103', 'pin': '1357', 'code': g26['code']})
    ok(r['ok'] == 1, 'student z listy może też użyć linku z kodem')
    U = api({'type': 'admin', 'pin': '1213', 'op': 'access'})['users']
    ok([u['uid'] for u in U if u['name'] == '100102'] == ['100102'], 'numer albumu w danych uczestnika')
    # licznik wejść: pierwsze wejście liczy się od razu, ponowne w ciągu 30 minut nie
    R = api({'type': 'admin', 'pin': '1213', 'op': 'ruch'})
    r2 = [u for u in R['users'] if u['name'] == '100102'][0]
    ok(R['ok'] and r2['n'] == 1 and r2['days'] == 1 and r2['entry'] and any(x[0] == '100102' and x[2] == 1 for x in R['days']), 'licznik: rejestracja i logowanie w ciągu 30 minut to jedno wejście')
    ok(any(g['name'] == 'Rocznik 2026' and '100101' in g['albums'] for g in R['groups']), 'licznik: listy grup do zestawienia osób bez konta')
    ok(api({'type': 'admin', 'pin': '0000', 'op': 'ruch'})['ok'] == 0, 'licznik: tylko z PIN-em prowadzącego')
    api({'type': 'admin', 'pin': '1213', 'op': 'gset', 'name': 'Rocznik 2026', 'albums': '100101\n100103'})
    ok(api({'type': 'login', 'name': '100102', 'pin': '2468'})['ok'] == 0, 'osoba usunięta z listy traci dostęp')
    ok(api({'type': 'login', 'create': 1, 'name': 'Ewa', 'pin': '1111'}).get('needCode') == 1, 'pseudonim bez kodu i spoza list: prośba o kod')
    # usuwanie grupy: pusta od razu, z uczestnikami tylko ze wskazaniem, co się z nimi stanie
    api({'type': 'admin', 'pin': '1213', 'op': 'gadd', 'name': 'Tymczasowa', 'decks': []})
    G = api({'type': 'admin', 'pin': '1213', 'op': 'gdel', 'name': 'Tymczasowa'})
    ok(G['ok'] and 'Tymczasowa' not in [g['name'] for g in G['groups']], 'usunięcie pustej grupy')
    G = api({'type': 'admin', 'pin': '1213', 'op': 'gdel', 'name': 'Rocznik 2026'})
    ok(G['ok'] == 0 and 'uczestników' in G['error'], 'grupa z uczestnikami: bez wskazania nie usuwa')
    ok(api({'type': 'admin', 'pin': '1213', 'op': 'gdel', 'name': 'Rocznik 2026', 'to': 'Rocznik 2026'})['ok'] == 0, 'nie można przenieść do usuwanej grupy')
    G = api({'type': 'admin', 'pin': '1213', 'op': 'gdel', 'name': 'Rocznik 2026', 'to': 'Rodzina'})
    ok(G['ok'] and 'Rocznik 2026' not in [g['name'] for g in G['groups']] and all(u['group'] == 'Rodzina' for u in G['users'] if u['name'] in ('100102', '100103')), 'usunięcie grupy: uczestnicy w grupie wskazanej')
    r = api({'type': 'login', 'name': '100103', 'pin': '1357'})
    ok(r['ok'] and [d['name'] for d in r['decks']] == ['Inna'], 'po usunięciu grupy uczestnik widzi talie nowej grupy')
    api({'type': 'admin', 'pin': '1213', 'op': 'gadd', 'name': 'Druga', 'decks': ['RR2']})
    api({'type': 'admin', 'pin': '1213', 'op': 'uset', 'key': '100103', 'group': 'Druga'})
    G = api({'type': 'admin', 'pin': '1213', 'op': 'gdel', 'name': 'Druga', 'to': '', 'block': 1})
    u = [u for u in G['users'] if u['name'] == '100103'][0]
    ok(G['ok'] and u['group'] == '' and not u['on'], 'usunięcie grupy: uczestnicy bez grupy z zablokowanym dostępem')
    ok(api({'type': 'login', 'name': '100103', 'pin': '1357'})['ok'] == 0, 'zablokowane konto po usunięciu grupy nie loguje się')
cats = api({'type': 'admin', 'pin': '1213', 'op': 'quizcats'})['cats']
ok([c['name'] for c in cats] == ['Żeglarstwo', 'Inne'], 'kategorie z quizu')
im = api({'type': 'admin', 'pin': '1213', 'op': 'import', 'cat': 'Żeglarstwo', 'deck': 'Żagle'})
ok(im['added'] == 3, 'import: 3 aktywne pytania z kategorii')
backs = {row[1]: row[2] for row in sheet('Karty')[1:] if row[0] == 'Żagle'}
ok(backs['Ile węzłów ma mila na godzinę?'].startswith('1\n\nWęzeł'), 'tył: odpowiedź i wyjaśnienie')
ok(backs['Prawa burta to lewa?'] == 'Fałsz' and backs['Długość FD w metrach'] == '6.05 (± 0.05)', 'tył: prawda/fałsz i liczba z tolerancją')
ok(api({'type': 'admin', 'pin': '1213', 'op': 'import', 'cat': 'Żeglarstwo', 'deck': 'Żagle'})['added'] == 0, 'ponowny import nie dubluje kart')

# --- przeglądarka ---
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 390, 'height': 844})
    def route(rt):
        u = rt.request.url
        if KATEX and 'katex' in u:
            f = os.path.join(KATEX, u.split('/dist/')[1])
            return rt.fulfill(path=f) if os.path.exists(f) else rt.abort()
        rt.abort()
    pg.route('https://cdn.jsdelivr.net/**', route)
    pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(BASE + '/fiszki/?k=ABC234')
    ok(pg.input_value('#kc') == 'ABC234', 'link zaproszenia wpisuje kod')
    ok(pg.locator('.ltabs button.on').inner_text() == 'Pierwsze wejście', 'link zaproszenia otwiera kartę „Pierwsze wejście”')
    pg.fill('#nm', 'Bartek'); pg.fill('#pn', '4321'); pg.fill('#pn2', '4320'); pg.fill('#ud', 's777'); pg.click('#lb')
    ok('różnią' in pg.inner_text('#le'), 'różne PIN-y przy zakładaniu konta wykryte przed wysłaniem')
    pg.fill('#pn2', '4321'); pg.click('#lb')
    pg.wait_for_selector('.deck')
    ok(pg.locator('.welcome').count() == 1, 'po założeniu konta karta powitalna z przypomnieniem o PIN-ie')
    ok('nowe 4' in pg.inner_text('.deck'), 'nowy uczestnik: 4 nowe karty w RR2')
    if SHOTS: pg.screenshot(path=SHOTS + '/fiszki_talie.png')
    ok(('Zacznij naukę · 3 karty' if QQ else 'Zacznij naukę · ') in pg.inner_text('.deck'), 'przycisk z liczbą kart na dziś')
    pg.click('.deck [data-i="0"]'); pg.wait_for_selector('#fc')
    ok('Karta 1 z 3' in pg.inner_text('.prog'), 'limit nowych kart w sesji (3)')
    # pierwsza: nie wiem (wraca w sesji), potem wiem
    pg.click('#fc'); pg.wait_for_selector('.grade')
    ok(pg.inner_text('[data-r="ok"] small') == 'wróci za 2 dni' and pg.inner_text('[data-r="almost"] small') == 'wróci jutro', 'przyciski ocen mówią, kiedy karta wróci')
    if KATEX: ok(pg.locator('#fc .back .katex').count() > 0, 'wzór na odwrocie wyrenderowany przez KaTeX')
    if SHOTS: pg.screenshot(path=SHOTS + '/fiszki_karta.png')
    pg.click('[data-r="bad"]')
    # zerwane połączenie przy zapisie: odpowiedzi zostają w kolejce
    pg.route('**/exec', lambda rt: rt.abort() if rt.request.method == 'POST' else rt.continue_())
    for _ in range(5):
        if pg.locator('.sum').count(): break
        pg.click('#fc'); pg.click('[data-r="ok"]')
    pg.wait_for_selector('.sum')
    ok(pg.inner_text('.sum').split()[0] == '2', 'podsumowanie: 2 × wiem (powtórzona karta liczona raz)')
    ok(len(json.loads(pg.evaluate('localStorage.getItem("qf_pend")'))) == 3, 'bez sieci: 3 odpowiedzi czekają w kolejce')
    ok('Kiedy wrócą' in pg.inner_text('body') and pg.locator('#again').count() == 1, 'podsumowanie: plan powtórek i powtórka trudnych kart')
    if SHOTS: pg.screenshot(path=SHOTS + '/fiszki_koniec.png', full_page=True)
    pg.unroute('**/exec')
    pg.click('#bk'); pg.wait_for_selector('.deck')
    pg.wait_for_function('JSON.parse(localStorage.getItem("qf_pend")||"[]").length===0')
    rows = [r for r in sheet('Postępy')[1:] if r[0] == 'bartek']
    ok(len(rows) == 3 and sorted(r[3] for r in rows) == [1, 2, 2], 'po powrocie sieci kolejka zapisana (pudełka 1, 2, 2)')
    ok('do powtórki 0' in pg.inner_text('.deck') and 'nowe 1' in pg.inner_text('.deck'), 'ekran talii po sesji')
    pg.click('.deck [data-m="free"]'); pg.wait_for_selector('#fc')
    ok('Karta 1 z 4' in pg.inner_text('.prog') and 'cała talia' in pg.inner_text('.brand'), 'Cała talia mimo braku zaległych powtórek')
    pg.click('#fc'); pg.click('[data-r="ok"]'); pg.wait_for_selector('#un')
    ok(len(json.loads(pg.evaluate('localStorage.getItem("qf_pend")'))) == 1, 'ostatnia ocena czeka w kolejce, dopóki można ją cofnąć')
    pg.click('#un'); pg.wait_for_selector('.grade')
    ok('Karta 1 z 4' in pg.inner_text('.prog') and len(json.loads(pg.evaluate('localStorage.getItem("qf_pend")'))) == 0, 'Cofnij: wraca ta sama karta, ocena wyjęta z kolejki')
    pg.click('[data-r="ok"]'); pg.click('#ex'); pg.wait_for_selector('.sum'); pg.click('#bk'); pg.wait_for_selector('.deck')
    pg.wait_for_function('JSON.parse(localStorage.getItem("qf_pend")||"[]").length===0')
    ok(sorted(r[3] for r in sheet('Postępy')[1:] if r[0] == 'bartek') in ([1, 2, 2], [1, 1, 2, 2]), 'nauka dowolna: wiem nie przesuwa kart (nowa karta najwyżej do pudełka 1)')
    # panel prowadzącego
    pg2 = b.new_page(viewport={'width': 1280, 'height': 900})
    pg2.route('https://cdn.jsdelivr.net/**', route); pg2.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    pg2.goto(BASE + '/fiszki/#admin'); pg2.fill('#ap', '1213'); pg2.click('#pf button')
    pg2.wait_for_selector('#st table')
    t = pg2.inner_text('#st')
    ok('Bartek' in t and 's777' in t and 'Ala' in t, 'panel: tabela uczestników')
    ok('Najtrudniejsze karty' in t, 'panel: najtrudniejsze karty')
    if SHOTS: pg2.screenshot(path=SHOTS + '/fiszki_panel.png', full_page=True)
    if QQ:
        pg2.click('[data-t="ruch"]'); pg2.wait_for_selector('#rw .tiles')
        t = pg2.inner_text('#rw')
        ok('Ostatnie 7 dni' in t and 'Bartek' in t and 'wejścia razem' in t.lower(), 'panel: zakładka Aktywność z licznikiem wejść')
        if SHOTS: pg2.screenshot(path=SHOTS + '/fiszki_aktywnosc.png', full_page=True)
    pg2.click('[data-t="imp"]'); pg2.wait_for_selector('#qi')
    pg2.select_option('#qc', 'Inne'); pg2.click('#qi'); pg2.wait_for_selector('.toast', state='visible')
    ok('Dodano kart: 1' in pg2.inner_text('.toast'), 'panel: import kategorii')
    pg2.click('[data-t="acc"]'); pg2.wait_for_selector('#ga')
    ok('ABC234' in pg2.inner_text('#ac') and '?k=ABC234' in pg2.inner_text('#ac'), 'panel Dostęp: kody i linki zaproszenia')
    ok(pg2.locator('.qrbox canvas, .qrbox img').count() > 0, 'panel Dostęp: kod QR zaproszenia')
    if SHOTS: pg2.screenshot(path=SHOTS + '/fiszki_dostep.png', full_page=True)
    if QQ:
        n0 = pg2.locator('[data-udel]').count()
        pg2.locator('tr', has=pg2.locator('b', has_text='Zenon')).locator('[data-udel]').click(); pg2.click('#qo-ok')
        pg2.wait_for_function("document.querySelectorAll('[data-udel]').length==%d" % (n0 - 1))
        ok('Zenon' not in pg2.inner_text('#ac'), 'panel Dostęp: przycisk „Usuń” kasuje konto po potwierdzeniu')
    i = [u[0] for u in sheet('Uczestnicy')[1:]].index('bartek')
    pg2.locator('[data-uon="%d"]' % i).uncheck(); pg2.wait_for_selector('tr.offr')
    ok(sheet('Uczestnicy')[i + 1][7] == 'NIE', 'panel Dostęp: blokada z panelu zapisana w arkuszu')
    if QQ:
        pg2.click('[data-t="cards"]'); pg2.wait_for_selector('#cnew')
        pg2.click('#cnew'); pg2.fill('#edk', 'Nowa talia'); pg2.fill('#edf', 'Pytanie z panelu $x^2$'); pg2.fill('#edb', 'Odpowiedź z panelu'); pg2.click('#esave')
        pg2.wait_for_function("document.getElementById('cdk') && document.getElementById('cdk').value === 'Nowa talia'")
        ok('Pytanie z panelu' in pg2.inner_text('.ctab'), 'Talie: nowa karta w nowej talii')
        if SHOTS: pg2.screenshot(path=SHOTS + '/fiszki_talie_panel.png', full_page=True)
        pg2.click('[data-ce]'); pg2.fill('#edf', 'Pytanie poprawione'); pg2.click('#esave'); pg2.wait_for_function("document.querySelector('.ctab') && document.querySelector('.ctab').innerText.includes('Pytanie poprawione')")
        ok(True, 'Talie: edycja karty')
        pg2.check('[data-cs]'); pg2.click('#cboff'); pg2.wait_for_selector('.ctab tr.offr')
        ok('wyłączona' in pg2.inner_text('.ctab'), 'Talie: wyłączenie zaznaczonej karty')
        pg2.check('[data-cs]'); pg2.click('#cbdel'); pg2.click('#qo-ok'); pg2.wait_for_function("!document.querySelector('.ctab') || !document.querySelector('.ctab').innerText.includes('Pytanie poprawione')")
        ok(not any(r['deck'] == 'Nowa talia' for r in api({'type': 'admin', 'pin': '1213', 'op': 'cards'})['cards']), 'Talie: usunięcie karty')
        # logowanie z karty „Mam konto”
        pg3 = b.new_page(viewport={'width': 390, 'height': 844}); pg3.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
        pg3.goto(BASE + '/fiszki/'); pg3.wait_for_selector('#lf')
        ok(pg3.locator('.ltabs button.on').inner_text() == 'Mam konto' and pg3.locator('#kc').count() == 0, 'bez zaproszenia: karta „Mam konto” bez pola kodu')
        pg3.fill('#nm', 'Nikt'); pg3.fill('#pn', '1111'); pg3.click('#lb'); pg3.wait_for_function("document.getElementById('le').textContent.length>0")
        ok('Pierwsze wejście' in pg3.inner_text('#le'), 'nieznany pseudonim: wskazówka o pierwszym wejściu')
        pg3.fill('#nm', 'Ala'); pg3.fill('#pn', '1234'); pg3.click('#lb'); pg3.wait_for_selector('.deck')
        ok(pg3.locator('.welcome').count() == 0, 'logowanie na istniejące konto bez karty powitalnej')
        # talie „Przedmiot / część”: jeden blok przedmiotu z wyborem wykładów
        for dk, f in [('AM3 / W8', 'Całka dolna $\\underline{\\int}$?'), ('AM3 / W8', 'Kryterium Riemanna?'), ('AM3 / W9', 'Twierdzenie Fubiniego?')]:
            ok(api({'type': 'admin', 'pin': '1213', 'op': 'csave', 'deck': dk, 'f': f, 'b': 'Odpowiedź'})['ok'] == 1, 'panel: karta w talii ' + dk)
        api({'type': 'admin', 'pin': '1213', 'op': 'uset', 'key': 'ala', 'group': ''})
        pg3.reload(); pg3.wait_for_selector('.subj')
        ok(pg3.locator('.subj h2').inner_text() == 'AM3' and pg3.locator('.subj .part.on').count() == 2, 'blok przedmiotu AM3 z dwiema zaznaczonymi częściami')
        ok('3 karty' in pg3.inner_text('.subj .meta'), 'blok przedmiotu: łączna liczba kart')
        pg3.click('.subj .part[data-p="W9"]'); pg3.wait_for_selector('.subj .part[data-p="W9"][aria-pressed="false"]')
        ok('Zaznaczone: 1 z 2' in pg3.inner_text('.subj .meta') and '2 karty' in pg3.inner_text('.subj .meta'), 'odznaczenie W9: liczniki tylko dla W8')
        pg3.click('.subj .part[data-p="W8"]'); pg3.wait_for_timeout(300)
        ok(pg3.locator('.subj .part[data-p="W8"][aria-pressed="true"]').count() == 1, 'ostatniej zaznaczonej części nie da się odznaczyć')
        pg3.click('.subj [data-sm="free"]'); pg3.wait_for_function("document.title.indexOf('AM3 · W8')>0")
        txt = pg3.inner_text('body')
        ok('Fubiniego' not in txt and ('Riemanna' in txt or 'Całka dolna' in txt), 'nauka tylko z zaznaczonego wykładu W8')
        pg3.reload(); pg3.wait_for_selector('.subj')
        ok(pg3.locator('.subj .part[data-p="W9"][aria-pressed="false"]').count() == 1, 'wybór części zapamiętany na urządzeniu')
        # panel Dostęp: przedmiot w rozwijanej liście, „cały przedmiot” obejmuje też talie dodane później
        pg2.click('[data-t="stats"]'); pg2.click('[data-t="acc"]'); pg2.wait_for_selector('[data-gsubj="0"]')
        ok(pg2.locator('.gsubj[data-gsd="0|s0"] .sn').inner_text() == 'AM3' and pg2.locator('[data-gpart="0"]').count() == 2, 'Dostęp: przedmiot AM3 jako lista rozwijana z dwiema częściami')
        pg2.click('.gsubj[data-gsd="0|s0"] [data-gtog]'); pg2.wait_for_selector('[data-gpart="0"][value="AM3 / W9"]', state='visible')
        pg2.check('[data-gsubj="0"]'); pg2.wait_for_function("document.querySelector('div.gsubj[data-gsd=\"0|s0\"] .sc').textContent==='cały przedmiot'")
        gs = {g['name']: g['decks'] for g in api({'type': 'admin', 'pin': '1213', 'op': 'access'})['groups']}
        ok(gs['Studenci'] == ['AM3 / *', 'RR2'], 'Dostęp: zaznaczenie całego przedmiotu zapisane jako „AM3 / *”')
        ok(pg2.locator('.gsubj.op[data-gsd="0|s0"]').count() == 1, 'Dostęp: lista zostaje rozwinięta po zapisie')
        if SHOTS: pg2.set_viewport_size({'width': 390, 'height': 844}); pg2.screenshot(path=SHOTS + '/fiszki_dostep_przedmiot.png', full_page=True)
        api({'type': 'admin', 'pin': '1213', 'op': 'uset', 'key': 'ala', 'group': 'Studenci'})
        api({'type': 'admin', 'pin': '1213', 'op': 'csave', 'deck': 'AM3 / W10', 'f': 'Twierdzenie Greena?', 'b': 'Odpowiedź'})
        r = api({'type': 'login', 'name': 'Ala', 'pin': '1234'})
        ok(sorted(d['name'] for d in r['decks']) == ['AM3 / W10', 'AM3 / W8', 'AM3 / W9', 'RR2'], 'cały przedmiot: grupa widzi też talię dodaną później')
        ok(api({'type': 'load', 'name': 'Ala', 'pin': '1234', 'deck': 'Inna'})['ok'] == 0, 'cały przedmiot: inne talie nadal niedostępne')
        pg2.click('[data-t="stats"]'); pg2.click('[data-t="acc"]'); pg2.wait_for_selector('[data-gsubj="0"]')
        ok(pg2.locator('[data-gpart="0"]').count() == 3 and pg2.locator('[data-gpart="0"]:checked').count() == 3, 'Dostęp: nowa część od razu zaznaczona w całym przedmiocie')
        ok(pg2.locator('.gsubj.op[data-gsd="0|s0"]').count() == 1, 'Dostęp: rozwinięta lista zapamiętana po przejściu między kartami')
        pg2.uncheck('[data-gpart="0"][value="AM3 / W10"]')
        pg2.wait_for_function("document.querySelector('div.gsubj[data-gsd=\"0|s0\"] .sc').textContent==='2 z 3'")
        gs = {g['name']: g['decks'] for g in api({'type': 'admin', 'pin': '1213', 'op': 'access'})['groups']}
        ok(gs['Studenci'] == ['AM3 / W8', 'AM3 / W9', 'RR2'], 'Dostęp: odznaczenie części zapisuje pozostałe talie przedmiotu')
        ok(pg2.locator('[data-gsubj="0"]').evaluate('e=>e.indeterminate'), 'Dostęp: pole przedmiotu częściowo zaznaczone')
        ok(pg2.locator('.gsubj.op[data-gsd="1|s0"]').count() == 0, 'Dostęp: lista przedmiotu w drugiej grupie zwinięta')
        pg2.click('.gsubj[data-gsd="1|s0"] .sn'); pg2.wait_for_function("document.querySelector('div.gsubj[data-gsd=\"1|s0\"] .sc').textContent==='cały przedmiot'")
        gs = {g['name']: g['decks'] for g in api({'type': 'admin', 'pin': '1213', 'op': 'access'})['groups']}
        ok(gs['Rodzina'] == ['AM3 / *', 'Inna'], 'Dostęp: dotknięcie nazwy zwiniętego przedmiotu zaznacza cały przedmiot')
        pg2.click('.gsubj[data-gsd="1|solo"] .sn'); pg2.wait_for_function("document.querySelector('[data-gsolall=\"1\"]').checked")
        gs = {g['name']: g['decks'] for g in api({'type': 'admin', 'pin': '1213', 'op': 'access'})['groups']}
        ok(gs['Rodzina'][0] == 'AM3 / *' and set(gs['Rodzina'][1:]) == {'Inna', 'Inne', 'RR2', 'Żagle'}, 'Dostęp: zaznaczenie wszystkich pozostałych talii jednym polem')
        api({'type': 'admin', 'pin': '1213', 'op': 'uset', 'key': 'ala', 'group': ''})
        pg3.reload(); pg3.wait_for_selector('.subj .part')
        ok(pg3.locator('.subj .part').evaluate_all('a=>a.map(e=>e.dataset.p)') == ['W8', 'W9', 'W10'], 'części przedmiotu w kolejności naturalnej (W9 przed W10)')
        pg2.fill('#gn', 'Do usunięcia'); pg2.click('#ga button'); pg2.wait_for_function("document.getElementById('ac').innerText.includes('Do usunięcia')")
        n = pg2.locator('[data-gdel]').count()
        pg2.locator('[data-gdel="%d"]' % (n - 1)).click(); pg2.wait_for_selector('.qo-box')
        ok('Do usunięcia' in pg2.inner_text('.qo-box') and pg2.locator('#qo-gto').count() == 0, 'Dostęp: okno usunięcia pustej grupy')
        pg2.click('#qo-ok'); pg2.wait_for_function("!document.getElementById('ac').innerText.includes('Do usunięcia')")
        ok(pg2.locator('[data-gdel]').count() == n - 1, 'Dostęp: przycisk „Usuń grupę” usuwa grupę')
        pg2.locator('[data-gdel="0"]').click(); pg2.wait_for_selector('#qo-gto')
        ok(pg2.locator('#qo-gto option').count() >= 2, 'Dostęp: grupa z uczestnikami – wybór, dokąd przejdą')
        if SHOTS: pg2.screenshot(path=SHOTS + '/fiszki_usun_grupe.png')
        pg2.click('#qo-no')
    ok(not errs, 'brak błędów JS: ' + '; '.join(errs))
    b.close()
print('Wszystkie testy Q Fiszki przeszły.')
