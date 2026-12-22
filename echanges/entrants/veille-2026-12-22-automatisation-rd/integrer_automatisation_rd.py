"""22/12/2026 : capture Reddit de l'« Anthropic R&D Automation Index » (part du travail de R&D en IA à chaque niveau d'automatisation,
51 % au niveau AL4 ou plus fin novembre), partagée par Clément. Vérifiée en source primaire : Anthropic, « How AI is changing AI research »
(21/12/2026). Mise à jour de la mesure de 26 % en août déjà versée (DOC-VEI-0435). Contrebalancée par les limites que le laboratoire donne
lui-même : données non calibrées, notées par Claude, aucun domaine entièrement automatisé, entonnoir (dépense ×100, travail achevé ×9).
Passages contrôlés mot pour mot, empreinte dans CONTROLE.json.
Réutilise la mécanique de veille-2026-12-13-aeci-300 (verser) et de veille-2026-12-12-gout-recherche (relier, completer_pages). Idempotent.
Aucune probabilité, aucun rang ni verdict modifié.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-22-automatisation-rd/integrer_automatisation_rd.py --dossier <textes> [--ecrire]
  <textes> : rd.txt (texte extrait de la page, espaces normalisés).
Puis : python3 -I echanges/entrants/veille-2026-12-22-automatisation-rd/pages_en.py
"""
import argparse, importlib.util, os

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('v', ICI + '/../veille-2026-12-13-aeci-300/integrer_aeci_300.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
g = v.g

DATE = '2026-12-22'
UR = 'https://www.anthropic.com/research/ai-changing-ai-research'

DOCS = [
    dict(fichier='rd.txt', url=UR, titre='How AI is changing AI research', auteurs='Anthropic', institutions='Anthropic', date_publication='2026-12-21',
         type="rapport d'un laboratoire d'IA sur ses propres données (non relu par des pairs)", langue='anglais', perimetre_geographique='mondial (Anthropic)',
         methodologie=("Indice d'automatisation de la R&D d'Anthropic : 542 lignes de travail notées sur six niveaux définis par Epoch AI (AL0 aucune IA "
                       "à AL5 entièrement automatisé), à partir des traces de travail internes ; jeu élargi d'environ 200 salariés tirés chaque semaine "
                       "(5 597 lignes de travail, janvier à octobre 2026) ; notation faite par des agents Claude ; dépenses d'agents au prix public de l'API."),
         conclusions=("[mesuré par le laboratoire] Fin novembre 2026, environ la moitié (51 %) du travail de R&D en IA est au niveau AL4 ou plus "
                      "(l'IA mène la tâche, l'humain dirige et valide), contre moins de 1 % en février et 26 % en août ; aucun domaine n'est entièrement "
                      "automatisé. En octobre, 75 % des tâches d'analyse et de construction sont à AL4 ou plus, contre 14 % des décisions. La dépense "
                      "d'agents du chercheur médian est multipliée par 100 depuis janvier, le travail achevé par personne par environ 9. Le temps consacré "
                      "à la réduction des risques a presque triplé ; le prochain grand préentraînement est retardé."),
         limites=("Chiffres non calibrés, à prendre comme approximatifs ; notation faite par Claude ; données du laboratoire sur lui-même, sans "
                  "vérification extérieure ; certains canaux privés et groupes de recherche restreints manquent ; pondération par le temps humain, "
                  "pas par la contribution aux progrès ; le volume d'activité ne prouve pas un progrès plus rapide."),
         acteurs='ACT-LAB-ANTHROPIC', statut='acquis (page entière lue)',
         quanti=[dict(grandeur="Part du travail de R&D en IA d'Anthropic au niveau d'automatisation AL4 ou plus (l'IA mène, l'humain dirige) ; août : 26 % ; février : moins de 1 %",
                      valeur='environ 50 (51 sur le graphique)', unite='%', territoire='mondial (Anthropic)', periode='fin novembre 2026',
                      nature='mesuré (données du laboratoire, non calibrées)',
                      passage='By late November, the share of AI R&D work at AL4 had risen to about half, up from under 1% in February and 26% in August'),
                 dict(grandeur="Croissance de janvier à octobre 2026 : dépense d'agents du chercheur médian, lignes de code par contributeur, travail achevé par personne",
                      valeur='×100 / ×30 / ×9', unite='multiplicateur', territoire='mondial (Anthropic)', periode='janvier-octobre 2026',
                      nature='mesuré (données du laboratoire)',
                      passage='From January to October, the median researcher’s spend grew about 100 times, whereas lines of code per contributor grew about 30 times on average, and completed work per person grew about nine times'),
                 dict(grandeur="Part des tâches d'analyse et de construction à AL4 ou plus, contre les tâches de décision (choisir sur quoi travailler)",
                      valeur='75 contre 14', unite='%', territoire='mondial (Anthropic)', periode='octobre 2026', nature='mesuré (données du laboratoire)',
                      passage='in October, about 75% of analysis and building tasks—like writing code or interpreting experiments—were conducted at AL4 or above, compared with only 14% of deciding tasks, like choosing what to work on next')],
         passages=['No workstream has yet reached AL5',
                   'We haven’t yet calibrated the numbers in this analysis, and our estimates should be treated as approximate',
                   'We rely on Claude agents and classifiers to carry out the data collection and rating',
                   'the core insights behind the vast majority of our research advances still come from humans',
                   'Humans still decide whether most agent work is used in production',
                   'This includes delaying our next major pretraining run',
                   'Total staff time on risk mitigation, including new hires, nearly tripled from January to October, mostly in security, safeguards, and agent monitoring, while time on model development grew 37%',
                   'a speed limit on recursive self-improvement',
                   'Fuzzy work is far less automated. In October, 78% of the most clearly defined work was at AL4 or above, but only 14% of the fuzziest',
                   'Almost all merged changes are now authored by these agents',
                   'There’s no single metric that can show how close AI is to being able to build its own successor',
                   'Voluntary steps like these aren’t enough on their own'],
         scenarios=[('SC-005', 'renforce', "La moitié de la R&D en IA du laboratoire est désormais menée par l'IA sous direction humaine (51 % fin novembre, 26 % en août) ; "
                                           "aucun domaine entièrement automatisé, et le travail achevé croît bien moins vite que l'usage des agents."),
                    ('SC-008', 'renforce', "Les chercheurs deviennent des gestionnaires d'agents : 75 % des tâches d'analyse et de construction menées par l'IA, "
                                           "mais 14 % seulement des décisions."),
                    ('SC-126', 'nuance', "Le laboratoire dit ralentir lui-même : préentraînement retardé, temps consacré aux risques presque triplé, et appel à "
                                         "une régulation comprenant une limite de vitesse à l'auto-amélioration.")]),
]

SR = "Anthropic, How AI is changing AI research (21/12/2026)"
S5 = ("2026-12-22 · Mesuré par le laboratoire : fin novembre 2026, environ la moitié (51 %) du travail de R&D en IA d'Anthropic est au niveau "
      "d'automatisation AL4 ou plus (l'IA mène la tâche de bout en bout, l'humain dirige, corrige et valide), contre 26 % en août et moins de 1 % "
      "en février. Aucun domaine n'est entièrement automatisé (AL5). — " + SR)
C5 = ("2026-12-22 · Limites données par Anthropic : chiffres non calibrés et approximatifs, notés par Claude ; entre janvier et octobre, la "
      "dépense d'agents du chercheur médian est multipliée par 100, mais le travail achevé par personne par environ 9 seulement ; les idées "
      "à l'origine de la grande majorité des avancées viennent encore d'humains. — " + SR)
S8 = ("2026-12-22 · Les chercheurs d'Anthropic deviennent des gestionnaires d'agents : en octobre, 75 % des tâches d'analyse et de construction "
      "(écrire du code, interpréter une expérience) sont menées par l'IA, contre 14 % des décisions (choisir sur quoi travailler) ; presque tout "
      "le code intégré est désormais écrit par des agents internes. — " + SR)
C8 = ("2026-12-22 · Les humains décident encore si la plupart du travail des agents passe en production, et le travail aux objectifs flous reste "
      "peu automatisé (14 % à AL4 ou plus, contre 78 % pour le travail le mieux défini). — " + SR)
S126 = ("2026-12-22 · Anthropic dit ralentir lui-même : prochain grand préentraînement retardé pour renforcer la sécurité des poids et "
        "l'alignement, temps consacré à la réduction des risques presque triplé de janvier à octobre (contre +37 % pour le développement des "
        "modèles), et soutien à une régulation comprenant une limite de vitesse à l'auto-amélioration récursive. — " + SR)
C126 = ("2026-12-22 · Mesures volontaires d'un seul laboratoire, décrites par lui-même ; il juge lui-même ces mesures insuffisantes sans "
        "régulation, et aucun indicateur unique ne dit à quelle distance l'IA est de construire son successeur. — " + SR)

RR = {'url': UR, 'author': 'Anthropic', 'title': 'How AI is changing AI research', 'date': '2026-12-21', 'reading': 'primaire', 'consulted': DATE,
      'note': 'Lu en entier. Données du laboratoire sur lui-même, non calibrées.'}
AJOUTS = {
    'SC-005': {'signals': [S5], 'counterevidence': [C5], 'sources': [RR]},
    'SC-008': {'signals': [S8], 'counterevidence': [C8], 'sources': [RR]},
    'SC-126': {'signals': [S126], 'counterevidence': [C126], 'sources': [RR]},
}
v.DATE = g.DATE = DATE
v.DOCS = DOCS
g.DATE_LONG = ('22 décembre 2026', '22 December 2026')
g.FAM = 'CAPACITES-IA-2026-12-22'
g.PAR = "Claude (Anthropic), capture partagée par Clément le 22/12/2026, source primaire vérifiée, lot de veille du jour"
g.AJOUTS = AJOUTS
g.QUOI = 'signals, counterevidence, secondary_sources (indice d\'automatisation de la R&D d\'Anthropic, vérifié en source primaire)'
g.RESUME = ("SC-005, SC-008, SC-126 : indice d'automatisation de la R&D d'Anthropic (51 % du travail à AL4 ou plus fin novembre, 26 % en août), "
            "chercheurs gestionnaires d'agents, ralentissement volontaire ; limites données par le laboratoire. Aucune probabilité changée.")
g.OBJET = "Capture du 22/12 vérifiée en source primaire : Anthropic, How AI is changing AI research (21/12/2026)."

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dossier', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(ICI + '/../../..') + '/'
    v.ICI = ICI
    v.verser(a.dossier, racine, a.ecrire)
    g.relier(a, racine)
    if a.ecrire:
        g.completer_pages(racine)
