# Quizy bliskich w przeglądarce (serwer Supabase: bash tests/supabase/uruchom.sh qquiz): właściciel zakłada quiz w zakładce
# „Bliscy”, osoba loguje się linkiem i PIN-em na innym urządzeniu, prowadzi grę równocześnie z grą właściciela; menu QUOZ.
# Użycie: python3 tests/e2e_quiz_bliscy.py [http://localhost:8796] [katalog na zrzuty]
import json, re, sys, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright
B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8796"
SH = sys.argv[2] if len(sys.argv) > 2 else ""
def api(p): return json.loads(urllib.request.urlopen(B + p).read())
bad = 0
def ok(n, c, x=""):
    global bad
    print(("OK   " if c else "BŁĄD ") + n + ("" if c else " " + str(x)[:300])); bad += 0 if c else 1
api("/__reset"); api("/__set?" + urllib.parse.urlencode({"label": "Tryb gry", "value": "Na żywo"}))
with sync_playwright() as p:
    br = p.chromium.launch(); errs = []
    def dev(w=390, h=844):
        c = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if SH else 1)
        c.route(re.compile(r"^https?://(?!localhost|127\.0\.0\.1)"), lambda r: r.abort())
        pg = c.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("dialog", lambda d: d.accept()); return pg
    def shot(pg, n, full=False):
        if SH: pg.wait_for_timeout(300); pg.screenshot(path=f"{SH}/{n}.png", full_page=full)
    def login(pg, url, pin): pg.goto(url); pg.fill("#apin", pin); pg.click("#ago"); pg.wait_for_selector(".atabs")
    m = dev(1200, 900); login(m, B + "/v2/#admin", "1213")
    m.click('[data-t="b"]'); m.wait_for_selector("#bladd")
    m.fill("#bln", "Ania"); m.locator('[data-bk="n"]').first.check(); shot(m, "bliscy-nowy")
    m.click("#bladd"); m.wait_for_selector("#bltx")
    t = m.input_value("#bltx"); url = re.search(r"http\S+", t).group(0); pin = re.search(r"PIN: (\d{8})", t).group(1); kod = re.search(r"q=(\w{5})", url).group(1)
    ok("zaproszenie z linkiem i PIN-em", url == f"{B}/v2/?q={kod}#admin", url); shot(m, "bliscy-zaproszenie", True)
    m.click("#blok"); ok("po „Gotowe” PIN znika", m.locator("#bltx").count() == 0 and pin not in m.content())

    # Ania na telefonie
    a = dev(); login(a, url, pin); a.click('[data-t="run"]'); a.wait_for_selector("[data-rc]"); shot(a, "ania-prowadzenie")
    ok("panel Ani bez zakładek właściciela", a.locator('[data-t="b"]').count() == 0 and a.locator('[data-t="r"]').count() == 0)
    ok("PIN zapisany osobno", a.evaluate("[localStorage.getItem('pin'),localStorage.getItem('qz_%s_pin')]" % kod) == [None, pin])
    a.click('[data-t="set"]'); ok("ustawienia bez motywu świątecznego i Grand Prix", a.locator("#xmas").count() == 0 and "grand prix" not in a.inner_text("body").lower())
    a.click('[data-t="w"]'); a.wait_for_selector("#wyre"); ok("wyniki bez wzmianki o arkuszu", "arkusz" not in a.inner_text("body").lower())
    a.evaluate("QNav.open()"); h = a.eval_on_selector_all(".qn-pane [data-go]", "a=>a.map(x=>x.dataset.go)"); shot(a, "ania-menu")
    ok("menu Ani: panele tylko Quizu i głosowań", "v2/#admin" in h and "matura/" in h and not any(x in h for x in ("matura/#admin", "test/#host", "impo/#host")), h)
    a.click('.qn-pane [data-go="v2/#admin/glosowanie"]'); a.wait_for_selector(".atabs"); ok("menu zostaje w quizie Ani", f"q={kod}" in a.url, a.url)
    a.goto(B + "/index.html"); a.wait_for_selector(".qn-fab", state="attached")
    vis = a.eval_on_selector_all(".links a", "a=>a.filter(x=>x.offsetParent).map(x=>x.href)")
    ok("strona główna: odnośniki tylko do panelu Ani", vis and all(f"q={kod}" in x for x in vis), vis)
    a.evaluate("QNav.open()"); a.click('.qn-pane [data-go="v2/#admin"]'); a.wait_for_selector(".atabs"); ok("powrót ze strony głównej do panelu Ani", f"q={kod}" in a.url)

    # ekrany sali i gracze obu quizów
    tv = a.context.new_page(); tv.set_viewport_size({"width": 1280, "height": 720}); tv.goto(f"{B}/v2/?q={kod}#tv"); tv.wait_for_selector(".qr img, .qr canvas", state="attached")
    ok("ekran Ani podaje adres jej quizu", f"q={kod}" in tv.inner_text("body") or f"q={kod}" in (tv.get_attribute(".qr", "title") or ""), tv.inner_text("body")); shot(tv, "ania-ekran-lobby")
    mt = m.context.new_page(); mt.goto(B + "/v2/#tv"); mt.wait_for_timeout(500)
    g1, g2 = dev(), dev()
    g1.goto(f"{B}/v2/?q={kod}"); g1.fill("#nm", "Ola"); g1.click("#go"); g2.goto(B + "/v2/"); g2.fill("#nm", "Jan"); g2.click("#go")
    tv.wait_for_selector("text=Ola"); mt.wait_for_selector("text=Jan"); ok("gracze trafiają na właściwe ekrany", "Jan" not in tv.inner_text("body") and "Ola" not in mt.inner_text("body"))
    a.click('[data-t="run"]'); a.click(".pmain"); g1.wait_for_selector(".tiles, .btns"); shot(g1, "gracz-ani")
    g2.wait_for_timeout(1800); ok("start u Ani nie rusza gry właściciela", g2.locator(".tiles, .btns").count() == 0)
    m.click('[data-t="run"]'); m.click(".pmain"); g2.wait_for_selector(".tiles, .btns"); ok("obie gry trwają naraz", g1.locator(".tiles, .btns").count() > 0)
    m.click('[data-t="b"]'); m.click("#arf"); m.reload(); m.wait_for_selector(".bl"); ok("właściciel widzi trwającą grę Ani", "trwa gra" in m.inner_text(".bl")); shot(m, "bliscy-lista")
    n = dev(); login(n, B + "/v2/#admin/bliscy", "1213"); n.wait_for_selector(".bl"); shot(n, "bliscy-telefon", True)
    ok("telefon: bez przewijania w bok", n.evaluate("document.documentElement.scrollWidth<=innerWidth"))

    # głosowanie z kodem, dokładanie pytań, wyłączenie, usunięcie
    g2.goto(f"{B}/v2/?glosowanie&q={kod}"); g2.wait_for_timeout(800); ok("link głosowania z kodem działa", "Tego quizu nie ma" not in g2.inner_text("body"))
    m.click('[data-ba="dod"]'); m.locator('[data-bk="k"]').last.check(); m.click('[data-ba="kop"]'); m.wait_for_selector('[data-ba="dod"]')
    m.click('[data-ba="stan"]'); m.click("#qo-ok"); m.wait_for_selector("text=wyłączony"); g1.wait_for_selector("text=Tego quizu nie ma"); ok("po wyłączeniu gracz widzi komunikat", True); shot(g1, "wylaczony")
    m.click('[data-ba="usun"]'); m.click("#qo-ok"); m.wait_for_selector("text=Nie ma jeszcze żadnego"); ok("usunięcie quizu", True)
    a.goto(B + "/index.html"); a.evaluate("QNav.open()"); a.click("#qn-out"); a.wait_for_timeout(600); ok("wylogowanie usuwa PIN Ani", a.evaluate("localStorage.getItem('qz_%s_pin')" % kod) is None)
    ok("brak błędów JavaScript", not errs, errs); br.close()
api("/__reset")
print("Quizy bliskich (przeglądarka): " + ("wszystkie testy zaliczone" if not bad else f"{bad} błędów")); sys.exit(1 if bad else 0)
