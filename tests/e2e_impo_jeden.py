# Test gry Q Impo na jednym telefonie (#jeden) na mocku:
#   GS=impo/apps_script.gs FIX=tests/impo_fixture.json node tests/server.js 8788
#   python3 tests/e2e_impo_jeden.py [http://localhost:8788] [katalog_na_zrzuty]
# Sprawdza: wejście z pulpitu prowadzącego, listę imion (dodawanie, duplikat, przesuwanie, usuwanie),
# kolejne karty (dokładnie jeden impostor, to samo hasło u pozostałych), losowanie pierwszego gracza,
# kolejkę zgodnie z ruchem wskazówek zegara, odkrycie, następną rundę i powrót po odświeżeniu strony.
import os, re, sys, time
from playwright.sync_api import sync_playwright

B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8788"
SHOTS = sys.argv[2] if len(sys.argv) > 2 else ""
results = []
def check(name, cond):
    results.append((name, bool(cond))); print(("OK  " if cond else "BŁĄD") + " " + name)
def shot(pg, name):
    if SHOTS: os.makedirs(SHOTS, exist_ok=True); pg.screenshot(path=os.path.join(SHOTS, name + ".png"), full_page=True)

names = ["Ala", "Bartek", "Celina", "Darek", "Ewa"]
with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 390, "height": 800}, has_touch=True)
    ctx.route(re.compile(r"^https?://(?!localhost|127\.0\.0\.1)"), lambda r: r.abort())
    pg = ctx.new_page(); pg.goto(B + "/impo/#host")
    pg.fill("#apin", "1213"); pg.click("#ago")
    pg.wait_for_selector("#one"); pg.click("#one")
    pg.wait_for_selector("#lnm")
    for nm in ["Ewa"] + names[:4]:
        pg.fill("#lnm", nm); pg.press("#lnm", "Enter")
    pg.fill("#lnm", "ala"); pg.click("#ladd")
    check("duplikat imienia odrzucony", pg.locator("#llist .ci").count() == 5)
    # Ewa trafia na koniec: cztery przesunięcia w dół = przesuwamy pozostałych w górę
    for k in range(1, 5): pg.click('[data-up="%d"]' % k)
    lst = [x.strip() for x in pg.eval_on_selector_all("#llist .ci > span:first-child", "e=>e.map(x=>x.textContent.replace(/^\\d+\\.\\s*/,''))")]
    check("strzałka zmienia kolejność przy stole", lst == names)
    pg.fill("#lnm", "Zenek"); pg.click("#ladd"); pg.click('[data-del="5"]')
    check("usuwanie gracza z listy", pg.locator("#llist .ci").count() == 5)
    pg.click("#lopen"); pg.click('#lclue button[data-v="hint"]')
    check("ustawienia: limit impostorów przy 5 graczach", "najwyżej 2" in pg.inner_text("body"))
    shot(pg, "1_jeden_gracze")
    pg.click("#lgo")

    def play_round(tag):
        seen = {}
        for i, nm in enumerate(names):
            pg.wait_for_selector("#lshowc")
            check(tag + ": ekran przekazania dla " + nm, ("Podaj telefon: " + nm) in pg.inner_text("h1") and pg.query_selector("#lcard") is None)
            if tag == "runda 1" and i == 0: shot(pg, "2_jeden_podaj")
            pg.click("#lshowc"); pg.wait_for_selector("#lcard")
            seen[nm] = (pg.query_selector("#lcard.imp") is not None, pg.inner_text("#lcard .word"))
            if tag == "runda 1" and i == 0:
                # odświeżenie strony zakrywa kartę i wraca do ekranu przekazania tej samej osoby
                pg.reload(); pg.wait_for_selector("#lshowc")
                check("po odświeżeniu karta jest zakryta", nm in pg.inner_text("h1"))
                pg.click("#lshowc"); pg.wait_for_selector("#lcard")
            if seen[nm][0] and tag == "runda 1": shot(pg, "3_jeden_impostor")
            pg.click("#lhide")
        imps = [n for n, v in seen.items() if v[0]]
        crew = set(v[1] for n, v in seen.items() if not v[0])
        check(tag + ": dokładnie jeden impostor", len(imps) == 1)
        check(tag + ": pozostali mają to samo hasło", len(crew) == 1)
        pg.wait_for_selector("#lnext")
        first = pg.inner_text("h1").replace("Zaczyna: ", "").strip()
        od = [x.strip() for x in pg.eval_on_selector_all(".cl .ci > span:first-child", "e=>e.map(x=>x.textContent)")]
        s = names.index(first) if first in names else -1
        check(tag + ": kolejność od losowej osoby zgodnie z ruchem wskazówek zegara", s >= 0 and od == names[s:] + names[:s])
        if tag == "runda 1": shot(pg, "4_jeden_zaczyna")
        for k in range(len(names)): pg.click("#lnext")
        check(tag + ": po wszystkich wypowiedziach prośba o wskazanie", "Wskażcie razem" in pg.inner_text("body"))
        pg.click("#lrev"); pg.click("#qo-ok")
        pg.wait_for_selector("#lagain", timeout=5000)
        check(tag + ": odkrycie pokazuje impostora i hasło", imps[0] in pg.inner_text(".reveal") and list(crew)[0] in pg.inner_text(".msg"))
        if tag == "runda 1": shot(pg, "5_jeden_wynik")
        return first, list(crew)[0]

    try:
        f1, w1 = play_round("runda 1")
        pg.click("#lagain")
        f2, w2 = play_round("runda 2")
        check("następna runda ma inne hasło", w1 != w2)
        pg.click("#lset"); pg.wait_for_selector("#lnm")
        check("powrót do listy graczy zachowuje imiona", pg.locator("#llist .ci").count() == 5)
    except Exception as e:
        shot(pg, "blad"); check("przebieg bez wyjątku: " + str(e)[:200], False)
    # karty: domyślnie Smart, ryby tylko przy Galerii wybranej w nowy/ (styl z nowej strony głównej ma pierwszeństwo); obie odkryte karty mają to samo tło i ten sam układ
    JS = """(()=>{const a=document.querySelector('#lcard'),b=getComputedStyle(a),t=getComputedStyle(a,'::after'),i=getComputedStyle(a.querySelector('.in')),w=getComputedStyle(a.querySelector('.word'));
      return{obraz:b.backgroundImage+t.backgroundImage,wsp:[b.boxShadow,b.backgroundColor,b.paddingTop,b.paddingBottom,b.width,t.height,i.backgroundColor,w.color].join('|')}})()"""
    for styl, klucze, imp_ob, has_ob in [("Smart", "", "tlum-impostor", "tlum-haslo"), ("Galeria", "localStorage.setItem('quoz_nowy_sk','galeria')", "przebrany", "lawica")]:
        try:
            c2 = br.new_context(viewport={"width": 390, "height": 800}, has_touch=True, device_scale_factor=2)
            c2.route(re.compile(r"^https?://(?!localhost|127\.0\.0\.1)"), lambda r: r.abort())
            if klucze: c2.add_init_script(klucze)
            g = c2.new_page(); zle = []
            g.on("response", lambda r: zle.append(r.url) if r.status >= 400 and ("/karty/" in r.url or "/vendor/" in r.url) else None)
            g.goto(B + "/impo/#host"); g.fill("#apin", "1213"); g.click("#ago"); g.wait_for_selector("#one"); g.click("#one"); g.wait_for_selector("#lnm")
            for nm in names: g.fill("#lnm", nm); g.press("#lnm", "Enter")
            g.click("#lgo"); st = {}
            for i in range(5):
                g.wait_for_selector("#lshowc")
                if i == 0: g.wait_for_timeout(400); shot(g, "6_" + styl + "_zakryta")
                g.click("#lshowc"); g.wait_for_selector("#lcard"); g.wait_for_timeout(400); k = "imp" if g.query_selector("#lcard.imp") else "haslo"
                st[k] = g.evaluate(JS); shot(g, "7_" + styl + "_" + k)
                check(styl + ": karta mieści się na szerokość (" + str(i + 1) + ")", g.evaluate("document.documentElement.scrollWidth<=innerWidth"))
                g.click("#lhide")
            check(styl + ": każda rola ma swój rysunek", has_ob in st["haslo"]["obraz"] and imp_ob in st["imp"]["obraz"])
            check(styl + ": rola nie zmienia barw ani układu karty", st["haslo"]["wsp"] == st["imp"]["wsp"])
            check(styl + ": rysunki i kroje kart się wczytują", not zle)
            if klucze:
                g.evaluate("localStorage.setItem('quoz_styl','s')"); g.reload()
                check("styl z nowej strony głównej ma pierwszeństwo przed Galerią", g.evaluate("document.documentElement.getAttribute('data-karty')") == "smart")
            c2.close()
        except Exception as e:
            check("karty " + styl + " bez wyjątku: " + str(e)[:200], False)
    br.close()

bad = [n for n, ok in results if not ok]
print("\n%d/%d OK" % (len(results) - len(bad), len(results)))
sys.exit(1 if bad else 0)
