# Impacts de l’IA sur la recherche scientifique et la découverte — dossier chiffré

Bascule IA, V11, 27/11/2026. Territoire : France et monde. Horizon : fin 2029. Rien n’est intégré au dépôt ni publié ; personne n’a été contacté.

**Statut des chiffres.** Trois sortes de nombres, toujours étiquetés : des **données observées** (statistique publique, avec sa source), des **probabilités publiées** par d’autres (avec leur auteur et leur événement), et des **estimations Bascule** : jugements de l’observatoire, datés, argumentés, révisables. Une estimation Bascule n’est ni un fait, ni une probabilité publiée ; sa fourchette est une fourchette de jugement, pas un intervalle statistique ; elle n’est pas calibrée et vient d’un seul estimateur (`02-METHODE-D-ESTIMATION.md`). Un calcul d’impact qui dépend d’un paramètre hypothétique est une simulation, pas une prévision.

## 1. En bref

- **Aucun médicament nouveau conçu par IA n’est autorisé à ce jour, d’après les pièces réunies** ; le candidat le plus avancé relevé a commencé sa phase III en juillet 2026. Estimation Bascule : 30 % (15 à 50 %) qu’une première autorisation intervienne d’ici fin 2029.
- **Le temps des essais ne se comprime pas** : 320 patients, 52 semaines de traitement ; 20 % (10 à 35 %) que les résultats soient connus fin 2028.
- **Des bénéfices sont déjà réels** : prévision du temps par IA en service au centre européen depuis juillet 2025 ; une base de structures de protéines utilisée par plus de 3 millions de personnes, selon l’entreprise.
- **Le calcul public est rationné** : demande cinq fois supérieure à l’offre ; la nouvelle machine est annoncée pour fin 2027 (45 % (25 à 65 %) qu’elle soit ouverte à temps).
- **Les chercheurs écrivent déjà avec ces outils** : au moins 13,5 % des résumés biomédicaux de 2024. Ceux qui adoptent l’IA publient davantage, tandis que l’éventail des sujets étudiés se resserre de 4,6 % — une association, pas une causalité démontrée.
- **Une étude très citée sur les gains de productivité des chercheurs a été désavouée** par l’université de son auteur : elle n’est pas utilisée ici.
- **Risque biologique** : le rapport international de 2026 parle d’« incertitude substantielle ». Bascule ne produit pas d’estimation propre sur ce point et rapporte les sources ; l’ouverture ou non des outils biologiques est une décision d’entreprise.
- **Qui décide** : les agences du médicament maintiennent les exigences d’essais ; quelques entreprises décident de l’accès aux outils ; l’État décide du calcul et des postes. Doctorants et patients n’y ont pas de voix.

## 2. L’arbre

```
IMPACTS DE L’IA SUR LA RECHERCHE SCIENTIFIQUE ET LA DÉCOUVERTE (France et monde, horizon fin 2029)
├─ A. Des découvertes utiles et diffusées
│   ├─ EVT-SCI-A1  30 % (15–50)  Un premier médicament conçu par IA est autorisé
│   ├─ EVT-SCI-A2  45 % (25–65)  Le nouveau supercalculateur est ouvert aux chercheurs
│   ├─ EVT-SCI-A3  10 % (5–20)  La France investit davantage dans la recherche
│   ├─ EVT-SCI-A4  10 % (5–20)  Une IA contribue à résoudre un grand problème mathématique
├─ B. Découverte rapide, déploiement lent
│   ├─ EVT-SCI-B1  20 % (10–35)  Les résultats de phase III du candidat le plus avancé sont connus
│   ├─ EVT-SCI-B2  60 % (40–75)  Le calcul public reste saturé
├─ C. Science polluée ou dangereuse
│   ├─ EVT-SCI-C1  55 % (35–70)  Un cinquième des résumés scientifiques passe par un modèle de langage
│   ├─ EVT-SCI-C2  40 % (20–60)  L’Europe encadre les commandes de matériel biologique
```

Chaque événement se lit de gauche à droite : définition → probabilité → conséquences (qui, combien, quand, comment) → acteurs. Données : `donnees/arbre_sciences.json` ; aperçu : `arbre_apercu.html`.

## 3. Tableau comparatif

| Événement | Échéance | Estimation Bascule | Confiance | Ampleur si l’événement se produit | Part attribuable à l’IA |
|---|---|---|---|---|---|
| **EVT-SCI-A1** Un premier médicament conçu par IA est autorisé | avant le 31 décembre 2029 | 30 % (15 à 50 %) | faible | 3,50 années | Discutable : l’IA intervient dans la conception, pas dans la preuve clinique |
| **EVT-SCI-A2** Le nouveau supercalculateur est ouvert aux chercheurs | avant le 31 décembre 2027 | 45 % (25 à 65 %) | moyenne | non chiffrée | Sans objet |
| **EVT-SCI-A3** La France investit davantage dans la recherche | année 2027 | 10 % (5 à 20 %) | moyenne | 3,53 milliards d’euros | Sans objet |
| **EVT-SCI-A4** Une IA contribue à résoudre un grand problème mathématique | avant le 31 décembre 2029 | 10 % (5 à 20 %) | faible | non chiffrée | Par construction ; « aide substantielle » reste affaire de jugement |
| **EVT-SCI-B1** Les résultats de phase III du candidat le plus avancé sont connus | avant le 31 décembre 2028 | 20 % (10 à 35 %) | moyenne | 11,4 % (rapport de deux grandeurs différentes) | Sans objet |
| **EVT-SCI-B2** Le calcul public reste saturé | exercice 2027 | 60 % (40 à 75 %) | moyenne | 20 % | Par construction |
| **EVT-SCI-C1** Un cinquième des résumés scientifiques passe par un modèle de langage | étude publiée avant le 31 décembre 2028 | 55 % (35 à 70 %) | faible | 15 900 articles | Par construction |
| **EVT-SCI-C2** L’Europe encadre les commandes de matériel biologique | avant le 31 décembre 2028 | 40 % (20 à 60 %) | faible | non chiffrée | Partielle : le criblage vise des risques antérieurs à l’IA |

## 4. Ce qui est observé, ce qui ne l’est pas

| Déjà observé (données) | Pas observé à ce jour |
|---|---|
| Aucune autorisation de médicament conçu par IA relevée | Recensement complet des molécules en phase III |
| Prévision météorologique par IA en service | Performance d’un modèle propre au service météorologique français |
| Calcul public saturé d’un facteur cinq | Projets refusés, par discipline |
| Au moins 13,5 % des résumés biomédicaux traités par modèle de langage | Usage de l’IA par les chercheurs français |
| Éventail des sujets resserré chez les adoptants (association) | Effet causal sur la qualité de la science |
| Outils biologiques majoritairement à poids ouverts | Ampleur réelle du risque |

## 5. Les chemins, leurs décisions et leurs événements

### A. Des découvertes utiles et diffusées

L’IA accélère réellement des découvertes — médicaments, matériaux, prévision du temps — et les chercheurs publics y ont accès. Chemins du socle : SCI-1.

**Les décisions qui orientent ce chemin.** Décisions de financement public (calcul, programmes), décisions d’ouverture ou de fermeture des outils par les entreprises qui les détiennent, et choix de chaque laboratoire.

- Arbitrages : Pour un laboratoire privé : ouvrir un outil à tous, à des chercheurs choisis, ou le garder. Pour l’État : financer du calcul, des postes, ou des programmes fléchés. Pour un chercheur : adopter l’outil dominant, ou garder une méthode propre.
- Qui les prend, avec quelle marge : Opérateur public du calcul : demande cinq fois supérieure à l’offre sur le principal supercalculateur pour l’IA. Laboratoires privés d’IA : décident seuls de l’accès à leurs outils de biologie. Ministère de la recherche et agence de financement : programmes et appels à projets. Commission européenne : pilote de 108 millions d’euros et jusqu’à 600 millions annoncés pour l’accès des scientifiques au calcul.
- Contraintes : Effort de recherche de 2,19 % du PIB, sous la moyenne européenne. Nouveau supercalculateur ouvert aux utilisateurs fin 2027 seulement. 79 % des nouveaux doctorants financés.
- Personnes affectées qui ne sont pas représentées : Doctorants et jeunes chercheurs. Disciplines et laboratoires sans accès au calcul. Patients de maladies rares, hors des priorités commerciales.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-SCI-A1 — Un premier médicament conçu par IA est autorisé

**Événement.** Une agence du médicament des États-Unis ou de l’Union européenne autorise un médicament nouveau dont la molécule est présentée par son promoteur comme conçue ou découverte par IA.
- Territoire : États-Unis ou Union européenne · population : Patients
- Échéance : avant le 31 décembre 2029 · seuil : une autorisation de mise sur le marché · conditions : Molécule nouvelle ; les médicaments anciens repositionnés sont exclus.
- Critère de constat : Décision de l’agence et communication du promoteur.
- Statut : non observé dans les pièces · chemins du socle : SCI-1

**Situation de référence (données)** : aucun médicament de ce type autorisé fin 2024 selon une revue ; aucune autorisation trouvée au 27 novembre 2026 [REF-SCI-AMM-IA] ; 118 programmes ont atteint la phase I depuis l’origine [REF-SCI-AI-PIPE-2026] ; le candidat le plus avancé relevé : phase III lancée en juillet 2026, 320 patients, 52 semaines de traitement [REF-SCI-RENTO-PH3].

**Estimation Bascule** (2026-11-27) : **30 %**, fourchette de jugement 15 à 50 %, confiance faible.

- Point de départ : Le candidat relevé ne peut guère conclure sa phase III avant 2028, puis il faut environ un an d’examen. D’autres molécules peuvent compter selon la définition retenue.
- Ce qui pousse vers le haut : Plusieurs dizaines de molécules en essais. Définition large : des molécules issues de méthodes de calcul plus anciennes peuvent être présentées comme telles.
- Meilleurs arguments contraires : Taux de succès en phase II voisin de l’historique selon une analyse de 2024 ; le chiffre plus favorable de 2026 vient d’un cabinet intéressé et se contredit. Calendrier du candidat le plus avancé relevé. La définition de « conçu par IA » n’est pas réglementaire : le constat dépendra de la communication des entreprises.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-SCI-LEAP-MED-2040] 339 experts ; médiane, États-Unis, 2025 → 2040 : Part des ventes de médicaments nouvellement autorisés aux États-Unis provenant de médicaments découverts par l'IA (méthodes postérieures à 2022) — **25** % des ventes (médiane des experts). Type : médiane d'un panel.
- [PUB-SCI-OW-PHASE2] cabinet de conseil, monde, 2026-10 (données à juin 2026) → constat : Taux de succès en phase II des programmes « IA » (progression vers la phase suivante) comparé à l'industrie — **45** % (contre 29 % pour l'industrie, BIO). Type : prévision ponctuelle. Note sur la source : intérêt : cabinet vendant du conseil en transformation par l'IA.

**Part attribuable à l’IA.** Discutable : l’IA intervient dans la conception, pas dans la preuve clinique.

**Qui.** Patients de la maladie visée.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Durée minimale restante pour le candidat relevé | 3,50 années | calcul Bascule | HYPOTHÈSE : 18 mois de recrutement, 52 semaines de traitement, un an d’examen ; à compter de juillet 2026. |

**Quand.** 2029 au plus tôt pour le candidat relevé. **Comment.** Essais de phase III puis examen.

**Conséquences.**
- Positive : Traitement nouveau.

**Qui peut infléchir.** Sociétés de découverte de médicaments par IA ; Agence européenne des médicaments ; Industrie pharmaceutique en France : Sanofi ; Agence nationale de sécurité du médicament.

**Révision.** Ferait monter : Dépôt d’une demande d’autorisation en 2027. Ferait baisser : Échec d’une phase III. À surveiller : Décisions des agences. Registres d’essais.

**Ce qui manque.** Recensement complet des molécules en phase III.

Preuves du socle : E60, E137, E2803.

#### EVT-SCI-A2 — Le nouveau supercalculateur est ouvert aux chercheurs

**Événement.** Le supercalculateur de classe exascale installé en France est ouvert aux utilisateurs.
- Territoire : France · population : Chercheurs publics et entreprises
- Échéance : avant le 31 décembre 2027 · seuil : premiers projets d’utilisateurs en production
- Critère de constat : Annonce de l’opérateur public du calcul.
- Statut : en cours d’installation · chemins du socle : SCI-1

**Situation de référence (données)** : ouverture annoncée pour 2027, « fin 2027 » selon l’opérateur [REF-SCI-ALICE] ; demande cinq fois supérieure à l’offre sur le supercalculateur actuel [REF-SCI-JZ-SATUR].

**Estimation Bascule** (2026-11-27) : **45 %**, fourchette de jugement 25 à 65 %, confiance moyenne.

- Point de départ : Calendrier officiel placé au tout dernier moment de l’échéance ; les machines de cette taille glissent souvent.
- Ce qui pousse vers le haut : Machine acquise, installation engagée. Financement européen.
- Meilleurs arguments contraires : Aucune marge dans le calendrier. Le guichet unique annoncé pour « début 2026 » sert de précédent à vérifier. Mise en service progressive : une ouverture partielle peut être présentée comme une ouverture.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-SCI-ALICE-2027] opérateurs publics (calendrier), France / UE, 2026 → 2027 (« fin 2027 » selon GENCI) : Ouverture du supercalculateur exascale Alice Recoque aux utilisateurs — **2027** année. Type : intention déclarée. Note sur la source : opérateur intéressé à tenir le calendrier.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Laboratoires publics en attente de calcul.

**Quand.** Fin 2027 ou 2028. **Comment.** Appels à projets.

**Conséquences.**
- Positive : Moins de dépendance aux fournisseurs privés.
- Négative : Si l’accès reste rationné, les mieux dotés passent d’abord.

**Qui peut infléchir.** Président-directeur général de GENCI (Mickaël Krajecki) ; Ministre de l'enseignement supérieur (Philippe Baptiste) ; Secrétaire général pour l'investissement (Bruno Bonnell) ; Vice-présidente exécutive chargée de la souveraineté technologique, de la sécurité et de la démocratie (Henna Virkkunen).

**Révision.** Ferait monter : Recette de la machine au premier semestre 2027. Ferait baisser : Annonce d’un report. À surveiller : Rapport d’activité de l’opérateur.

**Ce qui manque.** Répartition future des heures entre recherche publique et industriels.

Preuves du socle : E2004, E2008.

#### EVT-SCI-A3 — La France investit davantage dans la recherche

**Événement.** L’effort de recherche atteint 2,3 % du PIB.
- Territoire : France · population : Recherche publique et privée
- Échéance : année 2027 · seuil : 2,3 % du PIB
- Critère de constat : Service statistique du ministère de la recherche.
- Statut : stable · chemins du socle : SCI-1

**Situation de référence (données)** : 2,19 % estimé en 2025 [REF-SCI-EFFORT-2025] ; 2,27 % en 2020, plus haut récent [REF-SCI-EFFORT-2020] ; Allemagne : 3,12 % [REF-SCI-EFFORT-DE-2024].

**Estimation Bascule** (2026-11-27) : **10 %**, fourchette de jugement 5 à 20 %, confiance moyenne.

- Point de départ : Entre 2,17 % et 2,27 % depuis 2018.
- Ce qui pousse vers le haut : Dépenses de recherche des entreprises du médicament en hausse. Investissements dans l’IA.
- Meilleurs arguments contraires : Stabilité de huit ans. Contrainte budgétaire.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-SCI-3PC] État (objectif européen de Barcelone repris en France), France, 2026-11 → 2025 : Effort de recherche national (DIRD / PIB) estimé pour 2025 — **2.19** % du PIB. Type : projection de modèle.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Chercheurs.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Dépense supplémentaire nécessaire par an | 3,53 milliards d’euros | calcul Bascule | À PIB de 2024. |

**Quand.** 2027. **Comment.** Budgets publics et privés.

**Conséquences.**
- Positive : Capacité de recherche.

**Qui peut infléchir.** Ministre de l'enseignement supérieur (Philippe Baptiste) ; Présidente-directrice générale de l'Agence nationale de la recherche (Claire Giry) ; Président-directeur général du CNRS (Thierry Dauxois) ; Président de l'Office parlementaire d'évaluation des choix scientifiques et technologiques (Pierre Henriet).

**Révision.** Ferait monter : 2,25 % en 2026. Ferait baisser : Coupes budgétaires. À surveiller : Notes statistiques annuelles.

Preuves du socle : —.

#### EVT-SCI-A4 — Une IA contribue à résoudre un grand problème mathématique

**Événement.** Un système d’IA résout, ou aide de façon substantielle à résoudre, l’un des problèmes du prix du millénaire.
- Territoire : Monde · population : Recherche mathématique
- Échéance : avant le 31 décembre 2029 · seuil : preuve acceptée par la communauté · conditions : Même définition que le panel d’experts cité.
- Critère de constat : Publication vérifiée ; reconnaissance par l’institut qui décerne le prix.
- Statut : non observé · chemins du socle : SCI-1

**Situation de référence (données)** : un système a obtenu 35 points sur 42 aux Olympiades de mathématiques 2025 : performance à un concours, non une découverte [REF-SCI-IMO-2025].

**Estimation Bascule** (2026-11-27) : **10 %**, fourchette de jugement 5 à 20 %, confiance faible.

- Point de départ : Le panel d’experts donne 60 % d’ici 2040, avec des avis allant de moins de 30 % à plus de 81 %. L’échéance retenue ici est onze ans plus courte, et la vérification d’une preuve prend des années.
- Ce qui pousse vers le haut : Progrès rapides aux concours. Investissement des laboratoires.
- Meilleurs arguments contraires : Un seul de ces problèmes a été résolu en vingt-cinq ans. Écart entre exercices de concours et problèmes ouverts. Délai de vérification.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-SCI-LEAP-MILL-2040] 339 experts (industrie, université, politique publique) ; médiane, monde, 2025 (vagues 1 à 3) → 2040 : Un système d'IA résout ou aide substantiellement à résoudre un problème du prix du millénaire (Clay) — **60** % (probabilité médiane). Type : médiane d'un panel.
- [PUB-SCI-AIIMP-MILL] 2 778 chercheurs en IA ayant publié dans six grandes conférences ; agrégat, monde, automne 2023 → environ 27 ans après 2023 : Date à laquelle l'IA résoudrait des problèmes mathématiques ouverts de longue date (type prix du millénaire) avec 50 % de probabilité — **27** années (délai médian agrégé). Type : médiane d'un panel.

**Part attribuable à l’IA.** Par construction ; « aide substantielle » reste affaire de jugement.

**Qui.** Peu de personnes directement.

**Quand.** Incertain. **Comment.** Systèmes de preuve assistée.

**Conséquences.**
- Positive : Avancée des connaissances.

**Qui peut infléchir.** Google DeepMind ; OpenAI : Fondation (Conseil de la Fondation présidé par Bret Taylor, avec Sam Altman) ; Académie des sciences et Académie nationale de médecine.

**Révision.** Ferait monter : Résolution d’un problème ouvert reconnu, de moindre rang. Ferait baisser : Stagnation sur les problèmes ouverts. À surveiller : Publications de mathématiques.

Preuves du socle : —.

### B. Découverte rapide, déploiement lent

Les candidats se multiplient, mais les essais, les autorisations et la fabrication gardent leur durée : le bénéfice arrive tard et inégalement. Chemins du socle : SCI-2, INT-5.

**Les décisions qui orientent ce chemin.** Décisions des agences du médicament, qui maintiennent les exigences d’essais ; décisions d’investissement des industriels ; aucun décideur ne peut raccourcir la durée d’un essai de 52 semaines.

- Arbitrages : Maintenir les exigences de preuve, ou accélérer les autorisations. Pour un industriel : quelles maladies viser. Pour l’État : financer la découverte, ou les essais et la fabrication.
- Qui les prend, avec quelle marge : Agence européenne des médicaments : l’usage de l’IA reste sous la responsabilité du promoteur ; aucune règle n’abrège les essais. Sociétés de découverte par IA : 118 programmes arrivés en phase I, aucun médicament autorisé relevé. Industrie pharmaceutique : partenariats, choix des cibles. Autorités françaises du médicament et de l’évaluation : accès au marché.
- Contraintes : Durée des essais. Coût croissant de la recherche : il faut 18 fois plus de chercheurs qu’autrefois pour tenir le même rythme de progrès dans les puces. Recrutement des patients.
- Personnes affectées qui ne sont pas représentées : Patients en attente. Participants aux essais. Pays à faible revenu.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-SCI-B1 — Les résultats de phase III du candidat le plus avancé sont connus

**Événement.** Les résultats principaux de l’essai de phase III de la molécule conçue par IA générative la plus avancée relevée sont rendus publics.
- Territoire : Monde (essai mené en Chine) · population : 320 patients prévus
- Échéance : avant le 31 décembre 2028 · seuil : résultats principaux annoncés · conditions : Succès ou échec.
- Critère de constat : Communiqué, registre d’essais ou publication.
- Statut : essai lancé en juillet 2026 · chemins du socle : SCI-2, INT-5

**Situation de référence (données)** : 320 patients, traitement de 52 semaines [REF-SCI-RENTO-PH3].

**Estimation Bascule** (2026-11-27) : **20 %**, fourchette de jugement 10 à 35 %, confiance moyenne.

- Point de départ : Recruter 320 patients d’une maladie rare prend couramment plus d’un an ; il faut ensuite 52 semaines de traitement.
- Ce qui pousse vers le haut : Essai dans un seul pays, recrutement possiblement rapide.
- Meilleurs arguments contraires : Durée incompressible du traitement. Retards de recrutement fréquents. Source unique : communiqué de l’entreprise.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Patients atteints de fibrose pulmonaire.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Patients de l’essai rapportés aux demandes d’essais impliquant la France | 11,4 % (rapport de deux grandeurs différentes) | calcul Bascule | Simple ordre de grandeur : un essai parmi des milliers. |

**Quand.** 2028-2029. **Comment.** Essai randomisé.

**Conséquences.**
- Positive : Première preuve clinique de grande taille.
- Négative : Un échec pèserait sur tout le secteur.

**Qui peut infléchir.** Sociétés de découverte de médicaments par IA ; Agence européenne des médicaments.

**Révision.** Ferait monter : Recrutement achevé mi-2027. Ferait baisser : Recrutement non achevé fin 2027. À surveiller : Registre des essais.

**Ce qui manque.** État du recrutement.

Preuves du socle : E60, E2803, E6852, E2017.

#### EVT-SCI-B2 — Le calcul public reste saturé

**Événement.** La demande de calcul pour l’IA adressée à l’opérateur public reste au moins trois fois supérieure à l’offre.
- Territoire : France · population : Projets de recherche
- Échéance : exercice 2027 · seuil : rapport de 3 · conditions : Chiffre publié par l’opérateur.
- Critère de constat : Rapport d’activité.
- Statut : observé en 2025 · chemins du socle : SCI-2, INT-5

**Situation de référence (données)** : facteur cinq sur l’exercice 2025 [REF-SCI-JZ-SATUR] ; 1 456 processeurs graphiques ajoutés lors de la dernière extension [REF-SCI-JZ-H100].

**Estimation Bascule** (2026-11-27) : **60 %**, fourchette de jugement 40 à 75 %, confiance moyenne.

- Point de départ : Demande « chroniquement supérieure à l’offre » ; la nouvelle machine n’arrive que fin 2027.
- Ce qui pousse vers le haut : Près de 1 700 projets d’IA soutenus en 2025, en hausse. Pas de capacité nouvelle avant fin 2027.
- Meilleurs arguments contraires : L’opérateur peut ne pas republier ce chiffre. Accès européens supplémentaires.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-SCI-ALICE-2027] opérateurs publics (calendrier), France / UE, 2026 → 2027 (« fin 2027 » selon GENCI) : Ouverture du supercalculateur exascale Alice Recoque aux utilisateurs — **2027** année. Type : intention déclarée. Note sur la source : opérateur intéressé à tenir le calendrier.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si le nouveau supercalculateur ouvre avant fin 2027 | 50 % |  |
| Sinon | 70 % |  |

**Part attribuable à l’IA.** Par construction.

**Qui.** Laboratoires publics, surtout les moins dotés.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Part des demandes satisfaites à un facteur cinq | 20 % | calcul Bascule | Si les heures sont réparties à proportion. |

**Quand.** 2026-2027. **Comment.** Rationnement par appels à projets.

**Conséquences.**
- Négative : Projets retardés ou partis chez des fournisseurs privés.

**Qui peut infléchir.** Président-directeur général de GENCI (Mickaël Krajecki) ; Ministre de l'enseignement supérieur (Philippe Baptiste) ; Chercheurs et laboratoires : décisions décentralisées d'usage de l'IA.

**Révision.** Ferait monter : Rapport 2026 au-dessus de cinq. Ferait baisser : Capacités européennes ouvertes. À surveiller : Rapports d’activité.

**Ce qui manque.** Projets refusés par discipline.

Preuves du socle : E2006, E2012.

### C. Science polluée ou dangereuse

Textes générés en masse, évaluation par les pairs fragilisée, sujets de recherche qui se resserrent, et outils de biologie à double usage. Chemins du socle : SCI-3.

**Les décisions qui orientent ce chemin.** Des centaines de milliers de décisions individuelles de chercheurs et d’évaluateurs ; décisions des éditeurs sur leurs contrôles ; décisions des laboratoires sur l’ouverture d’outils sensibles.

- Arbitrages : Pour un chercheur : rédiger ou évaluer avec un modèle, le déclarer ou non. Pour un éditeur : publier plus, ou contrôler plus. Pour un laboratoire : publier les poids d’un outil biologique, ou en restreindre l’accès.
- Qui les prend, avec quelle marge : Chercheurs : au moins 13,5 % des résumés biomédicaux de 2024 traités par un modèle de langage. Éditeurs scientifiques : un éditeur a retiré plus de 8 000 articles en 2023. Instances d’intégrité et d’évaluation de la recherche. Commission européenne : proposition de règlement sur les biotechnologies, avec criblage des commandes, non adoptée.
- Contraintes : Pression à publier. Évaluateurs bénévoles en nombre insuffisant. Outils biologiques déjà diffusés et impossibles à rappeler.
- Personnes affectées qui ne sont pas représentées : Lecteurs et patients qui se fient aux publications. Jeunes chercheurs concurrencés par la production de masse. Population générale exposée au risque biologique.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-SCI-C1 — Un cinquième des résumés scientifiques passe par un modèle de langage

**Événement.** Une étude publiée estime à 20 % ou plus la part minimale des résumés biomédicaux d’une année traités par un modèle de langage.
- Territoire : Monde · population : Résumés indexés dans la principale base biomédicale
- Échéance : étude publiée avant le 31 décembre 2028 · seuil : 20 % · conditions : Méthode comparable (excès de vocabulaire).
- Critère de constat : Publication scientifique.
- Statut : 13,5 % au moins en 2024 · chemins du socle : SCI-3

**Situation de référence (données)** : au moins 13,5 % en 2024, jusqu’à 40 % dans certains sous-ensembles [REF-SCI-LLM-RESUMES-2024] ; environ 10,6 % des phrases de rapports d’évaluation d’une conférence d’IA modifiées par un modèle [REF-SCI-LLM-EVAL-ICLR].

**Estimation Bascule** (2026-11-27) : **55 %**, fourchette de jugement 35 à 70 %, confiance faible.

- Point de départ : Usage en hausse ; mais la méthode repère des mots caractéristiques, que les modèles récents et les auteurs évitent de plus en plus.
- Ce qui pousse vers le haut : 69 % des chercheurs interrogés par un éditeur déclarent utiliser l’IA. Tendance rapide depuis 2023.
- Meilleurs arguments contraires : Détection de plus en plus difficile : la mesure peut baisser alors que l’usage monte. Aucune garantie qu’une étude comparable soit refaite.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-SCI-LEAP-DIFF-2030] 339 experts ; médiane, monde, 2025 → 2030 : Part des publications de physique, science des matériaux et médecine « engagées avec l'IA » en 2030 (réplication de Duede et al. 2024) — **30** % des publications (environ). Type : médiane d'un panel.

**Part attribuable à l’IA.** Par construction.

**Qui.** Lecteurs, évaluateurs.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Articles à affiliation française concernés si la part s’y appliquait | 15 900 articles | calcul Bascule | HYPOTHÈSE : part biomédicale mondiale appliquée à toutes les disciplines françaises ; comptage du lot, non officiel. |

**Quand.** 2026-2028. **Comment.** Rédaction et relecture assistées.

**Conséquences.**
- Positive : Aide aux auteurs dont l’anglais n’est pas la langue.
- Négative : Évaluation par les pairs fragilisée ; sujets de recherche resserrés de 4,6 % selon une étude d’association.

**Qui peut infléchir.** Chercheurs et laboratoires : décisions décentralisées d'usage de l'IA ; Éditeurs scientifiques ; Hcéres et Office français de l'intégrité scientifique ; France Universités (Lamri Adoui).

**Révision.** Ferait monter : Mise à jour de l’étude au-dessus de 17 % pour 2025. Ferait baisser : Méthode devenue inopérante. À surveiller : Prépublications de bibliométrie.

**Ce qui manque.** Usage par les chercheurs français.

Preuves du socle : E134, E135, E2014.

#### EVT-SCI-C2 — L’Europe encadre les commandes de matériel biologique

**Événement.** Le règlement européen sur les biotechnologies, avec son dispositif de criblage, est adopté.
- Territoire : Union européenne · population : Fournisseurs et laboratoires
- Échéance : avant le 31 décembre 2028 · seuil : publication au Journal officiel de l’Union · conditions : Dispositif de criblage maintenu dans le texte final.
- Critère de constat : Journal officiel de l’Union européenne.
- Statut : proposé · chemins du socle : SCI-3

**Situation de référence (données)** : proposition du 16 décembre 2025 [REF-V-SCI-BIOTECH-PROP].

**Estimation Bascule** (2026-11-27) : **40 %**, fourchette de jugement 20 à 60 %, confiance faible.

- Point de départ : Un règlement européen met couramment deux à trois ans à être adopté.
- Ce qui pousse vers le haut : Sujet consensuel sur le principe. Rapport international soulignant l’incertitude sur le risque.
- Meilleurs arguments contraires : Texte vaste, mêlant compétitivité et sûreté. État d’avancement au Parlement et au Conseil non relevé.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-SCI-IASR-BIO] panel international d'experts, monde, 2026-02 → non daté : Ampleur de l'augmentation du risque biologique et chimique liée aux systèmes d'IA — **** qualitatif (« incertitude substantielle »). Type : probabilité d'expert.
- [PUB-SCI-IASR-TOOLS] auteurs d'une étude recensée par le rapport, monde, 2026-02 → constat : Part des outils biologiques d'IA les plus performants présentant un fort potentiel de mésusage, et part de ceux-ci entièrement ouverts — **23** % des outils les plus performants (dont 61,5 % entièrement ouverts). Type : probabilité d'expert.
- [PUB-SCI-RAND-2024] exercice d'équipes rouges, États-Unis, 2024-01 → constat : Différence de viabilité entre plans d'attaque biologique élaborés avec ou sans modèle de langage (2023) — **** qualitatif (pas de différence significative). Type : prévision ponctuelle.

**Part attribuable à l’IA.** Partielle : le criblage vise des risques antérieurs à l’IA.

**Qui.** Laboratoires, fournisseurs ; population générale.

**Quand.** 2027-2029. **Comment.** Obligations de vérification des commandes.

**Conséquences.**
- Positive : Barrière supplémentaire.
- Négative : Charge pour les laboratoires.

**Qui peut infléchir.** Colégislateurs de l'UE et Commission : proposition de règlement sur les biotechnologies ; Secrétariat général de la défense et de la sécurité nationale ; Google DeepMind ; Organisation mondiale de la santé : gouvernance des grands modèles multimodaux en santé.

**Révision.** Ferait monter : Accord politique en 2027. Ferait baisser : Scission du texte. À surveiller : Observatoire législatif européen.

**Ce qui manque.** Calendrier législatif.

Preuves du socle : E150, E151.

## 6. Conséquences par groupe

Aucune note globale : un même chemin améliore la situation d’un groupe et dégrade celle d’un autre.

| Groupe | Si les découvertes se diffusent (A) | Si le déploiement reste lent (B) | Si la science se dégrade (C) |
|---|---|---|---|
| Patients | Traitements nouveaux | Attente inchangée | Résultats moins fiables |
| Chercheurs publics | Outils et calcul accessibles | Calcul rationné | Évaluation engorgée |
| Doctorants et jeunes chercheurs | Productivité accrue | Accès selon le laboratoire | Concurrence de la production de masse |
| Industrie du médicament | Coûts de découverte réduits | Goulot des essais | Faux positifs coûteux |
| Finances publiques | Rendement de la recherche | Dépense sans effet rapide | Dépense de contrôle |
| Population générale | Bénéfices diffus | Bénéfices tardifs | Exposition à un risque mal mesuré |

## 7. Acteurs : qui peut infléchir quoi

Titulaires vérifiés le 27/11/2026 sur une source officielle ou institutionnelle. La capacité d’agir n’est ni un soutien à un chemin, ni une responsabilité juridique. Détail, sources et actes dans `donnees/acteurs.csv`.

| Rôle | Titulaire | Levier réel et contraintes | Acte ou décision documenté | Chemins |
|---|---|---|---|---|
| Ministre de l'enseignement supérieur | Philippe Baptiste | Budget et orientation de la recherche. | Effort de recherche estimé à 2,19 % du PIB en 2025. | A |
| Président-directeur général de GENCI | Mickaël Krajecki | Attribue les heures de calcul public. | Constate une saturation d’un facteur cinq ; nouvelle machine annoncée pour fin 2027. | A, B |
| Présidente-directrice générale de l'Agence nationale de la recherche | Claire Giry | Finance les projets sur appels. | Titulaire lue dans une source institutionnelle ; actes propres à l’IA non relevés. | A |
| Président-directeur général du CNRS | Thierry Dauxois | Politique scientifique du premier organisme. | Président nommé le 10 juin 2026. | A, C |
| Commissaire européenne co-lançant RAISE | Ekaterina Zaharieva | Programmes européens de recherche. | Pilote de 108 millions d’euros ; jusqu’à 600 millions annoncés (annonces, non dépenses). | A |
| Agence européenne des médicaments | non vérifié | Autorise les médicaments, fixe les exigences de preuve. | Document de réflexion non contraignant : la responsabilité reste au promoteur ; aucune règle n’abrège les essais. | B |
| Sociétés de découverte de médicaments par IA | non vérifié | Choisissent les cibles et conduisent les essais. | Phase III lancée en juillet 2026 pour le candidat le plus avancé relevé. | A, B |
| Google DeepMind | non vérifié | Décide de l’ouverture de ses outils scientifiques. | Base de structures ouverte ; outil de conception de protéines réservé à des chercheurs choisis. | A, C |
| Anthropic PBC : conseil d'administration, direction et Responsible Scaling Policy | Conseil : Dario Amodei, Daniela Amodei, Yasmin Razavi, Reed Hastings, Chris Liddell, Vas Narasimhan | Offre destinée aux sciences du vivant. | Conflit d’intérêts : le modèle qui a conduit cette recherche et rédige ce dossier est celui de cette entreprise. | A, C |
| Éditeurs scientifiques | non vérifié | Fixent les règles de publication et de contrôle. | Plus de 8 000 articles retirés par un éditeur en 2023. | C |
| Chercheurs et laboratoires : décisions décentralisées d'usage de l'IA | non vérifié | Décident de leur propre usage. | Au moins 13,5 % des résumés biomédicaux de 2024 traités par un modèle de langage. | C |
| Colégislateurs de l'UE et Commission : proposition de règlement sur les biotechnologies | non vérifié | Adoptent ou non le règlement sur les biotechnologies. | Proposition du 16 décembre 2025, non adoptée. | C |
| Personnes affectées sans siège : doctorants et jeunes chercheurs, techniciens de laboratoire, patients en attente de traitements et patients de maladies rares, relecteurs bénévoles, pays sans capacité de calcul | non vérifié | Aucun levier direct. | Doctorants, patients, participants aux essais. | A, B, C |

Non vérifiés sur source officielle, donc non nommés : direction générale de la recherche, organismes de recherche, instances d’évaluation et d’intégrité, comités d’éthique, autorités françaises du médicament, académies.

## 8. Les choix qui déplacent le plus les probabilités

| Choix | Événement | Sans ce choix | Avec ce choix | Qui décide |
|---|---|---|---|---|
| Ouverture du nouveau supercalculateur avant fin 2027 | EVT-SCI-B2 Le calcul public reste saturé | 70 % | 50 % | Opérateur public du calcul, État, Union européenne |

Estimation Bascule de confiance faible. Le chemin du déploiement lent ne résulte pas d’une inaction : il résulte de la décision, maintenue par les agences, d’exiger des essais complets. Abréger ces essais serait un autre choix, avec d’autres perdants.

## 9. Ce que d’autres ont estimé

| Code | Qui | Événement de l’auteur | Territoire | Échéance | Valeur | Type |
|---|---|---|---|---|---|---|
| PUB-SCI-LEAP-MILL-2040 | 339 experts (industrie, université, politique publique) ; médiane | Un système d'IA résout ou aide substantiellement à résoudre un problème du prix du millénaire (Clay) | monde | 2040 | 60 % (probabilité médiane) | médiane d'un panel |
| PUB-SCI-LEAP-MED-2040 | 339 experts ; médiane | Part des ventes de médicaments nouvellement autorisés aux États-Unis provenant de médicaments découverts par l'IA (méthodes postérieures à 2022) | États-Unis | 2040 | 25 % des ventes (médiane des | médiane d'un panel |
| PUB-SCI-LEAP-DIFF-2030 | 339 experts ; médiane | Part des publications de physique, science des matériaux et médecine « engagées avec l'IA » en 2030 (réplication de Duede et al. 2024) | monde | 2030 | 30 % des publications (envir | médiane d'un panel |
| PUB-SCI-AMODEI | dirigeant d'un laboratoire d'IA | Accélération de la biologie et des neurosciences : « 100 ans de progrès en 5 à 10 ans » après l'arrivée d'une « IA puissante » | monde | 5 à 10 ans après une « IA puis | 10 multiplicateur de vitesse | déclaration d'un dirigeant |
| PUB-SCI-OCDE-SCANNELL | auteur expert (ancien analyste et chercheur) | Effet de l'IA sur la productivité de la R&D biopharmaceutique à court terme | monde | court terme (non daté) |  qualitatif (« modeste ») | prévision ponctuelle |
| PUB-SCI-OW-PHASE2 | cabinet de conseil | Taux de succès en phase II des programmes « IA » (progression vers la phase suivante) comparé à l'industrie | monde | constat | 45 % (contre 29 % pour l'ind | prévision ponctuelle |
| PUB-SCI-IASR-BIO | panel international d'experts | Ampleur de l'augmentation du risque biologique et chimique liée aux systèmes d'IA | monde | non daté |  qualitatif (« incertitude | probabilité d'expert |
| PUB-SCI-RAND-2024 | exercice d'équipes rouges | Différence de viabilité entre plans d'attaque biologique élaborés avec ou sans modèle de langage (2023) | États-Unis | constat |  qualitatif (pas de différ | prévision ponctuelle |

Le panel d’experts porte sur 2030 et 2040 ; sa copie consultée est hébergée par un tiers. La prévision d’un dirigeant de laboratoire (« cent ans de progrès en cinq à dix ans ») est une déclaration intéressée, sans méthode publiée.

## 10. Limites

- **Estimations non calibrées, d’un seul estimateur**, qui est un modèle d’IA développé par une entreprise du secteur. Aucun expert, acteur ni lecteur ne les a relues. Le registre `donnees/estimations_registre.csv` permettra de les confronter aux résultats.
- **Performance à un test, découverte, bénéfice pour un patient** : trois choses distinctes.
- **« Conçu par IA »** n’a pas de définition réglementaire ; les recensements viennent de parties intéressées (dirigeant d’une société du secteur, cabinet de conseil).
- **Aucune estimation propre de Bascule sur le risque biologique** : sujet à double usage, estimateur en conflit d’intérêts ; les sources publiées sont rapportées, sans détail opérationnel.
- **Étude désavouée** sur la productivité de chercheurs en matériaux : écartée.
- **Non trouvés** : enquête française sur l’usage de l’IA par les chercheurs, délai français d’accès au marché, titulaires de plusieurs organismes, avis des académies et comités d’éthique.
- **Comptage des publications** fait par le lot à partir d’une base ouverte : non officiel.
- Contrôles de la session principale : revue sur les médicaments, communiqué de phase III, rapports de l’opérateur du calcul, panel d’experts, études sur l’écriture et les sujets, note statistique sur l’effort de recherche, déclaration de l’université relus dans les pièces.
- **Simulations** : les calculs marqués « hypothèse » donnent des ordres de grandeur conditionnels. Aucun n’est une prévision.
