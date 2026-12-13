#!/usr/bin/env python3
"""Essai du 13/12/2026 : accueil « vivant » (non publié à la place de l'accueil).
Fabrique dist/essai-accueil.html à partir de dist/index.html, et dist/essai-accueil-data.js
à partir des données déjà publiées (aucun chiffre nouveau).
Usage : python3 -B echanges/outils/essai_accueil_vivant.py   (depuis la racine du dépôt)"""
import json, csv, re, collections, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
DIST = R / 'dist'
d = json.loads((DIST / 'explorateur-horizontal-data.json').read_text(encoding='utf-8'))

COURT = {'CQ-REVENUS': 'Revenus', 'CQ-ORGANISATIONS': 'Entreprises', 'CQ-EMPLOI': 'Emploi', 'CQ-EDUCATION': 'Éducation',
         'CQ-RESSOURCES': 'Énergie', 'CQ-POUVOIR': 'Pouvoir', 'CQ-CONTROLE': 'Contrôle de l’IA', 'CQ-SERVICES': 'Services',
         'CQ-INDUSTRIE': 'Industrie', 'CQ-POPULATION': 'Territoires', 'CQ-SCIENCES': 'Sciences', 'CQ-FINANCE': 'Finance',
         'CQ-SANTE': 'Santé', 'CQ-STABILITE': 'Stabilité', 'CQ-LIENS': 'Liens sociaux'}
fam = [{'id': c['id'], 't': c['t'], 'c': COURT[c['id']], 'n': len(c['ev'])} for c in d['cq']]
famde = collections.defaultdict(list)
for i, c in enumerate(d['cq']):
    for e in c['ev']:
        famde[e].append(i)

ev = []
for k, e in d['ev'].items():
    issue = ''
    if e.get('is'):
        m = max(e['is'], key=lambda x: x['p'])
        p, issue = m['p'], m['s']
    elif e.get('p') is not None:
        p = e['p']
    else:
        continue
    an = re.findall(r'20\d\d', e.get('ech', ''))
    ev.append({'id': k, 't': e['t'], 'd': e.get('d', ''), 'p': p, 'i': issue, 'e': e.get('ech', ''),
               'a': int(an[-1]) if an else None, 'f': famde.get(k, []), 'c': e.get('cf', ''),
               'o': 1 if e.get('etat', '').startswith('constaté') else 0})
ev.sort(key=lambda x: (x['p'], x['id']))

# Probabilités réestimées : historique publié (4/12) et réexamen du 5/12 (AGENTS.md § 4).
hist = collections.defaultdict(list)
for r in csv.DictReader((DIST / 'exports-v13/estimations_historique.csv').open(encoding='utf-8'), delimiter=';'):
    hist[r['evenement']].append(r)
mv = []
for k, l in hist.items():
    l4 = [r for r in l if r['date'] == '2026-12-04']
    l0 = [r for r in l if r['date'] < '2026-12-04']
    if l4 and l0 and k in d['ev']:
        mv.append({'id': k, 't': d['ev'][k]['t'], 'de': int(l0[-1]['centrale_pct']), 'a': int(l4[-1]['centrale_pct']), 'j': '2026-12-04'})
for k, de, a in [('EVT-EMP-A6', 75, 70), ('EVT-EMP-B3', 45, 35), ('EVT-EMP-T2', 30, 25), ('EVT-EMP-C1', 65, 60)]:
    mv.append({'id': k, 't': d['ev'][k]['t'], 'de': de, 'a': a, 'j': '2026-12-05'})
cur = {x['id']: x['p'] for x in ev}
for m in mv:  # garde-fou : l'arrivée doit être la valeur affichée aujourd'hui, sauf réestimation ultérieure
    m['ok'] = cur.get(m['id']) == m['a']
mv = [m for m in mv if m['ok']]
for m in mv: del m['ok']
mv.sort(key=lambda m: (-abs(m['a'] - m['de']), m['id']))

# Entrées récentes dans l'observatoire (journal Git du dépôt public, pages déjà en ligne).
nv = [
 {'j': '2026-12-12', 't': 'Les modèles jugent-ils une piste de recherche mieux que des experts ?', 'u': '/scenarios/sc-001', 'k': 'Mesure'},
 {'j': '2026-12-12', 't': '29 nouveaux futurs : frontières technologiques', 'u': '/sujets/frontieres-technologiques', 'k': 'Scénarios'},
 {'j': '2026-12-12', 't': 'La fin de l’opacité humaine ?', 'u': '/sujets/opacite-humaine', 'k': 'Dossier'},
 {'j': '2026-12-12', 't': 'Obama : dès 2015, Musk l’avait averti du risque de l’IA générale', 'u': '/scenarios/sc-097', 'k': 'Témoignage'},
 {'j': '2026-12-10', 't': 'La Cnaf note 13 millions d’allocataires par mois avec un algorithme', 'u': '/scenarios/sc-067', 'k': 'Mesure'},
 {'j': '2026-12-10', 't': 'Modèles à poids ouverts : jusqu’à 79 % de l’usage sur OpenRouter', 'u': '/scenarios/sc-027', 'k': 'Mesure'},
]
for n in nv:
    assert (DIST / (n['u'].lstrip('/') + '.html')).exists(), n['u']
for x in ev:
    assert (DIST / 'evenements' / (x['id'].lower() + '.html')).exists(), x['id']

# Événements rattachés à chaque fonction (mêmes liens que l'exploration pas à pas : repères et chemins des tâches).
ids = {x['id'] for x in ev}
fn = {}
for f in d['fn']:
    s = set()
    for pr in f['pr']:
        s |= {r['e'] for r in pr['rep']}
        for ch in pr['ch']:
            s |= set(d['chem'][ch]['ev'])
    fn[f['id']] = {'t': f['t'], 'ev': sorted(s & ids)}
data = {'asof': '2026-12-12', 'fam': fam, 'ev': ev, 'mv': mv, 'nv': nv, 'fn': fn}
(DIST / 'essai-accueil-data.js').write_text('window.BASCULE_ACCUEIL=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')

t = (DIST / 'index.html').read_text(encoding='utf-8')
bloc = (pathlib.Path(__file__).parent / 'essai_accueil_vivant_bloc.html').read_text(encoding='utf-8')
haut, bas = bloc.split('<!-- COUPE -->')
t = t.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex">', 1)
a = t.index(' <details class="pas" id="premier-pas">')
t = t[:a] + haut + t[a:]
t = t.replace('<!-- BASCULE TOP3 START -->', bas + '<!-- BASCULE TOP3 START -->', 1)
(DIST / 'essai-accueil.html').write_text(t, encoding='utf-8')
print(len(ev), 'événements,', len(mv), 'réestimations,', len(nv), 'entrées')
