# Métiers : sources et méthode (essai du 1er décembre 2026)

`metiers.json` relie environ 3 260 noms de métiers en français à une mesure d’exposition à l’IA générative.

## Ce qui est utilisé

| Rôle | Source | Licence | Nature |
|---|---|---|---|
| Mesure d’exposition des 427 groupes de métiers de la classification internationale CITP-08 (ISCO-08), tâche par tâche | OIT, Gmyrek, Berg et al., *Generative AI and Jobs: A Refined Global Index of Occupational Exposure*, Working Paper 140, 2025, https://doi.org/10.54394/HETP0387 ; fichier des scores : https://github.com/pgmyrek/2025_GenAI_scores_ISCO08 | CC BY 4.0 | Estimation : notes de tâches produites par des modèles d’IA (GPT-4o, Gemini), recoupées et validées par l’OIT et NASK. Potentiel technique, pas une prévision de pertes d’emploi. |
| Noms des métiers en français et rattachement à un groupe CITP-08 | ESCO, Commission européenne, API https://ec.europa.eu/esco/api | Réutilisation libre avec mention de la source | Classification officielle |
| Rattachement de 81 groupes aux 12 fonctions du site | Bascule IA | CC BY 4.0 | Proposition à relire, pas une source |

Champs de `g` (par groupe CITP-08) : `fr` libellé, `s` moyenne des notes de tâches 2025 (0 à 1), `sd` écart type, `gr` gradient OIT (0 non exposé, 1 minimal, 2 à 5 gradients 1 à 4), `n` nombre de tâches, `fn` fonction du site si rattachée. `m` : liste [nom du métier, code CITP-08].

Adaptation de travaux de l’OIT (traduction et regroupement). Elle n’a pas été préparée, relue ni approuvée par l’OIT.

Reconstruire : `python3 -B echanges/outils/telecharger_esco_fr.py <groupes.json> esco_fr_full.json` puis `python3 -B echanges/outils/construire_metiers.py <scores OIT .xlsx> esco_fr_full.json dist/data/metiers.json`.

## Jeux Hugging Face examinés le 1er décembre 2026

| Jeu | Verdict | Raison |
|---|---|---|
| Anthropic/EconomicIndex (`labor_market_impacts/job_exposure.csv`) | Gardé pour l’étape suivante | Producteur direct, données CC BY ; usage observé de Claude par métier américain (SOC). Demande une table de passage SOC → CITP-08 (BLS) pour l’affichage. |
| MIT-WAL/evidence-grounded-ai-exposure | Gardé pour l’étape suivante | MIT ; thèse EPFL/MIT 2026, 923 métiers O*NET, scores calibrés sur l’usage observé. Même besoin de table de passage. |
| electricsheepafrica/…-generative-ai-expo (OIT) | Écarté | Recopie de données ILOSTAT : prendre la source OIT directement. |
| Meo-Advisors/ai-occupational-impact-index | Écarté | Licence non commerciale (CC BY-NC), incompatible avec CC BY ; repose sur un indice de 2021. |
| theodorewright11/ai-workforce-exposure-datasets-public | Écarté pour l’instant | Aucune licence déclarée. |
| VedatTurkkal/isco-08_and_onet_occupation_crosswalk_dataset | Écarté | Provenance non documentée. |
| MothLabs/ai-incidents | Écarté pour les métiers | Incidents, pas de mesure par métier ; licence CC BY-SA (partage à l’identique). |
| MIT-WAL/Gemini_3.1_202_Task_AI_Exposure_Scores | Écarté | Notes d’un seul modèle, déjà couvert par les jeux ci-dessus. |
| yjernite/ai-economy-labor-articles-annotated, MIT-WAL/ai-jobs-news-articles-abstracts | Écartés | Corpus d’articles de presse, pas des mesures ; licence absente pour le premier. |
