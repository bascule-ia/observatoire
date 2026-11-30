# Variante visuelle de Bascule IA (Claude, 29 novembre 2026)

Proposition initialement rangée **à côté** de la présentation de référence. Le 29 novembre, Clément indique retenir ce design et Codex prépare son intégration dans `bascule-ia/dist/`. L'exploration détaillée antérieure reste accessible par `exploration-detaillee.html`. Le résultat de publication est consigné dans les reçus, séparément de cette source.

## Ouvrir

Ouvrir `index.html` directement dans un navigateur, sans serveur : les données sont chargées par `donnees.js`. Version hébergée privée : https://claude.ai/artifact/SNrmNwMtuoMLYmj3jctkC9

## Ce que la variante propose

- En-tête repris de la version GPT : navigation, sous-titre « Comprendre. Mettre en perspective. Éclairer les choix. » et encart sur les probabilités. L'accroche reste « Le monde a basculé. Nos repères n'ont pas encore suivi. »
- Deux entrées, par activité (12 fonctions, puis leurs pratiques) et par conséquence (15 familles).
- Un arbre horizontal où l'on suit un seul fil à la fois : transformation → chemins → événements avec probabilité et échéance → conséquences +/− → ampleur et populations → acteurs et leviers. Des traits relient les éléments sélectionnés.
- Chaque case ouvre un panneau de détail : pratique, chemin (décision, arbitrages, contraintes, personnes non représentées), événement, conséquence (avec la fiche approfondie si elle existe), ampleur, acteur (leviers, pouvoir réel, actes), choix conditionnels, scénarios rattachés.
- Les chemins sans événement daté (119 sur 181 en activité) affichent une case « Événement à définir » et s'appuient sur les événements transversaux et les scénarios de la pratique. Aucune probabilité n'est inventée. La suite est décrite dans `bascule-ia/recherche/mandat-chemins-2026-11-29/MANDAT.md`.

## Données

- `construire-donnees.cjs` régénère `donnees.json` depuis `bascule-ia/dist/`. Il lit le référentiel V13, applique les corrections de présentation du 28 novembre et l'audit des grandeurs, et ajoute les fiches consolidées, les scénarios et les acteurs.
- Une adresse publique de Lloyd's est retirée des liens de sources, parce que le contrôle des secrets la prend pour une clé. Le libellé de la source reste affiché.
- Les quatre propositions sur la transparence, hors prévisions actives, ne sont pas reprises.

## Captures

`captures/` : ordinateur à 1440 px, téléphone iPhone 13, relevées dans Chromium sur une copie locale.

## Corrections après la revue Codex du 29 novembre (`echanges/retours/2026-11-29-revue-variante-mandat/REVUE-VARIANTE.md`)

1. **Issues multiples :** les 42 issues des 17 événements concernés (`estimations_par_seuil`) sont affichées, chacune à côté de son libellé et de sa fourchette. La page distingue les issues exclusives (total de 100 %) des seuils emboîtés, qui ne s'additionnent pas.
2. **Effets négatifs et limites de preuve :** neuf libellés classés « négatifs » dans le corpus énoncent en réalité une limite de connaissance. Ils sont affichés à part, sous « Limites de preuve ». Trois libellés qui mêlent un effet et une limite restent parmi les effets négatifs, avec une mention. Ce classement d'affichage est une proposition de Claude, à valider : listes `LIMITES` et `MIXTES` dans `construire-donnees.cjs`. Le corpus n'est pas modifié et aucun dommage n'est inventé.
3. **Fiches de conséquences :** le statut du bénéfice et celui du préjudice sont conservés, de même que les passages ajoutés (dépliables) et la nature du chiffre affichée à côté de l'ampleur.
4. **Acteurs :** pour chaque événement, la page choisit la ligne du registre qui correspond à son contexte (thématique, ou pratique via `pratiques_concernees`), au lieu de garder la dernière ligne lue. Le panneau indique le lot d'origine et signale une ligne prise dans un autre contexte ou des titulaires qui divergent selon les lots. Il liste aussi les autres lignes. Le traitement des 31 occurrences proposé par Fable n'est pas appliqué.
5. **Sources :** le retrait des deux liens Lloyd's de EVT-STA-C1 est désormais fait par le script lui-même (règle `LIEN_RETIRE`), si bien que la régénération donne un résultat identique aux données livrées. La page signale chaque lien non reproduit. Le contrôle des secrets n'est ni modifié ni contourné.
6. **Périmètre :** l'en-tête et le pied de page précisent que cette variante couvre les 216 événements de référence. Elle ne reprend ni les quatre propositions sur la transparence, ni les parcours guidés, la bibliothèque ou les pages de conséquences documentées. Ce n'est donc pas une présentation équivalente de tout l'aperçu.

Régénérer les données : depuis `bascule-ia/dist/`, lancer `node ../variantes/claude-2026-11-29/construire-donnees.cjs ../variantes/claude-2026-11-29/donnees.json`, puis recréer `donnees.js` (`window.BASCULE_VARIANTE=` suivi du JSON).

Intégration Codex : les passages ajoutés utilisent `pj`, distinct de `pa` (part attribuable à l'IA), pour éviter l'écrasement de l'attribution. Après régénération, `python -B echanges/outils/installer_presentation_opus.py` depuis `bascule-ia/` installe la page d'accueil et ses données, conserve les autres contenus et raccorde les liens directs. Contrôles : `node check-horizontal.cjs` et `node check-v13.cjs`.

## Bénéfices et risques présentés comme des scénarios (29 novembre)

Remarque de Clément : sans mesure des bénéfices et des risques, on ne classe pas en positif ou négatif, puisque les deux sont possibles.

- La colonne 4 s'intitule « Scénarios : bénéfices et risques ». Sous « Si l'événement survient », un bandeau rappelle qu'il s'agit de possibilités, pas d'un bilan. Les bénéfices possibles et les risques possibles suivent, sur un fond neutre et sans couleur positive ou négative.
- Chaque libellé porte son statut de preuve, repris de `LIBELLES-DE-CONSEQUENCES.csv` (livraison Fable de l'étape 3) : « mesure citée », « non mesuré », ou « statut non relu » s'il n'a pas été relu (109 libellés).
- Un côté vide s'affiche « … non documentés à ce jour ». C'est le cas des bénéfices pour 41 événements et des risques pour 49. Rien n'est inventé pour le remplir : l'étape 3 du mandat (`bascule-ia/recherche/mandat-chemins-2026-11-29/`) demande de les documenter.
- Les limites de connaissance restent à part, sous « Ce que les chiffres ne disent pas ».
- Captures : `captures/v4-*`.
