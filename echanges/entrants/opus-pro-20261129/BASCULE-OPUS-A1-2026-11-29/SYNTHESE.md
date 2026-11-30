# Bloc A1 — Confrontation du rendu affiché aux tables (29 novembre 2026)

**Avertissement.** Ce lot est produit par un modèle Claude (Opus). Il contrôle en partie des tables produites par d'autres modèles Claude, et en partie mes propres lots antérieurs de cette conversation : ma lecture ne vaut pas validation indépendante.

Rien n'est appliqué : toutes les corrections sont des propositions pour l'intégrateur.

## Pièce contrôlée

- `RENDU-AFFICHE.json`, SHA-256 `047fd6e0335d9d7a774dbc3a269c91443dd65cb6ab7e09c38930e152b171da73` ; rendu local du 29 novembre 2026, commit `3d66de4`, référentiel `2c6b62b1…` ; manifeste de l'archive vérifié (44 fichiers, aucun écart).
- Ce n'est pas le JSON annoncé plus tôt (`30c4bee9…`) : c'est un relevé plus récent, à jour des corrections du 29 novembre selon le mandat. Aucune erreur JavaScript n'est relevée dans la pièce.
- Rendu local seulement ; l'aperçu hébergé n'est pas contrôlé.

## Ce qui concorde (contrôle par programme, texte normalisé)

`CONTROLES-CONCORDANTS.csv`. Pour les 216 événements : 216 états, 215 valeurs centrales, fourchettes, confiances et cartes ; les 42 issues ou seuils. Pour les 39 fiches (46 affichages) : bénéficiaires, personnes pénalisées, statuts de preuve, limites, inconnues, indépendance des sources, ampleur, part de l'IA, réversibilité, 91 lacunes, 196 maillons, 214 acteurs désignés, les 4 passages complémentaires. Les 30 noms ramenés au rôle seul ne sont plus affichés, sauf un. L'événement sans estimation active (EVP-PD1-E1) n'affiche pas de pourcentage.

## Écarts

`ECARTS-RENDU-A1.csv` : 51 lignes, dont certaines regroupent des centaines d'occurrences.

| Catégorie | Lignes | Contenu |
|---|---|---|
| Erreur trompeuse | 13 | 1 nom affiché malgré « rôle seul » ; mention « vérifiée le 2026-11-27 » sur 426 noms ; la même mention sur 354 blocs sans nom ; 9 faits ou arguments affichés que les pièces contredisent ; 1 événement peut-être réalisé (EVT-POU-A3) |
| Obstacle de lecture | 33 | 25 acteurs de fiche sans désignation ; 2 gabarits de mention cassés (119 blocs) ; champs internes de l'historique (220) ; formules brutes (168) ; 3 passages en langage d'édition ; colonne étroite sur téléphone |
| Préférence | 5 | coquille ; 31 conséquences et 2 titres de présentation absents du référentiel ; identifiants affichés |

## Les erreurs trompeuses à corriger avant publication

1. **Mention de vérification des noms (426 blocs).** « Identité selon le dossier, vérifiée le 2026-11-27 » présente la date de saisie au registre comme une vérification. Le contrôle réel date du 29 novembre, par programme, et ne dit rien du maintien en fonction. 118 de ces noms n'ont pour source que le site de l'organisation. Texte proposé bloc par bloc : `NOMS-AFFICHES-ET-MENTION.csv`.
2. **La même mention sur 354 blocs sans nom**, dont 155 qui disent « titulaire non vérifié » juste au-dessus : contradiction à supprimer.
3. **EVT-VAL-C1** : une liste de parlementaires est affichée alors que le traitement propose le rôle seul.
4. **Neuf textes de fond** contredits par les pièces, dont EVT-SAN-B1 (« 4,1 en 2024 » : le tableau de la source donne 4,28, pour un seuil de 4,3) et EVT-EDU-C2 (20 millions d'euros affichés comme « donnée observée », absents de la pièce).
5. **EVT-POU-A3** affiché « futur, 55 % » alors que la loi n° 2026-798 du 18 août 2026 paraît réaliser l'événement. Décision réservée à Clément ; je ne propose aucune modification.

## Limites

- Comparaison par programme sur le texte normalisé : un écart de mise en forme peut passer pour une concordance. Je n'ai lu en entier qu'une partie des détails ; les écarts de fond (T4) viennent des constats déjà établis sur pièces dans les lots précédents.
- Deux captures sur dix-huit ont été regardées.
- Les fiches sont comparées à `FICHES-EFFECTIVEMENT-INTEGREES.json`, que je tiens de la reprise de l'étape 3 ; cette table n'était pas dans l'archive du mandat.
- Les conséquences et titres de présentation (P2, P3) viennent d'un fichier de corrections du 28 novembre : ils ne sont pas faux, mais le référentiel ne les porte pas.
