# Lot différentiel Fable et présentation Opus

Archive reçue : `Bascule-IA-MANDAT-CONTINU-FABLE-DIFFERENCES-2-2026-11-29.zip`, SHA-256 `4090ef95f80b76ec355cc0eb240adf06b7006b059dce6cb67902a70663cdaa4b`. Copie intégrale des 15 fichiers dans `../../entrants/differences2-fable-20261129/`. Les deux lots antérieurs restent des dépendances ; leurs pièces ne sont pas déclarées reprises dans celui-ci. Seize contrôles du producteur rejoués sous Windows sans adaptation.

## Contre-contrôle documentaire

Parmi les 56 références B, 27 pièces d'empreinte identique sont disponibles dans les corpus locaux contrôlés. 25 citations sont retrouvées strictement à la ligne LF indiquée ; deux autres (REF-V-8220Z-2022 et 2024) commencent par une ellipse de coupure absente de l'original : les valeurs figurent dans la ligne, mais la chaîne livrée n'est pas une citation littérale complète. Les 29 autres pièces n'ont pas été retrouvées dans les dossiers examinés ; ce n'est ni une infirmation ni une preuve de leur absence ailleurs. Sens, pertinence et attribution ne sont pas validés par ce contre-contrôle de présence.

La table D utilise 56 identifiants du socle historique, distincts des 49 branches de l'interface. 225 raccords historiques explicites ont été reconstruits via les événements du tableau comparatif V11 : les 49 branches actuelles et les 56 chemins du lot disposent ainsi d'un raccord. Ce sont des relations de provenance via un événement, pas une validation des 353 liens ni des causalités. Les identifiants historiques ne sont pas renommés et le dénominateur de la matrice ne change pas.

Les 104 ancrages propres ne constituent pas une relecture des sources. Les 44 estimations à réexaminer, les passages D, les réserves de B et les travaux A restent ouverts. Les 119 propositions restent distinctes du référentiel, avec 29 définitions proposées, 45 à approfondir et 45 sans indicateur ; aucune probabilité nouvelle ni adoption automatique.

## Présentation retenue par Clément

À la question de Clément sur l'intégration de la variante qu'il apprécie, Codex prend en charge sa mise en ligne en conservant son design. L'accueil utilise les deux entrées et l'arbre à six colonnes d'Opus ; l'ancienne exploration complète reste à `exploration-detaillee.html`, avec les propositions transparence, les 220 fiches et les pages de documentation existantes.

Les six remarques de la précédente revue ont été traitées par Opus dans la version fusionnée avant ce travail. Une nouvelle collision de clés `pa` a été constatée : les passages ajoutés écrasaient la part attribuable à l'IA dans les fiches. Correction minimale : conserver `pa` pour l'attribution et `pj` pour les passages, puis régénérer les données. Aucun événement brut ni pourcentage modifié.

L'intégration retire les mentions de variante et de version technique de l'accueil, ajoute les accès aux autres contenus et raccorde les liens directs. Le contrôle du moteur historique est maintenu sur la page complète conservée ; un nouveau contrôle de migration est exécuté en CI, sans modification de workflow ni de sécurité.

## Vérifications

- Tests déterministes : identifiants et valeurs des 216 événements, 42 issues de 17 événements, attribution et passages des 39 fiches, 12 fonctions, 43 pratiques et 181 chemins ; ancien moteur et quatre propositions conservés.
- Navigateur réel via CUA sur le serveur local : emploi total (15 % baisse, 55 % stabilité, 30 % hausse), fiche solitude (statuts, attribution et limite du groupe de comparaison), aucun `[object Object]` dans le relevé téléphone.
- Téléphone 390 × 844 : page sans débordement global, panneau de 375,2 px ; arbre de 1 778 px dans 326 px visibles ; défilement horizontal effectivement déplacé à 1 011,2 px. Le viewport temporaire a été réinitialisé.
- Accès direct à la section transparence de la page complète vérifié après ajout du raccord de fragment ; les propositions restent sans probabilité active.

Ces contrôles ne closent pas l'audit documentaire du sens. Le reçu de publication effective est séparé ; le présent commit est une version candidate, pas une preuve anticipée de déploiement.
