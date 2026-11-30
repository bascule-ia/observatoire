# Bloc B4 : acteurs et représentation des personnes affectées

Lot du 29 novembre 2026, préparé pour Clément. Ma lecture n'est pas une validation indépendante de ce que d'autres modèles Claude ont produit : deux agents Claude ont fait la recherche, et Claude Opus a contrôlé les passages. Ce sont des propositions : rien n'est appliqué. Aucun nom de personne n'est ajouté ; les fonctions sont décrites par leur rôle seul.

**Ce qui revient à Clément.** Ce lot ne tranche pas l'adoption de la formulation « représentation instituée existante ; sa participation à la décision en cause n'est pas établie ».

## 1. Les 4 pages officielles non lues (`B4a-familles.csv`)

Pour chaque famille, le fichier donne la ligne reçue telle quelle et la mise à jour proposée, avec la page, sa date, le passage et son SHA-256.

| Famille | Ce que disent les pages officielles |
|---|---|
| Fonction publique | Tous les agents publics relèvent d'un comité social. Les représentants du personnel y sont élus pour 4 ans par tous les agents, quel que soit leur statut. |
| Associations agréées de protection de l'environnement | Elles siègent dans des instances consultatives nationales et régionales et peuvent exercer des recours ; certaines instances exigent en plus une habilitation. Aucune de ces instances ne porte sur la décision d'implanter un site. |
| Défenseur des enfants | C'est une voie de recours et un rôle de promotion des droits, pas une représentation. Le collège chargé des droits de l'enfant est affiché « En attente des nominations ». |
| Associations d'actionnaires | Seule la commission consultative Épargnants de l'AMF est établie, et ses membres sont nommés par le Collège de l'AMF. L'article L452-1 du code monétaire et financier n'a pas été lu : Légifrance a répondu 403, et rien n'a été contourné. |

## 2. Les 15 lignes de famille non reconnue

Une famille est proposée pour chacune des 15 lignes, avec sa justification :

- Les lignes 564 et 566 relèvent des agents publics, avec une représentation instituée.
- Deux nouvelles familles sont proposées, justifiées dans le fichier : « Entreprises et organisations clientes (personnes morales) » et « Professions réglementées à ordre ».

## 3. Les 388 lignes « à nuancer » (`B4a-lignes.csv`)

Les lignes ont été relues par motif : elles forment 191 combinaisons de familles.

| Verdict | Lignes |
|---|---|
| Rattachement correct | 188 |
| À corriger | 179 |
| Groupe sans représentation en France | 16 |
| Représentation complète | 5 |

**Les erreurs reviennent par motif :**
- « dépendant » est lu comme une question d'âge ;
- « riverains » est attribué aux intérimaires, aux sites et aux collectivités ;
- « candidats » est lu comme candidats à l'embauche ;
- les « petits porteurs de projets » sont pris pour des actionnaires ;
- des allocataires sont classés comme consommateurs.

**Les 16 groupes sans représentation en France** sont des salariés offshore, des mineurs ou des utilisateurs américains et italiens, et des pays tiers rattachés à tort aux citoyens.

## 4. Pouvoir, fonction, levier et contraintes (`B4b.csv`, 192 lignes)

**D'où vient le chiffre de 157.** La règle de sélection écrite dans la consigne ne donne pas 157 événements. Ce chiffre correspond à la liste des « événements sans fiche de conséquence » de la clôture du 29 novembre (`consequences-157/INSTRUCTION-157.csv`). Parmi ces 157 événements, 100 ont une lacune signalée et 57 portent la mention « aucune relevée ».

**Contenu du fichier :**
- les 157 événements ;
- 31 autres événements du référentiel qui ont une lacune, marqués comme tels en remarque ;
- 4 lignes EVT-TR-A à EVT-TR-D, notées « non établi » : ces identifiants figurent dans la synthèse des acteurs mais pas dans le référentiel.

**Statut des lignes :**

| Statut | Lignes |
|---|---|
| Jugement de l'auteur | 84 |
| Mesure citée | 59 |
| Non établi | 49 |

Dans 83 lignes, la fonction est « décisions décentralisées, sans décideur unique », surtout pour les indicateurs statistiques.

**Cas notables :**
- **EVP-PJ1-E1** : la synthèse dit qu'aucun détenteur de pouvoir n'est listé. Or le Conseil national des barreaux a un pouvoir normatif.
- **EVP-PD1-E1** : l'étude de l'AMF semble déjà publiée (communiqué du 24/11/2026), ce qui reste à confirmer. Si c'est le cas, l'événement est survenu.
- **EVT-RES-B2** : le décret prévu par la loi n'est toujours pas pris. Le rapport sénatorial n° 949 relève son absence « plus de quatre ans plus tard ».
- **EVT-FIN-A1** : l'application aux systèmes à haut risque est reportée au 2 décembre 2027 par le règlement omnibus 2026/1744, connu par des sources secondaires.

## Contrôles

- Les 265 passages cités sont retrouvés dans les pièces jointes.
- Dans `B4b.csv`, les noms présents dans les titres de sources sont remplacés par « [nom retiré] ».
- Un nom d'économiste subsiste dans le nom d'un fichier local, gardé pour la traçabilité. Ce n'est pas un titulaire de fonction.

Pour rejouer les contrôles :

```bash
python3 -I rejouer.py
```

## Ce qui reste

- **Accès refusés, non contournés :** Légifrance (403), page des missions de l'ACPR (403), EUR-Lex (défi anti-robot), vie-publique.fr (pages vides).
- **Recours non sourcés :** les recours devant la Cour de justice de l'Union européenne et plusieurs autres voies de recours sont notés « non sourcé ici ».
- **Instances non recherchées :** celles des militaires, des avocats et des salariés des TPE. Elles sont notées « non documenté ».
