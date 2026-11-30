# -*- coding: utf-8 -*-
"""Audit des 177 événements non encore audités : classement des grandeurs relues une à une (28 novembre 2026).
Lettres : E effet observé (variation constatée, toutes causes) ; P estimation publiée d'un effet ; S simulation conditionnelle ; O population ou exposition ;
A adoption ; T seuil de l'événement ; C contexte ; K coût ou ressource. Une lettre par grandeur, dans l'ordre du référentiel."""
ROLE = {'E': 'effet observé', 'P': 'estimation publiée d’un effet', 'S': 'simulation conditionnelle', 'O': 'population concernée ou exposée', 'A': 'taux d’adoption', 'T': 'seuil de l’événement', 'C': 'contexte', 'K': 'coût ou ressource mobilisée'}
R = {
 'EVT-RES-T1': 'TTTCCS', 'EVT-RES-T2': 'SSC', 'EVT-RES-A1': 'C', 'EVT-RES-A2': 'C', 'EVT-RES-A3': 'C', 'EVT-RES-A4': 'ES', 'EVT-RES-B1': 'S', 'EVT-RES-B4': 'C', 'EVT-RES-C1': 'C', 'EVT-RES-C2': 'C',
 'EVT-VAL-T1': 'ECE', 'EVT-VAL-A1': 'C', 'EVT-VAL-A2': 'T', 'EVT-VAL-A3': 'CC', 'EVT-VAL-A4': 'C', 'EVT-VAL-B1': 'TS', 'EVT-VAL-B2': 'E', 'EVT-VAL-C1': 'C', 'EVT-VAL-C3': 'K', 'EVT-VAL-C4': 'CS',
 'EVT-ORG-A1': 'CO', 'EVT-ORG-A2': 'AA', 'EVT-ORG-A3': 'T', 'EVT-ORG-B2': 'E', 'EVT-ORG-B3': 'S', 'EVT-ORG-B4': 'T', 'EVT-ORG-C1': 'C',
 'EVT-POU-A1': 'AA', 'EVT-POU-A2': 'E', 'EVT-POU-B1': 'SK', 'EVT-POU-B2': 'A', 'EVT-POU-B3': 'C', 'EVT-POU-B4': 'T', 'EVT-POU-C1': 'C', 'EVT-POU-D1': 'CC',
 'EVT-AUT-A1': 'CS', 'EVT-AUT-C1': 'C', 'EVT-EDU-A1': 'S', 'EVT-EDU-A2': 'K', 'EVT-EDU-A3': 'T', 'EVT-EDU-B1': 'SS', 'EVT-EDU-C1': 'C', 'EVT-EDU-C2': 'T',
 'EVT-IND-A1': 'C', 'EVT-IND-A2': 'CS', 'EVT-IND-A3': 'T', 'EVT-IND-B1': 'TS', 'EVT-IND-B2': 'E', 'EVT-IND-B3': 'T', 'EVT-IND-B4': 'C', 'EVT-IND-C1': 'O', 'EVT-IND-C2': 'T',
 'EVT-POP-A1': 'OT', 'EVT-POP-A2': 'C', 'EVT-POP-A3': 'S', 'EVT-POP-B2': 'A', 'EVT-POP-C1': 'C', 'EVT-POP-C2': 'C', 'EVT-POP-C3': 'T',
 'EVT-SCI-A1': 'S', 'EVT-SCI-A3': 'T', 'EVT-SCI-B1': 'C', 'EVT-SCI-B2': 'C', 'EVT-SCI-C1': 'S',
 'EVT-FIN-B1': 'SS', 'EVT-FIN-B2': 'KCCC', 'EVT-FIN-B3': 'EC', 'EVT-FIN-C2': 'C', 'EVT-FIN-D1': 'TT',
 'EVT-SAN-A1': 'P', 'EVT-SAN-B1': 'O', 'EVT-SAN-B2': 'EES', 'EVT-SAN-D1': 'CCC',
 'EVT-STA-A2': 'C', 'EVT-STA-A3': 'K', 'EVT-STA-B1': 'C', 'EVT-STA-B2': 'C', 'EVT-STA-B3': 'E', 'EVT-STA-C2': 'CC',
 'EVT-LIE-A1': 'S', 'EVT-LIE-D1': 'C', 'EVT-LIE-D2': 'C',
 'EVP-PFC4-A1': 'A', 'EVP-PFC4-C1': 'ET', 'EVP-PFC4-B1': 'S', 'EVP-PFC1-D1': 'E', 'EVP-PRR1-E1': 'C', 'EVP-PRR3-A1': 'S', 'EVP-PCV4-C1': 'TE', 'EVP-PCV4-D1': 'S', 'EVP-PCV2-A1': 'A',
 'EVP-PMC3-C1': 'T', 'EVP-PMC2-A1': 'C', 'EVP-PMC1-C1': 'T', 'EVP-PA2-D1': 'S', 'EVP-PPO3-A1': 'A', 'EVP-PL1-A1': 'A', 'EVP-PL1-C1': 'E', 'EVP-PL3-D1': 'C', 'EVP-PL3-C1': 'E',
 'EVP-PI2-C1': 'E', 'EVP-PI3-C1': 'T', 'EVP-PJ3-B1': 'C', 'EVP-PJ3-C1': 'C', 'EVP-PAS3-C1': 'T',
}
# valeurs à masquer ou à requalifier : (événement, rang) -> (traitement, motif)
M, Q = 'à masquer', 'à requalifier'
TR = {
 ('EVT-RES-A3', 0): (M, 'Rapport de deux chiffres qui ne viennent ni de la même source ni forcément de la même année.'),
 ('EVT-EDU-A2', 0): (M, 'Coût par élève calculé avec un effectif supposé, non relevé dans les pièces.'),
 ('EVT-SCI-B1', 0): (M, 'Rapport de deux grandeurs différentes, sans signification.'),
 ('EVT-IND-A1', 0): (Q, 'Rapport entre investissement déclaré et coût public : le libellé « investissement déclenché » suggère un effet causal non établi.'),
 ('EVT-VAL-C3', 0): (Q, 'Dépense d’une année rapportée aux allocataires d’une autre : ordre de grandeur seulement.'),
 ('EVT-VAL-A4', 0): (Q, 'Aucun lien établi avec l’IA : contexte, à ne pas mettre en avant.'),
 ('EVT-POU-D1', 0): (Q, 'Déclaration d’une organisation patronale sur un autre pays et une cause réglementaire sans lien avec l’IA.'),
 ('EVT-STA-A2', 0): (Q, 'Produit d’un total et d’une part : écrire « une dizaine d’établissements », non 10,24.'),
 ('EVT-EDU-B1', 0): (Q, 'Part appliquée à une base non précisée par le ministère : écrire « une centaine de cas », avec l’hypothèse.'),
 ('EVT-EDU-B1', 1): (Q, 'Extrapolation de la hausse d’une seule année sur trois ans.'),
 ('EVT-SAN-A1', 0): (Q, 'Résultat d’une étude observationnelle étrangère : à présenter comme tel, sans transposition à la France.'),
 ('EVT-ORG-C1', 0): (Q, 'Estimation d’un assureur pour une panne sans lien avec l’IA, aux États-Unis.'),
 ('EVT-FIN-B1', 0): (Q, 'Simulation d’une baisse uniforme : la part réellement exposée de ces fonds n’est pas connue.'),
 ('EVT-LIE-A1', 0): (Q, 'Taux de l’ensemble des adultes appliqué aux 18-29 ans : hypothèse.'),
 ('EVT-POP-A3', 0): (Q, 'Taux mesuré en logement ordinaire appliqué à toute la population de 75 ans ou plus : hypothèse.'),
 ('EVT-SCI-C1', 0): (Q, 'Part mondiale et biomédicale appliquée à toutes les disciplines françaises : hypothèse.'),
 ('EVT-ORG-B3', 0): (Q, 'Trafic supposé se convertir comme le reste : simulation.'),
 ('EVT-AUT-A1', 1): (Q, 'Extrapolation d’un rythme passé : ni prévision, ni mesure.'),
}
# titres qui surinterprètent la définition : événement -> constat
TITRES = {
 'EVT-VAL-T1': 'Le titre parle des services intellectuels ; la définition ne porte que sur les prix de production des services informatiques.',
 'EVT-VAL-A4': 'Le titre parle de promesses aux actionnaires ; la définition compte des groupes qui chiffrent publiquement des économies ou des gains attribués à l’IA.',
 'EVT-VAL-C2': 'Le titre interprète une mesure fiscale comme une subvention à l’automatisation ; la définition porte sur l’entrée en vigueur d’un suramortissement.',
 'EVT-POU-A2': 'Le titre annonce une perte de position ; au seuil (moins de 80 % des pages vues), le moteur resterait de loin le premier.',
 'EVT-POU-B1': '« Durablement » n’est pas mesuré : la définition compare les visites à une date à leur niveau d’octobre 2025.',
 'EVT-AUT-A1': 'Le titre parle d’une journée de travail ; la définition porte sur un taux de réussite à des tâches logicielles d’un test.',
 'EVT-AUT-C3': 'Le titre affirme un plafonnement ; la définition constate seulement qu’aucune mesure publiée ne dépasse un niveau avant fin 2027.',
 'EVT-SCI-A1': 'Le titre affirme une conception par IA ; la définition retient la présentation qu’en fait le promoteur.',
 'EVT-FIN-B1': 'Le titre parle de krach ; le premier seuil est une baisse de 20 % d’un indice.',
 'EVT-SAN-A3': 'Le titre présume un gain de temps ; l’événement est la publication d’une mesure, quel qu’en soit le résultat.',
 'EVT-STA-A2': 'Le titre parle des attaques ; la définition compte les cas portés à la connaissance de l’agence.',
 'EVP-PD3-C1': '« Cessent d’être marginales » est un jugement ; la définition fixe un solde net de 6 % d’entreprises déclarantes.',
 'EVP-PJ2-D1': 'Le titre parle de répercussion des gains sur les prix ; la définition mesure la part d’avocats déclarant avoir modifié leur tarification, sans sens précisé.',
 'EVP-PL1-C1': '« Se retourne » est un jugement ; la définition fixe un passage sous 150 000 salariés.',
}
DOUBLONS = [('EVT-ORG-C3', 'EVT-STA-A1', 'Les deux événements portent sur la promulgation de la même loi de transposition : à ne pas compter comme deux signaux indépendants.'),
            ('EVT-EMP-A4', 'EVP-PCV4-C1', 'Même indicateur (effectifs des centres d’appels), seuils et échéances à comparer : mêmes personnes.'),
            ('EVT-EMP-A3', 'EVP-PAS3-C1', 'Indicateurs emboîtés (employés administratifs ; employés de bureau) : mêmes personnes pour partie.')]
# nouveaux libellés exacts proposés pour les grandeurs à requalifier ('' = retrait de l'affichage)
NL = {
 ('EVT-IND-A1', 0): 'Dans le dispositif précédent : 350 millions d’euros d’investissement déclaré pour 30 millions de coût public (ce rapport n’est pas un effet causal)',
 ('EVT-VAL-C3', 0): 'Ordre de grandeur : environ 550 euros par foyer et par mois (dépense de 2023, allocataires de fin 2024)',
 ('EVT-VAL-A4', 0): 'Contexte, sans lien établi avec l’IA : dividendes rapportés au résultat net du CAC 40',
 ('EVT-POU-D1', 0): 'Contexte, sans lien avec l’IA : jusqu’à 4 000 emplois tunisiens menacés par une règle française sur le démarchage, selon une organisation patronale',
 ('EVT-STA-A2', 0): 'Une dizaine d’établissements de santé victimes connus de l’agence en 2025',
 ('EVT-EDU-B1', 0): 'Une centaine de cas attribués à l’IA en 2025, si la part annoncée s’applique aux cas recensés',
 ('EVT-EDU-B1', 1): 'Simulation : environ 2 600 cas en 2028 si la hausse de 2025 se répétait trois ans',
 ('EVT-SAN-A1', 0): 'Dans une étude allemande : un cancer détecté de plus pour 1 000 femmes dépistées avec l’IA (étude observationnelle, non transposée à la France)',
 ('EVT-ORG-C1', 0): 'Contexte, sans lien avec l’IA : coût estimé par un assureur de la panne de juillet 2024 pour 500 grandes entreprises américaines',
 ('EVT-FIN-B1', 0): 'Simulation : perte si les fonds d’actions de l’assurance vie baissaient tous de 30 %',
 ('EVT-LIE-A1', 0): 'Simulation : jeunes adultes ayant connu un épisode dépressif sans consulter, si le taux de l’ensemble des adultes s’appliquait à eux',
 ('EVT-POP-A3', 0): 'Simulation : personnes de 75 ans ou plus en situation d’illectronisme, si le taux mesuré à domicile valait pour toutes',
 ('EVT-SCI-C1', 0): 'Simulation : articles français concernés si la part mesurée en biomédecine valait pour toutes les disciplines',
 ('EVT-ORG-B3', 0): 'Simulation : ventes en ligne concernées si 15 % du trafic se convertissait comme le reste',
 ('EVT-AUT-A1', 1): 'Simulation : durée nécessaire si le rythme mesuré de 2023 à 2026 se maintenait',
}
