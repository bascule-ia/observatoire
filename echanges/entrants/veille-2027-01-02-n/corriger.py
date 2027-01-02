"""Lot du 2/01/2027 (n) : corrections prouvées par l'audit (corrections-fiches.json garde l'ancienne valeur).
Aucune probabilité. Idempotent. Usage : python3 -I -B <ce fichier>
"""
import csv, hashlib, html, io, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(ICI + '/../../..') + '/'
DATE = '2027-01-02'


def ouvrir(p):
    return open(p, encoding='utf-8', newline='').read()


def ecrire(p, t):
    open(p, 'w', encoding='utf-8', newline='').write(t)


corr = json.load(open(ICI + '/corrections-fiches.json', encoding='utf-8'))
E_ = R + 'dist/exports-v13/documents.csv'
src = ouvrir(E_)
rows = list(csv.reader(io.StringIO(src.lstrip('\ufeff'), newline=''), delimiter=';'))
champs, D = rows[0], [dict(zip(rows[0], r)) for r in rows[1:]]
K = R + 'dist/data/connaissances.json'
brut = ouvrir(K)
k = json.loads(brut)
jd = {r['document']: r for r in k['documents']}
for c in corr:
    r = next(x for x in D if x['document'] == c['document'])
    v = c['nouveau']
    jd[c['document']][c['champ']] = v
    r[c['champ']] = ' | '.join(v) if isinstance(v, list) else v
out = io.StringIO(newline='')
w = csv.writer(out, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n')
w.writerow(champs)
w.writerows([r[c] for c in champs] for r in D)
ecrire(E_, ('\ufeff' if src.startswith('\ufeff') else '') + out.getvalue())
objet = "Corrections de fiches après audit ; anciennes valeurs : echanges/entrants/veille-2027-01-02-n/corrections-fiches.json."
if not any(x.get('objet') == objet for x in k['meta']['complements']):
    k['meta']['complements'].append({'date': DATE, 'famille': 'MONDE-2027-01-02-N', 'objet': objet})
ecrire(K, json.dumps(k, ensure_ascii=False, indent=1))

# Auteurs affichés avec les sources (pages scénarios FR/EN et référentiel), par URL.
AUT = {jd[c['document']]['url']: (c['ancien'], c['nouveau']) for c in corr if c['champ'] == 'auteurs' and c['ancien']}
for lg, sep in (('', ' ; '), ('en/', '; ')):
    d = R + 'dist/' + lg + 'scenarios/'
    for n in sorted(os.listdir(d)):
        if not n.endswith('.html'):
            continue
        h = h0 = ouvrir(d + n)
        for url, (a, b) in AUT.items():
            anciens = [a] + ([a.replace('(prépublication)', '(preprint)')] if lg else [])
            for x in anciens:
                h = re.sub('(<a href="%s"[^>]*>)%s · ' % (re.escape(html.escape(url)), re.escape(html.escape(x))),
                           lambda m: m[1] + html.escape(b.replace(' | ', sep)) + ' · ', h)
        if h != h0:
            ecrire(d + n, h)
            print('page', lg + n)

P = R + 'referentiel/scenarios-top100.json'
t = ouvrir(P)
data = json.loads(t)
n = 0


def marcher(o):
    global n
    if isinstance(o, dict):
        a = AUT.get(o.get('url'))
        if a and o.get('author') == a[0]:
            o['author'] = a[1].replace(' | ', ' ; ')
            n += 1
        for v in o.values():
            marcher(v)
    elif isinstance(o, list):
        for v in o:
            marcher(v)


marcher(data)
if n:
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': 'Observatoire, lot de veille du 2/01 (n), corrections après audit',
                              'summary': 'Auteurs de sources corrigés (anciens : arXiv (prépublication), Aos Fatos). Aucune probabilité changée.'})
    u = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    ecrire(P, u)
    ecrire(R + 'dist/data/scenarios.json', u.replace('\n', '\r\n'))
    Q = R + 'dist/data/evaluations.json'
    ecrire(Q, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + hashlib.sha256(u.encode()).hexdigest(), ouvrir(Q)))
print('référentiel', n)
