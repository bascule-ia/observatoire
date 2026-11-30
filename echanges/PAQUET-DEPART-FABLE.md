# Paquet de départ pour Fable — 28 novembre 2026

Référence gelée : `dist/exports-v13/observatoire.json`, empreinte dans REFERENCE.json. Toute livraison cite cette empreinte et les identifiants (EVT-…, CSQ-…, chemins).

## Ce qui est déjà acquis (à ne pas refaire)

Voir `RAPPROCHEMENT-2026-11-28.md`. Tout ce qui a été lu l'a été par Claude : une relecture par Fable compte comme une deuxième lecture, pas comme une validation indépendante.

## Ordre de travail

1. Les trois parcours de contrôle : emploi (TH-EMPLOI), pilotage d'entreprise (FN-DIRECTION, TH-ORGANISATIONS), service public (EVT-EMP-A7, EVT-EMP-C4, EVT-ORG-A3, EVT-EDU-C2).
2. Les 38 événements signalés (colonne `blocage` de la dimension `evenement`) : proposition versionnée, sans transfert d'estimation.
3. Probabilités (AR-PROBA) : pour chaque événement, concordance événement, population, horizon, seuil et arguments ; rattacher les probabilités publiées qui existent. Ne pas réestimer.
4. Les 157 événements sans fiche de conséquence : mécanisme, groupes touchés, bénéfices et préjudices.
5. Acteurs : pouvoirs, leviers et titulaires sur sources officielles datées.

Les lignes à traiter sont celles où `responsable` vaut `Fable` dans `MATRICE-REALISATION.csv`, avec la `prochaine_action` indiquée.

## Format de retour

Un fichier par lot dans `entrants/` : identifiant, dimension, avant exact, après exact, passage justificatif (fichier, ligne, citation), nature de lecture, date. Signaler une source inaccessible sans bloquer le reste.
