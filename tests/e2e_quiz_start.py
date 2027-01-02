# Q Quiz na serwerze Supabase: dżingiel przed pierwszym pytaniem (faza „intro”), rozmiar pytania na ekranie dla sali
# i wyłączanie pytań użytych w grach. Użycie: bash tests/supabase/uruchom.sh qquiz (albo QQ_TESTY=e2e_quiz_start …).
import json, os, re, sys, time, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8796"
SHOTS = os.environ.get("SHOTS", "")
JING = "Dżingiel przed pierwszym pytaniem"
def api(p): return json.loads(urllib.request.urlopen(B + p).read())
def post(o): return json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps(o).encode(), method="POST")).read())
def host(cmd): return post({"type": "host", "cmd": cmd, "pin": "1213"})
def adm(**o): return post({"type": "admin", "pin": "1213", **o})
def setv(l, v): api("/__set?label=" + urllib.parse.quote(l) + "&value=" + urllib.parse.quote(v))
def state(): return api("/exec?action=state&full=1&name=Ala")
def block_cdn(ctx): ctx.route(re.compile(r"^https?://(?!localhost|127\.0\.0\.1)"), lambda r: r.abort())
def shot(pg, n):
    if SHOTS: pg.screenshot(path=f"{SHOTS}/{n}.png")

results = []
def check(name, cond):
    results.append((name, bool(cond))); print(("OK  " if cond else "BŁĄD") + " " + name)

api("/__reset"); setv("Tryb gry", "Na żywo"); setv("Liczba pytań w quizie", "3"); host("reset")
check("ustawienie dżingla domyślnie wyłączone", [s for s in adm(op="load")["settings"] if s.get("label") == JING][0]["value"] == "Nie")
check("nieznana wartość ustawienia odrzucona", not adm(op="set", changes=[{"label": JING, "value": "Może"}]).get("ok"))

with sync_playwright() as p:
    # polityka autoodtwarzania jak w zwykłym Chrome: dźwięk dopiero po geście na stronie
    br = p.chromium.launch(args=["--autoplay-policy=document-user-activation-required"], ignore_default_args=["--mute-audio"])
    ctx = br.new_context(viewport={"width": 1920, "height": 1080}); block_cdn(ctx); ctx.add_init_script("localStorage.setItem('pin','1213')")
    ctx.on("dialog", lambda d: d.accept())
    adminp = ctx.new_page(); adminp.set_viewport_size({"width": 1200, "height": 900})
    adminp.goto(B + "/v2/#admin/prowadzenie"); adminp.wait_for_selector("#jgs")
    check("lobby: dżingiel wyłączony", adminp.input_value("#jgs") == "Nie")
    adminp.select_option("#jgs", "Krótki"); adminp.wait_for_selector("#jgp")
    shot(adminp, "panel-lobby")
    pc = br.new_context(viewport={"width": 390, "height": 800}, has_touch=True); block_cdn(pc)
    ph = pc.new_page(); ph.goto(B + "/v2/"); ph.fill("#nm", "Ala"); ph.click("#go")
    tv = ctx.new_page(); errs = []; tv.on("pageerror", lambda e: errs.append(str(e))); tv.goto(B + "/v2/#tv")
    tv.wait_for_selector("#dzh"); check("ekran prosi o jedno kliknięcie, aby włączyć dźwięk", True)
    tv.mouse.click(900, 600); tv.wait_for_timeout(1500)
    check("po kliknięciu podpowiedź znika", tv.query_selector("#dzh") is None)
    shot(tv, "tv-lobby")
    # zmiana dżingla w lobby: ekran podmienia ramkę i dźwięk bez ponownego kliknięcia
    check("ekran wczytał krótki dżingiel", "krotki.html" in tv.get_attribute("#dzin", "src"))
    adminp.bring_to_front(); adminp.select_option("#jgs", "Sylwestrowy"); tv.bring_to_front()
    tv.wait_for_function("!document.querySelector('#dzin').src.includes('krotki')"); tv.wait_for_timeout(1000)
    tv.evaluate("window.__au=[];const P=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){__au.push(this);return P.call(this)};0")
    tv.keyboard.press("Space"); t0 = time.time()
    tv.wait_for_selector("#dzin.on"); s = state()
    check("faza intro bez treści pytania", s["phase"] == "intro" and "q" not in s)
    r = post({"type": "answer", "name": "Ala", "game": s["game"], "i": 0, "round": 1, "choice": 1, "ms": 0})
    check("odpowiedź w czasie dżingla odrzucona", r.get("late") == 1)
    tv.wait_for_timeout(2500)
    a = tv.evaluate("(()=>{const a=__au[__au.length-1];return a&&{t:a.currentTime,p:a.paused,m:a.muted,s:a.src}})()")
    check("dźwięk gra (" + str(a) + ")", a and a["t"] > 1 and not a["p"] and not a["m"])
    check("telefon: „Zaczynamy!”", "Zaczynamy!" in ph.inner_text("body"))
    tv.wait_for_timeout(3200); shot(tv, "tv-dzingiel")
    tv.wait_for_selector(".timer", timeout=8000); d = time.time() - t0
    check("pierwsze pytanie samo po ok. 9,5 s (%.1f s)" % d, 9 < d < 11.5)
    tv.wait_for_timeout(600)
    check("ramka dżingla schowana, pełny czas na zegarze", not tv.query_selector("#dzin.on") and int(tv.inner_text("#tm")) >= state()["time"] - 2)
    fs = tv.evaluate("parseFloat(getComputedStyle(document.querySelector('.qbig')).fontSize)")
    check("pytanie większe niż dawne 44 px (%.0f px)" % fs, fs > 55); shot(tv, "tv-pytanie")
    ph.wait_for_selector("button.tile"); ph.click('button.tile[data-i="0"]'); time.sleep(1)
    # wyłączenie bieżącego pytania w trakcie gry nie psuje gry
    L = adm(op="load"); used = [q for q in L["questions"] if q["u"]]
    check("w trakcie gry użyte jest tylko pierwsze pytanie", len(used) == 1)
    adm(op="qactive", value="NIE", items=[{"row": used[0]["row"], "orig": used[0]["v"][1]}])
    check("wyłączone pytanie nadal widoczne w grze", (state().get("q") or {}).get("q") == used[0]["v"][1])
    adm(op="qactive", value="TAK", items=[{"row": used[0]["row"], "orig": used[0]["v"][1]}])
    host("reveal"); time.sleep(2); shot(tv, "tv-odpowiedz"); host("next"); time.sleep(.3)
    ph.wait_for_function("document.body.textContent.includes('Pytanie 2 z')"); ph.wait_for_selector("[data-i],#num,input"); host("reveal"); host("final")
    adminp.bring_to_front(); adminp.wait_for_selector("#usoff"); n = len([q for q in adm(op="load")["questions"] if q["u"]])
    check("po grze panel sam proponuje „Wyłącz użyte” (" + adminp.inner_text("#usoff") + ")", str(n) in adminp.inner_text("#usoff") and n >= 1)
    shot(adminp, "panel-final"); adminp.click("#usoff"); adminp.wait_for_selector("#usoff", state="detached")
    qs = adm(op="load")["questions"]
    check("użyte wyłączone, pozostałe bez zmian", all(q["v"][7] == "NIE" for q in qs if q["u"]) and len([q for q in qs if q["v"][7] == "TAK"]) == len([q for q in L["questions"] if q["v"][7] == "TAK"]) - n)
    adminp.click('[data-t="q"]'); adminp.select_option("#fst", "used"); adminp.wait_for_selector("#uqon")
    check("filtr „Użyte w grach”", len(adminp.query_selector_all(".qrow")) == n and len(adminp.query_selector_all(".qused")) == n); shot(adminp, "panel-pytania")
    adminp.click("#uqon"); adminp.wait_for_selector("#uqoff")
    check("ponowne włączenie", all(q["v"][7] == "TAK" for q in adm(op="load")["questions"] if q["u"]))
    # sterowanie z telefonu, pominięcie dżingla, brak przeskoku do pytania 2
    host("reset"); host("start"); check("skrót „Pomiń”", state()["phase"] == "intro"); host("next"); s = state()
    check("„dalej” w czasie dżingla pokazuje pytanie 1", s["phase"] == "question" and s["i"] == 0)
    host("skip"); check("spóźnione „Pomiń” niczego nie zmienia", state()["i"] == 0 and abs(state()["startedAt"] - s["startedAt"]) < 1)
    # krótki dżingiel: gra w barwach ekranu, pytanie po ok. 4,5 s; dawna wartość „Tak” to sylwestrowy
    setv(JING, "Tak"); check("dawne „Tak” to dżingiel sylwestrowy", [x for x in adm(op="load")["settings"] if x.get("label") == JING][0]["value"] == "Sylwestrowy")
    setv(JING, "Krótki"); host("reset"); tv.bring_to_front(); tv.wait_for_selector('#dzin[src*="krotki"]', state="attached"); tv.wait_for_timeout(1000)
    tv.keyboard.press("Space"); t0 = time.time(); tv.wait_for_selector("#dzin.on"); tv.wait_for_timeout(900); shot(tv, "tv-krotki-1")
    a = tv.evaluate("(()=>{const a=__au[__au.length-1];return{t:a.currentTime,p:a.paused,m:a.muted,s:a.src}})()"); tv.wait_for_timeout(1100); shot(tv, "tv-krotki-2")
    check("krótki dżingiel gra (" + str(a) + ")", a["t"] > .4 and not a["p"] and not a["m"] and "krotki.mp3" in a["s"])
    # płynność: pod dżinglem nic się nie rusza, ramka rysuje tylko wtedy, gdy ją widać, a ruch świąteczny nie leży pod kosztownym filtrem
    RUCH = "document.getAnimations().filter(a=>a.playState==='running'&&a.effect.target.id!=='dzin').length"
    tv.evaluate("sessionStorage.x=1;QSwieta.set(true);0"); tv.wait_for_selector(".qx-vil img", state="attached"); tv.wait_for_timeout(600)
    check("w czasie dżingla ozdoby stoją, a strona pod nim jest ukryta", tv.evaluate(RUCH) == 0 and tv.evaluate("getComputedStyle(document.getElementById('app')).visibility") == "hidden")
    f = tv.frames[-1]; check("krótki dżingiel w kolorach ekranu", f.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--tlo').trim()") == tv.evaluate("getComputedStyle(document.body).getPropertyValue('--bg').trim()"))
    tv.wait_for_selector(".timer", timeout=6000); d = time.time() - t0; check("po krótkim pytanie po ok. 4,5 s (%.1f s)" % d, 4 < d < 6.5)
    tv.wait_for_timeout(900); KL = "new Promise(r=>{const w=document.getElementById('dzin').contentWindow,o=w.requestAnimationFrame;let n=0;w.requestAnimationFrame=f=>{n++;return o.call(w,f)};setTimeout(()=>{w.requestAnimationFrame=o;r(n)},500)})"
    check("po dżinglu strona wraca, a ukryta ramka nie rysuje", tv.is_visible(".qbig") and tv.evaluate(KL) == 0 and tv.evaluate(RUCH) > 0)
    check("migotanie wioski poza filtrem", tv.evaluate("document.querySelectorAll('.qx-vil [filter] *').length") == 0); shot(tv, "tv-swieta"); tv.evaluate("QSwieta.set(false);0")
    # Kredka i Wycinanka: gra na ekranie dla sali, pytanie po ok. 4,5 s, potem ramka nie rysuje
    for w, plik in [("Kredka", "kredka"), ("Wycinanka", "wycinanka")]:
        setv(JING, w); host("reset"); tv.wait_for_selector('#dzin[src*="%s"]' % plik, state="attached"); tv.wait_for_timeout(1500)
        tv.evaluate("document.getElementById('dzin').contentWindow.QuozDzingiel.gotowe.then(()=>1)")
        tv.keyboard.press("Space"); t0 = time.time(); tv.wait_for_selector("#dzin.on"); tv.wait_for_timeout(900); shot(tv, "tv-%s-1" % plik)
        kl = tv.evaluate("new Promise(r=>{const w=document.getElementById('dzin').contentWindow,t=w.performance.now();let n=0;const f=()=>{n++;w.performance.now()-t<800?w.requestAnimationFrame(f):r(n/.8)};f()})")
        a = tv.evaluate("(()=>{const a=__au[__au.length-1];return{t:a.currentTime,p:a.paused,m:a.muted,s:a.src}})()"); shot(tv, "tv-%s-2" % plik)
        check("%s gra (%s)" % (w, a), a["t"] > .4 and not a["p"] and not a["m"] and plik + ".mp3" in a["s"]); print("     klatek na sekundę: %.0f" % kl)
        rysuje = "(()=>{const c=document.getElementById('dzin').contentDocument.getElementById('rysunek'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=400)if(d[i]>99)n++;return n/(d.length/400)})()"
        check("%s: rysunek na ekranie" % w, tv.evaluate(rysuje) > .05)
        tv.wait_for_selector(".timer", timeout=6000); d = time.time() - t0; check("%s: pytanie po ok. 4,5 s (%.1f s)" % (w, d), 4 < d < 6.5)
        tv.wait_for_timeout(900); check("%s: ukryta ramka nie rysuje" % w, tv.evaluate(KL) == 0)
    setv(JING, "Nie"); host("reset"); host("start"); check("bez dżingla gra rusza od razu", state()["phase"] == "question")
    # podgląd dżingla w panelu na telefonie: wraca w trakcie i po zakończeniu, panel zostaje na miejscu
    host("reset"); mc = br.new_context(viewport={"width": 390, "height": 760}, has_touch=True, is_mobile=True); block_cdn(mc); mc.add_init_script("localStorage.setItem('pin','1213');window.__a2=[];const P=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){__a2.push(this);return P.call(this)}")
    m = mc.new_page(); m.on("pageerror", lambda e: errs.append(str(e))); snd = "(()=>{const a=__a2[__a2.length-1];return{t:a.currentTime,p:a.paused,m:a.muted}})()"
    for w, plik in [("Krótki", "krotki"), ("Kredka", "kredka"), ("Wycinanka", "wycinanka"), ("Sylwestrowy", "start")]:
        setv(JING, w); m.goto(B + "/v2/?r=" + plik + "#admin/prowadzenie"); m.wait_for_selector("#jgp"); m.tap("#jgp"); m.wait_for_selector(".dzp"); m.wait_for_timeout(1800); a = m.evaluate(snd)
        check("podgląd (%s) gra od razu: %s" % (w, a), a["t"] > .5 and not a["p"] and not a["m"]); shot(m, "podglad-" + plik)
        m.tap("#dzpx"); check("powrót w trakcie: panel, dźwięk cichnie", not m.query_selector(".dzp") and m.is_visible("#jgp") and m.evaluate(snd)["p"] and len(mc.pages) == 1)
        m.tap("#jgp"); m.wait_for_timeout(9500 if plik == "start" else 4000); m.tap("#dzpr"); m.wait_for_timeout(700); check("ponowne odtworzenie po zakończeniu", 0 < m.evaluate(snd)["t"] < 2); m.tap("#dzpx"); check("powrót po zakończeniu", m.is_visible("#jgp") and not m.query_selector(".dzp"))
        m.evaluate("location.href='dzingiel/%s'" % ("" if plik == "start" else plik + ".html")); m.wait_for_selector("#wroc"); m.touchscreen.tap(200, 500); m.wait_for_timeout(1000); shot(m, "strona-" + plik); m.tap("#wroc"); m.wait_for_selector("#jgp"); check("osobna strona dżingla ma powrót", "/v2/?r=" in m.url)
    mc.close(); setv(JING, "Nie"); host("start"); time.sleep(.5)
    # długie pytanie mieści się na ekranie
    q = [x for x in adm(op="load")["questions"] if x["id"] == state()["q"]["id"]][0]; v = q["v"][:]; v[1] = "Bardzo długie pytanie, które zajmuje kilka wierszy na ekranie. " * 8
    adm(op="qsave", row=q["row"], orig=q["v"][1], v=v); tv.reload(); tv.wait_for_selector(".qbig"); time.sleep(1)
    for w, h in [(1920, 1080), (1280, 720)]:
        tv.set_viewport_size({"width": w, "height": h}); time.sleep(.4)
        check("długie pytanie mieści się w %d×%d" % (w, h), tv.evaluate("document.querySelector('.wrap').getBoundingClientRect().height<=innerHeight+3"))
    shot(tv, "tv-dlugie")
    # skórka Gatsby: pytanie grubszym krojem i 1,5 raza większe, długie nadal się mieści; inne skórki bez zmian
    FQ = "(()=>{const e=document.querySelector('.qbig,.qph'),s=getComputedStyle(e);return[s.fontFamily.includes('Josefin')&&s.fontWeight==='600'&&document.fonts.check('600 30px \"Josefin Sans\"','aą'),parseFloat(s.fontSize)]})()"
    SK = "k=>{localStorage.setItem('quoz_profil',JSON.stringify({skin:k}))}"
    def skora(pg, k, sel): pg.evaluate(SK, k); pg.reload(); pg.wait_for_selector(sel); pg.wait_for_timeout(900); return pg.evaluate(FQ)
    tv.set_viewport_size({"width": 1920, "height": 1080}); g = skora(tv, "gatsby", ".qbig"); shot(tv, "tv-gatsby-dlugie")
    check("Gatsby: długie pytanie mieści się, krój Josefin Sans (%s)" % g, g[0] and g[1] >= 44 and tv.evaluate("document.querySelector('.wrap').getBoundingClientRect().height<=innerHeight+3"))
    v[1] = "Które jezioro w Polsce jest najgłębsze?"; adm(op="qsave", row=q["row"], orig=adm(op="load")["questions"][[x["row"] for x in adm(op="load")["questions"]].index(q["row"])]["v"][1], v=v); time.sleep(1)
    g = skora(tv, "gatsby", ".qbig"); m0 = skora(tv, "morska", ".qbig"); check("ekran dla sali: Gatsby 1,5 raza większe niż Morska (%s, %s)" % (g, m0), g[0] and not m0[0] and 1.45 < g[1] / m0[1] < 1.55)
    host("reset"); ph.evaluate(SK, "gatsby"); ph.reload(); ph.wait_for_timeout(1500)   # po nowej grze gracz dołącza jeszcze raz
    if ph.query_selector("#go"): ph.fill("#nm", "Ala"); ph.click("#go"); ph.wait_for_timeout(800)
    host("start"); ph.wait_for_selector("h1.big", timeout=8000); shot(ph, "telefon-start"); g = skora(ph, "gatsby", ".qph"); shot(ph, "telefon-gatsby"); m0 = skora(ph, "morska", ".qph")
    check("telefon: Gatsby większe i grubsze (%s, %s)" % (g, m0), g[0] and not m0[0] and 1.4 < g[1] / m0[1] < 1.55); check("bez błędów JS " + str(errs), not errs)
    br.close()

bad = [n for n, ok in results if not ok]
print("\n%d/%d testów zaliczonych" % (len(results) - len(bad), len(results)))
sys.exit(1 if bad else 0)
