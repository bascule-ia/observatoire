# Rendu affiché de la version publiée 28, pour la contre-lecture de Fable

**Rendu local**, relevé dans Chromium sur `http://localhost:8765/index.html`, servi depuis `bascule-ia/dist/` du commit CAP `ae85186584e64e8974c58e39311ed397cb68416f` (main, après intégration de CLOTURE-FABLE-ETAPE-1 et réception de l'étape 2). Ce n'est pas un relevé de l'aperçu hébergé : celui-ci est réservé au propriétaire et n'a pas été contrôlé depuis cette session.

Contenu du ZIP privé (`bascule-ia/rendu-v28-2026-11-29/` dans les fichiers du projet) :
- `RENDU-AFFICHE.json` : cartes et détails des 220 fiches par emplacement. Les détails repliés (`details` fermés), que `innerText` omet, sont exportés à part dans `details_replies` avec leur état (`ouvert_par_defaut`, `absent_de_innerText`) : aucune disparition silencieuse.
- 18 captures ordinateur (1440 px) et téléphone (iPhone 13) : parcours emploi, pilotage, service public, et fiche sur la solitude.
- `CONTROLE-PARCOURS-2026-11-29.csv` : 946 contrôles, tous conformes, aucune erreur JavaScript.

Contrôle de complétude (dans `EMPREINTES.json`) : 39 fiches consolidées sur 39 relevées, 39 avec bénéficiaires et personnes pénalisées et leurs statuts, 4 passages complémentaires relevés dans leurs détails repliés, aucun manque.

Empreintes : `EMPREINTES.json` donne l'empreinte du JSON, des captures, de chaque fichier chargé par le navigateur et des outils exécutés (`outils/exporter_rendu.cjs`, `outils/controler_parcours.cjs`, `outils/construire_fiches.py`).

Blocage documenté : le contrôle des secrets signale dans l'export deux adresses bibliographiques publiques. Le scanner n'est pas modifié et l'export n'est pas transformé ; le JSON original est seulement dans le ZIP privé. Les captures du dossier `2026-11-29-rendu-integre` précèdent la version 28 et ne sont pas actuelles.

Présentation, définitions et probabilités inchangées.
