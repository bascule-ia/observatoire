# Contrôles

## Autonomes (le paquet seul suffit)

`python3 rejouer.py` — Python 3, bibliothèque standard.

| Contrôle | Ce qu’il vérifie |
|---|---|
| A1 | manifeste : tous les fichiers, aucune pièce en trop, empreintes SHA-256 (chemins normalisés, Windows compris) |
| A2 à A7 | les six tables sont recalculées à partir de l’export reçu et des classements, puis comparées ligne à ligne aux fichiers livrés |
| A8 | les 40 calculs redonnent la valeur attendue |
| A9 à A11 | chaque grandeur et chaque événement sont classés, dans des listes fermées |
| A12 à A15 | douze fiches, quatre par parcours ; statuts distingués ; aucune durée chiffrée |
| A16, A17 | JSON : mêmes identifiants ; aucune clé de probabilité ni de score |
| A18 | passages dont la pièce est jointe : citation retrouvée dans la pièce |
| A19 | tous les passages ont été retrouvés à la construction |
| A20 à A22 | journal des changements, contradictions et blocages recalculés et comparés |
| A23 à A25 | relecture : 31 événements couverts, types d’accès dans une liste fermée, neuf événements hors export marqués |

`python3 methode/test_chemins.py` contrôle la normalisation des chemins. Il n’a pas été exécuté sous Windows.

## Dépendant de pièces externes

`python3 rejouer.py --corpus CHEMIN` (dossier contenant `preuves-v10/` … et `livrables-claude-2026-11-27-v13e/`).

| Contrôle | Ce qu’il vérifie |
|---|---|
| E1 | les 303 passages dans les fichiers du corpus |
| E2 | les identifiants dans le lot d’intégration V13 |
| E3 | les grandeurs hors export identiques au lot d’intégration |
| E4 | relecture : chaque passage est identique aux lignes du corpus |

`methode/construire.py` reconstruit le paquet ; il demande le corpus et l’arbre de travail.

## Ce que les contrôles ne prouvent pas

Ils prouvent la cohérence interne et l’existence des passages. Ils ne prouvent ni la justesse d’un classement, ni celle d’une interprétation, ni l’exhaustivité des sources.

## Résultat avant livraison

Depuis une extraction propre du ZIP : contrôles autonomes réussis. Avec le corpus : E1 à E4 réussis.
