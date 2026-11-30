# Bloc A2 : fidélité, pertinence et part de l’IA des chiffres affichés

Lot du 29 novembre 2026, produit par Claude (modèle Opus) pour Clément.

**Indépendance.** Ma lecture ne valide pas de façon indépendante ce que d’autres modèles Claude ont produit. Les passages cités viennent pour la plupart des relectures précédentes, faites par un autre modèle Claude. Je ne les ai pas refaits à la pièce, sauf pour les huit points ouverts listés plus bas.

**Statut des tableaux.** Ce sont des propositions : je n’applique rien. Je ne modifie ni probabilité, ni fourchette, ni niveau de confiance. Le site, le dépôt et les 216 événements de référence restent tels quels.

## Ce qui est fait

### 1. Les 20 M€ d’EVT-EDU-C2 (point 1 de POINTS-OUVERTS-A2.csv)

Le chiffre existe dans une annonce du ministère de l’éducation nationale du 7 février 2025 : un appel à projets financé « à hauteur de 20 millions d’euros par France 2030 », qui « sera lancé » à l’été 2025.

- Il ne figure pas dans la pièce citée (académie de Bordeaux).
- Je n’ai pas pu lire la page officielle : elle a répondu 403 (Cloudflare). Je n’ai tenté aucun contournement. Je l’ai lue dans une reprise intégrale par un tiers (COSYDEP), marquée comme telle.
- Le lancement effectif de l’appel n’est pas établi.

Deux options :
- A : requalifier la référence en « annonce », citer le communiqué et noter que l’accès à la page officielle a été refusé ;
- B : retirer la référence.

La nature actuelle, « donnée observée », est inexacte dans les deux cas.

### 2. Pertinence et part de l’IA : 387 références, 428 lignes

Une référence citée dans plusieurs événements a une ligne par événement. Le fichier est `PERTINENCE-ET-PART-IA-387-REFERENCES.csv`. Il commence par les 130 lignes des grandeurs affichées sur les cartes, puis viennent les 41 lignes des calculs d’ampleur et les 257 autres mentions.

Chaque ligne répond aux deux questions du mandat :
- Q1 : la référence mesure-t-elle bien la population, le champ et la période de l’événement ?
- Q2 : l’effet de l’IA est-il attribuable, non établi ou hors sujet ?

Chaque ligne donne aussi les deux territoires, le passage retrouvé, la pièce et le mode de revue.

| Q1 : verdict | Toutes les lignes | Cartes et calculs (171) |
|---|---|---|
| pertinente : même grandeur, même champ | 159 | 59 |
| pertinente comme base de calcul | 105 | 105 |
| partielle : autre territoire, taille, sous-population ou série | 28 | 6 |
| contexte : grandeur voisine | 136 | 1 |

Répartition de Q2 sur les 428 lignes :

| Q2 : verdict | Lignes |
|---|---|
| non établie : grandeur toutes causes | 177 |
| mesure l’IA elle-même : usage, capacité, incident, pas un effet | 119 |
| sans objet : base de calcul | 82 |
| mesure l’infrastructure (centres de données), pas l’IA seule | 31 |
| mesure l’automatisation (robots), pas l’IA | 5 |
| sans objet : panne d’infrastructure, l’IA n’est pas en cause | 5 |
| hors sujet : informatique en nuage | 4 |
| attribuée par la source ou les répondants | 3 |
| hors sujet : les assistants médicaux sont des personnels, pas une IA | 1 |
| annonce de financement | 1 |

Aucune des 428 lignes ne mesure un effet causal de l’IA. Les trois lignes attribuées le sont par déclaration :
- REF-EDU-FRAUDE-IA-PART ;
- REF-PMC-035 ;
- REF-V-BDF-2PCT.

Les 31 lignes « centres de données » sont une correction de famille : la règle automatique les classait « mesure l’IA ». Or les sources ne séparent pas la part des usages d’IA. Seule REF-RES-PART-IA-FR la donne : 13 % en 2025.

Sept lignes de carte sont partielles ou de contexte. Elles sont à regarder en premier :

| Référence | Événement | Pourquoi |
|---|---|---|
| REF-PD-01 | EVP-PD4-A1 | Toutes tailles d’entreprises, alors que l’événement vise les 10 à 49 personnes ; REF-PD-03 est la bonne série |
| REF-IA-EFFECTIFS-ENT-UTIL-2025 | EVT-EMP-T1 | Compte des salariés, alors que l’événement compte des entreprises |
| REF-ORG-PANNE-CROWDSTRIKE-COUT-2024 | EVT-ORG-C1 | Fortune 500, États-Unis |
| REF-POU-INFO-IA-HEBDO-MONDE-2026 | EVT-POU-B2 | Monde, alors que l’événement est en France |
| REF-SCI-ESSAIS-FR | EVT-SCI-B1 | Essais en France, alors que l’événement est un essai mené en Chine |
| REF-STA-ANSSI-EXFIL-2024 | EVT-STA-B3 | Incidents traités par l’ANSSI, pas les notifications à la CNIL que compte l’événement |
| REF-STA-ANSSI-EXFIL-2025 | EVT-STA-B3 | Même raison |

### 3. Points ouverts (POINTS-OUVERTS-A2.csv)

Chaque point donne le texte exact avant, le texte proposé après, la source, le passage, et trois verdicts séparés : fidélité, pertinence, causalité.

- **REF-PA-13** : la correction de provenance est confirmée sur la pièce. La valeur est à la ligne 170 de la copie « achats ». Elle est absente de la copie « service client », qui porte le même nom de fichier.
- **REF-PMC-035** : la provenance est confirmée. Le chiffre de 26 % est fidèle, mais pas le libellé. La source dit que ces auteurs ont « déjà constaté l’impact de l’IA générative », pas qu’ils ont subi une « réduction d’activité due au recours des commanditaires ». C’est aussi une source secondaire : un discours du président de la SGDL.
- **Champ des traducteurs** : ce sont les auteurs-traducteurs membres de la SGDL ou de l’ADAGP qui ont répondu à l’enquête de juin 2024. Ils forment 30 % des répondants auteurs de l’écrit. Leur effectif exact n’est pas documenté. Le chiffre de 1 614 n’est pas dans cette pièce, qui dit « plus de 1600 ».
- **23 ou 21 accords** : les deux nombres sont exacts. 21 correspond à la règle « thème 071 ou titre strict ». Ajouter « parcours professionnels » au titre donne 23. Le numérateur est 6 dans les deux cas, soit 26 % ou 29 % : sous les 50 % du seuil, le constat ne change pas. Il faut écrire la règle dans la définition.
- **Base 2024 de SAN-B1** : le tableau de la DREES donne 4,28 (5,65 / 1,32). Le référentiel écrit 4,1, en reprenant la note de lecture du même fichier, qui contredit son tableau. C’est aussi un signal pour une proposition de révision distincte, que je ne chiffre pas : le seuil de 4,3 n’est qu’à 0,02 au-dessus du niveau de 2024.
- **Argument « sans IA » d’EMP-A5 et de PD3-C1** : la source primaire contredit le réexamen précédent. La fiche 204481 de l’European Restructuring Monitor (Eurofound) cite « technological developments, such as artificial intelligence », en second motif après la baisse d’activité des clients. Je propose de garder les deux arguments, en reformulant le motif comme mixte. La causalité reste non établie. Je ne propose aucune révision de probabilité. Le sens « à la baisse » proposé pour PD3-C1 reposait en partie sur cette prémisse fausse.

## Profondeur de lecture

| Ce qui a été lu | Profondeur |
|---|---|
| 428 lignes | Toutes lues, mais champs tronqués : indicateur, champ, territoire, définition de l’événement |
| Verdicts | Une règle automatique d’abord (`methode/regles.py`), puis des corrections manuelles écrites après lecture (`methode/construire.py`) : 54 corrections ligne par ligne et 3 règles de famille |
| Lignes marquées « règle relue, maintenue » (374) | Lues, mais pas rouvertes à la pièce |
| Huit points ouverts | Vérifiés à la pièce ou à la source primaire, avec le SHA-256 des pièces |
| REF-V-EDU-ASSIST-20M | Seule ligne sans passage à la pièce : voir le point 1 |
| Six lignes au passage très court | Cellules de tableau : 640 MW, 25, 40,4 %, 41,0, -44,9, 750 M€ |

## Ce qui reste

- Rouvrir à la pièce les 374 lignes que je n’ai pas reprises : je les ai jugées sur le libellé, le champ et la citation déjà retrouvée.
- Lire la page officielle du ministère (20 M€) depuis un accès non refusé. C’est une décision qui revient à Clément ou à Claude Opus ; je n’ai fait aucun contournement.
- Établir l’effectif des traducteurs répondants : il faut le PDF de l’enquête SGDL-ADAGP, non obtenu.

## Archives que le mandat croit manquantes

Ces archives ont été livrées dans cette conversation. Il ne faut pas les refaire à l’aveugle :

| Archive | SHA-256 |
|---|---|
| Bascule-IA-SCENARIOS-14-MANQUANTS-2026-11-29.zip | 969299ae4a40e49abfd5ed5452b8765daf2f8aa644b727564e2ba5773f5d2f2a |
| Bascule-IA-SCENARIOS-PASSAGES-RELUS-2026-11-29.zip | 76d2a5eaa6c3bf2d8d9b2c77e36c8a87323b66da07829f062b48baca1d5a1c0f |
| Bascule-IA-ANTECEDENTS-9-EVENEMENTS-2026-11-29.zip | 3fbce22590a6ea03f2e096c795b326f9b8b9f93896b0eadbaca88fc25ad2a35f |
| Bascule-IA-CHEMINS-VERSION-5-2026-11-29.zip | 3e18ea0b61082b21ca4224f9e9705e21c8e9b40bb21b2984f24d6e7fd3aed7e3 |

## Rejouer

```bash
python3 -I rejouer.py
```

Le script vérifie :
- le manifeste ;
- les 428 lignes et les 387 références ;
- les répartitions des verdicts ;
- les recalculs : 23 ou 21 accords, le 4,28 de SAN-B1, la ligne 170 de PA-13, les passages SGDL, Eurofound et du communiqué.
