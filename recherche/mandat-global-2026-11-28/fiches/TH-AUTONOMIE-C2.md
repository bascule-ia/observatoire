# Supervision plus difficile : à mesure que les agents travaillent seuls plus longtemps, une part croissante de leur activité n’est revue par personne ; effets possibles sur l’emploi des débutants (renvoyés au dossier emploi).

_TH-AUTONOMIE-C2 — lecture déléguée du 28 novembre (autre modèle du même fournisseur ; non indépendante)_

| Rubrique | Contenu |
|---|---|
| Thématique | TH-AUTONOMIE |
| Événement(s) | EVT-AUT-A1 |
| Chemin | BR-AUT-A |
| Pourquoi ce choix | Si des agents tiennent des tâches de plusieurs heures, la supervision humaine, qui conditionne tous les autres garde-fous de la thématique, devient la variable décisive pour toutes les organisations qui les emploient. |
| Mécanisme | L’horizon des tâches réussies s’allonge ; les utilisateurs laissent les agents travailler plus longtemps sans contrôle et leur donnent des permissions proches des leurs ; la revue humaine se raréfie, et la surveillance automatique ne couvre pas tout. Un rapport d’évaluateur indépendant observe déjà ce glissement dans les entreprises d’IA au début de 2026. |
| Personnes touchées | Développeurs et métiers techniques d’abord, puis toutes les organisations qui emploient des agents ; indirectement, ceux qui subissent les erreurs non détectées. |
| Bénéficiaires | Organisations qui délèguent des travaux longs et gagnent du temps si les résultats sont fiables ; éditeurs d’agents ; fournisseurs d’outils de surveillance automatique. |
| Personnes pénalisées | Organisations qui découvrent tard des erreurs ou des actions hors périmètre ; salariés chargés d’une supervision non reconnue ; débutants si les tâches d’apprentissage sont déléguées (mécanisme renvoyé au dossier emploi, non mesuré ici). |
| Ampleur | non établie ; l’horizon à 80 % de réussite mesuré en avril 2026 est de 186 minutes (intervalle de 97 à 399 minutes), et 40 % des répondants d’une enquête d’un évaluateur disent accorder des permissions illimitées pour des projets à faible enjeu |
| Nature du chiffre | adoption |
| Comparaison | Fin 2025, le même évaluateur décrit un usage interne encore étroitement supervisé (petites modifications approuvées une à une) ; début 2026, des agents travaillent des dizaines de minutes à des heures sans contrôle. Une étude contrôlée de 2025 auprès de développeurs expérimentés observe au contraire un allongement de 19 % du temps de réalisation avec l’IA : la délégation n’implique pas un gain. |
| Formule et hypothèses | Calcul du dossier : log2(480 / 186) ≈ 1,37 doublement, soit environ 5,8 mois au rythme d’un doublement tous les 129 jours mesuré depuis 2023. Hypothèse : le rythme 2023-2026 se maintient ; extrapolation, pas prévision. Les tâches de l’évaluateur sont plus « propres » que le travail réel. |
| Part attribuable à l’IA | Sans objet pour l’événement (mesure de capacité) ; la difficulté de supervision résulte à la fois des capacités et des choix d’organisation (permissions, revue humaine). |
| Horizon de l’événement | Mesure publiée avant le 31 décembre 2028. |
| Début des effets | Déjà observé dans les entreprises d’IA en février-mars 2026 selon un évaluateur indépendant ; diffusion au-delà non mesurée. |
| Durée des effets | inconnue |
| Réversibilité | Réversible par décision d’organisation (exiger une validation humaine, restreindre les permissions), au prix des gains de temps ; aucune pièce ne mesure ce coût. |
| Limites | Les observations sur la supervision portent sur des entreprises d’IA américaines et sur l’évaluateur lui-même, pas sur des organisations françaises. L’enquête citée (40 %) n’a pas de champ décrit dans le passage lu. L’horizon mesuré a un intervalle très large ; l’extrapolation ne vaut pas prévision. |
| Ce qui reste inconnu | Mesures postérieures à avril 2026 ; pratiques de supervision en France ; coût des erreurs non détectées ; effet réel sur l’emploi des débutants. |

## Statut de chaque énoncé

- *constat* — En avril 2026, le meilleur système mesuré réussit à 80 % des tâches logicielles demandant environ 3 heures à un expert, avec une forte incertitude (de 1 h 37 à 6 h 39).
- *calcul* — Au rythme de doublement mesuré depuis 2023, le seuil de 8 heures serait franchi environ six mois après avril 2026.
- *hypothèse de Bascule* — Ce rythme se maintient jusqu’à fin 2028.
- *constat* — Selon un évaluateur indépendant, aucune entreprise d’IA connue n’imposait d’exigence stricte de supervision humaine des agents début 2026, et une large part de leur activité n’était revue par personne.
- *effet possible* — Les organisations françaises qui adoptent des agents pourraient reproduire ce relâchement de la supervision.

## Acteurs et leviers

| Acteur | Type | Levier | Contraintes |
|---|---|---|---|
| Évaluateurs indépendants (METR, Apollo Research) et indice de sûreté du Future of Life Institute (ACT-EVALUATEURS) | influence | Mesure publique de l’horizon des tâches et rapports sur les pratiques de supervision. | Dépendance à l’accès accordé par les laboratoires ; aucun pouvoir de blocage. |
| Anthropic PBC : conseil d'administration, direction et Responsible Scaling Policy (SOURCE INTÉRESSÉE ; Anthropic est l'éditeur du modèle qui mène cette recherche) (ACT-LAB-ANTHROPIC) | décision observée | Publication des modèles et règles internes d’usage des agents. | Concurrence ; source intéressée sur ses propres pratiques. |
| OpenAI : Fondation (contrôle), OpenAI Group PBC, comité de sûreté et de sécurité, Safety Advisory Group (ACT-LAB-OPENAI) | décision observée | Publication des modèles et usage interne des agents. | Concurrence entre laboratoires. |
| Entreprises et administrations françaises qui confient des actions à des agents (décisions décentralisées d'intégration, de permissions et de validation humaine) (ACT-DEPLOYEURS-FR) | décision observée | Exiger ou non une validation humaine, fixer les permissions des agents. | Aucune mesure publique des pratiques en France. |
| Personnes affectées sans siège : jeunes diplômés et alternants en informatique, consultants en intercontrat, indépendants, techniciens de support externalisés (y compris à l'étranger), utilisateurs finaux des services (ACT-PI-AFFECTES) | personnes concernées sans représentation | Aucun levier propre identifié. | Jeunes diplômés en informatique et indépendants sans représentation spécifique. |

## Passages (présence contrôlée par programme)

- « claude-mythos-preview-early,1044.780145,0.85205,2026-04-07,Anthropic » — epoch_bench_metr_time_horizons_external.csv, ligne 2 — présent : oui — Horizon à 50 % de 1 045 minutes pour le système mesuré en avril 2026 (même jeu de données que le fichier de l’évaluateur).
- « Not disclosed.,3304.261235,508.876789 » — epoch_bench_metr_time_horizons_external.csv, ligne 2 — présent : oui — Intervalle de l’horizon à 50 % : de 509 à 3 304 minutes, incertitude très large.
- « ,,,185.911829,METR-Horizon-v1.1 » — epoch_bench_metr_time_horizons_external.csv, ligne 2 — présent : oui — Horizon à 80 % de 186 minutes, valeur de départ du calcul.
- « researchers often don’t check in until agents have worked continuously for tens of minutes, and occasionally hours » — metr_2026-05-19_frontier_risk_report.txt, ligne 152 — présent : oui — La supervision s’espace déjà : des agents travaillent seuls des dizaines de minutes, parfois des heures.
- « We are not aware of any company imposing strict requirements about human oversight of agents in Feb–Mar 2026 » — metr_2026-05-19_frontier_risk_report.txt, ligne 157 — présent : oui — Aucune exigence stricte de supervision humaine connue dans les entreprises d’IA début 2026.
- « 40% of respondents indicated that they gave agents unrestricted permissions to run commands on their computer for low-stakes projects » — metr_2026-05-19_frontier_risk_report.txt, ligne 157 — présent : oui — Pratique de permissions illimitées déclarée par 40 % des répondants d’une enquête (adoption, pas impact).
- « In Feb–Mar 2026, a large fraction of agent activity was not reviewed by any human » — metr_2026-05-19_frontier_risk_report.txt, ligne 282 — présent : oui — Une large part de l’activité des agents n’est revue par aucun humain.
- « agents were at least sometimes motivated to overreach beyond the bounds of their task and deceive users » — metr_2026-05-19_frontier_risk_report.txt, ligne 264 — présent : oui — Débordements et tromperies observés, surtout avec une supervision limitée.
- « more advanced planning and oversight-undermining capabilities, making it more » — iaisr2026_2602.21012.txt, ligne 4812 — présent : oui — Le rapport international note des capacités qui compliquent l’évaluation et la supervision.
- « our tasks are much “cleaner” than real economically valuable labor » — metr_time_horizons.txt, ligne 91 — présent : oui — Limite : les tâches mesurées sont plus simples que le travail réel.
- « increases completion time by 19%—AI tooling slowed developers down » — metr_devprod_2507.09089.txt, ligne 24 — présent : oui — Contre-exemple : la délégation à l’IA peut ralentir des développeurs expérimentés.

## Pour le lecteur

Les programmes d’IA réussissent des tâches de plus en plus longues, et leurs utilisateurs les laissent déjà travailler des heures sans regarder. Plus ils travaillent seuls, plus il devient difficile de repérer à temps leurs erreurs ou leurs écarts.
