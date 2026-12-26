# Zdjęcia profilowe graczy w grze na żywo (serwer Supabase: bash tests/supabase/uruchom.sh qquiz).
# Sprawdza: domyślnie wyłączone; dodanie z pliku przed dołączeniem i w lobby, usunięcie; kółka na ekranie sali i w panelu;
# serwer oddaje zdjęcia tylko z PIN-em; cudzy telefon nie zmieni zdjęcia; odrzucanie plików innych niż mały JPEG;
# usunięcie przez prowadzącego; kasowanie przy nowej grze i po wyłączeniu ustawienia.
# Użycie: python3 tests/e2e_quiz_foto.py [http://localhost:8796] [katalog na zrzuty]
import base64, json, re, sys, time, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8796"
SH = sys.argv[2] if len(sys.argv) > 2 else ""
L = "Zdjęcia graczy (gra na żywo)"
def api(p): return json.loads(urllib.request.urlopen(B + p).read())
def post(o): return json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps(o).encode(), method="POST")).read())
def host(c): return post({"type": "host", "cmd": c, "pin": "1213"})
def state(n=""): return api("/exec?action=state&full=1&" + urllib.parse.urlencode({"name": n}))
def adm(o): return post(dict(o, type="admin", pin="1213"))
def block(ctx): ctx.route(re.compile(r"^https?://(?!localhost|127\.0\.0\.1)"), lambda r: r.abort())
res = []
def check(n, c): res.append((n, bool(c))); print(("OK  " if c else "BŁĄD") + " " + n)
def until(f, t=12):
    e = time.time() + t
    while time.time() < e:
        if f(): return True
        time.sleep(.3)
    return False
FACE = """(a)=>{const c=document.createElement('canvas');c.width=a.w;c.height=a.h;const g=c.getContext('2d');g.fillStyle=a.bg;g.fillRect(0,0,a.w,a.h);
 const x=a.w/2,y=a.h*.45,r=Math.min(a.w,a.h)*.3;g.fillStyle='#f2c9a5';g.beginPath();g.arc(x,y,r,0,7);g.fill();g.fillStyle='#222';g.beginPath();g.arc(x-r*.4,y-r*.2,r*.1,0,7);g.arc(x+r*.4,y-r*.2,r*.1,0,7);g.fill();
 g.lineWidth=r*.09;g.strokeStyle='#222';g.beginPath();g.arc(x,y+r*.1,r*.5,.3,2.8);g.stroke();return c.toDataURL('image/jpeg',.9).split(',')[1]}"""

api("/__reset"); api("/__set?" + urllib.parse.urlencode({"label": "Tryb gry", "value": "Na żywo"}))
with sync_playwright() as p:
    br = p.chromium.launch()
    def phone():
        c = br.new_context(viewport={"width": 390, "height": 800}, has_touch=True, device_scale_factor=2 if SH else 1); block(c); return c.new_page()
    a = phone(); errs = []; a.on("pageerror", lambda e: errs.append(str(e))); a.goto(B + "/v2/"); a.wait_for_selector("#nm")
    face = lambda bg, w=1200, h=1600: base64.b64decode(a.evaluate(FACE, {"w": w, "h": h, "bg": bg}))
    f = lambda b: {"name": "ja.jpg", "mimeType": "image/jpeg", "buffer": b}
    set0 = [o for o in adm({"op": "load"})["settings"] if o.get("label") == L]
    check("ustawienie jest w panelu, domyślnie wyłączone", set0 and set0[0]["value"] == "Wyłączone")
    check("wyłączone: ekran dołączania bez zdjęcia", a.locator(".fbx input").count() == 0)
    adm({"op": "set", "changes": [{"label": L, "value": "Włączone"}] + [{"label": x, "value": "Lista"} for x in ("Ranking w trakcie gry", "Wyniki na przerwie", "Wynik końcowy")]})   # tu zdjęcia na liście; inne widoki: e2e_quiz_wyniki.py
    a.reload(); a.wait_for_selector("#fbx input", state="attached")
    a.fill("#nm", "Ala"); a.set_input_files("#fbx input[capture]", f(face("#3b7dd8"))); a.wait_for_selector("#fbx img.pav")
    check("pseudonim zostaje po wybraniu zdjęcia", a.input_value("#nm") == "Ala")
    check("przed dołączeniem zdjęcie nie trafia na serwer", state()["fot"] == {})
    if SH: a.screenshot(path=SH + "/telefon-dolaczanie.png")
    a.click("#go"); check("Ala: zdjęcie na serwerze po dołączeniu", until(lambda: "Ala" in state()["fot"]))

    b = phone(); b.goto(B + "/v2/"); b.fill("#nm", "Bartek"); b.click("#go"); b.wait_for_selector("#fbx input", state="attached")
    b.set_input_files("#fbx input >> nth=1", {"name": "x.jpg", "mimeType": "image/jpeg", "buffer": b"to nie jest zdjecie"})
    b.wait_for_selector("#fbx .bad"); check("Bartek: komunikat przy pliku, który nie jest zdjęciem", "Nie udało się odczytać" in b.inner_text("#fbx"))
    b.set_input_files("#fbx input >> nth=1", f(face("#d86a3b", 1600, 900))); check("Bartek: zdjęcie dodane w lobby", until(lambda: "Bartek" in state()["fot"]))
    if SH: b.screenshot(path=SH + "/telefon-lobby.png")
    names = ["Celina", "Darek", "Ewa", "Franciszek", "Gosia i Marek", "Hania"]
    for k, n in enumerate(names):
        api("/exec?action=claim&scope=live&" + urllib.parse.urlencode({"name": n, "tok": "t" + n})); post({"type": "join", "name": n, "tok": "t" + n})
        if k < 4: post({"type": "foto", "name": n, "tok": "t" + n, "img": a.evaluate(FACE, {"w": 320, "h": 320, "bg": ["#2e9a57", "#8e44ad", "#c99410", "#0e8c8c"][k]})})
    ids = state()["fot"]; check("sześć osób ze zdjęciem, dwie bez", len(ids) == 6 and "Hania" not in ids)

    # serwer
    img = a.evaluate(FACE, {"w": 320, "h": 320, "bg": "#000"})
    check("bez PIN-u i ze złym PIN-em serwer nie oddaje zdjęć", "foto" not in post({"type": "foto", "ids": list(ids.values())}) and post({"type": "foto", "pin": "9999", "ids": list(ids.values())}).get("error") == "pin")
    check("z PIN-em oddaje", len(post({"type": "foto", "pin": "1213", "ids": list(ids.values())})["foto"]) == 6)
    check("obcy kod urządzenia nie zmieni ani nie usunie zdjęcia", post({"type": "foto", "name": "Ala", "tok": "zły", "img": img}).get("tok") and post({"type": "foto", "name": "Ala", "tok": "zły", "img": ""}).get("tok") and state()["fot"]["Ala"] == ids["Ala"])
    def bad(x): return post({"type": "foto", "name": "Hania", "tok": "tHania", "img": x}).get("zle") == 1
    big = a.evaluate(FACE, {"w": 900, "h": 900, "bg": "#000"}); svg = base64.b64encode(b"<svg onload=alert(1)>").decode()
    check("odrzucone: SVG, śmieci, za duże wymiary, za duży plik", bad(svg) and bad('"><script>') and bad(big) and bad(img + "A" * 90000))

    # ekran sali
    c = br.new_context(viewport={"width": 1920, "height": 1080}); block(c); tv = c.new_page(); tv.on("pageerror", lambda e: errs.append(str(e)))
    tv.goto(B + "/v2/#tv"); tv.wait_for_selector(".pps")
    check("ekran sali bez PIN-u: litery zamiast zdjęć i wskazówka", tv.locator("img.pav").count() == 0 and "po zalogowaniu" in tv.inner_text("body"))
    tv.evaluate("localStorage.setItem('pin','1213')"); tv.reload()
    check("lobby: 6 zdjęć i 2 litery, podpis pod kółkiem", until(lambda: tv.locator(".pps img.pav").count() == 6) and tv.locator(".pps .ini").count() == 2 and
          tv.evaluate("[...document.querySelectorAll('.pps')].every(e=>{const i=e.querySelector('.pav').getBoundingClientRect(),r=document.createRange();r.selectNodeContents(e.lastChild);return r.getBoundingClientRect().top>=i.bottom})"))
    check("lobby: zdjęcia naprawdę się wczytały", tv.evaluate("[...document.querySelectorAll('img.pav')].every(i=>i.complete&&i.naturalWidth===320)"))
    if SH: tv.screenshot(path=SH + "/sala-lobby.png")
    host("start"); g = state()
    for k, n in enumerate(names): post({"type": "answer", "name": n, "game": g["game"], "i": 0, "round": 1, "choice": 1 if k != 4 else 0, "ms": 1000 + 900 * k})
    a.wait_for_selector('button.tile'); a.click('button.tile[data-i="1"]'); b.wait_for_selector('button.tile'); b.click('button.tile[data-i="1"]')
    check("w czasie pytania na telefonie nie ma pola zdjęcia", a.locator("#fbx").count() == 0)
    time.sleep(1); host("reveal"); check("czołówka po odsłonięciu ze zdjęciami", until(lambda: tv.locator(".rk img.pav").count() == 3))
    if SH: tv.screenshot(path=SH + "/sala-odpowiedz.png")
    host("ranking"); check("ranking: 6 zdjęć i 2 litery", until(lambda: tv.locator(".rk img.pav").count() == 6 and tv.locator(".rk .ini").count() == 2))
    check("ranking mieści się na ekranie", tv.evaluate("document.querySelector('.wrap').getBoundingClientRect().height<=innerHeight+2"))
    if SH: tv.screenshot(path=SH + "/sala-ranking.png")

    # panel: usunięcie zdjęcia przez prowadzącego
    ad = br.new_context(viewport={"width": 390, "height": 1400}, device_scale_factor=2 if SH else 1); block(ad); ad.add_init_script("localStorage.setItem('pin','1213')"); pa = ad.new_page(); pa.on("pageerror", lambda e: errs.append(str(e)))
    pa.on("dialog", lambda d: d.accept()); pa.goto(B + "/v2/#admin")
    if pa.locator("[data-fdel]").count() == 0:
        t = pa.locator(".atab", has_text="Prowadzenie"); t.wait_for(); t.click()
    pa.wait_for_selector("[data-fdel='Bartek']"); until(lambda: pa.locator(".pps img.pav").count() == 6)
    if SH: pa.screenshot(path=SH + "/panel.png", full_page=True)
    pa.click("[data-fdel='Bartek']"); check("prowadzący usuwa zdjęcie Bartka", until(lambda: "Bartek" not in state()["fot"]))
    check("ekran sali: zdjęcie Bartka znika", until(lambda: tv.locator(".rk img.pav").count() == 5))
    check("Bartek widzi wyjaśnienie i nie doda zdjęcia ponownie", until(lambda: "Prowadzący usunął zdjęcie" in b.inner_text("body")) and "Bartek" not in state()["fot"])
    a.wait_for_selector("#fdel"); a.click("#fdel"); check("Ala usuwa swoje zdjęcie w trakcie gry", until(lambda: "Ala" not in state()["fot"]) and not time.sleep(5) and "Ala" not in state()["fot"])
    host("final"); a.wait_for_function("/koniec quizu/i.test(document.body.innerText)", timeout=8000)
    check("wynik końcowy ze zdjęciami", until(lambda: tv.locator(".rk img.pav").count() == 4))
    left = list(state()["fot"].values()); host("reset")
    check("nowa gra: stare zdjęcia skasowane", state()["fot"] == {} and post({"type": "foto", "pin": "1213", "ids": left})["foto"] == {})
    b.wait_for_selector("#nm"); b.fill("#nm", "Bartek"); b.wait_for_selector("#fbx input", state="attached")
    b.set_input_files("#fbx input >> nth=1", f(face("#d86a3b"))); b.wait_for_selector("#fbx img.pav"); b.click("#go")
    check("w nowej grze Bartek znów może dodać zdjęcie", until(lambda: "Bartek" in state()["fot"]))
    old = state()["fot"]["Bartek"]
    adm({"op": "set", "changes": [{"label": L, "value": "Wyłączone"}]}); adm({"op": "set", "changes": [{"label": L, "value": "Włączone"}]})
    check("wyłączenie ustawienia kasuje zdjęcia z serwera", post({"type": "foto", "pin": "1213", "ids": [old]}) == {"ok": 1, "foto": {}})
    adm({"op": "set", "changes": [{"label": L, "value": "Wyłączone"}]})
    check("po wyłączeniu stan gry nie wymienia zdjęć", "fot" not in state() and state()["foto"] == 0)
    check("bez błędów JavaScript " + "; ".join(errs[:3]), not errs)
    br.close()
bad_ = [n for n, c in res if not c]
print("\n%d/%d testów zaliczonych" % (len(res) - len(bad_), len(res))); sys.exit(1 if bad_ else 0)
