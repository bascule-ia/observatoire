"""Ajoute les deux visions de Clément du 29 novembre 2026 au référentiel : SC-138 (rejet de l'IA) et SC-139 (l'IA conçoit le matériel).

Accord de Clément du 4 décembre 2026 (« Vas-y, tu peux les ajouter »), sur le modèle de SC-107 à SC-111 et SC-137.
Sources : lots de recherche B6 et B7 du 29 novembre 2026 (bascule-ia/echanges/entrants/opus-pro-20261129/), passages contrôlés.
Aucune probabilité ; l'échéance « six mois » de SC-139 est l'appréciation de Clément, non mesurée. Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/visions-2026-11-29-integration/ajouter_sc138_sc139.py
"""
import json
import os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
DATE = '2026-12-04'
PAR = "Claude (Anthropic), visions de Clément du 29/11/2026 intégrées sur son accord du 04/12/2026, par PR"
DOC = 'docs/pro/bascule-ia/propositions/2026-11-29-visions-clement-rejet-ia-et-monde-materiel.md'
B6 = 'Lot B6 du 29/11/2026 (bascule-ia/echanges/entrants/opus-pro-20261129/BASCULE-OPUS-B6-2026-11-29)'
B7 = 'Lot B7 du 29/11/2026 (bascule-ia/echanges/entrants/opus-pro-20261129/BASCULE-OPUS-B7-2026-11-29)'


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': '2026-11-29', 'note': note}


def base(sid, theme, fr, en, note, functions, polarity, ampleur, horizon, tracking, signals, contre, secondaires):
    return {
        'id': sid, 'theme': theme, 'title': fr, 'reference_lead': "Clément Richin, hypothèse de l'observatoire",
        'status': 'audited_first_pass', 'rank': None, 'probability': None,
        'primary_sources': [{'url': None, 'cap_document': DOC, 'author': 'Clément Richin', 'title': "Thèse de l'observatoire",
                             'date': '2026-11-29', 'reading': 'primaire', 'consulted': '2026-11-29'}],
        'historical_audit': None, 'horizon': horizon, 'signals': signals, 'counterevidence': contre,
        'impacts': {'individual': None, 'public': None, 'private': None},
        'title_fr': fr, 'title_en': en, 'author_type': 'observatory_hypothesis', 'secondary_sources': secondaires,
        'tracking': [tracking], 'links': {'cap_indicators': [], 'functions': functions, 'blind_spots': []},
        'attribution_check': None, 'added': {'date': DATE, 'by': PAR}, 'changes': [], 'note': note,
        'audit': {'date': DATE, 'by': PAR, 'level': 'premier_passage',
                  'criteria': {'source': 1, 'ampleur': ampleur, 'proximite': 1.0, 'concordance': 1.5},
                  'ranking_value': None, 'polarity': polarity,
                  'note': "Hypothèse de l'observatoire : classée comme les autres, sans faveur, poids de source faible tant qu'elle n'a pas de bilan."},
    }


SC138 = base(
    'SC-138', 'Société', "La défiance envers l'IA monte si elle n'est pas prise en charge",
    'Distrust of AI rises if it is not addressed',
    ("Dans tous les scénarios, une phase de rejet de l'IA et des robots se met en place ; elle existe déjà un peu et "
     "s'exacerbe si elle n'est pas prise en charge. Après la mise en concurrence des populations par la mondialisation, "
     "c'est la population mondiale face à l'IA. Dimension transversale, pas un chemin de plus. Effet supposé, à confronter : "
     "sans réponse, l'opposition se renforce."),
    ['f-direction'], 'mix', 3, None,
    {'date': DATE, 'verdict': 'non_mesurable',
     'observation': ("Sondages contrastés : hausse en France chez Odoxa (47 % en 2017, 59 % en 2026, formulations différentes) "
                     "et aux États-Unis chez Pew (37 % puis 50-52 %, plateau), stabilité chez Ipsos et dans l'Eurobaromètre. "
                     "Contestations locales de centres de données en hausse, mais motivées en justice par l'urbanisme ou "
                     "l'environnement. Aucun recensement des grèves, sabotages ou participants : la part du rejet de l'IA "
                     "n'est pas mesurée."),
     'cap_indicator': None, 'source': None},
    [
        "2026-11-29 · France : l'IA perçue comme une menace par 59 % des personnes interrogées en février 2026 (47 % disaient en 2017 qu'elle leur faisait peur ; formulations différentes) ; 66 % des ouvriers contre 34 % des cadres. — Odoxa, Baromètre de l'économie, mars 2026",
        "2026-11-29 · États-Unis : part des « plus inquiets qu'enthousiastes » de 37 % (2021) à 52 % (2023) puis 50 % (2025) : hausse puis plateau. — Pew Research Center, 17/09/2025",
        "2026-11-29 · Europe : plus de 100 organisations dans 15 pays réclament un moratoire sur les grands centres de données (journées d'action des 6-7/11/2026). — Euronews, 05/11/2026",
        "2026-11-29 · États-Unis : projets de centres de données bloqués ou retardés par l'opposition locale, recensés chaque trimestre. — Data Center Watch",
        "2026-11-29 · Conflits sociaux qui encadrent l'IA : accord des scénaristes (WGA, 2023) ; mises en demeure des comédiens de doublage contre le clonage de voix (janvier 2026).",
    ],
    [
        "2026-11-29 · L'adoption progresse vite : usage de l'IA générative de 20 % à 48 % des Français en deux ans (CRÉDOC) ; part des entreprises utilisant l'IA multipliée par trois depuis 2023 (Insee Première n° 2120).",
        "2026-11-29 · Eurobaromètre 554 : vision positive des robots et de l'IA au travail stable depuis 2017 (62 %) ; la crainte pour l'emploi recule.",
        "2026-11-29 · Pew, 25 pays (2025) : l'ambivalence domine, pas le rejet.",
        "2026-11-29 · Les tribunaux motivent les suspensions de centres de données par l'urbanisme ou l'environnement, pas par l'IA (Alixan, tribunal administratif de Grenoble, 2026).",
    ],
    [
        src('https://www.agipi.com/wp-content/uploads/2026/03/Odoxa-Barometre-de-leconomie-Mars-2026.pdf', 'Odoxa pour AGIPI, BFM Business et Challenges',
            "Baromètre de l'économie, mars 2026", '2026-03-05', 'primaire', B6 + ' : va dans le sens de l\'hypothèse ; deux vagues aux formulations différentes.'),
        src('https://www.pewresearch.org/science/2025/09/17/how-americans-view-ai-and-its-impact-on-people-and-society/', 'Pew Research Center',
            'How Americans View AI and Its Impact on People and Society', '2025-09-17', 'primaire', B6 + ' : hausse puis plateau.'),
        src('https://www.pewresearch.org/global/2025/10/15/how-people-around-the-world-view-ai/', 'Pew Research Center',
            'How People Around the World View AI', '2025-10-15', 'primaire', B6 + ' : ambivalence plutôt que rejet (fragilise).'),
        src('https://www.ipsos.com/sites/default/files/ct/news/documents/2025-06/Ipsos-AI-Monitor-2025_0.pdf', 'Ipsos',
            'Ipsos AI Monitor 2025', '2025-06', 'primaire', B6 + ' : nervosité stable en France (52, 49, 50 %).'),
        src('https://cec-managers.org/wp-content/uploads/2025/02/Artificial-Intelligence-and-the-future-of-work_SP554__report_en.pdf', 'Commission européenne',
            'Eurobaromètre spécial 554 : Artificial Intelligence and the future of work', '2025-02', 'primaire', B6 + ' : stabilité depuis 2017 (fragilise).'),
        src('https://fr.euronews.com/2026/11/05/en-europe-plus-de-100-organisations-reclament-un-moratoire-sur-les-grands-centres-de-donne', 'Euronews',
            'En Europe, plus de 100 organisations réclament un moratoire sur les grands centres de données', '2026-11-05', 'primaire', B6 + ' : va dans le sens de l\'hypothèse.'),
        src('https://www.datacenterwatch.org/q1-2026', 'Data Center Watch', 'Data Center Watch, page du premier trimestre 2026', '2026', 'primaire',
            B6 + ' : série trimestrielle des projets bloqués ou retardés.'),
        src('https://grenoble.tribunal-administratif.fr/content/download/240702/document/2605946_Datacenter.pdf', 'Tribunal administratif de Grenoble',
            'Ordonnance de suspension du permis du centre de calcul d\'Alixan', '2026', 'primaire', B6 + ' : motif d\'urbanisme ou d\'environnement, pas l\'IA.'),
        src('https://www.insee.fr/fr/statistiques/fichier/version-html/9025878/IP2120.pdf', 'Insee', 'Insee Première n° 2120', '2026', 'primaire',
            B6 + ' : adoption en forte hausse (fragilise).'),
    ])

SC139 = base(
    'SC-139', 'Industrie', "L'IA conçoit le matériel, pas seulement le texte et le code",
    'AI designs hardware, not just text and code',
    ("Des modèles d'IA conçoivent déjà des cartes électroniques avec un certain taux de réussite, et ce taux serait largement "
     "dépassé dans environ six mois (appréciation de Clément, 29/11/2026). Le monde matériel est donc touché, au-delà du "
     "monde intellectuel. Aucun autre scénario ni événement de l'observatoire ne traite de la conception du matériel par l'IA."),
    ['f-production-et-operations', 'f-informatique'], 'mix', 2,
    {'earliest': 2027.4, 'median': 2027.4, 'latest': 2027.4,
     'as_stated': "Le taux de réussite des modèles d'IA en conception de cartes électroniques serait largement dépassé dans environ six mois (appréciation de Clément du 29/11/2026)", 'stated_by': 'Clément Richin, appréciation non mesurée'},
    {'date': DATE, 'verdict': 'non_mesurable',
     'observation': ("Aucune série à banc d'essai constant pour la conception de cartes : les taux publiés (8,15 % HWE-Bench, "
                     "81,3 % PCBSchemaGen, 40 % sur le sous-ensemble réel le plus dur de PCBWorld) ne se comparent pas. "
                     "Le délai de six mois ne peut être ni confirmé ni infirmé à ce jour."),
     'cap_indicator': None, 'source': None},
    [
        "2026-11-29 · Cartes électroniques : schémas générés à 81,3 % de réussite sur PCBBench (PCBSchemaGen, 2026) ; routage par agent de 94,9 à 100 % sur trois sous-ensembles de PCBWorld (novembre 2026). — arXiv 2602.00510, 2611.08175",
        "2026-11-29 · Une carte de 843 composants routée à 98 % par un outil d'IA a démarré au premier essai (Quilter, décembre 2025 ; un seul prototype, chiffres de l'éditeur).",
        "2026-11-29 · Puces en production : DSO.ai (Synopsys) a dépassé 100 puces passées en fabrication ; agents autonomes annoncés pour fin 2026. — Tom's Hardware, 28/09/2026",
        "2026-11-29 · Google déclare utiliser AlphaChip pour le placement de ses puces TPU (2024).",
    ],
    [
        "2026-11-29 · Bancs proches de la production encore bas : HWE-Bench 8,15 % (mars 2026) ; CVDP 34 % au plus (2025) ; RealBench 0 % au niveau système (2025). — arXiv 2603.18102, 2506.14074, 2507.16200",
        "2026-11-29 · Une réévaluation indépendante d'AlphaChip note des confirmations encore manquantes. — arXiv 2302.11014 (révisé 2026)",
        "2026-11-29 · Laboratoire autonome A-Lab : résultat corrigé à la baisse (36 composés réalisés sur 57 cibles, Nature, janvier 2026).",
        "2026-11-29 · L'effet de la conception électronique par IA sur l'emploi en France n'est pas mesuré.",
    ],
    [
        src('https://arxiv.org/abs/2603.18102', 'Auteurs de HWE-Bench', 'HWE-Bench : schémas de cartes à partir de fiches techniques réelles', '2026-03-18', 'a_relire', B7 + ' : 8,15 % ; résumé seul lu.'),
        src('https://arxiv.org/abs/2602.00510', 'Auteurs de PCBSchemaGen', 'PCBSchemaGen : schémas PCB par LLM avec vérificateur et réparation', '2026-01-31', 'a_relire', B7 + ' : 81,3 % sur PCBBench ; résumé seul lu.'),
        src('https://arxiv.org/abs/2611.08175', 'Auteurs de PCBRouteAgent', 'PCBRouteAgent et PCBWorld-Bench : routage de cartes par agent', '2026-11-05', 'a_relire', B7 + ' : 40 % sur le sous-ensemble réel le plus dur ; résumé seul lu.'),
        src('https://iconnect007.com/article/148041/quilter-unveils-worlds-first-computer-designed-by-ai/148038/ein', 'I-Connect007 (communiqué Quilter)',
            'Quilter unveils world\'s first computer designed by AI', '2025-12-10', 'a_relire', B7 + ' : chiffres de l\'éditeur, un seul prototype.'),
        src('https://arxiv.org/abs/2506.14074', 'NVIDIA et coauteurs', 'CVDP : Comprehensive Verilog Design Problems', '2025-06-17', 'a_relire', B7 + ' : 34 % au plus.'),
        src('https://arxiv.org/abs/2507.16200', 'Auteurs de RealBench', 'RealBench : blocs IP Verilog réels avec vérification formelle', '2025-07-22', 'a_relire', B7 + ' : 0 % au niveau système.'),
        src('https://deepmind.google/discover/blog/how-alphachip-transformed-computer-chip-design/', 'Google DeepMind', 'How AlphaChip transformed computer chip design', '2024-09-26', 'primaire', B7 + ' : usage déclaré sur les TPU.'),
        src('https://arxiv.org/abs/2302.11014', 'Cheng, Kahng et coauteurs', 'Assessment of Reinforcement Learning for Macro Placement', '2023-02-21', 'a_relire', B7 + ' : réévaluation indépendante (révisée 2026).'),
        src('https://www.tomshardware.com/tech-industry/semiconductors/synopsys-debuts-autopilot-platform-for-developing-chips-autonomously-using-ai-new-agentengineer-platform-is-poised-for-general-availability-by-the-end-of-2026',
            "Tom's Hardware", 'Synopsys debuts autopilot platform for developing chips autonomously using AI', '2026-09-28', 'primaire', B7 + ' : plus de 100 puces en fabrication avec DSO.ai.'),
    ])


def main():
    data = json.load(open(P, encoding='utf-8'))
    ids = {e['id'] for e in data['entries']}
    ajout = [e for e in (SC138, SC139) if e['id'] not in ids]
    if not ajout:
        print('déjà fait'); return
    data['entries'].extend(ajout)
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR,
                              'summary': ("Ajout des deux visions de Clément du 29/11/2026, sur son accord du 04/12/2026 : SC-138 « La défiance envers "
                                          "l'IA monte si elle n'est pas prise en charge » (dimension transversale) et SC-139 « L'IA conçoit le matériel, "
                                          "pas seulement le texte et le code » (échéance de six mois = appréciation de Clément). Sources : lots B6 et B7 du "
                                          "29/11/2026, passages contrôlés. Suivi « non mesurable » ; aucune probabilité.")})
    open(P, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print('ajoutés :', [e['id'] for e in ajout])


if __name__ == '__main__':
    main()
