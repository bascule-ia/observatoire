# Clôture documentaire : première étape

29 novembre 2026. Ce lot ne clôt pas le mandat. Il ferme deux points, en avance trois autres par rapprochement, et prépare la confrontation au rendu, qui attend la version intégrée. Rien n'est appliqué au site ni au dépôt. Aucune définition, probabilité, état ou historique n'est modifié.

## Ce qui est fermé

**1. Correction prioritaire sur la solitude.** L'essai compare des configurations d'assistant entre elles ; il n'a pas de groupe privé d'assistant. Les deux versions le disent (section 3.4 de la première, section des limites de la seconde). La fiche utilisait déjà la version 2, du 2 octobre 2025, dont le résumé dit « aucun effet significatif des conditions expérimentales ». Trois corrections précisent que ce résultat ne dit rien de l'effet d'utiliser ou non un assistant, et donnent la version et la provenance.

Deux erreurs de ma part dans le message précédent : j'y ai écrit que l'essai ne trouvait « aucun effet des assistants sur la solitude », ce que l'essai ne permet pas de dire ; et j'ai présenté comme nouveau le lien avec l'éditeur, que la fiche signalait déjà.

**2. Les 25 passages relus en contexte long** (22 « à préciser », 1 non relu, 2 en écart). Après lecture du paragraphe : 20 conformes, 2 à préciser, 3 en écart. Fichier : `passages/RELECTURE-EN-CONTEXTE-LONG.csv`. Trois résultats comptent :

- **Une de mes corrections était fausse.** J'avais retiré « l'écart d'usage selon l'âge s'est accru », faute de série dans les pièces. Le baromètre du numérique écrit que ces écarts « se sont accentués ». La phrase d'origine est rétablie.
- **Un résultat d'essai n'était pas utilisé.** La pièce sur la téléassistance contient le résumé de l'essai anglais : pas de réduction significative du recours aux soins sur 12 mois. La fiche n'en citait que le titre.
- **Un élément favorable manquait.** Selon le rapport d'évaluation de la vidéoprotection algorithmique, cité par la presse, le dispositif « ne heurte les libertés publiques ni dans sa conception ni dans sa mise en œuvre ». La fiche ne le disait pas.

**3. Champs restants des 39 fiches.** J'ai lu bénéficiaires, personnes pénalisées, compléments et signaux. Chaque fiche porte désormais le statut de son bénéfice et de son préjudice : observé, déclaré par une partie, simulé ou hypothétique (`fiches/BENEFICES-ET-PREJUDICES-39.csv`). Le bénéfice est hypothétique pour 23 fiches sur 39, le préjudice pour 26, les deux pour 18. Neuf corrections retirent des affirmations sans appui. Les signaux sont lus, pas vérifiés un à un.

**4. Recherches hors pièces intégrées.** Quatre des six résultats entrent dans les fiches : deux corrections de mécanisme et deux ajouts de passages. Les classes de taille sont conservées et le calcul du commerce par agents reste conditionnel.

Au total : 16 corrections et 4 ajouts de passages, appliqués dans `fiches/FICHES-CONSOLIDEES-2.json`.

## Ce qui est avancé par rapprochement, sans relecture des sources

**5. Les 157 événements sans fiche de conséquence** (`consequences-157/`). La référence renseigne pour chacun mécanisme, personnes concernées, effets positifs et négatifs, part de l'IA et délai. J'ai lu les 260 libellés de conséquences :
- 246 ne citent aucune mesure : ce sont des effets supposés si l'événement survient ;
- 14 citent une mesure, souvent étrangère ;
- 2 événements n'ont aucune conséquence renseignée ;
- la durée des effets n'est renseignée pour aucun des 157, et la réversibilité n'existe pas dans la référence.

Je n'ai relu ni les sources ni les grandeurs de ces événements dans cette session. Je ne propose pas 157 fiches : la colonne « fiches du même chemin » indique où une conséquence déjà documentée peut être reliée.

**6. Les 216 estimations** (`estimations-216/CONTROLE-216.csv`). Contrôle de forme : aucune définition n'a de champ vide ; toutes ont des arguments pour et contre ; 105 ont au moins une probabilité publiée rattachée ; 23 portent un fait antérieur déjà relevé. Seules 5 estimations ont eu un audit de fond, le 27 novembre. **Aucune révision n'est proposée** : pour les seuils déjà atteints, le raisonnement de référence mentionne le niveau actuel. Ce contrôle ne dit rien de la justesse des 216 jugements.

**7. Les 133 scénarios** (`scenarios-133/SCENARIOS-133.csv`). Les 89 absents de la matrice ne sont pas sans travail : 132 des 133 ont un audit de premier passage au référentiel. Leur provenance, telle que le référentiel la déclare :
- 7 ont une source primaire lue ;
- 94 ont une source d'origine identifiée, à relire ;
- 31 ne sont connus que par la presse ;
- 1 est conservé comme non sourçable.

Quatre portent une probabilité, toujours celle d'un auteur. 25 ont un rattachement renseigné ; pour les 108 autres, l'absence de rattachement est à justifier ou à combler, sans forcer. Je n'ai relu aucune source de scénario dans cette session.

## Préparation de la confrontation au rendu

Sur les textes calculés, pas sur une capture du navigateur (`rendu/PREPARATION-CONFRONTATION.csv`) :

- les 17 événements à issues multiples nomment l'issue du pourcentage de tête ;
- les 215 estimations actives affichent « non calibré » ;
- **les 220 textes affichent des personnes nommées**, avec la mention « Identité selon le dossier ». La référence contient environ 270 couples acteur-personne. Aucune source officielle datée n'accompagne ces noms dans les fichiers reçus, et je ne les ai pas vérifiés ;
- le texte des 39 fiches de conséquences n'apparaît dans aucun texte calculé d'événement : la confrontation devra porter sur l'écran où ces fiches s'affichent.

## Limites

Je suis le système qui a écrit ces fiches : mes reprises ne sont pas une validation indépendante. Les points 5 à 7 sont des rapprochements par programme et une lecture de libellés, pas une vérification documentaire.
