# Méthode d'estimation des probabilités et des impacts — Bascule IA, V10

27 novembre 2026. Cette méthode remplace l'ancienne consigne « aucune probabilité créée ». Elle s'applique d'abord au dossier emploi (`01-DOSSIER-EMPLOI.md`).

## 1. Trois objets à ne jamais confondre

| Objet | Ce que c'est | Champ dans les données |
|---|---|---|
| **A. Probabilité publiée** | Estimation d'un auteur identifié, pour SON événement, à SA date, avec SON échéance. Rapportée fidèlement, jamais transposée. | `probabilites_publiees` |
| **B. Estimation Bascule** | Jugement de l'observatoire sur un événement qu'il a lui-même défini. Ce n'est ni un fait, ni une probabilité publiée, ni un intervalle statistique. | `estimation_bascule` |
| **C. Confiance** | À quel point l'estimation B résisterait à de nouvelles informations. Elle ne dit pas si l'événement est probable. | `confiance` |

## 2. Définir l'événement avant tout chiffre

Chaque événement porte sept champs obligatoires : événement, territoire, population ou secteur, échéance, seuil, conditions, critère de constat (quelle statistique, de quel organisme, publiée quand, permettra de dire oui ou non).
Un événement sans critère de constat n'est pas estimé.
Si l'événement est déjà observé, il est marqué « observé » et l'estimation porte sur sa poursuite, son extension ou son ampleur.

Trois grandeurs sont séparées pour chaque événement :
1. la **probabilité** qu'il se produise ;
2. l'**ampleur** de l'impact s'il se produit (impact conditionnel) ;
3. la **part attribuable à l'IA**, distincte de la conjoncture, des taux d'intérêt, de la démographie et des autres causes.

Quatre notions restent distinctes : exposition des tâches, automatisation techniquement possible, adoption réelle, effet sur l'emploi.

## 3. Comment une estimation Bascule est construite

1. **Fréquence de base.** Combien de fois un événement de ce type s'est-il produit dans des situations comparables (précédents, séries longues) ? C'est le point de départ.
2. **Ajustement par les observations propres au cas** : mesures récentes, mécanismes documentés, décisions prises.
3. **Meilleurs arguments contraires**, cherchés activement et écrits.
4. **Rôle des choix** politiques, économiques et organisationnels : quand un choix humain peut changer le chemin, l'estimation est donnée sous plusieurs conditions.
5. **Valeur centrale et fourchette de jugement.** La fourchette indique l'étendue des valeurs que l'observatoire jugerait défendables avec les mêmes informations. Ce n'est pas un intervalle de confiance statistique.
6. **Facteurs de révision** : ce qui ferait monter, ce qui ferait baisser, et les signaux datés à surveiller.
7. **Date** de l'estimation.

**Arrondis.** Les probabilités sont données par pas de 5 points entre 10 % et 90 %, et par « moins de 5 % », « 5 % », « 95 % », « plus de 95 % » aux extrêmes. Une précision plus fine serait artificielle.

**Échelle verbale** (pour la lecture, pas pour le calcul) : moins de 10 % très improbable · 10-30 % improbable · 30-45 % plutôt improbable · 45-55 % indécis · 55-70 % plutôt probable · 70-90 % probable · plus de 90 % très probable.

**Confiance**, en trois niveaux :
- *élevée* : fréquence de base claire, plusieurs sources indépendantes concordantes, critère de constat net ;
- *moyenne* : fréquence de base discutable ou sources peu nombreuses, mais mécanisme documenté ;
- *faible* : pas de précédent proche, sources dépendantes ou d'un autre pays, ou événement très sensible à un choix politique non engagé.

## 4. Règles de cohérence entre chemins

- Les chemins **coexistent** : ils se réalisent dans des organisations, des métiers et des populations différents. Leurs probabilités ne totalisent pas 100 %.
- Une somme à 100 % n'est exigée que pour des issues mutuellement exclusives et exhaustives d'une même grandeur ; ces partitions sont signalées par le champ `partition`.
- **Probabilité globale** et **probabilité conditionnelle** sont distinguées (« si telle loi est adoptée », « si les gains sont réalisés »).
- **Probabilité conjointe.** La relation exacte est `P(A et B) = P(A) × P(B | A)`. Elle ne suppose pas l'indépendance : la dépendance entre A et B est contenue dans `P(B | A)`. Ce qui serait faux, c'est de multiplier deux probabilités **non conditionnelles** de maillons qui dépendent des mêmes causes (rythme de la technique, conjoncture, choix publics), comme s'ils étaient indépendants.
- **Condition d'application.** Le produit n'a de sens que si les deux estimations sont compatibles : `P(B | A)` doit être conditionnée par le même événement A que celui dont on connaît `P(A)`, sur la même population, au même horizon et sous les mêmes conditions. `donnees/conditionnelles_compatibilite.csv` examine chaque estimation conditionnelle des dossiers : la compatibilité n'est démontrée pour aucune, donc **aucune probabilité conjointe n'est calculée**. Chaque événement reste estimé directement.
- **Quatre grandeurs distinctes**, jamais fusionnées en une note : la probabilité que l'événement survienne ; l'ampleur de ses conséquences s'il survient ; la part attribuable à l'IA ; la confiance dans l'estimation (qui porte sur la qualité des appuis, pas sur l'événement).
- **Faits et prévisions.** Un événement déjà réalisé à la date de l'estimation n'est pas une prévision : il porte l'état « constaté avant l'estimation », son chiffre passe à l'historique et il n'entre dans aucune mesure de réussite (`calculs/etats.py`).
- Contrôle d'emboîtement : un événement qui en implique un autre ne peut pas être plus probable que lui. `calculs/controler_estimations.py` le vérifie.

## 5. Mesurer les conséquences

Pour chaque événement : **qui** (métiers, secteurs, salariés en poste, entrants, indépendants, sous-traitants, usagers, territoires), **combien** (unité, dénominateur, situation de référence), **quand** (début, rythme, échéance, durée de transition), **comment** (licenciements, départs non remplacés, recrutements évités, prestations réduites, baisse d'horaires, nouvelles tâches).

Pour l'emploi : effets bruts et nets ; niveau de l'organisation, du secteur, de l'économie ; suppression, déplacement, création ; personnes et équivalents temps plein ; temporaire et durable.

Chaque chiffre porte une **nature** :
- `donnée observée` : statistique publiée, avec sa source ;
- `estimation publiée` : chiffre d'un auteur, avec son champ ;
- `calcul Bascule` : opération arithmétique sur des données observées, reproductible par `calculs/simulation_emploi.py` ;
- `hypothèse` : paramètre choisi par l'observatoire, écrit en clair.

Une **simulation** applique des paramètres explicites (bas, central, haut) à un dénominateur observé. Elle donne un ordre de grandeur conditionnel, pas une prévision. Quand un impact n'est pas chiffrable, la donnée manquante est nommée.

Les conséquences positives et négatives sont listées par groupe concerné. Aucune note globale ne les agrège.

## 6. Acteurs

Chaque acteur est décrit par son rôle, le titulaire de la fonction quand une source officielle le nomme (avec la date de vérification), son levier, ses contraintes, et ses **actes documentés**, distincts de ses pouvoirs théoriques. La capacité d'influencer un chemin n'est ni un soutien à ce chemin, ni une responsabilité juridique.

## 7. Limites de la méthode

- Ces estimations ne sont **pas calibrées** : aucune évaluation rétrospective n'existe encore. Le registre `estimations_registre.csv` est fait pour permettre cette évaluation aux échéances.
- Elles viennent d'**un seul estimateur** (la session principale de l'observatoire, un modèle d'IA). Les recherches déléguées ont réuni les données ; elles n'ont produit aucune estimation, et plusieurs avis du même modèle ne feraient pas des prévisions indépendantes.
- L'estimateur est un modèle développé par une entreprise d'IA : intérêt à signaler pour tout jugement sur les effets de l'IA.
- Aucun contact n'a été pris : ni expert, ni acteur, ni lecteur n'a relu ces estimations.
