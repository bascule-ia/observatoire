# Veille et publication : le fonctionnement, pour tout assistant

Vaut pour Claude, GPT/Codex, tout autre outil et toute personne. Aucun rôle n'est réservé : GPT reprend quand Claude n'a plus de jetons, et l'inverse. Tout est dans ce dépôt ; aucun historique de conversation n'est nécessaire. Décisions de Clément RICHIN du 21 décembre 2026.

## 1. Une seule source

Ce dépôt (`bascule-ia/observatoire`) est la seule source de Bascule IA. On ne recopie rien ailleurs : les autres projets renvoient ici par un lien. L'ancien outil d'export depuis un dépôt privé a été retiré le 24 décembre 2026. Les textes intégraux d'études de tiers ne sont jamais publiés ici : on cite l'URL.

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

## Aucune donnée personnelle ni de client : avant chaque envoi

Ce dépôt est public : **une branche poussée est déjà publiée**, le contrôle se fait donc avant `git push`.

- Une fois par clone : `git config core.hooksPath .githooks`. L'envoi est alors refusé si le contrôle échoue.
- À la main : `python3 -B echanges/outils/controle_donnees.py` (ajouter `--reperes <liste privée>` ; la liste est dans le dépôt privé CAP, jamais ici).
- Chaque commit de la branche est relu : retirer une donnée par un commit suivant ne suffit pas, elle reste publique dans l'historique. Il faut repartir d'une branche propre.
- La machine ne voit que des formes (adresses, numéros, clés, chemins, liste de noms). Relire aussi ce qui est ajouté : aucun nom de client ou de proche, aucune situation reconnaissable, aucun extrait d'échange privé.
- Un refus se corrige dans le contenu, jamais en assouplissant le contrôle. Une adresse institutionnelle légitime s'ajoute à `PUBLIQUES`, dans une demande à part.

**Sur le site, ne jamais écrire « jugement de Claude »** (demande de Clément du 29/12/2026) : « Estimation de l'observatoire (révisable) », estimateur « un modèle d'IA ». Ne pas le présenter non plus comme le jugement de Clément. Vaut aussi en anglais.

## 4. Verser une information

1. Vérifier la source primaire, et que ce n'est pas déjà là (`dist/data/scenarios-actifs.json`, `referentiel/scenarios-top100.json`, `dist/exports-v13/documents.csv`). Enrichir, ne jamais doubler.
2. Chercher à l'échelle mondiale. Montrer le positif et le négatif ; « non mesuré » si non mesuré. Ne jamais afficher de bloc vide. L'ancienne valeur reste à l'historique.
3. Page FR, puis les mêmes textes en EN. Modèle : un dossier récent de `echanges/entrants/veille-*/` (scripts d'intégration et `pages_en.py`). Ne pas lancer `echanges/outils/langues_en.py` sur tout le dépôt : il supprime des pages EN à la moindre phrase manquante.
4. Si `dist/data/scenarios.json` change, recalculer `canonical_sha256` (fins de ligne CRLF → LF) dans `dist/data/evaluations.json`.
5. Contrôler : `node check-v13.cjs && node check-horizontal.cjs`, puis `python3 -B echanges/outils/verifier_lot.py` et `python3 -B echanges/outils/controle_donnees.py`.

Toute hypothèse ou tout scénario validé porte le chemin complet, FR et EN : probabilités par horizon (jugement révisable, avec ce qui les ferait bouger), liens avec les autres sujets et retour depuis leurs fiches, « qui peut agir », signaux et sources vérifiées.
