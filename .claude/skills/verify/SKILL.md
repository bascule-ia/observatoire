---
name: verify
description: Vérifier à l'écran avant de publier - ouvrir Bascule IA en local et regarder les pages touchées, en français et en anglais, en téléphone et en ordinateur.
---

# Vérifier à l'écran (Bascule IA)

Depuis la racine du dépôt. Demande Node et Playwright. Aucune compilation : le site est `dist/`.

```sh
node .claude/skills/verify/voir.cjs dist / /en.html      # ajouter chaque page touchée, FR et EN
```

Le script photographie chaque page en 390 et 1536 px de large et signale : erreur JavaScript, fichier manquant, défilement en largeur, page presque vide. `ENTIER=1` photographie la page entière.

Puis **ouvrir chaque image et la regarder** : la nouveauté est là en français **et** en anglais, les chiffres affichés sont ceux des données, rien n'est coupé ni superposé, aucun bloc vide ou « pas de donnée ».

Ce contrôle ne remplace pas les contrôles de données de `VEILLE.md`. Dire en une ligne ce qui a été regardé et ce qui ne l'a pas été.
