"""SC-147 à SC-150 : le spectre « monde d'en haut, monde d'en bas », hypothèses signées de Clément (accord du 7 décembre 2026).

Issues tirées des échanges de Clément avec Claude des 10 avril et 23-24 juin 2026 (archivés dans CAP) :
statu quo concentré (SC-147), polarisation lente et ses quatre soupapes (SC-148), issue A « la masse redevient le moteur » (SC-149),
issue B « deux étages » (SC-150, images de Gunnm et d'Elysium ; le néo-féodalisme numérique d'avril est cette issue).
Non doublés : SC-016 (concentration du capital), SC-017 (revenu universel), SC-019 (érosion de la demande), reliés par une note.
Sources lues le 07/12/2026 : Forecasting Research Institute (rapport complet, mai 2026), FRED/BLS (série PRS85006173), arXiv 2603.20617.
Lues par recherche seulement (marquées « a_relire ») : Moody's et BLS-CE via presse, OpenAI (avril 2026) via presse, IIF via presse.
Sans probabilité propre (règle des hypothèses de l'observatoire) ; les probabilités publiées sont citées comme signaux. Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/hypotheses-2026-12-07-monde-haut-bas/ajouter_sc147_150.py
"""
import json
import os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
D = '2026-12-07'
PAR = "Claude (Anthropic), hypothèses de Clément versées sur son accord du 07/12/2026, par PR"
FICHE = 'docs/contexte-cap/references/2026-12-07-monde-d-en-haut-monde-d-en-bas.md'


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': D, 'note': note}


FRI = src('https://forecastingresearch.org/pdf/economic-effects-of-ai.pdf',
          'Ezra Karger, Otto Kuusela et al. (Forecasting Research Institute, Fed de Chicago, Yale, Stanford, Penn)',
          'Forecasting the Economic Effects of AI (v1.1 ; NBER w35046)', '2026-05', 'primaire',
          "Rapport lu le 07/12/2026 : 69 économistes, 52 experts de l'IA, 38 superprévisionnistes et un échantillon du public ; "
          "prévisions pour les États-Unis, 2030 et 2050, sans condition et selon trois scénarios de progrès de l'IA.")
FRED = src('https://fred.stlouisfed.org/series/PRS85006173', 'U.S. Bureau of Labor Statistics (via FRED)',
           'Nonfarm Business Sector: Labor Share for All Workers (indice 2017 = 100)', '2026-07-01', 'primaire',
           "Série lue le 07/12/2026 : 93,729 au 3e trimestre 2026, plus bas de la série depuis 1947 ; 95,643 au 4e trimestre 2025.")
LAYOFF = src('https://arxiv.org/abs/2603.20617', 'Brett Hemenway Falk (University of Pennsylvania) | Gerry Tsoukalas (Boston University)',
             'The AI Layoff Trap (arXiv 2603.20617)', '2026-03-21', 'primaire',
             "Résumé lu sur arXiv. Modèle de théorie des jeux, prépublication : mécanisme démontré dans le modèle, aucune mesure.")
MOODYS = src('https://www.minneapolisfed.org/article/2026/have-us-consumers-gone-k-shaped-a-review-of-the-data',
             "Fed de Minneapolis ; estimations Moody's Analytics et BLS (Consumer Expenditure Survey) citées par la presse",
             'Have US consumers gone K-shaped? A review of the data', '2026', 'a_relire',
             "Lu par recherche le 07/12/2026, page non relue : Moody's estime à 45,8 % la part des 10 % aux plus hauts revenus dans la "
             "consommation américaine (49,2 % avant révision de méthode) ; l'enquête BLS donne 22,9 % en 2024. Estimation contestée.")
OPENAI = src('https://www.bloomberg.com/news/articles/2026-04-06/openai-advocates-electric-grid-safety-net-spending-for-new-ai-era',
             'OpenAI (rapporté par Bloomberg et la presse)', 'Industrial Policy for the Intelligence Age: Ideas to Keep People First', '2026-04-06', 'a_relire',
             "Lu par recherche le 07/12/2026, document original non relu : fonds public de richesse versant des dividendes aux citoyens, "
             "taxes liées au travail automatisé, filet social automatique en cas de hausse du chômage. Idées, pas décisions.")
IIF = src('https://www.iif.com/Publications/ID/6672', 'Institute of International Finance', 'Global Debt Monitor (2026)', '2026-09', 'a_relire',
          "Lu par recherche le 07/12/2026, rapport non relu : dette mondiale au-delà de 365 000 Md$ au 1er semestre 2026, hausse portée par les "
          "États et les entreprises (IA, défense) ; dette des ménages stable vers 72 % du PIB fin 2025.")

R = " — "
FRI_REF = R + "Forecasting Research Institute, « Forecasting the Economic Effects of AI » (mai 2026)"
NOTE_SPECTRE = ("Une des quatre issues du spectre « monde d'en haut, monde d'en bas » (SC-147 à SC-150), tiré des échanges de Clément avec "
                "Claude d'avril et juin 2026. Mécanismes voisins déjà au référentiel : SC-016 (concentration du capital), SC-017 (revenu "
                "universel, instrument présent dans A comme dans B), SC-019 (érosion de la demande).")


def base(sid, titre, titre_en, theme, note, signals, counter, sources, tracking_obs, polarity, criteria, audit_note):
    return {
        'id': sid, 'theme': theme, 'title': titre,
        'reference_lead': "Clément Richin, hypothèse de l'observatoire",
        'status': 'audited_first_pass', 'rank': None, 'probability': None,
        'primary_sources': [{'url': None, 'cap_document': FICHE, 'author': 'Clément Richin', 'title': "Thèse de l'observatoire",
                             'date': D, 'reading': 'primaire', 'consulted': D}],
        'historical_audit': None, 'horizon': None,
        'signals': signals, 'counterevidence': counter,
        'impacts': {'individual': None, 'public': None, 'private': None},
        'title_fr': titre, 'title_en': titre_en, 'author_type': 'observatory_hypothesis',
        'secondary_sources': sources,
        'tracking': [{'date': D, 'verdict': 'non_mesurable', 'observation': tracking_obs, 'cap_indicator': None, 'source': None}],
        'links': {'cap_indicators': [], 'functions': ['f-direction'], 'blind_spots': []},
        'attribution_check': None, 'added': {'date': D, 'by': PAR}, 'changes': [],
        'note': note + ' ' + NOTE_SPECTRE,
        'audit': {'date': D, 'by': PAR, 'level': 'premier_passage', 'criteria': criteria, 'ranking_value': None,
                  'polarity': polarity, 'note': audit_note},
    }


SIG_LABOR = ("2026-12-07 · Part du travail au plus bas : aux États-Unis, l'indice de la part du travail du secteur marchand non agricole tombe "
             "à 93,7 (base 100 en 2017) au 3e trimestre 2026, son plus bas depuis 1947 (95,6 fin 2025). Mesure ; la part de l'IA dans ce recul "
             "n'est pas établie." + R + "BLS, série PRS85006173 (FRED)")
SIG_WEALTH = ("2026-12-07 · Les économistes interrogés prévoient une concentration croissante : part du patrimoine des 10 % les plus riches aux "
              "États-Unis à 73,2 % en 2030 et 75 % en 2050 (71,2 % en 2023), et part du travail de 55,5 % (2025) à 54,3 % en 2030 et 50 % en 2050. "
              "Revenu médian des ménages en hausse dans les mêmes prévisions." + FRI_REF)

SC147 = base(
    'SC-147', 'Le statu quo concentré', 'Concentrated status quo', 'Économie',
    "Issue intermédiaire : des ajustements modestes (taxe sur l'IA, dividende numérique, aides ciblées) freinent la concentration des gains "
    "de l'IA sans la renverser ; les inégalités montent doucement, le revenu médian progresse encore, sans rupture.",
    [SIG_WEALTH, SIG_LABOR,
     "2026-12-07 · Préférence pour les mesures ciblées : 71,8 % des économistes soutiennent la reconversion des salariés face à l'IA, 37,4 % un "
     "revenu universel, 13,7 % une garantie d'emploi ; probabilité de mise en œuvre d'un revenu universel jugée à 0,4 % par les économistes "
     "(5 % par le public)." + FRI_REF],
    ["2026-12-07 · Le statu quo n'est pas stable si l'IA progresse vite : dans le scénario rapide, les mêmes économistes voient la part du "
     "patrimoine des 10 % les plus riches à 80 % en 2050, plus haut niveau depuis la fin des années 1930, et la part du travail à 45 %." + FRI_REF],
    [FRI, FRED],
    "Tendance conforme à ce jour (part du travail américaine au plus bas, aucune taxe sur l'automatisation adoptée trouvée) ; l'issue elle-même "
    "porte sur 2030-2050 et n'est pas mesurable aujourd'hui.",
    'mix', {'source': 2, 'ampleur': 3, 'proximite': 2.0, 'concordance': 2.5},
    "Hypothèse de l'observatoire, classée sans faveur. Seule issue du spectre proche des prévisions médianes publiées (sans condition).")

SC148 = base(
    'SC-148', 'La polarisation lente et ses quatre soupapes', 'Slow polarisation and its four safety valves', 'Économie',
    "Ni krach ni prospérité partagée : le milieu (le col blanc médian, l'expertise codifiable) s'érode sans événement assez spectaculaire pour "
    "déclencher une réaction. Quatre soupapes retardent le choc de demande : la dette, la hausse du prix des actifs, une redistribution forcée "
    "mais tardive, l'apparition de nouveaux besoins. Chemin qui mène vers l'issue A (SC-149) ou B (SC-150).",
    [SIG_LABOR,
     "2026-12-07 · Soupape « prix des actifs » et consommation en K : Moody's estime que les 10 % aux plus hauts revenus font 45,8 % de la "
     "consommation américaine (43 % en 2020) ; estimation par modèle, contestée." + R + "Moody's Analytics, cité par la Fed de Minneapolis (2026)",
     "2026-12-07 · Soupape « dette » : dette mondiale record au-delà de 365 000 Md$ au 1er semestre 2026, portée par les États et les entreprises "
     "(dont l'IA)." + R + "IIF, Global Debt Monitor (2026, via presse)"],
    ["2026-12-07 · L'enquête officielle américaine ne voit pas de consommation en K : les 10 % aux plus hauts revenus pèsent 22,9 % des dépenses en "
     "2024, contre 23,5 % en 2014." + R + "BLS, Consumer Expenditure Survey (via presse)",
     "2026-12-07 · Soupape « dette » pas activée côté ménages : leur dette reste stable vers 72 % du PIB mondial fin 2025." + R + "IIF (via presse)"],
    [FRED, MOODYS, IIF],
    "Signaux contrastés : part du travail au plus bas aux États-Unis, mais pas de choc de demande ; consommation en K selon Moody's, pas selon "
    "l'enquête officielle. L'érosion du milieu n'est pas mesurée en tant que telle.",
    'neg', {'source': 1, 'ampleur': 3, 'proximite': 2.0, 'concordance': 1.5},
    "Hypothèse de l'observatoire, classée sans faveur. Chemin plausible mais mesures de consommation divergentes selon la source.")

SC149 = base(
    'SC-149', 'La masse redevient le moteur', 'The many become the engine again', 'Société',
    "Issue A : redistribution qui rend à la masse un vrai pouvoir d'achat et un statut (taxation des capteurs de valeur, transferts, emplois, "
    "parts de capital). La logique de Ford se reconstitue : payer assez pour que l'on achète. Possible, mais par choix politique, pas "
    "mécaniquement.",
    ["2026-12-07 · Correctif proposé par la théorie : selon un modèle (prépublication, non mesuré), seule une taxe sur l'automatisation arrête la "
     "course qui érode la demande ; transferts et actionnariat salarié n'y suffisent pas forcément." + R + "Falk et Tsoukalas, « The AI Layoff Trap » (arXiv, 21/03/2026)",
     "2026-12-07 · Une entreprise d'IA propose un fonds public de richesse versant des dividendes aux citoyens et des taxes liées au travail "
     "automatisé ; idées de discussion, pas décisions." + R + "OpenAI, « Industrial Policy for the Intelligence Age » (06/04/2026, via presse)",
     "2026-12-07 · Le public américain soutient le revenu universel (47,9 % pour, 30,3 % contre), à l'inverse des économistes." + FRI_REF],
    ["2026-12-07 · Peu probable à court terme selon les experts : probabilité de mise en œuvre d'un revenu universel jugée à 0,4 % par les "
     "économistes, 5 % par le public ; aucune taxe dédiée à l'automatisation adoptée par un pays trouvée en décembre 2026." + FRI_REF],
    [LAYOFF, OPENAI, FRI],
    "Non réalisée : aucune taxe sur l'automatisation ni fonds de dividende national adopté trouvé ; propositions en débat (OpenAI, théorie).",
    'pos', {'source': 1, 'ampleur': 3, 'proximite': 1.0, 'concordance': 1.0},
    "Hypothèse de l'observatoire, classée sans faveur. Dépend de choix politiques ; aucune trajectoire mesurée ne la montre engagée.")

SC150 = base(
    'SC-150', "Deux étages : le monde d'en haut et le monde d'en bas", 'Two floors: the world above and the world below', 'Société',
    "Issue B : l'élite possède l'infrastructure productive (calcul, énergie, foncier, données) et vit de rentes ; une mince couche d'intendants "
    "fait tourner les systèmes ; la masse, plus nécessaire ni pour produire ni pour acheter, est maintenue à un plancher. Deux économies qui ne "
    "communiquent plus : le bas n'alimente plus le haut, le haut n'a plus besoin du bas. Images : Zalem au-dessus de la Décharge (Gunnm, Yukito "
    "Kishiro, 1990) ; la station Elysium au-dessus de la Terre (Elysium, Neill Blomkamp, 2013). Le « néo-féodalisme numérique » est cette issue. "
    "Objection de Clément : des rentiers qui se vendent entre eux ne font pas une économie de croissance ; B serait stagnante ou transitoire.",
    ["2026-12-07 · Si l'IA progresse vite, les économistes prévoient 80 % du patrimoine américain aux 10 % les plus riches en 2050, plus haut niveau "
     "depuis la fin des années 1930, et une part du travail à 45 % ; les experts de l'IA la voient à 40 %." + FRI_REF,
     SIG_LABOR],
    ["2026-12-07 · Scénario rapide jugé le moins probable : 14 % pour les économistes, 12,6 % pour les superprévisionnistes, 18,1 % pour le public "
     "(capacités atteintes d'ici 2030). Même dans ce cas, le revenu médian des ménages continue de monter dans leurs prévisions et les niveaux "
     "d'inégalité ont des précédents historiques." + FRI_REF,
     "2026-12-07 · Objection de Clément (24/06/2026) : sans consommation de masse, pas de croissance ; l'accumulation durable exige une demande "
     "finale large (logique de Ford). Selon un modèle, la course à l'automatisation nuit aussi aux propriétaires." + R + "Falk et Tsoukalas (arXiv, 2026)"],
    [FRI, FRED, LAYOFF],
    "Non réalisée et non mesurable aujourd'hui : la part du travail baisse, mais ni découplage entre deux économies ni plancher de subsistance "
    "généralisé ne sont observés.",
    'neg', {'source': 1, 'ampleur': 3, 'proximite': 1.0, 'concordance': 1.5},
    "Hypothèse de l'observatoire, classée sans faveur. Issue extrême du spectre ; seules les prévisions conditionnelles au scénario rapide "
    "s'en approchent.")

NOUVEAUX = [SC147, SC148, SC149, SC150]


def main():
    data = json.load(open(P, encoding='utf-8'))
    ids = {e['id'] for e in data['entries']}
    avant = {e['id']: (e.get('rank'), json.dumps(e.get('probability'))) for e in data['entries']}
    fait = [e['id'] for e in NOUVEAUX if e['id'] not in ids]
    if fait:
        data['entries'] += [e for e in NOUVEAUX if e['id'] in fait]
        data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                                  'summary': ("Ajout de SC-147 à SC-150, spectre « monde d'en haut, monde d'en bas » (statu quo concentré, "
                                              "polarisation lente, issue A, issue B), hypothèses signées de Clément tirées de ses échanges "
                                              "d'avril et juin 2026. Sources : Forecasting Research Institute (mai 2026), BLS, arXiv 2603.20617 ; "
                                              "Moody's, OpenAI, IIF à relire. Aucune probabilité attribuée ni changée.")})
        assert all(avant[k] == (e.get('rank'), json.dumps(e.get('probability'))) for e in data['entries'] if (k := e['id']) in avant)
        open(P, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print('fait :', fait)


if __name__ == '__main__':
    main()
