# Réception et qualification du lot continu

Archive vérifiée : `Bascule-IA-MANDAT-CONTINU-FABLE-2026-11-29.zip`, SHA-256 `895674249ac38acc8aa1cfd220ed8166e50f5994f56a6ee357c78c5e5e0fa5b5`, 49 fichiers. Copie complète dans `../../entrants/mandat-continu-fable-20261129/`. Le lot étape 3 n'est pas recopié et reste une dépendance distincte.

## Contrôles réellement exécutés

- Rejeu natif Windows : 23 sur 24 ; seul M2 échoue, car `os.path.relpath` rend des antislashs comparés aux chemins POSIX du manifeste. Les empreintes M1 passent.
- Rejeu avec normalisation des séparateurs : 24 sur 24, y compris C6 contre le référentiel effectivement intégré. Le lanceur séparé ne modifie pas les pièces originales ni le contrôle de sécurité.
- Aucune de ces vérifications ne prouve le sens des sources, les pouvoirs des acteurs ou la qualité d'une estimation.

## État retenu pour la matrice, sans modification en bloc

| Bloc | État documentaire retenu |
|---|---|
| A | Classement des rôles achevé dans le registre, mais validation documentaire partielle : sources de pouvoir non rouvertes, représentation non recherchée, 57 extraits de titulaires relus sur 356. Les 458/427/31 désignent des occurrences traitées, pas un nombre garanti de personnes distinctes vérifiées. |
| B | Localisation automatique de 374 références sur 134 événements ; 336 retrouvées. Sens, pertinence et attribution restent à contrôler, avec priorité aux 63 lignes déplacées. Les 198 vérifications du lot antérieur ne sont pas invalidées par cette nouvelle table. |
| C | 216 verdicts dans le référentiel, valeurs centrales inchangées ; 44 cas à réexaminer et 104 verdicts favorables sans remarque propre. Audit documentaire partiel, pas clôture de la dimension probabilité. |
| D | Non commencé dans ce lot. À commencer sans attendre que les derniers cas de B soient tous résolus. |
| E | Non commencé ; le ZIP du rendu v28 déjà produit par Opus reste à transférer. L'empreinte dans Git n'est pas le JSON lui-même. |
| 119 chemins | 32 propositions dites définies, 42 à approfondir, 45 sans indicateur. Aucune définition ni estimation adoptée. Les 32 définitions ont fait ici l'objet d'une relecture éditoriale propre : relation à la pratique, portée de l'indicateur et confusion entre adoption et mode d'usage. Sources non rouvertes. |

## Arbitrages : recommandations groupées

- Un site d'organisation peut être une source primaire pour ses propres dirigeants ; l'autorité et la pertinence temporelle de la source comptent, pas seulement son caractère gouvernemental. Une nomination ancienne ne prouve pas la fonction actuelle. Ne pas appliquer automatiquement tous les noms « conservés ».
- Remplacer les absences de preuve de représentation par une inconnue ; distinguer une voie de recours absente de la liste d'une voie qui n'existerait pas. Ces reformulations n'établissent pas les faits manquants.
- Conserver les estimations actuelles ; traiter les 44 cas et les ambiguïtés dans des propositions datées, avec l'issue exacte près du chiffre. Ne pas créer arbitrairement des frontières à demi-point pour résoudre EVT-ORG-A2 sans connaître la précision réelle de la série.
- Une même série n'est pas un même événement : population, fenêtre et seuil définissent l'identité. Inversement, changer seulement le titre ne crée pas un nouvel événement. Un quasi-complément ne devient une partition qu'avec des bornes complètes et des conditions compatibles.
- L'événement « au moins un cas documenté » exige une fenêtre et une règle de constat précises, un contrôle des antécédents et une source adaptée. Une mesure étrangère peut être un signal contextualisé ; elle ne mesure pas la France par défaut.
- Les indicateurs de contexte des 119 chemins restent utiles, sans être convertis en preuve d'un chemin propre. La relecture ne rejette pas l'existence de ces événements observables ; elle refuse leur assimilation automatique à assistance/délégation/retrait de l'IA.

## Variante

`REVUE-VARIANTE.md` consigne l'examen des captures et des données de la variante Opus. Elle demeure séparée et non déployée. Perte des issues multiples, de certains statuts de preuve et de passages complémentaires : corriger ces pertes avant tout remplacement de la version de référence.
