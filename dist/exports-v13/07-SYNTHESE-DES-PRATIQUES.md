# Bascule IA — synthèse des 43 pratiques

Estimations Bascule du 27 novembre 2026. 12 fonctions, 43 pratiques, 73 événements nouveaux, 136 reprises d’événements déjà estimés (dossiers thématiques ou autre pratique), sans seconde probabilité.

> **Statut.** Jugements datés d’un seul estimateur, un modèle d’IA ; ni faits, ni probabilités publiées, ni intervalles statistiques ; non calibrés. La probabilité qu’un événement A et un événement B se produisent ensemble vaut P(A) × P(B | A) ; cette relation ne suppose pas l’indépendance. Elle ne s’applique que si les deux estimations portent sur le même événement A, la même population, le même horizon et les mêmes conditions. Cette compatibilité n’est démontrée pour aucun couple d’estimations de ces dossiers : aucun produit n’est donc calculé. Quatre grandeurs sont tenues séparées : la probabilité que l’événement survienne ; l’ampleur de ses conséquences s’il survient ; la part attribuable à l’IA ; la confiance dans l’estimation. Les chemins d’une pratique coexistent entre organisations. **Chaque pratique a une fiche et des événements ; cela ne signifie pas que ses conséquences sont couvertes** : voir la section « Quatre mesures distinctes » et `08-LACUNES-RESTANTES.md`.

## Ce qui ressort des douze fonctions

- **L’adoption est mesurée, l’efficacité presque jamais.** Les séries européennes donnent l’usage de l’IA par finalité et par taille d’entreprise ; aucune mesure française indépendante ne chiffre le résultat pour une seule des 43 pratiques. Les mesures disponibles sont étrangères, ou des comparaisons avant-après publiées par ceux qui portent le projet.
- **Là où l’efficacité est mesurée, elle est partagée.** Gains nets pour les débutants du support client, pour la clôture comptable, pour des tâches d’écriture ; effet nul ou négatif pour des développeurs expérimentés, pour des dirigeants de petites entreprises les moins performants, pour les agents autonomes de service client ; qualité inchangée dans plusieurs essais.
- **L’écart entre grandes et petites entreprises est de un à cinq, voire un à dix**, dans toutes les fonctions.
- **La transformation la plus sûre n’est souvent pas l’IA** : facture électronique obligatoire, interdiction du démarchage sans consentement, dématérialisation, délocalisation. Chaque dossier garde un chemin « solution sans IA ».
- **Les premiers ajustements portent sur ceux qui ne sont pas à la table** : débutants non recrutés (développeurs, avocats, consultants, comptables), prestataires et centres à l’étranger, intérimaires, indépendants de la création, livreurs.
- **Les retours en arrière existent** et sont documentés à l’étranger (service client d’un prestataire de paiement, postes rétablis dans une banque) ; en France, un outil public d’aide aux agents n’a pas été généralisé après des erreurs.
- **Les règles arrivent tard et s’allègent** : obligations européennes de haut risque (recrutement, crédit, justice, prestations) reportées à décembre 2027 ; formation à l’IA devenue une obligation de « favoriser » ; trois transpositions françaises en retard (travail via les plateformes, produits défectueux, résilience).
- **Le cadre réel est l’accord d’entreprise et le juge** : consultation des représentants du personnel, quelques accords, des référés — ce qui laisse de côté les entreprises de moins de cinquante salariés et les sous-traitants.

## Quatre mesures distinctes

| Mesure | Ce qu’elle dit | État au 27 novembre 2026 |
|---|---|---|
| **Couverture** | Chaque pratique a-t-elle des chemins, des événements, des acteurs ? | 43 pratiques sur 43 ; 73 événements nouveaux et 136 reprises. Dimensions ayant au moins un événement : cinq sur cinq pour 2 pratiques, quatre pour 9, trois pour 17, deux pour 14, une seule pour 1. Par dimension : adoption 19, efficacité 13, travail ou service 13, répartition 10, choix 18. |
| **Profondeur** | Les dix composantes du socle sont-elles instruites pour la pratique ? | 242 cases instruites sur 430, 3 effleurées. Les dimensions « efficacité » et « répartition » restent les moins documentées. |
| **Solidité** | Les constats sont-ils confrontés au réel ? | 6 cases sur 430 établies par une preuve directe ; 145 non confrontées au réel. Sur 72 prévisions actives (1 événement constaté avant son estimation, sorti du compte), 16 sont de confiance moyenne, 56 de confiance faible, aucune élevée. |
| **Validation d’usage** | Des lecteurs ou des professionnels ont-ils vérifié que ces fiches leur servent et décrivent leur métier ? | **Aucune.** Aucun test auprès de lecteurs n’a été demandé ; aucun professionnel des métiers n’a été consulté. |

Événements par type de chemin : maintien 1, solution sans IA 7, assistance 33, délégation 26, retrait 6. Détail par pratique : `donnees/pratiques_couverture.csv`.

## Par fonction

### Direction

Dossier : `pratiques/PRATIQUES-DIRECTION.md` · arbre : `donnees/arbre_pratiques_direction.json`

Cinq pratiques : la stratégie, le plan d’affaires et l’investissement, le budget et le plan d’effectifs, le pilotage en comité de direction, les arbitrages courants. C’est ici que se prennent les décisions qui orientent toutes les autres pratiques : investir ou non, automatiser quels postes, réduire ou redéployer les effectifs. Les effets de l’IA sur la qualité de ces décisions sont peu mesurés, et les mesures disponibles sont partagées.

| Pratique | Événement | Dimension | Chemin | Échéance | Estimation Bascule | Confiance |
|---|---|---|---|---|---|---|
| Stratégie | L’autorité des marchés publie son étude sur les conseils d’administration et l’IA | choix | assistance | avant le 31 mars 2027 | constaté avant l’estimation — réalisé le 24 novembre 2026 ; pas de prévision active | sans objet |
| Stratégie | Une majorité de dirigeants de PME se dote d’une stratégie en matière d’IA | adoption | assistance | enquête publiée avant le 31 décembre 2028 | 45 % (25 à 60 %) | faible |
| Stratégie | *Repris sans seconde probabilité :* EVT-ORG-A2 (35 %) ; EVT-EMP-T1 (60 %) | | | | | |
| Business plan et investissement | Près de la moitié des entreprises utilisatrices constatent un gain de productivité *(sous condition)* | efficacité | assistance | enquête publiée avant le 31 décembre 2028 | 40 % (25 à 55 %) | faible |
| Business plan et investissement | *Repris sans seconde probabilité :* EVT-VAL-A4 (80 %) ; EVT-EMP-T2 (30 %) ; EVT-FIN-B2 (25 %) | | | | | |
| Budget et plan d’effectifs | Les baisses d’effectifs imputées à l’IA cessent d’être marginales | travail ou service | délégation | enquête publiée avant le 31 décembre 2028 | 40 % (25 à 55 %) | faible |
| Budget et plan d’effectifs | Un employeur français revient publiquement sur une réduction attribuée à l’IA | efficacité | retrait | avant le 31 décembre 2028 | 30 % (15 à 45 %) | faible |
| Budget et plan d’effectifs | *Repris sans seconde probabilité :* EVT-EMP-A6 (75 %) ; EVT-EMP-B3 (45 %) ; EVT-EMP-A1 (65 %) ; EVT-EMP-C1 (65 %) | | | | | |
| Comité de direction et pilotage | L’IA de gestion gagne les petites entreprises | adoption | assistance | enquête 2027 | 45 % (25 à 60 %) | moyenne |
| Comité de direction et pilotage | Une évaluation française d’un assistant de bureautique est publiée | efficacité | assistance | avant le 31 décembre 2028 | 40 % (25 à 55 %) | faible |
| Comité de direction et pilotage | *Repris sans seconde probabilité :* EVT-EMP-B3 (45 %) ; EVT-EMP-C3 (45 %) | | | | | |
| Arbitrages courants | L’aide automatisée à la décision devient courante dans les grandes entreprises | adoption | délégation | enquête 2027 | 50 % (30 à 65 %) | moyenne |
| Arbitrages courants | *Repris sans seconde probabilité :* EVT-AUT-A2 (55 %) ; EVT-AUT-C2 (70 %) | | | | | |

### Finance et comptabilité

Dossier : `pratiques/PRATIQUES-FINANCE-COMPTABILITE.md` · arbre : `donnees/arbre_pratiques_finance-comptabilite.json`

Quatre pratiques : le financement de l’entreprise, la clôture des comptes, la trésorerie, et la saisie avec ses rapprochements et relances. La principale transformation en cours n’est pas l’IA mais la facture électronique obligatoire, qui automatise la saisie sans IA ; l’IA s’y ajoute, surtout dans les cabinets et les grandes entreprises.

| Pratique | Événement | Dimension | Chemin | Échéance | Estimation Bascule | Confiance |
|---|---|---|---|---|---|---|
| Saisie, rapprochement, relances | L’IA comptable se diffuse dans les petites entreprises | adoption | assistance | enquête 2027 | 55 % (35 à 70 %) — seuil central ; voir le dossier | moyenne |
| Saisie, rapprochement, relances | La facture électronique s’impose aux PME à la date prévue | choix | solution sans IA | 1er septembre 2027 | 60 % (40 à 75 %) | faible |
| Saisie, rapprochement, relances | Les recrutements d’employés de la comptabilité continuent de reculer | travail ou service | délégation | enquête 2028 | 50 % (30 à 65 %) | faible |
| Saisie, rapprochement, relances | Les retards de paiement reculent *(sous condition)* | efficacité | solution sans IA | fin 2027 | 20 % (10 à 35 %) | moyenne |
| Saisie, rapprochement, relances | *Repris sans seconde probabilité :* EVT-EMP-A3 (55 %) ; EVT-EMP-A1 (65 %) ; EVT-ORG-A2 (35 %) | | | | | |
| Clôture, comptes et reporting | Un effet de l’IA sur la clôture ou l’audit est mesuré en France | efficacité | assistance | avant le 31 décembre 2028 | 30 % (15 à 45 %) | faible |
| Clôture, comptes et reporting | L’autorité de l’audit encadre l’usage de l’IA | choix | délégation | avant le 31 décembre 2028 | 45 % (25 à 60 %) | faible |
| Clôture, comptes et reporting | *Repris sans seconde probabilité :* EVT-EDU-B3 (20 %) ; EVT-VAL-T1 (70 %) | | | | | |
| Trésorerie | La prévision de trésorerie par IA fait l’objet d’une évaluation publiée | efficacité | assistance | avant le 31 décembre 2028 | 25 % (10 à 40 %) | faible |
| Trésorerie | *Repris sans seconde probabilité :* EVT-FIN-C1 (15 %) | | | | | |
| Financement | Les dégradations de cotation pour retard de paiement continuent d’augmenter | répartition | assistance | année 2027 | 40 % (25 à 55 %) | faible |
| Financement | *Repris sans seconde probabilité :* EVT-FIN-A1 (65 %) | | | | | |

### Ressources humaines et recrutement

Dossier : `pratiques/PRATIQUES-RH-RECRUTEMENT.md` · arbre : `donnees/arbre_pratiques_rh-recrutement.json`

Quatre pratiques : la politique de compétences, le recrutement, la formation et l’intégration, le management et la paie. C’est la fonction où l’IA touche le plus directement des personnes : candidats triés, salariés évalués ou surveillés. Le droit européen classe ces usages à haut risque, avec des obligations reportées à décembre 2027.

| Pratique | Événement | Dimension | Chemin | Échéance | Estimation Bascule | Confiance |
|---|---|---|---|---|---|---|
| Recrutement | Un quart des grandes entreprises recrute ses cadres avec l’IA | adoption | assistance | année 2027, publiée en 2028 | 55 % (35 à 70 %) | moyenne |
| Recrutement | La moitié des cadres en recherche d’emploi candidate avec l’IA | répartition | assistance | enquête publiée avant le 31 décembre 2028 | 60 % (40 à 75 %) | moyenne |
| Recrutement | Un outil d’IA de recrutement est audité publiquement en France | efficacité | délégation | avant le 31 décembre 2028 | 30 % (15 à 45 %) | faible |
| Recrutement | Une autorité ou un juge français vise un outil de tri des candidatures | choix | retrait | avant le 31 décembre 2028 | 25 % (10 à 40 %) | faible |
| Recrutement | *Repris sans seconde probabilité :* EVT-FIN-A1 (65 %) ; EVT-EMP-A1 (65 %) ; EVT-AUT-A4 (60 %) | | | | | |
| Politique de compétences | Un accord national ou de branche étendu porte sur l’IA | choix | solution sans IA | avant le 31 décembre 2028 | 25 % (10 à 40 %) | faible |
| Politique de compétences | *Repris sans seconde probabilité :* EVT-EMP-B3 (45 %) ; EVT-EMP-C3 (45 %) ; EVT-EDU-B3 (20 %) | | | | | |
| Formation et intégration | Les formations à l’IA financées par le compte personnel changent d’échelle | adoption | assistance | année 2027 | 40 % (20 à 55 %) | faible |
| Formation et intégration | *Repris sans seconde probabilité :* EVT-EMP-C3 (45 %) ; EVT-EDU-B3 (20 %) ; EVT-EMP-A1 (65 %) | | | | | |
| Management et paie | La France transpose les règles européennes sur la gestion algorithmique des travailleurs de plateformes | choix | délégation | avant le 31 décembre 2027 | 45 % (25 à 60 %) | faible |
| Management et paie | Un outil d’analyse automatisée de l’activité des salariés est sanctionné | répartition | retrait | du 1er janvier 2027 au 31 décembre 2028 | 55 % (35 à 70 %) | moyenne |
| Management et paie | *Repris sans seconde probabilité :* EVT-EMP-A3 (55 %) ; EVT-POU-C3 (55 %) | | | | | |

### Commercial et vente

Dossier : `pratiques/PRATIQUES-COMMERCIAL-VENTE.md` · arbre : `donnees/arbre_pratiques_commercial-vente.json`

Quatre pratiques : la stratégie commerciale et les prix, la prospection, la négociation et les contrats, le téléconseil et les relances. La transformation la plus visible en 2026 ne vient pas de l’IA mais de la loi : le démarchage téléphonique sans consentement est interdit depuis le 11 août 2026. L’IA intervient surtout dans l’écoute et la notation des appels, la rédaction de messages et, encore peu, la fixation des prix.

| Pratique | Événement | Dimension | Chemin | Échéance | Estimation Bascule | Confiance |
|---|---|---|---|---|---|---|
| Téléconseil et relances | Les centres d’appels passent sous 42 000 salariés | travail ou service | délégation | 31 décembre 2027 | 40 % (25 à 55 %) | moyenne |
| Téléconseil et relances | Le démarchage téléphonique signalé recule vraiment | répartition | retrait | année 2027 | 30 % (15 à 45 %) | faible |
| Téléconseil et relances | *Repris sans seconde probabilité :* EVT-EMP-A4 (45 %) ; EVT-POU-D1 (35 %) ; EVT-FIN-C2 (35 %) | | | | | |
| Prospection et conquête | L’IA commerciale se diffuse dans les petites entreprises | adoption | assistance | enquête 2027 | 55 % (35 à 70 %) | moyenne |
| Prospection et conquête | *Repris sans seconde probabilité :* EVT-ORG-B3 (30 %) ; EVT-POU-C3 (55 %) | | | | | |
| Stratégie commerciale et prix | L’Europe encadre les prix personnalisés | choix | délégation | avant le 31 décembre 2028 | 20 % (10 à 35 %) | faible |
| Stratégie commerciale et prix | Une affaire française de prix fixés par algorithme | choix | délégation | avant le 31 décembre 2028 | 15 % (5 à 30 %) | faible |
| Stratégie commerciale et prix | *Repris sans seconde probabilité :* EVT-POU-C3 (55 %) ; EVT-VAL-T1 (70 %) | | | | | |
| Négociation et contrats | Un agent de négociation est déployé et documenté en France | adoption | délégation | avant le 31 décembre 2028 | 35 % (20 à 50 %) | faible |
| Négociation et contrats | *Repris sans seconde probabilité :* EVT-AUT-C2 (70 %) ; EVT-AUT-A2 (55 %) | | | | | |

### Marketing et communication

Dossier : `pratiques/PRATIQUES-MARKETING-COMMUNICATION.md` · arbre : `donnees/arbre_pratiques_marketing-communication.json`

Quatre pratiques : la marque et le positionnement, l’acquisition et le référencement, la production de contenu, les réseaux sociaux et la veille. C’est la fonction où l’IA générative est la plus utilisée — 45 % des entreprises de la publicité et des études de marché — et où ses effets sur les prestataires extérieurs (traducteurs, graphistes, rédacteurs, agences) sont les plus discutés. Les mesures disponibles sont partagées : baisse nette pour certains métiers, aucun effet agrégé visible pour d’autres.

| Pratique | Événement | Dimension | Chemin | Échéance | Estimation Bascule | Confiance |
|---|---|---|---|---|---|---|
| Production de contenu | Près d’un auteur sur trois déclare une baisse d’activité due à l’IA | répartition | délégation | édition publiée avant le 31 décembre 2028 | 45 % (25 à 60 %) | faible |
| Production de contenu | La traduction salariée passe sous 2 500 emplois | travail ou service | délégation | 31 décembre 2027 | 40 % (25 à 55 %) | moyenne |
| Production de contenu | *Repris sans seconde probabilité :* EVT-EMP-A9 (35 %) ; EVT-VAL-T1 (70 %) ; EVT-POU-C2 (50 %) | | | | | |
| Acquisition et référencement | La publicité dans un assistant d’IA s’ouvre aux annonceurs en France | adoption | délégation | avant le 31 décembre 2027 | 60 % (40 à 75 %) | moyenne |
| Acquisition et référencement | L’autorité de la concurrence se prononce sur les aperçus générés | choix | délégation | avant le 31 décembre 2027 | 35 % (20 à 50 %) | faible |
| Acquisition et référencement | *Repris sans seconde probabilité :* EVT-POU-B1 (55 %) ; EVT-POU-A2 (20 %) ; EVT-ORG-B3 (30 %) ; EVT-POU-C1 (45 %) | | | | | |
| Marque et positionnement | Les agences de publicité passent sous 55 000 salariés | travail ou service | délégation | 31 décembre 2027 | 35 % (20 à 50 %) | faible |
| Marque et positionnement | *Repris sans seconde probabilité :* EVT-EMP-A6 (75 %) ; EVT-VAL-A4 (80 %) ; EVT-EMP-A1 (65 %) | | | | | |
| Réseaux sociaux et veille | Les débutants ne sont plus qu’un salarié sur dix dans les agences de relations publiques | travail ou service | assistance | étude portant sur 2027 | 40 % (25 à 55 %) | faible |
| Réseaux sociaux et veille | Une sanction publique vise des faux avis produits par IA | choix | délégation | avant le 31 décembre 2028 | 35 % (20 à 50 %) | faible |
| Réseaux sociaux et veille | *Repris sans seconde probabilité :* EVT-POU-C3 (55 %) ; EVT-POU-B3 (85 %) ; EVT-EMP-A1 (65 %) | | | | | |

### Achats

Dossier : `pratiques/PRATIQUES-ACHATS.md` · arbre : `donnees/arbre_pratiques_achats.json`

Trois pratiques : la politique envers les fournisseurs, les appels d’offres et la sélection, les commandes et les relances — dans les entreprises comme dans la commande publique, qui pèse 233 milliards d’euros. L’IA y est encore peu déployée ; les décisions qui pèsent le plus sont des règles (facture électronique, devoir de vigilance, doctrine d’achat de l’État) et des rapports de force entre donneurs d’ordre et fournisseurs.

| Pratique | Événement | Dimension | Chemin | Échéance | Estimation Bascule | Confiance |
|---|---|---|---|---|---|---|
| Appels d’offres et sélection | L’aide à l’analyse des offres est généralisée dans les achats de l’État | adoption | assistance | avant le 31 décembre 2027 | 35 % (20 à 50 %) | faible |
| Appels d’offres et sélection | Le juge administratif se prononce sur l’IA dans un marché public | choix | retrait | avant le 31 décembre 2028 | 45 % (25 à 60 %) | faible |
| Appels d’offres et sélection | Les PME gagnent une part plus grande des marchés publics | répartition | solution sans IA | données 2026, publiées en 2027 ou 2028 | 20 % (10 à 35 %) | moyenne |
| Appels d’offres et sélection | *Repris sans seconde probabilité :* EVT-EMP-A7 (30 %) ; EVT-EMP-C4 (55 %) | | | | | |
| Politique fournisseurs | Une majorité de directions achats déclare utiliser l’IA | adoption | assistance | étude publiée avant le 31 décembre 2027 | 50 % (30 à 65 %) | faible |
| Politique fournisseurs | *Repris sans seconde probabilité :* EVT-STA-A3 (40 %) ; EVT-ORG-B2 (15 %) ; EVT-ORG-B3 (30 %) ; EVP-PCV3-A1 (35 %) | | | | | |
| Commandes et relances | L’effet de la facture électronique sur les paiements aux fournisseurs est mesuré *(sous condition)* | efficacité | solution sans IA | avant le 31 décembre 2028 | 55 % (35 à 70 %) | moyenne |
| Commandes et relances | *Repris sans seconde probabilité :* EVP-PFC4-E1 (60 %) ; EVP-PFC4-B1 (20 %) ; EVT-EMP-A3 (55 %) ; EVT-AUT-C2 (70 %) | | | | | |

### Production et opérations

Dossier : `pratiques/PRATIQUES-PRODUCTION-OPERATIONS.md` · arbre : `donnees/arbre_pratiques_production-operations.json`

Quatre pratiques : les capacités industrielles, la planification, la qualité et la maintenance, l’exécution par les opérateurs. Le dossier thématique « industrie et robots » en couvre déjà l’essentiel ; ce dossier-ci descend à la pratique. L’IA y progresse depuis un niveau bas, surtout dans les grandes entreprises, et les effets mesurés sont rares : aucune étude indépendante ne chiffre les rebuts, les faux rejets ou les arrêts évités.

| Pratique | Événement | Dimension | Chemin | Échéance | Estimation Bascule | Confiance |
|---|---|---|---|---|---|---|
| Qualité et maintenance | La vision par IA atteint une entreprise industrielle sur vingt | adoption | assistance | enquête 2027 | 45 % (25 à 60 %) | moyenne |
| Qualité et maintenance | La France transpose la directive sur les produits défectueux | choix | délégation | avant le 30 juin 2027 | 35 % (20 à 55 %) | faible |
| Qualité et maintenance | *Repris sans seconde probabilité :* EVT-IND-A4 (60 %) ; EVT-ORG-A2 (35 %) ; EVT-IND-A3 (40 %) | | | | | |
| Planification | L’apprentissage automatique se diffuse dans l’industrie | adoption | assistance | enquête 2027 | 40 % (25 à 55 %) | faible |
| Planification | *Repris sans seconde probabilité :* EVT-IND-A4 (60 %) ; EVT-EMP-T2 (30 %) | | | | | |
| Exécution | La métallurgie signe un accord de branche sur l’IA | choix | assistance | avant le 31 décembre 2028 | 20 % (10 à 35 %) | faible |
| Exécution | *Repris sans seconde probabilité :* EVT-IND-B4 (20 %) ; EVT-IND-A3 (40 %) ; EVT-EMP-B3 (45 %) ; EVP-PRR4-D1 (55 %) ; EVT-IND-B1 (30 %) | | | | | |
| Capacités industrielles | Six PME industrielles sur dix ont un plan de transformation | adoption | solution sans IA | mesure publiée avant le 31 décembre 2028 | 30 % (15 à 45 %) | faible |
| Capacités industrielles | *Repris sans seconde probabilité :* EVT-IND-A1 (55 %) ; EVT-IND-A2 (50 %) ; EVT-IND-B2 (40 %) ; EVT-IND-B3 (10 %) | | | | | |

### Logistique

Dossier : `pratiques/PRATIQUES-LOGISTIQUE.md` · arbre : `donnees/arbre_pratiques_logistique.json`

Trois pratiques : le réseau et les entrepôts, la prévision et l’approvisionnement, la manutention et le transport. L’emploi de l’entreposage a augmenté de 20 % en six ans malgré l’automatisation ; l’usage de l’IA y reste très faible ; et la question sociale la plus vive est celle des 70 000 livreurs de plateformes, dont le travail est déjà organisé par des algorithmes.

| Pratique | Événement | Dimension | Chemin | Échéance | Estimation Bascule | Confiance |
|---|---|---|---|---|---|---|
| Réseau et entrepôts | L’IA logistique gagne une grande entreprise sur sept | adoption | assistance | enquête 2027 | 50 % (30 à 65 %) | faible |
| Réseau et entrepôts | L’emploi de l’entreposage se retourne | travail ou service | délégation | fin 2027 | 35 % (20 à 50 %) | faible |
| Réseau et entrepôts | *Repris sans seconde probabilité :* EVT-IND-A2 (50 %) ; EVT-VAL-C2 (60 %) ; EVT-ORG-A2 (35 %) | | | | | |
| Prévision et approvisionnement | Une mesure indépendante de la prévision par IA dans la distribution est publiée | efficacité | assistance | avant le 31 décembre 2028 | 25 % (10 à 40 %) | faible |
| Prévision et approvisionnement | *Repris sans seconde probabilité :* EVP-PL1-A1 (50 %) ; EVT-ORG-A2 (35 %) ; EVP-PA3-B1 (55 %) | | | | | |
| Manutention et transport | Le revenu horaire des livreurs remonte | répartition | délégation | indicateurs 2027, publiés en 2028 | 55 % (35 à 70 %) | faible |
| Manutention et transport | L’intérim de la logistique continue de reculer | travail ou service | assistance | fin 2027 | 45 % (30 à 60 %) | moyenne |
| Manutention et transport | *Repris sans seconde probabilité :* EVP-PRR4-E1 (45 %) ; EVT-IND-C1 (20 %) ; EVT-POU-C3 (55 %) ; EVT-IND-A3 (40 %) | | | | | |

### Service client

Dossier : `pratiques/PRATIQUES-SERVICE-CLIENT.md` · arbre : `donnees/arbre_pratiques_service-client.json`

Trois pratiques : la politique de relation client, l’organisation des équipes, la réponse aux demandes — dans les entreprises et dans les services publics. C’est la fonction où l’IA est le plus souvent présentée comme un substitut au travail humain, et où les retours en arrière sont le mieux documentés à l’étranger. En France, aucune des fermetures de centres relevées n’est attribuée à l’IA par l’employeur.

| Pratique | Événement | Dimension | Chemin | Échéance | Estimation Bascule | Confiance |
|---|---|---|---|---|---|---|
| Politique de relation client | La France crée un droit de joindre une personne | choix | solution sans IA | avant le 31 décembre 2028 | 15 % (5 à 30 %) | faible |
| Politique de relation client | Quatre Français sur dix sont passés par un agent conversationnel | adoption | assistance | édition 2027 de l’observatoire | 50 % (30 à 65 %) | faible |
| Politique de relation client | *Repris sans seconde probabilité :* EVP-PCV1-E1 (20 %) ; EVT-POP-B1 (60 %) ; EVT-POP-A3 (50 %) | | | | | |
| Organisation des équipes | Une décision tranche sur la notation automatique des appels chez un grand opérateur | travail ou service | assistance | avant le 31 décembre 2027 | 35 % (20 à 50 %) | faible |
| Organisation des équipes | *Repris sans seconde probabilité :* EVT-EMP-A4 (45 %) ; EVP-PCV4-C1 (40 %) ; EVP-PD3-B1 (30 %) ; EVT-POU-D1 (35 %) ; EVT-EMP-B3 (45 %) ; EVP-PRR4-D1 (55 %) | | | | | |
| Réponse aux demandes | Un organisme public publie le bilan chiffré de son agent conversationnel | efficacité | délégation | avant le 31 décembre 2027 | 35 % (20 à 50 %) | faible |
| Réponse aux demandes | Les maisons de services publics reçoivent un assistant d’IA généralisé | adoption | assistance | avant le 31 décembre 2027 | 30 % (15 à 45 %) | faible |
| Réponse aux demandes | *Repris sans seconde probabilité :* EVT-EMP-A1 (65 %) ; EVT-EMP-C4 (55 %) ; EVT-EMP-A7 (30 %) ; EVT-AUT-C2 (70 %) | | | | | |

### Informatique

Dossier : `pratiques/PRATIQUES-INFORMATIQUE.md` · arbre : `donnees/arbre_pratiques_informatique.json`

Trois pratiques : l’architecture et le choix des logiciels, les projets et le développement, le support et l’exploitation. C’est la fonction où l’usage de l’IA est le plus répandu, où les mesures d’efficacité sont les plus nombreuses — et les plus contradictoires — et où le recul des embauches de débutants est le mieux documenté en France.

| Pratique | Événement | Dimension | Chemin | Échéance | Estimation Bascule | Confiance |
|---|---|---|---|---|---|---|
| Projets et développement | Les recrutements de techniciens du développement continuent de fondre | travail ou service | délégation | enquête 2028 | 50 % (30 à 65 %) | faible |
| Projets et développement | Un essai contrôlé établit un gain net pour des développeurs expérimentés *(sous condition)* | efficacité | assistance | publication avant le 31 décembre 2027 | 45 % (25 à 60 %) | faible |
| Projets et développement | Quatre sociétés de services sur dix réduisent leurs embauches de jeunes diplômés | répartition | délégation | observatoire du premier semestre 2027 | 40 % (25 à 55 %) | faible |
| Projets et développement | *Repris sans seconde probabilité :* EVT-EMP-A1 (65 %) ; EVT-EMP-A5 (40 %) ; EVT-EMP-C2 (60 %) ; EVT-AUT-A1 (75 %) ; EVT-EDU-B3 (20 %) ; EVT-VAL-T1 (70 %) | | | | | |
| Architecture et choix de logiciels | Une autorité s’attaque aux fonctions d’IA imposées dans les suites logicielles | choix | maintien | avant le 31 décembre 2028 | 25 % (10 à 40 %) | faible |
| Architecture et choix de logiciels | *Repris sans seconde probabilité :* EVT-ORG-B1 (65 %) ; EVT-ORG-B2 (15 %) ; EVT-STA-A3 (40 %) ; EVT-VAL-A3 (30 %) | | | | | |
| Support et exploitation | L’infogérance passe sous 16 000 salariés | travail ou service | délégation | 31 décembre 2027 | 30 % (15 à 45 %) | faible |
| Support et exploitation | Un incident d’exploitation est imputé à un agent d’IA en France | efficacité | délégation | avant le 31 décembre 2028 | 30 % (15 à 45 %) | faible |
| Support et exploitation | *Repris sans seconde probabilité :* EVT-ORG-C1 (85 %) ; EVT-AUT-C2 (70 %) ; EVT-STA-A1 (75 %) ; EVT-STA-B2 (30 %) | | | | | |

### Juridique

Dossier : `pratiques/PRATIQUES-JURIDIQUE.md` · arbre : `donnees/arbre_pratiques_juridique.json`

Trois pratiques : les risques et la conformité, les contrats, le contentieux — dans les cabinets d’avocats, les directions juridiques et les juridictions. L’usage de l’IA par les avocats est déjà très répandu et largement hors cadre ; ses erreurs sont visibles dans les décisions de justice ; ses effets sur les débutants commencent à être déclarés par la profession elle-même.

| Pratique | Événement | Dimension | Chemin | Échéance | Estimation Bascule | Confiance |
|---|---|---|---|---|---|---|
| Contentieux | Les décisions françaises relevant des références inventées se multiplient | efficacité | retrait | au 31 décembre 2027 | 45 % (25 à 60 %) — seuil central ; voir le dossier | faible |
| Contentieux | Le ministère de la justice publie un bilan d’usage de son assistant | adoption | assistance | avant le 31 décembre 2027 | 40 % (25 à 55 %) | faible |
| Contentieux | Un quart des avocats utilisateurs déclare recruter moins de débutants | travail ou service | assistance | baromètre 2027 | 45 % (25 à 60 %) | faible |
| Contentieux | *Repris sans seconde probabilité :* EVT-EMP-A1 (65 %) ; EVT-EDU-B3 (20 %) ; EVT-FIN-A1 (65 %) ; EVT-LIE-B3 (20 %) | | | | | |
| Contrats | Les avocats commencent à répercuter les gains sur leurs prix | répartition | assistance | baromètre 2027 | 30 % (15 à 45 %) | faible |
| Contrats | *Repris sans seconde probabilité :* EVT-VAL-T1 (70 %) ; EVP-PCV3-A1 (35 %) ; EVT-AUT-C2 (70 %) | | | | | |
| Risques et conformité | La profession d’avocat adopte une règle contraignante sur l’IA | choix | assistance | avant le 31 décembre 2028 | 35 % (20 à 50 %) | faible |
| Risques et conformité | *Repris sans seconde probabilité :* EVT-AUT-A4 (60 %) ; EVT-STA-A1 (75 %) ; EVT-FIN-A1 (65 %) | | | | | |

### Administration et secrétariat

Dossier : `pratiques/PRATIQUES-ADMINISTRATION-SECRETARIAT.md` · arbre : `donnees/arbre_pratiques_administration-secretariat.json`

Trois pratiques : l’organisation des services support, la gestion administrative, l’agenda, le courrier et la saisie — dans les entreprises et dans les administrations publiques. Ces métiers, très féminisés et peu qualifiés, reculent depuis quarante ans, bien avant l’IA générative. Dans l’État, un assistant est ouvert à tous les agents depuis juin 2026 et un accord avec les syndicats est en cours de signature, sans engagement chiffré sur l’emploi.

| Pratique | Événement | Dimension | Chemin | Échéance | Estimation Bascule | Confiance |
|---|---|---|---|---|---|---|
| Organisation des services support | L’accord sur l’IA dans la fonction publique est signé | choix | assistance | avant le 31 mars 2027 | 50 % (30 à 70 %) | faible |
| Organisation des services support | L’assistant de l’État dépasse 150 000 utilisateurs mensuels | adoption | assistance | avant le 31 décembre 2027 | 45 % (25 à 60 %) | faible |
| Organisation des services support | *Repris sans seconde probabilité :* EVT-EMP-A7 (30 %) ; EVT-EMP-C4 (55 %) ; EVT-EMP-B3 (45 %) ; EVT-EMP-A3 (55 %) | | | | | |
| Gestion administrative | Un registre obligatoire des systèmes d’IA publics voit le jour | choix | délégation | avant le 31 décembre 2028 | 40 % (25 à 55 %) | faible |
| Gestion administrative | L’opérateur public de l’emploi redéploie réellement des emplois grâce à l’IA | répartition | assistance | rapport publié avant le 31 décembre 2028 | 30 % (15 à 45 %) | faible |
| Gestion administrative | *Repris sans seconde probabilité :* EVT-FIN-A1 (65 %) ; EVT-EMP-C4 (55 %) ; EVP-PSC3-A1 (30 %) ; EVP-PSC3-B1 (35 %) ; EVT-POP-B1 (60 %) | | | | | |
| Agenda, courrier, saisie | Les employés de bureau passent sous 900 000 | travail ou service | délégation | moyenne annuelle 2027 | 35 % (20 à 50 %) | moyenne |
| Agenda, courrier, saisie | *Repris sans seconde probabilité :* EVT-EMP-A3 (55 %) ; EVP-PD4-B1 (40 %) ; EVP-PFC4-E1 (60 %) | | | | | |
