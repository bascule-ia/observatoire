"""21/12/2026 : point de la semaine demandé par Clément (« Tout le contenu », points 4 à 7 de la page du point hebdomadaire).
Verse ce qui touchait Bascule IA sans y être encore : chômage et IA générative en Suisse (Université de Zurich et KOF-EPFZ, 11/12),
enquêtes 2026 de l'OCDE auprès des employeurs et des actifs (lues via un compte rendu, le rapport refuse le serveur), loi californienne
SB 951 sur les licenciements dus à l'IA (lue via l'analyse d'un cabinet d'avocats, le texte officiel refuse le serveur), usage officieux de
l'IA au travail (OpinionWay pour Cegid ; rapport IGF-IGAS-IGA) et confiance mesurée dans 47 pays (Université de Melbourne et KPMG).
Écartés faute de source vérifiable : « AI Bill of Rights » en 10 points de H. Jeffries, « SI Workforce Hub », plainte de quatre États
réclamant des audits avant diffusion. Déjà dans Bascule IA : Coface/OEM (AI-LERT) et LIFT HEC/Banque de France (20,8 points).
Numéros à partir de DOC-VEI-0450 : 0440 à 0444 sont pris par des lots ouverts en parallèle. Aucune probabilité, aucun rang ni verdict modifié.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-21-point-semaine/integrer_point_semaine.py --dossier <textes> [--ecrire]
  <textes> : kof.txt, ocde.txt, sb951.txt, cegid.txt, igf.txt, kpmg.txt (texte extrait, espaces normalisés).
Puis : python3 -I echanges/entrants/veille-2026-12-21-point-semaine/pages_en.py
"""
import argparse, importlib.util, inspect, os

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('v', ICI + '/../veille-2026-12-13-aeci-300/integrer_aeci_300.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
g = v.g
NMIN = 450
_src = inspect.getsource(v.verser).replace("n = max(int(", "n = max(NMIN - 1, *(int(").replace("for r in T['documents'][2])", "for r in T['documents'][2]))")
assert 'NMIN' in _src
v.NMIN = NMIN
exec(compile(_src, v.__file__, 'exec'), v.__dict__)

DATE = '2026-12-21'
UK = 'https://www.urpp-equality.uzh.ch/dam/jcr:c3eb31e1-95cf-40d9-91d2-8b696fcb51a9/105_DEKMS-Unemployment.pdf'
UO = 'https://www.oecd.org/en/publications/the-employment-impact-of-ai_2d7de510-en/full-report.html'
UO2 = 'https://www.75secondes.fr/emploi/locde-interroge-30-000-actifs-et-brise-le-mythe-du-chomage-lie-a-lia'
US = 'https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB951'
US2 = 'https://www.fisherphillips.com/en/insights/insights/california-employers-will-soon-need-to-say-when-ai-causes-a-mass-layoff'
UC = 'https://www.cegid.com/fr/wp-content/uploads/sites/7/2026/09/cegid-sondage-opinionway-ia-en-entreprise.pdf'
UI = 'https://www.igf.gouv.fr/rapports-de-mission/le-deploiement-de-lintelligence-artificielle-dans-les-administrations-publiques'
UP = 'https://assets.kpmg.com/content/dam/kpmgsites/xx/pdf/2025/05/trust-attitudes-and-use-of-ai-global-report.pdf'

DOCS = [
    dict(fichier='kof.txt', url=UK, titre='Generative AI and Unemployment', auteurs='David Dorn | Giulian Etingin-Frati | Jeremias Klaeui | Andreas I. Mueller | Michael Siegenthaler',
         institutions="Université de Zurich | KOF, EPF de Zurich | CREST-ENSAE", date_publication='2026-12-11',
         type='document de travail universitaire (URPP Equality of Opportunity n° 105, non relu par des pairs)', langue='anglais', perimetre_geographique='Suisse',
         methodologie=("Registres de l'assurance chômage suisse (SECO), stocks et flux par métier et secteur, novembre 2017 à octobre 2026 ; comparaison "
                       "de métiers plus ou moins exposés à l'IA générative dans un même secteur (étude d'événement) ; adoption de l'IA par secteur "
                       "tirée des enquêtes d'entreprises du KOF pour passer d'un effet relatif à un effet en niveau."),
         conclusions=("[mesuré, effet relatif] Depuis ChatGPT, le chômage des métiers au 90e centile d'exposition a progressé d'environ 44 % de plus "
                      "qu'au 10e centile ; effet plus fort chez les diplômés de l'université et dans les secteurs qui adoptent le plus l'IA ; deux tiers "
                      "par plus d'entrées au chômage. [estimé, sous hypothèse] +0,8 point de taux de chômage, plus de la moitié de la hausse du chômage "
                      "privé, sans signe de plafonnement."),
         limites=("Document de travail provisoire ; l'effet en niveau suppose qu'il n'y a aucun effet dans les secteurs qui n'adoptent pas l'IA ; "
                  "la méthode ne permet pas qu'une même exposition fasse monter le chômage dans certains cas et baisser dans d'autres ; pays à fort "
                  "usage de l'IA et faible protection de l'emploi, donc non transposable tel quel."),
         acteurs='', statut='acquis (PDF entier lu)',
         quanti=[dict(grandeur="Hausse supplémentaire du chômage des métiers les plus exposés à l'IA générative (90e centile) par rapport aux moins exposés (10e centile), depuis ChatGPT",
                      valeur='44', unite='%', territoire='Suisse', periode='novembre 2022 - octobre 2026', nature='mesuré (registres, effet relatif)',
                      passage='unemployment in occupations at the 90th percentile of exposure rose 44 percent more than in those at the 10th percentile'),
                 dict(grandeur="Hausse du taux de chômage attribuée à l'IA générative (plus de la moitié de la hausse du chômage privé)",
                      valeur='0,8', unite='point de pourcentage', territoire='Suisse', periode='2022-2026', nature="estimé (hypothèse : aucun effet dans les secteurs sans adoption)",
                      passage='GenAI raised the unemployment rate by 0.8 percentage points, accounting for more than half of the observed increase in private-sector unemployment'),
                 dict(grandeur="Hausse du nombre de chômeurs inscrits diplômés de l'université", valeur='129', unite='%', territoire='Suisse',
                      periode='août-octobre 2022 à août-octobre 2026', nature='mesuré (registres)', passage='rose by 129 percent among university graduates')],
         passages=['are largest among university-educated workers and in industries that adopted AI most widely',
                   'Two-thirds of the increase reflects higher inflows into unemployment, and the rest lower outflows',
                   'URPP Discussion Papers often represent preliminary work',
                   'A caveat of this first quantification is that it does not allow for the possibility that GenAI exposure could simultaneously raise unemployment in some occupation-industry cells but reduce it in other cells',
                   'where workplace AI use is among the highest in Europe and employment protection is weak'],
         scenarios=[('SC-102', 'renforce', "En Suisse, les métiers les plus exposés à l'IA générative voient leur chômage monter nettement plus vite que les autres."),
                    ('SC-129', 'fragilise', "Une rupture devient visible dans les registres suisses : +0,8 point de chômage attribué à l'IA générative, sans plafonnement."),
                    ('SC-118', 'nuance', "Destruction d'emplois mesurée dans un pays à fort usage de l'IA et faible protection de l'emploi."),
                    ('SC-112', 'nuance', "L'effet ne se limite pas aux débutants : il touche presque tous les âges, surtout les diplômés de l'université."),
                    ('SC-134', 'nuance', "Les deux tiers de la hausse viennent de plus d'entrées au chômage : pas seulement un gel des embauches.")]),
    dict(fichier='ocde.txt', url=UO, titre='The Employment Impact of AI: Evidence from the 2026 OECD AI Surveys of Employers and Workers', auteurs='OCDE',
         institutions='OCDE', date_publication='2026-12-01', type="enquêtes d'une organisation internationale (lues via un compte rendu de presse)", langue='anglais',
         perimetre_geographique='13 pays de l’OCDE et Japon',
         methodologie="Enquêtes 2026 auprès de plus de 8 000 employeurs et 22 000 actifs ; rapport refusé au serveur, chiffres lus dans le compte rendu de 75secondes (2/12/2026).",
         conclusions=("[déclaré par les employeurs] Parmi les entreprises qui utilisent l'IA, 39 % ont augmenté leurs effectifs sur un an, 11 % les ont "
                      "réduits (12 % chez les autres) ; à peine 1 % attribuent d'abord leurs coupes à l'IA ; quand l'IA réduit les effectifs, les "
                      "débutants sont plus touchés (47 % des employeurs concernés) et le gel des embauches (38 %) domine les licenciements secs (28 %)."),
         limites="Déclarations d'employeurs ; lu via un compte rendu de presse, le rapport de l'OCDE n'a pas pu être relu depuis le serveur.",
         acteurs='ACT-VEI-ORGANISATION-DE-COOPERATION-ET-DE-DEVELO', statut='lu via compte rendu (75secondes, 2/12/2026) ; rapport OCDE inaccessible depuis le serveur',
         quanti=[dict(grandeur="Entreprises qui utilisent l'IA et attribuent d'abord leurs réductions d'effectifs à l'IA", valeur='1', unite='%',
                      territoire='13 pays de l’OCDE et Japon', periode='2026', nature='déclaré (enquête employeurs, lu via presse)',
                      passage='à peine 1 % des entreprises équipées imputent principalement leurs coupes d’effectifs à l’intelligence artificielle')],
         passages=['39 % des employeurs équipés ont augmenté leurs effectifs sur l’année écoulée. À l’inverse, seulement 11 % déclarent une baisse de personnel',
                   'Les grands groupes de plus de 250 salariés citent l’IA comme facteur majeur de réduction dans 19 % des cas. Au contraire, ce chiffre tombe à 6 % sous les 50 salariés.',
                   '47 % des employeurs reconnaissent que les profils en début de carrière subissent davantage les coupes que les seniors',
                   '38 % des sociétés concernées appliquent un gel des embauches, contre 28 % qui recourent aux licenciements secs'],
         scenarios=[('SC-118', 'renforce', "Pas de vague de licenciements dus à l'IA : à peine 1 % des entreprises équipées lui attribuent d'abord leurs coupes."),
                    ('SC-129', 'renforce', "Les entreprises qui utilisent l'IA ne réduisent pas plus leurs effectifs que les autres (11 % contre 12 %)."),
                    ('SC-134', 'renforce', "Quand l'IA réduit les effectifs, le gel des embauches (38 %) l'emporte sur les licenciements secs (28 %)."),
                    ('SC-112', 'renforce', "Quand l'IA réduit les effectifs, les débutants sont plus touchés que les seniors selon 47 % des employeurs concernés.")]),
    dict(fichier='sb951.txt', url=US, titre='SB 951 : déclaration des licenciements collectifs dus à l’IA (WARN Act de Californie)', auteurs='Législature de Californie',
         institutions='État de Californie', date_publication='2026-09-30', type='loi (lue via l’analyse d’un cabinet d’avocats)', langue='anglais',
         perimetre_geographique='Californie (États-Unis)',
         methodologie="Texte officiel refusé au serveur ; contenu lu dans l'analyse de Fisher Phillips du 1/10/2026.",
         conclusions=("[loi] À partir du 1/01/2027, tout licenciement collectif dû « en tout ou en partie substantielle » à l'IA ou à l'automatisation "
                      "doit être déclaré comme tel (postes, fonctions automatisées, type de système) ; bilan public trimestriel de l'administration."),
         limites="Aucun critère de ce qui est une cause « substantielle » ; sanctions en cas de déclaration inexacte incertaines ; texte officiel non relu.",
         acteurs='', statut='lu via analyse juridique (Fisher Phillips, 1/10/2026) ; texte officiel inaccessible depuis le serveur',
         quanti=[],
         passages=['before it takes effect on January 1, 2027', 'caused “in whole or in substantial part” by an AI system',
                   'establishments with 75 or more employees, and layoffs of 50 or more people in a 30-day period',
                   'to post a quarterly statewide summary of technology displacements',
                   'The statute gives you no test for when a layoff is caused “in substantial part” by automation'],
         scenarios=[('SC-130', 'documente', "Un choix collectif concret : rendre publics les licenciements dus à l'IA."),
                    ('SC-129', 'documente', "À partir de 2027, une mesure publique des licenciements dus à l'IA existera en Californie.")]),
    dict(fichier='cegid.txt', url=UC, titre="Intelligence artificielle en entreprise (étude « Le moment de vérité de l'IA en entreprise »)", auteurs='OpinionWay',
         institutions='Cegid | OpinionWay', date_publication='2026-09-03', type="sondage commandé par un éditeur de logiciels (communiqué)", langue='français',
         perimetre_geographique='France, Espagne, Portugal, Allemagne',
         methodologie="2 006 salariés de bureau (500 en France), méthode des quotas, norme ISO 20252 ; marge d'incertitude de 2 à 4,5 points pour 500 répondants.",
         conclusions=("[déclaré] En France, 67 % des salariés qui utilisent l'IA recourent à des outils non fournis par leur entreprise (77 % en PME, "
                      "81 % en ETI) ; 39 % disposent d'outils d'IA fournis ; perceptions positives en baisse de 5 points (62 %)."),
         limites="Sondage d'éditeur, déclaratif, salariés de bureau du secteur privé seulement.", acteurs='', statut='acquis (communiqué entier lu)',
         quanti=[dict(grandeur="Salariés utilisateurs d'IA qui recourent à des outils non fournis par leur entreprise", valeur='67', unite='%', territoire='France',
                      periode='2026', nature='déclaré (sondage)', passage="en France, 67 % des salariés qui utilisent l'IA déclarent recourir à des outils qui ne sont pas fournis par leur entreprise")],
         passages=["respectivement 77 % et 81 % des utilisateurs s'appuient sur leurs propres solutions",
                   "seuls 39 % des salariés déclarent disposer de solutions d'IA professionnelles fournies par leur entreprise",
                   "Les perceptions positives de l'IA reculent de 5 points en France (62 % en 2026), soit la plus forte baisse en Europe."],
         scenarios=[('SC-137', 'renforce', "L'usage officieux est la norme : deux utilisateurs sur trois passent par des outils non fournis."),
                    ('SC-138', 'renforce', "En France, les perceptions positives de l'IA reculent le plus en Europe (62 %, -5 points).")]),
    dict(fichier='igf.txt', url=UI, titre="Le déploiement de l'intelligence artificielle dans les administrations publiques : analyse comparée, enjeux et conditions de réussite",
         auteurs='Pierre Cunéo | Fabienne Bartoli | Jérôme Letier et al.', institutions='Inspection générale des finances | IGAS | IGA', date_publication='2026-04-01',
         type="rapport d'inspections générales de l'État", langue='français', perimetre_geographique='France (administrations publiques)',
         methodologie="Mission conjointe des trois inspections ; comparaison internationale et entretiens.",
         conclusions=("[cité par le rapport] Le « shadow IA » pourrait concerner jusqu'à 40 % des agents publics, d'après une étude du SNDGCT "
                      "(septembre 2025) sur les collectivités ; taux d'échec des expérimentations de 70 à 95 %."),
         limites="Le chiffre de 40 % vient d'une étude syndicale sur les collectivités, pas d'une mesure de la mission.",
         acteurs='', statut='acquis (PDF lu, synthèse et notes)',
         quanti=[dict(grandeur="Agents publics qui pourraient utiliser l'IA hors de tout cadre (« shadow IA »)", valeur="jusqu'à 40", unite='%',
                      territoire='France', periode='2025-2026', nature='cité (étude SNDGCT de septembre 2025, collectivités)',
                      passage="pourrait concerner jusqu’à 40 % des agents publics")],
         passages=["40 % des agents dans les collectivités utilisent des outils IA de façon clandestine selon une étude du Syndicat"],
         scenarios=[('SC-137', 'renforce', "Dans le public aussi, l'usage hors cadre pourrait concerner jusqu'à 40 % des agents.")]),
    dict(fichier='kpmg.txt', url=UP, titre='Trust, attitudes and use of AI: A global study 2025', auteurs='Nicole Gillespie | Steve Lockey et al.',
         institutions='Université de Melbourne | KPMG', date_publication='2025-04-29', type='enquête internationale universitaire',
         langue='anglais', perimetre_geographique='47 pays (dont France et Chine)',
         methodologie="Enquête en ligne auprès de 48 340 personnes dans 47 pays, de novembre 2024 à mi-janvier 2025, questionnaire traduit et rétro-traduit.",
         conclusions=("[mesuré] 46 % prêts à faire confiance aux systèmes d'IA (39 % dans les économies avancées, 57 % dans les émergentes) ; près d'un "
                      "salarié utilisateur sur deux reconnaît un usage contraire aux règles ; 48-49 % ont versé des informations sensibles dans des outils publics."),
         limites="Mesure de fin 2024 - début 2025, antérieure aux modèles de l'automne 2026 ; déclaratif.", acteurs='', statut='acquis (rapport de 27 pages lu)',
         quanti=[dict(grandeur="Personnes prêtes à faire confiance aux systèmes d'IA", valeur='46', unite='%', territoire='47 pays',
                      periode='novembre 2024 - janvier 2025', nature='mesuré (enquête)', passage='Only 46 percent are willing to trust AI systems.')],
         passages=['48,340 people completed the survey across 47 countries',
                   'People in advanced economies are less trusting (39% vs. 57%)',
                   'in Brazil half of people reported feeling worried about AI in 2022 compared to 75% in 2024',
                   'Almost one in two employees who use AI admit to doing so in ways that contravene organizational policies and guidelines',
                   'about half (48-49%) of employees report that they have uploaded sensitive company information',
                   'over half of employees avoid revealing when they use AI to complete their work',
                   'Data was collected in each country between November 2024 and mid-January 2025'],
         scenarios=[('SC-138', 'documente', "Mesure de référence de la confiance dans 47 pays : moins d'une personne sur deux prête à faire confiance à l'IA."),
                    ('SC-137', 'renforce', "Dans 47 pays, près d'un salarié utilisateur sur deux reconnaît un usage contraire aux règles de son organisation.")]),
]

KOF = "Dorn, Etingin-Frati, Klaeui, Mueller, Siegenthaler, Université de Zurich et KOF-EPFZ, document de travail (11/12/2026)"
OCDE = "OCDE, enquêtes 2026 auprès des employeurs et des actifs (1/12/2026), lu via 75secondes (2/12/2026)"
S_KOF = ("2026-12-21 · En Suisse, d'après les registres complets de l'assurance chômage : depuis ChatGPT, le chômage des métiers les plus exposés "
         "à l'IA générative a progressé d'environ 44 % de plus que celui des moins exposés ; en supposant aucun effet dans les secteurs qui "
         "n'adoptent pas l'IA, elle aurait ajouté 0,8 point au taux de chômage, plus de la moitié de la hausse du chômage privé, sans signe de "
         "plafonnement. — " + KOF)
S_KOF2 = ("2026-12-21 · En Suisse, l'effet de l'IA générative sur le chômage touche presque tous les âges, surtout les diplômés de l'université "
          "(+129 % de chômeurs inscrits entre 2022 et 2026) ; les deux tiers de la hausse viennent de plus d'entrées au chômage, un tiers de "
          "moins de retours à l'emploi. — " + KOF)
C_KOF = ("2026-12-21 · Limites données par les auteurs : document de travail provisoire ; l'estimation en niveau suppose aucun effet dans les "
         "secteurs qui n'adoptent pas l'IA ; la Suisse, où l'usage de l'IA au travail est parmi les plus élevés d'Europe et la protection de "
         "l'emploi faible, n'est pas transposable telle quelle. — " + KOF)
S_OCDE = ("2026-12-21 · Enquêtes 2026 de l'OCDE (plus de 8 000 employeurs, 22 000 actifs) : parmi les entreprises qui utilisent l'IA, 39 % ont "
          "augmenté leurs effectifs sur un an et 11 % les ont réduits, autant que les autres (12 %) ; à peine 1 % attribuent d'abord leurs coupes "
          "à l'IA ; les grandes entreprises (250 salariés et plus) citent l'IA comme facteur majeur de réduction dans 19 % des cas, contre 6 % sous "
          "50 salariés. — " + OCDE)
S_OCDE2 = ("2026-12-21 · Selon l'OCDE, quand l'IA réduit les effectifs, 47 % des employeurs concernés disent que les débutants sont plus touchés "
           "que les seniors, et le gel des embauches (38 %) l'emporte sur les licenciements secs (28 %) ; cela ne concerne encore que 1,7 % des "
           "entreprises équipées. — " + OCDE)
C_OCDE = ("2026-12-21 · Enquêtes 2026 de l'OCDE : à peine 1 % des entreprises qui utilisent l'IA lui attribuent d'abord leurs réductions "
          "d'effectifs, et elles ne réduisent pas plus que les autres (11 % contre 12 %). Déclarations d'employeurs. — " + OCDE)
S_SB = ("2026-12-21 · À partir du 1er janvier 2027, la Californie oblige les employeurs (établissements de 75 salariés et plus, 50 licenciements "
        "et plus en 30 jours) à déclarer quand un licenciement collectif est dû « en tout ou en partie substantielle » à l'IA ou à l'automatisation "
        "(postes, fonctions automatisées, type de système), avec un bilan public trimestriel. La loi ne dit pas à partir de quand l'IA est une cause "
        "« substantielle ». — Californie, loi SB 951 (signée le 30/09/2026), lue via l'analyse de Fisher Phillips (1/10/2026)")
S_CEGID = ("2026-12-21 · En France, 67 % des salariés de bureau qui utilisent l'IA déclarent passer par des outils non fournis par leur entreprise, "
           "souvent sans le dire à leur employeur (77 % dans les PME, 81 % dans les ETI) ; seuls 39 % disposent d'outils d'IA fournis. Sondage "
           "d'éditeur, 500 salariés en France. — OpinionWay pour Cegid (3/09/2026)")
S_IGF = ("2026-12-21 · Dans les administrations, l'usage spontané et non encadré de l'IA pourrait concerner jusqu'à 40 % des agents publics, "
         "selon un rapport conjoint des inspections générales ; ce chiffre vient d'une étude du SNDGCT sur les collectivités (septembre 2025). — "
         "IGF, IGAS, IGA, Le déploiement de l'IA dans les administrations publiques (avril 2026)")
S_KPMG = ("2026-12-21 · Dans 47 pays, près d'un salarié utilisateur d'IA sur deux reconnaît un usage contraire aux règles de son organisation, "
          "environ la moitié (48-49 %) a déjà versé des informations sensibles de l'entreprise dans des outils publics, et plus de la moitié cachent "
          "quand ils s'en servent. Mesure de fin 2024 - début 2025. — Université de Melbourne et KPMG, Trust, attitudes and use of AI (2025)")
S_KPMG2 = ("2026-12-21 · Mesure de référence dans 47 pays (48 340 répondants) : seuls 46 % sont prêts à faire confiance aux systèmes d'IA, 39 % "
           "dans les économies avancées contre 57 % dans les émergentes ; au Brésil, la part des inquiets est passée de la moitié en 2022 à 75 % "
           "en 2024. Mesure de fin 2024 - début 2025, antérieure aux modèles de l'automne 2026. — Université de Melbourne et KPMG (2025)")
S_CEGID2 = ("2026-12-21 · En France, les perceptions positives de l'IA reculent de 5 points en un an (62 % en 2026), la plus forte baisse des "
            "quatre pays étudiés. Sondage d'éditeur. — OpinionWay pour Cegid (3/09/2026)")

src = lambda u, a, t, d, n, r='primaire': {'url': u, 'author': a, 'title': t, 'date': d, 'reading': r, 'consulted': DATE, 'note': n}
RK = src(UK, 'Dorn, Etingin-Frati, Klaeui, Mueller, Siegenthaler', 'Generative AI and Unemployment', '2026-12-11', 'PDF lu en entier. Document de travail.')
RO = src(UO, 'OCDE', 'The Employment Impact of AI (2026 OECD AI Surveys of Employers and Workers)', '2026-12-01',
         'Rapport refusé au serveur ; chiffres lus dans le compte rendu de 75secondes (2/12/2026) : ' + UO2, 'secondaire')
RS = src(US, 'Législature de Californie', 'SB 951 (WARN Act, technology displacement)', '2026-09-30',
         "Texte officiel refusé au serveur ; lu dans l'analyse de Fisher Phillips (1/10/2026) : " + US2, 'secondaire')
RC = src(UC, 'OpinionWay pour Cegid', "Intelligence artificielle en entreprise", '2026-09-03', 'Communiqué lu en entier. Sondage d’éditeur.')
RI = src(UI, 'IGF, IGAS, IGA', "Le déploiement de l'intelligence artificielle dans les administrations publiques", '2026-04-01', 'PDF lu (synthèse et notes).')
RP = src(UP, 'Université de Melbourne et KPMG', 'Trust, attitudes and use of AI: A global study 2025', '2025-04-29', 'Rapport de 27 pages lu.')

AJOUTS = {
    'SC-102': {'signals': [S_KOF], 'counterevidence': [C_KOF], 'sources': [RK]},
    'SC-129': {'signals': [S_SB, S_OCDE], 'counterevidence': [S_KOF, C_KOF], 'sources': [RK, RO, RS]},
    'SC-118': {'signals': [S_OCDE], 'counterevidence': [S_KOF, C_KOF], 'sources': [RK, RO]},
    'SC-112': {'signals': [S_OCDE2], 'counterevidence': [S_KOF2], 'sources': [RO, RK]},
    'SC-134': {'signals': [S_OCDE2], 'counterevidence': [S_KOF2], 'sources': [RO, RK]},
    'SC-130': {'signals': [S_SB], 'counterevidence': [], 'sources': [RS]},
    'SC-137': {'signals': [S_CEGID, S_IGF, S_KPMG], 'counterevidence': [], 'sources': [RC, RI, RP]},
    'SC-138': {'signals': [S_KPMG2, S_CEGID2], 'counterevidence': [], 'sources': [RP, RC]},
}
v.DATE = g.DATE = DATE
v.DOCS = DOCS
g.DATE_LONG = ('21 décembre 2026', '21 December 2026')
g.FAM = 'EMPLOI-USAGE-CONFIANCE-2026-12-21'
g.PAR = "Claude (Anthropic), point de la semaine validé par Clément le 21/12/2026, par PR"
g.AJOUTS = AJOUTS
g.QUOI = 'signals, counterevidence, secondary_sources (point de la semaine du 21/12)'
g.RESUME = ("SC-102, SC-112, SC-118, SC-129, SC-130, SC-134, SC-137, SC-138 : chômage et IA générative en Suisse (+0,8 point, Université de Zurich et "
            "KOF), enquêtes 2026 de l'OCDE (1 % des entreprises équipées attribuent d'abord leurs coupes à l'IA), loi californienne SB 951, usage "
            "officieux de l'IA (67 % hors outils fournis en France ; jusqu'à 40 % des agents publics) et confiance dans 47 pays (46 %). Aucune "
            "probabilité ni aucun verdict changés.")
g.OBJET = ("Point de la semaine du 21/12 : Dorn et al. (chômage suisse), OCDE 2026 (via presse), SB 951 (via analyse juridique), OpinionWay pour "
           "Cegid, IGF-IGAS-IGA, Université de Melbourne et KPMG.")

NOTE_SEC = {RO['url']: (', lu via un compte rendu de presse (', 'read via a press report ('), RS['url']: (", lu via l'analyse d'un cabinet d'avocats (", "read via a law firm's analysis (")}


def corriger_notes(racine):
    """completer_pages écrit « lu en source primaire » : corrigé pour les deux sources lues de seconde main."""
    import csv
    did = {r['url']: r['document'] for r in csv.DictReader(open(racine + 'dist/exports-v13/documents.csv', encoding='utf-8', newline=''), delimiter=';')}
    for sid in AJOUTS:
        f = racine + 'dist/scenarios/' + sid.lower() + '.html'
        h = open(f, encoding='utf-8').read(); h0 = h
        for u, (fr, _) in NOTE_SEC.items():
            d = did.get(u)
            if d:
                h = h.replace(', lu en source primaire (%s)' % d, fr + d + ')')
                i = h.find('href="%s"' % u)
                if i >= 0:
                    j = h.find('Source primaire · Consultation', i)
                    if 0 <= j < i + 800:
                        h = h[:j] + 'Source secondaire · Consultation' + h[j + len('Source primaire · Consultation'):]
        if h != h0:
            open(f, 'w', encoding='utf-8').write(h)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dossier', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(ICI + '/../../..') + '/'
    v.ICI = ICI
    v.verser(a.dossier, racine, a.ecrire)
    g.relier(a, racine)
    if a.ecrire:
        g.completer_pages(racine)
        corriger_notes(racine)
        # SC-130 n'a pas d'élément contradictoire dans ce lot : pas de bloc vide (règle du 8/12)
        f = racine + 'dist/scenarios/sc-130.html'
        h = open(f, encoding='utf-8').read()
        open(f, 'w', encoding='utf-8').write(h.replace('<h3>Éléments contradictoires</h3></section>', '</section>', 1))
