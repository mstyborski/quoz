# Test historii głosowań i opinii (#historia) na mocku quizu:
#   node tests/server.js 8787
#   XLSXJS=<ścieżka do xlsx.full.min.js> python3 tests/e2e_hist.py [http://localhost:8787] [katalog_na_zrzuty]
# Sprawdza: zapis spisu tematów przy starcie sesji, rozkłady głosów, porównanie tego samego tematu w dwóch sesjach,
# opinie z wyszukiwaniem, zmianę nazwy sesji, eksport do arkusza Google (mock) i do pliku XLSX.
import json, os, re, sys, time, urllib.request
from playwright.sync_api import sync_playwright

B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8787"
SHOTS = sys.argv[2] if len(sys.argv) > 2 else ""
XLSXJS = os.environ.get("XLSXJS", "")
def api(p): return json.loads(urllib.request.urlopen(B + p).read())
def post(o): return json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps(o).encode(), headers={"Content-Type": "text/plain"})).read())
results = []
def check(name, cond):
    results.append((name, bool(cond))); print(("OK  " if cond else "BŁĄD") + " " + name)
def shot(pg, name):
    if SHOTS: os.makedirs(SHOTS, exist_ok=True); pg.screenshot(path=os.path.join(SHOTS, name + ".png"), full_page=True)

api("/__reset")
adm = lambda o: post(dict(o, type="admin", pin="1213"))
adm({"op": "psave", "v": ["Zajęcia", "Głosowanie", "Tempo wykładu", "Za szybko", "W sam raz", "Za wolno", "", "", "", "TAK"]})
adm({"op": "psave", "v": ["Zajęcia", "Opinia", "Co było najtrudniejsze?", "", "", "", "", "", "", "TAK"]})
host = lambda cmd: post({"type": "host", "cmd": cmd, "pin": "1213"})
def session(votes, opinions):
    host("pstart"); st = api("/exec?action=pstate&full=1")
    for k, ch in enumerate(votes): post({"type": "pvote", "sid": st["sid"], "i": 0, "tok": "t%d" % k, "choice": ch})
    host("pnext")
    for k, tx in enumerate(opinions): post({"type": "popin", "sid": st["sid"], "i": 1, "tok": "t%d" % k, "text": tx, "cid": "c%s%d" % (st["sid"], k)})
    host("pend"); return st["sid"]
s1 = session([0, 0, 0, 1], ["Metoda zmiennej stałej", "Macierz Jordana"])
time.sleep(0.02)
s2 = session([1, 1, 1, 2, 0], ["Portrety fazowe", "Stabilność punktów równowagi", "Nic"])
h = api("/__sheet?n=Historia%20g%C5%82osowa%C5%84")
check("spis tematów zapisany przy starcie obu sesji", len(h) == 5 and h[1][0] == s1 and h[3][0] == s2 and h[1][6] == "Tempo wykładu" and h[1][7] == "Za szybko | W sam raz | Za wolno")
d = adm({"op": "phist"})
check("API: dwie sesje, najnowsza pierwsza, rozkład głosów", d["ok"] and len(d["sessions"]) == 2 and d["sessions"][0]["sid"] == s2 and d["sessions"][0]["topics"][0]["counts"] == [1, 3, 1] and d["sessions"][1]["topics"][0]["counts"] == [3, 1, 0])

# szablon „Bilet wyjścia”: dodanie, ustawienie jako aktywny zestaw, sesja i średnia w historii
r = adm({"op": "pticket", "activate": True})
tk = [t for t in r.get("topics", []) if t["v"][0] == "Bilet wyjścia"]
zs = [o for o in r.get("settings", []) if o.get("label") == "Zestaw głosowań i opinii"]
check("bilet wyjścia: 3 tematy i aktywny zestaw", r["ok"] and len(tk) == 3 and zs and zs[0]["value"] == "Bilet wyjścia")
r2 = adm({"op": "pticket", "activate": True})
check("bilet wyjścia: ponowne kliknięcie nie dubluje tematów", len([t for t in r2["topics"] if t["v"][0] == "Bilet wyjścia"]) == 3)
host("pstart"); st = api("/exec?action=pstate&full=1")
check("sesja biletu obejmuje tylko jego 3 tematy", st["n"] == 3)
for k, ch in enumerate([4, 3, 1]): post({"type": "pvote", "sid": st["sid"], "i": 0, "tok": "b%d" % k, "choice": ch})
host("pend")

with sync_playwright() as p:
    br = p.chromium.launch(); errs = []
    ctx = br.new_context(viewport={"width": 1366, "height": 900}, accept_downloads=True)
    def route(r):
        if XLSXJS and "xlsx" in r.request.url: r.fulfill(path=XLSXJS, content_type="text/javascript")
        else: r.abort()
    ctx.route(re.compile(r"^https?://(?!localhost|127\.0\.0\.1)"), route)
    ctx.add_init_script("localStorage.setItem('pin','1213')")
    pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("dialog", lambda dl: dl.accept("RR2 – wykład 7") if dl.type == "prompt" else dl.accept())
    pg.goto(B + "/v2/#historia"); pg.wait_for_selector(".hs")
    check("lista sesji: 3", pg.locator(".hs").count() == 3)
    check("średnia dla skali 1–5 (5+4+2)/3 = 3,7", "średnia: 3,7" in pg.inner_text("body"))
    pg.click(".hs >> nth=1"); time.sleep(0.3)
    body = pg.inner_text("body")
    check("rozkład: liczba i procent (3, 60%)", "Tempo wykładu" in body and "3 (60%)" in body and "głosujących: 5" in body)
    check("porównanie z inną sesją (75% / 25% / 0%)", "Ten sam temat w innych sesjach" in body and "75% / 25% / 0%" in body)
    check("opinie widoczne", "Portrety fazowe" in body and "Opinie: 3" in body)
    pg.fill("#hq", "punkt"); time.sleep(0.6)
    check("wyszukiwanie w opiniach", "Stabilność punktów" in pg.inner_text(".hops") and "Portrety" not in pg.inner_text(".hops"))
    shot(pg, "historia")
    pg.click("#hren"); pg.wait_for_selector("text=RR2 – wykład 7")
    check("zmiana nazwy sesji zapisana w arkuszu", all(r[2] == "RR2 – wykład 7" for r in api("/__sheet?n=Historia%20g%C5%82osowa%C5%84")[3:5]))
    pg.click(".hs >> nth=2"); time.sleep(0.3)
    check("przełączenie na starszą sesję", "Macierz Jordana" in pg.inner_text("body"))
    if os.environ.get("QQ_DENO"):   # serwer na Supabase nie tworzy arkuszy Google: zostaje eksport XLSX
        check("bez przycisków eksportu do arkusza Google", pg.locator("#gone").count() == 0 and pg.locator("#gall").count() == 0)
    else:
        pg.click("#gone"); pg.wait_for_selector("#hov")
        cr = api("/__created")
        dane = cr[-1]["sheets"]["Dane"] if cr else []
        check("eksport do arkusza Google: Dane w układzie długim, Opinie", len(cr) == 1 and len(dane) == 4 and dane[1][5] == "Za szybko" and dane[1][6] == 3 and dane[1][7] == 75 and len(cr[-1]["sheets"]["Opinie"]) == 3 and "Wykresy" in cr[-1]["sheets"])
        check("okno z linkami Otwórz / Pobierz XLSX", "export?format=xlsx" in pg.inner_html("#hov"))
        pg.click("#hcl")
    if XLSXJS:
        with pg.expect_download() as dl: pg.click("#xall")
        f = dl.value; path = "/tmp/hist_test.xlsx"; f.save_as(path)
        check("plik XLSX pobrany (wszystkie sesje)", f.suggested_filename.endswith(".xlsx") and os.path.getsize(path) > 3000)
        try:
            import openpyxl
            wb = openpyxl.load_workbook(path); ws = wb["Głosowania"]
            check("XLSX: arkusze i wiersze danych", wb.sheetnames[:2] == ["Głosowania", "Opinie"] and ws.max_row == 15 and wb["Opinie"].max_row == 6)
        except ImportError: pass
    check("brak błędów JS", not errs)
    if errs: print(errs)
    br.close()
bad = [n for n, ok in results if not ok]
print("\n%d/%d OK" % (len(results) - len(bad), len(results)))
sys.exit(1 if bad else 0)
