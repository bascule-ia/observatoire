"""25/12/2026 (z) : chiffres révisés (Eurostat 18/12, Insee 27/11), titulaires dépassés, relation Stanford→Anthropic retirée, citations
de prévisions complétées, liens Lloyd's morts signalés. Anciennes valeurs conservées (corrections.json, donnees.json). Aucune
probabilité, aucune estimation, aucun seuil, aucun état d'événement changé ; evenements.csv et les tables d'estimations non touchés.
Idempotent. Usage : python3 -I -B <ce fichier>
"""
import csv, glob, hashlib, io, html, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI + '/../../..')
charger = lambda n: json.load(open(ICI + '/' + n, encoding='utf-8'))
C, D = charger('corrections.json'), charger('donnees.json')
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)
J = lambda s: json.dumps(s, ensure_ascii=False)
ENC = (lambda s: s, lambda s: html.escape(s, quote=True), lambda s: html.escape(s, quote=False), lambda s: J(s)[1:-1])
PAIRES = [(c['ancien'], c['fr']) for c in C] + [(c['ancien_en'], c['en']) for c in C if c['ancien_en']]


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
    for m in reversed(list(re.finditer(r'"code": %s,' % re.escape(J(code)), t))):
        fin = t.find('}', m.end())
        bloc = t[m.start():fin]
        if '"indicateur"' not in bloc and '"citation_exacte"' not in bloc:
            continue
        for k, v in champs.items():
            bloc = re.sub(r'("%s": )"(?:[^"\\]|\\.)*"' % k, lambda g: g.group(1) + J(v), bloc)
        t = t[:m.start()] + bloc + t[fin:]
    return t


HORS = re.compile(r'exports-v13/(evenements\.csv|estimations)|exports-v11|audit-consequences|corrections-finales/|parcours/dossiers')
fichiers = [f for f in glob.glob('dist/**/*', recursive=True) if f.endswith(('.html', '.json', '.js', '.csv')) and not HORS.search(f)]
for f in sorted(fichiers) + ['traduction/memoire-en.json']:
    t = lire(f); n = remplacer(t)
    n = re.sub(r'("(?:valeur|v)":\s?)25\.23(?=,)', r'\g<1>25.5', n)
    n = n.replace('<b>25.23</b>', '<b>25.50</b>').replace('de services informatiques en 2024;25.23;', 'de services informatiques en 2024;25.5;')
    for x in D['textes']:
        if f == x['fichier'] and x['nouveau'] not in n:
            assert x['ancien'] in n, (f, x['ancien'])
            n = n.replace(x['ancien'], x['nouveau'])
    for code, champs in D['publications'].items():
        if f.endswith('.js') and 'atlas-v' in f:
            n = objet_js(n, code, champs)
    for code, champs in D['references'].items():
        if f.endswith('.js') and 'atlas-v' in f:
            n = objet_js(n, code, champs)
    if n != t:
        if f.endswith('.json'):
            json.loads(n.lstrip('\ufeff'))
        ecrire(f, n)


def appliquer(table):
    def m(r):
        champs = table.get(r.get('code'))
        if champs:
            for k, v in champs.items():
                if k in r:
                    r[k] = v
        return r
    return m


EXP = 'dist/exports-v13/'
lignes_csv(EXP + 'sources_references.csv', appliquer(D['references']))
lignes_csv(EXP + 'sources_probabilites_publiees.csv', appliquer(D['publications']))

# Relation Stanford → Anthropic : usage d'un indice publié, pas un programme commun.
R = D['relation_retiree']
est = lambda r: r['de'] == R['de'] and r['vers'] == R['vers'] and r['type'] == R['type']
total = lignes_csv(EXP + 'acteurs_relations.csv', lambda r: None if est(r) else r)
K = 'dist/data/connaissances.json'
k = json.load(open(K, encoding='utf-8'))
if any(est(r) for r in k['acteurs_relations']):
    k['acteurs_relations'] = [r for r in k['acteurs_relations'] if not est(r)]
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
F = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
if F.get('acteurs_relations.csv', {}).get('lignes', total) != total:
    F['acteurs_relations.csv']['lignes'] = total
    json.dump(F, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    lignes_csv(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', lambda r: dict(r, **{list(r)[4]: str(total)}) if list(r.values())[0] == 'acteurs_relations.csv' else r)

mem = json.load(open('traduction/memoire-en.json', encoding='utf-8'))
neuf = {a: b for a, b in D['traductions'].items() if mem['fr_en'].get(a) != b}
if neuf:
    mem['fr_en'].update(neuf)
    json.dump(mem, open('traduction/memoire-en.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
p = 'dist/data/evaluations.json'
ecrire(p, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(p)))
