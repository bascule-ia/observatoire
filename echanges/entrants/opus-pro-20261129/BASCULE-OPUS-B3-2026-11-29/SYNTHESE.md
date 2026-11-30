# Bloc B3 : scénarios, sources indirectes et cas particuliers

Lot du 29 novembre 2026, pour Clément. Ce lot n'est pas une validation indépendante de ce que d'autres modèles Claude ont produit : un agent Claude a fait la recherche, Claude Opus a contrôlé les passages et revérifié le chiffre de SC-073. Ce sont des propositions. Le référentiel des 133 scénarios est à enrichir, jamais à doubler : rien n'y est appliqué.

## Déjà livré, à ne pas refaire

Le mandat croit que les points 1 et 2 du bloc B3 manquent. Ils ont déjà été livrés :

- **Point 1, les 14 scénarios manquants** : `Bascule-IA-SCENARIOS-14-MANQUANTS-2026-11-29.zip`, SHA-256 969299ae4a40e49abfd5ed5452b8765daf2f8aa644b727564e2ba5773f5d2f2a.
- **Point 2, la relecture des passages des 133 scénarios** : `Bascule-IA-SCENARIOS-PASSAGES-RELUS-2026-11-29.zip`, SHA-256 76d2a5eaa6c3bf2d8d9b2c77e36c8a87323b66da07829f062b48baca1d5a1c0f. Il couvre 119 passages relus et les 11 citations non retrouvées.

Ce lot traite donc les points 3 et 4.

## Point 3 : remplacer les sources indirectes (`B3.csv`, 59 lignes)

Le fichier couvre les 53 sources indirectes, les 2 citations proposées (SC-011, SC-021), puis SC-058, SC-048, SC-073 et SC-010.

**Accès au document d'origine**

| Résultat | Nombre | Détail |
|---|---|---|
| Original lu | 18 | 14 citations fidèles, 4 reformulées |
| Original payant | 21 | dont 17 livres, pour lesquels la citation est presque toujours un texte d'éditeur |
| Accès refusé | 14 | défi anti-robot ou 403 (Gartner, Metaculus, Wiley, SAGE, cell.com, The Atlantic, dépôts universitaires) ; rien n'a été contourné |
| Introuvable | 6 | 5 propos oraux sans transcription officielle (SC-006, 021, 022, 041, 042) ; Tainter absent du dépôt universitaire (SC-095) |

Les 41 citations « non établies » correspondent aux originaux payants, refusés ou introuvables.

**Citations reformulées**

- **SC-116** : la formule du registre vient du communiqué. Le rapport écrit : « AI can do in a decade what might otherwise take a century ».
- **SC-124** : la formule « on course to… » vient d'ONU Info. Le rapport écrit : « likely to be AI, at around $4.8 trillion ».

**Autres corrections**

- **Sources mal classées** : la pièce de SC-002, SC-038, SC-097 et SC-112 est le document d'origine, pas une notice ou un article de presse.
- **SC-127** : la phrase est exacte mais tronquée au registre.
- **SC-033** : la phrase vient de Yang 2023, pas de Lu 2020. C'est l'énoncé d'une théorie, pas un résultat démontré.
- **RethinkX (SC-047, SC-051, SC-084)** : les rapports sont derrière un formulaire nominatif. Il n'a pas été rempli : ce serait un contact.

## Point 4 : les cas explicites

| Scénario | Texte avant | Proposition |
|---|---|---|
| SC-058 | — | La citation est fidèle. L'original de l'AIE a été lu d'un seul tenant, page 6 du résumé exécutif, sans le mélange des deux colonnes. |
| SC-073 | « environ 2,5 milliards d'Africains en 2050 » | « 2,47 milliards » (WPP 2024, variante moyenne : 2 466 648 milliers). Opus a revérifié la valeur dans l'extrait officiel joint. |
| SC-084 | Le registre écrit « dix fois moins cher d'ici 2030 » | L'écart est confirmé : la page dit 5 fois moins cher en 2030 et 10 fois en 2035, et elle parle des bovins, pas du seul lait. Le texte exact avant et après est dans le CSV. |
| SC-048 | « 2017 » | 2017 est la date de parution, pas une échéance : aucune échéance. McKinsey a renvoyé une réponse vide, puis une erreur 400. |
| SC-010 | « au plus tard « 2032 » » | La borne n'est pas dans l'article d'Epoch : « very likely » d'ici 2032, 2028 restant l'année médiane. |

## Contrôles

Les 21 passages cités sont retrouvés dans les pièces jointes.

Les sources sont dans `sources/B3/`, avec les preuves de refus d'accès dans `sources/B3/refus/`.

Quatre fichiers bruts de plus de 4 Mo ne sont pas joints : leur SHA-256 est listé dans `BRUTS-NON-JOINTS.csv`, et leurs extractions texte sont jointes.

Pour rejouer les contrôles :

```bash
python3 -I rejouer.py
```
