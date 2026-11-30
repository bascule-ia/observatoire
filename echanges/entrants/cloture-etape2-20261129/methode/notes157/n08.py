# -*- coding: utf-8 -*-
"""Événements des pratiques : dossier, grandeurs et écarts de la contre-lecture lus ; références non relues à la ligne dans cette passe."""
H = 'hypothétique'; NR = 'références non relues à la ligne dans cette passe ; dossier, grandeurs et écarts de la contre-lecture lus'
COND = 'condition : une publication, une décision ou un texte'; ADO = 'hypothèse : une adoption déclarée ne mesure aucun effet'; DEC = 'déclaration des intéressés, non vérifiée'; EFF = 'hypothèse : effectif ou volume toutes causes'
G = {  # nature des grandeurs et constat propres
 'EVP-PD1-E1': ('aucune', 'Événement déjà constaté dans la référence : hors prévision.'),
 'EVP-PD2-B1': ('aucune', '« Gains réels » : ce sont des gains déclarés par les entreprises.'),
 'EVP-PD3-C1': ('aucune', 'L’IA peut servir de motif affiché ; un cas cité ne parle pas d’IA selon la contre-lecture.'),
 'EVP-PD3-B1': ('aucune', 'Le précédent étranger est décrit à l’inverse de la pièce citée, selon la contre-lecture.'),
 'EVP-PFC4-A1': ('rapport d’adoption entre tailles (5,2 fois)', ''),
 'EVP-PFC4-E1': ('aucune', 'Aucune part de l’IA selon le dossier.'),
 'EVP-PFC4-C1': ('variation observée toutes causes (34,65 %) ; écart au seuil (3 286, affiché 3 290)', 'Arrondi non signalé.'),
 'EVP-PFC4-B1': ('simulation proportionnelle (0,97 milliard par jour) tirée d’une simulation majorante', 'À ne pas mettre en avant : hypothèse sur hypothèse.'),
 'EVP-PFC2-B1': ('aucune', 'Le chiffre de 7,5 jours est américain ; aucune référence française ne porte sur un effet.'),
 'EVP-PFC1-D1': ('variation observée (5,14 fois) en partie mécanique', 'Montée en charge d’un dispositif nouveau.'),
 'EVP-PRR2-D1': ('aucune', 'Les +8 % d’embauches viennent d’une expérience américaine.'),
 'EVP-PRR1-E1': ('contexte (1,35 % des accords dépouillés)', 'Ne mesure pas l’événement.'),
 'EVP-PRR3-A1': ('seuil × coût moyen (63,39 millions)', 'La source donne un semestre.'),
 'EVP-PRR4-E1': ('aucune', 'Date limite européenne du 2 décembre 2026 non rappelée.'),
 'EVP-PCV4-C1': ('écart au seuil (3 715, affiché 3 720) ; variation observée (8,54 %)', 'Arrondi non signalé ; rupture de série possible.'),
 'EVP-PCV4-D1': ('projection sous hypothèse de rythme (258 000)', 'Le libellé de la grandeur est erroné (août-septembre, pas les deux premiers mois).'),
 'EVP-PCV2-A1': ('rapport d’adoption entre tailles (6,44 fois)', ''),
 'EVP-PCV3-A1': ('aucune', 'Le bénéfice cité est une déclaration d’une entreprise américaine.'),
 'EVP-PMC3-C1': ('écart au seuil (418)', 'La série compte tous les salariés des établissements, pas les seuls traducteurs.'),
 'EVP-PMC2-A1': ('contexte (40,96 %) présenté comme budget « que la publicité dans les assistants peut concurrencer »', 'Hypothèse non soutenue par la pièce.'),
 'EVP-PMC1-C1': ('écart au seuil (5 886, affiché 5 890)', 'Arrondi non signalé.'),
 'EVP-PMC4-C1': ('aucune', 'Coexistence d’un usage et d’une baisse : pas un lien de cause.'),
 'EVP-PA2-A1': ('aucune', 'Le gain de 60 % cité porte sur une autre tâche.'),
 'EVP-PA2-D1': ('seuil × montant (4,67 milliards)', 'Série non homogène dans le temps.'),
 'EVP-PA3-B1': ('aucune', 'Aucune part de l’IA selon le dossier : sa place dans l’observatoire est à justifier.'),
 'EVP-PPO3-A1': ('rapport d’adoption entre tailles (6,69 fois), calculé hors du champ de la définition', ''),
 'EVP-PPO1-A1': ('aucune', 'Modernisation au sens large, part de l’IA faible.'),
 'EVP-PL1-A1': ('rapport d’adoption entre tailles (10,89 fois)', ''),
 'EVP-PL1-C1': ('variation observée (26 000 emplois créés)', 'Le titre « se retourne » contredit une série en hausse.'),
 'EVP-PL3-D1': ('variation réglementaire (61,7 %)', 'La hausse du minimum garanti peut suffire à réaliser l’événement, sans rien dire de l’IA.'),
 'EVP-PL3-C1': ('variation observée depuis un point haut (10,39 %)', 'Exagère la tendance.'),
 'EVP-PI2-C1': ('variation observée (48,79 %)', 'La période « en deux ans » n’est pas confirmée par la pièce.'),
 'EVP-PI2-B1': ('aucune', '« Gains réels confirmés » : les gains cités sont déclaratifs ou anticipés.'),
 'EVP-PI3-C1': ('écart au seuil (1 270)', ''),
 'EVP-PJ3-B1': ('part d’un décompte (0,59 %)', 'Base tenue par une seule personne, non exhaustive.'),
 'EVP-PJ3-C1': ('ratio d’un stock présenté comme un flux (5,06 %)', ''),
 'EVP-PJ2-D1': ('aucune', 'La définition ne correspond pas à la question posée par le baromètre.'),
 'EVP-PAS1-A1': ('coût annoncé par utilisateur d’un mois (17,44 euros)', 'Annonce, pas dépense constatée.'),
 'EVP-PAS3-C1': ('écart au seuil (54 700)', 'Ruptures de série ; le champ est un sous-groupe des employés de bureau.'),
}
S_COND = 'PD1-E1 PD4-B1 PFC4-E1 PFC2-B1 PFC2-E1 PFC3-B1 PRR2-B1 PRR2-E1 PRR1-E1 PRR4-E1 PCV1-E1 PCV1-E2 PCV3-A1 PMC2-A1 PMC2-E1 PMC4-E1 PA2-A1 PA2-E1 PA3-B1 PPO3-E1 PPO4-E1 PL2-B1 PSC1-E1 PSC2-C1 PSC3-B1 PI2-B1 PI1-E1 PI3-B1 PJ3-A1 PJ1-E1 PAS1-E1 PAS2-E1 PD3-B1'.split()
S_ADO = 'PFC4-A1 PRR2-A1 PRR2-D1 PRR3-A1 PCV2-A1 PA1-A1 PPO3-A1 PPO2-A1 PPO1-A1 PL1-A1 PSC1-A1 PAS1-A1'.split()
S_DEC = 'PD2-B1 PD3-C1 PMC3-D1 PI2-D1 PJ3-C1 PJ2-D1'.split()
def notes(evenements, ref):
    N = []
    for e in evenements:
        k = e[4:]; lien = COND if k in S_COND else (ADO if k in S_ADO else (DEC if k in S_DEC else EFF))
        C = ref[e].get('consequences') or []; pos = any(c['sens'].startswith('pos') for c in C); neg = any(not c['sens'].startswith('pos') for c in C)
        st = 'déclaré par les intéressés' if k in S_DEC else H
        g, cst = G.get(e, ('aucune', ''))
        N.append((e, lien, st if pos else 'aucun', st if neg else 'aucun', g, ref[e].get('part_attribuable_a_l_ia') or 'non renseignée', NR, cst))
    return N
