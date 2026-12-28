# Q Matura: dotknięcie środka każdej odpowiedzi A–D wybiera właśnie ją (wszystkie zadania zamknięte, sześć szerokości ekranu).
# Niewidoczne pola wzorów KaTeX wystają poza przycisk i potrafiły przejąć dotknięcie sąsiedniej odpowiedzi.
# Użycie: python3 tests/e2e_matura_opcje.py [http://localhost:8794]
import json, sys, urllib.request
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8794'
def api(o):
    return json.loads(urllib.request.urlopen(urllib.request.Request(BASE + '/exec', data=json.dumps(o).encode(), method='POST')).read())
urllib.request.urlopen(BASE + '/__reset').read()
kod = api({'type': 'admin', 'pin': '1213', 'op': 'add', 'name': 'Ewa Rozszerzona', 'level': 'PR'})['code']
JS = '''()=>{const T=TASKS.filter(t=>t.typ==='wybor'),R=[],h=document.createElement('div');h.className='card';h.style.cssText='position:relative;z-index:99';M.innerHTML='';M.appendChild(h);
 for(const t of T){h.innerHTML=`<div class="opts${t.szerokie?' w':''}">${Object.entries(t.opcje).map(([k,v])=>`<button class="o" data-k="${k}"><b>${k}.</b> ${v}</button>`).join('')}</div>`;rend(h);
  for(const b of h.querySelectorAll('.o')){const r=b.getBoundingClientRect(),e=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);if(!e||!b.contains(e))R.push(t.id+' '+b.dataset.k)}}
 return [T.length,R]}'''
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 420, 'height': 3000})
    pg.route('https://fonts.googleapis.com/**', lambda r: r.abort())
    pg.goto(BASE + '/matura/?k=' + kod.replace('-', '')); pg.wait_for_selector('#code'); pg.click('#go'); pg.wait_for_selector('[data-q="1"]')
    pg.evaluate("need(TASKS.filter(t=>t.typ==='wybor').map(t=>t.id)).then(()=>document.fonts.ready).then(()=>1)")
    for w in (320, 360, 390, 420, 600, 1280):
        pg.set_viewport_size({'width': w, 'height': 3000}); n, zle = pg.evaluate(JS)
        if not n or zle: raise AssertionError(f'{w} px: dotknięcie trafia w inną odpowiedź: {zle}')
        print(f'ok   {w} px: {n} zadań zamkniętych, każda odpowiedź reaguje na dotknięcie')
    b.close()
