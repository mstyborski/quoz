#!/usr/bin/env python3
"""Współczynniki łatwości (poziom wykonania zadań, %) ze sprawozdań CKE → pole latwosc_cke w plikach arkuszy
i kolumna latwosc w indeksie bazy CKE (content.json).

Źródła (dane ogólnopolskie, tabela „Poziom wykonania zadań”):
  2024: CKE, Sprawozdanie za rok 2024. Egzamin maturalny (formuła 2023). Matematyka, PP – tabela 5, PR – tabela 10;
        https://www.oke.poznan.pl/files/cms/836/em2023_matematyka_raport_kraj_2024.pdf
        (kontrola: średnie ważone punktami 63,0% i 33,2% zgadzają się ze średnimi wynikami 63% i 33%)
  2025: CKE, Sprawozdanie za rok 2025. Egzamin maturalny. Matematyka (publikacja 19 września 2025 r.),
        PP – tabela 5, PR – tabela 10; https://www.oke.waw.pl/wp-content/uploads/2025/09/sprawozdanie_matura2025_matematyka.pdf
  2026: wartości wpisane wcześniej do PP-2026-05 i PR-2026-05 (sprawozdanie CKE 2026) – skrypt ich nie zmienia.
Sesje czerwcowe, sierpniowe i próbne nie mają publikowanych łatwości – dla nich narzędzie latwosc.py liczy szacunek.

Użycie: python3 matura/narzedzia/latwosci_cke.py   (potem buduj.py)
"""
import json, os

DATA = os.path.join(os.path.dirname(__file__), '..', 'data')
CKE = {
    'PP-2024-05': {'1': 83, '2': 76, '3': 56, '4': 74, '5': 79, '6': 63, '7': 82, '8': 84, '9': 79, '10': 57, '11': 71, '12': 57,
                   '13': 65, '14.1': 53, '14.2': 79, '14.3': 62, '14.4': 55, '15': 77, '16': 78, '17': 40, '18': 61, '19': 60, '20': 70,
                   '21': 77, '22': 64, '23': 66, '24': 41, '25.1': 70, '25.2': 80, '26': 23, '27': 85, '28': 74, '29': 78, '30': 64,
                   '31': 35},
    'PR-2024-05': {'1': 48, '2': 31, '3': 47, '4': 50, '5': 62, '6': 18, '7': 42, '8': 15, '9': 18, '10': 29, '11': 18, '12': 41,
                   '13.1': 47, '13.2': 24},
    'PP-2025-05': {'1': 71, '2': 67, '3': 80, '4': 75, '5': 37, '6': 76, '7': 65, '8': 65, '9': 37, '10': 68, '11': 69, '12.1': 65,
                   '12.2': 85, '12.3': 51, '13': 75, '14.1': 77, '14.2': 51, '15': 52, '16': 79, '17': 73, '18.1': 81, '18.2': 63,
                   '19': 82, '20': 57, '21': 56, '22': 72, '23': 81, '24': 63, '25': 51, '26': 66, '27': 73, '28': 84, '29': 91,
                   '30': 70, '31': 43},
    'PR-2025-05': {'1': 78, '2': 43, '3': 24, '4': 18, '5': 60, '6': 53, '7': 38, '8': 30, '9': 29, '10': 22, '11': 46, '12.1': 30,
                   '12.2': 47},
}


def main():
    n = 0
    for ark, tab in CKE.items():
        fp = os.path.join(DATA, 'arkusze', ark + '.json')
        if not os.path.exists(fp): continue
        doc = json.load(open(fp, encoding='utf-8'))
        for t in doc['tasks']:
            if not t.get('blizniak_od') and t['nr'] in tab:
                t['latwosc_cke'] = tab[t['nr']] / 100; t.pop('latwosc_est', None); n += 1
        json.dump(doc, open(fp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    cp = os.path.join(DATA, 'content.json'); core = json.load(open(cp, encoding='utf-8'))
    K = core['indeks']['kol']; ii, il = K.index('id'), K.index('latwosc'); m = 0
    for w in core['indeks']['wiersze']:
        ark, nr = w[ii].rsplit('-', 1) if w[ii].count('-') == 3 else (None, None)
        if ark in CKE and nr in CKE[ark]: w[il] = CKE[ark][nr] / 100; m += 1
    json.dump(core, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(f'łatwości CKE: {n} zadań w arkuszach, {m} wierszy indeksu')


if __name__ == '__main__':
    main()
