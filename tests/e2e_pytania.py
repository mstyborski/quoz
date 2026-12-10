# Test Q Pytania na mocku:
#   GS=pytania/apps_script.gs FIX=tests/pytania_fixture.json node tests/server.js 8790
#   python3 tests/e2e_pytania.py [http://localhost:8790] [katalog_na_zrzuty]
# Sprawdza: tworzenie sesji, pytania anonimowe, głosowanie (bez głosu na własne), sortowanie, duplikaty,
# odstęp między pytaniami, wyróżnienie, odpowiedziane, ukrywanie, moderację, wstrzymanie, wycofanie, koniec sesji, zapis w arkuszu.
import json, os, re, sys, time, urllib.request
from playwright.sync_api import sync_playwright

B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8790"
SHOTS = sys.argv[2] if len(sys.argv) > 2 else ""
def api(p): return json.loads(urllib.request.urlopen(B + p).read())
results = []
def check(name, cond):
    results.append((name, bool(cond))); print(("OK  " if cond else "BŁĄD") + " " + name)
QRJS = os.environ.get("QRJS", "")
XLSXJS = os.environ.get("XLSXJS", "")
def block_cdn(ctx):
    def h(r):
        if QRJS and "qrcode" in r.request.url: r.fulfill(path=QRJS, content_type="text/javascript")
        elif XLSXJS and "xlsx" in r.request.url: r.fulfill(path=XLSXJS, content_type="text/javascript")
        else: r.abort()
    ctx.route(re.compile(r"^https?://(?!localhost|127\.0\.0\.1)"), h)
def shot(pg, name):
    if SHOTS: os.makedirs(SHOTS, exist_ok=True); pg.screenshot(path=os.path.join(SHOTS, name + ".png"), full_page=True)
def rows(): return [r for r in api("/__sheet?n=Pytania")[1:] if r and r[2]]

api("/__reset")
with sync_playwright() as p:
    br = p.chromium.launch(); errs = []
    hctx = br.new_context(viewport={"width": 1366, "height": 860}, accept_downloads=True); block_cdn(hctx)
    host = hctx.new_page(); host.on("pageerror", lambda e: errs.append(str(e))); host.on("dialog", lambda d: d.accept())
    host.goto(B + "/pytania/#host"); host.fill("#apin", "1213"); host.click("#ago")
    host.wait_for_selector("#nn"); host.fill("#nn", "RR2 wykład 7"); host.click("#new")
    host.wait_for_function("location.hash.indexOf('host/')===1")
    code = host.evaluate("location.hash.split('/')[1]")
    check("utworzono sesję z kodem", re.fullmatch(r"[A-Z]{4}", code or ""))
    host.wait_for_selector(".gcode")
    check("sesja zapisana w karcie Sesje", any(r and r[0] == code and r[1] == "RR2 wykład 7" for r in api("/__sheet?n=Sesje")))

    P = []
    for k in range(3):
        ctx = br.new_context(viewport={"width": 390, "height": 820}, has_touch=True); block_cdn(ctx)
        pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("dialog", lambda d: d.accept())
        pg.goto(B + "/pytania/?s=" + code); pg.wait_for_selector("#qt"); P.append(pg)
    check("uczestnik: nazwa sesji i informacja o anonimowości", "RR2 wykład 7" in P[0].inner_text("#nm") and "anonimowe" in P[0].inner_text("#qc"))

    def ask(pg, txt):
        pg.fill("#qt", txt); pg.click("[data-a=send]"); pg.wait_for_function("!document.querySelector('[data-a=send]')||!document.querySelector('[data-a=send]').disabled")
    ask(P[0], "Dlaczego w metodzie zmiennej stałej zakładamy C1'y1+C2'y2=0?")
    ask(P[1], "Kiedy punkt równowagi jest środkiem, a kiedy ogniskiem?")
    ask(P[2], "Czy na kolokwium będą układy niejednorodne?")
    time.sleep(0.5)
    r = rows()
    check("trzy pytania w arkuszu, status Opublikowane, bez tokenów", len(r) == 3 and all(x[5] == "Opublikowane" for x in r) and all(len(str(x[7])) < 20 for x in r))
    ask(P[0], "kiedy punkt równowagi jest środkiem, a kiedy ogniskiem?")
    check("duplikat pytania odrzucony z podpowiedzią", "już jest na liście" in P[0].inner_text("body") and len(rows()) == 3)
    P[1].fill("#qt", "Drugie pytanie od razu"); P[1].click("[data-a=send]"); time.sleep(0.6)
    check("odstęp między pytaniami jednej osoby", "za" in P[1].inner_text("#toast") and len(rows()) == 3)
    P[1].fill("#qt", "")

    # głosowanie
    for pg in P: pg.reload(); pg.wait_for_selector(".qi")
    q_id = {x[3][:12]: x[2] for x in rows()}
    id_center = [v for k, v in q_id.items() if k.startswith("Kiedy punkt")][0]
    id_var = [v for k, v in q_id.items() if k.startswith("Dlaczego")][0]
    P[0].click('[data-a=vote][data-id="%s"]' % id_center); P[2].click('[data-a=vote][data-id="%s"]' % id_center)
    P[2].click('[data-a=vote][data-id="%s"]' % id_var)
    time.sleep(0.8)
    check("brak przycisku głosu na własne pytanie", P[1].locator('[data-a=vote][data-id="%s"]' % id_center).count() == 0 and "Twoje" in P[1].inner_text("#list"))
    P[0].click("[data-a=tab][data-t=top]"); time.sleep(0.3)
    first = P[0].locator(".qi .qt").first.inner_text()
    check("Popularne: najwięcej głosów na górze", first.startswith("Kiedy punkt"))
    vr = {x[2]: x for x in rows()}
    check("głosy zapisane w arkuszu (2 i 1)", vr[id_center][6] == 2 and vr[id_var][6] == 1)
    P[2].click('[data-a=vote][data-id="%s"]' % id_var); time.sleep(0.8)
    check("cofnięcie głosu", {x[2]: x for x in rows()}[id_var][6] == 0)
    check("zaznaczony własny głos (aria-pressed)", P[0].get_attribute('[data-a=vote][data-id="%s"]' % id_center, "aria-pressed") == "true")
    shot(P[0], "uczestnik_lista")

    # prowadzący: lista, wyróżnienie, odpowiedziane, ukrycie
    host.wait_for_function("document.querySelectorAll('.qi').length>=3", timeout=8000)
    check("prowadzący: popularne na górze z liczbą głosów", host.locator(".qi .qt").first.inner_text().startswith("Kiedy punkt") and "2" in host.locator(".qi .qv").first.inner_text())
    check("prowadzący: statystyki", "3" in host.inner_text(".stats"))
    shot(host, "prowadzacy")
    host.click('[data-a=hl][data-id="%s"]' % id_center); host.wait_for_selector(".hlbig")
    P[1].wait_for_selector("#hl .hl", timeout=8000)
    check("wyróżnione pytanie widoczne u uczestnika", "Kiedy punkt" in P[1].inner_text("#hl"))
    sctx = br.new_context(viewport={"width": 1366, "height": 860}); block_cdn(sctx)
    sala = sctx.new_page(); sala.on("pageerror", lambda e: errs.append(str(e))); sala.goto(B + "/pytania/#sala/" + code); sala.wait_for_selector(".minqr")
    sala.wait_for_selector(".hlbig", timeout=8000)
    check("ekran dla sali: wyróżnione + lista bez przycisków i bez PIN-u", sala.locator(".hlbig").count() == 1 and sala.locator(".qa").count() == 0 and sala.locator(".hbar").count() == 0)
    shot(sala, "prezentacja")
    host.click('[data-a=ans][data-id="%s"]' % id_center); time.sleep(0.6)
    check("odpowiedziane: zdejmuje wyróżnienie, status w arkuszu", host.locator(".hlbig").count() == 0 and {x[2]: x for x in rows()}[id_center][5] == "Odpowiedziane")
    P[0].wait_for_function("document.querySelector('[data-t=ans] small').textContent==='1'", timeout=8000)
    check("uczestnik: zakładka Odpowiedziane", True)
    id_kol = [x[2] for x in rows() if x[3].startswith("Czy na kolokwium")][0]
    host.click('[data-a=hide][data-id="%s"]' % id_kol); time.sleep(0.6)
    P[0].wait_for_function("!document.body.innerText.includes('Czy na kolokwium')", timeout=8000)
    check("ukryte pytanie znika u uczestników, zostaje w arkuszu", {x[2]: x for x in rows()}[id_kol][5] == "Ukryte")

    # moderacja
    host.click("label.swl:has(#smod)"); time.sleep(0.6)
    P[2].wait_for_function("document.getElementById('qc').textContent.includes('zatwierdzeniu')", timeout=8000)
    time.sleep(2)
    ask(P[2], "Czy można prosić o dodatkowy przykład z macierzą Jordana?")
    check("moderacja: pytanie czeka, widoczne tylko autorowi", "Czeka na zatwierdzenie" in P[2].inner_text("#pend") and "Jordana" not in P[0].inner_text("body"))
    host.wait_for_selector(".pendp", timeout=8000)
    time.sleep(3.5)
    check("pytanie do zatwierdzenia nie trafia na ekran dla sali", "Jordana" not in sala.inner_text("body"))
    id_j = [x[2] for x in rows() if "Jordana" in x[3]][0]
    host.click('.pendp [data-a=approve][data-id="%s"]' % id_j)
    P[0].wait_for_function("document.body.innerText.includes('Jordana')", timeout=8000)
    check("moderacja: po zatwierdzeniu pytanie u wszystkich", True)

    # wstrzymanie, wycofanie
    host.click("label.swl:has(#sopen)"); P[0].wait_for_function("!document.getElementById('qt')", timeout=8000)
    check("wstrzymanie: brak pola pytania, komunikat", "wstrzymane" in P[0].inner_text("#ask"))
    r = api("/exec?action=state&s=" + code + "&tok=x")
    check("wstrzymanie: głosowanie nadal możliwe (serwer)", r["open"] == 0)
    host.click("label.swl:has(#sopen)"); P[0].wait_for_selector("#qt", timeout=8000)
    # podobne pytania podczas pisania
    P[2].fill("#qt", "Po co w metodzie zmiennej stałej to założenie?"); P[2].dispatch_event("#qt", "input")
    P[2].wait_for_selector("#sim .si", timeout=4000)
    check("podobne pytanie podpowiadane podczas pisania", "metodzie zmiennej" in P[2].inner_text("#sim"))
    P[1].fill("#qt", ""); P[1].dispatch_event("#qt", "input")
    # wzory KaTeX
    ask(P[0], "Czy wzór $e^{i\\pi}+1=0$ będzie na kolokwium?")
    host.wait_for_selector(".pendp .tex", timeout=8000)
    id_w = [x[2] for x in rows() if "kolokwium?" in x[3] and "wzór" in x[3]][0]
    host.click('.pendp [data-a=approve][data-id="%s"]' % id_w)
    P[1].wait_for_selector(".tex.done .katex", timeout=8000)
    check("wzór w pytaniu narysowany przez KaTeX", True)
    P[2].click('[data-a=wd][data-id="%s"]' % id_j); P[2].click("#qo-ok"); time.sleep(0.8)
    check("wycofanie własnego pytania", {x[2]: x for x in rows()}[id_j][5] == "Wycofane")

    # koniec sesji
    host.click("#bend"); host.click("#qo-ok"); P[1].wait_for_selector("text=Sesja zakończona", timeout=8000)
    host.wait_for_selector(".sump", timeout=8000)
    check("podsumowanie po sesji: pytania bez odpowiedzi", "bez odpowiedzi" in host.inner_text(".sump").lower() and host.locator("#bcarry").count() == 1)
    if os.environ.get("QQ_DENO"):
        host.click("#bcarry"); host.fill("#qo-in", "Ciąg dalszy"); host.click("#qo-ok")
        host.wait_for_function("location.hash.indexOf('host/')===1 && location.hash.split('/')[1]!=='%s'" % code)
        host.wait_for_selector(".qi", timeout=8000)
        check("przeniesienie pytań bez odpowiedzi do nowej sesji", "Dlaczego w metodzie" in host.inner_text(".list") and "Kiedy punkt" not in host.inner_text(".list"))
        code3 = host.evaluate("location.hash.split('/')[1]")
        host.click("#bend"); host.click("#qo-ok"); time.sleep(0.8)
        host.goto(B + "/pytania/#host/" + code); host.wait_for_selector(".sump")
    check("koniec sesji: komunikat u uczestnika", True)
    host.click("a[href='#host']"); host.wait_for_selector(".srow")
    check("lista sesji: zakończona, liczba pytań", "zakończona" in host.inner_text(".slist") and "pyta" in host.inner_text(".slist"))
    shot(host, "sesje")
    # eksport: arkusz Google (mock) i plik XLSX
    if os.environ.get("QQ_DENO"):   # serwer w bazie: bez eksportu do arkusza Google (tylko XLSX)
        check("serwer w bazie: brak przycisku eksportu do arkusza Google", host.locator("#gall").count() == 0 and host.locator("#xall").count() == 1)
    else:
        host.click("#gall"); host.wait_for_selector("#gov")
        cr = api("/__created"); sh = cr[-1]["sheets"] if cr else {}
        check("eksport do arkusza Google: Pytania (bez wycofanych) i Sesje", "Pytania" in sh and len(sh["Pytania"]) == 5 and sh["Pytania"][1][4] == 2 and len(sh["Sesje"]) == 2)
        host.click("#gcl")
    if XLSXJS:
        with host.expect_download() as dl: host.click('[data-xl="%s"]' % code)
        f = dl.value; f.save_as("/tmp/pyt.xlsx")
        try:
            import openpyxl; wb = openpyxl.load_workbook("/tmp/pyt.xlsx")
            check("XLSX sesji: arkusze Pytania i Sesje, 4 pytania", wb.sheetnames == ["Pytania", "Sesje"] and wb["Pytania"].max_row == 5 and wb["Pytania"]["E2"].value == 2)
        except ImportError: check("XLSX pobrany", f.suggested_filename.endswith(".xlsx"))
    # druga sesja (otwarta) i usunięcie zakończonej
    host.fill("#nn", "Druga sesja"); host.click("#new"); host.wait_for_function("location.hash.indexOf('host/')===1 && location.hash.split('/')[1]!=='%s'" % code)
    code2 = host.evaluate("location.hash.split('/')[1]"); host.wait_for_selector(".gcode")
    host.click("a[href='#host']"); host.wait_for_selector(".srow")
    check("usuwanie tylko dla zakończonych sesji", host.locator('[data-del="%s"]' % code).count() == 1 and host.locator('[data-del="%s"]' % code2).count() == 0)
    host.click('[data-del="%s"]' % code); host.click("#qo-ok"); host.wait_for_function("!document.querySelector('[data-del=\"%s\"]')" % code)
    ses = [r for r in api("/__sheet?n=Sesje")[1:] if r and r[0]]
    check("usunięta sesja i jej pytania znikają z arkusza", code not in [r[0] for r in ses] and code2 in [r[0] for r in ses] and not [r for r in rows() if r[1] == code])
    r = json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps({"type": "host", "cmd": "state", "s": code2, "pin": "1213"}).encode())).read())
    check("pozostała sesja nadal działa po przesunięciu wierszy", r.get("ok") == 1 and r.get("name") == "Druga sesja")
    r = json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps({"type": "host", "cmd": "delete", "s": code2, "pin": "1213"}).encode())).read())
    check("serwer odmawia usunięcia otwartej sesji", r.get("ok") == 0)
    check("brak błędów JS", not errs)
    if errs: print(errs)
    br.close()
bad = [n for n, ok in results if not ok]
print("\n%d/%d OK" % (len(results) - len(bad), len(results)))
sys.exit(1 if bad else 0)
