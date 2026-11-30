# Des fuites de données de plus en plus massives alimentent des fraudes par usurpation et des hameçonnages personnalisés visant assurés, allocataires et clients.

_TH-STABILITE-C3 — lecture déléguée du 28 novembre (autre modèle du même fournisseur ; non indépendante)_

| Rubrique | Contenu |
|---|---|
| Thématique | TH-STABILITE |
| Événement(s) | EVT-STA-B3 |
| Chemin | BR-STA-B |
| Pourquoi ce choix | Choisie parce que les fuites de données touchent déjà des bases nationales entières, que leurs effets (fraudes, usurpations) se prolongent bien après l'incident, et que le rôle de l'IA dans leur exploitation est incertain. |
| Mécanisme | Des comptes aux droits trop larges, l'ingénierie sociale et les prestataires ouvrent l'accès à de grandes bases ; les données volées sont revendues et réutilisées pour personnaliser des escroqueries. L'IA peut faciliter cette personnalisation, mais les campagnes de masse entièrement pilotées par IA ne sont pas attestées. |
| Personnes touchées | Personnes dont les données sont détenues par de grands organismes : demandeurs d'emploi, assurés, allocataires, clients. |
| Bénéficiaires | Aucun bénéficiaire légitime ; les auteurs de fraude. |
| Personnes pénalisées | Personnes dont les données ont fui, exposées à des fraudes pendant une durée indéterminée ; organismes sanctionnés. |
| Ampleur | non établie |
| Nature du chiffre | aucune mesure |
| Comparaison | 6 167 violations de données notifiées à l'autorité en 2025, dont une sur deux relève d'un piratage ; 196 incidents d'exfiltration traités par l'agence nationale en 2025 contre 130 en 2024 ; dans le cas d'un grand organisme public, accès aux données de l'ensemble des inscrits des 20 dernières années. |
| Formule et hypothèses | Hausse des exfiltrations traitées : 196 / 130 − 1 = environ 51 % (calcul). Le seuil de 7 500 notifications supposerait une hausse d'environ 22 % par rapport à 2025 (calcul). Ces nombres comptent des incidents, pas des personnes ni des fraudes. |
| Part attribuable à l’IA | Inconnue : la personnalisation accrue des escroqueries est une perspective du dispositif public d'assistance, sans attribution mesurée à l'IA. |
| Horizon de l’événement | Année 2027. |
| Début des effets | Dès la fuite, puis lors de chaque réutilisation des données. |
| Durée des effets | inconnue |
| Réversibilité | Faible : des données comme le numéro de sécurité sociale ou l'adresse ne peuvent pas être changées facilement une fois diffusées. |
| Limites | Les notifications comptent des incidents, pas des personnes ni des préjudices ; les attaques non signalées échappent aux chiffres ; le lien entre fuite et fraude est qualifié de probable par la source. |
| Ce qui reste inconnu | Nombre de personnes touchées ; montant des fraudes issues des fuites ; part de l'IA dans la personnalisation des escroqueries. |

## Statut de chaque énoncé

- *constat* — 6 167 violations de données ont été notifiées à l'autorité de protection des données en 2025 ; une sur deux relève d'un piratage.
- *constat* — Selon l'autorité, les violations sont de plus en plus massives et impliquent souvent des prestataires.
- *constat* — Lors d'une intrusion en 2024, des attaquants ont accédé aux données de l'ensemble des inscrits d'un grand organisme public des 20 dernières années, dont des numéros de sécurité sociale.
- *constat* — Des escroqueries de 2025 utilisaient des informations personnelles et bancaires provenant probablement de violations de données.
- *effet possible* — L'IA pourrait rendre ces escroqueries mieux personnalisées et plus nombreuses.

## Acteurs et leviers

| Acteur | Type | Levier | Contraintes |
|---|---|---|---|
| Présidente de la CNIL (ACT-CNIL) | pouvoir formel | Contrôles, sanctions, injonctions sous astreinte. | Les sanctions interviennent après l'incident. |
| Directeur général de France Travail (ACT-FT) | responsabilité juridique | Sécurité de la base des demandeurs d'emploi (authentification, habilitations). | Sanctionné en janvier 2026 ; mesures correctives en cours. |
| Directeur général de l'ANSSI (qualification SecNumCloud, NIS 2) (ACT-ANSSI) | influence | Traitement des incidents d'exfiltration. | Ne voit que les incidents signalés. |
| GIP ACYMA – Cybermalveillance.gouv.fr (assistance aux victimes, 17Cyber) (ACT-STA-CYBERMALV) | influence | Assistance aux victimes, prévention. | Pas de pouvoir contraignant. |
| Allocataires et usagers d'une base nationale compromise ou d'un service en panne (demandeurs d'emploi, assurés) (ACT-STA-USAGERS-DONNEES) | personnes concernées sans représentation | Plainte, action en responsabilité. | Faible ; aucune représentation dans les choix de sécurité des organismes. |

## Passages (présence contrôlée par programme)

- « Parmi les 6 167 violations de données notifiées à la CNIL, 1 incident sur 2 déclaré en 2025 relève d’un piratage » — cnil_rapport_annuel_2025.txt, ligne 231 — présent : oui — Nombre de notifications en 2025 et part des piratages.
- « les violations sont de plus en plus massives ; elles impliquent souvent des prestataires. » — cnil_rapport_annuel_2025.txt, ligne 235 — présent : oui — Tendance qualitative relevée par l'autorité.
- « In 2025, 196 incidents involving data exfiltra- » — anssi_panorama2025.txt, ligne 733 — présent : oui — 196 exfiltrations traitées par l'agence en 2025.
- « to ANSSI. In comparison, 130 incidents of this type » — anssi_panorama2025.txt, ligne 735 — présent : oui — 130 en 2024 : hausse d'environ la moitié.
- « les attaquants ont accédé aux données de l’ensemble des personnes inscrites, ou qui l’ont été au cours des 20 dernières années » — cnil_sanction_francetravail.txt, ligne 95 — présent : oui — Une seule intrusion a exposé une base nationale entière.
- « la CNIL a sanctionné FRANCE TRAVAIL (anciennement Pôle Emploi) d’une amende de 5 millions d’euros » — cnil_sanction_francetravail.txt, ligne 88 — présent : oui — Sanction pour insuffisance des mesures de sécurité.
- « de piratages de compte, d’usurpations d’identité ou d’autres tentatives d’arnaques, probablement » — vp_302708_cybermalveillance_ra2025.txt, ligne 1810 — présent : oui — Perspective 2026 du dispositif public : usurpations et arnaques probablement mieux personnalisées.
- « pilotées par IA ne sont pas attestées » — vp_302708_cybermalveillance_ra2025.txt, ligne 1800 — présent : oui — Les campagnes de masse entièrement pilotées par IA ne sont pas attestées.
- « et bancaires (IBAN/BIC) des destinataires. Il est probable que ces informations provenaient de » — vp_302708_cybermalveillance_ra2025.txt, ligne 2217 — présent : oui — Lien probable entre fuites de données et escroqueries personnalisées observées en 2025.

## Pour le lecteur

Plus de six mille fuites de données ont été signalées en 2025 en France, et certaines ont touché des bases nationales entières. Ces données servent ensuite à des arnaques plus ciblées, dont on ne connaît ni le nombre de victimes ni la durée.
