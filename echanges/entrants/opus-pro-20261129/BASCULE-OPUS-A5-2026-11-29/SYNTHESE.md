# Bloc A5 : bénéfices et risques possibles des deux côtés

Lot du 29 novembre 2026, pour Clément. Il couvre les 129 événements de `chemins/benefices-risques-a-documenter.csv`.

**Indépendance.** Ce lot n'est pas une validation indépendante de ce que d'autres modèles Claude ont produit. Quatre agents Claude ont fait la lecture, de 30 à 33 événements chacun, avec une consigne commune (`methode/BRIEF.md`). Claude Opus a ensuite contrôlé les 281 passages cités, l'exhaustivité des côtés et les comptes.

**Statut.** Ce sont des propositions. Il n'y a ni probabilité ni ampleur nouvelle. Chaque scénario est « possible », pas certain. Les limites sont rangées à part, dans `LIMITES.csv`.

## Ce qui est livré

- `BENEFICES-RISQUES-129-EVENEMENTS.json` : pour chaque événement, les champs `benefices_possibles` et `risques_possibles`. Chaque entrée donne le libellé, la population, le mécanisme, le statut de preuve et les sources. Les sources précisent le passage, le fichier et le territoire de la mesure. Le fichier contient aussi `cote_laisse_vide` (avec sa raison), `statuts_des_libelles_non_relus` et `limites`.
- `BENEFICES-RISQUES-A-PLAT.csv` : la même chose, à raison d'une ligne par scénario, libellé ou côté vide.
- `LIMITES.csv` : 202 limites, une par ligne.

## Comptes (`COMPTES-A5.json`)

| Côté | mesure citée en France | mesure citée ailleurs | non mesuré | jugement de l'auteur |
|---|---|---|---|---|
| Bénéfices possibles (35) | 5 | 15 | 15 | — |
| Risques possibles (106) | 11 | 24 | 71 | — |
| Libellés existants non relus (110) | 15 | 17 | 63 | 15 |

Ces nombres incluent les 24 scénarios de l'hypothèse de Clément.

- **Côtés laissés vides : 21.** Le côté bénéfices est vide pour 17 événements, le côté risques pour 3, et les deux pour 1 (EVT-AUT-A3, un événement qui est une opinion de panel). La raison est écrite chaque fois. Le plus souvent, l'événement est une dégradation dont aucun bénéfice ne peut être dit honnêtement, ou une décision sans effet direct mesurable.
- **Libellés non relus : 110, contre 109 annoncés par le mandat.** J'ai recompté les conséquences du référentiel qui sont absentes de `LIBELLES-DE-CONSEQUENCES.csv`, et l'écart d'un libellé porte sur un seul événement. Les 110 ont tous un statut.
- **Mesure d'usage et mesure d'effet.** Une mesure d'usage ou d'adoption n'est pas une mesure d'effet. Les relecteurs l'ont écrit dans la remarque chaque fois que la question se posait.
- **Aucun effet n'est attribué à l'IA en France.** Aucune des « mesures citées » en France ne mesure un effet attribuable à l'IA pour l'événement lui-même. Ce sont des précédents, des niveaux ou des usages.

## Hypothèse de Clément : formation

Elle est traitée pour les 6 événements éducation, avec 4 scénarios chacun, signés « hypothèse de Clément ».

| Scénario | Ce qui est mesuré | Territoire |
|---|---|---|
| Bénéfice possible : apprentissage très personnalisé | Essais randomisés aux États-Unis (Kestin et al. 2025, étudiants en physique) et au Nigeria (Banque mondiale, secondaire). En France, il n'existe qu'une appréciation du Conseil national du numérique, pas une mesure. | États-Unis, Nigeria |
| Risque possible : perte d'autonomie | Essai randomisé en Turquie (Bastani et al., lycée, mathématiques) : résultats inférieurs à l'examen passé sans l'outil. En France, seulement des mesures d'usage. | Turquie |
| Risque possible : isolement | Un seul essai randomisé, sur des adultes et non des élèves (Fang et al., arXiv 2503.17473) ; le territoire n'est pas précisé dans le résumé lu. En France, seulement une enquête d'usage. | non précisé |
| Risque possible : triche | Fraudes au baccalauréat 2025 attribuées à l'IA (dossier de presse du ministère) et un sondage étudiant (Ipsos bva – Epita). | France |

## Contrôles et profondeur de lecture

- 281 passages sont cités. `rejouer.py` les retrouve tous, mot pour mot à l'espacement près, dans les pièces jointes.
- `sources/pieces/` contient 130 pièces locales, sous leur chemin d'origine. Les pages lues en ligne sont dans `sources/lot0` et `sources/lot1` :
  - arXiv 2503.17473 ;
  - un article de presse sur l'étude de l'Ofcom, marqué presse, car la page de l'Ofcom a répondu 403 et n'a pas été contournée.
- Les pièces ont été lues par extraits, pas en entier. Chaque événement a un champ `profondeur_de_lecture`.
- **Références non retrouvées localement.** REF-PI-18, E36 (DREES), SDES, Opco 2i et REF-PSC-24 n'ont pas de pièce locale. Leurs chiffres sont repris du dossier sans relecture, et c'est écrit dans la remarque.

## Ce qui reste

- Lire les originaux qui ne sont connus que par la presse : le rapport de la Cour des comptes sur France Travail, l'Ofcom (accès refusé) et les PDF E28, E01 et E66.
- Trois événements sont en limite de l'éducation et n'ont pas reçu l'hypothèse de Clément : EVP-PJ3-C1, EVP-PMC4-C1 et EVT-POP-B1. Les étendre à une lecture plus large est une décision qui revient à Clément.

## Rejouer

```bash
python3 -I rejouer.py
```
