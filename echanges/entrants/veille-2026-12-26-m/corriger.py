"""25/12/2026 (m) : derniers écarts relevés par la relecture, revérifiés à la source. Aucune probabilité, aucun scénario nouveau. Idempotent.
Sources relues le 25/12/2026 : PDF arXiv 2602.21012 (la formule « au mieux modestes » n'y figure pas), FRED BAMLH0A0HYM2,
RTE (essor des data centers), Stanford « Canaries », France Travail (17/11), MoneyRadar/Vertone, LIFT WP 2026-02, AI Value (Stanford),
Advanced Science (PMC12407270), SEforALL, PsyPost, News-Medical, Mehr Demokratie, OpenAI, The Register, DeepSeek, The Star (Kenya).
DOC-VEI-0662 (« autour de 1 % ») : déjà corrigée par le lot (g), scores revérifiés (arcprize v3.json), rien à changer.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-26-m/corriger.py
"""
import glob, hashlib, html, json, re

AISR_FR = 'En laboratoire, l’IA peut changer des opinions aussi efficacement qu’un texte humain, mais son efficacité en conditions réelles reste peu documentée (Rapport international sur la sécurité de l’IA 2026).'
AISR_EN = 'In experiments, AI can change opinions as effectively as human-written text, but evidence of its real-world effectiveness remains limited (International AI Safety Report 2026).'

# (ancien, nouveau) : le nouveau texte ne contient jamais l'ancien (rejouable).
R = [
    # accueil et EVT-POU-B3 : persuasion, ce que dit réellement le rapport
    ('et les effets de persuasion mesurés sont « au mieux modestes ».', 'et, selon le même rapport, l’IA peut en laboratoire changer des opinions aussi efficacement qu’un texte humain, mais son efficacité en conditions réelles reste peu documentée.'),
    ('and measured persuasion effects are “modest at best”.', 'and, according to the same report, AI can change opinions in experiments as effectively as human-written text, but evidence of its real-world effectiveness remains limited.'),
    ('Les études expérimentales trouvent des effets de persuasion « au mieux modestes ».', AISR_FR),
    ('Experimental studies find persuasion effects that are “modest at best”.', AISR_EN),
    # accueil : un écart relatif, pas une baisse ; puissance raccordée au seul réseau de RTE
    ('et les États-Unis voient −19 % pour les 22-25 ans des métiers exposés.', 'et aux États-Unis, l’emploi des 22-25 ans des métiers exposés accuse un retard de 19 % sur celui des métiers moins exposés.'),
    ('and the United States sees −19% for 22-25-year-olds in exposed occupations.', 'and in the United States, employment of 22-25-year-olds in exposed occupations is 19% behind that in less exposed ones.'),
    ('0,8 GW réellement raccordés', '0,8 GW raccordés au réseau de RTE'),
    ('0.8 GW actually connected', '0.8 GW connected to RTE’s grid'),
    # Eurostat 2026
    ('En France, 58 % des grandes entreprises utilisent l’IA, 15 % des petites.', 'En France, en 2026, 73 % des entreprises de 250 salariés ou plus utilisent l’IA, 27,5 % de celles de 10 à 49 (58 % et 15 % en 2025).'),
    ('In France, 58% of large companies use AI, 15% of small ones.', 'In France, in 2026, 73% of companies with 250 or more employees use AI, against 27.5% of those with 10 to 49 (58% and 15% in 2025).'),
    # France Travail : les 22 % portent sur les employeurs utilisateurs
    ('; 22 % ont formé leurs équipes', '; parmi les employeurs utilisateurs, 22 % ont formé leurs équipes'),
    ('; 22% have trained their teams', '; among employers using it, 22% have trained their teams'),
    ('22 % des employeurs ont formé leurs équipes à l’IA.', '22 % des employeurs utilisateurs de l’IA ont formé leurs équipes.'),
    ('22% of employers have trained their teams in AI.', '22% of employers using AI have trained their teams.'),
    # mobilité bancaire : 6 % en 2024 (Vertone), aucun « 5 % par an » dans la page citée
    ('En France, environ 5 % des clients changent de banque chaque année.', 'En France, le taux d’attrition bancaire était d’environ 6 % en 2024 (Vertone, repris par la presse).'),
    ('In France, about 5% of customers change banks each year.', 'In France, bank customer attrition was about 6% in 2024 (Vertone, as reported by the press).'),
    ('In France, about 5% of customers change bank each year.', 'In France, bank customer attrition was about 6% in 2024 (Vertone, as reported by the press).'),
    ('Environ 5 % de clients changent de banque par an (4,7 % en 2020 selon l’ACPR).', 'Taux d’attrition bancaire d’environ 6 % en 2024 (Vertone, repris par MoneyRadar).'),
    ('About 5% of customers change banks each year (4.7% in 2020 according to the ACPR).', 'Bank customer attrition of about 6% in 2024 (Vertone, as reported by MoneyRadar).'),
    ('About 5% of customers change bank each year (4.7% in 2020 according to the ACPR).', 'Bank customer attrition of about 6% in 2024 (Vertone, as reported by MoneyRadar).'),
    ('ACPR (2020) ; MoneyRadar, Boursorama', 'Vertone (2024) ; MoneyRadar'),
    ('ACPR (2020); MoneyRadar, Boursorama', 'Vertone (2024); MoneyRadar'),
    ('ACPR ; presse', 'Vertone ; presse'),
    ('ACPR; press', 'Vertone; press'),
    # LIFT : quintiles
    ('par tercile d’exposition', 'par quintile d’exposition'),
    ('by exposure tercile', 'by exposure quintile'),
    # FRED : 3,76 % est la valeur du 20/11
    ('3,76 % au 24/11/2026', '3,76 % au 20/11/2026'),
    ('3,76 % le 24/11/2026', '3,76 % le 20/11/2026'),
    ('3.76% on 24 November 2026', '3.76% on 20 November 2026'),
    ('Dernière valeur : 3,76 %.', 'Valeur du 20/11/2026 : 3,76 %.'),
    ('Latest value: 3.76%.', 'Value on 20 November 2026: 3.76%.'),
    # date impossible
    (' (page du 20 août 1757)', ''),
    (' (page dated 20 August 1757)', ''),
    # fiches du 24/12
    ('[projection] Valeur totale pour les consommateurs : de 116 à 172 milliards de dollars, bien plus que les revenus du secteur.',
     '[estimation par enquête] Valeur annuelle pour les consommateurs américains : 116 milliards de dollars mi-2025, 172 milliards début 2026 (ni une projection ni une fourchette), bien plus que les revenus estimés du secteur.'),
    ('41 % utilisent en production un protocole commun qui relie les agents aux outils (MCP), dont 12 % largement.', '41 % utilisent en production un protocole commun qui relie les agents aux outils (MCP) : 29 % de façon limitée, 12 % largement.'),
    ('a common protocol linking agents to tools (MCP), 12% of them broadly.', 'a common protocol linking agents to tools (MCP): 29% in limited production, 12% broadly.'),
    ("une revue de 112 études n'a trouvé que 80 personnes dotées d'un implant cérébral de ce type dans le monde", "une revue ne recense que 80 personnes dotées d'un implant cérébral de ce type dans le monde (57 dans 112 études publiées, 23 dans des sources non publiées)"),
    ('a review of 112 studies found only 80 people worldwide with this type of brain implant', 'a review counts only 80 people worldwide with this type of brain implant (57 in 112 published studies, 23 from unpublished sources)'),
    ('gain presque effacé par la croissance démographique.', "gain en grande partie effacé par la croissance démographique et d'autres facteurs."),
    ("L'attente d'une guerre civile monte toutefois à 8 %.", "La part de ceux qui sont tout à fait d'accord qu'une guerre civile est à attendre monte toutefois de 7,1 à 8,0 %."),
    ('Expectation of a civil war did rise to 8%, however.', 'The share strongly agreeing that a civil war is to be expected did rise, however, from 7.1% to 8.0%.'),
    ("[déclaré] L'attente d'une guerre civile monte de 7,1 à 8,0 %.", "[déclaré] La part de ceux qui sont tout à fait d'accord qu'une guerre civile est à attendre monte de 7,1 à 8,0 %."),
    ('dans des échanges de 15 minutes, GPT-5 est jugé humain', "dans des échanges de 15 minutes, GPT-5, à qui l'on a demandé de jouer un personnage humain, est jugé humain"),
    ('Mesuré : GPT-5 est jugé humain dans 59,3 %', 'Mesuré : GPT-5, avec la consigne de jouer un personnage humain, est jugé humain dans 59,3 %'),
    ('in 15-minute exchanges, GPT-5 is judged human', 'in 15-minute exchanges, GPT-5, prompted to adopt a human persona, is judged human'),
    ('Measured: GPT-5 is judged human in 59.3%', 'Measured: GPT-5, prompted to adopt a human persona, is judged human in 59.3%'),
    ('le meilleur score atteint 86,6 % le 21 décembre 2026, avec un modèle de langage.', "le meilleur score en dispositif standard atteint 86,6 % le 21 décembre 2026 (100 % avec le dispositif de l'éditeur), avec un modèle de langage."),
    ('the best score reached 86.6% on 21 December 2026, with a language model.', "the best score with the standard harness reached 86.6% on 21 December 2026 (100% with the provider's adapter), with a language model."),
    ("Un comté américain a confié l'usage de l'IA dans son administration à une assemblée tirée au sort", "Un comté américain a demandé à une assemblée tirée au sort des recommandations sur l'usage de l'IA dans son administration"),
    ('A US county put the use of AI in its administration to a randomly selected assembly', 'A US county asked a randomly selected assembly for recommendations on the use of AI in its administration'),
    ('Enquête interne ; examen complet annoncé le 23/12.', "Enquête interne. Rapport d'alignement complet publié le 23/12 (non lu)."),
    ("les ventes pouvant reculer d'environ 9 % en 2026, et des", "les ventes pouvant reculer d'environ 9 % en 2026 dans son scénario le plus pessimiste d'alors, et des"),
    ('sales could fall by about 9% in 2026, and', 'sales could fall by about 9% in 2026 in its most pessimistic scenario at the time, and'),
    ("réduire les ventes d'ordinateurs d'environ 9 % en 2026. |", "réduire les ventes d'ordinateurs d'environ 9 % en 2026 dans le scénario le plus pessimiste. |"),
    ('[déclaré] Le petit modèle V4.1 Flash remplace le modèle phare V4 Pro, jugé dépassé sur la performance, le coût et la vitesse.',
     "[déclaré] DeepSeek juge le petit modèle V4.1 Flash supérieur au modèle phare V4 Pro en performance, coût et vitesse. Le retrait de V4 Pro, d'abord annoncé, a été abandonné."),
    # Kenya : promulgation (presse) ; la portée de la clause reste attribuée aux opposants
    ("Un projet de loi kényan viserait à écarter les donneurs d'ordre des poursuites des travailleurs.", "Une loi kényane, promulguée le 22/12/2026 selon la presse, écarterait selon ses opposants les donneurs d'ordre des poursuites des travailleurs."),
    ('état du projet après février 2026 non vérifié', 'promulgation le 22/12/2026 selon la presse (The Star), texte promulgué non lu'),
    ("Il est contesté en justice ; son adoption n'est pas établie par cette source.", "Il a été contesté en justice. Depuis, selon la presse (The Star), la loi a été promulguée le 22/12/2026."),
    ('It is being challenged in court; this source does not establish that it has been adopted.', 'It was challenged in court. Since then, according to the press (The Star), it was signed into law on 22 December 2026.'),
]

# (fichiers, ancien, nouveau) : remplacements limités à une page
LOCAUX = [
    (['dist/analyses/A-functions-en.html'], 'The 133 scenarios have had a first audit', 'The 136 scenarios have had a first audit'),
    (['traduction/memoire-en.json', 'dist/bibliotheque.html', 'dist/en/bibliotheque.html', 'dist/data/catalog-fr.json', 'dist/data/catalog-en.json'],
     'Vertone ; presse · Mobilité bancaire en France</a> · 2020-2024', 'Vertone ; presse · Mobilité bancaire en France</a> · 2024'),
]


def lire(f):
    return open(f, encoding='utf-8', newline='').read()


def ecrire(f, t):
    open(f, 'w', encoding='utf-8', newline='').write(t)


ENC = (lambda s: s, lambda s: html.escape(s, quote=True), lambda s: html.escape(s, quote=False),
       lambda s: json.dumps(s, ensure_ascii=False)[1:-1])
fichiers = [f for motif in ('dist/**/*', 'referentiel/**/*.json', 'traduction/*.json', 'echanges/entrants/veille-2026-12-2[456]*/*.json')
            for f in glob.glob(motif, recursive=True)
            if f.endswith(('.html', '.json', '.js', '.csv', '.md'))
            and not f.endswith(('CONTROLE.json', 'corrections.json')) and '26-m/' not in f
            # table des estimations : toute modification attend le oui de l'auteur (verifier_lot.py), même pour un texte
            and f.replace('\\', '/') != 'dist/exports-v13/evenements.csv']
compte = [0] * len(R)
for f in sorted(set(fichiers)):
    t = t0 = lire(f)
    for i, (a, b) in enumerate(R):
        for e in ENC:
            n = t.count(e(a))
            if n:
                compte[i] += n; t = t.replace(e(a), e(b))
    # fiches sources des pages (ligne « mobilité » : dates)
    t = t.replace('<dd>Vertone (2024) ; MoneyRadar</dd><dt>Date</dt><dd>2020-2024', '<dd>Vertone (2024) ; MoneyRadar</dd><dt>Date</dt><dd>2024')
    t = t.replace('<dd>Vertone (2024); MoneyRadar</dd><dt>Date</dt><dd>2020-2024', '<dd>Vertone (2024); MoneyRadar</dd><dt>Date</dt><dd>2024')
    t = re.sub(r'((?:Mobilité bancaire en France|Switching banks in France)</a> · )2020-2024', r'\g<1>2024', t)
    t = re.sub(r'("e": ?"Vertone \(2024\) ?; MoneyRadar",\s*"d": ?")2020-2024', r'\g<1>2024', t)
    for cibles, a, b in LOCAUX:
        if f in cibles:
            t = t.replace(a, b)
    if t != t0:
        ecrire(f, t)
print('sans effet :', [R[i][0][:50] for i, n in enumerate(compte) if not n])

# Bibliothèque anglaise : en-tête de veille et SC-152 / SC-153 à la place de SC-042 / SC-081 (comme en français).
F = 'dist/en/bibliotheque.html'
t = lire(F)
ENTETE = ('<section class="pathway-links"><h2>Interdisciplinary watch: 23 new futures</h2><p>The open register holds 184 active scenarios: '
          '149 from the historical selection and 35 added since 12 December, including the 23 from this watch, exploratory and not quantified. '
          'Two replaced sheets are archived and excluded from this count.</p><div class="chips"><a href="/en/sujets/frontieres-technologiques">Technological frontiers</a>'
          '<a href="/en/sujets/frontieres-technologiques#archives">Historical archives</a><a href="/data/scenarios-actifs.json">Active index (JSON)</a></div></section>')
if 'Interdisciplinary watch: 23 new futures' not in t:
    t = t.replace('<h1>The Bascule IA library</h1>', '<h1>The Bascule IA library</h1>' + ENTETE, 1)
for ancien, nouveau, titre, domaine in (('042', '152', 'Physical AI: multimodal perception and autonomous action', 'Industry'),
                                        ('081', '153', 'Autonomous laboratories: hypothesis–experiment–validation loop', 'Science')):
    lien = '/en/sujets/frontieres-technologiques#SC-' + nouveau
    t = re.sub(r'<details class="scenario" id="sc-%s">.*?</details>' % ancien,
               f'<details class="scenario" id="sc-{nouveau}"><summary>{titre}</summary><p class="badge">{domaine} · exploratory</p>'
               f'<p><a href="{lien}">Evidence, consequences and limitations</a></p></details>', t, flags=re.S)
    t = re.sub(r'<article class="future-option" data-scenario="SC-%s">.*?</article>' % ancien,
               f'<article class="future-option" data-scenario="SC-{nouveau}"><span class="outlook mix">Conditional effects</span>'
               f'<span class="assessment-badge status-S">Exploratory · not quantified</span><h5><a href="{lien}">{titre}</a></h5>'
               f'<p class="fnote">Exploratory horizon: 2027–2032</p><a class="text-link" href="{lien}">Mechanism, evidence, monitoring and limitations</a></article>', t, flags=re.S)
ecrire(F, t)

P = 'referentiel/scenarios-top100.json'
ecrire('dist/data/scenarios.json', lire(P).replace('\r\n', '\n').replace('\n', '\r\n'))
h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
E = 'dist/data/evaluations.json'
ecrire(E, re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, lire(E)))
