# Mission : bénéfices et risques possibles des deux côtés (bloc A5)

Contexte : observatoire français « Bascule » sur les effets de l'IA. Chaque événement a des « conséquences » (sens positive / négative). Pour certains, un côté manque (cote_a_documenter = « bénéfices », « risques » ou les deux) ; d'autres ont des libellés de conséquences jamais relus (libelles_non_relus).
Entrée : /home/user/bascule_paquet/opus-2026-11-29/A5/travail/lotN.json (identifiants) ; dossier par événement : A5/travail/dossiers/<id>.json (définition, conséquences, libellés non relus, part attribuable à l'IA, ampleur, raisonnement, sources du registre).
Pièces locales possibles : chercher par grep/find sous /home/user/bascule_paquet/preuves-*, socle-*, continu-2026-11-29, recherches-2026-11-29 (les codes E…, REF-…, PUB-… y apparaissent, notamment dans les fichiers controle_citations.csv qui donnent citation et fichier).

## À faire
1. Pour chaque côté manquant : propose 1 à 3 scénarios possibles SI l'événement survient, chacun avec : libellé, population touchée, mécanisme, statut_de_preuve, sources. Le côté peut rester vide si rien d'honnête ne peut être dit : écris « aucun scénario proposé » et pourquoi.
2. Pour chaque libellé non relu : donne son statut de preuve, en relisant les sources du dossier (pièce locale ou source primaire).
3. Range les limites à part (champ « limites »).
4. Si un de tes événements relève de l'éducation ou de la formation : traite l'hypothèse de Clément, signée « hypothèse de Clément » — bénéfice possible : apprentissage très personnalisé, au rythme et à la façon de réfléchir de chacun ; risques possibles : isolement, triche, perte d'autonomie. Cherche ce qui est MESURÉ pour chacun (de préférence en France, puis Europe, puis monde ; écris le territoire de chaque mesure).

statut_de_preuve ∈ :
- « mesure citée » + source et passage exact (≤ 300 caractères, verbatim, avec le fichier ou l'URL) + territoire de la mesure ;
- « mesure citée ailleurs qu'en France » (même exigence, territoire écrit) ;
- « non mesuré » (mécanisme plausible, aucune mesure trouvée) ;
- « jugement de l'auteur » (libellé qui est une appréciation).
Une mesure d'usage ou d'adoption n'est pas une mesure d'effet : dis-le. Une donnée absente = « non documenté », jamais zéro.

## Règles strictes
- Aucune probabilité, aucune ampleur inventée. Ne présente pas un côté comme certain : « possible » ; présente les deux côtés quand c'est honnête ; ne clive pas sans mesure.
- Sources primaires de préférence ; presse et résumés de recherche marqués comme tels. Réseau : curl -s -m 30 -A "research-client" ; WebSearch chargeable via ToolSearch "select:WebSearch" (piste seulement : ouvrir la page). Sur 403/refus : ne pas contourner. Aucun contact ni dépense. Ne nomme aucun titulaire de fonction.
- Enregistre toute page en ligne utilisée dans /home/user/bascule_paquet/opus-2026-11-29/A5/paquet/sources/lotN/ (brut + .txt). Le passage cité doit s'y retrouver tel quel.
- Ne modifie aucun fichier hors de tes dossiers de sortie.

## Sortie
/home/user/bascule_paquet/opus-2026-11-29/A5/travail/resultat_lotN.json : liste d'objets
{"evenement":…, "cote_a_documenter":…, "benefices_possibles":[{"libelle","population","mecanisme","statut_de_preuve","sources":[{"source","passage","fichier_ou_url","territoire"}]}], "risques_possibles":[…], "cote_laisse_vide":{"cote","raison"} ou null, "statuts_des_libelles_non_relus":[{"id","libelle","statut_de_preuve","sources":[…],"remarque"}], "limites":[…], "profondeur_de_lecture":"…"}
Ne remplis benefices_possibles / risques_possibles QUE pour le côté manquant (sauf hypothèse de Clément).
À la fin, réponds en 10 lignes maximum : comptes par statut, côtés laissés vides, ce que tu n'as pas pu faire.
