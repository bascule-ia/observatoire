# Lot entrant : veille de la nuit du 4 décembre 2026

Publications du 2 au 4 décembre 2026 lues en source primaire, à verser par ajout incrémental après le lot du soir. Rien n'est renuméroté ; aucune probabilité, aucun rang ni verdict modifié. Lot préparé, **pas encore intégré** (aucune exécution avec `--ecrire`).

| Élément | Rôle |
|---|---|
| `resultats/NUIT.json` | 4 documents, 8 données chiffrées, 8 conclusions, 1 source inaccessible ; ni contradiction ni ligne de suivi |
| `integrer_nuit.py` | Copie de `../veille-2026-12-04-soir/integrer_soir.py` : documents `DOC-VEI-0214` à `0217` (numérotation calculée à l'exécution), contrôle des passages, enrichissement des scénarios ; aucune ressource attendue rendue acquise |
| `pieces/` | Extractions texte des pages lues ; empreintes des originaux dans `pieces/SHA256-ORIGINAUX.txt` |

Contrôle à blanc du 4/12/2026 : 16 passages sur 16 retrouvés mot pour mot (8 données, 8 conclusions).

| Document | Source | Lecture | Scénarios |
|---|---|---|---|
| DOC-NUIT-01 | Anthropic, « Wellbeing and AI use » (2/12/2026) | page entière | SC-076 ; nuance SC-128 (étude de l'éditeur de l'outil, observationnelle) |
| DOC-NUIT-02 | Indeed Hiring Lab, formation dans les offres d'emploi (2/12/2026) | page entière | nuance SC-117 ; chiffres du Forum économique mondial non recomptés (DOC-VEI-0209) |
| DOC-NUIT-03 | Banque des Territoires, abandon de l'accord-cadre IA des trois fonctions publiques (3/12/2026) | page entière | SC-130 |
| DOC-NUIT-04 | Projet d'accord-cadre V5, publié par l'UFFA-CFDT (4/12/2026) | passages cités | SC-130 |

Non repris : le rapport du Washington State Employment Security Department (19/11/2026) a répondu 403 au téléchargement ; noté dans les inaccessibles, non contourné. Ses chiffres (25 %, 874 600 emplois) et l'incohérence interne signalée (26 % dans le résumé, 23 % dans le tableau) restent à vérifier à la source.

Rejouer depuis la racine de CAP : `python3 -I bascule-ia/echanges/entrants/veille-2026-12-04-nuit/integrer_nuit.py --cap .` (contrôle seul) ; `--ecrire` s'arrête sans rien écrire si le lot est déjà intégré.
