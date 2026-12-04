"""Applique les corrections de faits affichés d'Opus pro (constats T4 du bloc A1, recoupés par A2 et A4, 29/11).

Écrit dans dist/corrections-finales-data.js :
- faits : par événement, le point de départ corrigé (« base ») et les arguments remplacés ou retirés (« pour », « contre ») ;
- refs_corrigees : par « événement|référence », les champs corrigés d'une référence.
Aucune probabilité, aucune définition, aucun seuil n'est modifié : ces révisions attendent l'accord de Clément.
Usage, depuis bascule-ia/ : python -B echanges/outils/faits_opus.py
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'dist/corrections-finales-data.js'
LOT = ROOT / 'echanges/entrants/opus-pro-20261129'
REVUES = ('BASCULE-OPUS-A4-2026-11-29/REVUE-SUR-PIECES-43-ESTIMATIONS.csv', 'BASCULE-OPUS-B2-2026-11-29/REVUE-SUR-PIECES-166-DEFENDABLES.csv')
# Décision de Clément du 29/11 (18 h 49) : réserve affichée sur les estimations dont la base s'est révélée fausse, puis rechiffrage validé par lui.
REEXAMEN = 'Estimation en réexamen : les pièces relues le 29 novembre 2026 contredisent une partie de son point de départ ou de ses arguments. Un nouveau chiffre argumenté sera proposé ; celui-ci reste affiché tant qu’il n’est pas validé.'

FAITS = {
    'EVT-SAN-B1': {'base': 'Le tableau du service statistique donne un rapport de 4,28 en 2024 (3,86 en 2022, 4,07 en 2023) ; la note de lecture de la même publication écrit « 4,1 fois », valeur incohérente avec le tableau. Le seuil de 4,3 est presque atteint.'},
    'EVT-RES-A3': {'base': 'Hausses de 17 % en 2022 et 16 % en 2023, cette dernière dite exceptionnelle par le régulateur (travaux sur des sites anciens), puis baisse de 15 % en 2024, à 575 000 m³, retour au niveau de 2022. Le seuil d’un million de m³ suppose une hausse de 74 % par rapport à 2024. Dans le monde, l’Agence internationale de l’énergie prévoit un doublement d’ici 2030.'},
    'EVT-EMP-B2': {'base': 'Niveau de départ : 3,4 % des entreprises privées de dix salariés ou plus ont des semaines de moins de cinq jours, chiffre attribué au ministère du Travail dans un entretien publié par la CFDT le 20 décembre 2024, sans enquête ni année de mesure précisées ; un rapport parlementaire avance 5 % d’après le cabinet ADP, chiffre qu’il juge difficile à vérifier. Les accords recensés sont passés de 30 (2022) à 71 (2023) : c’est un comptage d’accords, pas une part d’entreprises.'},
    'EVT-IND-A2': {'base': 'Baisse de 8 % en 2025, à près de 4 500 installations (fédération des fabricants, communiqué du 24 septembre 2026) ; la fédération prévoit une hausse mondiale d’ici 2029.'},
    'EVT-FIN-C2': {
        'base': 'Le montant suivi par l’observatoire est passé de 269 M€ en 2021 à 516 M€ en 2025 (+34 % sur la dernière année) et sa part dans la fraude totale de 21,6 % à 41,6 % ; la mesure est approchée (carte avec authentification forte et virement en ligne). Il faudrait encore +26 % en deux ans ; l’observatoire écrit seulement que l’IA « pourrait contribuer ».',
        'contre': {'Évolution antérieure non relevée ici.': ''},
    },
    'EVP-PJ3-B1': {'base': 'Quatorze décisions recensées en douze mois (3 décembre 2025 – 27 novembre 2026), dont huit en décembre 2025 et janvier 2026, puis six de février à août 2026 ; aucune décision postérieure au 31 août 2026 n’était recensée au 27 novembre 2026 (délai d’enregistrement probable). D’autres décisions connues, citées par un cabinet, ne figurent pas encore dans la base.'},
    'EVT-RES-C1': {'prefixe': 'Précédent dans un autre domaine que les centres de données : '},
    'EVT-EMP-A5': {'pour': {'Un plan de 2 400 départs annoncé chez un grand prestataire en 2026 (E1031).': 'Un plan de 2 400 départs annoncé en 2026 chez un grand prestataire ; la direction invoque d’abord la baisse d’activité de ses clients industriels, puis les évolutions technologiques « comme l’IA » (E1031).'}},
    'EVP-PD3-C1': {'pour': {'Premiers plans français citant l’IA.': 'Premiers plans français citant l’IA, en second motif après la baisse d’activité des clients (E1031).'}},
}

REFS = {
    'EVT-EDU-C2|REF-V-EDU-ASSIST-20M': {
        'libelle': '20 millions d’euros annoncés le 7 février 2025 pour un appel à projets d’IA pour les enseignants ; lancement de l’appel et attributaire non établis',
        'source': 'Ministère de l’éducation nationale, communiqué du 7 février 2025, lu dans une reprise intégrale (page officielle inaccessible)',
        'organisme_ou_source': 'Ministère de l’éducation nationale, communiqué du 7 février 2025, lu dans une reprise intégrale (page officielle inaccessible)',
        'nature': 'annonce',
        'limite': 'Annonce, pas une réalisation ; le chiffre ne figure pas sur la page de l’académie de Bordeaux citée auparavant.',
    },
    'EVT-EMP-B2|REF-V-4J-PART': {
        'libelle': '3,4 % des entreprises, chiffre attribué au ministère du Travail dans un entretien publié par la CFDT ; année de mesure non précisée',
        'source': 'Entretien publié par la CFDT, 20 décembre 2024 ; publication statistique primaire non retrouvée',
        'organisme_ou_source': 'Entretien publié par la CFDT, 20 décembre 2024 ; publication statistique primaire non retrouvée',
        'limite': 'Enquête et année non précisées ; un rapport parlementaire avance 5 % d’après le cabinet ADP.',
    },
}


def main():
    t = DATA.read_text(encoding='utf-8')
    i = t.index('{')
    d, fin = json.JSONDecoder().raw_decode(t[i:])
    d['faits'] = FAITS
    d['refs_corrigees'] = REFS
    d['reexamen'] = sorted(r['événement'] for rel in REVUES for r in csv.DictReader(open(LOT / rel, encoding='utf-8'), delimiter=';') if r['conclusion'] == 'proposition de révision séparée' and r['événement'] not in d.get('rechiffrage', {}))
    d['reexamen_texte'] = REEXAMEN
    d['faits_source'] = 'Opus pro, blocs A1 (écarts T4), A2 et A4 du 29 novembre 2026, sur pièces ; non indépendant. Probabilités, seuils et définitions inchangés.'
    DATA.write_text(t[:i] + json.dumps(d, ensure_ascii=False) + t[i + fin:], encoding='utf-8')
    print(len(FAITS), 'événements,', len(REFS), 'références,', len(d['reexamen']), 'estimations en réexamen')


if __name__ == '__main__':
    main()
