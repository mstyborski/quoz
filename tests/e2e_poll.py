# Test trybu „Głosowanie i opinie”: tematy z panelu, anonimowe głosy i opinie, wykres, chmura, moderacja.
import json, re, sys, time, urllib.request, urllib.parse
from playwright.sync_api import sync_playwright

B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8787"
def api(p): return json.loads(urllib.request.urlopen(B + p).read())
def pst(): return api("/exec?action=pstate&full=1")
def zapisz(pg, sel, msg=None, zamyka=False):
    """Kliknięcie zapisu w panelu i oczekiwanie na nowy komunikat. Stary komunikat znika przed kliknięciem, bo element
    #toast po zgaśnięciu zostaje w stronie z tym samym tekstem i test brał go za odpowiedź na kolejny zapis."""
    pg.evaluate("() => { var t = document.getElementById('toast'); if (t) t.textContent = '' }")
    pg.click(sel)
    if msg:
        try: pg.wait_for_function("m => ((document.getElementById('toast') || {}).textContent || '').indexOf(m) >= 0", arg=msg, timeout=15000)
        except Exception:
            print("oczekiwany komunikat „%s”, na stronie: „%s”" % (msg, pg.evaluate("() => (document.getElementById('toast') || {}).textContent")))
            print("pola okna:", pg.evaluate("() => [...document.querySelectorAll('.amodal input, .amodal textarea, .amodal select')].filter(e => e.id || e.checked).map(e => (e.id || e.value) + '=' + (e.type == 'radio' ? e.checked : e.value)).join(' | ')")); raise
    if zamyka: pg.wait_for_selector(".aover", state="detached")
def nowy_temat(pg):
    """Otwiera okno nowego tematu i czeka, aż okno samo ustawi kursor w polu „Temat” (robi to 30 ms po otwarciu);
    wpisywanie wcześniej bywa przejmowane i tekst opcji trafiał wtedy do pola tematu."""
    pg.click("#pnew"); pg.wait_for_selector(".amodal")
    pg.wait_for_function("() => document.activeElement && document.activeElement.id === 'p2'")

results = []
def check(name, cond):
    results.append((name, bool(cond))); print(("OK  " if cond else "BŁĄD") + " " + name)
EXT = re.compile(r"^https?://(?!localhost|127\.0\.0\.1)")

api("/__reset")
with sync_playwright() as p:
    brs, errs = [], []
    def page(w, h, init=None):
        br = p.chromium.launch(); brs.append(br); ctx = br.new_context(viewport={"width": w, "height": h})
        ctx.route(EXT, lambda r: r.abort())
        if init: ctx.add_init_script(init)
        pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("dialog", lambda d: d.accept()); return pg
    # --- panel: tematy i tryb ---
    ad = page(1280, 900); ad.goto(B + "/v2/#admin"); ad.fill("#apin", "1213"); ad.click("#ago"); ad.wait_for_selector(".atab"); ad.click(".atab[data-t=set]"); ad.wait_for_selector(".agrid")
    ad.click(".atab[data-t=p]"); ad.wait_for_selector("#pnew")
    nowy_temat(ad); ad.fill("#p0", "Seminarium"); ad.fill("#p2", "Jak oceniasz wystąpienie?")
    for j, o in zip(range(3, 6), ["Bardzo dobrze", "Dobrze", "Słabo"]): ad.fill("#p%d" % j, o)
    zapisz(ad, "#psave", "Temat dodany", zamyka=True)
    nowy_temat(ad); ad.fill("#p0", "Seminarium"); ad.click('input[name=pk][value="Opinia"]', force=True); ad.fill("#p2", "Mocne strony prelegenta")
    zapisz(ad, "#psave", "Temat dodany", zamyka=True)
    rows = api("/__sheet?n=Ankiety")
    check("panel: dwa tematy w karcie Ankiety", len(rows) == 3 and rows[1][1] == "Głosowanie" and rows[2][1] == "Opinia" and rows[1][5] == "Słabo")
    ad.screenshot(path="/tmp/poll_admin.png", full_page=True)
    nowy_temat(ad); ad.fill("#p0", "Inny zestaw"); ad.fill("#p2", "Temat spoza zestawu"); ad.fill("#p3", "Tak"); ad.fill("#p4", "Nie")
    zapisz(ad, "#psave", "Temat dodany", zamyka=True)
    ad.click(".atab[data-t=set]"); ad.locator(".afield", has=ad.locator("label", has_text="Tryb gry")).locator(".ain").select_option("Głosowanie i opinie")
    zs = ad.locator(".afield", has=ad.locator("label", has_text="Zestaw głosowań")).locator(".ain")
    check("ustawienie zestawu: lista Wszystkie + zestawy", zs.locator("option").all_inner_texts() == ["Wszystkie", "Seminarium", "Inny zestaw"])
    zs.select_option("Seminarium")
    zapisz(ad, "#ssave", "Ustawienia zapisane")
    # --- ekran i telefony ---
    tv = page(1280, 760, "localStorage.setItem('pin','1213')"); tv.goto(B + "/v2/#tv"); tv.wait_for_selector("text=Dołącz do głosowania")
    check("TV: ekran startowy głosowania", True)
    P = []
    for k in range(3):
        pg = page(390, 800); pg.goto(B + "/v2/"); pg.wait_for_selector("text=Połączono"); P.append(pg)
    check("telefon: dołączenie bez pseudonimu", True)
    check("nagłówek „Głosowanie i opinie” zamiast nazwy quizu", "GŁOSOWANIE I OPINIE" in P[0].inner_text(".eyebrow").upper() and "Quiz" not in P[0].inner_text(".eyebrow") and P[0].title() == "Q · Głosowanie i opinie" and tv.title() == "Q · Ekran dla sali")
    check("panel: nagłówek „Głosowanie i opinie”", "Głosowanie i opinie" in ad.inner_text("h1"))
    tv.click('[data-c="pstart"]'); P[0].wait_for_selector("button.tile")
    check("sesja obejmuje tylko wybrany zestaw (2 tematy)", pst()["n"] == 2)
    check("telefon: trzy opcje głosowania", P[0].locator("button.tile").count() == 3)
    P[0].click('button.tile[data-i="0"]'); P[1].click('button.tile[data-i="1"]'); P[2].click('button.tile[data-i="0"]')
    time.sleep(1); P[2].click('button.tile[data-i="2"]'); time.sleep(3)
    check("głosy z ostatnią zmianą: [1,1,1]", pst()["agg"]["counts"] == [1, 1, 1])
    check("telefon: potwierdzenie głosu", "Głos zapisany" in P[2].inner_text("body"))
    check("TV: wykres z liczbą głosów", "Głosów: 3" in tv.inner_text("body"))
    tv.screenshot(path="/tmp/poll_tv_vote.png")
    tv.click('[data-c="pnext"]'); P[0].wait_for_selector("#pop")
    for pg, t in zip(P, ["Świetne przykłady", "świetne przykłady!", "Za szybkie tempo"]):
        pg.fill("#pop", t); pg.click("#psend")
    P[0].fill("#pop", "Dobry kontakt z salą"); P[0].click("#psend")
    time.sleep(3.5)
    body = tv.inner_text("body")
    check("TV: chmura opinii z połączeniem duplikatów (×2)", "×2" in body and "Za szybkie tempo" in body and "Dobry kontakt" in body)
    check("telefon: licznik własnych opinii", "Wysłane opinie: 2" in P[0].inner_text("body"))
    tv.screenshot(path="/tmp/poll_tv_cloud.png")
    tv.locator(".bub", has_text="Za szybkie tempo").click(); time.sleep(3)
    check("moderacja: ukryta opinia znika z ekranu", "Za szybkie tempo" not in tv.inner_text("body"))
    hid = [r for r in api("/__sheet?n=Odpowiedzi%20ankiet") if len(r) > 7 and r[7] == "TAK"]
    check("moderacja: opinia zostaje w arkuszu z oznaczeniem", len(hid) == 1 and hid[0][5] == "Za szybkie tempo")
    tv.click('[data-c="pnext"]'); P[1].wait_for_selector("text=Dziękujemy za udział"); tv.wait_for_selector("text=Dziękujemy!", timeout=8000)
    check("koniec sesji na telefonie i ekranie", "Dziękujemy" in tv.inner_text("body"))
    check("brak błędów JavaScript", not errs)
    if errs: print(errs)
    for br in brs: br.close()
bad = [n for n, ok in results if not ok]
print("\n%d/%d testów zaliczonych" % (len(results) - len(bad), len(results)))
sys.exit(1 if bad else 0)
