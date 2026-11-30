# Instructions

## Contrôler le paquet

```bash
python3 methode/rejouer.py
```

Python 3, bibliothèque standard seule, sans réseau. Les chemins du manifeste sont normalisés par `methode/chemins.py` ; `python3 methode/test_chemins.py` contrôle les deux écritures de chemin.

Le paquet d’intégration ajoute `methode/integrer.py` (assemblage à partir du paquet consolidé et du lot d’intégration V13), `methode/observation.py` (résultats de l’observation) et `methode/rediger_integration.py` (notes).

## Refaire le décompte depuis la source

1. `methode/flux_parallele.py` lit une archive par plages et l’écrit sur la sortie standard ; `methode/lire_archive.py` la parcourt, garde une ligne par notice et par document, et le texte des documents où un motif apparaît. Exemple pour une archive hebdomadaire :

```bash
python3 methode/flux_parallele.py https://echanges.dila.gouv.fr/OPENDATA/ACCO/ACCO_20261123-064732.tar.gz 16 16 | gzip -dc | python3 methode/lire_archive.py sortie HEBDO
```

2. `methode/depouiller.py` classe l’emplacement de l’IA (`methode/regles.py`) et prépare les extraits.
3. `methode/lire_archive_passe2.py` conserve le texte d’une liste de documents et calcule les empreintes ; il sert à récupérer des textes ciblés sans stocker l’archive.
4. Lectures : grilles ci-dessous. Les fiches produites sont dans `donnees/`.
5. `methode/construire.py` assemble les registres à partir des fiches et de `donnees/decisions.py` ; `methode/rediger.py` écrit les notes ; `methode/tables.py` calcule les tables.

Les programmes des étapes 1 à 3 ont été exécutés sur l’archive du 8 novembre 2026 ; `construire.py` attend le dossier de travail complet, qui n’est pas dans le ZIP (plusieurs centaines de mégaoctets). Le ZIP permet de recalculer les tables, pas de reconstruire les registres.

## Grilles de lecture

- **Registre** : le motif désigne-t-il l’IA ; emplacement ; contenu (simple mention, gouvernance, formation, règle d’usage, engagement) ; toute clause touchant l’emploi, le temps de travail ou les gains, avec repère et citation exacte.
- **Cas décisifs** : qui s’engage, envers qui, à quoi, conditions, durée, périmètre ; nature (obligation de résultat, de moyens, intention, constat, demande syndicale) ; passages qui limitent la portée ; renvois et avenants.
- **Complément** : sens du sigle ou de l’outil ; pour « algorithme », distinction entre IA, gestion algorithmique du travail, automatisation, règle de calcul, métier.

## Règle de classement

**Retenu** : la clause oblige l’employeur, elle est rattachée à l’IA par le texte, elle porte une date ou un chiffre, sur l’emploi, le temps de travail ou le partage des gains. **Douteux** : une de ces conditions prête à deux lectures, exposées. **Exclu** : intention, constat, demande syndicale, thème de négociation à venir, homonyme. Les autres catégories (procédure, formation, droits d’auteur, déconnexion) sont tenues à part.
