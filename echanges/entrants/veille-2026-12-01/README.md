# Lot entrant : veille du 1er décembre 2026

Exploration demandée par Clément le 1er décembre 2026 (« Mission d'enrichissement de Bascule IA : connaissances, acteurs et scénarios »). Neuf familles de sources ont été explorées chacune par un agent Claude, puis contrôlées et intégrées par Claude Opus. Relecture non indépendante : un même fournisseur.

## Contenu

| Élément | Rôle |
|---|---|
| `COMMUN.md`, `FAMILLES.md` | Consignes données aux explorateurs |
| `SCENARIOS-133.json`, `ACTEURS-EXISTANTS.json` | Bases de déduplication fournies (la liste des URL déjà connues, extraite des tables et du référentiel, n’est pas jointe : une adresse y ressemble à un secret pour le contrôle de sécurité) |
| `resultats/<FAMILLE>.json` | Résultats bruts par famille (HEC, SUERF, DAUPHINE, CESIFO, OCDE, BERCY, SENAT, INTL, FRANCE) |
| `integrer.py` | Vérifie les passages, déduplique documents et acteurs, attribue `DOC-VEI-…` et `ACT-VEI-…`, écrit les tables de `dist/exports-v13/` et `dist/data/connaissances.json` |
| `enrichir_scenarios.py` | Ajoute sources secondaires, signaux et éléments contradictoires aux scénarios, sans toucher aux verdicts ni aux rangs, et met à jour leurs pages |
| `CONTROLE.json` | Résultat du contrôle des passages : 500 sur 502 retrouvés, 1 écarté |
| `MANIFESTE-PIECES.csv` | Empreinte SHA-256 et taille de chaque pièce consultée (925 fichiers) |
| `pieces/` | Extractions texte des pièces, pour revérifier les passages. Non exportées au dépôt public (textes de tiers) |

Les originaux (PDF, HTML) ne sont pas joints, à cause de leur poids (623 Mo) et des droits de tiers. Ils se consultent à leur URL, et le manifeste garde leur empreinte. Trois extractions ont été retirées parce que le contrôle de sécurité de CAP y voyait des chaînes ressemblant à des secrets. Les passages tirés de ces trois textes avaient été vérifiés avant leur retrait.

## Rejouer

Depuis la racine de CAP, avec les dossiers de résultats et de pièces placés comme dans `integrer.py` (variable `V`), lancer `python3 -I integrer.py --cap .`. Sans `--ecrire`, le script contrôle et compte sans rien écrire.
