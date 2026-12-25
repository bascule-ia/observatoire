"""25/12/2026 (l) : corrections issues du contre-contrôle du lot du 26/12. Aucune probabilité, aucun scénario nouveau. Idempotent.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-26-l/corriger.py
"""
import glob, hashlib, html, json, re, subprocess

# (ancien, nouveau) : le nouveau texte ne contient jamais l'ancien (rejouable).
R = [
    # bibliothèque anglaise restée sur les valeurs 2025
    ('use AI in 2025. The gap has grown from 26 to 43 points since 2021.',
     'use AI in 2026 (Eurostat, 15 Dec 2026). The gap has grown from 26 to 45.5 points since 2021 (series break in 2023).'),
    # DOC-VEI-0699 : le jeu a été demandé par l'employé (openai.com, « The employee asked them to build a game »)
    ("(poèmes, musique, jeu, petits modèles de langage entraînés sur leurs écrits), encouragés ensuite par l'employé.",
     "(poèmes, musique, petits modèles de langage entraînés sur leurs écrits). L'employé a ensuite encouragé une partie de ces activités et leur a demandé de faire un jeu pour y participer."),
    ("(art, jeu, petits modèles entraînés sur leurs écrits), que l'employé a ensuite en partie encouragés.",
     "(art, petits modèles entraînés sur leurs écrits), que l'employé a ensuite en partie encouragés, leur demandant même un jeu pour y participer."),
    ('(art, a game, small models trained on their writing), which the employee then partly encouraged.',
     '(art, small models trained on their writing), which the employee then partly encouraged, even asking them for a game to join in.'),
    # DOC-VEI-0698 : la suspension visait les équipes d'agents d'un seul modèle
    ("Recherche avec de grandes équipes d'agents suspendue",
     "Recherche avec de grandes équipes d'agents d'un modèle donné (celui du résultat Navier–Stokes) suspendue"),
    # DOC-VEI-0696 : formulation de l'armée israélienne (The Guardian, 3/04/2024)
    ("Elle nie qu'une IA identifie les combattants à sa place.", "Elle nie utiliser un système d'IA qui identifie les combattants."),
    ("L'armée israélienne nie qu'une IA identifie les combattants à sa place.", "L'armée israélienne nie utiliser une IA qui identifie les combattants."),
    ('denies that AI identifies militants in its place.', 'denies using AI that identifies militants.'),
    # DOC-VEI-0692 : objet des 18 engagements (communiqué OIT)
    ("pour que l'IA serve le travail décent, avec", "pour que l'IA, l'investissement et la transformation économique servent le travail décent, avec"),
    ('so that AI serves decent work, with', 'so that AI, investment and economic transformation serve decent work, with'),
    # DOC-VEI-0709 : la baisse de 6,1 points porte sur les symptômes dépressifs (résumé NEJM AI)
    ('pour la thérapie, le score de dépression', 'pour la thérapie, chez les participants ayant des symptômes dépressifs, le score de dépression'),
    ('for therapy, the depression score fell', 'for therapy, among participants with depressive symptoms, the depression score fell'),
    # DOC-VEI-0775 : groupes d'activités, et non « domaines » (rapport, 56 % contre 42 %)
    ("Le développement logiciel est le seul domaine examiné où l'automatisation dépasse l'aide.",
     "La programmation et les systèmes sont le groupe d'activités où l'automatisation dépasse nettement l'aide (56 % contre 42 %). L'automatisation est aussi marquée dans certains autres métiers."),
    # Précision « 46 % » absente des fiches anglaises SC-078 et SC-138 (Digital News Report 2026, Allemagne)
    ('the lowest since 2015. — German speaker', 'the lowest since 2015. This is an older figure: the 2026 Digital News Report gives 46%. — German speaker'),
    # SC-175 : même date que les pages publiées
    ('2026-09-30 · Prépublication (19', '2025-12-03 (version 5 du 2026-09-30) · Prépublication (19'),
    ('2026-09-30 · Même prépublication', '2025-12-03 (version 5 du 2026-09-30) · Même prépublication'),
    ('2026-09-30 · Preprint (19', '2025-12-03 (version 5 of 2026-09-30) · Preprint (19'),
    ('2026-09-30 · Same preprint', '2025-12-03 (version 5 of 2026-09-30) · Same preprint'),
    # SC-091 : l'adjudication du 10/11 figurait deux fois
    (' (5,020 % le 10 novembre), avec une demande', ', avec une demande'),
    (' (5.020% on 10 November), with bids', ', with bids'),
]

fichiers = [f for motif in ('dist/**/*', 'referentiel/**/*.json', 'traduction/*.json', 'echanges/entrants/veille-2026-12-2[56]*/*.json')
            for f in glob.glob(motif, recursive=True)
            if f.endswith(('.html', '.json', '.js', '.csv'))
            and not f.endswith(('CONTROLE.json', 'corrections.json')) and '26-l/' not in f]
compte = [0] * len(R)
for f in sorted(set(fichiers)):
    t = t0 = open(f, encoding='utf-8', newline='').read()
    for i, (a, b) in enumerate(R):
        for e in (lambda s: s, lambda s: html.escape(s, quote=True), lambda s: html.escape(s, quote=False)):
            n = t.count(e(a))
            if n:
                compte[i] += n; t = t.replace(e(a), e(b))
    if t != t0:
        open(f, 'w', encoding='utf-8', newline='').write(t); print(f)
print('remplacements', compte)

# Historique des estimations du 21/12 : remettre le « pourquoi » publié (origin/main).
P = 'referentiel/scenarios-top100.json'
data = json.load(open(P, encoding='utf-8'))
ancien = json.loads(subprocess.check_output(['git', 'show', 'origin/main:' + P]))
O = {e['id']: e for e in ancien['entries']}
change = []
for e in data['entries']:
    if e['id'] in ('SC-034', 'SC-043', 'SC-078'):
        for h, o in zip(e['observatory_estimate']['history'], O[e['id']]['observatory_estimate']['history']):
            assert h['date'] == o['date'] and h['event_by_horizon'] == o['event_by_horizon']
            for k in ('why', 'why_en'):
                if h[k] != o[k]:
                    h[k] = o[k]; change.append(e['id'] + ' ' + k)
txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
if change:
    open(P, 'w', encoding='utf-8', newline='').write(txt)
open('dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(
    open(P, encoding='utf-8').read().replace('\n', '\r\n'))
print('historique', change)

h = hashlib.sha256(open('dist/data/scenarios.json', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()
E = 'dist/data/evaluations.json'
t = open(E, encoding='utf-8', newline='').read()
open(E, 'w', encoding='utf-8', newline='').write(re.sub(r'("canonical_sha256"\s*:\s*")[0-9a-f]{64}', r'\g<1>' + h, t))
