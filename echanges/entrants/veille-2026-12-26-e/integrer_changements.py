"""25/12/2026 (e) : changements relus, passages vérifiés à l'URL le 25/12. Trois gestes : corriger partout un texte devenu inexact
(remplacements), ajouter une phrase datée sans écraser (ajouts), compléter les fiches. DOC-VEI-0775 reçoit le rapport officiel israélien.
DOC-VEI-0457 rejetée (rien à changer). Aucune probabilité, aucun scénario nouveau. Idempotent. Après integrer_veille.py.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-26-e/integrer_changements.py
"""
import csv, glob, hashlib, html, importlib.util, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))


def charger(nom, chemin):
    spec = importlib.util.spec_from_file_location(nom, chemin)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


l = charger('l', ICI + '/integrer_veille.py')
w = charger('w', ICI + '/../veille-2026-12-26-d/integrer_valeurs.py')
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
        assert ancien not in neuf, ancien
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
    tables = {t: l.v.g.lire(E + t + '.csv') for t in ('documents', 'donnees_quantitatives')}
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
    quanti = tables['donnees_quantitatives'][2]
    for q in C['quanti']:
        for rows in (quanti, k['donnees_quantitatives']):
            if not any(x['document'] == q['document'] and x['passage'] == q['passage'] for x in rows):
                rows.append({c: q.get(c, '') for c in tables['donnees_quantitatives'][1]})
    for t, (src, champs, rows) in tables.items():
        with open(E + t + '.csv', 'w', encoding='utf-8', newline='') as f:
            d = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n')
            d.writeheader(); d.writerows(rows)
    n = len(quanti)
    P = E + '_fichiers.json'
    fj = json.load(open(P, encoding='utf-8')); fj['donnees_quantitatives.csv']['lignes'] = n
    json.dump(fj, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    P = E + 'DICTIONNAIRE-DES-CHAMPS.csv'
    dico = list(csv.reader(open(P, encoding='utf-8', newline=''), delimiter=';'))
    for x in dico[1:]:
        if x and x[0] == 'donnees_quantitatives.csv' and len(x) > 4:
            x[4] = str(n)
    with open(P, 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\r\n').writerows(dico)
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def source_israel():
    """Le rapport officiel prend la place de l'article de presse dans la source affichée ; aucun second signal."""
    s = C['israel']
    P = R + 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    fait = False
    for e in data['entries']:
        for x in e.get('secondary_sources', []):
            if x.get('url') == s['ancienne_url']:
                x.update(url=s['url'], title=s['titre'], date=s['date'], reading='primaire', note=s['note']); fait = True
    if fait:
        txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        ecrire(P, txt)
        ecrire(R + 'dist/data/scenarios.json', txt.replace('\n', '\r\n'))
    for en, rel in enumerate(('dist/scenarios/', 'dist/en/scenarios/')):
        for f in glob.glob(R + rel + '*.html'):
            t = lire(f)
            motif = (r'(<a href=")%s("[^>]*>[^<]*? · )[^<]*? · 2026-11-25(</a></p><p class="fnote">)%s'
                     % (re.escape(s['ancienne_url']), ('Secondary source' if en else 'Source secondaire')))
            u = re.sub(motif, lambda m: m[1] + html.escape(s['url']) + m[2] + html.escape(s['titre']) + ' · ' + s['date'] + m[3]
                       + ('Primary source' if en else 'Source primaire'), t)
            if u != t:
                ecrire(f, u)


if __name__ == '__main__':
    print('fichiers corrigés', remplacer())
    fiches()
    source_israel()
    w.l, w.VALEURS = l, C['ajouts']
    A = w.ajouts()
    assert all(len(t) <= 400 for a in A.values() for c in ('signals', 'counterevidence') for p in a[c] for t in p)
    print('scénarios', w.referentiel(A))
    print('pages', w.pages(A))
    P = R + 'dist/data/evaluations.json'
    h = hashlib.sha256(open(R + 'dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
    ecrire(P, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(P)))
