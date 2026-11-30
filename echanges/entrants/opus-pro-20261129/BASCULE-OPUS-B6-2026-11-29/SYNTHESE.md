# Bloc B6 : le rejet de l'IA, une hypothèse de Clément

Lot du 29 novembre 2026, pour Clément. Ma lecture n'est pas une validation indépendante de ce que d'autres modèles Claude ont produit : un agent Claude a fait la recherche, et Claude Opus a contrôlé les passages. Rien n'est appliqué, et il n'y a **aucune probabilité**.

**Hypothèse de Clément.** Une montée du rejet de l'IA et des robots traverserait tous les scénarios. Elle s'aggraverait si personne ne la prend en charge : après la mise en concurrence des populations par la mondialisation, viendrait la population mondiale face à l'IA.

## Ce qui est livré

Le fichier `B6.json` contient :
- 19 signaux mesurés et datés : 6 vont dans le sens de l'hypothèse, 11 sont ambigus, 2 vont contre ;
- 7 contre-signaux ;
- 10 acteurs, décrits par leur rôle seul ;
- 11 limites et 9 points non mesurés.

Chaque signal donne la source, la population, la date, la mesure exacte, le passage, le fichier, la nature de la source et le territoire.

## Ce qui est mesuré

### Sondages répétés

- **France, Odoxa** : l'IA est perçue comme une menace par 47 % des personnes interrogées en 2017 et 59 % en février 2026. La formulation diffère d'une vague à l'autre. En 2026, 66 % des ouvriers la voient comme une menace, contre 34 % des cadres.
- **France, Ipsos** : la part des personnes que les produits utilisant l'IA rendent nerveuses est stable, à 52, 49 puis 50 % de 2023 à 2025.
- **France, CRÉDOC** : 52 % de méfiants, mais les confiants gagnent 5 points en un an.
- **Union européenne, Eurobaromètre 554** : la vision positive des robots et de l'IA au travail est stable depuis 2017, à 62 % (+1). La crainte pour l'emploi recule. La France est parmi les pays les plus réticents, à 53 %.
- **États-Unis, Pew** : la part des « plus inquiets qu'enthousiastes » passe de 37 % à 38 %, puis 52 % et 50 % : une hausse, puis un plateau.

### Contestations locales des centres de données

| Lieu | Ce qui s'est passé | Motif retenu |
|---|---|---|
| Le Bourget | Pétition de plus de 18 000 signatures, permis retiré | — |
| Alixan | Permis suspendu | urbanisme ou environnement |
| Petit-Landau | Vœu d'élus rejeté, par 10 voix contre 75 | — |

Ailleurs :
- **Europe** : les journées d'action Stop Dirty Data Centres des 6 et 7 novembre 2026 réunissent plus de 100 organisations dans 15 pays.
- **États-Unis** : l'observatoire Data Center Watch recense des projets bloqués ou retardés par l'opposition locale, en série trimestrielle.

### Conflits sociaux

- **États-Unis** : l'accord des scénaristes (WGA) de 2023 encadre l'IA, après leur grève.
- **France Télévisions** : le CSE central a obtenu en justice la suspension d'un outil d'IA.
- **Comédiens de doublage** : ils ont adressé des mises en demeure contre le clonage de voix.

### Votes

- **France** : un amendement au projet de loi de finances 2027 propose une contribution de 1 % sur les dépenses de robots et d'IA.
- **États-Unis** : le Sénat a supprimé, par 99 voix contre 1, le moratoire sur les lois des États.
- **France** : la commission des affaires économiques du Sénat a rejeté une proposition de loi d'encadrement des centres de données.

### Sabotage

- Des robotaxis Waymo ont été incendiés à Los Angeles. Le contexte était celui des manifestations contre les raids d'immigration : ce n'est pas un rejet de l'IA établi.

## Ce qui ne soutient pas l'hypothèse

- **L'adoption progresse vite** : CRÉDOC, de 20 % à 48 % d'utilisateurs ; Insee, 18 % des entreprises, trois fois plus qu'en 2023.
- **Les jugements ne parlent pas d'IA.** Les tribunaux motivent leurs décisions par l'urbanisme ou l'environnement. Aucune source ne mesure la part du rejet de l'IA dans ces oppositions.
- **Le doublage** : selon le ministère, la baisse d'emploi n'est « pas encore » due à l'IA.

## Limites et points non documentés

- Les formulations des sondages diffèrent entre les vagues, ce qui gêne la comparaison dans le temps.
- Il n'existe pas de recensement des grèves liées à l'IA, ni des sabotages, ni des participants aux journées d'action. Ces trois points sont non documentés.
- Les pages SAG-AFTRA ont répondu 403 ; l'accès n'a pas été contourné.
- Le chiffre France du sondage Pew dans 25 pays n'apparaît que dans les graphiques.
- L'Irlande, les Pays-Bas et PauseAI ne sont pas couverts de façon exhaustive.

## Contrôles

Les 36 passages cités sont retrouvés dans leurs pièces. Les 23 pages lues en ligne sont jointes dans `sources/B6/` ; les pièces locales citées sont dans `sources/pieces/`.

Pour rejouer les contrôles :

```bash
python3 -I rejouer.py
```
