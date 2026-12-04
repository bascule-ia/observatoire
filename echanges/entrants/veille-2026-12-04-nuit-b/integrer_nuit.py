"""Veille de la nuit du 4 décembre 2026 : lecture en source primaire du rapport OCDE « The employment impact of AI » (1/12/2026),
déjà en base sous DOC-VEI-0115 (non lu, accès refusé). Complète cette fiche sans nouvel identifiant ; ajoute données, liens
et signaux de scénarios ; note les sources demandées restées illisibles. Aucune probabilité, aucun rang ni verdict modifié.
Usage, depuis la racine du dépôt : python3 -I echanges/entrants/veille-2026-12-04-nuit-b/integrer_nuit.py --ecrire
"""
import csv, html, io, json, os, re, sys, unicodedata
ICI = os.path.dirname(os.path.abspath(__file__)) + '/'; R = os.path.abspath(ICI + '../../..') + '/'; EXP = R + 'dist/exports-v13/'
DATE = '2026-12-04'; FAM = 'NUIT-B-2026-12-04'; DOC = 'DOC-VEI-0115'
PDF = 'https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/12/the-employment-impact-of-ai_9bf41d88/2d7de510-en.pdf'
PIECE = ICI + 'pieces/ocde-employment-impact-2026-extraits.txt'
norm = lambda s: re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', s)).strip()
MAJ = {'titre': 'The employment impact of AI: Evidence from the 2026 OECD AI Surveys of Employers and Workers',
 'auteurs': 'OCDE (auteur collectif)',
 'methodologie': "Enquêtes OCDE 2026 sur l'IA auprès des employeurs et des travailleurs : plus de 8 000 employeurs et plus de 22 000 travailleurs dans 13 pays de l'OCDE (dont Allemagne, Espagne, Italie, Royaume-Uni, États-Unis) ; données comparables et représentatives. Lu en source primaire : PDF complet (9 pages), passages cités p. 1-3, 5 et 7.",
 'population_etudiee': "Employeurs et travailleurs de 13 pays de l'OCDE (Belgique et Pologne : travailleurs seulement)",
 'conclusions_principales': "[donnée d'enquête] L'IA n'a pas été un moteur majeur de pertes d'emplois : 11 % des employeurs qui adoptent l'IA déclarent une baisse d'effectifs sur un an, et 9 % d'entre eux seulement attribuent un rôle majeur à l'IA (environ 1 % des adoptants). | [donnée d'enquête] Les employeurs adoptants sont plus de trois fois plus nombreux à déclarer une hausse d'effectifs (39 %) qu'une baisse (11 %). | [donnée d'enquête] Quand des réductions liées à l'IA ont lieu, elles touchent davantage les débutants et les moins qualifiés, mais cela ne concerne que 1,7 % des employeurs adoptants. | [donnée d'enquête] 16 % des travailleurs sont extrêmement ou très inquiets de perdre leur emploi à cause de l'IA dans l'année ; les non-utilisateurs sont plus inquiets que les utilisateurs.",
 'limites_methodologiques': "Déclarations d'employeurs et de travailleurs, pas une mesure de l'emploi ; entreprises disparues non interrogées ; sous-échantillon des réductions touchant les débutants trop petit pour une analyse par pays ou secteur.",
 'incertitudes': "Écart possible entre inquiétude des travailleurs et pertes observées ; effets futurs non mesurés.",
 'statut_acces': 'acquis (PDF lu en entier, version directe sur oecd.org)', 'conditions_reutilisation': 'Publication OCDE ; citation courte',
 'date_derniere_verification': DATE, 'familles_de_veille': 'OCDE | ' + FAM, 'sha256_piece': 'c7665516b00a00a9ff3c9365c08af5e2cfc18bf8c42ed17b5d8151ffb24633ac',
 'scenarios_associes': 'SC-112 | SC-118 | SC-129 | SC-138'}
DONNEES = [
 ("Employeurs adoptant l'IA déclarant une baisse d'effectifs sur un an", '11', '%', '13 pays OCDE', '2025-2026', "donnée d'enquête", 'Just 11% of AI-adopting'),
 ("Employeurs adoptant l'IA déclarant une hausse d'effectifs sur un an", '39', '%', '13 pays OCDE', '2025-2026', "donnée d'enquête", 'More than three times as many report an increase (39%) than a decrease (11%).'),
 ("Employeurs adoptant l'IA attribuant un rôle majeur à l'IA dans une baisse d'effectifs", 'environ 1', '%', '13 pays OCDE', '2025-2026', "donnée d'enquête", 'That just 1% of AI-adopting employers say that AI played a'),
 ("Employeurs adoptants dont les réductions liées à l'IA ont surtout touché les débutants", '1,7', '%', '13 pays OCDE', '2025-2026', "donnée d'enquête", 'only 1.7% of AI-adopting employers report'),
 ("Travailleurs extrêmement ou très inquiets de perdre leur emploi à cause de l'IA dans l'année", '16', '%', '13 pays OCDE', '2026', "donnée d'enquête", '16% of workers say they are extremely or very worried about'),
]
LIENS = [
 ('SC-118', 'renforce', "OCDE (1/12/2026), enquêtes employeurs : 39 % des adoptants de l'IA augmentent leurs effectifs contre 11 % qui les réduisent ; environ 1 % attribuent un rôle majeur à l'IA dans une baisse."),
 ('SC-129', 'renforce', "OCDE (1/12/2026) : l'IA n'a pas été un moteur majeur de pertes d'emplois selon plus de 8 000 employeurs de 13 pays."),
 ('SC-112', 'documente', "OCDE (1/12/2026) : quand l'IA entraîne des réductions, les débutants sont plus touchés (47 % des cas), mais cela ne concerne que 1,7 % des employeurs adoptants."),
 ('SC-138', 'renforce', "OCDE (1/12/2026) : 16 % des travailleurs très ou extrêmement inquiets de perdre leur emploi à cause de l'IA dans l'année ; les non-utilisateurs plus inquiets que les utilisateurs."),
]
INACC = [
 ('https://www.oecd.org/en/publications/oecd-digital-economy-and-society-outlook-2026_022ed474-en/full-report.html', 'Défi anti-robot (« Just a moment... »), non contourné ; aucun PDF direct trouvé'),
 ('https://www.oecd.org/en/publications/oecd-primer-on-competition-and-ai-inputs-for-g7-jurisdictions_30a34951-en.html', 'Défi anti-robot (« Just a moment... »), non contourné ; date Crossref 2026-12-04 vérifiée, contenu non lu'),
 ('https://budgetlab.yale.edu/research/tracking-impact-ai-labor-market', 'accès refusé (403, adresse bloquée par le site), non contourné'),
 ('Goldman Sachs Research, note de S. Dong (208 000 suppressions attribuées à l’IA depuis 2023)', 'note réservée aux clients : aucune source primaire publique trouvée sur goldmansachs.com ; chiffre connu par la presse seulement'),
]
ATTENDUE = 'The employment impact of AI (OCDE) : texte intégral'

def lire(t):
    src = open(EXP + t + '.csv', encoding='utf-8', newline='').read()
    return src, next(csv.reader(io.StringIO(src), delimiter=';')), list(csv.DictReader(io.StringIO(src), delimiter=';'))
def ecrire(t, champs, rows, src):
    with open(EXP + t + '.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n'); w.writeheader(); w.writerows(rows)

def main():
    piece = norm(open(PIECE, encoding='utf-8').read())
    for d in DONNEES: assert norm(d[6]) in piece, d[6]
    T = {t: lire(t) for t in ('documents', 'donnees_quantitatives', 'documents_scenarios', 'veille_inaccessibles', 'veille_ressources_attendues')}
    doc = [r for r in T['documents'][2] if r['document'] == DOC][0]
    if FAM in doc['familles_de_veille']:
        print('Déjà intégré.'); return
    if '--ecrire' not in sys.argv:
        print('contrôle : %d passages retrouvés' % len(DONNEES)); return
    doc.update(MAJ)
    ajout = {'donnees_quantitatives': [dict(zip(T['donnees_quantitatives'][1], [DOC, *d, 'oui'])) for d in DONNEES],
             'documents_scenarios': [{'document': DOC, 'scenario': s, 'lien': l, 'explication': e} for s, l, e in LIENS],
             'veille_inaccessibles': [{'url': u, 'cause': c, 'famille_de_veille': FAM, 'date': DATE} for u, c in INACC]}
    for r in T['veille_ressources_attendues'][2]:
        if r['titre'] == ATTENDUE: r['statut'] = 'acquise le 2026-12-04 (lot NUIT-B-2026-12-04)'; r['date_de_verification'] = DATE
    fichiers = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8'), delimiter=';'))
    for t, (src, champs, rows) in T.items():
        tout = rows + ajout.get(t, []); ecrire(t, champs, tout, src)
        if isinstance(fichiers.get(t + '.csv'), dict) and 'lignes' in fichiers[t + '.csv']: fichiers[t + '.csv']['lignes'] = len(tout)
        for l in dico[1:]:
            if l and l[0] == t + '.csv' and len(l) > 4: l[4] = str(len(tout))
    json.dump(fichiers, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f: csv.writer(f, delimiter=';').writerows(dico)
    K = R + 'dist/data/connaissances.json'; k = json.load(open(K, encoding='utf-8'))
    for d in k['documents']:
        if d['document'] == DOC: d.update(MAJ)
    for r in k['veille_ressources_attendues']:
        if r.get('titre') == ATTENDUE: r['statut'] = 'acquise le 2026-12-04 (lot NUIT-B-2026-12-04)'; r['date_de_verification'] = DATE
    for t, rows in ajout.items(): k[t] = k.get(t, []) + rows
    k['meta']['familles'] = sorted(set(k['meta']['familles']) | {FAM})
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet': "Rapport OCDE « The employment impact of AI » (1/12/2026) lu en source primaire : fiche DOC-VEI-0115 complétée sans nouvel identifiant, 5 données, 4 liens de scénarios. Non versés faute de source primaire lisible : OCDE Digital Economy and Society Outlook 2026, primer OCDE concurrence et IA, suivi du Budget Lab de Yale, note Goldman Sachs (208 000).", 'controle_des_passages': {'donnée : passage retrouvé': len(DONNEES)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    enrichir()

def enrichir():
    P = R + 'referentiel/scenarios-top100.json'; data = json.load(open(P, encoding='utf-8'))
    avant = json.dumps([(e['id'], e.get('rank'), e.get('status'), e.get('probability'), e.get('tracking')) for e in data['entries']])
    ref = "The employment impact of AI (OCDE, 2026-12-01 ; %s)" % DOC; enrichis = {}
    for e in data['entries']:
        L = [x for x in LIENS if x[0] == e['id']]
        if not L: continue
        aj = {'signals': ['%s · %s — %s' % (DATE, x[2], ref) for x in L if x[1] == 'renforce'], 'secondary_sources': []}
        if PDF not in {s.get('url') for s in (e.get('primary_sources') or []) + (e.get('secondary_sources') or [])}:
            aj['secondary_sources'].append({'url': PDF, 'author': 'OCDE', 'title': MAJ['titre'], 'date': '2026-12-01', 'reading': 'primaire', 'consulted': DATE,
                'note': 'Veille de la nuit du 4 décembre 2026, lu en source primaire (%s) : %s. Fiche : exports-v13/documents.csv.' % (DOC, 'renforce le scénario' if L[0][1] == 'renforce' else 'documente le scénario')})
        for kk, v in aj.items():
            if v: e[kk] = (e.get(kk) or []) + v
        enrichis[e['id']] = aj
    resume = "Veille de la nuit du 4 décembre 2026 : rapport OCDE « The employment impact of AI » (1/12/2026) lu en source primaire (DOC-VEI-0115 complété) ; %d scénarios enrichis (%s). Aucun verdict, rang ni probabilité modifié. Non versés faute de source primaire lisible : OCDE DESO 2026 et primer concurrence (défi anti-robot), Budget Lab (403), Goldman Sachs (note clients)." % (len(enrichis), ', '.join(sorted(enrichis)))
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': 'Claude (Anthropic), veille de la nuit du 04/12/2026', 'summary': resume})
    sw = data.get('sweep') or {}
    data['sweep'] = {**sw, 'date': DATE, 'result': resume, 'covered': sorted(set(sw.get('covered') or []) | {'OCDE (The employment impact of AI)'})}
    assert json.dumps([(e['id'], e.get('rank'), e.get('status'), e.get('probability'), e.get('tracking')) for e in data['entries']]) == avant
    txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    open(P, 'w', encoding='utf-8').write(txt)
    open(R + 'dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    pages = 0
    for sid, aj in enrichis.items():
        for rel in ('dist/scenarios/', 'dist/en/scenarios/'):
            f = R + rel + sid.lower() + '.html'
            if not os.path.exists(f): continue
            h = open(f, encoding='utf-8').read(); h0 = h
            for titre in ('Signaux à surveiller', 'Signals to watch'):
                if not aj['signals'] or ('<h3>%s</h3>' % titre) not in h: continue
                bloc = ''.join('<p>' + html.escape(v, quote=True) + '</p>' for v in aj['signals'])
                h2 = re.sub(r'(<h3>' + re.escape(titre) + r'</h3>)<p class="fnote">[^<]*</p>', lambda m: m.group(1) + bloc, h, count=1)
                if h2 == h:
                    i = h.find('<h3>%s</h3>' % titre) + len('<h3>%s</h3>' % titre)
                    fin = min([x for x in (h.find('<h3>', i), h.find('</div>', i), h.find('</section>', i)) if x >= 0]); h2 = h[:fin] + bloc + h[fin:]
                h = h2
            src = ''.join('<div class="tracking"><p><a href="' + html.escape(s['url'], quote=True) + '" target="_blank" rel="noopener">' + html.escape(' · '.join(str(s[k]) for k in ('author', 'title', 'date')), quote=True) + '</a></p><p class="fnote">'
                          + ('Reading status: ' if '/en/' in f else 'Lecture : ') + 'primaire · ' + ('Consulted: ' if '/en/' in f else 'Consultation : ') + DATE + '</p><p class="fnote">' + html.escape(s['note'], quote=True) + '</p></div>' for s in aj['secondary_sources'])
            if src:
                for h2t in ('<h2>Sources et attribution</h2>', '<h2>Sources and attribution</h2>'):
                    i = h.find(h2t)
                    if i >= 0:
                        jj = h.find('</section>', i); kk = h.rfind('<p class="notice">Detailed source observations', i, jj); cut = kk if kk >= 0 else jj
                        h = h[:cut] + src + h[cut:]; break
            if h != h0: open(f, 'w', encoding='utf-8').write(h); pages += 1
    print(json.dumps({'scenarios_enrichis': sorted(enrichis), 'pages_modifiees': pages}, ensure_ascii=False))

if __name__ == '__main__': main()
