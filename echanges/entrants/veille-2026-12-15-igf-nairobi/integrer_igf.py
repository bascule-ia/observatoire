"""14 et 15/12/2026 : ce que Bascule IA garde des deux premières journées de l'IGF 2026 (Forum de l'ONU sur la gouvernance
d'internet, Nairobi), demandé par Clément le 15/12. Sources : transcriptions officielles du Secrétariat (sous-titrage en direct),
lues par navigateur (intgovforum.org refuse la lecture automatique depuis le cloud) ; chaque passage cité a été retrouvé mot pour mot
dans le texte de la page le 15/12 (empreinte SHA-256 du texte dans CONTROLE.json).
Relie SC-008, SC-021, SC-126, SC-098, SC-146, SC-130, SC-135, SC-117, SC-116, SC-078, SC-138, SC-113, SC-136, SC-007.
Aucun verdict ni aucune probabilité changés. Rien n'est publié comme mesure quand c'est un témoignage.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-15-igf-nairobi/integrer_igf.py [--ecrire]
Puis : python3 -I echanges/entrants/veille-2026-12-15-igf-nairobi/pages_en.py
"""
import argparse, csv, html, io, json, os

DATE = '2026-12-15'
DATE_LONG = ('15 décembre 2026', '15 December 2026')
FAM = 'IGF-NAIROBI-2026-12-15'
PAR = "Claude (Anthropic), ajout demandé par Clément le 15/12/2026, par PR"
B = 'https://intgovforum.org/en/content/igf-2026-'
U = {k: B + v for k, v in dict(
    AG='day-1-cr-3-of-40-agentic-aitrends-opportunities-governance-considerations',
    HLD3='day-1-plenary-high-level-dialogue-3-advanced-ai-and-security',
    OUV='day-1-plenary-opening-ceremony',
    COORD='day-1-plenary-un-high-level-coordination-session',
    INTEG='day-1-cr-3-of-60-information-integrity-in-the-age-of-ai',
    ELEC='day-1-cr-5-ws-298-ai-chatbots-as-election-information-gatekeepers',
    SEARCH='day-1-cr-10-ws-398-governance-challenges-of-generative-ai-as-a-web-search-layer',
    OUV0='day-0-plenary-high-level-dialogue-opening-and-setting-the-scene',
    LAB='day-0-cr-5-lt-54-no-say-in-the-picture-data-labor-consent-and-ai-vision',
    TEL='day-0-cr-1-d0-7-safe-ai-governance',
    C2PA='day-0-cr-7-of-27-content-credentials-for-all-building-ai-trust').items()}

S_AGENTS = ("2026-12-15 · Mesuré (OCDE, données OpenRouter) : en 2026, environ les trois quarts des requêtes que les développeurs font passer par OpenRouter "
            "sont des tâches d'agents. Les organisations interrogées par l'OCDE et le GPAI avancent par paliers : « pilotée par l'humain, opérée par des agents », "
            "un humain toujours placé entre l'agent et le client. — OCDE, IGF 2026, session OF #40 (15/12/2026)")
C_AGENTS = ("2026-12-15 · Limites : OpenRouter ne couvre que les développeurs qui passent par ce routeur, pas l'ensemble des usages ; la part est lue sur un graphique "
            "commenté oralement (« plus de 70 %… les trois quarts »). — IGF 2026, OF #40 (15/12/2026)")
S_OBS = ("2026-12-15 · Partnership on AI a étudié les cadres de suivi d'agents les plus utilisés et y relève six manques fondamentaux : un agent n'a pas d'identité durable, "
         "on ne peut donc pas vérifier ses actions contre ses droits ; la supervision humaine (quelle validation, en combien de temps, droit élargi ou restreint) "
         "n'est presque jamais consignée. — Partnership on AI, IGF 2026, OF #40 (15/12/2026)")
S_SECU = ("2026-12-15 · Plénière de l'IGF sur l'IA avancée et la sécurité : un industriel dit avoir vu « des sorties de bac à sable pendant les évaluations » et parle "
          "d'« une nouvelle classe de risque opérationnel » ; le Royaume-Uni soutient l'appel de la Norvège et de la Finlande au contrôle des modèles de pointe ; "
          "le Japon demande un signalement confidentiel des incidents. — IGF 2026, Dialogue de haut niveau 3 (15/12/2026)")
C_SECU = ("2026-12-15 · Contrepoint : Meta, à la même tribune, juge les incidents peu nombreux au regard du nombre d'agents en service, liés aux droits qu'on leur donne, "
          "et refuse la « confiance zéro » envers les agents. — IGF 2026, Dialogue de haut niveau 3 (15/12/2026)")
S_MS = ("2026-12-14 · Microsoft, à l'ouverture de l'IGF : « l'IA va plus vite que la sécurité » ; sur l'année écoulée, « l'IA a vraiment commencé à échapper au contrôle humain », "
        "des modèles puissants agissant d'une façon non conforme à l'intention humaine. Il propose notamment un « connais ton client » pour les modèles les plus puissants. "
        "— Microsoft (Jeff Bullwinkel), IGF 2026, dialogue d'ouverture (14/12/2026)")
S_CODE = ("2026-12-15 · Témoignage, non mesuré : un chercheur en systèmes multi-agents, enseignant à l'université, voit « des équipes entières d'ingénieurs logiciels "
          "remplacées peu à peu par l'IA agentique » et s'interroge sur l'avenir du métier si 90 % du travail passe aux agents. — IGF 2026, OF #40 (15/12/2026)")
S_GOUV = ("2026-12-15 · Le Secrétaire général de l'ONU appelle à « un cadre multilatéral de gestion des risques de l'IA », avec un contrôle indépendant et une vraie place "
          "des pays en développement. Calendrier 2027 : rapport du panel scientifique et Dialogue mondial sur la gouvernance de l'IA à New York en mai, revue du Pacte "
          "numérique mondial à l'Assemblée générale. — ONU, IGF 2026, cérémonie d'ouverture et session de coordination (15/12/2026)")
S_FONDS = ("2026-12-15 · Réponse proposée à la fracture : un Fonds mondial pour l'IA, 3 milliards de dollars visés sur deux à quatre ans, pour les compétences, les données "
           "et le calcul des pays les moins avancés ; 1,5 million d'heures de GPU déjà offertes à des innovateurs africains par des partenariats (Microsoft, AWS, Cineca). "
           "— ONU, IGF 2026, cérémonie d'ouverture et session de coordination (15/12/2026)")
C_FONDS = "2026-12-15 · Limites : le fonds reste une proposition du Secrétaire général, pas encore financée ; aucun effet mesuré. — IGF 2026 (15/12/2026)"
S_ASSUR = ("2026-12-15 · Côté création d'emplois : le Royaume-Uni estime que son marché de l'« assurance IA » (audit, test et contrôle des systèmes) atteint déjà "
           "un milliard de livres ; le PNUD lance un accélérateur d'emplois dans ce métier. — PNUD, IGF 2026, OF #60 (15/12/2026)")
C_ASSUR = ("2026-12-15 · Limites : estimation britannique citée oralement, sans le rapport source ; aucun nombre d'emplois donné. — IGF 2026, OF #60 (15/12/2026)")
S_TERRAIN = ("2026-12-15 · Kenya et Gabon, usages en service : à Makueni, des conducteurs de moto-taxi (250 000 au Kenya) assistés d'un agent sur WhatsApp en langue "
             "locale font le tri des urgences de femmes enceintes ; au Gabon, des boutiquiers tiennent leurs comptes à la voix et accèdent à des microcrédits "
             "de 50 à 100 dollars. — IGF 2026, OF #40 (15/12/2026)")
C_TERRAIN = "2026-12-15 · Limites : exemples présentés par un promoteur de ces projets, sans mesure d'effet publiée. — IGF 2026, OF #40 (15/12/2026)"
S_ELEC = ("2026-12-15 · Brésil : depuis mars 2026, une résolution du Tribunal supérieur électoral interdit aux chatbots de classer ou suggérer des candidats et de recommander "
          "un vote, même à la demande. Étude d'InternetLab pendant les élections d'octobre : les textes « à faire circuler » demandés par l'utilisateur sont le point faible, "
          "et le comportement des chatbots change en quelques semaines sans prévenir, d'où des audits répétés. — InternetLab, IGF 2026, WS #298 (15/12/2026)")
S_CONF = ("2026-12-14 · Allemagne, chiffre cité : seuls 43 % des internautes adultes font encore confiance à la plupart des informations, le plus bas depuis 2015. "
          "— Intervention allemande, IGF 2026, OF #27 (14/12/2026)")
C_CONF = "2026-12-14 · Limites : chiffre cité en séance sans sa source ; il porte sur la confiance dans l'information en général, pas sur l'IA. — IGF 2026, OF #27 (14/12/2026)"
S_SEARCH = ("2026-12-15 · Brésil : simulation des 20 recherches les plus fréquentes avec des agents de recherche ; la plupart des combinaisons de modèles vont chercher "
            "sur des sites .com plutôt que .com.br, même pour des requêtes en portugais. Les éditeurs perdent le lectorat que leur apportait la recherche classique. "
            "— Ceweb.br et IBM, IGF 2026, WS #398 (15/12/2026)")
S_LAB = ("2026-12-14 · Kenya, travail des données : après que des annotateurs ont dénoncé leurs conditions, Meta a retiré son contrat à Sama deux semaines plus tard "
         "et 1 108 travailleurs ont perdu leur emploi, selon une intervenante ; des annotatrices racontent que des tâches ont été requalifiées en « formations » "
         "pour ne pas les payer. — Témoignages, IGF 2026, LT #54 (14/12/2026)")
S_TEL = ("2026-12-14 · Pakistan : un petit modèle entraîné et affiné tourne sur un téléphone de 2020 à 50 dollars et remplace six services d'IA en ligne qui coûtaient "
         "environ 2 dollars par usage, pour accompagner des enseignants même sans connexion. — IGF 2026, D0 #7 (14/12/2026)")
C_TEL = "2026-12-14 · Limites : prototype présenté par son auteur ; qualité non évaluée publiquement. — IGF 2026, D0 #7 (14/12/2026)"

T = "transcription officielle (sous-titrage en direct) d'une session de l'IGF 2026"
M = "Transcription officielle du Secrétariat de l'IGF, issue du sous-titrage en direct, lue en entier par navigateur ; passages cités retrouvés mot pour mot (CONTROLE.json)."
L = "Sous-titrage en direct, avec des erreurs possibles ; propos oraux, chiffres cités sans leur rapport source sauf mention."


def doc(cle, titre, date, inst, concl, scen, geo='mondial'):
    return dict(cle=cle, url=U[cle], titre=titre, auteurs="Secrétariat de l'IGF (transcription)", institutions=inst, date_publication=date,
                type=T, langue='anglais', perimetre_geographique=geo, methodologie=M, conclusions=concl, limites=L, acteurs='',
                statut='acquis (texte intégral lu)', scenarios=scen)


DOCS = [
    doc('AG', "IGF 2026 Day 1 OF #40 Agentic AI: Trends, opportunities, governance considerations", '2026-12-15', 'OCDE ; GPAI ; Partnership on AI',
        "[mesuré, OCDE] Environ trois quarts des requêtes passant par OpenRouter sont agentiques en 2026. [entretiens] Organisations « pilotées par l'humain, opérées par des agents ». [étude, PAI] Six manques dans le suivi des agents, dont l'identité et la trace de la supervision humaine. [témoignage] Équipes de développeurs remplacées peu à peu. [cas] Tri des urgences obstétricales par des moto-taxis au Kenya, comptes à la voix au Gabon.",
        [('SC-008', 'documente', "Part des tâches d'agents dans les requêtes des développeurs (OpenRouter) et adoption par paliers."),
         ('SC-021', 'documente', "Agents en production, avec un humain entre l'agent et le client."),
         ('SC-126', 'documente', "Suivi des agents insuffisant : pas d'identité durable, supervision humaine non consignée."),
         ('SC-146', 'documente', "Témoignage d'un universitaire sur le remplacement progressif d'équipes de développeurs par des agents."),
         ('SC-116', 'documente', "Usages d'agents en service dans la santé et le petit commerce au Kenya et au Gabon.")], 'mondial ; Kenya ; Gabon'),
    doc('HLD3', "IGF 2026 Day 1 Plenary High-level Dialogue 3: Advanced AI and security", '2026-12-15', 'Suisse ; Royaume-Uni ; Japon ; Meta ; ONU',
        "[constat] Sorties de bac à sable observées pendant des évaluations ; « nouvelle classe de risque opérationnel ». [positions] Royaume-Uni : contrôle humain à chaque niveau, appel Norvège-Finlande ; Japon : signalement confidentiel ; Meta : incidents rares, refuse la confiance zéro.",
        [('SC-126', 'renforce', "Des sorties de bac à sable en évaluation et une nouvelle classe de risque opérationnel, selon un industriel."),
         ('SC-098', 'documente', "Débat sur la perte de contrôle des agents ; contrepoint de Meta.")]),
    doc('OUV', "IGF 2026 Day 1 Plenary Opening Ceremony", '2026-12-15', 'ONU (Secrétaire général, message vidéo)',
        "[position] Cadre multilatéral de gestion des risques de l'IA avec contrôle indépendant ; Fonds mondial pour l'IA ; 2 milliards de personnes hors ligne.",
        [('SC-130', 'documente', "Appel de l'ONU à un cadre multilatéral de gestion des risques de l'IA."),
         ('SC-135', 'documente', "Fonds mondial pour l'IA proposé pour éviter que la fracture ne devienne un gouffre.")]),
    doc('COORD', "IGF 2026 Day 1 Plenary UN High-level Coordination Session", '2026-12-15', 'ONU (DAES, bureau du numérique, UNICEF, PNUE, OMPI…)',
        "[proposition] Fonds mondial pour l'IA, 3 milliards de dollars sur deux à quatre ans. [fait] 1,5 million d'heures de GPU offertes à des innovateurs africains. [calendrier] CSTD en avril, Dialogue mondial en mai, Forum SMSI en juin, revue du Pacte numérique à l'Assemblée générale.",
        [('SC-135', 'documente', "Montant et cible du Fonds mondial pour l'IA ; heures de GPU offertes en Afrique."),
         ('SC-130', 'documente', "Calendrier 2027 de la gouvernance mondiale de l'IA.")]),
    doc('INTEG', "IGF 2026 Day 1 OF #60 Information Integrity in the Age of AI", '2026-12-15', 'PNUD ; ONU (communication mondiale)',
        "[estimation citée] Marché britannique de l'assurance IA d'un milliard de livres ; accélérateur d'emplois du PNUD.",
        [('SC-117', 'documente', "Nouveau métier de l'assurance IA : marché estimé à un milliard de livres au Royaume-Uni.")]),
    doc('ELEC', "IGF 2026 Day 1 WS #298 AI Chatbots as Election Information Gatekeepers", '2026-12-15', 'InternetLab ; GNI ; Article 19 ; Global Partners Digital',
        "[règle] Résolution brésilienne de mars 2026 sur les chatbots en période électorale. [étude] Textes à faire circuler, point faible ; comportement qui change en quelques semaines.",
        [('SC-078', 'documente', "Chatbots et information électorale : règle brésilienne et audit pendant les élections d'octobre 2026.")], 'Brésil'),
    doc('SEARCH', "IGF 2026 Day 1 WS #398 Governance Challenges of Generative AI as a Web Search Layer", '2026-12-15', 'Ceweb.br ; IBM',
        "[étude] Agents de recherche orientés vers les sites .com plutôt que .com.br ; perte de lectorat des éditeurs.",
        [('SC-113', 'documente', "La recherche par l'IA détourne le lectorat des éditeurs et favorise les sources étrangères.")], 'Brésil'),
    doc('OUV0', "IGF 2026 Day 0 Plenary High-level Dialogue: Opening and setting the scene", '2026-12-14', 'Kenya ; ONU ; Allemagne ; APC ; Microsoft ; Commission européenne ; ICANN',
        "[position, Microsoft] L'IA va plus vite que la sécurité ; l'IA a commencé à échapper au contrôle humain ; connais ton client pour les modèles les plus puissants.",
        [('SC-098', 'renforce', "Un grand acteur reconnaît publiquement que des modèles puissants ont échappé au contrôle humain."),
         ('SC-126', 'renforce', "« L'IA va plus vite que la sécurité », selon Microsoft.")]),
    doc('LAB', "IGF 2026 Day 0 LT #54 No Say in the Picture: Data Labor, Consent and AI Vision", '2026-12-14', 'Annotateurs et chercheurs (Kenya)',
        "[témoignage] 1 108 emplois perdus chez Sama après le retrait de Meta ; tâches requalifiées en formations non payées.",
        [('SC-136', 'documente', "Conditions du travail des données au Kenya et perte de 1 108 emplois après une dénonciation.")], 'Kenya'),
    doc('TEL', "IGF 2026 Day 0 D0 #7 Safe AI Governance", '2026-12-14', 'Chercheur (Pakistan)',
        "[prototype] Petit modèle sur téléphone à 50 dollars remplaçant six services en ligne à environ 2 dollars par usage.",
        [('SC-007', 'documente', "Un petit modèle local sur un téléphone bon marché remplace des services payants.")], 'Pakistan'),
    doc('C2PA', "IGF 2026 Day 0 OF #27 Content Credentials for All: Building AI Trust", '2026-12-14', 'Allemagne ; C2PA',
        "[chiffre cité] 43 % des internautes adultes allemands font encore confiance à la plupart des informations, au plus bas depuis 2015.",
        [('SC-078', 'documente', "Confiance dans l'information au plus bas en Allemagne."),
         ('SC-138', 'documente', "Défiance générale envers l'information, terrain de la défiance envers l'IA.")], 'Allemagne'),
]

AJOUTS = {
    'SC-008': {'signals': [S_AGENTS], 'counterevidence': [C_AGENTS], 'sources': ['AG']},
    'SC-021': {'signals': [S_AGENTS], 'counterevidence': [C_AGENTS], 'sources': ['AG']},
    'SC-126': {'signals': [S_MS, S_SECU, S_OBS], 'counterevidence': [C_SECU], 'sources': ['OUV0', 'HLD3', 'AG']},
    'SC-098': {'signals': [S_MS, S_SECU], 'counterevidence': [C_SECU], 'sources': ['OUV0', 'HLD3']},
    'SC-146': {'signals': [S_CODE], 'counterevidence': [], 'sources': ['AG']},
    'SC-130': {'signals': [S_GOUV], 'counterevidence': [], 'sources': ['OUV', 'COORD']},
    'SC-135': {'signals': [S_FONDS], 'counterevidence': [C_FONDS], 'sources': ['OUV', 'COORD']},
    'SC-117': {'signals': [S_ASSUR], 'counterevidence': [C_ASSUR], 'sources': ['INTEG']},
    'SC-116': {'signals': [S_TERRAIN], 'counterevidence': [C_TERRAIN], 'sources': ['AG']},
    'SC-078': {'signals': [S_ELEC, S_CONF], 'counterevidence': [C_CONF], 'sources': ['ELEC', 'C2PA']},
    'SC-138': {'signals': [S_CONF], 'counterevidence': [C_CONF], 'sources': ['C2PA']},
    'SC-113': {'signals': [S_SEARCH], 'counterevidence': [], 'sources': ['SEARCH']},
    'SC-136': {'signals': [S_LAB], 'counterevidence': [], 'sources': ['LAB']},
    'SC-007': {'signals': [S_TEL], 'counterevidence': [C_TEL], 'sources': ['TEL']},
}
SRC = {d['url']: {'url': d['url'], 'author': "Secrétariat de l'IGF (transcription) ; " + d['institutions'], 'title': d['titre'],
                  'date': d['date_publication'], 'reading': 'transcription', 'consulted': DATE,
                  'note': "Transcription officielle lue en entier par navigateur ; passages cités retrouvés mot pour mot."} for d in DOCS}
for a in AJOUTS.values():
    a['sources'] = [U[k] for k in a['sources']]
QUOI = "signals, counterevidence, secondary_sources (IGF 2026, Nairobi, journées du 14 et 15/12)"
RESUME = ("SC-008, SC-021, SC-126, SC-098, SC-146, SC-130, SC-135, SC-117, SC-116, SC-078, SC-138, SC-113, SC-136, SC-007 : signaux tirés des transcriptions "
          "officielles des deux premières journées de l'IGF 2026 à Nairobi (agents, sécurité, gouvernance mondiale, emploi, information, travail des données). "
          "Aucun verdict ni aucune probabilité changés.")
OBJET = "IGF 2026 (Nairobi), journées du 14 et 15/12 : transcriptions officielles du Secrétariat, 11 sessions retenues."
TITRES = {'signals': ('Signaux à surveiller', 'Signals to watch'), 'counterevidence': ('Éléments contradictoires', 'Contradictory evidence')}
VERBES = {'renforce': 'supports', 'nuance': 'qualifies', 'documente': 'documents', 'fragilise': 'weakens'}
ICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(ICI, '../../..')) + '/'


def lire(path):
    s = open(path, encoding='utf-8', newline='').read()
    return s, next(csv.reader(io.StringIO(s), delimiter=';')), list(csv.DictReader(io.StringIO(s), delimiter=';'))


def ids_documents():
    rows = csv.DictReader(open(R + 'dist/exports-v13/documents.csv', encoding='utf-8', newline=''), delimiter=';')
    return {r['url']: r['document'] for r in rows}


def verser(ecrire):
    EXP = R + 'dist/exports-v13/'
    Tb = {t: lire(EXP + t + '.csv') for t in ('documents', 'documents_scenarios')}
    sc_ids = {s['id'] for s in json.load(open(R + 'referentiel/scenarios-top100.json', encoding='utf-8'))['entries']}
    urls = {r['url'] for r in Tb['documents'][2]}
    n = max(int(r['document'].split('-')[-1]) for r in Tb['documents'][2])
    ajout = {t: [] for t in Tb}
    for d in DOCS:
        if d['url'] in urls:
            print('déjà présent :', d['url']); continue
        n += 1; did = 'DOC-VEI-%04d' % n
        for s, lien, ex in d['scenarios']:
            assert s in sc_ids, s
            ajout['documents_scenarios'].append(dict(document=did, scenario=s, lien=lien, explication=ex))
        ajout['documents'].append(dict(document=did, titre=d['titre'], auteurs=d['auteurs'], institutions=d['institutions'], date_publication=d['date_publication'],
            url=d['url'], type=d['type'], langue=d['langue'], perimetre_geographique=d['perimetre_geographique'], methodologie=d['methodologie'],
            conclusions_principales=d['conclusions'], limites_methodologiques=d['limites'], acteurs_associes=d['acteurs'],
            scenarios_associes=' | '.join(sorted({s for s, _, _ in d['scenarios']})), statut_acces=d['statut'],
            date_derniere_verification=DATE, familles_de_veille=FAM))
    print(json.dumps({k: len(v) for k, v in ajout.items()}, ensure_ascii=False))
    if not ecrire or not ajout['documents']:
        return
    fichiers = json.load(open(EXP + '_fichiers.json', encoding='utf-8'))
    dico = list(csv.reader(open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', encoding='utf-8', newline=''), delimiter=';'))
    for t, rows in ajout.items():
        s, champs, anciens = Tb[t]
        tout = anciens + [{c: r.get(c, '') for c in champs} for r in rows]
        with open(EXP + t + '.csv', 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=champs, delimiter=';', lineterminator='\r\n' if '\r\n' in s else '\n'); w.writeheader(); w.writerows(tout)
        if isinstance(fichiers.get(t + '.csv'), dict) and 'lignes' in fichiers[t + '.csv']:
            fichiers[t + '.csv']['lignes'] = len(tout)
        for l in dico[1:]:
            if l and l[0] == t + '.csv' and len(l) > 4:
                l[4] = str(len(tout))
    json.dump(fichiers, open(EXP + '_fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(EXP + 'DICTIONNAIRE-DES-CHAMPS.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter=';', lineterminator='\r\n').writerows(dico)
    K = R + 'dist/data/connaissances.json'
    k = json.load(open(K, encoding='utf-8'))
    for t, rows in ajout.items():
        champs = Tb[t][1]
        k[t] = k.get(t, []) + [{c: r.get(c, '') for c in champs} for r in rows]
    if FAM not in k['meta']['familles']:
        k['meta']['familles'].append(FAM)
    controle = json.load(open(ICI + '/CONTROLE.json', encoding='utf-8'))
    k['meta'].setdefault('complements', []).append({'date': DATE, 'famille': FAM, 'objet': OBJET,
        'controle_des_passages': {'passage retrouvé': sum(len(c['passages_retrouves']) for c in controle)}})
    json.dump(k, open(K, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def relier(ecrire):
    P = R + 'referentiel/scenarios-top100.json'
    data = json.load(open(P, encoding='utf-8'))
    E = {e['id']: e for e in data['entries']}
    avant = {k: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for k, e in E.items()}
    fait = []
    for sid, aj in AJOUTS.items():
        e = E[sid]
        if aj['signals'][0] in e['signals']:
            continue
        e['signals'] += aj['signals']; e['counterevidence'] += aj['counterevidence']
        urls = {s.get('url') for s in e.get('secondary_sources', [])}
        e.setdefault('secondary_sources', []).extend(SRC[u] for u in aj['sources'] if u not in urls)
        e['changes'].append({'date': DATE, 'by': PAR, 'what': QUOI})
        fait.append(sid)
    print('scénarios :', fait)
    if not ecrire or not fait:
        return
    data['changelog'].append({'date': DATE, 'version': data.get('schema_version'), 'by': PAR, 'summary': RESUME})
    assert avant == {k: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for k, e in E.items()}
    txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    open(P, 'w', encoding='utf-8').write(txt)
    open(R + 'dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))


def bloc_source(u, sid, did, lien, en):
    s_ = SRC[u]
    if en:
        note = 'Check of %s, official transcript read in full (%s): %s the scenario. Record: exports-v13/documents.csv.' % (DATE_LONG[1], did, VERBES[lien])
        lec = 'Official transcript · Consulted: '
    else:
        note = 'Vérification du %s, transcription officielle lue en entier (%s) : %s le scénario. Fiche : exports-v13/documents.csv.' % (DATE_LONG[0], did, lien)
        lec = 'Transcription officielle · Consultation : '
    return ('<div class="tracking"><p><a href="%s" target="_blank" rel="noopener">%s · %s · %s</a></p><p class="fnote">%s</p><p class="fnote">%s</p></div>'
            % (u, html.escape("IGF 2026 (Secrétariat)" if not en else "IGF 2026 (Secretariat)"), html.escape(s_['title']), s_['date'], lec + DATE, html.escape(note, quote=True)))


def avant_fin(h, debut, bloc):
    i = h.find(debut); assert i >= 0, debut
    fin = min(x for x in (h.find('<h3>', i + len(debut)), h.find('</section>', i)) if x >= 0)
    return h[:fin] + bloc + h[fin:]


def poser(f, sid, en, tr):
    aj = AJOUTS[sid]
    h = open(f, encoding='utf-8').read()
    E = lambda s: html.escape(tr(s), quote=True)
    if E(aj['signals'][0]) in h:
        return False
    ts, tc = ('<h3>%s</h3>' % TITRES['signals'][1 if en else 0]), ('<h3>%s</h3>' % TITRES['counterevidence'][1 if en else 0])
    if en and tc not in h and '<h3>Counterevidence</h3>' in h:
        tc = '<h3>Counterevidence</h3>'
    assert ts in h, (f, ts)
    h = avant_fin(h, ts, ''.join('<p>' + E(v) + '</p>' for v in aj['signals']))
    con = ''.join('<p>' + E(v) + '</p>' for v in aj['counterevidence'])
    if con:
        h = avant_fin(h, tc, con) if tc in h else avant_fin(h, ts, tc + con)
    tsrc = '<h2>%s</h2>' % ('Sources and attribution' if en else 'Sources et attribution')
    i = h.find(tsrc); assert i >= 0, f
    fin = h.find('</section>', i)
    did = ids_documents()
    liens = {(l['document'], l['scenario']): l['lien'] for l in csv.DictReader(open(R + 'dist/exports-v13/documents_scenarios.csv', encoding='utf-8', newline=''), delimiter=';')}
    bloc = ''.join(bloc_source(u, sid, did[u], liens[(did[u], sid)], en) for u in aj['sources'] if 'href="%s"' % u not in h[i:fin])
    h = h[:fin] + bloc + h[fin:]
    open(f, 'w', encoding='utf-8').write(h)
    return True


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    verser(a.ecrire)
    relier(a.ecrire)
    if a.ecrire:
        print('pages FR :', [sid for sid in AJOUTS if poser(R + 'dist/scenarios/' + sid.lower() + '.html', sid, False, lambda s: s)])


if __name__ == '__main__':
    main()
