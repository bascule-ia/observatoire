"""Rapatrie dans CAP les ajouts faits directement dans le dépôt public (bascule-ia/observatoire, PR 38 : Amazon Ergo, 6/12/2026)
et absents de CAP, pour que l'export ne les efface pas. Ajoute seulement les éléments manquants. Idempotent.
Usage, depuis la racine de CAP : python3 -I <ce fichier> <chemin de dist/data/scenarios.json du dépôt public>
"""
import json, os, sys
CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
pub = json.load(open(sys.argv[1], encoding='utf-8-sig'))
data = json.load(open(P, encoding='utf-8'))
E = {e['id']: e for e in data['entries']}
fait = []
for e in pub['entries']:
    c = E[e['id']]
    for f in ('signals', 'counterevidence', 'secondary_sources', 'changes'):
        for x in e.get(f, []):
            if x not in c.get(f, []):
                c.setdefault(f, []).append(x); fait.append((e['id'], f))
for x in pub.get('changelog', []):
    if x not in data['changelog']:
        data['changelog'].append(x); fait.append(('changelog', x.get('summary', '')[:60]))
if fait:
    open(P, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
print(fait)
