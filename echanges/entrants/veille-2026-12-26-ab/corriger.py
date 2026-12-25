"""26/12/2026 (ab) : passe 25k. Titulaire Apec en anglais, seuils 2025/2026 déjà franchis signalés (EVT-VAL-A3, EVT-POP-B2),
mentions de sources corrigées, passages cités complétés, 1 relation non établie retirée.
Anciennes valeurs dans donnees.json. Aucune probabilité, estimation, seuil ni état d'événement changé. Idempotent.
Usage : python3 -I -B <ce fichier>
"""
import csv, glob, hashlib, io, html, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
D = json.load(open(ICI + '/donnees.json', encoding='utf-8'))
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
J = lambda s: json.dumps(s, ensure_ascii=False)
ENC = (lambda s: s, lambda s: html.escape(s, quote=True), lambda s: html.escape(s, quote=False), lambda s: J(s)[1:-1])


def remplacer(t):
    for a, b in PAIRES:
        for e in ENC:
            x, y = e(a), e(b)
            if x in t:  # les occurrences déjà corrigées sont protégées
                t = t.replace(y, '\0').replace(x, y).replace('\0', y)
    return t


def lignes_csv(f, modifier):
    """Réécrit seulement les enregistrements modifiés ; les autres restent à l'octet près."""
    src = lire(f)
    eol = '\r\n' if '\r\n' in src else '\n'
    parts = src.splitlines(keepends=True)
    r = csv.reader(parts, delimiter=';')
    champs = [c.lstrip('\ufeff') for c in next(r)]
    out, fait = parts[:r.line_num], r.line_num
    for row in r:
        brut, fait = ''.join(parts[fait:r.line_num]), r.line_num
        d = dict(zip(champs, row))
        n = modifier(dict(d))
        if n is None:
            continue
        if n != d:
            o = io.StringIO(newline='')
            csv.writer(o, delimiter=';', lineterminator=eol).writerow([n[c] for c in champs])
            brut = o.getvalue()
        out.append(brut)
    ecrire(f, ''.join(out))
    return len(out) - 1


HORS = re.compile(r'exports-v13/(evenements\.csv|estimations)|exports-v11|audit-consequences|corrections-finales/|parcours/dossiers|observation-accords')
PAIRES = D['signaux'] + D['bruts'] + [(a, n) for _, a, n in D['limites']]
P = {(d, a): n for d, a, n, _ in D['passages']}
fichiers = [f for f in glob.glob('dist/**/*', recursive=True) if f.endswith(('.html', '.json', '.js', '.csv')) and not HORS.search(f)]
for f in sorted(fichiers):
    t = lire(f); n = remplacer(t)
    if f.endswith(('.js', '.json')):
        for (d, a), b in P.items():
            for asc in (False, True):
                n = re.sub(r'("(?:passage|p)":\s?)' + re.escape(json.dumps(a, ensure_ascii=asc)),
                           lambda g: g[1] + json.dumps(b, ensure_ascii=asc), n)
    for a, b in D['textes']:
        if a in n and b not in n:
            n = n.replace(a, b)
    if n != t:
        if f.endswith('.json'):
            json.loads(n.lstrip('\ufeff'))
        ecrire(f, n)

EXP = 'dist/exports-v13/'
lignes_csv(EXP + 'donnees_quantitatives.csv',
           lambda r: dict(r, passage=P.get((r['document'], r['passage']), r['passage'])))
def cite(r):
    k = next(c for c in r if 'passage' in c and c != 'passage_verifie')
    return dict(r, **{k: P.get((r[next(iter(r))], r[k]), r[k])})


lignes_csv(EXP + 'documents_evenements.csv', cite)
retirees = [tuple(x) for x in D['relations_retirees']]
relation = lambda r: None if (r['de'], r['type'], r['vers']) in retirees else r
total = lignes_csv(EXP + 'acteurs_relations.csv', relation)
K = 'dist/data/connaissances.json'
k = json.load(open(K, encoding='utf-8'))
neuves = [x for x in (relation(dict(r)) for r in k['acteurs_relations']) if x]
if neuves != k['acteurs_relations']:
    k['acteurs_relations'] = neuves
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
F = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
if F['acteurs_relations.csv']['lignes'] != total:
    F['acteurs_relations.csv']['lignes'] = total
    json.dump(F, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    lignes_csv(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', lambda r: dict(r, **{list(r)[4]: str(total)}) if list(r.values())[0] == 'acteurs_relations.csv' else r)

mem = json.load(open('traduction/memoire-en.json', encoding='utf-8'))
neuf = {a: b for a, b in D['traductions'] if mem['fr_en'].get(a) != b}
if neuf:
    mem['fr_en'].update(neuf)
    json.dump(mem, open('traduction/memoire-en.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
p = 'dist/data/evaluations.json'
ecrire(p, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(p)))
