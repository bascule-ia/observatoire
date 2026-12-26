"""25/12/2026 (v) : six formulations du lot s corrigées à la source (dont « +29 % » attribué à tort aux pays pauvres), français resté
sur les pages anglaises et 5 liens document→événement relus. Anciennes valeurs conservées (corrections.json). Aucune probabilité, aucun
scénario nouveau, aucun état d'événement changé ; evenements.csv et les tables d'estimations ne sont pas touchés. Idempotent.
Usage : python3 -I -B <ce fichier>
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
        n.setdefault('changes', []).append({'date': '2026-12-25', 'by': 'Claude (Anthropic), lot de veille v',
                                            'what': 'citations et formulations corrigées à la source (corrections.json)'})
        data['entries'][i] = n; modifies.append(e['id'])
assert avant == fige()
if modifies:
    txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    open(P, 'w', encoding='utf-8').write(txt)

for x in sorted(json.load(open(ICI + '/traductions.json', encoding='utf-8')), key=lambda x: -len(x['fr'])):
    t = lire(x['fichier']); n = t
    for e in ENC[:3]:
        fr, en = e(x['fr']), e(x['en'])
        if fr not in en:
            n = n.replace(fr, en)
    if n != t:
        ecrire(x['fichier'], n); faits.add(x['fichier'])

# Liens document→événement : passage repris mot pour mot de la conclusion de la fiche.
EXP = 'dist/exports-v13/'
table = lambda n: list(csv.DictReader(lire(EXP + n + '.csv').lstrip('\ufeff').splitlines(keepends=True), delimiter=';'))
concl = {r['document']: r['conclusions_principales'] for r in table('documents')}
src = lire(EXP + 'documents_evenements.csv')
champs = next(csv.reader([src.lstrip('\ufeff').splitlines()[0]], delimiter=';'))
anciens = table('documents_evenements')
paires = {(r['document'], r['evenement']) for r in anciens}
rows = []
for x in json.load(open(ICI + '/liens.json', encoding='utf-8')):
    if (x['document'], x['evenement']) not in paires:
        assert x['passage_de_la_conclusion'] in concl[x['document']]
        r = dict(document=x['document'], evenement=x['evenement'], lien=x['role'], passage=x['passage_de_la_conclusion'],
                 explication=x['pourquoi'], date='2026-12-25')
        rows.append({c: r.get(c, '') for c in champs})
if rows:
    eol = '\r\n' if '\r\n' in src else '\n'
    out = io.StringIO(newline='')
    csv.DictWriter(out, fieldnames=champs, delimiter=';', lineterminator=eol).writerows(rows)
    ecrire(EXP + 'documents_evenements.csv', src + ('' if src.endswith('\n') else eol) + out.getvalue())
    total = len(anciens) + len(rows)
    fich = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    if 'lignes' in fich.get('documents_evenements.csv', {}):
        fich['documents_evenements.csv']['lignes'] = total
        json.dump(fich, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    for l in dico[1:]:
        if l and l[0] == 'documents_evenements.csv' and len(l) > 4:
            l[4] = str(total)
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\r\n').writerows(dico)
    K = 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    k['documents_evenements'] += rows
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('liens ajoutés', len(rows))

# Copie publiée identique au référentiel (le lot u n'y avait pas reporté l'historique de quatre fiches).
ecrire('dist/data/scenarios.json', lire(P).replace('\r\n', '\n').replace('\n', '\r\n'))

h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
p = 'dist/data/evaluations.json'
ecrire(p, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(p)))
print(sorted(faits)); print('référentiel', modifies)
