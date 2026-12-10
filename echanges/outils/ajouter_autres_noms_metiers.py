"""Ajoute à dist/data/metiers.json les autres noms de métiers de dist/data/metiers-autres-noms.json.

Chaque nom ajouté reprend le groupe CITP-08 et l'usage observé du métier visé ; il n'a aucune mesure propre.
Ligne ajoutée : [nom, code CITP-08, usage, correspondance, nom du métier visé, source] ; source « e » = nom
alternatif officiel ESCO, « b » = rapprochement proposé par Bascule IA. Relançable : les lignes d'un passage
précédent sont d'abord retirées. À lancer après construire_metiers.py, puis langues_en.py pour l'anglais.
Usage : python3 -B echanges/outils/ajouter_autres_noms_metiers.py dist/data/metiers.json dist/data/metiers-autres-noms.json
"""
import json
import sys

src, noms = sys.argv[1:3]
d = json.load(open(src, encoding='utf-8'))
a = json.load(open(noms, encoding='utf-8'))
m = [x for x in d['m'] if len(x) <= 4]
deja = {x[0] for x in m}
par_nom = {x[0]: x for x in m if x[3:4] != ['g']}
for n in a['noms']:
    if n['fr'] in deja:
        continue
    if n['vers'] in par_nom:
        v = par_nom[n['vers']] + [None, None]
        assert v[1] == n['citp'], n
        m.append([n['fr'], v[1], v[2], v[3] or '', n['vers'], n['source']])
    else:  # rapprochement vers un groupe entier
        assert d['g'][n['citp']]['fr'] == n['vers'], n
        m.append([n['fr'], n['citp'], None, '', n['vers'], n['source']])
d['m'] = m
json.dump(d, open(src, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(a['noms']), 'autres noms ;', len(m), 'lignes')
