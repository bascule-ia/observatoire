"""Ajoute SC-140 « La course au titre : beaucoup investissent, peu amortissent », hypothèse signée de Clément (4 décembre 2026).

Règle de Clément du 4 décembre 2026 : toute nouvelle hypothèse qui touche Bascule IA est intégrée directement, sources citées.
Inclut sa précision du même jour (les puces sont un consommable). Aucune probabilité ni échéance. Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/hypothese-2026-12-04-course-au-titre/ajouter_sc140.py
"""
import json
import os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
DATE = '2026-12-04'
PAR = "Claude (Anthropic), hypothèse de Clément du 04/12/2026, par PR"
DOC = 'docs/contexte-cap/references/2026-12-04-course-au-titre-clubs-de-foot-ia.md'


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': DATE, 'note': note}


ENTREE = {
    'id': 'SC-140', 'theme': 'Économie',
    'title': 'La course au titre : beaucoup investissent, peu amortissent',
    'reference_lead': "Clément Richin, hypothèse de l'observatoire",
    'status': 'audited_first_pass', 'rank': None, 'probability': None,
    'primary_sources': [{'url': None, 'cap_document': DOC, 'author': 'Clément Richin', 'title': "Thèse de l'observatoire",
                         'date': DATE, 'reading': 'primaire', 'consulted': DATE}],
    'historical_audit': None, 'horizon': None,
    'signals': [
        "2026-12-04 · Financement de l'IA par la dette en forte hausse : 279 Md$ de financements par dette liés aux centres de données en 2026 (au jour de la publication), contre 108 Md$ en 2025 ; les dépenses d'investissement des grands fournisseurs de cloud dépassent leurs flux de trésorerie. — LSEG ; FactSet (2026)",
        "2026-12-04 · Engagements hors bilan (baux, garanties) estimés de quelques centaines de milliards à plusieurs milliers de milliards de dollars selon le périmètre ; chiffres d'analystes non comparables. — UBS (2026)",
        "2026-12-04 · Une part de la dépense est un consommable : serveurs amortis sur 5 à 6 ans, Amazon passé de 6 à 5 ans pour une partie de ses serveurs au 1er janvier 2025 ; des critiques jugent le matériel d'IA sans valeur au bout de 3 ans. — Fortune, 15/04/2026",
        "2026-12-04 · Précédent du football : clubs européens au-delà de 30 Md€ de revenus en 2025 mais en perte agrégée ; défaillances de clubs ayant misé sur un titre (Leeds 2007, Rangers 2012, Parme 2015, Bordeaux 2024). — UEFA, European Club Finance and Investment Landscape 2025",
    ],
    'counterevidence': [
        "2026-12-04 · Les clubs disparaissent rarement : 85 des 88 clubs de la Football League anglaise de 1923 existent encore ; ils sont restructurés ou rachetés, actionnaires et créanciers perdent. Les acteurs de l'IA en difficulté sont eux aussi souvent absorbés plutôt que liquidés. — S. Szymanski",
        "2026-12-04 · Les plus gros investisseurs financent surtout sur les bénéfices d'autres activités, et le marché de l'IA n'a pas forcément un seul gagnant (le cloud fait vivre plusieurs acteurs rentables) ; l'infrastructure lourde (bâtiments, énergie) reste utilisable.",
    ],
    'impacts': {'individual': None, 'public': None, 'private': None},
    'title_fr': 'La course au titre : beaucoup investissent, peu amortissent',
    'title_en': 'The title race: many invest, few recoup',
    'author_type': 'observatory_hypothesis',
    'secondary_sources': [
        src('https://ecfil.uefa.com/2025', 'UEFA', 'The European Club Finance and Investment Landscape (2025)', '2026', 'a_relire',
            "Revenus au-delà de 30 Md€ ; perte agrégée d'environ 1,1 Md€ selon un résumé (Football Benchmark), à relire dans le rapport."),
        src('https://cepr.org/voxeu/columns/dominance-football-application-suttons-theory-endogenous-sunk-costs', 'Stefan Szymanski (VoxEU)',
            "Dominance in football: an application of Sutton's theory of endogenous sunk costs", 'non documenté', 'a_relire',
            'Survie des clubs malgré les pertes (fragilise la faillite généralisée).'),
        src('https://deepblue.lib.umich.edu/bitstream/handle/2027.42/138218/sjpe12134.pdf?sequence=1', 'Stefan Szymanski',
            'Entry into exit: insolvency in English professional football (Scottish Journal of Political Economy)', '2017', 'a_relire',
            "Les défaillances passent par l'administration judiciaire, pas par la disparition du club."),
        src('https://www.lseg.com/en/insights/data-analytics/data-center-financing-will-the-growth-continue', 'LSEG',
            'Data centre financing: Will the growth continue?', '2026', 'a_relire', 'Dette liée aux centres de données : 279 Md$ en 2026, 108 Md$ en 2025.'),
        src('https://insight.factset.com/hyperscalers-tap-external-financing-as-ai-capex-outruns-cash-flow', 'FactSet',
            'Hyperscalers Tap External Financing as AI Capex Outruns Cash Flow', '2026', 'a_relire', 'Dépenses au-delà des flux de trésorerie.'),
        src('https://www.ubs.com/us/en/assetmanagement/insights/investment-outlook/the-red-thread/trt-end-year-2026/articles/webs-of-ai-debt.html',
            'UBS Asset Management', 'AI debt webs: Unpicking capital, compute and credit', '2026', 'a_relire', 'Engagements hors bilan selon le périmètre.'),
        src('https://fortune.com/2026/04/15/data-centers-hyperscalers-spending-billions-on-hardware-thats-worthless-in-3-years/', 'Fortune',
            "Data centers: hyperscalers spending billions on hardware that's worthless in 3 years", '2026-04-15', 'a_relire',
            'Durée de vie économique du matériel (précision de Clément) ; thèse de critiques, contestée.'),
    ],
    'tracking': [{'date': DATE, 'verdict': 'non_mesurable',
                  'observation': ("Aucune défaillance d'un grand acteur de l'IA de pointe à ce jour ; dette et engagements hors bilan en hausse "
                                  "mais non comparables entre sources ; la structure « un seul gagnant » du marché n'est pas mesurée."),
                  'cap_indicator': None, 'source': None}],
    'links': {'cap_indicators': [], 'functions': ['f-direction', 'f-finance-et-comptabilite'], 'blind_spots': []},
    'attribution_check': None, 'added': {'date': DATE, 'by': PAR}, 'changes': [],
    'note': ("Comme les clubs de football qui s'endettent pour un titre qu'un seul gagnera, les acteurs de l'IA investissent pour être "
             "premiers alors que peu amortiront leurs dépenses ; ceux qui financent la course par la dette sans devenir premiers se "
             "fragilisent. Précision de Clément : une part de l'investissement est un consommable (puces amorties en quelques années), "
             "qui doit être rentabilisé avant la génération suivante."),
    'audit': {'date': DATE, 'by': PAR, 'level': 'premier_passage',
              'criteria': {'source': 1, 'ampleur': 3, 'proximite': 1.0, 'concordance': 1.5},
              'ranking_value': None, 'polarity': 'mix',
              'note': ("Hypothèse de l'observatoire : classée comme les autres, sans faveur, poids de source faible tant qu'elle n'a pas de "
                       "bilan. Sens mitigé : faillites possibles, mais aussi baisse des prix et infrastructure réutilisable.")},
}


def main():
    data = json.load(open(P, encoding='utf-8'))
    if any(e['id'] == 'SC-140' for e in data['entries']):
        print('déjà fait'); return
    data['entries'].append(ENTREE)
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR,
                              'summary': ("Ajout de SC-140 « La course au titre : beaucoup investissent, peu amortissent », hypothèse signée de "
                                          "Clément (analogie des clubs de football ; les puces comme consommable). Sources : UEFA, Szymanski, "
                                          "LSEG, FactSet, UBS, Fortune. Non mesuré ; aucune probabilité ni échéance.")})
    open(P, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print('SC-140 ajouté')


if __name__ == '__main__':
    main()
