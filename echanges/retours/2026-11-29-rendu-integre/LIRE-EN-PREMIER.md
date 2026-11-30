> **Remplacé** : ces captures précèdent la publication de la version 28 et ne sont plus actuelles. Rendu actuel : `../2026-11-29-rendu-v28/`.

# Rendu réellement affiché — version intégrée du 29 novembre 2026

Pour la contre-lecture : Fable confronte ce rendu aux sources, Codex vérifie la lecture.

- `RENDU-AFFICHE.json` (hors de Git, déposé dans les fichiers du projet, `bascule-ia/rendu-integre-2026-11-29/`) : pour chacune des 220 fiches (216 événements et 4 propositions séparées), la carte telle qu’affichée (avec sa vue) et le détail ouvert, découpé par emplacement : probabilité et issues, qui-combien-quand, acteurs, contexte, corrections et conséquence documentée, autres blocs. `meta` donne le commit, l’empreinte de référence et l’empreinte de chaque fichier de rendu.
- `captures/` : ordinateur (1440 px) et téléphone (iPhone 13) pour les parcours emploi, pilotage, service public et la fiche sur la solitude ; vue, haut du détail et conséquence documentée.

Relevé dans Chromium (Playwright) sur la copie du dépôt servie en local, pas sur l’aperçu hébergé. Ce rendu ne juge pas le sens des sources. Rejouer : `node echanges/outils/exporter_rendu.cjs <commit>` depuis `bascule-ia/`, serveur sur `dist/` au port 8765.

Pourquoi l’export textuel n’est pas dans Git : il reproduit une adresse publique de Lloyd’s (« …systemic-risk-scenario… ») que le contrôle des secrets prend pour une clé. Le contrôle n’est ni modifié ni contourné ; la décision rejoint l’arbitrage AR-SCANNER. `exporter_rendu.cjs` le régénère à l’identique.
