#!/usr/bin/env python3
"""Q Koło: zamiana zadań z plików LaTeX na tekst do wczytania w panelu (Spotkania → „Wczytaj zadania”).

Czyta środowiska jak w materiałach kółka:
  \\begin{zadanie}{2.1}{\\podst} … \\podpowiedz{…} … \\end{zadanie}
  \\begin{rozwiazanie} … \\end{rozwiazanie}      (należy do poprzedniego zadania)
Poziom: \\podst lub \\zp → 1, \\rozsz lub \\zr → 2, \\gwiazd lub \\zg → 3.
Odpowiedź do automatycznego sprawdzania: \\odpowiedz{226} w zadaniu albo w rozwiązaniu (w PDF-ie można zdefiniować
\\newcommand{\\odpowiedz}[1]{} – wtedy nic się nie drukuje). Bez niej zadanie jest otwarte („Mam rozwiązanie”).
Wybór ABCD: \\opcje{…}{…}{…} w zadaniu i \\odpowiedz{B}.
Rysunki TikZ: gdy w systemie są pdflatex i pdftocairo, każdy rysunek staje się obrazkiem SVG wpisanym w treść;
inaczej w treści zostaje znacznik [rysunek] i ostrzeżenie.
Wzory zostają w LaTeX-u (aplikacja pokazuje je przez KaTeX). Proste makra bez argumentów z \\newcommand są rozwijane.

Użycie:
  python3 kolo/narzedzia/tex2kolo.py plik.tex [plik2.tex …] > zadania.txt
  python3 kolo/narzedzia/tex2kolo.py --test            (sprawdzenie na wbudowanym przykładzie)
"""
import base64
import os
import re
import shutil
import subprocess
import sys
import tempfile

POZIOM = {'podst': 1, 'zp': 1, 'rozsz': 2, 'zr': 2, 'gwiazd': 3, 'zg': 3}
WARN = []


def group(s, i):
    """Zwraca (treść, indeks za nawiasem) dla grupy {…} zaczynającej się na pozycji i (spacje pomijane)."""
    while i < len(s) and s[i] in ' \t\n':
        i += 1
    if i >= len(s) or s[i] != '{':
        return None, i
    d, j = 0, i
    while j < len(s):
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == '{':
            d += 1
        elif c == '}':
            d -= 1
            if d == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError('Niedomknięty nawias klamrowy')


def take_cmd(s, name, nargs=1):
    """Wyjmuje z tekstu wszystkie wystąpienia \\name{…}… i zwraca (tekst bez nich, lista list argumentów)."""
    out, found, i = [], [], 0
    pat = re.compile(r'\\' + name + r'(?![A-Za-z])')
    while True:
        m = pat.search(s, i)
        if not m:
            out.append(s[i:])
            break
        out.append(s[i:m.start()])
        j, args = m.end(), []
        for _ in range(nargs):
            a, j = group(s, j)
            if a is None:
                break
            args.append(a)
        found.append(args)
        i = j
    return ''.join(out), found


def macros(src):
    """Makra bez argumentów: \\newcommand{\\X}{…} lub \\newcommand\\X{…}."""
    m = {}
    for mm in re.finditer(r'\\(?:re)?newcommand\*?\s*\{?\\([A-Za-z]+)\}?\s*(?=\{)', src):
        body, _ = group(src, mm.end())
        if body is not None and '#' not in body:
            m[mm.group(1)] = body
    return m


def tikz_svg(code, preamble):
    if not (shutil.which('pdflatex') and shutil.which('pdftocairo')):
        WARN.append('Brak pdflatex lub pdftocairo – rysunek TikZ zastąpiłem znacznikiem [rysunek].')
        return '[rysunek]'
    doc = ('\\documentclass[border=2pt]{standalone}\n\\usepackage[T1]{fontenc}\\usepackage[utf8]{inputenc}\\usepackage{amsmath,amssymb,tikz}\n'
           + preamble + '\n\\begin{document}\n' + code + '\n\\end{document}\n')
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, 'r.tex'), 'w', encoding='utf-8').write(doc)
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'r.tex'], cwd=d, capture_output=True)
        if r.returncode:
            WARN.append('Rysunek TikZ nie skompilował się – w treści jest znacznik [rysunek].')
            return '[rysunek]'
        subprocess.run(['pdftocairo', '-svg', 'r.pdf', 'r.svg'], cwd=d, check=True)
        svg = open(os.path.join(d, 'r.svg'), 'rb').read()
    return '![rysunek](data:image/svg+xml;base64,' + base64.b64encode(svg).decode() + ')'


def to_md(t, mac, preamble=''):
    """LaTeX tekstowy → markdown z wzorami w LaTeX-u (KaTeX)."""
    t = re.sub(r'(?<!\\)%.*', '', t)
    for _ in range(3):
        for k, v in mac.items():
            t = re.sub(r'\\' + k + r'(?![A-Za-z])\s?', lambda _m, v=v: v, t)
    t = re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', lambda m: tikz_svg(m.group(0), preamble), t, flags=re.S)
    t = re.sub(r'\\begin\{center\}|\\end\{center\}', '', t)
    # wzory wystawione
    t = re.sub(r'\\begin\{(equation|align|gather)\*?\}(.*?)\\end\{\1\*?\}',
               lambda m: '\n$$' + ('\\begin{aligned}' + m.group(2) + '\\end{aligned}' if m.group(1) == 'align' else m.group(2)) + '$$\n', t, flags=re.S)
    t = re.sub(r'\\\[(.*?)\\\]', lambda m: '\n$$' + m.group(1).strip() + '$$\n', t, flags=re.S)
    # listy
    num = [0]

    def lst(m):
        kind, body = m.group(1), m.group(2)
        items = re.split(r'\\item\s*(?:\[[^\]]*\])?', body)[1:]
        return '\n' + '\n'.join(('%d. ' % (k + 1) if kind == 'enumerate' else '- ') + ' '.join(x.split()) for k, x in enumerate(items)) + '\n'
    for _ in range(2):
        t = re.sub(r'\\begin\{(enumerate|itemize)\}(?:\[[^\]]*\])?(.*?)\\end\{\1\}', lst, t, flags=re.S)
    del num
    for cmd, md in (('emph', '*'), ('textit', '*'), ('textbf', '**')):
        while True:
            m = re.search(r'\\' + cmd + r'\{', t)
            if not m:
                break
            a, j = group(t, m.end() - 1)
            t = t[:m.start()] + md + a + md + t[j:]
    t = re.sub(r'\\hfill\s*\$\\square\$|\\qed\b|\\hfill', '', t)
    t = re.sub(r'\\(label|ref|index)\{[^}]*\}', '', t)
    t = re.sub(r'\\(smallskip|medskip|bigskip|noindent|par)\b', '\n', t)
    # cudzysłowy i myślniki poza wzorami
    parts = re.split(r'(\$\$.*?\$\$|\$[^$]*\$|\\\(.*?\\\))', t, flags=re.S)
    for k in range(0, len(parts), 2):
        p = parts[k].replace('\\\\', '\n').replace('---', '—').replace('--', '–').replace(',,', '„').replace("''", '”').replace('~', '\u00a0')
        p = p.replace('\\ldots', '…').replace('\\dots', '…').replace('\\%', '%').replace('\\&', '&')
        parts[k] = p
    for k in range(1, len(parts), 2):
        parts[k] = parts[k].replace('~', '\\ ')
    t = ''.join(parts)
    lines = [re.sub(r'[ \t]+', ' ', x).strip() for x in t.split('\n')]
    out, blank = [], False
    for x in lines:
        if not x:
            if out and not blank:
                out.append('')
            blank = True
        else:
            out.append(x)
            blank = False
    return '\n'.join(out).strip()


def convert(src, name=''):
    mac = macros(src)
    pre = '\n'.join(re.findall(r'^\\(?:usetikzlibrary|newcommand|def).*$', src, flags=re.M))
    body = src.split('\\begin{document}', 1)[-1]
    tasks = []
    for m in re.finditer(r'\\begin\{(zadanie|rozwiazanie)\}', body):
        kind, i = m.group(1), m.end()
        end = body.find('\\end{' + kind + '}', i)
        if end < 0:
            raise ValueError('Niedomknięte środowisko %s (%s)' % (kind, name))
        if kind == 'zadanie':
            nr, j = group(body, i)
            lv, j2 = group(body, j)
            if lv is None:
                j2 = j
            inner = body[j2:end]
            inner, hints = take_cmd(inner, 'podpowiedz')
            inner, hints2 = take_cmd(inner, 'wskazowka')
            inner, ans = take_cmd(inner, 'odpowiedz')
            inner, opts = take_cmd(inner, 'opcje', 8)
            lvl = 1
            for k, v in POZIOM.items():
                if lv and re.search(r'\\' + k + r'(?![A-Za-z])', lv):
                    lvl = v
            tasks.append({'tytul': 'Zadanie ' + (nr or '').strip() if nr else 'Zadanie', 'tresc': to_md(inner, mac, pre),
                          'wsk': [to_md(h[0], mac, pre) for h in hints + hints2 if h], 'ans': ans[0][0].strip() if ans and ans[0] else '',
                          'opcje': [to_md(o, mac, pre) for o in (opts[0] if opts else [])], 'poziom': lvl, 'rozw': ''})
        else:
            if not tasks:
                WARN.append('Rozwiązanie przed pierwszym zadaniem (%s) – pominięte.' % name)
                continue
            inner, ans = take_cmd(body[i:end], 'odpowiedz')
            if ans and ans[0] and not tasks[-1]['ans']:
                tasks[-1]['ans'] = ans[0][0].strip()
            tasks[-1]['rozw'] = to_md(inner, mac, pre)
    return tasks


def render(tasks):
    out = []
    for t in tasks:
        out.append('## ' + t['tytul'])
        out.append(t['tresc'])
        for k, o in enumerate(t['opcje']):
            out.append('%s) %s' % ('ABCDEFGH'[k], ' '.join(o.split())))
        if t['ans']:
            a = t['ans'].strip().strip('$').strip()
            out.append('Odpowiedź: ' + a)
        out.append('Poziom: %d' % t['poziom'])
        for w in t['wsk']:
            out.append('Wskazówka: ' + w)
        if t['rozw']:
            out.append('Rozwiązanie: ' + t['rozw'])
        out.append('')
    return '\n'.join(out)


TEST = r"""
\newcommand{\NWD}{\operatorname{NWD}}
\begin{document}
\begin{zadanie}{2.1}{\podst}
Ile cyfr ma najmniejsza liczba naturalna, której suma cyfr jest równa~$2026$?
\podpowiedz{Im mniej cyfr, tym mniejsza liczba. Ile co najwyżej wnosi jedna cyfra do sumy?}
\odpowiedz{226}
\end{zadanie}

\begin{rozwiazanie}
Cyfra wnosi co najwyżej $9$, a~$2026=9\cdot225+1$, więc
\[
  n \ge 226.
\]
\emph{Odpowiedź:} $226$. \hfill$\square$
\end{rozwiazanie}

\begin{zadanie}{2.3}{\gwiazd}
Oblicz $\NWD(12,18)$. % komentarz
\opcje{$3$}{$6$}{$9$}
\odpowiedz{B}
\podpowiedz{Rozłóż na czynniki.}
\podpowiedz{Wspólne czynniki: $2$ i~$3$.}
\begin{enumerate}
\item pierwszy,
\item drugi.
\end{enumerate}
\end{zadanie}
"""

if __name__ == '__main__':
    if sys.argv[1:] == ['--test']:
        ts = convert(TEST, 'test')
        txt = render(ts)
        assert len(ts) == 2, ts
        a, b = ts
        assert a['tytul'] == 'Zadanie 2.1' and a['poziom'] == 1 and a['ans'] == '226', a
        assert a['tresc'] == 'Ile cyfr ma najmniejsza liczba naturalna, której suma cyfr jest równa\u00a0$2026$?', repr(a['tresc'])
        assert a['wsk'] == ['Im mniej cyfr, tym mniejsza liczba. Ile co najwyżej wnosi jedna cyfra do sumy?'], a['wsk']
        assert '$$n \\ge 226.$$' in a['rozw'] and '*Odpowiedź:*' in a['rozw'] and 'square' not in a['rozw'], a['rozw']
        assert b['poziom'] == 3 and b['opcje'] == ['$3$', '$6$', '$9$'] and b['ans'] == 'B' and len(b['wsk']) == 2, b
        assert '\\operatorname{NWD}(12,18)' in b['tresc'] and 'komentarz' not in b['tresc'] and '1. pierwszy,\n2. drugi.' in b['tresc'], b['tresc']
        assert 'A) $3$\nB) $6$\nC) $9$\nOdpowiedź: B' in txt, txt
        print('tex2kolo: test zaliczony')
        sys.exit(0)
    if not sys.argv[1:]:
        print(__doc__)
        sys.exit(1)
    allt = []
    for f in sys.argv[1:]:
        allt += convert(open(f, encoding='utf-8').read(), f)
    sys.stdout.write(render(allt))
    for w in dict.fromkeys(WARN):
        print('Uwaga: ' + w, file=sys.stderr)
    print('Zadań: %d' % len(allt), file=sys.stderr)
