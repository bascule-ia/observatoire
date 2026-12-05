# Reprise du chantier

> 5/12/2026, Clément : il n'y a plus d'Opus pro (ex-Fable). Les mentions de Fable ci-dessous sont historiques ; la recherche documentaire est faite par Claude dans le projet CAP, qui reste l'intégrateur.

## Dernière étape terminée — 28/11/2026, Claude Opus (intégrateur)

1. README lu, empreinte de REFERENCE.json vérifiée : identique.
2. Branche réelle comparée à la référence : les 216 événements et leurs titres concordent ; aucune différence.
3. Lots existants rapprochés (mandat global Claude, corrections du site, puis revue GPT des événements et des fiches déposée dans `entrants/`). Résultat : `RAPPROCHEMENT-2026-11-28.md`.
4. Tâches transversales décomposées dans la matrice : 43 pratiques, 49 chemins thématiques, 181 chemins de pratiques, 44 scénarios sources, 4 propositions transparence.
5. Paquet de départ pour Fable : `PAQUET-DEPART-FABLE.md`. Fichiers réservés dans `coordination/TRAVAUX.md`.
6. Revue GPT rapprochée : 14 événements à traiter (aucun réalisé au sens strict), 17 événements à issues multiples, 4 corrections de fiches. Rejouée : 10 contrôles sur 11, le seul écart étant les deux fichiers ajoutés au dépôt (provenance et attributs Git).
7. Erreur d'affichage corrigée dans `dist/atlas.js` : le pourcentage des 17 événements à issues multiples est désormais rattaché à son issue sur la carte, et le détail liste toutes les issues avec leur estimation. Vu dans Chromium en local ; `check-v13.cjs` complété et conforme.

Arbitrages groupés : `ARBITRAGES.md`. Contrôles : `python -B echanges/outils/rapprocher.py` (rejouable, idempotent), `tests/test_bascule_matrice.py`.

8. Corrections de présentation intégrées dans `dist/corrections-finales-data.js` (COR-26 à COR-43, ancien texte conservé dans la correction et dans l'export) : 15 libellés requalifiés (simulation, contexte, ordre de grandeur) et 3 valeurs retirées de l'affichage actif. Faux positif corrigé : 3 corrections étaient comptées « appliquées » alors que l'ancienne valeur restait affichée ; le rapprochement vérifie désormais la couche de corrections elle-même.
9. Antécédents, niveaux actuels et conditions de constat affichés dans le détail de 12 événements de la revue (notes de la couche de corrections), estimations inchangées.
10. Valeurs des libellés en ordre de grandeur (EVT-STA-A2, EVT-EDU-B1, EVT-VAL-C3) affichées à deux chiffres significatifs ; export inchangé.
11. Contrôle navigateur rejouable `echanges/outils/controler_parcours.cjs` (Chromium, copie locale de `dist/`) : trois parcours de contrôle, puis 14 thématiques, 12 fonctions et 43 pratiques ; 942 contrôles, 216 événements distincts, tous conformes, aucune erreur JavaScript. Résultat dans `retours/CONTROLE-PARCOURS-2026-11-28.csv`, reporté en `rendu_controle`. Contre-épreuve : avec l'ancienne version du site, le contrôle trouve 84 écarts.

## Cycle de clôture — 29/11/2026, Claude Opus

12. Référence inchangée (empreinte de REFERENCE.json identique) ; contrôle global de Codex lu (`retours/2026-11-29-controle-global/`).
13. Trois réserves de lecture intégrées (COR-44 à 46) : nature et note du repère des embauches des jeunes requalifiées (plus d’annualisation), cas France Travail présenté comme contexte de l’autre organisme visé, motif « Réalisation » remplacé pour un événement futur. Définitions, seuils, états et probabilités inchangés.
14. Neuf faits antérieurs nouveaux de Fable affichés (niveau actuel, antécédent ou maintien), estimations inchangées.
15. Les 39 fiches consolidées de Fable sont affichées dans le détail des 46 événements reliés, après les acteurs (`dist/fiches-consolidees-data.js`, construit par `outils/construire_fiches.py`) : conséquence, qui, ampleur et nature du chiffre, part de l’IA, échéance, maillons avec la nature de chaque lien, acteurs (rôle retenu, remarque si à préciser), limites, lacunes, passages. Portée de l’essai sur la solitude corrigée (pas de groupe sans assistant ; cosigné par des salariés de l’éditeur). Arbitrages Fable : traitements provisoires appliqués.
16. Les 133 scénarios du référentiel sont suivis (89 lignes ajoutées), avec leur audit historique et leur probabilité publiée rattachée à son propre événement ; aucun « oui ».
17. Probabilités : le choix général (AR-PROBA) n’est plus reposé ligne par ligne ; les 215 lignes passent en contrôle individuel (`en_cours`), sans « oui ».
18. Contrôle navigateur étendu (`outils/controler_parcours.cjs`) : 3 parcours, 14 thématiques, 12 fonctions, 43 pratiques et les propositions séparées ; 946 contrôles, 220 fiches, tous conformes, aucune erreur JavaScript. Il vérifie aussi la présence des fiches et des notes. Rapporté en `rendu_controle` (empreinte des fichiers de rendu vérifiée).
19. Rendu réellement affiché exporté pour la contre-lecture : `RENDU-AFFICHE.json` (hors Git, dans les fichiers du projet `bascule-ia/rendu-integre-2026-11-29/`, voir `retours/2026-11-29-rendu-integre/LIRE-EN-PREMIER.md` ; cartes et détails des 220 fiches, par emplacement) et 18 captures ordinateur et téléphone (`outils/exporter_rendu.cjs`).
20. Relecture indépendante prise en compte : précisions hors pièces réécrites à la voix neutre, lacunes qu’elles lèvent retirées (affiliations, règle du dispositif médical, calcul des 29 milliards, chiffres de 38 % et 19 %, règle de l’intérim ; date de la loi précisée comme connue par sources secondaires) ; « oui » sur passage et interprétation seulement quand tous les passages (29 conséquences sur 46) ou tous les acteurs (0 sur 46) sont conformes, sinon « non évalué ».

21. Rendu de la version publiée 28 relevé pour Fable (commit `ae85186`, rendu local) : 946 contrôles conformes ; export avec détails repliés relevés à part ; 39 fiches, bénéficiaires et pénalisés, 4 passages complémentaires, aucun manque. ZIP privé dans les fichiers du projet ; empreintes dans `retours/2026-11-29-rendu-v28/`. Aperçu hébergé non contrôlé (accès propriétaire).
22. *(Remplacé par le point 25.)* Étape 2 de Fable rapprochée (`etape2()` dans `outils/rapprocher.py`) : 157 conséquences en `en_cours` ; aucun « oui » sur passage ni interprétation (82 sans relecture à la ligne, 75 relues par le producteur seulement) ; calcul refait « oui » pour 81 événements dont toutes les expressions concordent au recalcul indépendant de Codex, « sans objet » pour 72 sans formule, non évalué pour les 4 écarts d’arrondi. Corrections de l’étape 1 non réappliquées.

23. Mandat continu (29/11) : ZIP original du rendu v28 remis sans nouvel export (JSON 30c4bee9…). Lot Fable étape 3 retenu par empreinte (95086830…, copie dans `entrants/cloture-etape3-20261129`, 170 fichiers conformes au manifeste), référence gelée inchangée.
24. Correction établie intégrée : les 14 valeurs arrondies à la dizaine ou plus (réconciliation arithmétique de l’étape 3, vérifiée par programme) sont précédées de « environ » sur la carte et dans le tableau des grandeurs (`environ` dans `dist/corrections-finales-data.js`) ; 13 sont affichées, la 14e reste masquée. Aucune définition, probabilité ni valeur masquée réintroduite.
25. Étape 3 rapprochée (`etape2()` relit désormais le lot étape 3, qui remplace les propositions de l’étape 2) : passage « oui » pour les 77 événements dont toutes les références sont retrouvées à la ligne (présence contrôlée par Codex ; sens de la source vérifié partiellement pour 6 d’entre eux, références ouvertes dans `blocage`), « non » pour EVT-ORG-C2 ; calcul « oui » pour les 85 événements recalculés, y compris les 4 écarts de l’étape 2 (EVT-EMP-B3, EVT-RES-B1, EVT-VAL-C1, EVT-POU-C1), arrondis à deux décimales vérifiés, la grandeur d’EVT-EMP-B3 restant masquée ; interprétation jamais « oui » (fidélité du chiffre ≠ pertinence ni causalité ; lecture par le producteur). Références ouvertes listées par événement.
26. Lots Fable de 13 h 47 reçus (`entrants/lots-13h47-fable-20261129`, 3 archives conformes à leur manifeste, empreintes dans `RECEPTION-ARCHIVES.json`) : les 3 lacunes levées sont reportées dans les fiches (TH-POUVOIR-C3 : loi n° 2026-798 ; TH-AUTONOMIE-C2 : champ de l'enquête à 40 % ; TH-LIENS-C3 : annonce de l'éditeur, un calendrier et non un résultat) ; titre « Personnes affectées dont la participation à la décision n'est pas établie » ; 30 titulaires sans source pertinente réduits au rôle (`titulaires_retires`, qualification des acteurs du mandat continu). Lots non encore rapprochés dans la matrice : mandat continu, différences 2, compléments, 13 h 47.
27. Accueil (explorateur horizontal) aligné sur la page détaillée : `construire-donnees.cjs` lit la même couche de corrections (`BasculeConsequences.numbers`, mesures corrigées, « environ », titulaires réduits au rôle). Avant, l'accueil montrait encore des valeurs masquées (EVT-EMP-B3, EVT-EMP-A8, EVT-EMP-A1). Contrôlé par `check-horizontal.cjs` et en navigateur.
28. Lots du 29/11 rapprochés dans la matrice (`recus_29()` dans `outils/rapprocher.py`) : 215 probabilités avec le verdict de l'audit de fond et le blocage « pièces non rouvertes » ; 216 lignes acteurs avec rôles qualifiés et noms au rôle seul ; conséquences avec les références relues (fidélité seule ; pertinence et part de l'IA non examinées ; REF-V-EDU-ASSIST-20M non retrouvée) ; 119 chemins d'activité avec l'événement proposé et le verdict de relecture ; 133 scénarios avec leur état documentaire. Aucun « oui » ajouté. La suite de la recherche est confiée à Opus pro (`INSTRUCTIONS-OPUS-PRO-2026-11-29.md`, fichiers du projet).

État des 216 événements :

| Dimension | a_evaluer | en_cours | pret_a_integrer | integre_a_controler | clos | bloque | arbitrage | au moins un « oui » |
|---|---|---|---|---|---|---|---|---|
| evenement | 0 | 216 | 0 | 0 | 0 | 0 | 0 | 216 |
| chemin | 170 | 0 | 0 | 46 | 0 | 0 | 0 | 46 |
| probabilite | 0 | 215 | 0 | 0 | 1 | 0 | 0 | 0 |
| consequence | 0 | 170 | 0 | 46 | 0 | 0 | 0 | 169 |
| ampleur | 0 | 216 | 0 | 0 | 0 | 0 | 0 | 13 |
| temporalite | 157 | 59 | 0 | 0 | 0 | 0 | 0 | 59 |
| acteur | 157 | 13 | 0 | 46 | 0 | 0 | 0 | 13 |
| affichage | 0 | 184 | 0 | 32 | 0 | 0 | 0 | 216 |

Autres objets : 181 chemin_pratique, 49 chemin_thematique, 4 extension, 43 pratique, 133 scenario_source, 8 transversal.

## Prochaine tâche exacte — Opus

1. Recevoir la contre-lecture de Fable (sens, sur `RENDU-AFFICHE.json`) et de Codex (lecture) dans `retours/` ; corriger les écarts, relancer `construire_fiches.py`, `rapprocher.py`, `controler_parcours.cjs` et `exporter_rendu.cjs`, puis faire recontrôler les seuls éléments modifiés.
2. Transmettre à Codex le commit de main à republier ; après republication, rejouer `controler_parcours.cjs` avec `BASCULE_URL` sur l’aperçu.
3. Passer en `clos` uniquement les cellules dont le rendu est contrôlé et le sens confirmé par une lecture indépendante.

Hors mandat sans accord explicite de Clément : la modification du scanner pour quatre faux positifs bibliographiques ; les pièces concernées restent hors de Git.

## Fable (historique, arrêté le 5/12)

Partir de `PAQUET-DEPART-FABLE.md`. Livrer dans `entrants/` avec l'empreinte de référence et les identifiants, avant/après exacts.

## Codex

Contrôler les parcours, issues et conséquences dans le rendu ; retours dans `retours/`. Republier le site hébergé seulement depuis `bascule-ia/dist/`.

## Interruption suivante

Renseigner ici : dernier objet et dimension terminés, éléments commencés, fichiers modifiés, contrôles exécutés, blocages, prochaine action exacte. Aucun traitement automatique n'est actif.
