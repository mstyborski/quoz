#!/usr/bin/env python3
"""Sprawdza, czy wzory wyświetlane ($$…$$) w opowieściach mieszczą się na ekranie telefonu.

Każdy wzór jest składany przez KaTeX z vendor/katex w Chromium (Playwright) w kolumnie
o szerokości opowieści na telefonie 360 px (360 − 2·14 marginesu strony − 2·18 karty − 2 ramka
= 294 px, czcionka 16 px). Wypisuje wzory szersze od limitu (z tolerancją 1 px na zaokrąglenia).

Użycie (z katalogu matura/):
    python3 narzedzia/szerokosc_wzorow.py data/opowiesci/PP-*.md
    python3 narzedzia/szerokosc_wzorow.py --limit 294 data/opowiesci/PR-2025-05.md
Kod wyjścia 1, gdy któryś wzór jest za szeroki. Dłuższe wzory dzielimy w `aligned`.
"""
import argparse, os, re, sys, tempfile
from playwright.sync_api import sync_playwright

KORZEN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KATEX = os.path.join(KORZEN, 'vendor', 'katex')


def wzory(sciezki):
    for p in sciezki:
        tekst = open(p, encoding='utf-8').read()
        for blok in re.split(r'^## ', tekst, flags=re.M)[1:]:
            naglowek, _, tresc = blok.partition('\n')
            for m in re.finditer(r'\$\$(.+?)\$\$', tresc, flags=re.S):
                yield os.path.basename(p), naglowek.strip(), m.group(1).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--limit', type=int, default=294)
    ap.add_argument('pliki', nargs='+')
    a = ap.parse_args()
    lista = list(wzory(a.pliki))
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="file://{KATEX}/katex.min.css"><script src="file://{KATEX}/katex.min.js"></script>
<style>body{{font-family:Roboto,Arial,sans-serif;font-size:16px}}#c{{width:{a.limit}px}}</style></head>
<body><div id="c"></div></body></html>"""
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as f:
        f.write(html)
        strona = f.name
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 360, 'height': 800})
        pg.goto('file://' + strona)
        szer = pg.evaluate("""(arr) => { const c = document.getElementById('c');
            return arr.map(t => { c.innerHTML = ''; const d = document.createElement('div'); c.appendChild(d);
              try { katex.render(t, d, {displayMode: true, throwOnError: true}); } catch (e) { return -1; }
              const k = d.querySelector('.katex-display'); k.style.overflowX = 'auto'; return k.scrollWidth; }); }""",
            [w[2] for w in lista])
        b.close()
    os.unlink(strona)
    zle = [(s, w) for s, w in zip(szer, lista) if s > a.limit + 1 or s < 0]
    for s, (plik, zad, tex) in zle:
        print(f"{'błąd' if s < 0 else s}\t{plik}\t{zad}\t{tex[:100]}")
    print(f'za szerokie lub błędne: {len(zle)} z {len(lista)}')
    sys.exit(1 if zle else 0)


if __name__ == '__main__':
    main()
