"""Ajoute SC-141 « L'ADN métier devient explicite » et SC-142 « Temps technique, temps humain »,
hypothèses signées de Clément du 4 décembre 2026 (règle du même jour : intégration directe, sources citées).
Aucune probabilité ni échéance. Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/hypotheses-2026-12-04-adn-temps/ajouter_sc141_sc142.py
"""
import json
import os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
DATE = '2026-12-04'
PAR = "Claude (Anthropic), hypothèse de Clément du 04/12/2026, par PR"
LEAD = "Clément Richin, hypothèse de l'observatoire"


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': DATE, 'note': note}


def primaire(doc):
    return [{'url': None, 'cap_document': doc, 'author': 'Clément Richin', 'title': "Thèse de l'observatoire",
             'date': DATE, 'reading': 'primaire', 'consulted': DATE}]


GAW = src('https://economics.mit.edu/sites/default/files/2026-11/GenerativeAIatWork_qjae044.pdf',
          'Erik Brynjolfsson, Danielle Li, Lindsey Raymond', 'Generative AI at Work (Quarterly Journal of Economics, 140(2), 2025)',
          '2025', 'primaire', "Lu le 04/12/2026 : +15 % en moyenne, +30 % pour les moins qualifiés ; capture des comportements des meilleurs, "
                               "y compris tacites ; conclusion sur la contribution des meilleurs à l'entraînement et sa rémunération.")
BBD = src('https://www.nber.org/papers/w32966', 'Alexander Bick, Adam Blandin, David J. Deming',
          'The Rapid Adoption of Generative AI (NBER w32966)', '2024', 'primaire',
          "Lu le 04/12/2026 : 39,5 % des 18-64 ans après deux ans, contre 20 % pour internet (deux ans) et l'ordinateur (trois ans) ; "
          "au travail 27 % contre 25 %.")

SC141 = {
    'id': 'SC-141', 'theme': 'Entreprise',
    'title': "L'ADN métier devient explicite",
    'reference_lead': LEAD, 'status': 'audited_first_pass', 'rank': None, 'probability': None,
    'primary_sources': primaire('docs/contexte-cap/references/2026-12-04-adn-metier-explicite.md'),
    'historical_audit': None, 'horizon': None,
    'signals': [
        "2026-12-04 · Savoir tacite capturé et diffusé, mesuré : sur 5 172 conseillers d'un service client, un assistant entraîné sur les "
        "conversations des meilleurs augmente la productivité de 15 % en moyenne et de 30 % chez les moins qualifiés ; les auteurs y voient "
        "la diffusion des comportements des plus performants, y compris tacites. — Brynjolfsson, Li et Raymond, Quarterly Journal of Economics (2025)",
        "2026-12-04 · Gestes enregistrés à grande échelle pour entraîner des robots : Scale AI annonce plus de 100 000 heures de vidéo, "
        "Memories.ai plus d'un million d'heures en un mois. — MIT Technology Review (1er avril 2026) ; Fortune (10 novembre 2026)",
    ],
    'counterevidence': [
        "2026-12-04 · Le savoir capturé peut s'appauvrir : les meilleurs conseillers suivent davantage les suggestions de l'IA, même quand "
        "elles réduisent un peu la qualité ; avec moins de contributions originales, les versions suivantes pourraient moins bien résoudre "
        "les problèmes nouveaux. — Brynjolfsson, Li et Raymond (2025)",
        "2026-12-04 · Le revers de la captation : caméras frontales imposées dans des usines de pays du Sud, accord passé avec la direction "
        "et non les travailleurs, souvent sans rémunération directe, dispositif servant aussi de surveillance. En France, toute collecte "
        "doit être annoncée au salarié (Code du travail, L1222-4) et le CSE consulté sur les moyens de contrôle (L2312-38). — The Guardian, "
        "repris par eWeek (2026), source secondaire",
    ],
    'impacts': {'individual': None, 'public': None, 'private': None},
    'title_fr': "L'ADN métier devient explicite",
    'title_en': 'Tacit know-how becomes explicit',
    'author_type': 'observatory_hypothesis',
    'secondary_sources': [
        src('https://www.nber.org/papers/w20485', 'David H. Autor', "Polanyi's Paradox and the Shape of Employment Growth (NBER w20485)",
            '2014', 'a_relire', "Le savoir tacite (« nous savons plus que nous ne pouvons dire ») protégeait les tâches de l'automatisation."),
        GAW,
        src('https://www.technologyreview.com/2026/04/01/1134863/humanoid-data-training-gig-economy-2026-breakthrough-technology/',
            'MIT Technology Review (Michelle Kim)', 'The gig workers who are training humanoid robots at home', '2026-04-01', 'primaire',
            "Lu le 04/12/2026 : travailleurs en Inde et au Nigeria filmant leurs gestes (15 $ de l'heure pour un témoin) ; Micro1, Scale AI."),
        src('https://fortune.com/2026/11/10/exclusive-in-the-race-for-robot-training-data-ex-meta-researchers-startup-turns-to-gig-workers-with-cameras/',
            'Fortune', 'Startup Memories.ai launches platform for gig workers to make POV videos to train robots', '2026-11-10', 'primaire',
            "Lu le 04/12/2026 : plus d'un million d'heures en un mois, objectif 10 millions d'ici mars 2027 ; formulaires de consentement."),
        src('https://www.eweek.com/news/factory-workers-cameras-ai-robot-training/', 'eWeek (d\'après The Guardian)',
            "Factories Are Strapping Cameras to Workers' Heads So Robots Can Learn Their Jobs", '2026', 'a_relire',
            'Source secondaire : article du Guardian à lire directement.'),
        src('https://arxiv.org/abs/2510.07161', 'arXiv 2510.07161', 'Integrating Domain Knowledge into Process Discovery Using Large Language Models',
            '2025-10', 'a_relire', "Un modèle de langage interroge des experts pour décrire un processus ; prépublication."),
    ],
    'tracking': [{'date': DATE, 'verdict': 'non_mesurable',
                  'observation': ("Formalisation du savoir-faire par l'IA dans les organisations non mesurée ; partage de la valeur du savoir "
                                  "capturé non mesuré ; seule une étude de terrain (service client) mesure la diffusion d'un savoir tacite."),
                  'cap_indicator': None, 'source': None}],
    'links': {'cap_indicators': [], 'functions': ['f-direction', 'f-rh-et-recrutement', 'f-production-et-operations'], 'blind_spots': []},
    'attribution_check': None, 'added': {'date': DATE, 'by': PAR}, 'changes': [],
    'note': ("Le savoir-faire d'une organisation (savoir-faire, savoir-être, outils, données) était une sorte d'inconscient collectif, mal "
             "connu. L'IA le rend explicite par trois voies : structurer données et processus devient rapide, ce qui oblige à se demander "
             "qui on est et comment on fait ; les données livrent des explications ; l'enregistrement des gestes et des répétitions capture "
             "ce qui ne se disait pas. Revers : un savoir explicite se transmet, mais se capte, se surveille et se remplace aussi plus "
             "facilement (voir SC-137)."),
    'audit': {'date': DATE, 'by': PAR, 'level': 'premier_passage',
              'criteria': {'source': 1, 'ampleur': 3, 'proximite': 1.0, 'concordance': 2},
              'ranking_value': None, 'polarity': 'mix',
              'note': ("Hypothèse de l'observatoire : classée comme les autres, sans faveur, poids de source faible tant qu'elle n'a pas de "
                       "bilan. Sens mitigé : transmission et compréhension de soi, mais aussi appropriation et surveillance.")},
}

SC142 = {
    'id': 'SC-142', 'theme': 'Société',
    'title': 'Temps technique, temps humain : un écart qui se creuse',
    'reference_lead': LEAD, 'status': 'audited_first_pass', 'rank': None, 'probability': None,
    'primary_sources': primaire('docs/contexte-cap/references/2026-12-04-temps-technique-temps-humain.md'),
    'historical_audit': None, 'horizon': None,
    'signals': [
        "2026-12-04 · L'IA générative arrive plus vite que les vagues précédentes : 39,5 % des Américains de 18 à 64 ans l'utilisent deux ans "
        "après le premier produit grand public, contre 20 % pour internet après deux ans et pour l'ordinateur après trois ans. — Bick, Blandin "
        "et Deming, NBER w32966 (2024)",
        "2026-12-04 · L'arrivée des technologies s'accélère, pas leur usage en profondeur : sur 15 technologies et 166 pays, le délai moyen "
        "d'arrivée est estimé à 45 ans et l'écart entre pays se réduit d'environ deux ans par décennie d'invention ; l'intensité d'usage, elle, "
        "ne converge pas. — Comin et Mestieri, NBER w16379 (2010)",
        "2026-12-04 · Précédent : l'électricité a mis des décennies à produire ses gains, le temps de réorganiser les usines ; la « courbe en J » "
        "décrit le même délai pour l'IA (investissements invisibles en organisation et compétences). — P. David (1990) ; Brynjolfsson, Rock et "
        "Syverson (2021)",
    ],
    'counterevidence': [
        "2026-12-04 · Au travail, l'IA générative ne s'est pas diffusée plus vite que l'ordinateur : 27 % d'usage deux ans après son lancement, "
        "contre 25 % pour l'ordinateur après trois ans ; l'écart de vitesse vient surtout de l'usage personnel (34 % contre 5 %). — Bick, "
        "Blandin et Deming (2024)",
        "2026-12-04 · Un délai de mise en œuvre long (courbe en J) laisse aussi du temps pour s'adapter, et l'IA peut servir à comprendre et "
        "à se former plus vite. Effet non mesuré.",
    ],
    'impacts': {'individual': None, 'public': None, 'private': None},
    'title_fr': 'Temps technique, temps humain : un écart qui se creuse',
    'title_en': 'Technical time, human time: a widening gap',
    'author_type': 'observatory_hypothesis',
    'secondary_sources': [
        BBD,
        src('https://www.nber.org/papers/w16379', 'Diego A. Comin, Martí Mestieri', 'An Intensive Exploration of Technology Diffusion (NBER w16379)',
            '2010', 'primaire', "Lu le 04/12/2026 : délais d'adoption de 45 ans en moyenne (35 ans selon une autre méthode) ; dispersion des "
                                "délais en baisse ; pas de convergence de l'intensité d'usage."),
        src('https://www.nber.org/papers/w25148', 'Erik Brynjolfsson, Daniel Rock, Chad Syverson',
            'The Productivity J-Curve: How Intangibles Complement General Purpose Technologies (NBER w25148 ; AEJ: Macroeconomics, 2021)',
            '2021', 'a_relire', 'Délai entre une technologie générale et ses gains, le temps des investissements immatériels ; s\'appuie sur le précédent de l\'électrification (P. David, 1990).'),
    ],
    'tracking': [{'date': DATE, 'verdict': 'non_mesurable',
                  'observation': ("Écart entre vitesse du changement et vitesse de compréhension ou de formation non mesuré, ni son "
                                  "accélération ; seules les vitesses d'adoption sont mesurées."),
                  'cap_indicator': None, 'source': None}],
    'links': {'cap_indicators': [], 'functions': ['f-direction', 'f-rh-et-recrutement'], 'blind_spots': []},
    'attribution_check': None, 'added': {'date': DATE, 'by': PAR}, 'changes': [],
    'note': ("Chaque vague technique (industrialisation, électrification, informatique, mondialisation) a demandé un temps humain pour être "
             "comprise et mise en œuvre. Ce temps reste lent, alors que le temps technique raccourcit : avec l'IA, le référentiel bouge "
             "plus vite que la compréhension, l'écart s'accélère et perd des gens. Lié à SC-141 (rendre le savoir-faire explicite aide à "
             "rattraper) et SC-138 (un écart non pris en charge nourrit le rejet)."),
    'audit': {'date': DATE, 'by': PAR, 'level': 'premier_passage',
              'criteria': {'source': 1, 'ampleur': 3, 'proximite': 1.0, 'concordance': 1.5},
              'ranking_value': None, 'polarity': 'neg',
              'note': ("Hypothèse de l'observatoire : classée comme les autres, sans faveur, poids de source faible tant qu'elle n'a pas de "
                       "bilan. Vitesse d'adoption mesurée ; écart de compréhension non mesuré.")},
}


def main():
    data = json.load(open(P, encoding='utf-8'))
    ids = {e['id'] for e in data['entries']}
    ajout = [e for e in (SC141, SC142) if e['id'] not in ids]
    if not ajout:
        print('déjà fait'); return
    data['entries'].extend(ajout)
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR,
                              'summary': ("Ajout de SC-141 « L'ADN métier devient explicite » et SC-142 « Temps technique, temps humain : un "
                                          "écart qui se creuse », hypothèses signées de Clément du 4 décembre 2026. Sources : Brynjolfsson, "
                                          "Li et Raymond (QJE 2025), MIT Technology Review, Fortune, Autor ; Bick, Blandin et Deming, Comin "
                                          "et Mestieri, Brynjolfsson, Rock et Syverson, David. Non mesuré ; aucune probabilité ni échéance.")})
    open(P, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print('ajouté :', [e['id'] for e in ajout])


if __name__ == '__main__':
    main()
