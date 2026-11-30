# Impacts de l’IA sur les soins, l’accès aux soins et le partage des gains — dossier chiffré

Bascule IA, V11, 27/11/2026. Territoire : France. Horizon : fin 2028. Rien n’est intégré au dépôt ni publié ; personne n’a été contacté.

**Statut des chiffres.** Trois sortes de nombres, toujours étiquetés : des **données observées** (statistique publique, avec sa source), des **probabilités publiées** par d’autres (avec leur auteur et leur événement), et des **estimations Bascule** : jugements de l’observatoire, datés, argumentés, révisables. Une estimation Bascule n’est ni un fait, ni une probabilité publiée ; sa fourchette est une fourchette de jugement, pas un intervalle statistique ; elle n’est pas calibrée et vient d’un seul estimateur (`02-METHODE-D-ESTIMATION.md`). Un calcul d’impact qui dépend d’un paramètre hypothétique est une simulation, pas une prévision.

## 1. En bref

- **Les preuves les plus solides concernent le dépistage du cancer du sein** : un essai suédois et une étude allemande sur 463 000 femmes montrent plus de cancers détectés ou une charge de lecture réduite, sans dégradation mesurée. Estimation Bascule : 40 % (25 à 55 %) qu’un plan français soit adopté d’ici fin 2027.
- **Entre les mains du public, les assistants font moins bien que seuls** : dans un essai publié en 2026, le modèle seul identifie l’affection dans 95 % des cas ; les participants qui l’utilisent, dans moins de 35 %, sans faire mieux que le groupe témoin.
- **L’autorité de santé n’évalue pas la plupart de ces outils** : les logiciels d’aide au diagnostic non remboursés lui échappent ; 55 % (35 à 70 %) qu’elle publie une méthode d’ici fin 2027.
- **L’accès aux soins reste très inégal, IA ou non** : quatre fois plus de consultations de généraliste accessibles pour les mieux dotés que pour les moins dotés ; 40 % (25 à 55 %) que l’écart se creuse encore.
- **Qui garde les gains est une décision tarifaire** : en biologie, les baisses de prix en ont rendu une partie à l’assurance maladie ; en radiologie, la rentabilité est passée de 10 % à 13 %. 25 % (10 à 40 %) qu’une décision partage les gains de l’IA d’ici fin 2028.
- **La perte de compétence est mesurée** : après quelques mois d’aide à la détection, des médecins détectent moins bien sans elle.
- **Les projections officielles de médecins et de dépenses n’intègrent pas l’IA** ; 60 % (40 à 75 %) que le déficit de l’assurance maladie dépasse encore 10 milliards d’euros en 2027.
- **Qui décide** : chaque établissement achète ses outils, chaque patient interroge son assistant, quelques éditeurs décident de leurs offres santé ; l’État n’a fixé ni plan pour le dépistage, ni règle pour les assistants grand public. Les patients des territoires mal dotés sont les plus exposés aux conseils non validés.

## 2. L’arbre

```
IMPACTS DE L’IA SUR LES SOINS, L’ACCÈS AUX SOINS ET LE PARTAGE DES GAINS (France, horizon fin 2028)
├─ A. De meilleurs soins accessibles
│   ├─ EVT-SAN-A1  40 % (25–55)  Un plan pour l’IA dans le dépistage du cancer du sein est adopté
│   ├─ EVT-SAN-A2  55 % (35–70)  L’autorité de santé se dote d’une méthode pour les logiciels d’aide au diagnostic
│   ├─ EVT-SAN-A3  45 % (25–60)  Les assistants de rédaction font gagner du temps médical à l’hôpital
├─ B. Une médecine à plusieurs vitesses
│   ├─ EVT-SAN-B1  40 % (25–55)  L’écart d’accès au médecin généraliste se creuse encore
│   ├─ EVT-SAN-B2  25 % (10–40)  Les tarifs sont révisés pour partager les gains de l’IA en imagerie
├─ C. Promesses précoces, délégation excessive
│   ├─ EVT-SAN-C1  20 % (10–35)  Un assistant généraliste se connecte aux dossiers médicaux des Français
│   ├─ EVT-SAN-C2  30 % (15–45)  Les erreurs liées à l’IA deviennent visibles dans les déclarations
├─ D. Santé, démographie et solidarité
│   ├─ EVT-SAN-D1  60 % (40–75)  Le déficit de l’assurance maladie reste au-dessus de 10 milliards
```

Chaque événement se lit de gauche à droite : définition → probabilité → conséquences (qui, combien, quand, comment) → acteurs. Données : `donnees/arbre_sante.json` ; aperçu : `arbre_apercu.html`.

## 3. Tableau comparatif

| Événement | Échéance | Estimation Bascule | Confiance | Ampleur si l’événement se produit | Part attribuable à l’IA |
|---|---|---|---|---|---|
| **EVT-SAN-A1** Un plan pour l’IA dans le dépistage du cancer du sein est adopté | avant le 31 décembre 2027 | 40 % (25 à 55 %) | moyenne | 1 pour 1 000 | Par construction |
| **EVT-SAN-A2** L’autorité de santé se dote d’une méthode pour les logiciels d’aide au diagnostic | avant le 31 décembre 2027 | 55 % (35 à 70 %) | moyenne | non chiffrée | Par construction |
| **EVT-SAN-A3** Les assistants de rédaction font gagner du temps médical à l’hôpital | avant le 31 décembre 2028 | 45 % (25 à 60 %) | faible | non chiffrée | Par construction |
| **EVT-SAN-B1** L’écart d’accès au médecin généraliste se creuse encore | données 2026, publiées avant fin 2028 | 40 % (25 à 55 %) | faible | 6 910 000 personnes | Aucune établie : l’IA ne corrige ni n’aggrave cet écart à ce jour |
| **EVT-SAN-B2** Les tarifs sont révisés pour partager les gains de l’IA en imagerie | avant le 31 décembre 2028 | 25 % (10 à 40 %) | faible | 24,1 % | Par construction |
| **EVT-SAN-C1** Un assistant généraliste se connecte aux dossiers médicaux des Français | avant le 31 décembre 2027 | 20 % (10 à 35 %) | faible | non chiffrée | Par construction |
| **EVT-SAN-C2** Les erreurs liées à l’IA deviennent visibles dans les déclarations | bilan publié avant le 31 décembre 2028 | 30 % (15 à 45 %) | faible | non chiffrée | Par construction |
| **EVT-SAN-D1** Le déficit de l’assurance maladie reste au-dessus de 10 milliards | année 2027 | 60 % (40 à 75 %) | moyenne | 9,65 % | Aucune : l’IA ne figure dans aucune projection officielle de dépenses |

## 4. Ce qui est observé, ce qui ne l’est pas

| Déjà observé (données) | Pas observé à ce jour |
|---|---|
| Bénéfice mesuré en dépistage du cancer du sein à l’étranger | Évaluation française |
| Offre santé d’un assistant généraliste lancée en 2026 | Usage représentatif en France et ses effets |
| Rentabilité de la radiologie en hausse | Part des gains due à l’IA |
| Écart d’accès au généraliste croissant | Renoncement aux soins récent |
| Perte de compétence mesurée en coloscopie | Erreurs liées à l’IA en France |
| Assistant de rédaction : −9,5 % de temps pour un outil, rien pour un autre | Part des médecins français équipés |

## 5. Les chemins, leurs décisions et leurs événements

### A. De meilleurs soins accessibles

Des outils validés améliorent le dépistage et libèrent du temps médical, et ces gains servent l’accès aux soins. Chemins du socle : SAN-1.

**Les décisions qui orientent ce chemin.** Décisions de l’autorité de santé (évaluer), de l’assurance maladie (financer), du ministère (organiser le dépistage), et de chaque établissement et médecin (s’équiper).

- Arbitrages : Remplacer la seconde lecture des mammographies par un tri automatique, ou l’y ajouter. Financer l’outil, ou laisser le professionnel le payer sur ses honoraires. Évaluer avant de diffuser, ou constater après.
- Qui les prend, avec quelle marge : Ministère de la santé : travaux annoncés sur l’IA dans le dépistage du cancer du sein. Autorité de santé : les logiciels d’aide au diagnostic non remboursés échappent à son évaluation ; difficulté reconnue devant les outils « apprenants ». Cour des comptes : recommande un plan de déploiement d’ici 2027. Établissements et cabinets : décisions d’achat, une par une.
- Contraintes : Participation au dépistage organisé : 48 %. Déficit de la branche maladie : 15,9 milliards d’euros en 2025. Preuves venues de Suède et d’Allemagne, non de France.
- Personnes affectées qui ne sont pas représentées : Femmes qui ne participent pas au dépistage. Patients dont les données servent à entraîner les outils. Internes, dont la formation change.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-SAN-A1 — Un plan pour l’IA dans le dépistage du cancer du sein est adopté

**Événement.** Les pouvoirs publics adoptent un plan de déploiement de l’IA dans le dépistage organisé du cancer du sein.
- Territoire : France · population : Femmes de 50 à 74 ans invitées au dépistage
- Échéance : avant le 31 décembre 2027 · seuil : plan ou texte publié fixant les modalités
- Critère de constat : Arrêté, instruction ou publication du ministère ou de l’institut du cancer.
- Statut : recommandé, travaux annoncés · chemins du socle : SAN-1

**Situation de référence (données)** : participation au dépistage organisé : 48,2 % [REF-SAN-DOCS-PART] ; 9 347 radiologues en activité [REF-SAN-RADIO-2026].

**Estimation Bascule** (2026-11-27) : **40 %**, fourchette de jugement 25 à 55 %, confiance moyenne.

- Point de départ : Recommandation de la Cour des comptes de janvier 2026, à échéance 2027 ; travaux annoncés par le ministère en octobre 2026 selon la presse spécialisée.
- Ce qui pousse vers le haut : Essai suédois : pas plus de cancers manqués entre deux dépistages, charge de lecture réduite. Étude allemande sur 463 000 femmes : 17,6 % de cancers détectés en plus, sans hausse des rappels. Feuille de route prévoyant des recommandations en 2027.
- Meilleurs arguments contraires : Étude allemande observationnelle ; aucune évaluation française. Cahier des charges du dépistage long à modifier. Calendrier politique de 2027.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-SAN-CC-PLAN-IA] juridiction financière, France, 2026-01 → 2027 : Adoption d’un plan de déploiement de l’IA dans le dépistage organisé du cancer du sein — **** . Type : intention déclarée.
- [PUB-SAN-STRAT-DEPIST] gouvernement, France, 2025-11 → 2027 : Publication de recommandations sur les parcours de dépistage assistés par IA — **** . Type : intention déclarée.
- [PUB-SAN-CC-2TIERS] opérateur de dépistage, Île-de-France / France, 2026-01 → non datée : Part des mammographies pouvant être écartées de la seconde lecture grâce au tri par IA — **jusqu’à deux-tiers** des mammographies. Type : prévision ponctuelle.

**Part attribuable à l’IA.** Par construction.

**Qui.** Environ dix millions de femmes invitées ; radiologues lecteurs.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Cancers détectés en plus pour 1 000 femmes dépistées dans l’étude allemande | 1 pour 1 000 | calcul Bascule | Étude observationnelle ; transposition en France non établie. |

**Quand.** 2027-2028. **Comment.** Tri des clichés, aide à la lecture.

**Conséquences.**
- Positive : Cancers détectés plus tôt, lecteurs soulagés.
- Négative : Biais d’automatisation : des lecteurs suivent une suggestion erronée.

**Qui peut infléchir.** Ministre de la santé, des familles, de l'autonomie et des personnes handicapées (Stéphanie Rist) ; Direction générale de la santé ; Institut national du cancer ; Président du collège de la Haute Autorité de santé (Lionel Collet) ; Cour des comptes (Amélie de Montchalin) ; Sociétés et groupes de radiologie libérale.

**Révision.** Ferait monter : Saisine de l’autorité de santé. Ferait baisser : Report des travaux. À surveiller : Publications du ministère et de l’institut du cancer.

**Ce qui manque.** Usage actuel de l’IA dans les centres, hors dépistage organisé.

Preuves du socle : E32, E1632.

#### EVT-SAN-A2 — L’autorité de santé se dote d’une méthode pour les logiciels d’aide au diagnostic

**Événement.** L’autorité de santé publie des recommandations ou une méthode d’évaluation des dispositifs numériques à usage professionnel intégrant de l’IA.
- Territoire : France · population : Professionnels et patients
- Échéance : avant le 31 décembre 2027 · seuil : document publié
- Critère de constat : Site et rapport d’activité de l’autorité.
- Statut : annoncé · chemins du socle : SAN-1

**Situation de référence (données)** : 5 demandes de prise en charge anticipée de dispositifs numériques en 2024 [REF-SAN-PECAN-2024] ; États-Unis : 335 dispositifs à IA autorisés en 2025, selon le comptage du lot [REF-SAN-FDA-2025].

**Estimation Bascule** (2026-11-27) : **55 %**, fourchette de jugement 35 à 70 %, confiance moyenne.

- Point de départ : Annoncées en octobre 2025 ; un député relève en mai 2026 que ces logiciels « échappent » à l’évaluation faute d’être remboursables.
- Ce qui pousse vers le haut : Annonce publique. Nouveau cycle de certification des établissements incluant l’IA.
- Meilleurs arguments contraires : Difficulté technique reconnue devant les outils « apprenants ». Pas de base légale pour évaluer ce qui n’est pas remboursé.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-SAN-STRAT-FINVAL] gouvernement, France, 2026-01 → mi-2027 : Mise en œuvre de nouveaux modèles de financement des outils d’aide à la décision médicale fondés sur les économies constatées pour l’assurance maladie — **** . Type : intention déclarée.

**Part attribuable à l’IA.** Par construction.

**Qui.** Médecins, patients.

**Quand.** 2027. **Comment.** Guide, grille d’évaluation.

**Conséquences.**
- Positive : Outils triés selon leurs preuves.
- Négative : Délai avant accès.

**Qui peut infléchir.** Président du collège de la Haute Autorité de santé (Lionel Collet) ; Directrice générale de l’Agence nationale de sécurité du médicament et des produits de santé (Catherine Paugam-Burtz) ; Direction générale de la recherche, de l’innovation et du numérique en santé ; Éditeurs de logiciels médicaux et d’IA clinique (Laurence Comte-Arassus) ; Président de la commission des affaires sociales de l'Assemblée nationale (Frédéric Valletoux).

**Révision.** Ferait monter : Mise en consultation d’un projet. Ferait baisser : Renvoi au cadre européen. À surveiller : Programme de travail de l’autorité.

**Ce qui manque.** Nombre de dispositifs d’IA marqués en Europe.

Preuves du socle : E1623, E6849.

#### EVT-SAN-A3 — Les assistants de rédaction font gagner du temps médical à l’hôpital

**Événement.** Un établissement public français publie une mesure du temps gagné par un assistant de rédaction de comptes rendus.
- Territoire : France · population : Médecins hospitaliers
- Échéance : avant le 31 décembre 2028 · seuil : une mesure publiée avec groupe de comparaison ou avant-après
- Critère de constat : Publication scientifique ou rapport d’établissement.
- Statut : décisions isolées · chemins du socle : SAN-1

**Situation de référence (données)** : 52 500 généralistes libéraux [REF-SAN-MG-LIB-2025] ; 9 304 contrats d’assistants médicaux humains signés [REF-SAN-ASSIST-MED-2025].

**Estimation Bascule** (2026-11-27) : **45 %**, fourchette de jugement 25 à 60 %, confiance faible.

- Point de départ : Un essai randomisé américain trouve 9,5 % de temps de rédaction en moins pour un outil, rien de significatif pour l’autre.
- Ce qui pousse vers le haut : Déploiements engagés dans des hôpitaux. Éditeur français parmi les outils testés.
- Meilleurs arguments contraires : Les établissements publient rarement leurs évaluations. Effets modestes et inégaux selon l’outil. Inexactitudes signalées occasionnellement.

**Part attribuable à l’IA.** Par construction.

**Qui.** Médecins ; patients par le temps libéré.

**Quand.** 2027-2028. **Comment.** Transcription de la consultation.

**Conséquences.**
- Positive : Temps médical.
- Négative : Erreurs dans les comptes rendus ; enregistrement des consultations.

**Qui peut infléchir.** Établissements de santé : directions et commissions médicales ; Fédérations hospitalières ; Éditeurs de logiciels médicaux et d’IA clinique (Laurence Comte-Arassus) ; Présidente de la CNIL (Marie-Laure Denis) ; Personnes affectées : soignants et internes.

**Révision.** Ferait monter : Protocole d’évaluation annoncé. Ferait baisser : Déploiement sans mesure. À surveiller : Publications hospitalières.

**Ce qui manque.** Part des médecins équipés.

Preuves du socle : E30, E1600.

### B. Une médecine à plusieurs vitesses

Les outils se diffusent là où il y a déjà des moyens ; les gains de productivité restent chez ceux qui s’équipent ; les territoires mal dotés le restent. Chemins du socle : SAN-2.

**Les décisions qui orientent ce chemin.** Décisions tarifaires négociées entre l’assurance maladie et les professions, décisions d’investissement de groupes privés, et décisions d’installation de chaque médecin.

- Arbitrages : Réviser les tarifs pour récupérer les gains de productivité, ou les laisser aux cabinets. Payer les outils selon les économies constatées, ou à l’acte. Réguler l’installation, ou inciter.
- Qui les prend, avec quelle marge : Assurance maladie : fixe les tarifs par convention ; a récupéré une partie des gains en biologie par des baisses de prix. Groupes de radiologie : rentabilité passée de 10 % à 13 % en cinq ans. Inspections générales : alertent sur des gains de l’IA captés faute de révision des tarifs. Médecins : 891 premières installations en zone prioritaire en 2025.
- Contraintes : Accès au généraliste quatre fois plus élevé pour les mieux dotés que pour les moins dotés. Négociations conventionnelles longues. Financiarisation des cabinets.
- Personnes affectées qui ne sont pas représentées : Patients des territoires mal dotés. Patients en affection de longue durée sans médecin traitant : 4,3 %. Patients sans complémentaire.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-SAN-B1 — L’écart d’accès au médecin généraliste se creuse encore

**Événement.** Le rapport entre l’accessibilité aux généralistes des 10 % les mieux dotés et celle des 10 % les moins dotés atteint 4,3 ou plus.
- Territoire : France · population : Population entière
- Échéance : données 2026, publiées avant fin 2028 · seuil : rapport de 4,3 · conditions : Même indicateur du service statistique.
- Critère de constat : Service statistique du ministère de la santé.
- Statut : se creuse depuis 2022 · chemins du socle : SAN-2

**Situation de référence (données)** : 5,65 consultations par habitant pour les mieux dotés en 2024 [REF-SAN-APL-MG-D10-2024] ; moyenne : 3,26 [REF-SAN-APL-MG-2024] ; 891 premières installations en zone prioritaire en 2025 [REF-SAN-INSTALL-ZIP-2025].

**Estimation Bascule** (2026-11-27) : **40 %**, fourchette de jugement 25 à 55 %, confiance faible.

- Point de départ : Le service statistique donne un rapport de 4,1 en 2024, en hausse depuis 2022.
- Ce qui pousse vers le haut : Tendance. Nombre de généralistes libéraux encore bas avant la remontée attendue après 2030.
- Meilleurs arguments contraires : Hausse nécessaire rapide. Mesures d’installation. Téléconsultations comptées dans l’indicateur.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-SAN-MED-2030] administration statistique, France, 2026-10-06 → 2030 : Nombre de médecins en activité (70 ans ou moins) en 2030 — **231660** médecins. Type : projection de modèle.
- [PUB-SAN-MED-2040] administration statistique, France, 2026-10-06 → 2040 : Nombre de médecins en activité (70 ans ou moins) en 2040 — **292143** médecins. Type : projection de modèle.

**Part attribuable à l’IA.** Aucune établie : l’IA ne corrige ni n’aggrave cet écart à ce jour.

**Qui.** Sept millions de personnes dans le dixième le moins doté.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Habitants du dixième le moins doté | 6 910 000 personnes | calcul Bascule | Un dixième de la population au 1er janvier 2026. |

**Quand.** Mesure annuelle. **Comment.** Départs en retraite, choix d’installation.

**Conséquences.**
- Négative : Renoncements, recours aux urgences, recours à des assistants non validés.

**Qui peut infléchir.** Ministre de la santé, des familles, de l'autonomie et des personnes handicapées (Stéphanie Rist) ; Directeur général de la Caisse nationale de l’assurance maladie (Thomas Fatôme) ; Agences régionales de santé ; Syndicats représentatifs des médecins libéraux, sociétés savantes ; Personnes affectées : patients des territoires sous-dotés.

**Révision.** Ferait monter : Rapport de 4,2 sur les données 2025. Ferait baisser : Stabilisation. À surveiller : Publications annuelles.

**Ce qui manque.** Renoncement aux soins récent.

Preuves du socle : E35, E1626.

#### EVT-SAN-B2 — Les tarifs sont révisés pour partager les gains de l’IA en imagerie

**Événement.** Une décision tarifaire ou un nouveau mode de financement tient explicitement compte des gains de productivité de l’IA en imagerie ou pour les outils d’aide à la décision.
- Territoire : France · population : Assurés et radiologues
- Échéance : avant le 31 décembre 2028 · seuil : décision publiée · conditions : Motif explicite.
- Critère de constat : Journal officiel, convention médicale, loi de financement.
- Statut : recommandé · chemins du socle : SAN-2

**Situation de référence (données)** : imagerie de ville : 5,8 milliards d’euros en 2025, contre 4,6 en 2021 [REF-SAN-IMAG-2025] ; biologie de ville : 4,9 milliards, stable depuis 2021 après des baisses de prix [REF-SAN-BIO-2025].

**Estimation Bascule** (2026-11-27) : **25 %**, fourchette de jugement 10 à 40 %, confiance faible.

- Point de départ : Les inspections générales recommandent de refondre la régulation du secteur ; la feuille de route de janvier 2026 évoque un financement selon les économies constatées, sans texte.
- Ce qui pousse vers le haut : Précédent de la biologie, où les baisses de prix ont récupéré une partie des gains. Déficit de l’assurance maladie.
- Meilleurs arguments contraires : Les gains de l’IA en radiologie ne sont pas encore chiffrés. Négociations conventionnelles conflictuelles. Intention sans texte adopté.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-SAN-STRAT-FINVAL] gouvernement, France, 2026-01 → mi-2027 : Mise en œuvre de nouveaux modèles de financement des outils d’aide à la décision médicale fondés sur les économies constatées pour l’assurance maladie — **** . Type : intention déclarée.
- [PUB-SAN-IGAS-RADIO] inspection, France, 2025-05 → non datée : Ampleur et échéance des gains de productivité de l’IA en radiologie — **** . Type : scénario.

**Part attribuable à l’IA.** Par construction.

**Qui.** Assurés sociaux ; cabinets de radiologie.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Hausse des dépenses d’imagerie de ville entre 2021 et 2025 | 24,1 % | calcul Bascule | Tous financeurs ; hausse non attribuée à l’IA. |
| Évolution des dépenses de biologie de ville sur la même période | -0,14 % | calcul Bascule | — |
| Un point de marge sur les dépenses d’imagerie de ville | 57,6 millions d’euros | calcul Bascule | HYPOTHÈSE illustrative : un point de dépenses, pour donner l’ordre de grandeur de l’enjeu. |

**Quand.** 2027-2028. **Comment.** Baisse de tarifs, forfaits, paiement au résultat.

**Conséquences.**
- Positive : Gains partagés avec les assurés.
- Négative : Moindre incitation à s’équiper.

**Qui peut infléchir.** Directeur général de la Caisse nationale de l’assurance maladie (Thomas Fatôme) ; Direction de la sécurité sociale ; Sociétés et groupes de radiologie libérale ; Syndicats représentatifs des médecins libéraux, sociétés savantes ; Président de la commission des affaires sociales de l'Assemblée nationale (Frédéric Valletoux).

**Révision.** Ferait monter : Mesure inscrite dans une loi de financement. Ferait baisser : Statu quo conventionnel. À surveiller : Lois de financement. Avenants conventionnels.

**Ce qui manque.** Part des cabinets équipés d’IA.

Preuves du socle : E1625, E35.

### C. Promesses précoces, délégation excessive

Le public interroge des assistants non validés ; des professionnels s’y fient trop ou perdent la main ; les erreurs ne sont ni mesurées ni déclarées. Chemins du socle : SAN-3.

**Les décisions qui orientent ce chemin.** Décisions commerciales d’éditeurs d’assistants, décisions individuelles de patients et de soignants ; absence, à ce jour, de décision publique sur les assistants généralistes en santé.

- Arbitrages : Pour un éditeur : ouvrir une offre santé, connectée ou non aux dossiers médicaux. Pour un patient sans médecin : attendre, ou suivre le conseil d’un assistant. Pour un soignant : relire chaque proposition, ou gagner du temps.
- Qui les prend, avec quelle marge : Éditeur d’assistant généraliste : offre santé lancée en janvier 2026, connexion aux dossiers réservée aux États-Unis. Plateforme de rendez-vous : laboratoire de recherche réutilisant les données des patients sauf opposition, juillet 2026. Agence du médicament : surveillance des dispositifs ; aucun acte propre à l’IA retrouvé. Ordre des médecins et académie : positions sur la responsabilité.
- Contraintes : Un assistant généraliste n’est pas un dispositif médical tant qu’il ne revendique pas d’usage médical. Événements indésirables « largement sous-déclarés ». Pénurie de temps médical.
- Personnes affectées qui ne sont pas représentées : Patients âgés ou peu à l’aise avec le numérique. Patients qui renoncent à consulter. Soignants tenus pour responsables d’un outil qu’ils n’ont pas choisi.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-SAN-C1 — Un assistant généraliste se connecte aux dossiers médicaux des Français

**Événement.** Un assistant d’IA grand public propose en France la connexion au dossier médical de l’utilisateur.
- Territoire : France · population : Utilisateurs d’assistants
- Échéance : avant le 31 décembre 2027 · seuil : fonction ouverte au public · conditions : Connexion à l’espace public de santé ou à des dossiers d’établissements.
- Critère de constat : Annonce de l’éditeur, autorité de protection des données.
- Statut : réservé aux États-Unis · chemins du socle : SAN-3

**Situation de référence (données)** : espace public de santé : 33,6 % des comptes activés [REF-SAN-MES-ACTIV] ; 397 autorisations de traitements de données de santé en 2024 [REF-SAN-CNIL-AUT-2024].

**Estimation Bascule** (2026-11-27) : **20 %**, fourchette de jugement 10 à 35 %, confiance faible.

- Point de départ : Offre santé lancée en janvier 2026, la connexion aux dossiers restant réservée aux États-Unis.
- Ce qui pousse vers le haut : Intérêt commercial. Usage déjà massif : un Français sur deux aurait le « réflexe », selon une enquête citée par la presse.
- Meilleurs arguments contraires : Règles européennes sur les données de santé et l’hébergement. Aucune interface ouverte à ces acteurs.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-SAN-OPENAI-EXT] entreprise, Monde (intégrations de dossiers médicaux : États-Unis), 2026-01-07 → quelques semaines après janvier 2026 : Ouverture de ChatGPT Santé à l’ensemble des utilisateurs web et iOS — **** . Type : intention déclarée. Note sur la source : oui : éditeur du produit.

**Part attribuable à l’IA.** Par construction.

**Qui.** Utilisateurs, surtout jeunes.

**Quand.** 2027. **Comment.** Accord avec une plateforme ou un établissement.

**Conséquences.**
- Positive : Réponses mieux informées.
- Négative : Données de santé chez des acteurs commerciaux ; conseils non validés.

**Qui peut infléchir.** Éditeurs d’assistants généralistes lançant des offres santé ; Doctolib ; Présidente de la CNIL (Marie-Laure Denis) ; Plateforme des données de santé (Gérard Raymond) ; Personnes affectées : patients dont les données sont réutilisées.

**Révision.** Ferait monter : Annonce d’un partenariat avec une plateforme française. Ferait baisser : Position restrictive de l’autorité des données. À surveiller : Annonces des éditeurs.

**Ce qui manque.** Usage représentatif en France.

Preuves du socle : E33, E1636.

#### EVT-SAN-C2 — Les erreurs liées à l’IA deviennent visibles dans les déclarations

**Événement.** Le bilan annuel des événements indésirables graves de l’autorité de santé identifie des événements liés à un outil d’IA.
- Territoire : France · population : Patients
- Échéance : bilan publié avant le 31 décembre 2028 · seuil : mention chiffrée ou rubrique dédiée
- Critère de constat : Bilan annuel de l’autorité de santé.
- Statut : aucune rubrique repérée · chemins du socle : SAN-3

**Situation de référence (données)** : 5 576 déclarations en 2025, « largement sous-déclarés » [REF-SAN-EIGS-2025].

**Estimation Bascule** (2026-11-27) : **30 %**, fourchette de jugement 15 à 45 %, confiance faible.

- Point de départ : Aucune rubrique repérée dans la synthèse 2025.
- Ce qui pousse vers le haut : Usage croissant. Certification des établissements incluant désormais l’IA.
- Meilleurs arguments contraires : Sous-déclaration générale. Attribution à l’outil difficile ; le professionnel reste responsable.

**Part attribuable à l’IA.** Par construction.

**Qui.** Patients.

**Quand.** 2027-2028. **Comment.** Déclarations des établissements.

**Conséquences.**
- Positive : Apprentissage collectif.

**Qui peut infléchir.** Président du collège de la Haute Autorité de santé (Lionel Collet) ; Directrice générale de l’Agence nationale de sécurité du médicament et des produits de santé (Catherine Paugam-Burtz) ; Établissements de santé : directions et commissions médicales ; Président du Conseil national de l’Ordre des médecins (Stéphane Oustric).

**Révision.** Ferait monter : Alerte de l’agence du médicament sur un logiciel. Ferait baisser : Bilan 2026 sans mention. À surveiller : Bilans annuels.

**Ce qui manque.** Erreurs réelles, non déclarées.

Preuves du socle : E1628, E1632, E33.

### D. Santé, démographie et solidarité

Les dépenses de santé augmentent avec le vieillissement ; l’IA ne figure dans aucune projection officielle ; le financement solidaire est sous tension. Chemins du socle : CL-LIEN-11.

**Les décisions qui orientent ce chemin.** Décisions annuelles du Parlement sur le budget de la sécurité sociale ; décisions de partage entre assurance maladie, complémentaires et ménages.

- Arbitrages : Contenir la dépense, ou financer les besoins. Reporter des dépenses sur les complémentaires et les ménages, ou non.
- Qui les prend, avec quelle marge : Parlement et Gouvernement : objectif de dépenses 2027 en hausse de 2 %, la plus faible depuis 2017 ; budget non adopté. Direction de la sécurité sociale. Complémentaires santé. Cour des comptes.
- Contraintes : Dépense de santé : 353 milliards d’euros. Vieillissement. Déficit public.
- Personnes affectées qui ne sont pas représentées : Malades chroniques. Ménages modestes. Générations futures.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-SAN-D1 — Le déficit de l’assurance maladie reste au-dessus de 10 milliards

**Événement.** Le déficit de la branche maladie dépasse 10 milliards d’euros.
- Territoire : France · population : Assurés sociaux
- Échéance : année 2027 · seuil : 10 milliards d’euros
- Critère de constat : Commission des comptes de la sécurité sociale.
- Statut : 12,5 milliards prévus en 2026 · chemins du socle : CL-LIEN-11

**Situation de référence (données)** : 15,9 milliards en 2025 [REF-SAN-DEF-MAL-2025] ; 12,5 milliards prévus en 2026 [REF-SAN-DEF-MAL-2026] ; 7,8 milliards visés par le projet de budget 2027 [REF-SAN-DEF-MAL-2027] ; objectif de dépenses 2027 : 278,7 milliards [REF-SAN-ONDAM-2027].

**Estimation Bascule** (2026-11-27) : **60 %**, fourchette de jugement 40 à 75 %, confiance moyenne.

- Point de départ : La cible suppose la plus faible hausse des dépenses depuis 2017 ; le budget n’est pas adopté.
- Ce qui pousse vers le haut : Objectifs de dépenses régulièrement dépassés. Mesures d’économie contestées au Parlement.
- Meilleurs arguments contraires : Cible officielle nettement sous le seuil. Recettes nouvelles possibles.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-SAN-DEF-2027] gouvernement, France, 2026-11-03 → 2027 : Déficit de la branche maladie en 2027 — **7,8** milliards d’euros. Type : prévision ponctuelle.
- [PUB-SAN-ONDAM-2027] gouvernement, France, 2026-10 → 2027 : ONDAM 2027 — **278,7** milliards d’euros. Type : intention déclarée.
- [PUB-SAN-CSBM-PIB-2035] administration économique, France, 2026-11-12 → 2035 : Part de la consommation de soins et de biens médicaux dans le PIB en 2035 — **9,7 %** du PIB. Type : projection de modèle.

**Part attribuable à l’IA.** Aucune : l’IA ne figure dans aucune projection officielle de dépenses.

**Qui.** Assurés, par les remboursements futurs.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Part des dépenses de santé payée directement par les ménages en 2025 | 9,65 % | calcul Bascule | — |
| Part financée par la sécurité sociale | 70,6 % | calcul Bascule | — |
| Écart entre le seuil et la cible officielle | 2,20 milliards d’euros | calcul Bascule | — |

**Quand.** 2027. **Comment.** Dépenses supérieures aux recettes.

**Conséquences.**
- Négative : Pression sur les remboursements et sur l’investissement.

**Qui peut infléchir.** Ministre de la santé, des familles, de l'autonomie et des personnes handicapées (Stéphanie Rist) ; Direction de la sécurité sociale ; Directeur général de la Caisse nationale de l’assurance maladie (Thomas Fatôme) ; Président de la commission des affaires sociales de l'Assemblée nationale (Frédéric Valletoux) ; Complémentaires santé ; Cour des comptes (Amélie de Montchalin).

**Révision.** Ferait monter : Budget adopté sans les économies. Ferait baisser : Budget adopté en l’état. À surveiller : Comptes de la sécurité sociale.

Preuves du socle : E34, E37, E1681.

## 6. Conséquences par groupe

Aucune note globale : un même chemin améliore la situation d’un groupe et dégrade celle d’un autre.

| Groupe | Si les soins s’améliorent pour tous (A) | Si la médecine se segmente (B) | Si la délégation est excessive (C) |
|---|---|---|---|
| Patients des territoires mal dotés | Dépistage et suivi rapprochés | Écart accru | Conseils d’assistants à la place du médecin |
| Femmes invitées au dépistage | Cancers détectés plus tôt | Qualité selon le centre | Suggestions erronées suivies |
| Patients âgés | Temps médical retrouvé | Parcours numériques obligés | Peu d’usage, peu de recours |
| Médecins | Moins de tâches administratives | Écarts de revenus entre spécialités | Responsabilité sans maîtrise de l’outil |
| Internes | Formation enrichie | Formation inégale | Compétences non acquises |
| Assurance maladie | Dépense mieux employée | Gains captés par les offreurs | Coût des erreurs |

## 7. Acteurs : qui peut infléchir quoi

Titulaires vérifiés le 27/11/2026 sur une source officielle ou institutionnelle. La capacité d’agir n’est ni un soutien à un chemin, ni une responsabilité juridique. Détail, sources et actes dans `donnees/acteurs.csv`.

| Rôle | Titulaire | Levier réel et contraintes | Acte ou décision documenté | Chemins |
|---|---|---|---|---|
| Ministre de la santé, des familles, de l'autonomie et des personnes handicapées | Stéphanie Rist | Organisation du dépistage, budget, cadre des professions. | Travaux annoncés le 1er octobre 2026 sur l’IA dans le dépistage du cancer du sein (presse spécialisée). | A, D |
| Président du collège de la Haute Autorité de santé | Lionel Collet | Évalue les dispositifs remboursables, certifie les établissements. | Audition du 13 mai 2026 : difficulté technique devant un dispositif « apprenant » ; 5 avis de prise en charge anticipée en 2025. | A, C |
| Directeur général de la Caisse nationale de l’assurance maladie | Thomas Fatôme | Négocie les tarifs, finance, lutte contre la fraude. | Annonce le 15 juillet 2026 de nouveaux outils d’IA contre la fraude ; les inspections n’ont relevé qu’une expérimentation locale. | B, D |
| Cour des comptes | Amélie de Montchalin | Recommandations. | Janvier 2026 : adopter d’ici 2027 un plan de déploiement de l’IA dans le dépistage organisé. | A |
| Directrice générale de l’Agence nationale de sécurité du médicament et des produits de santé | Catherine Paugam-Burtz | Surveillance du marché des dispositifs médicaux. | Aucun acte propre à l’IA retrouvé pour 2024-2026 (recherche incomplète). | C |
| Sociétés et groupes de radiologie libérale | non vérifié | Investissent et s’équipent. | Rentabilité passée de 10 % à 13 % entre 2018 et 2023 selon les inspections générales. | B |
| Établissements de santé : directions et commissions médicales | non vérifié | Achètent et déploient, établissement par établissement. | Un hôpital s’équipe d’un assistant de rédaction d’ici septembre 2026 (presse). | A, C |
| Éditeurs d’assistants généralistes lançant des offres santé | non vérifié | Décident de leurs offres santé. | Offre santé lancée le 7 janvier 2026 ; connexion aux dossiers réservée aux États-Unis. | C |
| Doctolib | non vérifié | Détient les données de rendez-vous de millions de patients. | Laboratoire de recherche en IA réutilisant les données sauf opposition, juillet 2026, contesté par une association. | C |
| Présidente de la CNIL | Marie-Laure Denis | Autorise et contrôle les traitements de données de santé. | 397 autorisations en 2024. | A, C |
| Président du Conseil national de l’Ordre des médecins | Stéphane Oustric | Déontologie, responsabilité. | Titulaire lu dans le bulletin de l’Ordre. | C |
| Président de la commission des affaires sociales de l'Assemblée nationale | Frédéric Valletoux | Vote le budget de la sécurité sociale, auditionne. | Audition de l’autorité de santé le 13 mai 2026. | A, B, D |
| Personnes affectées : patients des territoires sous-dotés | non vérifié | Aucun levier direct. | Patients des territoires mal dotés. | B, C |

Non vérifiés sur source officielle, donc non nommés : directions du ministère, agence du numérique en santé, institut du cancer, agences régionales, fédérations hospitalières, complémentaires, syndicats médicaux, comité d’éthique.

## 8. Les choix qui déplacent le plus les probabilités

| Choix | Événement | Sans ce choix | Avec ce choix | Qui décide |
|---|---|---|---|---|

Aucune probabilité conditionnelle n’est proposée : les pièces ne permettent pas d’estimer l’effet d’une décision française sur un résultat de santé. Les décisions qui comptent sont identifiées : un plan pour le dépistage, une méthode d’évaluation, une règle tarifaire de partage des gains, un cadre pour les assistants grand public. Aucune n’est prise à ce jour.

## 9. Ce que d’autres ont estimé

| Code | Qui | Événement de l’auteur | Territoire | Échéance | Valeur | Type |
|---|---|---|---|---|---|---|
| PUB-SAN-MED-2030 | administration statistique | Nombre de médecins en activité (70 ans ou moins) en 2030 | France | 2030 | 231660 médecins | projection de modèle |
| PUB-SAN-MED-2040 | administration statistique | Nombre de médecins en activité (70 ans ou moins) en 2040 | France | 2040 | 292143 médecins | projection de modèle |
| PUB-SAN-CSBM-PIB-2035 | administration économique | Part de la consommation de soins et de biens médicaux dans le PIB en 2035 | France | 2035 | 9,7 % du PIB | projection de modèle |
| PUB-SAN-DEF-2027 | gouvernement | Déficit de la branche maladie en 2027 | France | 2027 | 7,8 milliards d’euros | prévision ponctuelle |
| PUB-SAN-CC-PLAN-IA | juridiction financière | Adoption d’un plan de déploiement de l’IA dans le dépistage organisé du cancer du sein | France | 2027 |   | intention déclarée |
| PUB-SAN-CC-2TIERS | opérateur de dépistage | Part des mammographies pouvant être écartées de la seconde lecture grâce au tri par IA | Île-de-France / France | non datée | jusqu’à deux-tiers des mammographies | prévision ponctuelle |
| PUB-SAN-STRAT-FINVAL | gouvernement | Mise en œuvre de nouveaux modèles de financement des outils d’aide à la décision médicale fondés sur les économies constatées pour l’assurance maladie | France | mi-2027 |   | intention déclarée |
| PUB-SAN-OMS-UE-DIAG | organisation internationale | Part des États membres de l’UE déclarant utiliser l’IA en diagnostic | Union européenne (27) | situation déclarée | 74% des pays | intention déclarée |
| PUB-SAN-OPINION-MED | sondage (public) | Part des Français souhaitant que leur médecin s’appuie sur l’IA pour affiner un diagnostic ou recommander un traitement | France | sans échéance | 49 % des répondants | intention déclarée |

Projections démographiques et financières, cibles et recommandations : aucune n’est une probabilité, aucune n’intègre l’IA.

## 10. Limites

- **Estimations non calibrées, d’un seul estimateur**, qui est un modèle d’IA développé par une entreprise du secteur. Aucun expert, acteur ni lecteur ne les a relues. Le registre `donnees/estimations_registre.csv` permettra de les confronter aux résultats.
- **Performance diagnostique, bénéfice pour le patient, accès aux soins, économies** : quatre grandeurs distinctes ; la plupart des études mesurent la première.
- **Études étrangères lues en résumé** (Suède, Allemagne, États-Unis, Royaume-Uni) ; aucune évaluation française.
- **Ce dossier ne donne aucun conseil médical.**
- **Écart d’accès au généraliste** : le rapport publié (4,1) ne correspond pas exactement au quotient des deux valeurs relevées ; l’événement est défini sur le rapport publié, et aucun calcul ne repose sur ces valeurs.
- **Sondages non représentatifs ou de seconde main** sur l’usage des assistants en santé ; sources intéressées signalées (éditeurs, auteurs liés à un fabricant).
- **Sites bloqués** : service statistique du ministère (plusieurs notes), assurance maladie, agence du numérique en santé ; **non trouvés** : dispositifs réellement remboursés, équipement des cabinets, montants décaissés.
- Contrôles de la session principale : indicateur d’accessibilité, projections de médecins, essai sur le public, recommandation de la Cour des comptes, rapports des inspections générales, étude allemande, essai sur les assistants de rédaction, audition de l’autorité de santé relus dans les pièces. Le résultat chiffré de l’essai suédois sur les cancers d’intervalle n’a pas été retrouvé tel quel par la session principale : il n’est cité que par son sens, déjà établi par une preuve du socle.
- **Simulations** : les calculs marqués « hypothèse » donnent des ordres de grandeur conditionnels. Aucun n’est une prévision.
