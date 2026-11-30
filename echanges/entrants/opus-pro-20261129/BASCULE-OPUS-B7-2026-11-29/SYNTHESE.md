# Bloc B7 : l'IA touche le monde matériel, une hypothèse de Clément

Lot du 29 novembre 2026, pour Clément. Ma lecture n'est pas une validation indépendante de ce que d'autres modèles Claude ont produit : un agent Claude a fait la recherche, et Claude Opus a contrôlé les passages. Rien n'est appliqué, et il n'y a **aucune probabilité**.

**Hypothèse de Clément.** Des modèles conçoivent déjà des cartes électroniques, avec un certain taux de réussite. Ce taux monterait vite, en six mois environ : c'est son appréciation.

## Ce qui est livré

Le fichier `B7.json` contient :
- 28 signaux, répartis ainsi :

  | Domaine | Signaux |
  |---|---|
  | Conception de cartes électroniques (PCB) | 5 |
  | Conception de puces (RTL) | 5 |
  | Placement des composants sur la puce | 2 |
  | Adoption dans les outils de conception électronique | 3 |
  | Robots industriels | 3 |
  | Robots humanoïdes | 6 |
  | Adoption de l'IA dans l'industrie | 1 |
  | Laboratoires autonomes | 3 |

- 6 effets sur l'emploi en France ;
- 7 acteurs, décrits par leur rôle seul ;
- les éléments pour et contre l'appréciation des « six mois » ;
- 8 limites.

Chaque signal donne la mesure, le banc d'essai, qui mesure, et l'écart entre le laboratoire et la production.

## Ce qui est mesuré

### Cartes électroniques

Les taux de réussite ne se comparent pas : chaque banc d'essai a son propre critère.

| Banc d'essai | Date | Taux de réussite |
|---|---|---|
| HWE-Bench | mars 2026 | 8,15 % |
| PCBSchemaGen | non précisée | 81,3 % |
| Routage, sous-ensemble réel le plus dur | novembre 2026 | 40 % |

Un éditeur a routé à 98 % une carte de 843 composants, qui a démarré au premier essai. C'est un seul prototype, avec des chiffres de l'éditeur. Son communiqué a répondu 403, et l'accès n'a pas été contourné.

### Puces

| Banc d'essai | Année | Modèle | Taux de réussite |
|---|---|---|---|
| VerilogEval v2 | 2024 | GPT-4o | 63 % |
| CVDP | 2025 | meilleur modèle | 34 % au plus |
| RealBench, niveau système | 2025 | o1-preview | 0 % |

### Production réelle

- Google déclare utiliser AlphaChip pour ses puces TPU. Une réévaluation indépendante note des confirmations encore manquantes.
- DSO.ai (Synopsys) a dépassé 100 puces passées en fabrication.
- Les agents autonomes des éditeurs ne sont pas encore en production.

### Robots

- **France** : 4 500 robots industriels installés en 2025 (−8 %), soit 197 robots pour 10 000 salariés de l'industrie manufacturière. 1,99 % des entreprises manufacturières utilisent une IA qui déplace des machines de façon autonome.
- **Monde** : environ 7 000 humanoïdes vendus, surtout des prototypes ou des pilotes selon l'IFR.

### Laboratoires autonomes

Le résultat du laboratoire A-Lab a été revu à la baisse par une correction de janvier 2026 : 36 composés réalisés sur 57 cibles.

## Effets sur l'emploi en France

- L'effet de la conception électronique par IA sur l'emploi n'est pas mesuré.
- Les seules mesures causales portent sur l'automatisation antérieure à l'IA générative. Elles divergent entre l'échelle de l'usine et celle de la branche.

## Les « six mois »

Aucune série à banc d'essai constant n'a été trouvée. Rien ne permet donc de confirmer ni d'infirmer ce délai. Les éléments pour et contre sont listés dans `sur_l_appreciation_des_six_mois`.

## Limites

- Seuls les résumés arXiv ont été lus, pas les tableaux complets des articles.
- Les communiqués de Cadence et Quilter ont répondu 403 ; l'accès n'a pas été contourné.
- Les chiffres « plus de 700 » et « plus de 1 000 » puces passées en fabrication ne sont pas repris, faute d'une page lue.
- Aucun signal français sur la conception électronique par IA n'a été trouvé.

## Contrôles

Les 36 passages cités sont retrouvés dans leurs pièces. Les 52 fichiers en ligne sont dans `sources/B7/`.

Pour rejouer les contrôles :

```bash
python3 -I rejouer.py
```
