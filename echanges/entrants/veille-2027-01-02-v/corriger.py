#!/usr/bin/env python3
"""Lot V du 2/01/2027 : corrections de fiches après relecture à la source.
Anciennes valeurs : anciennes-valeurs.json. Aucune probabilité. Idempotent."""
import os, json
ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(ICI + '/../../..') + '/'
J = []
def remplacer(p, ancien, nouveau, portee=None):
    """Remplace dans le fichier p ; portee = repère : seulement les lignes (ou l'objet) qui le contiennent."""
    with open(R + p, encoding='utf-8', newline='') as f: t = f.read()
    if portee is None:
        n = t.count(ancien); u = t.replace(ancien, nouveau)
    else:
        L = t.split('\n'); n = 0
        for i, l in enumerate(L):
            if portee in l and ancien in l: n += 1; L[i] = l.replace(ancien, nouveau)
        u = '\n'.join(L)
    if u != t:
        with open(R + p, 'w', encoding='utf-8', newline='') as f: f.write(u)
        J.append({'fichier': p, 'repere': portee, 'ancien': ancien, 'nouveau': nouveau, 'fois': n})
D = 'dist/exports-v13/documents.csv'
A = 'Reddy A, Kim TM, McCoy LG, Ramaswamy A, Wang X, Eiss B, Ganti A, Acholonu-Fomin N, Fortenko A, Sanapala S, Kim SE, Gupta S, Nadkarni G, Shah NH, Topol E, Luo L, Rajpurkar P'
remplacer(D, ';Science;Science;', ';%s;Harvard Medical School et coauteurs (revue Science);' % A, 'DOC-VEI-1158;')
remplacer(D, 'Enquête par courriel répétée quatre ans', 'Questionnaire en ligne (Google Forms), demandé par courriel, répété quatre ans', 'DOC-VEI-1844;')
remplacer(D, 'Yarmouk University | Clarkson University', 'Yarmouk University | Chercheur indépendant (Winnipeg) | Clarkson University', 'DOC-VEI-1965;')
remplacer(D, 'Journal of Cleaner Production', 'Institut de Cologne pour les énergies renouvelables, TH Köln (Allemagne)', 'DOC-VEI-1619;')
remplacer(D, 'Non précisées dans la notice', 'MIT Media Lab ; Serent Corporation ; University College Dublin ; Beth Israel Deaconess Medical Center', 'DOC-VEI-1311;')
remplacer(D, 'pour un même médecin', 'chez le ou les mêmes médecins (nombre non indiqué)', 'DOC-VEI-1895;')
remplacer(D, 'Un seul médecin, un seul hôpital', 'Nombre de médecins non indiqué, un seul hôpital', 'DOC-VEI-1895;')
for p in ('dist/scenarios/sc-126.html', 'dist/en/scenarios/sc-126.html'):
    remplacer(p, '>Science · Abandonment of safe medical advice', '>Reddy et al. (Science) · Abandonment of safe medical advice')
import re
def bloc(ident, ancien, nouveau, p='dist/data/connaissances.json'):
    """Remplace dans les seuls objets JSON dont "document" vaut ident."""
    with open(R + p, encoding='utf-8', newline='') as f: t = f.read()
    morceaux = re.split(r'(?="document": ?")', t); n = 0
    for i, m in enumerate(morceaux):
        if re.match(r'"document": ?"%s"' % ident, m) and ancien in m:
            n += m.count(ancien); morceaux[i] = m.replace(ancien, nouveau)
    if n and nouveau not in ancien:
        with open(R + p, 'w', encoding='utf-8', newline='') as f: f.write(''.join(morceaux))
        J.append({'fichier': p, 'repere': ident, 'ancien': ancien, 'nouveau': nouveau, 'fois': n})
bloc('DOC-VEI-1158', '"auteurs": "Science"', '"auteurs": "%s"' % A)
bloc('DOC-VEI-1158', '"institutions": "Science"', '"institutions": "Harvard Medical School et coauteurs (revue Science)"')
bloc('DOC-VEI-1844', 'Enquête par courriel répétée quatre ans', 'Questionnaire en ligne (Google Forms), demandé par courriel, répété quatre ans')
bloc('DOC-VEI-1965', 'Yarmouk University | Clarkson University', 'Yarmouk University | Chercheur indépendant (Winnipeg) | Clarkson University')
bloc('DOC-VEI-1619', '"institutions": "Journal of Cleaner Production"', '"institutions": "Institut de Cologne pour les énergies renouvelables, TH Köln (Allemagne)"')
bloc('DOC-VEI-1311', 'Non précisées dans la notice', 'MIT Media Lab ; Serent Corporation ; University College Dublin ; Beth Israel Deaconess Medical Center')
bloc('DOC-VEI-1895', 'pour un même médecin', 'chez le ou les mêmes médecins (nombre non indiqué)')
bloc('DOC-VEI-1895', 'Un seul médecin, un seul hôpital', 'Nombre de médecins non indiqué, un seul hôpital')
bloc('DOC-VEI-1895', 'mesuré sur un seul médecin par le vendeur', 'mesuré par le vendeur, nombre de médecins non indiqué')
remplacer('dist/exports-v13/documents_scenarios.csv', 'mesuré sur un seul médecin par le vendeur', 'mesuré par le vendeur, nombre de médecins non indiqué', 'DOC-VEI-1895;')
remplacer('dist/en/scenarios/sc-118.html', 'generative AI cut one doctor&#x27;s average discharge-summary writing time', 'generative AI cut the average discharge-summary writing time')
print(len(J), 'valeurs corrigées')
if J:
    j = ICI + '/anciennes-valeurs.json'
    avant = json.load(open(j, encoding='utf-8')) if os.path.exists(j) else []
    with open(j, 'w', encoding='utf-8') as f: json.dump(avant + J, f, ensure_ascii=False, indent=1)
