# Test gry Q Impo na mocku:
#   GS=impo/apps_script.gs FIX=tests/impo_fixture.json node tests/server.js 8788
#   python3 tests/e2e_impo.py [http://localhost:8788] [katalog_na_zrzuty]
# Sprawdza: tworzenie gry, dołączanie, rozdanie (dokładnie jeden impostor), odkrycie,
# tryb Tajniak, limit impostorów, usuwanie gracza, panel haseł (dodawanie pojedyncze i wiele).
import json, os, re, sys, time, urllib.request, urllib.parse
from playwright.sync_api import sync_playwright

B = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8788"
SHOTS = sys.argv[2] if len(sys.argv) > 2 else ""
def api(p): return json.loads(urllib.request.urlopen(B + p).read())

results = []
def check(name, cond):
    results.append((name, bool(cond))); print(("OK  " if cond else "BŁĄD") + " " + name)
QRJS = os.environ.get("QRJS", "")   # opcjonalnie lokalna kopia qrcode.min.js (zrzuty z kodem QR bez dostępu do CDN)
def block_cdn(ctx):
    def h(r):
        if QRJS and "qrcode" in r.request.url: r.fulfill(path=QRJS, content_type="text/javascript")
        else: r.abort()
    ctx.route(re.compile(r"^https?://(?!localhost|127\.0\.0\.1)"), h)
def shot(pg, name):
    if SHOTS: os.makedirs(SHOTS, exist_ok=True); pg.screenshot(path=os.path.join(SHOTS, name + ".png"), full_page=True)

api("/__reset")
QQ = os.environ.get("QQ_DENO") == "1"   # serwer Supabase: punkty całej gry
def opts():
    # ustawienia rundy po rozdaniu są zwinięte do jednej linii; „Zmień” je rozwija
    if host.query_selector("#oopen"): host.click("#oopen"); time.sleep(0.2)
with sync_playwright() as p:
    br = p.chromium.launch()
    hctx = br.new_context(viewport={"width": 1366, "height": 860}); block_cdn(hctx)
    host = hctx.new_page(); host.goto(B + "/impo/#host")
    host.fill("#apin", "1213"); host.click("#ago")
    host.click("#new")
    host.wait_for_function("location.hash.indexOf('host/')===1")
    code = host.evaluate("location.hash.split('/')[1]")
    check("utworzono grę z kodem", re.fullmatch(r"[A-Z]{4}", code or ""))
    host.wait_for_selector(".gcode")

    names = ["Ala", "Bartek", "Celina", "Darek", "Ewa"]
    pl = {}
    for nm in names:
        ctx = br.new_context(viewport={"width": 390, "height": 800}, has_touch=True); block_cdn(ctx)
        pg = ctx.new_page(); pg.goto(B + "/impo/?g=" + code)
        pg.fill("#nm", nm); pg.click("#go"); pl[nm] = pg
    for pg in pl.values(): pg.wait_for_selector("text=jesteś w grze")
    check("gracz w poczekalni widzi zasady gry", "Jak grać" in pl["Ala"].inner_text("details.rules") and pl["Ala"].query_selector("details.rules[open]") is not None)
    shot(pl["Ala"], "1_gracz_lobby")
    # ekran dla sali: bez PIN-u, bez elementów sterowania
    sctx = br.new_context(viewport={"width": 1366, "height": 860}); block_cdn(sctx)
    sala = sctx.new_page(); sala.goto(B + "/impo/#sala/" + code); sala.wait_for_selector(".gcode")
    sala.wait_for_function("document.querySelectorAll('.chip').length>=5", timeout=8000)
    check("ekran dla sali: kod, gracze i zasady bez sterowania", sala.query_selector(".hbar") is None and sala.query_selector(".chip .x") is None and "Jak grać" in sala.inner_text("body"))
    shot(sala, "0_sala_lobby")
    # zajęty pseudonim
    ctx = br.new_context(viewport={"width": 390, "height": 800}); block_cdn(ctx); dup = ctx.new_page(); dup.goto(B + "/impo/?g=" + code)
    dup.fill("#nm", "ala"); dup.click("#go"); dup.wait_for_selector("text=zajęty")
    check("zajęty pseudonim odrzucony", True)
    host.wait_for_function("document.querySelectorAll('.chip .x').length===5", timeout=8000)
    check("prowadzący widzi 5 graczy", True)
    # usunięcie gracza Ewa
    host.click('.chip .x[data-n="Ewa"]'); host.click("#qo-ok")
    host.wait_for_function("document.querySelectorAll('.chip .x').length===4", timeout=8000)
    check("usunięcie gracza", True)
    pl["Ewa"].wait_for_selector("#nm", timeout=8000)
    check("usunięty gracz widzi ekran pseudonimu", True)
    del pl["Ewa"]

    # ustawienia: kategoria Zwierzęta, 2 impostorów (za dużo przy 4), podpowiedź, 3 min
    host.click('#ocat button[data-c="Zwierzęta"]')
    check("przy 4 graczach „+” nieaktywny, najwyżej 1 impostor", host.is_disabled("#im\\+") and host.inner_text(".step span") == "1")
    shot(host, "2_prowadzacy_lobby")
    r = json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps({"type": "host", "pin": "1213", "cmd": "deal", "g": code, "opt": {"imp": 2}}).encode(), method="POST")).read())
    check("serwer odrzuca 2 impostorów przy 4 graczach", r.get("ok") == 0 and "najwyżej 1" in r.get("error", ""))
    host.click('#ocat button[data-c="Zwierzęta"]'); host.click('#ocat button[data-c="Zwierzęta"]'); time.sleep(1.2)
    host.click("#bdeal"); host.wait_for_selector("#brev")
    check("rozdanie: ekran rundy z czasem", host.query_selector("#tm") is not None)
    shot(host, "3_prowadzacy_runda")

    words, imps = {}, []
    for nm, pg in pl.items():
        pg.wait_for_selector("#card")
        if nm == "Ala": shot(pg, "4_gracz_zakryte")
        pg.click("#card"); time.sleep(0.2)
        t = pg.inner_text("#card")
        if "Jesteś impostorem" in t:
            imps.append(nm); shot(pg, "5_gracz_impostor")
            check("impostor widzi kategorię i podpowiedź", "Zwierzęta" in t and "Podpowiedź" in t)
        else:
            words[nm] = pg.inner_text("#card .word")
            if len(words) == 1: shot(pg, "5_gracz_haslo")
    check("dokładnie jeden impostor", len(imps) == 1)
    check("pozostali mają to samo hasło", len(set(words.values())) == 1 and len(words) == 3)
    # ponowne dotknięcie zakrywa hasło, odświeżenie stanu go nie odsłania
    pg = pl[names[0]]; pg.click("#card"); time.sleep(3)
    check("karta zakryta po ponownym dotknięciu", "Dotknij, aby zobaczyć" in pg.inner_text("#card"))

    # głosowanie na telefonach
    host.click("#bvote"); host.wait_for_selector("text=Kto jest impostorem?")
    crew = [n for n in pl if n not in imps]
    for nm, pg in pl.items():
        pg.wait_for_selector(".vbtn", timeout=8000)
    check("gracz nie widzi siebie na liście", all(nm not in [b.inner_text() for b in pg.query_selector_all(".vbtn")] for nm, pg in pl.items()))
    # pierwszy z drużyny najpierw głosuje źle, potem zmienia głos
    wrong = [n for n in crew if n != crew[0]][0]
    pl[crew[0]].click('.vbtn[data-n="%s"]' % wrong); pl[crew[0]].wait_for_selector("text=Twój głos: %s" % wrong)
    pl[crew[0]].click('.vbtn[data-n="%s"]' % imps[0]); pl[crew[0]].wait_for_selector("text=Twój głos: %s" % imps[0])
    check("zmiana głosu", True)
    for n in crew[1:]:
        pl[n].click('.vbtn[data-n="%s"]' % imps[0])
    shot(pl[crew[1]], "9_gracz_glosowanie")
    host.wait_for_selector("text=3 / 4", timeout=8000)
    check("prowadzący widzi postęp głosowania", True)
    shot(host, "10_prowadzacy_glosowanie")
    r = json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps({"type": "vote", "g": code, "tok": "zly", "target": imps[0]}).encode(), method="POST")).read())
    check("obcy token nie może głosować", r.get("ok") == 0)
    pl[imps[0]].click('.vbtn[data-n="%s"]' % crew[0])
    host.wait_for_selector("text=Wszyscy zagłosowali", timeout=8000)
    host.click("#brev"); host.wait_for_selector(".reveal:not(.vcount)")
    check("prowadzący odkrywa impostora", imps[0] in host.inner_text(".reveal:not(.vcount)"))
    check("werdykt: złapany", "Złapany" in host.inner_text(".verdict"))
    r = json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps({"type": "vote", "g": code, "tok": "x", "target": imps[0]}).encode(), method="POST")).read())
    check("po odkryciu głosowanie zamknięte", r.get("ok") == 0)
    shot(host, "6_prowadzacy_odkrycie")
    if QQ:
        host.wait_for_selector(".score", timeout=8000)
        sc = api("/exec?action=hstate&g=" + code).get("score") or []
        check("punkty: złapany impostor daje punkt pozostałym", {r["name"]: r["pts"] for r in sc} == {n: (0 if n in imps else 1) for n in pl})
    sala.wait_for_selector(".reveal:not(.vcount)", timeout=8000)
    check("ekran dla sali pokazuje wynik rundy", imps[0] in sala.inner_text(".reveal:not(.vcount)") and sala.query_selector(".hbar") is None)
    shot(sala, "6_sala_odkrycie")
    for nm, pg in pl.items(): pg.wait_for_selector(".reveal", timeout=8000)
    check("gracze widzą odkrycie", all(imps[0] in pg.inner_text(".reveal") for pg in pl.values()))
    shot(pl[imps[0]], "7_gracz_odkrycie")

    # tryb Tajniak: wszyscy widzą „Twoje hasło”, jedno hasło inne
    opts(); host.click('#oclue button[data-v="under"]'); host.wait_for_selector('#oclue button.on[data-v="under"]'); time.sleep(0.2)
    host.click("#bdeal"); host.wait_for_selector("#brev")
    ws = {}
    for nm, pg in pl.items():
        pg.wait_for_selector("text=Runda") ; pg.wait_for_selector("#card.cover", timeout=8000)
        pg.click("#card"); time.sleep(0.2)
        t = pg.inner_text("#card"); ws[nm] = pg.inner_text("#card .word")
        check("Tajniak: " + nm + " nie widzi roli impostora", "impostorem" not in t)
    vals = list(ws.values())
    check("Tajniak: dokładnie jedno hasło odmienne", sorted(vals.count(v) for v in set(vals)) == [1, 3])
    st = api("/exec?action=hstate&g=" + code)
    check("ekran prowadzącego nie zdradza hasła w trakcie rundy", "rev" not in st and all(v not in json.dumps(st) for v in set(vals)))

    # panel haseł
    adm = hctx.new_page(); adm.goto(B + "/impo/#admin")
    adm.wait_for_selector("#wlist")
    n0 = len(adm.query_selector_all(".wrow"))
    adm.click("#wnew"); adm.fill("#ecat", "Pomorze"); adm.fill("#eword", "Gdańsk"); adm.fill("#ealt", "Gdynia; Sopot"); adm.click("#esav")
    adm.wait_for_selector(".toast:not(.bad)")
    adm.click("#wbulk"); adm.fill("#bcat", "Pomorze"); adm.fill("#btxt", "Westerplatte\nŻuraw; Brama Wyżynna\nGdańsk"); adm.click("#bsav")
    adm.wait_for_function("document.querySelectorAll('.wrow').length===%d" % (n0 + 3), timeout=8000)
    check("dodano 3 hasła (powtórzenie pominięte)", "pominięto powtórzenia: 1" in adm.inner_text("#toast"))
    adm.select_option("#fcat", "Pomorze"); time.sleep(0.3)
    shot(adm, "8_panel_hasel")
    sheet = api("/__sheet?n=" + urllib.parse.quote("Hasła"))
    check("arkusz: Gdańsk z podobnymi", any(r[:3] == ["Pomorze", "Gdańsk", "Gdynia; Sopot"] for r in sheet))
    # wyłączenie kategorii i rozdanie tylko z niej → błąd
    adm.click("#call"); adm.wait_for_function("document.querySelectorAll('.wrow.off').length===3", timeout=8000)
    check("wyłączenie całej kategorii", True)
    host.click("#brev"); host.wait_for_selector(".reveal")
    opts(); host.click('#ocat button[data-c=""]'); time.sleep(0.2)
    # kategoria Pomorze nie jest widoczna (0 aktywnych) do czasu odświeżenia listy; sprawdzamy przez API
    r = json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps({"type": "host", "pin": "1213", "cmd": "deal", "g": code, "opt": {"cats": ["Pomorze"]}}).encode(), method="POST")).read())
    check("brak aktywnych haseł w kategorii → komunikat", r.get("ok") == 0 and "Brak aktywnych" in r.get("error", ""))

    # tryb online: słowa wpisywane w aplikacji, po ostatnim słowie głosowanie rusza samo
    opts(); host.click('#oturn button[data-v="online"]'); time.sleep(0.2)
    host.click('#olaps button[data-n="2"]'); time.sleep(0.2)
    host.click('#ocat button[data-c="Zwierzęta"]'); time.sleep(0.2)
    host.click("#bdeal"); host.wait_for_selector("#bskip")
    st = api("/exec?action=hstate&g=" + code)
    check("online: kolejność i 8 wypowiedzi (2 kolejki)", len(st["order"]) == 4 and st["total"] == 8)
    for t in range(st["total"]):
        cur = st["order"][t % 4]
        if t == 5:
            host.click("#bskip"); time.sleep(0.5)
        else:
            pg = pl[cur]; pg.wait_for_selector("#cw", timeout=8000)
            others = [o for n, o in pl.items() if n != cur]
            if t == 0:
                check("online: tylko bieżący gracz ma pole na słowo", all(o.query_selector("#cw") is None for o in others))
                shot(pg, "11_gracz_twoja_kolej")
            pg.fill("#cw", "trop%d" % t); pg.press("#cw", "Enter")
            pg.wait_for_function("!document.getElementById('cw')", timeout=8000)
        st = api("/exec?action=hstate&g=" + code)
        if t == 2: shot(host, "12_prowadzacy_online")
    check("online: po ostatnim słowie faza głosowania", st["phase"] == "vote")
    check("online: słowa zapisane, pominięte oznaczone", st["clues"][0] == "trop0" and st["clues"][5] == "—" and len(st["clues"]) == 8)
    pl[names[1]].wait_for_selector(".vbtn", timeout=8000)
    check("online: gracze widzą słowa przy głosowaniu", "trop7" in pl[names[1]].inner_text(".cl"))
    shot(pl[names[1]], "13_gracz_glosowanie_online")
    r = json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps({"type": "clue", "g": code, "tok": "x", "word": "a", "t": 8}).encode(), method="POST")).read())
    check("online: po zakończeniu kolejki słowa nie są przyjmowane", r.get("ok") == 0)
    host.wait_for_selector(".vcount", timeout=8000)
    host.click("#brev"); host.click("#qo-ok"); host.wait_for_selector(".reveal:not(.vcount)")
    # odgadywanie hasła przez impostora (online): najpierw błędnie, potem poprawnie
    def tokof(pg): return pg.evaluate("localStorage.getItem('impo_tok')")
    opts(); host.click('#oclue button[data-v="hint"]'); host.wait_for_selector('#oclue button.on[data-v="hint"]'); time.sleep(0.3)
    for attempt in ("zle", "dobrze"):
        host.click("#bdeal"); host.wait_for_selector("#bskip")
        imp = None
        for nm, pg in pl.items():
            pg.wait_for_selector("#card.cover", timeout=8000); pg.click("#card"); time.sleep(0.2)
            if "Jesteś impostorem" in pg.inner_text("#card"): imp = nm
            else: word = pg.inner_text("#card .word")
        crew = [n for n in pl if n != imp]
        check("odgadywanie (%s): przycisk tylko u impostora" % attempt, pl[imp].query_selector("#gst") is not None and all(pl[n].query_selector("#gst") is None for n in crew))
        pl[imp].click("#gst"); pl[imp].click("#qo-ok")
        pl[imp].wait_for_selector("#gw", timeout=8000)
        pl[crew[0]].wait_for_selector("text=odgaduje hasło", timeout=8000)
        host.wait_for_selector("text=odgaduje hasło", timeout=8000)
        if attempt == "zle": shot(pl[crew[0]], "14_gracz_impostor_odgaduje"); shot(pl[imp], "15_impostor_wpisuje")
        r = json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps({"type": "clue", "g": code, "tok": tokof(pl[crew[0]]), "word": "x", "t": 0}).encode(), method="POST")).read())
        check("odgadywanie (%s): wypowiedzi wstrzymane" % attempt, r.get("ok") == 0)
        pl[imp].fill("#gw", "Nietrafione" if attempt == "zle" else word.lower().replace("ż", "z").replace("ó", "o"))
        pl[imp].press("#gw", "Enter")
        host.wait_for_selector(".verdict", timeout=8000)
        v = host.inner_text(".verdict")
        check("odgadywanie (%s): werdykt" % attempt, ("przegrywa" in v) if attempt == "zle" else ("wygrywa" in v))
        pl[crew[1]].wait_for_selector(".verdict", timeout=8000)
        if attempt == "zle": shot(pl[crew[1]], "16_gracz_wynik_odgadywania")
    r = json.loads(urllib.request.urlopen(urllib.request.Request(B + "/exec", data=json.dumps({"type": "guess", "step": "start", "g": code, "tok": tokof(pl[imp])}).encode(), method="POST")).read())
    check("po odkryciu nie można ponownie odgadywać", r.get("ok") == 0)

    # tryb „aplikacja wskazuje”: przycisk „Gotowe” przekazuje kolejkę
    opts(); host.click('#oturn button[data-v="show"]'); time.sleep(0.2); host.click('#olaps button[data-n="1"]'); time.sleep(0.2)
    host.click("#bdeal"); host.wait_for_selector("#bskip")
    st = api("/exec?action=hstate&g=" + code); cur = st["order"][0]
    pl[cur].wait_for_selector("#cwn", timeout=8000); pl[cur].click("#cwn")
    nxt = st["order"][1]; pl[nxt].wait_for_selector("#cwn", timeout=8000)
    check("wskazywanie: kolejka przechodzi do następnej osoby", api("/exec?action=hstate&g=" + code)["turn"] == 1)
    check("wskazywanie: brak pola na słowo", pl[nxt].query_selector("#cw") is None)
    host.click("#brev"); host.wait_for_selector(".reveal:not(.vcount)")

    # zakończenie gry
    host.click("#bend"); host.click("#qo-ok"); host.wait_for_selector("text=jest zakończona")
    sala.wait_for_selector("text=jest zakończona", timeout=8000)
    check("ekran dla sali po zakończeniu gry", True)
    pl["Ala"].wait_for_selector("text=Nie ma takiej gry", timeout=8000)
    check("po zakończeniu gracze widzą komunikat", True)
    br.close()

bad = [n for n, ok in results if not ok]
print("\n%d/%d OK" % (len(results) - len(bad), len(results)))
sys.exit(1 if bad else 0)
