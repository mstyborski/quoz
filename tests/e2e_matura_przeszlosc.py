# Q Matura: „Powrót do przeszłości” – zadania spoza podstawy z 2024 r. są tylko w swojej sekcji i nie zmieniają pomiaru.
# Serwer: bash tests/supabase/uruchom.sh serwer
# Użycie: python3 tests/e2e_matura_przeszlosc.py [http://localhost:8794] [katalog_na_zrzuty]
import json, os, sys, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8794'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None

def api(o):
    r = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')
    return json.loads(urllib.request.urlopen(r).read())
def ok(cond, msg):
    if not cond: raise AssertionError(msg)
    print('ok  ', msg)

urllib.request.urlopen(BASE + '/__reset').read()
OW = {'type': 'admin', 'pin': '1213'}
pp = api(dict(OW, op='add', name='Ewa Podstawowa', level='PP'))['code']
pr = api(dict(OW, op='add', name='Jan Rozszerzony', level='PR'))['code']
DATA = os.path.join(os.path.dirname(__file__), '..', 'matura', 'data')
src = json.load(open(os.path.join(DATA, 'poza.json'), encoding='utf8'))
kat = json.load(open(os.path.join(DATA, 'katalog.json'), encoding='utf8'))
K = kat['kol']; T = [dict(zip(K, r)) for r in kat['zadania']]
PZ = [t for t in T if t['pz']]
ok({z for p in src['tematy'] for z in p['z']} <= {t['id'] for t in PZ} and not {t['id'] for t in PZ} & set(src['zostaja']), 'katalog zgodny z poza.json (%d zadań)' % len(PZ))

with sync_playwright() as p:
    b = p.chromium.launch()
    def wejdz(code):
        pg = b.new_context(viewport={'width': 360, 'height': 800}, device_scale_factor=2 if SHOTS else 1).new_page()
        pg.route('https://fonts.googleapis.com/**', lambda rt: rt.abort())
        bl = []; pg.on('pageerror', lambda e: bl.append(str(e)))
        pg.goto(BASE + '/matura/?k=' + code.replace('-', '')); pg.wait_for_selector('#code'); pg.click('#go'); pg.wait_for_selector('[data-q="1"]')
        return pg, bl

    pg, bl = wejdz(pr)
    r = pg.evaluate("""()=>{const pz=TASKS.filter(t=>t.pz).map(t=>t.id),has=L=>L.some(t=>t.pz);
      return {n:pz.length,cw:has(MYT())||has(MYC()),ref:TASKS.some(t=>t.pz&&CKE(t)),ark:ARKS.some(a=>has(arkTasks(a.id))),
        cz:ARKS.some(a=>arkParts(a.id).some(has)),tem:TOPICS.some(x=>topicTasks(x).some(t=>t.pz)),pick:has(pick(400,{uniform:true})),
        fam:[FAM(byId['PR-2002-05X-17-B']),FAM(byId['PR-2002-05X-13-B'])]}}""")
    ok(r['n'] == len(PZ) and not any(r[k] for k in ['cw', 'ref', 'ark', 'cz', 'tem', 'pick']), 'zadań spoza podstawy nie ma w ćwiczeniach, tematach, próbie generalnej, ścieżce ani w zadaniach odniesienia')
    ok(r['fam'] == ['PR-2002-05X-17-B', 'PR-2002-05X-13'], 'bliźniak, który jest w podstawie, tworzy własną rodzinę powtórek')
    pg.evaluate("go('cwicz')"); pg.wait_for_selector('#pzc')
    if SHOTS: pg.locator('#pzc').screenshot(path=os.path.join(SHOTS, 'przeszlosc_karta.png'))
    pg.click('#pzgo'); pg.wait_for_selector('.sheet #pzh')
    ok(pg.locator('.sheet [data-id]').count() == len(PZ) and pg.locator('.sheet .amode').count() == len(src['tematy']), 'uczeń PR widzi wszystkie tematy i zadania')
    ok(pg.evaluate("(()=>{const x=document.querySelector('.sheet .box');return x.scrollWidth<=x.clientWidth+1})()"), 'okno mieści się na szerokość telefonu')
    if SHOTS:
        pg.wait_for_timeout(300); pg.screenshot(path=os.path.join(SHOTS, 'przeszlosc_okno.png'))
    pg.click('#pzx'); pg.evaluate("S.settings.cw='PP';rerender()"); pg.click('#pzgo')
    ok(pg.locator('.sheet [data-id]').count() == sum(t['poziom'] == 'PP' for t in PZ), 'przełącznik poziomu ćwiczeń zawęża także tę sekcję')
    pg.click('#pzx'); ok(not bl, 'bez błędów strony (PR) %s' % bl)

    pg, bl = wejdz(pp)
    pg.evaluate("arkSheet('PP-2024-05')")
    ok('14.4 i 20' in pg.inner_text('#aspz') and pg.locator('.sheet [data-id="PP-2024-05-20"]').count() == 0, 'arkusz mówi, których zadań w nim nie ma')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'przeszlosc_arkusz.png'))
    pg.click('#asx'); pg.evaluate("go('cwicz')"); pg.click('#pzgo')
    ok(pg.locator('.sheet [data-id]').count() == sum(t['poziom'] == 'PP' for t in PZ), 'uczeń PP widzi tylko zadania z poziomu podstawowego')
    przed = pg.evaluate("[reqMastery('VIII.7'),fwObs('PP').length,reqStates()['VIII.7'].n]")
    pg.click('.sheet [data-id="PP-2024-05-20"]'); pg.wait_for_selector('#pzn')
    ok(pg.locator('#tc button.wt').count() == 0, 'przy zadaniu informacja o podstawie, bez kodów wymagań')
    zla = pg.evaluate("Object.keys(SES.list[0].opcje).find(k=>k!==SES.list[0].poprawna)")
    pg.click(f'#tc .o[data-k="{zla}"]')
    if pg.locator('.pewn .cf').count(): pg.locator('.pewn .cf').first.click()
    pg.wait_for_selector('#nx')
    ok(pg.locator('#sim').count() == 0 and pg.locator('#kwc').count() == 0 and 'powtórk' not in pg.inner_text('#fb'), 'po błędzie bez kroku wstecz, podobnego zadania i zapowiedzi powtórki')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'przeszlosc_zadanie.png'), full_page=True)
    pg.click('#nx'); pg.wait_for_selector('#one')
    ok('nie zmienia prognozy' in pg.inner_text('.hero'), 'koniec: wynik nie zmienia prognozy')
    po = pg.evaluate("[reqMastery('VIII.7'),fwObs('PP').length,reqStates()['VIII.7'].n]")
    ok(przed == po and pg.evaluate("S.attempts['PP-2024-05-20'].length") == 1, 'próba zapisana, a prognoza i stan wymagania bez zmian')
    pg.evaluate("S.attempts['PP-2024-05-20'][0].d=dAdd(today(),-5)")
    ok(not pg.evaluate("reviews().some(x=>x.t.pz)"), 'błąd nie wraca w powtórkach')
    pg.click('#one'); ok('Rozwiązane: 1 z' in pg.inner_text('#pzc') and pg.locator('.sheet .az.dn').count() == 1, 'powrót do listy, rozwiązane zadanie oznaczone')
    pg.evaluate("flush()"); pg.wait_for_timeout(1200)
    ok(not bl, 'bez błędów strony (PP) %s' % bl)
    s = api(dict(OW, op='stats', dni=7))
    ok(any(x[1] == 'przeszlosc' or 'przeszlosc' in x for x in s['stats']['ses']), 'seria zapisana w dzienniku jako „Powrót do przeszłości”')
    b.close()
print('Wszystko w porządku.')
