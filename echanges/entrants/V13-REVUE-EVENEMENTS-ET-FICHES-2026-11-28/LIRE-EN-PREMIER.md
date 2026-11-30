# Revue du 28 novembre 2026 : événements à traiter et relecture des fiches

Ce lot complète le lot consolidé du même jour. Il ne le remplace pas.
Rien n'est appliqué au site ni au dépôt. Aucune estimation, aucun état, aucun historique, aucune définition n'est modifié : chaque ligne propose un traitement et laisse la décision à l'éditeur.

## 1. Événements peut-être déjà réalisés ou mal bornés

Fichier : `evenements/EVENEMENTS-A-TRAITER.csv` (14 événements). Chaque ligne donne la définition recopiée, la chronologie datée, la pièce, la ligne, le passage exact, un ou deux traitements possibles et une recommandation.

**Aucun des 14 événements n'est réalisé au sens strict de sa définition.** Le risque est ailleurs : pour quatre d'entre eux, un fait antérieur à la fenêtre ressemble assez à l'événement pour qu'un lecteur croie lire une prévision sur un fait acquis.

| Événement | Fait antérieur | Traitement recommandé |
|---|---|---|
| EVT-POU-A3, vidéosurveillance algorithmique | Loi validée le 14 août 2026 : expérimentation reportée à fin 2030 et étendue à certains lieux | Garder l'événement pour une loi postérieure au 27 novembre 2026 ; afficher la loi d'août comme antécédent |
| EVT-SAN-A2, méthode d'évaluation en santé | Guide de 2023 et document de travail du 16 février 2026 | Ne compter qu'un document définitif présenté comme méthode d'évaluation ; afficher les antécédents |
| EVP-PFC2-E1, position de la profession de l'audit | Rapport de décembre 2024, connu par un article | Ne compter qu'un texte postérieur ; arbitrer si un simple rapport suffit |
| EVT-ORG-C2, prestataire critique | Liste du 18 novembre 2025 avec des fournisseurs de nuage qui éditent aussi des modèles | Préciser : désignation au titre des modèles d'IA |

EVT-POU-A3 est le cas le plus sérieux : la définition admet une loi qui « étend les usages », et la loi d'août 2026 le fait. Seule la date de début de fenêtre l'écarte. La date de promulgation n'est pas dans les pièces.

Six autres événements ont un seuil déjà atteint, déjà dépassé dans le passé ou égal au niveau actuel (EVT-FIN-D1, EVP-PCV4-D1, EVT-IND-A2, EVT-STA-C2, EVT-POU-D1, EVT-SAN-B1). Ils portent sur une année à venir et restent des prévisions ; il faut afficher le niveau actuel près du seuil. EVT-AUT-C3 dépend d'une mesure qui peut ne plus être publiée : l'issue serait alors « non vérifiable ».

Deux cas déjà connus ne sont pas repris : l'étude de l'autorité des marchés, constatée dans la référence, et l'évaluation de juin 2026, antérieure à la fenêtre.

**Limite.** Ces 14 événements viennent des écarts relevés par les contre-lectures et de ma propre lecture. Je n'ai pas repassé les 216 définitions une à une contre l'actualité : d'autres cas peuvent exister.

## 2. Issues multiples : une erreur de ma part, et un défaut d'affichage

Le lot consolidé disait que deux événements « à trois issues » n'avaient pas d'issues définies. **C'est faux.** Le référentiel les définit, avec une estimation par issue, pour 17 événements (42 issues). Fichier : `evenements/ISSUES-MULTIPLES.csv`, recopié sans changement.

Le défaut est d'affichage :

- le champ « seuil » ne dit que « trois issues exclusives » pour trois événements (EVT-VAL-A1, EVT-ORG-A2, EVT-EMP-A8) ;
- le pourcentage de tête est celui d'une seule issue, sans dire laquelle. Pour EVT-VAL-A1, 20 % est à la fois l'estimation de « l'écart s'accroît » et de « l'écart se réduit ». Pour EVT-EMP-A8, 15 % est celle de la baisse, alors que l'issue jugée la plus probable est la stabilité (55 %) ;
- pour EVT-ORG-A2, les bornes ne se touchent pas : rien n'est prévu entre 44 et 45 points, ni entre 35 et 36.

Recommandation : afficher les issues et leur estimation, jamais le seul pourcentage de tête. Je n'ai pas vérifié ce que le composant d'affichage du site montre aujourd'hui pour ces 17 événements.

## 3. Relecture directe des 39 fiches

Fichier : `fiches/RELECTURE-DIRECTE-39-FICHES.csv`. J'ai relu moi-même, pour chaque fiche, la conséquence, l'ampleur, les personnes touchées, le délai, la durée et le texte pour le lecteur. Je n'ai pas relu le mécanisme détaillé, les acteurs ni les passages.

Résultat : 4 corrections (`fiches/CORRECTIONS-DE-RELECTURE-DIRECTE.csv`), 35 fiches sans anomalie relevée.

- Autonomie : « aucune administration française n'est légalement chargée » va trop loin, un schéma gouvernemental existe.
- Finance : la baisse « d'environ 13 % » n'est pas recalculable, aucune série de cours n'est dans les pièces. Le chiffre est retiré du texte.
- Éducation : la rupture de classement des familles en 2025 doit figurer près de l'écart de dix points.
- Population : 43 286 est un niveau, pas une variation.

**Ce que cette relecture vaut.** Pour 6 fiches, j'ai recoupé une affirmation avec la pièce (`fiches/RECOUPEMENTS-A-LA-PIECE.csv`) ; 3 autres ont une correction. Pour les 30 restantes, j'ai jugé la cohérence et la prudence du texte, sans recouper leurs nombres avec les pièces. Ce n'est pas une validation indépendante.

## 4. Contrôles

`python rejouer.py` lance 11 contrôles sans rien d'externe : les pièces citées sont jointes dans `pieces/` (17 fichiers), et chaque passage y est relu. Les deux réserves sur le lot consolidé sont traitées dans `rectifications/RECTIFICATIONS-DU-LOT-CONSOLIDE.md`.

## 5. Décisions attendues

1. EVT-POU-A3 : garder tel quel avec l'antécédent affiché, ou ouvrir une version limitée à la pérennisation.
2. EVP-PFC2-E1 et EVT-ORG-C2 : préciser à l'affichage seulement, ou ouvrir une version de la définition.
3. EVT-ORG-A2 : fermer ou non les deux intervalles non couverts.
4. Pourcentage de tête des événements à issues multiples : quelle issue l'accueil et les cartes montrent.
