# Rapprochement des lots existants — 28 novembre 2026

Fait par Claude Opus, intégrateur, avec `outils/rapprocher.py` (rejouable : `python -B echanges/outils/rapprocher.py` depuis `bascule-ia/`). Référence vérifiée : empreinte de `dist/exports-v13/observatoire.json` identique à REFERENCE.json ; les 216 événements et leurs titres concordent avec la matrice.

## Lots rapprochés

- **Mandat global Claude du 28/11** (`recherche/mandat-global-2026-11-28/`) : audit des 216 événements, grandeurs, relecture des références, signalements, 51 fiches de conséquences, acteurs, horizons, corrections de présentation.
- **Corrections déjà appliquées au site** (`dist/corrections-finales-data.js`, 25 corrections COR-xx) : utilisées pour savoir si une correction proposée est déjà en place.
- **Lot consolidé** : seules sa synthèse et ses ajustements sont dans le dépôt (`dist/observation-accords/historique/`) ; ses reprises sont déjà comprises dans le mandat global.
- **REVUE-EVENEMENTS-ET-FICHES : absent du dépôt.** À déposer dans `entrants/` pour être rapproché.

## Règles appliquées

Un « oui » porte toujours la preuve, le vérificateur et la date. La nature de lecture est écrite dans la preuve : lecture déléguée, contrôle par programme ou lot consolidé. Toutes ces lectures viennent du même fournisseur (Claude) : **aucune n'est une vérification indépendante**. Aucun « rendu contrôlé » n'est coché : le rendu réel n'a pas encore été vérifié. Rien n'est « clos », sauf l'unique événement sans estimation, dont la probabilité est sans objet.

## Résultat sur les 216 × 8 cellules

| Dimension | a_evaluer | en_cours | pret_a_integrer | integre_a_controler | clos | bloque | arbitrage | au moins un « oui » |
|---|---|---|---|---|---|---|---|---|
| evenement | 0 | 216 | 0 | 0 | 0 | 0 | 0 | 216 |
| chemin | 216 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| probabilite | 0 | 0 | 0 | 0 | 1 | 0 | 215 | 0 |
| consequence | 157 | 59 | 0 | 0 | 0 | 0 | 0 | 59 |
| ampleur | 0 | 216 | 0 | 0 | 0 | 0 | 0 | 13 |
| temporalite | 157 | 59 | 0 | 0 | 0 | 0 | 0 | 59 |
| acteur | 157 | 59 | 0 | 0 | 0 | 0 | 0 | 59 |
| affichage | 0 | 184 | 0 | 32 | 0 | 0 | 0 | 216 |

Détails utiles :
- Événement : passage retrouvé pour 84 événements (sources relues ou repères du lot consolidé) ; 38 événements signalés (titre qui surinterprète, source qui ne mesure pas l'objet, doublon).
- Ampleur : 13 événements dont toutes les références sont retrouvées par programme ; 60 avec au moins un repère ou une valeur non retrouvé ; 85 sans aucune grandeur (« ampleur non établie » à afficher, pas un effet nul).
- Probabilité : 215 en arbitrage (voir ARBITRAGES.md, AR-PROBA).
- Affichage : 32 événements ont une correction intégrée (18 corrections de présentation, 17 événements à issues multiples, en partie les mêmes), rendu à contrôler sur l'aperçu hébergé ; les 216 ont un rendu conforme sur la copie du dépôt (contrôle navigateur du 28/11).

## Décomposition des tâches transversales

Ajoutées à la matrice : 181 chemin_pratique, 49 chemin_thematique, 4 extension, 43 pratique, 44 scenario_source.
Les tâches TRANS-ACCUEIL, TRANS-HORIZONTAL, TRANS-RETOUR et TRANS-LIVRAISON restent à faire.

## Corrections proposées non appliquées

EVT-VAL-A4, EVT-VAL-C3, EVT-ORG-B3, EVT-ORG-C1, EVT-POU-D1, EVT-AUT-A1, EVT-EDU-B1, EVT-IND-A1, EVT-POP-A3, EVT-SCI-C1, EVT-FIN-B1, EVT-SAN-A1, EVT-STA-A2, EVT-LIE-A1.

## Corrections déjà appliquées, rendu à contrôler

EVT-RES-A3, EVT-EDU-A2, EVT-SCI-B1.

## Revue GPT des événements et des fiches (28/11)

Lot déposé dans `entrants/V13-REVUE-EVENEMENTS-ET-FICHES-2026-11-28/`, même référence (empreinte identique). Auteur : GPT (Codex). Rien n'y modifie une estimation, un état ou une définition.

- **14 événements à traiter** (dimension `evenement`) : aucun n'est réalisé au sens strict. Quatre ont un fait antérieur proche de l'événement (EVT-POU-A3, EVT-SAN-A2, EVP-PFC2-E1, EVT-ORG-C2) ; six ont un seuil égal ou proche du niveau actuel ; un dépend d'une mesure qui peut cesser ; trois relèvent des issues multiples. Décisions groupées : AR-REVUE-1 à 3.
- **17 événements à issues multiples** (dimension `affichage`) : le pourcentage de tête était affiché sans son issue, et le détail ne montrait aucune issue (vu dans Chromium, par exemple 15 % pour la baisse de l'emploi total alors que la stabilité est estimée à 55 %). Corrigé dans `dist/atlas.js` sans toucher aux données ; l'issue de tête est retrouvée par estimation centrale et fourchette, ce qui lève l'ambiguïté signalée pour EVT-VAL-A1 (écart accru). AR-REVUE-4.
- **4 corrections de fiches** (dimension `consequence`, EVT-AUT-A4, EVT-FIN-B1, EVT-EDU-C1, EVT-POP-C2) : elles portent sur le texte des fiches du lot consolidé, qui n'est pas affiché sur le site V13. À appliquer quand les fiches le seront.
- **Relecture des 39 fiches** : faite par le même auteur que le lot consolidé ; 6 recoupements à la pièce. Ce n'est pas une vérification indépendante : aucun « oui » ajouté.

## Corrections intégrées et contrôle navigateur (28/11, nuit)

- 18 corrections du mandat global intégrées dans la couche de corrections du site (15 libellés, 3 retraits). Les 3 « déjà appliquées » de la première passe ne l'étaient pas : l'ancienne valeur restait affichée. Corrigé, et la règle de rapprochement vérifie maintenant la correction elle-même.
- 12 notes d'antécédent, de niveau actuel ou de condition de constat, tirées mot pour mot de la chronologie de la revue.
- Contrôle navigateur : 942 contrôles sur 216 événements (3 parcours, 14 thématiques, 12 fonctions, 43 pratiques), tous conformes. Il contrôle la présence, la cohérence carte, détail et export, l'issue nommée, les valeurs retirées, l'historique et les erreurs de rendu ; il ne juge pas le sens.
