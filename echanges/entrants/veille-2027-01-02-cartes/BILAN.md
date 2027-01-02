# Cartes chiffrées : corrections du 02/01/2027

Script : `corriger.py` (FR et EN, idempotent). Aucune probabilité ni rang modifié.

| Carte | Ancien | Nouveau | Source | Passage vérifié |
|---|---|---|---|---|
| Offres IA France | « 5,26 % en octobre 2026 » | « début novembre 2026 » | https://raw.githubusercontent.com/hiring-lab/ai-tracker/main/AI_posting.csv | FR 2026-10-31 : 5,17 ; 2026-11-05 : 5,26 |
| Électeurs | « 4 à 10 pts » | « 1,5 à 10 pts » | https://news.cornell.edu/stories/2025/12/ai-chatbots-can-effectively-sway-voters-either-direction | « 3.9 points », « 1.51 points » ; « about 10 percentage points » (Canada, Pologne) |
| Autorité de la concurrence | « barrières que créent quelques fournisseurs de modèles » | « barrières à la concurrence dans ces marchés liés à l'IA » | https://www.autoritedelaconcurrence.fr/sites/default/files/integral_texts/2023-06/23a08.pdf | avis 23-A-08, sur le cloud |
| Haut rendement | « 3,76 %… aujourd'hui » | « obligations américaines… au 20 novembre 2026 » (3,76 % gardé) | https://fred.stlouisfed.org/series/BAMLH0A0HYM2 | 2026-11-20 : 3.76 |
| Anthropic > 50 % | « apprentissage ou itération » | « apprentissage, itération ou vérification », Claude.ai, novembre 2025 | https://www.anthropic.com/research/anthropic-economic-index-january-2026-report | « augmented jumped 5pp to 52% » ; 13-20 novembre 2025 |
| Adénomes 28 → 22 % | « non retrouvé en Norvège » | la Norvège mesurait les polypes d'au moins 5 mm | https://pubmed.ncbi.nlm.nih.gov/42235541/ | « at least one polyp ≥5 mm (PDR-5) » |
| Dépression −51 % | sans précision | participants déprimés traités, avant/après, pas face au témoin | https://tto.dartmouth.edu/news/2025/03/first-therapy-chatbot-trial-yields-mental-health-benefits | « People diagnosed with depression experienced a 51% average reduction in symptoms » |
| 12-21 ans 19,2 % | « de l'aide » ; 63 % | motif précisé ; 63 % des utilisateurs | https://www.rand.org/news/press/2026/06/nearly-1-in-5-us-adolescents-and-young-adults-use-ai.html | « when feeling sad, angry, nervous or stressed » ; « 63% » |
| Salaires / PIB | −0,6 pt ; 52,1 → 51,5 % (mi-2026) ; DE +2,3 | −1,0 pt ; 52,1 → 51,1 % (T3 2026) ; DE +1,8 | https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp | D1/B1GQ, SA, lu le 02/01 : FR 52,11 → 51,12 ; DE 52,21 → 54,03 (provisoire) |
| Production par heure US | +10,6 % contre +3,8 % (12 trimestres) | +11,0 % contre +7,0 % (T1 2016 → T4 2019, 15 trimestres comme T4 2022 → T3 2026) | https://fred.stlouisfed.org/series/OPHNFB | calcul sur la série lue le 02/01 |
| Part du travail US | −3,3 % ; −0,89 %/an | −3,8 % ; −1,02 %/an (2000-2022 : −0,66 inchangé) | https://fred.stlouisfed.org/series/PRS85006173 | idem |

Les mêmes valeurs sont corrigées dans les fiches de sources, le bloc de données du catalogue, la mémoire de traduction et la phrase « persuasion mesurée de 4 à 10 points ».

## Restes
- `dist/data/scenarios.json` (non touché) garde « 4 à 10 points » ; `referentiel/` et les pages sont corrigés.
- Les pages gardent « Instantané des sources au 2026-11-24 ».

## Vu, non modifié
- « 63 essais cliniques » : non revérifié.
- « −16 pts » d'offres d'emploi : non revérifié.
- « +34 % » et « +34 / ≈0 % » : deux cartes sur le même résultat ; le choix de méthode reste à faire.
