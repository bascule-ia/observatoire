# Métiers : sources et méthode (essai du 1er décembre 2026)

`metiers.json` relie environ 3 260 noms de métiers en français à une mesure d’exposition à l’IA générative.

## Ce qui est utilisé

| Rôle | Source | Licence | Nature |
|---|---|---|---|
| Mesure d’exposition des 427 groupes de métiers de la classification internationale CITP-08 (ISCO-08), tâche par tâche | OIT, Gmyrek, Berg et al., *Generative AI and Jobs: A Refined Global Index of Occupational Exposure*, Working Paper 140, 2025, https://doi.org/10.54394/HETP0387 ; fichier des scores : https://github.com/pgmyrek/2025_GenAI_scores_ISCO08 | CC BY 4.0 | Estimation : notes de tâches produites par des modèles d’IA (GPT-4o, Gemini), recoupées et validées par l’OIT et NASK. Potentiel technique, pas une prévision de pertes d’emploi. |
| Noms des métiers en français et rattachement à un groupe CITP-08 | ESCO, Commission européenne, API https://ec.europa.eu/esco/api | Réutilisation libre avec mention de la source | Classification officielle |
| Usage observé de Claude par métier (américain) | Anthropic, Massenkoff et McCrory, *Labor market impacts*, Economic Index, 5 mars 2026 ; `labor_market_impacts/job_exposure.csv` sur https://huggingface.co/datasets/Anthropic/EconomicIndex | Données CC BY | Observation d’usage (conversations d’août et novembre 2025), publiée par l’éditeur de Claude ; part du temps de travail couverte, automatisation comptée en entier, assistance pour moitié |
| Passage des métiers américains (O*NET-SOC 2019) aux métiers ESCO | Table ESCO–O*NET, ESCO et U.S. Department of Labor, version 1, septembre 2022, https://esco.ec.europa.eu/en/use-esco/other-crosswalks | Réutilisation libre avec mention | Correspondance officielle ; on retient d’abord les correspondances exactes (464 métiers), puis proches (727), puis plus larges ou plus étroites (1 150, signalées) ; 920 métiers sans mesure |
| Rattachement de 95 groupes aux 12 fonctions, des groupes aux scénarios et aux enjeux | Bascule IA | CC BY 4.0 | Proposition relue le 2 décembre 2026, complétée le 15 décembre 2026 pour les métiers des prospects (bureau d’études, santé au travail, directions sanitaires et sociales, administration publique, environnement), pas une source |
| Autres noms de métiers courants en France (`metiers-autres-noms.json`, 10 décembre 2026) : 8 noms alternatifs officiels ESCO (source `e`) et 33 rapprochements vers le métier ESCO ou le groupe CITP-08 le plus proche (source `b`), ex. médecin du travail, DSI, ingénieur méthodes, ordonnanceur, préventeur, attaché territorial | ESCO ; Bascule IA | CC BY 4.0 | Le nom ajouté reprend la mesure du métier ou du groupe visé, sans mesure propre ; rapprochements à relire |

Champs de `m` : [nom, code CITP-08, usage observé Anthropic (0 à 1, facultatif), correspondance `e` exacte / `p` proche / `l` plus large ou plus étroite]. Pour un autre nom, deux champs de plus : nom du métier ou du groupe visé, source `e` (nom alternatif ESCO) ou `b` (rapprochement Bascule IA).

Champs de `g` (par groupe CITP-08) : `fr` libellé, `s` moyenne des notes de tâches 2025 (0 à 1), `sd` écart type, `gr` gradient OIT (0 non exposé, 1 minimal, 2 à 5 gradients 1 à 4), `n` nombre de tâches, `fn` fonction du site si rattachée, `sc` scénarios rapprochés, `cq` enjeu par lequel poursuivre la ligne.

Adaptation de travaux de l’OIT (traduction et regroupement). Elle n’a pas été préparée, relue ni approuvée par l’OIT.

Reconstruire : `python3 -B echanges/outils/telecharger_esco_fr.py <groupes.json> esco_fr_full.json` puis `python3 -B echanges/outils/construire_metiers.py <scores OIT .xlsx> esco_fr_full.json dist/data/metiers.json dist/data/scenarios.json <table ESCO–O*NET .csv> <job_exposure.csv>`, puis `python3 -B echanges/outils/ajouter_autres_noms_metiers.py dist/data/metiers.json dist/data/metiers-autres-noms.json` et `langues_en.py` pour l’anglais.

## Jeux Hugging Face examinés le 1er décembre 2026

| Jeu | Verdict | Raison |
|---|---|---|
| Anthropic/EconomicIndex (`labor_market_impacts/job_exposure.csv`) | Utilisé (2 décembre 2026) | Producteur direct, données CC BY ; relié aux métiers ESCO par la table officielle ESCO–O*NET. |
| MIT-WAL/evidence-grounded-ai-exposure | Gardé pour l’étape suivante | MIT ; thèse EPFL/MIT 2026, 923 métiers O*NET, scores calibrés sur l’usage observé. Même besoin de table de passage. |
| electricsheepafrica/…-generative-ai-expo (OIT) | Écarté | Recopie de données ILOSTAT : prendre la source OIT directement. |
| Meo-Advisors/ai-occupational-impact-index | Écarté | Licence non commerciale (CC BY-NC), incompatible avec CC BY ; repose sur un indice de 2021. |
| theodorewright11/ai-workforce-exposure-datasets-public | Écarté pour l’instant | Aucune licence déclarée. |
| VedatTurkkal/isco-08_and_onet_occupation_crosswalk_dataset | Écarté | Provenance non documentée. |
| MothLabs/ai-incidents | Écarté pour les métiers | Incidents, pas de mesure par métier ; licence CC BY-SA (partage à l’identique). |
| MIT-WAL/Gemini_3.1_202_Task_AI_Exposure_Scores | Écarté | Notes d’un seul modèle, déjà couvert par les jeux ci-dessus. |
| yjernite/ai-economy-labor-articles-annotated, MIT-WAL/ai-jobs-news-articles-abstracts | Écartés | Corpus d’articles de presse, pas des mesures ; licence absente pour le premier. |
