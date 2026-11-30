# Contrôle global et reprise jusqu’à clôture

29 novembre 2026. Référence CAP `ffc9621`, interface issue de `ab8ff38`, publiée dans le Site à la source `33af06749ac543cc8931b0a0c794f39b681d5639`. Aucun fichier applicatif ni ligne de matrice modifié par ce lot.

## Ce qui est fait

- 220 fiches calculées par le moteur de présentation : 216 événements de référence et quatre propositions séparées.
- 70 vues exercées : 14 thématiques, 12 fonctions, 43 pratiques et l’extension.
- Les 69 vues de thématiques/fonctions/pratiques concordent avec les rattachements du JSON canonique, liens indirects compris. Une reprise visuelle n’est pas un nouvel événement.
- 215 prévisions actives ont une centrale et une fourchette dans les bornes numériques. Les 17 événements à plusieurs estimations ont une correspondance unique entre la centrale **et sa fourchette** et l’issue de tête. Ce n’est pas un contrôle de pertinence ou de calibration.
- Les huit fichiers du contrôle Chromium d’Opus sont identiques à ceux de sa preuve de 942 contrôles. Cette preuve est réutilisée, pas présentée comme une nouvelle exécution.

L’accès CUA au navigateur a échoué deux fois avec une erreur Windows `GetCursorPos / Accès refusé`. Aucun autre moyen de contrôle du navigateur n’a été improvisé. Les exports de ce dossier sont donc **calculés depuis le code**, pas capturés de nouveau dans le DOM. Les trois véritables extraits DOM précédents restent dans `../2026-11-29-codex-publication/`.

## Ce qui manque réellement

La matrice contient 2 057 lignes, dont une seule close. Le référentiel des scénarios contient 133 entrées ; la matrice n’en suit que 44. **89 entrées sont absentes de son inventaire**, pas nécessairement absentes des recherches historiques. `SCENARIOS-A-AJOUTER.csv` prépare les lignes à rapprocher par Opus, sans présumer leur vérification.

Trois corrections de présentation sont détaillées dans `CORRECTIONS-DE-LECTURE.json` :

1. Sur les embauches des jeunes, le repère observé réécrit conserve une nature et une note héritées de l’ancien calcul annuel.
2. Le résultat de France Travail est repris pour un événement visant un autre organisme : le lien de contexte et les publics doivent être distingués.
3. « Ampleur non chiffrée : Réalisation. » contredit la lecture d’un événement encore futur ; remplacer ce motif par l’absence de mesure des postes réaffectés.

Ces retours ne modifient ni une définition ni une estimation.

## Lecture des fichiers

- `BILAN-COUVERTURE.json` : état extrait de la matrice, sans constituer une seconde source d’état.
- `TEXTES-CALCULES-220.json` : textes du moteur pour probabilité, conséquences et acteurs, et détail avant bibliographie. Les détails repliés sont limités à leur résumé. Les styles CSS et l’interaction réelle ne sont pas simulés.
- `CONTROLES-VUES.json` : présence des cartes et concordance avec les rattachements de référence.
- `CONTROLES-PROBABILITES.json` : contrôle numérique et correspondance des issues ; aucune validation empirique.
- `PREUVE-CONTROLE-PRECEDENT.json` : comparaison des empreintes de la preuve Chromium existante ; les CSS n’en font pas partie.
- Les deux mandats de clôture indiquent les suites d’Opus et de Fable. Les sessions externes doivent recevoir ces fichiers ; aucun envoi automatique ni travail nocturne n’est activé.

## Rejouer

Depuis la racine du dépôt, en remplaçant les chemins de sortie par un dossier de travail :

```sh
node bascule-ia/echanges/retours/2026-11-29-controle-global/exporter-calcul.cjs /chemin/de/travail/export-brut.json
python -B bascule-ia/echanges/retours/2026-11-29-controle-global/analyser-export.py /chemin/de/travail/export-brut.json
```

Le premier essai de contrôle supposait à tort une seule occurrence visuelle par événement : cette hypothèse a été corrigée. Le contrôle indépendant inclut les liens indirects thématiques, qui ne doivent pas être confondus avec des causalités.
