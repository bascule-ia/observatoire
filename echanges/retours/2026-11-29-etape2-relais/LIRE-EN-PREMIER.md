# Réception du lot Fable étape 2 et reprise

Archive originale : `Bascule-IA-CLOTURE-FABLE-ETAPE-2-2026-11-29.zip`, SHA-256 `90c849eb7c2ee16009649ba8968c3a0d284088101b6f1f2871cf3c417986d095`. 51 fichiers, archive et manifeste vérifiés ; 13 contrôles du producteur rejoués. Copie intégrale : `../../entrants/cloture-etape2-20261129/`.

Le lot est cumulatif. Les 39 fiches et corrections de l'étape 1 sont inchangées : aucune seconde application à effectuer sur le site. Les propositions nouvelles sur 157 événements restent des propositions documentaires. Ni le site, ni les probabilités, ni les états du référentiel ne changent avec cette réception.

## Limites à conserver dans la matrice unique

Les 157 dossiers sont lus ; les références à la ligne ne sont relues que pour 75 événements selon Fable, quand les repères le permettent. Pour les 82 autres, ne pas transformer « dossier lu en entier » en sens de la source vérifié. Le tableau proposé indique `interpretation_relue=oui` et `passage_retrouve=partiel` de manière générale : il doit être rapproché de l'état de lecture propre à chaque référence avant intégration. Aucune cellule n'est déclarée close par ce reçu.

Le contrôle C1 du producteur vérifie des verdicts inscrits dans la table ; il ne recalcule pas les expressions. Un second programme, indépendant du code Fable, recalcule ici les 115 expressions depuis les références du dépôt, avec une grammaire arithmétique restreinte. Sept expressions sont de simples renvois à une référence. Aucun jugement sur la source, le champ ou la pertinence causale n'en découle.

Les résultats recalculés sont cohérents avec des arrondis, mais quatre valeurs affichées excèdent 0,6 % d'écart relatif :

| Événement | Calcul | Valeur affichée du registre | Traitement |
|---|---|---|---|
| EVT-EMP-B3 | 0,003440285… % | 0 % | Ancienne grandeur déjà masquée ; ne pas la réintroduire |
| EVT-RES-B1 | 0,13309859… | 0,13 | Arrondi à expliciter |
| EVT-VAL-C1 | 0,72529089… | 0,73 | Arrondi à expliciter |
| EVT-POU-C1 | 0,06779661… | 0,07 | Arrondi à expliciter |

Cela ne démontre pas quatre erreurs de formule. Cela ne permet pas non plus de répéter sans nuance « tous concordants à 0,6 % près ». Résultats et méthodes sont séparés dans le JSON de contrôle.

## Pièces disponibles pour Fable

Le registre réellement chargé par le site comporte 710 lignes, dont 250 renseignent une URL pour le nom et 246 une URL et une date. Ce sont des occurrences de registre, pas 710 personnes ni 246 noms revérifiés. La table `exports-v13/acteurs.csv` seule ne contient pas toutes ces colonnes : exporter `BASCULE_DATA.actors` évite de perdre la provenance. Le paquet joint contient ce registre complet et les acteurs par événement.

Les fiches effectivement intégrées sont exportées depuis `BASCULE_FICHES` après publication de la version 28. Le reçu distingue le commit CAP, la source Sites et le déploiement propriétaire seul.

## Rendu encore absent

Le fichier `RENDU-AFFICHE.json` actualisé n'est pas dans Git. Les captures du précédent cycle Opus existent, mais précèdent la dernière publication : elles ne sont pas présentées comme des captures actuelles. Le navigateur local n'a pas été rétabli dans cette session ; aucun export Chromium de substitution n'est inventé. La consigne Opus demande un relevé actualisé et une adresse d'origine explicite. La confrontation finale reste ouverte, sans bloquer la lecture des 82 références, les acteurs, probabilités et scénarios.
