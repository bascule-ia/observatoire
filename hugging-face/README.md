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
configs:
- config_name: evenements
  data_files: "data/evenements.csv"
  sep: ";"
  default: true
- config_name: scenarios_actifs
  data_files: "data/scenarios_actifs.csv"
  sep: ";"
- config_name: consequences
  data_files: "data/consequences.csv"
  sep: ";"
- config_name: acteurs
  data_files: "data/acteurs.csv"
  sep: ";"
- config_name: evenement_acteurs
  data_files: "data/evenement_acteurs.csv"
  sep: ";"
- config_name: decisions_par_chemin
  data_files: "data/decisions_par_chemin.csv"
  sep: ";"
- config_name: impacts_chiffres
  data_files: "data/impacts_chiffres.csv"
  sep: ";"
- config_name: estimations_historique
  data_files: "data/estimations_historique.csv"
  sep: ";"
- config_name: estimations_reexaminees
  data_files: "data/estimations_reexaminees.csv"
  sep: ";"
- config_name: estimations_par_seuil
  data_files: "data/estimations_par_seuil.csv"
  sep: ";"
- config_name: estimations_selon_un_choix
  data_files: "data/estimations_selon_un_choix.csv"
  sep: ";"
- config_name: sources_references
  data_files: "data/sources_references.csv"
  sep: ";"
- config_name: evenement_sources
  data_files: "data/evenement_sources.csv"
  sep: ";"
- config_name: documents
  data_files: "data/documents.csv"
  sep: ";"
- config_name: documents_evenements
  data_files: "data/documents_evenements.csv"
  sep: ";"
- config_name: documents_scenarios
  data_files: "data/documents_scenarios.csv"
  sep: ";"
- config_name: donnees_quantitatives
  data_files: "data/donnees_quantitatives.csv"
  sep: ";"
- config_name: contradictions
  data_files: "data/contradictions.csv"
  sep: ";"
- config_name: dictionnaire_des_champs
  data_files: "data/DICTIONNAIRE-DES-CHAMPS.csv"
  sep: ";"
---

# Bascule IA — Observatoire des impacts de l'IA

Données de référence de [bascule-ia.org](https://bascule-ia.org), observatoire public et gratuit des impacts de l'intelligence artificielle, par Clément RICHIN.

Pour chaque activité (12 fonctions communes à toute organisation) et chaque enjeu (emploi, revenus, pouvoir, santé, environnement…), l'observatoire décrit des événements possibles, leurs chemins, leurs probabilités estimées, leurs bénéfices et leurs risques, les personnes concernées et les acteurs qui peuvent les orienter, avec leurs sources.

## Contenu

Les tables CSV ont pour séparateur « ; » : `pandas.read_csv(chemin, sep=";")`, ou `load_dataset("bascule-ia/observatoire", "evenements")`.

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
| `scenarios_actifs.csv` | Un scénario actif par ligne (SC-001 à SC-186) : thème, titre, événement suivi, estimations par horizon, page du site, fichier détaillé |
| `scenarios-top100.json` | Référentiel détaillé des scénarios SC-001 à SC-151 (nom historique, sans plafond de 100 ; le classement est éditorial) |
| `scenarios-<dossier>-<date>.json` | Scénarios SC-152 à SC-186 : mécanisme, conséquences, acteurs, limites et sources |
| `scenarios-actifs.json` | Index des scénarios actifs et archivés |

## Précautions de lecture

- Les probabilités sont le jugement argumenté d'un seul estimateur, Claude (modèle d'IA), pas des prévisions calibrées. Chacune porte sur un événement précis (seuil, population, date).
- `evenements.csv` et `observatoire.json` gardent les estimations de référence de novembre 2026. Les réévaluations affichées sur le site sont dans `estimations_historique.csv` et `estimations_reexaminees.csv`.
- Ce qui n'est pas mesuré est indiqué comme tel ; aucun événement n'est étiqueté globalement « positif » ou « négatif ».
- Les chemins peuvent coexister ; leurs probabilités ne s'additionnent pas.

## Licence et citation

Version archivée et citable : DOI [10.5281/zenodo.24751081](https://doi.org/10.5281/zenodo.24751081).

Textes, analyses et données originales : [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr). Citer « Bascule IA, par Clément RICHIN », avec un lien vers la source, et indiquer les modifications. Les études et données de tiers citées gardent leurs propres conditions.

Code et version à jour : [github.com/bascule-ia/observatoire](https://github.com/bascule-ia/observatoire). Corrections et sources : bouton « Proposer une correction ou une source » sur chaque fiche du site, ou contact@bascule-ia.org.

Mise à jour automatique depuis GitHub à chaque changement des données.
