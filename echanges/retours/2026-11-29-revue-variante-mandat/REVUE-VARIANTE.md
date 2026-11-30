# Variante Opus et mandat Fable : revue Codex

La variante reste séparée de `dist/` et n'est pas déployée sur l'aperçu de référence. Captures examinées et code/données comparés ; aucune nouvelle recette dans un navigateur n'est revendiquée.

## Lecture visuelle

L'accroche et les deux entrées sont présentes. Les fonctions et pratiques sont directement accessibles. Le fil sélectionné traverse six colonnes, avec des traits visibles : cela se rapproche du parcours horizontal souhaité. Les détails restent dans un panneau, dont une capture téléphone montre une lecture exploitable. Cette observation des captures ne prouve pas le bon fonctionnement du défilement, du clavier ou du suivi des connexions en interaction.

## Écarts à résoudre avant remplacement de la référence

1. **Probabilités à plusieurs issues perdues.** Les 216 événements sont exportés, mais aucun ne conserve `estimations_par_seuil`. Les 42 issues des 17 événements n'arrivent pas à `probBlock`, qui montre seulement `p`. Exemple : EVT-EMP-A8 est titré « trois issues possibles » et affiche 15 %, alors que 15 % porte sur la baisse, 55 % sur la stabilité et 30 % sur la hausse. Le titre d'EVT-VAL-A1 couvre hausse et baisse pour une valeur de tête de 20 % ambiguë. Il faut garder l'issue exacte près du chiffre et restituer toutes les issues, comme dans la version intégrée.

2. **Adoption, préjudice et limite de connaissance restent distincts.** La capture Recrutement place sous un signe négatif « Une adoption ne dit rien de la qualité des recrutements ». C'est une limite de connaissance, pas un dommage pour une population. Le texte vient du corpus ; le reproduire ne résout pas cette erreur de catégorie. Ne pas inventer un dommage pour remplir la case : séparer effets négatifs possibles et limites de preuve.

3. **Informations de vérification non exportées.** Les fiches sont reprises mais ne conservent pas les champs `statut_du_benefice`, `statut_du_prejudice` ni `passages_ajoutes`. La nature du chiffre est conservée sous la clé `n`, mais `fichesHTML` ne la restitue pas près de l'ampleur : une simulation peut donc perdre son étiquette dans ce panneau. Ces données sont présentes dans la version publiée et nécessaires pour distinguer observation et hypothèse. Leur affichage peut rester discret ou replié, mais la variante ne doit pas les perdre.

4. **Acteurs fusionnés par dernier code rencontré.** Le générateur remplit un dictionnaire par `actors[a.code]=a` sur 710 lignes. Il peut donc prendre les compétences, dates ou sources d'une autre ligne du même code. Choisir la ligne correspondant au contexte, à la fonction et à la date, et traiter explicitement les divergences. Le traitement de 31 occurrences proposé par Fable n'est pas encore appliqué à cette variante. Les 427 conservées ne sont pas des validations indépendantes.

5. **Deux liens de sources ne sont pas reproductibles.** La régénération du générateur diffère des données commitées pour les deux URL de EVT-STA-C1 (sources aux positions 3 et 4). La notice signale une suppression liée à un faux positif du scanner. Le scanner n'est pas modifié dans cette revue, et les URL ne sont pas réintroduites pour le contourner. La production du livrable doit être explicite et reproductible, avec une source accessible par la bibliothèque ou une limitation annoncée.

6. **Périmètre de la comparaison.** La variante contient les 216 événements, sans les quatre propositions distinctes de transparence, comme l'annonce sa notice. Elle n'est donc pas encore une autre présentation de tout le périmètre de l'aperçu. Ne pas annoncer une équivalence complète des deux versions.

## Décision proposée

Conserver cette direction de présentation pour comparaison, sans remplacer la version publiée avant correction des pertes de sens ci-dessus et choix de Clément. Les problèmes de preuve et de données sont indépendants du choix de couleur ou de typographie ; ils peuvent être corrigés sans lancer une refonte supplémentaire.
