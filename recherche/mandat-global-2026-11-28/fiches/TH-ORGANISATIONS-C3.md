# Une panne d'un grand fournisseur partagé de nuage, de sécurité ou de modèles d'IA interrompt simultanément de nombreux services d'entreprises et d'administrations, et ceux de leurs usagers.

_TH-ORGANISATIONS-C3 — lecture déléguée du 28 novembre (autre modèle du même fournisseur ; non indépendante)_

| Rubrique | Contenu |
|---|---|
| Thématique | TH-ORGANISATIONS |
| Événement(s) | EVT-ORG-C1 |
| Chemin | BR-ORG-C |
| Pourquoi ce choix | Choisie parce qu'elle montre, par des pannes déjà observées, comment la dépendance de nombreuses organisations à un même fournisseur transforme une erreur unique en interruption simultanée, ce que l'adoption d'agents et de modèles partagés pourrait étendre. |
| Mécanisme | Une mise à jour défectueuse ou une défaillance interne se propage à tous les clients qui dépendent du même service ; changer de fournisseur est difficile et la redondance coûte cher. Les pannes citées ne viennent pas de l'IA ; le Haut Conseil de stabilité financière juge toutefois que les prestataires tiers d'IA sont devenus systémiques pour la finance, et le comité européen du risque systémique cite la dépendance à un nombre limité de fournisseurs d'IA. |
| Personnes touchées | Entreprises et administrations clientes de ces fournisseurs ; leurs usagers et clients. |
| Bénéficiaires | Organisations ayant payé une redondance ou une solution de repli ; fournisseurs alternatifs. |
| Personnes pénalisées | Organisations dépendant d'un seul fournisseur, souvent pour des raisons de coût ; usagers privés de service pendant la panne. |
| Ampleur | 5,4 milliards de dollars de pertes financières directes estimées pour 500 grandes entreprises américaines (hors Microsoft) lors de la panne de juillet 2024 ; aucun chiffre français |
| Nature du chiffre | estimation publiée |
| Comparaison | Durées observées : environ 14,5 heures pour la panne d'un grand fournisseur de nuage en octobre 2025, environ 4,4 heures pour l'ensemble des services d'un fournisseur de modèles en décembre 2024 ; 8,5 millions d'appareils touchés en juillet 2024, soit moins de 1 % des appareils concernés. |
| Formule et hypothèses | Montant repris tel que publié par une société d'assurance paramétrique, partie intéressée ; périmètre américain, sans transposition possible à la France faute de données. Durées calculées à partir des heures de début et de fin publiées par les fournisseurs. |
| Part attribuable à l’IA | Aucune pour les pannes observées citées : elles illustrent la dépendance à un fournisseur partagé, pas un effet de l'IA. La place des fournisseurs de modèles dans ces dépendances est une analyse d'autorités, non une observation de panne d'origine IA en France. |
| Horizon de l’événement | Du 1er janvier 2027 au 31 décembre 2030. |
| Début des effets | Immédiat lors de chaque panne. |
| Durée des effets | De quelques heures à environ 14,5 heures pour les pannes citées (durée de l'interruption, non des conséquences) ; durée des conséquences économiques inconnue. |
| Réversibilité | Interruptions réversibles une fois le service rétabli ; la dépendance structurelle ne se réduit que par des choix d'architecture coûteux ou par la régulation. |
| Limites | Pannes observées hors IA et hors de France pour les chiffrages ; l'estimation de coût vient d'une source intéressée ; aucun décompte des organisations françaises touchées. La durée de la panne de novembre 2025 citée par le dossier n'a pas été revérifiée au repère indiqué. |
| Ce qui reste inconnu | Nombre d'entreprises et d'administrations françaises touchées ; coût en France ; part des usages d'IA reposant sur un seul fournisseur ; effet d'agents autonomes sur la propagation. |

## Statut de chaque énoncé

- *constat* — En octobre 2025, la panne d'un grand fournisseur de nuage a duré du 19 octobre 23 h 48 au 20 octobre 14 h 20, heure du Pacifique.
- *constat* — Le 11 décembre 2024, tous les services d'un fournisseur de modèles d'IA ont été dégradés ou indisponibles pendant plus de quatre heures, après une modification interne.
- *constat* — La mise à jour défectueuse de juillet 2024 a touché environ 8,5 millions d'appareils, moins de 1 % du parc concerné, avec des effets mondiaux.
- *constat* — Les prestataires tiers d'IA sont devenus systémiques pour l'industrie financière, selon le Haut Conseil de stabilité financière.
- *effet possible* — L'usage d'agents et de modèles partagés pourrait multiplier les services interrompus simultanément lors d'une même panne.

## Acteurs et leviers

| Acteur | Type | Levier | Contraintes |
|---|---|---|---|
| Amazon Web Services (ACT-ENT-AWS) | décision observée | Seul à pouvoir prévenir et réparer une panne de son propre service. | Désigné prestataire critique dans la finance ; obligations de supervision. |
| Microsoft (suites bureautiques, Azure, Copilot) (ACT-ENT-MICROSOFT) | décision observée | Architecture et mises à jour de ses services. | Désigné prestataire critique dans la finance. |
| Éditeurs d'agents et millions d'utilisateurs accordant des permissions (effet décentralisé) (ACT-ENT-AGENTS) | décision observée | Validation humaine ou action autonome des agents. | Pas de règle européenne propre aux permissions des agents. |
| Directeur général de l'ANSSI (qualification SecNumCloud, NIS 2) (ACT-ANSSI) | pouvoir formel | Qualification des offres, obligations de sécurité. | Loi de transposition européenne non encore promulguée. |
| AMF et ACPR (leviers propres : pôle commun de contrôle de la commercialisation, conseil automatisé) (ACT-AMF-ACPR) | pouvoir formel | Contrôle des entités financières et de leurs dépendances. | Supervision directe des prestataires critiques confiée aux autorités européennes. |
| Organisations publiques et privées qui choisissent un fournisseur unique, suppriment une redondance ou renoncent à un plan de secours (effet de milliers de décisions sans décideur unique) (ACT-STA-DECISIONS-DECENTRALISEES) | décision observée | Fournisseur unique ou redondance, plan de secours. | La redondance coûte cher ; effet de milliers de décisions sans décideur unique. |

## Passages (présence contrôlée par programme)

- « While the event started at 11:48 PM PDT on October 19 and ended at 2:20 PM PDT on October 20 » — aws_post_event_summary_2025-10.txt, ligne 155 — présent : oui — Durée de la panne d'octobre 2025 (environ 14,5 heures).
- « Between 3:16 PM PST and 7:38 PM PST on December 11, 2024, all OpenAI services experienced significant degradation or complete unavailability. » — openai_incident_2024-12-11.txt, ligne 12 — présent : oui — Tous les services d'un fournisseur de modèles interrompus ou dégradés environ 4,4 heures.
- « it was triggered by a change to one of our database systems' permissions » — cloudflare_outage_2025-11-18.txt, ligne 848 — présent : oui — La panne de novembre 2025 vient d'un changement interne, non d'une attaque.
- « about 8.5 million Windows devices, or less than 1% of all Windows devices, were affected by » — crs_r48135_crowdstrike.txt, ligne 29 — présent : oui — Une petite fraction d'appareils touchés suffit à produire des effets mondiaux.
- « from the CrowdStrike outage on 19 July is $5.4 billion » — parametrix_crowdstrike_fortune500.txt, ligne 24 — présent : oui — Estimation publiée de pertes directes pour de grandes entreprises américaines, par une société d'assurance.
- « sont devenus des acteurs systémiques pour l’industrie financière, notamment, puisque le défaut de l’un » — hcsf_rapport_2026.txt, ligne 2235 — présent : oui — Analyse d'une autorité française : les prestataires tiers d'IA sont systémiques pour la finance.
- « d’eux peut constituer un risque de panne sur une fraction conséquente de l’industrie, d’autant qu’il est » — hcsf_rapport_2026.txt, ligne 2236 — présent : oui — Le défaut d'un seul prestataire peut toucher une fraction importante du secteur (risque, non observation).
- « concentration, y compris les dépendances à l’égard d’un nombre limité de fournisseurs d’IA, eux-mêmes dépendants de » — esrb_warning_ia_cyber_2026-06.txt, ligne 224 — présent : oui — Le comité européen du risque systémique cite la concentration sur quelques fournisseurs d'IA, eux-mêmes dépendants du nuage.

## Pour le lecteur

Quand beaucoup d'organisations utilisent le même service informatique, une seule erreur peut arrêter des milliers de services en même temps, comme on l'a vu plusieurs fois en 2024 et 2025. Ces pannes ne venaient pas de l'IA, mais les autorités financières estiment que les fournisseurs d'IA créent le même type de dépendance.
