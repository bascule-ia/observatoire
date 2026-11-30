# Bloc B5 : signaux de suivi

Ce lot du 29 novembre 2026, préparé pour Clément, porte sur les 39 fiches du fichier `signaux/SIGNAUX-DES-39-FICHES.csv`.

Ce lot n'est pas une validation indépendante de ce que d'autres modèles Claude ont produit : un agent Claude a fait la recherche, et Claude Opus a contrôlé les passages. Ce sont des propositions : rien n'est appliqué.

## Résultat (`B5.csv`, 62 lignes)

### Les 41 adresses rouvertes le 29/11/2026 (36 adresses distinctes)

- **37 adresses existent toujours.**
- **4 adresses sont redirigées :**
  - trois jeux de données data.education et DREES, passés de `/explore/dataset/` à `/explore/assets/` ;
  - cert.ssi.gouv.fr, devenu cert.cyber.gouv.fr.
- **Aucune adresse ne renvoie d'erreur 404.**
- **12 adresses ne correspondent pas au signal suivi.** Une adresse de remplacement est proposée pour chacune. Exemples :
  - l'indice des prix à la consommation harmonisé (IPCH) à la place de l'indice de prix des services ;
  - une brochure de la DEPP à la place du Bulletin officiel ;
  - le panorama de l'ANSSI à la place des communiqués des établissements de santé ;
  - le bilan de RTE à la place des délibérations de la CRE ;
  - des pages d'accueil ;
  - une image JPG de l'IFR.
- **4 éditions sont plus récentes que celle du registre :**
  - Eurostat, usage de l'IA par les ménages : édition du 05/06/2026 ;
  - arXiv 2509.14260 : version 2 ;
  - arXiv 2403.07183 : version 3 ;
  - HAS, abrEIGéS : fichier refait le 26/11/2026.

### Les 21 signaux sans adresse

- **16 adresses primaires sont proposées**, chacune avec un passage exact.
- **2 adresses n'ont pas pu être vérifiées**, faute d'accès :
  - les notations souveraines de l'Agence France Trésor (AFT) ;
  - les avenants conventionnels (ameli, Légifrance).
- **3 signaux n'ont pas d'adresse trouvée :**
  - communiqués d'entreprises ;
  - comptes rendus des instances du personnel ;
  - délibérations départementales.

  Ces sources sont dispersées ou ne sont pas publiées.

### Rythme des prochaines éditions

- Seule l'Arcep annonce sa prochaine édition en toutes lettres : la 6e, « au printemps 2027 ».
- Seule l'enquête de conjoncture industrielle de l'Insee a une prochaine parution datée : le 22/01/2027.
- Les autres rythmes s'appuient sur un passage de la page (« chaque année », « twice a year »). Quand aucun passage ne le dit, le rythme est marqué « jugement de l'auteur » ou « non documenté ».

### Une erreur dans la fiche

Les rapports d'évaluation des politiques de sécurité sociale (REPSS) sont annexés au projet de loi d'approbation des comptes de la sécurité sociale (PLACSS), et non au projet de loi de financement comme l'écrit la fiche (lignes 19 et 62).

## Contrôles

- Sur 123 passages, 117 sont retrouvés automatiquement dans les pièces jointes. Les 6 autres sont des mentions « aucun passage (page non lue ou absente) ».
- 9 fichiers bruts de plus de 4 Mo ne sont pas joints. Ils sont listés avec leur SHA-256 dans `BRUTS-NON-JOINTS.csv` ; leur extraction texte est jointe.

Pour rejouer les contrôles :

```bash
python3 -I rejouer.py
```

## Ce qui reste

- **Pages bloquées par un défi anti-robot ou une erreur 403, sans contournement :** Bulletin officiel, AFT, ameli, Légifrance, et la rubrique des rapports du Sénat.
- **Lecture indirecte :** le PDF de l'Assemblée nationale est coupé par le serveur. Une copie complète a été lue sur le site d'évaluation de la sécurité sociale.
- **Non ouverts :**
  - les calendriers de parution d'Eurostat ;
  - l'avis 26-A-05 de l'Autorité de la concurrence, connu seulement par une recherche en ligne.
