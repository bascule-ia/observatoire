# Lot entrant : webinaires des 1er et 2 décembre 2026

Complément de la [veille du 1er décembre](../veille-2026-12-01/README.md), demandé par Clément le 4 décembre 2026 : intégrer à Bascule IA ce que les webinaires de la semaine apportent. Point de départ : les analyses faites par Codex dans CAP (`docs/pro/prospection/ANALYSE-WEBINAIRES-2026-12-01-02.md`, `livrables-codex-2026-12/2026-12-02-budgetlab-transcript/analyse-fr.md`). Les sources publiques citées ont été relues à leur adresse ; seuls les passages retrouvés mot pour mot sont intégrés.

| Élément | Rôle |
|---|---|
| `resultats/WEBINAIRES.json` | Résultat au format de la veille : 9 documents, 2 acteurs, 1 contradiction |
| `integrer_webinaires.py` | Ajout incrémental (numéros `DOC-VEI-0187` à `0195`, rien n'est renuméroté), contrôle des passages, puis enrichissement des scénarios sans toucher aux rangs, verdicts ni probabilités |
| `CONTROLE.json` | 37 passages sur 37 retrouvés |
| `pieces/` | Extractions texte des pages lues (non exportées au dépôt public) ; empreintes des originaux dans `pieces/SHA256-ORIGINAUX.txt` |

Ce qui n'est pas intégré : les cinq vidéos de la conférence Banque mondiale et leurs transcriptions (restées sur l'ordinateur de Clément) ; l'enregistrement SUERF du 3 décembre (son inaudible, aucune transcription) ; le webinaire IGuard/IADVICE (démonstration commerciale) ; les essais de capture Teams, Zoom et Meet et la rencontre LaBase (hors sujet pour l'observatoire). Le texte original du FMI et deux tribunes VoxEU ont répondu « accès refusé » : leurs chiffres viennent d'un résumé de presse et de la présentation orale, ce que la fiche indique.

Rejouer depuis la racine de CAP : `python3 -I bascule-ia/echanges/entrants/veille-2026-12-04-webinaires/integrer_webinaires.py --cap .` (contrôle seul) ; `--ecrire` n'est à lancer qu'une fois, sur un état qui ne contient pas encore ces documents.
