import json, csv, re, collections, sys
sys.path.insert(0, '/home/user/bascule_paquet/opus-2026-11-29/A2/travail')
from regles import classer, rows
H = '/home/user/bascule_paquet/opus-2026-11-29/'
P = H + 'A2/paquet/'

# Valeurs autorisées
PERT = {'pertinente', 'pertinente comme base de calcul', 'partielle', 'contexte', 'hors sujet'}

INFRA = r'(?i)centres? de données|\bPUE\b|raccordement'
ROBOT = r'(?i)robot|suramortissement'
CLOUD = r'(?i)cloud|nuage|hyperscal'

def regles_complementaires(r, p, a):
    """Règles écrites après lecture des 428 lignes : elles corrigent des familles entières."""
    txt = r['ind'] + ' ' + r['champ']
    if re.search(INFRA, txt) and not re.search(r'(?i)\bIA\b|intelligence artificielle', r['ind']):
        a = ("mesure l’infrastructure (centres de données), pas l’IA seule",
             "la source ne sépare pas la part des usages d’IA dans les centres de données")
    if re.search(ROBOT, txt) and not re.search(r'(?i)humanoïde|autonome|\bIA\b|Waymo', txt):
        a = ("mesure l’automatisation (robots), pas l’IA",
             "un robot industriel n’est pas en lui-même un système d’IA ; la source ne distingue pas")
    if re.search(CLOUD, r['ind']) and not re.search(r'(?i)\bIA\b', r['ind']):
        a = ("hors sujet : mesure le nuage informatique, pas l’IA", "grandeur d’informatique en nuage")
    return p, a

# Corrections ligne par ligne (référence, événement) -> (pertinence, part de l’IA, justification)
# None = garder la valeur de la règle
M = {
 ('PD-01', 'PD4-A1'): ('partielle', None, "toutes tailles d’entreprises ; l’événement vise les 10 à 49 personnes (PD-03 est la bonne série)"),
 ('EDU-FRAUDE-BAC-2025', 'EDU-B1'): ('pertinente comme base de calcul', None, "total des fraudes, toutes causes ; sert de base à la part attribuée à l’IA"),
 ('IA-EFFECTIFS-ENT-UTIL-2025', 'EMP-T1'): ('partielle', None, "part des salariés dans des entreprises utilisatrices ; l’événement compte des entreprises, pas des salariés"),
 ('FIN-FR-UC-FONDSACT', 'FIN-B1'): ('pertinente comme base de calcul', None, "exposition française à un événement américain : la base est française, l’événement est aux États-Unis ; le lien passe par la composition des fonds, non mesurée ici"),
 ('FIN-FR-PATFIN', 'FIN-B1'): ('pertinente comme base de calcul', None, "patrimoine français, événement américain : base de l’exposition, pas de l’événement"),
 ('ORG-PANNE-CROWDSTRIKE-COUT-2024', 'ORG-C1'): ('partielle', ("sans objet : incident d’infrastructure, l’IA n’est pas en cause", ""), "perte estimée pour les entreprises du Fortune 500 (États-Unis) ; l’événement vise des effets en France"),
 ('STA-ANSSI-EXFIL-2024', 'STA-B3'): ('partielle', None, "incidents traités par l’agence de cybersécurité, pas les notifications à l’autorité des données que compte l’événement"),
 ('STA-ANSSI-EXFIL-2025', 'STA-B3'): ('partielle', None, "incidents traités par l’agence de cybersécurité, pas les notifications à l’autorité des données que compte l’événement"),
 ('SCI-LLM-RESUMES-2024', 'SCI-C1'): (None, ("mesure l’IA elle-même", ""), "même grandeur que l’événement (part des résumés traités par un modèle de langue)"),
 ('SCI-RENTO-PH3', 'SCI-B1'): ('pertinente', None, "effectif prévu de l’essai même que vise l’événement (essai mené en Chine)"),
 ('SCI-ESSAIS-FR', 'SCI-B1'): ('contexte', None, "essais impliquant la France ; l’événement porte sur un seul essai mené en Chine"),
 ('PA-13', 'PA1-A1'): ('partielle', ("mesure l’IA elle-même", ""), "entreprises de 250 salariés ou plus utilisant l’IA pour l’administration (Eurostat E_AI_PBAM) ; l’événement vise les directions achats répondant à une enquête professionnelle"),
 ('PD-02', 'PD4-A1'): ('partielle', ("mesure l’IA elle-même", ""), "même indicateur, autre taille (50 à 249) que l’événement (10 à 49)"),
 ('PD-06', 'PD5-A1'): ('partielle', None, "même indicateur, autre taille (10 à 49) que l’événement (250 ou plus)"),
 ('PMC-035', 'PMC3-D1'): ('partielle', None, "sous-population (auteurs-traducteurs) de l’événement (artistes-auteurs de l’écrit et des arts visuels) ; la source dit « ont déjà constaté l’impact de l’IA générative », pas « réduction d’activité due au recours des commanditaires » : voir POINTS-OUVERTS-A2.csv"),
 ('AUT-19', 'AUT-A2'): ('pertinente', None, "même série que l’événement (Remote Labor Index), point antérieur"),
 ('AUT-22', 'AUT-A2'): ('pertinente', None, "même série que l’événement (Remote Labor Index), dernier point"),
 ('AUT-01', 'AUT-C3'): ('pertinente', None, "même série (horizon à 50 % METR), point de départ"),
 ('AUT-05', 'AUT-C3'): ('pertinente', None, "c’est la mesure d’avril 2026 qui sert de référence à l’événement"),
 ('AUT-07', 'AUT-C3'): ('pertinente', None, "rythme de la même série ; c’est un calcul de la source, pas une observation de 2027"),
 ('AUT-46', 'AUT-B1'): ('partielle', ("mesure l’IA elle-même", ""), "engagements volontaires américains ; l’événement vise une décision du Bureau européen de l’IA"),
 ('AUT-46', 'AUT-B3'): (None, ("mesure l’IA elle-même", ""), "respect d’engagements par des laboratoires d’IA : éclaire l’événement sans le mesurer"),
 ('AUT-44', 'AUT-C2'): (None, ("mesure l’IA elle-même", ""), "comportement de modèle en environnement de test, pas un incident public"),
 ('V-EDU-FORM-10', 'EDU-A1'): ('pertinente', None, "même grandeur que l’événement (part des enseignants formés à l’IA)"),
 ('V-EDU-ASSIST-20M', 'EDU-C2'): ('contexte', ("annonce de financement : réalisation non établie", ""), "annonce ministérielle du 7 février 2025 ; voir POINTS-OUVERTS-A2.csv, point 1"),
 ('IA-EFFET-CDI-21-29-EXPOSES', 'EMP-A1'): (None, ("non établie", ""), "exposition à l’IA d’une profession ≠ effet de l’IA ; la source compare des professions exposées et non exposées"),
 ('V-ECART-EXPOSES', 'EMP-A1'): (None, ("non établie", ""), "un écart entre professions exposées et non exposées est un indice, pas une attribution"),
 ('MET-ISCO-OC43-2025', 'EMP-A3'): ('partielle', None, "sous-groupe du champ de l’événement (ISCO 4)"),
 ('V-ACCORDS-IA', 'EMP-B3'): ('partielle', None, "accords dont le titre mentionne l’IA ; l’événement exige un engagement vérifiable sur l’emploi"),
 ('FIN-BOE-NDX-BAISSE', 'FIN-B1'): ('pertinente', None, "même indice et même pic que l’événement ; chiffre arrondi par la source (« around »)"),
 ('FIN-AMF-IA-3US', 'FIN-C1'): (None, ("mesure l’IA elle-même", ""), "concentration des prestataires d’IA ; ne mesure ni n’attribue une volatilité"),
 ('IND-HUMANOIDES-VENTES-MONDE-2025', 'IND-C2'): ('pertinente', None, "même grandeur que l’événement (humanoïdes de plus de 140 cm vendus dans le monde)"),
 ('V-IND-HUM-7000', 'IND-B4'): ('partielle', None, "ventes mondiales ; l’événement vise les usines d’un constructeur français"),
 ('ORG-PANNE-AWS-2025-10', 'ORG-C1'): ('pertinente', ("sans objet : incident d’infrastructure, l’IA n’est pas en cause", ""), "antécédent du type d’événement (panne de 8 heures ou plus chez un grand fournisseur)"),
 ('ORG-PANNE-CLOUDFLARE-2025-11', 'ORG-C1'): (None, ("sans objet : incident d’infrastructure, l’IA n’est pas en cause", ""), "panne de moins de 8 heures"),
 ('ORG-PANNE-CROWDSTRIKE-APPAREILS-2024', 'ORG-C1'): (None, ("sans objet : incident d’infrastructure, l’IA n’est pas en cause", ""), ""),
 ('ORG-PANNE-OPENAI-2024-12', 'ORG-C1'): (None, ("mesure l’IA elle-même", ""), "panne d’un fournisseur de modèles d’IA, de moins de 8 heures"),
 ('POU-VSA-ECHEANCE', 'POU-A3'): ('contexte', None, "échéance 2027 remplacée par 2030 selon V-POU-VSA-2030 : deux références d’échéance coexistent dans la fiche"),
 ('POU-VIGINUM-MUNICIPALES-2026', 'POU-B3'): (None, ("non établie", ""), "ingérences détectées ; la source citée ne dit pas qu’elles utilisent l’IA générative"),
 ('POU-VIGINUM-PHENOMENES-2021-2026', 'POU-B3'): (None, ("non établie", ""), "phénomènes manipulatoires, toutes techniques ; la part de l’IA générative n’est pas isolée"),
 ('POU-ACCORD-AFP-MISTRAL', 'POU-C2'): (None, ("mesure l’IA elle-même", ""), "un accord entre un média et une entreprise d’IA : une unité de la grandeur de l’événement"),
 ('RES-EAU-FR-TOTAL', 'RES-A3'): ('partielle', None, "eau directe et indirecte ; l’événement compte l’eau prélevée directement"),
 ('SAN-ASSIST-MED-2025', 'SAN-A3'): (None, ("hors sujet : les assistants médicaux sont des personnels, pas une IA", ""), ""),
 ('SAN-PECAN-2024', 'SAN-A2'): (None, ("non établie", ""), "dispositifs médicaux numériques, pas seulement à IA"),
 ('SCI-LLM-EVAL-ICLR', 'SCI-C1'): (None, ("mesure l’IA elle-même", ""), "usage de modèles de langue dans des évaluations, pas dans des résumés biomédicaux"),
 ('STA-UGAP-HYPER-2025', 'STA-A3'): ('pertinente', None, "même grandeur que l’événement (part des fournisseurs extra-européens dans le nuage public)"),
 ('RES-PART-IA-FR', 'RES-B3'): ('contexte', None, "part de l’IA calculée pour les usages français (centres en France et à l’étranger) ; l’événement est une décision de collecte"),
 ('STA-CROWDSTRIKE-PART', 'STA-C1'): (None, ("sans objet : incident d’infrastructure, l’IA n’est pas en cause", ""), ""),
 ('PI-19', 'PI2-C1'): (None, None, "jeunes développeurs en CDI ; l’événement compte des projets de recrutement de techniciens : grandeur voisine"),
 ('FIN-CAPEX-AMZN-2025', 'FIN-B2'): (None, ("non établie", ""), "investissements totaux du groupe (comptes consolidés mondiaux, groupe américain) ; la part de l’IA n’est pas isolée par la société"),
 ('FIN-CAPEX-GOOGL-2025', 'FIN-B2'): (None, ("non établie", ""), "investissements totaux du groupe (comptes consolidés mondiaux, groupe américain) ; la part de l’IA n’est pas isolée par la société"),
 ('FIN-CAPEX-META-2025', 'FIN-B2'): (None, ("non établie", ""), "investissements totaux du groupe (comptes consolidés mondiaux, groupe américain) ; la part de l’IA n’est pas isolée par la société"),
 ('FIN-CAPEX-MSFT-2026', 'FIN-B2'): (None, ("non établie", ""), "investissements totaux du groupe (comptes consolidés mondiaux, groupe américain) ; la part de l’IA n’est pas isolée par la société"),
 ('FIN-CAPEX-ORCL-2026', 'FIN-B2'): (None, ("non établie", ""), "investissements totaux du groupe (comptes consolidés mondiaux, groupe américain) ; la part de l’IA n’est pas isolée par la société"),
}
JUST_A = {
 'mesure l’IA elle-même': "adoption, usage, capacité, infrastructure ou incident liés à l’IA : ce n’est pas une mesure d’effet",
 'non établie': "grandeur toutes causes : la source ne sépare pas l’effet de l’IA",
}

out = []; used = set()
rows.sort(key=lambda r: (r['role'] != 'carte', r['role'] != 'calcul d’ampleur', r['ev'], r['ref']))
for i, r in enumerate(rows, 1):
    (p, pj), (a, aj), tr, te = classer(r)
    p_, a_ = regles_complementaires(r, (p, pj), (a, aj))
    (p, pj), (a, aj) = p_, a_
    k = (r['ref'][4:], r['ev'][4:]); revue = 'règle relue, maintenue'
    if k in M:
        used.add(k); mp, ma, mj = M[k]; revue = 'corrigée à la main'
        if mp: p = mp
        if ma: a = ma[0]; aj = ma[1] or JUST_A.get(a, '')
        if mj: pj = mj
    assert p in PERT, p
    out.append({
        'n': i, 'référence': r['ref'], 'événement': r['ev'], 'rôle dans la fiche': r['role'],
        'indicateur': r['ind'], 'valeur': r['val'], 'unité': r['unite'], 'période': r['per'],
        'territoire de la référence': tr, 'territoire de l’événement': te,
        'champ de la référence': r['champ'], 'population de l’événement': r['evpop'],
        'Q1 population, champ, période : verdict': p, 'Q1 justification': pj,
        'Q2 part de l’IA : verdict': a, 'Q2 justification': aj,
        'passage (citation retrouvée à la pièce)': re.sub(r'\s+', ' ', r['cit'] or '').strip() or 'non documenté',
        'pièce': r['piece'], 'relecture d’origine': r['fic'], 'fidélité relevée par la relecture d’origine': r['fidele'] or 'non documenté',
        'revue A2': revue,
    })
missing = set(M) - used
assert not missing, missing
with open(P + 'PERTINENCE-ET-PART-IA-387-REFERENCES.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter=';'); w.writeheader(); w.writerows(out)
c = {'lignes': len(out), 'références': len({o['référence'] for o in out}),
     'rôle': collections.Counter(o['rôle dans la fiche'] for o in out),
     'Q1': collections.Counter(o['Q1 population, champ, période : verdict'] for o in out),
     'Q2': collections.Counter(o['Q2 part de l’IA : verdict'] for o in out),
     'revue': collections.Counter(o['revue A2'] for o in out),
     'cartes_Q1': collections.Counter(o['Q1 population, champ, période : verdict'] for o in out if o['rôle dans la fiche'] == 'carte'),
     'cartes_Q2': collections.Counter(o['Q2 part de l’IA : verdict'] for o in out if o['rôle dans la fiche'] == 'carte'),
     'sans_passage': sum(o['passage (citation retrouvée à la pièce)'] == 'non documenté' for o in out)}
json.dump(c, open(H + 'A2/travail/_comptes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(c, ensure_ascii=False, indent=1))
