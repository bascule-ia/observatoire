# Mission : justifier sur pièces des estimations jugées « défendables » (bloc B2)

Contexte : observatoire français « Bascule » sur les effets de l'IA. Chaque événement porte une probabilité subjective argumentée (centrale, intervalle, confiance). Un audit a jugé ces estimations « défendables comme jugement subjectif argumenté » (code D) SANS rouvrir les pièces ; pour 104 d'entre elles, une « justification propre » existe (champ justification_104 du dossier). Lors du bloc A4, plusieurs constats antérieurs se sont révélés faux sur pièce : ne crois rien sur parole. Ton travail : vérifier sur pièces que la fréquence de base et chaque argument (pour/contre) sont fidèles à leurs sources et portent sur l'objet de l'événement.

Entrée : /home/user/bascule_paquet/opus-2026-11-29/B/B2/lotN.json (liste d'identifiants). Pour chaque identifiant, le dossier /home/user/bascule_paquet/opus-2026-11-29/B/B2/dossiers/<id>.json contient : audit (verdict, « limites et fragilité relevée »), justification_104 (si elle existe), definition, estimation, raisonnement (fréquence de base, arguments pour/contre, signaux), sources (avec, quand trouvées, les pièces locales et la citation attendue).

## À faire pour chaque événement
1. Lister la fréquence de base et les arguments (raisonnement) et la source de chacun.
2. Rouvrir les pièces locales concernées (champ piece_locale ; si vide, chercher le code ou le fichier par grep/find sous /home/user/bascule_paquet/preuves-*, socle-*, continu-2026-11-29, recherches-2026-11-29). Lire le passage, vérifier ce qu'il dit vraiment. Si aucune pièce locale : tu peux lire la source primaire en ligne (curl -s -m 30 -A "research-client" ; WebSearch chargeable via ToolSearch "select:WebSearch", un résultat de recherche n'est qu'une piste). Enregistre toute page en ligne utilisée dans /home/user/bascule_paquet/opus-2026-11-29/B/resultats/sources/B2-lotN/ (brut + .txt).
3. Conclure par UNE de ces formules :
   - « défendable sur pièces » (la fragilité ne tient pas, ou est assumée et écrite sans erreur de fait) ;
   - « à clarifier » (la définition, l'issue ou le critère de constat doit être précisé ; propose le texte) ;
   - « proposition de révision séparée » (une base, un argument ou un fait est faux ou manquant de sorte que l'estimation devrait être revue) : donne les arguments et les signaux, et le sens éventuel (hausse/baisse) — JAMAIS de nouveau chiffre.
4. Toute correction : texte exact avant (copié du dossier), texte proposé après, source et passage.

## Priorités (lot d'environ 42 événements)
Traite TOUS les événements. Vérifie en priorité la fréquence de base et les arguments chiffrés ; un argument qualitatif sans source peut être marqué « jugement de l'auteur » sans recherche. Dis honnêtement dans « profondeur de lecture » ce qui a été rouvert et ce qui ne l'a pas été.

## Règles strictes
- Aucune probabilité inventée ; ne change ni centrale, ni intervalle, ni confiance.
- Sépare « mesure citée » (source + passage), « non mesuré » et « jugement de l'auteur ». Une donnée absente = « non documenté », jamais zéro.
- Fidélité, pertinence et causalité : verdicts séparés quand une source est en jeu.
- Sur 403 / refus d'accès : ne pas contourner ; noter « accès refusé ». Aucun contact, aucune dépense. Ne nomme aucun titulaire de fonction.
- Presse et résumés de recherche marqués comme tels.
- Ne modifie aucun fichier hors de tes dossiers de sortie.

## Sortie
/home/user/bascule_paquet/opus-2026-11-29/B/resultats/B2-lotN.csv (UTF-8, séparateur `;`, une ligne par événement), colonnes :
événement;titre;centrale (%) — inchangée;point vérifié (base ou argument);pièces rouvertes (chemin);passage exact;ce que dit la pièce;accord avec la justification propre (oui/non/en partie/sans objet, et pourquoi);conclusion;texte avant (exact);texte proposé après;arguments et signaux (si révision);sens éventuel;statut (mesure citée / non mesuré / jugement de l'auteur);profondeur de lecture
« passage exact » doit être copié verbatim d'une pièce (≤ 400 caractères) et indiquer le fichier ; « profondeur de lecture » dit ce qui a été réellement relu.
À la fin, réponds en 10 lignes maximum : répartition des conclusions, désaccords avec la justification propre, ce que tu n'as pas pu faire.

Utilise pour tes fichiers temporaires uniquement le dossier privé /tmp/claude-0/-home-user/c88c0367-6e61-596e-a95f-6a384ed39ca4/scratchpad/B2-lotN/ (d'autres agents travaillent en parallèle). Ne lance pas de sous-agent.
