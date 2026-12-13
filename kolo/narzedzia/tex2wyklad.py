#!/usr/bin/env python3
"""Q Koło: rozdział spotkania z LaTeX-a → wykład do czytania w aplikacji (panel → Spotkania → „Wykład do czytania”).

Zamienia rozdział książki kółka (np. tematy/kongruencje.tex z \\input-ami) na markdown z LaTeX-em (KaTeX), w tym samym
zakresie co wersja dla ucznia (dla_ucznia.tex): bez ramek dla prowadzącego (dlaprow) i bez rozwiązań zadań do pracy.
Rozwiązania zadań ilustrujących zostają, zwinięte („pokaż rozwiązanie”). Podpowiedzi do zadań zostają w Q Kole przy
zadaniach (tam liczą się do postępów), więc w wykładzie ich nie ma.

Struktura wyniku (czyta ją kolo/index.html, funkcja wkHTML):
  # Tytuł rozdziału
  ## Sekcja {#kotwica}                      nagłówki z kotwicami (spis treści, odsyłacze [tekst](#kotwica))
  :::tw Zasada 2.1 (nazwa)  …  :::           ramki: tw, df, stw, wn, lem, prz, uw, dowod (numeracja 2.a, 2.b … jak w książce)
  :::zad Zadanie 2.3 ● {#zad-2-3}  …  :::    zadanie; aplikacja dodaje przycisk do zadania o tym samym tytule
  :::zwin Rozwiązanie  …  :::               blok zwinięty
Rysunki TikZ stają się obrazkami SVG wpisanymi w tekst (pdflatex + pdftocairo, style z katalogu styl/ repozytorium).

Użycie:
  python3 kolo/narzedzia/tex2wyklad.py --repo ../K-ko-olimpijskie-matematyka-SPP tematy/kongruencje.tex [--rozdzial 2] > wyklad.md
  python3 kolo/narzedzia/tex2wyklad.py --test
"""
import argparse
import base64
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tex2kolo import group, macros, to_md  # noqa: E402

WARN = []
TW = {'tw': 'Zasada', 'lem': 'Lemat', 'stw': 'Stwierdzenie', 'wn': 'Wniosek', 'df': 'Definicja', 'prz': 'Przykład', 'uw': 'Uwaga'}
ZNAK = {'p': '●', 'r': '◆', 'g': '★', 'i': ''}
PL = str.maketrans('ąćęłńóśźżĄĆĘŁŃÓŚŹŻ', 'acelnoszzACELNOSZZ')


def slug(t):
    t = re.sub(r'\$[^$]*\$', '', t).translate(PL).lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:48] or 'sekcja'


def strip_comments(s):
    return re.sub(r'(?<!\\)%.*', '', s)


def inline_inputs(s, repo, depth=0):
    def one(m):
        f = os.path.join(repo, m.group(1) + ('' if m.group(1).endswith('.tex') else '.tex'))
        if depth > 5 or not os.path.exists(f):
            WARN.append('Nie znalazłem pliku %s.' % f)
            return ''
        return inline_inputs(strip_comments(open(f, encoding='utf-8').read()), repo, depth + 1)
    return re.sub(r'\\input\{([^}]+)\}', one, s)


def env_iter(s, name):
    """Wystąpienia \\begin{name}…\\end{name} (bez zagnieżdżeń tego samego środowiska): (start, koniec, wnętrze)."""
    i = 0
    while True:
        a = s.find('\\begin{' + name + '}', i)
        if a < 0:
            return
        b = s.find('\\end{' + name + '}', a)
        if b < 0:
            raise ValueError('Niedomknięte środowisko ' + name)
        yield a, b + len('\\end{' + name + '}'), s[a + len('\\begin{' + name + '}'):b]
        i = b


def opt_arg(s):
    """[…] na początku tekstu (nawiasy kwadratowe mogą się zagnieżdżać): (argument albo None, reszta)."""
    t = s.lstrip()
    if not t.startswith('['):
        return None, s
    d = 0
    for k, c in enumerate(t):
        if c == '[':
            d += 1
        elif c == ']':
            d -= 1
            if d == 0:
                return t[1:k], t[k + 1:]
    return None, s


def remove_env(s, name):
    out, i = [], 0
    for a, b, _ in env_iter(s, name):
        out.append(s[i:a])
        i = b
    out.append(s[i:])
    return ''.join(out)


def tikz_svg(code, repo):
    if not (shutil.which('pdflatex') and shutil.which('pdftocairo')):
        WARN.append('Brak pdflatex lub pdftocairo – rysunek zastąpiłem znacznikiem [rysunek].')
        return '[rysunek]'
    doc = ('\\documentclass[border=3pt]{standalone}\n\\usepackage[T1]{fontenc}\\usepackage[utf8]{inputenc}\\usepackage[polish]{babel}'
           '\\usepackage{mathpazo}\\usepackage{amsmath,amssymb,tikz}\\usepackage{kolo-kolory,kolo-cykle}\n\\begin{document}\n' + code + '\n\\end{document}\n')
    env = dict(os.environ, TEXINPUTS=os.path.join(os.path.abspath(repo), 'styl') + '//:')
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, 'r.tex'), 'w', encoding='utf-8').write(doc)
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'r.tex'], cwd=d, capture_output=True, env=env)
        if r.returncode:
            WARN.append('Rysunek TikZ nie skompilował się – w treści jest znacznik [rysunek].')
            return '[rysunek]'
        subprocess.run(['pdftocairo', '-svg', 'r.pdf', 'r.svg'], cwd=d, check=True)
        svg = open(os.path.join(d, 'r.svg'), 'rb').read()
    return '\n\n![rysunek](data:image/svg+xml;base64,' + base64.b64encode(svg).decode() + ')\n\n'


def table_md(spec, body):
    """tabular → tabela markdown (pierwszy wiersz to nagłówek, wyrównanie kolumn z l/c/r)."""
    al = [{'l': ':--', 'c': ':-:', 'r': '--:'}[c] for c in re.sub(r'@\{[^{}]*\}|[|]', '', spec) if c in 'lcr']
    body = re.sub(r'\\(toprule|midrule|bottomrule|hline)', '', body)
    rows = [r.strip() for r in re.split(r'\\\\', body) if r.strip()]
    cells = [[to_md(c.strip(), {}).replace('\n', ' ').replace('|', '\\|') for c in r.split('&')] for r in rows]
    if not cells:
        return ''
    n = max(len(r) for r in cells)
    cells = [r + [''] * (n - len(r)) for r in cells]
    al = (al + [':-:'] * n)[:n]
    out = ['| ' + ' | '.join(cells[0]) + ' |', '|' + '|'.join(al) + '|']
    out += ['| ' + ' | '.join(r) + ' |' for r in cells[1:]]
    return '\n'.join(out)


def convert(src, repo='.', rozdzial=None):
    s = inline_inputs(strip_comments(src), repo)
    mac = macros(s)
    s = re.sub(r'\\(?:re)?newcommand\*?\s*\{?\\[A-Za-z]+\}?\s*(\[\d\])?', '\\\\kolousun', s)
    while '\\kolousun' in s:   # usuń ciała definicji makr
        k = s.index('\\kolousun')
        _, j = group(s, k + len('\\kolousun'))
        s = s[:k] + s[j:]
    for _ in range(3):
        for k, v in mac.items():
            s = re.sub(r'\\' + k + r'(?![A-Za-z])\s?', lambda _m, v=v: v, s)
    s = remove_env(s, 'dlaprow')
    # podpowiedzi zostają przy zadaniach w Q Kole
    while True:
        m = re.search(r'\\podpowiedzi(?![A-Za-z])', s)
        if not m:
            break
        j = m.end()
        for _ in range(3):
            _, j = group(s, j)
        s = s[:m.start()] + s[j:]
    s = re.sub(r'\\textbullet(?![A-Za-z])\s?', '•', s)
    title = ''
    m = re.search(r'\\chapter\*?\{', s)
    if m:
        title, j = group(s, m.end() - 1)
        s = s[:m.start()] + s[j:]
    if rozdzial is None:
        rozdzial = 1
    # zadania i rozwiązania (rozwiązania tylko przy zadaniach ilustrujących)
    nz, ilustr, parts, i = 0, [], [], 0
    last_i = False
    for m in re.finditer(r'\\begin\{(zad|rozw)\}', s):
        if m.start() < i:
            continue
        kind = m.group(1)
        e = s.find('\\end{' + kind + '}', m.end())
        parts.append(s[i:m.start()])
        if kind == 'zad':
            lv, j = group(s, m.end())
            _, j = group(s, j)
            nz += 1
            last_i = lv == 'i'
            nr = '%s.%d' % (rozdzial, nz)
            if last_i:
                ilustr.append(nr)
            parts.append('\n\n:::zad Zadanie %s%s {#zad-%s}\n%s\n:::\n\n' % (nr, (' ' + ZNAK.get(lv, '')).rstrip(), nr.replace('.', '-'), s[j:e]))
        elif last_i:
            parts.append('\n\n:::zwin Rozwiązanie\n%s\n:::\n\n' % s[m.end():e])
        i = e + len('\\end{' + kind + '}')
    parts.append(s[i:])
    s = ''.join(parts)
    # twierdzenia, definicje, przykłady (wspólny licznik w rozdziale), dowody
    cnt = [0]

    def thm(m):
        name, rest = m.group(1), m.group(2)
        arg, body = opt_arg(rest)
        cnt[0] += 1
        head = '%s %s.%s' % (TW[name], rozdzial, 'abcdefghijklmnopqrstuvwxyz'[(cnt[0] - 1) % 26]) + (' (' + arg.strip() + ')' if arg else '')   # numeracja jak \\thetw w kolo.sty
        return '\n\n:::%s %s\n%s\n:::\n\n' % (name, head, body)
    s = re.sub(r'\\begin\{(' + '|'.join(TW) + r')\}(.*?)\\end\{\1\}', thm, s, flags=re.S)
    s = re.sub(r'\\begin\{proof\}(.*?)\\end\{proof\}', lambda m: '\n\n:::dowod Dowód\n%s\n:::\n\n' % m.group(1), s, flags=re.S)
    # nagłówki z kotwicami
    seen = {}

    def head(level, t):
        t = re.sub(r'\\texorpdfstring\{((?:[^{}]|\{[^{}]*\})*)\}\{[^{}]*\}', r'\1', t).strip()
        a = re.match(r'Akt\s+(\d+)', t)
        n = re.match(r'(\d+)\.\s', t) if level == 3 else None
        k = 'akt-' + a.group(1) if a else ('punkt-' + n.group(1) if n else slug(t))
        if k in seen:
            seen[k] += 1
            k += '-%d' % seen[k]
        seen.setdefault(k, 1)
        return '\n\n%s %s {#%s}\n\n' % ('#' * level, t.rstrip('.'), k)

    def heads(s, cmd, level):
        while True:
            m = re.search(r'\\' + cmd + r'\*?\{', s)
            if not m:
                return s
            t, j = group(s, m.end() - 1)
            s = s[:m.start()] + head(level, t) + s[j:]
    s = heads(s, 'section', 2)
    s = heads(s, 'subsection', 3)
    s = heads(s, 'paragraph', 4)
    s = re.sub(r'\\textsf\{\\textbf\{([^{}]*)\}\}', r'**\1**', s)
    s = re.sub(r'\\texttt\{([^{}]*)\}', lambda m: '`' + m.group(1).replace('\\_', '_') + '`', s)
    s = re.sub(r'\\textsf\{([^{}]*)\}', r'\1', s)
    # tabele i rysunki (zastępniki, żeby markdown i zamiana myślników ich nie ruszały)
    keep = []

    def put(x):
        keep.append(x)
        return '\n\n@@W%d@@\n\n' % (len(keep) - 1)
    s = re.sub(r'\\begin\{tabular\}\{((?:[^{}]|\{[^{}]*\})*)\}(.*?)\\end\{tabular\}', lambda m: put(table_md(m.group(1), m.group(2))), s, flags=re.S)
    s = re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', lambda m: put(tikz_svg(m.group(0), repo)), s, flags=re.S)
    # listy z literami (a), (b) … – markdown zna tylko numery
    def alph(m):
        items = re.split(r'\\item\s*(?:\[[^\]]*\])?', m.group(1))[1:]
        return '\n' + '\n'.join('- **(%s)** %s' % ('abcdefghij'[k], ' '.join(x.split())) for k, x in enumerate(items)) + '\n'
    s = re.sub(r'\\begin\{enumerate\}\[[^\]]*\\alph[^\]]*\](.*?)\\end\{enumerate\}', alph, s, flags=re.S)
    # odsyłacze w tekście
    num = lambda n: '#zad-%s' % n.replace('.', '-')

    def ilu(m):
        k = int(m.group(3)) - 1
        return '[%s](%s)' % (m.group(0).replace('~', '\u00a0'), num(ilustr[k])) if 0 <= k < len(ilustr) else m.group(0)
    s = re.sub(r'(zadani(?:e|u|a|em)) (ilustrując(?:e|ym|ego|ych)?)~?(\d)', ilu, s)
    s = re.sub(r'(?<![\w.])([Zz]adani(?:e|u|a|em))~(%s\.\d+)(?![\d-])' % rozdzial,
               lambda m: '[%s %s](%s)' % (m.group(1), m.group(2), num(m.group(2))) if int(m.group(2).split('.')[1]) <= nz else m.group(0), s)
    s = re.sub(r'\b(akt|aktu|akcie)~(\d)', lambda m: '[%s %s](#akt-%s)' % (m.group(1), m.group(2), m.group(2)), s)
    s = re.sub(r'\b(punkt|punktu|punkcie)~(\d)', lambda m: '[%s %s](#punkt-%s)' % (m.group(1), m.group(2), m.group(2)), s)
    # drobne polecenia
    s = re.sub(r'\\krok\{([^{}]*)\}\s*', lambda m: '\n\n**%s.** ' % m.group(1).rstrip('.'), s)
    s = re.sub(r'\\(idxp|idxn|needspace|label|index)\{(?:[^{}]|\{[^{}]*\})*\}', '', s)
    s = re.sub(r'\\(small|footnotesize|normalsize|bigskip|medskip|smallskip|centering|raggedright)(?![A-Za-z])', ' ', s)
    s = re.sub(r'\\hfill\s*\\qedsymbol|\\qedsymbol', lambda m: ' $\\square$', s)
    s = re.sub(r'\\begin\{center\}|\\end\{center\}', '\n', s)
    # „\ ” i „\,” poza wzorami
    ps = re.split(r'(\$\$.*?\$\$|\$[^$]*\$|\\\[.*?\\\])', s, flags=re.S)
    for k in range(0, len(ps), 2):
        ps[k] = re.sub(r'\\q?quad(?![A-Za-z])', ' ', re.sub(r'\\ ', ' ', ps[k])).replace('\\,', '\u2009').replace('\\@', '')
    s = ''.join(ps)
    s = to_md(s, {})
    s = re.sub(r'@@W(\d+)@@', lambda m: keep[int(m.group(1))].strip(), s)
    left = sorted(set(re.findall(r'\\begin\{([A-Za-z*]+)\}', s)))
    if left:
        WARN.append('Nieobsłużone środowiska: ' + ', '.join(left))
    out = ('# ' + to_md(title, {}) + '\n\n' if title else '') + s.strip() + '\n'
    out = re.sub(r'^(:::[a-z]+[^\n]*)\n\n+', r'\1\n', out, flags=re.M)
    out = re.sub(r'\n\n+:::$', '\n:::', out, flags=re.M)
    return re.sub(r'\n{3,}', '\n\n', out), title


TEST = r"""
\chapter{Test wejścia. Kongruencje}
\newcommand{\KZa}{Wyznacz resztę z~dzielenia $2^{100}$ przez $7$.}
\newcommand{\KHa}{\podpowiedzi{Jedna.}{Druga.}{Trzecia.}}
\section*{Temat i cele}
Tekst dla ucznia, np.\ ,,cudzysłów'' i~zadanie ilustrujące~1.
\begin{dlaprow}[Plan minutowy]
Tylko dla prowadzącego.
\end{dlaprow}
\subsection*{1. Abstrakcja}
\begin{df}[kongruencja]
$a\equiv b\pmod m$, gdy $m\mid a-b$.
\end{df}
\begin{proof}
Oczywiste z~definicji.
\end{proof}
Jak w~punkcie~1.
\begin{center}\small
\begin{tabular}{@{}lll@{}}\toprule
\textsf{\textbf{moduł}} & reszty\\\midrule
$3$ & $\{0,1\}$\\\bottomrule
\end{tabular}
\end{center}
\begin{enumerate}[label=(\alph*),leftmargin=2.2em]
  \item \emph{Pierwsza.} Tekst.
  \item Druga.
\end{enumerate}
\section{Zadania ilustrujące}
\begin{zad}{i}{klasyczne}
Wyznacz dwie ostatnie cyfry.
\end{zad}
\begin{rozw}
\krok{Krok 1 (zrozum)} Reszta modulo $100$.
\end{rozw}
\section{Zadania do pracy}
\begin{zad}{p}{klasyczne}
\KZa
\end{zad}
\KHa
\begin{rozw}
Tajne rozwiązanie.
\end{rozw}
Zobacz zadanie~2.2.
"""

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Rozdział LaTeX → wykład do czytania w Q Kole.')
    ap.add_argument('plik', nargs='?')
    ap.add_argument('--repo', default='.', help='katalog repozytorium kółka (dla \\input i stylów)')
    ap.add_argument('--rozdzial', default=None, help='numer rozdziału w numeracji zadań, np. 2 (domyślnie z plan_spotkan.tex)')
    ap.add_argument('--test', action='store_true')
    a = ap.parse_args()
    if a.test:
        md, t = convert(TEST, '.', '2')
        assert t == 'Test wejścia. Kongruencje', t
        assert md.startswith('# Test wejścia. Kongruencje\n'), md[:80]
        assert '## Temat i cele {#temat-i-cele}' in md and '### 1. Abstrakcja {#punkt-1}' in md, md
        assert 'Tylko dla prowadzącego' not in md and 'Tajne' not in md and 'Jedna.' not in md, md
        assert ':::df Definicja 2.a (kongruencja)\n$a\\equiv b\\pmod m$, gdy $m\\mid a-b$.\n:::' in md, md
        assert ':::dowod Dowód\nOczywiste z\u00a0definicji.\n:::' in md, md
        assert '[zadanie ilustrujące\u00a01](#zad-2-1)' in md and '[punkcie 1](#punkt-1)' in md and '[zadanie 2.2](#zad-2-2)' in md, md
        assert '| **moduł** | reszty |\n|:--|:--|\n| $3$ | $\\{0,1\\}$ |' in md, md
        assert '- **(a)** *Pierwsza.* Tekst.\n- **(b)** Druga.' in md, md
        assert ':::zad Zadanie 2.1 {#zad-2-1}\nWyznacz dwie ostatnie cyfry.\n:::' in md, md
        assert ':::zwin Rozwiązanie\n**Krok 1 (zrozum).** Reszta modulo $100$.\n:::' in md, md
        assert ':::zad Zadanie 2.2 ● {#zad-2-2}\nWyznacz resztę z\u00a0dzielenia $2^{100}$ przez $7$.\n:::' in md, md
        assert 'np. „cudzysłów”' in md and '\\' not in md.replace('\\equiv', '').replace('\\pmod', '').replace('\\mid', '').replace('\\{', '').replace('\\}', ''), md
        print('tex2wyklad: test zaliczony')
        sys.exit(0)
    if not a.plik:
        ap.print_help()
        sys.exit(1)
    src = open(os.path.join(a.repo, a.plik) if not os.path.exists(a.plik) else a.plik, encoding='utf-8').read()
    roz = a.rozdzial
    if roz is None:
        plan = os.path.join(a.repo, 'plan_spotkan.tex')
        temat = os.path.splitext(os.path.basename(a.plik))[0]
        if os.path.exists(plan):
            for ln in open(plan, encoding='utf-8'):
                m = re.search(r'\{(\d+)\}\{' + re.escape(temat) + r'\}', ln)
                if m and not ln.lstrip().startswith('%'):
                    roz = m.group(1)
                    break
        if roz is None:
            roz = '1'
            WARN.append('Nie znalazłem numeru spotkania w plan_spotkan.tex – przyjmuję 1 (opcja --rozdzial).')
    md, title = convert(src, a.repo, roz)
    sys.stdout.write(md)
    for w in dict.fromkeys(WARN):
        print('Uwaga: ' + w, file=sys.stderr)
    print('Wykład „%s”: %d znaków, rozdział %s.' % (title, len(md), roz), file=sys.stderr)
