# Résilience de la société face aux pannes, aux cyberattaques et aux crises composées — dossier chiffré

Bascule IA, V11, 27/11/2026. Territoire : France. Horizon : fin 2028. Rien n’est intégré au dépôt ni publié ; personne n’a été contacté.

**Statut des chiffres.** Trois sortes de nombres, toujours étiquetés : des **données observées** (statistique publique, avec sa source), des **probabilités publiées** par d’autres (avec leur auteur et leur événement), et des **estimations Bascule** : jugements de l’observatoire, datés, argumentés, révisables. Une estimation Bascule n’est ni un fait, ni une probabilité publiée ; sa fourchette est une fourchette de jugement, pas un intervalle statistique ; elle n’est pas calibrée et vient d’un seul estimateur (`02-METHODE-D-ESTIMATION.md`). Un calcul d’impact qui dépend d’un paramètre hypothétique est une simulation, pas une prévision.

## 1. En bref

- **Les incidents sont nombreux mais stables** : 1 366 incidents confirmés par l’agence nationale en 2025, comme en 2024 ; 128 rançongiciels connus. Aucune source ne mesure la part due à l’IA ; les campagnes de masse entièrement pilotées par IA « ne sont pas attestées à ce stade ».
- **Les hôpitaux restent le point faible** : 1,7 % de leur budget pour l’informatique. Estimation Bascule : 85 % (70 à 95 %) qu’un établissement soit de nouveau paralysé au moins deux semaines d’ici fin 2027.
- **La loi attendue depuis 2024 n’est toujours pas promulguée** : 75 % (55 à 90 %) qu’elle le soit avant fin mars 2027.
- **Des signes de résilience existent** : la France épargnée par la panne ibérique, les Jeux de 2024 sans incident majeur, la part des grands fournisseurs extra-européens dans les achats publics de nuage passée de 45 % à 25 %.
- **Mais l’effort se relâche dans les entreprises** : 42 % consacrent 5 % de leur budget informatique à la sécurité, contre 48 % un an plus tôt, tandis que les sinistres indemnisés augmentent de moitié.
- **Une grande panne reste peu probable à court terme** : 15 % (5 à 30 %) qu’un service essentiel soit interrompu 24 heures pour plus d’un million de personnes d’ici fin 2028. Un assureur donne 3,3 % sur cinq ans à une cyberattaque systémique majeure : chiffre publié, d’une source intéressée.
- **La marge pour absorber un choc a fondu** : dette de 116 % du PIB contre 98 % avant 2020 ; 35 % (20 à 50 %) que le déficit atteigne 5,5 % en 2027.
- **La fragilité est faite de décisions ordinaires** : chaque organisation qui supprime une redondance ou choisit le fournisseur de tout le monde décide pour elle seule ; personne ne décide du risque d’ensemble. Les patients et les usagers sans solution de repli en portent les conséquences.

## 2. L’arbre

```
RÉSILIENCE DE LA SOCIÉTÉ FACE AUX PANNES, AUX CYBERATTAQUES ET AUX CRISES COMPOSÉES (France, horizon fin 2028)
├─ A. Adaptation résiliente
│   ├─ EVT-STA-A1  75 % (55–90)  La loi sur la résilience est promulguée
│   ├─ EVT-STA-A2  35 % (20–50)  Les attaques par rançongiciel reculent
│   ├─ EVT-STA-A3  40 % (25–55)  L’État réduit sa dépendance aux fournisseurs de nuage extra-européens
├─ B. Fragilité masquée par l’efficacité
│   ├─ EVT-STA-B1  85 % (70–95)  Un hôpital français est de nouveau paralysé plusieurs semaines
│   ├─ EVT-STA-B2  30 % (15–45)  Les entreprises réinvestissent dans leur sécurité
│   ├─ EVT-STA-B3  45 % (30–60)  Les fuites de données battent un nouveau record
├─ C. Crise composée
│   ├─ EVT-STA-C1  15 % (5–30)  Une panne numérique prive plus d’un million de personnes d’un service essentiel
│   ├─ EVT-STA-C2  35 % (20–50)  La marge budgétaire continue de se réduire
```

Chaque événement se lit de gauche à droite : définition → probabilité → conséquences (qui, combien, quand, comment) → acteurs. Données : `donnees/arbre_stabilite.json` ; aperçu : `arbre_apercu.html`.

## 3. Tableau comparatif

| Événement | Échéance | Estimation Bascule | Confiance | Ampleur si l’événement se produit | Part attribuable à l’IA |
|---|---|---|---|---|---|
| **EVT-STA-A1** La loi sur la résilience est promulguée | avant le 31 mars 2027 | 75 % (55 à 90 %) | moyenne | non chiffrée | Sans objet |
| **EVT-STA-A2** Les attaques par rançongiciel reculent | année 2027 | 35 % (20 à 50 %) | faible | 10,2 établissements | Inconnue : les campagnes de masse entièrement pilotées par IA « ne sont pas attestées à ce stade » selon le dispositif public d’assistance |
| **EVT-STA-A3** L’État réduit sa dépendance aux fournisseurs de nuage extra-européens | année 2027 | 40 % (25 à 55 %) | faible | 1,11 % | Sans objet |
| **EVT-STA-B1** Un hôpital français est de nouveau paralysé plusieurs semaines | avant le 31 décembre 2027 | 85 % (70 à 95 %) | moyenne | 5,29 fois | Faible et inconnue |
| **EVT-STA-B2** Les entreprises réinvestissent dans leur sécurité | baromètre 2027 | 30 % (15 à 45 %) | faible | 27,2 % | Indirecte : arbitrage budgétaire en faveur de l’IA possible, non mesuré |
| **EVT-STA-B3** Les fuites de données battent un nouveau record | année 2027 | 45 % (30 à 60 %) | moyenne | 50,8 % | Inconnue |
| **EVT-STA-C1** Une panne numérique prive plus d’un million de personnes d’un service essentiel | avant le 31 décembre 2028 | 15 % (5 à 30 %) | faible | non chiffrée | Inconnue |
| **EVT-STA-C2** La marge budgétaire continue de se réduire | année 2027 | 35 % (20 à 50 %) | moyenne | 3,80 points de PIB | Aucune directe |

## 4. Ce qui est observé, ce qui ne l’est pas

| Déjà observé (données) | Pas observé à ce jour |
|---|---|
| Incidents stables, exfiltrations en hausse | Part des attaques due à l’IA |
| Hôpitaux attaqués, retour au papier pendant des semaines | Bilan 2025 de l’observatoire de la sécurité en santé |
| Loi sur la résilience non promulguée | Décrets d’application |
| Exercice national avec 1 300 entités | Ses résultats |
| Part des fournisseurs extra-européens en baisse dans un marché public | Dépendance des collectivités et des opérateurs |
| Budgets de sécurité en recul dans les entreprises | Part des organisations ayant un plan de continuité testé |

## 5. Les chemins, leurs décisions et leurs événements

### A. Adaptation résiliente

Les règles, les exercices et les solutions de repli progressent plus vite que les menaces ; les chocs sont absorbés. Chemins du socle : STA-1.

**Les décisions qui orientent ce chemin.** Décisions du Parlement et du Gouvernement (loi, moyens), et décisions de milliers d’organisations d’investir dans leur sécurité et leurs plans de secours.

- Arbitrages : Payer aujourd’hui une redondance, ou accepter un risque rare. Acheter européen, ou la solution dominante. Imposer des obligations, ou accompagner.
- Qui les prend, avec quelle marge : Parlement : projet de loi sur la résilience, non promulgué au 27 novembre 2026, en attente de commission mixte paritaire. Agence nationale de sécurité des systèmes d’information : exercices, près de 1 300 entités entraînées en 2025. Centrale d’achat public : la part des grands fournisseurs extra-européens dans les commandes de nuage est passée de 45 % à 25 %. Premier ministre et secrétariat général de la défense : stratégie nationale de résilience de juin 2025.
- Contraintes : Dette publique de 116 % du PIB. Environ 15 000 entités à faire entrer dans la régulation. Compétences rares.
- Personnes affectées qui ne sont pas représentées : Petites communes et petites entreprises sans service informatique. Usagers. Salariés des sous-traitants.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-STA-A1 — La loi sur la résilience est promulguée

**Événement.** La loi transposant les directives européennes sur la cybersécurité et la résilience des entités critiques est promulguée.
- Territoire : France · population : Environ 15 000 entités
- Échéance : avant le 31 mars 2027 · seuil : publication au Journal officiel
- Critère de constat : Journal officiel.
- Statut : en attente de commission mixte paritaire · chemins du socle : STA-1

**Situation de référence (données)** : non promulguée au 27 novembre 2026 ; texte modifié par l’Assemblée le 17 novembre [REF-STA-SENAT-RESILIENCE-ETAT].

**Estimation Bascule** (2026-11-27) : **75 %**, fourchette de jugement 55 à 90 %, confiance moyenne.

- Point de départ : Texte adopté par les deux chambres, reste l’accord final ; la transposition a plus de deux ans de retard sur l’échéance européenne. (Situation à la date de l’estimation ; la loi a été promulguée le 23 décembre 2026.)
- Ce qui pousse vers le haut : Dernière étape. Procédure européenne pour retard.
- Meilleurs arguments contraires : Texte déposé en 2024 : lenteur constante. Encombrement budgétaire de fin d’année. Échec possible de la commission mixte.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Hôpitaux, collectivités, entreprises essentielles.

**Quand.** Début 2027. **Comment.** Obligations de sécurité et de déclaration d’incidents.

**Conséquences.**
- Positive : Niveau minimal commun.
- Négative : Coût pour les petites structures.

**Qui peut infléchir.** Rapporteurs du projet de loi résilience (Sénat : Michel Canévet, Patrick Chaize, Hugues Saury) ; Premier ministre (Sébastien Lecornu) ; Directeur général de l'ANSSI (Vincent Strubel) ; Secrétariat général de la défense et de la sécurité nationale.

**Révision.** Ferait monter : Accord en commission mixte. Ferait baisser : Nouvelle lecture. À surveiller : Dossier législatif.

**Ce qui manque.** Décrets d’application.

Preuves du socle : E346, E2022.

#### EVT-STA-A2 — Les attaques par rançongiciel reculent

**Événement.** Le nombre de compromissions par rançongiciel portées à la connaissance de l’agence nationale descend à 110 ou moins.
- Territoire : France · population : Organisations
- Échéance : année 2027 · seuil : 110 cas
- Critère de constat : Panorama annuel de la cybermenace.
- Statut : 128 en 2025 · chemins du socle : STA-1

**Situation de référence (données)** : 128 cas en 2025, un peu moins que l’année précédente [REF-STA-ANSSI-RANS-2025] ; 8 % visent des établissements de santé [REF-STA-ANSSI-RANS-SANTE-2025] ; 11 % des collectivités [REF-STA-ANSSI-RANS-COLL-2025].

**Estimation Bascule** (2026-11-27) : **35 %**, fourchette de jugement 20 à 50 %, confiance faible.

- Point de départ : Légère baisse en 2025 ; l’agence ne voit que les cas qui lui sont signalés.
- Ce qui pousse vers le haut : Démantèlements de groupes criminels. Mesures de protection.
- Meilleurs arguments contraires : Les demandes d’assistance pour rançongiciel des professionnels sont bien plus nombreuses : près de 1 700. Outils d’attaque assistés par IA. Une nouvelle loi augmenterait les signalements.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-STA-CYBERMALV-2026] GIP Cybermalveillance.gouv.fr, France, 2026-03 → 2026 : Perspective 2026 : volumes importants d'hameçonnage, piratages de compte et usurpations « probablement mieux personnalisées » ; campagnes de masse entièrement pilotées par IA « pas attestées à ce stade » — **** qualitatif. Type : prévision ponctuelle.

**Part attribuable à l’IA.** Inconnue : les campagnes de masse entièrement pilotées par IA « ne sont pas attestées à ce stade » selon le dispositif public d’assistance.

**Qui.** Hôpitaux, collectivités, entreprises.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Établissements de santé victimes connus de l’agence en 2025 | 10,2 établissements | calcul Bascule | Part appliquée au total. |

**Quand.** Mesure annuelle. **Comment.** Chiffrement et vol de données contre rançon.

**Conséquences.**
- Positive : Moins d’interruptions de service.

**Qui peut infléchir.** Directeur général de l'ANSSI (Vincent Strubel) ; GIP ACYMA – Cybermalveillance.gouv.fr (Jérôme Notin) ; Commandant de la cyberdéfense ; Ministre de l’intérieur (Laurent Nuñez).

**Révision.** Ferait monter : Baisse confirmée en 2026. Ferait baisser : Nouvelle obligation de déclaration. À surveiller : Panorama annuel.

**Ce qui manque.** Attaques non signalées.

Preuves du socle : E2030.

#### EVT-STA-A3 — L’État réduit sa dépendance aux fournisseurs de nuage extra-européens

**Événement.** La part des grands fournisseurs extra-européens dans les commandes de nuage de la centrale d’achat public descend à 20 % ou moins.
- Territoire : France · population : Acheteurs publics
- Échéance : année 2027 · seuil : 20 % · conditions : Même périmètre que la commission d’enquête.
- Critère de constat : Centrale d’achat public, rapports parlementaires.
- Statut : 25 % en 2025 · chemins du socle : STA-1

**Situation de référence (données)** : 25 % en 2025, contre 45 % auparavant [REF-STA-UGAP-HYPER-2025] ; commandes : 84 millions d’euros [REF-STA-UGAP-CLOUD-2025] ; licences bureautiques de l’État : 61 millions d’euros, aux quatre cinquièmes chez un même éditeur [REF-STA-CC-BUR-LIC-2025].

**Estimation Bascule** (2026-11-27) : **40 %**, fourchette de jugement 25 à 55 %, confiance faible.

- Point de départ : Baisse nette mais sur un seul marché ; la bureautique reste concentrée.
- Ce qui pousse vers le haut : Doctrine de l’État. Pression parlementaire.
- Meilleurs arguments contraires : Chiffre non publié chaque année. Offres d’IA intégrées aux suites dominantes. Dépendance bureautique intacte.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Administrations, usagers.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Dépense de licences rapportée au budget numérique de l’État | 1,11 % | calcul Bascule | — |

**Quand.** 2026-2027. **Comment.** Marchés publics.

**Conséquences.**
- Positive : Moindre dépendance.
- Négative : Coûts de migration.

**Qui peut infléchir.** UGAP (Edward Jossa) ; Direction interministérielle du numérique ; Président et rapporteure de la commission d'enquête de l'AN sur les dépendances structurelles et vulnérabilités systémiques du numérique (Philippe Latombe) ; Cour des comptes (Amélie de Montchalin).

**Révision.** Ferait monter : Nouveau marché réservé. Ferait baisser : Achats d’IA auprès des mêmes fournisseurs. À surveiller : Rapports de la Cour des comptes et du Parlement.

**Ce qui manque.** Dépendance des opérateurs et des collectivités.

Preuves du socle : E348, E345.

### B. Fragilité masquée par l’efficacité

Chaque organisation réduit ses coûts, dépend des mêmes fournisseurs, supprime ses solutions de secours ; rien ne se voit tant que rien ne casse. Chemins du socle : STA-2.

**Les décisions qui orientent ce chemin.** Décisions prises séparément dans chaque organisation — supprimer une redondance, choisir un fournisseur unique, différer un investissement —, dont l’addition crée une fragilité que personne n’a décidée.

- Arbitrages : Budget de soin, ou budget informatique, dans un hôpital. Fournisseur unique moins cher, ou deux fournisseurs. Maintenir une procédure papier que l’on n’utilise jamais, ou la laisser se perdre.
- Qui les prend, avec quelle marge : Directeurs d’hôpitaux : 1,7 % du budget d’exploitation pour l’informatique, contre 9 % dans la banque. Entreprises : 42 % consacrent au moins 5 % de leur budget informatique à la sécurité, contre 48 % un an plus tôt. État : quatre cinquièmes des licences bureautiques chez un même éditeur. Assureurs : primes en baisse, sinistres en hausse de moitié.
- Contraintes : Pression budgétaire. Plus de la moitié des incidents viennent de tiers. Obsolescence de plus de 20 % des équipements hospitaliers.
- Personnes affectées qui ne sont pas représentées : Patients d’hôpitaux attaqués. Personnes sans solution de repli non numérique. Personnes dont les données ont fuité : jusqu’à vingt ans d’inscrits à l’opérateur public de l’emploi.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-STA-B1 — Un hôpital français est de nouveau paralysé plusieurs semaines

**Événement.** Une cyberattaque oblige un établissement de santé français à fonctionner en mode dégradé pendant au moins deux semaines.
- Territoire : France · population : Patients et soignants
- Échéance : avant le 31 décembre 2027 · seuil : deux semaines de fonctionnement dégradé · conditions : Constat par l’établissement, l’agence régionale ou la presse.
- Critère de constat : Communiqués officiels, presse.
- Statut : récurrent · chemins du socle : STA-2

**Situation de référence (données)** : 8 % des rançongiciels connus visent la santé, soit une dizaine d’établissements par an [REF-STA-ANSSI-RANS-SANTE-2025] ; 1,7 % du budget d’exploitation pour l’informatique [REF-STA-CC-HOP-BUDGETSI] ; jusqu’à 10 millions d’euros de gestion de crise [REF-STA-CC-HOP-COUT-MAX] ; programme public de 750 millions d’euros programmé sur 2023-2027 [REF-STA-CARE-BUDGET].

**Estimation Bascule** (2026-11-27) : **85 %**, fourchette de jugement 70 à 95 %, confiance moyenne.

- Point de départ : La Cour des comptes décrit un retour au papier pouvant durer des semaines, voire des mois ; une dizaine d’établissements sont touchés chaque année.
- Ce qui pousse vers le haut : Fréquence passée. Sous-investissement chronique, équipements obsolètes.
- Meilleurs arguments contraires : Programme de renforcement en cours. Toutes les attaques ne paralysent pas l’établissement.

**Part attribuable à l’IA.** Faible et inconnue.

**Qui.** Patients : soins reportés, urgences détournées.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Rapport entre l’effort informatique de la banque et celui de l’hôpital | 5,29 fois | calcul Bascule | 9 % dans la banque selon la Cour des comptes. |

**Quand.** 2026-2027. **Comment.** Rançongiciel, reconstruction du système.

**Conséquences.**
- Négative : Un établissement de 800 lits a mis 18 mois à reconstruire son système, avec plus de 20 % d’activité en moins.

**Qui peut infléchir.** Directeurs d'établissements de santé et médico-sociaux ; Ministre de la santé, des familles, de l'autonomie et des personnes handicapées (Stéphanie Rist) ; Directeur général de l'ANSSI (Vincent Strubel) ; Cour des comptes (Amélie de Montchalin) ; Patients d'hôpitaux et résidents d'établissements médico-sociaux attaqués.

**Révision.** Ferait monter : Attaque majeure début 2027. Ferait baisser : Année 2026 sans cas grave. À surveiller : Communiqués des établissements.

**Ce qui manque.** Bilan de l’observatoire de la sécurité en santé pour 2025.

Preuves du socle : E2030, E2032, E44.

#### EVT-STA-B2 — Les entreprises réinvestissent dans leur sécurité

**Événement.** La part des entreprises consacrant au moins 5 % de leur budget informatique à la cybersécurité remonte à 48 % ou plus.
- Territoire : France · population : Entreprises membres d’un club de responsables de la sécurité
- Échéance : baromètre 2027 · seuil : 48 %
- Critère de constat : Baromètre annuel du club.
- Statut : en recul · chemins du socle : STA-2

**Situation de référence (données)** : 42 % en 2025, contre 48 % en 2024 [REF-STA-CESIN-BUDGET-2025] ; sinistres indemnisés : 83 millions d’euros, en hausse de 53 % [REF-STA-LUCY-SIN-2025] ; taux de prime des grandes entreprises : −32 % [REF-STA-LUCY-TAUX-GE-2025].

**Estimation Bascule** (2026-11-27) : **30 %**, fourchette de jugement 15 à 45 %, confiance faible.

- Point de départ : Recul récent, dans un contexte de budgets contraints et d’assurance moins chère.
- Ce qui pousse vers le haut : Sinistres en hausse. Obligations nouvelles : la loi a été promulguée le 23 décembre 2026.
- Meilleurs arguments contraires : Budgets absorbés par l’IA. Assurance bon marché, qui réduit l’incitation. Échantillon de grandes entreprises, chiffre de seconde main.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si la loi sur la résilience est promulguée début 2027 | 35 % |  |
| Sinon | 20 % |  |

**Part attribuable à l’IA.** Indirecte : arbitrage budgétaire en faveur de l’IA possible, non mesuré.

**Qui.** Entreprises, clients, salariés.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Sinistres indemnisés rapportés aux primes | 27,2 % | calcul Bascule | Panel de courtiers. |

**Quand.** 2027. **Comment.** Arbitrages budgétaires.

**Conséquences.**
- Positive : Moins d’incidents.

**Qui peut infléchir.** CESIN ; AMRAE ; Lloyd's et marché de l'assurance et de la réassurance cyber : exclusions de garantie ; Organisations publiques et privées qui choisissent un fournisseur unique, suppriment une redondance ou renoncent à un plan de secours.

**Révision.** Ferait monter : Promulgation. Ferait baisser : Récession. À surveiller : Baromètre annuel.

**Ce qui manque.** Part des organisations ayant un plan de continuité testé.

Preuves du socle : E2022.

#### EVT-STA-B3 — Les fuites de données battent un nouveau record

**Événement.** Plus de 7 500 violations de données personnelles sont notifiées à l’autorité de protection des données sur une année.
- Territoire : France · population : Personnes dont les données sont détenues
- Échéance : année 2027 · seuil : 7 500 notifications
- Critère de constat : Rapport annuel de l’autorité.
- Statut : record en 2025 · chemins du socle : STA-2

**Situation de référence (données)** : 6 167 notifications en 2025 [REF-STA-CNIL-VIOL-2025] ; exfiltrations traitées par l’agence nationale : 196, contre 130 en 2024 [REF-STA-ANSSI-EXFIL-2025].

**Estimation Bascule** (2026-11-27) : **45 %**, fourchette de jugement 30 à 60 %, confiance moyenne.

- Point de départ : Il faudrait +22 % en deux ans ; les exfiltrations suivies par l’agence ont augmenté de moitié en un an.
- Ce qui pousse vers le haut : Tendance. Bases de données massives : une intrusion a exposé vingt ans d’inscrits.
- Meilleurs arguments contraires : Une notification compte un incident, non le nombre de personnes. Sanctions dissuasives.

**Part attribuable à l’IA.** Inconnue.

**Qui.** Assurés, allocataires, clients.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Hausse des exfiltrations traitées par l’agence | 50,8 % | calcul Bascule | — |

**Quand.** Mesure annuelle. **Comment.** Comptes aux droits trop larges, prestataires.

**Conséquences.**
- Négative : Fraudes par usurpation.

**Qui peut infléchir.** Présidente de la CNIL (Marie-Laure Denis) ; Directeur général de France Travail (Thibaut Guilluy) ; Allocataires et usagers d'une base nationale compromise ou d'un service en panne.

**Révision.** Ferait monter : Plus de 6 800 en 2026. Ferait baisser : Recul en 2026. À surveiller : Rapport annuel.

**Ce qui manque.** Nombre de personnes touchées.

Preuves du socle : E2022.

### C. Crise composée

Une panne ou une attaque majeure survient en même temps qu’une tension financière ou sociale, avec des marges budgétaires réduites. Chemins du socle : STA-3.

**Les décisions qui orientent ce chemin.** Aucun décideur ne choisit une crise composée ; mais sa gravité dépend de décisions prises avant — marges budgétaires, plans de continuité, concentration des fournisseurs — et de la conduite de crise.

- Arbitrages : Réduire le déficit, ou garder des dépenses de préparation. Désigner et contraindre les fournisseurs critiques, ou s’en remettre à eux. En crise : rétablir vite, ou rétablir sûrement.
- Qui les prend, avec quelle marge : Premier ministre, ministre de l’intérieur, préfets : conduite de crise. Comité européen du risque systémique : alerte de juin 2026 sur les modèles d’IA de pointe et les cyberincidents. Fournisseurs de nuage et de sécurité : une mise à jour défectueuse a touché des millions d’appareils en 2024. Haut Conseil de stabilité financière.
- Contraintes : Déficit de 5,1 % du PIB en 2025, contre un choc de 8,9 % absorbé en 2020 avec une dette plus faible. Confiance dans le gouvernement : 17 %. Dépendance à des fournisseurs hors d’Europe.
- Personnes affectées qui ne sont pas représentées : Personnes dépendant d’un service en panne : appels d’urgence, allocations, soins. Générations futures, qui paieront la dette. Habitants des petites communes.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-STA-C1 — Une panne numérique prive plus d’un million de personnes d’un service essentiel

**Événement.** Une panne ou une cyberattaque interrompt pendant au moins 24 heures, pour plus d’un million de personnes en France, un service essentiel (paiements, télécommunications, soins, prestations, énergie).
- Territoire : France · population : Usagers
- Échéance : avant le 31 décembre 2028 · seuil : 24 heures et un million de personnes · conditions : Constat par une autorité ou un rapport officiel.
- Critère de constat : Rapport d’autorité, retour d’expérience public.
- Statut : précédents partiels · chemins du socle : STA-3

**Situation de référence (données)** : panne de 2021 : près de 11 800 appels d’urgence non aboutis en quelques heures [REF-STA-URG2021-APPELS] ; mise à jour défectueuse de 2024 : moins de 1 % des appareils, effets mondiaux [REF-STA-CROWDSTRIKE-PART] ; panne ibérique de 2025 : effet marginal en France [REF-STA-ENTSOE-FR-MW].

**Estimation Bascule** (2026-11-27) : **15 %**, fourchette de jugement 5 à 30 %, confiance faible.

- Point de départ : Les pannes récentes ont duré des heures, non des jours. Un assureur donne 3,3 % sur cinq ans à une cyberattaque systémique « majeure » sur les paiements — scénario plus grave et mondial, source intéressée.
- Ce qui pousse vers le haut : Dépendances communes croissantes. Alerte européenne de juin 2026 sur les capacités offensives des modèles de pointe.
- Meilleurs arguments contraires : La France a été épargnée par la panne ibérique. Rétablissements en heures dans tous les précédents relevés. Dispositif éprouvé lors des Jeux de 2024.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-STA-LLOYDS-MAJOR] Lloyd's et Cambridge Centre for Risk Studies (modélisation), Monde (107 pays), 2023-10 → 5 ans : Cyberattaque systémique sur un grand système de paiement financier — niveau de sévérité « majeur » (perte économique mondiale ≈ 2 200 Md$ sur 5 ans) — **3.32** % de probabilité sur 5 ans. Type : projection de modèle. Note sur la source : Oui : marché d'assurance et de réassurance, intéressé à la mesure des pertes non assurées (« protection gap »).
- [PUB-STA-LLOYDS-EXTREME] idem, Monde, 2023-10 → 5 ans : idem — niveau « extrême » (perte jusqu'à 16 000 Md$ sur 5 ans) — **0.12** % de probabilité sur 5 ans. Type : projection de modèle. Note sur la source : Oui (assureur).
- [PUB-STA-ESRB-2026] Conseil général du CERS (banques centrales et superviseurs de l'UE), UE, 2026-06-25 → « prochaines années » (période de transition) : Les modèles d'IA de pointe accroissent « la probabilité et la gravité des cyberincidents ayant une incidence systémique » pour le système financier de l'UE (alerte, sans chiffre) — **** qualitatif (aucune probabilité chiffrée). Type : intention déclarée.
- [PUB-STA-WEF-INFRA-2A] plus de 1 300 dirigeants et experts (Global Risks Perception Survey 2025-2026), Monde, 2025 (publié janv. 2026) → 2028 : Rang de « Disruptions to critical infrastructure » à 2 ans — **22** rang sur 33. Type : médiane d'un panel.

**Part attribuable à l’IA.** Inconnue.

**Qui.** Les personnes sans solution de repli d’abord.

**Quand.** Incertain. **Comment.** Défaillance d’un fournisseur commun, attaque.

**Conséquences.**
- Négative : Paiements, soins, secours perturbés.

**Qui peut infléchir.** Premier ministre (Sébastien Lecornu) ; Ministre de l’intérieur (Laurent Nuñez) ; Secrétariat général de la défense et de la sécurité nationale ; Opérateurs de communications électroniques ; Amazon Web Services ; Comité européen du risque systémique ; Personnes sans solution de repli non numérique.

**Révision.** Ferait monter : Panne de plus de 12 heures d’un grand fournisseur. Ferait baisser : Exercices publiés et concluants. À surveiller : Retours d’expérience officiels.

**Ce qui manque.** Résultats des exercices nationaux, non publiés.

Preuves du socle : E349, E351, E357, E363.

#### EVT-STA-C2 — La marge budgétaire continue de se réduire

**Événement.** Le déficit public atteint 5,5 % du PIB ou plus.
- Territoire : France · population : Finances publiques
- Échéance : année 2027 · seuil : 5,5 % du PIB
- Critère de constat : Insee et Eurostat, notification du printemps 2028.
- Statut : déficit de 5,4 % annoncé pour 2026 · chemins du socle : STA-3

**Situation de référence (données)** : 5,1 % en 2025 [REF-STA-DEFICIT-FR-2025] ; 5,4 % prévus pour 2026, objectif de 5 % pour 2027 [REF-V-STA-DEFICIT-2026] ; dette : 115,7 % du PIB, contre 98,2 % avant le choc de 2020 [REF-STA-DETTE-FR-2025].

**Estimation Bascule** (2026-11-27) : **35 %**, fourchette de jugement 20 à 50 %, confiance moyenne.

- Point de départ : L’objectif de 2026 a été manqué de 0,4 point ; année électorale en 2027.
- Ce qui pousse vers le haut : Dérapage de 2026. Budget 2027 non adopté à ce jour.
- Meilleurs arguments contraires : Objectif officiel de 5 %. Surveillance européenne et des marchés.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si une correction boursière forte survient | 50 % |  |
| Sinon | 30 % |  |

**Part attribuable à l’IA.** Aucune directe.

**Qui.** Tous, par la capacité d’absorber un choc.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Écart entre le choc absorbé en 2020 et le déficit de départ actuel | 3,80 points de PIB | calcul Bascule | Un choc de même ampleur partirait d’un déficit déjà à 5 %. |
| Dette supplémentaire depuis 2019 | 17,5 points de PIB | calcul Bascule | — |

**Quand.** 2027. **Comment.** Recettes, dépenses, charge de la dette.

**Conséquences.**
- Négative : Moins de moyens en cas de crise.

**Qui peut infléchir.** Premier ministre (Sébastien Lecornu) ; Haut Conseil de stabilité financière (Roland Lescure) ; Cour des comptes (Amélie de Montchalin).

**Révision.** Ferait monter : Budget adopté sans mesures d’économie. Ferait baisser : Recettes meilleures que prévu. À surveiller : Comptes trimestriels.

Preuves du socle : E359, E356.

## 6. Conséquences par groupe

Aucune note globale : un même chemin améliore la situation d’un groupe et dégrade celle d’un autre.

| Groupe | Si l’adaptation réussit (A) | Si la fragilité s’accumule (B) | Si une crise composée survient (C) |
|---|---|---|---|
| Patients | Soins maintenus | Reports, urgences détournées | Soins désorganisés |
| Allocataires et usagers | Services continus, données protégées | Fuites de données, fraudes | Prestations retardées |
| Personnes sans solution de repli | Guichets maintenus | Dépendance totale au numérique | Premières touchées |
| Petites communes et entreprises | Accompagnées | Sans moyens, sans assurance | Arrêt d’activité |
| Soignants et agents | Outils fiables | Travail en mode dégradé | Surcharge |
| Finances publiques | Dépense de prévention | Coûts de réparation | Peu de marge |

## 7. Acteurs : qui peut infléchir quoi

Titulaires vérifiés le 27/11/2026 sur une source officielle ou institutionnelle. La capacité d’agir n’est ni un soutien à un chemin, ni une responsabilité juridique. Détail, sources et actes dans `donnees/acteurs.csv`.

| Rôle | Titulaire | Levier réel et contraintes | Acte ou décision documenté | Chemins |
|---|---|---|---|---|
| Premier ministre | Sébastien Lecornu | Stratégie de résilience, conduite de crise, arbitrages budgétaires. | Stratégie nationale de résilience entérinée le 23 juin 2025, dont la continuité des appels d’urgence est la première action. | A, C |
| Secrétariat général de la défense et de la sécurité nationale | non vérifié | Planification de crise, secteurs d’importance vitale. | Titulaire en fonction depuis le 26 mars 2025. | A, C |
| Directeur général de l'ANSSI | Vincent Strubel | Prévention, assistance, exercices. | Exercice de 2025 avec près de 1 300 entités ; résultats non publiés. | A, B |
| Rapporteurs du projet de loi résilience | Sénat : Michel Canévet, Patrick Chaize, Hugues Saury | Rapportent le projet de loi sur la résilience. | Texte modifié par l’Assemblée le 17 novembre 2026, en attente de commission mixte paritaire. | A |
| Cour des comptes | Amélie de Montchalin | Contrôle et recommandations. | Rapport de janvier 2025 sur la sécurité informatique des hôpitaux ; rapport d’octobre 2026 sur les dépendances de l’État. | A, B |
| Présidente de la CNIL | Marie-Laure Denis | Sanctions en cas de défaut de sécurité. | Amende de 5 millions d’euros à l’opérateur public de l’emploi, 22 janvier 2026. | B |
| Directeur général de France Travail | Thibaut Guilluy | Sécurité des données de dizaines de millions d’inscrits. | Habilitations « définies de manière trop large » selon l’autorité. | B |
| Directeurs d'établissements de santé et médico-sociaux | non vérifié | Arbitrent entre soin et informatique. | 1,7 % du budget d’exploitation pour l’informatique. | B |
| UGAP | Edward Jossa | Oriente les achats publics de nuage. | Part des grands fournisseurs extra-européens : 25 % en 2025. | A |
| Comité européen du risque systémique | non vérifié | Alertes sur le risque systémique. | Alerte du 25 juin 2026 : les modèles de pointe augmentent « la probabilité et la gravité » des cyberincidents systémiques. | C |
| Amazon Web Services | non vérifié | Fiabilité d’une infrastructure dont dépendent des milliers d’organisations. | Panne d’octobre 2025 due à un automatisme interne. | B, C |
| Organisations publiques et privées qui choisissent un fournisseur unique, suppriment une redondance ou renoncent à un plan de secours | non vérifié | Chaque organisation, pour elle-même. | Redondances supprimées, fournisseur unique, plan de secours abandonné. | B |
| Personnes sans solution de repli non numérique | non vérifié | Aucun levier direct. | Personnes sans solution de repli non numérique. | B, C |

Non vérifiés sur source officielle, donc non nommés : ministre de l’intérieur et préfets, commandement de la cyberdéfense, agence européenne de cybersécurité, opérateurs de télécommunications et d’énergie, assureurs, associations de responsables de la sécurité, associations de sécurité civile.

## 8. Les choix qui déplacent le plus les probabilités

| Choix | Événement | Sans ce choix | Avec ce choix | Qui décide |
|---|---|---|---|---|
| Promulgation de la loi sur la résilience début 2027 | EVT-STA-B2 Les entreprises réinvestissent dans leur sécurité | 20 % | 35 % | Parlement et Gouvernement |
| Si une correction boursière forte survient (ce n’est pas un choix) | EVT-STA-C2 La marge budgétaire continue de se réduire | 30 % | 50 % | Personne ; voir le dossier finance |

Estimations Bascule de confiance faible. La loi agit sur les obligations, non sur les budgets : son effet dépend des moyens donnés aux hôpitaux et aux collectivités. Le second écart relie ce dossier au dossier finance : une correction réduirait la marge au moment où elle serait nécessaire. Ces deux probabilités ne doivent pas être multipliées.

## 9. Ce que d’autres ont estimé

| Code | Qui | Événement de l’auteur | Territoire | Échéance | Valeur | Type |
|---|---|---|---|---|---|---|
| PUB-STA-LLOYDS-MAJOR | Lloyd's et Cambridge Centre for Risk Studies (modélisation) | Cyberattaque systémique sur un grand système de paiement financier — niveau de sévérité « majeur » (perte économique mondiale ≈ 2 200 Md$ sur 5 ans) | Monde (107 pays) | 5 ans | 3.32 % de probabilité sur 5 an | projection de modèle |
| PUB-STA-LLOYDS-EXTREME | idem | idem — niveau « extrême » (perte jusqu'à 16 000 Md$ sur 5 ans) | Monde | 5 ans | 0.12 % de probabilité sur 5 an | projection de modèle |
| PUB-STA-ESRB-2026 | Conseil général du CERS (banques centrales et superviseurs de l'UE) | Les modèles d'IA de pointe accroissent « la probabilité et la gravité des cyberincidents ayant une incidence systémique » pour le système financier de | UE | « prochaines années » (période |  qualitatif (aucune probab | intention déclarée |
| PUB-STA-WEF-CYBER-2A | plus de 1 300 dirigeants et experts (Global Risks Perception Survey 20 | Rang de « Cyber insecurity » parmi les risques mondiaux les plus graves à 2 ans | Monde | 2028 | 6 rang sur 33 | médiane d'un panel |
| PUB-STA-WEF-IA-2A | plus de 1 300 dirigeants et experts (Global Risks Perception Survey 20 | Rang de « Adverse outcomes of AI technologies » à 2 ans | Monde | 2028 | 30 rang sur 33 | médiane d'un panel |
| PUB-STA-WEF-IA-10A | plus de 1 300 dirigeants et experts (Global Risks Perception Survey 20 | Rang de « Adverse outcomes of AI technologies » à 10 ans | Monde | 2036 | 5 rang sur 33 | médiane d'un panel |
| PUB-STA-FMI-PERTE-DECENNALE | FMI (Global Financial Stability Report 2024), repris par le HCSF | Perte qu'un incident cyber peut causer à une institution financière « une fois tous les dix ans » | Monde | occurrence décennale | 2.2 milliards de dollars | projection de modèle |
| PUB-STA-CYBERMALV-2026 | GIP Cybermalveillance.gouv.fr | Perspective 2026 : volumes importants d'hameçonnage, piratages de compte et usurpations « probablement mieux personnalisées » ; campagnes de masse ent | France | 2026 |  qualitatif | prévision ponctuelle |

Les seules probabilités chiffrées viennent d’un assureur (scénario de 2023, lu par son communiqué). Les classements du forum économique sont des perceptions de dirigeants et d’experts, non des probabilités.

## 10. Limites

- **Estimations non calibrées, d’un seul estimateur**, qui est un modèle d’IA développé par une entreprise du secteur. Aucun expert, acteur ni lecteur ne les a relues. Le registre `donnees/estimations_registre.csv` permettra de les confronter aux résultats.
- **Incident, panne, crise, effondrement** : quatre niveaux distincts ; ce dossier ne traite pas d’effondrement.
- **Fréquence, gravité, part due à l’IA** : la troisième n’est mesurée par aucune source.
- **Les chiffres de l’agence nationale** ne comptent que ce qui lui est signalé ; une nouvelle obligation de déclaration ferait monter les chiffres sans que les attaques augmentent.
- **Sources intéressées** : assureur, association de gestionnaires de risques, laboratoires d’IA décrivant les usages malveillants de leurs propres modèles.
- **Non trouvés** : part des organisations ayant un plan de continuité testé, résultats des exercices, fraudes par hypertrucage chiffrées, bilan 2025 de la sécurité en santé.
- **Contrôle partiel** : le chiffre de la puissance non desservie en France lors de la panne ibérique n’a pas été relu par la session principale ; il n’entre dans aucun calcul.
- Contrôles de la session principale : panorama de la cybermenace, communiqué de l’assureur, alerte européenne, rapport sur la panne des numéros d’urgence, sanction de l’autorité des données, rapport de la Cour des comptes sur les hôpitaux, baromètre de l’assurance relus dans les pièces.
- **Simulations** : les calculs marqués « hypothèse » donnent des ordres de grandeur conditionnels. Aucun n’est une prévision.
