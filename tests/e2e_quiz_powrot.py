# Wyzwanie: odświeżenie strony wraca do tego samego pytania z zachowanym wynikiem, a rozstrzygniętego pytania nie da się rozwiązać drugi raz.
# Użycie: python3 tests/e2e_quiz_powrot.py http://localhost:8796 [katalog_na_zrzuty]
import json, re, sys, urllib.request, urllib.parse
from playwright.sync_api import sync_playwright
B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8787"
SH = sys.argv[2] if len(sys.argv) > 2 else ""
U = B + "/v2/"
def api(p): return json.loads(urllib.request.urlopen(B + p).read())
def setv(l, v): api("/__set?" + urllib.parse.urlencode({"label": l, "value": v}))
results = []
def check(name, cond):
    results.append((name, bool(cond))); print(("OK  " if cond else "BŁĄD") + " " + name)
OPEN = "Odblokowane pytania (tryb dowolny)"
api("/__reset")
for k, v in [("Tryb gry", "Wyzwanie"), ("Tryb dowolny: otwarty od", "2026-01-01"), ("Tryb dowolny: otwarty do", ""), ("Zmiana odpowiedzi w czasie pytania", "Nie"),
             ("Liczba pytań w quizie", "3"), ("Czas na pytanie (s)", "20"), (OPEN, "Wszystkie")]: setv(k, v)
Q = api("/exec?action=questions")["questions"]
OKA = [q.get("c") for q in Q]
assert len(Q) == 3 and all(isinstance(c, int) for c in OKA), "dane testowe: trzy pytania z odpowiedziami do wyboru"

with sync_playwright() as p:
    br = p.chromium.launch(); errs = []
    def ctx():
        c = br.new_context(viewport={"width": 390, "height": 844})
        c.route(re.compile(r"^https?://(?!localhost|127\.0\.0\.1)"), lambda r: r.abort()); return c
    def page(c):
        g = c.new_page(); g.on("pageerror", lambda e: errs.append(str(e))); return g
    def start(g, n):
        g.goto(U); g.wait_for_selector("#nm"); g.fill("#nm", n); g.click("#go")
    def ans(g, k): g.wait_for_selector("button.tile"); g.click('button.tile[data-i="%d"]' % k); g.wait_for_selector("#nx")
    def reload(g): g.reload(); g.wait_for_selector("#tm, #nx, #nm, #fend")
    def sec(g): return int(re.search(r"\d+", g.inner_text("#tm")).group())
    def total(g): return int(re.search(r"razem (\d+) pkt", g.inner_text("body")).group(1))
    def state(g): return json.loads(g.evaluate("localStorage.getItem('fg')"))
    def rank(n):
        for _ in range(20):
            d = api("/exec?action=freerank&name=" + urllib.parse.quote(n))
            if d.get("me"): return d
            g.wait_for_timeout(200)
        return d

    # 1. odświeżenie w trakcie pytania: to samo pytanie, zegar biegnie dalej
    c = ctx(); g = page(c); start(g, "Ola"); g.wait_for_selector("button.tile")
    g.wait_for_timeout(2500); reload(g)
    b = g.inner_text("body").lower()
    check("odświeżenie w trakcie pytania: to samo pytanie", "pytanie 1 z 3" in b and Q[0]["q"].lower()[:25] in b and g.locator("#nm").count() == 0)
    check("zegar nie zaczyna od nowa", sec(g) <= 18)
    # 2. po odpowiedzi: ten sam ekran i wynik, bez ponownego odpowiadania
    ans(g, OKA[0]); t1 = total(g); txt = g.inner_text(".wrap")
    reload(g); reload(g)
    check("po odpowiedzi: wynik bez zmian po dwóch odświeżeniach", t1 > 0 and total(g) == t1 and state(g)["good"] == 1)
    check("po odpowiedzi: ten sam ekran, bez przycisków odpowiedzi", "Dobrze!" in g.inner_text("body") and txt in g.inner_text(".wrap") and g.locator("button.tile").count() == 0)
    check("po powrocie można zakończyć grę", g.locator("#fend").count() == 1)
    if SH: g.screenshot(path=SH + "/powrot-odpowiedz.png")
    # 3. druga karta z tym samym podejściem nie pozwala odpowiedzieć ponownie
    g.click("#nx"); g.wait_for_selector("button.tile")
    h = page(c); h.goto(U); h.wait_for_selector("button.tile")
    wrong = (OKA[1] + 1) % len(Q[1]["o"])
    ans(g, wrong); t2 = total(g)
    h.click('button.tile[data-i="%d"]' % OKA[1]); h.wait_for_selector("#nx")
    check("druga karta: pytanie już rozstrzygnięte", t2 == t1 and total(h) == t1 and "Tym razem nie" in h.inner_text("body") and state(h)["good"] == 1)
    # 4. druga karta zostaje na odpowiedzi, gra toczy się dalej w pierwszej
    g.click("#nx"); ans(g, OKA[2]); t3 = total(g); h.click("#nx"); h.wait_for_selector("text=Pytanie 3 z 3"); h.wait_for_selector("#nx")
    check("druga karta przechodzi tam, gdzie jest gra", total(h) == t3 and h.locator("button.tile").count() == 0)
    g.click("#nx"); g.wait_for_selector("text=Koniec quizu"); d = rank("Ola")
    check("wynik na serwerze zgodny z ekranem", d["me"]["pts"] == t3)
    h.click("#nx"); h.wait_for_selector("#nm")
    check("po końcu gry druga karta wraca na ekran początkowy", True)
    reload(g); check("po końcu gry odświeżenie otwiera ekran początkowy", g.locator("#nm").count() == 1)
    g.fill("#nm", "Ola"); g.click("#go"); g.wait_for_selector("button.tile")
    check("nowe podejście zaczyna od zera", state(g)["i"] == 0 and state(g)["pts"] == 0)
    c.close()

    # 5. czas minął, gdy strona była zamknięta
    setv("Czas na pytanie (s)", "5"); c = ctx(); g = page(c); start(g, "Piotr"); g.wait_for_selector("button.tile"); g.close()
    g = page(c); g.wait_for_timeout(5500); g.goto(U); g.wait_for_selector("#nx")
    check("czas minął przy zamkniętej stronie: pytanie bez punktów", "Czas minął" in g.inner_text("body") and total(g) == 0)
    c.close()

    # 6. zmiana odpowiedzi: zaznaczenie wraca, liczy się chwila wyboru
    setv("Czas na pytanie (s)", "20"); setv("Zmiana odpowiedzi w czasie pytania", "Tak")
    c = ctx(); g = page(c); start(g, "Rafał"); g.wait_for_selector("button.tile"); g.click('button.tile[data-i="%d"]' % OKA[0])
    st = state(g)["selT"]; g.wait_for_timeout(1500); reload(g)
    check("zaznaczona odpowiedź wraca", g.locator("button.tile.pick").get_attribute("data-i") == str(OKA[0]) and g.is_enabled("#ok"))
    g.click("#ok"); g.wait_for_selector("#nx")
    check("liczy się chwila wyboru sprzed odświeżenia", state(g)["selT"] == st and total(g) > 0)
    # 7. zakończenie przerwanej gry, gdy na tym samym telefonie chce zagrać ktoś inny
    t = total(g); reload(g); g.click("#fend"); check("zakończenie wymaga potwierdzenia", "%d pkt?" % t in g.inner_text("#fend"))
    g.click("#fend"); g.wait_for_selector("text=Koniec quizu")
    check("zakończona gra: częściowy wynik na serwerze", rank("Rafał")["me"]["pts"] == t)
    c.close(); setv("Zmiana odpowiedzi w czasie pytania", "Nie")

    # 8. przerwa między odblokowanymi pytaniami
    setv(OPEN, "1"); c = ctx(); g = page(c); start(g, "Sara"); ans(g, OKA[0]); t = total(g); g.click("#nx"); g.wait_for_selector("text=Masz %d pkt" % t); g.reload(); g.wait_for_selector("text=Masz %d pkt" % t)
    check("przerwa: po odświeżeniu czeka dalej z wynikiem", g.locator("button.tile").count() == 0)
    if SH: g.screenshot(path=SH + "/powrot-przerwa.png")
    setv(OPEN, "Wszystkie"); g.wait_for_selector("text=Pytanie 2 z 3", timeout=10000); ans(g, OKA[1])
    check("przerwa: po odblokowaniu kolejne pytanie i suma punktów", total(g) > t)
    # 9. nowy zestaw pytań unieważnia zapis
    setv("Liczba pytań w quizie", "2"); reload(g)
    check("inny zestaw pytań: ekran początkowy", g.locator("#nm").count() == 1)
    check("brak błędów JavaScript", not errs)
    if errs: print(errs)
    br.close()
bad = [n for n, ok in results if not ok]
print("\n%d/%d testów zaliczonych" % (len(results) - len(bad), len(results)))
sys.exit(1 if bad else 0)
