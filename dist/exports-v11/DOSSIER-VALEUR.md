# Impacts de l’IA sur le partage de la valeur et les revenus — dossier chiffré

Bascule IA, V11, 27/11/2026. Territoire : France. Horizon : fin 2030. Rien n’est intégré au dépôt ni publié ; personne n’a été contacté.

**Statut des chiffres.** Trois sortes de nombres, toujours étiquetés : des **données observées** (statistique publique, avec sa source), des **probabilités publiées** par d’autres (avec leur auteur et leur événement), et des **estimations Bascule** : jugements de l’observatoire, datés, argumentés, révisables. Une estimation Bascule n’est ni un fait, ni une probabilité publiée ; sa fourchette est une fourchette de jugement, pas un intervalle statistique ; elle n’est pas calibrée et vient d’un seul estimateur (`02-METHODE-D-ESTIMATION.md`). Un calcul d’impact qui dépend d’un paramètre hypothétique est une simulation, pas une prévision.

## 1. En bref

- **Rien ne montre, à ce jour, un déplacement de la valeur vers les profits imputable à l’IA** : le taux de marge des sociétés non financières est de 32,2 % en 2025, après 32,7 % ; le rapport entre hauts et bas salaires est stable (2,92).
- **Les salaires réels stagnent pour d’autres raisons** : +0,2 % par an de 2019 à 2025. Estimation Bascule : 30 % (15 à 45 %) qu’ils retrouvent 0,6 % par an d’ici 2030 ; 55 % si la productivité repart.
- **Les écarts de salaires peuvent bouger dans les deux sens** : 20 % (10 à 35 %) qu’ils s’accroissent, 20 % (10 à 30 %) qu’ils se réduisent, 60 % qu’ils restent stables. Les expériences montrent que l’IA aide davantage les moins expérimentés.
- **Les prix des services informatiques baissent déjà en termes réels** (environ 6,62 % depuis 2021), sans qu’on puisse l’attribuer à l’IA ; 15 % (5 à 25 %) pour une baisse en valeur d’ici 2030.
- **Les gains sont annoncés d’abord aux actionnaires** : 80 % (65 à 90 %) qu’au moins cinq groupes du CAC 40 chiffrent des économies d’IA d’ici 2028.
- **L’État ne taxe pas l’automatisation, il propose de la subventionner** : cinq tentatives de contribution sur l’IA ou les robots ont échoué depuis 2025 (10 % (5 à 20 %) qu’une soit créée d’ici 2030) ; le projet de budget pour 2027 contient une aide fiscale à la robotique et à l’IA.
- **La protection sociale reste assise à 81,5 % sur les revenus d’activité** : une masse salariale inférieure de 1 % coûterait de l’ordre de 5,30 milliards d’euros par an (simulation).
- **Le partage se décide, ou ne se décide pas, à des endroits précis** : conseils d’administration, négociations de branche, lois de finances. L’absence de règle de partage est elle-même un choix public.

## 2. L’arbre

```
IMPACTS DE L’IA SUR LE PARTAGE DE LA VALEUR ET LES REVENUS (France, horizon fin 2030)
├─ Tronc commun : y a-t-il des gains, et passent-ils dans les prix ?
│   ├─ EVT-VAL-T1  70 % (55–85)  Les services intellectuels deviennent moins chers
├─ A. Croissance concentrée
│   ├─ EVT-VAL-A1  Les écarts de salaires se creusent, ou se resserrent : Écart accru : 3,00 ou plus 20 % · Stable : entre 2,86 et 2,99 60 % · Écart réduit : 2,85 ou moins 20 %
│   ├─ EVT-VAL-A2  15 % (5–25)  Le patrimoine se concentre davantage
│   ├─ EVT-VAL-A3  30 % (15–45)  La France paie davantage de services numériques à l’étranger
│   ├─ EVT-VAL-A4  80 % (65–90)  Les grands groupes promettent des économies d’IA à leurs actionnaires
├─ B. Prospérité largement partagée
│   ├─ EVT-VAL-B1  30 % (15–45)  Les salaires réels repartent
│   ├─ EVT-VAL-B2  15 % (5–25)  Les primes de partage touchent plus de salariés
├─ C. Protection sociale et revenus détachés de l’emploi
│   ├─ EVT-VAL-C1  10 % (5–20)  Une contribution sur l’IA ou les robots est créée
│   ├─ EVT-VAL-C2  50 % (30–70)  L’État subventionne l’automatisation
│   ├─ EVT-VAL-C3  10 % (5–15)  Un revenu détaché de l’emploi est étendu
│   ├─ EVT-VAL-C4  20 % (10–35)  Le financement de la protection sociale dépend moins du travail
```

Chaque événement se lit de gauche à droite : définition → probabilité → conséquences (qui, combien, quand, comment) → acteurs. Données : `donnees/arbre_valeur.json` ; aperçu : `arbre_apercu.html`.

## 3. Tableau comparatif

| Événement | Échéance | Estimation Bascule | Confiance | Ampleur si l’événement se produit | Part attribuable à l’IA |
|---|---|---|---|---|---|
| **EVT-VAL-T1** Les services intellectuels deviennent moins chers | année 2030, publiée en 2031 | Hausse inférieure à celle des prix à la consommation : 70 % ; Baisse en valeur entre 2025 et 2030 : 15 % | moyenne | 7,90 % | part de l’IA faible à ce jour, croissante si la baisse devient nominale ; confiance faible. |
| **EVT-VAL-A1** Les écarts de salaires se creusent, ou se resserrent | année 2029, publiée en 2030 | Écart accru : 3,00 ou plus : 20 % ; Stable : entre 2,86 et 2,99 : 60 % ; Écart réduit : 2,85 ou moins : 20 % | moyenne | 2 920 euros nets par mois | Non mesurable par cette statistique |
| **EVT-VAL-A2** Le patrimoine se concentre davantage | prochaine enquête Patrimoine publiée avant fin 2030 | 15 % (5 à 25 %) | moyenne | 1,60 points | Faible en France |
| **EVT-VAL-A3** La France paie davantage de services numériques à l’étranger | année 2029, publiée en 2030 | 30 % (15 à 45 %) | faible | 25,2 milliards d’euros | Partielle : l’IA n’est qu’une composante des services informatiques |
| **EVT-VAL-A4** Les grands groupes promettent des économies d’IA à leurs actionnaires | avant le 31 décembre 2028 | 80 % (65 à 90 %) | moyenne | 72 % du résultat net | Par construction |
| **EVT-VAL-B1** Les salaires réels repartent | moyenne 2026-2030, publiée en 2031 | 30 % (15 à 45 %) | moyenne | 84,9 euros nets constants par mois | Faible |
| **EVT-VAL-B2** Les primes de partage touchent plus de salariés | année 2029 | 15 % (5 à 25 %) | moyenne | 1,90 milliards d’euros | Sans lien établi avec l’IA |
| **EVT-VAL-C1** Une contribution sur l’IA ou les robots est créée | avant le 31 décembre 2030 | 10 % (5 à 20 %) | moyenne | 0,73 % | Sans objet |
| **EVT-VAL-C2** L’État subventionne l’automatisation | avant le 30 juin 2027 | 50 % (30 à 70 %) | faible | non chiffrée | Sans objet |
| **EVT-VAL-C3** Un revenu détaché de l’emploi est étendu | avant le 31 décembre 2030 | Allocation unifiée fusionnant plusieurs aides : 30 % ; Revenu de base ou RSA ouvert aux 18-25 ans : 10 % | faible | 553 euros par mois | Faible : le débat précède l’IA |
| **EVT-VAL-C4** Le financement de la protection sociale dépend moins du travail | année 2030 | 20 % (10 à 35 %) | moyenne | 530 milliards d’euros | Sans lien direct |

## 4. Ce qui est observé, ce qui ne l’est pas

| Déjà observé (données) | Pas observé à ce jour |
|---|---|
| Taux de marge stable autour de 32 % | Hausse de la part des profits imputable à l’IA |
| Salaires réels presque stables depuis 2019 | Gains de l’IA répercutés dans les salaires |
| Prix des services informatiques en baisse réelle | Baisse nominale de ces prix |
| Deux banques annoncent des économies d’IA à leurs investisseurs | Accord affectant une part de ces gains aux salariés |
| Cinq tentatives de taxation de l’IA rejetées ou retirées | Rapport officiel sur l’IA et les assiettes sociales |
| Patrimoine des 10 % les mieux dotés stable depuis 2015 | Concentration accrue du patrimoine en France |

## 5. Les chemins, leurs décisions et leurs événements

### Tronc commun : y a-t-il des gains, et passent-ils dans les prix ?

Un gain peut aller aux clients (prix), aux salariés (salaires, temps), aux propriétaires (profits) ou à l’État (impôts). Le dossier emploi traite la productivité ; ici, les prix. Chemins du socle : VAL-3, CL-LIEN-03.

**Les décisions qui orientent ce chemin.** Décisions de prix prises par chaque entreprise, sous la pression de ses concurrents et de ses clients ; décisions d’achat des clients, dont l’État.

- Arbitrages : Répercuter un gain dans les prix, ou le garder en marge. Pour un client : renégocier, internaliser avec ses propres outils, ou payer le même prix.
- Qui les prend, avec quelle marge : Prestataires de services intellectuels : fixent leurs tarifs ; marge réduite quand les clients savent que l’outil fait une partie du travail. Grands acheteurs, dont l’État : l’État réduit déjà ses achats de prestations numériques (-9 % en un an).
- Contraintes : Concurrence. Prix réglementés dans certains secteurs (santé). Coût des outils eux-mêmes, fixé par quelques fournisseurs.
- Personnes affectées qui ne sont pas représentées : Petits clients sans pouvoir de négociation. Salariés des prestataires, dont l’emploi dépend de la renégociation.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-VAL-T1 — Les services intellectuels deviennent moins chers

**Événement.** Les prix de production des services informatiques augmentent moins vite que les prix à la consommation entre 2025 et 2030, ou baissent en valeur.
- Territoire : France · population : Services de programmation, conseil et autres activités informatiques
- Échéance : année 2030, publiée en 2031 · seuil : deux seuils : hausse inférieure à l’inflation ; baisse nominale
- Critère de constat : Eurostat/Insee, indice de prix de production des services (division 62) et indice des prix à la consommation harmonisé.
- Statut : observé en termes réels ; baisse nominale non observée · chemins du socle : VAL-3, CL-LIEN-03

**Situation de référence (données)** : indice 103,0 en 2022 [REF-VAL-PRIX-J62-2022] ; indice 107,9 en 2025 (base 100 en 2021) [REF-VAL-PRIX-J62-2025] ; 108,4 au 2e trimestre 2026 [REF-VAL-PRIX-J62-2026T2] ; prix à la consommation : 107,68 en 2021 [REF-VAL-PRIX-IPCH-2021] ; 124,43 en 2025, soit +15,6 % [REF-VAL-PRIX-IPCH-2025].

**Estimation Bascule** (2026-11-27, confiance moyenne) :

| Seuil ou issue | Valeur centrale | Fourchette de jugement |
|---|---|---|
| Hausse inférieure à celle des prix à la consommation | 70 % | 55 à 85 % |
| Baisse en valeur entre 2025 et 2030 | 15 % | 5 à 25 % |

- Point de départ : De 2021 à 2025, ces prix ont augmenté de 7,9 % quand les prix à la consommation augmentaient de 15,6 % : la baisse en termes réels est déjà là, et elle a commencé avant la diffusion de l’IA.
- Ce qui pousse vers le haut : La hausse ralentit : +0,7 % en 2025. L’État réduit ses achats de prestations numériques et dit vouloir bénéficier des gains de l’IA. Les embauches de jeunes développeurs chutent (dossier emploi).
- Meilleurs arguments contraires : Les indices de prix des services baissent rarement en valeur. Les salaires, principal coût, ne baissent pas. Rien ne permet d’attribuer l’écart à l’IA plutôt qu’à la conjoncture du secteur. Dans l’industrie française, l’automatisation est allée aux profits bien plus qu’aux prix (élasticités de 0,78 et de -0,05).

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si les grands acheteurs renégocient leurs contrats en invoquant l’IA | 25 % | probabilité d’une baisse en valeur |
| Sinon | 10 % | probabilité d’une baisse en valeur |

**Part attribuable à l’IA.** Non établie. Jugement Bascule : part de l’IA faible à ce jour, croissante si la baisse devient nominale ; confiance faible.

**Qui.** Clients des services informatiques, dont les petites entreprises et l’État ; salariés et sous-traitants de ces services.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Hausse des prix des services informatiques, 2021-2025 | 7,90 % | calcul Bascule | Indice en base 100 en 2021. |
| Hausse des prix à la consommation, 2021-2025 | 15,6 % | calcul Bascule | Rapport de deux indices. |
| Baisse en termes réels sur la période | 6,62 % | calcul Bascule | Prix des services rapporté aux prix à la consommation. |

**Quand.** Depuis 2021. **Comment.** Renégociation des contrats, concurrence, internalisation par les clients.

**Conséquences.**
- Positive : Logiciels et services moins chers pour les clients.
- Négative : Pression sur les salaires et l’emploi des prestataires.

**Qui peut infléchir.** Ministre chargé de la fonction publique (David Amiel) ; Fournisseurs de modèles d'IA et intégrateurs ; Président de Numeum (Mehdi Houas) ; Ministre de l'économie (Roland Lescure).

**Révision.** Ferait monter : Indice 2026 inférieur à celui de 2025. Ferait baisser : Reprise de la hausse au-dessus de 2 % par an. À surveiller : Eurostat, indices trimestriels de prix de production des services.

**Ce qui manque.** Prix séparés des activités juridiques et comptables ; prix payés par les petites entreprises.

Preuves du socle : E1101, E1102.

### A. Croissance concentrée

Les gains vont d’abord aux profits, aux plus hauts salaires, au patrimoine et aux fournisseurs étrangers. Chemins du socle : VAL-2, INT-1.

**Les décisions qui orientent ce chemin.** Décisions d’affectation prises par les conseils d’administration (dividendes, rachats d’actions, investissements) et par les fournisseurs de modèles (tarifs, localisation des profits). L’absence de règle de partage est elle-même un choix public.

- Arbitrages : Affecter un gain aux actionnaires, à l’investissement, aux salaires ou aux prix. Annoncer aux investisseurs des économies dues à l’IA, ce qui engage ensuite à les réaliser. Pour l’État : taxer l’automatisation, la subventionner, ou ne rien faire.
- Qui les prend, avec quelle marge : Conseils d’administration et actionnaires : décident de la distribution ; contraints par les attentes de rendement. Fournisseurs de modèles et de cloud : fixent les prix d’un intrant devenu courant et localisent leurs profits. Gouvernement et Parlement : fiscalité ; le projet de budget pour 2027 propose une aide fiscale à l’automatisation.
- Contraintes : Concurrence fiscale internationale ; exemption de fait des groupes américains de l’impôt minimum. Mobilité du capital. Absence de mesure des gains dus à l’IA.
- Personnes affectées qui ne sont pas représentées : Salariés sans intéressement ni participation (surtout dans les entreprises de moins de 10 salariés). Ménages sans patrimoine financier. Contribuables des pays où les profits ne sont pas localisés.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-VAL-A1 — Les écarts de salaires se creusent, ou se resserrent

**Événement.** Rapport entre le neuvième et le premier décile des salaires nets du secteur privé en 2029.
- Territoire : France · population : Salariés du secteur privé, en équivalent temps plein
- Échéance : année 2029, publiée en 2030 · seuil : trois issues exclusives
- Critère de constat : Insee, base Tous salariés.
- Statut : partition · chemins du socle : VAL-2, INT-1

**Situation de référence (données)** : 2,92 en 2025 (2,91 l’année précédente) [REF-VAL-SAL-D9D1-2025] ; seuil du 1 % le mieux payé : 10 552 euros nets par mois [REF-VAL-SAL-P99-2025] ; salaire moyen des entrants : 2 132 euros nets [REF-VAL-SAL-ENTRANTS-2025].

**Estimation Bascule** (2026-11-27, confiance moyenne, issues exclusives dont la somme fait 100 %) :

| Seuil ou issue | Valeur centrale | Fourchette de jugement |
|---|---|---|
| Écart accru : 3,00 ou plus | 20 % | 10 à 35 % |
| Stable : entre 2,86 et 2,99 | 60 % | 45 à 75 % |
| Écart réduit : 2,85 ou moins | 20 % | 10 à 30 % |

- Point de départ : Ce rapport bouge très peu en France : le salaire minimum indexé tient le bas de l’échelle.
- Ce qui pousse vers le haut : Un modèle du FMI prévoit des gains concentrés en haut de la distribution. Les débutants, dont l’embauche recule, sont en bas de l’échelle.
- Meilleurs arguments contraires : Les expériences contrôlées montrent que l’IA aide davantage les moins expérimentés : +34 % pour les novices d’un centre d’appels contre +14 % en moyenne. La moitié d’un panel d’économistes attend un effet négatif sur les revenus des travailleurs très qualifiés, ce qui resserrerait l’écart par le haut. Le rapport est resté stable de 2019 à 2025.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-CLARK-02] panel d'économistes des États-Unis, pays avancés, 13 mai 2026 → 2036 : « L'usage de l'IA au cours des dix prochaines années aura un effet négatif sur le potentiel de revenus d'un nombre substantiel de travailleurs très qualifiés dans les pays avancés » — **tout à fait d'accord 4 % ; d'accord 47 % ; pas d'accord 13 % ; incertains 36 %** % des réponses. Type : médiane d'un panel. Note sur la source : Panel universitaire.
- [PUB-VAL-FMI-01] services du FMI (modèle calibré sur le Royaume-Uni), Royaume-Uni (calibrage) ; message pour les économies avancées, janvier 2024 → long terme du modèle (non daté) : Effet de l'adoption de l'IA sur le revenu total par centile, scénario de forte complémentarité, à baisse de part du travail donnée (-5,5 points) — **-2 (revenu total des bas revenus) ; +8 (haut de distribution) ; production +10 environ** % de variation du revenu total. Type : projection de modèle.

**Part attribuable à l’IA.** Non mesurable par cette statistique.

**Qui.** Salariés du privé ; les indépendants et les revenus du capital n’y figurent pas.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Écart mensuel entre le neuvième et le premier décile | 2 920 euros nets par mois | calcul Bascule | Différence de deux données observées. |

**Quand.** Mesure annuelle. **Comment.** Négociations salariales, composition de l’emploi.

**Conséquences.**
- Positive : Un resserrement par le bas profiterait aux moins qualifiés.
- Négative : Un resserrement par le haut signifierait une perte de revenu pour des métiers qualifiés.

**Qui peut infléchir.** Négociateurs salariaux de branche et d'entreprise ; Président du groupe d'experts sur le SMIC (Stéphane Carcillo) ; Ministre chargé du travail et de l'emploi (Jean-Pierre Farandou) ; Secrétaire générale de la CFDT (Marylise Léon) ; Secrétaire générale de la CGT (Sophie Binet) ; Président du MEDEF (Patrick Martin).

**Révision.** Ferait monter : Rapport 2026 à 2,95 ou plus. Ferait baisser : Rapport 2026 à 2,89 ou moins. À surveiller : Insee Première annuel sur les salaires.

**Ce qui manque.** Part du 1 % dans la masse salariale ; écarts par âge.

Preuves du socle : E07.

#### EVT-VAL-A2 — Le patrimoine se concentre davantage

**Événement.** Les 10 % des ménages les mieux dotés détiennent 49,5 % ou plus du patrimoine brut.
- Territoire : France · population : Ménages
- Échéance : prochaine enquête Patrimoine publiée avant fin 2030 · seuil : 49,5 %
- Critère de constat : Insee, enquête Histoire de vie et Patrimoine.
- Statut : non observé · chemins du socle : VAL-2, INT-1

**Situation de référence (données)** : 47,8 % début 2015 [REF-VAL-PATRI-P10-2015] ; 47,1 % début 2021 [REF-VAL-PATRI-P10-2021] ; 47,9 % début 2024 [REF-VAL-PATRI-P10-2024] ; le 1 % le mieux doté : 15,4 % [REF-VAL-PATRI-P1-2024].

**Estimation Bascule** (2026-11-27) : **15 %**, fourchette de jugement 5 à 25 %, confiance moyenne.

- Point de départ : La part oscille entre 47 et 48 % depuis dix ans.
- Ce qui pousse vers le haut : Les économistes interrogés aux États-Unis attendent 2 points de plus d’ici 2030 (de 71,2 % à 73,2 %). Les actifs liés à l’IA se sont fortement valorisés.
- Meilleurs arguments contraires : En France, le patrimoine est surtout immobilier. Une correction boursière ferait baisser la part. Les ménages français détiennent peu d’actions des entreprises d’IA, presque toutes étrangères.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-VAL-FRI-01] économistes (médiane pondérée), États-Unis, octobre 2025 - février 2026 (publié mars 2026) → 2030 et 2050 : Part du patrimoine national détenue par les 10 % des ménages les plus riches aux États-Unis, en 2030 et 2050, inconditionnellement et sous le scénario « rapide » de progrès de l'IA — **73,2 (2030) ; 75,0 (2050) ; scénario rapide : 75,0 (2030) et 80,0 (2050)** % du patrimoine national. Type : médiane d'un panel.
- [PUB-VAL-LEAP-01] experts (médiane) ; superprévisionnistes, États-Unis, 2026 (vague 6 du panel LEAP) → début 2030 et début 2050 : Part du patrimoine national détenue par les 10 % les plus riches aux États-Unis au début de 2030 et de 2050, selon le scénario de progrès de l'IA — **73 (2030) ; 75 (2050) ; rapide : 76 (2030) et 81 (2050) ; lent : 72 et 75** % du patrimoine national. Type : médiane d'un panel.

**Part attribuable à l’IA.** Faible en France.

**Qui.** Ménages détenteurs d’actifs financiers ; ménages sans patrimoine.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Écart au seuil | 1,60 points | calcul Bascule | — |

**Quand.** Enquête tous les trois ans environ. **Comment.** Valorisation des actifs.

**Conséquences.**
- Négative : Inégalités de patrimoine accrues.

**Qui peut infléchir.** Actionnaires et conseils d'administration des grands employeurs ; Commission des finances de l'Assemblée nationale (Éric Coquerel) ; Commission des finances du Sénat (Thierry Cozic) ; Ministre de l'économie (Roland Lescure).

**Révision.** Ferait monter : Hausse durable des cours des valeurs liées à l’IA. Ferait baisser : Correction boursière. À surveiller : Insee, enquête Patrimoine. Banque de France, comptes de patrimoine.

**Ce qui manque.** Comptes distributionnels de la Banque de France non obtenus.

Preuves du socle : —.

#### EVT-VAL-A3 — La France paie davantage de services numériques à l’étranger

**Événement.** Le déficit de la France dans les échanges de services informatiques atteint 5 milliards d’euros ou plus.
- Territoire : France · population : Échanges avec le reste du monde
- Échéance : année 2029, publiée en 2030 · seuil : déficit ≥ 5 milliards d’euros
- Critère de constat : Eurostat/Banque de France, balance des paiements, services informatiques.
- Statut : observé (déficit) ; aggravation non observée · chemins du socle : VAL-2, INT-1

**Situation de référence (données)** : -3,5 milliards en 2019 [REF-VAL-BDP-SI2-BAL-2019] ; -4,7 milliards en 2022 [REF-VAL-BDP-SI2-BAL-2022] ; -2,9 milliards en 2024 [REF-VAL-BDP-SI2-BAL-2024] ; redevances de propriété intellectuelle : excédent de 3,7 milliards en 2025 [REF-VAL-BDP-SH-BAL-2025].

**Estimation Bascule** (2026-11-27) : **30 %**, fourchette de jugement 15 à 45 %, confiance faible.

- Point de départ : Le déficit varie entre 3 et 5 milliards sans tendance nette ; il s’est réduit depuis 2022.
- Ce qui pousse vers le haut : Les abonnements aux outils d’IA et au cloud vont à des fournisseurs étrangers. Les investissements annuels de quatre groupes américains dépassent 400 milliards de dollars.
- Meilleurs arguments contraires : La France exporte aussi des services informatiques (22 milliards en 2024). Le solde des redevances est positif. Une partie de la facturation passe par d’autres pays européens et n’apparaît pas ici.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si la commande publique privilégie des fournisseurs européens | 25 % |  |
| Sinon | 35 % |  |

**Part attribuable à l’IA.** Partielle : l’IA n’est qu’une composante des services informatiques.

**Qui.** Entreprises et administrations clientes ; fournisseurs européens.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Importations de services informatiques en 2024 | 25,2 milliards d’euros | donnée observée | — |
| Pour comparaison : impôt sur les sociétés perçu en 2025 | 96,5 milliards d’euros | donnée observée | — |

**Quand.** Mesure annuelle. **Comment.** Abonnements et achats de capacité de calcul.

**Conséquences.**
- Positive : Accès à des outils performants.
- Négative : Valeur et recettes fiscales localisées ailleurs.

**Qui peut infléchir.** Fournisseurs de modèles d'IA et intégrateurs ; Ministre de l'économie (Roland Lescure) ; Commissaire européen chargé du climat, de la neutralité carbone et de la croissance propre, également responsable de la fiscalité (Wopke Hoekstra) ; Cadre inclusif OCDE/G20 sur l'érosion de la base et le transfert de bénéfices.

**Révision.** Ferait monter : Déficit 2025 supérieur à 4 milliards. Ferait baisser : Déficit 2025 inférieur à 2,5 milliards. À surveiller : Balance des paiements annuelle.

**Ce qui manque.** Chiffre d’affaires réalisé en France par les fournisseurs de modèles.

Preuves du socle : —.

#### EVT-VAL-A4 — Les grands groupes promettent des économies d’IA à leurs actionnaires

**Événement.** Au moins cinq groupes du CAC 40 chiffrent publiquement, dans leurs objectifs financiers, des économies ou des gains attribués à l’IA.
- Territoire : France · population : Sociétés du CAC 40
- Échéance : avant le 31 décembre 2028 · seuil : 5 groupes · conditions : Chiffre publié par le groupe.
- Critère de constat : Communications financières des groupes.
- Statut : observé (deux banques, par la presse) · chemins du socle : VAL-2, INT-1

**Situation de référence (données)** : 72 milliards d’euros de dividendes au titre de 2025 [REF-VAL-CAC40-DIV-EX2025] ; pour un résultat net de 100 milliards, en baisse [REF-VAL-CAC40-RN-2025].

**Estimation Bascule** (2026-11-27) : **80 %**, fourchette de jugement 65 à 90 %, confiance moyenne.

- Point de départ : Deux banques l’ont fait en 2026 : l’une attribue à l’IA la moitié de ses gains d’efficacité à venir, l’autre annonce 500 à 600 millions d’euros d’économies possibles.
- Ce qui pousse vers le haut : Les investisseurs demandent ces chiffres. Une fois annoncée, une économie engage la direction.
- Meilleurs arguments contraires : Les deux cas ne sont connus que par la presse. Des groupes préfèrent ne pas lier leurs réductions de coûts à l’IA.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-BDF-01] entreprises de 20 salariés et plus déclarant utiliser ou prévoir d'utiliser l'IA en 2026, France, 25 février - 3 avril 2026 → 2026-2029 (trois ans) : Entreprises prévoyant une baisse de leurs effectifs du fait des technologies d'IA au cours des trois prochaines années — **21 % en part brute (dont 19 % baisse « modérée ») ; 14 % en solde net** % des entreprises. Type : intention déclarée d'entreprises. Note sur la source : Banque centrale nationale ; enquête large et représentative des entreprises françaises de 20 salariés et plus.

**Part attribuable à l’IA.** Par construction.

**Qui.** Salariés des fonctions visées ; actionnaires.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Dividendes rapportés au résultat net du CAC 40 | 72 % du résultat net | calcul Bascule | Aucun lien établi avec l’IA. |

**Quand.** 2027-2028. **Comment.** Plans stratégiques.

**Conséquences.**
- Positive : Transparence sur l’affectation attendue des gains.
- Négative : Les gains sont fléchés vers la rentabilité avant toute négociation.

**Qui peut infléchir.** Actionnaires et conseils d'administration des grands employeurs ; BNP Paribas ; Société Générale ; Secrétaire générale de la CFDT (Marylise Léon) ; Secrétaire générale de la CGT (Sophie Binet).

**Révision.** Ferait monter : Troisième groupe en 2027. Ferait baisser : Déconvenues publiques sur des projets d’IA. À surveiller : Présentations de résultats annuels.

**Ce qui manque.** Communications financières originales non lues (sites bloqués).

Preuves du socle : E01.

### B. Prospérité largement partagée

Les gains se retrouvent dans les salaires, dans des prix plus bas et dans les dispositifs de partage. Chemins du socle : VAL-1.

**Les décisions qui orientent ce chemin.** Décisions de négociation salariale, branche par branche et entreprise par entreprise, et décisions publiques sur le salaire minimum et les dispositifs de partage.

- Arbitrages : Augmenter les salaires, verser une prime ponctuelle, ou ne rien changer. Pour l’État : revaloriser le salaire minimum au-delà de la règle, ou renvoyer aux branches. Favoriser l’intéressement et la participation, ou les intégrer au calcul des allègements pour dégager des recettes.
- Qui les prend, avec quelle marge : Négociateurs de branche et d’entreprise : des milliers de négociations sans décideur unique. Gouvernement : fixe le salaire minimum ; a renvoyé en novembre 2026 la hausse des autres salaires aux branches. Parlement : dispositifs de partage de la valeur.
- Contraintes : Faible progression de la productivité. État des finances sociales. Plus aucune règle européenne n’impose de tenir compte de la productivité dans le salaire minimum.
- Personnes affectées qui ne sont pas représentées : Salariés des branches aux minima inférieurs au salaire minimum. Indépendants et salariés des sous-traitants, hors des accords de partage.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-VAL-B1 — Les salaires réels repartent

**Événement.** Le pouvoir d’achat du salaire net moyen du secteur privé progresse d’au moins 0,6 % par an en moyenne.
- Territoire : France · population : Salariés du privé
- Échéance : moyenne 2026-2030, publiée en 2031 · seuil : 0,6 % par an
- Critère de constat : Insee, séries longues sur les salaires.
- Statut : non observé · chemins du socle : VAL-1

**Situation de référence (données)** : +0,2 % par an de 2019 à 2025, contre +0,6 % par an de 1996 à 2019 [REF-VAL-SAL-REEL-2019-2025] ; salaire net moyen : 2 797 euros par mois en 2025 [REF-VAL-SAL-MOY-NET-2025].

**Estimation Bascule** (2026-11-27) : **30 %**, fourchette de jugement 15 à 45 %, confiance moyenne.

- Point de départ : Il faudrait revenir au rythme d’avant 2019, après six ans à 0,2 %.
- Ce qui pousse vers le haut : Rebond de la productivité en 2025. Les projections de retraites supposent que les salaires suivent la productivité.
- Meilleurs arguments contraires : Aucune règle ne garantit ce lien. Les gains éventuels de l’IA sont annoncés d’abord aux actionnaires. Chômage en hausse chez les jeunes.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-VAL-COR-02] COR, France, 2026 → horizon des projections (2070) : Hypothèse sur laquelle reposent les projections : la rémunération horaire suit la productivité horaire (partage de la VA stable) — **0,7** % par an (productivité horaire, scénario de référence). Type : projection de modèle.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si la productivité progresse d’au moins 1 % par an (dossier emploi) | 55 % |  |
| Sinon | 20 % |  |

**Part attribuable à l’IA.** Faible.

**Qui.** Salariés du privé.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Gain mensuel après cinq ans à 0,6 % par an | 84,9 euros nets constants par mois | calcul Bascule | Seuil appliqué au salaire moyen de 2025. |
| Gain mensuel après cinq ans à 0,2 % par an | 28,1 euros nets constants par mois | calcul Bascule | Rythme 2019-2025 prolongé. |

**Quand.** Mesure annuelle. **Comment.** Négociations de branche et d’entreprise.

**Conséquences.**
- Positive : Pouvoir d’achat ; cotisations.

**Qui peut infléchir.** Négociateurs salariaux de branche et d'entreprise ; Ministre chargé du travail et de l'emploi (Jean-Pierre Farandou) ; Président du groupe d'experts sur le SMIC (Stéphane Carcillo) ; Président du MEDEF (Patrick Martin) ; Secrétaire générale de la CFDT (Marylise Léon) ; Secrétaire générale de la CGT (Sophie Binet).

**Révision.** Ferait monter : Salaire réel 2026 en hausse de plus de 0,8 %. Ferait baisser : Nouvelle année sous 0,3 %. À surveiller : Insee, salaires annuels. Urssaf, salaire moyen par tête.

Preuves du socle : E1101.

#### EVT-VAL-B2 — Les primes de partage touchent plus de salariés

**Événement.** Au moins 20 % des salariés du privé perçoivent une prime de partage de la valeur.
- Territoire : France · population : Salariés du privé
- Échéance : année 2029 · seuil : 20 %
- Critère de constat : Insee.
- Statut : en recul · chemins du socle : VAL-1

**Situation de référence (données)** : 15,1 % des salariés en 2025 [REF-VAL-PPV-PART-2025] ; 3,4 milliards d’euros versés en 2025, contre 5,3 milliards en 2023 [REF-VAL-PPV-MONTANT-2025] ; 19,8 % des salariés des entreprises de moins de 10 salariés couverts par un dispositif d’épargne salariale [REF-VAL-ES-COUV-MOINS10-2024].

**Estimation Bascule** (2026-11-27) : **15 %**, fourchette de jugement 5 à 25 %, confiance moyenne.

- Point de départ : Le montant versé a baissé d’un tiers en deux ans.
- Ce qui pousse vers le haut : Obligation de partage dans les entreprises de 11 à 49 salariés remplissant les conditions.
- Meilleurs arguments contraires : Fin du régime fiscal le plus favorable. Le projet de budget social pour 2027 prévoit d’intégrer intéressement et participation au calcul des allègements, pour 3,7 milliards d’euros de recettes : l’incitation diminue.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si cette mesure est abandonnée et le régime favorable rétabli | 30 % |  |
| Si elle est adoptée | 10 % |  |

**Part attribuable à l’IA.** Sans lien établi avec l’IA.

**Qui.** Salariés des entreprises qui versent ; ceux des très petites entreprises restent à l’écart.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Baisse du montant versé entre 2023 et 2025 | 1,90 milliards d’euros | calcul Bascule | Le chiffre de 2023 vient du lot emploi (PREC-PV-FR-01). |

**Quand.** Mesure annuelle. **Comment.** Décision de l’employeur ou accord.

**Conséquences.**
- Positive : Partage ponctuel.
- Négative : Substitution possible à des hausses de salaire durables.

**Qui peut infléchir.** Ministre chargé du travail et de l'emploi (Jean-Pierre Farandou) ; Président et rapporteur général de la commission des affaires sociales du Sénat (Philippe Mouiller) ; Rapporteur général du PLFSS à la commission des affaires sociales de l'Assemblée nationale (Thibault Bazin) ; Président du MEDEF (Patrick Martin) ; Secrétaire générale de la CFDT (Marylise Léon).

**Révision.** Ferait monter : Hausse de la part en 2026. Ferait baisser : Adoption de la mesure. À surveiller : Loi de financement de la sécurité sociale pour 2027.

**Ce qui manque.** Bilan officiel de l’accord de 2023 sur le partage de la valeur : non trouvé.

Preuves du socle : —.

### C. Protection sociale et revenus détachés de l’emploi

Si le travail rémunéré pèse moins, qui finance la protection sociale, et de quoi vivent ceux qui n’ont pas d’emploi ? Chemins du socle : TRA-3, CL-LIEN-01, CL-LIEN-02.

**Les décisions qui orientent ce chemin.** Décisions du Parlement, chaque année, dans les lois de finances et de financement de la sécurité sociale ; décisions de l’État sur la répartition des recettes entre caisses.

- Arbitrages : Asseoir le financement sur le travail, la consommation, le capital, ou une assiette nouvelle liée à l’automatisation. Compenser ou non les exonérations de cotisations. Étendre, fusionner ou conditionner les minima sociaux.
- Qui les prend, avec quelle marge : Gouvernement : propose les budgets ; les deux budgets pour 2027 ont été rejetés en première lecture à l’Assemblée. Parlement : cinq tentatives de taxation de l’IA ou des robots depuis 2025, toutes rejetées ou retirées. Organismes sociaux et partenaires sociaux : gèrent des caisses dont l’État modifie les recettes.
- Contraintes : Déficit des régimes de base (21,6 milliards d’euros en 2025). Absence de majorité stable. Assiette mobile : une taxe nationale sur l’IA se contourne.
- Personnes affectées qui ne sont pas représentées : Foyers qui ne demandent pas les aides auxquelles ils ont droit (un tiers des éligibles au RSA). Jeunes de 18 à 25 ans, exclus du RSA. Générations futures de cotisants et de retraités.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-VAL-C1 — Une contribution sur l’IA ou les robots est créée

**Événement.** Une contribution fiscale ou sociale assise spécifiquement sur l’IA, les robots ou l’automatisation est promulguée.
- Territoire : France · population : Entreprises
- Échéance : avant le 31 décembre 2030 · seuil : promulgation
- Critère de constat : Journal officiel.
- Statut : non observé : cinq tentatives rejetées ou retirées · chemins du socle : TRA-3, CL-LIEN-01, CL-LIEN-02

**Situation de référence (données)** : la taxe sur les services numériques rapporte environ 700 millions d’euros [REF-VAL-TSN-2024] ; cotisations sociales : 498,7 milliards d’euros en 2025 [REF-VAL-FISC-COTSOC-2025].

**Estimation Bascule** (2026-11-27) : **10 %**, fourchette de jugement 5 à 20 %, confiance moyenne.

- Point de départ : Depuis octobre 2025 : une proposition de loi sans suite, un amendement retiré, trois amendements rejetés. Le gouvernement propose au contraire une aide fiscale à l’automatisation.
- Ce qui pousse vers le haut : Déficit des régimes sociaux. Précédent de la taxe sur les services numériques, créée en 2019.
- Meilleurs arguments contraires : Aucune des cinq tentatives n’a passé la commission. En Corée du Sud, réduire l’avantage fiscal à l’automatisation a fait baisser les installations de robots de 28 % sans effet sur l’emploi. Assiette difficile à définir et facile à déplacer.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si une majorité favorable gouverne après 2027 | 30 % |  |
| Sinon | 5 % |  |

**Part attribuable à l’IA.** Sans objet.

**Qui.** Entreprises qui automatisent ; régimes sociaux.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Rendement de la taxe sur les services numériques rapporté à l’impôt sur les sociétés | 0,73 % | calcul Bascule | Ordre de grandeur de ce que rapporte une taxe sectorielle. |

**Quand.** Lois de finances. **Comment.** Amendement ou article de loi de finances.

**Conséquences.**
- Positive : Recette nouvelle.
- Négative : Frein possible à l’investissement.

**Qui peut infléchir.** Commission des finances de l'Assemblée nationale (Éric Coquerel) ; Commission des finances du Sénat (Thierry Cozic) ; Auteurs de propositions de loi et d'amendements 2024-2026 sur la taxation de l'IA, des robots, du numérique et des hauts patrimoines (PPL n° 1930 et amendement PLFSS 2026 n° 40 : Christelle D'Intorni et al.) ; Ministre chargé de la fonction publique (David Amiel) ; Ministre de l'économie (Roland Lescure) ; Cour des comptes (Amélie de Montchalin).

**Révision.** Ferait monter : Rapport officiel chiffrant l’effet de l’IA sur les assiettes. Ferait baisser : Adoption de l’aide fiscale à l’automatisation. À surveiller : Lois de finances annuelles.

**Ce qui manque.** Aucun chiffrage public d’une telle contribution.

Preuves du socle : —.

#### EVT-VAL-C2 — L’État subventionne l’automatisation

**Événement.** Le suramortissement « industrie 4.0 », qui couvre la robotique et l’IA générative, entre en vigueur.
- Territoire : France · population : Entreprises industrielles
- Échéance : avant le 30 juin 2027 · seuil : disposition promulguée
- Critère de constat : Loi de finances pour 2027 ou texte équivalent.
- Statut : proposé dans le projet de budget pour 2027 · chemins du socle : TRA-3, CL-LIEN-01, CL-LIEN-02

**Situation de référence (données)** : investissement des sociétés non financières : 348 milliards d’euros en 2025 [REF-VAL-CN-FBCF-SNF-2025].

**Estimation Bascule** (2026-11-27) : **50 %**, fourchette de jugement 30 à 70 %, confiance faible.

- Point de départ : La mesure figure à l’article 9 du projet ; la partie recettes a été rejetée à l’Assemblée par 458 voix contre 0.
- Ce qui pousse vers le haut : Mesure consensuelle à droite et au centre ; précédent jusqu’en 2020.
- Meilleurs arguments contraires : Budget sans majorité ; issue de la procédure inconnue au 27 novembre 2026. Une loi spéciale reconduirait les recettes sans mesure nouvelle.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Industriels, surtout petites et moyennes entreprises ; salariés des postes automatisés.

**Quand.** 2027. **Comment.** Déduction fiscale de 40 à 80 % de l’investissement selon la taille.

**Conséquences.**
- Positive : Modernisation de l’industrie.
- Négative : Dépense fiscale ; incitation à remplacer du travail.

**Qui peut infléchir.** Ministre de l'économie (Roland Lescure) ; Ministre chargé de la fonction publique (David Amiel) ; Commission des finances de l'Assemblée nationale (Éric Coquerel) ; Commission des finances du Sénat (Thierry Cozic).

**Révision.** Ferait monter : Maintien de l’article au Sénat. Ferait baisser : Budget adopté par une loi spéciale sans mesures nouvelles. À surveiller : Suite de la discussion budgétaire.

**Ce qui manque.** Coût budgétaire de la mesure.

Preuves du socle : —.

#### EVT-VAL-C3 — Un revenu détaché de l’emploi est étendu

**Événement.** Une loi crée un revenu de base, ouvre le RSA aux 18-25 ans, ou crée une allocation unifiée.
- Territoire : France · population : Ménages à bas revenus
- Échéance : avant le 31 décembre 2030 · seuil : deux événements distincts
- Critère de constat : Journal officiel.
- Statut : non observé · chemins du socle : TRA-3, CL-LIEN-01, CL-LIEN-02

**Situation de référence (données)** : 1,89 million de foyers au RSA en juin 2026 [REF-VAL-PREST-RSA-EFF-2026-06] ; 4,73 millions de foyers à la prime d’activité [REF-VAL-PREST-PA-EFF-2026-06] ; 31,6 milliards d’euros de minima sociaux en 2023 [REF-VAL-PREST-MINSOC-TOT-DEP-2023].

**Estimation Bascule** (2026-11-27, confiance faible) :

| Seuil ou issue | Valeur centrale | Fourchette de jugement |
|---|---|---|
| Allocation unifiée fusionnant plusieurs aides | 30 % | 15 à 45 % |
| Revenu de base ou RSA ouvert aux 18-25 ans | 10 % | 5 à 15 % |

- Point de départ : Le projet d’allocation unifiée a été retiré en mai 2026 pour être retravaillé ; aucune proposition de revenu de base n’a été déposée depuis 2024.
- Ce qui pousse vers le haut : Les expériences étrangères ne montrent pas de retrait du travail : en Allemagne, 1 200 euros par mois pendant trois ans sans baisse des heures. La prime d’activité a été créée en 2016 et a vite dépassé les prévisions de recours.
- Meilleurs arguments contraires : Contrainte budgétaire. Priorité politique donnée à l’activité. Les expériences portent sur de petits groupes et ne disent rien d’un financement généralisé.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si une majorité favorable gouverne après 2027 | 25 % | probabilité d’un revenu de base ou d’un RSA jeunes |
| Sinon | 5 % |  |

**Part attribuable à l’IA.** Faible : le débat précède l’IA.

**Qui.** Jeunes de 18 à 25 ans, foyers qui ne recourent pas aux aides, travailleurs pauvres.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Dépense moyenne par foyer au RSA | 553 euros par mois | calcul Bascule | Dépense 2023 rapportée aux allocataires de fin 2024 : années différentes, ordre de grandeur. |

**Quand.** Après 2027. **Comment.** Loi.

**Conséquences.**
- Positive : Moins de non-recours si l’aide est automatique.
- Négative : Coût ; conditionnalité accrue possible.

**Qui peut infléchir.** Premier ministre (Sébastien Lecornu) ; Ministre de la santé, des familles, de l'autonomie et des personnes handicapées (Stéphanie Rist) ; Conseils départementaux ; Caisse nationale des allocations familiales ; Secours Catholique - Caritas France ; Rapporteur général du PLFSS à la commission des affaires sociales de l'Assemblée nationale (Thibault Bazin).

**Révision.** Ferait monter : Dépôt d’un projet de loi. Ferait baisser : Nouveau report. À surveiller : Programmes de 2027. Projets de loi de finances.

**Ce qui manque.** Sondage représentatif récent sur le revenu universel : non trouvé.

Preuves du socle : E500, E501, E507, E509, E1137, E1138.

#### EVT-VAL-C4 — Le financement de la protection sociale dépend moins du travail

**Événement.** La part des recettes des régimes de base assise sur les revenus d’activité descend à 78 % ou moins.
- Territoire : France · population : Régimes obligatoires de base et fonds de solidarité vieillesse
- Échéance : année 2030 · seuil : 78 %
- Critère de constat : Rapport d’évaluation des politiques de sécurité sociale, annexé au projet de loi de financement.
- Statut : non observé · chemins du socle : TRA-3, CL-LIEN-01, CL-LIEN-02

**Situation de référence (données)** : 81,5 % en 2025 [REF-VAL-PS-PARTREVACT-2025] ; 3,5 % assis sur les revenus du capital [REF-VAL-PS-PARTCAPITAL-2025] ; 86,8 milliards d’euros d’exonérations de cotisations [REF-VAL-PS-EXO-TOTAL-2025] ; solde : -21,6 milliards d’euros [REF-VAL-PS-SOLDE-2025].

**Estimation Bascule** (2026-11-27) : **20 %**, fourchette de jugement 10 à 35 %, confiance moyenne.

- Point de départ : Cette part évolue lentement, par transferts de taxe sur la valeur ajoutée ou de contribution sociale généralisée.
- Ce qui pousse vers le haut : L’État a déjà affecté de la taxe sur la valeur ajoutée aux régimes sociaux. Déficit persistant.
- Meilleurs arguments contraires : Aucune réforme d’assiette n’est engagée. Les mesures en discussion élargissent au contraire l’assiette salariale.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-VAL-REPSS-01] administration, France, 2026 → 2029 : Solde des régimes obligatoires de base et du FSV en 2029 sans mesure nouvelle — **-23,7** milliards d'euros. Type : prévision ponctuelle. Note sur la source : administration responsable des comptes.
- [PUB-VAL-COR-01] COR (projections conventionnelles), France, 2026 → 2070 : Solde du système de retraite en 2070 selon la croissance annuelle de la productivité horaire du travail (0,4 % / 0,7 % / 1,0 %) — **-3,1 (0,4 %) ; -2,4 (0,7 %, référence) ; -1,7 (1,0 %)** % du PIB. Type : projection de modèle.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si une recette nouvelle non salariale est affectée | 45 % |  |
| Sinon | 10 % |  |

**Part attribuable à l’IA.** Sans lien direct.

**Qui.** Cotisants, retraités, assurés.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Recettes assises sur les revenus d’activité | 530 milliards d’euros | calcul Bascule | Part appliquée aux recettes brutes de 2025. |
| Effet d’une masse salariale inférieure de 1 % sur ces recettes | 5,30 milliards d’euros par an | calcul Bascule | HYPOTHÈSE de proportionnalité ; simulation, pas prévision. |

**Quand.** Lois de financement. **Comment.** Transfert de recettes.

**Conséquences.**
- Positive : Financement moins exposé à une baisse de l’emploi.
- Négative : Report sur la consommation, donc sur tous les ménages.

**Qui peut infléchir.** Ministre chargé de la fonction publique (David Amiel) ; Ministre de la santé, des familles, de l'autonomie et des personnes handicapées (Stéphanie Rist) ; Président et rapporteur général de la commission des affaires sociales du Sénat (Philippe Mouiller) ; Rapporteur général du PLFSS à la commission des affaires sociales de l'Assemblée nationale (Thibault Bazin) ; Haut Conseil du financement de la protection sociale ; Cour des comptes (Amélie de Montchalin) ; Présidence de l'Unédic (Patricia Ferrand) ; Présidence du régime de retraite complémentaire Agirc-Arrco (Diane Milleron-Deperrois).

**Révision.** Ferait monter : Affectation d’une nouvelle fraction de taxe. Ferait baisser : Élargissement de l’assiette salariale voté en loi de financement. À surveiller : Lois de financement annuelles.

**Ce qui manque.** Aucun rapport officiel sur l’effet de l’IA sur les assiettes sociales.

Preuves du socle : E1086, E4625.

## 6. Conséquences par groupe

Aucune note globale : un même chemin améliore la situation d’un groupe et dégrade celle d’un autre.

| Groupe | Si la concentration domine (A) | Si le partage domine (B) | Si la protection sociale est refinancée (C) |
|---|---|---|---|
| Salariés des grandes entreprises | Gains annoncés aux actionnaires avant toute négociation | Hausses de salaire, primes | Peu d’effet direct |
| Salariés des très petites entreprises | À l’écart | Peu couverts par les dispositifs de partage | Dépendent des prestations |
| Indépendants et sous-traitants | Prix tirés vers le bas par les clients | Hors des accords | Protection sociale plus faible que les salariés |
| Détenteurs de patrimoine financier | Valorisation | Rendements plus faibles | Fiscalité possible |
| Ménages à bas revenus | Aucun gain | Prix plus bas | Aides étendues ou fusionnées |
| Finances publiques | Assiettes qui s’érodent si les profits sont localisés ailleurs | Cotisations en hausse | Dépense ou recette nouvelle selon l’option |

## 7. Acteurs : qui peut infléchir quoi

Titulaires vérifiés le 27/11/2026 sur une source officielle ou institutionnelle. La capacité d’agir n’est ni un soutien à un chemin, ni une responsabilité juridique. Détail, sources et actes dans `donnees/acteurs.csv`.

| Rôle | Titulaire | Levier réel et contraintes | Acte ou décision documenté | Chemins |
|---|---|---|---|---|
| Actionnaires et conseils d'administration des grands employeurs | non vérifié | Décident de l’affectation des résultats ; contraints par les attentes de rendement. | 72 milliards d’euros de dividendes du CAC 40 au titre de 2025, pour un résultat en baisse ; aucun lien établi avec l’IA. | A |
| BNP Paribas | non vérifié | Stratégie et objectifs financiers du groupe. | Selon la presse, l’IA doit fournir environ la moitié des gains d’efficacité à venir. | A |
| Ministre chargé de la fonction publique | David Amiel | Budget de l’État et comptes sociaux. | Projet de budget pour 2027 : l’État doit « bénéficier des gains de productivité permis par l’IA » ; achats de prestations numériques en baisse de 9 %. | Tronc, C |
| Ministre de l'économie | Roland Lescure | Fiscalité des entreprises. | Article 9 du projet de budget pour 2027 : suramortissement « industrie 4.0 » couvrant robotique et IA générative. | A, C |
| Commission des finances de l'Assemblée nationale | Éric Coquerel | Examine et amende les lois de finances. | Rejet en commission, le 4 octobre 2026, d’une contribution de 1 % sur les dépenses de robots et d’IA ; partie recettes du budget rejetée par 458 voix contre 0. | C |
| Président et rapporteur général de la commission des affaires sociales du Sénat | Philippe Mouiller | Examine les lois de financement de la sécurité sociale. | Report au 1er avril 2027 de la mesure intégrant intéressement et participation au calcul des allègements, adopté le 12 novembre 2026. | B, C |
| Ministre chargé du travail et de l'emploi | Jean-Pierre Farandou | Salaire minimum, extension des accords de branche. | Hausse du salaire minimum de 1,6 % au 1er décembre 2026 ; renvoi des autres salaires aux branches ; comité de suivi des salaires installé le 12 novembre 2026. | B |
| Président du groupe d'experts sur le SMIC | Stéphane Carcillo | Avis annuel sur le salaire minimum. | Non saisi pour la hausse en cours d’année. | B |
| Négociateurs salariaux de branche et d'entreprise | non vérifié | Milliers de négociations décentralisées, sans décideur unique. | Décret du 10 novembre 2026 réduisant les allègements dans les branches dont les minima sont sous le salaire minimum. | B |
| Cour des comptes | Amélie de Montchalin | Contrôle et recommandations ; pas de pouvoir de décision. | Rapport d’octobre 2026 sur le redressement des comptes sociaux. | C |
| Cour de justice de l'Union européenne | non vérifié | Interprète et annule le droit européen. | Arrêt du 11 novembre 2025 annulant l’obligation de tenir compte de la productivité dans le salaire minimum. | B |
| Cadre inclusif OCDE/G20 sur l'érosion de la base et le transfert de bénéfices | non vérifié | Règles fiscales internationales. | Accord du 5 janvier 2026 exemptant largement les groupes américains de deux règles de l’impôt minimum mondial (lu par un cabinet d’avocats). | A |
| Conseils départementaux | non vérifié | Versent le RSA ; expérimentations locales. | Expérimentation « territoires zéro non-recours » : rapport intermédiaire du 3 octobre 2026, sans chiffre sur le recours. | C |

Non vérifiés sur source officielle, donc non nommés : directions de la sécurité sociale, de la législation fiscale, des finances publiques et du Trésor, caisses nationales, présidences du Haut Conseil du financement de la protection sociale, du Conseil d’orientation des retraites et du Conseil d’analyse économique, dirigeants des deux banques.

## 8. Les choix qui déplacent le plus les probabilités

| Choix | Événement | Sans ce choix | Avec ce choix | Qui décide |
|---|---|---|---|---|
| Une majorité favorable à une contribution sur l’automatisation gouverne après 2027 | EVT-VAL-C1 Une contribution sur l’IA ou les robots est créée | 5 % | 30 % | Électeurs, Parlement |
| La productivité repart (au moins 1 % par an) | EVT-VAL-B1 Les salaires réels repartent | 20 % | 55 % | Entreprises ; aucune décision unique |
| Abandon de la mesure intégrant intéressement et participation aux allègements | EVT-VAL-B2 Les primes de partage touchent plus de salariés | 10 % | 30 % | Parlement, gouvernement |
| Affectation d’une recette non salariale aux régimes sociaux | EVT-VAL-C4 Le financement de la protection sociale dépend moins du travail | 10 % | 45 % | Parlement |
| Les grands acheteurs renégocient leurs contrats en invoquant l’IA | EVT-VAL-T1 Les services intellectuels deviennent moins chers | 10 % | 25 % | Directions des achats, État |

Ces écarts sont des estimations Bascule de confiance faible. La répartition d’un gain se joue dans des décisions identifiables : un conseil d’administration qui distribue, une branche qui négocie, un Parlement qui vote une assiette. Quand aucune règle ne fixe le partage, ce sont les rapports de force existants qui décident ; ne pas légiférer est aussi une décision.

## 9. Ce que d’autres ont estimé

| Code | Qui | Événement de l’auteur | Territoire | Échéance | Valeur | Type |
|---|---|---|---|---|---|---|
| PUB-VAL-FRI-01 | économistes (médiane pondérée) | Part du patrimoine national détenue par les 10 % des ménages les plus riches aux États-Unis, en 2030 et 2050, inconditionnellement et sous le scénario | États-Unis | 2030 et 2050 | 73,2 (2030) ; 75,0 (2050) ; scénario rapide : 75,0 (2030) et 80,0 (2050) % du patrimoine national | médiane d'un panel |
| PUB-VAL-LEAP-01 | experts (médiane) ; superprévisionnistes | Part du patrimoine national détenue par les 10 % les plus riches aux États-Unis au début de 2030 et de 2050, selon le scénario de progrès de l'IA | États-Unis | début 2030 et début 2050 | 73 (2030) ; 75 (2050) ; rapide : 76 (2030) et 81 (2050) ; lent : 72 et 75 % du patrimoine national | médiane d'un panel |
| PUB-VAL-FMI-01 | services du FMI (modèle calibré sur le Royaume-Uni) | Effet de l'adoption de l'IA sur le revenu total par centile, scénario de forte complémentarité, à baisse de part du travail donnée (-5,5 points) | Royaume-Uni (calibrage) ; | long terme du modèle (non daté | -2 (revenu total des bas revenus) ; +8 (haut de distribution) ; production +10 environ % de variation du revenu  | projection de modèle |
| PUB-VAL-KOR-01 | auteurs (scénarios de modèle) | Trajectoire des salaires si l'automatisation complète (AGI) est atteinte en 20 ans (référence) ou 5 ans (agressif) | Économie théorique (calib | 20 ans ou 5 ans selon le scéna | effondrement des salaires environ 3 ans après le début dans le scénario agressif ; croissance de régime 18 % p scénario qualitatif chiff | scénario |
| PUB-VAL-COR-01 | COR (projections conventionnelles) | Solde du système de retraite en 2070 selon la croissance annuelle de la productivité horaire du travail (0,4 % / 0,7 % / 1,0 %) | France | 2070 | -3,1 (0,4 %) ; -2,4 (0,7 %, référence) ; -1,7 (1,0 %) % du PIB | projection de modèle |
| PUB-VAL-COR-02 | COR | Hypothèse sur laquelle reposent les projections : la rémunération horaire suit la productivité horaire (partage de la VA stable) | France | horizon des projections (2070) | 0,7 % par an (productivité ho | projection de modèle |
| PUB-VAL-REPSS-01 | administration | Solde des régimes obligatoires de base et du FSV en 2029 sans mesure nouvelle | France | 2029 | -23,7 milliards d'euros | prévision ponctuelle |
| PUB-VAL-PILIER2-01 | administration (PLF 2026) | Recette de l'imposition minimale mondiale (pilier 2) en France en 2026 | France | 2026 | 500 millions d'euros | prévision ponctuelle |
| PUB-FRI-06 | économistes (médiane pondérée) | Part du travail dans la production (labor share) aux États-Unis en 2030 | États-Unis | 2030 et 2050 | 54,3 (inconditionnel 2030) ; 52,0 (rapide 2030) ; 50,0 (inconditionnel 2050) ; 45,0 (rapide 2050) % de la production | médiane d'un panel |
| PUB-LEAP-04 | experts (médiane) | Part du travail (labor share) du secteur privé non agricole des États-Unis | États-Unis | 2026, 2030, 2040 | 58 (2026) ; 56 (2030) ; 51 (2040, experts) % de la valeur ajoutée | médiane d'un panel |

Presque toutes les prévisions chiffrées portent sur les États-Unis. Aucune institution française n’a publié de projection de l’effet de l’IA sur le partage de la valeur ou sur les assiettes sociales.

## 10. Limites

- **Estimations non calibrées, d’un seul estimateur**, qui est un modèle d’IA développé par une entreprise du secteur. Aucun expert, acteur ni lecteur ne les a relues. Le registre `donnees/estimations_registre.csv` permettra de les confronter aux résultats.
- **Grandeurs distinctes** : taux de marge, part des salaires, dividendes, inégalités de salaires, de niveau de vie et de patrimoine ne se comparent pas entre elles.
- **Attribution** : aucune des séries ne permet d’isoler l’effet de l’IA.
- **Lus par la presse ou par un tiers** : annonces des deux banques, accord fiscal international, données d’épargne salariale.
- **Budgets pour 2027** : issue inconnue au 27 novembre 2026 (commission mixte, nouvelle lecture, procédure d’exception).
- **Non trouvés** : bilan de l’accord de 2023 sur le partage de la valeur, chiffrage d’une contribution sur l’IA, rapport officiel sur l’IA et les assiettes sociales, sondage représentatif sur le revenu universel.
- Contrôles de la session principale : taux de marge, salaires, patrimoine, hypothèse des projections de retraites, projet de budget, amendement rejeté, vote de rejet et rapport de la Cour des comptes relus dans les pièces.
- **Simulations** : les calculs marqués « hypothèse » donnent des ordres de grandeur conditionnels. Aucun n’est une prévision.
