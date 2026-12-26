# Reakcje graczy w grze na żywo (serwer Supabase: QQ_TESTY=e2e_quiz_reakcje bash tests/supabase/uruchom.sh qquiz).
# Sprawdza: limit 10 sekund na serwerze (także przy żądaniach naraz) i na telefonie, cudzy telefon, nieznane ikonki, wyłącznik
# w panelu; na ekranie sali ikonki podczas pytania i odpowiedzi nie zachodzą na treść ani na kod QR w kilku rozmiarach okna,
# a po przejściu z rankingu do pytania znikają od razu. Użycie: python3 tests/e2e_quiz_reakcje.py [adres] [katalog na zrzuty]
import json, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright

B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8796"
SH = sys.argv[2] if len(sys.argv) > 2 else ""
L = "Reakcje graczy (gra na żywo)"
def api(p): return json.loads(urllib.request.urlopen(B + p).read())
def post(o): return json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps(o).encode(), method="POST")).read())
def host(c): return post({"type": "host", "cmd": c, "pin": "1213"})
def state(full="&full=1"): return api("/exec?action=state" + full)
def adm(o): return post(dict(o, type="admin", pin="1213"))
def setv(l, v): api("/__set?" + urllib.parse.urlencode({"label": l, "value": v}))
def rea(n, k="serce", tok=None): return post({"type": "reakcja", "name": n, "tok": tok or "t" + n, "ikona": k})
def block(ctx): ctx.route(re.compile(r"^https?://(?!localhost|127\.0\.0\.1)"), lambda r: r.abort())
res = []
def check(n, c): res.append((n, bool(c))); print(("OK  " if c else "BŁĄD") + " " + n)
def until(f, t=12):
    e = time.time() + t
    while time.time() < e:
        if f(): return True
        time.sleep(.2)
    return False
IK = ["serce", "brawo", "smiech", "zdziwienie", "radosc"]
NAMES = ["Celina", "Darek", "Ewa", "Franciszek", "Gosia i Marek", "Hania", "Najdłuższy Pseudonim", "Igor", "Julia", "Kuba", "Lena", "Michał", "Nina", "Olek", "Piotr", "Róża", "Staszek", "Tosia"]
# Widoczne części ikonek (kontener przycina je pod kodem QR) nie mogą przecinać żadnego elementu z treścią (ekran z pytaniem) ani kodu QR (hit),
# ani zachodzić na siebie (na).
HIT = """()=>{const T=[...document.querySelectorAll('#app .wrap .eyebrow,#app .wrap .big,#app .wrap .tile,#app .wrap .timer,#app .wrap .tbar,#app .wrap .pbar,#app .wrap .sub,#app .wrap .msg,#app .wrap .rk,#app .corner')].map(e=>e.getBoundingClientRect());
 const c=document.querySelector('#rea').getBoundingClientRect(),X=(a,b)=>a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1;
 const R=[...document.querySelectorAll('#rea>div')].filter(e=>getComputedStyle(e).opacity>.05).map(e=>e.getBoundingClientRect()).map(r=>({left:r.left,right:r.right,top:Math.max(r.top,c.top),bottom:Math.min(r.bottom,c.bottom)}));
 return {n:R.length,hit:R.filter(a=>T.some(b=>X(a,b))).length,na:R.filter((a,i)=>R.some((b,j)=>j>i&&X(a,b))).length,out:R.filter(a=>a.right>innerWidth+1).length}}"""

api("/__reset"); setv("Tryb gry", "Na żywo"); host("reset")
s0 = [o for o in adm({"op": "load"})["settings"] if o.get("label") == L]
check("ustawienie w panelu, domyślnie włączone", s0 and s0[0]["value"] == "Włączone")
with sync_playwright() as p:
    br = p.chromium.launch(); errs = []
    c = br.new_context(viewport={"width": 390, "height": 800}, has_touch=True, device_scale_factor=2 if SH else 1); block(c); a = c.new_page(); a.on("pageerror", lambda e: errs.append(str(e)))
    a.goto(B + "/v2/"); a.wait_for_selector("#nm"); check("przed dołączeniem nie ma ikonek", a.locator("#rbar:visible").count() == 0)
    a.fill("#nm", "Ala"); a.click("#go"); a.wait_for_selector("#rbar")
    for n in NAMES:
        api("/exec?action=claim&scope=live&" + urllib.parse.urlencode({"name": n, "tok": "t" + n})); post({"type": "join", "name": n, "tok": "t" + n})
    # serwer
    with ThreadPoolExecutor(6) as ex: rr = list(ex.map(lambda k: rea("Celina"), range(6)))
    check("sześć żądań naraz: przechodzi jedno, reszta dostaje czas oczekiwania", sum(r["ok"] for r in rr) == 1 and all(r["ok"] or 8000 < r["za"] <= 10000 for r in rr))
    check("obcy kod urządzenia, brak kodu i nieznana ikonka odrzucone", rea("Darek", tok="zły").get("tok") and post({"type": "reakcja", "name": "Darek", "ikona": "serce"}).get("tok") and not rea("Darek", "<b>")["ok"])
    check("reakcje dostaje tylko ekran sali", [x["n"] for x in state()["rea"]] == ["Celina"] and "rea" not in state(""))
    # ekran sali w lobby
    tc = br.new_context(viewport={"width": 1920, "height": 1080}); block(tc); tc.add_init_script("localStorage.setItem('pin','1213')"); tv = tc.new_page(); tv.on("pageerror", lambda e: errs.append(str(e)))
    tv.goto(B + "/v2/#tv"); tv.wait_for_selector("#qr"); tv.wait_for_selector("#rea", state="attached"); tv.wait_for_timeout(1700)
    check("wcześniejsze reakcje nie wracają po otwarciu ekranu", tv.locator("#rea>div").count() == 0)
    a.click("[data-r=serce]"); t0 = time.time()
    check("po dotknięciu ikonki są zablokowane", a.locator("#rbar button:disabled").count() == 5)
    tv.wait_for_selector("#rea>div"); d = time.time() - t0
    check("lobby: serduszko z podpisem „Ala” (po %.1f s)" % d, tv.inner_text("#rea>div") .split() == ["❤️", "Ala"] and d < 4)
    if SH: tv.wait_for_timeout(1200); a.screenshot(path=SH + "/telefon-lobby.png"); tv.screenshot(path=SH + "/sala-lobby.png")
    a.wait_for_selector("#rbar button:enabled", timeout=12000); d = time.time() - t0
    check("telefon odblokowuje ikonki po 10 s (%.1f s)" % d, 9.8 < d < 12)
    a.click("[data-r=brawo]"); a.wait_for_timeout(600)
    check("druga reakcja przyjęta przez serwer", [x["k"] for x in state()["rea"] if x["n"] == "Ala"] == ["brawo"])

    host("start"); g = state(); a.wait_for_selector("button.tile")
    if SH: a.screenshot(path=SH + "/telefon-pytanie.png")
    a.evaluate("scrollTo(0,1e5)")
    check("telefon: pasek ikonek nie zasłania odpowiedzi", a.evaluate("(()=>{const b=document.querySelector('#rbar').getBoundingClientRect();return [...document.querySelectorAll('.tile')].every(t=>t.getBoundingClientRect().bottom<=b.top)})()"))
    tv.wait_for_selector(".timer")
    def fala(nazwa, wymagane=True):   # wszyscy naraz, potem próbki przez 6 s
        api("/__reakcje")
        with ThreadPoolExecutor(6) as ex: ok = sum(r["ok"] for r in ex.map(lambda t: rea(t[1], IK[t[0] % 5]), enumerate(NAMES)))
        mx = hit = out = 0; e = time.time() + 6
        while time.time() < e:
            h = tv.evaluate(HIT); mx = max(mx, h["n"]); hit += h["hit"] + (h["na"] if tv.locator(".corner").count() else 0); out += h["out"]; tv.wait_for_timeout(120)
            if SH and h["n"] >= 5 and nazwa: tv.screenshot(path=SH + "/" + nazwa + ".png"); nazwa = ""
        return ok, mx, hit, out
    for w, h in [(1920, 1080), (1366, 768), (1280, 720), (1024, 768)]:
        tv.set_viewport_size({"width": w, "height": h}); setv("Czas na pytanie (s)", "60"); ok, mx, hit, out = fala("sala-pytanie-%d" % w)
        check("pytanie %d × %d: %d ikonek naraz, żadna nie zachodzi na treść, kod QR ani na inną ikonkę" % (w, h, mx), ok == len(NAMES) and mx >= 2 and hit == 0 and out == 0)
    tv.set_viewport_size({"width": 1920, "height": 1080})
    host("reveal"); tv.wait_for_selector(".tile.dim, .tile .cnt"); ok, mx, hit, out = fala("sala-odpowiedz")
    check("odpowiedź: ikonki pasem obok treści", mx >= 3 and hit == 0)
    host("ranking"); tv.wait_for_selector(".qw"); ok, mx, hit, out = fala("sala-ranking"); check("ranking: ikonki na całym ekranie", mx >= 6)
    api("/__reakcje"); [rea(n) for n in NAMES[:8]]; until(lambda: tv.locator("#rea>div").count() >= 3, 6); host("next")
    tv.wait_for_selector(".timer"); check("po przejściu do pytania ikonki ze środka ekranu znikają od razu", tv.evaluate(HIT)["hit"] == 0)
    tv.set_viewport_size({"width": 390, "height": 800}); ok, mx, hit, out = fala(""); check("ekran sali na telefonie: przy pytaniu bez ikonek", mx == 0)

    # wyłącznik w panelu
    ad = br.new_context(viewport={"width": 390, "height": 1000}, device_scale_factor=2 if SH else 1); block(ad); ad.add_init_script("localStorage.setItem('pin','1213')"); pa = ad.new_page(); pa.on("pageerror", lambda e: errs.append(str(e)))
    pa.goto(B + "/v2/#admin/prowadzenie"); pa.wait_for_selector("#rsw", state="attached"); check("panel: przełącznik włączony", pa.is_checked("#rsw"))
    if SH: pa.screenshot(path=SH + "/panel.png", full_page=True)
    pa.click("label.sw:has(#rsw)"); check("wyłączenie w panelu działa od razu", until(lambda: state()["reak"] == 0) and rea("Tosia").get("off") == 1 and "rea" not in state())
    check("ikonki znikają z telefonu", until(lambda: a.locator("#rbar:visible").count() == 0))
    pa.wait_for_timeout(1000); pa.click("label.sw:has(#rsw)"); check("ponowne włączenie", until(lambda: state()["reak"] == 1) and until(lambda: a.locator("#rbar:visible").count() == 1))
    rea("Tosia"); host("reset"); check("nowa gra zaczyna bez dawnych reakcji", state()["rea"] == [])
    check("bez błędów JavaScript " + "; ".join(errs[:3]), not errs)
    br.close()
bad_ = [n for n, c in res if not c]
print("\n%d/%d testów zaliczonych" % (len(res) - len(bad_), len(res))); sys.exit(1 if bad_ else 0)
