"""Wspólne narzędzia skryptów arkuszy: budowanie zadań w formacie Q Matury i zapis pliku data/arkusze/<ID>.json."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

WYB = 'Dokończ zdanie. Wybierz właściwą odpowiedź spośród podanych.'
PF = 'Oceń prawdziwość poniższych stwierdzeń. Wybierz P, jeśli stwierdzenie jest prawdziwe, albo F – jeśli jest fałszywe.'
UZ = 'Uzupełnij zdania. Wpisz odpowiednie liczby w wykropkowanych miejscach, aby zdania były prawdziwe.'
UZP = 'Uzupełnij zdania. Wpisz odpowiednie przedziały w wykropkowanych miejscach, aby zdania były prawdziwe.'
SCH_LUKI = {2: [{'pkt': 2, 'kryterium': 'Poprawne uzupełnienie dwóch zdań.'}, {'pkt': 1, 'kryterium': 'Poprawne uzupełnienie jednego zdania.'}],
            3: [{'pkt': 3, 'kryterium': 'Poprawne uzupełnienie trzech zdań.'}, {'pkt': 2, 'kryterium': 'Poprawne uzupełnienie dwóch zdań.'},
                {'pkt': 1, 'kryterium': 'Poprawne uzupełnienie jednego zdania.'}]}


def luka(et, odp, *akc): return {'etykieta': et, 'odpowiedz': odp, 'akceptowane': list(akc) or [odp]}


class Arkusz:
    def __init__(self, ark, nazwa, zrodlo, poziom='PP', pkt=50, kolejnosc=99):
        self.meta = {'id': ark, 'nazwa': nazwa, 'poziom': poziom, 'pkt': pkt, 'kolejnosc': kolejnosc}
        self.zr, self.T = zrodlo, []

    def task(self, nr, typ, pkt, og, sz, tresc, **kw):
        a = self.meta['id']
        t = {'id': f'{a}-{nr}', 'zrodlo': self.zr + nr, 'poziom': self.meta['poziom'], 'wym_ogolne': og.split(), 'wym_szczegolowe': sz.split(),
             'latwosc_cke': None, 'arkusz': a, 'nr': nr, 'typ': typ, 'pkt': pkt, 'tresc': tresc}
        if typ in ('uzupelnij', 'krotka') and 'schemat' not in kw and pkt in SCH_LUKI: kw['schemat'] = SCH_LUKI[pkt]
        t.update(kw); self.T.append(t); return t

    def zapisz(self):
        # łatwość ze sprawozdania CKE, jeśli jest w indeksie bazy (content.json), a skrypt jej nie podał
        try:
            core = json.load(open(os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'content.json'), encoding='utf-8'))
            K = core['indeks']['kol']; L = {w[0]: w[K.index('latwosc')] for w in core['indeks']['wiersze']}
            for t in self.T:
                if t.get('latwosc_cke') is None and L.get(t['id']) is not None: t['latwosc_cke'] = L[t['id']]
        except (OSError, KeyError, ValueError): pass
        # arkusz spoza indeksu bazy: łatwości z tabeli w latwosci_cke.py
        from latwosci_cke import CKE
        for t in self.T:
            w = CKE.get(self.meta['id'], {}).get(t['nr'])
            if t.get('latwosc_cke') is None and w is not None: t['latwosc_cke'] = w / 100
        out = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'arkusze', self.meta['id'] + '.json')
        json.dump({'arkusz': self.meta, 'tasks': self.T}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(self.meta['id'], len(self.T), 'pozycji,', sum(t['pkt'] for t in self.T if not t.get('blizniak_od')), 'pkt')


class Blizniaki:
    """Zadania bliźniacze do arkusza: ta sama struktura i wymagania co oryginał (sufiks -B, pole blizniak_od).
    zapisz() zastępuje dotychczasowe bliźniaki arkusza i dopisuje je do indeksu bazy (idempotentnie)."""

    def __init__(self, ark, opis, dop=None):
        self.ark, self.opis = ark, opis
        self.dop = dop or opis.replace('matura', 'matury', 1).replace('próbna', 'próbnej', 1).replace('przykładowy arkusz', 'przykładowego arkusza', 1)
        self.fp = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'arkusze', ark + '.json')
        self.doc = json.load(open(self.fp, encoding='utf-8'))
        self.orig = {t['nr']: t for t in self.doc['tasks'] if not t.get('blizniak_od')}
        self.B = []

    def tw(self, nr, pkt, tresc, **kw):
        o = self.orig[nr]
        t = {'id': f'{self.ark}-{nr}-B', 'blizniak_od': o['id'], 'zrodlo': f'Q Matura – zadanie bliźniacze do zad. {nr} ({self.opis})',
             'poziom': o['poziom'], 'wym_ogolne': o['wym_ogolne'], 'wym_szczegolowe': o['wym_szczegolowe'], 'latwosc_cke': None,
             'arkusz': self.ark, 'nr': nr, 'typ': kw.pop('typ', o['typ']), 'pkt': pkt, 'tresc': tresc}
        t.update(kw); self.B.append(t); return t

    def zapisz(self):
        self.doc['tasks'] = [t for t in self.doc['tasks'] if not t.get('blizniak_od')] + self.B
        json.dump(self.doc, open(self.fp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        cp = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'content.json'); core = json.load(open(cp, encoding='utf-8'))
        K = core['indeks']['kol']; W = [w for w in core['indeks']['wiersze'] if not (w[0].startswith(self.ark + '-') and w[0].endswith('-B'))]
        TY = {'wybor': 'z', 'pf': 'z', 'uzupelnij': 'k', 'krotka': 'k', 'otwarte': 'o'}
        for t in self.B:
            r = [None] * len(K); r[K.index('id')] = t['id']; r[K.index('poziom')] = t['poziom']; r[K.index('zrodlo')] = f'bliźniacze Q Matura (do {self.dop})'
            r[K.index('nr')] = t['nr']; r[K.index('pkt')] = t['pkt']; r[K.index('typ')] = TY.get(t['typ'], 'o'); r[K.index('wym')] = t['wym_szczegolowe']
            r[K.index('w_aplikacji')] = 1; r[K.index('stara_numeracja')] = 0; W.append(r)
        core['indeks']['wiersze'] = W; json.dump(core, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print(self.ark, '+', len(self.B), 'bliźniaków')
