#!/usr/bin/env python3
"""Q Matura: treści arkuszy do bazy (tabela qmatura.arkusze), skąd serwer wydaje je tylko uprawnionym.

Wypisuje na wyjście jedną transakcję SQL dla psql; sam nie łączy się z bazą:
    python3 matura/narzedzia/wgraj.py | psql "$ADRES" -v ON_ERROR_STOP=1 -q
Zmienia tylko arkusze o innym skrócie, a z bazy usuwa te, których nie ma już w repozytorium.
Uruchamia go GitHub Actions (.github/workflows/supabase.yml) i testy (tests/supabase/uruchom.sh).
"""
import glob, hashlib, json, os, re, sys

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
PLIKI = json.load(open(os.path.join(DATA, 'katalog.json'), encoding='utf-8'))['pliki']

ark = {}
for f in glob.glob(os.path.join(DATA, 'arkusze', '*.json')):
    b = open(f, 'rb').read(); i = os.path.basename(f)[:-5]
    ark[i] = (json.loads(b)['arkusz']['poziom'], hashlib.sha1(b).hexdigest()[:10], b.decode('utf-8'))
if not ark or {i: a[1] for i, a in ark.items()} != PLIKI:
    sys.exit('Arkusze nie zgadzają się z katalog.json. Uruchom matura/narzedzia/buduj.py.')

out = ['begin;']
for i, (poziom, skrot, tresc) in sorted(ark.items()):
    if not re.fullmatch(r'P[PR]-[0-9A-Z-]+', i) or poziom not in ('PP', 'PR') or '$ark$' in tresc:
        sys.exit(f'Nieoczekiwana nazwa, poziom albo treść arkusza {i}.')
    out.append(f"insert into qmatura.arkusze as a (id, poziom, skrot, dane) values ('{i}', '{poziom}', '{skrot}', $ark${tresc}$ark$) on conflict (id) do update"
               ' set poziom = excluded.poziom, skrot = excluded.skrot, dane = excluded.dane, zmieniono = now() where a.skrot <> excluded.skrot;')
out.append('delete from qmatura.arkusze where id not in (' + ', '.join(f"'{i}'" for i in sorted(ark)) + ');')
out.append('commit;')
sys.stdout.write('\n'.join(out) + '\n')
print(f'Arkusze do bazy: {len(ark)}', file=sys.stderr)
