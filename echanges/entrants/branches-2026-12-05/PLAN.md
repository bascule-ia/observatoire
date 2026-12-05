# Branches complètes de Bascule IA : plan du 5 décembre 2026

Demande de Clément (5/12) : « l'objectif est de faire des branches complètes : connecter les nouvelles infos et vérifier les anciennes hypothèses et calculs ». Règle de Clément : toute nouvelle donnée qui touche Bascule IA est intégrée directement, ancienne valeur à l'historique, sources citées.

## Constat de départ (mesuré le 5/12 à 7 h)

- Aucun document de veille `DOC-VEI` n'est relié à un événement : 303 documents, reliés seulement aux scénarios (`documents_scenarios.csv`). La semaine compte 117 documents (DOC-VEI-0187 à 0303), 358 chiffres dans `donnees_quantitatives.csv`.
- `veille-2026-12-05-nuit13` et `nuit14` ne sont pas versés (pièces seules : Insee Première 2108, textes complets NBER w36050, w36057, w36084, w36045, w36021).
- Rechiffrage des 45 : fait le 4/12, mais seulement dans `dist/corrections-finales-data.js` (et `estimations_reexaminees.csv`) ; `evenements.csv`, `observatoire.json`, `estimations_historique.csv` gardent l'ancienne valeur pour 36 événements.
- 216 événements : 41 sans conséquence positive, 49 sans négative, 90 sans ampleur affichée, 84 sans ligne dans `impacts_chiffres.csv`, 115 en confiance faible, 123 sources fragiles sur 78 événements, 99 signaux de révision portant sur 2026 (68 événements).
- Arithmétique : 191 formules recalculées, 183 concordantes, 6 arrondis, 2 non recalculables (EVT-AUT-A1).
- Branches les plus incomplètes : CQ LIENS, CONTROLE, STABILITE, ORGANISATIONS, SCIENCES ; FN JURIDIQUE, RH, ADMINISTRATION ; préfixes EVP, LIE, AUT.

Données de cadrage (hors dépôt) : `/tmp/bascule-cadrage/` : `completude_branches.csv`, `flags_evenements.json`, `docs_candidats.csv|json` (événements candidats par document, heuristique à valider), `signaux_2026.csv`, `sources_faibles.csv`, `recalcul_impacts.json`, `lots/lot{A,B,C}_{evenements,documents}.csv`.

## Règle d'écriture

Les lots A à E n'écrivent QUE dans `bascule-ia/echanges/entrants/branches-2026-12-05/lot-X/` : `resultats/lot-X.json` et, au besoin, `pieces/`. Rien dans `dist/`, `docs/`, ni dans les CSV d'export. Le lot F écrit seulement `integrer_branches.py` dans ce dossier. Une seule session intègre ensuite.

Nouveaux codes de référence : `REF-VEI-<n° du document>-<nn>`.

Format commun de `lot-X.json` :

```
{"lot":"A",
 "liens":[{"document","evenement","lien":"renforce|fragilise|nuance|mesure_directe|contexte","grandeur","valeur","unite","nature","territoire","comparabilite":"meme_champ|autre_champ|autre_pays","passage":"mot pour mot","fichier_local","explication"}],
 "references_nouvelles":[{les 22 champs de exports-v13/sources_references.csv, "evenements":[…]}],
 "consequences_nouvelles":[{"evenement","sens":"positive|negative","consequence","population_concernee","niveau_de_la_population","nature","documents":[…]}],
 "ampleurs":[{"evenement","grandeur","valeur","unite","nature","formule":"ref('…')…","note","documents":[…]}],
 "estimations":[{"evenement","ancienne_centrale","centrale","fourchette","motif","signal","sources":[…]}],
 "references_limites":[{"code","ajout_limite","remplacee_par"}],
 "documents_maj":[{"document", champs modifiés…}],
 "non_relies":[{"document","raison"}],
 "bilan":"5 à 10 lignes pour l'intégrateur"}
```

Un `passage` doit être retrouvé tel quel (après `norm()` de `veille-2026-12-01/integrer.py`) dans la pièce citée, comme le fait `veille-2026-12-05-nuit7/integrer_nuit7.py`. Aucune estimation proposée sans signal atteint et sans source. Une conséquence n'est jamais étiquetée globalement positive/négative pour une branche : on documente les deux sens, « non mesuré » si non mesuré.

## Lots

- **A, emploi et travail** : `lotA_*.csv` (38 événements EVT-EMP-*, EVP-PRR*, PJ*, PAS* ; 144 documents dont 46 de la semaine). Priorité : EMP-A1, A3, C1, T2, C4, A2, A8, A6.
- **B, organisations, valeur, finance, stabilité, pratiques de gestion** : `lotB_*.csv` (88 événements ; 72 documents dont 29 de la semaine).
- **C, pouvoir, contrôle, sciences, santé, liens, éducation, population, ressources, industrie, EVP-PSC** : `lotC_*.csv` (90 événements ; 87 documents dont 42 de la semaine). Priorité : LIENS, CONTROLE, STABILITE, SCIENCES.
- **D, signaux 2026 et estimations** : 99 verdicts (atteint, non atteint, pas encore publié, champ différent) avec source ou date attendue ; estimation seulement si signal atteint ; proposition de lignes `estimations_historique.csv` pour les 36 rechiffrages restés dans la couche de corrections ; texte corrigé du § 4 de `AGENTS.md` du dépôt public. Remplit `estimations` et `liens` de type `mesure_directe`.
- **E, références, pièces en attente et calculs** : aidants et projections selon `docs/pro/fin-de-quota/B-METHODE-AIDANTS-PROJECTIONS.md` ; DOC-VEI-0239 à 0250 enrichis à partir de nuit13/nuit14 ; sources fragiles remplaçables par une source primaire du corpus ; formules EVT-AUT-A1 ; relecture dans la pièce des 20 lignes d'ampleur non auditées les plus affichées ; 40 lignes de `contradictions.csv` rattachées à des événements.
- **F, outil d'intégration** : `integrer_branches.py` (essai à blanc par défaut, `--ecrire`, idempotent), qui crée `exports-v13/documents_evenements.csv` (+ RELATIONS, DICTIONNAIRE, _fichiers.json, connaissances.json), ajoute les références à `sources_references.csv` et `atlas-v13-data.js:references`, garde `evenements.csv` et `observatoire.json` figés, pose les ajouts dans une clé `ajouts_2026_12_05` (et `rechiffrage_2026_12_05`) de `corrections-finales-data.js` sans réécrire les autres clés, les lit dans `corrections-finales-lecture.js` et `variantes/claude-2026-11-29/construire-donnees.cjs`, ajoute les lignes d'export datées ; contrôles `check-v13.cjs`, `check-horizontal.cjs`.
