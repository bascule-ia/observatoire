"""21/12/2026 : capture Reddit du tableau de résultats de Claude Opus 5.6 et Sonnet 5.6, partagée par Clément. Vérifiée en source
primaire : le tableau est celui de la fiche système d'Anthropic (Table 8.1.A), chiffres identiques ; l'annonce du même jour donne prix,
disponibilité et garde-fous. Contrebalancé par ce que la fiche dit elle-même : Opus 5.6 recule sur GDPval-AA (travail de bureau, mesuré
par Artificial Analysis), Gemini 4 Neon mène AutomationBench, scores des autres modèles « tels que déclarés », banc STEM interne, plans de
circuits simulés et non fabriqués. Passages contrôlés mot pour mot (texte extrait, espaces normalisés), empreintes dans CONTROLE.json.
Réutilise la mécanique de veille-2026-12-13-aeci-300 (verser) et de veille-2026-12-12-gout-recherche (relier, completer_pages). Idempotent.
Aucune probabilité, aucun rang ni verdict modifié.
Usage, depuis la racine : python3 -I echanges/entrants/veille-2026-12-21-opus-5-6/integrer_opus_5_6.py --dossier <textes> [--ecrire]
  <textes> : anthropic.txt (annonce), systemcard.txt (fiche système PDF, pdftotext puis espaces normalisés).
Puis : python3 -I echanges/entrants/veille-2026-12-21-opus-5-6/pages_en.py
"""
import argparse, importlib.util, os

ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('v', ICI + '/../veille-2026-12-13-aeci-300/integrer_aeci_300.py')
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
g = v.g

DATE = '2026-12-21'
UA = 'https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6'
US = 'https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card'

DOCS = [
    dict(fichier='anthropic.txt', url=UA, titre='Introducing Claude Opus 5.6 and Claude Sonnet 5.6', auteurs='Anthropic', institutions='Anthropic',
         date_publication='2026-12-21', type="annonce de modèles d'un laboratoire d'IA (résultats du laboratoire)", langue='anglais',
         perimetre_geographique='mondial',
         methodologie=("Annonce produit avec tableau de résultats (évaluations du laboratoire et d'Artificial Analysis), courbes score/coût, "
                       "essais du laboratoire et retours de clients ayant testé les modèles avant leur sortie."),
         conclusions=("[annoncé] Opus 5.6 et Sonnet 5.6, au même prix que leurs prédécesseurs ; Sonnet 5.6 devient le modèle par défaut de l'offre "
                      "gratuite. [mesuré, Artificial Analysis] Opus 5.6 en tête de l'Intelligence Index v5.1 (65) ; à effort « High », il égale le "
                      "meilleur score de GPT-6.3 Astra (61) pour environ un tiers du coût. [essais du laboratoire] Un plan de circuit imprimé servant "
                      "aussi de moteur passe tous les contrôles 3 fois sur 5 (jamais avec Opus 5.5). Garde-fous qui redirigent des demandes sensibles "
                      "(biologie, cybersécurité, cryptographie, préentraînement de modèles) vers un modèle plus ancien."),
         limites=("Annonce du fournisseur ; plans de circuits simulés et non fabriqués ; retours de clients choisis par le laboratoire ; "
                  "coûts d'Opus 5.6 et Sonnet 5.6 estimés par le laboratoire à partir des comptes de jetons d'Artificial Analysis."),
         acteurs='ACT-LAB-ANTHROPIC', statut='acquis (page entière lue)',
         quanti=[dict(grandeur="Score d'Opus 5.6 à l'Intelligence Index v5.1 d'Artificial Analysis, effort maximal (GPT-6.3 Astra : 61 ; Opus 5.5 : 55)",
                      valeur='65', unite='points', territoire='mondial', periode='décembre 2026', nature='mesuré (classement indépendant, cité par le laboratoire)',
                      passage='Opus 5.6 tops the chart at Max effort (65), and at High effort it matches GPT-6.3 Astra’s best score (61) for about one-third of the cost')],
         passages=['Both models are priced the same as their predecessors',
                   'We’ve made it the new default model on our Free plan',
                   'Opus 5.6’s board passed all of our checks in three of five attempts',
                   'The boards are simulated and were not built in reality',
                   'in most cases, the safeguards will redirect certain requests to an earlier model',
                   'We would rather start too strict'],
         scenarios=[('SC-007', 'renforce', "Même prix que la génération précédente, et le score de pointe de GPT-6.3 Astra atteint pour environ un tiers du coût ; "
                                           "un modèle proche d'Opus 5.5 devient gratuit par défaut."),
                    ('SC-126', 'documente', "Le laboratoire dit retarder la sortie pour renforcer ses garde-fous, qui redirigent des demandes sensibles vers un modèle plus ancien, "
                                            "en acceptant de bloquer des usages légitimes."),
                    ('SC-139', 'renforce', "Le modèle choisit les composants, conçoit le circuit et dessine la carte d'un moteur, puis s'adapte à un cahier des charges modifié (en simulation).")]),
    dict(fichier='systemcard.txt', url=US, titre='System Card: Claude Opus 5.6 and Sonnet 5.6', auteurs='Anthropic', institutions='Anthropic',
         date_publication='2026-12-21', type="fiche système d'un laboratoire d'IA (évaluations de capacités et de risques, non relue par des pairs)",
         langue='anglais', perimetre_geographique='mondial',
         methodologie=("Évaluations de capacités (Table 8.1.A : 20 évaluations, modèles Claude et concurrents), évaluations de risques au titre de la "
                       "politique de mise à l'échelle responsable (RSP) et du cadre de conformité (FCF), tests de contournement par des testeurs externes."),
         conclusions=("[mesuré par le laboratoire] Opus 5.6 égale ou dépasse Claude Fable 5.2 sur de nombreuses évaluations ; Sonnet 5.6 est proche "
                      "d'Opus 5.5. Sur 97 problèmes de recherche inédits représentant chacun environ un mois de travail, Opus 5.6 obtient 76,6 % contre "
                      "38,9 % pour Opus 5.5 ; conception assistée (BenchCAD 2.1) 91,4 contre 65,3. [jugement du laboratoire] Opus 5.6 franchit le seuil "
                      "CB-2 (pourrait remplacer l'expertise rare nécessaire à de nouvelles armes chimiques ou biologiques, sans garde-fous) ; sortie "
                      "retardée pour renforcer les garde-fous ; risque jugé faible, avec une forte incertitude. Le seuil « R&D automatisée dans des "
                      "domaines clés » est franchi (modèle interne plus puissant), mais par aucun des deux modèles publiés pris isolément."),
         limites=("Évaluations du laboratoire, sauf celles d'Artificial Analysis ; scores des autres développeurs « tels que déclarés », protocoles "
                  "pouvant différer ; banc de recherche interne et non publié ; avec le filtre de cryptanalyse actif, le score d'Opus 5.6 tombe à 65,2 % ; "
                  "sur GDPval-AA (travail de bureau, mesuré par Artificial Analysis), Opus 5.6 (1766) passe derrière Opus 5.5 (1866) ; Gemini 4 Neon "
                  "mène AutomationBench (71 contre 63) ; des testeurs externes ont contourné les garde-fous en découpant une tâche en demandes anodines."),
         acteurs='ACT-LAB-ANTHROPIC | ACT-LAB-OPENAI | ACT-LAB-GDM', statut='acquis (fiche lue : résumé, sections 2.1, 8.1, 8.9, 8.14.3)',
         quanti=[dict(grandeur="Score d'Opus 5.6 sur 97 problèmes de recherche inédits (environ un mois de travail chacun), contre 38,9 % pour Opus 5.5",
                      valeur='76,6', unite='%', territoire='mondial', periode='décembre 2026', nature='mesuré (banc interne du laboratoire)',
                      passage='Opus 5.6 scored 76.6% on this evaluation, compared with 38.9% for Opus 5.5 and 44.4% for Fable 5.2'),
                 dict(grandeur="Elo d'Opus 5.6 sur GDPval-AA v2.1 (220 tâches de 44 métiers, Artificial Analysis), derrière Opus 5.5 (1866)",
                      valeur='1766', unite='Elo', territoire='mondial', periode='décembre 2026', nature='mesuré (évaluateur indépendant)',
                      passage='At Max effort, Opus 5.6 scored an Elo of 1766, behind Opus 5.5 (1866)')],
         passages=['Opus 5.6 matched or exceeded Claude Fable 5.2 on many evaluations, and Sonnet 5.6 is similar to Opus 5.5 in overall capability',
                   'Each problem is meant to represent about a month of collaborative research',
                   'With that classifier enabled, Opus 5.6’s score fell to 65.2%',
                   'we have determined that Opus 5.6 crosses the threshold for novel chemical and biological weapons production in our RSP',
                   'This was a judgment call',
                   'we held its safeguards to a higher bar for coverage and delayed the model’s release until the safeguards met this bar',
                   'we assess the risk of catastrophic harm from novel CB weapons as low, though with high uncertainty',
                   'we have crossed the “Automated R&D in key domains” threshold in our RSP',
                   'we assess that neither Opus 5.6 nor Sonnet 5.6 meets this threshold individually',
                   'they were able to circumvent the safeguards in a number of cases, often by splitting a harmful task into seemingly benign requests across separate conversations',
                   'Scores for other developers’ models are as reported by the developer or the benchmark’s operator (unless otherwise marked), and evaluation setups may differ',
                   'GDPval-AA v2.1 1766 1801 1866 1838 1833',
                   'AutomationBench 1.5 63 50 27 35 45 45 – 71 52'],
         scenarios=[('SC-001', 'renforce', "Trois mois après Opus 5.5, le score double sur des problèmes de recherche d'environ un mois chacun (76,6 % contre 38,9 %) ; "
                                           "nuancé par le recul sur le travail de bureau mesuré par Artificial Analysis."),
                    ('SC-005', 'renforce', "Le laboratoire déclare franchi son seuil « R&D automatisée dans des domaines clés », avec un modèle interne ; "
                                           "aucun des deux modèles publiés ne l'atteint seul."),
                    ('SC-126', 'renforce', "Le laboratoire juge franchi le seuil des nouvelles armes chimiques et biologiques, retarde la sortie pour renforcer "
                                           "les garde-fous, et des testeurs externes les contournent encore dans certains cas."),
                    ('SC-007', 'nuance', "Le classement de prix et de scores mêle évaluations du laboratoire et scores « tels que déclarés » par les concurrents ; "
                                         "sur le travail de bureau (GDPval-AA), Opus 5.6 recule face à Opus 5.5."),
                    ('SC-139', 'renforce', "Conception assistée par ordinateur (BenchCAD 2.1) : 91,4 contre 65,3 pour Opus 5.5.")]),
]

SA = "Anthropic, Introducing Claude Opus 5.6 and Claude Sonnet 5.6 (21/12/2026)"
SS = "Anthropic, fiche système de Claude Opus 5.6 et Sonnet 5.6 (21/12/2026)"
S1 = ("2026-12-21 · Mesuré par le laboratoire : sur 97 problèmes de recherche inédits représentant chacun environ un mois de travail, Opus 5.6 "
      "obtient 76,6 %, contre 38,9 % pour Opus 5.5 sorti trois mois plus tôt ; il prend la tête de l'Intelligence Index v5.1 d'Artificial "
      "Analysis (65, contre 61 pour GPT-6.3 Astra). — " + SS)
S5 = ("2026-12-21 · Anthropic déclare franchi le seuil « R&D automatisée dans des domaines clés » de sa politique de sécurité, avec un modèle "
      "interne plus puissant que ceux publiés ; ni Opus 5.6 ni Sonnet 5.6 ne l'atteignent seuls. — " + SS)
S7 = ("2026-12-21 · Opus 5.6 et Sonnet 5.6 sortent au même prix que leurs prédécesseurs ; à effort « High », Opus 5.6 égale le meilleur score de "
      "GPT-6.3 Astra (61) pour environ un tiers du coût ; Sonnet 5.6, proche d'Opus 5.5 selon le laboratoire, devient le modèle par défaut de "
      "l'offre gratuite. — " + SA)
S126 = ("2026-12-21 · Jugement d'Anthropic : sans garde-fous, Opus 5.6 pourrait remplacer l'expertise rare nécessaire pour concevoir de "
        "nouvelles armes chimiques ou biologiques (seuil CB-2 franchi, « une question de jugement ») ; sortie retardée le temps de renforcer "
        "les garde-fous ; risque jugé faible, avec une forte incertitude. — " + SS)
S139 = ("2026-12-21 · Opus 5.6 choisit les composants, conçoit le circuit et dessine la carte d'un circuit imprimé servant aussi de moteur, "
        "puis l'adapte à un cahier des charges modifié : tous les contrôles passés 3 fois sur 5 (jamais avec Opus 5.5) ; en conception assistée "
        "(BenchCAD 2.1), 91,4 contre 65,3. — " + SA + " et fiche système")
CB = ("2026-12-21 · Limites données par la fiche système : sur GDPval-AA (220 tâches de bureau de 44 métiers, mesuré par Artificial Analysis), "
      "Opus 5.6 (1766) passe derrière Opus 5.5 (1866) ; Gemini 4 Neon mène AutomationBench (71 contre 63) ; les scores des autres développeurs "
      "sont « tels que déclarés », avec des protocoles qui peuvent différer ; le banc de recherche est interne, et le score tombe à 65,2 % avec "
      "le filtre de cryptanalyse actif. — " + SS)
C126 = ("2026-12-21 · Des testeurs externes n'ont trouvé aucun contournement universel, mais ont contourné les garde-fous dans un certain "
        "nombre de cas, souvent en découpant une tâche dangereuse en demandes anodines réparties sur plusieurs conversations ; le laboratoire "
        "préfère des garde-fous trop stricts au départ, quitte à bloquer des usages légitimes. — " + SS)
C139 = ("2026-12-21 · Les plans de circuits d'Anthropic sont simulés et n'ont pas été fabriqués ; essais menés et choisis par le laboratoire. — " + SA)

src = lambda u, a, t, d, n: {'url': u, 'author': a, 'title': t, 'date': d, 'reading': 'primaire', 'consulted': DATE, 'note': n}
RA = src(UA, 'Anthropic', 'Introducing Claude Opus 5.6 and Claude Sonnet 5.6', '2026-12-21', 'Lu en entier. Annonce du fournisseur.')
RS = src(US, 'Anthropic', 'System Card: Claude Opus 5.6 and Sonnet 5.6', '2026-12-21',
         'Lu : résumé, seuils de risque, tableau 8.1.A, sections 8.9 et 8.14.3. Évaluations du laboratoire.')

AJOUTS = {
    'SC-001': {'signals': [S1], 'counterevidence': [CB], 'sources': [RS]},
    'SC-005': {'signals': [S5], 'counterevidence': [CB], 'sources': [RS]},
    'SC-007': {'signals': [S7], 'counterevidence': [CB], 'sources': [RA, RS]},
    'SC-126': {'signals': [S126], 'counterevidence': [C126], 'sources': [RS, RA]},
    'SC-139': {'signals': [S139], 'counterevidence': [C139], 'sources': [RA, RS]},
}
v.DATE = g.DATE = DATE
v.DOCS = DOCS
g.DATE_LONG = ('21 décembre 2026', '21 December 2026')
g.FAM = 'CAPACITES-IA-2026-12-21-OPUS-5-6'
g.PAR = "Claude (Anthropic), capture partagée par Clément le 21/12/2026, sources primaires vérifiées, par PR"
g.AJOUTS = AJOUTS
g.QUOI = 'signals, counterevidence, secondary_sources (capture du 21/12 vérifiée en source primaire)'
g.RESUME = ("SC-001, SC-005, SC-007, SC-126, SC-139 : sortie de Claude Opus 5.6 et Sonnet 5.6 (tableau de la fiche système, Intelligence Index 65, "
            "seuils CB-2 et « R&D automatisée » jugés franchis, conception de circuits) avec les reculs que la fiche donne elle-même. "
            "Aucune probabilité changée.")
g.OBJET = "Capture du 21/12 vérifiée en source primaire : annonce et fiche système de Claude Opus 5.6 et Sonnet 5.6 (Anthropic)."

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dossier', required=True); ap.add_argument('--ecrire', action='store_true'); a = ap.parse_args()
    racine = os.path.abspath(ICI + '/../../..') + '/'
    v.ICI = ICI
    v.verser(a.dossier, racine, a.ecrire)
    g.relier(a, racine)
    if a.ecrire:
        g.completer_pages(racine)
