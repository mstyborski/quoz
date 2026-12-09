# Test głosowania jawnego: imię i nazwisko, lista głosujących na ekranie, zapis w arkuszu.
import json, re, sys, time, urllib.request, urllib.parse
from playwright.sync_api import sync_playwright
B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8787"
def api(p): return json.loads(urllib.request.urlopen(B + p).read())
def post(o):
    r = urllib.request.Request(B + "/exec", data=json.dumps(o).encode(), method="POST"); return json.loads(urllib.request.urlopen(r).read())
results = []
def check(name, cond):
    results.append((name, bool(cond))); print(("OK  " if cond else "BŁĄD") + " " + name)
EXT = re.compile(r"^https?://(?!localhost|127\.0\.0\.1)")
api("/__reset"); api("/__set?" + urllib.parse.urlencode({"label": "Tryb gry", "value": "Głosowanie i opinie"}))
with sync_playwright() as p:
    brs, errs = [], []
    def page(w, h):
        br = p.chromium.launch(); brs.append(br); ctx = br.new_context(viewport={"width": w, "height": h}); ctx.route(EXT, lambda r: r.abort())
        pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("dialog", lambda d: d.accept()); return pg
    ad = page(1280, 900); ad.goto(B + "/v2/#admin"); ad.fill("#apin", "1213"); ad.click("#ago"); ad.wait_for_selector(".atab"); ad.click(".atab[data-t=set]"); ad.wait_for_selector(".agrid")
    ad.click(".atab[data-t=p]"); ad.click("#pnew"); ad.fill("#p0", "Walne"); ad.click('input[name=pk][value="Głosowanie jawne"]', force=True)
    check("panel: domyślne opcje Za / Przeciw / Wstrzymuję się", ad.input_value("#p3") == "Za" and ad.input_value("#p5") == "Wstrzymuję się")
    ad.fill("#p2", "Przyjęcie sprawozdania zarządu"); ad.click("#psave"); ad.wait_for_selector("text=Temat dodany"); ad.wait_for_selector(".amodal", state="detached")
    check("panel: rodzaj „Głosowanie jawne” w arkuszu", api("/__sheet?n=Ankiety")[1][1] == "Głosowanie jawne")
    tv = page(1280, 800); tv.goto(B + "/v2/#tv"); tv.wait_for_selector("text=Dołącz do głosowania")
    a = page(390, 800); b = page(390, 800)
    for pg in (a, b): pg.goto(B + "/v2/"); pg.wait_for_selector("text=Połączono")
    post({"type": "host", "cmd": "pstart", "pin": "1213"})
    a.wait_for_selector("#pwho")
    check("telefon: prośba o imię i nazwisko przed głosem jawnym", "głosowanie jawne" in a.inner_text("body"))
    a.fill("#pwho", "Jan"); a.click("#pwgo"); time.sleep(0.3)
    check("samo imię odrzucone (wymagane imię i nazwisko)", a.locator("#pwho").count() == 1)
    a.fill("#pwho", "Jan Kowalski"); a.click("#pwgo"); a.wait_for_selector("button.tile")
    b.fill("#pwho", "Anna Nowak"); b.press("#pwho", "Enter"); b.wait_for_selector("button.tile")
    a.click('button.tile[data-i="0"]'); b.click('button.tile[data-i="2"]')
    sid = api("/exec?action=pstate")["sid"]
    check("serwer odrzuca głos jawny bez nazwiska", post({"type": "pvote", "sid": sid, "i": 0, "choice": 1, "tok": "anon"}).get("who") == 1)
    time.sleep(3)
    body = tv.inner_text("body")
    check("TV: nazwiska pod opcjami", "Jan Kowalski" in body and "Anna Nowak" in body and "głosowanie jawne" in body.lower())
    check("telefon: głosujesz jako …", "głosujesz jako Jan Kowalski" in a.inner_text("body"))
    rows = [r for r in api("/__sheet?n=Odpowiedzi%20ankiet")[1:] if r[4] == "G"]
    check("arkusz: nazwisko w kolumnie I", sorted(r[8] for r in rows) == ["Anna Nowak", "Jan Kowalski"])
    tv.screenshot(path="/tmp/open_tv.png")
    check("brak błędów JavaScript", not errs)
    if errs: print(errs)
    for br in brs: br.close()
bad = [n for n, ok in results if not ok]
print("\n%d/%d testów zaliczonych" % (len(results) - len(bad), len(results)))
sys.exit(1 if bad else 0)
