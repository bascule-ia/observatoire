"""Ajoute SC-137 « L'interdit officiel, l'usage officieux », hypothèse signée de Clément (4 décembre 2026).

Règle de Clément du 4 décembre 2026 : toute nouvelle hypothèse qui touche Bascule IA est intégrée directement,
sources citées. Aucune probabilité ni échéance n'est créée ; le rang est recalculé ensuite par
tools/bascule_ia_scenarios.py rank. Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/hypothese-2026-12-04-usage-officieux/ajouter_sc137.py
"""
import json
import os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
DATE = '2026-12-04'
PAR = "Claude (Anthropic), hypothèse de Clément du 04/12/2026, par PR"
DOC = 'docs/contexte-cap/references/2026-12-04-interdit-officiel-usage-officieux.md'


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': DATE, 'note': note}


ENTREE = {
    'id': 'SC-137', 'theme': 'Société',
    'title': "L'interdit officiel, l'usage officieux",
    'reference_lead': "Clément Richin, hypothèse de l'observatoire",
    'status': 'audited_first_pass', 'rank': None, 'probability': None,
    'primary_sources': [{'url': None, 'cap_document': DOC, 'author': 'Clément Richin',
                         'title': "Thèse de l'observatoire", 'date': DATE, 'reading': 'primaire', 'consulted': DATE}],
    'historical_audit': None, 'horizon': None,
    'signals': [
        "2026-12-04 · Capacité disponible à partir de texte : des modèles de langage infèrent lieu, revenu ou sexe à partir de messages "
        "Reddit avec jusqu'à 85 % de réussite au premier essai ; l'anonymisation du texte ne protège pas. — Staab, Vero, Balunović, Vechev, "
        "Beyond Memorization: Violating Privacy via Inference with Large Language Models (ICLR 2024)",
        "2026-12-04 · Traits de personnalité inférés de publications sur les réseaux sociaux : corrélation moyenne r = 0,29 avec les traits "
        "déclarés, comparable aux modèles spécialisés. — Peters et Matz, PNAS Nexus (2024)",
        "2026-12-04 · Périmètre de l'interdit : selon la Commission, l'interdiction de l'article 5 §1 f ne vise que l'inférence fondée sur "
        "des données biométriques ; l'inférence d'émotions à partir d'un texte écrit n'en relève pas. — Lignes directrices sur les pratiques "
        "d'IA interdites (4 février 2025)",
    ],
    'counterevidence': [
        "2026-12-04 · Sur 555 entretiens réels transcrits, la personnalité inférée par des modèles de langage corrèle faiblement avec la "
        "personnalité déclarée (r maximal 0,27) : la capacité existe mais reste peu fiable sur des entretiens. — Zhu, Jin et Coifman, "
        "Can LLMs Infer Personality from Real-World Conversations? (arXiv 2507.14355, 2025)",
        "2026-12-04 · Le recrutement est classé à haut risque (annexe III, point 4) : traçabilité, information des personnes et contrôle "
        "humain peuvent réduire l'écart entre usage déclaré et usage réel ; obligations reportées au 2 décembre 2027 (omnibus numérique, "
        "règlement (UE) 2026/1744, selon des sources secondaires). Effet non mesuré.",
    ],
    'impacts': {'individual': None, 'public': None, 'private': None},
    'title_fr': "L'interdit officiel, l'usage officieux",
    'title_en': 'Officially banned, unofficially used',
    'author_type': 'observatory_hypothesis',
    'secondary_sources': [
        src('https://eur-lex.europa.eu/eli/reg/2024/1689/oj', 'Parlement européen et Conseil',
            "Règlement (UE) 2024/1689 sur l'intelligence artificielle : article 5 §1 f (émotions au travail et à l'école, interdit depuis le "
            "2 février 2025), annexe III point 4 (emploi, haut risque), article 99 (sanctions jusqu'à 35 M€ ou 7 % du chiffre d'affaires)",
            '2024-06-13', 'primaire', "Texte officiel : fixe l'interdit et le haut risque."),
        src('https://ai-act-service-desk.ec.europa.eu/sites/default/files/2025-08/guidelines_on_prohibited_artificial_intelligence_practices_established_by_regulation_eu_20241689_ai_act_english_ied3r5nwo50xggpcfmwckm3nuc_112367-1.PDF',
            'Commission européenne', 'Guidelines on prohibited artificial intelligence practices established by Regulation (EU) 2024/1689',
            '2025-02-04', 'a_relire',
            "Interprétation non contraignante : l'interdiction vise l'inférence fondée sur des données biométriques ; le texte écrit est exclu. "
            "Passage repris de résumés juridiques (CMS, Deloitte), à relire dans le document."),
        src('https://arxiv.org/abs/2310.07298', 'Robin Staab, Mark Vero, Mislav Balunović, Martin Vechev (ETH Zurich)',
            'Beyond Memorization: Violating Privacy via Inference with Large Language Models (ICLR 2024)', '2023-10-11', 'a_relire',
            "Attributs personnels inférés de textes Reddit ; ne porte pas sur les émotions ni sur le recrutement."),
        src('https://arxiv.org/abs/2309.08631', 'Heinrich Peters, Sandra Matz',
            'Large language models can infer psychological dispositions of social media users (PNAS Nexus, 2024)', '2024', 'a_relire',
            'Chiffres repris de la version arXiv.'),
        src('https://arxiv.org/abs/2507.14355', 'Jianfeng Zhu, Ruoming Jin, Karin G. Coifman',
            'Can LLMs Infer Personality from Real-World Conversations?', '2025-07', 'a_relire',
            "Fragilise la fiabilité de l'inférence sur des entretiens transcrits ; prépublication."),
    ],
    'tracking': [{'date': DATE, 'verdict': 'non_mesurable',
                  'observation': ("Usage officieux non mesuré : aucune donnée sur l'inférence d'émotions ou de traits hors outil déclaré. "
                                  "Effectivité des contrôles non mesurée : aucune sanction publique vérifiée au titre de l'article 5 au 4 décembre 2026."),
                  'cap_indicator': None, 'source': None}],
    'links': {'cap_indicators': [], 'functions': ['f-rh-et-recrutement', 'f-direction'], 'blind_spots': []},
    'attribution_check': None,
    'added': {'date': DATE, 'by': PAR},
    'changes': [],
    'note': ("Quand une capacité est disponible, bon marché et invisible à l'usage (inférer émotions, comportements et réactions, déjà à "
             "partir de transcriptions texte), l'interdire officiellement n'empêche pas l'usage officieux. Le danger est l'écart entre "
             "usage déclaré et usage réel : une décision peut être influencée par une inférence que personne ne déclare, donc que personne "
             "ne peut contester. Image de Clément : avoir froid avec un tas de bois interdit dans le jardin."),
    'audit': {'date': DATE, 'by': PAR, 'level': 'premier_passage',
              'criteria': {'source': 1, 'ampleur': 2, 'proximite': 1.0, 'concordance': 1.5},
              'ranking_value': None, 'polarity': 'neg',
              'note': ("Hypothèse de l'observatoire : classée comme les autres, sans faveur, poids de source faible tant qu'elle n'a pas de "
                       "bilan. Ampleur moyenne faute de mesure de l'usage officieux.")},
}


def main():
    data = json.load(open(P, encoding='utf-8'))
    if any(e['id'] == 'SC-137' for e in data['entries']):
        print('déjà fait'); return
    data['entries'].append(ENTREE)
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR,
                              'summary': ("Ajout de SC-137 « L'interdit officiel, l'usage officieux », hypothèse signée de Clément : "
                                          "une capacité disponible reste tentante même interdite ; le danger est l'écart entre usage "
                                          "déclaré et usage réel (inférence d'émotions et de traits au travail et au recrutement). "
                                          "Sources : règlement (UE) 2024/1689, lignes directrices de la Commission, études d'inférence "
                                          "à partir de texte. Non mesuré ; aucune probabilité ni échéance.")})
    open(P, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print('SC-137 ajouté')


if __name__ == '__main__':
    main()
