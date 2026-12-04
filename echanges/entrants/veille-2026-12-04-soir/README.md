# Lot entrant : veille du soir du 4 décembre 2026

Publications du 1er au 4 décembre 2026 lues en source primaire, versées par ajout incrémental (demande de Clément du 4 décembre 2026). Rien n'est renuméroté ; aucune probabilité, aucun rang ni verdict modifié.

| Élément | Rôle |
|---|---|
| `resultats/SOIR.json` | 6 documents, 14 données chiffrées, 1 contradiction, 3 lignes de suivi datées |
| `integrer_soir.py` | Copie de `../veille-2026-12-04-suerf-jour2/integrer_suerf_jour2.py` : documents `DOC-VEI-0208` à `0213`, contrôle des passages, enrichissement des scénarios ; ajoute le lien « nuance » (versé dans les éléments contradictoires) et les lignes de suivi sans changement de verdict ; passe la version anglaise d'Obvia au statut acquis |
| `CONTROLE.json` | 23 passages sur 23 retrouvés mot pour mot |
| `pieces/` | Extractions texte des pages lues ; empreintes des originaux dans `pieces/SHA256-ORIGINAUX.txt` |

| Document | Source | Lecture | Scénarios |
|---|---|---|---|
| DOC-VEI-0208 | OCDE, Perspectives économiques 2026/2 (4/12/2026), ch. 2 et ch. 1 | p. 39, 68-69, 87-88 | SC-101, SC-118 (renforce, suivi), SC-115, SC-020 |
| DOC-VEI-0209 | Forum économique mondial, Future of Jobs Report 2027 | résumé, § 2.3 | SC-123 (nouvelle édition : ligne de suivi, pas d'addition à 2025), SC-105, SC-117 |
| DOC-VEI-0210 | Challenger, rapport de novembre 2026 (3/12/2026) | page entière | SC-121 ; nuance SC-129, SC-118, SC-134 (annonces à motif déclaré, pas un effet causal) |
| DOC-VEI-0211 | SCSP, rapport final du groupe de travail (décembre 2026) | p. 1-30 | SC-129, SC-134 ; nuance SC-112 ; chiffres du GenAI Adoption Tracker non recomptés (DOC-VEI-0189) |
| DOC-VEI-0212 | OIT, actualité du 1/12/2026 | page entière | SC-117 |
| DOC-VEI-0213 | Obvia, version anglaise de « Mapping AI in the workplace » | p. 1-12 | mêmes scénarios que DOC-VEI-0055 (version française), sans recompter l'enquête |

Non repris : valeurs lues seulement sur graphiques ; la page OCDE « The employment impact of AI » a renvoyé un défi anti-robot (noté dans `veille_inaccessibles.csv`, non contourné).

Rejouer depuis la racine de CAP : `python3 -I bascule-ia/echanges/entrants/veille-2026-12-04-soir/integrer_soir.py --cap .` (contrôle seul) ; `--ecrire` s'arrête sans rien écrire si le lot est déjà intégré.
