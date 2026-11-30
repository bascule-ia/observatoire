# Bloc B1 : les 119 chemins sans événement propre

Lot du 29 novembre 2026, pour Clément. Il couvre :
- les 21 critères de constat insuffisants (`B1a.csv`) ;
- les 4 seuils encore ouverts (`B1a.csv`) ;
- les 41 chemins « à approfondir » (`B1b.csv`).

**Indépendance.** Ce lot n'est pas une validation indépendante de ce que d'autres modèles Claude ont produit. Deux agents Claude ont fait la recherche, et Claude Opus a contrôlé les passages. Ce sont des propositions : rien n'est appliqué. La base de travail est la version 5 des chemins, que j'ai livrée plus tôt.

**Estimations.** Aucune estimation n'a été faite. L'étape 5 du mandat attend la relecture de Clément. Les changements proposés de seuil ou de statut rendent caduques les estimations déjà attachées à deux chemins, rh-2 et commercial-1 ; elles sont à refaire après cette relecture.

**Déjà livré, à ne pas refaire.** Le point 2 de B1, les 9 événements « un cas », a été traité dans `Bascule-IA-ANTECEDENTS-9-EVENEMENTS-2026-11-29.zip` (SHA-256 3fbce225…) et appliqué dans la version 5 (SHA-256 3e18ea0b…).

## 1. Les 21 critères de constat insuffisants

- **12 critères tenables sont proposés, dont 5 avec réserve.** Pour chacun, le lot vérifie que la source publie bien le champ, avec passage et fichier.
- **9 critères sont déclarés « sans indicateur honnête » :**
  - direction-1:delegation ;
  - direction-5:assistance ;
  - achats-3:delegation ;
  - service-client-2:sans_ia et service-client-2:delegation ;
  - informatique-1:sans_ia, informatique-1:assistance et informatique-1:delegation ;
  - administration-3:assistance.

  Pour 4 de ces 9 critères, une série de repli ou un critère corrigé est proposé.
- **direction-3.** Le baromètre Cegos, qui porte sur 60 DRH, serait remplacé par l'enquête complémentaire BMO de France Travail : en 2026, 22 % des établissements qui utilisent l'IA ont formé leurs salariés.
- **rh-1 (accords d'entreprise).** Le relecteur propose de ne compter que les accords codés 071, sur le stock complet de la base. Le choix de la règle change le résultat : voir A2, point 5, avec 23 ou 21 accords selon la règle.
- **service-client-1.** Le chiffre de 54 % porte sur les 227 clients qui ont renoncé à contacter le service, pas sur l'ensemble des clients. L'événement est à réécrire.
- **achats-1:sans_ia.** Le seuil de 3 000 signataires de la charte semble déjà atteint fin septembre 2025, selon un signataire. La page officielle a refusé l'accès. Si c'est confirmé, l'événement est survenu avant l'estimation.

## 2. Les 4 seuils ouverts

Ce sont les 4 chemins qui portent le champ `seuil_fixe_le`. Aucune probabilité n'est attachée à ces propositions.

| Chemin | Proposition | Fondement |
|---|---|---|
| direction-4:sans_ia | 45 % maintenu | Prolongement de la tendance Eurostat E_DA, qui donne 44,6 % |
| informatique-3:assistance | 6 % maintenu | Prolongement de la tendance E_AI_PITS, qui donne 6,0 % |
| commercial-1:assistance | 11 % au lieu de 10 % | 10 % est sous la tendance, à 10,8 %. Le critère est aussi corrigé : la valeur lue porte sur les services hors finance, pas sur le commerce |
| rh-2:sans_ia | 22 000 recrutements par simulation en 2027 | 21 340 en 2025, soit +1,2 % par an selon France Travail. L'événement de mesurabilité devient un seuil chiffré |

## 3. Les 41 chemins « à approfondir »

**Statut proposé :**

| Statut | Chemins |
|---|---|
| défini, à estimer après la relecture de Clément | 7 |
| événement de mesurabilité | 2 |
| sans indicateur honnête | 14 |
| reste à approfondir, avec ce qui manque écrit à chaque ligne | 18 |

**Nature du lien entre la pratique et l'événement :**
- 12 liens directs, dont 2 formulés à l'envers et 1 conditionnel ;
- 15 liens indirects ;
- 14 événements qui observent un autre objet que la pratique.

**Sources de constat :** 31 sont vérifiées, 8 ne le sont pas, et 2 ont refusé l'accès.

**Cas notables :**
- **Omnibus (juridique-1:sans_ia).** Le volet IA du règlement (UE) 2026/1744 serait déjà publié, au JOUE du 24/07/2026. L'événement serait donc survenu avant la fenêtre, et il porte sur un autre objet. Cette information n'est connue que par des commentaires de cabinets d'avocats : EUR-Lex a renvoyé une réponse vide.
- **Baromètre Tissot.** C'est la 9e édition, sur plus de 600 professionnels des RH. La pièce contredit la relecture précédente, qui parlait d'« une seule édition ».
- **Antécédents voisins relevés :**
  - Albert n'est pas généralisé « dans sa forme actuelle » (janvier 2026) ;
  - deux arrêts de la cour d'appel de Paris du 21/05/2026 confirment des suspensions d'outils d'IA pour défaut de consultation du CSE. Ils ne sont connus que par la presse et sont déjà hors définition en version 5 ;
  - recommandations ANSSI-BSI du 04/10/2024 ;
  - recours de la CNAF pendant au Conseil d'État (n° 498440).

## Contrôles

Sur 72 passages cités, 66 sont retrouvés automatiquement dans les pièces jointes. Opus a vérifié les 6 autres à la main :
- deux sont des mentions « aucune », qui ne sont pas des passages ;
- un est un recalcul ;
- trois sont confirmés à l'œil : deux PDF en colonnes (Défenseur des droits, DITP) et un mot abrégé dans un article de presse.

Pour rejouer les contrôles :

```bash
python3 -I rejouer.py
```

## Ce qui reste

- **Accès refusés, non contournés :** Médiateur des entreprises (Cloudflare), ANSSI (Incapsula), DirectIndustry (403), EUR-Lex (réponse vide).
- **Bases de décisions non interrogées :** Judilibre, CNIL, Défenseur des droits, jury de déontologie publicitaire. Les antécédents de 5 chemins à cas unique restent donc non vérifiés.
- **Documents non lus :** le rapport AgileBuyer–CNA, le rapport complet du baromètre du CNB, les microdonnées Stack Overflow et le stock complet de la base ACCO (59 Go).
- **Relecture de Clément**, puis estimation des chemins définis (étape 5).
