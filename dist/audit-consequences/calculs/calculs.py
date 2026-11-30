# -*- coding: utf-8 -*-
"""Calculs reproductibles. Chaque ligne : identifiant, fiche ou événement, libellé, expression, résultat attendu (arrondi), statut.
Statut : « calcul de vérification » (refait une valeur d'une source), « calcul de Bascule affiché » (valeur actuelle de l'explorateur), « calcul proposé »."""
V, B, N = 'calcul de vérification', 'calcul de Bascule affiché', 'calcul proposé'
C = [
 ('K01', 'EVT-EMP-A1', 'Solde mensuel : embauches en moins − fins de CDI en moins', '6200-3500', 2700, 0, V),
 ('K02', 'EVT-EMP-A1', 'Annualisation affichée', '2700*12', 32400, 0, B),
 ('K03', 'EVT-EMP-A1', 'Écart entre quintiles (points)', '28.3-7.5', 20.8, 1, V),
 ('K04', 'EVT-EMP-A1', 'Cohérence : 6 200 rapportés au niveau de référence de 22 000 (%)', '6200/22000*100', 28.2, 1, V),
 ('K05', 'EVT-EMP-A3', 'Variation 2022-2025 des employés de type administratif (%)', '(2280.5-2451.5)/2451.5*100', -7.0, 1, N),
 ('K06', 'EVT-EMP-A3', 'Seuil −5 % (milliers)', '2280.5*0.05', 114.0, 1, B),
 ('K07', 'EVT-EMP-A3', 'Seuil −10 % (milliers)', '2280.5*0.10', 228.1, 1, B),
 ('K08', 'EVT-EMP-A3', 'Seuil −15 % (milliers)', '2280.5*0.15', 342.1, 1, B),
 ('K09', 'EVT-EMP-A3', 'Variation 2022-2025 des employés de bureau (%)', '(954.7-1085.3)/1085.3*100', -12.0, 1, N),
 ('K10', 'EVT-EMP-A6', 'Simulation 2 % des suppressions prévues en 2024', '55084*0.02', 1102, 0, B),
 ('K11', 'EVT-EMP-A6', 'Simulation 5 %', '55084*0.05', 2754, 0, B),
 ('K12', 'EVT-EMP-A6', 'Simulation 10 %', '55084*0.10', 5508, 0, B),
 ('K13', 'EVT-EMP-T2', 'Part des heures : 48,8 % d’utilisateurs × 7,7 % du temps (%)', '0.488*0.077*100', 3.8, 1, V),
 ('K14', 'EVT-EMP-T2', 'Heures : 3,8 % × 45,95 milliards (milliards d’heures)', '0.038*45.954911', 1.75, 2, B),
 ('K15', 'EVT-EMP-T2', 'Conversion affichée en « emplois moyens » de 1 500 heures (milliers)', '0.038*45954911/1500', 1164, 0, B),
 ('K16', 'EVP-PD4-A1', 'Rapport des deux taux d’adoption', '28.53/4.43', 6.44, 2, B),
 ('K17', 'EVP-PD4-A1', 'Ordre de grandeur : entreprises de 10 à 49 utilisatrices (hypothèse : environ 165 000 entreprises dans le champ)', '0.0443*165000', 7310, 0, N),
 ('K18', 'EVP-PD1-A1', 'Sondage appliqué au dénombrement', '0.57*247000', 140790, 0, B),
 ('K19', 'EVT-EMP-C4', 'Années de temps libéré cumulées 2023-2025', '205*3+350*2+100', 1415, 0, V),
 ('K20', 'EVT-EMP-C4', 'Valorisation des gains directs (millions d’euros)', '1415*60000/1e6', 84.9, 1, V),
 ('K21', 'EVT-EMP-C4', 'Coûts 2017-2025 (millions d’euros)', '93+15', 108, 0, V),
 ('K22', 'EVP-PAS2-D1', 'Ratio affiché : coût 2017-2024 / objectif 2025-2027 (euros)', '93e6/779', 119384, 0, B),
 ('K23', 'EVT-EMP-A7', 'Part de l’État dans les trois versants (%)', '2.58/5.85*100', 44.1, 1, V),
 ('K24', 'EVT-POP-B1', 'Ratio affiché : crédits 2026 / personnes en difficulté (euros)', '13.8/13', 1.06, 2, B),
 ('K25', 'EVT-POP-B1', 'Variation des crédits 2025-2026 (%)', '(13.8-40)/40*100', -65.5, 1, N),
 ('K26', 'EVT-POP-B1', 'Variation des postes annoncée dans la question (%)', '(1400-4000)/4000*100', -65.0, 1, N),
 ('K27', 'EVP-PSC3-A1', 'Seuil affiché : 1 000 structures sur 2 865 (%)', '1000/2865*100', 34.9, 1, B),
 ('K28', 'EVT-EMP-A9', 'Chiffre d’affaires moyen, 4e trimestre 2025 (euros courants)', '234047005/45062', 5194, 0, N),
 ('K29', 'EVT-EMP-A9', 'Chiffre d’affaires moyen, 4e trimestre 2019 (euros courants)', '109330348/24552', 4453, 0, N),
 ('K30', 'EVT-EMP-A4', 'Variation des effectifs des centres d’appels, fin 2022 à fin 2025 (%)', '(45715-49983)/49983*100', -8.5, 1, N),
 ('K31', 'EVT-EMP-A4', 'Seuil : −20 % de l’effectif de fin 2025', '45715*0.8', 36572, 0, V),
 ('K32', 'EVT-EMP-A4', 'Rythme de la dernière année (%)', '(45715-47879)/47879*100', -4.5, 1, V),
 ('K33', 'EVT-EMP-A5', 'Écart entre fin 2023 et fin 2025 (salariés)', '521145-506409', 14736, 0, B),
 ('K34', 'EVT-EMP-B2', 'Accords ne figurant pas parmi les 133 (%)', '(150-133)/150*100', 11.33, 2, B),
 ('K35', 'EVT-EMP-C2', 'Écart 2021-2025 (milliers)', '892.8-763.3', 129.5, 1, B),
 ('K36', 'EVT-EMP-A2', 'Ce que représenterait le seuil de 18 % (milliers)', '429/16.6*(18-16.6)', 36.18, 2, B),
 ('K37', 'EVT-EMP-A8', 'Transposition affichée : 6,5 % de l’emploi total (milliers)', '30626.3*0.065', 1991, 0, B),
 ('K38', 'EVT-EMP-B4', 'Écart au seuil (heures)', '1656-1620', 36, 0, B),
 ('K39', 'EVT-AUT-A2', 'Rapport des deux scores', '0.4125/0.0375', 11.0, 1, B),
 ('K40', 'EVP-PAS1-A1', 'Coût annoncé par utilisateur d’un mois (euros)', '750000/43000', 17.44, 2, B),
]
def evaluer():
    R = []
    for i, ev, lib, expr, att, dec, st in C:
        v = round(eval(expr, {'__builtins__': {}}), dec)
        R.append((i, ev, lib, expr, v, att, 'conforme' if abs(v - att) < 10 ** -dec / 2 + 1e-9 else 'ÉCART', st))
    return R
if __name__ == '__main__':
    for r in evaluer(): print(';'.join(str(x) for x in r))
