"""Le libellé sous chaque source ajoutée le 31/12 reprend la nature réelle du lien (nuance, renforce…) au lieu de
« documente » pour tous ; et « deliberate », absent du français, est retiré d'un texte anglais. Idempotent. Depuis la racine."""
import csv, json, re, os
def lire(t):
    return list(csv.DictReader(open('dist/exports-v13/%s.csv' % t, encoding='utf-8-sig'), delimiter=';'))
docs = {r['document'] for r in lire('documents') if r['familles_de_veille'].startswith('MONDE-2026-12-31')}
V = {'renforce': ('renforce', 'supports'), 'nuance': ('nuance', 'qualifies'), 'fragilise': ('fragilise', 'weakens')}
n = 0
for r in lire('documents_scenarios'):
    d, s, l = r['document'], r['scenario'], r['lien']
    if d not in docs or l not in V:
        continue
    for en, (f, a, b) in enumerate((('dist/scenarios/', ' (%s) : documente le scénario.' % d, ' (%s) : %s le scénario.' % (d, V[l][0])),
                                    ('dist/en/scenarios/', ' (%s): documents the scenario.' % d, ' (%s): %s the scenario.' % (d, V[l][1])))):
        p = f + s.lower() + '.html'
        if os.path.exists(p):
            h = open(p, encoding='utf-8', newline='').read()
            if a in h:
                open(p, 'w', encoding='utf-8', newline='').write(h.replace(a, b)); n += 1
for p in ['dist/exports-v13/documents.csv', 'dist/data/connaissances.json', 'dist/data/scenarios.json', 'referentiel/scenarios-top100.json', 'traduction/memoire-en.json', 'dist/en/scenarios/sc-013.html']:
    h = open(p, encoding='utf-8', newline='').read()
    if 'increased deliberate practice changes' in h:
        open(p, 'w', encoding='utf-8', newline='').write(h.replace('increased deliberate practice changes', 'increased practice changes')); print('deliberate', p)
P = 'dist/data/evaluations.json'
import hashlib
x = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
t = open(P, encoding='utf-8', newline='').read()
open(P, 'w', encoding='utf-8', newline='').write(re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + x, t))
print('libellés corrigés', n)
