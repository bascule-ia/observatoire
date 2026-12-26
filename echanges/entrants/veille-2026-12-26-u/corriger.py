"""25/12/2026 (u) : corrections des passes précédentes restées à faire, relues à la source, et français resté sur les pages
anglaises. Anciennes valeurs conservées (corrections.json, champ « changes » du référentiel). Aucune probabilité, aucun scénario
nouveau ; evenements.csv et les tables d'estimations ne sont pas touchés. Idempotent.
Usage : python3 -I <ce fichier>
"""
import csv, glob, hashlib, html, io, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
C = json.load(open(ICI + '/corrections.json', encoding='utf-8'))
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
ENC = (lambda s: s, lambda s: html.escape(s, quote=True), lambda s: html.escape(s, quote=False), lambda s: json.dumps(s, ensure_ascii=False)[1:-1])
PAIRES = [(c['ancien'], c['fr'], c) for c in C] + [(c['ancien_en'], c['en'], c) for c in C if c['ancien_en']]


def remplacer(t, faits=None):
    for a, b, c in PAIRES:
        for e in ENC:
            x, y = e(a), e(b)
            # Déjà corrigé si le nouveau texte contient l'ancien : on protège les occurrences corrigées.
            if x in t:
                n = t.replace(y, '\0').replace(x, y).replace('\0', y)
                if n != t and faits is not None:
                    faits.add(c['sujet'])
                t = n
    return t


faits = set()
fichiers = [f for f in glob.glob('dist/**/*', recursive=True) if f.endswith(('.html', '.json', '.js', '.csv'))]
fichiers += ['traduction/memoire-en.json']
colonnes = lambda t: [len(r) for r in csv.reader(io.StringIO(t, newline=''), delimiter=';')]
for f in sorted(fichiers):
    if re.search(r'exports-v13/(evenements\.csv|estimations)', f):
        continue
    t = lire(f); n = remplacer(t, faits)
    if n != t:
        if f.endswith('.csv'):
            assert colonnes(n) == colonnes(t), f
        elif f.endswith('.json'):
            json.loads(n.lstrip('\ufeff'))
        ecrire(f, n)

# Référentiel : textes seulement, l'historique n'est pas réécrit.
P = 'referentiel/scenarios-top100.json'
data = json.load(open(P, encoding='utf-8'))
fige = lambda: json.dumps([[e.get(k) for k in ('id', 'rank', 'probability', 'tracking')] + [{k: v for k, v in (e.get('observatory_estimate') or {}).items() if not k.startswith('why')}] for e in data['entries']])
avant = fige()


def parcourir(o):
    if isinstance(o, dict):
        return {k: v if k in ('changes', 'changelog') else parcourir(v) for k, v in o.items()}
    if isinstance(o, list):
        return [parcourir(v) for v in o]
    return remplacer(o) if isinstance(o, str) else o


modifies = []
for i, e in enumerate(data['entries']):
    n = parcourir(e)
    if n != e:
        n.setdefault('changes', []).append({'date': '2026-12-25', 'by': 'Claude (Anthropic), lot de veille u',
                                            'what': 'citations et formulations corrigées à la source (corrections.json)'})
        data['entries'][i] = n; modifies.append(e['id'])
assert avant == fige()
if modifies:
    txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    open(P, 'w', encoding='utf-8').write(txt)

for x in json.load(open(ICI + '/traductions.json', encoding='utf-8')):
    t = lire(x['fichier']); n = t
    for e in ENC[:3]:
        fr, en = e(x['fr']), e(x['en'])
        if fr not in en:
            n = n.replace(fr, en)
    if n != t:
        ecrire(x['fichier'], n); faits.add(x['fichier'])

h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
p = 'dist/data/evaluations.json'
ecrire(p, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(p)))
print(sorted(faits)); print('référentiel', modifies)
