#!/usr/bin/env python3
"""Q Matura: budowanie bazy zadań.

Źródło prawdy: matura/data/arkusze/<ID>.json, jeden plik na arkusz:
    {"arkusz": {"id", "nazwa", "poziom", "pkt", "kolejnosc"?}, "tasks": [ {...zadanie...}, ... ]}
Wynik:
    matura/data/katalog.json  – lekkie metadane wszystkich zadań (statystyki, mapa, dobór zadań, tematy) i skróty
                                plików do odświeżania pamięci przeglądarki; strona pobiera go przy każdym starcie;
    matura/data/content.json  – rdzeń bez zadań (wymagania, rady, cytaty…), z aktualną listą arkuszy i indeksem.
Pełna treść zadania (polecenie, odpowiedzi, diagnozy, rozwiązanie) jest pobierana dopiero przy rozwiązywaniu,
po jednym pliku arkusza, więc liczba zadań w bazie praktycznie nie wpływa na szybkość aplikacji.
Przy migracji na własny serwer pliki arkuszy wczytuje się wprost do tabeli tasks(id, arkusz, dane JSON).

Użycie:  python3 matura/narzedzia/buduj.py            (buduje i sprawdza; kod wyjścia 1 przy błędach)
         python3 matura/narzedzia/buduj.py --sprawdz  (tylko sprawdza, nic nie zapisuje)
"""
import glob, hashlib, json, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA = os.path.join(ROOT, 'matura', 'data')
ONLY_CHECK = '--sprawdz' in sys.argv
TYPES = {'wybor', 'pf', 'uzupelnij', 'krotka', 'otwarte'}
KAT_COLS = ['id', 'arkusz', 'poziom', 'nr', 'typ', 'pkt', 'wym_ogolne', 'wym_szczegolowe', 'latwosc_cke', 'blizniak_od', 'tp', 'latwosc_est', 'op', 'pz']
errors, warns = [], []


def err(tid, msg): errors.append(f'{tid}: {msg}')
def warn(tid, msg): warns.append(f'{tid}: {msg}')
def h8(b): return hashlib.sha1(b).hexdigest()[:10]


def math_segments(s):
    """Wyrażenia $…$ i $$…$$ z tekstu (do sprawdzenia w KaTeX)."""
    out, i = [], 0
    s = s.replace('\\$', '')
    while True:
        a = s.find('$', i)
        if a < 0: break
        disp = s.startswith('$$', a)
        b = s.find('$$' if disp else '$', a + (2 if disp else 1))
        if b < 0: out.append((None, s[a:a + 40])); break
        out.append((disp, s[a + (2 if disp else 1):b]))
        i = b + (2 if disp else 1)
    return out


def texts(t):
    """Wszystkie pola tekstowe zadania, w których może być LaTeX."""
    for k in ('tresc', 'wstep', 'rozwiazanie', 'opowiesc', 'odpowiedz'):
        if isinstance(t.get(k), str): yield k, t[k]
    for k, v in (t.get('opcje') or {}).items():
        if not v.lstrip().startswith('<svg'): yield f'opcje.{k}', v
    for k, v in (t.get('bledy') or {}).items(): yield f'bledy.{k}', v
    for i, v in enumerate(t.get('hint') or []): yield f'hint.{i}', v
    for i, v in enumerate(t.get('stwierdzenia') or []): yield f'stwierdzenia.{i}', v
    for i, l in enumerate(t.get('luki') or []): yield f'luki.{i}', l.get('etykieta', '')
    for i, s in enumerate(t.get('schemat') or []): yield f'schemat.{i}', s.get('kryterium', '')
    for i, v in enumerate(t.get('uwagi') or []): yield f'uwagi.{i}', v
    for grp in ('bledy_pf', 'bledy_luk'):
        for k, v in (t.get(grp) or {}).items():
            if isinstance(v, dict):
                for kk, vv in v.items(): yield f'{grp}.{k}.{kk}', vv
            else: yield f'{grp}.{k}', v


def check_task(t, ark, WYM, seen):
    tid = t.get('id', '?')
    for k in ('id', 'arkusz', 'poziom', 'nr', 'typ', 'pkt', 'tresc', 'wym_szczegolowe', 'rozwiazanie'):
        if t.get(k) in (None, '', []): err(tid, f'brak pola {k}')
    if tid in seen: err(tid, 'powtórzony identyfikator')
    seen.add(tid)
    if t.get('arkusz') != ark: err(tid, f'arkusz {t.get("arkusz")} ≠ plik {ark}')
    if t.get('typ') not in TYPES: err(tid, f'nieznany typ {t.get("typ")}')
    for c in t.get('wym_szczegolowe') or []:
        if c not in WYM and not c.startswith('SP-'): err(tid, f'nieznane wymaganie {c}')   # SP-… = wymagania ze szkoły podstawowej
    typ = t.get('typ')
    if typ == 'wybor':
        op = t.get('opcje') or {}
        if len(op) < 2: err(tid, 'za mało opcji')
        if t.get('poprawna') not in op: err(tid, f'poprawna {t.get("poprawna")} spoza opcji')
        for k in (t.get('bledy') or {}):
            if k not in op or k == t.get('poprawna'): err(tid, f'diagnoza błędu dla złej opcji {k}')
        if not t.get('bledy'): warn(tid, 'brak diagnoz błędnych odpowiedzi')
    if typ == 'pf':
        st, pp = t.get('stwierdzenia') or [], t.get('poprawna') or ''
        if len(st) != len(pp) or set(pp) - set('PF'): err(tid, f'poprawna „{pp}” nie pasuje do {len(st)} stwierdzeń')
    if typ in ('uzupelnij', 'krotka'):
        for i, l in enumerate(t.get('luki') or []):
            if not l.get('akceptowane'): err(tid, f'luka {i + 1} bez akceptowanych odpowiedzi')
        if not t.get('luki'): err(tid, 'brak luk')
    if typ == 'otwarte':
        sch = t.get('schemat') or []
        if not sch: err(tid, 'brak schematu oceniania')
        elif max(s.get('pkt', 0) for s in sch) != t.get('pkt'): err(tid, 'najwyższy próg schematu ≠ pkt zadania')
    for grp, n in (('bledy_pf', len(t.get('stwierdzenia') or [])), ('bledy_luk', len(t.get('luki') or []))):
        for k in (t.get(grp) or {}):
            if not (str(k).isdigit() and 1 <= int(k) <= n): err(tid, f'{grp}: klucz {k} spoza 1–{n} (numeracja od 1)')
    if len(t.get('hint') or []) < 2 and not t.get('blizniak_od'): warn(tid, 'mniej niż dwie podpowiedzi')
    if t.get('rysunek') and not t['rysunek'].lstrip().startswith('<svg'): err(tid, 'rysunek musi być SVG')


def hsh(s):
    """Skrót treści zgodny z hsh() w index.html (djb2 na jednostkach UTF-16, zapis w systemie 36): znacznik „sprawdzone” traci ważność po zmianie opowieści."""
    b = s.encode('utf-16-le'); h = 5381
    for i in range(0, len(b), 2):
        h = (h * 33 + (b[i] | b[i + 1] << 8)) & 0xFFFFFFFF
    d = '0123456789abcdefghijklmnopqrstuvwxyz'; r = ''
    while True:
        r = d[h % 36] + r; h //= 36
        if not h: return r


def opowiesci():
    """Rozwiązania-opowieści z matura/data/opowiesci/<ARKUSZ>.md: sekcje „## <id zadania>”, treść w Markdown z KaTeX."""
    out = {}
    for fp in sorted(glob.glob(os.path.join(DATA, 'opowiesci', '*.md'))):
        if os.path.basename(fp) == 'README.md': continue
        cur = None
        for line in open(fp, encoding='utf-8').read().splitlines():
            m = re.match(r'^##\s+(\S+)\s*$', line)
            if m:
                cur = m.group(1)
                if cur in out: err(cur, 'opowieść zapisana dwa razy')
                out[cur] = []
            elif cur: out[cur].append(line)
    return {k: '\n'.join(v).strip() for k, v in out.items() if '\n'.join(v).strip()}


def katex_check(items):
    """Renderuje wszystkie wzory w KaTeX (node + vendor/katex); zwraca listę błędów."""
    js = r"""
const k=require(process.argv[1]);let d='';process.stdin.on('data',c=>d+=c).on('end',()=>{const out=[];
for(const [tid,f,disp,tex] of JSON.parse(d)){try{k.renderToString(tex,{throwOnError:true,displayMode:!!disp,strict:false})}catch(e){out.push(tid+' '+f+': '+String(e.message).slice(0,140))}}
process.stdout.write(JSON.stringify(out))})"""
    r = subprocess.run(['node', '-e', js, os.path.join(ROOT, 'vendor', 'katex', 'katex.min.js')],
                       input=json.dumps(items), capture_output=True, text=True)
    if r.returncode: return ['KaTeX: ' + r.stderr[:300]]
    return json.loads(r.stdout or '[]')


def main():
    core = json.load(open(os.path.join(DATA, 'content.json'), encoding='utf-8'))
    WYM, TOPICS = core.get('wym', {}), core.get('tematy', [])
    if 'tasks' in core:  # stary format (jeden plik): przenieś zadania do plików arkuszy
        sys.exit('content.json zawiera jeszcze zadania; najpierw podziel go narzędziem podziel.py')
    files = sorted(glob.glob(os.path.join(DATA, 'arkusze', '*.json')))
    OPOW = opowiesci(); OPOW_ALL = dict(OPOW)
    seen, sheets, rows, mathq, hashes = set(), [], [], [], {}
    # zadania spoza podstawy z 2024 r. (sekcja „Powrót do przeszłości”); źródłem jest poza.json, a kolumna pz katalogu wskazuje temat
    POZA = json.load(open(os.path.join(DATA, 'poza.json'), encoding='utf-8'))
    PZ = {z: tp['id'] for tp in POZA['tematy'] for z in tp['z']}
    if len(PZ) != sum(len(tp['z']) for tp in POZA['tematy']): err('poza.json', 'zadanie wpisane w dwóch miejscach')
    for tp in POZA['tematy']:
        for f in ('n', 'o'):
            for disp, tex in math_segments(tp[f]):
                if disp is None: err('poza.json', f'{tp["id"]}: niezamknięty znak $ przy „{tex}”')
                else: mathq.append(['poza ' + tp['id'], f, disp, tex])
    topic_re = [(tp['id'], re.compile(tp['k'], re.I) if tp.get('k') else None) for tp in TOPICS]
    for fp in files:
        raw = open(fp, 'rb').read()
        doc = json.loads(raw)
        meta, tasks = doc['arkusz'], doc['tasks']
        zm = False   # dołącz opowieści (źródło: data/opowiesci/*.md) do pliku arkusza
        for t in tasks:
            o = OPOW.pop(t.get('id'), None)
            if t.get('opowiesc') != o:
                zm = True
                if o: t['opowiesc'] = o
                else: t.pop('opowiesc', None)
        if zm:
            raw = json.dumps(doc, ensure_ascii=False, indent=1).encode('utf-8')
            if not ONLY_CHECK: open(fp, 'wb').write(raw)
        ark = os.path.basename(fp)[:-5]
        if meta.get('id') != ark: err(ark, f'arkusz.id {meta.get("id")} ≠ nazwa pliku')
        hashes[ark] = h8(raw)
        sheets.append(meta)
        pk = 0
        for t in tasks:
            check_task(t, ark, WYM, seen)
            if not t.get('blizniak_od'): pk += t.get('pkt', 0)
            for f, s in texts(t):
                for disp, tex in math_segments(s):
                    if disp is None: err(t['id'], f'{f}: niezamknięty znak $ przy „{tex}”')
                    else: mathq.append([t['id'], f, disp, tex])
            txt = (t.get('tresc') or '') + ' ' + (t.get('wstep') or '')
            tp = [tid for tid, rx in topic_re if rx and rx.search(txt)]
            rows.append([t['id'], t['arkusz'], t['poziom'], t['nr'], t['typ'], t['pkt'], t.get('wym_ogolne') or [],
                         t['wym_szczegolowe'], t.get('latwosc_cke'), t.get('blizniak_od'), tp, t.get('latwosc_est'), hsh(t['opowiesc']) if t.get('opowiesc') else None, None if t['id'] in POZA['zostaja'] else PZ.get(t.get('blizniak_od') or t['id'])])
            if not {t['id'], t.get('blizniak_od')} & {*PZ, *POZA['zostaja']} and any(re.search(r'poza podstaw|poza (zakres|podstawę)|nie występuje w podstawie', u) for u in t.get('uwagi') or []):
                warn(t['id'], 'uwaga mówi o zagadnieniu spoza podstawy, a zadania nie ma w poza.json')
        if meta.get('pkt') and pk != meta['pkt']: warn(ark, f'suma punktów {pk} ≠ {meta["pkt"]} z nagłówka arkusza')
    for z in [*PZ, *POZA['zostaja']]:
        if z not in seen: err('poza.json', f'nieznane zadanie {z}')
    for k in OPOW: err(k, 'opowieść do nieistniejącego zadania (data/opowiesci)')
    ruch_js = open(os.path.join(ROOT, 'matura', 'ruch.js'), encoding='utf-8').read()   # ruchome rysunki „@ruch nazwa”
    for tid, txt in OPOW_ALL.items():
        for n in re.findall(r'^@ruch\s+([\w-]+)\s*$', txt, re.M):
            if f"F['{n}']" not in ruch_js: err(tid, f'nieznany ruchomy rysunek @ruch {n} (matura/ruch.js)')
    for c, s in WYM.items():   # treść wymagań (dymek kodu przy zadaniu) też zawiera wzory
        for disp, tex in math_segments(s):
            if disp is None: err('wym ' + c, f'niezamknięty znak $ przy „{tex}”')
            else: mathq.append(['wym ' + c, 'wym', disp, tex])
        if re.search('[\U0001D400-\U0001D7FF]', s): err('wym ' + c, 'znaki matematyczne Unicode skopiowane z PDF – zapisz wzór w LaTeX')
    WYMK = core.get('wymk', {})   # krótkie nazwy wymagań (krok wstecz, Postępy, raport prowadzącego)
    for c in WYM:
        if not WYMK.get(c): err('content.json', f'brak krótkiej nazwy wymagania {c} w „wymk”')
    for c in WYMK:
        if c not in WYM: err('content.json', f'krótka nazwa nieznanego wymagania {c} w „wymk”')
    G = {}
    zal = os.path.join(DATA, 'zaleznosci.csv')   # graf zależności wymagań: kod;fundament;zrodlo;uwaga
    if os.path.exists(zal):
        for i, line in enumerate(open(zal, encoding='utf-8-sig').read().splitlines()):
            p = [x.strip() for x in line.split(';')]
            if not line.strip() or (i == 0 and p[0].lower() == 'kod'): continue
            if len(p) < 2 or not p[1]: err('zaleznosci.csv', f'wiersz {i + 1}: brak fundamentu'); continue
            for c in p[:2]:
                if c not in WYM: err('zaleznosci.csv', f'wiersz {i + 1}: nieznany kod wymagania {c}')
            G.setdefault(p[0], set()).add(p[1])
        stan = {}
        def petla(u, droga):
            stan[u] = 1
            for v in G.get(u, ()):
                if stan.get(v) == 1: return droga + [u, v]
                if not stan.get(v):
                    r = petla(v, droga + [u])
                    if r: return r
            stan[u] = 2
        for u in list(G):
            if not stan.get(u):
                r = petla(u, [])
                if r: err('zaleznosci.csv', 'pętla zależności: ' + ' → '.join(r)); break
    met = os.path.join(DATA, 'metody.json')   # tryb „Rozpoznaj metodę”: pary zadań mylonych przez uczniów
    if os.path.exists(met):
        M = json.load(open(met, encoding='utf-8'))
        ids, pary, byl = set(r[0] for r in rows), {p['id']: p for p in M.get('pary', [])}, set()
        for p in pary.values():
            if p.get('poziom') not in ('PP', 'PR'): err('metody.json', f'para {p["id"]}: poziom musi być PP albo PR')
            for disp, tex in math_segments(p.get('kontrast', '')): mathq.append(['metody ' + p['id'], 'kontrast', disp, tex])
        for z in M.get('zadania', []):
            k = 'metody ' + z.get('z', '?')
            if z.get('z') not in ids: err(k, 'nieznane zadanie')
            if z.get('p') not in pary: err(k, f'nieznana para {z.get("p")}')
            if z.get('s') not in ('a', 'b'): err(k, 'strona pary s musi być a albo b')
            if (z.get('z'), z.get('p')) in byl: err(k, 'zadanie powtórzone w tej samej parze')
            byl.add((z.get('z'), z.get('p')))
            zle = z.get('zle') or []
            if len(zle) != 3 or not all(x.get('t') and x.get('d') for x in zle): err(k, 'potrzebne trzy błędne kroki z diagnozą (t, d)')
            if not z.get('ok') or not z.get('bo'): err(k, 'brak trafnego kroku (ok) albo uzasadnienia (bo)')
            for f, s in [('ok', z.get('ok', '')), ('bo', z.get('bo', ''))] + [(f'zle{i}', x.get('t', '') + ' ' + x.get('d', '')) for i, x in enumerate(zle)]:
                for disp, tex in math_segments(s):
                    if disp is None: err(k, f'{f}: niezamknięty znak $ przy „{tex}”')
                    else: mathq.append([k, f, disp, tex])
        lv = {r[0]: r[2] for r in rows}   # zadanie PR w parze PP widzą tylko uczniowie poziomu rozszerzonego
        for p in pary:
            for s in 'ab':
                if not any(z.get('p') == p and z.get('s') == s and (pary[p].get('poziom') == 'PR' or lv.get(z.get('z')) == 'PP') for z in M.get('zadania', [])):
                    err('metody.json', f'para {p}: brak zadań po stronie {s} na poziomie {pary[p].get("poziom")}')
    errors.extend(katex_check(mathq))
    sheets.sort(key=lambda m: (m.get('kolejnosc', 99), m['id']))
    print(f'Arkusze: {len(files)}, zadania: {len(rows)}, wzory sprawdzone w KaTeX: {len(mathq)}')
    for w in warns[:40]: print('  uwaga:', w)
    if len(warns) > 40: print(f'  … i {len(warns) - 40} kolejnych uwag')
    if errors:
        print(f'\nBŁĘDY ({len(errors)}):'); [print('  ', e) for e in errors]
        sys.exit(1)
    if ONLY_CHECK: print('Sprawdzanie zakończone bez błędów.'); return
    ids = set(r[0] for r in rows)
    idx = core.get('indeks')
    if idx and 'w_aplikacji' in idx['kol']:
        ci = idx['kol'].index('w_aplikacji')
        for r in idx['wiersze']: r[ci] = 1 if r[0] in ids else r[ci]
    core['arkusze'] = [{k: v for k, v in m.items() if k != 'kolejnosc'} for m in sheets]
    core['zal'] = {k: sorted(v) for k, v in sorted(G.items())}   # graf dla aplikacji: wymaganie → bezpośrednie fundamenty (źródłem jest zaleznosci.csv)
    core['poza'] = [{k: tp[k] for k in ('id', 'n', 'o')} for tp in POZA['tematy']]   # tematy sekcji „Powrót do przeszłości” (źródłem jest poza.json)
    core_raw = json.dumps(core, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    open(os.path.join(DATA, 'content.json'), 'wb').write(core_raw)
    kat = {'wersja': 1, 'rdzen': h8(core_raw), 'pliki': hashes, 'kol': KAT_COLS, 'zadania': rows}
    open(os.path.join(DATA, 'katalog.json'), 'w', encoding='utf-8').write(json.dumps(kat, ensure_ascii=False, separators=(',', ':')))
    print(f'Zapisano katalog.json ({os.path.getsize(os.path.join(DATA, "katalog.json")) // 1024} kB) i content.json ({len(core_raw) // 1024} kB).')


if __name__ == '__main__':
    main()
