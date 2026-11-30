# Impacts de l’IA et des robots sur l’industrie, la logistique et les transports — dossier chiffré

Bascule IA, V11, 27/11/2026. Territoire : France. Horizon : fin 2029. Rien n’est intégré au dépôt ni publié ; personne n’a été contacté.

**Statut des chiffres.** Trois sortes de nombres, toujours étiquetés : des **données observées** (statistique publique, avec sa source), des **probabilités publiées** par d’autres (avec leur auteur et leur événement), et des **estimations Bascule** : jugements de l’observatoire, datés, argumentés, révisables. Une estimation Bascule n’est ni un fait, ni une probabilité publiée ; sa fourchette est une fourchette de jugement, pas un intervalle statistique ; elle n’est pas calibrée et vient d’un seul estimateur (`02-METHODE-D-ESTIMATION.md`). Un calcul d’impact qui dépend d’un paramètre hypothétique est une simulation, pas une prévision.

## 1. En bref

- **La France a peu de robots et en installe moins** : 197 pour 10 000 salariés de l’industrie, contre 469 en Allemagne ; 4 500 installés en 2025, en baisse de 8 %. Estimation Bascule : 50 % (30 à 65 %) de retrouver ce niveau en 2027.
- **L’IA progresse vite dans les entreprises industrielles, peu dans la production** : 17 % l’utilisent, 3,5 % pour produire.
- **Les effets sur l’emploi dépendent de qui s’équipe** : en France, les entreprises qui automatisent gagnent des emplois et leurs concurrentes en perdent. 30 % (15 à 45 %) que l’emploi manufacturier passe sous 2,7 millions en 2028 — pour des raisons où l’automatisation pèse peu dans les motifs avancés.
- **Un avantage fiscal pour les robots est proposé au budget 2027** (55 % (35 à 75 %) qu’il soit en vigueur fin mars 2027). Le précédent a augmenté l’investissement des PME, sans effet démontré sur la productivité, et sans condition d’emploi.
- **La réindustrialisation ne se voit pas dans les chiffres** : 11,2 % de la valeur ajoutée, comme en 2019 ; 10 % (5 à 20 %) d’atteindre 12 % en 2029.
- **Les annonces sur les humanoïdes et les véhicules autonomes ont un mauvais bilan** : 20 % (10 à 35 %) pour 100 humanoïdes en service chez un constructeur français fin 2027 (350 annoncés) ; 20 % (10 à 35 %) pour un service public sans conducteur en France fin 2028.
- **Les accidents du travail reculent dans l’industrie** (35 puis 25 pour 1 000 en douze ans), sans que l’on sache quelle part revient à l’automatisation ; les sites très automatisés peuvent aussi intensifier les cadences.
- **Ce sont des décisions, pas une fatalité technique** : chaque dirigeant choisit quels postes automatiser ; les groupes choisissent où produire ; l’État choisit qui aider et à quelles conditions. Les intérimaires, premiers touchés, ne siègent nulle part.

## 2. L’arbre

```
IMPACTS DE L’IA ET DES ROBOTS SUR L’INDUSTRIE, LA LOGISTIQUE ET LES TRANSPORTS (France, horizon fin 2029)
├─ A. Automatisation ciblée, travail amélioré
│   ├─ EVT-IND-A1  55 % (35–75)  Un nouvel avantage fiscal pour les robots entre en vigueur
│   ├─ EVT-IND-A2  50 % (30–65)  Les installations de robots repartent
│   ├─ EVT-IND-A3  40 % (25–55)  Les accidents du travail continuent de reculer dans l’industrie
│   ├─ EVT-IND-A4  60 % (40–75)  L’IA entre dans la production
├─ B. Production concentrée, emplois déplacés
│   ├─ EVT-IND-B1  30 % (15–45)  L’emploi manufacturier baisse nettement
│   ├─ EVT-IND-B2  40 % (25–55)  La France perd plus de sites industriels qu’elle n’en gagne
│   ├─ EVT-IND-B3  10 % (5–20)  L’industrie pèse davantage dans l’économie
│   ├─ EVT-IND-B4  20 % (10–35)  Des robots humanoïdes travaillent en nombre dans des usines françaises
├─ C. Diffusion lente, promesses non tenues
│   ├─ EVT-IND-C1  20 % (10–35)  Un service de véhicules sans conducteur ouvre au public en France
│   ├─ EVT-IND-C2  15 % (5–30)  Les ventes mondiales de robots humanoïdes décollent
```

Chaque événement se lit de gauche à droite : définition → probabilité → conséquences (qui, combien, quand, comment) → acteurs. Données : `donnees/arbre_industrie.json` ; aperçu : `arbre_apercu.html`.

## 3. Tableau comparatif

| Événement | Échéance | Estimation Bascule | Confiance | Ampleur si l’événement se produit | Part attribuable à l’IA |
|---|---|---|---|---|---|
| **EVT-IND-A1** Un nouvel avantage fiscal pour les robots entre en vigueur | avant le 31 mars 2027 | 55 % (35 à 75 %) | faible | 11,7 euros | Sans objet |
| **EVT-IND-A2** Les installations de robots repartent | année 2027, publiée en 2028 | 4 500 ou plus : 50 % ; 5 500 ou plus : 15 % | moyenne | 1,61 robots | Robots classiques pour l’essentiel ; la part due à l’IA n’est pas mesurée |
| **EVT-IND-A3** Les accidents du travail continuent de reculer dans l’industrie | année 2027 | 40 % (25 à 55 %) | moyenne | 6 000 accidents | Non établie : tendance descriptive, sans lien démontré avec l’automatisation |
| **EVT-IND-A4** L’IA entre dans la production | enquête 2027 | 5 % ou plus : 60 % ; 8 % ou plus : 25 % | moyenne | non chiffrée | Par construction |
| **EVT-IND-B1** L’emploi manufacturier baisse nettement | année 2028 | 30 % (15 à 45 %) | moyenne | 99 100 emplois | Faible : les causes invoquées sont le marché et les coûts ; la part de l’automatisation n’est pas mesurée |
| **EVT-IND-B2** La France perd plus de sites industriels qu’elle n’en gagne | bilan de l’année 2027 | 40 % (25 à 55 %) | faible | 69 sites | Sans lien établi avec l’IA |
| **EVT-IND-B3** L’industrie pèse davantage dans l’économie | année 2029 | 10 % (5 à 20 %) | moyenne | 0,80 point de valeur ajoutée | Sans objet |
| **EVT-IND-B4** Des robots humanoïdes travaillent en nombre dans des usines françaises | fin 2027 | 100 ou plus : 20 % ; 350 ou plus : 5 % | faible | 5 % | Par construction |
| **EVT-IND-C1** Un service de véhicules sans conducteur ouvre au public en France | avant le 31 décembre 2028 | 20 % (10 à 35 %) | faible | 1 080 000 personnes | Par construction |
| **EVT-IND-C2** Les ventes mondiales de robots humanoïdes décollent | année 2027 | 15 % (5 à 30 %) | faible | 7,14 fois | Par construction |

## 4. Ce qui est observé, ce qui ne l’est pas

| Déjà observé (données) | Pas observé à ce jour |
|---|---|
| Installations de robots en baisse en 2025 | Usage des robots par les entreprises après 2022 |
| Usage de l’IA en production : 3,5 % des entreprises | Effet de l’IA industrielle sur l’emploi en France |
| Avantage fiscal de 2019-2020 : investissement en hausse | Son effet sur la productivité et l’emploi |
| Fermetures de sites annoncées par plusieurs groupes | Part de l’automatisation dans ces décisions |
| Annonces d’humanoïdes non tenues aux États-Unis | Robots humanoïdes réellement en service en France |
| Services de robotaxis à grande échelle aux États-Unis et en Chine | Homologation d’un service en France |

## 5. Les chemins, leurs décisions et leurs événements

### A. Automatisation ciblée, travail amélioré

Les robots et l’IA prennent les tâches pénibles et dangereuses, l’investissement repart, l’emploi industriel se maintient. Chemins du socle : IND-1.

**Les décisions qui orientent ce chemin.** Décisions d’investissement prises entreprise par entreprise, orientées par la fiscalité votée au Parlement et par les aides de l’État.

- Arbitrages : Automatiser les postes pénibles, ou les postes les plus coûteux. Associer les opérateurs à la conception, ou leur livrer l’installation. Pour l’État : aider toutes les entreprises par l’impôt, ou cibler des projets.
- Qui les prend, avec quelle marge : Dirigeants de PME industrielles : décident de l’investissement ; environ 2 400 entreprises ont utilisé l’avantage fiscal de 2019-2020. Gouvernement et Parlement : nouveau suramortissement proposé au budget 2027, non adopté au 27 novembre 2026. Constructeurs automobiles : un constructeur annonce 350 robots humanoïdes fin 2027 sur des tâches tenues par des intérimaires. Inspection du travail et organismes de prévention : contrôlent la sécurité des machines.
- Contraintes : Entreprises déficitaires peu sensibles à un avantage fiscal, selon le ministre de l’économie en 2025. Difficultés de recrutement : 81 % des projets jugés difficiles pour les ouvriers qualifiés de l’usinage. Règles européennes sur les machines applicables en janvier 2027, exigences propres à l’IA repoussées à 2028 au plus tard.
- Personnes affectées qui ne sont pas représentées : Intérimaires, un tiers d’entre eux travaillent dans l’industrie, premiers concernés et absents des négociations d’entreprise. Salariés des sous-traitants. Opérateurs dont l’expérience n’est pas consultée.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-IND-A1 — Un nouvel avantage fiscal pour les robots entre en vigueur

**Événement.** Un suramortissement pour les équipements robotiques ou numériques des entreprises industrielles est promulgué.
- Territoire : France · population : PME et entreprises de taille intermédiaire industrielles
- Échéance : avant le 31 mars 2027 · seuil : loi promulguée contenant le dispositif · conditions : Quel que soit le véhicule législatif.
- Critère de constat : Journal officiel.
- Statut : proposé, non adopté · chemins du socle : IND-1

**Situation de référence (données)** : article 9 du projet de budget 2027 : équipements robotiques et cobotiques visés [REF-V-IND-PLF-ART9] ; précédent de 2019-2020 : environ 2 400 entreprises, 350 millions d’euros investis, 30 millions de coût [REF-V-IND-SURAMORT-EVAL].

**Estimation Bascule** (2026-11-27) : **55 %**, fourchette de jugement 35 à 75 %, confiance faible.

- Point de départ : L’article figure dans le texte du Gouvernement transmis au Sénat ; les députés l’avaient adopté par 160 voix contre 4 avant de rejeter l’ensemble des recettes.
- Ce qui pousse vers le haut : Soutien large à l’Assemblée sur cet article. Coût modeste du précédent.
- Meilleurs arguments contraires : Première partie du budget rejetée à l’Assemblée le 4 novembre 2026 : l’issue du budget lui-même est incertaine. Le ministre de l’économie s’opposait un an plus tôt à une mesure voisine, qualifiée de « nouvelle niche ». Sort de l’article au Sénat non retrouvé.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-IND-INSEE-INVEST-2027] Chefs d'entreprise de l'industrie manufacturière interrogés, France, 2026-10-22 → 2027 : Évolution de l'investissement industriel entre 2026 et 2027 (solde d'opinion) — **19** solde d'opinion (points). Type : intention déclarée.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Environ 2 400 entreprises si l’usage ressemble au précédent.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Investissement déclenché par euro de coût public dans le précédent | 11,7 euros | calcul Bascule | Rapport entre investissement déclaré et coût budgétaire ; ce n’est pas l’effet causal, estimé à +12 % à +14 % par an par l’administration qui gère le dispositif. |

**Quand.** 2027-2029 pour les biens acquis. **Comment.** Déduction fiscale de 40 % ou 80 % de la valeur des biens.

**Conséquences.**
- Positive : Investissement des PME en hausse.
- Négative : Effet sur la productivité « encore incertain » ; aucune condition d’emploi.

**Qui peut infléchir.** Ministre de l'économie (Roland Lescure) ; Ministre délégué chargé de l'industrie (Sébastien Martin) ; Commission des finances de l'Assemblée nationale (Éric Coquerel) ; Commission des finances du Sénat (Thierry Cozic) ; Direction générale des entreprises ; Dirigeants de PME industrielles.

**Révision.** Ferait monter : Adoption conforme au Sénat. Ferait baisser : Budget adopté par une loi spéciale sans mesures nouvelles. À surveiller : Dossier législatif du budget.

**Ce qui manque.** Vote du Sénat ; issue du budget.

Preuves du socle : E126.

#### EVT-IND-A2 — Les installations de robots repartent

**Événement.** Les installations annuelles de robots industriels en France atteignent le seuil indiqué.
- Territoire : France · population : Industrie
- Échéance : année 2027, publiée en 2028 · seuil : 4 500 puis 5 500 robots · conditions : Chiffre de la fédération internationale des fabricants.
- Critère de constat : Communiqué annuel de la fédération.
- Statut : en baisse en 2025 · chemins du socle : IND-1

**Situation de référence (données)** : 4 500 robots installés en 2025, en baisse de 8 % [REF-IND-ROBINST-FR-2025] ; 197 robots pour 10 000 salariés ; Allemagne 469 ; Union européenne 240 [REF-IND-ROBDENS-FR-2025] ; 25,7 % des entreprises manufacturières utilisaient un robot en 2022 [REF-IND-USAGEROB-C-FR-2022-E_RBT].

**Estimation Bascule** (2026-11-27, confiance moyenne) :

| Seuil ou issue | Valeur centrale | Fourchette de jugement |
|---|---|---|
| 4 500 ou plus | 50 % | 30 à 65 % |
| 5 500 ou plus | 15 % | 5 à 30 % |

- Point de départ : Baisse en 2025 ; la fédération prévoit une hausse mondiale d’ici 2029.
- Ce qui pousse vers le haut : Avantage fiscal possible en 2027. Difficultés de recrutement. Les industriels prévoient d’investir davantage.
- Meilleurs arguments contraires : Marché automobile en repli, premier client des robots. Emploi industriel en légère baisse, sites en moindre création. Source intéressée : fédération de fabricants.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-IND-IFR-INST-2029] Idem, Monde, 2026-09-24 → 2029 : Installations mondiales annuelles de robots industriels en 2029 — **806000** robots installés dans l'année. Type : prévision ponctuelle. Note sur la source : Fédération de fabricants (intérêt).
- [PUB-IND-INSEE-INVEST-2027] Chefs d'entreprise de l'industrie manufacturière interrogés, France, 2026-10-22 → 2027 : Évolution de l'investissement industriel entre 2026 et 2027 (solde d'opinion) — **19** solde d'opinion (points). Type : intention déclarée.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si le suramortissement est en vigueur en 2027 | 60 % |  |
| Sinon | 40 % |  |

**Part attribuable à l’IA.** Robots classiques pour l’essentiel ; la part due à l’IA n’est pas mesurée.

**Qui.** Entreprises industrielles et leurs salariés.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Robots installés en 2025 pour 1 000 emplois manufacturiers | 1,61 robots | calcul Bascule | Emploi en milliers. |
| Robots en service à atteindre pour rejoindre la densité moyenne de l’Union | 12 000 robots de plus | calcul Bascule | HYPOTHÈSE : densité rapportée à l’emploi manufacturier total ; ordre de grandeur. |

**Quand.** 2027. **Comment.** Achats d’équipements.

**Conséquences.**
- Positive : Postes pénibles automatisés ; un écart-type d’exposition aux robots réduit d’environ 16 % les accidents selon une étude sur les États-Unis et l’Allemagne.
- Négative : En France, les entreprises qui s’équipent gagnent des emplois, leurs concurrentes en perdent.

**Qui peut infléchir.** Dirigeants de PME industrielles ; Grands donneurs d'ordre industriels ; Directeur général de Bpifrance (Nicolas Dufourcq) ; Constructeurs et intégrateurs de robots ; Union des industries et métiers de la métallurgie (Éric Trappier).

**Révision.** Ferait monter : Promulgation du suramortissement. Ferait baisser : Nouvelles fermetures dans l’automobile. À surveiller : Communiqués de la fédération. Enquête de conjoncture de l’Insee.

**Ce qui manque.** Usage des robots après 2022 ; âge du parc de machines.

Preuves du socle : E119, E107, E104.

#### EVT-IND-A3 — Les accidents du travail continuent de reculer dans l’industrie

**Événement.** L’indice de fréquence des accidents du travail dans l’industrie descend à 23 pour 1 000 salariés ou moins.
- Territoire : France · population : Salariés de l’industrie
- Échéance : année 2027 · seuil : 23 pour 1 000
- Critère de constat : Rapport annuel de la sécurité sociale sur les accidents du travail.
- Statut : tendance à la baisse · chemins du socle : IND-1

**Situation de référence (données)** : 25 pour 1 000 en 2024, contre 35 en 2012 [REF-IND-AT-IF-INDUS-2024] ; 75 000 accidents avec arrêt en 2024 [REF-IND-AT-NB-INDUS-2024].

**Estimation Bascule** (2026-11-27) : **40 %**, fourchette de jugement 25 à 55 %, confiance moyenne.

- Point de départ : Baisse moyenne de 0,8 point par an depuis 2012 ; prolongée, elle donne 22,5 en 2027.
- Ce qui pousse vers le haut : Tendance longue. Automatisation des postes pénibles.
- Meilleurs arguments contraires : La baisse n’est pas régulière. Cadences accrues dans les sites automatisés : une commission du Sénat américain relève un lien entre objectifs de productivité et blessures dans les entrepôts robotisés. Une part de la baisse tient à la sous-déclaration, non mesurée ici.

**Part attribuable à l’IA.** Non établie : tendance descriptive, sans lien démontré avec l’automatisation.

**Qui.** Environ 3 millions de salariés.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Accidents évités par an si l’indice passe de 25 à 23 | 6 000 accidents | calcul Bascule | À effectifs constants. |

**Quand.** Mesure annuelle. **Comment.** Suppression de manutentions et de postes dangereux.

**Conséquences.**
- Positive : Moins de blessures.
- Négative : Risques nouveaux : heurts par des robots, intensification.

**Qui peut infléchir.** Inspection du travail ; Directeur général du travail (Pierre Ramain) ; Institut national de recherche et de sécurité ; Fédérations syndicales de la métallurgie.

**Révision.** Ferait monter : Indice à 24 ou moins en 2025. Ferait baisser : Remontée en 2025. À surveiller : Rapport annuel sur les accidents du travail.

**Ce qui manque.** Accidents liés aux robots en France.

Preuves du socle : E2041, E127, E2047.

#### EVT-IND-A4 — L’IA entre dans la production

**Événement.** La part des entreprises manufacturières utilisant l’IA pour leurs processus de production atteint le seuil indiqué.
- Territoire : France · population : Entreprises manufacturières de 10 salariés ou plus
- Échéance : enquête 2027 · seuil : 5 % puis 8 %
- Critère de constat : Eurostat, enquête sur le numérique dans les entreprises.
- Statut : rare · chemins du socle : IND-1

**Situation de référence (données)** : 3,5 % en 2025 [REF-IND-IA-C-PPP-FR-2025] ; 16,9 % utilisent au moins une technologie d’IA, contre 7,4 % en 2024 [REF-IND-IA-C-TANY-FR-2025] ; 2 % utilisent une IA de déplacement autonome de machines [REF-IND-IA-C-TAR-FR-2025].

**Estimation Bascule** (2026-11-27, confiance moyenne) :

| Seuil ou issue | Valeur centrale | Fourchette de jugement |
|---|---|---|
| 5 % ou plus | 60 % | 40 à 75 % |
| 8 % ou plus | 25 % | 10 à 40 % |

- Point de départ : L’usage de l’IA, tous usages confondus, a plus que doublé en un an dans l’industrie ; l’usage en production suit de loin.
- Ce qui pousse vers le haut : Progression rapide de l’usage général. Suramortissement étendu à l’IA par les députés.
- Meilleurs arguments contraires : Plus de 70 % des industriels restaient au stade des pilotes selon une étude de cabinet. Les gains de l’IA industrielle arrivent après une phase de pertes, selon une étude américaine. Question d’enquête susceptible de changer.

**Part attribuable à l’IA.** Par construction.

**Qui.** Entreprises et opérateurs.

**Quand.** 2026-2027. **Comment.** Contrôle qualité, maintenance, pilotage de lignes.

**Conséquences.**
- Positive : Qualité, moins de rebuts.
- Négative : Surveillance des cadences.

**Qui peut infléchir.** Dirigeants de PME industrielles ; Organisations de filière industrielle ; Présidente de la CNIL (Marie-Laure Denis) ; Normalisation et évaluation de conformité.

**Révision.** Ferait monter : Chiffre 2026 au-dessus de 4,5 %. Ferait baisser : Stagnation en 2026. À surveiller : Eurostat, chaque hiver.

**Ce qui manque.** Chiffres 2026, non encore publiés.

Preuves du socle : E2063, E125, E2048.

### B. Production concentrée, emplois déplacés

Les gains vont aux entreprises qui s’équipent ; leurs concurrentes perdent des emplois ; sites et aides se concentrent. Chemins du socle : IND-2.

**Les décisions qui orientent ce chemin.** Décisions de groupes sur la localisation des sites, et décisions de l’État sur la destination des aides ; effets sur les concurrents que personne ne décide.

- Arbitrages : Moderniser un site, ou le fermer et produire ailleurs. Pour l’État : conditionner les aides à l’emploi et exiger leur remboursement, ou non. Concentrer les aides sur quelques grands projets, ou les répartir.
- Qui les prend, avec quelle marge : Groupes industriels : arrêt de l’assemblage dans une usine automobile d’Île-de-France annoncé en avril 2026 ; fermeture de deux usines de pneumatiques. État : 1 % des projets du plan d’investissement concentrent 49 % des montants. Commission d’enquête du Sénat : recommande le remboursement des aides en cas de délocalisation dans les deux ans. Commission européenne : texte proposé visant 20 % du PIB pour l’industrie en 2035, non adopté.
- Contraintes : Coût horaire de 47 euros dans l’industrie française, contre 28 en Espagne et 17 en Pologne. Marchés en baisse et surcapacités invoqués par les entreprises. Finances publiques.
- Personnes affectées qui ne sont pas représentées : Salariés des entreprises concurrentes qui ne s’équipent pas. Territoires d’un seul employeur. Sous-traitants dont les donneurs d’ordre « connaissent souvent mal le nombre précis ».

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-IND-B1 — L’emploi manufacturier baisse nettement

**Événement.** L’emploi dans l’industrie manufacturière passe sous 2,7 millions de personnes.
- Territoire : France · population : Emploi manufacturier
- Échéance : année 2028 · seuil : 2 700 milliers · conditions : Comptes nationaux.
- Critère de constat : Eurostat ou Insee, emploi par branche.
- Statut : stable depuis 2024 · chemins du socle : IND-2

**Situation de référence (données)** : 2 799 milliers en 2025, contre 2 705 en 2019 [REF-IND-EMP-C-FR-2025] ; emploi salarié industriel : −0,6 % sur un an au troisième trimestre 2026 [REF-IND-EMP-SALPRIV-INDUS-FR-VAR1AN-2026T3].

**Estimation Bascule** (2026-11-27) : **30 %**, fourchette de jugement 15 à 45 %, confiance moyenne.

- Point de départ : Au rythme actuel de −0,6 % par an, l’emploi serait d’environ 2 750 milliers en 2028 ; le seuil suppose une baisse deux fois plus rapide.
- Ce qui pousse vers le haut : Fermetures annoncées dans l’automobile et les pneumatiques. Créations de sites en net recul. Emploi des matériels de transport déjà sous son niveau de 2019.
- Meilleurs arguments contraires : Emploi supérieur à 2019. Agroalimentaire et électronique en hausse. En France, l’automatisation a un effet positif sur l’emploi des entreprises qui s’équipent.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-IND-CEDEFOP-FR-2035] Agence de l'UE, modèle macro-sectoriel, France, 2025 → 2035 : Évolution de l'emploi dans l'industrie manufacturière en France 2015-2035 — **** qualitatif : « weak growth or a small decline ». Type : projection de modèle.
- [PUB-IND-FS-REINDUS-12PC] Organisme public de prospective, France, 2024 (note publiée en 2024, document daté 2025-02 sur le site) → 2035 : Emplois à créer dans l'industrie manufacturière si sa VA atteint 12 % du PIB en 2035 — **740000** emplois créés entre 2022 et 2035. Type : scénario.

**Part attribuable à l’IA.** Faible : les causes invoquées sont le marché et les coûts ; la part de l’automatisation n’est pas mesurée.

**Qui.** Ouvriers et intérimaires de l’industrie.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Emplois en moins si le seuil est atteint | 99 100 emplois | calcul Bascule | Écart au seuil. |
| Emploi en 2028 si la baisse de −0,6 % par an se poursuit | 2 750 milliers | calcul Bascule | HYPOTHÈSE : rythme de l’emploi salarié appliqué à l’emploi total de la branche. |

**Quand.** 2026-2028. **Comment.** Fermetures, départs non remplacés, intérim réduit.

**Conséquences.**
- Négative : Pertes concentrées dans quelques bassins.

**Qui peut infléchir.** Stellantis ; Michelin : fermeture des usines de Cholet et Vannes ; ArcelorMittal France : plan social et four électrique de Dunkerque ; Ministre délégué chargé de l'industrie (Sébastien Martin) ; Commission d'enquête de l'Assemblée sur les défaillances des pouvoirs publics face à la multiplication des plans de licenciements (Denis Masséglia) ; Fédérations syndicales de la métallurgie.

**Révision.** Ferait monter : Baisse annuelle de plus de 1 %. Ferait baisser : Stabilisation. À surveiller : Estimations trimestrielles d’emploi.

**Ce qui manque.** Intérimaires, comptés dans les services.

Preuves du socle : E105, E104, E2060.

#### EVT-IND-B2 — La France perd plus de sites industriels qu’elle n’en gagne

**Événement.** Le solde annuel des ouvertures et fermetures de sites industriels devient négatif.
- Territoire : France · population : Sites industriels
- Échéance : bilan de l’année 2027 · seuil : solde inférieur à zéro
- Critère de constat : Baromètre industriel de l’État.
- Statut : solde positif en baisse · chemins du socle : IND-2

**Situation de référence (données)** : +19 sites en 2025 [REF-IND-SITES-SOLDE-FR-2025] ; +88 en 2024 [REF-IND-SITES-SOLDE-FR-2024].

**Estimation Bascule** (2026-11-27) : **40 %**, fourchette de jugement 25 à 55 %, confiance faible.

- Point de départ : Le solde a été divisé par plus de quatre en un an.
- Ce qui pousse vers le haut : Tendance. Déficit commercial manufacturier creusé à 45 milliards d’euros.
- Meilleurs arguments contraires : Le baromètre compte aussi les extensions. Annonces d’investissements étrangers, rarement chiffrées en emplois. Méthode du baromètre révisable par l’administration qui le publie.

**Part attribuable à l’IA.** Sans lien établi avec l’IA.

**Qui.** Bassins industriels.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Recul du solde entre 2024 et 2025 | 69 sites | calcul Bascule | — |

**Quand.** 2026-2027. **Comment.** Fermetures, projets reportés.

**Conséquences.**
- Négative : Emplois et recettes locales perdus.

**Qui peut infléchir.** Direction générale des entreprises ; Ministre délégué chargé de l'industrie (Sébastien Martin) ; Business France et sommet Choose France ; Présidents de région et Régions de France ; Secrétaire général pour l'investissement (Bruno Bonnell).

**Révision.** Ferait monter : Solde négatif en 2026. Ferait baisser : Rebond en 2026. À surveiller : Baromètre semestriel.

**Ce qui manque.** Bilan 2026.

Preuves du socle : E102, E115.

#### EVT-IND-B3 — L’industrie pèse davantage dans l’économie

**Événement.** La part de l’industrie manufacturière dans la valeur ajoutée atteint 12 %.
- Territoire : France · population : Économie
- Échéance : année 2029 · seuil : 12 %
- Critère de constat : Eurostat, comptes nationaux.
- Statut : stable · chemins du socle : IND-2

**Situation de référence (données)** : 11,2 % en 2025, comme en 2019 [REF-IND-VA-MANUF-PART-FR-2025] ; Allemagne : 19,4 % [REF-IND-VA-MANUF-PART-DE-2025] ; solde des produits manufacturés : −44,9 milliards d’euros [REF-IND-SOLDE-MANUF-FR-2025].

**Estimation Bascule** (2026-11-27) : **10 %**, fourchette de jugement 5 à 20 %, confiance moyenne.

- Point de départ : Part inchangée en six ans malgré les plans publics.
- Ce qui pousse vers le haut : Plans d’investissement. Productivité horaire en hausse de 5 % depuis 2020.
- Meilleurs arguments contraires : Un organisme public estime qu’il faudrait 740 000 emplois de plus. Objectif européen comparable jugé « déraisonnable » par le Sénat. Déficit commercial en hausse.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-IND-FS-REINDUS-12PC] Organisme public de prospective, France, 2024 (note publiée en 2024, document daté 2025-02 sur le site) → 2035 : Emplois à créer dans l'industrie manufacturière si sa VA atteint 12 % du PIB en 2035 — **740000** emplois créés entre 2022 et 2035. Type : scénario.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Ensemble de l’économie.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Valeur ajoutée supplémentaire nécessaire, en points | 0,80 point de valeur ajoutée | calcul Bascule | Écart au seuil. |

**Quand.** 2029. **Comment.** Relocalisations, montée en gamme.

**Conséquences.**
- Positive : Emplois qualifiés, balance commerciale.

**Qui peut infléchir.** Président de la République (Emmanuel Macron) ; Ministre délégué chargé de l'industrie (Sébastien Martin) ; Secrétaire général pour l'investissement (Bruno Bonnell) ; Vice-président exécutif de la Commission européenne chargé de la prospérité et de la stratégie industrielle (Stéphane Séjourné) ; Présidente de la commission des affaires économiques du Sénat (Dominique Estrosi Sassone).

**Révision.** Ferait monter : Part à 11,6 % en 2027. Ferait baisser : Recul sous 11 %. À surveiller : Comptes annuels.

Preuves du socle : E103, E108, E114.

#### EVT-IND-B4 — Des robots humanoïdes travaillent en nombre dans des usines françaises

**Événement.** Le nombre de robots humanoïdes en service dans les usines d’un constructeur automobile français atteint le seuil indiqué.
- Territoire : France et Espagne · population : Usines du constructeur
- Échéance : fin 2027 · seuil : 100 puis 350 robots · conditions : Constat par l’entreprise ou la presse, robots en service et non livrés.
- Critère de constat : Communication de l’entreprise, presse spécialisée.
- Statut : annoncé · chemins du socle : IND-2

**Situation de référence (données)** : environ 7 000 humanoïdes de grande taille vendus dans le monde en 2025 ; pilotage à distance souvent nécessaire [REF-V-IND-HUM-7000].

**Estimation Bascule** (2026-11-27, confiance faible) :

| Seuil ou issue | Valeur centrale | Fourchette de jugement |
|---|---|---|
| 100 ou plus | 20 % | 10 à 35 % |
| 350 ou plus | 5 % | 5 à 15 % |

- Point de départ : Feuille de route de l’entreprise : une dizaine fin 2026, 350 fin 2027. Les annonces comparables d’un constructeur américain pour 2025 n’ont pas été tenues.
- Ce qui pousse vers le haut : Engagement public d’un industriel et de son fournisseur. Tâches visées précises.
- Meilleurs arguments contraires : Précédent : annonce non tenue pour 2025 aux États-Unis. Un essai de onze mois dans une usine américaine n’a porté que sur un poste. Nombre de robots réellement en service fin 2026 non connu.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-IND-RENAULT-CALVIN-350] Entreprises productrice et cliente, France (usines Renault), 2026-04-23 → 18 mois après avril 2026 (vers fin 2027) : Déploiement de 350 humanoïdes Calvin-40 sur les chaînes de Renault — **350** unités déployées. Type : intention déclarée. Note sur la source : Entreprises parties prenantes (Renault actionnaire de Wandercraft).
- [PUB-IND-TESLA-OPTIMUS-1M] Dirigeant de l'entreprise productrice, États-Unis, 2026-01-28 → « long-term » (non daté) ; production significative « probablement » fin 2026 : Capacité de production d'Optimus d'un million d'unités par an dans l'usine de Fremont — **1000000** unités par an (capacité visée). Type : déclaration d'un dirigeant. Note sur la source : Dirigeant de l'entreprise (intérêt direct, y compris boursier).

**Part attribuable à l’IA.** Par construction.

**Qui.** Intérimaires tenant aujourd’hui ces postes.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Part des ventes mondiales de 2025 que représenteraient 350 robots | 5 % | calcul Bascule | — |

**Quand.** 2027. **Comment.** Remplacement de tâches de manutention pénibles.

**Conséquences.**
- Positive : Pénibilité réduite.
- Négative : Missions d’intérim supprimées, sans plan social.

**Qui peut infléchir.** Renault Group ; Constructeurs et intégrateurs de robots ; Fédérations syndicales de la métallurgie ; Inspection du travail.

**Révision.** Ferait monter : Dix robots confirmés en service fin 2026. Ferait baisser : Report annoncé. À surveiller : Communiqués. Comptes rendus des instances du personnel.

**Ce qui manque.** Robots réellement en service.

Preuves du socle : E121, E2060.

### C. Diffusion lente, promesses non tenues

Les robots humanoïdes et les véhicules autonomes arrivent bien plus tard qu’annoncé ; l’IA reste peu présente dans la production. Chemins du socle : IND-3.

**Les décisions qui orientent ce chemin.** Annonces d’entreprises et de banques qui y ont intérêt ; décisions d’achat reportées par des entreprises prudentes ; autorisations données territoire par territoire.

- Arbitrages : Attendre que la technique soit mûre, ou prendre le risque d’être le premier. Pour une collectivité : autoriser des véhicules ou robots autonomes sur sa voirie, ou non. Pour l’État : financer des démonstrateurs, ou la diffusion d’équipements éprouvés.
- Qui les prend, avec quelle marge : Fabricants de robots et de véhicules autonomes : annonces répétées, souvent non tenues. Collectivités et autorités de transport : fixent les zones ; une première navette est visée en Île-de-France début 2028. Ministère des transports : cadre d’homologation des robots de livraison publié en août 2026. Entreprises industrielles : 3,5 % utilisent l’IA pour leur production.
- Contraintes : Fiabilité : les humanoïdes exigent souvent un pilotage à distance, selon la fédération des fabricants. Sécurité et responsabilité. Coût d’intégration, compétences rares.
- Personnes affectées qui ne sont pas représentées : Conducteurs et livreurs, plus d’un million de personnes, sans visibilité sur le calendrier. Salariés formés à des outils abandonnés. Contribuables finançant des projets sans suite.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-IND-C1 — Un service de véhicules sans conducteur ouvre au public en France

**Événement.** Un service régulier de transport de personnes par véhicules sans conducteur à bord est ouvert au public sur voie ouverte.
- Territoire : France · population : Usagers des transports
- Échéance : avant le 31 décembre 2028 · seuil : un service · conditions : Sans opérateur de sécurité à bord ; hors site fermé.
- Critère de constat : Décision d’autorisation et constat de presse.
- Statut : non observé · chemins du socle : IND-3

**Situation de référence (données)** : États-Unis : 500 000 courses payantes par semaine pour un opérateur [REF-IND-VA-WAYMO-COURSES-2026] ; France : seul un cadre d’homologation des robots de livraison existe [REF-IND-VA-FR-ROBOTS-LIVRAISON].

**Estimation Bascule** (2026-11-27) : **20 %**, fourchette de jugement 10 à 35 %, confiance faible.

- Point de départ : Une première navette est visée début 2028 en Île-de-France ; aucune homologation recensée.
- Ce qui pousse vers le haut : Services réels à grande échelle aux États-Unis et en Chine. Calendrier public d’une autorité de transport.
- Meilleurs arguments contraires : Sur vingt prévisions de dirigeants faites en 2017, aucune des dix-huit échues ne s’est réalisée. Nombre d’homologations en France : non trouvé. Les services existants recourent à des opérateurs à distance.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-IND-IDFM-NAVETTE-2028] Autorité organisatrice des mobilités, Île-de-France, 2026-09-10 (présenté), rapporté le 19/11/2026 → début 2028 : Roulage d'un premier véhicule de transport collectif autonome du nouveau programme francilien — **1** premier véhicule. Type : intention déclarée.
- [PUB-IND-WAYMO-1M] Dirigeante de l'entreprise, États-Unis, 2026-02-11 → fin 2026 : Plus d'un million de courses payantes de robotaxi par semaine aux États-Unis — **1000000** courses payantes par semaine (« more than »). Type : déclaration d'un dirigeant. Note sur la source : Dirigeante de l'entreprise (intérêt).

**Part attribuable à l’IA.** Par construction.

**Qui.** Usagers ; plus d’un million de conducteurs à terme.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Conducteurs de véhicules et d’engins | 1 080 000 personnes | calcul Bascule | Effectif en emploi en 2025 ; population concernée à long terme, non à l’échéance. |

**Quand.** 2028 au plus tôt. **Comment.** Navettes sur itinéraire fixe.

**Conséquences.**
- Positive : Dessertes nouvelles.
- Négative : Inquiétude pour les métiers de la conduite.

**Qui peut infléchir.** Ministre des transports (Philippe Tabarot) ; Collectivités et autorités organisatrices de la mobilité ; Opérateurs et porteurs de services de véhicules autonomes.

**Révision.** Ferait monter : Autorisation délivrée en 2027. Ferait baisser : Report du projet francilien. À surveiller : Journal officiel. Délibérations des autorités de transport.

**Ce qui manque.** Homologations délivrées.

Preuves du socle : E129.

#### EVT-IND-C2 — Les ventes mondiales de robots humanoïdes décollent

**Événement.** Les ventes mondiales de robots humanoïdes de grande taille dépassent 50 000 unités sur une année.
- Territoire : Monde · population : Fabricants
- Échéance : année 2027 · seuil : 50 000 unités · conditions : Même définition que la fédération des fabricants.
- Critère de constat : Rapport annuel de la fédération internationale de robotique.
- Statut : 7 000 en 2025 · chemins du socle : IND-3

**Situation de référence (données)** : environ 7 000 unités en 2025 [REF-V-IND-HUM-7000] ; chez le premier fabricant, 9 % seulement des revenus viennent d’applications industrielles [REF-IND-HUMANOIDES-UNITREE-PART-INDUS] ; prix moyen : environ 25 000 dollars [REF-IND-HUMANOIDES-UNITREE-PRIX].

**Estimation Bascule** (2026-11-27) : **15 %**, fourchette de jugement 5 à 30 %, confiance faible.

- Point de départ : Il faudrait multiplier les ventes par sept en deux ans.
- Ce qui pousse vers le haut : Prix en forte baisse. Production chinoise en croissance rapide.
- Meilleurs arguments contraires : L’essentiel des ventes va à la recherche, à la démonstration et au loisir. Prévisions émanant de banques et de fabricants intéressés. Pilotage à distance encore fréquent.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-IND-GS-HUMANOIDES-2030-V2024] Analystes d'une banque d'investissement, Monde, 2024-02-27 → 2030 : Livraisons mondiales d'humanoïdes en 2030 (scénario central), presque toutes à usage industriel — **250000** unités livrées dans l'année (« more than »). Type : projection de modèle. Note sur la source : Banque d'investissement : conseille des investisseurs du secteur (intérêt possible) ; rapport complet réservé aux clients.
- [PUB-IND-GS-HUMANOIDES-2035-V2026] Analystes d'une banque, Monde, 2026-09 (rapporté le 15/09/2026) → 2035 : Livraisons mondiales d'humanoïdes en 2035 — **6500000** unités livrées dans l'année (environ ; 6,48 millions selon GuruFocus). Type : projection de modèle. Note sur la source : Banque d'investissement (intérêt possible) ; relais par un site spécialisé reprenant 24/7 Wall St. et GuruFocus.
- [PUB-IND-MS-HUMANOIDES-2050] Analystes d'une banque, Monde (Chine 302,3 millions ; États-Unis 77,7 millions), 2025-04-29 (rapport « A $5 Trillion Global Market » ; article du 14/05/2025) → 2050 : Humanoïdes en usage dans le monde en 2050 — **1000000000** unités en usage (« more than 1 billion »). Type : projection de modèle. Note sur la source : Banque d'investissement (intérêt possible) ; rapport complet réservé aux clients.

**Part attribuable à l’IA.** Par construction.

**Qui.** Peu de salariés concernés à cette échéance.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Multiplication nécessaire des ventes | 7,14 fois | calcul Bascule | — |

**Quand.** 2027. **Comment.** Ventes aux laboratoires, puis aux usines.

**Conséquences.**
- Négative : Décisions publiques et privées fondées sur des annonces.

**Qui peut infléchir.** Constructeurs et intégrateurs de robots ; Normalisation et évaluation de conformité ; Vice-président exécutif de la Commission européenne chargé de la prospérité et de la stratégie industrielle (Stéphane Séjourné).

**Révision.** Ferait monter : Plus de 20 000 ventes en 2026. Ferait baisser : Rappels ou accidents. À surveiller : Rapport annuel de la fédération.

**Ce qui manque.** Ventes 2026.

Preuves du socle : E121.

## 6. Conséquences par groupe

Aucune note globale : un même chemin améliore la situation d’un groupe et dégrade celle d’un autre.

| Groupe | Si l’automatisation est ciblée (A) | Si la production se concentre (B) | Si la diffusion reste lente (C) |
|---|---|---|---|
| Ouvriers qualifiés | Postes moins pénibles, compétences reconnues | Emploi maintenu dans les sites équipés | Peu de changement |
| Intérimaires et peu qualifiés | Tâches pénibles supprimées, reconversion à organiser | Missions supprimées sans procédure | Emploi maintenu, pénibilité aussi |
| PME industrielles | Investissement aidé | Parts de marché perdues face aux mieux équipées | Retard accumulé |
| Bassins industriels | Sites modernisés | Fermetures concentrées | Érosion lente |
| Conducteurs et livreurs | Aides à la conduite | Peu concernés à cette échéance | Statu quo |
| Finances publiques | Dépense fiscale modeste | Aides concentrées, remboursement rarement exigé | Dépenses de démonstrateurs sans suite |

## 7. Acteurs : qui peut infléchir quoi

Titulaires vérifiés le 27/11/2026 sur une source officielle ou institutionnelle. La capacité d’agir n’est ni un soutien à un chemin, ni une responsabilité juridique. Détail, sources et actes dans `donnees/acteurs.csv`.

| Rôle | Titulaire | Levier réel et contraintes | Acte ou décision documenté | Chemins |
|---|---|---|---|---|
| Ministre de l'économie | Roland Lescure | Fiscalité de l’investissement. | Opposé en octobre 2025 à un suramortissement robotique ; le Gouvernement en propose un à l’article 9 du budget 2027. | A |
| Ministre délégué chargé de l'industrie | Sébastien Martin | Politique industrielle, suivi des restructurations. | Annonce 1 200 emplois industriels préservés sur un site automobile dont l’assemblage s’arrête ; les autres sources donnent des chiffres différents. | A, B |
| Commission des finances de l'Assemblée nationale | Éric Coquerel | Vote de la fiscalité. | Article 9 adopté le 27 octobre 2026 puis emporté par le rejet des recettes le 4 novembre. | A |
| Secrétaire général pour l'investissement | Bruno Bonnell | Pilote le plan d’investissement de l’État. | 31 lauréats en robotique annoncés le 18 juin 2026 pour 68 millions d’euros d’aides (montants annoncés, non versés). | A, B |
| Dirigeants de PME industrielles | non vérifié | Décident d’investir et quels postes automatiser. | Environ 2 400 entreprises ont utilisé l’avantage fiscal de 2019-2020. | A, B, C |
| Renault Group | non vérifié | Choix d’équipement de ses usines. | Feuille de route annoncée : une dizaine d’humanoïdes fin 2026, 350 fin 2027. | A, B |
| Stellantis | non vérifié | Localisation de la production. | Arrêt de l’assemblage sur un site d’Île-de-France annoncé le 16 avril 2026, pas avant fin 2028 ; motif invoqué : marché en baisse et surcapacité. | B |
| Commission d'enquête du Sénat sur l'utilisation des aides publiques aux grandes entreprises et à leurs sous-traitants | Olivier Rietmann | Contrôle et propositions. | Rapport du 1er juillet 2025 : remboursement total d’une aide en cas de délocalisation dans les deux ans (recommandation, non adoptée). | B |
| Direction d'Amazon France Logistique | non vérifié | Organisation du travail en entrepôt. | Amende ramenée de 32 à 15 millions d’euros par le Conseil d’État le 23 décembre 2025 ; le suivi des cadences n’est pas jugé illégal en lui-même. | A, B |
| Ministre des transports | Philippe Tabarot | Homologation des véhicules et robots autonomes. | Arrêté du 28 juillet 2026 sur les robots de livraison ; zones fixées par les collectivités. | C |
| Vice-président exécutif de la Commission européenne chargé de la prospérité et de la stratégie industrielle | Stéphane Séjourné | Propositions de règles et d’objectifs industriels européens. | Texte proposé le 4 mars 2026, objectif de 20 % du PIB en 2035 ; non adopté au 27 novembre 2026. | B |
| Union des industries et métiers de la métallurgie | Éric Trappier | Négocie pour les employeurs de la métallurgie. | Accord territorial du 10 avril 2026 sur la formation à la robotisation et à l’IA. | A |
| Personnes affectées sans siège à la table | non vérifié | Aucun levier direct. | Intérimaires, salariés des sous-traitants, habitants des bassins d’un seul employeur. | A, B, C |

Non vérifiés sur source officielle, donc non nommés : direction générale des entreprises, organisme de prévention des risques professionnels, agence d’attractivité, fédérations syndicales et organisations de filière, direction française d’un groupe de logistique.

## 8. Les choix qui déplacent le plus les probabilités

| Choix | Événement | Sans ce choix | Avec ce choix | Qui décide |
|---|---|---|---|---|
| Suramortissement en vigueur en 2027 | EVT-IND-A2 Les installations de robots repartent | 40 % | 60 % | Gouvernement et Parlement |

Écart estimé par Bascule, de confiance faible. L’avantage fiscal agit sur l’investissement ; rien dans le texte proposé ne porte sur l’emploi, la pénibilité ou la participation des opérateurs. Les décisions qui déterminent qui gagne et qui perd — quels postes, quels sites, quelles contreparties aux aides — sont prises dans les entreprises et lors de l’attribution des aides.

## 9. Ce que d’autres ont estimé

| Code | Qui | Événement de l’auteur | Territoire | Échéance | Valeur | Type |
|---|---|---|---|---|---|---|
| PUB-IND-IFR-INST-2029 | Idem | Installations mondiales annuelles de robots industriels en 2029 | Monde | 2029 | 806000 robots installés dans l'a | prévision ponctuelle |
| PUB-IND-GS-HUMANOIDES-2030-V2024 | Analystes d'une banque d'investissement | Livraisons mondiales d'humanoïdes en 2030 (scénario central), presque toutes à usage industriel | Monde | 2030 | 250000 unités livrées dans l'ann | projection de modèle |
| PUB-IND-GS-HUMANOIDES-2035-V2026 | Analystes d'une banque | Livraisons mondiales d'humanoïdes en 2035 | Monde | 2035 | 6500000 unités livrées dans l'ann | projection de modèle |
| PUB-IND-MS-HUMANOIDES-2050 | Analystes d'une banque | Humanoïdes en usage dans le monde en 2050 | Monde (Chine 302,3 millio | 2050 | 1000000000 unités en usage (« more t | projection de modèle |
| PUB-IND-RENAULT-CALVIN-350 | Entreprises productrice et cliente | Déploiement de 350 humanoïdes Calvin-40 sur les chaînes de Renault | France (usines Renault) | 18 mois après avril 2026 (vers | 350 unités déployées | intention déclarée |
| PUB-IND-WAYMO-1M | Dirigeante de l'entreprise | Plus d'un million de courses payantes de robotaxi par semaine aux États-Unis | États-Unis | fin 2026 | 1000000 courses payantes par sema | déclaration d'un dirigeant |
| PUB-IND-IDFM-NAVETTE-2028 | Autorité organisatrice des mobilités | Roulage d'un premier véhicule de transport collectif autonome du nouveau programme francilien | Île-de-France | début 2028 | 1 premier véhicule | intention déclarée |
| PUB-IND-FS-REINDUS-12PC | Organisme public de prospective | Emplois à créer dans l'industrie manufacturière si sa VA atteint 12 % du PIB en 2035 | France | 2035 | 740000 emplois créés entre 2022  | scénario |
| PUB-IND-CEDEFOP-FR-2035 | Agence de l'UE, modèle macro-sectoriel | Évolution de l'emploi dans l'industrie manufacturière en France 2015-2035 | France | 2035 |  qualitatif : « weak growt | projection de modèle |

Les prévisions sur les humanoïdes et les véhicules autonomes viennent de fabricants et de banques qui y ont intérêt ; le bilan des prévisions passées est défavorable.

## 10. Limites

- **Estimations non calibrées, d’un seul estimateur**, qui est un modèle d’IA développé par une entreprise du secteur. Aucun expert, acteur ni lecteur ne les a relues. Le registre `donnees/estimations_registre.csv` permettra de les confronter aux résultats.
- **Robots classiques, IA et humanoïdes** sont trois objets distincts ; l’essentiel des données porte sur les premiers.
- **Adoption, densité, effet sur l’emploi** : la France compte beaucoup d’entreprises équipées d’au moins un robot et peu de robots par salarié.
- **Sources intéressées** : fédération des fabricants de robots (densités, installations, ventes d’humanoïdes), banques, entreprises ; l’évaluation de l’avantage fiscal est faite par l’administration qui le gère.
- **Densités de robots** : valeurs transcrites d’une image du communiqué ; méthode changeante d’une édition à l’autre.
- **Titulaires non confirmés au 27 novembre 2026** : ministre chargé de l’industrie (lu en dernier le 18 juin 2026), secrétaire général pour l’investissement.
- **Non trouvés** : usage des robots après 2022, homologations de véhicules autonomes, robots humanoïdes réellement en service, vote du Sénat sur l’article 9.
- Contrôles de la session principale : installations et densités, évaluation de l’avantage fiscal, article 9 et votes, feuille de route des humanoïdes, ventes mondiales, accidents du travail relus dans les pièces.
- **Simulations** : les calculs marqués « hypothèse » donnent des ordres de grandeur conditionnels. Aucun n’est une prévision.
