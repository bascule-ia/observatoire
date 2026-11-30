# Clôture documentaire : étape 3

29 novembre 2026, troisième session. Lot cumulatif : il contient les étapes 1 et 2 (synthèse précédente dans `SYNTHESE-ETAPES-1-ET-2.md`) et ajoute la relecture des références des 82 événements restants et la réconciliation arithmétique.

Paquet reçu : `Bascule-IA-REPRISE-FABLE-ETAPE-3-2026-11-29.zip`, SHA-256 `17aa4ada70c8c5f65abe5e59c6e04612807c27306b07710ed3c45f83557b2a1d`, 14 fichiers ; les 13 empreintes de son manifeste sont conformes. Rien n'est appliqué au site ni au dépôt. Aucune définition, probabilité, seuil ou état n'est modifié.

## 1. Références des 82 événements

Périmètre : 8 événements de valeur, 7 d'organisations, 67 de pratiques ; 211 références distinctes (celles des formules et celles listées comme données de référence de l'événement).

Pour chaque référence, `references-82/REFERENCES-RELUES.csv` donne un repère portable : pièce jointe et son empreinte, numéro de ligne, citation exacte (la ligne), paragraphe utile (lignes voisines), limite. Les 113 pièces sont jointes dans `references-82/pieces/`.

| État | Références |
|---|---|
| Passage retrouvé | 206 sur 211 |
| Sens vérifié dans la source | 198 sur 211 |
| Passage retrouvé, sens non vérifié | 8 |
| Non retrouvé | 5 |

Par événement (`references-82/PAR-EVENEMENT.csv`) : le sens de toutes les références est vérifié pour 71 événements sur 82 ; il l’est en partie pour 9 et pas du tout pour 2.

**Ce que « sens vérifié » veut dire ici.** J'ai lu la ligne qui contient la valeur et j'ai contrôlé que le libellé, la période et le champ de la ligne correspondent à ceux du registre. Pour les lignes de tableaux statistiques, les codes de la ligne font foi. Je n'ai pas relu les documents entiers ni jugé si la référence est pertinente pour l'événement : ce second point est dans les constats de l'étape 2.

**Méthode et ses pièges.** Les lignes ont été retrouvées par programme, en cherchant la valeur. Cette recherche se trompe quand la même valeur figure ailleurs dans la pièce : un premier passage plaçait par exemple les effectifs de la traduction sur la ligne d'une autre activité. J'ai ajouté un contrôle par les codes de la ligne et relu les cas déplacés. Trois repères ont été fixés à la main. Le risque d'un faux repère résiduel existe pour les valeurs courtes dans des textes longs.

**Références non retrouvées (5)**
- part des traducteurs déclarant une baisse d'activité (26 %) : absente de la pièce consultée ;
- amende de 50 euros par facture : absente de la pièce ;
- part des grandes entreprises utilisant l'IA en gestion (28,53 %) : absente de la pièce indiquée, présente dans une autre pièce du corpus ;
- commissaires aux comptes inscrits (11 850) : la pièce donne « 11 800 » et un chiffre coupé par un saut de ligne ;
- éditeurs de modèles désignés prestataires critiques (0) : le registre ne renvoie à aucune pièce.

**Limites de source relevées à la lecture** (colonne « limite ») : un exposé d'amendement utilisé comme donnée budgétaire, un document syndical qui ne parle pas d'IA, des enquêtes de plateformes ou de sites commerciaux, une loi espagnole, un chiffre daté de 2023, une simulation. La ligne des dépenses de revenu de solidarité publie un montant moyen de 549 euros que le calcul de Bascule (553) ne reprend pas.

## 2. Réconciliation arithmétique

Le contrôle du dépôt a raison, et mon contrôle de l'étape 2 était trop large : ma tolérance avait un plancher absolu de 0,006, qui laissait passer les petites valeurs. « Tous concordants à 0,6 % près » était donc inexact.

`calculs/RECONCILIATION-ARITHMETIQUE.csv` reprend les 115 résultats exacts du contrôle du dépôt et distingue :

| Lecture de l'écart | Formules |
|---|---|
| Valeur affichée identique au résultat exact | 46 |
| Arrondi cohérent à deux décimales | 54 |
| Arrondi cohérent à l'unité | 1 |
| Arrondi à la dizaine ou plus (écart relatif sous 0,6 %) | 14 |
| À examiner | 0 |

Les quatre affichages signalés sont des arrondis cohérents à deux décimales, pas des erreurs de formule : 0,1331 affiché 0,13 ; 0,7253 affiché 0,73 ; 0,0678 affiché 0,07 ; 0,0034 affiché 0,00. Une tolérance relative n'a pas de sens pour des valeurs aussi petites. Le « 0 % des accords » est une grandeur historique déjà masquée : je ne la réintroduis pas. Les 14 arrondis à la dizaine (par exemple 3 715 affiché 3 720) restent à signaler au lecteur comme « environ ».

## 3. Propositions pour la matrice

`PROPOSITIONS-DE-MISE-A-JOUR-DE-LA-MATRICE.csv` remplace celle de l'étape 2 et sépare trois colonnes : dossier lu, passage retrouvé, sens de la source vérifié. « Sens vérifié : oui » n'est proposé que pour les 71 événements dont toutes les références ont un relevé. Pour les 75 événements des thématiques relus à l'étape 2, je propose « partiel » : je n'ai pas tenu de relevé référence par référence. La matrice du dépôt reste la seule source d'état.

## 4. Ce qui n'est pas fait dans cette session

Acteurs des 157 événements et vérification des titulaires avec le registre de 710 lignes reçu ; signaux des 39 fiches ; trois lacunes ; audit de fond des 211 estimations ; sources et rattachements des 133 scénarios ; confrontation au rendu (aucun export Chromium dans le paquet). Voir `REPRISE.md`.
