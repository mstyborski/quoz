"""Q Koło: test e2e ucznia (telefon), tablicy i panelu prowadzącego na lokalnym serwerze (tests/supabase/serwer_qkolo.ts).
Użycie: bash tests/supabase/uruchom.sh qkolo   albo   python3 tests/e2e_kolo.py http://localhost:8800 [katalog_zrzutów]
"""
import json
import os
import sys
import urllib.request
from playwright.sync_api import sync_playwright, expect

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8800'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else ''
PIN = '1213'
fails = []


def api(o):
    req = urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), headers={'Content-Type': 'text/plain;charset=utf-8'})
    return json.loads(urllib.request.urlopen(req).read())


def adm(op, **o):
    return api(dict(type='admin', pin=PIN, op=op, **o))


def check(c, m):
    if not c:
        fails.append(m)
        print('  BŁĄD:', m)


def shot(page, name):
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True)
        page.screenshot(path=os.path.join(SHOTS, name + '.png'), full_page=False)


urllib.request.urlopen(BASE + '/__reset').read()
adm('group', id='SP', nazwa='Szkoła podstawowa, klasy 7–8', wygasa='2027-06-30')
adm('group', id='SPP', nazwa='Szkoła ponadpodstawowa', wygasa='2027-06-30')
codes = adm('addStudents', grupa='SP', names=['Ala Kowalska', 'Bartek Nowak', 'Celina Wiśniewska', 'Dawid Zieliński'])['added']
WEJ = [g for g in adm('load')['groups'] if g['id'] == 'SP'][0]['wejscie']
A, Bk, C, D = [c['code'] for c in codes]
m1 = adm('meeting', grupa='SP', nr=1, dzien='2026-11-28', temat='Zasada szufladkowa', otwarte=True)['id']
adm('task', spotkanie=m1, tytul='Skarpetki', tresc='W szufladzie jest $10$ czarnych i $10$ białych skarpetek. Ile trzeba wyjąć, by mieć parę?', typ='liczba', klucz='3')
m2 = adm('meeting', grupa='SP', nr=2, dzien='2026-12-12', temat='Podzielność i reszty')['id']
import datetime
DZ3 = (datetime.date.today() + datetime.timedelta(days=7)).isoformat()
m3 = adm('meeting', grupa='SP', nr=3, dzien=DZ3, temat='Kombinatoryka', od='10:00', do='12:30', miejsce='sala 209', uwagi='Wyjątkowo zaczynamy w sali 209')['id']
TXT = r"""## Zadanie 2.1
Ile cyfr ma najmniejsza liczba naturalna, której suma cyfr jest równa $2026$?
Odpowiedź: 226
Poziom: 1
Wskazówka: Im mniej cyfr, tym mniejsza liczba. Ile co najwyżej wnosi jedna cyfra do sumy?
Wskazówka: Zauważ, że $2026 = 9\cdot 225 + 1$.
Rozwiązanie: Cyfra wnosi co najwyżej $9$, a $2026=9\cdot225+1$, więc potrzeba co najmniej $226$ cyfr. Liczba $1\underbrace{99\ldots9}_{225}$ ma $226$ cyfr.

## Zadanie 2.2
Jaką resztę daje liczba $2026$ przy dzieleniu przez $9$?
A) $0$
B) $1$
C) $2$
D) $8$
Odpowiedź: B
Poziom: 1

## Zadanie 2.3
Udowodnij, że dla każdej liczby całkowitej $n$ liczba $n^3-n$ jest podzielna przez $6$.
$$n^3-n=(n-1)\,n\,(n+1)$$
Poziom: 2
Wskazówka: Rozłóż $n^3-n$ na iloczyn trzech czynników.

## Zadanie 2.4
Zapis dziesiętny liczby składa się z $300$ jedynek i pewnej liczby zer. Czy ta liczba może być kwadratem liczby całkowitej?
Poziom: 3
Wskazówka: Policz sumę cyfr. Jeśli $3\mid m^2$, to czy $9\mid m^2$?
"""
r = adm('import', spotkanie=m2, text=TXT)
assert r['ok'] and r['n'] == 4, r
L = adm('load')
T = [t['id'] for t in L['meetings'][1]['tasks']]

with sync_playwright() as p:
    try:
        br = p.chromium.launch()
    except Exception:
        br = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    errs = []

    # ---------- uczeń na telefonie ----------
    phone = br.new_context(**p.devices['iPhone 13'])
    s = phone.new_page()
    s.on('pageerror', lambda e: errs.append('uczeń: ' + str(e)))
    s.goto(BASE + '/kolo/')
    expect(s.locator('#lg option')).to_have_count(2)
    check(s.locator('text=Panel prowadzącego').count() == 0, 'uczeń nie widzi odnośnika do panelu')
    for _ in range(3): s.click('#qkhead')
    expect(s.locator('#pp, input[type=password]').first).to_be_visible()
    check('#panel' in s.url, 'trzykrotne stuknięcie w nazwę otwiera panel')
    s.goto(BASE + '/kolo/')
    expect(s.locator('#lg option')).to_have_count(2)
    s.select_option('#lg', 'SP')
    s.fill('#lw', 'zzz-zzz')
    s.click('text=Dalej')
    expect(s.locator('#le')).to_contain_text('Nie znam tego kodu grupy')
    shot(s, '01_logowanie')
    s.fill('#lw', WEJ.lower())
    s.click('text=Dalej')
    expect(s.locator('#pu option')).to_have_count(5)
    check('Kowalska' not in s.inner_text('body') and 'Kowalska' not in s.inner_html('#pu'), 'lista bez nazwisk')
    s.select_option('#pu', label='Ala K.')
    expect(s.locator('#p2')).to_be_visible()
    s.fill('#p1', '4821')
    s.fill('#p2', '4822')
    s.click('text=Wejdź')
    expect(s.locator('#le')).to_contain_text('takie same')
    s.fill('#p2', '4821')
    shot(s, '01b_wybor_z_listy')
    s.click('text=Wejdź')
    expect(s.locator('h1')).to_contain_text('Dzień dobry, Ala')
    check(s.locator('text=Zasada szufladkowa').count() == 1 and s.locator('text=Podzielność i reszty').count() == 0, 'uczeń widzi tylko otwarte spotkanie')
    shot(s, '02_start_ucznia')
    expect(s.locator('.kal.big')).to_contain_text('10:00–12:30')
    expect(s.locator('.kal.big .kuw')).to_contain_text('sali 209')
    check(s.locator('text=Kombinatoryka').count() == 0, 'kalendarz bez tematu ukrytego spotkania')
    s.locator('.kal.big').scroll_into_view_if_needed()
    shot(s, '02b_kalendarz')
    with s.expect_download() as dl:
        s.click('#kalics')
    ics = open(dl.value.path(), encoding='utf-8').read()
    check('DTSTART:' + DZ3.replace('-', '') + 'T100000' in ics and 'LOCATION:sala 209' in ics, 'plik kalendarza')

    # prowadzący zaczyna pracę własną: uczeń dostaje pierwsze zadanie sam (odpytywanie)
    adm('live', grupa='SP', tryb='praca', spotkanie=m2)
    expect(s.locator('text=Praca własna')).to_be_visible(timeout=10000)
    expect(s.locator('.task h2')).to_have_text('Zadanie 2.1')
    check(s.locator('.task .katex').count() >= 1, 'wzory KaTeX w treści')
    s.fill('#ans-' + str(T[0]), '225')
    s.click('.task button[type=submit]')
    expect(s.locator('.fb.bad')).to_contain_text('nie jest poprawna')
    s.click('text=Wskazówka (1 z 2)')
    expect(s.locator('.hint')).to_have_count(1)
    s.fill('#ans-' + str(T[0]), '226')
    s.click('.task button[type=submit]')
    expect(s.locator('.fb.ok')).to_contain_text('Dobrze')
    shot(s, '03_zadanie_dobrze')
    s.click('text=Gotowe, dalej →')
    expect(s.locator('.task h2')).to_have_text('Zadanie 2.2')
    s.click('.opt[data-opt=C]')
    expect(s.locator('.fb.bad')).to_be_visible()
    s.click('.opt[data-opt=B]')
    expect(s.locator('.opt.good')).to_have_count(1)
    s.click('text=Gotowe, dalej →')
    expect(s.locator('.task h2')).to_have_text('Zadanie 2.3')
    s.click('text=Potrzebuję pomocy')
    expect(s.locator('.help.on')).to_be_visible()
    shot(s, '04_prosba_o_pomoc')

    # inni uczniowie przez API
    for code, a in ((Bk, '226'), (C, '200')):
        api(dict(type='odp', code=code, task=T[0], a=a, uid='x' + code.replace('-', '')))
    api(dict(type='gotowe', code=Bk, task=T[0], uid='g' + Bk.replace('-', '')))

    # ---------- tablica ----------
    tv = br.new_context(viewport={'width': 1600, 'height': 900})
    b = tv.new_page()
    b.on('pageerror', lambda e: errs.append('tablica: ' + str(e)))
    b.goto(BASE + '/kolo/#tablica/SP')
    expect(b.locator('#bwk .r')).to_have_count(4, timeout=10000)
    expect(b.locator('#bwk .r').first).to_contain_text('skończone: 2')
    expect(b.locator('#bwk .r').nth(2)).to_contain_text('✋ 1')
    txt = b.inner_text('body')
    check(not any(n in txt for n in ('Ala', 'Bartek', 'Celina', A)), 'tablica bez imion i kodów')
    shot(b, '05_tablica_praca_wlasna')

    adm('live', grupa='SP', tryb='pytanie', zadanie=T[1])
    expect(b.locator('#bopts .opt')).to_have_count(4, timeout=10000)
    expect(s.locator('.livelbl', has_text='Zadanie na tablicy')).to_be_visible(timeout=10000)
    s.click('.opt[data-opt=B]')
    expect(s.locator('.fb.wait')).to_contain_text('Wynik zobaczysz')
    for code, a in ((Bk, 'B'), (C, 'A'), (D, 'B')):
        api(dict(type='odp', code=code, task=T[1], a=a, uid='q' + code.replace('-', '')))
    expect(b.locator('#bstat .big').first).to_have_text('4', timeout=10000)
    shot(b, '06_tablica_pytanie')
    adm('live', grupa='SP', tryb='pytanie', zadanie=T[1], otwarte=False, wyniki=True)
    expect(b.locator('#bopts .opt.good .cnt')).to_have_text('3', timeout=10000)
    expect(b.locator('#bopts .opt.good')).to_have_count(1)
    shot(b, '07_tablica_wyniki')
    expect(s.locator('.fb.ok')).to_be_visible(timeout=10000)
    shot(s, '08_uczen_po_zamknieciu')

    # ---------- panel ----------
    pc = br.new_context(viewport={'width': 1280, 'height': 900})
    a = pc.new_page()
    a.on('pageerror', lambda e: errs.append('panel: ' + str(e)))
    a.goto(BASE + '/kolo/#panel')
    a.fill('#pp', '0000')
    a.click('text=Wejdź')
    expect(a.locator('.err')).to_contain_text('Błędny PIN')
    a.fill('#pp', PIN)
    a.click('text=Wejdź')
    expect(a.locator('.tab.on .tl')).to_have_text('Na żywo')
    expect(a.locator('#pmx table')).to_be_visible(timeout=10000)
    row = a.locator('#pmx tr', has_text='Ala Kowalska')
    expect(row.locator('.cell.ok')).to_have_count(2)
    expect(row.locator('.cell.help')).to_have_count(1)
    check(a.locator('#pmx tr', has_text='Celina Wiśniewska').locator('.cell.bad').count() == 2, 'błędne odpowiedzi w macierzy')
    shot(a, '09_panel_na_zywo')
    a.select_option('[data-revsel="%d"]' % T[0], 'z')
    a.wait_for_timeout(800)
    expect(a.locator('[data-revsel="%d"]' % T[0])).to_have_value('z')
    s.click('text=Wyloguj')
    s.click('#qo-ok')
    expect(s.locator('#lw')).to_have_value(WEJ)
    s.click('text=Dalej')
    expect(s.locator('#p1')).to_be_visible()
    check(s.locator('#p2').count() == 0, 'drugie wejście: tylko PIN')
    s.fill('#p1', '4821')
    s.click('text=Wejdź')
    s.click('text=Zadanie 2.1')
    check(s.locator('details.sol').count() == 0, 'rozwiązanie na żądanie: najpierw przycisk')
    s.click('[data-sol]')
    s.click('#qo-ok')
    expect(s.locator('details.sol')).to_be_visible()
    shot(s, '10_uczen_rozwiazanie')
    # ogłoszenie z panelu dociera do ucznia z otwartą aplikacją
    a.click('#ogdet summary')
    a.fill('#ogt', 'Jutro spotkanie zaczyna się wyjątkowo **15 minut** później.')
    a.click('#ogs')
    expect(a.locator('[data-ogdel]')).to_have_count(1, timeout=10000)
    s.click('#back')
    expect(s.locator('.og')).to_contain_text('15 minut', timeout=10000)
    shot(s, '10b_uczen_ogloszenie')
    s.click('[data-ogok]')
    expect(s.locator('.og')).to_have_count(0)
    s.click('#ogold')
    expect(s.locator('.oglist')).to_contain_text('15 minut')
    a.click('[data-ogdel]')
    a.click('#qo-ok')
    expect(a.locator('[data-ogdel]')).to_have_count(0, timeout=10000)
    s.click('text=Zadanie 2.1')
    a.click('text=Na żywo')
    expect(a.locator('#pmx .cell', has_text='📖').first).to_be_visible(timeout=10000)
    with a.expect_download() as dl:
        a.click('#pcsv')
    csv = open(dl.value.path(), encoding='utf-8-sig').read()
    check(csv.startswith('Uczeń;Spotkanie') and 'Ala Kowalska' in csv, 'zestawienie CSV')

    a.click('text=Spotkania i zadania')
    a.click('[data-mo="%d"]' % m2)
    # slajdy: PDF z trzema stronami (wydruk strony przez Chromium) → obrazy w przeglądarce prowadzącego
    gen = br.new_page()
    gen.set_content('<style>@page{size:160mm 90mm;margin:0}html,body{margin:0}div{height:88mm;overflow:hidden;display:flex;align-items:center;justify-content:center;font:48px Arial;color:#003767;page-break-after:always}div:last-child{page-break-after:auto}</style>'
                    '<div>Slajd 1: Podzielność</div><div>Slajd 2: Reszty</div><div>Slajd 3: Zadania</div>')
    pdfb = gen.pdf(width='160mm', height='90mm', print_background=True)
    gen.close()
    a.set_input_files('[data-up="%d"]' % m2, files=[{'name': 'Spotkanie_2_slajdy.pdf', 'mimeType': 'application/pdf', 'buffer': pdfb}])
    expect(a.locator('#qo-in, .qo input').first).to_have_value('Spotkanie 2 slajdy')
    a.click('#qo-ok')
    expect(a.locator('[data-pview]')).to_have_text('Spotkanie 2 slajdy', timeout=30000)
    expect(a.locator('.li', has_text='Spotkanie 2 slajdy')).to_contain_text('3 strony · uczniowie widzą żadnej')
    a.click('[data-ps][aria-label="Odsłoń następną stronę"]')
    expect(a.locator('.li', has_text='Spotkanie 2 slajdy')).to_contain_text('pierwsze 1')
    a.click('[data-ps][aria-label="Odsłoń następną stronę"]')
    expect(a.locator('.li', has_text='Spotkanie 2 slajdy')).to_contain_text('pierwsze 2')
    shot(a, '11a_panel_slajdy')
    a.click('[data-pview]')
    expect(a.locator('#vc')).to_have_text('1 / 3')
    a.keyboard.press('Escape')
    a.click('[data-mo="%d"]' % m2)
    a.click('[data-mo="%d"]' % m2)
    # przełączniki-pigułki pokazują stan; zmiana jednym dotknięciem
    def set_sw(sel, val):
        if a.locator(sel).is_checked() != val or a.locator(sel).evaluate('e => e.indeterminate'):
            a.locator(sel).locator('xpath=..').click()
        (expect(a.locator(sel)).to_be_checked if val else expect(a.locator(sel)).not_to_be_checked)(timeout=5000)
        a.wait_for_timeout(300)
    check(a.locator('[data-mvis="%d"]' % m2).count() == 1, 'przełącznik widoczności spotkania w nagłówku')
    set_sw('[data-hideall="%d"]' % m2, True)
    set_sw('[data-hideall="%d"]' % m2, False)
    check(all(not a.locator('[data-hide="%d"]' % t).is_checked() for t in T), 'wszystkie zadania ukryte')
    set_sw('[data-hide="%d"]' % T[3], True)
    check(a.locator('[data-hideall="%d"]' % m2).evaluate('e => e.indeterminate'), 'stan pośredni: część zadań widoczna')
    set_sw('[data-hideall="%d"]' % m2, True)
    a.locator('.tk2', has=a.locator('[data-ed="%d"]' % T[3])).locator('details.more summary').click()
    a.click('[data-ed="%d"]' % T[3])
    expect(a.locator('#pv-t .katex').first).to_be_visible()
    a.fill('form[data-tf] [name=tytul]', 'Zadanie 2.4 (kwadraty)')
    a.click('text=Zapisz zadanie')
    expect(a.locator('.tk', has_text='Zadanie 2.4 (kwadraty)')).to_be_visible()
    shot(a, '11_panel_spotkania')
    # uczeń ogląda odsłonięte slajdy
    s.click('text=← Wróć')
    s.locator('[data-slides]').first.click()
    expect(s.locator('#vc')).to_have_text('1 / 2')
    s.wait_for_function("document.getElementById('vi').complete && document.getElementById('vi').naturalWidth > 1000")
    s.click('#vn')
    expect(s.locator('#vc')).to_have_text('2 / 2')
    expect(s.locator('#vm')).to_contain_text('Kolejne strony')
    check(s.locator('#vn').is_disabled(), 'trzeci slajd jeszcze niedostępny')
    shot(s, '13_uczen_slajdy')
    s.click('#vx')
    a.click('text=Uczniowie')
    a.click('#fab')
    a.fill('#sadd textarea', 'Ewa Nowicka\nFranek')
    a.click('text=Dodaj i nadaj kody')
    expect(a.locator('.stu', has_text='Franek')).to_be_visible()
    expect(a.locator('#sheet')).to_have_count(0)
    expect(a.locator('.kc')).to_have_count(6)
    check(not a.locator('.kc').first.is_visible(), 'kartki z kodami schowane na ekranie')
    expect(a.locator('.stu', has_text='Ala Kowalska').locator('.tag', has_text='PIN od')).to_be_visible()
    expect(a.locator('.stu', has_text='Franek').locator('.tag', has_text='bez PIN-u')).to_be_visible()
    check(WEJ[:3] + '-' + WEJ[3:] in a.inner_text('body'), 'panel pokazuje kod grupy')
    a.click('#wshow')
    expect(a.locator('.bigcode')).to_be_visible()
    shot(a, '12b_kod_grupy')
    a.click('.bigcode')
    shot(a, '12_panel_uczniowie')
    # frekwencja i ruch: spotkanie dzisiaj, Ala była w aplikacji
    import datetime as _dt
    m9 = adm('meeting', grupa='SP', nr=9, dzien=adm('load')['today'], temat='Dzisiejsze')['id']
    a.click('[data-tab="fr"]')
    a.reload()
    expect(a.locator('.tab.on[data-tab="fr"]')).to_be_visible(timeout=10000)
    expect(a.locator('#frw .hero')).to_be_visible(timeout=10000)
    expect(a.locator('#obl .ob', has_text='Ala Kowalska').locator('[data-ob]')).to_be_checked(timeout=10000)
    expect(a.locator('#rch .hero')).to_be_visible()
    check(a.locator('#rch svg.chart').count() == 2, 'wykresy ruchu')
    shot(a, '15_panel_frekwencja')
    row = a.locator('#obl .ob', has_text='Ala Kowalska')
    row.locator('label.sw').click()
    expect(a.locator('#obl .ob', has_text='Ala Kowalska').locator('.tag', has_text='poprawka ręczna')).to_be_visible(timeout=10000)
    a.locator('#obl .ob', has_text='Ala Kowalska').locator('[data-obr]').click()
    expect(a.locator('#obl .ob', has_text='Ala Kowalska').locator('[data-ob]')).to_be_checked(timeout=10000)
    with a.expect_download() as dl:
        a.click('#obcsv')
    check('Ala Kowalska' in open(dl.value.path(), encoding='utf-8-sig').read(), 'lista obecności CSV')
    adm('delMeeting', id=m9)
    a.click('[data-tab="ucz"]')
    # podgląd: widok ucznia na koncie prowadzącego
    a.click('#pvw')
    expect(a.locator('.pvbar')).to_contain_text('uczeń grupy SP')
    check(a.locator('text=Zasada szufladkowa').count() >= 1, 'podgląd pokazuje otwarte spotkanie')
    shot(a, '14_podglad_ucznia')
    a.click('#out')
    expect(a.locator('#pvw')).to_be_visible()
    a.click('text=Grupy i ustawienia')
    expect(a.locator('[data-gf]')).to_have_count(2)

    check(not errs, 'błędy JavaScript: ' + '; '.join(errs))
    br.close()

if fails:
    print('Q Koło e2e: %d błędów' % len(fails))
    sys.exit(1)
print('Q Koło e2e: wszystko działa')
