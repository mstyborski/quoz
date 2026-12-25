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

# pomoce.html: najpierw kategoria (górny pasek), potem narzędzie (drugi pasek)
_GR = [re.findall(r"\['(\w+)','", g) for g in re.findall(r"\['[^']+',\[(.*?)\]\]\]", re.search(r"const GROUPS=\[(.*?)\];\nconst TOOLS", open(os.path.join(os.path.dirname(__file__), '..', 'matura', 'pomoce.html'), encoding='utf8').read(), re.S).group(1))]
def narz(fr, t):
    g = next(i for i, g in enumerate(_GR) if t in g)
    fr.locator(f'header .hr1 [data-g="{g}"]').click(); fr.locator(f'header .hr1 [data-g="{g}"].on').wait_for()   # przejście do kategorii (zmiana adresu) skończone
    fr.locator(f'header .hr2 [data-t="{t}"]').click(); fr.locator(f'header .hr2 [data-t="{t}"].on').wait_for()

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
ok([a[1:] for a in S2['anim']] == [['pochodna', 'zadanie', 1, 95]], 'statystyki pomocy: otwarcia, czas, źródło, uczniowie')
ok(api({'type': 'admin', 'pin': '1213', 'op': 'student', 'code': 'ABC-234'})['pom'][0]['t'] == 'pochodna', 'raport ucznia: lista użytych pomocy')
_prob = lambda t: sum(a[2] for a in S2['akt'] if S2['u'][a[0]][0] == t)
ok(_prob('akowalska') == 1 and _prob('') == 3 and any(z[1] == 'PP-2025-05-1' and S2['u'][z[0]][0] == 'akowalska' for z in S2['zad']), 'statystyki zbiorcze rozdzielone na grupy nauczycieli')
ok(api(dict(T, op='stats'))['ok'] == 0, 'nauczyciel nie widzi statystyk zbiorczych')
OW = {'type': 'admin', 'pin': '1213'}
ok(api(dict(OW, op='opowSet', id='PR-2025-05-6', h='abc', on=1))['ok'] == 1 and api(dict(OW, op='opowLoad'))['rev']['PR-2025-05-6']['h'] == 'abc', 'korekta opowieści: właściciel zaznacza „sprawdzona”, serwer pamięta skrót treści')
ok(api(dict(T, op='opowLoad'))['ok'] == 0 and api(dict(T, op='opowSet', id='PR-2025-05-6', h='x', on=1))['ok'] == 0, 'korekta opowieści: nauczyciel nie widzi i nie zmienia znaczników')
ok(api(dict(OW, op='opowSet', id='<b>x', h='x', on=1))['ok'] == 0, 'korekta opowieści: zły identyfikator odrzucony')
api(dict(OW, op='opowSet', id='PR-2025-05-6', on=0)); ok('PR-2025-05-6' not in api(dict(OW, op='opowLoad'))['rev'], 'korekta opowieści: odznaczenie usuwa wpis')
off = api({'type': 'admin', 'pin': '1213', 'op': 'setTeacher', 'tlogin': 'akowalska', 'on': False})
ok(off['ok'] and 'wyłączone' in api(dict(T, op='load'))['error'], 'wyłączone konto nauczyciela nie wchodzi')
np_ = api({'type': 'admin', 'pin': '1213', 'op': 'setTeacher', 'tlogin': 'akowalska', 'on': True, 'newPin': 1})
ok(api(dict(T, pin=np_['pin'], op='load'))['ok'] == 1, 'nowy PIN nauczyciela działa')
TPIN = np_['pin']
# --- limit uczniów nauczyciela (ustawia tylko właściciel, serwer pilnuje) ---
TL = dict(T, pin=TPIN)
ok(api(dict(TL, op='load'))['limit'] == 0 and api(dict(TL, op='add', name='Bez limitu'))['ok'] == 1, 'limit: domyślnie bez ograniczeń')
lm = api({'type': 'admin', 'pin': '1213', 'op': 'setTeacher', 'tlogin': 'akowalska', 'limit': '3'})
ok(lm['ok'] and lm['teachers'][0]['limit'] == 3 and api(dict(TL, op='load'))['limit'] == 3, 'limit: właściciel ustawia limit, nauczyciel go widzi')
ok(api({'type': 'admin', 'pin': '1213', 'op': 'setTeacher', 'tlogin': 'akowalska', 'limit': '2,5'})['ok'] == 0 and api({'type': 'admin', 'pin': '1213', 'op': 'setTeacher', 'tlogin': 'akowalska', 'limit': '-1'})['ok'] == 0, 'limit: niepoprawna wartość odrzucona')
api(dict(TL, op='setTeacher', tlogin='akowalska', limit='99')); api(dict(TL, op='defaults', limit=99, poolN=5))
ok(api(dict(TL, op='load'))['limit'] == 3, 'limit: nauczyciel nie zmienia własnego limitu')
a3 = api(dict(TL, op='add', name='Trzeci uczeń'))
full = api(dict(TL, op='add', name='Czwarty uczeń'))
ok(a3['ok'] == 1 and full['ok'] == 0 and full.get('full') == 1 and 'Limit uczniów na Twoim koncie (3)' in full['error'] and len(api(dict(TL, op='load'))['students']) == 3, 'limit: po wykorzystaniu limitu nauczyciel nie doda ucznia i dostaje komunikat')
fo = api({'type': 'admin', 'pin': '1213', 'op': 'add', 'name': 'Od właściciela', 'teacher': 'akowalska'})
ok(fo['ok'] == 0 and 'Na koncie nauczyciela Anna Kowalska' in fo['error'], 'limit: właściciel też nie dopisze ucznia ponad limit')
mv = api({'type': 'admin', 'pin': '1213', 'op': 'set', 'code': 'ABC-234', 'teacher': 'akowalska'})
ok(mv['ok'] == 0 and api({'type': 'admin', 'pin': '1213', 'op': 'student', 'code': 'ABC-234'})['state'] and [s for s in api({'type': 'admin', 'pin': '1213', 'op': 'load'})['students'] if s['code'] == 'ABC-234'][0]['teacher'] == '', 'limit: przeniesienie ucznia do nauczyciela z wykorzystanym limitem odrzucone')
ok(api(dict(TL, op='set', code=a3['code'], level='PR'))['ok'] == 1, 'limit: zmiany istniejących uczniów działają przy wykorzystanym limicie')
api({'type': 'admin', 'pin': '1213', 'op': 'setTeacher', 'tlogin': 'akowalska', 'limit': '2'})
ok(len(api(dict(TL, op='load'))['students']) == 3 and api(dict(TL, op='add', name='Czwarty uczeń'))['ok'] == 0, 'limit: obniżenie limitu nikogo nie usuwa, blokuje dodawanie')
TLIM = [s['code'] for s in api(dict(TL, op='load'))['students'] if s['name'] in ('Bez limitu', 'Trzeci uczeń')]
for kd in TLIM: api(dict(TL, op='delStudent', code=kd, confirm=kd))
cl = api({'type': 'admin', 'pin': '1213', 'op': 'setTeacher', 'tlogin': 'akowalska', 'limit': ''})
ok(cl['teachers'][0]['limit'] == 0 and len(api(dict(TL, op='load'))['students']) == 1, 'limit: puste pole usuwa limit')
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
    mt = pg.inner_text('main'); ok('Cześć, Ola!' in mt and 'Ola Testowa' not in mt, 'uczeń zalogowany, ekran startowy z samym imieniem w powitaniu')
    ok(pg.evaluate("[guessG('Ola Testowa'),guessG('Kuba Nowak'),guessG('Jan Kowal'),guessG('Noemi Lis')].join()") == 'f,m,m,f', 'forma gramatyczna zgadywana z imienia')
    ok(pg.evaluate("gx('Rozumiem, ale pomyliłem się')+'|'+gx('nie pominąłeś',false)+'|'+gx('nie zdałem',false)") == 'Rozumiem, ale pomyliłam się|nie pominęłaś|nie zdałem', 'formy żeńskie (cytaty w 1. osobie bez zmian)')
    # treść wymagań: wzory w LaTeX; wersja tekstowa (podpowiedź, wyszukiwanie, schowek) bez znaczników
    wt = pg.evaluate(r"[Object.keys(WYM).filter(c=>/[$\\{}]/.test(wymTxt(c))),wymTxt('IX.4')]")
    ok(not wt[0] and wt[1].endswith('(x − a)² + (y − b)² = r²'), 'wymagania: tekst bez znaczników LaTeX %s' % wt)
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
    # zakreślacz na iPhonie: Safari czyści zaznaczenie już przy dotknięciu paska; kolor ma się nałożyć na zapamiętany zakres
    ios = pg.evaluate("""async()=>{const t={id:'T-ios',opowiesc:'Zauważmy, że suma kątów trójkąta jest stała.',rozwiazanie:'x'};
      const box=document.createElement('div');box.innerHTML=solHTML(t);document.querySelector('main').appendChild(box);rend(box);
      const tx=box.querySelector('.opow p').firstChild,r=document.createRange();r.setStart(tx,0);r.setEnd(tx,8);
      const s=getSelection();s.removeAllRanges();s.addRange(r);await new Promise(f=>setTimeout(f,80));s.removeAllRanges();await new Promise(f=>setTimeout(f,120));
      const b=document.querySelector('.hlbar.on .hlb.c2');if(!b){box.remove();return 'pasek zniknął'}
      b.dispatchEvent(new TouchEvent('touchstart',{bubbles:true,cancelable:true}));b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}));b.click();
      const m=[...box.querySelectorAll('mark.qhl.c2')].map(e=>e.textContent).join('|');box.querySelector('.hlclr').click();box.remove();return m}""")
    ok(ios == 'Zauważmy', 'zakreślacz: działa, gdy telefon czyści zaznaczenie przy dotknięciu paska (%s)' % ios)
    pg.wait_for_timeout(1600)
    ok(len(re.findall(r'PP-20\d\d-(?:\d\dS?|Q\d+)-', sheet('Uczniowie')[1][9])) == 6, 'pula tygodnia wylosowana i zapisana na serwerze (6 zadań)')
    pg.click('[data-q="1"]'); pg.wait_for_selector('#tc')
    t = pg.evaluate('SES.list[0]')
    if pg.locator('#hb').count(): pg.click('#pmc [data-pm="w"]'); pg.click('#hb'); pg.click('#pmz')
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
    ok('Cześć, Ola!' in pg.inner_text('main'), 'kod zapamiętany na urządzeniu')
    # --- panel prowadzącego ---
    pg.goto(BASE + '/matura/#admin'); pg.wait_for_selector('#pin'); pg.fill('#pin', '1213'); pg.click('#go')
    pg.wait_for_selector('[data-c="ABC-234"]')
    ok(pg.evaluate("(()=>{const d='2020-01-01',L=[{date:d,time:'',dur:15},{date:d,time:'13:45',dur:60},{date:d,time:'09:00',dur:30}].sort(mSort);return L.map(m=>m.time||'-').join()+'|'+(mEnd(L[0])<mEnd(L[1]))+'|'+mEndHM(L[1])+'|'+mWhen(L[1],'')})()") == '09:00,13:45,-|true|14:45|śr. 1 sty 2020, 13:45', 'oś spotkań: kolejność według godziny, spotkanie bez godziny na końcu dnia')
    pg.evaluate("window._v=view;window._m=ROSTER.meetings;ROSTER.meetings=[{id:'x1',code:'ABC-234',name:'Ola',date:todayISO(),time:'00:00',dur:15,kind:'spotkanie'},{id:'x2',code:'ABC-234',name:'Ola',date:todayISO(),time:'',dur:15,kind:'konsultacje'}];go('pulpit')"); pg.wait_for_selector('#pSp')
    tl = pg.locator('.tln').first.inner_html()
    ok(tl.index('ev past') < tl.index('nowln') < tl.index('data-tset="x2"'), 'pulpit: minione dziś spotkanie nad kreską „teraz”, spotkanie bez godziny pod nią z przyciskiem „ustal godzinę”')
    pg.evaluate("ROSTER.meetings=window._m;go(window._v)"); pg.wait_for_selector('[data-c="ABC-234"]')
    ok('Baza zadań' not in pg.inner_text('main') and 'Linki do tematów' not in pg.inner_text('main'), 'karta Uczniowie bez bazy zadań')
    pg.click('#nav [data-v="baza"], #nav button:has-text("Baza zadań")'); pg.wait_for_timeout(400)
    ok('Baza zadań' in pg.inner_text('main') and 'Linki do tematów' in pg.inner_text('main') and pg.locator('main table tr').count() > 2, 'baza zadań CKE i linki do tematów w osobnej pozycji menu')
    pg.screenshot(path='/tmp/baza.png', full_page=True)
    pg.evaluate("go('lista')"); pg.wait_for_selector('.ulr [data-kl="ABC-234"]')
    ok(pg.locator('.ulr').count() == len([x for x in api({'type': 'admin', 'pin': '1213', 'op': 'load'})['students']]), 'zwarta lista: jeden wiersz na ucznia')
    ok(pg.locator('.ulr .unr').all_inner_texts() == [f'{i + 1}.' for i in range(pg.locator('.ulr').count())], 'uczniowie ponumerowani po kolei')
    pg.fill('#nn', 'Ela Dodana'); pg.click('#add'); pg.wait_for_selector('.modal .tlink.kod')
    kd = pg.inner_text('.modal .tlink.kod code'); lk = pg.get_attribute('.modal .tlink:nth-of-type(2) .cpy', 'data-cpy')
    ok(re.fullmatch(r'[A-Z0-9]{3}-[A-Z0-9]{3}', kd) and lk.endswith('?k=' + kd.replace('-', '')) and 'Dodano ucznia' in pg.inner_text('.modal'), 'po dodaniu ucznia okno z kodem i linkiem logowania')
    ok(kd in pg.get_attribute('.modal .tlink:nth-of-type(3) .cpy', 'data-cpy'), 'okno: gotowa wiadomość z kodem')
    pg.evaluate("window._sh=null;navigator.share=d=>{window._sh=d;return Promise.resolve()}"); pg.click('.modal [data-shr]'); pg.wait_for_timeout(200)
    sh = pg.evaluate('window._sh') or {}
    ok(kd in (sh.get('text') or '') and lk in sh.get('text', ''), 'okno: „Prześlij” otwiera udostępnianie z wiadomością (link i kod)')
    pg.evaluate("delete navigator.share;Object.defineProperty(navigator,'share',{value:undefined,configurable:true})"); pg.click('.modal [data-x]'); pg.click('[data-kl="%s"]' % kd); pg.wait_for_selector('.modal [data-shr]'); pg.click('.modal [data-shr]')
    ok(pg.locator('.modal [data-shrv] a[href^="mailto:"]').is_visible() and 'wa.me' in pg.inner_html('.modal [data-shrv]'), 'bez menu udostępniania: e-mail, WhatsApp i SMS')
    pg.click('.modal [data-x]'); ok(pg.locator('.modal').count() == 0, 'okno zamyka przycisk „Gotowe”')
    pg.click('[data-kl="%s"]' % kd); pg.wait_for_selector('.modal .tlink.kod'); ok(pg.inner_text('.modal .tlink.kod code') == kd and 'Kod i link logowania' in pg.inner_text('.modal'), 'z listy: kod i link do ponownego wysłania')
    pg.keyboard.press('Escape'); ok(pg.locator('.modal').count() == 0, 'okno zamyka klawisz Esc')
    pg.click('[data-c="ABC-234"]'); pg.wait_for_selector('#disc')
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
    ok(pg.locator('.drawer [data-v="cwicz"]').count() == 0 and pg.locator('.drawer small').count() == 0 and pg.locator('.drawer .it').last.get_attribute('id') == 'dout' and 'Jak to działa' in pg.inner_text('.drawer') and pg.locator('.drawer #dpol').count() == 1, 'szuflada na telefonie: bez pozycji z dolnego paska, same hasła, „Poleć Q Maturę”, wylogowanie na końcu')
    pinZap = pg.evaluate("localStorage.getItem('qm_pin')")
    ok(bool(pinZap) and pg.locator('#dadm').count() == 1, 'prowadzący zalogowany na tym urządzeniu widzi w menu ucznia przejście do panelu')
    pg.evaluate("localStorage.removeItem('qm_pin')"); pg.reload(); pg.wait_for_selector('#tabbar button'); pg.click('#tbm'); pg.wait_for_selector('.drawer .it')
    ok(pg.locator('#dadm').count() == 0 and 'Panel prowadzącego' not in pg.inner_text('.drawer'), 'uczeń nie widzi w menu przejścia do panelu prowadzącego')
    pg.evaluate("p=>localStorage.setItem('qm_pin',p)", pinZap); pg.reload(); pg.wait_for_selector('#tabbar button')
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
    pg.click('.atl .ak[data-ark="PP-2025-05"]'); pg.wait_for_selector('.sheet #arkAll')
    ok('pełną wagę' in pg.inner_text('.sheet') and 'z połową wagi' in pg.inner_text('.sheet') and pg.locator('.sheet .az').count() > 20, 'kafelek arkusza: próba generalna albo wybór zadań, z informacją o wadze w prognozie')
    pg.locator('.sheet .az').nth(1).click(); pg.locator('.sheet .az').nth(2).click(); pg.click('#arkSel'); pg.wait_for_selector('#tc')
    ok(pg.evaluate("SES.tr==='w'&&SES.list.length===2") and 'połową wagi' in pg.inner_text('main'), 'wybór zadań: sesja z dwóch zadań w trybie ćwiczenia, oznaczona w nagłówku')
    pg.locator('#tc button.o').first.click(); pg.wait_for_timeout(150)
    if pg.locator('.cf').count(): pg.locator('.cf').first.click()
    pg.wait_for_selector('#nx'); pg.wait_for_timeout(1800)
    ok(pg.evaluate("lastScore(SES.list[0].id).tr==='w'") and any(r[1] == 'PP-2025-05-2' and r[11] == 'wybór ucznia' for r in sheet('Próby')[1:]), 'tryb próby zapisany w stanie i na serwerze (kolumna Tryb)')
    ok(pg.evaluate("(()=>{const t=SES.list[0],a=lastScore(t.id);a.tr='a';const x=rasch().se;a.tr='w';const y=rasch().se;return y>x})()"), 'wynik z wyboru ma mniejszą wagę: szerszy błąd pomiaru')
    pg.evaluate("go('cwicz')"); pg.click('.atl .ak[data-ark="PP-2025-05"]'); pg.wait_for_selector('.sheet #arkAll'); pg.click('#arkAll'); pg.wait_for_selector('#tc')
    ok(pg.evaluate("SES.list.length>30&&SES.list.every(t=>t.arkusz==='PP-2025-05')&&SES.tr==='a'&&SES.lim===10800") and 'zostało' in pg.inner_text('#tmr'), 'próba generalna: cały arkusz po kolei z odliczaniem 180 minut')
    first = pg.evaluate("SES.list[0].id"); pg.click('#skip')
    ok(pg.evaluate("SES.list[SES.list.length-1].id") == first and pg.evaluate("SES.i") == 0, '„Wrócę później” odkłada zadanie na koniec arkusza')
    # --- zadania autorskie ---
    ok(pg.evaluate("ZEST.length>=2&&!ARKS.some(a=>AUTA(a.id))&&TASKS.filter(t=>AUTA(t.arkusz)).every(t=>!CKE(t))&&!pathPick(99,'PP').some(AUTA)"), 'zadania autorskie: poza arkuszami CKE i ścieżką')
    pg.evaluate("S.settings.path=S.settings.path;go('cwicz')"); pg.wait_for_selector('#autc .ak')
    pg.click('#autc .ak.pp'); pg.wait_for_selector('.sheet .agrid.au')
    ok('Próba generalna' not in pg.inner_text('.sheet') and pg.locator('.sheet .az').count() == 13 and 'Stereometria' in pg.inner_text('.sheet'), 'zadania autorskie: okno zestawu z nazwami działów, bez próby generalnej')
    pg.click('#asx')
    # serwer zapisuje próby ze wszystkich rodzajów arkuszy: zestaw autorski (Q1), arkusz przykładowy (P), dawny arkusz II (X)
    pg.evaluate("['PP-2026-Q1-2','PR-2023-P-1','PR-2002-05X-11'].forEach(id=>push({k:'attempt',id,p:1,pkt:1,d:today(),ts:Date.now()}));flush()"); pg.wait_for_timeout(1500)
    ok({'PP-2026-Q1-2', 'PR-2023-P-1', 'PR-2002-05X-11'} <= {r[1] for r in sheet('Próby')[1:]}, 'próby z zestawu autorskiego, arkusza przykładowego i dawnego arkusza II są na serwerze')
    # --- ścieżka arkuszy ---
    pg.evaluate("go('cwicz')"); pg.click('#pathc [data-pa="new"]'); pg.wait_for_selector('.sheet #psave')
    pg.click('#pp'); pg.wait_for_timeout(100)
    ok(pg.inner_text('#pn') == '3' and 'części' in pg.inner_text('#psum'), 'formularz ścieżki: liczba arkuszy i podsumowanie rozkładu')
    pg.click('#pm'); pg.click('#psave'); pg.wait_for_timeout(200)
    pa = pg.evaluate("(()=>{const P=S.settings.path,I=pathItems();return [P.a.length,I.length,I.every(it=>it.date>=P.s&&it.date<=P.e),JSON.stringify(P).length,I.filter(it=>it.date===today()).length]})()")
    ok(pa[0] == 2 and pa[1] >= 4 and pa[2] and pa[3] < 400, 'ścieżka: 2 arkusze w częściach, wszystkie terminy w zakresie, zapis mieści się w ustawieniach %s' % pa)
    ok(pg.locator('#pathc .prog i').count() == pa[1] and 'Twoja ścieżka: 2 arkusze' in pg.inner_text('#pathc'), 'karta ścieżki na stronie Ćwicz')
    pg.evaluate("(()=>{const P=S.settings.path;P.s=isoAdd(-5);P.d=P.d.map((x,i)=>i?x+5:0);save()})()"); pg.evaluate("go('cwicz')")
    ok('Plan trochę się przesunął' in pg.inner_text('#pathc') or 'zaglądasz do ścieżki' in pg.inner_text('#pathc') or 'nie przekreśla' in pg.inner_text('#pathc'), 'zaległa część: ciepłe słowa zamiast upomnienia')
    pg.click('#pathc [data-pa="shift"]'); pg.wait_for_timeout(150)
    ok(pg.evaluate("pathState().late.length===0&&pathItems().every(it=>it.done||it.date>today())"), 'rozłożenie zaległości od jutra')
    pg.evaluate("go('start')")
    ok('Ścieżka:' in pg.inner_text('#tlc') and 'Termin ścieżki' in pg.inner_text('#tlc'), 'oś czasu na Starcie pokazuje części ścieżki i termin')
    pg.evaluate("(()=>{const P=S.settings.path;P.d[0]=dDiff(P.s,today());save()})()"); pg.evaluate("go('start')")
    ok(pg.locator('#nowc [data-tl="later"]').count() == 1 and 'Ścieżka:' in pg.inner_text('#nowc h2'), 'karta „Teraz”: dzisiejsza część ścieżki z przyciskiem „Dziś nie dam rady”')
    pg.click('#nowc [data-tl="later"]'); pg.wait_for_selector('.sheet #lsm')
    ok('Wskazówka' in pg.inner_text('.sheet'), 'odkładanie: dobre słowo i wskazówka')
    pg.click('#lsm'); pg.wait_for_timeout(150)
    ok(pg.evaluate("pathItems()[0].date>today()"), 'dzisiejsza część przesunięta na kolejne dni')
    pg.evaluate("(()=>{const P=S.settings.path;P.d[0]=dDiff(P.s,today());save()})()"); pg.evaluate("go('cwicz')")
    pg.click('#pathc [data-pa="go"]'); pg.wait_for_selector('#tc')
    ok(pg.evaluate("SES.tr==='a'&&SES.path===0&&SES.list.every(t=>t.arkusz===S.settings.path.a[0])"), 'część ścieżki otwiera kolejne zadania arkusza w trybie arkusza')
    pg.click('#stop') if pg.locator('#stop').count() else None
    pg.evaluate("delete S.settings.path;save()")
    # --- cel ucznia ---
    pg.evaluate("go('start')"); pg.click('.hero [data-goal]'); pg.wait_for_selector('.sheet #gsv')
    pg.click('[data-gl="PP"][data-gv="70"]'); pg.click('#gsv'); pg.wait_for_timeout(200)
    ok(pg.evaluate("S.settings.goal&&S.settings.goal.PP===70") and 'Twój cel: 70%' in pg.inner_text('.hero') and pg.locator('.hero .rgoal').count() == 1, 'cel ucznia: zapis w ustawieniach, kreska na pierścieniu prognozy i opis drogi')
    ok('Twój cel: 70%' in pg.inner_text('#tlc'), 'cel na osi czasu przy dniu matury')
    pg.evaluate("go('ust')"); ok('podstawowy 70%' in pg.inner_text('main'), 'cel widoczny w Ustawieniach')
    # cel przekroczony: jeden dzień nad celem to dopiero „sięga”; po tygodniu propozycja podniesienia celu i zadania-wyzwania
    gx = pg.evaluate("""(()=>{const kA=S.attempts,A={};TASKS.filter(t=>CKE(t)&&(t.poziom||'PP')==='PP').slice(0,12).forEach((t,i)=>A[t.id]=[{d:i<6?isoAdd(-10):today(),p:t.pkt,t:Date.now()}]);S.attempts=A;
      const f=forecast(),k=fcAt,n0=f.n;S.settings.goal={PP:Math.max(1,f.pct-5)};window.fcAt=()=>({ready:false});go('start');const a=document.querySelector('.hero').innerText;
      window.fcAt=()=>({ready:true,pct:100});go('start');const b=document.querySelector('.hero').innerText,up=document.querySelector('.hero [data-gup]'),ch=!!document.querySelector('#nowc [data-tl="chal"]'),ids=chalIds();
      document.querySelector('.hero [data-gack]')&&document.querySelector('.hero [data-gack]').click();const c=document.querySelector('.hero').innerText,ack=S.settings.goalAck&&S.settings.goalAck.PP===S.settings.goal.PP;
      window.fcAt=k;S.attempts=kA;return {n0,a,b,up:up&&+up.dataset.gup,g:S.settings.goal.PP,pct:f.pct,ch,c,ack,ids:ids.length,hard:ids.every(i=>{const t=byId[i],l=t.latwosc_cke!=null?t.latwosc_cke:t.latwosc_est;return l<.45})}})()""")
    ok('sięga celu' in gx['a'] and 'Podnieś' not in gx['a'], 'cel: prognoza nad celem tylko dziś – bez ogłaszania sukcesu')
    ok(('Od co najmniej tygodnia' in gx['b'] and gx['up'] and gx['up'] > gx['pct'] and gx['up'] % 5 == 0 and gx['ch']), 'cel utrzymany od tygodnia: propozycja wyższego celu i zadań-wyzwań (n=%d)' % gx['n0'])
    ok((gx['ack'] and 'utrzymuje się powyżej celu' in gx['c'] and 'Podnieś' not in gx['c']), 'cel: „Zostaję przy obecnym celu” wycisza propozycję')
    ok(gx['ids'] > 0 and gx['hard'], 'zadania-wyzwania: tylko trudne zadania (łatwość < 0,45)')
    pg.evaluate("delete S.settings.goal;delete S.settings.goalAck;delete S.settings.goalHit;save()")
    # karta „Teraz”: zawsze jedno główne działanie; spotkania z prowadzącym na osi najbliższych dni
    tn = pg.evaluate("""(()=>{const k=JSON.stringify([S.mv,S.meet,S.days]);S.mv=true;S.meet=[{id:'t1',date:isoAdd(1),time:'17:30',dur:60,kind:'spotkanie',st:'',opts:[]},{id:'t2',date:isoAdd(10),time:'17:30',dur:45,kind:'spotkanie',st:'pasuje',opts:[]}];go('start');
      const n=document.getElementById('nowc'),t=document.getElementById('tlc').innerText,r=[!!n&&n.querySelectorAll('h2').length===1,n.textContent.includes('Teraz'),!!n.querySelector('[data-tl="smc"]'),t.includes('JUTRO')||t.includes('Jutro'),t.includes('potwierdź termin'),t.includes('potwierdzone')];
      const o=JSON.parse(k);S.mv=o[0];S.meet=o[1];S.days=o[2];return r})()""")
    ok(all(tn), 'karta „Teraz” z jednym działaniem i prośbą o potwierdzenie terminu; spotkania na osi najbliższych dni %s' % tn)
    ok(pg.evaluate("(()=>{const p=nowPlan();return ['pool','rev','first','gdz','one','done','path','meet'].includes(p.main.k)&&p.more.length<=2})()"), 'plan „Teraz”: jedno główne działanie i najwyżej dwie propozycje')
    pg.evaluate("go('cwicz')"); pg.fill('#tq', 'sinus'); pg.wait_for_timeout(200)
    ok(pg.locator('[data-tp="sinusow"]').count() == 1 and pg.locator('[data-wz]').count() >= 1, 'wyszukiwarka tematów znajduje „twierdzenie sinusów” i hasło we wzorach')
    pg.click('[data-tp="sinusow"]'); pg.wait_for_selector('#tc')
    ok(all('VII.3' in t['wym_szczegolowe'] or 'sinusów' in t['tresc'] or 'cosinusów' in t['tresc'] for t in pg.evaluate('SES.list')), 'zestaw tematyczny zawiera tylko zadania z tematu')
    ok(pg.evaluate("SES.list.every(t=>t.poziom!=='PR')"), 'uczeń PP nie dostaje zadań PR w zwykłych zestawach')
    pg.click('#wzb'); pg.wait_for_selector('#pmc .wzl'); pg.locator('#pmc .wzl').first.click(); pg.wait_for_selector('#pmc .crop img')
    ok('strona' in pg.inner_text('#pmc') and 'papierową wersję' in pg.inner_text('#pmc'), 'Wybrane wzory: wycinek strony, dział i numer strony w broszurze')
    pg.click('#pmz'); pg.evaluate("wzory()"); pg.click('.modal [data-wzt="pd"]'); pg.wait_for_selector('.modal #pd-przedzialy')
    ok(pg.locator('.modal .pdc').count() >= 17 and pg.locator('.modal .pdc .katex').count() > 100 and 'Ile jest liczb wymiernych' in pg.inner_text('.modal') and pg.locator('.modal .pdc .katex-error').count() == 0, 'Podstawy w oknie wzorów: karty z KaTeX bez błędów i ciekawostka o równoliczności')
    pg.click('#wx')
    pd = pg.evaluate(r"""(()=>{const d=document.createElement('div');d.className='pdt';d.innerHTML='<p>Dla $x\\in\\mathbb{R}\\setminus\\{1\\}$, w przedziale $[2,5)$, oraz $\\sqrt[3]{8}=2$.</p>';document.getElementById('tc').appendChild(d);rend(d);pdMark(d);
      const k=d.querySelectorAll('.katex.pdk'),n=d.querySelectorAll('.katex').length;k[0].click();const x=d.querySelector('.pdx');return [k.length,x?x.innerText:'',n]})()""")
    ok(pd[0] == 2 and pd[2] == 3 and 'liczby rzeczywiste' in pd[1] and 'różnica zbiorów' in pd[1], 'dymek przy symbolu: ℝ, ∖ i przedział oznaczone, pierwiastek bez dymku %s' % pd[::2])
    pg.click('.pdx [data-pdo]'); pg.wait_for_selector('.modal .pdc.flash')
    ok(pg.evaluate("document.querySelector('.modal .pdc.flash').id") == 'pdc-zbiory', '„Więcej w Podstawach” otwiera właściwą kartę')
    pg.click('#wx'); pg.evaluate("go('wzory')"); pg.click('.seg2 [data-wzt="pd"]'); pg.wait_for_selector('main #pd-geometria')
    ok(pg.locator('main .pdsec.card').count() >= 8 and pg.evaluate("WZT") == 'pd', 'zakładka Wzory: druga karta „Podstawy”')
    pg.click('.seg2 [data-wzt="cke"]'); pg.wait_for_selector('#wo')
    pg.evaluate("go('cwicz')"); pg.click('#prc'); pg.wait_for_selector('#tc')
    ok(pg.evaluate("SES.list.length===1&&SES.list[0].poziom==='PR'"), 'wyzwanie PR: jedno zadanie z poziomu rozszerzonego')
    # dymek kodu wymagania przy zadaniu: wzór z podstawy programowej wyświetlony przez KaTeX
    wb = pg.evaluate(r"(async()=>{const t=TASKS.find(t=>t.wym_szczegolowe.includes('IX.4'));await need([t.id]);session([byId[t.id]],'Test');const b=[...document.querySelectorAll('#tc button.wt')].find(b=>b.textContent==='IX.4');b.click();const x=document.getElementById('wymx');return [x.style.display,x.querySelectorAll('.katex').length,x.textContent.includes('$'),b.title]})()")
    ok(wb[0] == 'block' and wb[1] == 1 and not wb[2] and '$' not in wb[3], 'dymek wymagania IX.4: wzór w KaTeX, podpowiedź bez LaTeX %s' % wb)
    pg.goto(BASE + '/matura/#temat=logarytmy'); pg.wait_for_selector('#tc')
    ok(pg.evaluate("SES.title")=='Logarytmy', 'link #temat= otwiera zestaw tematyczny')
    # --- pomoce dydaktyczne ---
    ok('kwadratowa' in pg.evaluate("pomFor(TASKS.find(t=>t.wym_szczegolowe.includes('V.8'))).map(o=>o.id)") and 'liniowa' in pg.evaluate("pomFor(TASKS.find(t=>t.wym_szczegolowe.includes('V.5'))).map(o=>o.id)"), 'pomoce przypisane do zadań według wymagań')
    ok(pg.evaluate("['III.4','XIII'].every(k=>TASKS.filter(t=>t.wym_szczegolowe.includes(k)).every(t=>pomFor(t).some(o=>o.id==='kwadratowa')))"), 'pomoc „Funkcja kwadratowa” przy nierównościach kwadratowych i optymalizacji')
    pg.evaluate("session([TASKS.find(t=>t.wym_szczegolowe.includes('V.8'))],'x')"); pg.wait_for_selector('#pmc')
    pg.click('#pmc [data-pm="a"]'); pg.click('#pmc [data-pma="kwadratowa"]'); pg.click('#pmd[data-pom="kwadratowa"]'); pg.wait_for_selector('.sheet.pom iframe'); fr = pg.frame_locator('.sheet.pom iframe')
    fr.locator('#p').wait_for(); fr.locator('#p').fill('-2'); fr.locator('#p').dispatch_event('input')
    ok('(x + 2)²' in fr.locator('#info').evaluate('e=>plainText(e)') and fr.locator('svg.pl path.c1').count() == 1, 'animacja funkcji kwadratowej: suwak p zmienia wzór i wykres')
    narz(fr, 'pascal'); fr.locator('#tri .pc').first.wait_for()
    ok(fr.locator('#tri .pc').count() == 66 and fr.locator('#tri .pc.cur').count() == 1, 'trójkąt Pascala z podświetlonym symbolem Newtona')
    narz(fr, 'okregi'); fr.locator('#cs [data-c="sz"]').click()
    ok('styczne zewnętrznie' in fr.locator('#info').evaluate('e=>plainText(e)') and 'wspólne styczne: 3' in fr.locator('#info').evaluate('e=>plainText(e)'), 'położenie okręgów: przypadek styczności zewnętrznej')
    narz(fr, 'newton'); fr.locator('#wz [data-w="2,-1"]').click()
    ok('a² − 2ab + b²' in fr.locator('#ex').evaluate('e=>plainText(e)').replace('\n', ''), 'dwumian Newtona: kwadrat różnicy jako przypadek (a − b)ⁿ')
    narz(fr, 'symetrie'); fr.locator('#ty [data-t="o"]').click()
    ok("A′ = (−1, −1)" in fr.locator('#info').evaluate('e=>plainText(e)'), 'symetria środkowa względem O: obraz wierzchołka')
    narz(fr, 'okrag'); fr.locator('#gO').click()
    ok('r² = a² + b² − c = 9' in fr.locator('#gR').evaluate('e=>plainText(e)'), 'równanie okręgu: z postaci ogólnej do kanonicznej')
    narz(fr, 'przedzialy'); fr.locator('#ops [data-op="or"]').click()
    ok('A ∪ B = ⟨−3, 5⟩' in fr.locator('#res').evaluate('e=>plainText(e)'), 'przedziały: suma A ∪ B')
    narz(fr, 'horner'); fr.locator('#ha').click()
    ok('Reszta: r = 0' in fr.locator('#hi').evaluate('e=>plainText(e)'), 'schemat Hornera: reszta 0 dla c = 3')
    narz(fr, 'reszty'); fr.locator('#rzd [data-d="3"]').click(); fr.locator('#rzm [data-m="z"]').click(); fr.locator('#rzg [data-v="-4"]').click()
    ok(fr.locator('#rzg .rzc.on').inner_text() == '−4' and 'równa 2' in fr.locator('#rzi').inner_text() and 'albo krócej' in fr.locator('#rzi').inner_text(), 'reszty z dzielenia: −4 = 3·(−2) + 2, klasa 3k + 2')
    fr.locator('#rzd [data-d="2"]').click(); fr.locator('#rzm [data-m="p"]').click(); fr.locator('#rzg [data-v="17"]').click()
    ok(fr.locator('#rzg .rzc').first.inner_text() == '1' and 'nieparzysta' in fr.locator('#rzi').inner_text(), 'reszty z dzielenia: zapis 2n − 1, 2n od jedynki, 17 nieparzysta')
    fr.locator('#rzx [data-x="kw3"]').click(); fr.locator('#rzall').click()
    ok(fr.locator('#rzp .rzcase').count() == 3 and '2027' in fr.locator('#rzp .okm').inner_text(), 'reszty z dzielenia: dowód przez trzy przypadki (n² mod 3)')
    narz(fr, 'kombi'); fr.locator('[data-o="0"]').click()
    ok('Kombinacje' in fr.locator('#info').evaluate('e=>plainText(e)') and fr.locator('#lst .chip').count() == 6, 'schematy kombinatoryczne: kombinacje 2 z 4 (6 możliwości)')
    ok('W zbiorze kolejność się nie liczy' in fr.locator('#why').inner_text() and fr.locator('#fig .kmu span').all_inner_texts() == ['AC', 'CA'], 'schematy kombinatoryczne: zbiór i wszystkie jego ustawienia')
    fr.locator('[data-r="1"]').click(); ok('kupić 2 pączki, mając do wyboru 4 rodzaje?' in fr.locator('#info').inner_text() and fr.locator('#lst .chip').count() == 10, 'schematy kombinatoryczne: odmiana liczebników w przykładzie')
    fr.locator('#lst .chip', has_text='BD').click(); ok(fr.locator('#fig .kmc').evaluate_all("e=>e.map(x=>x.classList.contains('g')?'*':'|').join('')") == '|*||*', 'gwiazdki i przegródki: zakup BD to |*||*')
    narz(fr, 'prawd'); fr.locator('[data-a="six"]').click()
    ok('11/36' in fr.locator('#info').evaluate('e=>plainText(e)'), 'prawdopodobieństwo: co najmniej jedna szóstka = 11/36')
    fr.locator('[data-b="d"]').click(); ok('1/6' in fr.locator('#info').evaluate('e=>plainText(e)'), 'prawdopodobieństwo warunkowe: szóstka pod warunkiem dubletu = 1/6')
    narz(fr, 'calk'); fr.locator('[data-pr="fab"]').click()
    ok('0,029' in fr.locator('#info').evaluate('e=>plainText(e)'), 'prawdopodobieństwo całkowite: trzy maszyny, P(A) = 0,029')
    narz(fr, 'oczek'); fr.locator('[data-pr="los"]').click()
    ok('= −2' in fr.locator('#info').evaluate('e=>plainText(e)'), 'wartość oczekiwana: loteria, E = −2')
    narz(fr, 'kwadratowa'); fr.locator('#km [data-k="il"]').click()
    ok('(x + 1)(x − 3)' in fr.locator('#info').evaluate('e=>plainText(e)'), 'funkcja kwadratowa: postać iloczynowa')
    narz(fr, 'granica'); fr.locator('#an').wait_for()
    fr.locator('#n').evaluate("e=>{e.value=40;e.oninput()}")
    ok('4,025' in fr.locator('#info').inner_text(), 'granica funkcji: ciąg Heinego xₙ = 2 + 1/n, f(x₄₀) = 4,025 → 4')
    fr.locator('#gm [data-m="eps"]').click(); ok('δ' in fr.locator('#info').inner_text(), 'granica funkcji: tryb ε–δ wyznacza δ')
    fr.locator('#gf [data-f="skok"]').click(); ok('nie istnieje' in fr.locator('#info').inner_text(), 'granica funkcji: |x|/x w zerze – granica nie istnieje')
    narz(fr, 'darboux')
    for _ in range(3): fr.locator('#dn').click()
    ok('(1,125; 1,25)' in fr.locator('#info').evaluate('e=>plainText(e)'), 'własność Darboux: po trzech połowieniach miejsce zerowe w (1,125; 1,25)')
    fr.locator('#df [data-f="hip"]').click(); ok('nie jest określona w całym przedziale' in fr.locator('#info').inner_text(), 'własność Darboux: bez ciągłości miejsca zerowego może nie być')
    narz(fr, 'pitagoras'); fr.locator('#t').evaluate("e=>{e.value=1;e.oninput()}")
    ok('9 + 16 = 25' in fr.locator('#info').evaluate('e=>plainText(e)'), 'twierdzenie Pitagorasa: po przestawieniu trójkątów 9 + 16 = 25')
    fr.locator('#ptm [data-m="boki"]').click(); ok('prostokątny' in fr.locator('#info').inner_text(), 'twierdzenie Pitagorasa: 3, 4, 5 – trójkąt prostokątny')
    fr.locator('#ptb [data-b="4,5,6"]').click(); ok('ostrokątny' in fr.locator('#info').inner_text(), 'twierdzenie Pitagorasa: 4, 5, 6 – trójkąt ostrokątny')
    fr.locator('#z').evaluate("e=>{e.value=9;e.oninput()}"); ok('nie zbudujemy' in fr.locator('#info').inner_text(), 'twierdzenie Pitagorasa: 4, 5, 9 – trójkąta nie ma')
    fr.locator('#ptm [data-m="tr"]').click(); fr.locator('#m').evaluate("e=>{e.value=3;e.oninput()}"); ok('dzielą się przez 2' in fr.locator('#info').inner_text(), 'trójki pitagorejskie: 8, 6, 10 nie jest pierwotna')
    ok(fr.locator('#pt16 .chip').count() == 16 and fr.locator('#pt16').evaluate("()=>PT16.every(([m,n])=>gcd(m,n)===1&&(m+n)%2===1&&m*m+n*n<100)"), 'trójki pitagorejskie: 16 pierwotnych z c < 100')
    narz(fr, 'cavalieri'); fr.locator('#t').evaluate("e=>{e.value=0.6;e.oninput()}")
    ok('2,011' in fr.locator('#info').inner_text() and 'Cavalier' in fr.locator('main').inner_text(), 'zasada Cavalieriego: równe przekroje π(1 − 0,36) ≈ 2,011')
    narz(fr, 'kulen'); fr.locator('#n').evaluate("e=>{e.value=5;e.oninput()}")
    ok('5,2638' in fr.locator('#info').inner_text(), 'kule n-wymiarowe: V₅(1) ≈ 5,2638')
    narz(fr, 'fraktale'); fr.locator('#fm [data-m="koch"]').click(); fr.locator('#n').evaluate("e=>{e.value=2;e.oninput()}")
    ok('48' in fr.locator('#info').inner_text() and '5,333' in fr.locator('#info').inner_text(), 'fraktale: płatek Kocha po 2 krokach – 48 boków, obwód 3 · (4/3)² ≈ 5,333')
    fr.locator('#fm [data-m="cantor"]').click(); fr.locator('#n').evaluate("e=>{e.value=2;e.oninput()}")
    ok('0,4444' in fr.locator('#info').inner_text(), 'fraktale: zbiór Cantora po 2 krokach – długość (2/3)² ≈ 0,4444')
    narz(fr, 'buffon'); fr.locator('[data-add="1000"]').click()
    ok('1000' in fr.locator('#info').inner_text().replace('\u00a0', '').replace(' ', ''), 'liczba π losowo: 1000 rzutów igły')
    fr.locator('#bm [data-m="mc"]').click(); fr.locator('[data-add="100"]').click(); fr.locator('[data-add="100"]').click()
    ok('n = 200' in fr.locator('#info').inner_text(), 'liczba π losowo: Monte Carlo, 200 punktów')
    narz(fr, 'bryly'); fr.locator('#bk [data-k="stozek"]').click(); ok('trzy razy' in fr.locator('#info').inner_text(), 'bryły: stożek a walec – czynnik ⅓')
    narz(fr, 'kratka'); fr.locator('#kd [data-i]').first.wait_for()
    ok(fr.locator('#kd [data-i]').count() == 6 and 'Etap 1 z 6' in fr.locator('#kt').inner_text(), 'wykres w kratce: sinus w sześciu etapach')
    for _ in range(4): fr.locator('#kn').click()
    ok('Łączymy punkty' in fr.locator('#kt').inner_text() and fr.locator('#pl path.kc').count() == 1 and fr.locator('#pl circle.kp').count() == 9, 'wykres w kratce: po czterech krokach dziewięć punktów i krzywa')
    fr.locator('#kb').click(); ok(fr.locator('#pl path.kc').count() == 0, 'wykres w kratce: przycisk „Wstecz” cofa etap')
    ok('Porada' in fr.locator('#kq').inner_text(), 'wykres w kratce: porada o odczytywaniu rozwiązań równań trygonometrycznych')
    fr.locator('#ke [data-e="p"]').click(); fr.locator('#kd [data-i]').nth(1).click()
    ok(fr.locator('#pl .ksl').all_text_contents() == ['π/6', '5π/6'] and 'Odczyt 2 z 4' in fr.locator('#kt').inner_text(), 'odczyt z wykresu: sin x = 1/2 w jednym okresie daje π/6 i 5π/6')
    fr.locator('#kd [data-i]').nth(3).click(); ok('5\\pi}{6}+2k\\pi' in fr.locator('#kc').inner_html() and '13π/6' in fr.locator('#pl .ksl').all_text_contents(), 'odczyt z wykresu: kolejne rozwiązanie 13π/6 i zapis ogólny z okresem 2π')
    fr.locator('#kg [data-f="tg"]').click(); fr.locator('#kd [data-i="2"]').click(); ok(fr.locator('#pl line.kas').count() == 3, 'wykres w kratce: tangens z trzema asymptotami')
    fr.locator('#kg [data-f="h1"]').click(); fr.locator('#kd [data-i="6"]').click()
    ok('f(0) = −1' in fr.locator('#pl').inner_text() and fr.locator('#pl path.kc').count() == 2, 'wykres w kratce: hiperbola, dwie gałęzie i sprawdzenie f(0)')
    ok(pg.evaluate("['VII.R2','V.13','V.14'].every((k,i)=>TASKS.filter(t=>t.wym_szczegolowe.includes(k)).every(t=>pomFor(t).some(o=>o.id===['kratka','kratkah','kratkaw'][i])))"), 'pomoce „w kratce” przy zadaniach z wykresami sin/cos/tg, homograficznej, wykładniczej i logarytmicznej')
    pg.wait_for_timeout(2300)
    pg.click('#pomx'); ok(pg.locator('.sheet.pom').count() == 0, 'okno pomocy zamyka się, zadanie zostaje')
    pg.evaluate("flush()"); pg.wait_for_timeout(1500)
    pr = sheet('Pomoce')[1:]
    ok(any(r[3] >= 2 and r[4] == 'zadanie' and str(r[5]).startswith('P') for r in pr) and not any(r[3] < 2 for r in pr), 'statystyki pomocy: czas na ostatnim narzędziu, źródło „zadanie”, numer zadania; krótkie otwarcia (<2 s) pominięte')
    pg.evaluate("go('pomoce')"); ok(pg.locator('.ptile').count() == 41, 'zakładka Animacje: 41 narzędzi')
    ok(pg.evaluate("POM.every(o=>QIco(o.id)&&QSym(o.id))") and pg.locator('.ptile .mi svg').count() == 41 and pg.evaluate("getComputedStyle(document.querySelector('.ptile .mi')).display") == 'block', 'animacje: każda ma prostą ikonę skórki i symbol Misy/Alhambry')
    ok(pg.locator('h3.pcat').count() == 7 and pg.evaluate("POM.every(o=>POMG.filter(g=>g[3].includes(o.id)).length===1)"), 'animacje: 7 kategorii, każda animacja w dokładnie jednej')
    pg.click('#pcat [data-c="tryg"]'); ok(pg.locator('.ptile').count() == 5 and pg.locator('h3.pcat').count() == 1, 'animacje: filtr kategorii Trygonometria')
    ok(pg.locator('.ptile[data-pom="kratka"] .pR').count() == 1 and pg.locator('.ptile[data-pom="kosinusy"] .pR').count() == 0, 'animacje: znacznik R tylko przy animacjach z poziomu rozszerzonego')
    pg.click('#pcat [data-c=""]')
    pp = b.new_page(viewport={'width': 420, 'height': 900}); pp.goto(BASE + '/matura/pomoce.html#horner'); pp.wait_for_selector('#tabs .hr1')
    ok(pp.locator('#tabs .hr1 button').count() == 7 and pp.inner_text('#tabs .hr1 .on') == 'Liczby i wielomiany' and pp.locator('#tabs .hr2 button').count() == 5, 'pomoce.html: pasek kategorii i narzędzia bieżącej kategorii')
    pp.click('#tabs .hr1 button:has-text("Geometria")'); pp.wait_for_selector('#tabs .hr2 .on[data-t="pitagoras"]'); ok(pp.inner_text('#tabs .hr2 .on') == 'Twierdzenie Pitagorasa', 'pomoce.html: kategoria otwiera swoje pierwsze narzędzie')
    pp.goto(BASE + '/matura/pomoce.html#liniowa'); pp.wait_for_selector('#two')
    ok(pp.locator('.cl2').count() == 0 and 'wtedy i tylko wtedy' in pp.inner_text('#info'), 'funkcja liniowa: warunek prostopadłości na dole, druga prosta domyślnie ukryta')
    pp.check('#two'); ok(pp.locator('.cl2').count() == 1 and pp.locator('polyline.rk').count() == 1 and 'prostopadłe' in pp.inner_text('#info') and pp.locator('.lblk').count() == 2 and 'Druga prosta' in pp.inner_text('#info'), 'funkcja liniowa: druga prosta (a₁ = 1, a₂ = −1), kąt prosty i osobne opisy obu prostych')
    pp.locator('#a2').evaluate("e=>{e.value=1;e.oninput()}")
    ok(pp.locator('polyline.rk').count() == 0 and pp.locator('path.par').count() == 2 and 'równoległe' in pp.inner_text('#info'), 'funkcja liniowa: proste równoległe oznaczone strzałkami')
    pp.locator('#a2').evaluate("e=>{e.value=0.5;e.oninput()}"); ok('nie są prostopadłe' in pp.inner_text('#info'), 'funkcja liniowa: iloczyn współczynników przy prostych nieprostopadłych')
    pp.close()
    ok(api({'type': 'sync', 'code': 'ABC234', 'items': [{'k': 'attempt', 'uid': 'rv1', 'id': 'PP-2026-05-3', 'p': 1, 'pkt': 1, 'rv': 'PP-2026-05-2'},
        {'k': 'attempt', 'uid': 'rv2', 'id': 'PP-2026-05-4', 'p': 1, 'pkt': 1, 'rv': '<b>x</b>'}]})['saved'] == 2, 'próby powtórek w zastępstwie zapisane')
    st2 = api({'type': 'login', 'code': 'ABC234'})['state']
    ok(st2['attempts']['PP-2026-05-3'][-1].get('rv') == 'PP-2026-05-2' and 'rv' not in st2['attempts']['PP-2026-05-4'][-1], 'powtórka w zastępstwie: serwer pamięta rodzinę (rv), błędny identyfikator pomija')
    ok(api({'type': 'sync', 'code': 'ABC234', 'items': [{'k': 'attempt', 'uid': 'wg1', 'id': 'PP-2025-06-8-B', 'p': 3, 'pkt': 3, 'tr': 'g', 'wg': 2, 'wo': 'sd', 'rv': 'PP-2025-06-8'},
        {'k': 'attempt', 'uid': 'wg2', 'id': 'PP-2025-06-13-B', 'p': 0, 'pkt': 3, 'tr': 'g', 'wg': 9, 'wo': '<x>'}]})['saved'] == 2, 'próby przykładów z luką zapisane')
    st3 = api({'type': 'login', 'code': 'ABC234'})['state']; a1, a2 = st3['attempts']['PP-2025-06-8-B'][-1], st3['attempts']['PP-2025-06-13-B'][-1]
    ok(a1.get('tr') == 'g' and a1.get('wg') == 2 and a1.get('wo') == 'sd' and a2.get('wg') == 5 and a2.get('wo') == '', 'przykład z luką: serwer pamięta tryb, liczbę kroków i oceny, odrzuca błędne wartości (%s, %s)' % (a1, a2))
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
    # --- powtórki w odstępach do matury: bliźniak w zastępstwie, cykl 2/5/12, podtrzymujące 15% dni do egzaminu (3–21), najwyżej 3 dziennie ---
    r = pg.evaluate('''()=>{const keep=S.attempts,o={},D=n=>dAdd(today(),-n);
      o.g=[mGap('2026-12-10',null),mGap('2027-01-09',null),mGap('2027-02-15',null),mGap('2027-04-01',null),mGap('2027-04-25',null),mGap('2027-04-25',{poziom:'PR'})];
      const T=MYT().filter(t=>CKE(t)&&MYT().some(c=>c.blizniak_od===t.id)),t=T[0],tw=MYT().find(c=>c.blizniak_od===t.id);
      S.attempts={[t.id]:[{p:0,d:D(3),ts:1}]};let R=reviews();o.c1=R.length===1&&R[0].F===t.id&&!R[0].m;o.sub=revTask(R[0],new Set()).blizniak_od===t.id;
      S.attempts[tw.id]=[{p:tw.pkt,d:today(),ts:2,rv:t.id}];o.c2=reviews().length===0&&revAhead(6)[dAdd(today(),5)]===1;
      S.attempts={[t.id]:[{p:0,d:D(40),ts:1},{p:t.pkt,d:D(38),ts:2},{p:t.pkt,d:D(33),ts:3}],[tw.id]:[{p:tw.pkt,d:D(30),ts:4}]};
      const st=famDue(famLog()[t.id],t);o.m=!!(st&&st.m&&st.due===dAdd(D(30),mGap(D(30),t)));o.keep=revKeep().includes('1 opanowana umiejętność');
      S.attempts[tw.id].push({p:0,d:D(1),ts:5});o.back=!famDue(famLog()[t.id],t).m;
      S.attempts={};T.slice(0,6).forEach(x=>S.attempts[x.id]=[{p:0,d:D(90),ts:1},{p:x.pkt,d:D(88),ts:2},{p:x.pkt,d:D(83),ts:3},{p:x.pkt,d:D(71),ts:4}]);
      R=reviews();o.cap=R.filter(x=>x.m).length;o.now=nowPlan();o.now=[o.now.main,...o.now.more].filter(x=>x.k==='rev').map(x=>x.w).join('');
      S.attempts=keep;return o}''')
    ok(r['g'] == [21, 17, 12, 5, 3, 3], 'odstęp podtrzymujący: 15%% dni do matury, od 3 do 21 dni (%s)' % r['g'])
    ok(r['c1'] and r['sub'], 'powtórka po błędzie wraca nierozwiązanym bliźniakiem')
    ok(r['c2'], 'poprawna powtórka bliźniakiem zdejmuje rodzinę z listy; następna za 5 dni na osi czasu')
    ok(r['m'] and r['keep'], 'po trzech poprawnych powtórkach rodzina przechodzi do powtórek podtrzymujących')
    ok(r['back'], 'błąd w powtórce podtrzymującej przywraca cykl 2, 5 i 12 dni')
    ok(r['cap'] == 3 and 'opanowane' in r['now'], 'najwyżej trzy powtórki podtrzymujące dziennie, opis na karcie „Teraz”')
    # --- przykłady z wygaszaniem kroków: w powtórce po wyraźnym błędzie zasłonięte ostatnie kroki opowieści bliźniaka ---
    r = pg.evaluate('''async()=>{const keep=S.attempts,o={},D=n=>dAdd(today(),-n),t=byId['PP-2025-06-8'],tw=byId['PP-2025-06-8-B'];await need([t.id,tw.id]);
      const U=fadeSteps(tw);o.st=U&&U.steps.length;o.closed=fadeSteps(MYT().find(c=>c.typ==='wybor'&&c.opowiesc))===null;
      const PR=TASKS.find(c=>c.id==='PR-2025-05-6');o.merge=!PR||!PR._full||fadeSteps(PR).steps.length===2;
      S.attempts={[t.id]:[{p:0,d:D(3),ts:1}]};let R=reviews();o.n0=fadeN(R[0],tw);
      S.attempts[t.id][0].p=t.pkt-1;R=reviews();o.slip=t.pkt>2?fadeN(R[0],tw)===0:true;
      S.attempts={[t.id]:[{p:0,d:D(8),ts:1}],[tw.id]:[{p:tw.pkt,d:D(6),ts:2,rv:t.id,tr:'g',wg:1,wo:'s'}]};R=reviews();o.k1=R.length===1&&R[0].k===1&&fadeN(R[0],tw)===0;
      o.m=fadeN({k:0,m:true,pf:0},tw)===0;o.next=fadeNext(t);S.attempts=keep;return o}''')
    ok(r['st'] == 2 and r['closed'] and r['merge'], 'wygaszanie: kroki z kresek opowieści, krótki fragment z odpowiedzią dołączony do poprzedniego, zadania zamknięte bez wygaszania')
    ok(r['n0'] == 1 and r['slip'], 'wygaszanie: pierwsza powtórka po wyraźnym błędzie ma zasłonięty ostatni krok, drobna pomyłka go nie uruchamia')
    ok(r['k1'] and r['m'] and r['next'], 'wygaszanie: gdy kroków za mało, druga powtórka to całe zadanie; powtórki podtrzymujące bez wygaszania')
    pg.evaluate("session([byId['PP-2025-06-8-B']],'Powtórki',{rv:{'PP-2025-06-8-B':'PP-2025-06-8'},rvi:{'PP-2025-06-8-B':{t:byId['PP-2025-06-8'],F:'PP-2025-06-8',k:0,m:false,od:0,ago:2,pf:0}},fade:{'PP-2025-06-8-B':1}})")
    pg.wait_for_selector('.fdk')
    ok('Przykład z luką' in pg.inner_text('#tc') and pg.locator('.fdk').count() == 1 and pg.locator('.fdk .fda[hidden]').count() == 1 and pg.locator('#hb').count() == 0 and pg.locator('#tc .sh').count() == 0, 'przykład z luką: gotowy początek, jeden zasłonięty krok, bez samooceny i podpowiedzi')
    pg.screenshot(path='/tmp/fade1.png', full_page=True)
    pg.click('.fdo'); ok(pg.locator('.fdk .fda[hidden]').count() == 0 and pg.locator('#fdself').count() == 0, 'przykład z luką: krok odsłonięty, wybór „samodzielnie” znika')
    pg.click('.fdk [data-o="d"]'); pg.wait_for_selector('#after details')
    a = pg.evaluate("S.attempts['PP-2025-06-8-B'].slice(-1)[0]")
    ok(a['tr'] == 'g' and a['wg'] == 1 and a['wo'] == 'd' and a.get('rv') == 'PP-2025-06-8', 'przykład z luką: próba z trybem g, liczbą kroków i oceną kroku (%s)' % a)
    ok('napisać samodzielnie' in pg.inner_text('#fb') and 'Inna droga' in pg.inner_text('#fb'), 'przykład z luką: komunikat po porównaniu kroku')
    pg.screenshot(path='/tmp/fade2.png', full_page=True)
    pg.evaluate("session([byId['PP-2025-06-8-B']],'Powtórki',{fade:{'PP-2025-06-8-B':1}})"); pg.wait_for_selector('#fdself'); pg.click('#fdself')
    ok(pg.locator('.fdk').count() == 0 and pg.locator('#tc .sh').count() == 1, 'przykład z luką: uczeń może rozwiązać całe zadanie samodzielnie')
    pg.evaluate("go('start')")
    # --- opanowanie wymagań z grafem zależności: stany, krok wstecz, karta „Teraz”, Mapa, raport ---
    r = pg.evaluate('''()=>{const keep=S.attempts,kn=S.settings.kwNo,o={},D=n=>dAdd(today(),-n);
      o.zal=Object.keys(ZAL).length>90&&ZAL['V.14'].includes('I.8')&&wymK('III.4')==='równania i nierówności kwadratowe';
      const only=c=>MYT().filter(t=>t.wym_szczegolowe.length===1&&t.wym_szczegolowe[0]===c&&t.typ!=='otwarte');
      const A=(t,p,d,ts,x)=>Object.assign({p:p?t.pkt:0,d:D(d),ts},x||{});
      const L=only('I.9');o.nL=L.length;S.attempts={};o.s0=reqSt('I.9').s;
      S.attempts={[L[0].id]:[A(L[0],1,20,1)],[L[1].id]:[A(L[1],1,19,2)]};o.s1=reqSt('I.9').s;
      S.attempts[L[0].id].push(A(L[0],1,18,3,{tr:'r'}));o.sr=reqSt('I.9').s;
      S.attempts[L[0].id].push(A(L[0],1,17,4));o.s2=reqSt('I.9').s;
      S.attempts[L[1].id].push(A(L[1],1,5,5));o.s3=reqSt('I.9').s;
      S.attempts[L[1].id].push(A(L[1],0,1,6));o.s4=reqSt('I.9').s;
      const C=only('IX.2'),F=only('V.6'),P=MYT().filter(t=>t.wym_szczegolowe.includes('IX.1')&&!t.wym_szczegolowe.some(c=>c==='IX.2'||c==='V.6'));S.settings.kwNo={};
      S.attempts={[F[0].id]:[A(F[0],0,10,1)],[P[0].id]:[A(P[0],1,9,2)],[C[0].id]:[A(C[0],0,2,3)],[C[1].id]:[A(C[1],0,1,4)]};
      o.root=weakRoot('IX.2');o.kw=kwList().map(x=>x.c+'>'+x.f).join(',');
      const np=nowPlan(),k=[np.main,...np.more].find(x=>x.k==='kw');o.now=k?k.t+' | '+k.w:'';
      const T=kwTasks('V.6');o.kt=T.length===2&&T.every(t=>t.wym_szczegolowe.includes('V.6'))&&FAM(T[0])!==FAM(T[1]);
      S.settings.kwNo={'IX.2':today()};o.off=kwList().length;S.settings.kwNo={};
      S.attempts[F[1].id]=[A(F[1],0,0,9)];o.after=kwList().filter(x=>x.c==='IX.2').length;
      o.pg=(()=>{S.attempts={};MYT().filter(t=>bOf(t)!==null&&!t.wym_szczegolowe.some(c=>['IX.2','V.6','IX.1'].includes(c))).slice(0,12).forEach((t,i)=>S.attempts[t.id]=[A(t,1,30-i,i)]);pick.R=rasch();pick.G=reqStates();const c=C[0],w1=weight(c);pick.G=null;const w0=weight(c);return w1<w0})();
      S.attempts=keep;S.settings.kwNo=kn;RST=null;return o}''')
    ok(r['zal'], 'graf zależności i krótkie nazwy wymagań wczytane z content.json')
    ok(r['nL'] >= 2 and r['s0'] == 'nowe' and r['s1'] == 'nauka' and r['sr'] == 'nauka' and r['s2'] == 'opan', 'stan wymagania: opanowane po trzech dniach i dwóch zadaniach; próba po lekturze opowieści się nie liczy (%s %s %s %s)' % (r['s0'], r['s1'], r['sr'], r['s2']))
    ok(r['s3'] == 'utrw' and r['s4'] != 'utrw', 'utrwalone po potwierdzeniu tydzień później; błąd zdejmuje utrwalenie (%s %s)' % (r['s3'], r['s4']))
    ok(r['root'] == 'V.6' and r['kw'] == 'IX.2>V.6', 'krok wstecz: dwa błędy w IX.2 prowadzą do słabego fundamentu V.6 (%s, %s)' % (r['root'], r['kw']))
    ok('Krok wstecz' in r['now'] and 'zabrakło punktów' in r['now'], 'krok wstecz na karcie „Teraz”')
    ok(r['kt'] and r['off'] == 0 and r['after'] == 0, 'krok wstecz: dwa zadania z różnych rodzin; „Nie teraz” i ćwiczenie fundamentu zdejmują propozycję (%s %s %s)' % (r['kt'], r['off'], r['after']))
    ok(r['pg'], 'dobór zadań: nowe wymaganie ze słabym lub nowym fundamentem schodzi na dalszy plan')
    pg.evaluate('''(()=>{window.__keep=S.attempts;const D=n=>dAdd(today(),-n),only=c=>MYT().filter(t=>t.wym_szczegolowe.length===1&&t.wym_szczegolowe[0]===c&&t.typ==='wybor');
      const F=only('V.6'),C=only('IX.2');S.settings.kwNo={};S.attempts={[F[0].id]:[{p:0,d:D(10),ts:1}],[C[0].id]:[{p:0,d:D(1),ts:2}]};RST=null;window.__c=C[1].id;session([byId[C[1].id]],'Test')})()''')
    pg.wait_for_selector('#tc button.o')
    tk = pg.evaluate('byId[window.__c]'); pg.click('#tc button.o[data-k="%s"]' % ('A' if tk['poprawna'] != 'A' else 'B'))
    if pg.locator('.cf[data-c="2"]').count(): pg.click('.cf[data-c="2"]')
    pg.wait_for_selector('#kwc'); ok('V.6' not in pg.inner_text('#kwc') and 'wyznaczanie wzoru funkcji liniowej' in pg.inner_text('#kwc'), 'krok wstecz po drugim błędzie: propozycja pod zadaniem z nazwą fundamentu')
    pg.click('#kwy'); pg.wait_for_selector('.rvn'); ok('Krok wstecz' in pg.inner_text('.rvn') and pg.evaluate('SES.list.length') == 3, 'krok wstecz: dwa zadania z fundamentu wstawione do sesji')
    pg.evaluate("S.attempts=window.__keep;RST=null;go('mapa')"); pg.click('.map button.cell[data-wy="IX.2"]'); pg.wait_for_selector('.wymd[data-c="IX.2"]')
    ok('Opiera się na' in pg.inner_text('.wymd[data-c="IX.2"]') and 'V.6' in pg.inner_text('.wymd[data-c="IX.2"]'), 'Mapa: szczegóły wymagania z fundamentami z grafu')
    pg.click('.wymd[data-c="IX.2"] .chip[data-wy="V.6"]'); pg.wait_for_selector('.wymd[data-c="V.6"]'); ok('Korzystają z niej' in pg.inner_text('.wymd[data-c="V.6"]'), 'Mapa: przejście do fundamentu i wymagań, które z niego korzystają')
    pg.evaluate("go('metoda')"); pg.wait_for_selector('#m-prognoza')
    ok('modelu Rascha' in pg.inner_text('main') and pg.locator('.guide[id^="m-"]').count() >= 7, 'zakładka „Metoda”: opis metod dla ucznia')
    pg.evaluate("go('mapa')"); ok('Twoja kalibracja' in pg.inner_text('main'), 'mapa: karta kalibracji ucznia')
    ok(pg.locator('.mapleg .mlr').count() == 5 and 'jeszcze nie ćwiczone' in pg.inner_text('.mapleg'), 'mapa: objaśnienie kolorów pól pod mapą')
    pg.evaluate("go('start')"); ok('Rozwiązuj na kartce' in pg.inner_text('main') and 'działa inaczej' not in pg.inner_text('main'), 'start: najpierw zachęta do pisania na kartce')
    pg.click('#kartGo'); pg.wait_for_selector('#m-kartka'); ok('mówienie' in pg.inner_text('#m-kartka'), 'zachęta prowadzi do opisu „Dlaczego warto pisać rozwiązania na kartce”')
    pg.evaluate("session(TASKS.filter(t=>t.typ==='otwarte').slice(0,1),'Próba kartki')"); pg.wait_for_selector('#tc .sh')
    ok('Przygotuj kartkę' in pg.inner_text('main') and 'Zapisz pełne rozwiązanie na kartce' in pg.inner_text('#tc'), 'seria z zadaniem otwartym zaczyna się od prośby o kartkę')
    pg.evaluate("go('start')"); ok('Rozwiązuj na kartce' not in pg.inner_text('main') and 'działa inaczej' in pg.inner_text('main'), 'start: zachęta do kartki znika, pojawia się zaproszenie do poznania metody')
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
      // powtórka dotyczy rodziny zadania (oryginał z bliźniakami), więc dwa błędy w jednej rodzinie dają jedną
      const R=reviews(),fresh=R.filter(x=>x.quiz),inne=new Set(R.filter(x=>!x.quiz).map(x=>x.F)),L=famLog();
      const exp=new Set(Object.keys(q.err).map(k=>FAM(byId[k])).filter(F=>!inne.has(F)&&!(L[F]||[]).some(x=>(x.a.ts||0)>t)));return [fresh.length,exp.size]}''')
    ok(due[0] == due[1] >= 1, 'quiz: błędy z quizu wracają po dwóch dniach w powtórkach (%d)' % due[0])
    # --- Rozpoznaj metodę: seria dziesięciu wyborów pierwszego kroku, zapis w dzienniku zdarzeń ---
    pg.evaluate("go('cwicz')"); pg.wait_for_selector('#rmgo'); pg.click('#rmgo'); pg.wait_for_selector('#rmok')
    ok('Nie wpływają na prognozę' in pg.inner_text('main'), 'rozpoznaj metodę: wstęp przy pierwszej serii')
    pg.click('#rmok'); pg.wait_for_selector('#rmq button.o')
    ok(pg.locator('#rmq button.o').count() == 4 and pg.locator('#rmz .opts').count() == 0, 'rozpoznaj metodę: cztery pierwsze kroki, treść zadania bez odpowiedzi do wyboru')
    pary = set()
    for i in range(10):
        pary.add(pg.evaluate('RM.list[RM.i].p'))
        pg.click('#rmq button.o[data-k="%d"]' % (2 if i < 2 else 0)); pg.wait_for_selector('#rmn')
        if i == 0: ok('nie prowadzi prosto do celu' in pg.inner_text('#rmf') and 'Dlaczego ten pierwszy krok' in pg.inner_text('#rmf'), 'rozpoznaj metodę: diagnoza błędnego kroku i uzasadnienie')
        if i == 1: ok('jak je odróżnić' in pg.inner_text('#rmf'), 'rozpoznaj metodę: przy drugim zadaniu pary opis różnicy')
        pg.click('#rmn'); pg.wait_for_timeout(120)
    pg.wait_for_selector('#rms'); ok('8 / 10' in pg.inner_text('main') and len(pary) == 5, 'rozpoznaj metodę: podsumowanie 8/10, pięć par po dwa zadania')
    pg.evaluate('flush()'); pg.wait_for_timeout(1200)
    st = api({'type': 'login', 'code': 'ABC234'})['state']
    if 'met' in st:   # serwer Supabase (stary serwer Apps Script nie zapisuje tego zdarzenia)
        ok(len(st['met']) == 10 and sum(x['ok'] for x in st['met']) == 8 and {x['p'] for x in st['met']} == pary, 'rozpoznaj metodę: wybory zapisane w dzienniku zdarzeń')
        ok(api({'type': 'sync', 'code': 'ABC234', 'items': [{'k': 'metoda', 'uid': 'm-zla', 'id': 'PP-2026-05-1', 'p': 'Zła Para!', 'ok': 1}]})['saved'] == 0, 'rozpoznaj metodę: zdarzenie z błędną nazwą pary odrzucone')
        r = api({'type': 'admin', 'pin': '1213', 'op': 'student', 'code': 'ABC-234'})
        ok(len(r['state']['met']) == 10, 'rozpoznaj metodę: wybory w raporcie prowadzącego')
    pg.click('#rms'); pg.wait_for_selector('#tc'); ok(pg.evaluate('SES.tr') == 'w', 'rozpoznaj metodę: rozwiązania zadań z serii z wagą zadań wybranych')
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
    sk = pg.eval_on_selector_all('[data-t]', 'L=>L.map(e=>e.dataset.t)')
    ok(sk == ['daltonizm', 'stokrotki', 'maki', 'japonia', 'misa', 'alhambra', 'nokturn', 'morska'], 'osiem skórek do wyboru (z Morską): %s' % sk)
    pg.click('[data-t="morska"]'); pg.wait_for_timeout(200)
    ok(pg.evaluate("document.documentElement.dataset.theme") == 'morska' and pg.evaluate("document.querySelector('meta[name=theme-color]').content") == '#0f2a43' and pg.evaluate("getComputedStyle(document.body).backgroundColor") == 'rgb(15, 42, 67)', 'skórka Morska: granatowe tło i pasek przeglądarki')
    pg.evaluate("go('start')"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/sk_morska.png', full_page=True)
    pg.evaluate("go('ust')"); pg.wait_for_selector('[data-t="nokturn"]')
    pg.click('[data-t="nokturn"]'); pg.wait_for_timeout(200)
    ok(pg.evaluate("document.documentElement.dataset.theme") == 'nokturn' and pg.evaluate("document.querySelector('meta[name=theme-color]').content") == '#1a2840', 'skórka Nokturn z ciemnym paskiem przeglądarki')
    ok(pg.evaluate("getComputedStyle(document.body).backgroundColor") == 'rgb(21, 27, 38)', 'Nokturn: granatowe tło zamiast czerni')
    pg.evaluate("go('start')"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/sk_nokturn.png')
    ok(pg.evaluate("(S.settings.theme='noc',applySettings(),S.settings.theme)") == 'nokturn', 'dawny Tryb nocny przechodzi do Nokturnu')
    ok(pg.evaluate("(S.settings.theme='brazylia',applySettings(),S.settings.theme)") == 'daltonizm', 'pozostałe dawne skórki przechodzą do bazowej')
    pg.evaluate("go('ust')"); pg.wait_for_selector('[data-s="autoDark"]')
    ok(not pg.is_checked('[data-s="autoDark"]'), 'Nokturn przy trybie ciemnym telefonu: domyślnie wyłączony')
    pg.emulate_media(color_scheme='dark'); pg.check('[data-s="autoDark"]'); pg.wait_for_timeout(200)
    ok(pg.evaluate("document.documentElement.dataset.theme") == 'nokturn' and pg.evaluate("S.settings.theme") == 'daltonizm', 'po włączeniu: w trybie ciemnym Nokturn, wybrana skórka zostaje zapisana')
    pg.emulate_media(color_scheme='light'); pg.wait_for_timeout(200)
    ok(pg.evaluate("document.documentElement.dataset.theme") == 'daltonizm', 'po wyłączeniu trybu ciemnego wraca wybrana skórka')
    pg.uncheck('[data-s="autoDark"]'); pg.emulate_media(color_scheme='no-preference')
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
    ok('Statystyki' not in nv and 'Podręcznik' in nv and ', Anna' in pg.inner_text('main') and 'Anna Kowalska' not in pg.inner_text('main'), 'nauczyciel widzi swoją listę i podręcznik, bez statystyk')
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
    pg.click('nav button[data-v="stat"]'); pg.wait_for_selector('#stf'); pg.click('[data-st="gru"]'); pg.wait_for_selector('.stt')
    ok('Grupy nauczycieli' in pg.inner_text('main'), 'właściciel widzi statystyki zbiorcze'); pg.click('[data-st="ank"]')
    pg.wait_for_selector('#ankst table')
    ok('średni wynik SUS' in pg.inner_text('#ankst') and 'Kalibracja pewności' in pg.inner_text('#ankst'), 'właściciel widzi wyniki ankiety w Statystykach')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'matura_statystyki.png'), full_page=True)
    pg.click('nav button[data-v="naucz_t"]'); pg.wait_for_selector('#tadd')
    ok('akowalska' in pg.inner_text('main'), 'właściciel widzi konta nauczycieli')
    pg.fill('#tn', 'Jan Nowak'); pg.fill('#te', 'jan@example.com'); pg.click('#tadd'); pg.wait_for_selector('.modal [data-shr]')
    tm = pg.inner_text('.modal'); tmsg = pg.get_attribute('.modal .cpy2 .cpy', 'data-cpy')
    ok('Założono konto nauczyciela' in tm and 'Login' in tm and 'PIN' in tm and '#admin' in tmsg and 'PIN: ' in tmsg, 'nowy nauczyciel: okno z loginem, PIN-em, linkiem i wiadomością')
    pg.evaluate("delete navigator.share;Object.defineProperty(navigator,'share',{value:undefined,configurable:true})"); pg.click('.modal [data-shr]')
    ok('mailto:jan%40example.com' in pg.inner_html('.modal [data-shrv]'), 'nauczyciel: „Prześlij” e-mailem na podany adres')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'matura_nauczyciel_dane.png'))
    pg.click('.modal [data-x]'); pg.click('[data-ted="akowalska"]'); pg.click('[data-pin="akowalska"]'); pg.wait_for_selector('.modal [data-shr]')
    ok('Nowy PIN nauczyciela' in pg.inner_text('.modal'), 'nowy PIN: to samo okno z danymi do przesłania'); pg.click('.modal [data-x]')
    ark = lambda a: (pg.evaluate("go('opow')"), pg.click('[data-oa="%s"]' % a), pg.wait_for_selector('details.opv'))
    pg.evaluate("go('opow')"); pg.wait_for_selector('[data-oa]')
    ok(pg.locator('details.opv').count() == 0 and pg.locator('[data-oa]').count() == pg.evaluate("new Set(TASKS.filter(t=>t.op).map(t=>t.arkusz)).size") and 'Rozwiązania opowiedziane zdaniami' in pg.inner_text('main'), 'właściciel: Korekta opowieści otwiera się spisem arkuszy w kafelkach')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'matura_opowiesci.png'), full_page=True)
    ark('PR-2025-05'); pg.click('[data-on="PR-2025-05-6"]'); pg.wait_for_selector('details.opv[data-id="PR-2025-05-6"] .opow .katex')
    ok(pg.locator('details.opv').count() >= 3 and pg.locator('details.opv').count() == pg.locator('[data-on]').count() and 'Zapis skrócony' in pg.inner_text('details.opv[data-id="PR-2025-05-6"]'), 'arkusz: numery zadań otwierają podgląd opowieści')
    ark('PP-2026-06'); pg.wait_for_selector('input[data-ck="PP-2026-06-1"]:not([disabled])')
    pg.click('input[data-ck="PP-2026-06-1"]'); pg.wait_for_selector('details.opv[data-id="PP-2026-06-1"] .opst.ok')
    pg.evaluate("OREV=null"); ark('PP-2026-06'); pg.wait_for_selector('input[data-ck="PP-2026-06-1"]:not([disabled])')
    ok(pg.is_checked('input[data-ck="PP-2026-06-1"]') and 'Sprawdzone (1)' in pg.inner_text('#opc') and pg.locator('.opnr.ok').count() == 1, 'korekta opowieści: znacznik „sprawdzona” zostaje po ponownym wczytaniu')
    pg.click('[data-of="todo"]'); ok(pg.locator('input[data-ck="PP-2026-06-1"]').count() == 0 and pg.locator('details.opv').count() > 0, 'korekta opowieści: filtr „Do sprawdzenia”')
    pg.click('[data-of="ok"]'); ok(pg.locator('details.opv').count() == 1, 'korekta opowieści: filtr „Sprawdzone”')
    pg.click('[data-of="all"]'); pg.wait_for_selector('details.opv[data-id="PP-2026-06-2"]')
    pg.click('[data-on="PP-2026-06-2"]'); pg.click('details.opv[data-id="PP-2026-06-2"] [data-fo]'); pg.wait_for_selector('details.opv[data-id="PP-2026-06-3"][open] .opow')
    ok(pg.is_checked('input[data-ck="PP-2026-06-2"]') and pg.locator('details.opv[open]').count() == 1, 'korekta opowieści: „Sprawdzona, następna” oznacza zadanie i otwiera kolejne')
    pg.click('#opbk'); pg.wait_for_selector('[data-oa]')
    ok('Po Twojej korekcie: 2 z' in pg.inner_text('#opn') and 'sprawdzone 2/' in pg.inner_text('[data-oa="PP-2026-06"]'), 'korekta opowieści: postęp na kafelku arkusza')
    fnd = lambda q: (pg.fill('#opq', q), pg.evaluate("[...document.querySelectorAll('details.opv')].map(d=>d.dataset.id)"))[1]
    ok(set(fnd('czerwiec 2026 pp 1')) == {'PP-2026-06-1', 'PP-2026-06-1-B', 'PP-2026-06S-1', 'PP-2026-06S-1-B'}, 'korekta opowieści: szukanie po arkuszu i numerze')
    fw = fnd('ix.1'); ok(len(fw) > 3 and pg.evaluate("L=>L.every(i=>TASKS.find(t=>t.id===i).wym_szczegolowe.includes('IX.1'))", fw), 'korekta opowieści: szukanie po kodzie wymagania (%d)' % len(fw))
    ok(fnd('xyzxyz') == [] and 'Żadne zadanie nie pasuje' in pg.inner_text('#opw'), 'korekta opowieści: brak wyników')
    fnd(''); pg.select_option('#opd', 'VI'); ok(pg.locator('details.opv').count() > 5, 'korekta opowieści: filtr działu'); pg.click('#opx'); pg.wait_for_selector('[data-oa]')
    ark('PP-2026-06')
    pg.click('details.opv[data-id="PP-2026-06-1"] summary'); pg.wait_for_selector('details.opv[data-id="PP-2026-06-1"] .opow')
    ok(pg.evaluate("TASKS.find(t=>t.id==='PP-2026-06-1').op===hsh(byId['PP-2026-06-1'].opowiesc)"), 'skrót opowieści w katalogu (Python) zgodny z hsh() w aplikacji')
    # właściciel: Ciekawostki (wszystkie, filtr działu, postacie) i Ludzie (właściciel, nauczyciele, uczniowie)
    pg.evaluate("go('ciek')"); pg.wait_for_selector('details.ckv')
    nck = pg.evaluate('CIEK.length'); ok(nck >= 30 and pg.locator('details.ckv').count() == nck and pg.locator('#postacie .ank').count() >= 40, 'właściciel: Ciekawostki – wszystkie (%d) i lista postaci' % nck)
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'matura_ciekawostki.png'), full_page=True)
    pg.select_option('#ckf', 'XII'); ok(0 < pg.locator('details.ckv').count() < nck, 'Ciekawostki: filtr działu')
    pg.click('#postacie [data-ckgo="borsuk-ulam"]'); ok(pg.evaluate("document.getElementById('ck-borsuk-ulam').open"), 'Ciekawostki: z postaci do ciekawostki (filtr się zdejmuje)')
    pg.evaluate("go('ludzie')"); pg.wait_for_selector('main a[data-c]')
    lt = pg.inner_text('main'); ok('Konta w Q Maturze' in lt and 'właściciel' in lt and pg.locator('main a[data-c]').count() == len(pg.evaluate('ROSTER.students')), 'właściciel: Ludzie – wszyscy uczniowie pogrupowani według prowadzącego')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'matura_ludzie.png'), full_page=True)
    ark('PP-2025-06')
    pg.click('details.opv[data-id="PP-2025-06-14.2-B"] summary'); pg.wait_for_selector('details.opv[data-id="PP-2025-06-14.2-B"] .opow')
    ok('arytmetyczny' in pg.inner_text('details.opv[data-id="PP-2025-06-14.2-B"]'), 'zakładka Opowieści pokazuje stwierdzenia zadania P/F')
    ark('PP-2026-06'); pg.click('details.opv[data-id="PP-2026-06-32"] summary'); pg.wait_for_selector('details.opv[data-id="PP-2026-06-32"] .ruch input')
    rv = pg.evaluate("""()=>{const r=document.querySelector('details.opv[data-id="PP-2026-06-32"] .ruch'),i=r.querySelector('input');const out=[];
      for(const v of ['0.5','1','1.5']){i.value=v;i.dispatchEvent(new Event('input'));out.push(r.querySelector('.r-pv').textContent)}return out.join('|')+'|'+r.querySelectorAll('.r-tr circle').length}""")
    ok(rv == '7,25|7,00|7,25|3', 'ruchomy rysunek w opowieści: suwak zmienia pole trójkąta i zostawia ślady prób (%s)' % rv)
    ark('PR-2024-12'); pg.click('details.opv[data-id="PR-2024-12-5"] summary'); pg.wait_for_selector('details.opv[data-id="PR-2024-12-5"] .ruch button[data-m="war"]')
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
