# Lot entrant : conférence MES–SUERF, jour 2 (4 décembre 2026)

« Artificial Intelligence, Innovation, and Debt Sustainability in the Euro Area », Mécanisme européen de stabilité et SUERF, Luxembourg, 3 et 4 décembre 2026. Supports officiels : <https://www.suerf.org/events/artificial-intelligence-innovation-and-debt-sustainability-in-the-euro-area/>. Suite du lot du jour 1 (`../veille-2026-12-04-suerf/`), même demande de Clément du 4 décembre 2026 : n'intégrer que les apports nouveaux et sourcés.

| Élément | Rôle |
|---|---|
| `resultats/SUERF-JOUR2.json` | 5 documents (une présentation par intervenant du jour 2), 1 contradiction |
| `integrer_suerf_jour2.py` | Copie de `integrer_suerf.py` (jour 1) : ajout incrémental (`DOC-VEI-0203` à `0207`), contrôle des passages, enrichissement des scénarios sans toucher aux rangs, verdicts ni probabilités ; met aussi à jour le statut de deux ressources attendues |
| `CONTROLE.json` | 25 passages sur 25 retrouvés mot pour mot |
| `pieces/` | Extractions texte des cinq PDF (`pdftotext -layout`, non exportées au dépôt public) ; empreintes des originaux dans `pieces/SHA256-ORIGINAUX.txt` |

## Comparaison avec ce que la base contenait déjà

- **Kerbl (OeNB)** : les diapositives reprennent l'article de 2025 (DOC-VEI-0163, version de travail ; DOC-VEI-0164, FSR 50) et ses quatre scénarios, déjà traduits en SC-143 à SC-145 et SC-114. Pas de nouvelle estimation. Trois éléments absents de 2025 sont repris : un canal d'inflation dans le scénario d'IA rapide (« Higher inflation at each level of unemployment », hypothèse de scénario selon l'auteur), l'argument « l'IA progresse le plus vite dans les domaines vérifiables, et les banques sont du logiciel », et la conclusion « Smaller European banks rather negatively affected ». Le graphique METR n'est pas repris : ses valeurs récentes sont, selon la diapositive, déduites via AI 2027 Tracker.
- **BEI / BRI (Wolski et al.)** : le document de travail était dans la base par extraits (DOC-VEI-0108, 0179 : pas d'effet négatif sur l'emploi, gains concentrés). Nouveau : environ 4 % de productivité en plus chez les adoptants ; ordre de grandeur agrégé illustratif de 0,3 point par an avec l'adoption effective et 1,2 point si toutes les entreprises adoptaient (2019-2024) ; complémentarité logiciel et formation ; premier test sur l'IA générative (EIBIS 2026) ; attentes des dirigeants à l'été 2026 (léger recul des effectifs à trois ans, enquêtes « Firm Data on AI » citées).
- **Popper et Schult** : absent de la base. Modèle où le producteur d'IA garde une part de son IA pour lui ; l'IA peut devenir moins chère et se diffuser lentement ; profits du producteur bien plus réactifs que les salaires ; taux réel plus haut si l'adoption est rapide. L'affirmation d'Anthropic (plus de 90 % de son code écrit par Claude en septembre 2026) est citée par les auteurs ; elle reste une déclaration de l'entreprise.
- **McIndoe-Calder (ESRI)** : absent de la base. PME irlandaises : adoption en hausse d'environ 70 % entre 2024 et 2025, intentions d'investir à 3 sur 10, écart avec les grandes entreprises qui persiste.
- **Gaviano et al.** : le papier était dans la base par son résumé (DOC-VEI-0180). Nouveau : les chiffres (+0,9 point de détention d'actions, +0,43 et +0,48 point de repositionnement après ChatGPT), l'inégalité de couverture selon la richesse, et l'enquête Pew 2026 citée (60 % des Français attendent moins d'emplois d'ici vingt ans).

Aucune probabilité, aucun rang ni verdict modifié : ces supports documentent des mécanismes et des mesures partielles, pas des prévisions. Contradiction ajoutée : les données d'entreprises (pas de recul net de l'emploi) face aux attentes des dirigeants (léger recul attendu).

Non intégré : les valeurs lues seulement sur des graphiques (adoption UE/États-Unis 2026, effet de l'IA générative par taille), sauf les deux étiquettes du scénario agrégé de la BEI, vérifiées visuellement sur la diapositive.

Rejouer depuis la racine de CAP : `python3 -I bascule-ia/echanges/entrants/veille-2026-12-04-suerf-jour2/integrer_suerf_jour2.py --cap .` (contrôle seul) ; `--ecrire` n'est à lancer qu'une fois.
