"""SC-146 « La bascule du code de 2026 », hypothèse signée de Clément (5 décembre 2026), et mise à jour des scénarios liés.

Clément : les études de 2025 et de juin 2026 sont obsolètes depuis le changement d'échelle de l'automne 2026.
Sources lues le 05/12/2026 : GitHub Octoverse 2026 (28/10), METR (22/09, 05/11, 20/11, 30/11/2026).
- Ajoute SC-146 (sans probabilité).
- SC-111 : l'essai METR de début 2025 est marqué « daté » (ancienne formulation gardée dans `changes`) ; signal Octoverse.
- SC-021, SC-008 : signal Octoverse. SC-001 : signaux METR (accélération chez Anthropic, horizon) et contre-élément (jugement).
Aucune probabilité changée. Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/hypothese-2026-12-05-bascule-du-code/ajouter_sc146.py
"""
import json
import os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
D = '2026-12-05'
PAR = "Claude (Anthropic), hypothèse de Clément du 05/12/2026, par PR"
PAR_MAJ = "Claude (Anthropic), mise à jour après la remarque de Clément du 05/12/2026 (études antérieures datées), par PR"


def src(url, author, title, date, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': 'primaire', 'consulted': D, 'note': note}


OCTO = src('https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/',
           'GitHub', 'Octoverse 2026: commits, pushes reach new highs as developers build with agents', '2026-10-28',
           "Lu le 05/12/2026 : plus de 40 % des pull requests commencées par un agent en septembre 2026, 17 % en mars ; agents détectés seulement ; "
           "demandes, pas lignes de code.")
METR_Q4 = src('https://metr.org/blog/2026-11-20-q4-2026-capability-update/', 'METR',
              'AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure', '2026-11-20',
              "Lu le 05/12/2026 : modèles égalant ou dépassant souvent des humains qualifiés sur le code bien défini ; horizon doublant en ~3,6 mois ; "
              "jugement moins bon que des experts sans retour empirique clair.")
METR_ANT = src('https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/', 'METR',
               'Independent Assessment of AI R&D Acceleration at Anthropic in October 2026', '2026-11-05',
               "Lu le 05/12/2026 : progrès environ 2 fois plus rapide qu'entre mars 2024 et octobre 2025 (1,3 à 3 fois), majoritairement dû à "
               "l'usage de l'IA ; preuves en grande partie caviardées par Anthropic.")
METR_O55 = src('https://metr.org/blog/2026-09-22-claude-opus-5-5/', 'METR', "Summary of METR's predeployment evaluation of Claude Opus 5.5",
               '2026-09-22', "Lu le 05/12/2026 : amélioration progressive par rapport à Fable 5.1, pas un saut discontinu ; texte relu par Anthropic.")
METR_UP = src('https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/', 'METR (Bravansky, Mahamud)',
              'Measuring AI Uplift on a Fixed Research Task', '2026-11-30',
              "Lu le 05/12/2026 : 17 développeurs, Fable 5 contre Opus 4.6 ; gain 1,8 fois non significatif ; modèles antérieurs à Opus 5.5.")

SIG_OCTO = ("2026-12-05 · Bascule de l'usage en six mois : plus de 40 % des pull requests sur GitHub commencent par un premier jet d'agent en "
            "septembre 2026, contre 17 % en mars (110 millions en septembre, environ six fois mars) ; acceptées aussi souvent que les autres "
            "(90 % fusionnées en deux semaines contre 86 %). Demandes, pas lignes de code ; agents détectés seulement. — GitHub, Octoverse 2026 (28/10/2026)")

SC146 = {
    'id': 'SC-146', 'theme': 'IA',
    'title': 'La bascule du code de 2026',
    'reference_lead': "Clément Richin, hypothèse de l'observatoire",
    'status': 'audited_first_pass', 'rank': None, 'probability': None,
    'primary_sources': [{'url': None, 'cap_document': 'docs/contexte-cap/references/2026-12-05-bascule-du-code.md', 'author': 'Clément Richin',
                         'title': "Thèse de l'observatoire", 'date': D, 'reading': 'primaire', 'consulted': D}],
    'historical_audit': None, 'horizon': None,
    'signals': [
        SIG_OCTO,
        "2026-12-05 · Les modèles publics jusqu'à Opus 5.5 et GPT-6 Astra égalent ou dépassent souvent des humains qualifiés sur des tâches de code "
        "bien définies ; Opus 5.5 réimplémente 77 % de programmes qui prendraient des semaines à des mois à des experts (MirrorCode) ; l'horizon de "
        "tâche double environ tous les 3,6 mois. — METR (20/11/2026)",
        "2026-12-05 · Le code accélère la fabrication de l'IA : Anthropic améliorerait ses modèles environ deux fois plus vite qu'entre mars 2024 et "
        "octobre 2025 (1,3 à 3 fois), majoritairement grâce à son propre usage de l'IA. — METR (05/11/2026)",
    ],
    'counterevidence': [
        "2026-12-05 · Pas le saut d'un seul modèle : METR juge Opus 5.5 « une amélioration progressive » par rapport à Fable 5.1, « plutôt qu'un saut "
        "discontinu » ; la bascule mesurée s'étale sur 2026 (17 % en mars, plus de 40 % en septembre). — METR (22/09/2026) ; GitHub (2026)",
        "2026-12-05 · Le jugement reste en retrait : sans retour empirique clair, les agents jugent moins bien que des experts, et des modèles juges "
        "surestiment le travail d'un modèle aussi fort qu'eux ; la relecture humaine devient le goulet. Aucune mesure indépendante de productivité "
        "des développeurs après septembre 2026 (le dernier essai METR porte sur Fable 5 et Opus 4.6). — METR (20/11 et 30/11/2026)",
    ],
    'impacts': {'individual': None, 'public': None, 'private': None},
    'title_fr': 'La bascule du code de 2026',
    'title_en': 'The 2026 coding shift',
    'author_type': 'observatory_hypothesis',
    'secondary_sources': [OCTO, METR_Q4, METR_ANT, METR_O55, METR_UP],
    'tracking': [{'date': D, 'verdict': 'compatible',
                  'observation': ("Usage mesuré : plus de 40 % des pull requests commencées par un agent en septembre 2026 contre 17 % en mars "
                                  "(GitHub). Capacités mesurées au niveau d'humains qualifiés sur le code bien défini (METR). Productivité réelle, "
                                  "emploi et qualité du code après septembre 2026 non mesurés."),
                  'cap_indicator': None, 'source': OCTO['url']}],
    'links': {'cap_indicators': [], 'functions': ['f-informatique', 'f-direction'], 'blind_spots': []},
    'attribution_check': None, 'added': {'date': D, 'by': PAR}, 'changes': [],
    'note': ("En 2026, l'écriture de logiciels change d'échelle : on confie le premier jet à des agents et on relit. Les mesures de productivité "
             "faites avant (essais de 2025, enquêtes de fin 2025 et de juin 2026) décrivent un monde dépassé et doivent être datées. Selon METR, "
             "la bascule est continue sur 2026 plutôt que due à un seul modèle."),
    'audit': {'date': D, 'by': PAR, 'level': 'premier_passage',
              'criteria': {'source': 1, 'ampleur': 3, 'proximite': 1.0, 'concordance': 2.5},
              'ranking_value': None, 'polarity': 'mix',
              'note': ("Hypothèse de l'observatoire : classée comme les autres, sans faveur. Usage et capacités mesurés par deux sources "
                       "indépendantes l'une de l'autre ; effets sur la productivité et l'emploi non mesurés.")},
}

DATE_METR25 = ("2026-12-04 · Construire n'est pas gratuit : dans un essai randomisé, des développeurs expérimentés ont mis 19 % de temps en plus avec "
               "l'IA sur leurs propres projets, alors qu'ils pensaient gagner 20 %. — METR (2025)")
DATE_METR25_NEUF = ("2026-12-04 · Daté (outils de début 2025, dépassés selon les mesures d'usage de septembre 2026, voir SC-146) : dans un essai "
                    "randomisé, des développeurs expérimentés ont mis 19 % de temps en plus avec l'IA sur leurs propres projets. Aucune mesure "
                    "indépendante plus récente du coût complet du fait-maison (maintenance, sécurité, relecture). — METR (2025)")

MAJ = {
    'SC-111': {'signals': [SIG_OCTO], 'counter': [], 'sources': [OCTO]},
    'SC-021': {'signals': [SIG_OCTO], 'counter': [], 'sources': [OCTO]},
    'SC-008': {'signals': [SIG_OCTO], 'counter': [], 'sources': [OCTO]},
    'SC-001': {
        'signals': [
            "2026-12-05 · Accélération mesurée de la recherche en IA : Anthropic améliorerait ses modèles environ deux fois plus vite qu'entre "
            "mars 2024 et octobre 2025 (1,3 à 3 fois), majoritairement grâce à son propre usage de l'IA ; preuves en grande partie caviardées. — METR (05/11/2026)",
            "2026-12-05 · L'horizon de tâche des modèles double environ tous les 3,6 mois sur les suites de METR ; METR juge que les preuves publiques "
            "ne permettent pas d'exclure une accélération drastique de la recherche en IA dans les deux prochaines années. — METR (20/11/2026)",
        ],
        'counter': [
            "2026-12-05 · Opus 5.5 « peu susceptible d'automatiser entièrement la R&D en IA » ; jugement et « goût » de chercheur encore en retrait "
            "des experts humains. — METR (22/09 et 20/11/2026)",
        ],
        'sources': [METR_ANT, METR_Q4, METR_O55],
    },
}


def main():
    data = json.load(open(P, encoding='utf-8'))
    ents = {e['id']: e for e in data['entries']}
    fait = []
    if 'SC-146' not in ents:
        data['entries'].append(SC146); fait.append('SC-146')
    for sid, m in MAJ.items():
        e = ents[sid]
        if m['signals'][0] in e['signals']:
            continue
        quoi = ['signals']
        e['signals'] += m['signals']
        if m['counter']:
            e['counterevidence'] += m['counter']; quoi.append('counterevidence')
        if sid == 'SC-111' and DATE_METR25 in e['counterevidence']:
            e['counterevidence'][e['counterevidence'].index(DATE_METR25)] = DATE_METR25_NEUF
            quoi.append('counterevidence (essai METR 2025 marqué daté ; formulation précédente : ' + DATE_METR25 + ')')
        urls = {s['url'] for s in e['secondary_sources']}
        e['secondary_sources'] += [s for s in m['sources'] if s['url'] not in urls]
        quoi.append('secondary_sources')
        e['changes'].append({'date': D, 'by': PAR_MAJ, 'what': ', '.join(quoi)})
        fait.append(sid)
    if fait:
        data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                                  'summary': ("Ajout de SC-146 « La bascule du code de 2026 », hypothèse signée de Clément (études antérieures à "
                                              "l'automne 2026 jugées obsolètes). Sources lues : GitHub Octoverse 2026, METR (22/09, 05/11, 20/11, "
                                              "30/11/2026). SC-111 : essai METR 2025 marqué daté. SC-021, SC-008, SC-001 enrichis. Aucune "
                                              "probabilité changée.")})
        open(P, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print('fait :', fait)


if __name__ == '__main__':
    main()
