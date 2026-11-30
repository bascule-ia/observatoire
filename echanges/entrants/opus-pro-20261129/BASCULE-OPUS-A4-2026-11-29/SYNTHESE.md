# Bloc A4 : 43 estimations rouvertes sur pièces

Lot du 29 novembre 2026, pour Clément. Il couvre les 31 estimations jugées fragiles et les 12 jugées ambiguës par l'audit de fond.

**Indépendance.** Ce lot n'est pas une validation indépendante de ce que d'autres modèles Claude ont produit. Trois agents Claude ont fait la lecture, environ 14 événements chacun, avec une consigne commune (`methode/BRIEF.md`). Claude Opus a contrôlé leurs passages et repris lui-même EVT-EMP-A5 et EVP-PD3-C1, sur la source primaire déjà lue au bloc A2.

**Statut.** Ce sont des propositions. Aucune centrale, aucune fourchette, aucune confiance n'est modifiée. Une proposition de révision donne un sens (hausse ou baisse), des arguments et des signaux, jamais un nouveau chiffre. La décision revient à Claude Opus.

## Résultat (`REVUE-SUR-PIECES-43-ESTIMATIONS.csv`)

| Conclusion | Nombre |
|---|---|
| à clarifier : définition, issue ou critère de constat à préciser, texte proposé | 27 |
| proposition de révision séparée | 10 |
| défendable sur pièces | 6 |

### Propositions de révision séparée (sens seulement)

| Événement | Sens | Fait établi sur pièce |
|---|---|---|
| EVT-RES-A3 | baisse | La base omet la baisse de 15 % en 2024 ; la série directe 2022-2024 est à peu près plate. |
| EVT-AUT-A3 | baisse | L'argument « ces panels ont sous-estimé les progrès » vient d'un autre exercice (tournoi XPT 2022), pas du panel LEAP ; les superprévisionnistes, à 19 %, sont absents de la base. |
| EVT-EDU-A3 | baisse | Le parcours comparable touche 744 910 élèves en 2025 sur les deux niveaux visés, sous le seuil d'un million (Pix). |
| EVT-FIN-C2 | hausse | La série de l'observatoire (269 → 340 → 379 → 384 → 516 M€, graphique G33) n'était pas utilisée ; le seuil demande moins que le rythme 2021-2025. |
| EVT-EMP-B2 | baisse | Le rapport parlementaire cite 5 % (cabinet ADP), pas 3,4 % ; 133 des 150 accords de 2023 ne réduisent ni la durée ni le salaire. L'année de mesure du 3,4 % n'est pas documentée. |
| EVP-PI2-C1 | aucun sens établi | Le −9 051 porte sur 6 ans (en-tête du rapport) ; la synthèse officielle donne −7 400 sur 5 ans et −4 700 sur un an. « Divisés par deux en deux ans » n'est pas établi. |
| EVT-POU-B2 | baisse | Un argument favorable est faux pour la France : les résumés d'IA des moteurs n'y étaient pas déployés en mars 2026, et le rapport classe la France « sans hausse ». |
| EVT-SAN-B1 | hausse | La base est 4,28 en 2024, pas 4,1 (DREES, tableau contre note de lecture : voir aussi le bloc A2) ; le seuil est 4,3. |
| EVP-PPO2-A1 | hausse | L'argument contraire « série non relevée » est faux : 1,32 → 1,91 → 3,67 % (Eurostat). |
| EVP-PJ3-B1 | baisse | Il n'y a pas d'« accélération à l'automne » : le rythme recensé ralentit après janvier 2026, à environ une décision par mois. |

### Constats du réexamen précédent contredits par les pièces

Le réexamen précédent était non indépendant, comme celui-ci.

- **EVT-IND-A2** : la baisse de 8 % en 2025 est chiffrée (IFR, ligne 63).
- **EVP-PI2-C1** : voir le tableau ci-dessus.
- **EVT-FIN-C2** : le 269 M€ figure au graphique G33 ; le « doublement » porte sur la part de cette fraude, pas sur son montant.
- **EVP-PPO2-A1** : la série figure au registre.
- **EVT-EMP-A9** : le chiffre d'affaires 2025 est déjà dans le CSV Urssaf cité ; il n'est pas « à publier ».
- **EVT-EMP-A5 et EVP-PD3-C1** : la fiche Eurofound cite bien l'IA, en second motif. Les deux sont défendables sur pièces après reformulation, sans révision.

**Point de méthode récurrent.** Le réexamen proposait plusieurs fois de rendre une estimation « conditionnelle à la publication » : EDU-A3, SCI-B2, STA-A3, PD1-A1, PSC1-A1, SCI-C1, LIE-A2 et PMC3-D1. Les relecteurs le déconseillent, car cela changerait ce que couvre la probabilité. Ils proposent à la place d'écrire dans la définition que l'absence de publication dans la fenêtre vaut issue « non ». C'est une décision de définition, qui revient à Clément ou à Claude Opus.

## Profondeur de lecture et contrôles

- 41 événements ont été lus par les agents, 2 par Opus. Chaque ligne a une colonne « profondeur de lecture » qui dit ce qui a été relu.
- 79 passages sont cités. `rejouer.py` les retrouve tous dans les pièces jointes : 73 en entier, 6 par fragments distinctifs, car la mise en page est en colonnes ou coupée par un saut de page. Opus a aussi vérifié ces 6 à l'œil.
- La centrale citée concorde avec le référentiel pour les 43 lignes.
- Pièces : `sources/pieces/` contient les 56 pièces locales rouvertes, sous leur chemin d'origine. `sources/lot0` et `sources/lot2` contiennent les pages lues en ligne : ESCDA, BNP Paribas, et Société Générale via une copie par un diffuseur, marquée comme telle. `sources/eurofound_erm_204481.txt` est la fiche Eurofound.

## Ce qui reste

- La promulgation de la loi « Ripost » n'est pas vérifiée au Journal officiel : Légifrance a répondu 403, sans contournement.
- Originaux non lus, connus seulement par la presse, marquée comme telle :
  - le rapport de la Cour des comptes sur France Travail ;
  - les billets d'OpenAI sur l'incident de juillet 2026 ;
  - le PDF de l'enquête ADAGP-SGDL.
- Données non documentées : le niveau 2024 des projets de recrutement (PI2-C1), l'année de mesure du 3,4 % (EMP-B2), la reconduction des questions Eurostat et Crédoc en 2026-2027.
- Pour VAL-A4, seuls BNP Paribas et Société Générale ont été vérifiés.
- Les 166 estimations défendables relèvent du bloc B2.

## Rejouer

```bash
python3 -I rejouer.py
```
