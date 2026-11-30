# Bloc B2 : les 166 estimations « défendables », justifiées sur pièces

Lot du 29 novembre 2026, pour Clément.

**Indépendance.** Ce lot n'est pas une validation indépendante de ce que d'autres modèles Claude ont produit. Quatre agents Claude ont traité chacun 41 ou 42 événements, avec la même exigence qu'au bloc A4 (`methode/BRIEF.md`). Claude Opus a ensuite contrôlé les passages, les centrales et les comptes.

**Statut.** Rien n'est appliqué. Aucune centrale, aucune fourchette, aucune confiance n'est modifiée. Une révision proposée donne un sens et des arguments, jamais un chiffre. La décision revient à Claude Opus.

## Résultat (`REVUE-SUR-PIECES-166-DEFENDABLES.csv`)

| Conclusion | Nombre |
|---|---|
| défendable sur pièces, parfois avec une correction de rédaction sans effet de sens | 104 |
| proposition de révision séparée | 35 |
| à clarifier | 27 |

L'audit avait jugé ces 166 estimations « défendables » sans rouvrir les pièces. Sur pièces, 35 d'entre elles reposent sur une base ou un argument faux, ou omettent un fait mesuré.

### Erreurs de fait relevées

- **EVT-FIN-B2** : la base « tous ont augmenté depuis 2023 » est fausse. Les déclarations annuelles montrent Oracle à −21 % et, en 2023, Amazon à −17 % et Meta à −13 %. Sens : hausse.
- **EVT-AUT-C1** : l'argument « seuil très élevé » est contredit par la pièce LEAP. Les quantiles publiés (5 % d'ici 2028, 25 % d'ici 2031) sont ignorés. Sens : hausse.
- **EVT-SCI-A1** : la phase III du candidat se déroule uniquement en Chine, alors que l'événement exige une autorisation FDA ou UE. Sens : baisse.
- **EVT-VAL-A1** : l'Insee écrit que le rapport D9/D1 s'est resserré et reste « nettement inférieur » à 2019. Il n'est donc pas « stable ».
- **EVT-POP-C2** : la part des recrutements d'aides à domicile jugés difficiles passe de 80,4 % (2025) à 62,3 % (2026). Ce recul est absent du dossier. Sens : baisse.
- **EVP-PAS1-A1** : la multiplication par quatre s'est faite en deux mois, pas en huit, et elle part d'un plafond de licences.
- **EVT-EMP-B4** : la série Insee est passée sous 1 620 h en 2003 et en 2020. Sens : hausse.
- **EVP-PJ3-C1** : le calcul donne 16 + 24/3 = 24 %, sous le seuil de 25 %. Sens : baisse.
- **EVT-IND-A4** : l'extension du suramortissement à l'IA est tombée avec le rejet de la première partie du PLF 2027 le 4 novembre.
- **EVT-EMP-A2** : le panel attend en 2030 un taux de 1 à 3 points au-dessus de 2025, pas d'un demi-point à un point et demi (PUB-FRI-05). Sens : hausse.
- **EVT-IND-A3** : la tendance prolongée traverse une rupture statistique en 2022. Depuis, les accidents dans l'industrie sont stables. Sens : baisse.
- **EVT-RES-B4** : RTE prévoit lui-même +19 à +59 TWh de consommation d'ici 2030, du même ordre que la marge de 42 TWh au-dessus du seuil.

Chacune des 35 propositions de révision est détaillée ligne par ligne, avec ses arguments et ses signaux.

### Points à clarifier

Les 27 cas portent sur trois types de problèmes :
- une seule centrale pour plusieurs seuils : RES-T2, FIN-B1, EMP-A8, VAL-T1, PFC4-A1 ;
- une source de constat non désignée : ORG-B3, POU-A2 ;
- un périmètre ambigu : SCI-A2 (une partition de la machine suffit-elle ?), PRR1-E1 (l'accord de la fonction publique compte-t-il ?), ORG-C1 (aucune durée publiée par le fournisseur), POU-C3, et d'autres.

### Ce que les pièces apportent par rapport à la « justification propre »

La justification propre existait pour 104 de ces estimations. Elle recopiait le référentiel sans rouvrir les pièces. Elle :
- manque la plupart des erreurs listées ci-dessus ;
- classe mal le type d'objet de plusieurs événements statistiques.

### Erreurs de dossier relevées au passage

- Pour FIN-B2 et FIN-B4, le chemin de la pièce BCE pointe une copie tronquée ou erronée. La copie complète est dans preuves-v11.
- Pour EDU-C2, les 20 M€ viennent d'une reprise du communiqué ministériel, pas de l'académie de Bordeaux (voir bloc A2, point 1).

## Contrôles

- **Centrales.** La centrale citée concorde avec le référentiel pour les 166 lignes.
- **Passages.** Sur 231 passages, 218 sont retrouvés automatiquement dans les pièces jointes. Opus a vérifié les 13 autres :
  - 3 sont des mentions « sans objet » ou un statut (« Rejeté ») ;
  - 4 sont retrouvés par une recherche dans l'ensemble des pièces du paquet ;
  - 6 sont confirmés à l'œil : colonnes des PDF de RTE et de l'Observatoire des délais de paiement, en-têtes de colonnes du baromètre du CNB.
- **Pièces.** `sources/pieces/` contient les pièces locales rouvertes. `sources/B2-lot*` contient les pages lues en ligne : avis de la MRAe, séries Eurostat, compte rendu du Conseil des ministres du 25/11/2026, CNIL, rapport BMO, et d'autres. Aucun fichier brut n’a été écarté pour sa taille.

Pour rejouer les contrôles :

```bash
python3 -I rejouer.py
```

## Ce qui reste

- **Accès refusés, non contournés :** info.gouv.fr, DirectIndustry.
- **Non vérifiés :**
  - la parution du décret d'accise au Journal officiel ;
  - le vote du Sénat sur l'article 9 du PLF 2027 ;
  - le texte du projet de loi de PPO3-E1.
- **Non documentés :** le cas polonais de 2025 (PA2-E1), plusieurs chiffres d'ORG-B2, et la série longue de l'isolement relationnel (une figure en image).
- **Profondeur de lecture.** Les arguments qualitatifs sans source sont marqués « jugement de l'auteur ». Plusieurs pièces secondaires n'ont pas été rouvertes ; la colonne « profondeur de lecture » le dit événement par événement.
