# Clôture documentaire : étapes 1 et 2

29 novembre 2026. Ce lot ne clôt pas le mandat. La première session a fermé deux points et avancé trois autres par rapprochement ; la seconde a instruit les 157 événements sans fiche. Les acteurs, l’audit de fond des estimations, les scénarios et la confrontation au rendu restent à faire. Rien n'est appliqué au site ni au dépôt. Aucune définition, probabilité, état ou historique n'est modifié.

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

## Seconde session : instruction des 157 événements sans fiche

Consigne reçue : `CONSIGNE-FABLE-APRES-ETAPE-1-2026-11-29.txt`. Ce lot est cumulatif : il contient tout le lot de l'étape 1, plus ce qui suit.

J'ai lu en entier le dossier des 157 événements : définition, conséquences, personnes, grandeurs et formules, attribution à l'IA, écarts déjà relevés par la contre-lecture. Fichier : `consequences-157/INSTRUCTION-157.csv`, une ligne par événement, avec pour chacune la nature du lien, le statut du bénéfice et du préjudice, la nature des grandeurs, l'attribution à l'IA, l'horizon, la durée et la réversibilité.

**Ce que cette lecture vaut, cellule par cellule**

| Dimension | État |
|---|---|
| Interprétation relue | 157 événements sur 157 (dossier lu) |
| Calcul refait | 115 formules sur 115 recalculées par programme, concordantes à 0,6 % près ; 8 arrondis non signalés sont notés dans les constats |
| Passage retrouvé | Partiel : pour 75 événements des thématiques, j'ai relu la ligne citée quand le repère le permettait ; pour 82 (valeur, organisations et les 67 événements des pratiques), je n'ai pas relu les références à la ligne |
| Rendu contrôlé | Non |

**Résultats**

- **Les conséquences sont presque toutes supposées.** Bénéfice hypothétique pour 121 événements, observé pour 5, déclaré pour 3, absent pour 26. Préjudice hypothétique pour 110, observé pour 4, déclaré pour 7, absent pour 34. Les effets observés le sont le plus souvent à l'étranger ou à une autre époque.
- **Le lien entre l'événement et ses conséquences est rarement causal.** 64 événements sont des conditions (une loi, une décision, une publication) ; 59 reposent sur une hypothèse ; 12 sont des adoptions déclarées, 6 des déclarations d'intéressés.
- **Aucune grandeur ne mesure un effet de l'IA.** Les grandeurs sont des seuils appliqués à un stock, des variations toutes causes, des populations exposées, des rapports d'adoption ou des simulations. Quatre événements portent une attribution chiffrée à l'IA qui est un jugement de Bascule sans source : elle doit être étiquetée comme telle.
- **Durée et réversibilité restent inconnues** pour les 157 : la référence ne les renseigne pas et aucune pièce lue ne les établit.
- **114 événements ont un constat précis**, par exemple : un repère de ligne faux, une grandeur sans lien avec l'événement, un précédent étranger d'une autre nature, un chiffre sans référence, un dénominateur inadapté.
- **Les deux événements sans conséquence** (emploi total à trois issues ; jugement d'un panel d'experts) n'en ont pas besoin : l'un est un agrégat, l'autre un jugement. L'absence est justifiée, à dire comme telle.
- **Repères défaillants.** Beaucoup de références pointent vers un tableur, un « passage cité » sans numéro de ligne, ou une ligne décalée : elles ne sont pas relisibles en l'état. C'est la première chose à corriger pour permettre une vérification par un tiers.

## Préparation de la confrontation au rendu

Sur les textes calculés, pas sur une capture du navigateur (`rendu/PREPARATION-CONFRONTATION.csv`) :

- les 17 événements à issues multiples nomment l'issue du pourcentage de tête ;
- les 215 estimations actives affichent « non calibré » ;
- **les 220 textes affichent des personnes nommées**, avec la mention « Identité selon le dossier ». La référence contient environ 270 couples acteur-personne. Aucune source officielle datée n'accompagne ces noms dans les fichiers reçus, et je ne les ai pas vérifiés ;
- le texte des 39 fiches de conséquences n'apparaît dans aucun texte calculé d'événement : la confrontation devra porter sur l'écran où ces fiches s'affichent.

## Limites

Je suis le système qui a écrit ces fiches : mes reprises ne sont pas une validation indépendante. Les points 5 à 7 sont des rapprochements par programme et une lecture de libellés, pas une vérification documentaire.
