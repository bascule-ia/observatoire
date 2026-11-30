# Parcours — copie de travail avec les vingt-deux corrections de la revue critique (27 novembre 2026)

Copie de `parcours-v13/` où sont appliqués les vingt-deux constats de la revue critique (quatre bloquants, quatorze importants, quatre éditoriaux). **Le lot intégré, le site, le dépôt, les 216 événements et toutes les probabilités sont inchangés** : cette copie ne remplace rien tant qu’elle n’est pas reprise. Aucun constat de la revue ne reste ouvert dans les parcours ; les corrections qui touchent le corpus lui-même restent à décider.

- `JOURNAL-CORRECTIONS-REVUE.csv` : avant, après et motif pour chaque correction ; ce qui n’est pas appliqué.
- `dossiers/`, `json/`, `apercu_parcours.html`, `LIENS-TYPES.csv`, `SOURCES-NOUVELLES.csv` : régénérés.
- `calculs/specs_parcours.py`, `generer_parcours.py`, `controler_parcours.py` : modifiés.
- Les autres fichiers (`CORRECTIONS-*.csv`, `PROTOCOLE-DE-TEST-LECTEURS.md`, `BLOCAGES.csv`, `LACUNES-PRIORITAIRES.csv`) sont ceux du lot d’origine.

Ce qui change dans les données :

- deux types de lien nouveaux, « condition favorable » et « observation de contexte » ;
- dans les arbres JSON : `nature_de_la_preuve` sur quatre liens ; `sens` et `sens_libelle` sur les liens entre un chemin et un événement ; `nature` sur les conditions ; `ampleur_de_la_consequence` et `avertissement` sur les conséquences ; `propositions_non_instruites` sur les bifurcations ;
- deux nœuds nouveaux dans le parcours service public, `SER-B1:service` et `SER-B1:budget`, options de la bifurcation ; deux chemins de pratique en sortent.

Liens de fond après correction (39) : aucun « causal étayé », 2 conditions nécessaires (par définition), 4 conditions favorables, 2 associations observées, 5 observations de contexte, 19 rapprochements hypothétiques, 7 « aucun lien établi ».

Pour régénérer et contrôler, en donnant le dossier des livrables intégrés :

```bash
python3 calculs/generer_parcours.py ../livrables-claude-2026-11-27-v13c
```

```bash
python3 calculs/controler_parcours.py ../livrables-claude-2026-11-27-v13c
```

Résultat attendu : 83 contrôles conformes, dont 25 propres à ces corrections.
