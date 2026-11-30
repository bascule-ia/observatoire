# Contrôles : portée et dépendances

## A. Rejouable depuis le ZIP seul, sans réseau

`python3 methode/rejouer.py` (Python 3, bibliothèque standard) :

- manifeste : aucun fichier manquant, aucun en trop, empreintes exactes ; les chemins sont comparés sous une seule forme, avec des barres obliques ;
- recalcul à l’identique de quatre tables et des trois tables de l’observation, à partir des registres et de la table des engagements ;
- cohérence des registres, des rattachements (identifiants existants, nature, origine, date, statut, limite) et de la proposition (statut, absence d’estimation, seuil non arrêté) ;
- citations des cas décisifs retrouvées dans les textes intégraux fournis ; clauses des registres retrouvées dans les extraits fournis ; passages officiels retrouvés dans les pages fournies.

`python3 methode/test_chemins.py` : contrôle ciblé des deux écritures de chemin.

## Correction de portabilité

Le contrôle du manifeste du lot précédent comparait des chemins bruts : sous Windows, les chemins locaux portent des antislashs et le manifeste des barres obliques, d’où un échec. La comparaison passe désormais par `methode/chemins.py`, qui ramène tout chemin relatif à une seule forme. Le contrôle reste exact : il compare la liste des fichiers et l’empreinte SHA-256 de chacun, et signale tout fichier manquant, en trop ou modifié.

Le test fabrique des chemins de type Windows avec le module `ntpath` de Python et vérifie un manifeste écrit avec des antislashs et avec des fins de ligne Windows. **Il n’a pas été exécuté sous Windows** : il vérifie la normalisation, pas le comportement d’un système Windows réel. Les fichiers CSV sont lus sans conversion des fins de ligne, et la sortie est forcée en UTF-8 quand le système le permet.

## B. Dépendances externes restantes

| Besoin | Pièce externe | Remarque |
|---|---|---|
| Refaire la recherche des motifs | archives de la base, `https://echanges.dila.gouv.fr/OPENDATA/ACCO/` (63 Go pour l’archive globale du 8 novembre 2026) | l’archive est remplacée périodiquement |
| Comparer un texte à son fichier d’origine | fichier de l’archive ; empreintes dans `donnees/EMPREINTES.csv` | |
| Lire un accord sur Légifrance | colonne `url` des registres | adresses non ouvertes par programme |
| Vérifier les identifiants existants | lot d’intégration V13 du 27 novembre 2026 | la liste vérifiée est dans `rattachements/IDENTIFIANTS-EXISTANTS.csv` |
| Reconstruire les registres | dossier de travail (plusieurs centaines de mégaoctets) et décisions de lecture | le ZIP recalcule les résultats à partir des registres, il ne reconstruit pas les registres |
| Refaire les lectures | un lecteur | grilles dans `methode/INSTRUCTIONS.md` |

## C. Impossible à ce jour

- vérifier les textes sans contenu lisible, les parties occultées, les accords non publiés ;
- constater l’application d’un engagement, un résultat ou un effet attribuable à l’IA ;
- obtenir une validation humaine ou indépendante dans ce mandat.

## Droits de redistribution

Textes d’accords : base ACCO de la DILA, licence ouverte 2.0, avec mention de la source, de l’adresse, du nom et de la date du fichier en tête de chaque texte intégral. Pages officielles : fournies en texte pour le contrôle des citations.
