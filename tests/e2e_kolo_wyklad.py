"""Q Koło: wykład do czytania (e2e na telefonie i w panelu) na lokalnym serwerze (tests/supabase/serwer_qkolo.ts).
Sprawdza: wgranie pliku w panelu (ukryty), odsłonięcie, listę u ucznia, ramki, kotwice i odsyłacze, spis treści, wielkość liter i tło,
przejście do zadania i powrót do wykładu w tym samym miejscu, czytanie bez sieci z pamięci telefonu, podgląd w panelu.
Użycie: python3 tests/e2e_kolo_wyklad.py http://localhost:8800 [katalog_zrzutów] [plik_wykladu.md]
(trzeci argument: prawdziwy wykład z kolo/narzedzia/tex2wyklad.py zamiast przykładu, tylko do zrzutów)
"""
import base64
import json
import os
import sys
import tempfile
import urllib.request
from playwright.sync_api import sync_playwright, expect

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8800'
SHOTS = sys.argv[2] if len(sys.argv) > 2 else ''
PLIK = sys.argv[3] if len(sys.argv) > 3 else ''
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


SVG = base64.b64encode(b'<svg xmlns="http://www.w3.org/2000/svg" width="200" height="80"><circle cx="40" cy="40" r="30" fill="none" stroke="#003767"/></svg>').decode()
WYKLAD = r"""# Test wejścia. Kongruencje

## Temat i cele {#temat-i-cele}

Wstęp. Zobacz [zadanie ilustrujące 1](#zad-2-1) i [punkt 3](#punkt-3).

## Wykład {#wyklad}

### 1. Abstrakcja {#punkt-1}

:::df Definicja 2.a (kongruencja)
Piszemy $a\equiv b\pmod m$, gdy $m\mid a-b$.
:::

:::dowod Dowód
Wprost z definicji.
:::

| moduł | reszty kwadratów |
|:--|:--|
| $3$ | $\{0,1\}$ |

""" + '\n\n'.join('Akapit %d o resztach $%d^2$ modulo $7$, żeby tekst był długi.' % (k, k) for k in range(40)) + r"""

### 3. Potęgi chodzą w kółko {#punkt-3}

![rysunek](data:image/svg+xml;base64,""" + SVG + r""")

:::tw Zasada 2.b (małe twierdzenie Fermata)
Jeśli $p$ jest liczbą pierwszą i $p\nmid a$, to $a^{p-1}\equiv1\pmod p$.
:::

## Zadania ilustrujące {#zadania-ilustrujace}

:::zad Zadanie 2.1 {#zad-2-1}
Wyznacz dwie ostatnie cyfry liczby $7^{2026}$.
:::

:::zwin Rozwiązanie
**Krok 1.** Szukamy reszty modulo $100$.
:::

## Zadania do samodzielnej pracy {#zadania-do-samodzielnej-pracy}

:::zad Zadanie 2.3 ● {#zad-2-3}
Wyznacz resztę z dzielenia liczby $2^{100}$ przez $7$.
:::
"""
if PLIK:
    WYKLAD = open(PLIK, encoding='utf-8').read()

urllib.request.urlopen(BASE + '/__reset').read()
adm('group', id='SPP', nazwa='Szkoła ponadpodstawowa', wygasa='2027-06-30')
A = adm('addStudents', grupa='SPP', names=['Ala Kowalska'])['added'][0]['code']
m2 = adm('meeting', grupa='SPP', nr=2, dzien='2026-12-12', temat='Kongruencje', otwarte=True)['id']
t3 = adm('task', spotkanie=m2, tytul='Zadanie 2.3', tresc='Wyznacz resztę z dzielenia liczby $2^{100}$ przez $7$.', typ='liczba', klucz='2')['id']
adm('hide', id=t3, on=False)

with sync_playwright() as p:
    try:
        br = p.chromium.launch()
    except Exception:
        br = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    errs = []

    # ---- panel: wgranie pliku, wykład ukryty, podgląd ----
    pc = br.new_context(viewport={'width': 1200, 'height': 900})
    a = pc.new_page()
    a.on('pageerror', lambda e: errs.append('panel: ' + str(e)))
    a.add_init_script("localStorage.setItem('qk_pin', '%s'); localStorage.setItem('qk_tab', 'sp')" % PIN)
    a.goto(BASE + '/kolo/#panel')
    a.locator('[data-mo="%d"]' % m2).click()
    a.locator('summary:has-text("Wykład do czytania")').click()
    with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8') as f:
        f.write(WYKLAD)
    a.locator('[data-wkup="%d"]' % m2).set_input_files(f.name)
    expect(a.locator('#qo-in')).to_have_value('Test wejścia. Kongruencje' if not PLIK else WYKLAD.split('\n', 1)[0][2:].strip())
    a.click('#qo-ok')
    expect(a.locator('[data-wkp]')).to_have_count(1)
    L = adm('load')['meetings'][0]['wyklady']
    check(len(L) == 1 and L[0]['widoczny'] is False, 'wykład po wgraniu jest ukryty: %s' % L)
    shot(a, 'w1_panel_wyklad')
    a.locator('[data-wkp]').click()
    expect(a.locator('#rd .rda h1')).to_be_visible()
    check(a.locator('#rd .wb-zad .wbg').count() == 0, 'panel: podgląd bez przycisków do zadań')
    a.locator('#rdx').click()
    expect(a.locator('#rd')).to_have_count(0)
    a.locator('[data-wkv="%d"][data-v="1"]' % L[0]['id']).click()
    expect(a.locator('[data-wkv="%d"][data-v="1"].on' % L[0]['id'])).to_have_count(1)
    wid = L[0]['id']

    # ---- uczeń na telefonie ----
    phone = br.new_context(**p.devices['iPhone 13'])
    s = phone.new_page()
    s.on('pageerror', lambda e: errs.append('uczeń: ' + str(e)))
    s.add_init_script("localStorage.setItem('qk_kod', '%s')" % A)
    s.goto(BASE + '/kolo/')
    link = s.locator('[data-wk="%d"]' % wid)
    expect(link).to_be_visible()
    shot(s, 'w2_uczen_lista')
    link.click()
    rd = s.locator('#rd')
    expect(rd.locator('h1')).to_be_visible()
    check(rd.locator('.katex').count() > 3, 'wzory KaTeX w wykładzie')
    if not PLIK:
        check(rd.locator('.wb-df .wbh').inner_text().startswith('Definicja 2.a'), 'ramka definicji')
        check(rd.locator('h3#punkt-1').count() == 1 and '{#' not in rd.locator('h3#punkt-1').inner_text(), 'kotwica nagłówka bez znacznika')
        check(rd.locator('table td').count() == 2, 'tabela')
        check(rd.locator('details.wbz:not([open])').count() == 1, 'rozwiązanie zadania ilustrującego zwinięte')
        check(rd.locator('img[src^="data:image/svg+xml"]').count() == 1, 'rysunek SVG')
    shot(s, 'w3_wyklad_poczatek')
    # odsyłacz w tekście przewija do kotwicy (bez nowej karty)
    cel = 'punkt-3' if not PLIK else rd.locator('a[href^="#"]').first.get_attribute('href')[1:]
    rd.locator('a[href="#%s"]' % cel).first.click()
    s.wait_for_timeout(700)
    top = s.evaluate("document.getElementById('%s').getBoundingClientRect().top" % cel)
    check(0 <= top < 500 and s.evaluate("document.getElementById('rdb').scrollTop") > 300, 'odsyłacz do punktu 3 przewija tekst (top=%s)' % top)
    check(len(phone.pages) == 1, 'odsyłacz wewnętrzny nie otwiera karty')
    # spis treści
    s.click('#rds')
    expect(s.locator('#rdtoc [data-to]').first).to_be_visible()
    shot(s, 'w4_spis_tresci')
    s.locator('#rdtoc [data-to="zadania-do-samodzielnej-pracy"]').click()
    s.wait_for_timeout(300)
    check(s.locator('#rdtoc').count() == 0, 'spis treści zamyka się po wyborze')
    # przycisk do zadania 2.3 w Q Kole
    btn = s.locator('#rd [data-wkz="%d"]' % t3)
    expect(btn).to_be_visible()
    check(s.locator('#rd [data-wkz]').count() == 1, 'przycisk tylko przy zadaniu, które jest w Q Kole')
    shot(s, 'w5_zadanie_w_wykladzie')
    pos = s.evaluate("document.getElementById('rdb').scrollTop")
    btn.click()
    expect(s.locator('#rd')).to_have_count(0)
    expect(s.locator('#ans-%d' % t3)).to_be_visible()
    s.fill('#ans-%d' % t3, '2')
    s.locator('[data-ansf="%d"] button' % t3).click()
    expect(s.locator('.fb.ok')).to_be_visible()
    s.click('#back')
    expect(s.locator('#rd')).to_be_visible()
    s.wait_for_timeout(300)
    pos2 = s.evaluate("document.getElementById('rdb').scrollTop")
    check(abs(pos2 - pos) < 40, 'powrót z zadania do tego samego miejsca wykładu (%s → %s)' % (pos, pos2))
    expect(s.locator('#rd [data-wkz="%d"] + .tag.ok' % t3)).to_be_visible()
    # wygląd: większe litery i ciemne tło
    fs0 = s.evaluate("getComputedStyle(document.getElementById('rda')).fontSize")
    s.click('#rdo')
    s.locator('#rdtoc [data-fs="26"]').click()
    s.locator('#rdtoc [data-tl="2"]').click()
    shot(s, 'w6_wyglad_ciemne')
    s.click('#rdtx')
    check(s.evaluate("getComputedStyle(document.getElementById('rda')).fontSize") == '26px' and fs0 != '26px', 'zmiana wielkości liter')
    check('r2' in s.locator('#rd').get_attribute('class'), 'ciemne tło')
    shot(s, 'w7_ciemne_czytanie')
    # zamknięcie strzałką, ponowne otwarcie bez sieci z pamięci telefonu
    s.click('#rdx')
    expect(s.locator('#rd')).to_have_count(0)
    phone.set_offline(True)
    s.locator('[data-wk="%d"]' % wid).click()
    expect(s.locator('#rd h1')).to_be_visible()
    check(s.evaluate("getComputedStyle(document.getElementById('rda')).fontSize") == '26px', 'ustawienia zapamiętane')
    phone.set_offline(False)
    s.click('#rdx')
    # ukrycie: wykład znika z listy
    adm('wyklad', id=wid, widoczny=False)
    s.reload()
    expect(s.locator('.card').first).to_be_visible()
    s.wait_for_timeout(500)
    check(s.locator('[data-wk]').count() == 0, 'ukryty wykład znika z listy ucznia')

    check(not errs, 'błędy JavaScript: ' + '; '.join(errs))
    br.close()

if fails:
    print('Q Koło e2e wykład: %d błędów' % len(fails))
    sys.exit(1)
print('Q Koło e2e wykład: wszystko działa')
