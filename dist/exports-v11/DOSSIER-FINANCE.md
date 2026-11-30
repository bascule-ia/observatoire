# Impacts de l’IA sur la finance : financement, bulle possible, comportements synchronisés — dossier chiffré

Bascule IA, V11, 27/11/2026. Territoire : France, États-Unis pour les marchés. Horizon : fin 2028. Rien n’est intégré au dépôt ni publié ; personne n’a été contacté.

**Statut des chiffres.** Trois sortes de nombres, toujours étiquetés : des **données observées** (statistique publique, avec sa source), des **probabilités publiées** par d’autres (avec leur auteur et leur événement), et des **estimations Bascule** : jugements de l’observatoire, datés, argumentés, révisables. Une estimation Bascule n’est ni un fait, ni une probabilité publiée ; sa fourchette est une fourchette de jugement, pas un intervalle statistique ; elle n’est pas calibrée et vient d’un seul estimateur (`02-METHODE-D-ESTIMATION.md`). Un calcul d’impact qui dépend d’un paramètre hypothétique est une simulation, pas une prévision.

## 1. En bref

- **Une correction est en cours** : l’indice américain des valeurs technologiques a perdu environ 13 % depuis octobre 2026. Estimation Bascule : 25 % (15 à 40 %) qu’il perde 30 % ou plus d’ici fin 2027 ; une chance sur deux pour 20 %.
- **Aucune institution ne publie de probabilité de krach** : quatre banques centrales ou autorités alertent, sans chiffrer. Le FMI chiffre un scénario, pas une prévision : jusqu’à −0,4 % de PIB mondial en 2028.
- **Les montants engagés sont sans précédent** : environ 465 milliards de dollars investis par cinq groupes sur un exercice ; plus de 3 000 milliards d’engagements hors bilan ; 31 % des émissions obligataires de qualité.
- **Les arguments rassurants existent** : quatre groupes sur cinq financent encore leurs dépenses par leur exploitation ; les valorisations rapportées aux bénéfices attendus sont proches de la moyenne ; les banques françaises sont jugées peu exposées et bien capitalisées.
- **L’épargne française est exposée sans que l’on sache de combien** : 199 milliards d’euros de fonds d’actions dans l’assurance vie en unités de compte ; la part de valeurs technologiques américaines n’est pas publiée.
- **Tout le secteur dépend des mêmes fournisseurs** : 86 % des cas d’IA générative reposent sur des modèles tiers, trois prestataires américains dominent. 15 % (5 à 30 %) qu’un incident de marché soit officiellement attribué à l’IA d’ici fin 2028.
- **Le crédit immobilier français est peu vulnérable à cette échéance** : 10 % (5 à 20 %) que les défauts atteignent 1 %.
- **Qui décide** : cinq ou six directions d’entreprise décident des investissements ; prêteurs et gérants décident de les financer avec l’épargne d’autrui ; les superviseurs alertent mais n’ont rien imposé (15 % (5 à 30 %) d’ici fin 2027).

## 2. L’arbre

```
IMPACTS DE L’IA SUR LA FINANCE : FINANCEMENT, BULLE POSSIBLE, COMPORTEMENTS SYNCHRONISÉS (France, États-Unis pour les marchés, horizon fin 2028)
├─ A. Un financement mieux orienté
│   ├─ EVT-FIN-A1  65 % (45–80)  Les obligations sur l’évaluation de solvabilité par IA s’appliquent enfin
│   ├─ EVT-FIN-A2  50 % (30–65)  Un épargnant sur cinq s’informe auprès d’une IA
├─ B. Surinvestissement puis correction
│   ├─ EVT-FIN-B1  25 % (15–40)  La baisse des valeurs technologiques devient un krach
│   ├─ EVT-FIN-B2  25 % (10–40)  Un grand groupe réduit ses investissements
│   ├─ EVT-FIN-B3  35 % (20–50)  Une grosse dette liée aux centres de données fait défaut
│   ├─ EVT-FIN-B4  15 % (5–30)  Les superviseurs passent de l’alerte à l’exigence
├─ C. Comportements synchronisés et fraude
│   ├─ EVT-FIN-C1  15 % (5–30)  Un incident de marché est attribué à des systèmes d’IA
│   ├─ EVT-FIN-C2  35 % (20–50)  La fraude par manipulation dépasse 650 millions d’euros
├─ D. Des revenus des cadres au crédit immobilier
│   ├─ EVT-FIN-D1  10 % (5–20)  Les défauts de crédit immobilier augmentent nettement
```

Chaque événement se lit de gauche à droite : définition → probabilité → conséquences (qui, combien, quand, comment) → acteurs. Données : `donnees/arbre_finance.json` ; aperçu : `arbre_apercu.html`.

## 3. Tableau comparatif

| Événement | Échéance | Estimation Bascule | Confiance | Ampleur si l’événement se produit | Part attribuable à l’IA |
|---|---|---|---|---|---|
| **EVT-FIN-A1** Les obligations sur l’évaluation de solvabilité par IA s’appliquent enfin | au 31 décembre 2027 | 65 % (45 à 80 %) | moyenne | non chiffrée | Sans objet |
| **EVT-FIN-A2** Un épargnant sur cinq s’informe auprès d’une IA | enquête 2028 | 50 % (30 à 65 %) | faible | non chiffrée | Par construction |
| **EVT-FIN-B1** La baisse des valeurs technologiques devient un krach | avant le 31 décembre 2027 | −20 % ou plus : 50 % ; −30 % ou plus : 25 % ; −50 % ou plus : 5 % | faible | 59,6 milliards d’euros | Forte, mais non exclusive : taux d’intérêt et dette publique comptent aussi |
| **EVT-FIN-B2** Un grand groupe réduit ses investissements | avant le 31 décembre 2027 | 25 % (10 à 40 %) | faible | 465 milliards de dollars | Par construction |
| **EVT-FIN-B3** Une grosse dette liée aux centres de données fait défaut | avant le 31 décembre 2027 | 35 % (20 à 50 %) | faible | 5,23 fois | Par construction |
| **EVT-FIN-B4** Les superviseurs passent de l’alerte à l’exigence | avant le 31 décembre 2027 | 15 % (5 à 30 %) | moyenne | non chiffrée | Par construction |
| **EVT-FIN-C1** Un incident de marché est attribué à des systèmes d’IA | avant le 31 décembre 2028 | 15 % (5 à 30 %) | faible | non chiffrée | Par construction |
| **EVT-FIN-C2** La fraude par manipulation dépasse 650 millions d’euros | année 2027 | 35 % (20 à 50 %) | faible | 41,6 % | Inconnue |
| **EVT-FIN-D1** Les défauts de crédit immobilier augmentent nettement | année 2028 | 10 % (5 à 20 %) | moyenne | 12,8 milliards d’euros | Très faible à cette échéance |

## 4. Ce qui est observé, ce qui ne l’est pas

| Déjà observé (données) | Pas observé à ce jour |
|---|---|
| Baisse de 13 % des valeurs technologiques américaines | Suite de cette baisse |
| Dette et engagements hors bilan en forte hausse | Revenus tirés de l’IA par les grands groupes |
| Financements croisés entre fournisseurs et clients | Exposition des banques et assureurs français |
| Dépendance à trois prestataires | Incident de marché attribué à l’IA |
| Fraude par manipulation : 516 millions d’euros | Part due à l’IA |
| Défauts immobiliers bas | Part des cadres parmi les emprunteurs |

## 5. Les chemins, leurs décisions et leurs événements

### A. Un financement mieux orienté

L’IA affine l’évaluation des risques et le conseil ; le crédit et l’épargne sont mieux alloués, sous des règles qui protègent contre les discriminations. Chemins du socle : FIN-1.

**Les décisions qui orientent ce chemin.** Décisions de chaque banque et assureur sur ses modèles, décisions des régulateurs sur les obligations, et décisions de millions d’épargnants.

- Arbitrages : Prédire plus finement, au risque d’écarter certains emprunteurs. Développer ses modèles, ou acheter ceux de trois fournisseurs américains. Pour un épargnant : demander conseil à un assistant, ou à un conseiller.
- Qui les prend, avec quelle marge : Banques et assureurs : 90 % des entités interrogées par le régulateur des marchés utilisent l’IA ou le prévoient. Autorité de protection des données et législateur européen : obligations des systèmes à haut risque reportées à décembre 2027. Épargnants : 11 % utilisent l’IA comme source d’information, 42 % citent leur conseiller. Régulateur des marchés : enquêtes et doctrine.
- Contraintes : Aux États-Unis, les modèles d’apprentissage profitent moins aux emprunteurs noirs et latinos. Environ 70 % de réponses justes pour des assistants interrogés sur la finance personnelle. Dépendance à des modèles tiers dans 86 % des cas.
- Personnes affectées qui ne sont pas représentées : Emprunteurs refusés sans explication. Épargnants modestes sans conseiller. Clients dont les données entraînent les modèles.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-FIN-A1 — Les obligations sur l’évaluation de solvabilité par IA s’appliquent enfin

**Événement.** Les obligations européennes des systèmes d’IA à haut risque s’appliquent à l’évaluation de la solvabilité des personnes, sans nouveau report.
- Territoire : Union européenne · population : Emprunteurs
- Échéance : au 31 décembre 2027 · seuil : obligations applicables
- Critère de constat : Journal officiel de l’Union européenne.
- Statut : reportées · chemins du socle : FIN-1

**Situation de référence (données)** : 90 % des entités financières interrogées utilisent l’IA ou le prévoient [REF-FIN-AMF-IA-ADOPT] ; 40,4 % des ménages détiennent un crédit [REF-FIN-FBF-MENCREDIT].

**Estimation Bascule** (2026-11-27) : **65 %**, fourchette de jugement 45 à 80 %, confiance moyenne.

- Point de départ : Un report a été adopté en juillet 2026, jusqu’à décembre 2027.
- Ce qui pousse vers le haut : Date fixée par un règlement. Normes techniques en préparation.
- Meilleurs arguments contraires : Précédent du report. Pression de simplification.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Ménages emprunteurs.

**Quand.** Décembre 2027. **Comment.** Obligations de documentation, de contrôle humain, de qualité des données.

**Conséquences.**
- Positive : Recours et explications pour les emprunteurs.
- Négative : Coût de conformité.

**Qui peut infléchir.** Commissaire européenne aux services financiers et à l'union de l'épargne et de l'investissement (Maria Luís Albuquerque) ; Présidente de la CNIL (Marie-Laure Denis) ; AMF et ACPR ; Fédération bancaire française et Association française de la gestion financière.

**Révision.** Ferait monter : Normes publiées en 2027. Ferait baisser : Nouvelle proposition de report. À surveiller : Programme de travail de la Commission.

Preuves du socle : E520, E522, E517, E518.

#### EVT-FIN-A2 — Un épargnant sur cinq s’informe auprès d’une IA

**Événement.** Au moins 20 % des Français citent l’IA comme source d’information avant un placement.
- Territoire : France · population : Adultes
- Échéance : enquête 2028 · seuil : 20 % · conditions : Même question.
- Critère de constat : Baromètre du régulateur des marchés.
- Statut : 11 % en 2026 · chemins du socle : FIN-1

**Situation de référence (données)** : 11 % à l’automne 2026 [REF-FIN-AMF-EPARG-IA] ; 42 % citent leur conseiller [REF-FIN-AMF-EPARG-CONS].

**Estimation Bascule** (2026-11-27) : **50 %**, fourchette de jugement 30 à 65 %, confiance faible.

- Point de départ : Usage général des assistants en forte hausse.
- Ce qui pousse vers le haut : Diffusion rapide des assistants. Offres intégrées par les banques.
- Meilleurs arguments contraires : Une seule mesure connue : pas de tendance. Défiance en matière d’argent.

**Part attribuable à l’IA.** Par construction.

**Qui.** Épargnants.

**Quand.** 2027-2028. **Comment.** Questions posées à des assistants généralistes.

**Conséquences.**
- Positive : Information accessible à ceux qui n’ont pas de conseiller.
- Négative : Environ 30 % de réponses inexactes dans un test.

**Qui peut infléchir.** Présidente de l'Autorité des marchés financiers (Marie-Anne Barbat-Layani) ; Épargnants français ; Associations d'épargnants et de consommateurs ; Laboratoires d'IA cotés ou en voie de cotation.

**Révision.** Ferait monter : 15 % ou plus en 2027. Ferait baisser : Stagnation. À surveiller : Baromètre annuel.

Preuves du socle : E1331.

### B. Surinvestissement puis correction

Les dépenses d’infrastructure, de plus en plus financées par la dette et par des engagements croisés, dépassent les revenus ; une correction se propage à l’épargne et à l’emploi. Chemins du socle : FIN-2, CL-LIEN-06.

**Les décisions qui orientent ce chemin.** Décisions d’investissement de cinq ou six directions d’entreprise, décisions des prêteurs et des fonds, décisions des gérants qui placent l’épargne ; les superviseurs décident des exigences et des tests.

- Arbitrages : Investir pour ne pas être distancé, au risque de surcapacité. Financer hors bilan, par baux et engagements, plutôt que par dette visible. Pour un superviseur : alerter, ou imposer des exigences.
- Qui les prend, avec quelle marge : Directions financières de cinq groupes américains : environ 465 milliards de dollars d’investissements sur leur dernier exercice. Banques centrales et superviseurs : alertes concordantes à l’automne 2026 ; le gouverneur de la Banque de France dit le risque intégré aux tests de résistance. Fonds de crédit privé et banques américaines : exposition proche de 1 000 milliards de dollars pour les grandes banques. Assureurs et gérants français : placent 2 161 milliards d’euros d’assurance vie.
- Contraintes : Concurrence entre groupes. Engagements signés pour des années : plus de 3 000 milliards de dollars hors bilan. Opacité du crédit privé.
- Personnes affectées qui ne sont pas représentées : Épargnants en unités de compte, qui ignorent souvent leur exposition. Salariés dont l’emploi dépend de la conjoncture. Collectivités ayant misé sur des centres de données.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-FIN-B1 — La baisse des valeurs technologiques devient un krach

**Événement.** L’indice Nasdaq 100 clôture au niveau indiqué sous son plus haut d’octobre 2026.
- Territoire : États-Unis · population : Marchés d’actions
- Échéance : avant le 31 décembre 2027 · seuil : −20 %, −30 % ou −50 % par rapport au plus haut · conditions : En clôture, au moins une fois.
- Critère de constat : Cours de l’indice.
- Statut : baisse de 13 % en cours · chemins du socle : FIN-2, CL-LIEN-06

**Situation de référence (données)** : environ −13 % fin novembre 2026 [REF-FIN-BOE-NDX-BAISSE] ; dix entreprises pèsent 41 % du principal indice américain, contre 25 % au sommet de 2000 [REF-FIN-BOE-TOP10-SP] ; cours rapportés aux bénéfices attendus : 18,9, proche de la moyenne de dix ans [REF-FIN-BOE-PER-FWD] ; ratio corrigé du cycle : 41, contre 44 fin 1999 [REF-FIN-AMF-CAPE].

**Estimation Bascule** (2026-11-27, confiance faible) :

| Seuil ou issue | Valeur centrale | Fourchette de jugement |
|---|---|---|
| −20 % ou plus | 50 % | 35 à 65 % |
| −30 % ou plus | 25 % | 15 à 40 % |
| −50 % ou plus | 5 % | 5 à 15 % |

- Point de départ : Aucune institution ne publie de probabilité. Depuis 2000, cet indice a perdu plus de 30 % à trois reprises (2000-2002, 2008, 2022). La baisse est déjà engagée.
- Ce qui pousse vers le haut : Concentration record. Dette et engagements hors bilan en forte hausse. Alertes concordantes de quatre institutions.
- Meilleurs arguments contraires : Bénéfices réels et élevés : le principal fournisseur de puces annonce 116 milliards de dollars de ventes sur un trimestre. Valorisation rapportée aux bénéfices attendus proche de la moyenne. Les annonces de krach sont plus fréquentes que les krachs.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-FIN-BOFA-FMS-OCT26] gérants de fonds interrogés, monde, 2026-10 → non daté : Part des gérants citant une « bulle de l'IA » comme principal risque extrême — **23** % des répondants. Type : enquête d'opinion. Note sur la source : SOURCE INTÉRESSÉE : banque d'investissement (enquête commerciale) ; reprise par une banque centrale.
- [PUB-FIN-HCSF-CORRECTION] autorité macroprudentielle, France ; monde, 2026-03-03 (adoption) → non daté : Exposition des marchés d'actions à une correction désordonnée du fait de la concentration autour de l'IA — **non chiffré** . Type : scénario.
- [PUB-FIN-FPC-AVERT] comité de politique financière, Royaume-Uni ; monde, 2026-11 → non daté : Risque que plusieurs vulnérabilités (financement de l'IA, dette souveraine, crédit risqué) se matérialisent simultanément — **non chiffré** . Type : scénario.
- [PUB-FIN-BCE-AVERT] BCE, zone euro ; monde, 2026-11 → non daté : Risque élevé de nouvelle réévaluation brutale des marchés malgré la modération des ratios de valorisation — **non chiffré** . Type : scénario.
- [PUB-FIN-MOULIN] dirigeant d'une autorité, France ; États-Unis, 2026-05-20 → non daté : Risque d'ajustement brutal des marchés si les investissements massifs dans l'IA aux États-Unis se révèlent moins profitables qu'espéré ; risque intégré aux scénarios de tests de résistance de la Banque de France et de la BCE — **non chiffré** . Type : déclaration d'un dirigeant.
- [PUB-FIN-NYFED-REC] modèle statistique, États-Unis, 2026-10-31 → 2027-10 : Probabilité d'une récession aux États-Unis dans 12 mois (octobre 2027), d'après l'écart de taux 10 ans - 3 mois d'octobre 2026 — **12.4158144300912** % (probabilité de modèle). Type : projection de modèle.

**Part attribuable à l’IA.** Forte, mais non exclusive : taux d’intérêt et dette publique comptent aussi.

**Qui.** Épargnants exposés aux actions ; salariés par ricochet.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Perte sur les fonds d’actions de l’assurance vie française si ces fonds baissaient de 30 % | 59,6 milliards d’euros | calcul Bascule | HYPOTHÈSE : baisse uniforme ; la part de valeurs américaines et technologiques dans ces fonds n’est pas publiée, la perte réelle serait donc différente. |
| Cette perte rapportée au patrimoine financier des ménages | 0,90 % | calcul Bascule | HYPOTHÈSE : même baisse uniforme de 30 %. |

**Quand.** 2027. **Comment.** Révision des attentes de revenus, ventes forcées de positions à effet de levier.

**Conséquences.**
- Positive : Infrastructures qui restent utilisables, comme après les bulles ferroviaire et des télécommunications.
- Négative : Aux États-Unis, l’emploi des technologies de l’information avait reculé pendant trois ans après 2000 ; l’effet de richesse est plus faible en France.

**Qui peut infléchir.** Directions financières des grands groupes technologiques ; Président du conseil des gouverneurs de la Réserve fédérale (Kevin Warsh) ; Présidente de la BCE (Christine Lagarde) ; Gouverneur de la Banque de France, président de l'ACPR, membre de droit du HCSF et du Conseil des gouverneurs de la BCE (Emmanuel Moulin) ; Haut Conseil de stabilité financière (Composition au 3 mars 2026 : Roland Lescure) ; Présidente de l'Autorité des marchés financiers (Marie-Anne Barbat-Layani) ; Présidente de France Assureurs (Florence Lustman).

**Révision.** Ferait monter : Baisse des prévisions d’investissement d’un grand groupe. Défaut d’un emprunteur du secteur. Ferait baisser : Revenus de l’IA publiés et en forte hausse. À surveiller : Résultats trimestriels. Rapports de stabilité financière.

**Ce qui manque.** Part des valeurs technologiques américaines dans l’épargne française.

Preuves du socle : E1340, E1342, E1336, E1343.

#### EVT-FIN-B2 — Un grand groupe réduit ses investissements

**Événement.** L’un des cinq groupes suivis annonce pour un exercice des dépenses d’investissement inférieures d’au moins 10 % à celles de l’exercice précédent.
- Territoire : États-Unis · population : Cinq groupes technologiques
- Échéance : avant le 31 décembre 2027 · seuil : −10 % sur un an · conditions : Prévision officielle ou comptes publiés.
- Critère de constat : Documents déposés auprès du régulateur boursier américain.
- Statut : non observé · chemins du socle : FIN-2, CL-LIEN-06

**Situation de référence (données)** : premier investisseur : 132 milliards de dollars en 2025, 53 en 2023 [REF-FIN-CAPEX-AMZN-2025] ; un groupe investit plus qu’il ne dégage de trésorerie : 56 milliards pour 32 [REF-FIN-CAPEX-ORCL-2026].

**Estimation Bascule** (2026-11-27) : **25 %**, fourchette de jugement 10 à 40 %, confiance faible.

- Point de départ : Les cinq groupes ont tous augmenté leurs dépenses chaque année depuis 2023.
- Ce qui pousse vers le haut : Un groupe a un flux de trésorerie disponible négatif. Marchés déjà en baisse.
- Meilleurs arguments contraires : Quatre groupes sur cinq financent encore leurs dépenses par leur exploitation. Engagements pluriannuels déjà signés. Aucun ne veut être le premier à ralentir.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-FIN-BCE-CAPEX2030] analystes de courtiers, États-Unis, 2026-10-26 → 2030 : Dépenses d'investissement cumulées des grands groupes technologiques américains d'ici 2030 (Alphabet, Amazon, Broadcom, Meta, Microsoft, Nvidia, Oracle) — **5.5** billions (10^12) de dollars US (« about »). Type : projection de modèle. Note sur la source : SOURCES INTÉRESSÉES (courtiers, banques d'investissement) ; reprise par la BCE.
- [PUB-FIN-SEQUOIA-600] investisseur en capital-risque, monde, 2024-06-20 → non daté : Revenu annuel que l'écosystème de l'IA devrait générer pour justifier le rythme de dépenses d'infrastructure (écart à combler) — **600** milliards de dollars US par an. Type : projection de modèle. Note sur la source : SOURCE INTÉRESSÉE : fonds investi dans des entreprises d'IA.
- [PUB-FIN-BAIN-2T] cabinet de conseil, monde, 2025-09-23 → 2030 : Revenu annuel nécessaire en 2030 pour financer la puissance de calcul de l'IA, et écart restant même avec les économies liées à l'IA — **2** billions (10^12) de dollars US par an (besoin) ; écart : 800 Md$. Type : projection de modèle. Note sur la source : SOURCE INTÉRESSÉE : cabinet vendant du conseil en technologie.
- [PUB-FIN-PICHAI] dirigeant, monde, 2025-11-18 → non daté : Reconnaissance d'éléments d'irrationalité dans l'essor de l'investissement en IA ; aucune entreprise ne serait épargnée par un éclatement — **non chiffré** . Type : déclaration d'un dirigeant. Note sur la source : SOURCE INTÉRESSÉE (dirigeant d'un hyperscaler).
- [PUB-FIN-ALTMAN] dirigeant, monde, 2025-08 (propos), article du 2025-08-18 → non daté : Les investisseurs seraient dans leur ensemble surexcités par l'IA (bulle), tout en jugeant l'IA la chose la plus importante depuis longtemps — **non chiffré** . Type : déclaration d'un dirigeant. Note sur la source : SOURCE INTÉRESSÉE (dirigeant d'un laboratoire qui lève des fonds).

**Part attribuable à l’IA.** Par construction.

**Qui.** Fournisseurs, constructeurs, territoires d’accueil.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Dépenses d’investissement cumulées des cinq groupes, dernier exercice | 465 milliards de dollars | calcul Bascule | Somme de cinq valeurs publiées ; exercices décalés. |
| Part de la trésorerie d’exploitation investie par Amazon en 2025 | 94,5 % | calcul Bascule | — |
| Même ratio pour Oracle, exercice clos en 2026 | 174 % | calcul Bascule | Au-dessus de 100 % : financement externe nécessaire. |
| Même ratio pour Alphabet en 2025 | 55,5 % | calcul Bascule | — |

**Quand.** 2027. **Comment.** Révision de prévisions.

**Conséquences.**
- Positive : Moindre pression sur l’électricité et les composants.
- Négative : Déclencheur possible d’une correction.

**Qui peut infléchir.** Directions financières des grands groupes technologiques ; Fournisseurs de calcul et de puces ; Agences de notation ; Laboratoires d'IA cotés ou en voie de cotation.

**Révision.** Ferait monter : Difficulté de refinancement. Ferait baisser : Carnets de commandes en hausse. À surveiller : Résultats trimestriels.

**Ce qui manque.** Revenus tirés de l’IA, non publiés par la plupart des groupes.

Preuves du socle : E51, E1337, E1338.

#### EVT-FIN-B3 — Une grosse dette liée aux centres de données fait défaut

**Événement.** Un défaut de paiement ou une restructuration touche une dette d’au moins un milliard de dollars liée à des centres de données ou au calcul avancé.
- Territoire : Monde · population : Prêteurs
- Échéance : avant le 31 décembre 2027 · seuil : 1 milliard de dollars · conditions : Constat par une agence de notation ou une autorité.
- Critère de constat : Agences de notation, rapports de stabilité financière.
- Statut : non observé · chemins du socle : FIN-2, CL-LIEN-06

**Situation de référence (données)** : 680 milliards de dollars émis en 2026, contre 130 en 2023 [REF-FIN-FED-EMIS-2026] ; 31 % des émissions de qualité des sociétés non financières [REF-FIN-FED-PARTIG-2026] ; plus de 1 000 milliards de baux signés non commencés [REF-FIN-FED-HORSBILAN-BAUX] ; marché du crédit privé : 2 500 milliards [REF-FIN-BOE-CREDPRIVE].

**Estimation Bascule** (2026-11-27) : **35 %**, fourchette de jugement 20 à 50 %, confiance faible.

- Point de départ : Encours de plus de 1 100 milliards émis en trois ans, dont une part par des acteurs peu notés et par le crédit privé.
- Ce qui pousse vers le haut : Volumes sans précédent. Opérateurs spécialisés très endettés. Marchés en baisse.
- Meilleurs arguments contraires : Les plus gros emprunteurs sont très bien notés. Le crédit privé restructure discrètement : l’événement peut ne pas être visible.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-FIN-SP-DEFAUT] agence de notation, États-Unis ; Europe, 2026-03 → fin 2026 : Taux de défaut des sociétés de catégorie spéculative fin 2026 si retours décevants de l'IA ou guerre prolongée — **4.75** % (États-Unis) ; 4,5 % en Europe. Type : scénario. Note sur la source : Agence de notation (rémunérée par les émetteurs).
- [PUB-FIN-BOFA-FMS-HYPER] gérants de fonds, monde, 2026-10 → non daté : Part des gérants citant un « événement de crédit d'un hyperscaler » comme principal risque extrême — **11** % des répondants. Type : enquête d'opinion. Note sur la source : SOURCE INTÉRESSÉE (banque).
- [PUB-FIN-MS-CREDPRIVE] analystes de banque, monde, 2026 → 2026-2028 : Dépenses d'investissement en centres de données financées par le crédit privé, 2026-2028 — **700** milliards de dollars US. Type : projection de modèle. Note sur la source : SOURCE INTÉRESSÉE : banque (arrangeur de ces financements).

**Part attribuable à l’IA.** Par construction.

**Qui.** Fonds de crédit, banques américaines, assureurs.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Multiplication des émissions entre 2023 et 2026 | 5,23 fois | calcul Bascule | 2026 : dix mois seulement. |
| Engagements hors bilan rapportés aux dépenses annuelles des cinq groupes | 6,46 années de dépenses | calcul Bascule | Planchers publiés (« plus de ») ; périmètres différents. |

**Quand.** 2027. **Comment.** Locataire défaillant, refinancement impossible.

**Conséquences.**
- Négative : Contagion au crédit privé.

**Qui peut infléchir.** Fonds de crédit privé et gestionnaires d'actifs ; Agences de notation ; Président du conseil des gouverneurs de la Réserve fédérale (Kevin Warsh) ; Securities and Exchange Commission ; Gouverneur de la Banque d'Angleterre, président du comité de politique financière et du Conseil de stabilité financière (Andrew Bailey).

**Révision.** Ferait monter : Dégradation de note d’un opérateur. Ferait baisser : Refinancements réussis. À surveiller : Agences de notation.

**Ce qui manque.** Exposition des banques et assureurs français.

Preuves du socle : E51, E1334, E1339.

#### EVT-FIN-B4 — Les superviseurs passent de l’alerte à l’exigence

**Événement.** Une autorité française ou européenne adopte une mesure contraignante visant l’exposition des établissements au financement de l’IA.
- Territoire : France ou zone euro · population : Banques, assureurs, fonds
- Échéance : avant le 31 décembre 2027 · seuil : une mesure contraignante publiée · conditions : Exigence de fonds propres, limite d’exposition ou obligation de déclaration spécifique.
- Critère de constat : Décisions publiées.
- Statut : alertes seulement · chemins du socle : FIN-2, CL-LIEN-06

**Situation de référence (données)** : fonds propres des banques françaises : environ 15 % [REF-FIN-HCSF-CET1].

**Estimation Bascule** (2026-11-27) : **15 %**, fourchette de jugement 5 à 30 %, confiance moyenne.

- Point de départ : Les autorités alertent et testent ; la banque centrale européenne juge les banques de la zone peu exposées.
- Ce qui pousse vers le haut : Alertes répétées. Tests de résistance intégrant ce risque.
- Meilleurs arguments contraires : Exposition directe jugée faible. Les mesures contraignantes suivent en général les crises.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-FIN-HCSF-CORRECTION] autorité macroprudentielle, France ; monde, 2026-03-03 (adoption) → non daté : Exposition des marchés d'actions à une correction désordonnée du fait de la concentration autour de l'IA — **non chiffré** . Type : scénario.
- [PUB-FIN-BCE-AVERT] BCE, zone euro ; monde, 2026-11 → non daté : Risque élevé de nouvelle réévaluation brutale des marchés malgré la modération des ratios de valorisation — **non chiffré** . Type : scénario.
- [PUB-FIN-MOULIN] dirigeant d'une autorité, France ; États-Unis, 2026-05-20 → non daté : Risque d'ajustement brutal des marchés si les investissements massifs dans l'IA aux États-Unis se révèlent moins profitables qu'espéré ; risque intégré aux scénarios de tests de résistance de la Banque de France et de la BCE — **non chiffré** . Type : déclaration d'un dirigeant.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si le Nasdaq 100 perd 30 % ou plus | 35 % |  |
| Sinon | 10 % |  |

**Part attribuable à l’IA.** Par construction.

**Qui.** Établissements et, indirectement, épargnants.

**Quand.** 2027. **Comment.** Coussin de fonds propres, déclaration des expositions.

**Conséquences.**
- Positive : Résilience.
- Négative : Crédit plus cher.

**Qui peut infléchir.** Haut Conseil de stabilité financière (Composition au 3 mars 2026 : Roland Lescure) ; Gouverneur de la Banque de France, président de l'ACPR, membre de droit du HCSF et du Conseil des gouverneurs de la BCE (Emmanuel Moulin) ; Ministre de l'économie (Roland Lescure) ; Présidente du conseil de surveillance prudentielle de la BCE (Claudia Buch) ; Comité européen du risque systémique (Christine Lagarde).

**Révision.** Ferait monter : Défaut d’un emprunteur du secteur. Ferait baisser : Rebond des marchés. À surveiller : Communiqués du Haut Conseil.

**Ce qui manque.** Expositions chiffrées.

Preuves du socle : E1340, E1341.

### C. Comportements synchronisés et fraude

Des acteurs qui utilisent les mêmes modèles réagissent ensemble ; une fausse information ou une panne se propage en quelques minutes ; la fraude par manipulation s’industrialise. Chemins du socle : FIN-3.

**Les décisions qui orientent ce chemin.** Choix de fournisseurs faits séparément par chaque établissement, dont la somme crée une dépendance commune que personne n’a décidée ; décisions des superviseurs sur la concentration.

- Arbitrages : Choisir le meilleur modèle du marché, comme tous les concurrents. Automatiser la décision, ou garder un délai humain. Pour le superviseur : désigner des fournisseurs critiques, ou non.
- Qui les prend, avec quelle marge : Établissements financiers : trois prestataires américains totalisent 57 % des réponses. Superviseur bancaire européen : revue prévue de la préparation à la panne d’un grand fournisseur. Autorités européennes de surveillance : désignation des prestataires critiques. Banques et opérateurs de paiement : lutte contre la fraude.
- Contraintes : Peu de fournisseurs. Vitesse des marchés et des retraits. Fraude par manipulation : 516 millions d’euros en 2025.
- Personnes affectées qui ne sont pas représentées : Victimes de fraudes, souvent âgées. Déposants et petits porteurs. Clients d’établissements sans solution de repli.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-FIN-C1 — Un incident de marché est attribué à des systèmes d’IA

**Événement.** Une autorité de marché ou une banque centrale attribue publiquement un épisode de forte volatilité ou une ruée à des systèmes d’IA agissant de façon corrélée.
- Territoire : Monde · population : Marchés financiers
- Échéance : avant le 31 décembre 2028 · seuil : une attribution officielle · conditions : Rapport d’autorité ; les fausses images diffusées par des humains ne comptent pas.
- Critère de constat : Rapport d’enquête publié.
- Statut : non observé · chemins du socle : FIN-3

**Situation de référence (données)** : trois prestataires américains totalisent 57 % des réponses [REF-FIN-AMF-IA-3US] ; 86 % des banques de la zone euro utilisent l’IA générative, contre 46 % un an plus tôt [REF-FIN-BCE-GENAI-BANQUES].

**Estimation Bascule** (2026-11-27) : **15 %**, fourchette de jugement 5 à 30 %, confiance faible.

- Point de départ : Les krachs éclairs existent sans IA (1987, 2007, 2010) ; l’attribution officielle à l’IA demande une enquête.
- Ce qui pousse vers le haut : Dépendance commune croissante. Étude trouvant plus de mimétisme chez les institutions qui adoptent l’IA.
- Meilleurs arguments contraires : L’IA générative sert surtout à des tâches internes, pas à passer des ordres. Coupe-circuits installés depuis 2010. Attribution difficile à établir.

**Part attribuable à l’IA.** Par construction.

**Qui.** Investisseurs, déposants.

**Quand.** Incertain. **Comment.** Mêmes modèles, mêmes signaux, mêmes ordres.

**Conséquences.**
- Négative : Pertes soudaines.

**Qui peut infléchir.** Présidente de l'Autorité des marchés financiers (Marie-Anne Barbat-Layani) ; Comité européen du risque systémique (Christine Lagarde) ; Securities and Exchange Commission ; Directeur général de la Banque des règlements internationaux (Pablo Hernández de Cos).

**Révision.** Ferait monter : Agents autonomes autorisés à passer des ordres. Ferait baisser : Usage cantonné au support. À surveiller : Rapports des autorités de marché.

**Ce qui manque.** Part de la négociation algorithmique en France.

Preuves du socle : E1357, E1359, E1362, E4901.

#### EVT-FIN-C2 — La fraude par manipulation dépasse 650 millions d’euros

**Événement.** La fraude par manipulation aux moyens de paiement atteint 650 millions d’euros sur une année.
- Territoire : France · population : Titulaires de comptes
- Échéance : année 2027 · seuil : 650 millions d’euros
- Critère de constat : Observatoire de la sécurité des moyens de paiement.
- Statut : 516 millions en 2025 · chemins du socle : FIN-3

**Situation de référence (données)** : 516 millions d’euros en 2025 [REF-FIN-OSMP-MANIP] ; fraude totale : 1,24 milliard [REF-FIN-OSMP-FRAUDE].

**Estimation Bascule** (2026-11-27) : **35 %**, fourchette de jugement 20 à 50 %, confiance faible.

- Point de départ : Il faudrait une hausse de 26 % en deux ans ; l’observatoire écrit seulement que l’IA « pourrait contribuer ».
- Ce qui pousse vers le haut : Voix et messages imités à faible coût. Cibles nombreuses.
- Meilleurs arguments contraires : Contre-mesures des banques. Aucun montant attribué à l’IA n’est publié. Évolution antérieure non relevée ici.

**Part attribuable à l’IA.** Inconnue.

**Qui.** Victimes, souvent âgées.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Part de la manipulation dans la fraude totale en 2025 | 41,6 % | calcul Bascule | — |

**Quand.** Mesure annuelle. **Comment.** Faux conseiller, faux dirigeant.

**Conséquences.**
- Négative : Pertes rarement remboursées quand la victime a validé l’opération.

**Qui peut infléchir.** Gouverneur de la Banque de France, président de l'ACPR, membre de droit du HCSF et du Conseil des gouverneurs de la BCE (Emmanuel Moulin) ; Fédération bancaire française et Association française de la gestion financière ; Associations d'épargnants et de consommateurs ; Personnes affectées sans siège.

**Révision.** Ferait monter : Chiffre 2026 au-dessus de 580 millions. Ferait baisser : Recul en 2026. À surveiller : Rapport annuel de l’observatoire.

**Ce qui manque.** Part due à l’IA.

Preuves du socle : E1359.

### D. Des revenus des cadres au crédit immobilier

Si l’emploi et les revenus des cadres se dégradent, les défauts de crédit immobilier augmentent ; le système français y est aujourd’hui peu exposé. Chemins du socle : CL-LIEN-09.

**Les décisions qui orientent ce chemin.** Décisions du Haut Conseil de stabilité financière sur les règles d’octroi, décisions des banques, décisions d’employeurs sur l’emploi des cadres.

- Arbitrages : Maintenir des règles d’octroi strictes, ou les assouplir pour soutenir le marché. Pour une banque : accompagner un emprunteur en difficulté, ou réaliser la garantie.
- Qui les prend, avec quelle marge : Haut Conseil de stabilité financière : norme d’octroi maintenue. Banques : 99 % de prêts à taux fixe. Employeurs de cadres. Ministre de l’économie, qui préside le Haut Conseil.
- Contraintes : Encours de 1 285 milliards d’euros. Le chômage explique l’essentiel des défauts. Part des cadres parmi les emprunteurs : non publiée.
- Personnes affectées qui ne sont pas représentées : Ménages récemment endettés. Candidats à l’achat écartés par les règles. Cadres en début de carrière.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-FIN-D1 — Les défauts de crédit immobilier augmentent nettement

**Événement.** Les passages en défaut des crédits à l’habitat atteignent 1 % des encours.
- Territoire : France · population : Ménages emprunteurs
- Échéance : année 2028 · seuil : 1 %
- Critère de constat : Haut Conseil de stabilité financière, autorité de contrôle prudentiel.
- Statut : bas · chemins du socle : CL-LIEN-09

**Situation de référence (données)** : 0,62 % en 2025 [REF-FIN-HAB-DEFAUT] ; encours : 1 285 milliards d’euros [REF-FIN-HAB-ENCOURS] ; taux d’effort moyen : 30,4 % [REF-FIN-HAB-EFFORT].

**Estimation Bascule** (2026-11-27) : **10 %**, fourchette de jugement 5 à 20 %, confiance moyenne.

- Point de départ : Prêts à taux fixe, règles d’octroi contraignantes ; selon la banque centrale, le chômage explique 60 % des variations de défaut.
- Ce qui pousse vers le haut : Hausse possible du chômage des cadres. Correction boursière.
- Meilleurs arguments contraires : 99 % de taux fixes. Emploi des cadres encore élevé. Aucun lien observé à ce jour entre IA et défauts.

**Part attribuable à l’IA.** Très faible à cette échéance.

**Qui.** Ménages endettés.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Encours passant en défaut au seuil | 12,8 milliards d’euros | calcul Bascule | Seuil de 1 %. |
| Encours supplémentaire en défaut par rapport à 2025 | 4,88 milliards d’euros | calcul Bascule | Écart entre le seuil et le niveau de 2025. |

**Quand.** 2027-2028. **Comment.** Perte d’emploi, baisse de revenu.

**Conséquences.**
- Négative : Saisies, surendettement.

**Qui peut infléchir.** Haut Conseil de stabilité financière (Composition au 3 mars 2026 : Roland Lescure) ; Ministre de l'économie (Roland Lescure) ; BNP Paribas ; Société Générale.

**Révision.** Ferait monter : Chômage au-dessus de 9 %. Ferait baisser : Stabilité de l’emploi. À surveiller : Rapports du Haut Conseil.

**Ce qui manque.** Part des cadres parmi les emprunteurs.

Preuves du socle : E66, E1350, E1352, E6812.

## 6. Conséquences par groupe

Aucune note globale : un même chemin améliore la situation d’un groupe et dégrade celle d’un autre.

| Groupe | Si le financement s’améliore (A) | Si la correction survient (B) | Si les comportements se synchronisent (C) |
|---|---|---|---|
| Épargnants en unités de compte | Conseil plus accessible | Pertes, découvertes après coup | Volatilité |
| Emprunteurs | Décisions plus fines, avec droit à l’explication | Crédit plus rare | Refus automatisés identiques partout |
| Salariés | Peu d’effet direct | Emploi touché par ricochet, surtout dans le numérique | Peu d’effet direct |
| Banques et assureurs | Coûts réduits | Pertes limitées si l’exposition est bien faible | Risque opérationnel commun |
| Territoires d’accueil des centres de données | Investissements réalisés | Projets abandonnés | Sans objet |
| Personnes âgées | Aide aux démarches | Épargne retraite touchée | Cibles des fraudes |

## 7. Acteurs : qui peut infléchir quoi

Titulaires vérifiés le 27/11/2026 sur une source officielle ou institutionnelle. La capacité d’agir n’est ni un soutien à un chemin, ni une responsabilité juridique. Détail, sources et actes dans `donnees/acteurs.csv`.

| Rôle | Titulaire | Levier réel et contraintes | Acte ou décision documenté | Chemins |
|---|---|---|---|---|
| Gouverneur de la Banque de France, président de l'ACPR, membre de droit du HCSF et du Conseil des gouverneurs de la BCE | Emmanuel Moulin | Supervision, tests de résistance, voix au Haut Conseil. | Audition du 20 mai 2026 : le risque d’ajustement brutal est « pris en compte dans les scénarios de tests de résistance ». | B, C |
| Haut Conseil de stabilité financière | Composition au 3 mars 2026 : Roland Lescure | Seule instance pouvant imposer des mesures d’ensemble en France. | Avertit sur la concentration des marchés d’actions ; aucune mesure visant l’IA. | B, D |
| Présidente de l'Autorité des marchés financiers | Marie-Anne Barbat-Layani | Régulation des marchés et de la gestion. | Cartographie des risques 2026 et enquête sur l’IA chez les acteurs de marché. | A, B, C |
| Présidente du conseil de surveillance prudentielle de la BCE | Claudia Buch | Supervision directe des grandes banques. | Priorités 2026-2028 : revue de la préparation à la panne d’un grand fournisseur de services en nuage. | C |
| Président du conseil des gouverneurs de la Réserve fédérale | Kevin Warsh | Stabilité financière américaine. | Rapport du 13 novembre 2026 : baux non commencés de plus de 1 000 milliards de dollars, exposition des grandes banques proche de 1 000 milliards. | B |
| Gouverneur de la Banque d'Angleterre, président du comité de politique financière et du Conseil de stabilité financière | Andrew Bailey | Stabilité financière britannique et mondiale. | Rapport du 26 novembre 2026 : baisse d’environ 13 % ; exposition potentielle de 4 000 milliards. | B |
| Directions financières des grands groupes technologiques | non vérifié | Décident des investissements et de leur financement. | Dette à long terme d’Alphabet passée de 12 à 49 milliards de dollars en un an, de Meta de 29 à 59 ; Microsoft a réduit la sienne. | B |
| Fonds de crédit privé et gestionnaires d'actifs | non vérifié | Financent hors des banques, avec peu de transparence. | Marché de 2 500 milliards de dollars. | B |
| Présidente de France Assureurs | Florence Lustman | Allocation de l’assurance vie. | Encours de 2 161 milliards d’euros à fin septembre 2026 (chiffre de la fédération, de seconde main). | B |
| Épargnants français | non vérifié | Des millions de décisions individuelles. | 11 % utilisent l’IA comme source d’information avant un placement. | A, B |
| Laboratoires d'IA cotés ou en voie de cotation | non vérifié | Entreprises d’IA dont les valorisations entrent dans les indices. | Valorisations privées de plusieurs centaines de milliards ; conflit d’intérêts : le modèle qui rédige ce dossier appartient à l’une d’elles. | B |
| Ministre de l'économie | Roland Lescure | Préside le Haut Conseil de stabilité financière. | Aucun acte propre relevé sur ce risque. | B, D |
| Personnes affectées sans siège | non vérifié | Aucun levier direct. | Épargnants en unités de compte, victimes de fraude, emprunteurs refusés. | A, B, C, D |

Non vérifiés sur source officielle, donc non nommés : autorités américaines de marché, fonds monétaire international, autorités européennes de surveillance, direction du Trésor, dirigeants des banques françaises, fédérations professionnelles, associations d’épargnants.

## 8. Les choix qui déplacent le plus les probabilités

| Choix | Événement | Sans ce choix | Avec ce choix | Qui décide |
|---|---|---|---|---|
| Si le Nasdaq 100 perd 30 % ou plus (ce n’est pas un choix : la mesure suivrait la crise) | EVT-FIN-B4 Les superviseurs passent de l’alerte à l’exigence | 10 % | 35 % | Haut Conseil de stabilité financière, superviseurs européens |

Estimation Bascule de confiance faible. Elle illustre un constat : les mesures contraignantes viennent après les crises. Agir avant — exiger la déclaration des expositions, informer les épargnants de la composition de leurs fonds — est une décision possible dès aujourd’hui, qui n’a pas été prise.

## 9. Ce que d’autres ont estimé

| Code | Qui | Événement de l’auteur | Territoire | Échéance | Valeur | Type |
|---|---|---|---|---|---|---|
| PUB-FIN-FMI-WEO-PIB | services du FMI | Effet sur le PIB mondial, en 2028, d'un repli de l'investissement dans l'IA (scénario du WEO repris par le GFSR) | monde | 2028 | -0.4 % du PIB mondial (« as mu | scénario |
| PUB-FIN-NYFED-REC | modèle statistique | Probabilité d'une récession aux États-Unis dans 12 mois (octobre 2027), d'après l'écart de taux 10 ans - 3 mois d'octobre 2026 | États-Unis | 2027-10 | 12.4158144300912 % (probabilité de modèle) | projection de modèle |
| PUB-FIN-BOFA-FMS-OCT26 | gérants de fonds interrogés | Part des gérants citant une « bulle de l'IA » comme principal risque extrême | monde | non daté | 23 % des répondants | enquête d'opinion |
| PUB-FIN-SP-DEFAUT | agence de notation | Taux de défaut des sociétés de catégorie spéculative fin 2026 si retours décevants de l'IA ou guerre prolongée | États-Unis ; Europe | fin 2026 | 4.75 % (États-Unis) ; 4,5 % en | scénario |
| PUB-FIN-BCE-CAPEX2030 | analystes de courtiers | Dépenses d'investissement cumulées des grands groupes technologiques américains d'ici 2030 (Alphabet, Amazon, Broadcom, Meta, Microsoft, Nvidia, Oracl | États-Unis | 2030 | 5.5 billions (10^12) de dolla | projection de modèle |
| PUB-FIN-SEQUOIA-600 | investisseur en capital-risque | Revenu annuel que l'écosystème de l'IA devrait générer pour justifier le rythme de dépenses d'infrastructure (écart à combler) | monde | non daté | 600 milliards de dollars US p | projection de modèle |
| PUB-FIN-BAIN-2T | cabinet de conseil | Revenu annuel nécessaire en 2030 pour financer la puissance de calcul de l'IA, et écart restant même avec les économies liées à l'IA | monde | 2030 | 2 billions (10^12) de dolla | projection de modèle |
| PUB-FIN-HCSF-CORRECTION | autorité macroprudentielle | Exposition des marchés d'actions à une correction désordonnée du fait de la concentration autour de l'IA | France ; monde | non daté | non chiffré  | scénario |
| PUB-FIN-MOULIN | dirigeant d'une autorité | Risque d'ajustement brutal des marchés si les investissements massifs dans l'IA aux États-Unis se révèlent moins profitables qu'espéré ; risque intégr | France ; États-Unis | non daté | non chiffré  | déclaration d'un dirigeant |

Aucune institution ne publie de probabilité de correction liée à l’IA : scénarios et avertissements seulement. La probabilité de récession du modèle américain (12 %) n’a pas de lien avec l’IA ; l’enquête auprès des gérants et les calculs de fonds et de cabinets sont des sources intéressées.

## 10. Limites

- **Estimations non calibrées, d’un seul estimateur**, qui est un modèle d’IA développé par une entreprise du secteur. Aucun expert, acteur ni lecteur ne les a relues. Le registre `donnees/estimations_registre.csv` permettra de les confronter aux résultats.
- **Ce dossier ne constitue pas un conseil en placement.** Les estimations portent sur des événements, non sur le bon moment d’acheter ou de vendre.
- **Une baisse de cours n’est pas une crise financière**, et une crise financière n’est pas une récession : trois maillons distincts, non multipliés ici.
- **Conflit d’intérêts** : l’estimateur est le modèle d’un laboratoire dont la valorisation figure dans les données.
- **Sources bloquées** : banque centrale française et autorité de contrôle (rapport de stabilité, placements des assureurs), communiqué du Haut Conseil de juin 2026, régulateur boursier américain (données reprises par interface).
- **Non publiés** : part des valeurs technologiques américaines dans l’épargne française, exposition des établissements français, revenus de l’IA des grands groupes, part de la fraude due à l’IA.
- **Ratios d’autofinancement** : calculs Bascule à partir de données comptables publiées ; exercices décalés d’un groupe à l’autre.
- Contrôles de la session principale : rapports de la Réserve fédérale, de la Banque d’Angleterre et du FMI, cartographie et enquête du régulateur français des marchés, audition du gouverneur, étude sur l’effet de richesse relus dans les pièces.
- **Simulations** : les calculs marqués « hypothèse » donnent des ordres de grandeur conditionnels. Aucun n’est une prévision.
