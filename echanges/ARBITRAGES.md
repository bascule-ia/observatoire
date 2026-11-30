# Arbitrages groupés — Bascule IA

Un seul tableau, tenu par l'intégrateur. Chaque ligne a une solution provisoire : le chantier ne s'arrête pas en attendant.

| Id | Décision demandée | Recommandation | Conséquence | Solution provisoire |
|---|---|---|---|---|
| AR-PROBA | Statut des 215 probabilités estimées par un seul estimateur IA | Choix général appliqué (mandat de clôture du 29/11) : jugements argumentés non calibrés, affichés comme tels et rattachés à leur événement ou issue ; contrôle individuel par Fable | Aucune estimation n’est dite vérifiée parce qu’elle est conservée | Lignes en contrôle individuel (`en_cours`) ; aucune révision silencieuse |
| AR-TITRES | 38 événements signalés : titre qui surinterprète, source qui ne mesure pas l'objet ou doublon | Proposition versionnée par événement (Fable), intégrée à part, sans transfert d'estimation | Changement de définition visible et traçable | Titres actuels conservés, signalement consigné dans la matrice |
| AR-REVUE-1 | Vidéoprotection algorithmique (EVT-POU-A3) : la loi validée le 14 août 2026 étend déjà les usages, avant la fenêtre | Garder l'événement pour une loi promulguée après le 27/11/2026 et afficher la loi d'août comme antécédent | Estimation et historique inchangés ; le lecteur ne prend pas la prévision pour un fait acquis | Événement inchangé, constat consigné dans la matrice |
| AR-REVUE-2 | Position de la profession de l'audit (EVP-PFC2-E1) et prestataire critique (EVT-ORG-C2) : préciser à l'affichage, ou ouvrir une version de la définition | Préciser à l'affichage maintenant ; version de la définition seulement si l'on veut un événement qui engage l'autorité ou lever l'ambiguïté au référentiel | Une version nouvelle n'hérite d'aucune estimation | Définitions actuelles conservées |
| AR-REVUE-3 | Petites et grandes entreprises (EVT-ORG-A2) : rien n'est prévu entre 44 et 45 points, ni entre 35 et 36 | Fermer les intervalles par une version datée de la définition, sans transfert d'estimation | Les trois issues couvrent tous les cas | Issues affichées telles quelles, avec leurs bornes |
| AR-REVUE-4 | Événements à issues multiples (17) : quelle issue l'accueil et les cartes montrent en tête | Montrer l'issue que le référentiel estime (celle d'aujourd'hui), toujours nommée, et toutes les issues dans le détail | Aucun pourcentage sans son issue ; aucun choix silencieux d'une autre issue | Intégré : la carte nomme l'issue du pourcentage, le détail liste toutes les issues |
| AR-PUBLICATION | Publication du site hébergé | GPT republie depuis `bascule-ia/dist/` après intégration | Le site en ligne suit la version du dépôt | Aucune publication par Claude ; ne jamais republier depuis `docs/pro/bascule-ia/fusion/` |

| AR-FABLE-ACTEURS | Acteurs des 39 fiches : fonctions au lieu d’institutions (A39-01), « sans représentation » (A39-02), acteurs absents (A39-03), rôles à préciser (A39-05) | Désigner l’institution, vérifier la représentation et les rôles sur source officielle (Fable) | Pouvoirs attribués au bon niveau | Appliqué : fonction masquée, rôle retenu affiché, remarque affichée, lacune affichée |
| AR-FABLE-IA | Fiche stabilité sans maillon IA (A39-04) | Garder la fiche avec « part de l’IA : inconnue » | Pas de lien IA affirmé | Appliqué tel quel |
| AR-SCANNER | Quatre faux positifs bibliographiques du scanner de secrets | Décision de Clément sur une exception étroite | Les pièces du premier lot Fable pourraient entrer dans Git | Pièces hors de Git ; contrôle inchangé |

L’arbitrage C39-022 (fourchette d’un tiers à deux tiers) porte sur un énoncé que l’affichage ne reprend pas : rien n’est affiché.

Sans arbitrage, à faire d'office selon les règles de Clément : reformuler les formulations trop affirmatives (27 grandeurs « à requalifier »), corriger les erreurs établies avec provenance et historique, et afficher les limites quand une source est inaccessible.
