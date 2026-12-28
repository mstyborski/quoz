# Czwórki (nowy/fiszki/czworki.js): rachunkowe sprawdzenie, że każdy kafelek należy do swojej grupy. Użycie: python3 tests/czworki_test.py
import json, math, re, subprocess
src = open('nowy/fiszki/czworki.js', encoding='utf-8').read()
Z = {z['id']: z for z in json.loads(subprocess.check_output(['node', '-e', src.split('const JB=')[0] + ';console.log(JSON.stringify(ZAG))']))}
def calka(f, a, b, n=200000):   # reguła punktu środkowego (nie dotyka końców przedziału)
    h = (b - a) / n; return h * sum(f(a + (i + .5) * h) for i in range(n))
inf = lambda f, a: calka(lambda t: f(a + t / (1 - t)) / (1 - t) ** 2, 0, 1)
pi, s = math.pi, math.sin
W = {
 'calki': [[calka(lambda x: x, 0, 1), inf(lambda x: x * math.exp(-x * x), 0), calka(lambda x: x, 0, 1), 1 * 1 / 2],
  [inf(lambda x: math.exp(-x), 0), inf(lambda x: 1 / x ** 2, 1), calka(math.cos, 0, pi / 2), sum(2.0 ** -n for n in range(1, 60))],
  [2 * inf(lambda x: 1 / (1 + x * x), 0), math.gamma(.5) ** 2, calka(lambda x: 2 * s(x) ** 2, 0, pi), pi], [2 * pi, 4 * pi / 2, pi * 1 * 2, calka(lambda x: 2 * s(x) ** 2, 0, 2 * pi)]],
 'sumy': [[sum((-1) ** (n + 1) / n for n in range(1, 400001)), sum(1 / (n * 2 ** n) for n in range(1, 60)), calka(lambda x: 1 / (1 + x), 0, 1), calka(lambda x: (x - 1) / math.log(x), 0, 1)],
  [sum((-1) ** n / (2 * n + 1) for n in range(400000)), calka(lambda x: 1 / (1 + x * x), 0, 1), calka(lambda x: math.sqrt(1 - x * x), 0, 1), math.atan(1)],
  [sum(2.0 ** -n for n in range(60)), sum(n / 2 ** n for n in range(1, 90)), inf(lambda x: x * x * math.exp(-x), 0), sum(math.log(2) ** n / math.factorial(n) for n in range(30))],
  [sum(1 / math.factorial(n) for n in range(20)), sum(n / math.factorial(n) for n in range(1, 20)), (1 + 1e-7) ** 1e7, 1 + calka(math.exp, 0, 1)]]}
CEL = {'calki': [.5, 1, pi, 2 * pi], 'sumy': [math.log(2), pi / 4, 2, math.e]}
for k, t in W.items():
    for g, (row, c) in enumerate(zip(t, CEL[k])):
        assert len(row) == 4 and all(abs(v - c) < 1e-4 for v in row), (k, g, row, c)
det = [[abs(a * d - b * c) for a, b, c, d in ([int(x) for x in re.findall(r'-?\d+', t.replace('pmatrix', ''))] for t in g[1])] for g in Z['wyznacznik']['g']]
assert det == [[0] * 4, [1] * 4, [2] * 4, [3] * 4], det
# promień: przybliżenie |a_n|^(1/k) dla dużego n (k – wykładnik przy z), na logarytmach
L, lf = math.log, math.lgamma
P = [[lambda n: (lf(n + 1), n), lambda n: (n * L(n), n), lambda n: (n * n * L(2), n), lambda n: (lf(2 * n + 1) - lf(n + 1), n)],
 [lambda n: (0, n), lambda n: (-2 * L(n), n), lambda n: (5 * L(n), n), lambda n: (0, n * 50)],
 [lambda n: (-n * L(2), n), lambda n: (L(n) - n * L(2), n), lambda n: (-n * L(2), n), lambda n: (-n * L(4), 2 * n)],
 [lambda n: (-lf(n + 1), n), lambda n: (-n * L(n), n), lambda n: (-n * n * L(2), n), lambda n: (-lf(2 * n + 1), 2 * n)]]
for g, (row, r) in enumerate(zip(P, [0, 1, 2, math.inf])):
    for f in row:
        a, k = f(10 ** 6); q = -a / k   # logarytm promienia
        assert (q < -8 if r == 0 else q > 5 if r == math.inf else abs(q - L(r)) < 1e-3), (g, q)
for z in Z.values():
    t = [x for g in z['g'] for x in g[1]]; assert len(z['g']) == 4 and len(t) == 16 == len(set(t)), z['id']
print('Czwórki: zagadek', len(Z), '– wartości, wyznaczniki i promienie zgodne z grupami.')
