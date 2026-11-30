# Mandat Fable : un événement daté pour chaque chemin d'activité

29 novembre 2026. Mandat validé par Clément, à transmettre à Fable. Ni le site, ni le dépôt, ni les 216 événements de référence, ni aucune probabilité ne sont modifiés à cette étape.

## Pourquoi ce mandat

Dans la lecture par activité du référentiel V13, 119 des 181 chemins n'ont pas d'événement daté. Ils ont un résumé et une décision documentée, mais pas de seuil ni d'échéance, et donc pas de probabilité. Clément veut que tous les chemins soient complets. La présentation actuelle le signale par « chemin décrit, sans événement quantifié propre ».

Répartition des 119 chemins :
- **par nature :** 42 « la pratique se maintient », 23 « autre voie sans IA », 22 « délégation », 17 « retour en arrière », 15 « assistance » ;
- **par fonction :** entre 7 (Logistique) et 13 (Direction).

## Pièces jointes

- `chemins-sans-evenement.csv` : les 119 chemins, avec leur fonction, leur pratique, leur nature, leur résumé, qui décide, les arbitrages, les contraintes, les personnes non représentées, les événements transversaux et les scénarios rattachés.
- `EXEMPLE-COMPLET.md` : la pratique Direction › Stratégie traitée de bout en bout. C'est le modèle de format.
- `DICTIONNAIRE-DES-CHAMPS.csv` : les champs du référentiel.
- `02-METHODE-D-ESTIMATION.md` : la méthode d'estimation, utile pour l'étape 2.
- `benefices-risques-a-documenter.csv` : les événements dont un côté (bénéfices ou risques) manque ou dont des libellés ne sont pas relus, pour l'étape 3.

## Étape 1 : définir l'événement de chaque chemin

Pour chacun des 119 chemins :

1. **Événement observable** propre au chemin, rempli avec les champs `definition` du référentiel : titre, événement, territoire (la France en priorité), population, seuil, échéance, fenêtre, critère de constat et conditions.
2. **Source de constat** : l'enquête, le registre ou la statistique qui permettra de dire si l'événement s'est produit. S'il n'en existe pas, écrire « aucune source de constat identifiée » et proposer l'indicateur qui manque.
3. **Conséquences possibles**, positives et négatives, chacune avec sa population concernée. Ne jamais mettre d'étiquette globale positif ou négatif sur le chemin.
4. **Ampleur**, s'il existe une grandeur sourcée : qui, combien et quand, avec la nature de la grandeur (donnée observée, calcul, hypothèse). Sinon, écrire « ampleur non établie ».
5. **Sources**, avec leur nature et leurs limites, au format `sources` du référentiel.
6. **Acteurs**, en reprenant les codes existants quand c'est possible. Signaler les acteurs manquants sans inventer de titulaire.

## Étape 2 : estimer, une fois les définitions relues

Estimation centrale, fourchette de jugement, confiance, arguments pour et contre, signaux de révision, selon `02-METHODE-D-ESTIMATION.md`. Cette étape ne commence qu'après la relecture des définitions de l'étape 1.

## Étape 3 : poser les bénéfices et les risques possibles de chaque événement

Ajout du 29 novembre, après la remarque de Clément : on ne classe pas un événement en positif ou négatif quand les bénéfices et les risques ne sont pas mesurés. Les deux sont possibles et doivent être présentés comme des scénarios, côte à côte, chacun avec son statut de preuve.

- Le fichier `benefices-risques-a-documenter.csv` liste 129 événements : 41 sans aucun bénéfice possible documenté, 49 sans aucun risque possible documenté (dont 2 sans l'un ni l'autre), et ceux qui portent des libellés jamais relus (109 libellés au total).
- Pour chaque côté manquant, proposer des scénarios possibles si l'événement survient, avec la population touchée, le mécanisme, et un statut : « mesure citée » (avec la source) ou « non mesuré ». Un côté peut rester vide si rien d'honnête ne peut être dit : l'écrire et expliquer pourquoi.
- Pour chaque libellé non relu, donner son statut de preuve, comme dans `LIBELLES-DE-CONSEQUENCES.csv`.
- Une limite de connaissance (« ce que les chiffres ne disent pas ») n'est ni un bénéfice ni un risque : la ranger à part.
- Exemple fourni par Clément, à traiter comme son hypothèse et non comme un fait : en formation, un bénéfice possible est un apprentissage très personnalisé, adapté au rythme et à la façon de réfléchir de chacun ; des risques possibles sont l'isolement, la triche et la perte d'autonomie. Chercher ce qui est mesuré pour chacun de ces scénarios, et le dire quand rien ne l'est.

## Règles

- Un chemin peut rester sans événement s'il n'existe pas d'indicateur mesurable honnête. Le dire et expliquer pourquoi : c'est une réponse valable.
- Un événement transversal de la pratique ne peut pas servir d'événement propre. Un même événement ne peut pas servir à deux chemins de la même pratique.
- Les chemins « la pratique se maintient » et « autre voie sans IA » demandent aussi un événement mesurable, par exemple une part d'organisations qui n'utilisent pas l'IA pour cette pratique, ou la diffusion d'une méthode alternative.
- Les scénarios rattachés sont des pistes à auditer, pas des preuves.
- Distinguer partout les faits, les hypothèses et les jugements. Une donnée absente ne vaut pas zéro.

## Livraison attendue

- Un fichier JSON par lot de fonctions, ou un fichier unique, avec pour chaque chemin : `chemin`, `evenement_propose` (champs du référentiel), `consequences`, `ampleur`, `sources`, `acteurs`, ainsi que `statut` (« défini », « sans indicateur honnête » ou « à approfondir »).
- Une note de méthode qui dit ce qui a été lu dans les sources et ce qui ne l'a été que par lecture déléguée.
- Un tableau d'avancement par fonction.
- Pour l'étape 3 : un fichier avec, par événement, `benefices_possibles` et `risques_possibles` (libellé, population, mécanisme, `statut_de_preuve`, sources) et `limites`.

L'intégration au référentiel et à la présentation se fera ensuite, après la relecture de Clément.
