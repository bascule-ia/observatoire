# Notice d’intégration — observation sur les accords et proposition `EVT-EMP-B3-V2`

28 novembre 2026. Ce paquet ne modifie ni le corpus de référence, ni le site, ni le dépôt. Il ne contient aucune probabilité nouvelle. `EVT-EMP-B3-V2` reste proposée, sans estimation ; les 45 % de `EVT-EMP-B3` restent attachés à sa définition et à son historique. Aucune publication, aucun contact.

## Deux objets distincts

| Objet | Identifiant | Statut | Fichiers |
|---|---|---|---|
| Observation documentée | `OBS-ACCORDS-IA-2026-11-28` (nouveau, proposé) | prêt à intégrer comme observation | `OBSERVATION-ACCORDS-IA.md`, `observation/` |
| Définition d’un futur événement | `EVT-EMP-B3-V2` (proposé le 27 novembre 2026) | proposé, non adopté, sans estimation, seuil non arrêté | `PROPOSITION-DEFINITION-V2.md`, `proposition/` |

L’observation peut être intégrée sans adopter la définition. La définition ne peut pas être estimée sans arrêter le seuil et les arbitrages listés.

## Identifiants

- Aucun identifiant existant n’est modifié. `EVT-EMP-B3` garde sa définition, ses estimations et son historique.
- Identifiants nouveaux, tous proposés : `OBS-ACCORDS-IA-2026-11-28` ; `ENG-01` à `ENG-15` (engagements relus). Les textes gardent leur identifiant officiel (`ACCOTEXT…`, `KALITEXT…`).
- Chaque donnée nouvelle porte son origine, sa date, son statut et sa limite.

## Contenu du paquet

| Fichier ou dossier | Contenu |
|---|---|
| `OBSERVATION-ACCORDS-IA.md`, `observation/` | fiche lisible et données : périmètre, résultats par règle, quatre niveaux, textes inaccessibles |
| `PROPOSITION-DEFINITION-V2.md`, `proposition/` | définition recommandée, conventions, règle des avenants, issues, arbitrages |
| `RATTACHEMENTS-ET-CARTE.md`, `rattachements/` | 34 liens proposés vers des identifiants existants ; carte consultative |
| `decisifs/` | les 15 engagements et leurs 318 citations |
| `registres/` | accords d’entreprise, candidats complémentaires, accords de branche |
| `tables/` | comparaison des règles, unités de compte, couverture, périmètres, avenants, délais, présence de fait |
| `historique/` | journal avant/après des classements (21 lignes) ; synthèse et ajustements du lot consolidé, pour mémoire |
| `pieces/`, `LIMITES-DE-LA-BASE.md` | 59 passages officiels et pages enregistrées ; règles de publication |
| `donnees/` | fiches de lecture, décisions de classement, extraits lus, textes intégraux des cas décisifs, empreintes |
| `methode/`, `CONTROLES.md`, `RESULTATS-DES-CONTROLES.txt` | programmes, portée des contrôles, résultats de leur exécution |

## Pour contrôler

```bash
python3 methode/rejouer.py
```

```bash
python3 methode/test_chemins.py
```

## Ce qui est prêt, proposé, à décider, impossible

**Prêt à intégrer comme observation**

- le périmètre examiné et sa date d’arrêt ;
- les résultats par règle de comptage, en engagements, textes, accords et entreprises ;
- les 15 engagements relus, avec leurs citations et leurs quatre niveaux ;
- les limites de couverture et la liste des textes inaccessibles.

**Proposé mais non adopté**

- la définition de `EVT-EMP-B3-V2` et ses neuf conventions ;
- la règle des avenants ;
- les quatre issues et les exigences de couverture ;
- les rattachements au parcours et la carte consultative ;
- les catégories de suivi hors seuil (procédure, formation, droits d’auteur, déconnexion, accords mixtes).

**Décisions éditoriales restantes**

- Le seuil N.
- Seuil unique sur emploi et temps de travail réunis, ou un seuil par famille.
- La date de début et la date d’arrêt.
- Garder ou retirer le partage des gains du suivi.
- Compter ou non une clause à portée restreinte comme certaine.
- Le traitement des engagements d’origine indéterminée dans l’issue.
- Qui relit : la personne chargée de la relecture des cas retenus et douteux.
- Le sort de la version 1 si la version 2 est adoptée : jugée sur sa définition initiale, ou marquée « non vérifiable : définition remplacée ».

**Impossible à établir sans terrain ou donnée nouvelle**

- l’application des engagements, leurs résultats et un effet attribuable à l’IA ;
- les effectifs couverts, les emplois protégés ou créés, les montants versés ;
- le contenu des accords non publiés, occultés, sans texte, ou antérieurs à la base ;
- le partage des gains par intéressement ou participation ;
- le nombre d’engagements dans l’ensemble des entreprises ;
- une validation humaine ou indépendante des classements.
