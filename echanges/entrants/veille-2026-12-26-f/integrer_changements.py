"""25/12/2026 (f) : second lot de changements relus, passages vérifiés à l'URL le 25/12. Cinq fiches retouchées (0308, 0313, 0353,
0364, 0372) et le signal de SC-118 précisé (diffusion « précoce »). DOC-VEI-0376, 0415 rejetées, 0419 inchangée, source liée à 0219 non
versée. Aucune probabilité, aucun scénario nouveau. Idempotent. Après integrer_veille.py.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-26-f/integrer_changements.py
"""
import csv, glob, hashlib, html, importlib.util, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))


def charger(nom, chemin):
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


l = charger('l', ICI + '/integrer_veille.py')
R = l.R
C = json.load(open(ICI + '/changements.json', encoding='utf-8'))


def lire(f):
    return open(f, encoding='utf-8', newline='').read()


def ecrire(f, t):
    open(f, 'w', encoding='utf-8', newline='').write(t)


def remplacer():
    """Remplace chaque texte, brut ou échappé HTML, dans tout ce qui est publié."""
    fichiers = [f for d in ('dist', 'referentiel', 'traduction') for f in glob.glob(R + d + '/**/*', recursive=True)
                if f.endswith(('.html', '.json', '.js', '.csv')) and '/audit-consequences/' not in f]
    paires = []
    for ancien, neuf in C['remplacements']:
        assert ancien not in neuf and ';' not in neuf, ancien  # les CSV sont séparés par « ; »
        paires += [(ancien, neuf), (html.escape(ancien), html.escape(neuf))]
    n = 0
    for f in fichiers:
        t = t0 = lire(f)
        for a, b in paires:
            t = t.replace(a, b)
        if t != t0:
            ecrire(f, t); n += 1
    return n


def fiches():
    E = R + 'dist/exports-v13/'
    K = R + 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    tables = {'documents': l.v.g.lire(E + 'documents.csv')}
    docs = tables['documents'][2]
    for did, champs in C['fiches'].items():
        for rows in (docs, k['documents']):
            r = next(x for x in rows if x['document'] == did)
            for champ, val in champs.items():
                if champ.endswith('+'):
                    if val not in r[champ[:-1]]:
                        r[champ[:-1]] = (r[champ[:-1]] + ' ' + val).strip()
                else:
                    r[champ] = val
    for t, (src, champs, rows) in tables.items():
        with open(E + t + '.csv', 'w', encoding='utf-8', newline='') as f:
            d = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n')
            d.writeheader(); d.writerows(rows)
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    print('fichiers corrigés', remplacer())
    fiches()
    P = R + 'dist/data/evaluations.json'
    h = hashlib.sha256(open(R + 'dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
    ecrire(P, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(P)))
