# Paquet final de corrections — à lire en premier

Seconde version du 28 novembre 2026 : elle remplace la première. Seul changement : l’évaluation de juin 2026 de l’assistant de l’État a été lue en entier.

28 novembre 2026. Complète les lots CONSEQUENCES-CONSOLIDE, BLOCAGES et le lot 16 ; ne les remplace pas. Rien n’est modifié : ni le site, ni le dépôt, ni les 216 événements, ni aucune probabilité. Les douze fiches prioritaires sont inchangées. Relecture interne, par le même système.

## A. Prêt à intégrer sans changer l’événement estimé

`corrections/CORRECTIONS-PRESENTATION.csv` et `.json` : **25 lignes** pour **20 arbitrages** (les 19 du lot précédent, plus la base du taux de 54 %, désormais retrouvée).

- Chaque ligne donne l’ancien texte exact, le nouveau texte exact, une phrase pour le lecteur, la source et le motif.
- Chaque ancien texte a été retrouvé à l’identique à son emplacement.
- Aucune ligne ne touche la population, l’indicateur, le seuil, l’horizon ni le critère de constat. Aucune n’a dû être reclassée en B.
- Par type : 8 libellés, 6 mesures, 6 sources, 3 réserves, 2 titres.

**État d’intégration.** Je n’ai aucune preuve qu’une correction soit déjà appliquée : aucune n’est déclarée « déjà intégrée ».

| État | Lignes |
|---|---|
| restant à intégrer d’après le dernier export reçu (28 novembre) | 12 |
| ajout restant à intégrer, état actuel inconnu | 6 |
| état actuel inconnu : élément absent de l’export, vérifié dans le référentiel du 27 novembre | 7 |

Les anciens textes sont à garder à l’historique, hors affichage actif. Les phrases destinées au lecteur ne contiennent ni identifiant ni numéro de version.

## B. Choix éditoriaux à décider

| Événement | Question | Où lire |
|---|---|---|
| Adoption de l’IA et embauches | Une étude qui ne détecte pas d’écart réalise-t-elle l’événement ? | `fiches/ARBITRAGE-EVT-EMP-C1.md` |
| Redéploiement chez l’opérateur de l’emploi | Le temps réemployé dans les mêmes postes compte-t-il ? | `fiches/ARBITRAGE-EVP-PAS2-D1.md` |
| Revenus des indépendants de la création | Quelle période, quel indice de prix ? | `fiches/ARBITRAGE-EVT-EMP-A9.md` |
| Étude de l’autorité des marchés | L’étude publiée le 24 novembre 2026 est-elle celle que vise l’événement ? | `tables/POINTS-RESOLUS.csv` |
| Évaluation d’un assistant de bureautique | L’évaluation de juin 2026 compare deux petits groupes de volontaires : suffit-elle, et l’outil est-il un « assistant de bureautique » ? | `tables/POINTS-RESOLUS.csv` |

Chaque fiche tient en une page, propose deux options et une recommandation. Toute définition différente reste datée, proposée, non adoptée et sans estimation. Aucune probabilité n’est transférée. Aucun seuil nouveau n’est fixé.

## C. Toujours non vérifiable

| Information | Ce qui permettrait de trancher |
|---|---|
| Champ et période exacts des 3,4 % d’entreprises en semaine de moins de cinq jours | l’étude du service statistique du ministère du Travail du 30 juillet 2024, lue par une personne |
| Inscription budgétaire des 80 millions d’euros annoncés pour la formation à l’IA | la ligne du budget pour 2027, puis son exécution |
| Valeur de 25 % (outils d’agents ou de génération de code) | les données du graphique d’origine |
| Contenu de deux avis de l’aviation civile américaine | les deux avis |
| Chiffres de la version publiée de l’étude sur les explications trompeuses | l’article de 2025 |
| Tirage au sort ou non des deux groupes de l’évaluation de juin 2026 | une précision de ses auteurs ; le document public ne le dit pas et aucun rapport plus complet n’est en ligne |

Une absence d’accès n’est pas une absence de fait.

## Les six points de recherche

| Point | État | Résultat |
|---|---|---|
| Règlement européen sur l’évaluation de solvabilité | résolu | texte officiel lu : adopté le 8 juillet 2026, publié le 24 juillet, en vigueur le troisième jour suivant, applicable aux systèmes de l’annexe III le 2 décembre 2027 |
| Volet du rapport du 24 novembre | résolu | troisième partie : étude thématique sur l’IA, la cybersécurité et la géopolitique dans 34 sociétés du CAC 40 |
| Base du taux de 54 % | résolu | 227 personnes ayant renoncé à contacter un service client, soit 29 % des 784 interrogées |
| Groupe de comparaison de l’évaluation de juin 2026 | résolu | document de 22 pages lu en entier : pour chaque tâche, un groupe avec l’assistant et un groupe sans ; une trentaine de volontaires ; tirage au sort non précisé |
| Publication d’origine des 3,4 % | résolu en partie | étude du 30 juillet 2024 portant sur 2022, selon deux sources de presse ; étude non lue |
| Traduction budgétaire des 80 millions | non résolu | aucune ligne retrouvée par mots-clés dans deux documents budgétaires du corpus |

Limites du texte européen : version anglaise ; les systèmes déjà sur le marché ne sont concernés qu’en cas de modification importante ; l’application effective ne se constatera qu’après le 2 décembre 2027.

## Identifiants « transparence »

La définition de TR-E1 à TR-E6 existe : le fichier de données reçu le 27 novembre définit chaque preuve avec son affirmation, sa source et sa limite (`sources/pieces/definitions_d_origine_TR-E.json`). Chaque TR-E cite le même intitulé de source que le TR-S de même rang : le lien est établi par ce fichier, non par la numérotation. Réserve : l’export du 28 novembre ne redonne pas ces libellés ; le lien serait à confirmer seulement si les identifiants avaient été redéfinis depuis.

| Preuve | Relation avec la pièce conservée |
|---|---|
| TR-E2, TR-E3, TR-E4, TR-E6 | même document |
| TR-E1 | même étude, autre document : l’auteur d’origine avait lu un résumé institutionnel |
| TR-E5 | même étude, autre document : page de présentation du laboratoire ; « près de 600 participants » désigne un sous-groupe de 589, l’étude en compte 1 192 |

Six études, pas douze : une preuve et sa source ne se comptent pas comme deux confirmations. Deux d’entre elles recoupent en outre des pièces déjà au registre.

## Contrôles

`python3 rejouer.py` : contrôles de **présence** (empreintes, fragments, anciens textes retrouvés) et de **calcul** (comptes, règles, fiches). Aucun contrôle automatique ne valide le **sens** : catégories, statuts et recommandations sont des jugements de lecture.

Avant livraison, depuis une extraction propre : contrôles autonomes réussis ; avec le corpus, 33 fragments retrouvés sur 33.

## Limites

- Les états d’intégration reposent sur l’export du 28 novembre, antérieur à l’intégration annoncée : l’affichage réel n’a pas été vu.
- L’évaluation de juin 2026 : le fichier du site officiel est identique à la pièce du corpus ; c’est le seul document public trouvé. La tâche sans IA y précède toujours la tâche avec IA, et ses auteurs excluent toute généralisation.
- Le texte européen a été lu dans les articles utiles (titre, considérant sur les dates, article 111 modifié, article 113 modifié, article 4), pas en entier.
- Les recommandations des fiches sont des avis ; elles ne valent pas décision.
- Deux recherches en ligne ont servi de pistes ; seules les pièces lues sont citées comme sources.
