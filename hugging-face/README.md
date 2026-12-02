---
license: cc-by-4.0
language:
- fr
- en
pretty_name: Bascule IA — Observatoire des impacts de l'IA
tags:
- ai-impact
- labor
- employment
- public-policy
- forecasting
- france
size_categories:
- 1K<n<10K
---

# Bascule IA — Observatoire des impacts de l'IA

Données de référence de [bascule-ia.org](https://bascule-ia.org), observatoire public et gratuit des impacts de l'intelligence artificielle, par Clément RICHIN.

Pour chaque activité (12 fonctions communes à toute organisation) et chaque enjeu (emploi, revenus, pouvoir, santé, environnement…), l'observatoire décrit des événements possibles, leurs chemins, leurs probabilités estimées, leurs bénéfices et leurs risques, les personnes concernées et les acteurs qui peuvent les orienter, avec leurs sources.

## Contenu

| Fichier | Contenu |
|---|---|
| `observatoire.json` | Entrée de référence : 216 événements, leurs estimations, lectures par activité, par conséquence et par thème |
| `evenements.csv` | Un événement par ligne, avec son identifiant stable (ex. `EVT-EMP-T1`) |
| `consequences.csv`, `acteurs.csv`, `decisions_par_chemin.csv` | Conséquences, acteurs et leviers rattachés aux événements |
| `sources_references.csv`, `evenement_sources.csv` | Plus de 2 000 références et leur rattachement aux événements |
| `RELATIONS.csv` | Liens entre tables |
| `DICTIONNAIRE-DES-CHAMPS.csv` | Définition de chaque champ |
| `02-METHODE-D-ESTIMATION.md` | Méthode d'estimation des probabilités |
| Autres tables CSV | Connaissances et relations des acteurs, contradictions, documents, estimations par seuil ou selon un choix… (voir le dictionnaire) |
| `scenarios-top100.json` | Présélection de 100 scénarios prospectifs (à auditer, pas un classement validé) |

## Précautions de lecture

- Les probabilités sont le jugement argumenté d'un seul estimateur, Claude (modèle d'IA), pas des prévisions calibrées. Chacune porte sur un événement précis (seuil, population, date).
- Ce qui n'est pas mesuré est indiqué comme tel ; aucun événement n'est étiqueté globalement « positif » ou « négatif ».
- Les chemins peuvent coexister ; leurs probabilités ne s'additionnent pas.

## Licence et citation

Version archivée et citable : DOI [10.5281/zenodo.24751081](https://doi.org/10.5281/zenodo.24751081).

Textes, analyses et données originales : [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr). Citer « Bascule IA, par Clément RICHIN », avec un lien vers la source, et indiquer les modifications. Les études et données de tiers citées gardent leurs propres conditions.

Code et version à jour : [github.com/bascule-ia/observatoire](https://github.com/bascule-ia/observatoire). Corrections et sources : bouton « Proposer une correction ou une source » sur chaque fiche du site, ou contact@bascule-ia.org.

Mise à jour automatique depuis GitHub à chaque changement des données.
