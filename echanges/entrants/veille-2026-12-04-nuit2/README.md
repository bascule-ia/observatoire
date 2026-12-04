# Lot entrant : veille du soir du 4 décembre 2026, lot 2 (filière B, 20 h 37)

Publications lues en source primaire, versées par ajout incrémental après le lot `veille-2026-12-04-nuit`. Rien n'est renuméroté ; aucune probabilité, aucun rang ni verdict modifié. **Intégré** le 4/12/2026 (`--ecrire`) : 9 documents, 39 données chiffrées, 20 conclusions (59 passages sur 59 retrouvés mot pour mot), 17 liens aux scénarios, 1 contradiction, 13 sources inaccessibles notées ; 12 scénarios enrichis (SC-005, 008, 016, 020, 072, 093, 094, 102, 114, 115, 117, 142).

| Source | Date | Lecture | Scénarios |
|---|---|---|---|
| BRI, Bulletin n° 142 « AI firms' FX borrowing » | 4/12/2026 | PDF entier | SC-115, SC-020, SC-093 |
| PIIE, Jason Furman, « What Pushes Back If AI Busts » | 30/11/2026 | page entière | SC-114, SC-115 (nuance), SC-093 |
| METR, « Measuring AI Uplift on a Fixed Research Task » (pilote, 7 participants par modèle, écarts non significatifs) | 30/11/2026 | page entière | SC-005, SC-008, SC-142 |
| Banque d'Angleterre et FCA, AI Consortium Report 2026 (qualitatif) | 3/12/2026 | page entière | SC-094, SC-016, SC-020 |
| JRC, European Skills Observatory | 2/12/2026 | page entière | SC-117 (nuance), SC-072 |
| Washington ESD, « Labor Market Impact of AI in Washington state » (25 % de l'emploi, 874 600 emplois ; 26 % dans le résumé et 23 % dans le tableau : contradiction versée) | 19/11/2026 | PDF entier | SC-117 (nuance) |
| NBER w35987, TaskNet (un coauteur chez Mercor) | 11/2026 | résumé, introduction, sections 7-8 | SC-117, SC-102 (nuance) |
| Drees, Études et Résultats n° 1358 (aidants 2022) et n° 1377 (2008-2022) | 12/2025 et 24/06/2026 | PDF entiers | aucun (repères de population) |

Inaccessibles, non contournés : primer OCDE IA et concurrence (403), VoxEU « Updating our picture of work » (Cloudflare), BLS emploi de novembre (403), FMI (403), note JRC « AI and Skills », Dares, Banque de France, Eurofound (429), Cedefop, EPRS, Sénat, Apec.

À reprendre : lignes `REF-LIE-AIDANTS-FEMMES-2015` (59,5 %, 2015) et `REF-LIE-AIDANTS-EMPLOI-2015` (37,4 %, 2015) de `sources_references.csv` à mettre à jour avec la Drees 2022 (58 % ; 65 % d'emploi chez les 15-64 ans), en gardant l'ancienne valeur et en notant le changement de champ (reprises dans `evenement_sources.csv`).

Rejouer depuis la racine de CAP : `python3 -I bascule-ia/echanges/entrants/veille-2026-12-04-nuit2/integrer_nuit2.py --cap .` (contrôle seul) ; `--ecrire` s'arrête sans rien écrire si le lot est déjà intégré.
