"""Veille de la nuit du 4 décembre 2026 (lot C) : deux sources restées illisibles au lot NUIT-B-2026-12-04, lues cette fois en source
primaire et versées comme NOUVELLES fiches : OCDE « Digital Economy and Society Outlook 2026 » (PDF officiel reposté par tralac,
oecd.org en 403) et Budget Lab de Yale « Tracking the Impact of AI on the Labor Market » (mise à jour du 1/12/2026). N'efface ni ne
renumérote rien ; ne double aucune URL ni DOI existant ; idempotent. Aucune probabilité, aucun rang ni verdict modifié (assertion).
Usage, depuis la racine du dépôt : python3 -I echanges/entrants/veille-2026-12-04-nuit-c/integrer.py --ecrire
"""
import csv, html, io, json, os, re, sys, unicodedata
ICI = os.path.dirname(os.path.abspath(__file__)) + '/'; R = os.path.abspath(ICI + '../../..') + '/'; EXP = R + 'dist/exports-v13/'
DATE = '2026-12-04'; FAM = 'NUIT-C-2026-12-04'
norm = lambda s: re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', s)).strip()
cle_url = lambda u: re.sub(r'^https?://(www\.)?', '', u.strip().lower()).rstrip('/')
P_OCDE = 'pieces/ocde-deso-2026-extraits.txt'; P_YALE = 'pieces/yale-budget-lab-tracking-extraits.txt'
DOCS = [
 {'cle': 'OCDE', 'piece': P_OCDE, 'sha': 'bf0236af89442d0197a41152d94fe999a70de005dfcaaa1034fa7f76bccbbd7d',
  'titre': 'OECD Digital Economy and Society Outlook 2026', 'auteurs': 'OCDE (auteur collectif)', 'institutions': 'OCDE',
  'date_publication': '2026-11-05', 'url': 'https://www.tralac.org/documents/news/8111-oecd-digital-economy-and-society-outlook-2026/file.html',
  'doi': '10.1787/022ed474-en', 'type': 'rapport', 'langue': 'anglais', 'perimetre_geographique': 'Pays de l\'OCDE',
  'methodologie': "Rapport biennal de l'OCDE (approuvé par le Comité de la politique numérique le 4 septembre 2026), statistiques officielles d'usage du numérique par les entreprises et les personnes en 2025, projections à 2030. Lu en source primaire : PDF officiel OCDE reposté par tralac (oecd.org renvoie 403) ; passages cités du résumé (p. 11-12) et des chapitres sur l'adoption par les entreprises, l'IA générative et les personnes âgées.",
  'population_etudiee': "Entreprises et personnes des pays de l'OCDE",
  'conclusions': [
   ("statistique officielle", "Adoption de l'IA plus limitée que celle du cloud en 2025 : 20 % de l'ensemble des entreprises et 52 % des grandes entreprises.", 'Adoption of artificial intelligence (AI) remained more limited in 2025, at 20% for all firms and 52% for large firms'),
   ("projection", "À l'horizon 2030, l'adoption de l'IA resterait probablement concentrée dans les grandes entreprises sans soutien accru à l'adoption.", 'AI adoption will likely remain skewed towards large firms without increased support for adoption.'),
   ("statistique officielle", "37 % des personnes utilisent l'IA générative en 2025, davantage chez les jeunes, les plus diplômés et les plus hauts revenus.", 'Among individuals, generative AI use reached 37% in 2025'),
   ("statistique officielle", "Les personnes âgées restent en retrait : 14 % utilisent l'IA contre 68 % des 16-24 ans ; 43 % des personnes âgées n'en voient pas l'utilité (25 % des 16-24 ans).", 'Older adults also trail in AI adoption (14% versus 68% for 16–24-year-olds).')],
  'donnees': [
   ("Entreprises utilisant l'IA (toutes tailles)", '20', '%', 'OCDE', '2025', 'statistique officielle', 'at 20% for all firms and 52% for large firms'),
   ("Grandes entreprises utilisant l'IA", '52', '%', 'OCDE', '2025', 'statistique officielle', 'at 20% for all firms and 52% for large firms'),
   ("Personnes utilisant l'IA générative", '37', '%', 'OCDE', '2025', 'statistique officielle', 'generative AI use reached 37% in 2025'),
   ("Personnes âgées utilisant l'IA", '14', '%', 'OCDE', '2025', 'statistique officielle', 'Older adults also trail in AI adoption (14% versus 68% for 16–24-year-olds).'),
   ("16-24 ans utilisant l'IA", '68', '%', 'OCDE', '2025', 'statistique officielle', 'Older adults also trail in AI adoption (14% versus 68% for 16–24-year-olds).'),
   ("Personnes âgées ne voyant pas l'utilité de l'IA (« no need for AI »)", '43', '%', 'OCDE', '2025', 'statistique officielle', '43% perceived no need for AI')],
  'limites_methodologiques': "Moyennes OCDE masquant de forts écarts entre pays ; l'adoption mesure un usage déclaré, pas son intensité ; projections 2030 conditionnelles aux politiques de soutien ; lu sur une copie repostée par tralac, empreinte du PDF consignée.",
  'incertitudes': "Rythme de convergence entre petites et grandes entreprises ; évolution de l'écart d'usage entre générations.",
  'acteurs_associes': '', 'statut_acces': "acquis (PDF officiel OCDE lu pour les passages cités, copie repostée par tralac ; oecd.org renvoie 403)",
  'conditions_reutilisation': 'CC BY 4.0 (OCDE)',
  'liens': [
   ('SC-142', 'renforce', "OCDE (Digital Economy and Society Outlook 2026, 5/11/2026) : en 2025, 14 % des personnes âgées utilisent l'IA contre 68 % des 16-24 ans, et 43 % des âgés n'en voient pas l'utilité ; l'usage suit moins vite que la technique."),
   ('SC-016', 'documente', "OCDE (5/11/2026) : 20 % des entreprises et 52 % des grandes utilisent l'IA en 2025 ; à l'horizon 2030, l'adoption resterait probablement concentrée dans les grandes entreprises sans soutien accru.")]},
 {'cle': 'YALE', 'piece': P_YALE, 'sha': 'd2fc78634c3801e312b025dda4a42dc6abc2ab72c65f294cc8af7973ea383e69',
  'titre': 'Tracking the Impact of AI on the Labor Market', 'auteurs': 'The Budget Lab at Yale', 'institutions': 'The Budget Lab at Yale | Yale University',
  'date_publication': '2026-12-01 (mise à jour)', 'url': 'https://budgetlab.yale.edu/research/tracking-impact-ai-labor-market', 'doi': '',
  'type': 'suivi statistique', 'langue': 'anglais', 'perimetre_geographique': 'États-Unis',
  'methodologie': "Suivi régulier du marché du travail américain : évolution de la structure des métiers, rapprochement entre mesures d'usage de l'IA et emploi ou chômage, analyse en doubles différences synthétiques selon l'exposition à l'IA. Lu en source primaire : page HTML (« Key Takeaways » de la mise à jour du 1er décembre 2026).",
  'population_etudiee': 'Actifs américains',
  'conclusions': [
   ("analyse statistique", "La structure des métiers ne change pas encore d'une façon nettement liée à l'arrivée de l'IA.", 'The occupational mix is not yet changing in ways that clearly align with the introduction of AI into the workforce.'),
   ("analyse statistique", "Les mesures d'usage de l'IA ne montrent aucun lien avec les évolutions de l'emploi ou du chômage.", 'Measures of AI usage show no connection to changes in employment or unemployment.'),
   ("analyse statistique", "Une analyse en doubles différences synthétiques de l'exposition à l'IA ne fait pas encore apparaître d'empreinte nette de l'IA sur le marché du travail.", 'A synthetic differences-in-differences analysis of AI exposure does not yet clearly indicate an AI-related labor market footprint.')],
  'donnees': [],
  'limites_methodologiques': "Seuls les constats de synthèse de la page sont lus (graphiques interactifs non extraits) ; absence d'effet visible à ce jour ne vaut pas absence d'effet futur ; États-Unis seulement.",
  'incertitudes': "Effets possibles encore trop récents ou trop diffus pour apparaître dans les séries ; mises à jour annoncées.",
  'acteurs_associes': 'ACT-VEI-THE-BUDGET-LAB-AT-YALE', 'statut_acces': 'acquis (page lue en source primaire)', 'conditions_reutilisation': 'citation courte',
  'liens': [
   ('SC-129', 'renforce', "Budget Lab de Yale (mise à jour du 1/12/2026) : « The occupational mix is not yet changing in ways that clearly align with the introduction of AI into the workforce. »"),
   ('SC-118', 'renforce', "Budget Lab de Yale (1/12/2026) : « Measures of AI usage show no connection to changes in employment or unemployment. » ; doubles différences synthétiques sans empreinte nette de l'IA.")]},
]

def lire(t):
    src = open(EXP + t + '.csv', encoding='utf-8', newline='').read()
    return src, next(csv.reader(io.StringIO(src), delimiter=';')), list(csv.DictReader(io.StringIO(src), delimiter=';'))
def ecrire(t, champs, rows, src):
    with open(EXP + t + '.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in src else '\n'); w.writeheader(); w.writerows(rows)

def main():
    controle = 0
    for d in DOCS:
        piece = norm(open(ICI + d['piece'], encoding='utf-8').read())
        for p in [c[2] for c in d['conclusions']] + [x[6] for x in d['donnees']] + [re.findall('« (.*?) »', l[2])[0] for l in d['liens'] if '«' in l[2] and d['cle'] == 'YALE']:
            assert norm(p) in piece, p; controle += 1
    T = {t: lire(t) for t in ('documents', 'donnees_quantitatives', 'documents_scenarios')}
    docs = T['documents'][2]
    if any(FAM in r['familles_de_veille'] for r in docs):
        print('Déjà intégré.'); return
    urls = {cle_url(r['url']) for r in docs if r['url']}; dois = {r['doi'].strip().lower() for r in docs if r['doi'].strip()}
    for d in DOCS:
        assert cle_url(d['url']) not in urls and (not d['doi'] or d['doi'].lower() not in dois), d['titre']
    if '--ecrire' not in sys.argv:
        print('contrôle : %d passages retrouvés, aucune URL ni DOI en double' % controle); return
    n = max(int(r['document'].split('-')[-1]) for r in docs if r['document'].startswith('DOC-VEI-'))
    ajout = {'documents': [], 'donnees_quantitatives': [], 'documents_scenarios': []}
    for d in DOCS:
        n += 1; d['id'] = 'DOC-VEI-%04d' % n
        ajout['documents'].append({'document': d['id'], 'titre': d['titre'], 'auteurs': d['auteurs'], 'institutions': d['institutions'], 'date_publication': d['date_publication'],
            'url': d['url'], 'doi': d['doi'], 'type': d['type'], 'langue': d['langue'], 'perimetre_geographique': d['perimetre_geographique'], 'methodologie': d['methodologie'],
            'population_etudiee': d['population_etudiee'], 'conclusions_principales': ' | '.join('[%s] %s' % (c[0], c[1]) for c in d['conclusions']),
            'limites_methodologiques': d['limites_methodologiques'], 'incertitudes': d['incertitudes'], 'sources_contradictoires': '', 'acteurs_associes': d['acteurs_associes'],
            'scenarios_associes': ' | '.join(sorted(l[0] for l in d['liens'])), 'statut_acces': d['statut_acces'], 'transcription': 'sans objet',
            'conditions_reutilisation': d['conditions_reutilisation'], 'date_derniere_verification': DATE, 'familles_de_veille': FAM, 'sha256_piece': d['sha']})
        ajout['donnees_quantitatives'] += [dict(zip(T['donnees_quantitatives'][1], [d['id'], *x, 'oui'])) for x in d['donnees']]
        ajout['documents_scenarios'] += [{'document': d['id'], 'scenario': s, 'lien': l, 'explication': e} for s, l, e in d['liens']]
    fichiers = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8'), delimiter=';'))
    for t, (src, champs, rows) in T.items():
        tout = rows + ajout[t]; ecrire(t, champs, tout, src)
        if isinstance(fichiers.get(t + '.csv'), dict) and 'lignes' in fichiers[t + '.csv']: fichiers[t + '.csv']['lignes'] = len(tout)
        for l in dico[1:]:
            if l and l[0] == t + '.csv' and len(l) > 4: l[4] = str(len(tout))
    json.dump(fichiers, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f: csv.writer(f, delimiter=';').writerows(dico)
    K = R + 'dist/data/connaissances.json'; k = json.load(open(K, encoding='utf-8'))
    for t, rows in ajout.items(): k[t] = k.get(t, []) + rows
    k['meta']['familles'] = sorted(set(k['meta']['familles']) | {FAM})
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet': "Deux sources illisibles au lot NUIT-B-2026-12-04 lues en source primaire et versées : %s (OCDE, Digital Economy and Society Outlook 2026, PDF officiel reposté par tralac, oecd.org en 403) et %s (Budget Lab de Yale, suivi IA et marché du travail, mise à jour du 1/12/2026) ; %d données, %d liens de scénarios." % (DOCS[0]['id'], DOCS[1]['id'], len(ajout['donnees_quantitatives']), len(ajout['documents_scenarios'])), 'controle_des_passages': {'passage retrouvé': controle}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    enrichir()

def enrichir():
    P = R + 'referentiel/scenarios-top100.json'; data = json.load(open(P, encoding='utf-8'))
    avant = json.dumps([(e['id'], e.get('rank'), e.get('status'), e.get('probability'), e.get('tracking')) for e in data['entries']])
    enrichis = {}
    for e in data['entries']:
        aj = {'signals': [], 'secondary_sources': []}
        for d in DOCS:
            for s, l, x in d['liens']:
                if s != e['id']: continue
                ref = '%s (%s, %s ; %s)' % (d['titre'], d['auteurs'].replace(' (auteur collectif)', ''), d['date_publication'][:10], d['id'])
                if l == 'renforce': aj['signals'].append('%s · %s — %s' % (DATE, x, ref))
                if d['url'] not in {z.get('url') for z in (e.get('primary_sources') or []) + (e.get('secondary_sources') or [])}:
                    aj['secondary_sources'].append({'url': d['url'], 'author': d['auteurs'].replace(' (auteur collectif)', ''), 'title': d['titre'], 'date': d['date_publication'][:10], 'reading': 'primaire', 'consulted': DATE,
                        'note': 'Veille de la nuit du 4 décembre 2026 (lot C), lu en source primaire (%s) : %s. Fiche : exports-v13/documents.csv.' % (d['id'], 'renforce le scénario' if l == 'renforce' else 'documente le scénario')})
        if not (aj['signals'] or aj['secondary_sources']): continue
        for kk, v in aj.items():
            if v: e[kk] = (e.get(kk) or []) + v
        enrichis[e['id']] = aj
    resume = "Veille de la nuit du 4 décembre 2026 (lot C) : OCDE Digital Economy and Society Outlook 2026 (%s) et suivi IA et marché du travail du Budget Lab de Yale (%s) lus en source primaire ; %d scénarios enrichis (%s). Aucun verdict, rang ni probabilité modifié." % (DOCS[0]['id'], DOCS[1]['id'], len(enrichis), ', '.join(sorted(enrichis)))
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': 'Claude (Anthropic), veille de la nuit du 04/12/2026 (lot C)', 'summary': resume})
    sw = data.get('sweep') or {}
    data['sweep'] = {**sw, 'date': DATE, 'result': resume, 'covered': sorted(set(sw.get('covered') or []) | {'OCDE (Digital Economy and Society Outlook 2026)', 'Budget Lab de Yale (Tracking the Impact of AI on the Labor Market)'})}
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
    print(json.dumps({'documents': [d['id'] for d in DOCS], 'scenarios_enrichis': sorted(enrichis), 'pages_modifiees': pages}, ensure_ascii=False))

if __name__ == '__main__': main()
