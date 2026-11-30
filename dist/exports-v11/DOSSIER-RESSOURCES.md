# Impacts de l’IA sur l’énergie, l’eau et les territoires — dossier chiffré

Bascule IA, V11, 27/11/2026. Territoire : France. Horizon : fin 2030 (repères publiés à 2035). Rien n’est intégré au dépôt ni publié ; personne n’a été contacté.

**Statut des chiffres.** Trois sortes de nombres, toujours étiquetés : des **données observées** (statistique publique, avec sa source), des **probabilités publiées** par d’autres (avec leur auteur et leur événement), et des **estimations Bascule** : jugements de l’observatoire, datés, argumentés, révisables. Une estimation Bascule n’est ni un fait, ni une probabilité publiée ; sa fourchette est une fourchette de jugement, pas un intervalle statistique ; elle n’est pas calibrée et vient d’un seul estimateur (`02-METHODE-D-ESTIMATION.md`). Un calcul d’impact qui dépend d’un paramètre hypothétique est une simulation, pas une prévision.

## 1. En bref

- **La contrainte est locale, pas nationale.** La France a exporté 92,3 TWh d’électricité en 2025, avec une production décarbonée à 95 %. Les centres de données consomment 4,3 TWh, soit 0,96 % de la consommation. Estimation Bascule : 75 % (60 à 85 %) que le solde exportateur reste au-dessus de 50 TWh en 2030.
- **Ce qui est réservé n’est pas ce qui est construit.** 14 GW de droits d’accès au réseau sont attribués à des centres de données, pour 770 MW raccordés, utilisés à 22 % (données de RTE). Estimation Bascule : 70 % (55 à 85 %) que la consommation atteigne 6 TWh en 2030, 35 % (20 à 50 %) pour 8 TWh, 10 % (5 à 20 %) pour 12 TWh.
- **Les conflits se jouent commune par commune** : deux permis retirés ou suspendus en 2026. Estimation Bascule : 75 % (60 à 90 %) qu’au moins cinq projets de 20 MW ou plus soient bloqués entre 2027 et 2030.
- **L’efficacité progresse moins vite que les volumes** : en 2024, le rendement énergétique s’améliore (1,46 à 1,42) et la consommation augmente de 12 %, les émissions de 23 %.
- **Les règles attendent leurs textes** : le décret conditionnant un avantage fiscal à l’efficacité et à l’eau est attendu depuis 2021 (50 % (30 à 65 %) qu’il paraisse avant fin 2027).
- **Le rationnement est déjà une question concrète** : 70 % (55 à 85 %) qu’une règle de priorité remplace l’ordre d’arrivée d’ici 2028 ; 60 % (40 à 75 %) qu’au moins un très grand projet annoncé soit abandonné ou parte ailleurs.
- **Chaque étape est une décision** : investir, raccorder, autoriser, accorder ou retirer un permis, juger un recours. Ceux qui en supportent les effets — riverains, agriculteurs, usagers de l’eau, autres demandeurs de raccordement — n’y ont le plus souvent qu’une voix consultative ou contentieuse.

## 2. L’arbre

```
IMPACTS DE L’IA SUR L’ÉNERGIE, L’EAU ET LES TERRITOIRES (France, horizon fin 2030 (repères publiés à 2035))
├─ Tronc commun : combien de centres de données, et à quel rythme
│   ├─ EVT-RES-T1  70 % (55–85)  La consommation des centres de données augmente fortement
│   ├─ EVT-RES-T2  75 % (60–85)  Les grands sites annoncés sont réellement raccordés
├─ A. Pression accrue et conflits d’usage
│   ├─ EVT-RES-A1  75 % (60–90)  Les projets sont contestés et bloqués localement
│   ├─ EVT-RES-A2  35 % (20–55)  Une zone du réseau est déclarée saturée
│   ├─ EVT-RES-A3  30 % (15–45)  Les prélèvements d’eau doublent presque
│   ├─ EVT-RES-A4  55 % (40–70)  Les émissions des centres de données continuent d’augmenter
├─ B. Efficacité et usages sobres
│   ├─ EVT-RES-B1  60 % (45–75)  L’efficacité énergétique s’améliore nettement
│   ├─ EVT-RES-B2  50 % (30–65)  L’avantage fiscal est enfin conditionné à l’efficacité et à l’eau
│   ├─ EVT-RES-B3  65 % (45–80)  Les fournisseurs d’IA doivent déclarer leur empreinte
│   ├─ EVT-RES-B4  75 % (60–85)  La France reste largement exportatrice d’électricité
├─ C. Rationnement ou déplacement
│   ├─ EVT-RES-C1  70 % (55–85)  Une règle de priorité remplace l’ordre d’arrivée
│   ├─ EVT-RES-C2  60 % (40–75)  Un très grand projet annoncé est abandonné ou part ailleurs
│   ├─ EVT-RES-C3   5 % (5–15)  Un moratoire ou un plafond national est décidé
```

Chaque événement se lit de gauche à droite : définition → probabilité → conséquences (qui, combien, quand, comment) → acteurs. Données : `donnees/arbre_ressources.json` ; aperçu : `arbre_apercu.html`.

## 3. Tableau comparatif

| Événement | Échéance | Estimation Bascule | Confiance | Ampleur si l’événement se produit | Part attribuable à l’IA |
|---|---|---|---|---|---|
| **EVT-RES-T1** La consommation des centres de données augmente fortement | année 2030, publiée en 2031 | 6 TWh ou plus : 70 % ; 8 TWh ou plus : 35 % ; 12 TWh ou plus : 10 % | moyenne | 1,33 % de la consommation de 2025 | l’IA expliquerait plus de la moitié de la HAUSSE d’ici 2030, confiance faible. |
| **EVT-RES-T2** Les grands sites annoncés sont réellement raccordés | fin décembre 2030, publié début 2031 | 1,5 GW ou plus : 75 % ; 3 GW ou plus : 35 % | moyenne | 5,78 TWh par an | Les très grands sites sont explicitement destinés à l’IA |
| **EVT-RES-A1** Les projets sont contestés et bloqués localement | du 1er janvier 2027 au 31 décembre 2030 | 75 % (60 à 90 %) | moyenne | 26 sites | Sans objet : l’événement compte des décisions |
| **EVT-RES-A2** Une zone du réseau est déclarée saturée | avant fin 2030 | 35 % (20 à 55 %) | faible | 12,5 fois | Indirecte |
| **EVT-RES-A3** Les prélèvements d’eau doublent presque | année 2029, publiée en 2031 | 30 % (15 à 45 %) | faible | 30,2 % du total prélevé par un seul site | Non séparable |
| **EVT-RES-A4** Les émissions des centres de données continuent d’augmenter | année 2029, publiée en 2031 | 55 % (40 à 70 %) | moyenne | 54 000 tonnes | Non séparable |
| **EVT-RES-B1** L’efficacité énergétique s’améliore nettement | année 2029, publiée en 2031 | 60 % (45 à 75 %) | moyenne | 0,13 TWh par an | Sans objet |
| **EVT-RES-B2** L’avantage fiscal est enfin conditionné à l’efficacité et à l’eau | avant le 31 décembre 2027 | 50 % (30 à 65 %) | faible | non chiffrée | Sans objet |
| **EVT-RES-B3** Les fournisseurs d’IA doivent déclarer leur empreinte | avant le 31 décembre 2027 | 65 % (45 à 80 %) | moyenne | non chiffrée | Sans objet |
| **EVT-RES-B4** La France reste largement exportatrice d’électricité | année 2030 | 75 % (60 à 85 %) | moyenne | 84,3 TWh | Sans objet |
| **EVT-RES-C1** Une règle de priorité remplace l’ordre d’arrivée | avant le 31 décembre 2028 | 70 % (55 à 85 %) | moyenne | 18,2 fois | Sans objet |
| **EVT-RES-C2** Un très grand projet annoncé est abandonné ou part ailleurs | avant fin 2030 | 60 % (40 à 75 %) | faible | 32,5 % de la pointe de consommation | Sans objet |
| **EVT-RES-C3** Un moratoire ou un plafond national est décidé | avant fin 2030 | 5 % (5 à 15 %) | moyenne | non chiffrée | Sans objet |

## 4. Ce qui est observé, ce qui ne l’est pas

| Déjà observé (données) | Pas observé à ce jour |
|---|---|
| Hausse de la consommation des centres de données (+7 % en 2024) | Tension sur l’approvisionnement national en électricité |
| 14 GW réservés pour 770 MW raccordés | Mise en service d’un site de plus de 200 MW |
| Deux permis retirés ou suspendus en 2026 | Moratoire national ou gel officiel d’une zone du réseau |
| Émissions du panel en hausse de 44 % entre 2021 et 2024 | Hausse de facture des ménages imputée aux centres de données (projetée en Virginie, non observée) |
| Eau directe : 575 000 m³, presque toute potable | Mesure de l’eau par mois et par bassin |
| Rendement énergétique en lente amélioration | Consommation publiée par modèle ou par requête |

## 5. Les chemins, leurs décisions et leurs événements

### Tronc commun : combien de centres de données, et à quel rythme

Tout dépend de la part des projets annoncés qui se réalise : les droits réservés sur le réseau dépassent de très loin ce qui est raccordé et consommé. Chemins du socle : CL-LIEN-05.

**Les décisions qui orientent ce chemin.** Décisions d’investissement de quelques entreprises et fonds, décisions de raccordement d’un gestionnaire de réseau régulé, autorisations de l’État et permis des communes. Aucune n’est automatique.

- Arbitrages : Pour les investisseurs : construire en France, ailleurs, ou attendre. Pour le gestionnaire du réseau : à qui attribuer en premier une capacité limitée, et que faire des droits réservés non utilisés. Pour l’État : accélérer les procédures pour quelques grands sites ou appliquer le droit commun.
- Qui les prend, avec quelle marge : Porteurs de projets et leurs financeurs : marge entière sur la décision d’investir, limitée par le coût des puces, la demande réelle et le crédit. RTE et la Commission de régulation de l’énergie : fixent l’ordre et les conditions de raccordement ; ne choisissent pas les projets. Préfets : autorisation environnementale ; maires : permis de construire, y compris son retrait.
- Contraintes : Délais de raccordement de plusieurs années. Montée en charge lente : 22 % de la puissance raccordée est utilisée en moyenne. Incertitude sur la demande de calcul à cinq ans.
- Personnes affectées qui ne sont pas représentées : Industriels et autres demandeurs en file d’attente pour la même capacité de réseau. Consommateurs d’électricité, qui financent une partie du réseau par le tarif d’acheminement.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-RES-T1 — La consommation des centres de données augmente fortement

**Événement.** La consommation d’électricité des centres de données de plus de 1 GWh par an atteint 6, 8 ou 12 TWh.
- Territoire : France · population : Centres de données consommant plus de 1 GWh par an (471 sites en 2024)
- Échéance : année 2030, publiée en 2031 · seuil : trois seuils emboîtés : 6, 8 et 12 TWh · conditions : Même périmètre statistique.
- Critère de constat : Service statistique du ministère chargé de l’énergie, transmis à Eurostat (consommation des centres de données).
- Statut : observé (hausse lente) ; accélération estimée · chemins du socle : CL-LIEN-05

**Situation de référence (données)** : 3,92 TWh en 2022 [REF-RES-DC-FR-EUROSTAT-2022] ; 4,06 TWh en 2023 [REF-RES-DC-FR-EUROSTAT-2023] ; 4,35 TWh en 2024, soit +7 % en un an [REF-RES-DC-FR-EUROSTAT-2024] ; consommation française : 451 TWh en 2025 [REF-RES-ELEC-FR-01] ; autre périmètre, plus large : 10 TWh selon l’Ademe [REF-RES-DC-FR-ADEME-BASE].

**Estimation Bascule** (2026-11-27, confiance moyenne) :

| Seuil ou issue | Valeur centrale | Fourchette de jugement |
|---|---|---|
| 6 TWh ou plus | 70 % | 55 à 85 % |
| 8 TWh ou plus | 35 % | 20 à 50 % |
| 12 TWh ou plus | 10 % | 5 à 20 % |

- Point de départ : Au rythme récent (+5 % par an en moyenne sur 2022-2024), on atteint environ 5,8 TWh en 2030. Les 6 TWh supposent une légère accélération ; les 8 TWh, un doublement ; les 12 TWh, un triplement.
- Ce qui pousse vers le haut : 14 GW de droits d’accès au réseau de transport sont attribués à des centres de données, pour 770 MW raccordés. Les centres mis en service entre 2021 et 2023 ont augmenté leur consommation de 66 % en un an. Un premier très grand site est autorisé (240 MW annoncés pour fin 2027). Les scénarios publics prévoient un doublement à un quadruplement d’ici 2035.
- Meilleurs arguments contraires : RTE constate lui-même une montée en charge « plus lent[e] que prévu ». Les projections passées ont surestimé : la consommation mondiale n’a augmenté que de 6 % entre 2010 et 2018 quand le calcul était multiplié par plus de six. Quatre définitions coexistent (1, 4,3, 6 et 10 TWh) : un changement de périmètre peut fausser la comparaison. Une bulle d’investissement qui se dégonfle arrêterait les projets.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-RES-RTE-DC-2035-RAPIDE] gestionnaire du réseau de transport, France, 2025-12-23 → 2035 : Consommation des centres de données sur sites dédiés atteint près de 32 TWh en 2035 (trajectoire « décarbonation rapide ») — **32** TWh. Type : scénario. Note sur la source : gestionnaire de réseau (raccordements, investissements réseau).
- [PUB-RES-RTE-DC-2035-LENTE] gestionnaire du réseau de transport, France, 2025-12-23 → 2035 : Consommation des centres de données sur sites dédiés atteint 21 TWh en 2035 (trajectoire « décarbonation lente ») — **21** TWh. Type : scénario. Note sur la source : gestionnaire de réseau.
- [PUB-RES-ADEME-2035-TEND] bureau d’études mandaté par l’agence publique, France (centres situés en France), 2026-01 → 2035 : Consommation d’électricité des centres de données situés en France en 2035, scénario « Tendanciel » — **36.73** TWh. Type : scénario.
- [PUB-RES-ADEME-2035-FRUG] bureau d’études mandaté par l’agence publique, France (centres situés en France), 2026-01 → 2035 : Consommation d’électricité des centres de données situés en France en 2035, scénario « Génération Frugale » — **11.58** TWh. Type : scénario.
- [PUB-RES-SHIFT-FR-2030] association (think tank), France, 2025-10 → 2030 : Consommation des centres de données en France en 2030 dans le scénario « nouveau tendanciel » — **18.9** TWh. Type : scénario. Note sur la source : organisation plaidant pour la sobriété et un plafond de consommation.
- [PUB-RES-IEA-EUROPE-2030] organisation intergouvernementale, Europe, 2025-04 → 2030 : Hausse de la consommation des centres de données en Europe de plus de 45 TWh (+70 %) d’ici 2030 — **45** TWh (hausse). Type : projection de modèle.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si les procédures accélérées et les sites « clés en main » sont maintenus | 40 % | probabilité d’atteindre 8 TWh |
| Si des recours ou des retraits de permis se multiplient, ou si l’investissement se retourne | 20 % | probabilité d’atteindre 8 TWh |

**Part attribuable à l’IA.** La statistique ne sépare pas l’IA du reste. Selon l’Ademe, reprise par l’Arcep, l’IA représente environ 13 % de la consommation des centres servant les usages français en 2025. Jugement Bascule : l’IA expliquerait plus de la moitié de la HAUSSE d’ici 2030, confiance faible.

**Qui.** Territoires d’implantation, d’abord l’Île-de-France (63 % de la consommation) ; gestionnaires de réseau ; autres consommateurs d’électricité.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Part de la consommation française si 6 TWh | 1,33 % de la consommation de 2025 | calcul Bascule | Seuil rapporté à la consommation de 2025. |
| Part si 8 TWh | 1,77 % de la consommation de 2025 | calcul Bascule | Seuil rapporté à la consommation de 2025. |
| Part si 12 TWh | 2,66 % de la consommation de 2025 | calcul Bascule | Seuil rapporté à la consommation de 2025. |
| Part en 2024 | 0,96 % de la consommation | calcul Bascule | Rapport de deux données observées, années voisines. |
| Pour comparaison : solde exportateur d’électricité en 2025 | 92,3 TWh | donnée observée | La France exporte plus de dix fois la hausse correspondant au seuil de 8 TWh. |
| Émissions supplémentaires si +4 TWh, à l’intensité actuelle de la production française | 78,4 milliers de tonnes de CO2 par an | calcul Bascule | HYPOTHÈSE : intensité de 2025 maintenue ; ne compte ni la fabrication des équipements ni les groupes électrogènes. |

**Quand.** Hausse continue depuis 2021 ; les très grands sites n’arrivent pas avant 2028. **Comment.** Nouveaux sites et montée en charge progressive des sites raccordés.

**Conséquences.**
- Positive : Électricité française décarbonée à 95 % et excédentaire : une même charge émet bien moins qu’ailleurs.
- Positive : Capacité de calcul sur le territoire.
- Négative : Concentration sur quelques zones du réseau.
- Négative : Capacité réservée pour des projets qui ne se font pas, au détriment d’autres demandeurs.

**Qui peut infléchir.** Présidente du directoire de RTE (Emilie Piette) ; Présidente de la Commission de régulation de l'énergie (Emmanuelle Wargon) ; Ministre déléguée chargée de l'énergie (Maud Bregeon) ; Ministre chargée de l'IA et du numérique (Anne Le Hénanff) ; Campus IA ; Autres opérateurs et développeurs de centres de données ; Fonds souverains et investisseurs étrangers des annonces de 2025 ; Préfets de département.

**Révision.** Ferait monter : Consommation 2025 au-dessus de 4,8 TWh. Mise en service effective du premier site de plus de 200 MW. Ferait baisser : Consommation 2025 sous 4,5 TWh. Abandon de projets de plus de 500 MW. À surveiller : Bilan électrique annuel de RTE (février). Enquête annuelle de l’Arcep. Données Eurostat sur les centres de données.

**Ce qui manque.** Part réellement dépensée des 109 milliards d’euros annoncés en février 2025 : aucun suivi public.

Preuves du socle : E1901, E1903, E55, E1919.

#### EVT-RES-T2 — Les grands sites annoncés sont réellement raccordés

**Événement.** La puissance de raccordement des centres de données au réseau de transport atteint 1,5 GW ou 3 GW.
- Territoire : France métropolitaine · population : Centres de données raccordés au réseau de transport
- Échéance : fin décembre 2030, publié début 2031 · seuil : deux seuils : 1,5 GW et 3 GW
- Critère de constat : RTE, bilan électrique annuel.
- Statut : non observé · chemins du socle : CL-LIEN-05

**Situation de référence (données)** : 770 MW fin 2025 [REF-RES-DC-FR-RPT-MW] ; 14 GW de droits attribués fin novembre 2025 [REF-RES-DC-FR-DROITS] ; 22 % de la puissance raccordée est utilisée en moyenne [REF-RES-DC-FR-UTIL] ; 28,6 GW recherchés par les projets accompagnés par l’État [REF-RES-PUISS-RECH].

**Estimation Bascule** (2026-11-27, confiance moyenne) :

| Seuil ou issue | Valeur centrale | Fourchette de jugement |
|---|---|---|
| 1,5 GW ou plus | 75 % | 60 à 85 % |
| 3 GW ou plus | 35 % | 20 à 50 % |

- Point de départ : Doubler en cinq ans prolonge la tendance des raccordements ; quadrupler suppose que plusieurs très grands sites soient livrés à l’heure.
- Ce qui pousse vers le haut : Un site autorisé prévoit 240 MW fin 2027 puis 700 MW de plus fin 2029. Trois sites à procédure accélérée sont déjà attribués à des centres de données.
- Meilleurs arguments contraires : Une attribution n’est ni une autorisation ni un raccordement. Deux permis retirés ou suspendus en 2026. Les calendriers de ce type de chantier glissent presque toujours.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-RES-FOUJU-2029] autorité indépendante, Fouju (Seine-et-Marne), 2026-05 → 2027 ; 2029 : Mise à disposition de 240 MW d’ici fin 2027 puis 700 MW supplémentaires d’ici fin 2029 à Fouju (dimensionné pour 1 400 MW) — **240** MW. Type : intention déclarée.
- [PUB-RES-FR-1GW-2029] gouvernement, France, 2025-02 → 2028-2029 : Procédure accélérée pour des projets jusqu’à 1 GW de puissance d’ici 2028-2029 sur plusieurs sites — **1** GW par projet. Type : intention déclarée. Note sur la source : communication d’attractivité.
- [PUB-RES-UE-CADA-TRIPLE] institution (proposition législative), Union européenne, 2026-06-04 → 2030 ; 2035 : Au moins tripler la capacité des centres de données de l’UE d’ici 2030 (en cinq à sept ans) ; besoins couverts d’ici 2035 — **3** facteur multiplicatif. Type : intention déclarée. Note sur la source : objectif de politique industrielle.
- [PUB-RES-FR-109MDS] gouvernement, France, 2025-02-11 → non précisée (« prochaines années ») : Investissements annoncés pendant le Sommet IA pour des projets d’infrastructures et de déploiement en France — **109** Md€. Type : intention déclarée. Note sur la source : communication gouvernementale d’attractivité.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si le premier très grand site tient son calendrier | 50 % | probabilité d’atteindre 3 GW |
| S’il prend deux ans de retard | 20 % | probabilité d’atteindre 3 GW |

**Part attribuable à l’IA.** Les très grands sites sont explicitement destinés à l’IA.

**Qui.** Territoires d’accueil ; autres demandeurs de raccordement.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Consommation annuelle de 3 GW utilisés à 22 % | 5,78 TWh par an | calcul Bascule | HYPOTHÈSE : taux d’utilisation actuel. |
| Consommation annuelle de 3 GW utilisés à 60 % | 15,8 TWh par an | calcul Bascule | HYPOTHÈSE haute de taux d’utilisation. |
| Droits attribués rapportés à la pointe nationale | 15,9 % de la pointe de consommation | calcul Bascule | Droits réservés, pas puissance appelée. |

**Quand.** 2028-2030. **Comment.** Livraison par tranches.

**Conséquences.**
- Positive : Investissements et recettes locales.
- Négative : Réservation de capacité au détriment d’autres usages si les sites restent sous-utilisés.

**Qui peut infléchir.** Présidente du directoire de RTE (Emilie Piette) ; Présidente de la Commission de régulation de l'énergie (Emmanuelle Wargon) ; Campus IA ; Directeur général de Bpifrance (Nicolas Dufourcq) ; Préfets de département ; Maires et intercommunalités d'implantation (Fabian Jordan).

**Révision.** Ferait monter : Mise à disposition des 240 premiers MW avant mi-2028. Ferait baisser : Recours suspensif contre un site de plus de 500 MW. À surveiller : Bilan électrique de RTE. Délibérations de la Commission de régulation de l’énergie.

**Ce qui manque.** Arrêtés d’autorisation non lus ; répartition du capital du principal projet couverte par le secret des affaires.

Preuves du socle : E55, E56, E1940, E1941.

### A. Pression accrue et conflits d’usage

La contrainte n’est pas nationale mais locale : réseau, eau, foncier et voisinage dans quelques zones. Chemins du socle : RES-2.

**Les décisions qui orientent ce chemin.** Décisions locales et individuelles : choix d’un site par un opérateur, permis accordé ou retiré par un maire, recours d’associations et de riverains, décisions de juges.

- Arbitrages : Concentrer les sites là où le réseau et la fibre existent (Île-de-France, Marseille) ou les répartir. Refroidir à l’eau ou à l’air ; utiliser de l’eau potable ou non. Accorder un permis pour les recettes et l’emploi attendus, ou le refuser pour le foncier et les nuisances.
- Qui les prend, avec quelle marge : Opérateurs : choisissent site et technique de refroidissement. Maires et intercommunalités : permis et documents d’urbanisme ; deux retraits ou suspensions en 2026. Juges administratifs : contrôlent l’étude d’impact et la procédure. Associations et riverains : recours.
- Contraintes : Capacité locale du réseau. Recettes fiscales et emplois faibles par site (une cinquantaine d’emplois permanents pour un centre type, en Virginie). Qualification possible en projet d’intérêt national majeur, qui réduit la marge des communes.
- Personnes affectées qui ne sont pas représentées : Riverains (bruit, chaleur, groupes électrogènes). Agriculteurs dont les terres sont artificialisées (70 hectares à Fouju). Usagers de l’eau potable lors des épisodes de chaleur. Générations futures.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-RES-A1 — Les projets sont contestés et bloqués localement

**Événement.** Au moins cinq projets de centres de données de 20 MW ou plus voient leur permis retiré, suspendu ou annulé.
- Territoire : France · population : Projets de 20 MW ou plus
- Échéance : du 1er janvier 2027 au 31 décembre 2030 · seuil : 5 projets · conditions : Décision d’un maire, d’un préfet ou d’un juge.
- Critère de constat : Décisions de justice et délibérations publiées.
- Statut : observé (deux cas en 2026) ; extension estimée · chemins du socle : RES-2

**Situation de référence (données)** : 63 sites identifiés, dont 26 déjà pris par un porteur de projet [REF-RES-SITES-63] ; 8 GW en cours de raccordement en Île-de-France [REF-RES-DC-IDF-ENCOURS].

**Estimation Bascule** (2026-11-27) : **75 %**, fourchette de jugement 60 à 90 %, confiance moyenne.

- Point de départ : Deux cas en une seule année (un permis suspendu par un juge faute d’étude d’impact, un permis retiré par un nouveau maire).
- Ce qui pousse vers le haut : Plusieurs dizaines de projets en cours. Élections municipales de mars 2026 : de nouveaux maires reviennent sur des permis. Un précédent de juge exigeant une étude d’impact.
- Meilleurs arguments contraires : Le statut de projet d’intérêt national majeur retire la main aux communes. Les opérateurs adaptent leurs dossiers après les premiers revers. Un pourvoi est en cours contre la suspension.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si les grands projets sont qualifiés d’intérêt national majeur | 60 % |  |
| Si le droit commun s’applique | 85 % |  |

**Part attribuable à l’IA.** Sans objet : l’événement compte des décisions.

**Qui.** Riverains, communes, opérateurs.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Sites déjà pris par un porteur | 26 sites | donnée observée | Communiqué ministériel du 30 janvier 2026. |

**Quand.** Dès 2026. **Comment.** Recours d’associations et de riverains ; retraits de permis.

**Conséquences.**
- Positive : Prise en compte des riverains et de l’environnement.
- Négative : Retards et incertitude pour les investisseurs.
- Négative : Déplacement possible des projets vers des territoires moins vigilants.

**Qui peut infléchir.** Maires et intercommunalités d'implantation (Fabian Jordan) ; Juridictions ; Associations et collectifs requérants ou contributeurs ; Préfets de département ; Président de l'Autorité environnementale (Laurent Michel) ; Président de la Commission nationale du débat public (Marc Papinutti).

**Révision.** Ferait monter : Troisième décision de blocage avant mi-2027. Ferait baisser : Annulation de la suspension par le Conseil d’État. À surveiller : Jugements des tribunaux administratifs. Avis de l’autorité environnementale.

**Ce qui manque.** Nombre total de projets déposés ; issue du pourvoi.

Preuves du socle : E1904, E1906, E1956.

#### EVT-RES-A2 — Une zone du réseau est déclarée saturée

**Événement.** Le gestionnaire du réseau ou le régulateur suspend ou gèle officiellement les nouvelles demandes de raccordement de centres de données dans au moins une zone.
- Territoire : France · population : Demandeurs de raccordement
- Échéance : avant fin 2030 · seuil : une décision publiée
- Critère de constat : Délibération de la Commission de régulation de l’énergie ou publication de RTE.
- Statut : non observé en France ; observé en Irlande · chemins du socle : RES-2

**Situation de référence (données)** : 640 MW raccordés en Île-de-France fin 2025 [REF-RES-DC-IDF-RACC] ; 8 GW en cours de raccordement en Île-de-France [REF-RES-DC-IDF-ENCOURS] ; Irlande : 22 % de l’électricité mesurée va aux centres de données [REF-RES-DC-IE-PART].

**Estimation Bascule** (2026-11-27) : **35 %**, fourchette de jugement 20 à 55 %, confiance faible.

- Point de départ : Dublin a connu un gel de fait de 2021 à 2025 ; l’Alberta a plafonné les raccordements à 1,2 GW face à 16 GW de demandes.
- Ce qui pousse vers le haut : Douze fois plus de puissance en cours de raccordement que de puissance raccordée en Île-de-France.
- Meilleurs arguments contraires : La France dispose d’un large excédent de production. Le régulateur irlandais a lui-même jugé un moratoire disproportionné. RTE crée des capacités mutualisées plutôt que de fermer des zones.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-RES-EIRGRID-IE-2034] gestionnaire de réseau irlandais, Irlande, 2025-12-12 → 2034 : Demande des centres de données en Irlande de 9,4 TWh (2025) à 14,6 TWh (2034), soit 31 % de la demande nationale — **14.6** TWh. Type : prévision ponctuelle. Note sur la source : gestionnaire de réseau.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si les droits non utilisés sont repris | 25 % |  |
| Sinon | 45 % |  |

**Part attribuable à l’IA.** Indirecte.

**Qui.** Industriels, collectivités et opérateurs en attente.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Rapport entre puissance en cours de raccordement et puissance raccordée en Île-de-France | 12,5 fois | calcul Bascule | Rapport de deux données de RTE. |

**Quand.** 2027-2030. **Comment.** Décision du régulateur.

**Conséquences.**
- Positive : Protège les autres usages du réseau.
- Négative : Projets reportés ou déplacés.

**Qui peut infléchir.** Présidente du directoire de RTE (Emilie Piette) ; Présidente de la Commission de régulation de l'énergie (Emmanuelle Wargon) ; Présidente du directoire d'Enedis (Marianne Laigneau) ; Ministre déléguée chargée de l'énergie (Maud Bregeon).

**Révision.** Ferait monter : Allongement des délais annoncés en Île-de-France. Ferait baisser : Adoption de la règle du premier prêt. À surveiller : Délibérations de la Commission de régulation de l’énergie.

**Ce qui manque.** Délais réels de raccordement par zone.

Preuves du socle : E1948, E1940.

#### EVT-RES-A3 — Les prélèvements d’eau doublent presque

**Événement.** L’eau prélevée directement par les centres de données du panel suivi dépasse 1 million de mètres cubes.
- Territoire : France · population : Centres de données du panel de l’Arcep (environ 160)
- Échéance : année 2029, publiée en 2031 · seuil : 1 million de m³ · conditions : Panel comparable.
- Critère de constat : Arcep, enquête « Pour un numérique soutenable ».
- Statut : observé (niveau faible) ; hausse estimée · chemins du socle : RES-2

**Situation de référence (données)** : 575 000 m³ en 2024, presque entièrement de l’eau potable [REF-RES-EAU-FR-DIRECT] ; 6,5 millions de m³ en comptant l’eau liée à la production d’électricité [REF-RES-EAU-FR-TOTAL] ; plus gros site : 173 476 m³ par an [REF-RES-EAU-FR-MAX].

**Estimation Bascule** (2026-11-27) : **30 %**, fourchette de jugement 15 à 45 %, confiance faible.

- Point de départ : Hausses de 17 % et 16 % en 2022 et 2023. Dans le monde, l’Agence internationale de l’énergie prévoit un doublement d’ici 2030.
- Ce qui pousse vers le haut : Les besoins culminent pendant les épisodes de chaleur. Les nouveaux sites sont plus puissants.
- Meilleurs arguments contraires : Le refroidissement à l’air ou en circuit fermé se généralise sur les sites neufs. Le niveau reste très faible à l’échelle nationale. Un seul gros site suffit à déplacer la série.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-RES-IEA-EAU-2030] organisation intergouvernementale, Monde, 2025-04 → 2030 : Consommation d’eau mondiale liée aux centres de données ≈ 1 200 milliards de litres en 2030 (560 aujourd’hui) — **1200** milliards de litres. Type : projection de modèle.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si le décret conditionnant l’avantage fiscal à l’usage de l’eau paraît | 20 % |  |
| Sinon | 35 % |  |

**Part attribuable à l’IA.** Non séparable.

**Qui.** Usagers de l’eau potable des communes concernées, surtout en été ; l’eau par mois et par bassin n’est pas publiée.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Eau directe en 2024 rapportée au plus gros site | 30,2 % du total prélevé par un seul site | calcul Bascule | Les deux chiffres ne viennent pas de la même source ni forcément de la même année. |

**Quand.** Mesure annuelle, publiée avec deux ans de décalage. **Comment.** Refroidissement.

**Conséquences.**
- Négative : Tension locale sur l’eau potable en période de sécheresse.

**Qui peut infléchir.** Présidente de l'Arcep (Laure de La Raudière) ; Agences de l'eau, comités de bassin et syndicats d'eau potable ; Préfets de département ; Autres opérateurs et développeurs de centres de données.

**Révision.** Ferait monter : Hausse supérieure à 15 % dans l’édition 2027. Ferait baisser : Baisse du volume en 2025. À surveiller : Enquête annuelle de l’Arcep.

**Ce qui manque.** Prélèvements par mois et par bassin : donnée inexistante.

Preuves du socle : E1910, E1911.

#### EVT-RES-A4 — Les émissions des centres de données continuent d’augmenter

**Événement.** Les émissions de gaz à effet de serre des opérateurs de centres de données du panel suivi dépassent 250 000 tonnes.
- Territoire : France · population : Panel de l’Arcep
- Échéance : année 2029, publiée en 2031 · seuil : 250 000 tonnes d’équivalent CO2 (périmètres 1 et 2) · conditions : Même méthode.
- Critère de constat : Arcep, enquête annuelle.
- Statut : observé ; poursuite estimée · chemins du socle : RES-2

**Situation de référence (données)** : 124 000 tonnes en 2021 [REF-V-RES-GES-2021] ; 178 000 tonnes en 2024, soit +23 % en un an [REF-RES-GES-FR-DC] ; électricité française : 19,6 g de CO2 par kWh [REF-RES-ELEC-FR-CO2].

**Estimation Bascule** (2026-11-27) : **55 %**, fourchette de jugement 40 à 70 %, confiance moyenne.

- Point de départ : +13 % par an en moyenne depuis 2021 ; à ce rythme, environ 325 000 tonnes en 2029.
- Ce qui pousse vers le haut : Trois années de hausse. Les émissions suivent la consommation.
- Meilleurs arguments contraires : L’électricité française se décarbone encore. Ce périmètre ignore la fabrication des équipements, qui pèse davantage. Les usages français servis depuis l’étranger n’y figurent pas.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-RES-IEA-CO2-2035] organisation intergouvernementale, Monde, 2025-04 → 2035 : Émissions liées à l’électricité des centres de données : 180 Mt aujourd’hui, 300 Mt en 2035 (base), jusqu’à 500 Mt (Lift-Off) — **300** MtCO2. Type : projection de modèle.
- [PUB-RES-IEA26-CO2-2035] organisation intergouvernementale, Monde, 2026 → 2035 : Émissions associées aux centres de données ≈ 350 Mt en 2035 (≈ 2 % des émissions du secteur électrique) — **350** MtCO2. Type : projection de modèle.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si la consommation dépasse 8 TWh (événement T1) | 80 % |  |
| Si elle reste sous 6 TWh | 30 % |  |

**Part attribuable à l’IA.** Non séparable.

**Qui.** Climat ; à l’échelle nationale, l’ordre de grandeur reste faible.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Hausse entre 2021 et 2024 | 54 000 tonnes | calcul Bascule | Différence de deux données observées. |
| Niveau en 2029 si la hausse moyenne se prolonge | 325 000 tonnes | calcul Bascule | HYPOTHÈSE : rythme 2021-2024 maintenu cinq ans. |

**Quand.** Mesure annuelle. **Comment.** Hausse des consommations.

**Conséquences.**
- Positive : Niveau par kWh parmi les plus bas d’Europe.
- Négative : Trajectoire contraire aux objectifs climatiques du secteur.

**Qui peut infléchir.** Présidente de l'Arcep (Laure de La Raudière) ; Agence de la transition écologique ; Ministre de la Transition écologique (Monique Barbut) ; Autres opérateurs et développeurs de centres de données.

**Révision.** Ferait monter : Nouvelle hausse à deux chiffres. Ferait baisser : Stabilisation. À surveiller : Enquête annuelle de l’Arcep.

**Ce qui manque.** Émissions de fabrication ; émissions des centres étrangers servant la France.

Preuves du socle : E80.

### B. Efficacité et usages sobres

L’efficacité progresse, mais moins vite que les volumes ; les règles prévues pour l’encourager attendent leurs textes d’application. Chemins du socle : RES-1.

**Les décisions qui orientent ce chemin.** Décisions réglementaires (décrets, obligations de déclaration) et décisions techniques des opérateurs et des éditeurs de modèles.

- Arbitrages : Conditionner les avantages fiscaux à l’efficacité et à l’eau, ou les accorder sans condition. Obliger les fournisseurs d’IA à publier leurs consommations, ou s’en tenir au volontariat. Pour les éditeurs : optimiser le coût par requête ou la performance.
- Qui les prend, avec quelle marge : Gouvernement : un décret prévu par une loi de 2021 n’est toujours pas paru. Arcep : pouvoir de collecte de données, en cours d’extension aux fournisseurs d’IA générative. Opérateurs et éditeurs : l’efficacité réduit aussi leurs coûts.
- Contraintes : Les gains d’efficacité peuvent être absorbés par la hausse des usages. Absence de mesure publique par modèle ou par requête.
- Personnes affectées qui ne sont pas représentées : Utilisateurs, qui ne connaissent pas la consommation de leurs usages.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-RES-B1 — L’efficacité énergétique s’améliore nettement

**Événement.** Le rapport moyen entre l’électricité totale et l’électricité des équipements informatiques (PUE) descend à 1,35 ou moins.
- Territoire : France · population : Panel de l’Arcep
- Échéance : année 2029, publiée en 2031 · seuil : PUE ≤ 1,35
- Critère de constat : Arcep, enquête annuelle.
- Statut : observé (lent) · chemins du socle : RES-1

**Situation de référence (données)** : 1,46 en 2023 [REF-V-RES-PUE-2023] ; 1,42 en 2024 [REF-RES-DC-FR-PUE] ; 1,30 pour les centres mis en service entre 2014 et 2023 [REF-RES-DC-FR-PUE-NEUF] ; 1,09 déclaré par un grand opérateur mondial [REF-RES-GOOG-PUE].

**Estimation Bascule** (2026-11-27) : **60 %**, fourchette de jugement 45 à 75 %, confiance moyenne.

- Point de départ : Deux années d’amélioration ; les sites récents sont déjà à 1,30.
- Ce qui pousse vers le haut : Le renouvellement du parc tire la moyenne vers le bas. L’efficacité réduit les coûts des opérateurs.
- Meilleurs arguments contraires : Les baies très denses de l’IA sont plus difficiles à refroidir. Le PUE ne dit rien de la consommation totale : en 2024, il s’améliore et la consommation augmente de 12 %.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-RES-IEA-HEFF-2030] organisation intergouvernementale, Monde, 2025-04 → 2030 : Consommation mondiale ≈ 800 TWh en 2030 (cas High Efficiency : gains logiciels et matériels) — **800** TWh. Type : scénario.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si le décret d’éco-conditionnalité paraît | 70 % |  |
| Sinon | 55 % |  |

**Part attribuable à l’IA.** Sans objet.

**Qui.** Opérateurs ; système électrique.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Électricité économisée sur 2,7 TWh si le PUE passe de 1,42 à 1,35 | 0,13 TWh par an | calcul Bascule | HYPOTHÈSE : charge informatique constante. |

**Quand.** Mesure annuelle. **Comment.** Sites neufs, refroidissement.

**Conséquences.**
- Positive : Moins d’électricité par unité de calcul.
- Négative : Gain plus petit que la hausse des volumes.

**Qui peut infléchir.** Autres opérateurs et développeurs de centres de données ; Présidente de l'Arcep (Laure de La Raudière) ; Président de France Datacenter (Olivier Micheli).

**Révision.** Ferait monter : PUE 2025 à 1,40 ou moins. Ferait baisser : Remontée du PUE. À surveiller : Enquête annuelle de l’Arcep.

**Ce qui manque.** Consommation par requête ou par modèle : non publiée.

Preuves du socle : E54.

#### EVT-RES-B2 — L’avantage fiscal est enfin conditionné à l’efficacité et à l’eau

**Événement.** Le décret fixant les critères d’efficacité énergétique et d’usage de l’eau ouvrant droit au tarif réduit d’accise sur l’électricité est publié.
- Territoire : France · population : Centres de données
- Échéance : avant le 31 décembre 2027 · seuil : publication au Journal officiel
- Critère de constat : Journal officiel.
- Statut : non observé : décret attendu depuis 2021 · chemins du socle : RES-1

**Situation de référence (données)** : tarif réduit prévu par la loi ; « encore inapplicable » selon le Sénat en septembre 2026 [REF-RES-ACCISE-DC].

**Estimation Bascule** (2026-11-27) : **50 %**, fourchette de jugement 30 à 65 %, confiance faible.

- Point de départ : Cinq ans de retard ; une promesse de parution « prochaine » le 9 novembre 2026.
- Ce qui pousse vers le haut : Engagement public récent d’une ministre. Rapport sénatorial qui le réclame.
- Meilleurs arguments contraires : Les promesses de parution prochaine sont fréquentes et peu fiables. Opposition probable de la filière. Priorité donnée à l’attractivité.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si le Parlement fixe lui-même les critères dans une loi | 70 % |  |
| Sinon | 45 % |  |

**Part attribuable à l’IA.** Sans objet.

**Qui.** Opérateurs ; contribuables.

**Quand.** 2027. **Comment.** Décret.

**Conséquences.**
- Positive : Incitation à l’efficacité et à la sobriété en eau.
- Négative : Coût pour les sites anciens.

**Qui peut infléchir.** Ministre chargée de l'IA et du numérique (Anne Le Hénanff) ; Ministre déléguée chargée de l'énergie (Maud Bregeon) ; Ministre de la Transition écologique (Monique Barbut) ; Commission de l'aménagement du territoire et du développement durable du Sénat (Jean-François Longeot) ; Président de France Datacenter (Olivier Micheli).

**Révision.** Ferait monter : Mise en consultation du projet de décret. Ferait baisser : Silence au premier semestre 2027. À surveiller : Journal officiel. Suites du rapport sénatorial n° 949.

**Ce qui manque.** Montant de l’avantage fiscal en jeu.

Preuves du socle : E1979.

#### EVT-RES-B3 — Les fournisseurs d’IA doivent déclarer leur empreinte

**Événement.** L’Arcep adopte l’extension de sa collecte annuelle de données environnementales aux fournisseurs d’IA générative.
- Territoire : France · population : Fournisseurs d’IA générative
- Échéance : avant le 31 décembre 2027 · seuil : décision adoptée
- Critère de constat : Décision publiée de l’Arcep.
- Statut : en consultation · chemins du socle : RES-1

**Situation de référence (données)** : part de l’IA estimée à 13 % de la consommation des centres servant les usages français [REF-RES-PART-IA-FR].

**Estimation Bascule** (2026-11-27) : **65 %**, fourchette de jugement 45 à 80 %, confiance moyenne.

- Point de départ : L’Arcep a déjà étendu sa collecte aux fournisseurs de cloud en 2026 ; la consultation sur l’IA s’est close le 30 septembre 2026.
- Ce qui pousse vers le haut : Pouvoir de collecte déjà exercé. Demande parlementaire.
- Meilleurs arguments contraires : Fournisseurs situés hors de France. Mandat de la présidente de l’Arcep arrivant à son terme. Allégements européens en discussion.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Fournisseurs ; utilisateurs et pouvoirs publics, qui auraient enfin une mesure.

**Quand.** 2027. **Comment.** Décision de collecte.

**Conséquences.**
- Positive : Première mesure publique de l’empreinte de l’IA en France.
- Négative : Charge déclarative.

**Qui peut infléchir.** Présidente de l'Arcep (Laure de La Raudière) ; Fournisseurs de modèles d'IA et intégrateurs ; Ministre chargée de l'IA et du numérique (Anne Le Hénanff).

**Révision.** Ferait monter : Publication d’une synthèse de consultation favorable. Ferait baisser : Report. À surveiller : Décisions de l’Arcep.

Preuves du socle : E77.

#### EVT-RES-B4 — La France reste largement exportatrice d’électricité

**Événement.** Le solde exportateur d’électricité reste supérieur ou égal à 50 TWh.
- Territoire : France · population : Système électrique
- Échéance : année 2030 · seuil : 50 TWh
- Critère de constat : RTE, bilan électrique.
- Statut : observé ; maintien estimé · chemins du socle : RES-1

**Situation de référence (données)** : 92,3 TWh en 2025 [REF-RES-ELEC-FR-EXPORT] ; 95,2 % de production décarbonée [REF-RES-ELEC-FR-DECARB] ; consommation de 451 TWh, environ 6 % sous son niveau de 2014-2019 [REF-RES-ELEC-FR-01].

**Estimation Bascule** (2026-11-27) : **75 %**, fourchette de jugement 60 à 85 %, confiance moyenne.

- Point de départ : Solde record ; la consommation reste inférieure aux niveaux d’avant 2020.
- Ce qui pousse vers le haut : Même au seuil haut, les centres de données ajouteraient moins de 10 TWh.
- Meilleurs arguments contraires : Disponibilité du parc nucléaire. Électrification des transports et de l’industrie si elle accélère.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-RES-RTE-TOT-2030] gestionnaire du réseau de transport, France, 2025-12-23 → 2030 ; 2035 : Consommation totale d’électricité de la France : 510 TWh en 2030 et 580 TWh en 2035 (trajectoire « décarbonation rapide ») — **510** TWh. Type : scénario. Note sur la source : gestionnaire de réseau.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Ensemble des consommateurs.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Marge entre le solde exportateur et une hausse de 8 TWh | 84,3 TWh | calcul Bascule | Ordre de grandeur national ; ne dit rien des contraintes locales. |

**Quand.** Mesure annuelle. **Comment.** Production nucléaire et renouvelable supérieure à une consommation qui stagne.

**Conséquences.**
- Positive : La contrainte nationale d’approvisionnement est peu probable à cet horizon.
- Négative : La contrainte se reporte sur les réseaux locaux.

**Qui peut infléchir.** Président-directeur général d'EDF (Bernard Fontana) ; Présidente du directoire de RTE (Emilie Piette) ; Ministre déléguée chargée de l'énergie (Maud Bregeon).

**Révision.** Ferait monter : Solde 2026 supérieur à 80 TWh. Ferait baisser : Indisponibilités nucléaires comme en 2022. À surveiller : Bilan électrique de RTE.

Preuves du socle : —.

### C. Rationnement ou déplacement

Si la capacité manque ou si les projets ne viennent pas, il faut choisir qui est servi d’abord, ou accepter que le calcul se fasse ailleurs. Chemins du socle : RES-3.

**Les décisions qui orientent ce chemin.** Décisions de priorité prises par le régulateur et le gestionnaire du réseau, et décisions de localisation des opérateurs.

- Arbitrages : Servir dans l’ordre d’arrivée, ou d’abord les projets prêts ; plafonner la part d’un même opérateur. Reprendre les droits réservés et non utilisés. Accepter que les usages français soient servis depuis l’étranger, avec une électricité plus carbonée.
- Qui les prend, avec quelle marge : Commission de régulation de l’énergie : a limité à 20 % des postes la part qu’un même opérateur peut recevoir en premier (février 2026). RTE : propose la règle « premier prêt, premier servi ». Opérateurs : arbitrent entre pays.
- Contraintes : Sécurité juridique des droits déjà attribués. Concurrence entre pays européens pour attirer les sites.
- Personnes affectées qui ne sont pas représentées : Habitants des pays où le calcul est déplacé, et dont l’électricité est plus carbonée. Petits projets locaux évincés par les très grands.

Pouvoir infléchir un chemin n’est ni le soutenir, ni en porter la responsabilité juridique ; un effet négatif n’est pas une faute individuelle.

#### EVT-RES-C1 — Une règle de priorité remplace l’ordre d’arrivée

**Événement.** Le régulateur adopte une règle retirant les droits de raccordement non utilisés ou servant en premier les projets prêts.
- Territoire : France · population : Demandeurs de raccordement au réseau de transport
- Échéance : avant le 31 décembre 2028 · seuil : délibération adoptée
- Critère de constat : Délibération de la Commission de régulation de l’énergie.
- Statut : en consultation ; première mesure adoptée · chemins du socle : RES-3

**Situation de référence (données)** : 14 GW de droits attribués à des centres de données [REF-RES-DC-FR-DROITS] ; 770 MW raccordés [REF-RES-DC-FR-RPT-MW].

**Estimation Bascule** (2026-11-27) : **70 %**, fourchette de jugement 55 à 85 %, confiance moyenne.

- Point de départ : Le régulateur a déjà plafonné à 20 % des postes ce qu’un même opérateur peut obtenir en premier (février 2026) ; RTE consulte sur le « premier prêt, premier servi ».
- Ce qui pousse vers le haut : Écart de un à dix-huit entre droits attribués et puissance raccordée. Autres pays : Texas, Alberta, Irlande ont tous dû fixer des règles.
- Meilleurs arguments contraires : Contentieux des titulaires de droits. Pression pour ne pas décourager les investisseurs.

**Part attribuable à l’IA.** Sans objet.

**Qui.** Projets industriels et petits projets, aujourd’hui derrière les grandes réservations.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Droits attribués rapportés à la puissance raccordée | 18,2 fois | calcul Bascule | Rapport de deux données de RTE. |

**Quand.** 2027-2028. **Comment.** Délibération.

**Conséquences.**
- Positive : Capacité rendue aux projets réels.
- Négative : Insécurité pour les investisseurs.

**Qui peut infléchir.** Présidente de la Commission de régulation de l'énergie (Emmanuelle Wargon) ; Présidente du directoire de RTE (Emilie Piette) ; Ministre déléguée chargée de l'énergie (Maud Bregeon).

**Révision.** Ferait monter : Publication d’un projet de délibération. Ferait baisser : Abandon de la consultation. À surveiller : Délibérations de la Commission de régulation de l’énergie.

Preuves du socle : E1944, E1949, E1953.

#### EVT-RES-C2 — Un très grand projet annoncé est abandonné ou part ailleurs

**Événement.** Au moins un projet de 500 MW ou plus annoncé en France est officiellement abandonné, suspendu sans date ou relocalisé à l’étranger.
- Territoire : France · population : Projets de 500 MW ou plus annoncés depuis 2025
- Échéance : avant fin 2030 · seuil : un projet · conditions : Annonce du porteur ou constat d’une autorité.
- Critère de constat : Communiqué du porteur, réponse ministérielle ou rapport public.
- Statut : non observé · chemins du socle : RES-3

**Situation de référence (données)** : 28,6 GW recherchés par les projets accompagnés [REF-RES-PUISS-RECH] ; 63 sites identifiés [REF-RES-SITES-63].

**Estimation Bascule** (2026-11-27) : **60 %**, fourchette de jugement 40 à 75 %, confiance faible.

- Point de départ : Les annonces de ce type se réalisent rarement en entier ; RTE retient 30 à 60 % de concrétisation dans ses trajectoires.
- Ce qui pousse vers le haut : Plus de vingt gigawatts recherchés pour moins d’un gigawatt raccordé. RTE envisage une trajectoire où les projets partent à l’étranger.
- Meilleurs arguments contraires : Un abandon est rarement annoncé : les projets s’éteignent sans communiqué. Soutien politique fort.

**Probabilités et prévisions publiées par d’autres** (leur événement, pas le nôtre) :
- [PUB-RES-FR-109MDS] gouvernement, France, 2025-02-11 → non précisée (« prochaines années ») : Investissements annoncés pendant le Sommet IA pour des projets d’infrastructures et de déploiement en France — **109** Md€. Type : intention déclarée. Note sur la source : communication gouvernementale d’attractivité.
- [PUB-RES-IEA-HEADW-2030] organisation intergouvernementale, Monde, 2025-04 → 2030 ; 2035 : Consommation mondiale ≈ 670 TWh en 2030 puis plateau ≈ 700 TWh (cas Headwinds : adoption lente, contraintes) — **670** TWh. Type : scénario.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si l’investissement mondial dans l’IA se retourne | 85 % |  |
| Sinon | 45 % |  |

**Part attribuable à l’IA.** Sans objet.

**Qui.** Territoires qui ont réservé du foncier et du réseau.

**Combien.**

| Grandeur | Valeur | Nature | Hypothèses et limites |
|---|---|---|---|
| Puissance recherchée rapportée à la pointe nationale | 32,5 % de la pointe de consommation | calcul Bascule | Puissance souhaitée par les porteurs, pas puissance qui sera appelée. |

**Quand.** 2027-2030. **Comment.** Décision d’investisseur.

**Conséquences.**
- Positive : Capacité libérée.
- Négative : Foncier et réseau immobilisés pour rien ; recettes attendues perdues.

**Qui peut infléchir.** Fonds souverains et investisseurs étrangers des annonces de 2025 ; Campus IA ; Microsoft ; Autres opérateurs et développeurs de centres de données ; Directeur général de Bpifrance (Nicolas Dufourcq).

**Révision.** Ferait monter : Report d’un calendrier de plus de deux ans. Ferait baisser : Mise en service à l’heure du premier grand site. À surveiller : Communiqués des porteurs. Questions parlementaires.

**Ce qui manque.** Suivi public des annonces de 2025.

Preuves du socle : E57, E55.

#### EVT-RES-C3 — Un moratoire ou un plafond national est décidé

**Événement.** Une loi ou un décret instaure un moratoire ou un plafond national sur les nouveaux centres de données.
- Territoire : France · population : Nouveaux centres de données
- Échéance : avant fin 2030 · seuil : texte publié
- Critère de constat : Journal officiel.
- Statut : non observé · chemins du socle : RES-3

**Situation de référence (données)** : Irlande : 22 % de l’électricité [REF-RES-DC-IE-PART].

**Estimation Bascule** (2026-11-27) : **5 %**, fourchette de jugement 5 à 15 %, confiance moyenne.

- Point de départ : Aucun pays européen n’a adopté de moratoire national durable ; l’Irlande l’a écarté, les Pays-Bas ont encadré les seuls très grands sites.
- Ce qui pousse vers le haut : Contestation locale croissante.
- Meilleurs arguments contraires : Politique nationale d’attraction. Excédent d’électricité. Proposition européenne visant à tripler la capacité.

**Selon les choix** (probabilités conditionnelles, estimations Bascule) :

| Condition | Probabilité | Remarque |
|---|---|---|
| Si la part des centres de données dépassait 5 % de la consommation nationale | 15 % |  |

**Part attribuable à l’IA.** Sans objet.

**Qui.** Opérateurs ; territoires.

**Quand.** Pas avant 2028. **Comment.** Loi.

**Conséquences.**
- Positive : Temps pour planifier.
- Négative : Déplacement du calcul vers des pays à l’électricité plus carbonée.

**Qui peut infléchir.** Premier ministre (Sébastien Lecornu) ; Présidente de la commission du développement durable et de l'aménagement du territoire de l'Assemblée nationale (Sandrine Le Feur) ; Commission de l'aménagement du territoire et du développement durable du Sénat (Jean-François Longeot) ; Auteurs de textes et de questions parlementaires sur les centres de données (David Ros).

**Révision.** Ferait monter : Proposition de loi inscrite à l’ordre du jour. Ferait baisser : Adoption du règlement européen visant à tripler la capacité. À surveiller : Travaux parlementaires.

Preuves du socle : E1960.

## 6. Conséquences par groupe

Aucune note globale : un même chemin améliore la situation d’un groupe et dégrade celle d’un autre.

| Groupe | Si la pression domine (A) | Si l’efficacité domine (B) | Si le rationnement ou le déplacement domine (C) |
|---|---|---|---|
| Riverains et communes d’accueil | Nuisances, foncier consommé, peu d’emplois permanents | Sites moins gourmands en eau et en énergie | Moins de projets ; recettes attendues perdues |
| Agriculteurs | Terres artificialisées | Peu d’effet | Terres préservées si le projet part |
| Autres demandeurs de raccordement | Évincés par les grandes réservations | Capacité mieux utilisée | Servis plus vite si les droits dormants sont repris |
| Consommateurs d’électricité | Coûts de réseau partagés | Moindre besoin de renforcement | Peu d’effet |
| Opérateurs et investisseurs | Retards, contentieux | Coûts d’exploitation réduits, obligations déclaratives | Insécurité sur les droits acquis |
| Climat | Émissions en hausse mais faibles par kWh | Émissions contenues | Émissions plus élevées si le calcul part vers une électricité carbonée |

## 7. Acteurs : qui peut infléchir quoi

Titulaires vérifiés le 27/11/2026 sur une source officielle ou institutionnelle. La capacité d’agir n’est ni un soutien à un chemin, ni une responsabilité juridique. Détail, sources et actes dans `donnees/acteurs.csv`.

| Rôle | Titulaire | Levier réel et contraintes | Acte ou décision documenté | Chemins |
|---|---|---|---|---|
| Présidente du directoire de RTE | Emilie Piette | Instruit et ordonne les raccordements au réseau de transport ; propose les règles de file d’attente. | Consultation sur le « premier prêt, premier servi » ; création de capacités mutualisées (550 MW près de Marseille, 72,7 millions d’euros). | Tronc, A, C |
| Présidente de la Commission de régulation de l'énergie | Emmanuelle Wargon | Fixe les règles de raccordement et les tarifs de réseau. | Délibération du 4 février 2026 : au plus 20 % des postes proposés en premier à un même opérateur. | C |
| Ministre déléguée chargée de l'énergie | Maud Bregeon | Politique énergétique, programmation, tutelle. | Aucun acte propre aux centres de données relevé. | Tronc, B |
| Ministre chargée de l'IA et du numérique | Anne Le Hénanff | Attraction des projets, sites « clés en main », décret d’éco-conditionnalité. | Promesse du 9 novembre 2026 d’une parution « prochaine » du décret attendu depuis 2021. | Tronc, B |
| Préfets de département | non vérifié | Autorisation environnementale ; mise en compatibilité des documents d’urbanisme. | Arrêtés du 29 juillet 2026 autorisant un site de plusieurs centaines de mégawatts (non lus). | Tronc, A |
| Maires et intercommunalités d'implantation | Fabian Jordan | Permis de construire et urbanisme ; marge réduite si le projet est d’intérêt national majeur. | Permis retiré par un nouveau maire le 12 juin 2026, retrait confirmé en référé ; avis favorable d’une agglomération à un projet de 36 hectares, vœu de sursis rejeté. | A |
| Juridictions | non vérifié | Contrôlent la légalité des autorisations. | Suspension d’un permis faute d’étude d’impact (10 juillet 2026) ; pourvoi annoncé. | A |
| Présidente de l'Arcep | Laure de La Raudière | Collecte annuelle de données environnementales ; pas de pouvoir de limitation. | Extension de la collecte au cloud en 2026 ; consultation sur l’IA générative close le 30 septembre 2026. | B |
| Président-directeur général d'EDF | Bernard Fontana | Production ; offres de sites et de contrats aux centres de données. | Aucun contrat signé retrouvé. | Tronc |
| Commission de l'aménagement du territoire et du développement durable du Sénat | Jean-François Longeot | Rapports et propositions de loi. | Rapport n° 949 du 16 septembre 2026 demandant le décret et l’encadrement de l’implantation. | B, C |
| Campus IA | non vérifié | Décision d’investissement et calendrier du plus grand projet. | 700 MW contractualisés avec RTE ; société commune entre un fonds étranger, un fabricant de puces, un éditeur français et la banque publique d’investissement. | Tronc, C |
| Associations et collectifs requérants ou contributeurs | non vérifié | Recours contentieux, contributions aux concertations. | Requérantes dans la suspension du 10 juillet 2026. | A |
| Commissaire européen à l'énergie et au logement | Dan Jørgensen | Initiative législative européenne sur l’énergie des centres de données. | Proposition de règlement du 3 juin 2026 visant à tripler la capacité européenne ; non adoptée. | Tronc |

Non vérifiés sur source officielle, donc non nommés : direction générale des entreprises, Ademe, Caisse des dépôts, préfets, dirigeants des sociétés de projet ; le ministre chargé de l’industrie n’est attesté que par le décret de février 2026.

## 8. Les choix qui déplacent le plus les probabilités

| Choix | Événement | Sans ce choix | Avec ce choix | Qui décide |
|---|---|---|---|---|
| Procédures accélérées et sites « clés en main » maintenus (probabilité d’atteindre 8 TWh) | EVT-RES-T1 La consommation des centres de données augmente fortement | 20 % | 40 % | Gouvernement, préfets |
| Qualification des grands projets en projets d’intérêt national majeur | EVT-RES-A1 Les projets sont contestés et bloqués localement | 85 % | 60 % | Gouvernement |
| Reprise des droits de raccordement non utilisés | EVT-RES-A2 Une zone du réseau est déclarée saturée | 45 % | 25 % | Commission de régulation de l’énergie, RTE |
| Critères d’efficacité et d’eau fixés directement par la loi | EVT-RES-B2 L’avantage fiscal est enfin conditionné à l’efficacité et à l’eau | 45 % | 70 % | Parlement |
| Parution du décret conditionnant l’avantage fiscal à l’usage de l’eau | EVT-RES-A3 Les prélèvements d’eau doublent presque | 35 % | 20 % | Gouvernement |

Ces écarts sont des estimations Bascule de confiance faible. Aucune de ces évolutions n’est automatique : un site suppose une décision d’investir, une décision de raccorder, une autorisation et un permis ; un blocage suppose un recours ou un retrait. Les décisions d’investissement se prennent en partie hors de France, et celles qui pèsent sur les riverains se prennent pour une part hors des communes quand l’État qualifie un projet d’intérêt national.

## 9. Ce que d’autres ont estimé

| Code | Qui | Événement de l’auteur | Territoire | Échéance | Valeur | Type |
|---|---|---|---|---|---|---|
| PUB-RES-RTE-DC-2035-RAPIDE | gestionnaire du réseau de transport | Consommation des centres de données sur sites dédiés atteint près de 32 TWh en 2035 (trajectoire « décarbonation rapide ») | France | 2035 | 32 TWh | scénario |
| PUB-RES-RTE-DC-2035-LENTE | gestionnaire du réseau de transport | Consommation des centres de données sur sites dédiés atteint 21 TWh en 2035 (trajectoire « décarbonation lente ») | France | 2035 | 21 TWh | scénario |
| PUB-RES-ADEME-2035-TEND | bureau d’études mandaté par l’agence publique | Consommation d’électricité des centres de données situés en France en 2035, scénario « Tendanciel » | France (centres situés en | 2035 | 36.73 TWh | scénario |
| PUB-RES-ADEME-2035-FRUG | bureau d’études mandaté par l’agence publique | Consommation d’électricité des centres de données situés en France en 2035, scénario « Génération Frugale » | France (centres situés en | 2035 | 11.58 TWh | scénario |
| PUB-RES-ADEME-2035-TOTAL | bureau d’études | Consommation d’électricité des centres de données pour les usages français, y compris centres à l’étranger, en 2035 (Tendanciel) | France (usages) | 2035 | 105.25 TWh | scénario |
| PUB-RES-SHIFT-FR-2030 | association (think tank) | Consommation des centres de données en France en 2030 dans le scénario « nouveau tendanciel » | France | 2030 | 18.9 TWh | scénario |
| PUB-RES-IEA-BASE-2030 | organisation intergouvernementale | Consommation mondiale d’électricité des centres de données ≈ 945 TWh en 2030 (cas de base) | Monde | 2030 | 945 TWh | projection de modèle |
| PUB-RES-IEA-HEADW-2030 | organisation intergouvernementale | Consommation mondiale ≈ 670 TWh en 2030 puis plateau ≈ 700 TWh (cas Headwinds : adoption lente, contraintes) | Monde | 2030 ; 2035 | 670 TWh | scénario |
| PUB-RES-IEA-LIFTOFF-2030 | organisation intergouvernementale | Consommation mondiale des centres de données > 1 260 TWh en 2030 (cas Lift-Off : adoption forte, peu de contraintes locales) | Monde | 2030 | 1260 TWh | scénario |
| PUB-RES-IEA-EVITE-2035 | organisation intergouvernementale | Réductions d’émissions si les applications d’IA existantes étaient largement adoptées ≈ 5 % des émissions liées à l’énergie en 2035 | Monde | 2035 | 5 % des émissions liées à l | scénario |
| PUB-RES-EIRGRID-IE-2034 | gestionnaire de réseau irlandais | Demande des centres de données en Irlande de 9,4 TWh (2025) à 14,6 TWh (2034), soit 31 % de la demande nationale | Irlande | 2034 | 14.6 TWh | prévision ponctuelle |
| PUB-RES-JLARC-FACTURE-2040 | organe d’évaluation parlementaire et consultant | Hausse des coûts de production et transport pour un client résidentiel type de Dominion : +14 à +37 $ par mois (dollars constants) en 2040 | Virginie | 2040 | 14 $ par mois | projection de modèle |
| PUB-RES-FR-109MDS | gouvernement | Investissements annoncés pendant le Sommet IA pour des projets d’infrastructures et de déploiement en France | France | non précisée (« prochaines ann | 109 Md€ | intention déclarée |

Ces publications sont des scénarios et des projections, presque jamais des probabilités : aucune n’attribue de vraisemblance à ses trajectoires. Les estimations Bascule portent sur des seuils situés entre ces trajectoires.

## 10. Limites

- **Estimations non calibrées, d’un seul estimateur**, qui est un modèle d’IA développé par une entreprise du secteur. Aucun expert, acteur ni lecteur ne les a relues. Le registre `donnees/estimations_registre.csv` permettra de les confronter aux résultats.
- **Quatre périmètres** pour la consommation française (1, 4,3, 6 et 10 TWh) : les seuils du dossier portent sur le seul périmètre statistique officiel.
- **Projections passées** : elles ont surestimé la consommation des années 2010 ; les périmètres ont changé depuis.
- **Non lus** : les arrêtés d’autorisation du plus grand site, l’avis de l’autorité environnementale régionale, les contrats d’électricité.
- **Sources intéressées** signalées : rapports d’entreprises, fédération professionnelle, banque d’affaires, organisme militant.
- **Données inexistantes** : eau par mois et par bassin, consommation par modèle, suivi des investissements annoncés, mesure de l’effet rebond.
- Contrôles de la session principale : chiffres de RTE, de l’Arcep, de l’Ademe et de la statistique irlandaise relus dans les pièces ; calendrier du grand site, délibération du régulateur, rapport sénatorial et ordonnance de référé relus.
- **Simulations** : les calculs marqués « hypothèse » donnent des ordres de grandeur conditionnels. Aucun n’est une prévision.
