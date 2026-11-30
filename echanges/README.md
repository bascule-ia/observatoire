# Chantier Bascule IA — échanges et réalisation

La seule source d’état du chantier est `MATRICE-REALISATION.csv`. Opus en est le mainteneur et l’intégrateur. Codex peut lire Git ; Fable reçoit et retourne des paquets par l’utilisateur. Aucun échange automatique ni passage de nuit n’est activé.

## Couverture de départ

216 événements × 8 dimensions = 1 728 cellules, plus 8 tâches transversales. Les pratiques, chemins, scénarios sources et extensions doivent être inventoriés puis décomposés **dans cette même matrice** : leur couverture détaillée n’est pas encore amorcée. Ne pas présenter cette initialisation comme un audit achevé ni comme une absence des connaissances déjà disponibles.

Les lots existants doivent être rapprochés avant de relancer les recherches. Tous les contrôles sont initialisés à `non_evalue` : aucun statut de vérification n’est déduit de la seule présence d’un fichier. Les critères figurent dans REFERENCE.json. Les responsabilités sont des propositions de répartition, pas la preuve que les autres sessions ont démarré.

## États et preuves

`etat_realisation` : `a_evaluer`, `en_cours`, `pret_a_integrer`, `integre_a_controler`, `clos`, `bloque`, `arbitrage`.

Les quatre champs de vérification sont indépendants : `non_evalue`, `oui`, `non`, `sans_objet`. Tout `oui` requiert une preuve ou un lot, le vérificateur et une date. Le calcul peut être sans objet. Conserver la nature de lecture (déléguée, directe, indépendante) dans la preuve ; une relecture du même fournisseur n’est pas indépendante.

`clos` exige un traitement intégré et contrôlé, ou une lacune documentée avec son traitement réel d’affichage vérifié. Le contenu principal nécessite une interprétation relue ; le calcul seul ne suffit pas. Une probabilité argumentée reste un jugement non calibré, jamais un fait établi. Toute nouvelle définition est versionnée, sans transfert automatique d’estimation.

## Relais

- `entrants/` : lots reçus, empreinte de référence, notice et provenance.
- `retours/` : export des textes et chiffres réellement rendus, issues, emplacements et captures ; retours de Fable et Codex.
- `REPRISE.md` : point exact de continuation et prochaine tâche.

Opus traite les corrections établies et poursuit les lignes indépendantes. Il groupe les arbitrages. Les trois parcours emploi/entreprise/service public servent à contrôler les composants, puis la couverture est généralisée. La présentation existante reste la référence.

Ne pas modifier simultanément la matrice : Codex et Fable fournissent des retours identifiés ; Opus les rapproche. Un ZIP ne vaut pas clôture. Les limites de session exigent un relais, pas une déclaration d’achèvement.
