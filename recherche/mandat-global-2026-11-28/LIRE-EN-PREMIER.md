# Mandat global — à lire en premier

28 novembre 2026. Proposition consultative. Rien n’est modifié : ni le site, ni le dépôt, ni les 216 événements, ni aucune probabilité. Aucune définition n’est adoptée.

## État d’avancement

**Ce lot couvre les cinq étapes à des profondeurs inégales.** Il ne faut pas le lire comme un mandat achevé : toutes les cases ont reçu un examen, pas toutes une lecture des sources.

| Étape | Prévu | Fait | Profondeur |
|---|---|---|---|
| 1. Audit du référentiel | 216 événements | 216 | 177 nouveaux : titre, définition et grandeurs relus un à un, valeurs contrôlées aux repères par programme ; sources non relues dans leur contexte, sauf pour 46 événements approfondis |
| 2. Conséquences approfondies | jusqu’à 42 | 51, dont 12 reprises | 39 nouvelles, par lecture déléguée, dans 13 thématiques sur 13 hors emploi |
| 3. Acteurs, Québec et Canada, pratiques | pour ces conséquences | 239 lignes d’acteurs ; 43 pratiques classées par dimension | acteurs typés pour les fiches nouvelles ; apports québécois et canadiens examinés par thématique, sans recherche nouvelle |
| 4. Chemins de bout en bout | 14 thématiques | 14 fichiers | assemblés par programme à partir du référentiel et de l’audit ; lecture rédigée pour 14 thématiques |
| 5. Ensemble prêt à intégrer | un ZIP | ce ZIP | tables reliées, contrôles rejouables |

## Résultats nouveaux

### Presque aucune grandeur du référentiel ne mesure un effet de l’IA

Sur les 190 grandeurs des 216 événements :

| Rôle réel | Nombre |
|---|---|
| contexte | 63 |
| simulation conditionnelle | 42 |
| seuil de l’événement | 35 |
| effet observé | 19 |
| taux d’adoption | 13 |
| coût ou ressource mobilisée | 9 |
| population concernée ou exposée | 8 |
| estimation publiée d’un effet | 1 |

- Les « effets observés » sont des variations constatées, toutes causes confondues.
- La seule estimation publiée d’un effet attribué à l’IA est celle d’une étude étrangère sur le dépistage, non transposée à la France.
- Pour 191 événements sur 216, la présentation proposée dit « ampleur de l’effet non établie ». Ce n’est pas un effet nul : c’est une absence de mesure.
- Traitements proposés : 13 grandeurs à masquer, 27 à requalifier, les autres à garder en détail.

### Ce que les événements mesurent

| Lien avec l’IA | Événements |
|---|---|
| par construction : l’événement porte sur l’IA elle-même | 80 |
| indicateur toutes causes : la part de l’IA n’est pas mesurée | 53 |
| sans objet : décision, règle ou indicateur de contexte | 52 |
| partagée ou discutée | 25 |
| déclarée par les répondants | 6 |

Un quart environ des événements suit un indicateur toutes causes : y lire un effet de l’IA serait une erreur d’interprétation.

### Signalements

- les sources ne mesurent pas l’effet de l’IA : 43
- grandeur fragile (lecture déléguée) : 24
- autre (lecture déléguée) : 24
- titre qui surinterprète la définition : 14
- titre qui surinterprète (lecture déléguée) : 12
- source qui ne mesure pas l'objet (lecture déléguée) : 11
- source qui ne mesure pas l’objet (lecture déléguée) : 7
- doublon ou recouvrement possible : 3

Les titres signalés ne sont pas réécrits : c’est un choix éditorial, listé dans `audit/CORRECTIONS-PRESENTATION.csv`.

### Pratiques

Sur 43 pratiques, 33 n’ont aucune mesure d’efficacité réelle au registre. Les relier à un scénario ne prouve pas leur efficacité (`tables/PRATIQUES-DIMENSIONS.csv`).

### Durées

Sur 51 fiches, la durée des effets est « inconnue » pour 50. Aucune durée n’a été inventée.

## Contrôles et limites de la vérification

- **Valeurs aux repères** (présence seulement) : 384 références avec repère retrouvé et valeur présente ; 95 avec la valeur présente ailleurs dans la pièce ; 135 non retrouvées par programme ; 204 hors du registre des sources, non contrôlées.
- **Citations des fiches nouvelles** : 339 sur 339 retrouvées par programme dans les pièces.
- **Lectures déléguées** : faites par un autre modèle du même fournisseur, sur mes consignes. Ce n’est pas une validation indépendante. J’ai relu un échantillon de leurs fiches, pas toutes.
- **Sens** : aucun contrôle automatique. Classements, statuts et choix des conséquences sont des jugements de lecture.
- **Présentations courtes des 177 événements** : produites par règle à partir du référentiel, puis relues en liste. L’« indicateur actuel » reprend la première donnée de référence de l’événement : à relire avant affichage.

## Ce qui n’a pas été fait

- Lecture des sources dans leur contexte pour les événements non approfondis.
- Relecture des preuves qualitatives du socle rattachées aux 177 événements (références « hors registre »).
- Recherche nouvelle sur le Québec et le Canada : seuls les apports déjà réunis ont été examinés.
- Titulaires des fonctions : aucun nom nouveau n’a été vérifié ; les fiches gardent les rôles.
- Étude du ministère du Travail sur les semaines de moins de cinq jours : le site de son service statistique impose une vérification humaine, fichiers compris. Trois sources secondaires concordent (étude de juillet 2024, données de 2022). Il faudrait que le fichier soit fourni.
- Vérification de l’affichage réel : je n’ai vu ni le site ni le dépôt.

## Arbitrages

Aucune proposition nouvelle ne change une définition. Les trois fiches d’arbitrage du lot précédent restent valables et ne sont pas rééditées. S’y ajoutent des choix éditoriaux, sans effet sur les estimations : les titres signalés, et les recouvrements entre événements (`audit/SIGNALEMENTS.csv`).

## Ordre de reprise

1. `points-de-reprise/` : les trois fichiers reçus, inchangés.
2. `methode/construire.py` reconstruit tout ; il demande le corpus des archives antérieures et les sorties de `lectures-deleguees/`.
3. Pour compléter une thématique : appliquer `lectures-deleguees/BRIEF-APPROFONDISSEMENT.md`, déposer le fichier produit, relancer l’assemblage.
4. Pour approfondir un événement : `audit/RELECTURE-REFERENCES.csv` donne la pièce et la ligne de chaque référence.

## Où lire

- `chemins/` : une lecture horizontale par thématique.
- `fiches/` : 51 fiches.
- `audit/` : événements, grandeurs, signalements, références, corrections de présentation.
- `tables/` : conséquences, ampleurs, horizons et durées, acteurs et leviers, énoncés, passages, liens typés, pratiques.
- `integration/mandat_global.json`, `DICTIONNAIRE.md`, `JOURNAL.md`.
- `python3 rejouer.py` : contrôles de présence, de calcul et de cohérence.
