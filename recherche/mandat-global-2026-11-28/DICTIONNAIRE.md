# Dictionnaire des tables

Clés de liaison : `evenement` (identifiant du référentiel, inchangé) et `fiche` (identifiant de conséquence).

| Fichier | Une ligne par | Clés | Contenu |
|---|---|---|---|
| audit/AUDIT-EVENEMENTS.csv | événement (216) | evenement | type, population, seuil, temporalité, indicateur proposé, ampleur, lien avec l’IA, avertissement, présentation courte, profondeur de lecture |
| audit/AUDIT-GRANDEURS.csv | grandeur | evenement, rang | rôle, traitement, motif |
| audit/SIGNALEMENTS.csv | signalement | evenement | titre qui surinterprète, source qui ne mesure pas l’objet, recouvrement |
| audit/RELECTURE-REFERENCES.csv | référence d’un événement | evenement, reference | pièce, ligne, présence de la valeur |
| audit/CORRECTIONS-PRESENTATION.csv | correction | evenement, rang | ancien texte exact, nouveau texte exact, motif |
| tables/CONSEQUENCES.csv | fiche | fiche, evenements | conséquence, mécanisme, personnes touchées, bénéficiaires, pénalisés |
| tables/AMPLEURS.csv | fiche | fiche | ampleur, nature du chiffre, comparaison, formule, part de l’IA, limites |
| tables/HORIZONS-DUREES.csv | fiche | fiche | horizon, début, durée, réversibilité |
| tables/ACTEURS-LEVIERS.csv | acteur d’une fiche | fiche, acteur | rôle, type de pouvoir, levier, contraintes |
| tables/ENONCES.csv | énoncé | fiche | texte, statut (constat, calcul, hypothèse, effet possible, simulation, proposition) |
| tables/PASSAGES.csv | citation | fiche | fichier, ligne, citation, présence |
| tables/LIENS-TYPES.csv | lien | de, vers | type de lien, appui, incertitude, risque de double compte |
| tables/PRATIQUES-DIMENSIONS.csv | pratique (43) | pratique | références par dimension |
| tables/PRATIQUES-EFFICACITE.csv | mesure d’efficacité | pratique, reference | nature de la mesure |

Rôles des grandeurs : effet observé (variation constatée, toutes causes) ; estimation publiée d’un effet ; simulation conditionnelle ; population concernée ou exposée ; taux d’adoption ; seuil de l’événement ; contexte ; coût ou ressource mobilisée.

Les estimations de référence ne figurent que dans `chemins/`, recopiées du référentiel, événement par événement.
