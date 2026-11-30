# Mécanismes, acteurs et passages des 39 fiches : relecture directe

Lot du 29 novembre 2026. Il s'appuie sur deux lots, dont les archives étaient disponibles :

| Archive | Empreinte SHA-256 |
|---|---|
| `Bascule-IA-V13-LOT-CONSOLIDE-2026-11-28.zip` | `914dc0c0890d1939565c2ed324676c4349600c20c3b2aa4d333d201bff568270` |
| `Bascule-IA-V13-REVUE-EVENEMENTS-ET-FICHES-2026-11-28.zip` | `4007634bb55f1f1f053020467b746f61f6e4825a2e62c71da7d1af84f6567f44` |

Aucune pièce citée par les fiches ne manquait : les 162 pièces sont jointes. Rien n'est appliqué au site ni au dépôt. Aucune définition, probabilité, état ou historique n'est touché.

## Ce que j'ai fait, fiche par fiche

Pour chacune des 39 fiches, j'ai lu moi-même le mécanisme, les énoncés, les acteurs et chacun des 339 passages dans sa pièce. J'ai ensuite :

- découpé le mécanisme en liens et qualifié chaque lien (167 liens) ;
- rattaché chaque acteur à un lien et qualifié son pouvoir (203 lignes) ;
- jugé, pour chaque passage, si la fiche en tire ce qu'il dit, et noté sa portée (pays, période, population).

**Limite de cette lecture.** J'ai lu chaque passage dans sa ligne, avec une fenêtre d'environ 400 caractères ; pour les douze premières fiches, avec une à deux lignes de contexte. Je n'ai pas relu les paragraphes entiers ni les documents. Les champs « bénéficiaires », « pénalisés », « signaux » et « compléments » n'ont pas été relus dans cette passe. Je suis le système qui a produit ces fiches : cette relecture n'est pas une validation indépendante.

## Résultats

**1. Les conséquences sont souvent écrites plus fermement que leur preuve.** 33 corrections portent sur 24 fiches (32 établies, 1 en arbitrage) ; 14 touchent le champ « conséquence », celui qui s'affiche. Exemples : un robot en essai présenté comme déjà en service ; une panne d'un million de personnes écrite au présent alors qu'aucun précédent ne l'atteint ; des personnes qui « suivent les conseils » d'un assistant quand la pièce mesure seulement qu'elles l'interrogent.

**2. Près de la moitié des liens ne sont pas prouvés.** Sur 167 liens : 49 hypothèses, 27 mécanismes théoriques, 14 conditions, 41 associations observées, 36 causalités étayées. Parmi ces dernières, beaucoup reposent sur un seul cas ou sur une étude étrangère. Dans presque toutes les fiches, le lien qui porte la conséquence pour la France est une hypothèse.

**3. La table des acteurs demande une reprise.** 98 lignes conformes, 62 à corriger, 43 à préciser. Quatre défauts reviennent :
- des services qui mesurent ou conseillent classés « contrôle » ;
- des personnes affectées classées « recours » ou « représentation » ;
- un pouvoir attribué à une fonction (rapporteur, président de commission, membre de la Commission, filiale) alors qu'il appartient à une institution ;
- des groupes dits « sans représentation » alors que des organisations les représentent.

**4. Les passages tiennent, à deux exceptions.** 339 citations retrouvées dans les pièces jointes ; 314 interprétations conformes, 22 à préciser, 1 non relue en contexte, 2 en écart :
- santé mentale des jeunes : la fiche dit « près de la moitié », la pièce dit 33 % ;
- raccordement électrique : un passage porte sur le stockage, pas sur les centres de données, et restait dans la fiche.

**5. Une de mes corrections précédentes était fausse.** J'avais retiré la baisse de 13 % des valeurs technologiques au motif qu'elle n'était pas recalculable. Elle est publiée par la banque centrale britannique, dans un passage de la fiche. La correction est révisée : le chiffre est gardé, daté et attribué. Les trois autres corrections du 28 novembre sont conservées telles quelles.

**6. Sources moins indépendantes qu'il n'y paraît.** Pour 22 fiches, plusieurs passages viennent d’un même document ou d’une seule source d’origine ; voir `sources/INDEPENDANCE-DES-SOURCES.csv`.

## Les 216 définitions contre les faits antérieurs

J'ai repassé les 216 définitions, avec leur seuil, leur échéance et le niveau actuel connu. Fichier : `definitions-216/FAITS-ANTERIEURS.csv` (23 événements : les 14 du lot de revue et 9 nouveaux).

Aucun événement n'est réalisé au sens strict de sa définition. Parmi les neuf nouveaux cas :
- deux seuils sont déjà dépassés aujourd'hui (difficultés de recrutement des aides à domicile : 62,3 % pour un seuil de 60 % ; déficit de la branche maladie : 15,9 milliards pour un seuil de 10) ;
- un seuil est presque atteint (visites des sites d'information : environ −20 % dès octobre 2026) ;
- deux événements ont un antécédent à afficher (modèle non diffusé en avril 2026 ; navettes autonomes déjà expérimentées) ;
- trois sont des événements de maintien, vrais aujourd'hui par construction.

Limite : je compare aux pièces dont je dispose, pas à l'actualité postérieure à leur collecte.

## Ce qui reste ouvert

- 84 lacunes (`lacunes-et-arbitrages/LACUNES.csv`), dont 33 acteurs absents et 42 données absentes des pièces.
- 6 arbitrages (`lacunes-et-arbitrages/ARBITRAGES.csv`), chacun avec une solution recommandée et un traitement provisoire.
- 11 recherches ciblées, toutes dans les pièces disponibles (`RECHERCHES-CIBLEES.csv`) : 7 ont abouti, 4 non. **Je n'ai fait aucune recherche hors des pièces dans cette session** : les lacunes qui demandent une source nouvelle restent à traiter.

## Contenu du lot

| Élément demandé | Fichier |
|---|---|
| Synthèse | `SYNTHESE.md` |
| 39 fiches consolidées | `fiches/FICHES-CONSOLIDEES.json` |
| Corrections | `corrections/CORRECTIONS.csv` et `.json` |
| Mécanismes et liens | `mecanismes/LIENS.csv` |
| Acteurs par maillon | `acteurs/ACTEURS-PAR-MAILLON.csv` |
| Sources et passages | `sources/PASSAGES.csv`, `sources/pieces/` |
| Lacunes et arbitrages | `lacunes-et-arbitrages/` |
| Journal avant/après | `corrections/JOURNAL-AVANT-APRES.csv` |
| Reprise | `REPRISE.md` |
| Contrôles | `rejouer.py`, `controles/RESULTAT.txt` |

Les corrections de la table des acteurs sont dans `ACTEURS-PAR-MAILLON.csv` : colonnes « au lot consolidé » (avant) et « retenu » (après).

## Pour l'intégration

Dans `FICHES-CONSOLIDEES.json`, les 32 corrections établies sont appliquées ; la correction en arbitrage ne l'est pas. Chaque fiche porte en plus ses liens, le rôle et le pouvoir retenus pour chaque acteur, le verdict de chaque passage, ses lacunes et la liste des corrections appliquées.

La seconde passe, sur les textes et chiffres réellement affichés, n'est pas faite : elle demande l'export du rendu.
