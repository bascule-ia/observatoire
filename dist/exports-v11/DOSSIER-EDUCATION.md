# Impacts de l’IA sur l’éducation et la formation des compétences — dossier chiffré

Bascule IA, V11, 27/11/2026. Territoire : France. Horizon : fin 2029. Rien n’est intégré au dépôt ni publié ; personne n’a été contacté.

**Statut des chiffres.** Trois sortes de nombres, toujours étiquetés : des **données observées** (statistique publique, avec sa source), des **probabilités publiées** par d’autres (avec leur auteur et leur événement), et des **estimations Bascule** : jugements de l’observatoire, datés, argumentés, révisables. Une estimation Bascule n’est ni un fait, ni une probabilité publiée ; sa fourchette est une fourchette de jugement, pas un intervalle statistique ; elle n’est pas calibrée et vient d’un seul estimateur (`02-METHODE-D-ESTIMATION.md`). Un calcul d’impact qui dépend d’un paramètre hypothétique est une simulation, pas une prévision.

## 1. En bref

- **Un outil conçu pour faire apprendre peut aider ; un assistant généraliste peut nuire.** En Turquie, des lycéens utilisant la version standard ont fait 17 % de moins à l’examen sans l’outil ; avec une version tutrice, ni mieux ni moins bien. Au Nigeria, un tutorat encadré par des enseignants a produit un gain encore visible à un examen passé sans l’outil.
- **Aucune preuve française à ce jour** : estimation Bascule, 35 % (20 à 50 %) qu’une évaluation contrôlée menée en France montre un gain d’ici 2029 ; 55 % si le ministère finance des essais avant de généraliser.
- **Les enseignants sont peu formés** : environ 10 % touchés ; 20 % (10 à 35 %) que la moitié le soit d’ici fin 2028. Il faudrait former près de 340 620 enseignants de plus.
- **Les élèves utilisent déjà massivement ces outils** (82 % des étudiants) ; les fraudes recensées au baccalauréat augmentent (1 208 cas en 2025), l’IA n’en représentant que 8,5 %.
- **Personne ne protège encore les tâches qui forment les débutants** : 20 % (10 à 35 %) qu’une profession adopte une telle règle d’ici 2029, alors que la perte de compétence après usage d’une aide est mesurée en médecine.
- **Les inégalités scolaires ne bougent pas vite dans les statistiques** (15 % (5 à 25 %) pour un écart creusé au baccalauréat), mais l’usage de l’IA est trois fois plus fréquent chez les plus diplômés.
- **L’école dépend d’outils qu’elle ne maîtrise pas** : un assistant public pour les enseignants est annoncé mais pas déployé (30 % (15 à 45 %) pour 100 000 enseignants équipés fin 2028) ; un fournisseur offre un an d’accès aux étudiants, puis facture.
- **Les décisions sont très dispersées** : chaque enseignant, chaque élève, chaque famille décide de son usage ; le ministère fixe un cadre sans force réglementaire ; les élèves, mineurs, n’ont pas voix au chapitre.

## 2. L’arbre

```
IMPACTS DE L’IA SUR L’ÉDUCATION ET LA FORMATION DES COMPÉTENCES (France, horizon fin 2029)
├─ A. Un tutorat qui renforce l’autonomie
│   ├─ EVT-EDU-A1  20 % (10–35)  La moitié des enseignants est formée à l’IA
│   ├─ EVT-EDU-A2  35 % (20–50)  Un tuteur d’IA fait ses preuves en France
│   ├─ EVT-EDU-A3  45 % (30–65)  La formation des élèves à l’IA devient effective
├─ B. Réussite apparente, dépendance réelle
│   ├─ EVT-EDU-B1  35 % (20–50)  Les fraudes au baccalauréat augmentent fortement
│   ├─ EVT-EDU-B2  35 % (20–50)  Les examens sont modifiés à cause de l’IA
│   ├─ EVT-EDU-B3  20 % (10–35)  Une profession protège les tâches qui forment ses débutants
├─ C. Éducation polarisée et dépendante de ses fournisseurs
│   ├─ EVT-EDU-C1  15 % (5–25)  L’écart de réussite selon l’origine sociale se creuse
│   ├─ EVT-EDU-C2  30 % (15–45)  L’État équipe ses enseignants d’un assistant public
```

Chaque événement se lit de gauche à droite : définition → probabilité → conséquences (qui, combien, quand, comment) → acteurs. Données : `donnees/arbre_education.json` ; aperçu : `arbre_apercu.html`.

## 3. Tableau comparatif

| Événement | Échéance | Estimation Bascule | Confiance | Ampleur si l’événement se produit | Part attribuable à l’IA |
|---|---|---|---|---|---|
| **EVT-EDU-A1** La moitié des enseignants est formée à l’IA | constat publié avant le 31 décembre 2028 | 20 % (10 à 35 %) | moyenne | 341 000 enseignants | Sans objet |
| **EVT-EDU-A2** Un tuteur d’IA fait ses preuves en France | publication avant le 31 décembre 2029 | 35 % (20 à 50 %) | moyenne | 1,17 euros | Par construction |
| **EVT-EDU-A3** La formation des élèves à l’IA devient effective | chiffre publié avant le 31 décembre 2027 | 45 % (30 à 65 %) | moyenne | 66,7 % de la cible | Sans objet |
| **EVT-EDU-B1** Les fraudes au baccalauréat augmentent fortement | session 2028 | 35 % (20 à 50 %) | moyenne | 103 cas | Faible dans les chiffres : 8,5 % des types de fraude |
| **EVT-EDU-B2** Les examens sont modifiés à cause de l’IA | avant le 31 décembre 2029 | 35 % (20 à 50 %) | faible | non chiffrée | Par construction |
| **EVT-EDU-B3** Une profession protège les tâches qui forment ses débutants | avant le 31 décembre 2029 | 20 % (10 à 35 %) | faible | non chiffrée | Sans objet |
| **EVT-EDU-C1** L’écart de réussite selon l’origine sociale se creuse | session 2029 | 15 % (5 à 25 %) | moyenne | 9,60 points | Non mesurable par cette statistique |
| **EVT-EDU-C2** L’État équipe ses enseignants d’un assistant public | avant le 31 décembre 2028 | 30 % (15 à 45 %) | faible | 64,1 fois | Sans objet |

## 4. Ce qui est observé, ce qui ne l’est pas

| Déjà observé (données) | Pas observé à ce jour |
|---|---|
| Usage massif par les étudiants (82 %) | Effet mesuré sur les acquis des élèves en France |
| Environ 10 % des enseignants touchés par une formation | Nombre d’enseignants formés à fin 2026 |
| Cadre d’usage publié en juin 2025 | Effectifs réels du parcours de formation des élèves |
| Fraudes recensées au baccalauréat en hausse de 29 % | Usage de l’IA dans le travail à la maison |
| Perte de compétence mesurée après usage d’une aide (médecine, programmation) | Règle préservant des tâches sans IA pour les débutants |
| Un outil public arrêté en privant des enseignants de leur accès | Assistant public déployé à grande échelle |

## 5. Les chemins, leurs décisions et leurs événements

### A. Un tutorat qui renforce l’autonomie

Des essais montrent des gains quand l’outil est conçu pour faire apprendre et que les enseignants l’encadrent ; ces conditions sont rarement réunies aujourd’hui en France. Chemins du socle : EDU-1.

**Les décisions qui orientent ce chemin.** Décisions du ministère (cadre, formation, achats), et décisions prises classe par classe par plus de 850 000 enseignants, libres de leur pédagogie.

- Arbitrages : Acheter et déployer un outil conçu pour l’enseignement, ou laisser s’installer les assistants généralistes. Former tous les enseignants, ou les seuls volontaires. Évaluer les effets avant de généraliser, ou généraliser d’abord.
- Qui les prend, avec quelle marge : Ministère de l’éducation nationale : cadre d’usage de juin 2025, sans portée réglementaire selon un syndicat ; budget de formation sous-consommé. Enseignants : décident de l’usage en classe ; environ 10 % touchés par une formation. Collectivités : financent équipements et licences. Opérateurs publics de formation et d’évaluation : moyens en baisse au projet de budget 2027.
- Contraintes : Les crédits consacrés à l’IA en éducation ne sont pas identifiables, selon un rapport parlementaire. Obligation de formation continue « peu suivie d’effets ». Protection des données de mineurs.
- Personnes affectées qui ne sont pas représentées : Élèves, mineurs, sans voix dans le choix des outils. Familles qui ne peuvent ni accompagner ni payer. Enseignants contractuels, les moins formés.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-EDU-A1 — La moitié des enseignants est formée à l’IA

**Événement.** Au moins 50 % des enseignants ont suivi une formation à l’IA.
- Territoire : France · population : Enseignants des premier et second degrés
- Échéance : constat publié avant le 31 décembre 2028 · seuil : 50 % · conditions : Chiffre publié par le ministère, l’inspection générale ou une enquête représentative.
- Critère de constat : Rapport de l’inspection générale, bilan ministériel ou enquête internationale.
- Statut : très loin du seuil · chemins du socle : EDU-1

**Situation de référence (données)** : environ 10 % des enseignants touchés par une formation en 2025 selon l’inspection générale [REF-V-EDU-FORM-10] ; 366 100 enseignants du premier degré [REF-EDU-ENS-1D-2025] ; 485 450 du second degré [REF-EDU-ENS-2D-2025] ; moyenne de l’OCDE : 36 % des enseignants de collège utilisent l’IA ; France : moins de 20 % [REF-EDU-TALIS-OCDE-IA-2024].

**Estimation Bascule** (2026-11-27) : **20 %**, fourchette de jugement 10 à 35 %, confiance moyenne.

- Point de départ : Il faudrait former environ 340 000 enseignants de plus en trois ans, alors qu’un opérateur annonce 32 500 personnels formés et que ses moyens baissent.
- Ce qui pousse vers le haut : Formation rendue obligatoire pour les élèves, ce qui suppose des enseignants formés. Près d’un millier de formateurs académiques annoncés.
- Meilleurs arguments contraires : Crédits de formation sous-consommés de plus d’un milliard d’euros en 2024, toutes formations confondues. Suppression de 119 postes chez l’opérateur de formation au projet de budget 2027. Obligation de formation continue « peu suivie d’effets ».

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-EDU-PIXIA-4E-2DE] Ministère, France, 2026 → année scolaire 2025-2026 : Parcours PixIA dédié à l'IA obligatoire pour les élèves de quatrième et de seconde (depuis janvier 2026) — **100** % des élèves de 4e et de 2de (obligation). Type : intention déclarée.
- [PUB-EDU-ASSIST-ENS-2026-27] Ministère (annonce relayée), France, 2026-06-19 → année scolaire 2026-2027 : Version spécialisée de l'assistant IA de l'État destinée aux enseignants progressivement déployée — **** . Type : intention déclarée.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si la formation à l’IA est rendue obligatoire sur le temps de service et financée | 45 % |  |
| Sinon | 15 % |  |

**Part attribuable à l’IA.** Sans objet.

**Qui.** Enseignants ; indirectement, 12,5 millions d’élèves.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Enseignants à former pour atteindre le seuil | 341 000 enseignants | calcul Bascule | HYPOTHÈSE : 10 % déjà formés ; seuil appliqué aux effectifs de 2025-2026. |

**Quand.** 2027-2028. **Comment.** Formations académiques, modules en ligne.

**Conséquences.**
- Positive : Usage encadré, capacité à repérer les erreurs.

**Qui peut infléchir.** Ministre de l'éducation nationale (Édouard Geffray) ; Directrice générale de l'enseignement scolaire (Caroline Pascal) ; Réseau Canopé ; Recteurs d'académie ; SNES-FSU ; Président de la commission des affaires culturelles et de l'éducation de l'Assemblée nationale (Alexandre Portier).

**Révision.** Ferait monter : Bilan ministériel au-dessus de 25 % fin 2027. Ferait baisser : Nouvelle baisse des moyens de formation. À surveiller : Rapports de l’inspection générale. Lois de finances.

**Ce qui manque.** Nombre d’enseignants formés au 27 novembre 2026 : non publié.

Preuves du socle : E1658, E543.

#### EVT-EDU-A2 — Un tuteur d’IA fait ses preuves en France

**Événement.** Une évaluation contrôlée menée en France montre qu’un tuteur d’IA améliore les acquis des élèves mesurés sans l’outil.
- Territoire : France · population : Élèves du primaire ou du secondaire
- Échéance : publication avant le 31 décembre 2029 · seuil : gain statistiquement significatif à une épreuve passée sans l’outil · conditions : Essai avec groupe de comparaison.
- Critère de constat : Publication de la direction de l’évaluation, du conseil scientifique ou d’une équipe de recherche.
- Statut : non observé · chemins du socle : EDU-1

**Situation de référence (données)** : un outil d’IA pour les élèves de seconde : marché de 2,8 millions d’euros, résultats non publiés [REF-EDU-MIA-COUT-2022] ; 191 expérimentations pédagogiques recensées [REF-EDU-OBS-IA-EXPE-2026].

**Estimation Bascule** (2026-11-27) : **35 %**, fourchette de jugement 20 à 50 %, confiance moyenne.

- Point de départ : À l’étranger, les résultats vont du nul au très positif. En France, la Cour des comptes écrivait en 2019 qu’elle n’avait pu estimer l’effet du numérique sur les résultats des élèves.
- Ce qui pousse vers le haut : Au Nigeria, un tutorat guidé par des enseignants a gagné 0,31 écart-type, et 0,21 à un examen passé sans l’outil. Un assistant aidant des tuteurs humains améliore la maîtrise de 4 points pour 20 dollars par an. 191 expérimentations en cours.
- Meilleurs arguments contraires : En Turquie, les élèves utilisant la version standard ont fait 17 % de moins à l’examen sans l’outil ; la version tutrice n’a fait ni mieux ni moins bien que le groupe témoin. Deux expériences préenregistrées ne trouvent aucun effet global. Une méta-analyse aux effets élevés présente un biais de publication avéré. Peu d’évaluations françaises sont menées avec un groupe de comparaison.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si le ministère finance des essais contrôlés avant de généraliser | 55 % |  |
| Sinon | 25 % |  |

**Part attribuable à l’IA.** Par construction.

**Qui.** Élèves ; les effets peuvent être plus forts pour ceux qui réussissent déjà.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Coût de l’outil de seconde par élève de seconde et par an | 1,17 euros | calcul Bascule | HYPOTHÈSE : environ 800 000 élèves de seconde (ordre de grandeur, non relevé dans les pièces) et marché étalé sur trois ans. |

**Quand.** 2027-2029. **Comment.** Essais en classe.

**Conséquences.**
- Positive : Aide individualisée à faible coût si l’effet est confirmé.
- Négative : Dépense sans effet si l’outil est généralisé sans preuve.

**Qui peut infléchir.** Direction de l'évaluation, de la prospective et de la performance ; Président du Conseil scientifique de l'éducation nationale (Stanislas Dehaene) ; Direction du numérique pour l'éducation ; Ministre de l'éducation nationale (Édouard Geffray) ; Titulaires de marchés et éditeurs : EvidenceB, Docaposte / Index Éducation.

**Révision.** Ferait monter : Annonce d’un essai contrôlé national. Ferait baisser : Généralisation sans évaluation. À surveiller : Publications de la direction de l’évaluation et du conseil scientifique.

**Ce qui manque.** Résultats de l’outil de seconde ; nombre d’utilisateurs.

Preuves du socle : E41, E548, E1669.

#### EVT-EDU-A3 — La formation des élèves à l’IA devient effective

**Événement.** Au moins un million d’élèves suivent réellement, sur une année scolaire, le parcours public de formation à l’IA.
- Territoire : France · population : Élèves de quatrième et de seconde
- Échéance : chiffre publié avant le 31 décembre 2027 · seuil : 1 million d’élèves · conditions : Effectif réalisé, non cible.
- Critère de constat : Bilan publié par l’opérateur public ou le ministère.
- Statut : obligation posée, réalisation non publiée · chemins du socle : EDU-1

**Situation de référence (données)** : 429 126 élèves de quatrième ont suivi le parcours de rentrée, hors IA, en 2025 [REF-EDU-PIX-RENTREE-4E-2025] ; cible annoncée : 1,5 million d’élèves par an ; test auprès de 7 000 élèves [REF-V-EDU-PIX-CIBLE].

**Estimation Bascule** (2026-11-27) : **45 %**, fourchette de jugement 30 à 65 %, confiance moyenne.

- Point de départ : Un parcours comparable touche déjà plus de 400 000 élèves d’un seul niveau.
- Ce qui pousse vers le haut : Infrastructure existante. Obligation inscrite dans le cadre d’usage.
- Meilleurs arguments contraires : Aucun effectif réalisé publié. Deux calendriers contradictoires selon les sources. Le cadre n’a pas de portée réglementaire.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-EDU-PIXIA-4E-2DE] Ministère, France, 2026 → année scolaire 2025-2026 : Parcours PixIA dédié à l'IA obligatoire pour les élèves de quatrième et de seconde (depuis janvier 2026) — **100** % des élèves de 4e et de 2de (obligation). Type : intention déclarée.
- [PUB-EDU-SECONDE-IA-2027] Gouvernement, France, 2026-06-19 → rentrée 2027 : Les élèves de seconde bénéficient d'une heure d'enseignement dédiée à l'IA par semaine à partir de la rentrée 2027 — **1** heure par semaine. Type : déclaration d'un dirigeant.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Élèves de quatrième et de seconde.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Élèves à atteindre rapportés à la cible annoncée | 66,7 % de la cible | calcul Bascule | — |

**Quand.** Année scolaire 2026-2027. **Comment.** Parcours en ligne en classe.

**Conséquences.**
- Positive : Connaissances de base pour tous.
- Négative : Un module court ne garantit pas un usage critique.

**Qui peut infléchir.** Pix, groupement d'intérêt public ; Directrice générale de l'enseignement scolaire (Caroline Pascal) ; Ministre de l'éducation nationale (Édouard Geffray).

**Révision.** Ferait monter : Publication d’un bilan au-dessus de 600 000. Ferait baisser : Absence de bilan fin 2027. À surveiller : Données ouvertes de l’opérateur.

**Ce qui manque.** Effectifs réalisés.

Preuves du socle : E1661.

### B. Réussite apparente, dépendance réelle

L’élève ou le débutant réussit mieux avec l’outil et moins bien sans lui ; les examens et la formation des futurs experts s’en trouvent faussés. Chemins du socle : EDU-2, INT-3, CL-LIEN-04.

**Les décisions qui orientent ce chemin.** Décisions individuelles de millions d’élèves et d’étudiants, décisions sur les examens, et décisions des professions sur ce qu’un débutant doit encore savoir faire seul.

- Arbitrages : Pour un élève : faire faire, ou se faire expliquer. Pour l’institution : maintenir les devoirs à la maison et le contrôle continu, ou revenir aux épreuves surveillées. Pour une profession : confier les tâches d’apprentissage à l’IA, ou les préserver pour former.
- Qui les prend, avec quelle marge : Élèves et étudiants : usage massif, peu encadré ; 82 % des étudiants utilisateurs en 2025. Jurys et services des examens : traitent les fraudes au cas par cas. Ordres et écoles professionnelles : fixent les programmes ; les avocats ont inscrit l’IA parmi les enseignements indispensables. Employeurs : décident de ce qu’ils confient aux débutants.
- Contraintes : Détection de l’usage de l’IA peu fiable. Coût des épreuves surveillées. Pression économique à ne plus confier aux débutants ce que l’outil fait.
- Personnes affectées qui ne sont pas représentées : Étudiants soupçonnés à tort. Futurs débutants des professions, absents des décisions prises aujourd’hui. Usagers qui dépendront demain de professionnels moins entraînés.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-EDU-B1 — Les fraudes au baccalauréat augmentent fortement

**Événement.** Au moins 2 000 cas de fraude sont recensés au baccalauréat.
- Territoire : France · population : Candidats au baccalauréat
- Échéance : session 2028 · seuil : 2 000 cas
- Critère de constat : Bilan annuel du ministère.
- Statut : en hausse · chemins du socle : EDU-2, INT-3, CL-LIEN-04

**Situation de référence (données)** : 1 208 cas en 2025, soit 273 de plus qu’en 2024 [REF-EDU-FRAUDE-BAC-2025] ; l’IA représente 8,5 % des types de fraude ; les appareils connectés, 55 % [REF-EDU-FRAUDE-IA-PART-2025].

**Estimation Bascule** (2026-11-27) : **35 %**, fourchette de jugement 20 à 50 %, confiance moyenne.

- Point de départ : +29 % en un an ; à ce rythme, environ 2 600 cas en 2028. Mais les fraudes recensées dépendent surtout de l’effort de détection.
- Ce qui pousse vers le haut : Hausse récente. Outils toujours plus accessibles.
- Meilleurs arguments contraires : Le chiffre mesure la détection autant que la fraude. La part de l’IA reste faible dans les fraudes constatées. Les épreuves finales sont surveillées ; l’usage de l’IA touche surtout le travail à la maison, non compté ici.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si le contrôle continu est recentré sur des épreuves en classe | 25 % |  |
| Sinon | 40 % |  |

**Part attribuable à l’IA.** Faible dans les chiffres : 8,5 % des types de fraude.

**Qui.** Candidats ; jurys.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Cas attribuables à l’IA en 2025, si la part s’applique aux cas recensés | 103 cas | calcul Bascule | HYPOTHÈSE : la base du pourcentage n’est pas précisée par le ministère. |
| Cas en 2028 si la hausse de 2025 se répète | 2 610 cas | calcul Bascule | HYPOTHÈSE : +29 % par an pendant trois ans ; extrapolation. |

**Quand.** Mesure annuelle. **Comment.** Appareils connectés, IA.

**Conséquences.**
- Négative : Défiance envers les notes ; sanctions lourdes pour des élèves.

**Qui peut infléchir.** Service interacadémique des examens et concours et services des examens des rectorats ; Directrice générale de l'enseignement scolaire (Caroline Pascal) ; Élèves et familles.

**Révision.** Ferait monter : Plus de 1 500 cas en 2026. Ferait baisser : Stabilisation. À surveiller : Dossier annuel des examens.

**Ce qui manque.** Usage de l’IA dans le travail à la maison : non mesuré.

Preuves du socle : E543.

#### EVT-EDU-B2 — Les examens sont modifiés à cause de l’IA

**Événement.** Une décision nationale modifie les modalités du baccalauréat ou du contrôle continu en invoquant l’IA.
- Territoire : France · population : Lycéens
- Échéance : avant le 31 décembre 2029 · seuil : texte réglementaire publié · conditions : Motif explicite.
- Critère de constat : Bulletin officiel de l’éducation nationale.
- Statut : décisions locales seulement · chemins du socle : EDU-2, INT-3, CL-LIEN-04

**Situation de référence (données)** : taux de réussite au baccalauréat 2026 : 91,4 % [REF-EDU-BAC-2026] ; 82 % des étudiants du supérieur utilisent l’IA générative [REF-EDU-SUP-ETUD-IA-2025].

**Estimation Bascule** (2026-11-27) : **35 %**, fourchette de jugement 20 à 50 %, confiance faible.

- Point de départ : Aucune décision nationale à ce jour ; un organisme public d’enseignement à distance remplace déjà par un oral une note suspectée.
- Ce qui pousse vers le haut : Travaux à la maison devenus invérifiables. Mission parlementaire en cours.
- Meilleurs arguments contraires : Réformes du baccalauréat coûteuses politiquement. Coût des épreuves surveillées.

**Part attribuable à l’IA.** Par construction.

**Qui.** Lycéens et enseignants.

**Quand.** 2027-2029. **Comment.** Arrêté ou note de service.

**Conséquences.**
- Positive : Notes de nouveau fiables.
- Négative : Plus de stress d’épreuve ; moins de travail personnel évalué.

**Qui peut infléchir.** Ministre de l'éducation nationale (Édouard Geffray) ; Directrice générale de l'enseignement scolaire (Caroline Pascal) ; Mission d'information « comment l'IA transforme notre éducation et notre culture » (Roger Chudeau) ; Président de la commission de la culture, de l'éducation, de la communication et du sport du Sénat (Pierre-Antoine Levi) ; SNES-FSU.

**Révision.** Ferait monter : Proposition dans le rapport de la mission parlementaire. Ferait baisser : Statu quo annoncé. À surveiller : Bulletin officiel. Rapports parlementaires.

Preuves du socle : —.

#### EVT-EDU-B3 — Une profession protège les tâches qui forment ses débutants

**Événement.** Une profession réglementée ou une branche adopte une règle obligeant à maintenir, pour les débutants, des tâches réalisées sans IA.
- Territoire : France · population : Débutants des professions qualifiées
- Échéance : avant le 31 décembre 2029 · seuil : une règle adoptée · conditions : Règle écrite d’un ordre, d’une école professionnelle ou d’un accord de branche.
- Critère de constat : Décision publiée.
- Statut : non observé · chemins du socle : EDU-2, INT-3, CL-LIEN-04

**Situation de référence (données)** : les avocats ont inscrit l’IA parmi les enseignements indispensables de leur formation, à compter de 2028 : la règle porte sur l’usage, non sur la préservation de tâches sans IA [REF-V-EDU-CNB].

**Estimation Bascule** (2026-11-27) : **20 %**, fourchette de jugement 10 à 35 %, confiance faible.

- Point de départ : Les précédents existent hors de l’IA : requalification obligatoire dans le nucléaire, recommandations de pilotage manuel dans l’aviation.
- Ce qui pousse vers le haut : Perte de compétence mesurée : en Pologne, la détection d’adénomes sans l’outil est passée de 28,4 % à 22,4 % après quelques mois d’usage. Des développeurs apprenant avec un assistant font 15 % de moins à un test de compréhension.
- Meilleurs arguments contraires : Aucune profession française ne l’a fait. Intérêt économique immédiat à confier ces tâches à l’outil. Les décisions observées portent sur l’apprentissage de l’IA, pas sur le maintien du travail sans IA.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si un incident public est imputé à une perte de compétence | 45 % |  |
| Sinon | 15 % |  |

**Part attribuable à l’IA.** Sans objet.

**Qui.** Débutants ; futurs usagers.

**Quand.** 2027-2029. **Comment.** Référentiel de formation, règle déontologique.

**Conséquences.**
- Positive : Capacité de contrôle préservée.
- Négative : Coût de formation.

**Qui peut infléchir.** Conseil national des barreaux et écoles d'avocats (Julie Couturier) ; Conférence des doyens de médecine et formation des futurs médecins ; Directeur général de France compétences (Stéphane Lardy) ; Conférence des grandes écoles, Cdefi, CTI, Hcéres, Udice.

**Révision.** Ferait monter : Recommandation d’une académie ou d’un ordre. Ferait baisser : Programmes de formation réduits. À surveiller : Décisions des ordres professionnels.

**Ce qui manque.** Pratiques réelles des employeurs envers leurs débutants.

Preuves du socle : E39, E44, E1630, E1633.

### C. Éducation polarisée et dépendante de ses fournisseurs

Les élèves les mieux accompagnés tirent parti des outils, les autres moins ; l’école dépend d’outils privés dont elle ne maîtrise ni le prix ni la durée. Chemins du socle : EDU-3, INT-4.

**Les décisions qui orientent ce chemin.** Décisions d’achat public éparpillées entre État et collectivités, décisions commerciales des fournisseurs, et choix des familles.

- Arbitrages : Construire un outil public, acheter une licence, ou s’en remettre aux offres gratuites. Pour un fournisseur : offrir un an d’accès aux étudiants, puis facturer. Pour une famille : payer un abonnement ou un soutien scolaire.
- Qui les prend, avec quelle marge : État : un marché de 2,8 millions d’euros pour un outil de seconde ; un assistant pour enseignants annoncé avec 20 millions d’euros, encore en développement. Fournisseurs d’assistants : décident seuls de la gratuité et de sa fin. Collectivités : achats non coordonnés. Autorité de protection des données : recommandations, analyse d’impact « en principe » nécessaire.
- Contraintes : Budgets. Un éditeur détient 61 % du marché des logiciels de vie scolaire. Report à décembre 2027 des obligations européennes pour les systèmes à haut risque en éducation.
- Personnes affectées qui ne sont pas représentées : Élèves en difficulté ou sans équipement. Élèves dont les données alimentent des outils privés. Enseignants privés de leur outil quand un marché s’arrête.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-EDU-C1 — L’écart de réussite selon l’origine sociale se creuse

**Événement.** L’écart de réussite au baccalauréat entre enfants de cadres et enfants d’ouvriers atteint 11 points ou plus.
- Territoire : France · population : Candidats au baccalauréat
- Échéance : session 2029 · seuil : 11 points
- Critère de constat : Direction de l’évaluation du ministère, résultats par origine sociale.
- Statut : non observé · chemins du socle : EDU-3, INT-4

**Situation de référence (données)** : 97,1 % pour les enfants de cadres [REF-EDU-BAC-ORIG-CADR] ; 87,5 % pour les enfants d’ouvriers, soit 9,6 points d’écart [REF-EDU-BAC-ORIG-OUV].

**Estimation Bascule** (2026-11-27) : **15 %**, fourchette de jugement 5 à 25 %, confiance moyenne.

- Point de départ : Cet écart évolue lentement ; le baccalauréat discrimine peu avec plus de 91 % de réussite.
- Ce qui pousse vers le haut : Usage de l’IA trois fois plus fréquent chez les plus diplômés. Au Nigeria comme en laboratoire, l’outil profite davantage à ceux qui réussissent déjà.
- Meilleurs arguments contraires : Le taux de réussite laisse peu de marge. Les effets sur les inégalités sont jugés indéterminés par la commission compétente. Les tuteurs d’IA aident aussi les tuteurs humains les moins expérimentés.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-EDU-SENAT-INEGALITES] rapporteurs, France, 2024-10-30 → non précisée : Aggravation des inégalités en éducation si l'usage efficace des outils reste l'apanage des élèves les mieux lotis et formés — **** . Type : scénario.

**Part attribuable à l’IA.** Non mesurable par cette statistique.

**Qui.** Élèves de milieux populaires.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Écart en 2025 | 9,60 points | calcul Bascule | — |

**Quand.** Mesure annuelle. **Comment.** Usage inégalement accompagné.

**Conséquences.**
- Négative : Inégalités scolaires accrues.

**Qui peut infléchir.** Ministre de l'éducation nationale (Édouard Geffray) ; Direction de l'évaluation, de la prospective et de la performance ; Présidents de région et Régions de France ; Défenseur des droits (François-Noël Buffet).

**Révision.** Ferait monter : Écart de plus de 10 points en 2026 ou 2027. Ferait baisser : Réduction de l’écart. À surveiller : Statistiques annuelles du baccalauréat.

**Ce qui manque.** Mesures fines des acquis par origine sociale depuis 2023.

Preuves du socle : E1665, E1616.

#### EVT-EDU-C2 — L’État équipe ses enseignants d’un assistant public

**Événement.** Au moins 100 000 enseignants disposent d’un assistant d’IA fourni par l’État.
- Territoire : France · population : Enseignants
- Échéance : avant le 31 décembre 2028 · seuil : 100 000 comptes ouverts · conditions : Chiffre publié.
- Critère de constat : Données ouvertes ou bilan du ministère.
- Statut : en développement · chemins du socle : EDU-3, INT-4

**Situation de référence (données)** : 1 561 personnels recensés dans le déploiement en académie, dont 552 enseignants [REF-EDU-ASSIST-DINUM-ACAD-2026] ; 20 millions d’euros annoncés ; outil « en cours de développement » en juin 2026 [REF-V-EDU-ASSIST-20M].

**Estimation Bascule** (2026-11-27) : **30 %**, fourchette de jugement 15 à 45 %, confiance faible.

- Point de départ : Déploiement annoncé « progressivement » en 2026-2027 ; un précédent programme s’est arrêté en privant des enseignants de leur accès.
- Ce qui pousse vers le haut : Financement annoncé. Attente forte d’outils publics relevée par l’inspection.
- Meilleurs arguments contraires : Attributaire du marché non connu. Précédent d’interruption. Assistants généralistes déjà utilisés gratuitement.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-EDU-ASSIST-ENS-2026-27] Ministère (annonce relayée), France, 2026-06-19 → année scolaire 2026-2027 : Version spécialisée de l'assistant IA de l'État destinée aux enseignants progressivement déployée — **** . Type : intention déclarée.
- [PUB-EDU-OCDE-SOUV] OCDE, décrivant la politique française, France, 2026-01 → non précisée : La France développe une « IA souveraine » pour l'éducation (préparation de cours) et un agent conversationnel RH pour ses enseignants — **1.3** million d’enseignants (population visée). Type : intention déclarée.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Enseignants.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Comptes à ouvrir rapportés au déploiement actuel | 64,1 fois | calcul Bascule | Le jeu de données ne précise pas ce qui est compté. |

**Quand.** 2027-2028. **Comment.** Déploiement académie par académie.

**Conséquences.**
- Positive : Outil maîtrisé, données protégées.
- Négative : Dépense perdue si l’outil est abandonné.

**Qui peut infléchir.** Direction du numérique pour l'éducation ; Ministre de l'éducation nationale (Édouard Geffray) ; Titulaires de marchés et éditeurs : EvidenceB, Docaposte / Index Éducation ; Présidente de la CNIL (Marie-Laure Denis).

**Révision.** Ferait monter : Ouverture à une académie entière en 2027. Ferait baisser : Report. À surveiller : Données ouvertes du ministère.

**Ce qui manque.** Fournisseur et coût.

Preuves du socle : E549, E1673.

## 6. Conséquences par groupe

Aucune note globale : un même chemin améliore la situation d’un groupe et dégrade celle d’un autre.

| Groupe | Si le tutorat renforce l’autonomie (A) | Si la dépendance domine (B) | Si la polarisation domine (C) |
|---|---|---|---|
| Élèves bien accompagnés | Progrès | Bonnes notes, acquis fragiles | Avantage accru |
| Élèves en difficulté | Aide individualisée, si l’enseignant encadre | Acquis en baisse sans l’outil | Écart creusé |
| Enseignants | Temps gagné, rôle renforcé | Évaluation devenue incertaine | Outils subis, changeants |
| Débutants des professions | Mieux formés | Moins entraînés, moins capables de contrôler l’outil | Accès au métier plus étroit |
| Familles | Moins de recours au soutien payant | Peu de visibilité sur le travail réel | Dépenses d’abonnements |
| Finances publiques | Dépense utile si elle est évaluée | Coût des épreuves surveillées | Achats dispersés, dépendance |

## 7. Acteurs : qui peut infléchir quoi

Titulaires vérifiés le 27/11/2026 sur une source officielle ou institutionnelle. La capacité d’agir n’est ni un soutien à un chemin, ni une responsabilité juridique. Détail, sources et actes dans `donnees/acteurs.csv`.

| Rôle | Titulaire | Levier réel et contraintes | Acte ou décision documenté | Chemins |
|---|---|---|---|---|
| Ministre de l'éducation nationale | Édouard Geffray | Cadre, programmes, examens, achats nationaux. | Cadre d’usage du 14 juin 2025 : usage par les élèves autorisé à partir de la quatrième, en classe et encadré ; devoirs faits par IA sans autorisation assimilés à une fraude. | A, B, C |
| Directrice générale de l'enseignement scolaire | Caroline Pascal | Met en œuvre les programmes et la formation. | Près d’un millier de formateurs académiques annoncés (déclaratif). | A, B |
| Enseignants | non vérifié | Liberté pédagogique : des centaines de milliers de décisions individuelles. | Environ 10 % touchés par une formation selon l’inspection générale. | A, B |
| Élèves et familles | non vérifié | Décident de leur propre usage, hors de la classe. | 82 % des étudiants utilisateurs ; trois quarts chaque semaine selon une enquête commandée par une école d’informatique. | B, C |
| Réseau Canopé | non vérifié | Formation continue des enseignants. | 2 000 sessions et 32 500 personnels annoncés ; 119 postes en moins au projet de budget 2027. | A |
| Pix, groupement d'intérêt public | non vérifié | Évaluation et formation des élèves aux compétences numériques. | Parcours sur l’IA ouvert le 12 mars 2026 ; cible de 1,5 million d’élèves par an, réalisation non publiée. | A |
| Mission d'information « comment l'IA transforme notre éducation et notre culture » | Roger Chudeau | Rapport et propositions. | Constate que les crédits consacrés à l’IA en éducation ne sont pas identifiables ; recommande un « cartable IA » public. | A, C |
| Présidente de la CNIL | Marie-Laure Denis | Recommandations et contrôle sur les données des élèves. | Questions-réponses du 20 juin 2025 : l’enseignant agit sous la responsabilité de l’autorité académique ou du chef d’établissement. | C |
| Conseil national des barreaux et écoles d'avocats | Julie Couturier | Fixe la formation des élèves-avocats. | Décision du 10 novembre 2026 : IA parmi les enseignements indispensables, à compter de 2028. | B |
| Présidents d'université et conseils | non vérifié | Chartes et règles d’examen par établissement. | Chartes adoptées dans deux universités en 2025 et 2026. | B |
| Fournisseurs d'assistants généralistes : offres étudiantes | non vérifié | Décident de la gratuité de leurs offres. | Un an d’accès gratuit pour les étudiants majeurs, puis 4,99 euros par mois sauf résiliation. | C |
| Titulaires de marchés et éditeurs : EvidenceB, Docaposte / Index Éducation | non vérifié | Titulaires de marchés publics d’outils éducatifs. | Outil de seconde : 2,8 millions d’euros sur trois ans, proposé à toutes les secondes depuis septembre 2025. | A, C |
| SNES-FSU | non vérifié | Représente les enseignants du second degré. | Souligne que le cadre d’usage n’a pas de portée réglementaire. | A |

Non vérifiés sur source officielle, donc non nommés : direction du numérique pour l’éducation, direction de l’évaluation, opérateurs publics de formation et d’évaluation, service des examens, syndicats et fédérations de parents.

## 8. Les choix qui déplacent le plus les probabilités

| Choix | Événement | Sans ce choix | Avec ce choix | Qui décide |
|---|---|---|---|---|
| Formation à l’IA obligatoire sur le temps de service et financée | EVT-EDU-A1 La moitié des enseignants est formée à l’IA | 15 % | 45 % | Ministre, Parlement |
| Essais contrôlés financés avant toute généralisation | EVT-EDU-A2 Un tuteur d’IA fait ses preuves en France | 25 % | 55 % | Ministère |
| Contrôle continu recentré sur des épreuves en classe | EVT-EDU-B1 Les fraudes au baccalauréat augmentent fortement | 40 % | 25 % | Ministère |
| Incident public imputé à une perte de compétence | EVT-EDU-B3 Une profession protège les tâches qui forment ses débutants | 15 % | 45 % | Personne : l’événement précède la décision |

Ces écarts sont des estimations Bascule de confiance faible. Le chemin favorable suppose des décisions coûteuses et coordonnées : former, évaluer, encadrer. Le chemin de la dépendance n’en suppose aucune : il suffit que chacun utilise l’outil disponible. Les élèves, mineurs, et les futurs débutants ne participent à aucune de ces décisions.

## 9. Ce que d’autres ont estimé

| Code | Qui | Événement de l’auteur | Territoire | Échéance | Valeur | Type |
|---|---|---|---|---|---|---|
| PUB-EDU-DEPP-PROJ-2035 | statisticiens de la Depp (Barhoumi, Miconnet, Serre) | Variation des effectifs d'élèves du 1er et du 2d degré (public et privé sous contrat) entre 2025 et 2035 | France | rentrée 2035 | -1676800 élèves (-14,2 %) | projection de modèle |
| PUB-EDU-UE-PISA-2030 | Conseil de l’UE (objectif politique) | Part des élèves de 15 ans en maîtrise insuffisante en culture mathématique (PISA) inférieure à 15 % | UE (France concernée) | 2030 | 15 % (plafond visé) | intention déclarée |
| PUB-EDU-SECONDE-IA-2027 | Gouvernement | Les élèves de seconde bénéficient d'une heure d'enseignement dédiée à l'IA par semaine à partir de la rentrée 2027 | France | rentrée 2027 | 1 heure par semaine | déclaration d'un dirigeant |
| PUB-EDU-PIXIA-4E-2DE | Ministère | Parcours PixIA dédié à l'IA obligatoire pour les élèves de quatrième et de seconde (depuis janvier 2026) | France | année scolaire 2025-2026 | 100 % des élèves de 4e et de  | intention déclarée |
| PUB-EDU-ASSIST-ENS-2026-27 | Ministère (annonce relayée) | Version spécialisée de l'assistant IA de l'État destinée aux enseignants progressivement déployée | France | année scolaire 2026-2027 |   | intention déclarée |
| PUB-EDU-ETUD-AUTONOMIE | étudiants interrogés (1 000, quotas, 2-18 janvier 2026) | Avec le développement de l'IA, les étudiants deviendront moins autonomes | France | non précisée | 53 % répondant « moins » (27 | prévision ponctuelle |
| PUB-EDU-ETUD-METIER | étudiants interrogés | Le développement des outils d'IA générative peut menacer l'existence de leur futur métier | France | non précisée | 59 % de « oui » | prévision ponctuelle |
| PUB-EDU-SENAT-INEGALITES | rapporteurs | Aggravation des inégalités en éducation si l'usage efficace des outils reste l'apanage des élèves les mieux lotis et formés | France | non précisée |   | scénario |

Aucune probabilité publiée ne porte sur les effets de l’IA sur les apprentissages ; ce sont des projections démographiques, des cibles publiques et des opinions d’étudiants.

## 10. Limites

- **Estimations non calibrées, d’un seul estimateur**, qui est un modèle d’IA développé par une entreprise du secteur. Aucun expert, acteur ni lecteur ne les a relues. Le registre `donnees/estimations_registre.csv` permettra de les confronter aux résultats.
- **Performance avec l’outil, acquis sans l’outil, résultats aux examens** : trois grandeurs distinctes ; les essais ne mesurent pas toujours la deuxième.
- **Essais étrangers** : Turquie, Nigeria, États-Unis, Allemagne ; aucun essai français avec groupe de comparaison.
- **Sources bloquées** : site du ministère (cadre d’usage lu dans des copies et dans la presse), résultats détaillés de l’enquête internationale sur les enseignants.
- **Source intéressée** signalée : enquête sur les étudiants commandée par une école d’informatique ; l’étude sur les développeurs apprenant avec un assistant vient du laboratoire de l’estimateur.
- **Non publiés** : enseignants formés, élèves ayant suivi le parcours sur l’IA, utilisateurs de l’outil de seconde.
- Contrôles de la session principale : essais turc, nigérian et allemand, bilan des fraudes, cadre d’usage, rapport de l’inspection générale, communiqué de l’opérateur, rapport parlementaire et décision des avocats relus dans les pièces.
- **Simulations** : les calculs marqués « hypothèse » donnent des ordres de grandeur conditionnels. Aucun n’est une prévision.
