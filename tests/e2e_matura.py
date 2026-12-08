# Q Matura: logowanie kodem, sesja zadań, zapis prób i zgłoszeń, kolejka offline, panel prowadzącego.
# Mock: GS=matura/apps_script.gs FIX=tests/matura_fixture.json node tests/server.js 8791
# Użycie: python3 tests/e2e_matura.py [http://localhost:8791] [katalog_na_zrzuty]
# KATEX=<katalog katex/dist> i MARKED=<ścieżka do marked.min.js> podają biblioteki lokalnie zamiast z CDN
# (bez MARKED strona nie wyrenderuje treści zadań – test interfejsu zostaje pominięty).
import json, os, re, sys, urllib.request, urllib.parse
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8791'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None
KATEX, MARKED = os.environ.get('KATEX'), os.environ.get('MARKED') or 'vendor/marked.min.js'   # biblioteki są w vendor/ (serwowane lokalnie)

def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def sheet(n): return json.loads(urllib.request.urlopen(BASE + '/__sheet?n=' + urllib.parse.quote(n)).read())
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

urllib.request.urlopen(BASE + '/__reset').read()

# --- API ---
ok(api({'type': 'login', 'code': 'ZZZ999'})['ok'] == 0, 'nieznany kod odrzucony')
ok(api({'type': 'login', 'code': 'XYZ-789'})['ok'] == 0, 'zablokowany uczeń nie wchodzi')
r = api({'type': 'login', 'code': 'abc 234'})
ok(r['ok'] and r['state']['name'] == 'Ola Testowa' and r['state']['lesson'] == '2026-12-10', 'logowanie kodem (wielkość liter i odstępy bez znaczenia), domyślna data lekcji')
items = [{'k': 'attempt', 'uid': 'a1', 'id': 'PP-2026-05-1', 'p': 1, 'pkt': 1, 'dt': 40, 'h': 1},
         {'k': 'attempt', 'uid': 'a2', 'id': 'PP-2026-05-4', 'p': 0, 'pkt': 1, 'dt': 9, 'diag': 'Odwrócenie kolejności'},
         {'k': 'feel', 'uid': 'f1', 'id': 'PP-2026-05-4', 'f': 'talk', 'r': ['koncepcja'], 'note': 'nie rozumiem', 'p': 0, 'pkt': 1},
         {'k': 'skip', 'uid': 's1', 'id': 'PP-2026-05-7', 'typ': 'otwarte'}, {'k': 'early', 'uid': 'e1'},
         {'k': 'pool', 'uid': 'p1', 'ids': ['PP-2026-05-1', 'PP-2026-05-2', 'zle'], 'lesson': '2026-12-10'},
         {'k': 'attempt', 'uid': 'x1', 'id': '../zle', 'p': 1, 'pkt': 1}]
ok(api({'type': 'sync', 'code': 'ABC234', 'items': items})['saved'] == 6, 'zapis paczki zdarzeń (błędny identyfikator zadania pominięty)')
ok(api({'type': 'sync', 'code': 'ABC234', 'items': items})['saved'] == 0, 'ponowne wysłanie tej samej paczki ignorowane')
api({'type': 'sync', 'code': 'ABC234', 'items': [{'k': 'feel', 'uid': 'f2', 'id': 'PP-2026-05-4', 'f': 'doubt', 'r': [], 'p': 0, 'pkt': 1}]})
ok(len(sheet('Zgłoszenia')) == 2 and sheet('Zgłoszenia')[1][3] == 'Mam wątpliwość', 'nowsza samoocena zastępuje poprzednią dla tego zadania')
st = api({'type': 'login', 'code': 'ABC234'})['state']
ok(len(st['attempts']) == 2 and st['attempts']['PP-2026-05-1'][0]['h'] == 1, 'stan ucznia: próby z podpowiedziami')
ok(st['pool']['ids'] == ['PP-2026-05-1', 'PP-2026-05-2'] and st['skips'][0]['typ'] == 'otwarte' and st['early'] == 1, 'stan ucznia: pula, pominięcia, przerwane sesje')
ok(api({'type': 'sync', 'code': 'XYZ789', 'items': items}).get('relogin') == 1, 'zablokowany uczeń nie zapisuje')
ok(api({'type': 'sync', 'code': 'ABC234', 'items': [{'k': 'attempt', 'uid': 'b1', 'id': 'PP-2026-05-12.1-B', 'p': 2, 'pkt': 2}]})['saved'] == 1, 'próba zadania bliźniaczego zapisana')

ok(api({'type': 'admin', 'pin': '0000', 'op': 'load'})['error'] == 'pin', 'zły PIN prowadzącego')
A = api({'type': 'admin', 'pin': '1213', 'op': 'load'})
ola = [s for s in A['students'] if s['code'] == 'ABC-234'][0]
ok(ola['attempts'] == 3 and ola['open'] == 1, 'lista uczniów: liczba prób i otwartych zgłoszeń')
n = api({'type': 'admin', 'pin': '1213', 'op': 'add', 'name': 'Nowy Uczeń', 'level': 'PR', 'mode': 'konsultacje'})
ok(n['ok'] and len(n['code']) == 7 and n['code'][3] == '-', 'nowy uczeń dostaje kod XXX-XXX')
ok(api({'type': 'login', 'code': n['code']})['state']['mode'] == 'konsultacje', 'nowy uczeń loguje się od razu, tryb konsultacji')
api({'type': 'admin', 'pin': '1213', 'op': 'set', 'code': 'ABC-234', 'lesson': '2026-12-17', 'pool': ['PP-2026-05-10']})
st = api({'type': 'login', 'code': 'ABC234'})['state']
ok(st['lesson'] == '2026-12-17' and st['pool']['ids'] == ['PP-2026-05-10'], 'prowadzący ustawia datę lekcji i pulę ucznia')
ok(api({'type': 'admin', 'pin': '1213', 'op': 'discussed', 'code': 'ABC-234', 'ids': ['PP-2026-05-4']})['marked'] == 1, 'zgłoszenie oznaczone jako omówione')
ok(api({'type': 'admin', 'pin': '1213', 'op': 'student', 'code': 'ABC-234'})['state']['feel']['PP-2026-05-4']['done'] is True, 'raport widzi omówione zgłoszenie')

ok(api({'type': 'sync', 'code': 'ABC234', 'items': [{'k': 'feel', 'uid': 'sl1', 'id': 'PP-2026-05-5', 'f': 'slip', 'r': ['rachunek'], 'p': 0, 'pkt': 1}]})['saved'] == 1 and api({'type': 'login', 'code': 'ABC234'})['state']['feel']['PP-2026-05-5']['f'] == 'slip', 'deklaracja „rozumiem, pomyłka” zapisana jako osobne odczucie')
ok([s for s in api({'type': 'admin', 'pin': '1213', 'op': 'load'})['students'] if s['code'] == 'ABC-234'][0]['open'] == 0, 'deklarowana pomyłka nie trafia do zgłoszeń do omówienia')
# --- nauczyciele ---
t = api({'type': 'admin', 'pin': '1213', 'op': 'addTeacher', 'name': 'Anna Kowalska', 'email': 'a@x.pl'})
ok(t['ok'] and t['login'] == 'akowalska' and len(t['pin']) == 6, 'właściciel zakłada konto nauczyciela (login z imienia i nazwiska, PIN 6 cyfr)')
ok(len(sheet('Nauczyciele')) == 2 and sheet('Uczniowie')[0][13].startswith('Nauczyciel'), 'karta Nauczyciele i kolumna nauczyciela dodane do starszego arkusza')
T = {'type': 'admin', 'login': 'AKowalska', 'pin': t['pin']}
L = api(dict(T, op='load'))
ok(L['ok'] and L['me']['role'] == 'teacher' and L['students'] == [] and L['teachers'] == [], 'nauczyciel loguje się loginem i PIN-em, widzi pustą listę')
ok(api(dict(T, pin='111111', op='load'))['error'] == 'pin', 'zły PIN nauczyciela odrzucony')
nt = api(dict(T, op='add', name='Uczeń Anny', level='PP', mode='kurs'))
ok(nt['ok'] and len(nt['students']) == 1 and nt['students'][0]['teacher'] == 'akowalska', 'uczeń dodany przez nauczyciela należy do niego')
ok(api(dict(T, op='student', code='ABC-234'))['ok'] == 0 and api(dict(T, op='set', code='ABC-234', on=False))['ok'] == 0, 'nauczyciel nie widzi i nie zmienia cudzych uczniów')
api(dict(T, op='defaults', lesson='2026-12-20', poolN=5))
st2 = api({'type': 'login', 'code': nt['code']})['state']
ok(st2['lesson'] == '2026-12-20' and st2['poolN'] == 5, 'domyślna data lekcji i pula nauczyciela obowiązują jego uczniów')
O = api({'type': 'admin', 'pin': '1213', 'op': 'load'})
# --- anonimowa ankieta ---
A13 = [4, 2, 5, 1, 4, 2, 5, 1, 5, 2, 5, 5, 4]
ok(api({'type': 'survey', 'code': 'ZZZ-999', 'a': A13})['ok'] == 0, 'ankieta: nieznany kod odrzucony')
ok(api({'type': 'survey', 'code': n['code'], 'a': A13[:12]})['ok'] == 0, 'ankieta: niepełne odpowiedzi odrzucone')
ok(api({'type': 'survey', 'code': n['code'], 'v': '1', 'a': A13, 't1': 'Podpowiedzi krok po kroku', 't2': ''})['ok'] == 1, 'ankieta: wysłana')
ok(api({'type': 'survey', 'code': n['code'], 'a': A13}).get('again') == 1, 'ankieta: druga w tym samym miesiącu nie jest liczona')
api({'type': 'survey', 'code': nt['code'], 'v': '1', 'a': [3] * 13, 't1': '', 't2': 'Ciemny motyw'})
ank = sheet('Ankieta')
flat = json.dumps(ank, ensure_ascii=False)
ok(len([r for r in ank[1:] if r and r[0]]) == 2 and n['code'] not in flat and nt['code'] not in flat and 'Nowy' not in flat and str(ank[1][0]).startswith("'20"), 'ankieta: dwa wiersze bez kodu i imienia, tylko miesiąc')
sv = api({'type': 'admin', 'pin': '1213', 'op': 'survey'})['survey']
ok(sv == {'n': 2}, 'ankieta: poniżej trzech odpowiedzi właściciel widzi tylko liczbę')
ok(api(dict(T, op='survey'))['ok'] == 0, 'ankieta: nauczyciel nie widzi wyników')
ok(len(O['students']) == 4 and O['me']['role'] == 'owner' and O['teachers'][0]['login'] == 'akowalska', 'właściciel widzi wszystkich uczniów i listę nauczycieli')
api({'type': 'sync', 'code': nt['code'].replace('-', ''), 'items': [{'k': 'attempt', 'uid': 'n1', 'id': 'PP-2025-05-1', 'p': 1, 'pkt': 1, 'd': '2026-12-01'}]})
ok(api({'type': 'sync', 'code': 'ABC234', 'items': [{'k': 'pom', 'uid': 'pm1', 't': 'pochodna', 's': 95, 'src': 'zadanie', 'id': 'PP-2026-05-4'}, {'k': 'pom', 'uid': 'pm2', 't': 'X<script>', 's': 5}]})['saved'] == 1, 'użycie pomocy zapisane (zła nazwa narzędzia odrzucona)')
S2 = api({'type': 'admin', 'pin': '1213', 'op': 'stats'})['stats']
ok(S2['pom']['pochodna|']['n'] == 1 and S2['pom']['pochodna|']['s'] == 95 and S2['pom']['pochodna|']['zadanie'] == 1 and S2['pom']['pochodna|']['st'] == 1, 'statystyki pomocy: otwarcia, czas, źródło, uczniowie')
ok(api({'type': 'admin', 'pin': '1213', 'op': 'student', 'code': 'ABC-234'})['pom'][0]['t'] == 'pochodna', 'raport ucznia: lista użytych pomocy')
ok(S2['teachers']['akowalska']['attempts'] == 1 and S2['teachers']['']['attempts'] == 3 and 'PP-2025-05-1|akowalska' in S2['tasks'], 'statystyki zbiorcze rozdzielone na grupy nauczycieli')
ok(api(dict(T, op='stats'))['ok'] == 0, 'nauczyciel nie widzi statystyk zbiorczych')
off = api({'type': 'admin', 'pin': '1213', 'op': 'setTeacher', 'tlogin': 'akowalska', 'on': False})
ok(off['ok'] and 'wyłączone' in api(dict(T, op='load'))['error'], 'wyłączone konto nauczyciela nie wchodzi')
np_ = api({'type': 'admin', 'pin': '1213', 'op': 'setTeacher', 'tlogin': 'akowalska', 'on': True, 'newPin': 1})
ok(api(dict(T, pin=np_['pin'], op='load'))['ok'] == 1, 'nowy PIN nauczyciela działa')
TPIN = np_['pin']
# --- spotkania i płatności ---
OW = {'type': 'admin', 'pin': '1213'}
ma = api(dict(OW, op='meetAdd', code='ABC-234', date='2026-12-10', time='17:30', dur=45, kind='konsultacje'))
ok(ma['ok'] and ma['meetings'][0]['dur'] == 45 and not ma['meetings'][0]['paid'] and ma['meetings'][0]['time'] == '17:30', 'prowadzący dodaje spotkanie (data, godzina, 45 min, nieopłacone)')
ok(api(dict(OW, op='meetAdd', code='ABC-234', date='2026-12-11', dur=50))['ok'] == 0, 'czas spotkania tylko 15/30/45/60/90 min')
ok(api(dict(OW, op='meetSet', id=ma['id'], paid=True))['meetings'][0]['paid'], 'odhaczenie płatności')
ok(api(dict(T, pin=TPIN, op='meetings'))['meetings'] == [], 'nauczyciel nie widzi spotkań cudzych uczniów')
ok(api(dict(T, pin=TPIN, op='meetSet', id=ma['id'], paid=False))['ok'] == 0, 'nauczyciel nie zmienia cudzych spotkań')
mt = api(dict(T, pin=TPIN, op='meetAdd', code=nt['code'], date='2026-12-12', dur=15))
ok(mt['ok'] and len(mt['meetings']) == 1 and len(api(dict(OW, op='load'))['meetings']) == 2, 'nauczyciel planuje spotkania swoich uczniów, właściciel widzi wszystkie')
ok(api(dict(OW, op='meetSet', id=mt['id'], **{'del': 1}))['ok'] and len(api(dict(OW, op='meetings'))['meetings']) == 1, 'usunięcie spotkania')
# --- ustalanie terminów z uczniem ---
import datetime as _dt
D = lambda k: (_dt.date.today() + _dt.timedelta(days=k)).isoformat()
ok(api({'type': 'meet', 'code': 'ABC-234', 'op': 'ask', 'opts': [D(3) + ' 17:00']})['ok'] == 0, 'uczeń bez widoczności nie ustala spotkań')
ok(api(dict(OW, op='set', code='ABC-234', mv=True))['ok'] and [u for u in api(dict(OW, op='load'))['students'] if u['code'] == 'ABC-234'][0]['mv'], 'prowadzący włącza widoczność spotkań')
mf = api(dict(OW, op='meetAdd', code='ABC-234', date=D(4), time='16:00', dur=60, opts=[D(5) + ' 17:00', D(6) + ' 18:15']))
sm = [m for m in api({'type': 'login', 'code': 'ABC-234'})['state']['meet'] if m['id'] == mf['id']][0]
ok(sm['st'] == 'do wyboru' and sm['opts'] == [D(5) + ' 17:00', D(6) + ' 18:15'] and 'paid' not in sm and 'note' not in sm, 'uczeń widzi spotkanie z terminami do wyboru, bez płatności i notatek')
ok(api({'type': 'meet', 'code': 'ABC-234', 'op': 'pick', 'id': mf['id'], 'slot': D(9) + ' 10:00'})['ok'] == 0, 'nie można wybrać terminu spoza listy')
pk = api({'type': 'meet', 'code': 'ABC234', 'op': 'pick', 'id': mf['id'], 'slot': D(6) + ' 18:15'})
m1 = [m for m in pk['meet'] if m['id'] == mf['id']][0]
ok(m1['date'] == D(6) and m1['time'] == '18:15' and m1['st'] == 'pasuje', 'uczeń wybiera termin – spotkanie przeniesione i potwierdzone')
no = api({'type': 'meet', 'code': 'ABC-234', 'op': 'no', 'id': mf['id'], 'opts': [D(7) + ' 15:30', D(7) + ' 15:30', D(8)], 'note': 'Mam trening'})
m2 = [m for m in api(dict(OW, op='meetings'))['meetings'] if m['id'] == mf['id']][0]
ok(m2['st'] == 'nie pasuje' and m2['opts'] == [D(7) + ' 15:30', D(8)] and m2['snote'] == 'Mam trening', 'uczeń pisze, że termin nie pasuje, z propozycjami (bez powtórzeń)')
ac = api(dict(OW, op='meetSet', id=mf['id'], accept=D(7) + ' 15:30'))
m3 = [m for m in ac['meetings'] if m['id'] == mf['id']][0]
ok(m3['date'] == D(7) and m3['time'] == '15:30' and m3['st'] == '' and m3['opts'] == [], 'prowadzący przyjmuje propozycję ucznia')
ok(api({'type': 'meet', 'code': 'ABC-234', 'op': 'ok', 'id': mf['id']})['ok'] and [m for m in api(dict(OW, op='meetings'))['meetings'] if m['id'] == mf['id']][0]['st'] == 'pasuje', 'uczeń potwierdza termin')
ak = api({'type': 'meet', 'code': 'ABC-234', 'op': 'ask', 'opts': [D(10) + ' 17:00'], 'note': 'Przed sprawdzianem'})
pr = [m for m in ak['meet'] if m['st'] == 'prośba']
ok(len(pr) == 1 and pr[0]['date'] == D(10) and pr[0]['dur'] == 60, 'uczeń prosi o spotkanie (czas jak ostatnio)')
ok(api({'type': 'meet', 'code': 'ABC-234', 'op': 'cancel', 'id': pr[0]['id']})['ok'] and not [m for m in api(dict(OW, op='meetings'))['meetings'] if m['st'] == 'prośba'], 'uczeń wycofuje prośbę')
api(dict(OW, op='set', code='ABC-234', mv=False)); api(dict(OW, op='meetSet', id=mf['id'], **{'del': 1}))
# --- usuwanie ucznia ---
du = api(dict(OW, op='add', name='Do Usunięcia'))['code']
api({'type': 'sync', 'code': du, 'items': [{'k': 'attempt', 'uid': 'd1', 'id': 'PP-2026-05-1', 'p': 1, 'pkt': 1}, {'k': 'attempt', 'uid': 'd2', 'id': 'PP-2026-05-2', 'p': 0, 'pkt': 1},
    {'k': 'feel', 'uid': 'd3', 'id': 'PP-2026-05-2', 'f': 'talk', 'r': [], 'p': 0, 'pkt': 1}, {'k': 'skip', 'uid': 'd4', 'id': 'PP-2026-05-7', 'typ': 'otwarte'},
    {'k': 'pom', 'uid': 'd5', 't': 'pochodna', 's': 30}]})
api(dict(OW, op='meetAdd', code=du, date=D(5), time='15:00', dur=30))
cnt = lambda: {n: len([r for r in sheet(n)[1:] if str(r[0]).replace('-', '') == du.replace('-', '')]) for n in ['Uczniowie', 'Próby', 'Zgłoszenia', 'Zdarzenia', 'Pomoce', 'Spotkania']}
before, other = cnt(), len([r for r in sheet('Próby')[1:] if r[0] == 'ABC-234'])
ok(all(before.values()), 'uczeń do usunięcia ma dane we wszystkich kartach (%s)' % before)
ok(api(dict(T, pin=TPIN, op='delStudent', code=du, confirm=du))['ok'] == 0, 'nauczyciel nie usuwa cudzego ucznia')
ok(api(dict(OW, op='delStudent', code=du))['ok'] == 0 and api(dict(OW, op='delStudent', code=du, confirm='ABC-234'))['ok'] == 0, 'usunięcie wymaga wpisania kodu tego ucznia')
dr = api(dict(OW, op='delStudent', code=du, confirm=du.replace('-', '').lower()))
ok(dr['ok'] and dr['removed']['Próby'] == 2 and not [x for x in dr['students'] if x['code'] == du] and not [m for m in dr['meetings'] if m['code'] == du], 'właściciel usuwa ucznia: lista i spotkania bez niego')
ok(not any(cnt().values()) and len([r for r in sheet('Próby')[1:] if r[0] == 'ABC-234']) == other, 'po usunięciu nie zostaje żaden wiersz ucznia, dane innych bez zmian')
ok(api({'type': 'login', 'code': du})['ok'] == 0, 'usunięty uczeń nie może się zalogować')

if not MARKED:
    print('pominięto test interfejsu (brak MARKED)'); sys.exit(0)

# --- interfejs ucznia ---
urllib.request.urlopen(BASE + '/__reset').read()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 420, 'height': 900})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    def route(rt):
        u = rt.request.url
        if 'marked' in u: return rt.fulfill(path=MARKED, content_type='text/javascript')
        if KATEX and 'katex' in u:
            f = os.path.join(KATEX, u.split('/dist/')[1].split('?')[0])
            return rt.fulfill(path=f) if os.path.exists(f) else rt.abort()
        rt.abort()
    pg.route('https://cdn.jsdelivr.net/**', route)
    pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
    pg.goto(BASE + '/matura/?k=ABC234'); pg.wait_for_selector('#code')
    ok(pg.input_value('#code') == 'ABC234', 'link z kodem wypełnia pole')
    pg.click('#go'); pg.wait_for_selector('[data-q="1"]')
    ok('Ola Testowa' in pg.inner_text('main'), 'uczeń zalogowany, ekran startowy')
    ok(pg.evaluate("[guessG('Ola Testowa'),guessG('Kuba Nowak'),guessG('Jan Kowal'),guessG('Noemi Lis')].join()") == 'f,m,m,f', 'forma gramatyczna zgadywana z imienia')
    ok(pg.evaluate("gx('Rozumiem, ale pomyliłem się')+'|'+gx('nie pominąłeś',false)+'|'+gx('nie zdałem',false)") == 'Rozumiem, ale pomyliłam się|nie pominęłaś|nie zdałem', 'formy żeńskie (cytaty w 1. osobie bez zmian)')
    # opowieści: każdy wzór wyświetlany mieści się na wąskim telefonie (360 px)
    pg.set_viewport_size({'width': 360, 'height': 800})
    ov = pg.evaluate("""async()=>{const L=TASKS.filter(t=>t.op);await need(L.map(t=>t.id));const out=[],box=document.createElement('div');box.className='card';document.querySelector('main').appendChild(box);
      for(const x of L){const t=byId[x.id];box.innerHTML=solHTML(t);rend(box);box.querySelectorAll('.opow .katex-display').forEach(e=>{if(e.scrollWidth>e.clientWidth+1)out.push(t.id)})}box.remove();return [L.length,out]}""")
    pg.set_viewport_size({'width': 420, 'height': 900})
    ok(ov[0] >= 6 and not ov[1], 'opowieści (%d): wzory mieszczą się na telefonie %s' % (ov[0], ov[1]))
    # zakreślacz w opowieści: zaznaczenie → kolor → zapis na urządzeniu → po ponownym otwarciu zakreślenie wraca
    hl = pg.evaluate("""async()=>{const t={id:'T-hl',opowiesc:'Mamy wykazać, że liczba $7^n$ dzieli się przez $19$. To kończy dowód.',rozwiazanie:'x'};
      const box=document.createElement('div');box.id='hlt';box.innerHTML=solHTML(t);document.querySelector('main').appendChild(box);rend(box);
      const p=box.querySelector('.opow p'),tx=p.firstChild,r=document.createRange();r.setStart(tx,5);r.setEnd(p.lastChild,3);
      const s=getSelection();s.removeAllRanges();s.addRange(r);await new Promise(f=>setTimeout(f,80));
      const b=document.querySelector('.hlbar.on .hlb.c1');if(!b)return 'brak paska';b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}));
      const m1=[...box.querySelectorAll('mark.qhl.c1')].map(m=>m.textContent).join('|');
      box.innerHTML=solHTML(t);rend(box);const m2=[...box.querySelectorAll('mark.qhl.c1')].length,k=box.querySelectorAll('mark.qhl .katex').length;
      box.querySelector('.hlclr').click();const m3=box.querySelectorAll('mark.qhl').length;box.remove();return [m1.slice(0,30),m2,k,m3].join(';')}""")
    ok(hl.startswith('wykazać') and hl.endswith(';0') and int(hl.split(';')[1]) >= 2 and int(hl.split(';')[2]) >= 1, 'zakreślacz: zakreślenie z wzorami zapisane i odtworzone, usuwanie działa (%s)' % hl)
    pg.wait_for_timeout(1600)
    ok(len(re.findall(r'PP-20\d\d-\d\dS?-', sheet('Uczniowie')[1][9])) == 6, 'pula tygodnia wylosowana i zapisana na serwerze (6 zadań)')
    pg.click('[data-q="1"]'); pg.wait_for_selector('#tc')
    t = pg.evaluate('SES.list[0]')
    if pg.locator('#hb').count(): pg.click('#hb')
    if t['typ'] == 'wybor': pg.click('button.o[data-k="%s"]' % t['poprawna'])
    elif t['typ'] == 'pf':
        for j, ch in enumerate(t['poprawna']): pg.locator('.pf .b').nth(j).locator('button', has_text=ch).click()
        pg.click('.chk')
    else:
        for j, l in enumerate(t['luki']): pg.locator('.luka input').nth(j).fill(l['odpowiedz'])
        pg.click('.chk')
    pg.wait_for_selector('.pewn .cf')
    ok(pg.locator('#fb.fb').count() == 0, 'przed sprawdzeniem pytanie o pewność (odpowiedź jeszcze nieoceniona)')
    pg.click('.cf[data-c="3"]'); pg.wait_for_selector('[data-f="talk"]')
    pg.click('[data-f="talk"]'); pg.click('[data-r="szczegol"]'); pg.fill('#note', 'skąd ten krok')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'matura_zadanie.png'), full_page=True)
    pg.click('#nx'); pg.wait_for_timeout(1800)
    P = sheet('Próby'); F = sheet('Zgłoszenia')
    ok(len(P) == 2 and P[1][1] == t['id'] and P[1][4] == t['pkt'] and P[1][7] in (0, 1), 'próba zapisana z czasem i podpowiedziami')
    ok(P[0][10] == 'Pewność (1–3)' and P[1][10] == 3 and P[1][9], 'pewność zapisana w kolumnie za identyfikatorem')
    ok(len(F) == 2 and F[1][3] == 'Chcę omówić' and F[1][5] == 'skąd ten krok', 'zgłoszenie do omówienia zapisane z notatką')
    # brak zasięgu: zdarzenia czekają w kolejce i dochodzą po powrocie połączenia
    pg.route('**/exec', lambda rt: rt.abort() if rt.request.method == 'POST' else rt.continue_())
    pg.click('#one'); pg.wait_for_selector('#tc'); pg.click('#skip'); pg.wait_for_timeout(1500)
    ok(pg.evaluate("JSON.parse(localStorage.getItem('qm_q_ABC234')).length") >= 1, 'bez połączenia zdarzenie czeka w kolejce')
    pg.unroute('**/exec'); pg.evaluate('flush()'); pg.wait_for_timeout(800)
    ok(any(r[1] == 'pominięcie' for r in sheet('Zdarzenia')[1:]), 'po powrocie połączenia kolejka wysłana')
    pg.goto(BASE + '/matura/'); pg.wait_for_selector('[data-q="1"]')
    ok('Ola Testowa' in pg.inner_text('main'), 'kod zapamiętany na urządzeniu')
    # --- panel prowadzącego ---
    pg.goto(BASE + '/matura/#admin'); pg.wait_for_selector('#pin'); pg.fill('#pin', '1213'); pg.click('#go')
    pg.wait_for_selector('[data-c="ABC-234"]')
    ok('Baza zadań' not in pg.inner_text('main') and 'Linki do tematów' not in pg.inner_text('main'), 'karta Uczniowie bez bazy zadań')
    pg.click('#nav [data-v="baza"], #nav button:has-text("Baza zadań")'); pg.wait_for_timeout(400)
    ok('Baza zadań' in pg.inner_text('main') and 'Linki do tematów' in pg.inner_text('main') and pg.locator('main table tr').count() > 2, 'baza zadań CKE i linki do tematów w osobnej pozycji menu')
    pg.screenshot(path='/tmp/baza.png', full_page=True)
    pg.evaluate("go('lista')"); pg.wait_for_selector('[data-c="ABC-234"]'); pg.click('[data-c="ABC-234"]'); pg.wait_for_selector('#disc')
    txt = pg.inner_text('main')
    ok('Agenda' in txt and 'skąd ten krok' in txt, 'raport przed spotkaniem pokazuje zgłoszenie ucznia')
    ok('Pomiar' in txt and 'Kalibracja pewności' in txt, 'raport: karta pomiaru i kalibracji pewności')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'matura_raport.png'), full_page=True)
    pg.click('#disc'); pg.wait_for_timeout(500)
    ok(sheet('Zgłoszenia')[1][9] == 'TAK', 'prowadzący oznacza zgłoszenia jako omówione')
    pg.evaluate("document.querySelector('#mc details').open=true"); pg.click('#mc .durs label:nth-child(2)'); pg.click('#madd'); pg.wait_for_selector('#mc .mdate.unpaid')
    ok(sheet('Spotkania')[-1][3] == 30 and sheet('Spotkania')[-1][5] == 'NIE', 'raport ucznia: dodanie spotkania 30 min (data na czerwono)')
    pg.click('#mc .mdate.unpaid'); pg.wait_for_timeout(800)
    ok(pg.locator('#mc .mdate.unpaid').count() == 0 and sheet('Spotkania')[-1][5] == 'TAK', 'odhaczenie płatności: data zmienia kolor na zielony')
    pg.evaluate("go('spot')"); pg.wait_for_selector('#mc .mdate')
    ok(pg.locator('#mc [data-mf]').count() == 4, 'zakładka Spotkania z filtrami')
    # --- podgląd ucznia z panelu (bez konta, bez zapisu) ---
    nAtt = len(sheet('Próby'))
    pg.evaluate("go('podglad')"); pg.wait_for_selector('#pvbar'); pg.wait_for_selector('#tabbar button')
    pg.evaluate("session([TASKS.find(t=>t.id==='PP-2025-05-1')],'x')"); pg.wait_for_selector('button.o'); pg.click('button.o[data-k="B"]'); pg.click('.cf[data-c="2"]'); pg.wait_for_timeout(1800)
    ok(len(sheet('Próby')) == nAtt and pg.evaluate("localStorage.getItem('qm_q_')===null&&localStorage.getItem('qm_cache_')===null"), 'podgląd ucznia: zadanie można rozwiązać, nic nie trafia na serwer ani do pamięci urządzenia')
    pg.click('#pvbar a'); pg.wait_for_selector('#nav.adm'); ok(pg.locator('#pvbar').count() == 0, 'z podglądu wracam do panelu')
    # --- menu ucznia, pomyłka z potwierdzeniem ---
    pg.goto(BASE + '/matura/'); pg.wait_for_selector('#tabbar button'); pg.click('#tbm'); pg.wait_for_selector('.drawer .it')
    ok(pg.locator('.drawer [data-v="omat"]').count() == 1 and pg.locator('#dout').count() == 1, 'dolny pasek i szuflada menu ucznia (z wylogowaniem)')
    ok(pg.locator('.drawer [data-v="cwicz"]').count() == 0 and pg.locator('.drawer small').count() == 0 and pg.locator('.drawer .it').last.get_attribute('id') == 'dout' and 'Jak to działa' in pg.inner_text('.drawer'), 'szuflada na telefonie: bez pozycji z dolnego paska, same hasła, wylogowanie na końcu')
    pg.keyboard.press('Escape'); pg.click('#tabbar [data-v="cwicz"]'); pg.wait_for_selector('#tq')
    pg.evaluate("session([TASKS.find(t=>t.id==='PP-2025-05-1')],'x')"); pg.wait_for_selector('button.o')
    pg.click('button.o[data-k="A"]'); pg.click('.cf[data-c="3"]'); pg.wait_for_selector('[data-f="slip"]')
    ok('Byłaś pewna odpowiedzi, a pojawił się błąd' in pg.inner_text('#fb'), 'informacja zwrotna o kalibracji („pewna, a błąd”, forma żeńska)')
    ok(pg.locator('[data-f="ok"]').count() == 0, 'po błędnej odpowiedzi zamiast „Rozumiem” jest „Rozumiem, ale pomyliłem się”')
    pg.click('[data-f="slip"]'); pg.wait_for_selector('.sheet .hold')
    ok('gałęzi' in pg.inner_text('.sheet') and pg.locator('#hold').is_disabled(), 'arkusz potwierdzenia: komunikat i blokada do wyboru rodzaju pomyłki')
    pg.click('.sheet [data-k="rachunek"]'); h = pg.locator('#hold').bounding_box()
    pg.mouse.move(h['x'] + 20, h['y'] + 20); pg.mouse.down(); pg.wait_for_timeout(300); pg.mouse.up()
    ok(pg.locator('.sheet').count() == 1, 'krótkie dotknięcie nie zatwierdza deklaracji')
    pg.mouse.down(); pg.wait_for_timeout(1600); pg.mouse.up(); pg.wait_for_timeout(200)
    ok(pg.locator('.sheet').count() == 0 and pg.locator('[data-f="slip"].on').count() == 1, 'przytrzymanie zatwierdza „rozumiem, pomyłka”')
    pg.click('#nx'); pg.wait_for_timeout(1800)
    ok(any(r[1] == 'PP-2025-05-1' and r[3] == 'Rozumiem, pomyłka' and r[4] == 'rachunek' for r in sheet('Zgłoszenia')[1:]), 'pomyłka zapisana na serwerze z rodzajem')
    # --- wzory, tematy, wyzwanie PR, wylogowanie ucznia ---
    pg.goto(BASE + '/matura/'); pg.wait_for_selector('[data-q="1"]'); pg.wait_for_timeout(600)
    pg.evaluate("go('cwicz')")
    at = pg.evaluate("[document.querySelectorAll('.atl .ak.pp').length,document.querySelectorAll('.atl .ak.pr').length,document.querySelectorAll('.atl .ay').length,document.querySelector('main').innerText.includes('Cały arkusz'),document.querySelector('.atl .ak.pp').innerText.split('\\n')[0]]")
    ok(at[0] >= 5 and at[1] == 0 and at[2] >= 2 and not at[3] and at[4] == 'poziom podstawowy', 'Ćwicz: arkusze na osi czasu jako kafelki poziomów, uczeń PP bez kafelków PR %s' % at)
    pg.click('.atl .ak[data-ark="PP-2025-05"]'); pg.wait_for_selector('#tc')
    ok(pg.evaluate("SES.list.length>0&&SES.list.every(t=>t.arkusz==='PP-2025-05')"), 'kafelek arkusza otwiera zadania tego arkusza')
    pg.evaluate("go('cwicz')"); pg.fill('#tq', 'sinus'); pg.wait_for_timeout(200)
    ok(pg.locator('[data-tp="sinusow"]').count() == 1 and pg.locator('[data-wz]').count() >= 1, 'wyszukiwarka tematów znajduje „twierdzenie sinusów” i hasło we wzorach')
    pg.click('[data-tp="sinusow"]'); pg.wait_for_selector('#tc')
    ok(all('VII.3' in t['wym_szczegolowe'] or 'sinusów' in t['tresc'] or 'cosinusów' in t['tresc'] for t in pg.evaluate('SES.list')), 'zestaw tematyczny zawiera tylko zadania z tematu')
    ok(pg.evaluate("SES.list.every(t=>t.poziom!=='PR')"), 'uczeń PP nie dostaje zadań PR w zwykłych zestawach')
    pg.click('#wzb'); pg.wait_for_selector('.modal .wzl'); pg.locator('.modal .wzl').first.click(); pg.wait_for_selector('.modal .crop img')
    ok('strona' in pg.inner_text('.modal') and 'papierową wersję' in pg.inner_text('.modal'), 'Wybrane wzory: wycinek strony, dział i numer strony w broszurze')
    pg.click('#wx'); pg.evaluate("go('cwicz')"); pg.click('#prc'); pg.wait_for_selector('#tc')
    ok(pg.evaluate("SES.list.length===1&&SES.list[0].poziom==='PR'"), 'wyzwanie PR: jedno zadanie z poziomu rozszerzonego')
    pg.goto(BASE + '/matura/#temat=logarytmy'); pg.wait_for_selector('#tc')
    ok(pg.evaluate("SES.title")=='Logarytmy', 'link #temat= otwiera zestaw tematyczny')
    # --- pomoce dydaktyczne ---
    ok('kwadratowa' in pg.evaluate("pomFor(TASKS.find(t=>t.wym_szczegolowe.includes('V.8'))).map(o=>o.id)") and 'liniowa' in pg.evaluate("pomFor(TASKS.find(t=>t.wym_szczegolowe.includes('V.5'))).map(o=>o.id)"), 'pomoce przypisane do zadań według wymagań')
    pg.evaluate("session([TASKS.find(t=>t.wym_szczegolowe.includes('V.8'))],'x')"); pg.wait_for_selector('#tc .pomb[data-pom="kwadratowa"]')
    pg.click('#tc .pomb[data-pom="kwadratowa"]'); pg.wait_for_selector('.sheet.pom iframe'); fr = pg.frame_locator('.sheet.pom iframe')
    fr.locator('#p').wait_for(); fr.locator('#p').fill('-2'); fr.locator('#p').dispatch_event('input')
    ok('(x + 2)²' in fr.locator('#info').evaluate('e=>plainText(e)') and fr.locator('svg.pl path.c1').count() == 1, 'animacja funkcji kwadratowej: suwak p zmienia wzór i wykres')
    fr.locator('header [data-t="pascal"]').click(); fr.locator('#tri .pc').first.wait_for()
    ok(fr.locator('#tri .pc').count() == 66 and fr.locator('#tri .pc.cur').count() == 1, 'trójkąt Pascala z podświetlonym symbolem Newtona')
    fr.locator('header [data-t="okregi"]').click(); fr.locator('#cs [data-c="sz"]').click()
    ok('styczne zewnętrznie' in fr.locator('#info').evaluate('e=>plainText(e)') and 'wspólne styczne: 3' in fr.locator('#info').evaluate('e=>plainText(e)'), 'położenie okręgów: przypadek styczności zewnętrznej')
    fr.locator('header [data-t="newton"]').click(); fr.locator('#wz [data-w="2,-1"]').click()
    ok('a² − 2ab + b²' in fr.locator('#ex').evaluate('e=>plainText(e)').replace('\n', ''), 'dwumian Newtona: kwadrat różnicy jako przypadek (a − b)ⁿ')
    fr.locator('header [data-t="symetrie"]').click(); fr.locator('#ty [data-t="o"]').click()
    ok("A′ = (−1, −1)" in fr.locator('#info').evaluate('e=>plainText(e)'), 'symetria środkowa względem O: obraz wierzchołka')
    fr.locator('header [data-t="okrag"]').click(); fr.locator('#gO').click()
    ok('r² = a² + b² − c = 9' in fr.locator('#gR').evaluate('e=>plainText(e)'), 'równanie okręgu: z postaci ogólnej do kanonicznej')
    fr.locator('header [data-t="przedzialy"]').click(); fr.locator('#ops [data-op="or"]').click()
    ok('A ∪ B = ⟨−3, 5⟩' in fr.locator('#res').evaluate('e=>plainText(e)'), 'przedziały: suma A ∪ B')
    fr.locator('header [data-t="horner"]').click(); fr.locator('#ha').click()
    ok('Reszta: r = 0' in fr.locator('#hi').evaluate('e=>plainText(e)'), 'schemat Hornera: reszta 0 dla c = 3')
    fr.locator('header [data-t="kombi"]').click(); fr.locator('[data-o="0"]').click()
    ok('Kombinacje' in fr.locator('#info').evaluate('e=>plainText(e)') and fr.locator('#lst .chip').count() == 6, 'schematy kombinatoryczne: kombinacje 2 z 4 (6 możliwości)')
    fr.locator('header [data-t="prawd"]').click(); fr.locator('[data-a="six"]').click()
    ok('11/36' in fr.locator('#info').evaluate('e=>plainText(e)'), 'prawdopodobieństwo: co najmniej jedna szóstka = 11/36')
    fr.locator('[data-b="d"]').click(); ok('1/6' in fr.locator('#info').evaluate('e=>plainText(e)'), 'prawdopodobieństwo warunkowe: szóstka pod warunkiem dubletu = 1/6')
    fr.locator('header [data-t="calk"]').click(); fr.locator('[data-pr="fab"]').click()
    ok('0,029' in fr.locator('#info').evaluate('e=>plainText(e)'), 'prawdopodobieństwo całkowite: trzy maszyny, P(A) = 0,029')
    fr.locator('header [data-t="oczek"]').click(); fr.locator('[data-pr="los"]').click()
    ok('= −2' in fr.locator('#info').evaluate('e=>plainText(e)'), 'wartość oczekiwana: loteria, E = −2')
    fr.locator('header [data-t="kwadratowa"]').click(); fr.locator('#km [data-k="il"]').click()
    ok('(x + 1)(x − 3)' in fr.locator('#info').evaluate('e=>plainText(e)'), 'funkcja kwadratowa: postać iloczynowa')
    fr.locator('header [data-t="granica"]').click(); fr.locator('#an').wait_for()
    fr.locator('#n').evaluate("e=>{e.value=40;e.oninput()}")
    ok('4,025' in fr.locator('#info').inner_text(), 'granica funkcji: ciąg Heinego xₙ = 2 + 1/n, f(x₄₀) = 4,025 → 4')
    fr.locator('#gm [data-m="eps"]').click(); ok('δ' in fr.locator('#info').inner_text(), 'granica funkcji: tryb ε–δ wyznacza δ')
    fr.locator('#gf [data-f="skok"]').click(); ok('nie istnieje' in fr.locator('#info').inner_text(), 'granica funkcji: |x|/x w zerze – granica nie istnieje')
    fr.locator('header [data-t="cavalieri"]').click(); fr.locator('#t').evaluate("e=>{e.value=0.6;e.oninput()}")
    ok('2,011' in fr.locator('#info').inner_text() and 'Cavalier' in fr.locator('main').inner_text(), 'zasada Cavalieriego: równe przekroje π(1 − 0,36) ≈ 2,011')
    fr.locator('header [data-t="kulen"]').click(); fr.locator('#n').evaluate("e=>{e.value=5;e.oninput()}")
    ok('5,2638' in fr.locator('#info').inner_text(), 'kule n-wymiarowe: V₅(1) ≈ 5,2638')
    fr.locator('header [data-t="bryly"]').click(); fr.locator('#bk [data-k="stozek"]').click(); ok('trzy razy' in fr.locator('#info').inner_text(), 'bryły: stożek a walec – czynnik ⅓')
    pg.wait_for_timeout(2300)
    pg.click('#pomx'); ok(pg.locator('.sheet.pom').count() == 0, 'okno pomocy zamyka się, zadanie zostaje')
    pg.evaluate("flush()"); pg.wait_for_timeout(1500)
    pr = sheet('Pomoce')[1:]
    ok(any(r[3] >= 2 and r[4] == 'zadanie' and str(r[5]).startswith('P') for r in pr) and not any(r[3] < 2 for r in pr), 'statystyki pomocy: czas na ostatnim narzędziu, źródło „zadanie”, numer zadania; krótkie otwarcia (<2 s) pominięte')
    pg.evaluate("go('pomoce')"); ok(pg.locator('.ptile').count() == 30, 'zakładka Pomoce: 30 narzędzi')
    # --- pomiar: Rasch, kalibracja, powtórki, zakładka Metoda (dane syntetyczne w pamięci strony, bez zapisu) ---
    pg.goto(BASE + '/matura/'); pg.wait_for_selector('[data-q="1"]')
    m = pg.evaluate('''()=>{const keep=S.attempts;const ref=REF().slice(0,30);const d=ymd(new Date(Date.now()-3*864e5));
      const fill=q=>{S.attempts={};ref.forEach((t,i)=>{S.attempts[t.id]=[{p:(i%10)<q*10?t.pkt:0,d,ts:i,h:0,c:3}]});return rasch()};
      const lo=fill(.2),hi=fill(.8),f=forecast(),K=calib(),rv=reviews().length,o={lo:lo.th,hi:hi.th,se:hi.se,f,K,rv,b:bOf({latwosc_cke:.5}),e:expPct(0,[{pkt:1,latwosc_cke:.5}])};
      S.attempts={};ref.slice(0,12).forEach((t,i)=>S.attempts[t.id]=[{p:t.pkt,d,ts:i,h:0}]);o.few=rasch().se;S.attempts=keep;return o}''')
    ok(m['hi'] > m['lo'] + 1 and abs(m['b']) < 1e-9 and abs(m['e'] - .5) < 1e-9, 'model Rascha: θ rośnie z wynikami; b = 0 i P = 0,5 przy łatwości 50%')
    ok(m['se'] < m['few'] and m['f']['lo'] <= m['f']['pct'] <= m['f']['hi'] and 0 <= m['f']['pass'] <= 1, 'błąd standardowy maleje z liczbą zadań; zakres prognozy obejmuje prognozę')
    ok(m['K']['n'] == 30 and abs(m['K']['L']['3'][1] / 30 - .8) < .05 and m['K']['over'] > 0, 'kalibracja: trafność przy „na pewno” i dodatni indeks pewności')
    ok(m['rv'] >= 5, 'powtórki: zadania z błędem sprzed 3 dni czekają na powtórkę')
    pg.evaluate("go('metoda')"); pg.wait_for_selector('#m-prognoza')
    ok('modelu Rascha' in pg.inner_text('main') and pg.locator('.guide[id^="m-"]').count() >= 7, 'zakładka „Metoda”: opis metod dla ucznia')
    pg.evaluate("go('mapa')"); ok('Twoja kalibracja' in pg.inner_text('main'), 'mapa: karta kalibracji ucznia')
    pg.evaluate("go('start')"); ok('działa inaczej' in pg.inner_text('main'), 'start: zaproszenie do poznania metody')
    pg.click('#metNo'); pg.wait_for_timeout(300); ok('działa inaczej' not in pg.inner_text('main'), 'zaproszenie można odłożyć')
    # --- quiz ABCD: wyniki wyłącznie w pamięci urządzenia ---
    pg.evaluate('flush()'); pg.wait_for_timeout(800); nP, nF, nE = len(sheet('Próby')), len(sheet('Zgłoszenia')), len(sheet('Zdarzenia'))
    sent = []; pg.on('request', lambda r: sent.append(r.post_data or '') if r.method == 'POST' and '/exec' in r.url else None)
    pg.evaluate("go('quiz')"); pg.wait_for_selector('#qzok')
    ok('nie trafiają do prowadzącego' in pg.inner_text('main') and 'nie wpływają na prognozę' in pg.inner_text('main'), 'quiz: komunikat, że wyniki zostają na telefonie i nie trafiają do prowadzącego')
    pg.click('#qzok'); pg.click('#qzgo'); pg.wait_for_selector('#qzc button.o')
    for i in range(10):
        t = pg.evaluate('QZ.list[QZ.i]'); pg.click('#qzc button.o[data-k="%s"]' % ('A' if t['poprawna'] != 'A' else 'B') if i < 3 else '#qzc button.o[data-k="%s"]' % t['poprawna'])
        pg.wait_for_selector('#qzn'); pg.click('#qzn'); pg.wait_for_timeout(150)
    pg.wait_for_selector('#qza'); q = pg.evaluate("JSON.parse(localStorage.getItem('qm_quiz_ABC234'))")
    ok('Koniec quizu' in pg.inner_text('main') or 'rekord' in pg.inner_text('main'), 'quiz: ekran wyniku')
    ok(q['games'] == 1 and len(q['err']) == 3 and q['best'] >= 700, 'quiz: wynik, rekord i 3 błędy zapisane w pamięci telefonu')
    pg.wait_for_timeout(1500); pg.evaluate('flush()'); pg.wait_for_timeout(800)
    ok(not any('quiz' in x or '"attempt"' in x for x in sent) and (len(sheet('Próby')), len(sheet('Zgłoszenia')), len(sheet('Zdarzenia'))) == (nP, nF, nE), 'quiz: nic nie trafia na serwer (brak prób, zgłoszeń i zdarzeń)')
    due = pg.evaluate('''()=>{const q=JSON.parse(localStorage.getItem('qm_quiz_ABC234'));const t=Date.now()-3*864e5;Object.keys(q.err).forEach(k=>q.err[k]=t);localStorage.setItem('qm_quiz_ABC234',JSON.stringify(q));
      const fresh=reviews().filter(x=>x.quiz).map(x=>x.t.id);const exp=Object.keys(q.err).filter(k=>!(S.attempts[k]||[]).some(a=>a.ts>t));return [fresh.length,exp.length]}''')
    ok(due[0] == due[1] >= 1, 'quiz: błędy z quizu wracają po dwóch dniach w powtórkach (%d)' % due[0])
    # --- spotkania widoczne dla ucznia ---
    OW = {'type': 'admin', 'pin': '1213'}
    api(dict(OW, op='set', code='ABC-234', mv=True)); mu = api(dict(OW, op='meetAdd', code='ABC-234', date=D(4), time='16:00', dur=60))
    pg.goto(BASE + '/matura/'); pg.wait_for_selector('#smc [data-sk]')
    ok('Spotkanie:' in pg.inner_text('#smc') and 'opłac' not in pg.inner_text('#smc'), 'uczeń widzi najbliższe spotkanie na starcie, bez płatności')
    pg.click('#smc [data-sn="%s"]' % mu['id']); pg.wait_for_selector('#smc [data-so="0"]')
    pg.fill('#smc [data-so="0"]', D(5) + 'T17:30'); pg.fill('#smn', 'Mam dodatkowy angielski'); pg.click('#smc [data-ss="%s"]' % mu['id'])
    pg.wait_for_function("document.querySelector('#smc').innerText.includes('Twoje propozycje')")
    ok('Prowadzący odpowie' in pg.inner_text('#smc'), 'uczeń pisze, że termin nie pasuje, i proponuje inny')
    m = [x for x in api(dict(OW, op='meetings'))['meetings'] if x['id'] == mu['id']][0]
    ok(m['st'] == 'nie pasuje' and m['opts'] == [D(5) + ' 17:30'], 'propozycja ucznia zapisana przy spotkaniu')
    api(dict(OW, op='meetSet', id=mu['id'], accept=D(5) + ' 17:30'))
    pg.goto(BASE + '/matura/'); pg.wait_for_selector('#smc [data-sk="%s"]' % mu['id']); pg.click('#smc [data-sk="%s"]' % mu['id'])
    pg.wait_for_function("document.querySelector('#smc').innerText.includes('Potwierdzone')")
    ok(True, 'uczeń potwierdza przyjęty termin')
    # --- skórki, dźwięk ---
    pg.evaluate("go('ust')"); pg.wait_for_selector('[data-s="snd"]')
    ok(pg.is_checked('[data-s="snd"]'), 'dźwięk dobrej odpowiedzi domyślnie włączony, z wyłącznikiem w Ustawieniach')
    ok(pg.evaluate("typeof chime==='function'&&(chime(true),true)"), 'dźwięk dobrej odpowiedzi działa bez błędu')
    for th in ['swieta', 'brazylia']:
        ok(pg.locator('[data-t="%s"]' % th).count() == 1, 'skórka %s do wyboru' % th)
    pg.click('[data-t="swieta"]'); pg.wait_for_selector('.qx-vil', state='attached', timeout=4000)
    ok(pg.evaluate("document.documentElement.dataset.theme") == 'swieta', 'skórka „Święta” z ozdobami niezależnie od przełącznika prowadzącego')
    pg.screenshot(path='/tmp/sk_swieta.png')
    pg.click('[data-t="brazylia"]'); pg.wait_for_timeout(2500)
    ok(pg.locator('.qx-vil').count() == 0 or pg.evaluate("QSwieta.on()"), 'po zmianie skórki ozdoby znikają (gdy motyw sezonowy wyłączony)')
    pg.evaluate("go('start')"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/sk_brazylia.png')
    pg.evaluate("go('ust')"); pg.click('[data-t="morze"]')
    # --- ankieta schowana w Ustawieniach ---
    pg.evaluate("go('ust')"); pg.wait_for_selector('#ankgo')
    ok('Twoja opinia' in pg.inner_text('main'), 'ankieta: karta na dole Ustawień, bez wyskakującej prośby')
    pg.click('#ankgo'); pg.wait_for_selector('.ankr')
    ok(pg.locator('.ankr').count() == 13 and pg.is_disabled('#anks'), 'ankieta: 13 stwierdzeń, wysyłka zablokowana do pełnych odpowiedzi')
    for i, v in enumerate([5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 4, 5, 4]): pg.click('.ankr .chip[data-i="%d"][data-v="%d"]' % (i, v))
    pg.fill('#ank1', 'Kalibracja pewności'); pg.click('#anks'); pg.wait_for_selector('#ankb')
    ok('Dziękuję' in pg.inner_text('main') and pg.evaluate("localStorage.getItem('qm_qm_ank_ABC234')||localStorage.getItem('qm_ank_ABC234')") is not None, 'ankieta: podziękowanie i znacznik na urządzeniu')
    pg.click('#ankb'); pg.wait_for_selector('#ankc')
    ok(pg.locator('#ankgo').count() == 0 and 'następnym' in pg.inner_text('#ankc'), 'ankieta: w tym miesiącu zamiast przycisku podziękowanie')
    ok(api({'type': 'admin', 'pin': '1213', 'op': 'survey'})['survey'] == {'n': 1}, 'ankieta: jedna odpowiedź – wyniki ukryte')
    nc = api({'type': 'admin', 'pin': '1213', 'op': 'add', 'name': 'Drugi Uczeń'})['code']; nc2 = api({'type': 'admin', 'pin': '1213', 'op': 'add', 'name': 'Trzeci Uczeń'})['code']
    api({'type': 'survey', 'code': nc, 'v': '1', 'a': [3] * 13, 't1': 'Pomoce dydaktyczne', 't2': 'Ciemny motyw'})
    ok(api({'type': 'survey', 'code': nc.replace('-', '').lower(), 'v': '1', 'a': [3] * 13}).get('again') == 1, 'ankieta: kod bez myślnika rozpoznany jako ten sam uczeń')
    ok(api({'type': 'admin', 'pin': '1213', 'op': 'survey'})['survey'] == {'n': 2}, 'ankieta: dwie odpowiedzi – nadal tylko liczba')
    api({'type': 'survey', 'code': nc2, 'v': '1', 'a': [4] * 13})
    sv = api({'type': 'admin', 'pin': '1213', 'op': 'survey'})['survey']
    ok(sv['n'] == 3 and sv['sus'][-1] == 100 and len(sv['plus']) == 2 and len(sv['minus']) == 1, 'ankieta: zestawienie z wynikiem SUS (%s)' % sv.get('sus'))
    pg.goto(BASE + '/matura/'); pg.wait_for_selector('[data-q="1"]'); pg.evaluate("go('ust')"); pg.click('#rst'); pg.wait_for_selector('#code')
    ok(pg.evaluate("localStorage.getItem('qm_code')") is None, 'uczeń wylogowuje się z urządzenia')
    # --- nauczyciel w panelu ---
    pg.evaluate("localStorage.removeItem('qm_pin');localStorage.removeItem('qm_login')"); pg.goto(BASE + '/matura/#admin'); pg.wait_for_selector('#pin')
    tt = api({'type': 'admin', 'pin': '1213', 'op': 'addTeacher', 'name': 'Anna Kowalska'}); api({'type': 'admin', 'login': tt['login'], 'pin': tt['pin'], 'op': 'add', 'name': 'Uczeń Anny'})
    pg.fill('#lg', tt['login']); pg.fill('#pin', tt['pin']); pg.click('#go'); pg.wait_for_selector('[data-c]')
    nv = pg.inner_text('nav')
    ok('Statystyki' not in nv and 'Podręcznik' in nv and 'Anna Kowalska' in pg.inner_text('main'), 'nauczyciel widzi swoją listę i podręcznik, bez statystyk')
    pg.click('#mb'); pg.click('.drawer details.look summary'); pg.wait_for_selector('.drawer [data-at="stokrotki"]'); pg.click('.drawer [data-at="stokrotki"]')
    ok(pg.evaluate("document.documentElement.dataset.theme") == 'stokrotki', 'prowadzący zmienia skórkę panelu w menu')
    pg.click('.drawer [data-v="guide"]'); pg.wait_for_selector('.guide h2')
    ok('Katalog sygnałów' in pg.inner_text('main') and 'Model pomiaru' in pg.inner_text('main'), 'podręcznik metodologiczny dostępny w panelu')
    ok(pg.locator('.guide .ucz').count() >= 7 and pg.locator('.toc a').count() >= 12 and pg.locator('.guide .katex').count() >= 5, 'podręcznik: spis treści, wzory LaTeX, oznaczone fragmenty dla ucznia')
    pg.click('#gm'); pg.wait_for_selector('#m-kalibracja')
    ok('Podgląd' in pg.inner_text('main') and pg.locator('.guide[id^="m-"]').count() >= 7, 'podgląd zakładki „Metoda” ucznia z podręcznika')
    pg.click('nav button[data-v="lista"]'); pg.click('#out'); pg.wait_for_selector('#pin')
    ok(pg.evaluate("localStorage.getItem('qm_pin')") is None, 'prowadzący wylogowuje się')
    pg.fill('#lg', ''); pg.fill('#pin', '1213'); pg.click('#go'); pg.wait_for_selector('[data-c]')
    pg.click('nav button[data-v="stat"]'); pg.wait_for_selector('.heat')
    ok('Grupy nauczycieli' in pg.inner_text('main') and pg.locator('svg rect').count() > 0, 'właściciel widzi statystyki zbiorcze z wykresami')
    pg.wait_for_selector('#ankst table')
    ok('średni wynik SUS' in pg.inner_text('#ankst') and 'Kalibracja pewności' in pg.inner_text('#ankst'), 'właściciel widzi wyniki ankiety w Statystykach')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'matura_statystyki.png'), full_page=True)
    pg.click('nav button[data-v="naucz_t"]'); pg.wait_for_selector('#tadd')
    ok('akowalska' in pg.inner_text('main'), 'właściciel widzi konta nauczycieli')
    pg.evaluate("go('opow')"); pg.wait_for_selector('details.opv'); pg.click('details.opv[data-id="PR-2025-05-6"] summary'); pg.wait_for_selector('details.opv[data-id="PR-2025-05-6"] .opow .katex')
    ok('Rozwiązania-opowieści' in pg.inner_text('main') and pg.locator('details.opv').count() >= 3 and 'Zapis skrócony' in pg.inner_text('details.opv[data-id="PR-2025-05-6"]'), 'właściciel: zakładka Opowieści z listą i podglądem opowieści')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'matura_opowiesci.png'), full_page=True)
    pg.click('details.opv[data-id="PP-2026-06-32"] summary'); pg.wait_for_selector('details.opv[data-id="PP-2026-06-32"] .ruch input')
    rv = pg.evaluate("""()=>{const r=document.querySelector('details.opv[data-id="PP-2026-06-32"] .ruch'),i=r.querySelector('input');const out=[];
      for(const v of ['0.5','1','1.5']){i.value=v;i.dispatchEvent(new Event('input'));out.push(r.querySelector('.r-pv').textContent)}return out.join('|')+'|'+r.querySelectorAll('.r-tr circle').length}""")
    ok(rv == '7,25|7,00|7,25|3', 'ruchomy rysunek w opowieści: suwak zmienia pole trójkąta i zostawia ślady prób (%s)' % rv)
    pg.click('details.opv[data-id="PR-2024-12-5"] summary'); pg.wait_for_selector('details.opv[data-id="PR-2024-12-5"] .ruch button[data-m="war"]')
    sp = pg.evaluate("""()=>{const r=document.querySelector('details.opv[data-id="PR-2024-12-5"] .ruch');r.querySelector('button[data-m="war"]').click();
      const g=r.querySelector('svg');return [g.querySelectorAll('rect').length,g.querySelectorAll('rect.qA').length,g.querySelectorAll('rect.qA.qB').length,g.dataset.m,r.querySelector('.rout').textContent.includes('505')].join('|')}""")
    ok(sp == '1000|505|245|war|true', 'społeczność 1000 osób: siatka 25×40 i podświetlenie warunku (%s)' % sp)
    # usunięcie ucznia z panelu: eksport danych, potwierdzenie kodem, powrót do listy
    ux = api({'type': 'admin', 'pin': '1213', 'op': 'add', 'name': 'Uczeń Próbny'})['code']
    pg.evaluate("ROSTER=null;go('lista')"); pg.wait_for_selector('[data-c="%s"]' % ux); pg.click('[data-c="%s"]' % ux); pg.wait_for_selector('#dane')
    with pg.expect_download() as dl: pg.click('#exp')
    ex = json.load(open(dl.value.path()))
    ok(ex['uczen']['kod'] == ux and ex['uczen']['imie'] == 'Uczeń Próbny' and 'stan' in ex, 'eksport danych ucznia do pliku JSON')
    pg.click('#del'); ok(pg.is_visible('#delbox') and pg.is_disabled('#delgo'), 'usunięcie: ostrzeżenie, przycisk zablokowany do wpisania kodu')
    pg.fill('#delc', 'ABC-234'); ok(pg.is_disabled('#delgo'), 'cudzy kod nie odblokowuje usunięcia')
    if SHOTS: pg.fill('#delc', ux[:3]); pg.locator('#dane').screenshot(path=os.path.join(SHOTS, 'matura_usun_ucznia.png'))
    pg.fill('#delc', ux.lower()); pg.click('#delgo'); pg.wait_for_selector('#delok')
    ok(pg.locator('[data-c="%s"]' % ux).count() == 0 and 'Uczeń Próbny' in pg.inner_text('#delok'), 'po usunięciu lista bez ucznia i komunikat')
    ok(not errs, 'brak błędów JavaScript: %s' % errs)
    b.close()
print('Q Matura: wszystkie testy zaliczone')
