"""25/12/2026 (p) : six fiches revérifiées à la source. L'ancienne formulation est conservée (champ « incertitudes » et corrections.json).
Aucune probabilité, aucun scénario nouveau. Idempotent. Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-26-p/corriger.py
"""
import csv, html, io, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(ICI + '/corrections.json', encoding='utf-8'))
ENC = (lambda s: s, lambda s: html.escape(s, quote=True), lambda s: json.dumps(s, ensure_ascii=False)[1:-1])
FICHIERS = ['dist/exports-v13/documents.csv', 'dist/exports-v13/documents_evenements.csv', 'dist/exports-v13/veille_ressources_attendues.csv',
            'dist/data/connaissances.json', 'dist/corrections-finales-data.js', 'dist/explorateur-horizontal-data.js', 'dist/explorateur-horizontal-data.json']
lire = lambda f: open(f, encoding='utf-8', newline='').read()
ecrire = lambda f, t: open(f, 'w', encoding='utf-8', newline='').write(t)

compte = 0


def remplacer(t):
    global compte
    garde = [e(c['ancien_note']) for c in C for e in ENC]  # la note garde l'ancienne formulation : on n'y touche pas
    for i, n in enumerate(garde):
        t = t.replace(n, '\x00%d\x00' % i)
    for c in C:
        for r in c['remplacements']:
            a, b = r['ancien'], r['fr']
            for e in ENC:
                if e(a) in t and e(b) not in t:
                    compte += t.count(e(a)); t = t.replace(e(a), e(b))
    for i, n in enumerate(garde):
        t = t.replace('\x00%d\x00' % i, n)
    return t


def nature(t):
    # DOC-VEI-0087 : la nature de cette grandeur est « donnée statistique », pas « résultat d'expérimentation »
    return re.sub(r"(Recruter en IA s'accompagne d'une hausse de la productivité du travail[^\n]{0,300}?pas une expérimentation\)\.[^\n{}]{0,80}?)résultat d'expérimentation",
                  r'\1donnée statistique', t)


def noter(r):
    """L'ancienne formulation reste dans la fiche elle-même."""
    for c in C:
        if r.get('document') == c['document'] and c['ancien_note'] not in (r.get('incertitudes') or ''):
            r['incertitudes'] = ' '.join(x for x in (r.get('incertitudes'), c['ancien_note']) if x)


for f in FICHIERS:
    src = t = lire(f)
    if f.endswith('.csv'):  # cellule par cellule : les « ; » ajoutés restent protégés
        bom = '\ufeff' if src.startswith('\ufeff') else ''
        lignes = list(csv.reader(io.StringIO(src[len(bom):], newline=''), delimiter=';'))
        neuves = [[remplacer(x) for x in l] for l in lignes]
        for l in neuves:
            if "donnée statistique" not in l and any('pas une expérimentation' in x for x in l):
                l[:] = ["donnée statistique" if x == "résultat d'expérimentation" else x for x in l]
            if f.endswith('/documents.csv'):
                r = dict(zip(neuves[0], l)); noter(r); l[:] = [r[k] for k in neuves[0]]
        if neuves != lignes:
            out = io.StringIO(newline='')
            csv.writer(out, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n').writerows(neuves)
            ecrire(f, bom + out.getvalue())
        continue
    t = nature(remplacer(t))
    if f == 'dist/data/connaissances.json' and any(c['ancien_note'] not in json.dumps(json.loads(t), ensure_ascii=False) for c in C):
        k = json.loads(t)
        for r in k['documents']:
            noter(r)
        t = json.dumps(k, ensure_ascii=False, indent=1)
    if t != src:
        ecrire(f, t)
M = 'traduction/memoire-en.json'
mem = json.load(open(M, encoding='utf-8'))
for c in C:
    for r in c['remplacements']:
        mem['fr_en'][r['fr']] = r['en']
    mem['fr_en'][c['ancien_note']] = c['ancien_note_en']
json.dump(mem, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('remplacements :', compte)
