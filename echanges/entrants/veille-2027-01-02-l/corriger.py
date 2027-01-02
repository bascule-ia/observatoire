"""Lot du 2/01/2027 : corrections prouvées par l'audit (corrections-fiches.json garde l'ancienne valeur),
accord connaissances.json / CSV (M4), code en double (Y2), colonnes des CSV (Y4). Aucune probabilité. Idempotent.
Usage : python3 -I -B <ce fichier>
"""
import csv, hashlib, html, io, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(ICI + '/../../..') + '/'
EXP = R + 'dist/exports-v13/'
DATE = '2027-01-02'
PAR = 'Observatoire, lot de veille du 2/01, corrections après audit'


def ouvrir(p):
    return open(p, encoding='utf-8', newline='').read()


def ecrire(p, t):
    open(p, 'w', encoding='utf-8', newline='').write(t)


def table(t):
    src = ouvrir(EXP + t + '.csv')
    rows = list(csv.reader(io.StringIO(src.lstrip('\ufeff'), newline=''), delimiter=';'))
    return src, rows[0], [dict(zip(rows[0], r)) for r in rows[1:]]


def sauver(t, src, champs, rows):
    out = io.StringIO(newline='')
    w = csv.writer(out, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n')
    w.writerow(champs)
    w.writerows([r[c] for c in champs] for r in rows)
    ecrire(EXP + t + '.csv', ('\ufeff' if src.startswith('\ufeff') else '') + out.getvalue())


# M4 : le json reçoit les liens du CSV ; le CSV reçoit les textes à jour du json.
K = R + 'dist/data/connaissances.json'
k = json.load(open(K, encoding='utf-8'))
src, champs, liens = table('documents_scenarios')
cle = lambda r: (r['document'], r['scenario'], r['lien'])
deja = {cle(r) for r in k['documents_scenarios']}
k['documents_scenarios'] += [r for r in liens if cle(r) not in deja]
D = table('documents')
jd = {r['document']: r for r in k['documents']}
for r in D[2]:
    j = jd[r['document']]
    j['scenarios_associes'] = r['scenarios_associes']
    if r['document'] == 'DOC-VEI-0277':
        r['limites_methodologiques'] = j['limites_methodologiques']
E_ = table('documents_evenements')
cle = lambda r: tuple(r[c] for c in ('document', 'evenement', 'lien', 'grandeur', 'valeur'))
je = {cle(r): r for r in k['documents_evenements']}
for r in E_[2]:
    if r['document'][-4:] in ('0229', '0074', '0276', '0980'):
        r['explication'] = je[cle(r)]['explication']
sauver('documents_evenements', *E_)

# Corrections de l'audit.
for c in json.load(open(ICI + '/corrections-fiches.json', encoding='utf-8')):
    r = next(x for x in D[2] if x['document'] == c['document'])
    r[c['champ']] = jd[c['document']][c['champ']] = c['nouveau']
sauver('documents', *D)
objet = "Corrections de fiches après audit ; anciennes valeurs : echanges/entrants/veille-2027-01-02-l/corrections-fiches.json."
if not any(x.get('objet') == objet for x in k['meta']['complements']):
    k['meta']['complements'].append({'date': DATE, 'famille': 'MONDE-2027-01-02-L', 'objet': objet})
ecrire(K, json.dumps(k, ensure_ascii=False, indent=1))

# Pages et référentiel : auteurs affichés et deux textes.
AUTEURS = [  # ancien FR/EN affiché -> nouveau
    ('King Mongkut’s University of Technology North Bangkok (revue JRCAD)', 'Université Naresuan ; N.C. Housing Public Company Limited (revue JRCAD)', 'Naresuan University; N.C. Housing Public Company Limited (JRCAD journal)'),
    ('March to Freeze AI (projet porté par Ban RSI)', 'March to Freeze AI', 'March to Freeze AI'),
    ('Lambert et Schindler (Université de Warwick)', 'Peter John Lambert (Université de Warwick et LSE) ; Yannick Schindler (Ellison Institute of Technology, Oxford)', 'Peter John Lambert (University of Warwick and LSE); Yannick Schindler (Ellison Institute of Technology, Oxford)'),
    ('dirigeant de Genese Solution (tribune)', 'Anjani Phuyal, CEO de Genese Solution (tribune)', 'Anjani Phuyal, CEO of Genese Solution (op-ed)'),
]
EN_ANCIENS = ['King Mongkut’s University of Technology North Bangkok (revue JRCAD)', 'March to Freeze AI (project run by Ban RSI)',
              'Lambert and Schindler (University of Warwick)', 'Genese Solution executive (op-ed)']
TEXTES = {
    '': [('[mesuré, déclaré] Le lien joue aussi dans l\'autre sens : l\'épuisement prédit plus d\'usage de l\'IA un mois après (β = 0,14).',
          '[mesuré, déclaré] Dans le modèle principal, le lien joue aussi dans l\'autre sens : l\'épuisement prédit plus d\'usage de l\'IA un mois après (β = 0,14). Ce chemin inverse n\'est plus significatif dans l\'analyse de sensibilité (β = 0,072 ; p = 0,073).'),
         ('[mesuré] Le 9 décembre 2026, la chambre sociale', '[décision de justice, lue via un commentaire] Le 9 décembre 2026, la chambre sociale')],
    'en/': [('[measured, self-reported] The association also runs the other way: burnout predicts more AI use a month later (β = 0.14).',
             '[measured, self-reported] In the main model, the association also runs the other way: burnout predicts more AI use a month later (β = 0.14). This reverse path is no longer significant in the sensitivity analysis (β = 0.072; p = 0.073).'),
            ('[measured] On 9 December 2026 the labour chamber', '[court ruling, read via a commentary] On 9 December 2026 the labour chamber')],
}
for lg, textes in TEXTES.items():
    noms = [(EN_ANCIENS[i] if lg else a, e if lg else f) for i, (a, f, e) in enumerate(AUTEURS)]
    d = R + 'dist/' + lg + 'scenarios/'
    for n in sorted(os.listdir(d)):
        if not n.endswith('.html'):
            continue
        h = h0 = ouvrir(d + n)
        for a, b in noms:
            h = h.replace('>%s · ' % html.escape(a), '>%s · ' % html.escape(b))
        for a, b in textes:
            h = h.replace(html.escape(a), html.escape(b))
        if h != h0:
            ecrire(d + n, h)
            print('page', lg + n)

P = R + 'referentiel/scenarios-top100.json'
t = ouvrir(P)
u = t
for a, f, _ in AUTEURS:
    u = u.replace('"author": "%s"' % a, '"author": "%s"' % f)
if u != t:
    data = json.loads(u)
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR, 'summary':
        'Auteurs de sources corrigés (%s). Aucune probabilité changée.' % ' ; '.join('ancien : ' + a for a, _, _ in AUTEURS)})
    u = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    ecrire(P, u)
    ecrire(R + 'dist/data/scenarios.json', u.replace('\n', '\r\n'))
    h = hashlib.sha256(u.encode()).hexdigest()
    Q = R + 'dist/data/evaluations.json'
    ecrire(Q, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, ouvrir(Q)))

# Y2 : le code CSO en double est renommé.
t = ouvrir(EXP + 'sources_references.csv')
ecrire(EXP + 'sources_references.csv', t.replace('REF-RES-DC-IE-2024;Consommation mesurée', 'REF-RES-DC-IE-2024-CSO;Consommation mesurée'))

# Y4 : « ; » non protégés ; on regroupe la colonne de texte et on la met entre guillemets.
def recoller(nom, avant, apres):
    lignes = ouvrir(EXP + nom + '.csv').split('\n')
    n = avant + 1 + apres
    for i, l in enumerate(lignes):
        corps, fin = (l[:-1], '\r') if l.endswith('\r') else (l, '')
        if i == 0 or '"' in corps:
            continue
        p = corps.split(';')
        if len(p) > n:
            j = len(p) - apres
            p = p[:avant] + ['"' + ';'.join(p[avant:j]) + '"'] + p[j:]
            lignes[i] = ';'.join(p) + fin
    ecrire(EXP + nom + '.csv', '\n'.join(lignes))

recoller('impacts_chiffres', 6, 0)
recoller('estimations_reexaminees', 8, 0)
recoller('DICTIONNAIRE-DES-CHAMPS', 1, 3)
for f in ('impacts_chiffres', 'estimations_reexaminees', 'DICTIONNAIRE-DES-CHAMPS', 'documents', 'documents_evenements'):
    rows = list(csv.reader(io.StringIO(ouvrir(EXP + f + '.csv'), newline=''), delimiter=';'))
    print(f, 'lignes mal formées', sum(len(r) != len(rows[0]) for r in rows[1:]))
