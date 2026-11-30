# Impacts de l’IA sur une population vieillissante, entre générations et entre territoires — dossier chiffré

Bascule IA, V11, 27/11/2026. Territoire : France. Horizon : fin 2029, avec des repères à 2050. Rien n’est intégré au dépôt ni publié ; personne n’a été contacté.

**Statut des chiffres.** Trois sortes de nombres, toujours étiquetés : des **données observées** (statistique publique, avec sa source), des **probabilités publiées** par d’autres (avec leur auteur et leur événement), et des **estimations Bascule** : jugements de l’observatoire, datés, argumentés, révisables. Une estimation Bascule n’est ni un fait, ni une probabilité publiée ; sa fourchette est une fourchette de jugement, pas un intervalle statistique ; elle n’est pas calibrée et vient d’un seul estimateur (`02-METHODE-D-ESTIMATION.md`). Un calcul d’impact qui dépend d’un paramètre hypothétique est une simulation, pas une prévision.

## 1. En bref

- **Le vieillissement est certain et chiffré** : 22,2 % de 65 ans ou plus en 2026, 26,5 % projetés en 2040 ; 2,8 millions de personnes en perte d’autonomie vers 2050 ; 156 000 à 202 000 emplois de soin supplémentaires nécessaires — projections faites sans aucune hypothèse sur l’IA.
- **L’IA n’apporte pas, à ce jour, de réponse démontrée à ce besoin** : deux essais britanniques de téléassistance sans effet mesuré, aucune évaluation française retrouvée. Estimation Bascule : 30 % (15 à 45 %) qu’une évaluation chiffrée soit publiée d’ici fin 2028.
- **Les plus âgés utilisent très peu ces outils** : 6,6 % des 65-74 ans, 3,3 % des 75-89 ans, contre 37,5 % des 16-74 ans. 54 % des 75 ans ou plus sont en situation d’illectronisme.
- **Le rattrapage est un effet de génération** : à génération constante, la part d’internautes ne bouge pas. Ceux qui sont aujourd’hui exclus le resteront, sauf accompagnement.
- **Or l’accompagnement humain recule par décision budgétaire** : crédits divisés par trois en un an ; 60 % (40 à 75 %) que le nombre de conseillers tombe à 1 000 ou moins fin 2027.
- **Les institutions sont en retard sur leurs propres échéances** : la loi de programmation exigée avant fin 2024 n’est pas déposée (15 % (5 à 30 %) d’ici fin 2028) ; 17 mesures d’application sur 30 pour la loi de 2024.
- **Les emplois du soin ne sont pas remplacés par l’IA à cette échéance** : 62 % des recrutements d’aides à domicile sont difficiles, un tiers des salariées ont 55 ans ou plus.
- **Ne pas décider est une décision** : reporter une loi, ne pas publier un décret, ne pas reconduire un crédit — chacun de ces choix a des auteurs identifiables, et reporte la charge sur les familles.

## 2. L’arbre

```
IMPACTS DE L’IA SUR UNE POPULATION VIEILLISSANTE, ENTRE GÉNÉRATIONS ET ENTRE TERRITOIRES (France, horizon fin 2029, avec des repères à 2050)
├─ A. L’IA accompagne le vieillissement
│   ├─ EVT-POP-A1  40 % (25–55)  Les 65-74 ans adoptent les assistants d’IA
│   ├─ EVT-POP-A2  30 % (15–45)  Un outil d’IA pour l’autonomie est évalué en France
│   ├─ EVT-POP-A3  50 % (35–65)  L’illectronisme des plus âgés recule encore
├─ B. Fracture entre générations et territoires
│   ├─ EVT-POP-B1  60 % (40–75)  L’accompagnement humain au numérique s’effondre
│   ├─ EVT-POP-B2  65 % (45–80)  L’écart d’usage entre villes et campagnes persiste
├─ C. Des institutions en retard sur la démographie
│   ├─ EVT-POP-C1  15 % (5–30)  La loi de programmation pour le grand âge est déposée
│   ├─ EVT-POP-C2  60 % (45–75)  Les recrutements d’aides à domicile restent très difficiles
│   ├─ EVT-POP-C3  30 % (15–50)  La loi de 2024 sur le vieillissement est enfin appliquée
```

Chaque événement se lit de gauche à droite : définition → probabilité → conséquences (qui, combien, quand, comment) → acteurs. Données : `donnees/arbre_population.json` ; aperçu : `arbre_apercu.html`.

## 3. Tableau comparatif

| Événement | Échéance | Estimation Bascule | Confiance | Ampleur si l’événement se produit | Part attribuable à l’IA |
|---|---|---|---|---|---|
| **EVT-POP-A1** Les 65-74 ans adoptent les assistants d’IA | enquête 2027 | 40 % (25 à 55 %) | moyenne | 7 670 000 personnes | Par construction |
| **EVT-POP-A2** Un outil d’IA pour l’autonomie est évalué en France | avant le 31 décembre 2028 | 30 % (15 à 45 %) | faible | 0,04 % | Par construction |
| **EVT-POP-A3** L’illectronisme des plus âgés recule encore | enquête 2027 | 50 % (35 à 65 %) | moyenne | 4 140 000 personnes | Sans objet |
| **EVT-POP-B1** L’accompagnement humain au numérique s’effondre | fin 2027 | 60 % (40 à 75 %) | moyenne | 1,06 euros | Sans objet : décision budgétaire |
| **EVT-POP-B2** L’écart d’usage entre villes et campagnes persiste | enquête 2027 | 65 % (45 à 80 %) | moyenne | 18,1 points | Tient en partie à l’âge et au diplôme |
| **EVT-POP-C1** La loi de programmation pour le grand âge est déposée | avant le 31 décembre 2028 | 15 % (5 à 30 %) | moyenne | 769 000 personnes | Sans objet |
| **EVT-POP-C2** Les recrutements d’aides à domicile restent très difficiles | enquête 2028 | 60 % (45 à 75 %) | moyenne | 43 300 projets | Aucune : l’IA ne remplace pas ces emplois à cette échéance ; un organisme international écrit qu’elle n’est « en aucun cas » un remède au manque de bras |
| **EVT-POP-C3** La loi de 2024 sur le vieillissement est enfin appliquée | bilan au 31 janvier 2028 | 30 % (15 à 50 %) | faible | 10 mesures | Sans objet |

## 4. Ce qui est observé, ce qui ne l’est pas

| Déjà observé (données) | Pas observé à ce jour |
|---|---|
| Usage de l’IA générative très faible après 65 ans | Utilisateurs de dispositifs d’IA pour l’autonomie |
| Extension locale d’une détection de chutes par IA | Résultats chiffrés de cette expérimentation |
| Crédits des conseillers numériques divisés par trois | Effet mesuré des conseillers et des maisons de services |
| Places en établissement en légère baisse | Postes vacants récents en établissement |
| Loi de 2024 appliquée à 57 % | Projet de loi de programmation |
| Association entre robots et qualité des soins au Japon | Effet causal, et transposition en France |

## 5. Les chemins, leurs décisions et leurs événements

### A. L’IA accompagne le vieillissement

Les outils aident les personnes âgées à rester autonomes et soulagent les professionnels, sans remplacer la présence humaine. Chemins du socle : POP-1.

**Les décisions qui orientent ce chemin.** Décisions des départements, des établissements et des familles, un par un ; décisions nationales de financement et d’évaluation.

- Arbitrages : Équiper une chambre d’un détecteur de chutes, ou financer une présence de nuit. Évaluer avant de généraliser, ou généraliser sur des résultats « encourageants ». Financer des outils, ou des postes.
- Qui les prend, avec quelle marge : Départements : l’un d’eux a étendu une détection de chutes par IA de 2 chambres à 10 établissements et 250 résidents, sans résultats chiffrés publiés. Caisse nationale de solidarité pour l’autonomie : feuille de route sur l’IA visant l’efficacité « tout en préservant les emplois ». Directions d’établissements et familles : choix d’équipement. Autorité de santé : évaluation des dispositifs, non trouvée pour ces outils.
- Contraintes : 156 000 à 202 000 emplois supplémentaires nécessaires d’ici 2050 selon le service statistique du ministère, sans hypothèse sur l’IA. 62 % des recrutements d’aides à domicile jugés difficiles. Efficacité non démontrée : deux essais britanniques de téléassistance sans effet mesuré.
- Personnes affectées qui ne sont pas représentées : Personnes âgées dépendantes, rarement consultées sur leur équipement. Aides à domicile et aides-soignantes. Proches aidants.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-POP-A1 — Les 65-74 ans adoptent les assistants d’IA

**Événement.** La part des 65-74 ans ayant utilisé une IA générative atteint 15 %.
- Territoire : France · population : Personnes de 65 à 74 ans
- Échéance : enquête 2027 · seuil : 15 % · conditions : Usage dans les trois derniers mois.
- Critère de constat : Eurostat, enquête sur le numérique auprès des ménages.
- Statut : usage rare · chemins du socle : POP-1

**Situation de référence (données)** : 6,6 % en 2025 [REF-POP-IAG-6574-2025] ; 37,5 % pour les 16-74 ans [REF-POP-IAG-1674-2025] ; 3,3 % pour les 75-89 ans [REF-POP-IAG-7589-2025].

**Estimation Bascule** (2026-11-27) : **40 %**, fourchette de jugement 25 à 55 %, confiance moyenne.

- Point de départ : Il faudrait plus qu’un doublement en deux ans ; l’usage général a progressé très vite.
- Ce qui pousse vers le haut : Une autre enquête trouve déjà 15 % chez les 70 ans ou plus, avec une question plus large. Assistants intégrés aux téléphones et aux moteurs de recherche.
- Meilleurs arguments contraires : Écart entre enquêtes : la mesure dépend de la question. Chez les 55-74 ans peu diplômés, 5 % seulement.

**Part attribuable à l’IA.** Par construction.

**Qui.** Environ 7,7 millions de personnes de 65 à 74 ans.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Personnes de 65 à 74 ans | 7 670 000 personnes | calcul Bascule | Différence entre les 65 ans ou plus et les 75 ans ou plus. |
| Utilisateurs supplémentaires si le seuil est atteint | 644 000 personnes | calcul Bascule | Écart au seuil. |

**Quand.** 2026-2027. **Comment.** Usage par le téléphone et la recherche en ligne.

**Conséquences.**
- Positive : Accès à l’information, aide aux démarches.
- Négative : Exposition aux erreurs et aux arnaques.

**Qui peut infléchir.** Ministre chargée de l'IA et du numérique (Anne Le Hénanff) ; Directeur général de l'Agence nationale de la cohésion des territoires (Henri Prévost) ; Associations de personnes âgées, d'aidants et de malades ; Personnes affectées sans siège : personnes âgées isolées et personnes ne maîtrisant pas le numérique.

**Révision.** Ferait monter : Chiffre 2026 au-dessus de 10 %. Ferait baisser : Chiffre 2026 sous 8 %. À surveiller : Eurostat, chaque hiver.

**Ce qui manque.** Chiffres 2026.

Preuves du socle : E1607, E1617.

#### EVT-POP-A2 — Un outil d’IA pour l’autonomie est évalué en France

**Événement.** Une évaluation française avec résultats chiffrés d’un dispositif d’IA d’aide à l’autonomie (détection de chutes, téléassistance) est publiée par un organisme public.
- Territoire : France · population : Résidents d’établissements ou personnes aidées à domicile
- Échéance : avant le 31 décembre 2028 · seuil : une évaluation chiffrée publiée · conditions : Avec groupe de comparaison ou mesure avant-après.
- Critère de constat : Publication d’un département, de la caisse nationale ou de l’autorité de santé.
- Statut : non observé · chemins du socle : POP-1

**Situation de référence (données)** : extension à 10 établissements et 250 résidents décidée sur des résultats dits encourageants, sans chiffres [REF-V-POP-CD06] ; environ 650 000 abonnés à la téléassistance selon l’organisation professionnelle [REF-POP-TELEASS-ABONNES].

**Estimation Bascule** (2026-11-27) : **30 %**, fourchette de jugement 15 à 45 %, confiance faible.

- Point de départ : Aucune évaluation française retrouvée ; l’administration écrivait en 2023 que les analyses existantes ne permettent pas d’établir l’efficacité contre les chutes.
- Ce qui pousse vers le haut : Expérimentation étendue, donc matière à évaluer. Feuille de route de la caisse nationale prévoyant de tester avant de déployer.
- Meilleurs arguments contraires : Aucune mise en œuvre documentée de cette feuille de route. Deux essais britanniques de téléassistance n’ont pas trouvé d’effet. Les décisions d’extension se prennent sans attendre de preuve.

**Part attribuable à l’IA.** Par construction.

**Qui.** Résidents et soignants.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Résidents concernés par l’extension rapportés aux places en établissement | 0,04 % | calcul Bascule | Places de 2021. |

**Quand.** 2027-2028. **Comment.** Capteurs en chambre avec supervision humaine.

**Conséquences.**
- Positive : Au Japon, l’usage de robots en établissement est associé à moins de contentions et d’escarres et à plus d’emplois de soignants (association, non causalité).
- Négative : Surveillance permanente ; présence humaine réduite si l’outil sert à économiser des postes.

**Qui peut infléchir.** Conseils départementaux ; Directeur (Maëlig Le Bayon) ; Haute Autorité de santé ; Directions d'Ehpad et de services, familles et aidants ; Filière silver économie, opérateurs de téléassistance et fabricants.

**Révision.** Ferait monter : Protocole d’évaluation publié. Ferait baisser : Généralisation sans évaluation. À surveiller : Délibérations départementales. Publications de la caisse nationale.

**Ce qui manque.** Nombre d’utilisateurs de dispositifs à IA.

Preuves du socle : E34, E6879.

#### EVT-POP-A3 — L’illectronisme des plus âgés recule encore

**Événement.** La part des 75 ans ou plus en situation d’illectronisme descend à 50 % ou moins.
- Territoire : France · population : Personnes de 75 ans ou plus
- Échéance : enquête 2027 · seuil : 50 %
- Critère de constat : Insee, enquête sur le numérique auprès des ménages.
- Statut : en baisse par effet de génération · chemins du socle : POP-1

**Situation de référence (données)** : 54 % en 2025 [REF-POP-ILLEC-75P-2025] ; 62 % en 2021 [REF-POP-ILLEC-75P-2021].

**Estimation Bascule** (2026-11-27) : **50 %**, fourchette de jugement 35 à 65 %, confiance moyenne.

- Point de départ : Baisse de deux points par an ; prolongée, elle donne 50 % en 2027, exactement le seuil.
- Ce qui pousse vers le haut : Arrivée de générations déjà connectées.
- Meilleurs arguments contraires : À génération constante, la part d’internautes ne change pas. Recul de l’accompagnement humain. Une enquête associative relève au contraire une hausse des personnes âgées sans internet.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Environ 4 millions de personnes de 75 ans ou plus en situation d’illectronisme.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Personnes de 75 ans ou plus en situation d’illectronisme en 2025 | 4 140 000 personnes | calcul Bascule | HYPOTHÈSE : taux mesuré en logement ordinaire appliqué à toute la population de 75 ans ou plus. |

**Quand.** 2027. **Comment.** Renouvellement des générations.

**Conséquences.**
- Positive : Accès aux services.

**Qui peut infléchir.** Directeur général de l'Agence nationale de la cohésion des territoires (Henri Prévost) ; Ministre de l'aménagement du territoire et de la décentralisation (Françoise Gatel) ; Communes, intercommunalités et centres communaux d'action sociale ; Défenseur des droits (François-Noël Buffet).

**Révision.** Ferait monter : Publication intermédiaire sous 52 %. Ferait baisser : Changement de questionnaire. À surveiller : Publications de l’Insee.

Preuves du socle : E1608.

### B. Fracture entre générations et territoires

Les services passent par des outils que les plus âgés et les habitants des zones rurales utilisent beaucoup moins ; l’aide humaine recule. Chemins du socle : POP-2.

**Les décisions qui orientent ce chemin.** Décisions budgétaires de l’État sur l’accompagnement, décisions de chaque administration et entreprise de dématérialiser, et effet de génération que personne ne décide.

- Arbitrages : Maintenir un guichet et un téléphone, ou tout passer en ligne. Financer des médiateurs, ou compter sur les collectivités. Concevoir pour les moins à l’aise, ou pour la majorité.
- Qui les prend, avec quelle marge : État : crédits des conseillers numériques passés de 40 à 13,8 millions d’euros entre 2025 et 2026. Agence de cohésion des territoires : 4 000 conseillers fin 2024, 1 400 attendus en 2026 selon des propos rapportés par la presse. Collectivités : portent 2 865 maisons de services. Défenseur des droits et juge administratif : rappellent l’obligation d’une solution de substitution au tout-numérique.
- Contraintes : 54 % des 75 ans ou plus en situation d’illectronisme. Finances publiques. Le rattrapage vient du renouvellement des générations, non d’un apprentissage.
- Personnes affectées qui ne sont pas représentées : Personnes très âgées sans proche pour les aider. Habitants des zones rurales. Personnes en difficulté avec l’écrit.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-POP-B1 — L’accompagnement humain au numérique s’effondre

**Événement.** Le nombre de conseillers numériques en poste tombe à 1 000 ou moins.
- Territoire : France · population : Usagers accompagnés
- Échéance : fin 2027 · seuil : 1 000 conseillers · conditions : Chiffre de l’agence ou d’un rapport parlementaire.
- Critère de constat : Agence de cohésion des territoires, documents budgétaires.
- Statut : en recul · chemins du socle : POP-2

**Situation de référence (données)** : 13,8 millions d’euros en 2026, contre 40 en 2025 [REF-POP-CNUM-BUDGET-2026] ; 6,5 millions d’accompagnements depuis 2021 [REF-POP-CNUM-ACCOMP].

**Estimation Bascule** (2026-11-27) : **60 %**, fourchette de jugement 40 à 75 %, confiance moyenne.

- Point de départ : 4 000 fin 2024, 2 800 en 2025, 1 400 attendus en 2026 ; crédits du projet de budget 2027 en forte baisse selon un avis rapporté par la presse.
- Ce qui pousse vers le haut : Trajectoire continue. Budget 2027 proposé à 3 millions d’euros pour l’inclusion numérique.
- Meilleurs arguments contraires : Les collectivités peuvent reprendre des postes. Chiffres rapportés par la presse, non par un document officiel.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-POP-16] Responsable des études du programme Société numérique de l'ANCT, France, 2026 → 2026 : Nombre de conseillers numériques en poste attendu en 2026 — **1400** conseillers. Type : prévision ponctuelle.
- [PUB-POP-15] Gouvernement / ANCT, France, 2026-06 (état) → 2027 : Nombre de structures France Services labellisées d'ici 2027 (objectif) — **3000** structures. Type : intention déclarée. Note sur la source : ANCT pilote le programme (indicateurs auto-déclarés).

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si les crédits de 2026 sont reconduits en 2027 | 35 % |  |
| Si le projet de budget est adopté en l’état | 70 % |  |

**Part attribuable à l’IA.** Sans objet : décision budgétaire.

**Qui.** Personnes en difficulté avec le numérique, estimées à 13 millions.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Crédit de 2026 par personne en difficulté avec le numérique | 1,06 euros | calcul Bascule | Estimation ancienne du nombre de personnes. |

**Quand.** 2027. **Comment.** Postes non renouvelés.

**Conséquences.**
- Négative : Démarches non faites, droits non ouverts.

**Qui peut infléchir.** Directeur général de l'Agence nationale de la cohésion des territoires (Henri Prévost) ; Ministre de l'aménagement du territoire et de la décentralisation (Françoise Gatel) ; Ministre délégué chargé de la ruralité (Arnaud Viala) ; Commission supérieure du numérique et des postes ; Communes, intercommunalités et centres communaux d'action sociale.

**Révision.** Ferait monter : Adoption du budget sans amendement. Ferait baisser : Amendement rétablissant les crédits. À surveiller : Loi de finances. Avis de la commission compétente.

**Ce qui manque.** Effectif réel fin 2026.

Preuves du socle : E1706.

#### EVT-POP-B2 — L’écart d’usage entre villes et campagnes persiste

**Événement.** L’écart d’usage de l’IA générative entre habitants des villes et des zones rurales reste de 15 points ou plus.
- Territoire : France · population : 16-74 ans
- Échéance : enquête 2027 · seuil : 15 points
- Critère de constat : Eurostat.
- Statut : 18 points en 2025 · chemins du socle : POP-2

**Situation de référence (données)** : 46,5 % dans les villes [REF-POP-IAG-VILLE-2025] ; 28,4 % dans les zones rurales [REF-POP-IAG-RURAL-2025].

**Estimation Bascule** (2026-11-27) : **65 %**, fourchette de jugement 45 à 80 %, confiance moyenne.

- Point de départ : Écart de 18 points en 2025, non corrigé de l’âge ni du diplôme.
- Ce qui pousse vers le haut : Population rurale plus âgée. Les écarts s’élargissent d’abord quand un usage se diffuse.
- Meilleurs arguments contraires : Couverture en fibre de 95 %. Rattrapage possible quand l’usage urbain plafonne.

**Part attribuable à l’IA.** Tient en partie à l’âge et au diplôme.

**Qui.** Habitants des zones rurales.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Écart en 2025 | 18,1 points | calcul Bascule | — |

**Quand.** 2026-2027. **Comment.** Composition de la population, métiers.

**Conséquences.**
- Négative : Avantages concentrés dans les métropoles.

**Qui peut infléchir.** Ministre délégué chargé de la ruralité (Arnaud Viala) ; Présidente de l'Arcep (Laure de La Raudière) ; Personnes affectées sans siège : habitants des zones peu denses.

**Révision.** Ferait monter : Écart supérieur à 18 points en 2026. Ferait baisser : Écart inférieur à 15 points en 2026. À surveiller : Eurostat.

**Ce qui manque.** Écarts régionaux d’adoption par les entreprises.

Preuves du socle : E1706, E1617.

### C. Des institutions en retard sur la démographie

Le vieillissement est certain et chiffré ; les lois, les financements et les recrutements ne suivent pas, avec ou sans IA. Chemins du socle : POP-3.

**Les décisions qui orientent ce chemin.** Décisions du Gouvernement et du Parlement, ou reports de décision : ne pas déposer une loi, ne pas publier un décret, sont aussi des choix.

- Arbitrages : Financer la branche autonomie par de nouvelles recettes, ou laisser le déficit se creuser. Créer des places en établissement, ou reporter sur le domicile et les familles. Revaloriser les métiers, ou attendre des gains de productivité.
- Qui les prend, avec quelle marge : Gouvernement : loi de programmation pour le grand âge exigée avant fin 2024, dépôt non retrouvé. Parlement : 17 mesures d’application publiées sur 30 pour la loi de 2024 sur le vieillissement. Commission des affaires sociales du Sénat : juge la trajectoire de la branche « incompatible » avec les besoins. Départements : 9,2 milliards d’euros d’aide sociale aux personnes âgées.
- Contraintes : Déficit public de 5,4 points de PIB en 2026. Un tiers des aides à domicile ont 55 ans ou plus. Places en établissement en légère baisse.
- Personnes affectées qui ne sont pas représentées : Futures personnes dépendantes. Proches aidants, sur qui se reporte l’aide. Salariées du secteur.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-POP-C1 — La loi de programmation pour le grand âge est déposée

**Événement.** Le Gouvernement dépose au Parlement le projet de loi de programmation pluriannuelle pour le grand âge.
- Territoire : France · population : Personnes âgées et secteur de l’autonomie
- Échéance : avant le 31 décembre 2028 · seuil : dépôt du projet de loi
- Critère de constat : Dossier législatif.
- Statut : échéance légale dépassée · chemins du socle : POP-3

**Situation de référence (données)** : loi du 8 avril 2024 : 17 mesures d’application publiées sur 30 au 31 janvier 2026 ; la loi de programmation qu’elle exige avant fin 2024 n’a pas été retrouvée [REF-V-POP-BIENVIEILLIR].

**Estimation Bascule** (2026-11-27) : **15 %**, fourchette de jugement 5 à 30 %, confiance moyenne.

- Point de départ : Promesse reportée depuis 2018 ; échéance légale dépassée de deux ans.
- Ce qui pousse vers le haut : Obligation inscrite dans la loi. Pression du Sénat.
- Meilleurs arguments contraires : Déficit public élevé. Élection présidentielle en 2027 : report probable au-delà. Aucun texte en préparation relevé.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-POP-17] Gouvernement (annexe B du PLFSS 2027), analysé par le Sénat, France, 2026-11 → 2030 : Solde de la branche autonomie de la sécurité sociale en 2030 — **-1.6** milliard d’euros. Type : projection de modèle.

**Part attribuable à l’IA.** Sans objet.

**Qui.** 2 millions de personnes en perte d’autonomie aujourd’hui, 2,8 millions vers 2050.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Personnes en perte d’autonomie supplémentaires d’ici 2050 | 769 000 personnes | calcul Bascule | Projection publiée moins effectif de 2021. |

**Quand.** Après 2027 plus probablement. **Comment.** Projet de loi.

**Conséquences.**
- Positive : Financement prévisible.

**Qui peut infléchir.** Premier ministre (Sébastien Lecornu) ; Ministre déléguée chargée de l'autonomie et des personnes handicapées (Camille Galliard-Minier) ; Ministre de la santé, des familles, de l'autonomie et des personnes handicapées (Stéphanie Rist) ; Président et rapporteur général de la commission des affaires sociales du Sénat (Philippe Mouiller) ; Président de la commission des affaires sociales de l'Assemblée nationale (Frédéric Valletoux).

**Révision.** Ferait monter : Annonce d’un calendrier. Ferait baisser : Budget 2028 sans mesure nouvelle. À surveiller : Programme de travail du Gouvernement.

Preuves du socle : E1679, E1682.

#### EVT-POP-C2 — Les recrutements d’aides à domicile restent très difficiles

**Événement.** Au moins 60 % des projets de recrutement d’aides à domicile sont jugés difficiles par les employeurs.
- Territoire : France · population : Employeurs de l’aide à domicile
- Échéance : enquête 2028 · seuil : 60 %
- Critère de constat : Enquête annuelle sur les besoins en main-d’œuvre.
- Statut : observé · chemins du socle : POP-3

**Situation de référence (données)** : 62,3 % en 2026 [REF-POP-BMO-AIDOM-DIFF-2026] ; 69 485 projets de recrutement [REF-POP-BMO-AIDOM-2026] ; 34 % des aides à domicile ont 55 ans ou plus [REF-POP-AIDOM-55PLUS-2022].

**Estimation Bascule** (2026-11-27) : **60 %**, fourchette de jugement 45 à 75 %, confiance moyenne.

- Point de départ : Niveau actuel juste au-dessus du seuil ; départs en retraite nombreux.
- Ce qui pousse vers le haut : 305 000 postes à pourvoir entre 2019 et 2030 selon la prospective publique. Aucun outil ne remplace ces gestes à l’échéance.
- Meilleurs arguments contraires : Les difficultés reculent quand le chômage monte. Variabilité de l’enquête.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-POP-09] France Stratégie, Dares (exercice Prospective des métiers et qualifications), France, 2022-03 → 2030 : Postes d'aides à domicile à pourvoir entre 2019 et 2030 (créations nettes + départs en fin de carrière) — **305000** postes (milliers : 305). Type : projection de modèle.
- [PUB-POP-18] Paul Christophe, président du conseil de la CNSA, France, 2026-07 → 2030 : Nombre de personnes à recruter dans les métiers de l'aide à domicile et du soin aux personnes âgées d'ici 2030 — **600000** personnes. Type : déclaration d’un dirigeant. Note sur la source : La CNSA plaide pour des moyens accrus de sa branche.
- [PUB-POP-07] Drees (modèle LIVIA), France, 2026-02 → 2050 : Emplois (ETP) supplémentaires d'aides à domicile et d'aides-soignants en Ehpad nécessaires en 2050 pour les soins de base — **156000 (sans création de places en Ehpad) ; 202000 (pratiques d’entrée inchangées)** ETP. Type : scénario.

**Part attribuable à l’IA.** Aucune : l’IA ne remplace pas ces emplois à cette échéance ; un organisme international écrit qu’elle n’est « en aucun cas » un remède au manque de bras.

**Qui.** Personnes aidées, salariées.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Projets de recrutement jugés difficiles en 2026 | 43 300 projets | calcul Bascule | — |

**Quand.** Mesure annuelle. **Comment.** Postes non pourvus, heures d’aide non réalisées.

**Conséquences.**
- Négative : Report sur les proches.

**Qui peut infléchir.** Fédérations d'employeurs du grand âge et de l'aide à domicile ; Conseils départementaux ; Ministre déléguée chargée de l'autonomie et des personnes handicapées (Camille Galliard-Minier) ; Personnes affectées sans siège : aides à domicile et aides-soignants.

**Révision.** Ferait monter : Chiffre 2027 au-dessus de 62 %. Ferait baisser : Hausse du chômage. À surveiller : Enquête annuelle.

**Ce qui manque.** Postes vacants récents en établissement.

Preuves du socle : E34, E36.

#### EVT-POP-C3 — La loi de 2024 sur le vieillissement est enfin appliquée

**Événement.** Au moins 90 % des mesures d’application de la loi du 8 avril 2024 sont publiées.
- Territoire : France · population : Secteur de l’autonomie
- Échéance : bilan au 31 janvier 2028 · seuil : 27 mesures sur 30
- Critère de constat : Bilan annuel d’application des lois de la commission des affaires sociales.
- Statut : 57 % début 2026 · chemins du socle : POP-3

**Situation de référence (données)** : 17 mesures sur 30 au 31 janvier 2026 [REF-V-POP-BIENVIEILLIR].

**Estimation Bascule** (2026-11-27) : **30 %**, fourchette de jugement 15 à 50 %, confiance faible.

- Point de départ : Il reste 13 mesures ; la commission relève « des retards, voire une carence ».
- Ce qui pousse vers le haut : Deux ans de plus. Suivi parlementaire.
- Meilleurs arguments contraires : Mesures restantes souvent les plus coûteuses. Changement de gouvernement possible en 2027.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Établissements, services, personnes aidées.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Mesures restant à publier pour atteindre le seuil | 10 mesures | calcul Bascule | — |

**Quand.** 2027-2028. **Comment.** Décrets.

**Conséquences.**
- Positive : Droits effectifs.

**Qui peut infléchir.** Ministre déléguée chargée de l'autonomie et des personnes handicapées (Camille Galliard-Minier) ; Direction générale de la cohésion sociale ; Président de la commission des affaires sociales de l'Assemblée nationale (Frédéric Valletoux) ; Rapporteur pour la branche autonomie du PLFSS, commission des affaires sociales du Sénat (Jean Sol).

**Révision.** Ferait monter : Plus de 22 mesures au bilan 2027. Ferait baisser : Moins de 20 au bilan 2027. À surveiller : Bilans annuels.

Preuves du socle : E6806.

## 6. Conséquences par groupe

Aucune note globale : un même chemin améliore la situation d’un groupe et dégrade celle d’un autre.

| Groupe | Si l’IA accompagne (A) | Si la fracture domine (B) | Si les institutions tardent (C) |
|---|---|---|---|
| Personnes de 75 ans ou plus | Autonomie prolongée, si l’outil est évalué et accompagné | Démarches impossibles sans aide | Aide insuffisante |
| Proches aidants | Charge allégée | Deviennent l’intermédiaire numérique | Charge accrue |
| Aides à domicile et soignants | Tâches pénibles réduites | Peu de changement | Sous-effectif durable |
| Habitants des zones rurales | Services à distance | Guichets fermés, médiateurs supprimés | Offre de soins plus rare |
| Départements | Dépenses mieux ciblées | Demandes d’aide reportées sur eux | Dépenses en hausse sans recettes |
| Jeunes actifs | Emplois du soin revalorisés | Avantage numérique | Cotisations en hausse |

## 7. Acteurs : qui peut infléchir quoi

Titulaires vérifiés le 27/11/2026 sur une source officielle ou institutionnelle. La capacité d’agir n’est ni un soutien à un chemin, ni une responsabilité juridique. Détail, sources et actes dans `donnees/acteurs.csv`.

| Rôle | Titulaire | Levier réel et contraintes | Acte ou décision documenté | Chemins |
|---|---|---|---|---|
| Ministre déléguée chargée de l'autonomie et des personnes handicapées | Camille Galliard-Minier | Politique de l’autonomie, textes d’application. | Titulaire lue dans le décret du 26 février 2026 et au Sénat en novembre 2026 ; 13 mesures d’application de la loi de 2024 restaient à publier début 2026. | A, C |
| Premier ministre | Sébastien Lecornu | Arbitre le dépôt des projets de loi et les budgets. | Loi de programmation pour le grand âge non déposée, deux ans après l’échéance légale. | C |
| Directeur | Maëlig Le Bayon | Finance et pilote la branche autonomie. | Feuille de route sur l’IA 2025-2026 : efficacité « tout en préservant les emplois » ; mise en œuvre non documentée. | A, C |
| Conseils départementaux | non vérifié | Versent les aides, autorisent et financent les établissements. | Un département étend une détection de chutes par IA à 10 établissements (délibération du 7 novembre 2025, à l’unanimité). | A, C |
| Directeur général de l'Agence nationale de la cohésion des territoires | Henri Prévost | Pilote les conseillers numériques et les maisons de services. | 4 000 conseillers fin 2024, 1 400 attendus en 2026 (propos rapportés par la presse). | B |
| Ministre de l'aménagement du territoire et de la décentralisation | Françoise Gatel | Crédits de l’inclusion numérique. | Réponse ministérielle du 15 septembre 2026 : 40 millions d’euros en 2025, 13,8 en 2026. | B |
| Ministre délégué chargé de la ruralité | Arnaud Viala | Politique de la ruralité. | Nommé le 7 novembre 2026. | B |
| Défenseur des droits | François-Noël Buffet | Recommandations sur l’accès aux droits. | Rappelle l’exigence d’une solution de substitution au tout-numérique. | B |
| Conseil d’État | non vérifié | Juge la légalité des téléservices obligatoires. | Décision du 3 juin 2022 : un téléservice obligatoire suppose un accompagnement et une solution de substitution. | B |
| Rapporteur pour la branche autonomie du PLFSS, commission des affaires sociales du Sénat | Jean Sol | Rapporte le budget de la branche autonomie au Sénat. | Trajectoire jugée « incompatible » avec la hausse des besoins. | C |
| Directions d'Ehpad et de services, familles et aidants | non vérifié | Décident de l’équipement, un par un. | Décisions décentralisées, sans recensement. | A |
| Personnes affectées sans siège : personnes âgées isolées et personnes ne maîtrisant pas le numérique | non vérifié | Aucun levier direct. | Personnes très âgées, isolées ou dépendantes. | A, B, C |
| Personnes affectées sans siège : aides à domicile et aides-soignants | non vérifié | Aucun levier direct. | Aides à domicile, aides-soignantes, proches aidants. | A, C |

Non vérifiés sur source officielle, donc non nommés : direction de la cohésion sociale, autorité de santé, agences régionales de santé, fédérations d’employeurs, associations de personnes âgées et d’aidants.

## 8. Les choix qui déplacent le plus les probabilités

| Choix | Événement | Sans ce choix | Avec ce choix | Qui décide |
|---|---|---|---|---|
| Reconduction en 2027 des crédits de 2026 pour les conseillers numériques | EVT-POP-B1 L’accompagnement humain au numérique s’effondre | 70 % | 35 % | Gouvernement et Parlement, lors du budget |

Estimation Bascule. C’est la seule décision de ce dossier dont l’effet est direct et rapide. Les autres — loi de programmation, décrets, financement de la branche — relèvent du même constat : le retard d’adaptation est fait de décisions reportées, non d’une absence de décideurs.

## 9. Ce que d’autres ont estimé

| Code | Qui | Événement de l’auteur | Territoire | Échéance | Valeur | Type |
|---|---|---|---|---|---|---|
| PUB-POP-01 | Insee (division des enquêtes et études démographiques) | Part des 65 ans ou plus dans la population au 1er janvier 2040 (scénario central) | France hors Mayotte | 2040 | 26 (26,5 dans la figure 5a) % de la population | scénario |
| PUB-POP-02 | Insee | Rapport de dépendance démographique (65 ans ou plus pour 100 personnes de 20 à 64 ans) en 2040 | France hors Mayotte | 2040 | 51 pour 100 | projection de modèle |
| PUB-POP-05 | Drees (A. Louvel, modèle LIVIA) | Nombre de seniors avec un besoin d'aide à l'autonomie (GIR 1 à 4, définition large) en 2050 | France | 2050 | 2.8 millions de personnes | scénario |
| PUB-POP-06 | Drees (modèle LIVIA) | Places supplémentaires en Ehpad nécessaires entre 2021 et 2050 pour conserver les pratiques d'entrée de 2021 | France | 2050 | 365000 places | scénario |
| PUB-POP-07 | Drees (modèle LIVIA) | Emplois (ETP) supplémentaires d'aides à domicile et d'aides-soignants en Ehpad nécessaires en 2050 pour les soins de base | France | 2050 | 156000 (sans création de places en Ehpad) ; 202000 (pratiques d’entrée inchangées) ETP | scénario |
| PUB-POP-09 | France Stratégie, Dares (exercice Prospective des métiers et qualifica | Postes d'aides à domicile à pourvoir entre 2019 et 2030 (créations nettes + départs en fin de carrière) | France | 2030 | 305000 postes (milliers : 305) | projection de modèle |
| PUB-POP-12 | AWG | Dépenses publiques de soins de longue durée (long-term care) en 2070, scénario de référence et scénario de risque | France | 2070 | 2.6 (référence) ; 4.8 (scénario de risque) % du PIB | scénario |
| PUB-POP-16 | Responsable des études du programme Société numérique de l'ANCT | Nombre de conseillers numériques en poste attendu en 2026 | France | 2026 | 1400 conseillers | prévision ponctuelle |
| PUB-POP-17 | Gouvernement (annexe B du PLFSS 2027), analysé par le Sénat | Solde de la branche autonomie de la sécurité sociale en 2030 | France | 2030 | -1.6 milliard d’euros | projection de modèle |

Ce sont des projections démographiques et financières, non des probabilités ; aucune n’intègre l’IA. Une projection d’un organisme international n’a pu être lue et n’est pas utilisée.

## 10. Limites

- **Estimations non calibrées, d’un seul estimateur**, qui est un modèle d’IA développé par une entreprise du secteur. Aucun expert, acteur ni lecteur ne les a relues. Le registre `donnees/estimations_registre.csv` permettra de les confronter aux résultats.
- **Âge et génération** : l’écart numérique des plus âgés tient à la génération ; il ne se résorbe pas par apprentissage.
- **Ville et campagne** : écart non corrigé de l’âge ni du diplôme.
- **Association et causalité** : l’étude japonaise sur les robots en établissement est une association.
- **Chiffres rapportés par la presse** : effectifs de conseillers numériques, crédits du projet de budget 2027.
- **Désaccord entre sources** sur l’évolution de la part de personnes âgées sans internet (statistique publique : baisse ; baromètre associatif : hausse), signalé sans être tranché.
- **Non trouvés** : utilisateurs de dispositifs d’IA pour l’autonomie, évaluations françaises, positions des fédérations et associations.
- Contrôles de la session principale : étude de l’Insee sur l’illectronisme, projections du service statistique, réponse ministérielle, bilan d’application des lois, note du Sénat, délibération départementale, usages par âge relus dans les pièces.
- **Simulations** : les calculs marqués « hypothèse » donnent des ordres de grandeur conditionnels. Aucun n’est une prévision.
