# Ampleur des conséquences dans les trois parcours — synthèse (lot consolidé)

Ce lot remplace le lot CONSEQUENCES livré plus tôt le 28 novembre 2026. Il y ajoute la relecture des pièces des 31 événements non prioritaires. Les douze fiches prioritaires sont conservées telles quelles.

28 novembre 2026. Proposition consultative. Rien n’est modifié : ni le site, ni le dépôt, ni les 216 événements de référence, ni aucune probabilité. La définition EVT-EMP-B3-V2 reste proposée, sans seuil ni probabilité.

## Ce qui a été fait

- **43 événements** identifiés dans les trois parcours : les 34 de l’export `MESURES-A-RELIRE.json` et 9 présents dans la copie de travail des parcours mais absents de l’export. Ces neuf événements existent dans le référentiel mais ne figurent pas dans les parcours actuellement affichés ; ils restent marqués « hors export ».
- **49 grandeurs** classées une à une (`audit/AUDIT-GRANDEURS.csv`) ; 17 événements n’affichent aucune grandeur.
- **12 conséquences prioritaires** documentées, quatre par parcours (`fiches/`).
- Pour chaque événement, une proposition d’affichage (`audit/CORRECTIONS-INTERFACE.csv`) et, pour 22 grandeurs, un avant/après motivé (`audit/JOURNAL-AVANT-APRES.csv`).

## Le constat principal

Presque aucun chiffre affiché ne mesure un effet.

| Rôle réel de la grandeur | Nombre |
|---|---|
| simulation conditionnelle (un taux supposé appliqué à un stock) | 16 |
| seuil de l’événement traduit en effectif | 10 |
| contexte | 10 |
| population concernée ou exposée | 4 |
| coût ou ressource mobilisée | 4 |
| taux d’adoption | 3 |
| effet observé (toutes causes) | 2 |
| estimation publiée d’un effet attribué à l’IA | 0 |

Les deux effets observés sont des variations d’effectifs toutes causes confondues, toutes deux hors export : 14 700 salariés de moins dans les services informatiques entre 2023 et 2025, et 129 500 informaticiens de plus entre 2021 et 2025. La proposition ajoute un troisième constat du même type pour les employés administratifs. Aucune grandeur affichée n’isole la part de l’IA.

Conséquence pour l’affichage : pour **34 événements sur 43**, la proposition est d’écrire « ampleur de l’effet non établie », accompagnée quand c’est possible d’un constat ou d’un contexte présenté comme tel. Ce n’est pas un zéro : c’est une absence de mesure.

## Valeurs à retirer de l’affichage (10)

| Événement | Valeur affichée | Motif |
|---|---|---|
| EVT-EMP-A1 | 51 800 entrées nettes en moins, cumul 2027-2030 | prolonge sur quatre ans un écart mensuel de mars 2026 et lui applique une part d’IA sans source |
| EVT-EMP-A6 | 2 750 et 5 510 postes par an | taux américain de source secondaire appliqué aux suppressions françaises |
| EVT-EMP-T2 | 1 160 milliers « d’emplois moyens » | du temps déclaré gagné dans la zone euro converti en emplois français |
| EVT-EMP-A8 | 1 990 milliers de personnes déplacées | transposition d’une projection américaine |
| EVT-EMP-B3 | 0 % des accords | arrondi d’un comptage par titre ; remplacé par l’observation du 28 novembre |
| EVT-EMP-B5 | 1 point de valeur ajoutée | illustration sans source |
| EVP-PAS2-D1 | 119 000 euros par emploi | coût de 2017-2024 divisé par un objectif de 2025-2027 |
| EVT-EMP-C3 | 8 euros par personne | annonce de 80 millions d’euros sans pièce au registre (ajout de la relecture) |
| EVT-EMP-A9 | 70 138 auto-entrepreneurs de l’informatique | population étrangère à la définition de l’événement (ajout de la relecture) |

## Valeurs à requalifier (12) — exemples

- **EVT-EMP-A1** : « 32 400 mouvements par an » devient « embauches en CDI des 21-29 ans dans les métiers les plus exposés : environ 28 % sous leur niveau de novembre 2022, contre environ 8 % dans les moins exposés ». L’étude est descriptive ; ses auteurs n’attribuent pas l’écart à l’IA.
- **EVT-EMP-A3** : le seuil « 114 000 personnes si −5 % » cède la première place au constat : 2,28 millions en 2025, 7 % de moins qu’en 2022, toutes causes.
- **EVP-PD4-A1** : le rapport « 6,44 fois » devient deux taux d’adoption (4 % et 29 %).
- **EVP-PD1-A1** : « 141 000 sociétés » devient « 57 % des dirigeants interrogés ».
- **EVT-EMP-A7** : le dénominateur passe des trois versants (6,06 millions) à l’État seul (2,58 millions d’agents).
- **EVT-POP-B1** : « 1,06 euro par personne » devient les crédits (40 puis 13,8 millions d’euros) et les postes annoncés.

## Les douze conséquences prioritaires

| Fiche | Événement | Ce que l’on peut dire | Ce qui reste inconnu |
|---|---|---|---|
| CSQ-EMP-01 | EVT-EMP-A1 | recul plus marqué des embauches de jeunes en CDI dans les métiers exposés | personnes, cause, durée, devenir |
| CSQ-EMP-02 | EVT-EMP-A3 | 2,28 millions d’employés administratifs, −7 % depuis 2022 ; sept sur dix sont des femmes | part de l’IA |
| CSQ-EMP-03 | EVT-EMP-A6 | au moins douze accords de départs citent l’IA | postes, départs effectifs, causalité |
| CSQ-EMP-04 | EVT-EMP-T2 | des gains déclarés ; quelques minutes mesurées sur deux tâches | temps réellement gagné en France |
| CSQ-PIL-01 | EVP-PD4-A1 | adoption six fois plus faible dans les petites entreprises | tout effet de l’outil |
| CSQ-PIL-02 | EVP-PD1-A1 | 57 % des dirigeants interrogés sans stratégie | effet d’une stratégie |
| CSQ-PIL-03 | EVP-PRR4-D1 | suivi par logiciel largement déclaré par les managers | salariés suivis en France, part d’IA, effets |
| CSQ-PIL-04 | EVP-PD5-A1 | un quart des grandes entreprises ; un essai défavorable hors du domaine de l’outil | décisions et personnes visées, taux d’erreur |
| CSQ-SER-01 | EVT-EMP-C4, EVP-PAS2-D1 | gains estimés à 120 millions d’euros pour 108 de coûts ; pas de baisse nette d’effectifs | postes réaffectés, effet pour les usagers |
| CSQ-SER-02 | EVT-EMP-A7 | aucune suppression rattachée à l’IA dans le texte lu du budget pour 2027 | suppressions futures |
| CSQ-SER-03 | EVT-POP-B1 | crédits de 40 à 13,8 millions d’euros | personnes non accompagnées |
| CSQ-SER-04 | EVP-PSC3-A1 | assistant expérimenté dans 48 structures, non généralisé | taux d’erreur, temps gagné |

Dans chaque fiche, la durée des effets est écrite « inconnue » : aucune source ne la donne. Aucune borne ni sensibilité n’est proposée, faute de construction justifiable.

## Ce qui est nouveau par rapport au corpus

- Répartition par sexe des employés de type administratif (Eurostat, complément du 28 novembre).
- Lecture intégrale du rapport de la Cour des comptes sur l’IA chez l’opérateur de l’emploi : la comparaison juste est 120 millions de gains estimés pour 108 millions de coûts.
- Le projet de loi de finances pour 2027 invoque des « gains de productivité permis par l’IA » sans nombre de postes.
- Le décompte des accords du 28 novembre donne un constat pour EVT-EMP-A6 et EVT-EMP-B3.

## Corrections d’événements proposées séparément

Seize propositions datées, non appliquées, dans `propositions/` (huit du premier lot, huit issues de la relecture). Les deux plus nettes : « en cours depuis 2021 » est inexact pour EVT-EMP-A3 (le point haut est en 2022) ; « jeunes diplômés » et « pas de licenciements » ne sont pas mesurés par l’étude citée pour EVT-EMP-A1.

## Comment lire le paquet

1. `SYNTHESE.md` (ce document), puis `fiches/FICHES-PRIORITAIRES.md`.
2. `audit/` : les trois tables. `integration/` : les mêmes en JSON et CSV, identifiants conservés.
3. `audit/RELECTURE-PIECES.csv`, `CONTRADICTIONS.csv`, `BLOCAGES.csv`, `JOURNAL-DES-CHANGEMENTS.csv` : la relecture des 31 événements.
3 bis. `sources/` : codes du registre, 303 passages, pièces incluses, pièces non incluses avec adresse.
4. `calculs/` : 40 calculs rejouables. `LIMITES.md`, `CONTROLES.md`, `ETAT-ET-PIECES-ABSENTES.md`.
5. `python3 rejouer.py` : contrôles autonomes.

## Relecture des 31 événements non prioritaires

**Ce qui a été relu.** Pour chaque référence chiffrée rattachée à ces événements, le passage au repère du registre et les lignes voisines, dans la pièce du corpus. La table `audit/RELECTURE-PIECES.csv` compte 154 références :

| Lecture effectuée | Références |
|---|---|
| passage au repère relu dans la pièce | 83 |
| preuve qualitative du socle, non relue dans ce lot (type de lecture repris du registre) | 42 |
| pièce non fournie (sources de l’extension « transparence ») | 20 |
| passage non retrouvé ou pièce absente | 9 |

Sur les 83 passages relus, la valeur du registre figure dans le passage pour 80 références ; pour les autres la vérification est sans objet (référence qualitative). Sept valeurs n’ont pas pu être retrouvées. Une valeur retrouvée établit que le texte la porte à cet endroit ; elle ne valide ni le champ, ni le rôle qu’on lui donne.

**Type d’accès aux pièces** : 45 textes intégraux présents au corpus (seul le passage a été relu), 77 extraits (tableaux de données, synthèses), 10 sources secondaires (presse, communiqués), 22 pièces inaccessibles ou absentes.

**Ce que la relecture change** (`audit/JOURNAL-DES-CHANGEMENTS.csv`, 56 lignes) :

- Pour onze événements définis par un indicateur, la carte peut afficher le **niveau actuel de l’indicateur et son seuil**, présentés comme tels, à côté de la mention « ampleur de l’effet non établie ». Exemples : chômage des sortants de formation, 16,6 % en 2025 pour un seuil de 18 % ; centres d’appels, 45 715 salariés fin 2025 pour un seuil de 36 572 ; cadres formés à l’IA, 29 % en 2026 pour un seuil de 50 %.
- **EVT-EMP-B2** : « 11,33 % des accords réduisent réellement la durée ou la rémunération » ne correspond pas à la source, qui dit que 133 accords sur 150 ne réduisent ni l’une ni l’autre.
- **EVT-EMP-C3** : l’annonce de 80 millions d’euros n’a pas de pièce au registre ; le quotient de 8 euros est à retirer.
- **EVT-EMP-A9** : l’événement est défini par un chiffre d’affaires moyen, alors que les grandeurs affichées sont des effectifs. L’indicateur se calcule sur le fichier : environ 5 190 euros au 4e trimestre 2025, 4 450 au 4e trimestre 2019, en euros courants.
- Aucun rôle de grandeur n’est renversé : les classements du premier lot sont confirmés pour les 44 autres grandeurs.

**Contradictions relevées** (`audit/CONTRADICTIONS.csv`, 17 lignes). Les plus nettes : le titre d’EVT-EMP-A5 renvoie au point haut de 2023 alors que la définition compare à fin 2025 ; le titre d’EVT-AUT-A2 parle de projets professionnels alors que la définition porte sur un test ; les références rattachées à EVP-PD4-B1 et à EVT-EDU-B3 ne mesurent pas l’événement.

**Blocages** (`audit/BLOCAGES.csv`, 8 lignes). Les sources des quatre propositions « transparence » ne sont ni dans le lot d’intégration ni dans le corpus : rien n’a pu être relu pour elles.
