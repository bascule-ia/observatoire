"""Acheter ou construire ses outils : preuves mesurées ajoutées à SC-111 et SC-021 (4 décembre 2026).
Règle de Clément du 4/12/2026 : toute nouvelle donnée qui touche Bascule IA est intégrée, ancienne valeur gardée. Idempotent.
Lu à la source le 04/12/2026 : Retool (communiqué du 17/02/2026), Vertice (indice d'inflation SaaS), METR (arXiv 2507.09089).
Non lu (site indisponible, erreur 503) : McKinsey, State of AI 2026, chiffre repris de plusieurs résumés.
"""
import json
import os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
S = CAP + 'docs/pro/bascule-ia/evaluation/sources.json'
V = CAP + 'docs/pro/bascule-ia/evaluation/scenarios.psv'
D = '2026-12-04'
PAR = "Claude (Anthropic), veille « acheter ou construire » du 04/12/2026 (règle de Clément), par PR"


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': D, 'note': note}


RETOOL = src('https://retool.com/newsroom/build-vs-buy-report-2026', 'Retool', "2026 Build vs. Buy Report (communiqué)", '2026-02-17', 'primaire',
             "Enquête auprès de 817 clients et utilisateurs de Retool, fin 2025 ; éditeur d'un outil de construction, donc intéressé au résultat.")
VERTICE = src('https://vertice.one/insights/saas-inflation-rate', 'Vertice', 'SaaS inflation rate (indice mensuel)', '2026-09', 'primaire',
              "Données de contrats d'un éditeur de logiciel d'achats ; méthode non publiée en détail.")
MCK = src('https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai', 'McKinsey', 'The state of AI in 2026: On the road to ROI', '2026', 'a_relire',
          "Chiffre de 32 % repris de plusieurs résumés ; page indisponible (erreur 503) le 04/12/2026, à relire.")
METR = src('https://arxiv.org/abs/2507.09089', 'METR (Becker, Rush et al.)', 'Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity',
           '2025-07', 'primaire', "Essai randomisé : 16 développeurs expérimentés, 246 tâches ; temps de réalisation allongé de 19 % avec l'IA.")
KLARNA = src('https://www.cxtoday.com/crm/klarna-didnt-replace-salesforce-it-replaced-them-with-alternative-saas-apps/', 'CX Today',
             "Klarna Didn't Replace Salesforce & Workday with AI; It Replaced Them with Alternative SaaS Apps", '2024-12', 'a_relire',
             "Rectification de l'annonce de Klarna ; source secondaire.")

AJOUTS = {
    'SC-111': {
        'signals': [
            "2026-12-04 · Les prix du logiciel par abonnement montent plus vite que l'inflation : +16,4 % sur un an en juin 2026 (record de l'indice), +14,3 % en septembre. — Vertice, indice d'inflation SaaS",
            "2026-12-04 · Construire plutôt qu'acheter : 35 % des équipes interrogées ont déjà remplacé au moins un logiciel par abonnement par un outil fait maison, 78 % prévoient d'en construire davantage en 2026 (enquête auprès de 817 clients d'un éditeur d'outils de construction). — Retool, 2026 Build vs. Buy Report",
            "2026-12-04 · 32 % des organisations auraient renoncé à acheter au moins un logiciel ou une fonction parce qu'elles l'ont construit avec des agents de programmation. — McKinsey, State of AI 2026 (chiffre repris de résumés, à relire)",
        ],
        'counterevidence': [
            "2026-12-04 · Construire n'est pas gratuit : dans un essai randomisé, des développeurs expérimentés ont mis 19 % de temps en plus avec l'IA sur leurs propres projets, alors qu'ils pensaient gagner 20 %. — METR (2025)",
            "2026-12-04 · Les annonces de remplacement se dégonflent : Klarna, présenté comme ayant remplacé Salesforce et Workday par l'IA, les a surtout remplacés par d'autres logiciels du marché, complétés en interne. Et 60 % des répondants de Retool ont construit hors du contrôle de l'informatique : maintenance, sécurité et coût complet non mesurés. — CX Today (2024) ; Retool (2026)",
        ],
        'sources': [RETOOL, VERTICE, MCK, METR, KLARNA],
        'tracking': {'date': D, 'verdict': 'compatible',
                     'observation': ("Prix des abonnements en hausse à deux chiffres (Vertice) et remplacements déclarés par des outils faits maison "
                                     "(Retool, McKinsey) ; mais le coût complet du fait-maison (maintenance, sécurité) n'est pas mesuré et les "
                                     "enquêtes viennent d'acteurs intéressés."),
                     'cap_indicator': None, 'source': 'https://vertice.one/insights/saas-inflation-rate'},
    },
    'SC-021': {
        'signals': [
            "2026-12-04 · Des outils faits maison avec l'IA remplacent des applications achetées : 35 % des équipes interrogées par Retool en ont déjà remplacé au moins une (enquête auprès de ses clients, intéressée au résultat). — Retool, 2026 Build vs. Buy Report",
        ],
        'counterevidence': [],
        'sources': [RETOOL],
        'tracking': None,
    },
}


def main():
    data = json.load(open(P, encoding='utf-8'))
    fait = []
    for sid, a in AJOUTS.items():
        e = next(x for x in data['entries'] if x['id'] == sid)
        if a['signals'][0] in e['signals']:
            continue
        e['signals'] += a['signals']
        e['counterevidence'] += a['counterevidence']
        urls = {s['url'] for s in e['secondary_sources']}
        e['secondary_sources'] += [s for s in a['sources'] if s['url'] not in urls]
        quoi = 'signals, counterevidence, secondary_sources'
        if a['tracking']:
            e['tracking'].append(a['tracking']); quoi += ', tracking (suivi précédent gardé)'
        e['changes'].append({'date': D, 'by': PAR, 'what': quoi})
        fait.append(sid)
    if fait:
        data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                                  'summary': ("Acheter ou construire ses outils : SC-111 et SC-021 enrichis (Vertice, Retool, McKinsey à relire ; "
                                              "contre-éléments METR et Klarna). Aucune probabilité changée.")})
        open(P, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    t = open(S, encoding='utf-8').read()
    if '"acheter-construire"' not in t:
        i = t.index('    "temps-technique-humain":'); j = t.index('\n', i)
        t = t[:j] + ',\n    "acheter-construire": {"title": "Vertice (inflation SaaS 2026) ; Retool, 2026 Build vs. Buy Report ; METR (essai randomisé, 2025)", "url": "https://vertice.one/insights/saas-inflation-rate", "scope": "Pages lues le 04/12/2026 ; McKinsey (32 %) à relire, page indisponible", "finding": "Abonnements +16,4 % sur un an en juin 2026 ; 35 % des clients de Retool ont remplacé au moins un logiciel par un outil fait maison ; développeurs expérimentés 19 % plus lents avec l\'IA dans l\'essai METR."}' + t[j:]
        open(S, 'w', encoding='utf-8').write(t)
    v = open(V, encoding='utf-8').read()
    if '~altman,~solid\n' in v and '|~altman,~solid,acheter-construire' not in v:
        lignes = v.split('\n')
        k = next(n for n, l in enumerate(lignes) if l.startswith('111|'))
        lignes[k] = lignes[k] + ',acheter-construire'
        open(V, 'w', encoding='utf-8').write('\n'.join(lignes))
    print('enrichis :', fait)


if __name__ == '__main__':
    main()
