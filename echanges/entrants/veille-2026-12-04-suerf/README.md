# Lot entrant : conférence MES–SUERF, jour 1 (3 décembre 2026)

« Artificial Intelligence, Innovation, and Debt Sustainability in the Euro Area », Mécanisme européen de stabilité et SUERF, Luxembourg, 3 et 4 décembre 2026. Programme et supports officiels : <https://www.suerf.org/events/artificial-intelligence-innovation-and-debt-sustainability-in-the-euro-area/>. Demande de Clément du 4 décembre 2026 (reprise de la note de Dot) : n'intégrer que les apports nouveaux et sourcés.

| Élément | Rôle |
|---|---|
| `resultats/SUERF-JOUR1.json` | 7 documents (une présentation par intervenant du jour 1), 1 contradiction, 1 ressource attendue (jour 2) |
| `integrer_suerf.py` | Copie du modèle `veille-2026-12-04-webinaires/integrer_webinaires.py` : ajout incrémental (`DOC-VEI-0196` à `0202`), contrôle des passages, enrichissement des scénarios sans toucher aux rangs, verdicts ni probabilités |
| `CONTROLE.json` | 38 passages sur 38 retrouvés mot pour mot |
| `pieces/` | Extractions texte des sept PDF (non exportées au dépôt public) ; empreintes des originaux dans `pieces/SHA256-ORIGINAUX.txt` |

Ce qui est nouveau par rapport à la base : Lambertini (EPFL), de Mooij (FMI), Koźluk (OCDE), Khayyeri (QuTwo), Arce (BCE) n'y figuraient pas ; Smets (BRI) et Strauch (MES) y figuraient par des supports antérieurs (DOC-VEI-0171, 0181, 0182) : seuls leurs éléments nouveaux sont repris (lien dette publique – liquidité – non-banques ; écart d'adoption 11 → 29 points et pays très endettés en retard).

Deux apports pour Bascule IA, sans en tirer de prédiction : (1) un gain mesuré sur une tâche ne dit ni ce que gagne l'économie, ni qui capte la valeur (Koźluk ; Lambertini : « GDP is not GNI ») ; (2) une perte de liquidité sur la dette publique peut amplifier un choc de financement (Smets). Rien ici ne montre que l'IA déclenche une crise. Aucune probabilité n'a été modifiée : les diapositives n'apportent pas de mesure qui justifierait de réviser un verdict.

Non intégré : les valeurs lues seulement sur des graphiques (BCE, BRI) ; les chiffres d'emploi des jeunes nordiques de la présentation Khayyeri, sans attribution précise par pays. Jour 2 (4 décembre : BEI, Popper, Calder, Kerbl, Gaviano) : supports pas encore publiés au moment de l'intégration ; les travaux de Kerbl (DOC-VEI-0163 à 0165) et de la BEI/BRI (DOC-VEI-0108, 0179) sont déjà dans la base, la comparaison se fera quand les diapositives seront en ligne.

Rejouer depuis la racine de CAP : `python3 -I bascule-ia/echanges/entrants/veille-2026-12-04-suerf/integrer_suerf.py --cap .` (contrôle seul) ; `--ecrire` n'est à lancer qu'une fois.
