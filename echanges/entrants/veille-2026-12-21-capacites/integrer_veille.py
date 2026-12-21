"""21/12/2026 : veille hebdomadaire « trajectoires de capacités de l'IA » (tâche du lundi). Deux publications de la semaine retenues :
OpenAI, « Staying in the loop » (18/12, décisions de recherche prises par les agents) et Epoch AI, « Faulty benchmarking could understate
frontier AI progress » (14/12, effet de la qualité des évaluations sur l'indice ECI). Sources primaires lues en entier, passages contrôlés
mot pour mot, empreintes dans CONTROLE.json. Réutilise veille-2026-12-13-aeci-300 (verser) et veille-2026-12-12-gout-recherche (relier,
completer_pages). Idempotent. Aucune probabilité, aucun rang ni verdict modifié (assertion).
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-21-capacites/integrer_veille.py --dossier <textes> [--ecrire]
  <textes> : openai.txt, epoch.txt (texte extrait des pages).
Puis : python3 -I echanges/entrants/veille-2026-12-21-capacites/pages_en.py
"""
import argparse, importlib.util, os

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('v', ICI + '/../veille-2026-12-13-aeci-300/integrer_aeci_300.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
g = v.g

DATE = '2026-12-21'
UO = 'https://openai.com/index/human-oversight-of-ai-research'
UE = 'https://epoch.ai/data-insights/naive-eci-frontier'

DOCS = [
    dict(fichier='openai.txt', url=UO, titre='Staying in the loop: Measuring human oversight of agent-mediated AI research', auteurs='OpenAI',
         institutions='OpenAI', date_publication='2026-12-18', type="étude d'un laboratoire d'IA sur ses propres données (non relue par des pairs)",
         langue='anglais', perimetre_geographique='mondial (OpenAI)',
         methodologie=("Classifieur appliqué à 150 000 fenêtres de contexte internes (1er avril - 30 novembre 2026) pour repérer les décisions "
                       "de conception de recherche prises par Codex, classées en 5 niveaux ; questionnaire à 94 chercheurs (540 questions) sur "
                       "ce que leur agent a fait ; quiz à 201 chercheurs sur les systèmes internes ; 10 entretiens avec des décideurs."),
         conclusions=("[mesuré par le laboratoire] Décisions de conception de recherche prises par Codex multipliées par 16 d'avril à novembre "
                      "(trafic multiplié par 8) ; 20 % des conversations des chercheurs en contiennent au moins une ; peu d'exemples encore au "
                      "niveau le plus élevé (choix des directions de recherche). Codex signale un peu moins de la moitié de ses décisions ; sur "
                      "les décisions jugées les plus importantes, les chercheurs retrouvent ce qu'a fait l'agent 51 % du temps (33 % au hasard)."),
         limites=("Données internes du laboratoire ; questionnaire posé après coup, qui peut sous-estimer ce que les chercheurs savaient sur le "
                  "moment ; la plupart des décisions des agents changent peu les résultats ; les résultats importants sont revus par ailleurs."),
         acteurs='ACT-LAB-OPENAI', statut='acquis (page entière lue)',
         quanti=[dict(grandeur="Décisions de conception de recherche prises par Codex chez OpenAI (hors traitements en masse), avril → novembre 2026",
                      valeur='16 (trafic : 8)', unite='fois', territoire='mondial (OpenAI)', periode='avril - novembre 2026',
                      nature='mesuré (données du laboratoire)',
                      passage='the number of research design decisions Codex made increased 16× from April to November, compared with an 8× increase in traffic'),
                 dict(grandeur="Part des décisions jugées les plus importantes dont le chercheur retrouve ce qu'a fait son agent (hasard : 33 %)",
                      valeur='51', unite='%', territoire='mondial (OpenAI)', periode='2026', nature='mesuré (questionnaire du laboratoire)',
                      passage='For decisions personally rated most important to get right, researchers correctly selected what their agent had done 51 percent of the time')],
         passages=['have yet to see many examples of the highest-level judgments',
                   'Codex disclosed just under half of the decisions it made in its final answer',
                   'Most of the decisions agents make are unlikely to change the core findings of a study',
                   'our survey asked researchers about their agents\' work after the fact'],
         scenarios=[('SC-005', 'documente', "L'IA prend déjà 16 fois plus de décisions de conception dans la recherche d'OpenAI qu'en avril, mais presque pas encore celles qui fixent les directions de recherche.")]),
    dict(fichier='epoch.txt', url=UE, titre='Faulty benchmarking could understate frontier AI progress', auteurs='Emilia Álvarez | Alexander Barry',
         institutions='Epoch AI', date_publication='2026-12-14', type="analyse d'un institut de recherche indépendant (données ouvertes)",
         langue='anglais', perimetre_geographique='mondial',
         methodologie=("Comparaison de l'indice de capacités ECI publié (58 évaluations, 267 modèles) avec un indice « naïf » (77 évaluations, "
                       "274 modèles) qui ajoute 19 évaluations jugées défectueuses ou mal documentées et retire les plafonds de score ; même "
                       "modèle bayésien, mêmes ancrages."),
         conclusions=("[mesuré] Le meilleur modèle (Fable 5.2) obtient 168 sur l'indice naïf contre 172 sur l'indice publié : 4 points, environ "
                      "trois mois de progrès, assez selon les auteurs pour changer le jugement sur une accélération de la R&D en IA ; les deux "
                      "indices concordent jusqu'à GPT-5, puis l'écart grandit ; trois quarts de l'écart viennent des plafonds."),
         limites=("Test d'un indice construit sans soin, pas une nouvelle mesure de référence ; ajustement difficile (divergences dans environ "
                  "un tiers des tirages), résultat d'un seul tirage ; données arrêtées au 7/12/2026, sans GPT-6.3 Astra."),
         acteurs='', statut='acquis (page entière lue)',
         quanti=[dict(grandeur="Score du meilleur modèle (Fable 5.2) sur un indice ECI « naïf » sans tri des évaluations (indice publié : 172)",
                      valeur='168', unite='points ECI', territoire='mondial', periode='décembre 2026', nature='mesuré (institut indépendant)',
                      passage='Fable 5.2, the most capable model at the time, scored 168 on the naïve ECI, compared with 172 on the true ECI')],
         passages=['A 4-point gap is three months of progress, enough to affect assessments of whether AI R&D is accelerating',
                   'About three-quarters of this gap comes from the ceilings',
                   'In about a third of the random seeds we tried, the fit reported divergences'],
         scenarios=[('SC-005', 'nuance', "La mesure de l'accélération dépend de la qualité des évaluations : un indice mal construit décale le meilleur modèle d'environ trois mois de progrès.")]),
]

SO = "OpenAI, Staying in the loop (18/12/2026)"
SE = "Epoch AI, Álvarez et Barry, Faulty benchmarking could understate frontier AI progress (14/12/2026)"
S5 = ("2026-12-21 · Mesuré par le laboratoire : chez OpenAI, les décisions de conception de recherche prises par Codex ont été multipliées "
      "par 16 d'avril à novembre 2026 (trafic multiplié par 8) ; 20 % des conversations des chercheurs en contiennent au moins une, mais "
      "presque aucune ne fixe encore la direction de la recherche. Codex ne signale qu'un peu moins de la moitié de ses décisions ; sur les plus "
      "importantes, les chercheurs retrouvent ce qu'a fait l'agent 51 % du temps (33 % au hasard). — " + SO)
C5O = ("2026-12-21 · Limites données par OpenAI : données internes ; questionnaire posé après coup ; la plupart des décisions des agents "
       "changent peu les résultats, et les résultats importants sont revus par ailleurs. — " + SO)
C5E = ("2026-12-21 · Limite de mesure : un indice de capacités construit sans trier la qualité des évaluations place le meilleur modèle à 168 "
       "au lieu de 172, soit environ trois mois de progrès, assez selon les auteurs pour changer le jugement sur une accélération de la R&D en "
       "IA ; trois quarts de l'écart viennent des plafonds de score. — " + SE)

src = lambda u, a, t, d, n: {'url': u, 'author': a, 'title': t, 'date': d, 'reading': 'primaire', 'consulted': DATE, 'note': n}
RO = src(UO, 'OpenAI', 'Staying in the loop: Measuring human oversight of agent-mediated AI research', '2026-12-18', 'Lu en entier. Données du laboratoire sur lui-même.')
RE = src(UE, 'Emilia Álvarez, Alexander Barry (Epoch AI)', 'Faulty benchmarking could understate frontier AI progress', '2026-12-14', 'Lu en entier.')

AJOUTS = {'SC-005': {'signals': [S5], 'counterevidence': [C5O, C5E], 'sources': [RO, RE]}}
v.DATE = g.DATE = DATE
v.DOCS = DOCS
g.DATE_LONG = ('21 décembre 2026', '21 December 2026')
g.FAM = 'CAPACITES-IA-2026-12-21'
g.PAR = "Claude (Anthropic), veille hebdomadaire du lundi demandée par Clément, sources primaires vérifiées, par PR"
g.AJOUTS = AJOUTS
g.QUOI = 'signals, counterevidence, secondary_sources (veille capacités IA du 21/12)'
g.RESUME = ("SC-005 : décisions de recherche prises par les agents chez OpenAI (×16 d'avril à novembre, presque aucune au niveau des directions "
            "de recherche) et effet de la qualité des évaluations sur l'indice ECI d'Epoch AI (environ trois mois de progrès). Aucune probabilité changée.")
g.OBJET = ("Veille du 21/12 : OpenAI (supervision humaine de la recherche menée par agents) et Epoch AI (indice ECI « naïf »), sources primaires.")

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dossier', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(ICI + '/../../..') + '/'
    v.ICI = ICI
    v.verser(a.dossier, racine, a.ecrire)
    g.relier(a, racine)
    if a.ecrire:
        g.completer_pages(racine)
