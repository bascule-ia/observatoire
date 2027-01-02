"""Lot M du 2/01/2027 : échéances passées (statuts des ressources attendues et phrases au futur).
Anciennes valeurs : anciennes-valeurs.json. Aucune probabilité. Idempotent.
Usage : python3 -I -B <ce fichier> <echeances.json>"""
import csv, hashlib, html, io, json, os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(ICI + '/../../..') + '/'
E = json.load(open(sys.argv[1], encoding='utf-8'))
DATE = '2027-01-02'
J = []
def ouvrir(p): return open(R + p, encoding='utf-8', newline='').read()
def ecrire(p, t): open(R + p, 'w', encoding='utf-8', newline='').write(t)
def note(f, ancien, nouveau): J.append({'fichier': f, 'ancien': ancien, 'nouveau': nouveau})

def csv_modifier(p, fonction):
    t = ouvrir(p)
    bom = '\ufeff' if t.startswith('\ufeff') else ''
    fin = '\r\n' if '\r\n' in t else '\n'
    def rendre(rows):
        o = io.StringIO(newline='')
        csv.writer(o, delimiter=';', lineterminator=fin).writerows(rows)
        return bom + o.getvalue()
    rows = list(csv.reader(io.StringIO(t[len(bom):], newline=''), delimiter=';'))
    if rendre(rows) != t:
        print('attention : réécriture CSV non identique avant correction', p)
    if fonction(rows):
        ecrire(p, rendre(rows))

# 1. Ressources attendues
k = json.loads(ouvrir('dist/data/connaissances.json'))
V = [x for x in E if x['cible'].startswith('exports-v13/')]
def attendues(rows):
    c = rows[0]; change = False
    for x in V:
        i = int(re.search(r'ligne (\d+)', x['cible']).group(1)) - 1
        r = rows[i]; titre = r[0]
        assert x['texte_actuel'].startswith(titre), titre
        j = next(a for a in k['veille_ressources_attendues'] if a['titre'] == titre)
        for champ, val in (('statut', x['texte_propose_fr']), ('date_de_verification', DATE)):
            n = c.index(champ)
            if r[n] != val:
                note('veille_ressources_attendues %s | %s' % (titre, champ), r[n], val); r[n] = val; change = True
            j[champ] = val
    return change
csv_modifier('dist/exports-v13/veille_ressources_attendues.csv', attendues)
objet = 'Échéances passées : statuts des ressources attendues et phrases datées ; anciennes valeurs : echanges/entrants/veille-2027-01-02-m/.'
if not any(x.get('objet') == objet for x in k['meta']['complements']):
    k['meta']['complements'].append({'date': DATE, 'famille': 'MONDE-2027-01-02-M', 'objet': objet})
ecrire('dist/data/connaissances.json', json.dumps(k, ensure_ascii=False, indent=1))

# 2. Phrases au futur : (ancien, nouveau)
def prop(n, l): return next(x for x in E if n in x['cible'])['texte_propose_' + l].replace(' (les chiffres cités sur la fiche restent à comparer)', ', les chiffres cités sur la fiche restant à comparer').replace(' (figures quoted on the page still to be compared)', ', figures quoted on the page still to be compared')
POU = " ; un décret d'application a été publié au Journal officiel du 25 juillet 2026 (iGeneration, 26 juillet 2026 ; sort du second non vérifié)"
FR = [
 ('résultats détaillés du 3e trimestre 2026 attendus le 27 novembre 2026', prop('evt-emp-a5', 'fr')),
 ("sous réserve de deux décrets d'application encore attendus au 31 mars 2026", "sous réserve de deux décrets d'application encore attendus au 31 mars 2026" + POU),
 ("La décision finale devrait être adoptée d'ici la fin 2026.", prop('sc-055', 'fr')),
 ('Entrée en vigueur annoncée pour février 2026.', prop('sc-098', 'fr')),
 ('agents autonomes annoncés pour fin 2026.', prop('sc-139', 'fr') + '.'),
]
EN = [
 ('detailed results for the third quarter of 2026 expected on 27 November 2026', prop('evt-emp-a5', 'en')),
 ('subject to two implementing decrees still awaited as of 31 March 2026', 'subject to two implementing decrees still awaited as of 31 March 2026; an implementing decree was published in the Official Journal of 25 July 2026 (iGeneration, 26 July 2026; status of the second not verified)'),
 ('The final decision is expected by the end of 2026.', prop('sc-055', 'en')),
 ('Entry into force announced for February 2026.', prop('sc-098', 'en')),
 ('autonomous agents announced for late 2026.', prop('sc-139', 'en') + '.'),
 ('autonomous agents announced for the end of 2026.', prop('sc-139', 'en') + '.'),
]
def remplacer(s, paires):
    for a, b in paires:
        for x, y in ((a, b), (html.escape(a), html.escape(b))):
            if y not in s:
                s = s.replace(x, y)
    return s

def fichier(p, paires):
    t = ouvrir(p); u = remplacer(t, paires)
    if u != t:
        for a, b in paires:
            if a in t or html.escape(a) in t:
                note(p, a, b)
        ecrire(p, u)
    return u != t

for lg, paires in (('', FR), ('en/', EN)):
    for n in ('evenements/evt-emp-a5', 'evenements/evt-emp-c2', 'evenements/evt-pou-d1', 'scenarios/sc-055', 'scenarios/sc-098', 'scenarios/sc-139'):
        p = 'dist/%s%s.html' % (lg, n)
        fichier(p, paires)
        assert any(b in ouvrir(p) or html.escape(b) in ouvrir(p) for _, b in paires), p
# sources de données (régénération)
for p in ('dist/explorateur-horizontal-data.js', 'dist/explorateur-horizontal-data.json', 'dist/atlas-v11-data.js',
          'dist/atlas-v13-data.js', 'dist/exports-v13/observatoire.json', 'dist/data/connaissances.json',
          'dist/data/catalog-fr.json'):
    fichier(p, FR)
def cellules(p):
    def f(rows):
        change = False
        for r in rows:
            for i, v in enumerate(r):
                u = remplacer(v, FR)
                if u != v:
                    note(p + ' | ' + r[0], v, u); r[i] = u; change = True
        return change
    csv_modifier(p, f)
cellules('dist/exports-v13/documents.csv')
cellules('dist/exports-v13/evenement_sources.csv')
P = 'referentiel/scenarios-top100.json'
t = ouvrir(P); u = remplacer(t, FR)
if u != t:
    d = json.loads(u)
    d['changelog'].append({'date': DATE, 'version': d.get('schema_version'), 'by': 'Observatoire, lot de veille M du 2/01',
                           'summary': 'Phrase « agents autonomes annoncés pour fin 2026 » datée (sc-139). Aucune probabilité changée.'})
    u = json.dumps(d, ensure_ascii=False, indent=2) + '\n'
    note(P, FR[4][0], FR[4][1])
    ecrire(P, u)
    ecrire('dist/data/scenarios.json', u.replace('\n', '\r\n'))
    Q = 'dist/data/evaluations.json'
    ecrire(Q, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + hashlib.sha256(u.encode()).hexdigest(), ouvrir(Q)))

# 3. Mémoire de traduction
m = json.loads(ouvrir('traduction/memoire-en.json'))
M = m['fr_en']; avant = len(M)
for fr, en in list(M.items()):
    a, b = remplacer(fr, FR), remplacer(en, EN)
    if a != fr:
        if b == en: print('EN non transformé', fr[:90])
        M[a] = b
for x in V:
    M.setdefault(x['texte_propose_fr'], x['texte_propose_en'])
# phrases modifiées des fiches DOC-VEI-2727 et DOC-VEI-2286 (lot L)
for c in json.load(open(R + 'echanges/entrants/veille-2027-01-02-l/corrections-fiches.json', encoding='utf-8')):
    if c['document'] == 'DOC-VEI-2727':
        M[c['nouveau']] = None; cle27 = c['nouveau']
    if c['document'] == 'DOC-VEI-2286':
        M[c['nouveau']] = None; cle22 = c['nouveau']
PH = [
 ("[mesuré, déclaré] Dans le modèle principal, le lien joue aussi dans l'autre sens : l'épuisement prédit plus d'usage de l'IA un mois après (β = 0,14). Ce chemin inverse n'est plus significatif dans l'analyse de sensibilité (β = 0,072 ; p = 0,073).",
  "[measured, self-reported] In the main model, the association also runs the other way: burnout predicts more AI use a month later (β = 0.14). This reverse path is no longer significant in the sensitivity analysis (β = 0.072; p = 0.073)."),
]
for fr, en in PH: M[fr] = en
def depuis_page(cle, debut):
    d = R + 'dist/scenarios/'
    for n in sorted(os.listdir(d)):
        if not n.endswith('.html'): continue
        a = [html.unescape(x).strip() for x in re.split(r'<[^>]+>', ouvrir('dist/scenarios/' + n))]
        a = [x for x in a if x]
        if any(debut in x for x in a):
            b = [x for x in (html.unescape(y).strip() for y in re.split(r'<[^>]+>', ouvrir('dist/en/scenarios/' + n))) if x]
            if len(a) != len(b): continue
            for x, y in zip(a, b):
                if debut in x:
                    print('paire', n, x[:70], '=>', y[:70])
                    M[x] = y
                    if x == cle: return
depuis_page(cle27, "Dans le modèle principal, le lien")
depuis_page(cle22, "[décision de justice, lue via un commentaire]")
for cle in (cle27, cle22):
    if M[cle] is None:
        del M[cle]; print('paire complète non trouvée', cle[:80])
ecrire('traduction/memoire-en.json', json.dumps(m, ensure_ascii=False, indent=1) + ('\n' if ouvrir('traduction/memoire-en.json').endswith('\n') else ''))
print('mémoire +', len(M) - avant)
if J and not os.path.exists(ICI + '/anciennes-valeurs.json'):
    open(ICI + '/anciennes-valeurs.json', 'w', encoding='utf-8').write(json.dumps(J, ensure_ascii=False, indent=1) + '\n')
print(len(J), 'valeurs journalisées')
