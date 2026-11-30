# Rectifications du lot consolidé du 28 novembre 2026

## 1. « 965 citations sur 965 » n'était pas une vérification

Le contrôle autonome du lot consolidé affichait « citations présentes à la construction : 965 sur 965 » sous l'étiquette PRÉSENCE. Il ne relisait aucune pièce : il comptait les lignes marquées « oui » dans le registre des passages. Ce résultat doit se lire comme **repris du registre**.

Seul le contrôle lancé avec l'option `--corpus` relit les pièces. Il n'a pas été exécuté chez l'éditeur. De mon côté, la présence a été vérifiée à la construction du registre, sur mon propre corpus ; rien ne permet à un tiers de le confirmer sans ce corpus.

Dans le présent lot, tout contrôle étiqueté PRÉSENCE relit le passage dans une pièce jointe.

## 2. Issues « non définies » : affirmation fausse

Le lot consolidé classait deux événements à trois issues parmi les définitions à compléter. Les issues sont définies au référentiel, avec leurs bornes et leur estimation. Cause : les dossiers remis aux lectures déléguées omettaient ce champ, et je ne l'ai pas contrôlé.

Conséquence pour l'intégration : dans le fichier des arbitrages du lot consolidé, les lignes qui demandent de « définir les issues » de ces événements sont sans objet. Le sujet devient une correction d'affichage, décrite dans `evenements/ISSUES-MULTIPLES.csv`.

## 3. Ce qui ne change pas

Les 222 corrections, les 177 présentations et les 39 fiches du lot consolidé restent à examiner avant affichage. Ce lot y ajoute 4 corrections de fiches et 14 traitements d'événements.
