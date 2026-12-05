# Branches complètes de Bascule IA : bilan de l’intégration du 5 décembre 2026

Intégrateur unique (Claude). Outil : `integrer_branches.py` (lot F), adapté le 5/12 aux formats réels des lots D et E (fonction `normaliser`, sans changer le sens des lots). Contrôles détaillés : `RAPPORT.json` et `CONTROLE.json`. Complétude : `completude.py`, `completude_avant.csv` (mesure du 5/12 à 7 h, `/tmp/bascule-cadrage/`), `completude_apres.csv`.

Aucune probabilité n’a changé : aucun lot ne proposait d’estimation (le seul signal atteint, EVP-PA1-A1, avait déjà motivé le rechiffrage du 4/12). `evenements.csv` et `observatoire.json` sont restés identiques à l’octet (contrôle par empreinte).

## Ce qui est intégré

| Élément | Nombre | Où |
|---|---|---|
| Liens document de veille – événement (passage retrouvé mot pour mot) | 336 (187 documents, 122 événements ; 138 contexte, 100 renforce, 49 nuance, 38 fragilise, 11 mesure directe) | `exports-v13/documents_evenements.csv` (nouvelle table, déclarée dans RELATIONS, DICTIONNAIRE, `_fichiers.json`, `connaissances.json`) |
| Références nouvelles | 77 (A 19, B 12, C 21, D 8, E 17), dont 16 sans événement (aidants, projections Insee, REF-VEI-0004-01 : rattachement décidé à part) | `sources_references.csv`, `atlas-v13-data.js`, `evenement_sources.csv` (celles qui ont un événement) |
| Mesures directes du lot D sans document de veille | 8, devenues `REF-VEI-D-2026-12-05-01` à `-08` (URL, date et nature lues dans l’en-tête des pièces de `lot-D/pieces/`) | idem |
| Limites ajoutées à des références existantes | 23 (+1 complétée par deux lots : REF-LIE-AIDANTS-2021, C et E) | `sources_references.csv`, `evenement_sources.csv`, clé `limites_refs` |
| Conséquences | 59 (21 documentées ; 38 « non mesuré », dont 37 sans source : aucune source lue ne les documente) | `consequences.csv`, clé `ajouts_2026_12_05.consequences` |
| Ampleurs | 53 nouvelles + 2 formules remplacées (EVT-AUT-A1, même valeur, ancienne formule gardée dans la note) ; 55 formules recalculées, 55 concordantes | `impacts_chiffres.csv` |
| Historique du rechiffrage du 4/12 | 36 lignes nouvelles (2026-12-04, V13) et 36 anciennes lignes « remplacée le 4 décembre 2026 (rechiffrage) » | `estimations_historique.csv` |
| Fiches de documents mises à jour (lot E) | 8 (DOC-VEI-0239 à 0246 sauf 0247-0250) ; 10 données chiffrées nouvelles ; 1 donnée corrigée | `documents.csv`, `donnees_quantitatives.csv`, `connaissances.json` ; ancienne valeur dans `ajouts_2026_12_05.documents_maj` et `donnees_corrigees` |
| Passages contrôlés | 418, tous retrouvés | |

Corrections particulières :
- DOC-VEI-0240 (Sacerdote et Parris-Bacon) : le 92 % porte sur les étudiants de Dartmouth, pas sur les États-Unis ; territoire et libellé corrigés dans `donnees_quantitatives.csv` (ancienne valeur dans `ajouts_2026_12_05.donnees_corrigees`, passage « Ninety-two percent of Dartmouth undergraduates… » de la version Dartmouth du 29/10) ; ajout du 84 % des étudiants américains (College Pulse). Reste à propager : la phrase de `documents_scenarios.csv` (DOC-VEI-0240 / SC-128) dit encore « 92 % des étudiants » ; non modifiée (référentiel des scénarios, test d’empreinte).
- DOC-VEI-0244 (Jones et Tonetti) : pas de champ « liens d’intérêts » dans `documents.csv` ; la mention est dans `institutions` (« Anthropic (C. Jones) ») et `limites_methodologiques` (affiliation Anthropic, papier non endossé par Anthropic, Anthropic édite aussi Claude qui a fait cette veille).

## Écarté, avec la raison

- 52 liens : même couple document–événement proposé deux fois (A 30, C 14, B 8), dont 30 avec un type de lien différent ; un seul lien par couple, le premier gardé (lot D prioritaire : DOC-VEI-0229 / EVT-POU-A1 reste « mesure directe », la proposition « renforce » du lot C est écartée).
- 8 ampleurs « non mesuré » du lot A (EVT-EMP-C4, EVP-PRR2-B1, EVP-PRR2-E1, EVP-PJ3-A1, EVP-PJ2-D1, EVP-PJ1-E1, EVP-PAS2-E1, EVP-PAS2-D1) : pas de valeur à poser dans une table de grandeurs chiffrées ; l’absence est déjà visible.
- 116 documents non reliés (A 52, B 24, C 40) : restent dans les lots avec leur raison.
- Non intégré, laissé dans les dossiers des lots : 99 verdicts de signaux 2026 (lot D : 91 pas encore publié, 5 non atteint, 2 champ différent, 1 atteint) ; 38 contradictions rattachées à des événements (65 liens, lot E) : `contradictions.csv` n’a pas de colonne événement, il faudrait une nouvelle table ; 20 relectures d’ampleurs (lot E : aucune valeur fausse, 8 précisions de champ ou de note non appliquées, 2 non relues faute de pièce) ; examen des 123 sources fragiles (seul REF-VEI-0004-01 et les limites en sont tirés) ; pièce `ifr-teaser-robot-density-2025.jpg` sortie de Git (contrôle de sécurité : image hors `docs/`), sa transcription reste.
- Doublons non additionnés : chaque référence est une ligne distincte (ex. BCE 82 % 2025 et REF-ORG-CLOUD-PDM-UE-TOP3-2024 70 %) ; aucune somme n’a été faite.

## Complétude avant → après

Avant : mesure du 5/12 à 7 h (plan). Après : même calcul sur `dist/explorateur-horizontal-data.json` reconstruit. Entre parenthèses : sans conséquence autre que « non mesuré ». Ensemble des 216 événements : sans positive 41 → 18 (35), sans négative 49 → 20 (41), sans ampleur 90 → 59, sans document de veille relié 216 → 94.

### Familles (CQ)

| Branche | Évén. | Sans conséquence positive : avant → après (hors « non mesuré ») | Sans négative : avant → après (hors « non mesuré ») | Sans ampleur affichée | Sans document de veille relié (après ; avant : tous) | Score d’incomplétude |
|---|---|---|---|---|---|---|
| CQ-CONTROLE Contrôle des systèmes d’IA | 19 | 6 → 4 (6) | 3 → 0 (2) | 14 → 6 | 5 | 0.202 → 0.088 |
| CQ-EDUCATION Éducation et compétences | 31 | 7 → 2 (4) | 9 → 0 (6) | 11 → 8 | 8 | 0.145 → 0.054 |
| CQ-EMPLOI Emploi et travail | 63 | 9 → 5 (5) | 17 → 5 (13) | 25 → 15 | 22 | 0.138 → 0.069 |
| CQ-FINANCE Finance et stabilité financière | 11 | 4 → 3 (3) | 0 → 0 (0) | 5 → 3 | 3 | 0.136 → 0.091 |
| CQ-INDUSTRIE Industrie et production | 21 | 5 → 2 (5) | 8 → 7 (8) | 7 → 7 | 18 | 0.159 → 0.127 |
| CQ-LIENS Liens sociaux | 11 | 2 → 0 (2) | 4 → 0 (4) | 8 → 2 | 4 | 0.212 → 0.03 |
| CQ-ORGANISATIONS Organisations, concurrence et dépendances | 69 | 8 → 6 (6) | 22 → 15 (19) | 41 → 29 | 41 | 0.174 → 0.123 |
| CQ-POPULATION Population, territoires et générations | 14 | 3 → 0 (3) | 5 → 0 (5) | 5 → 4 | 6 | 0.155 → 0.048 |
| CQ-POUVOIR Pouvoir, information et surveillance | 43 | 6 → 4 (5) | 11 → 5 (9) | 24 → 17 | 22 | 0.159 → 0.101 |
| CQ-RESSOURCES Ressources et énergie | 14 | 1 → 0 (1) | 1 → 1 (1) | 5 → 4 | 7 | 0.083 → 0.06 |
| CQ-REVENUS Revenus et partage de la valeur | 34 | 2 → 2 (2) | 7 → 6 (7) | 14 → 10 | 18 | 0.118 → 0.093 |
| CQ-SANTE Santé | 8 | 2 → 0 (2) | 1 → 0 (1) | 4 → 2 | 3 | 0.146 → 0.042 |
| CQ-SCIENCES Sciences et découverte | 8 | 1 → 0 (1) | 3 → 0 (1) | 4 → 4 | 3 | 0.167 → 0.083 |
| CQ-SERVICES Services rendus aux usagers et aux clients | 34 | 8 → 0 (7) | 10 → 0 (9) | 14 → 10 | 14 | 0.157 → 0.049 |
| CQ-STABILITE Stabilité et résilience | 12 | 6 → 6 (6) | 3 → 2 (2) | 5 → 5 | 6 | 0.194 → 0.181 |

### Fonctions (FN)

| Branche | Évén. | Sans conséquence positive : avant → après (hors « non mesuré ») | Sans négative : avant → après (hors « non mesuré ») | Sans ampleur affichée | Sans document de veille relié (après ; avant : tous) | Score d’incomplétude |
|---|---|---|---|---|---|---|
| FN-ACHATS Achats | 15 | 0 → 0 (0) | 4 → 4 (4) | 8 → 7 | 9 | 0.133 → 0.122 |
| FN-ADMINISTRATION Administration et secrétariat | 15 | 2 → 0 (1) | 4 → 1 (3) | 8 → 7 | 4 | 0.156 → 0.089 |
| FN-COMMERCIAL Commercial et vente | 14 | 2 → 2 (2) | 1 → 1 (1) | 5 → 4 | 7 | 0.095 → 0.083 |
| FN-DIRECTION Direction | 20 | 1 → 1 (1) | 3 → 3 (3) | 7 → 3 | 5 | 0.1 → 0.067 |
| FN-FINANCE-COMPTA Finance et comptabilité | 15 | 1 → 1 (1) | 1 → 1 (1) | 7 → 7 | 7 | 0.1 → 0.1 |
| FN-INFORMATIQUE Informatique | 20 | 5 → 4 (4) | 2 → 2 (2) | 8 → 5 | 3 | 0.125 → 0.092 |
| FN-JURIDIQUE Juridique | 14 | 1 → 0 (0) | 3 → 0 (3) | 10 → 8 | 6 | 0.167 → 0.095 |
| FN-LOGISTIQUE Logistique | 13 | 2 → 2 (2) | 3 → 3 (3) | 5 → 4 | 10 | 0.128 → 0.115 |
| FN-MARKETING Marketing et communication | 19 | 2 → 2 (2) | 2 → 2 (2) | 6 → 4 | 6 | 0.088 → 0.07 |
| FN-PRODUCTION Production et opérations | 17 | 2 → 0 (2) | 5 → 4 (5) | 6 → 5 | 10 | 0.127 → 0.088 |
| FN-RH Ressources humaines et recrutement | 16 | 0 → 0 (0) | 5 → 0 (3) | 10 → 5 | 1 | 0.156 → 0.052 |
| FN-SERVICE-CLIENT Service client | 18 | 2 → 1 (2) | 3 → 0 (3) | 9 → 6 | 6 | 0.13 → 0.065 |

Branches toujours faibles : CQ-STABILITE (6 événements sans conséquence positive, presque rien de neuf), CQ-INDUSTRIE et CQ-REVENUS (peu de documents reliés), FN-ACHATS, FN-LOGISTIQUE, FN-FINANCE-COMPTA (inchangées ou presque).

## Alertes

- **EVT-STA-B1** (un hôpital paralysé au moins deux semaines avant fin 2027, 85 %) : cyberattaque du CHU de la Guadeloupe le 21/11/2026, plan blanc, 12 à 13 jours de crise documentés au 4/12 (CHU et ARS). Lien de mesure directe ajouté (REF-VEI-D-2026-12-05-01 et -02) avec la note « réalisation probable, à confirmer quand 14 jours de mode dégradé seront attestés ». Statut et estimation inchangés.
- **EVP-PAS1-E1** (accord-cadre IA de la fonction publique) : signataires à 40,52 % des suffrages, négociation close le 1/12/2026 ; seuil de majorité non atteint (écart 9,48 points, ampleurs ajoutées). EVP-PAS2-E1 perd le même véhicule (registre prévu par le projet v5). Statut inchangé.
- **EVT-AUT-C3** (« les progrès plafonnent », 10 %) : la lettre de l’AISI (DOC-VEI-0274) cite un doublement METR à 3,6 mois et un horizon d’environ une semaine de travail, au-delà du seuil de 35 heures ; mais METR a cessé de mettre à jour sa page le 8/09/2026 : la série du critère pourrait ne plus être publiée. Même question pour EVT-AUT-A1 (seuil de 8 heures à 80 % extrapolé vers octobre 2026).

## Branches manquantes

Deux hypothèses de `contradictions.csv` n’ont aucun événement : « garder l’humain au centre de la décision » (le dernier mot à l’humain) et « les fonctions d’encadrement seront automatisées » (SC-023). Il manque un événement pour chacune.

## À décider par Clément

1. EVT-STA-B1 : passer à « constaté avant l’échéance » quand 14 jours de mode dégradé seront attestés (point CHU ou ARS suivant).
2. Rattacher ou non les 16 références nouvelles sans événement (aidants Drees 2022, projections Insee 2026, REF-VEI-0004-01) ; candidat : remplacer REF-LIE-AIDANTS-FEMMES-2015 dans la preuve E1135 et REF-LIE-AIDANTS-EMPLOI-2015 pour EVT-LIE-D1.
3. Créer une table de rattachement des contradictions aux événements (38 hypothèses, 65 liens prêts dans `lot-E/resultats/lot-E.json`).
4. Créer les deux événements manquants ci-dessus.
5. Appliquer ou non les 8 précisions de note du lot E (indicateur J62, valeur provisoire, dénominateur IFR, champ de l’impôt, libellé CrowdStrike, année partielle StatCounter, chiffres de seconde main).
6. EVT-AUT-C3 et EVT-AUT-A1 : que faire si METR ne publie plus la série du critère.
7. Propager la correction Dartmouth dans la phrase SC-128 de `documents_scenarios.csv` et `scenarios-top100.json` (puis `evaluate.py`).

## 2e vague (5/12, 8 h – 9 h) : branches les plus faibles

Lots G (stabilité, industrie, organisations, achats, logistique, production) et H (revenus, finance, pouvoir, contrôle, finance-comptabilité, juridique, informatique, commercial), sources primaires lues ce jour (CNIL, ANS-CaRE, Observatoire des délais de paiement, OIT, Conseil d'État, IFR, Observatoire de la sécurité des moyens de paiement, CNB-Viavoice, Insee Première 2079, Sénat). Intégrés par le même script (0 erreur) : 22 références, 13 liens, 15 conséquences sourcées, 15 ampleurs. Retirées par l'intégrateur : 19 ampleurs du lot H qui décrivaient le champ de l'événement et non l'effet de l'IA (gardées dans le lot, clé `ampleurs_retirees_par_integrateur`, à relire). Restent sans source : voir les bilans des lots G et H (positives de la baisse d'emploi dans les centres d'appels et l'infogérance, négatives des achats, loi résilience non promulguée).

## 3e vague (5/12, 11 h 30 – 12 h 30)

- Lot I : contradictions reliées aux événements (nouvelle table `contradictions_evenements.csv`, identifiant stable `CTR-…`) : 60 rattachements sur 36 contradictions et 23 événements, 5 écartés. Quatre contradictions restent sans événement (« le dernier mot à l'humain », « l'automatisation de l'encadrement », deux sur les travailleurs de la donnée) : trois événements manquent.
- Lot J : les 116 documents non reliés relus ; 32 repêchés (37 liens, dont le rapport du Sénat n° 949 sur l'empreinte environnementale de l'IA), 4 conséquences et 2 ampleurs sourcées ; 84 restent non reliés avec leur raison. Pièces absentes DOC-VEI-0104 et 0120 lues en ligne et déposées.
- Lot K : 10 événements sans document de veille en reçoivent un ; 11 références (Eurostat, Défenseur des droits), 6 conséquences sourcées ; 3 ampleurs calculées « à taux constant » retirées par l'intégrateur (hypothèses, pas des mesures).
- Lot L : 26 sources fragiles revérifiées dans leur source primaire : 9 conformes, 3 remplacées, 5 fausses ou d'un autre champ (E1028 inverse les profils Bpifrance ; E1024 porte sur les dirigeants, pas les entreprises ; signalements SignalConso + Bloctel cumulés ; M2A « environ 1500 GWh maximum »), 13 introuvables. Alertes d'estimation sans nouvelle probabilité : EVT-ORG-A1 et EVT-EMP-T1 (pente surestimée possible), EVP-PCV4-D1 (rupture de série Bloctel).
