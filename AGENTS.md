# Bascule IA — porte d'entrée pour les agents

**Pour ajouter une information ou publier : lire d'abord [VEILLE.md](VEILLE.md)** (source unique, un lot par jour, ce qui se publie sans demander).

Après un changement visible : regarder l'écran avant de publier ([.claude/skills/verify/SKILL.md](.claude/skills/verify/SKILL.md)).

Cette page suffit pour trouver les données, leur provenance et la façon de reconstruire le site, sans historique de conversation. Elle décrit le dépôt tel qu'il est publié. Auditer ces fichiers ne revient pas à valider le fond : les contrôles automatiques vérifient la cohérence, pas le sens des sources.

Citer : « Bascule IA, par Clément RICHIN », avec l'adresse de la page ou du fichier utilisé. Textes et données : CC BY 4.0. Code : MIT.

## 1. Carte du système

```
sources (études, statistiques, textes officiels)
  → événements datés et mesurables, avec probabilité estimée      exports-v13/evenements.csv
  → chemins (ce qu'une organisation peut faire d'une pratique)     decisions_par_chemin.csv
  → conséquences possibles, positives et négatives                 consequences.csv, fiches consolidées
  → ampleur, populations, part attribuable à l'IA                  impacts_chiffres.csv, champs de l'événement
  → acteurs et leviers                                              acteurs.csv, evenement_acteurs.csv
  → affichage : arbre horizontal de l'accueil                      dist/index.html + explorateur-horizontal-data.json
```

Deux entrées de lecture sur les mêmes événements : **par activité** (12 fonctions `FN-…`, leurs pratiques et leurs chemins) et **par conséquence** (15 familles `CQ-…`).

Règles du modèle (reprises de `exports-v13/observatoire.json`, champ `meta.regles`) :

- Un événement correspond à un identifiant et à une seule estimation de référence.
- Quatre grandeurs restent séparées : la probabilité que l'événement survienne, l'ampleur de ses conséquences, la part attribuable à l'IA et la confiance dans l'estimation.
- Aucune probabilité jointe n'est calculée : la compatibilité entre deux estimations n'est démontrée pour aucun couple.
- Une valeur vide ou `null` signifie « absent », jamais zéro.
- Un événement proposé mais non instruit n'a pas de probabilité active.

## 2. Fichiers de référence, fichiers générés, archives

| Rôle | Fichiers | À faire |
|---|---|---|
| **Référence** (la vérité du modèle) | `dist/exports-v13/observatoire.json` (216 événements) et ses tables CSV, décrites par `DICTIONNAIRE-DES-CHAMPS.csv` (chaque champ) et `RELATIONS.csv` (clés et renvois entre tables) | Lire et citer |
| **Méthode** | `dist/exports-v13/02-METHODE-D-ESTIMATION.md`, `EXEMPLE-COMPLET.md`, `dist/method.md`, `dist/evaluation-method.md` | Lire avant d'interpréter une probabilité |
| **Corrections appliquées à l'affichage** | `dist/corrections-finales-data.js` (faits et titulaires vérifiés ; rechiffrage du 4 décembre, clé `rechiffrage` ; ajouts des branches du 5 décembre, clé `ajouts_2026_12_05` ; clé `rechiffrage_2026_12_05` réservée aux réexamens de probabilité, vide au 5 décembre), `dist/fiches-consolidees-data.js` (fiches de conséquences), `dist/consequences-audit-data.js` | Générés, ne pas éditer à la main |
| **Couche affichée** | `dist/explorateur-horizontal-data.json` (identique à `variantes/claude-2026-11-29/donnees.json`) | Générée : c'est ce que voit le lecteur |
| **Scénarios prospectifs** | `referentiel/scenarios-top100.json`, `dist/data/scenarios.json`, `dist/data/evaluations.json` | Référentiel ouvert, sans plafond ni quota de scénarios ; séparé des événements ; classement éditorial révisable |
| **Pages** | `dist/*.html`, `dist/en/` (anglais, partiel), `dist/scenarios/`, `dist/fiches/`, `dist/impacts/`, `dist/sujets/` | Générées ou éditoriales |
| **Base de connaissances de la veille** (1er décembre 2026) | `dist/veille-2026-12.md`, `dist/data/connaissances.json`, `dist/exports-v13/documents.csv`, `donnees_quantitatives.csv`, `documents_scenarios.csv`, `documents_evenements.csv` (depuis le 5 décembre 2026 : document de veille relié à un événement, passage vérifié), `acteurs_connaissances.csv`, `acteurs_relations.csv`, `veille_*.csv`, `contradictions.csv`, `contradictions_evenements.csv` (depuis le 5 décembre 2026 : contradiction rattachée aux événements qu'elle touche ; `contradictions.csv` n'ayant pas de clé, identifiant `CTR-` + 8 premiers caractères hexadécimaux du SHA-1 de « famille_de_veille\|hypothese », jointure aussi possible par ces deux champs), `scenarios_emergents.csv` | Documents, données, acteurs (`ACT-VEI-…`), relations sourcées et ressources attendues ; chaque affirmation porte sa nature ; les scénarios émergents ne sont pas intégrés au référentiel |
| **Travaux de recherche et lots reçus** | `echanges/` (matrice, arbitrages, lots reçus, retours), `recherche/` | Historique et justification ; pas une source de vérité directe |
| **Archives** | `dist/exports-v11/`, `dist/*-source.zip`, `dist/observation-accords/paquet-source.zip` | Versions antérieures, gardées pour la traçabilité |

## 3. Identifiants stables

| Objet | Forme | Où |
|---|---|---|
| Événement | `EVT-<THÈME>-<code>` (ex. `EVT-EMP-T1`), `EVP-<pratique>-<code>` pour les événements de pratique | `evenements.csv`, clé `evenement` |
| Conséquence | `<événement>-P<n>` (positive), `-N<n>` (négative) | `consequences.csv`, clé `id` |
| Chemin | `BR-…` | `decisions_par_chemin.csv`, couche affichée `chem` |
| Fonction / famille de conséquences | `FN-…` / `CQ-…` | couche affichée `fn`, `cq` |
| Acteur | `ACT-…` (`ACT-VEI-…` pour les acteurs ajoutés par la veille) | `acteurs.csv`, clé `acteur` ; fiches de connaissance dans `acteurs_connaissances.csv` |
| Document de la veille | `DOC-VEI-…` | `documents.csv`, clé `document` |
| Source de référence | `REF-…` | `evenement_sources.csv`, champ `code` |
| Scénario prospectif | `SC-001` et suivants, sans plafond (pas des rangs) | `referentiel/scenarios-top100.json`, `dist/data/scenarios.json` |

Limite connue : dans la couche affichée, les acteurs (`act`) sont numérotés par position. Pour un renvoi durable, utiliser `ACT-…` dans `acteurs.csv`.

Adresse directe d'un événement sur le site : `index.html#EVT-EMP-T1`.

## 4. Provenance

- Chaque événement renvoie à ses sources dans `evenement_sources.csv`, avec le type, l'organisme, la **nature** (donnée observée, intention déclarée, simulation…), la **limite** et l'URL.
- Les estimations portent leur estimateur, leur date, leur confiance et leur historique (`estimations_historique.csv`). Elles viennent d'un seul estimateur (un modèle d'IA, Claude), sont argumentées et ne sont pas calibrées.
- Réexamen du 4 décembre 2026 : les 45 estimations que les pièces relues le 29 novembre contredisaient en partie ont toutes été réexaminées ; aucune n'est plus « en réexamen ». 36 ont un nouveau chiffre, 9 gardent le leur. Le nouveau chiffre, l'ancien et le motif sont dans `estimations_reexaminees.csv` et dans `estimations_historique.csv` (ligne datée du 2026-12-04, l'ancienne ligne marquée « remplacée ») ; le site affiche le nouveau chiffre (`dist/corrections-finales-data.js`, clé `rechiffrage`). `evenements.csv` et `observatoire.json` gardent la valeur de la référence V13. Ce réexamen est un second jugement du même système, validé par Clément RICHIN, pas une mesure ni un avis indépendant.
- Branches complètes du 5 décembre 2026 : les documents de la veille (`DOC-VEI-…`) sont reliés aux événements dans `documents_evenements.csv` (lien renforce, fragilise, nuance, mesure directe ou contexte, avec un passage mot pour mot retrouvé dans la pièce par contrôle automatique). Les nouvelles références (`REF-VEI-<n° de document>-<nn>`, `REF-VEI-D-2026-12-05-<nn>` pour les pièces lues sans document de veille, et quelques références `REF-LIE-…`, `REF-POP-…`, `REF-AUT-…`) sont dans `sources_references.csv` et, pour celles qui sont rattachées à un événement, dans `evenement_sources.csv`. Conséquences, ampleurs et limites ajoutées sont datées dans leur table ; une conséquence « non mesuré » dit qu'aucune source lue ne la documente, pas qu'elle n'existe pas. Une valeur corrigée garde l'ancienne dans la couche d'affichage (`dist/corrections-finales-data.js`, clé `ajouts_2026_12_05`). Réexamen du même jour (lots M, N, O, 16 événements les plus documentés) : 4 probabilités baissent dans la couche d'affichage (clé `rechiffrage_2026_12_05`, ancienne valeur à l'historique) : EVT-EMP-A6 75 → 70, EVT-EMP-B3 45 → 35, EVT-EMP-T2 30 → 25, EVT-EMP-C1 65 → 60 ; `evenements.csv` et `observatoire.json` sont restés inchangés.
- Réexamen du 23 décembre 2026 (approuvé par Clément, jugement de Claude, révisable) : sept événements où des mesures 2026 (Eurostat, RTE) ont dépassé les repères (EVT-POP-A1, ORG-A1, EMP-T1, POU-A1, ORG-A2, RES-T1, RES-T2) ; couche d'affichage, clé `rechiffrage_2026_12_23`, historique et `estimations_reexaminees.csv` ; chances conditionnelles devenues contradictoires retirées. Script : `echanges/entrants/estimations-2026-12-23/reexaminer.py`.
- Réexamen du 25 décembre 2026 (approuvé par Clément, jugement de Claude, révisable) : EVT-VAL-A3 30 → 80 % (seuil de 5 Md€ inchangé) ; EVT-EMP-A8, seuils en milliers recalculés sur la base Insee révisée (≤ 30 574 et ≥ 31 500), probabilités inchangées ; clés `rechiffrage_2026_12_25`, `seuils_2026_12_25` et `seuils_libelles`, anciennes valeurs à l'historique. Script : `echanges/entrants/seuils-2026-12-25/appliquer.py`.
- Réexamen du 26 décembre 2026 (23 points approuvés par Clément, jugement de Claude, révisable) : couche d’affichage, clé `rechiffrage_2026_12_26` (probabilités ; trois événements « constatés », sans prévision active : EVT-ORG-C3, EVT-STA-A1, EVT-ORG-B1, une seule réussite pour la loi). Tout chiffre inférieur à 5 s’affiche « moins de 5 % » (codé 4). Script et note : `echanges/entrants/reexamen-2026-12-26/`.
- Passes mondiales du 5 décembre 2026 : la veille ne se limite plus à la France, à l'Europe et aux États-Unis. Documents `DOC-VEI-0304` à `0325` (Chine et Asie), `0326` à `0354` (Japon, Corée, Amérique latine, Israël, Golfe, Océanie, Canada, Asie du Sud-Est) et `0355` à `0362` (Afrique subsaharienne, Afrique du Nord et Moyen-Orient, Asie du Sud et du Sud-Est), familles de veille `ASIE-2026-12-05`, `MONDE-2026-12-05` et `MONDE2-2026-12-05`, puis `0373` à `0385` (passe ciblée sur l'Afrique, famille `AFRIQUE-2026-12-05`) : aucun institut statistique ni banque centrale africains consultés ne mesurent l'usage de l'IA, ce que SC-135 et SC-124 portent comme signal « non mesuré ». Trous connus, écrits dans le champ `sweep.limits` de `dist/data/scenarios.json` : Nigeria, Ghana, Éthiopie et Afrique francophone sans source primaire récente ; centres d'appels du Maghreb et des Philippines connus seulement par la presse ; aucune mesure d'effet en santé, éducation ou agriculture dans ces régions.
- Les grandeurs chiffrées ont leur nature et leur source dans `impacts_chiffres.csv`. Celles qui sont non auditées sont signalées.
- `PROVENANCE.json` donne l'empreinte SHA-256 de chaque fichier importé à la date de l'instantané.
- Les pièces officielles citées (Assemblée nationale, Sénat, Cour des comptes, Eurostat, accords d'entreprise publiés) sont jointes dans `dist/audit-consequences/sources/pieces/` et `dist/observation-accords/`. Les textes intégraux d'études de tiers ne sont pas republiés : suivre leur URL.

## 5. Reconstruire et contrôler

Il faut Python 3 et Node.js 18 ou plus récent, sans dépendance. Depuis la racine du dépôt :

```sh
python3 -B echanges/outils/construire_fiches.py      # fiches de conséquences → dist/fiches-consolidees-data.js
python3 -B echanges/outils/faits_opus.py             # faits vérifiés → dist/corrections-finales-data.js
python3 -B echanges/outils/titulaires_opus.py        # titulaires vérifiés → dist/corrections-finales-data.js
(cd dist && node ../variantes/claude-2026-11-29/construire-donnees.cjs ../variantes/claude-2026-11-29/donnees.json)
python3 -B echanges/outils/installer_presentation_opus.py   # accueil + explorateur-horizontal-data
python3 -B echanges/outils/ajuster_presentation_clement.py  # page « Qui je suis »
python3 -B echanges/outils/harmoniser_rubriques.py          # en-tête, pied de page et licence communs
python3 -B echanges/outils/ouvrir_referencement.py         # adresses canoniques, aperçus de lien, robots.txt, sitemap.xml
```

Contrôles :

```sh
node check-v13.cjs          # cohérence des 216 événements et des fiches
node check-horizontal.cjs   # arbre de l'accueil : événements, issues, chemins
python3 -m http.server 8765 --directory dist &   # ouvrir les pages en « .html » (les liens internes sont écrits sans extension, comme les sert Cloudflare) ; puis, avec Playwright installé :
BASCULE_URL=http://127.0.0.1:8765/exploration-detaillee.html node echanges/outils/controler_parcours.cjs   # 946 contrôles dans un vrai navigateur
```

Le 30 novembre 2026, cette suite, rejouée sur une copie neuve de ce dépôt, redonne `dist/` et `variantes/` à l'identique, fichier par fichier ; les deux contrôles sont conformes et le contrôle des parcours donne 946 conformes sur 946, sans erreur JavaScript.

La première version de ce dépôt venait d'un outil d'export, retiré le 24 décembre 2026 : ce dépôt est la seule source (voir VEILLE.md).

## 6. Version publiée

- Le site publié est le contenu de `dist/` sur la branche `main`. Chaque page porte une version de cache (`?v=AAAAMMJJx`) pour ses données.
- `dist/explorateur-horizontal-data.json`, champ `meta`, donne la date et la base des données affichées.
- Ce dépôt public est la seule source de Bascule IA depuis le 21 décembre 2026, sans données personnelles. Chaque mise à jour est un commit daté.

## 7. Ce qu'un agent ne doit pas conclure

- Une probabilité affichée porte sur **un événement précis** (seuil, population, échéance), pas sur un chemin ni sur une conséquence.
- « Non mesuré » et « probabilité non estimée » signifient que l'information manque, pas que l'effet est nul.
- Un bénéfice et un risque présentés côte à côte sont des possibilités, pas un bilan.
- Les noms d'acteurs indiquent des titulaires de fonctions, datés. Ils ne valent ni engagement ni responsabilité personnelle.

## Règle de couverture prospective — décision de Clément du 12 décembre 2026

Aucune limite de 100 scénarios, ni aucun autre plafond numérique, ne s'applique à la découverte, à l'instruction, à l'intégration ou à la présentation des scénarios. Le nom historique `scenarios-top100.json` est conservé pour la compatibilité des scripts et des liens ; il ne définit pas la portée du référentiel. La sélection et le classement sont des aides à la lecture, jamais des quotas ni des conditions d'admission. Privilégier la couverture des mécanismes distincts, y compris les signaux faibles interdisciplinaires ; documenter les preuves, limites, doublons et angles morts, sans fabriquer de probabilité. 

## Registre actif et archivage — décision du 2026-12-12

Le registre actif est `dist/data/scenarios-actifs.json` : index sans plafond, à lire avant les instantanés historiques. Chaque entrée pointe vers sa fiche et son fichier source. L'extension `dist/data/scenarios-frontieres-2026-12-12.json` contient 23 nouveaux scénarios actifs exploratoires, 35 sources, 28 acteurs, 20 mesures, 23 événements proposés non instruits et 320 relations et les objets historiques intégraux. SC-042 est remplacé par SC-152, SC-081 par SC-153. Un scénario remplacé est archivé, exclu des comptes et classements actifs ; sa fiche, ses sources, sa thèse, ses échéances et ses anciennes estimations restent consultables comme références historiques. Aucun identifiant réutilisé. Ne pas archiver les alternatives contradictoires ou les événements distincts. Aucune probabilité ni classement ajouté. Dossier : `dist/sujets/frontieres-technologiques.html`. Les fichiers monolithiques historiques (`referentiel/scenarios-top100.json`, `dist/data/scenarios.json`, évaluations et catalogues) demeurent des instantanés en attente de régénération ; utiliser l'index actif pour exclure les archives.

## Extension opacité humaine — 12 décembre 2026

Six scénarios actifs exploratoires SC-175 à SC-180, 11 sources, 11 acteurs, 8 mesures/intentions chiffrées, 116 relations et six événements proposés : `dist/data/scenarios-opacite-humaine-2026-12-12.json`. Page `dist/sujets/opacite-humaine.html`, reliée aux frontières technologiques et au registre actif. Aucun scénario archivé : les mécanismes sont distincts de SC-067, SC-078, SC-157 et SC-162. Aucun chiffre prospectif ni classement actif ajouté. Registre actif : 178 scénarios, 2 archives à cette mise à jour. Les anciens instantanés monolithiques restent à régénérer.

Version anglaise des deux dossiers du 12/12 (21/12/2026, règle FR+EN de Clément) : `dist/en/sujets/frontieres-technologiques.html` et `dist/en/sujets/opacite-humaine.html`, produites par `echanges/entrants/rattrapage-2026-12-21-dossiers-en/pages_en.py` à partir de `traductions-en.json` (clé = texte FR exact). Toute retouche d'une page FR de ces dossiers : ajouter la traduction des textes nouveaux puis relancer ce script (idempotent).

Liens entre fiches de scénarios (21/12/2026, lot 3 du rattrapage choisi par Clément) : chaque fiche FR et EN liste dans « Les autres futurs sur ce sujet » les scénarios à lire ensemble (mentions du texte, liens éditoriaux de `echanges/entrants/rattrapage-2026-12-21-liens/editorial.py`, cas d'usage partagés, dossiers du 12/12), dans les deux sens, et ses mentions « SC-xxx » sont cliquables. Script idempotent `lier.py` du même dossier, à relancer après tout nouveau scénario. Un lien n'est ni une cause ni une probabilité jointe.

Estimations de l'observatoire pour tout le référentiel (21/12/2026, lot 4 du rattrapage choisi par Clément) : chaque scénario actif de `referentiel/scenarios-top100.json` porte un champ `observatory_estimate` (événement vérifiable, probabilités par horizon = jugement de Claude, révisable ; pourquoi ; ce qui ferait monter ou baisser ; qui peut agir ; liens), affiché en FR et EN avant « Audit historique ». La probabilité éventuellement donnée par l'auteur reste dans `probability` ; rangs et verdicts inchangés. Script `echanges/entrants/rattrapage-2026-12-21-referentiel/estimer.py --ecrire`, une famille par fichier `famille_*.py` ; tout nouveau scénario reçoit la même estimation (règle de Clément du 17/12/2026).

## Hypothèse SC-181 « Les dirigeants, prochains exposés » — 17 décembre 2026

Hypothèse signée de Clément RICHIN, premier scénario publié selon sa règle du 17/12/2026 : chemin complet (probabilités par horizon, jugement de Claude révisable et sans effet sur le classement ; liens avec les autres hypothèses et sujets ; « qui peut agir » ; signaux ; sources), en FR et en EN. Données : `dist/data/scenarios-dirigeants-exposes-2026-12-17.json`. Pages : `dist/sujets/dirigeants-exposes.html` et `dist/en/sujets/dirigeants-exposes.html`, reliées depuis 12 fiches de scénarios (SC-016, 017, 023, 024, 110, 138, 139, 140, 142, 147, 149, 150) et le dossier Économie. Registre actif : 179 scénarios. Installateur idempotent : `echanges/entrants/hypothese-2026-12-17-dirigeants-exposes/installer.py <dist>`.

## Hypothèse SC-182 « Après les mannequins, toute la production d'images ? » — 21 décembre 2026

Hypothèse signée de Clément RICHIN (21/12/2026), à partir de l'article sur les mannequins remplacés par l'IA, selon sa règle du 17/12/2026 : chemin complet (probabilités par horizon 2028, 2030, 2035 et trois issues pour 2030, jugement de Claude révisable et sans effet sur le classement ; liens ; « qui peut agir » ; signaux ; 6 sources), en FR et en EN. Données : `dist/data/scenarios-production-images-2026-12-21.json`. Pages : `dist/sujets/production-images.html` et `dist/en/sujets/production-images.html`, reliées depuis 8 fiches (SC-007, 022, 028, 078, 112, 117, 138, 150) et le dossier Économie. Registre actif : 180 scénarios. Installateur idempotent : `echanges/entrants/hypothese-2026-12-21-production-images/installer.py`.

## Hypothèses de l'observatoire SC-183 à SC-186 — 23 décembre 2026

Ajout approuvé par Clément : trouver des failles / les réparer (SC-183), jeunes et métiers exposés (SC-184), responsables sans comprendre (SC-185), électricité sous condition (SC-186). Chemin complet FR et EN, probabilités par horizon (jugement de Claude, révisable, hors classement). Données : `dist/data/scenarios-<slug>-2026-12-23.json` ; pages : `dist/sujets/` et `dist/en/sujets/`. Registre actif : 184 scénarios. Installateur idempotent : `echanges/entrants/hypotheses-2026-12-23/installer.py`.
