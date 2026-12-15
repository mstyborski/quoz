# Test panelu #admin na mocku (node tests/server.js 8787).
import json, os, re, sys, time, urllib.request
from playwright.sync_api import sync_playwright

B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8787"
def api(p): return json.loads(urllib.request.urlopen(B + p).read())
def host(cmd):
    req = urllib.request.Request(B + "/exec", data=json.dumps({"type": "host", "cmd": cmd, "pin": "1213"}).encode(), method="POST")
    return json.loads(urllib.request.urlopen(req).read())
def post(o):
    req = urllib.request.Request(B + "/exec", data=json.dumps(o).encode(), method="POST")
    return json.loads(urllib.request.urlopen(req).read())
def setting(label):
    for r in api("/__sheet?n=Sterowanie"):
        if r and r[0] == label: return r[1]
def qrows(): return api("/__sheet?n=Pytania")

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
def okno(pg, sel):
    """Otwiera okno pytania i czeka, aż okno samo ustawi kursor w polu „Pytanie” (robi to 30 ms po otwarciu);
    wpisywanie wcześniej bywa przejmowane i tekst trafiał wtedy do pola pytania."""
    pg.click(sel); pg.wait_for_selector(".amodal")
    pg.wait_for_function("() => document.activeElement && document.activeElement.id === 'e1'")

results = []
def check(name, cond):
    results.append((name, bool(cond))); print(("OK  " if cond else "BŁĄD") + " " + name)

api("/__reset")
with sync_playwright() as p:
    br = p.chromium.launch(); ctx = br.new_context(viewport={"width": 1280, "height": 900})
    ctx.route(re.compile(r"^https?://(?!localhost|127\.0\.0\.1)"), lambda r: r.abort())
    pg = ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("dialog", lambda d: d.accept())
    pg.goto(B + "/v2/#admin")
    pg.fill("#apin", "0000"); pg.click("#ago"); pg.wait_for_selector("text=Nieprawidłowy PIN")
    check("zły PIN odrzucony", True)
    pg.fill("#apin", "1213"); pg.click("#ago"); pg.wait_for_selector(".atab"); pg.click(".atab[data-t=set]"); pg.wait_for_selector(".agrid")
    check("logowanie poprawnym PIN-em", True)

    # ustawienia: tryb gry, liczba pytań, data
    lab = lambda t: pg.locator(".afield", has=pg.locator("label", has_text=t)).locator(".ain")
    lab("Tryb gry").select_option("Wyzwanie")
    check("Nazwa quizu: pole tekstowe z podpowiedziami", pg.locator(".afield", has=pg.locator("label", has_text="Nazwa quizu")).locator("datalist option").count() >= 3)
    check("Odblokowane pytania: rozwijana lista", lab("Odblokowane pytania (wyzwanie)").locator("option").count() >= 4)
    lab("Liczba pytań w quizie").select_option("__own__")
    lab("Liczba pytań w quizie").fill("3")
    lab("Wyzwanie: otwarty od").fill("2026-12-01T18:30")
    check("licznik niezapisanych zmian = 3", "Niezapisane zmiany: 3" in pg.inner_text(".asave"))
    zapisz(pg, "#ssave", "Ustawienia zapisane")
    check("zapis do arkusza: Tryb gry", setting("Tryb gry") == "Wyzwanie")
    check("zapis do arkusza: Liczba pytań", str(setting("Liczba pytań w quizie")) == "3")
    check("zapis do arkusza: data", setting("Tryb dowolny: otwarty od") == "2026-12-01 18:30")
    check("pasek „Do gry trafi: 3”", "Do gry trafi: 3" in pg.inner_text(".astat"))
    lab("Paleta kolorów").select_option("Jasna")
    bg = pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--bg').trim()")
    check("podgląd palety w panelu (--bg=" + bg + ")", bg.upper() == "#F6F4EF")
    pg.screenshot(path="/tmp/admin_jasna.png")
    lab("Paleta kolorów").select_option("Morska")
    lab("Tryb gry").select_option("Na żywo"); lab("Liczba pytań w quizie").select_option("5"); zapisz(pg, "#ssave", "Ustawienia zapisane")

    # pytania
    pg.click(".atab[data-t=q]"); pg.wait_for_selector("#qlist")
    # eksport pytań: CSV w układzie karty Pytania (A–O)
    pg.click("#qexp"); pg.wait_for_selector("#xc")
    with pg.expect_download() as dl: pg.click("#xc")
    txt = open(dl.value.path(), encoding="utf-8-sig").read().splitlines()
    check("eksport CSV: nagłówek i wszystkie pytania (%d wierszy)" % len(txt), txt[0].startswith("Kategoria;Pytanie;A;B;C;D;Poprawna") and len(txt) == 1 + len(qrows()) - 1)
    pg.click("#qexp"); pg.wait_for_selector("#xx1")
    with pg.expect_download() as dl: pg.click("#xx1")
    check("eksport XLSX: plik pobrany", dl.value.suggested_filename.endswith(".xlsx"))
    zapisz(pg, '.qrow[data-r="8"] .sw', "Pytanie włączone")
    check("włączenie pytania (wiersz 8 = TAK)", qrows()[7][7] == "TAK")
    # edycja
    okno(pg, '.qrow[data-r="3"] .qbody')
    pg.fill("#e1", "Zmienione pytanie?"); pg.check('input[name=ec][value="D"]'); zapisz(pg, "#esave", "Pytanie zapisane", zamyka=True)
    r3 = qrows()[2]
    check("edycja treści i poprawnej odpowiedzi", r3[1] == "Zmienione pytanie?" and r3[6] == "D")
    # walidacja: brak odpowiedzi
    okno(pg, "#qnew")
    pg.fill("#e0", "Nowa kategoria"); pg.fill("#e1", "Nowe pytanie?"); pg.fill("#e2", "1"); pg.fill("#e3", "2"); pg.fill("#e4", "3")
    zapisz(pg, "#esave", "Uzupełnij odpowiedź D")
    check("walidacja brakującej odpowiedzi", True)
    pg.fill("#e5", "4"); pg.check('input[name=ec][value="B"]'); zapisz(pg, "#esave", "Pytanie dodane", zamyka=True)
    last = qrows()[-1]
    check("nowe pytanie na końcu", last[1] == "Nowe pytanie?" and last[6] == "B" and last[0] == "Nowa kategoria")
    check("nowa kategoria dopisana do Kategorii", ["Nowa kategoria"] in api("/__sheet?n=Kategorie"))
    # wstawienie pod wierszem 2
    okno(pg, '.qrow[data-r="2"] [data-a=ins]')
    for i, v in enumerate(["W", "Wstawione?", "a", "b", "c", "d"]): pg.fill("#e%d" % i, v)
    zapisz(pg, "#esave", "Pytanie dodane", zamyka=True)
    check("wstawienie pod wierszem 2", qrows()[2][1] == "Wstawione?")
    # przesuwanie w obrębie filtra kategorii
    pg.select_option("#fcat", "Wiedza żeglarska")
    before = [r[1] for r in qrows()[1:5]]
    zapisz(pg, '.qrow[data-r="4"] [data-a=up]', "Kolejność zmieniona")
    after = [r[1] for r in qrows()[1:5]]
    check("przesunięcie w górę z pominięciem innej kategorii (" + " | ".join(after) + ")", after[0] == before[2] and after[1] == before[0])
    # w trakcie gry usuwanie zablokowane
    host("start"); pg.click("#arf"); pg.wait_for_selector("text=Trwa gra na żywo")
    n0 = len(qrows())
    pg.click('.qrow[data-r="5"] [data-a=del]'); pg.wait_for_selector(".toast.bad")
    check("usuwanie zablokowane w trakcie gry", len(qrows()) == n0)
    host("reset"); pg.click("#arf"); time.sleep(0.5)
    zapisz(pg, '.qrow[data-r="5"] [data-a=del]', "Pytanie usunięte")
    check("usuwanie po zakończeniu gry", len(qrows()) == n0 - 1)
    # zmiana PIN
    pg.click(".atab[data-t=set]"); lab("PIN prowadzącego").fill("4321"); zapisz(pg, "#ssave", "Ustawienia zapisane")
    if os.environ.get("QQ_DENO"):   # na Supabase PIN leży w bazie jako skrót, arkusz go nie dostaje
        check("zmiana PIN-u zapisana, sesja trwa", post({"type": "admin", "op": "load", "pin": "4321"}).get("ok") == 1 and pg.locator(".agrid").count() == 1)
    else:
        check("zmiana PIN-u zapisana, sesja trwa", str(setting("PIN prowadzącego")) == "4321" and pg.locator(".agrid").count() == 1)
    check("brak błędów JavaScript", not errs)
    if errs: print(errs)
    br.close()

bad = [n for n, ok in results if not ok]
print("\n%d/%d testów zaliczonych" % (len(results) - len(bad), len(results)))
sys.exit(1 if bad else 0)
