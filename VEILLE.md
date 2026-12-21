# Veille et publication : le fonctionnement, pour tout assistant

Vaut pour Claude, GPT/Codex, tout autre outil et toute personne. Aucun rôle n'est réservé : GPT reprend quand Claude n'a plus de jetons, et l'inverse. Tout est dans ce dépôt ; aucun historique de conversation n'est nécessaire. Décisions de Clément RICHIN du 21 décembre 2026.

## 1. Une seule source

Ce dépôt (`bascule-ia/observatoire`) est la seule source de Bascule IA. On ne recopie rien ailleurs : les autres projets renvoient ici par un lien. `echanges/outils/exporter_depot_public.py` (ancien export depuis un dépôt privé) est désactivé. Les textes intégraux d'études de tiers ne sont jamais publiés ici : on cite l'URL.

## 2. Un lot par jour

Une capture, un lien ou une nouvelle source ne déclenche pas de mise en ligne. Tout va dans le lot du jour (date de Paris) :

```sh
jour=$(TZ=Europe/Paris date +%F)
git fetch origin
# Reprendre le lot s'il existe, sinon le créer depuis main.
git switch "veille/$jour" 2>/dev/null || git switch -c "veille/$jour" --track "origin/veille/$jour" 2>/dev/null || git switch -c "veille/$jour" origin/main
git pull --ff-only origin "veille/$jour" 2>/dev/null || true
# … travailler, contrôler, commiter …
git push -u origin "veille/$jour"
gh pr create --base main --head "veille/$jour" --title "Lot de veille du $jour" --body "Sources du jour."   # seulement s'il n'y en a pas déjà une
```

- Plusieurs outils peuvent ajouter au même lot : toujours `git pull` avant, jamais de `--force`.
- Ne pas fusionner soi-même. `publier-le-lot.yml` le fait en fin d'après-midi (rattrapage à l'aube), après les contrôles. Publication plus tôt seulement si Clément le demande : onglet Actions, « Publier le lot de veille », *Run workflow*.
- Branche `veille/…` déjà publiée dans la journée : la suite va dans le lot du lendemain.
- Une correction d'erreur visible en ligne n'attend pas le lot : demande ordinaire.

## 3. Ce qui se publie sans demander

La veille **sourcée et vérifiée**, en **français et en anglais**, **quand elle ne change aucune probabilité**.

Attend le oui de Clément, **hors du lot**, sur une branche qui ne commence pas par `veille/` : tout changement de probabilité, toute nouvelle hypothèse, tout nouveau scénario. `echanges/outils/verifier_lot.py` refuse un lot qui en contient ; c'est un filet, la règle prime.

## 4. Verser une information

1. Vérifier la source primaire, et que ce n'est pas déjà là (`dist/data/scenarios-actifs.json`, `referentiel/scenarios-top100.json`, `dist/exports-v13/documents.csv`). Enrichir, ne jamais doubler.
2. Chercher à l'échelle mondiale. Montrer le positif et le négatif ; « non mesuré » si non mesuré. Ne jamais afficher de bloc vide. L'ancienne valeur reste à l'historique.
3. Page FR, puis les mêmes textes en EN. Modèle : un dossier récent de `echanges/entrants/veille-*/` (scripts d'intégration et `pages_en.py`). Ne pas lancer `echanges/outils/langues_en.py` sur tout le dépôt : il supprime des pages EN à la moindre phrase manquante.
4. Si `dist/data/scenarios.json` change, recalculer `canonical_sha256` (fins de ligne CRLF → LF) dans `dist/data/evaluations.json`.
5. Contrôler : `node check-v13.cjs && node check-horizontal.cjs`, puis `python3 -B echanges/outils/verifier_lot.py`.

Toute hypothèse ou tout scénario validé porte le chemin complet, FR et EN : probabilités par horizon (jugement révisable, avec ce qui les ferait bouger), liens avec les autres sujets et retour depuis leurs fiches, « qui peut agir », signaux et sources vérifiées.
