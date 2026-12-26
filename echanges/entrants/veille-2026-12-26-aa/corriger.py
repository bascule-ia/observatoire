"""26/12/2026 (aa) : suite des relectures de la passe 25j. Insee (édition du 27/11), enquête Eurostat 2026 sur l'usage de l'IA et chiffres
révisés signalés ou actualisés, adresses de sources précisées, 7 relations non établies retirées, 1 requalifiée, 3 notes de grandeurs,
résultats 2026 ajoutés aux cartes d'usage de l'IA.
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


def objet_js(t, code, champs):
    """Modifie les champs de chaque objet « "code": "X" … } » des fichiers atlas."""
    for m in reversed(list(re.finditer(r'"code":\s?%s,' % re.escape(J(code)), t))):
        fin = t.find('}', m.end())
        bloc = t[m.start():fin]
        if '"indicateur"' not in bloc and '"citation_exacte"' not in bloc:
            continue
        for k, v in champs.items():
            bloc = re.sub(r'("%s":\s?)"(?:[^"\\]|\\.)*"' % k, lambda g: g.group(1) + J(v), bloc)
        t = t[:m.start()] + bloc + t[fin:]
    return t


HORS = re.compile(r'exports-v13/(evenements\.csv|estimations)|exports-v11|audit-consequences|corrections-finales/|parcours/dossiers')
HORS = re.compile(r'exports-v13/(evenements\.csv|estimations)|exports-v11|audit-consequences|corrections-finales/|parcours/dossiers')
PAIRES = [(a, fr) for a, fr, _ in D['notes']] + [('The dataset does not specify what is counted.', D['notes'][0][2]),
          ('Reserved rights, not power drawn.', D['notes'][1][2])]
fichiers = [f for f in glob.glob('dist/**/*', recursive=True) if f.endswith(('.html', '.json', '.js', '.csv')) and not HORS.search(f)]
for f in sorted(fichiers):
    t = lire(f); n = remplacer(t)
    if f.endswith(('.js', '.json')) and ('atlas-v1' in f or 'explorateur-horizontal' in f or 'observatoire' in f):
        for table in ('references', 'publications'):
            for code, c in D[table].items():
                n = objet_js(n, code, c['nouveau'])
    for fichier, ancien, nouveau in D['textes']:
        if f == fichier and nouveau not in n:
            assert ancien in n, (f, ancien)
            n = n.replace(ancien, nouveau)
    if n != t:
        if f.endswith('.json'):
            json.loads(n.lstrip('\ufeff'))
        ecrire(f, n)


def appliquer(table):
    def m(r):
        c = table.get(r.get('code'))
        if c:
            r.update(c['nouveau'])
        return r
    return m


EXP = 'dist/exports-v13/'
lignes_csv(EXP + 'sources_references.csv', appliquer(D['references']))
lignes_csv(EXP + 'sources_probabilites_publiees.csv', appliquer(D['publications']))

retirees = [tuple(x) for x in D['relations_retirees']]
requal = {tuple(x[:3]): x[3] for x in D['relations_requalifiees']}
cle = lambda r: (r['de'], r['type'], r['vers'])


def relation(r):
    if cle(r) in retirees:
        return None
    if cle(r) in requal:
        r['type'] = requal[cle(r)]
    return r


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
neuf = {a: b for _, a, b in D['notes'] if mem['fr_en'].get(a) != b}
if neuf:
    mem['fr_en'].update(neuf)
    json.dump(mem, open('traduction/memoire-en.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
p = 'dist/data/evaluations.json'
ecrire(p, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(p)))
