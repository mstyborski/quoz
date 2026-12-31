# Widoki wyników na ekranie sali: Wieżowce, Piramida szampana, Wyścig, Reflektory, Podium (serwer Supabase: bash tests/supabase/uruchom.sh qquiz).
# Sprawdza: domyślnie Wieżowce, Reflektory i Podium; wybór w panelu dla rankingu, przerwy i wyniku końcowego; 20 graczy, zdjęcia i inicjały; miejsca zgodne z rankingiem;
# podium odsłaniane po kolei z ekranu i z panelu, telefon bez wyniku przed odsłonięciem; lista na wąskim oknie; mieszczenie się treści.
# Użycie: python3 tests/e2e_quiz_wyniki.py [http://localhost:8796] [katalog na zrzuty]
import json, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright

B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8796"
SH = sys.argv[2] if len(sys.argv) > 2 else ""
R, P, K, F = "Ranking w trakcie gry", "Wyniki na przerwie", "Wynik końcowy", "Zdjęcia graczy (gra na żywo)"
def api(p): return json.loads(urllib.request.urlopen(B + p).read())
def post(o): return json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps(o).encode(), method="POST")).read())
def host(c): return post({"type": "host", "cmd": c, "pin": "1213"})
def state(n=""): return api("/exec?action=state&full=1&" + urllib.parse.urlencode({"name": n}))
def adm(o): return post(dict(o, type="admin", pin="1213"))
def sets(**k): return adm({"op": "set", "changes": [{"label": {"r": R, "p": P, "k": K, "f": F}[a], "value": v} for a, v in k.items()]})
def block(ctx): ctx.route(re.compile(r"^https?://(?!localhost|127\.0\.0\.1)"), lambda r: r.abort())
res = []
def check(n, c): res.append((n, bool(c))); print(("OK  " if c else "BŁĄD") + " " + n)
def until(f, t=10):
    e = time.time() + t
    while time.time() < e:
        if f(): return True
        time.sleep(.2)
    return False
N = ["Ania", "Wujek Staszek", "Marta", "Kuba", "DJ Zenek", "Ola", "Rafał", "Ewa i Jacek", "Magda", "Tomek", "Królowa Parkietu WWW", "Piotrek", "Iga", "Grzesiek", "Basia", "Łukasz", "Hania", "<b>Bąbel</b>", "Monika", "Zosia", "Spóźniony", "Ostatni"]
IMG = """(bg)=>{const c=document.createElement('canvas');c.width=c.height=320;const g=c.getContext('2d');g.fillStyle=bg;g.fillRect(0,0,320,320);g.fillStyle='#f2c9a5';g.beginPath();g.arc(160,150,80,0,7);g.fill();g.fillStyle='#222';g.fillRect(125,130,14,14);g.fillRect(180,130,14,14);g.fillRect(130,185,60,8);return c.toDataURL('image/jpeg',.8).split(',')[1]}"""
# pseudonimy, których tekst nie mieści się w swoim polu, i zdjęcia wychodzące poza scenę
FIT = """()=>{const s=document.querySelector('.qw .st').getBoundingClientRect();return [...document.querySelectorAll('.qw .nm,.qw h1')].filter(e=>getComputedStyle(e).opacity>0&&e.scrollWidth>e.clientWidth+1).map(e=>e.textContent).concat([...document.querySelectorAll('.qw .av')].filter(e=>{const r=e.getBoundingClientRect();return !e.closest('.off')&&(r.left<s.left-1||r.right>s.right+1||r.top<s.top-1||r.bottom>s.bottom+1)}).map(e=>'poza sceną: '+e.dataset.av))}"""

api("/__reset"); api("/__set?" + urllib.parse.urlencode({"label": "Tryb gry", "value": "Na żywo"}))
with sync_playwright() as p:
    br = p.chromium.launch(); errs = []
    def page(w, h, pin=False):
        c = br.new_context(viewport={"width": w, "height": h}); block(c)
        if pin: c.add_init_script("localStorage.setItem('pin','1213')")
        g = c.new_page(); g.on("pageerror", lambda e: errs.append(str(e))); g.on("dialog", lambda d: d.accept()); return g
    s0 = adm({"op": "load"})["settings"]; lab = {o.get("label"): o for o in s0}
    check("trzy ustawienia w panelu, domyślnie Wieżowce, Reflektory i Podium", [lab.get(x, {}).get("value") for x in (R, P, K)] == ["Wieżowce", "Reflektory", "Podium"] and any("WYNIKI NA EKRANIE" in str(o.get("section")) for o in s0))
    sets(f="Włączone")
    ph = page(390, 800); ph.goto(B + "/v2/"); ph.fill("#nm", "Ania"); ph.click("#go"); until(lambda: state()["joined"] == 1)
    cols = ["#3b7dd8", "#d86a3b", "#2e9a57", "#8e44ad", "#c99410", "#0e8c8c"]; imgs = [ph.evaluate(IMG, c) for c in cols]
    def join(k):
        n = N[k]; api("/exec?action=claim&scope=live&" + urllib.parse.urlencode({"name": n, "tok": "t%d" % k})); post({"type": "join", "name": n, "tok": "t%d" % k})
        if k % 3: post({"type": "foto", "name": n, "tok": "t%d" % k, "img": imgs[k % 6]})
    with ThreadPoolExecutor(4) as ex: list(ex.map(join, range(1, 22)))
    check("22 graczy", state()["joined"] == 22)
    host("start"); adm0 = state()["n"]
    D = adm({"op": "load"}); byrow = {q["row"]: q["v"] for q in D["questions"]}; OK = ["ABCD".index(byrow[r][6]) for r in D["use"]]
    def play(i, seed):
        g = state(); c = OK[i]   # wynik zależy od osoby i pytania, około 2/3 dobrych odpowiedzi
        with ThreadPoolExecutor(6) as ex: list(ex.map(lambda k: post({"type": "answer", "name": N[k], "game": g["game"], "i": i, "round": 1, "choice": c if (k * seed + i) % 3 else 1 - min(c, 1), "ms": 300 + 700 * ((k * 7 + seed) % 20)}), range(22)))
        host("reveal")
    tv = page(1920, 1080, True); tv.goto(B + "/v2/#tv"); tv.wait_for_selector(".hostbar")
    play(0, 1); host("ranking")
    check("ranking bez wybierania w panelu: Wieżowce", until(lambda: tv.locator('.qw[data-widok="wiezowce"]').count() == 1)); sets(r="Lista")
    check("wybrana lista: najwyżej 10 wierszy", until(lambda: tv.locator(".rk").count() == 10) and tv.locator(".qw").count() == 0)
    rk = state()["rank"]; check("serwer podaje 20 osób", len(rk) == 20 and all(r["pr"] == 0 for r in rk))
    host("next"); play(1, 2); sets(r="Wieżowce", p="Reflektory", k="Podium"); host("ranking"); time.sleep(.3); rk = state()["rank"]
    check("ruch: punkty i miejsce sprzed pytania", all(r["pr"] >= 1 for r in rk) and any(r["pr"] != k + 1 for k, r in enumerate(rk)) and all(r["pts"] > r["pp"] if r["ok"] else r["pts"] == r["pp"] for r in rk))
    def view(v): return until(lambda: tv.locator('.qw[data-widok="%s"]:not(.still)' % v).count() == 1)
    def places(): return tv.evaluate("Object.fromEntries([...document.querySelectorAll('.qw [data-p]')].map(e=>[e.dataset.p,+(e.querySelector('.m')||{}).textContent]))")
    want = lambda: {r["name"]: k + 1 for k, r in enumerate(state()["rank"])}
    num = lambda q: tv.evaluate("q=>[...document.querySelectorAll('.qw [data-p]')].map(e=>[e.dataset.p,+e.querySelector(q).textContent.replace(/\\D/g,'')])", q)
    ptsok = lambda: dict(map(tuple, num(".pt"))) == {r["name"]: r["pts"] for r in state()["rank"]}
    # pasek prowadzenia (także widoczny) nie zasłania sceny: niskie i zwykłe okno
    NAD = "()=>{const b=document.querySelector('.hostbar').offsetTop,s=document.querySelector('.qw .st').getBoundingClientRect();return s.bottom<=b+1&&s.top>=-1&&[...document.querySelectorAll('.qw .nm')].filter(e=>!e.closest('.off,.stg')).every(e=>e.getBoundingClientRect().bottom<=b+1)}"
    def nad(v):
        o = []
        for w, h in ((1540, 784), (1366, 620), (1920, 1080)):
            tv.set_viewport_size({"width": w, "height": h}); time.sleep(.3); tv.mouse.move(300 + h % 7, 300); time.sleep(.4); o.append(tv.evaluate(NAD)); w == 1540 and shot("pasek-" + v)
        check(v + ": pasek prowadzenia nie zasłania sceny " + str(o), all(o))
    def shot(n):
        if SH: tv.screenshot(path=SH + "/" + n + ".png")
    check("Wieżowce: 20 graczy", view("wiezowce") and tv.locator(".qw [data-p]").count() == 20); time.sleep(2.2)
    check("Wieżowce: miejsca i punkty zgodne z rankingiem", places() == want() and ptsok())
    check("Wieżowce: okna świecą po dobrej odpowiedzi", tv.locator(".qw .lit").count() == sum(r["ok"] for r in state()["rank"]))
    check("Wieżowce: zdjęcia i inicjały", tv.locator(".qw .av img").count() >= 10 and tv.locator(".qw .av span", has_text="WS").count() + tv.locator(".qw .av span", has_text="KU").count() + tv.locator(".qw .av span").count() >= 5)
    check("Wieżowce: treść się mieści " + str(tv.evaluate(FIT)), not tv.evaluate(FIT)); check("pseudonim nie wstawia HTML", tv.locator(".qw .nm b").count() == 0)
    check("kod QR do dołączania w rogu", tv.locator(".qw .qrb canvas, .qw .qrb img").count() >= 1); shot("wiezowce"); nad("Wieżowce")
    a0 = tv.evaluate("(window._q=document.querySelector('.qw'),1)"); post({"type": "foto", "pin": "1213", "usun": [r["name"] for r in state()["rank"] if r["name"] in state()["fot"]][0]}); n0 = tv.locator(".qw .av img").count()
    check("usunięte zdjęcie znika bez przerysowania sceny", until(lambda: tv.locator(".qw .av img").count() == n0 - 1) and tv.evaluate("window._q===document.querySelector('.qw')"))
    sets(r="Piramida szampana"); check("zmiana widoku w trakcie gry: Piramida", view("piramida")); time.sleep(2.4)
    check("Piramida: miejsca i punkty", places() == want() and ptsok()); check("Piramida: treść się mieści " + str(tv.evaluate(FIT)), not tv.evaluate(FIT)); shot("piramida")
    host("break"); check("Przerwa: Reflektory z tekstem planszy", view("reflektory") and "Za chwilę wracamy" in tv.inner_text(".qw h1")); 
    check("Reflektory: prowadzący gracz", until(lambda: tv.locator(".spot:not(.off)").count() >= 2 and state()["rank"][0]["name"] in tv.locator(".spot:not(.off)").last.inner_text())); time.sleep(1); shot("reflektory")
    check("Reflektory: treść się mieści", not tv.evaluate(FIT)); nad("Reflektory")
    host("next"); check("pytanie: zwykły ekran", until(lambda: tv.locator(".qw").count() == 0 and tv.locator("#tm").count() == 1))
    play(2, 4); sets(r="Wyścig"); host("ranking"); check("Wyścig", view("wyscig")); time.sleep(2.4)
    check("Wyścig: punkty i kolejność torów", ptsok() and tv.evaluate("[...document.querySelectorAll('.qw [data-p]')].map(e=>[new DOMMatrix(getComputedStyle(e).transform).f,e.dataset.p]).sort((a,b)=>a[0]-b[0]).slice(0,10).map(x=>x[1])") == [r["name"] for r in state()["rank"][:10]])
    check("Wyścig: treść się mieści " + str(tv.evaluate(FIT)), not tv.evaluate(FIT)); shot("wyscig")
    tv.set_viewport_size({"width": 700, "height": 900}); check("wąskie okno: lista", until(lambda: tv.locator(".qw").count() == 0 and tv.locator(".rk").count() == 10))
    tv.set_viewport_size({"width": 1366, "height": 768}); check("mniejszy ekran: widok wraca i się skaluje", view("wyscig") and not tv.evaluate(FIT)); tv.set_viewport_size({"width": 1920, "height": 1080})
    # podium
    for i in range(3, adm0): host("next"); play(i, i + 1)
    pa = page(390, 1000, True); pa.goto(B + "/v2/#admin/prowadzenie"); pa.wait_for_selector(".pmain")
    host("next"); check("Podium: najpierw miejsca od czwartego", view("podium") and tv.locator(".qw [data-p]").count() == 17 and tv.locator(".stg .av").count() == 0); top = [r["name"] for r in state()["rank"][:3]]
    check("telefon nie zdradza wyniku przed odsłonięciem", until(lambda: "Czas na podium" in ph.inner_text("body")) and "Miejsce" not in ph.inner_text("body"))
    shot("podium-0"); tv.set_viewport_size({"width": 700, "height": 900})
    check("wąskie okno: lista z zakrytą pierwszą trójką", until(lambda: tv.locator(".rk").count() == 10) and tv.locator(".rk b").all_inner_texts()[:4] == ["?"] * 3 + [state()["rank"][3]["name"]]); tv.set_viewport_size({"width": 1920, "height": 1080}); view("podium")
    check("panel ma przycisk trzeciego miejsca", until(lambda: "Odsłoń 3. miejsce" in pa.inner_text(".pmain")))
    pa.click(".pmain"); check("trzecie miejsce odsłonięte z panelu", until(lambda: tv.locator(".stg .av").count() == 1) and tv.locator(".stg .av").get_attribute("data-av") == top[2])
    tv.keyboard.press("Space"); check("drugie miejsce spacją", until(lambda: tv.locator(".stg .av").count() == 2)); time.sleep(1.2)
    tv.keyboard.press("Space"); check("pierwsze miejsce i konfetti", until(lambda: tv.locator(".stg .av").count() == 3 and tv.locator(".cf").count() > 0)); time.sleep(2.5)
    check("Podium: treść się mieści " + str(tv.evaluate(FIT)), not tv.evaluate(FIT)); shot("podium"); nad("Podium")
    check("telefon pokazuje wynik po odsłonięciu", until(lambda: "Twój wynik" in ph.inner_text("body"))); check("panel: Nowa gra po podium", until(lambda: "Nowa gra" in pa.inner_text(".pmain")))
    tv.reload(); check("po odświeżeniu podium jest odsłonięte", view("podium") and tv.locator(".stg .av").count() == 3)
    if SH:   # skórki i ustawienia w panelu
        pa.evaluate("document.querySelector('[data-t=set]').click()"); pa.wait_for_timeout(500); pa.locator(".acard", has_text="WYNIKI NA EKRANIE").first.screenshot(path=SH + "/panel.png")
        for sk in ("gatsby", "daltonizm", "japonia"):
            tv.evaluate("s=>{const o=JSON.parse(localStorage.getItem('quoz_profil')||'{}');o.skin=s;localStorage.setItem('quoz_profil',JSON.stringify(o))}", sk)
            for v in ("Wieżowce", "Piramida szampana", "Podium"): sets(k=v); tv.reload(); tv.wait_for_selector(".qw:not(.still)"); time.sleep(3); shot(sk + "-" + v.split()[0])
    # mała gra: dwie osoby
    sets(k="Podium", r="Piramida szampana"); host("reset"); ph.wait_for_selector("#nm"); ph.fill("#nm", "Ania"); ph.click("#go"); until(lambda: state()["joined"] == 1); join(1); host("start"); g = state()
    post({"type": "answer", "name": "Ania", "game": g["game"], "i": 0, "round": 1, "choice": 0, "ms": 500}); host("reveal"); host("ranking"); check("dwie osoby: Piramida", view("piramida") and tv.locator(".qw [data-p]").count() == 2)
    host("final"); check("dwie osoby: podium ma dwa miejsca", state()["podium"] == {"o": 0, "z": 2}); host("odslon"); host("odslon"); check("dwie osoby: odsłonięte", until(lambda: tv.locator(".stg .av").count() == 2))
    sets(r="Lista", p="Lista", k="Lista"); check("powrót do listy", until(lambda: tv.locator(".qw").count() == 0 and tv.locator(".rk").count() == 2) and "podium" not in state())
    check("bez błędów JavaScript " + "; ".join(errs[:3]), not errs)
    br.close()
bad = [n for n, c in res if not c]
print("\n%d/%d testów zaliczonych" % (len(res) - len(bad), len(res))); sys.exit(1 if bad else 0)
