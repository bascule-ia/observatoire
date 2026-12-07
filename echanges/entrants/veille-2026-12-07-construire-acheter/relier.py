"""Construire ou acheter, palier par palier (recherche demandée par Clément le 07/12/2026). Copie de veille-2026-12-05-monde/relier_monde.py.
Relie à SC-111 et SC-146 les données nouvelles : McKinsey confirmé par un extrait du rapport (secteurs), Gartner (borne de 30 % d'ici 2030),
E2E-SWE (construire un logiciel complet de zéro, 29/09/2026), METR (coût de cycle de vie, 20/11/2026), Kingdee et Yonyou (Chine), startups coréennes.
Ajoute signaux et contre-éléments datés dans le référentiel et les pages FR et EN. Aucune probabilité, aucun rang ni verdict changé (assertion). Idempotent.
Page de recherche : https://claude.ai/artifact/LicRz1fy55m6fpVDkyvbNF (privée, Clément).
Usage, depuis la racine du dépôt : python3 -I echanges/entrants/veille-2026-12-07-construire-acheter/relier.py
"""
import html, json, os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')) + '/'
P = CAP + 'referentiel/scenarios-top100.json'
D = '2026-12-07'
PAR = "Claude (Anthropic), recherche « construire ou acheter » demandée par Clément le 07/12/2026, par PR"


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': D, 'note': note}


E2E = src('https://arxiv.org/abs/2609.38335', 'Ding, Bi, Zhu, Yang et al.', 'E2E-SWE: Benchmarking LLMs on Building Working Codebases from Scratch',
          '2026-09-29', 'primaire', "Résumé lu : 186 tâches, 11 langages, 13 modèles, réussite de 11,7 % à 67,7 %.")
METR = src('https://metr.org/blog/2026-11-20-q4-2026-capability-update/', 'METR', 'AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure',
           '2026-11-20', 'primaire', "Annexe F (Lifecycle Cost) lue : -11,8 à -16,3 points de réussite par doublement du coût de cycle de vie.")
GARTNER = src('https://shaharia.com/blog/gartner-predicts-2026-intelligent-applications-review/', 'Gartner (résumé secondaire)', 'Predicts 2026: Intelligent Applications',
              '2025-12-04', 'secondaire', "Rapport payant ; prévision reprise d'un résumé, à relire en source primaire.")
FORKAST = src('https://forkast.news/the-build-vs-buy-shift-32-of-enterprises-bet-on-agentic-coding-tools/', 'Forkast (reprise de McKinsey)',
              'The build vs buy shift: 32% of enterprises bet on agentic coding tools', '2026-08', 'secondaire',
              "Détail par secteur ; le PDF McKinsey reste inaccessible depuis le cloud (503), chiffre de 32 % confirmé par un extrait du rapport.")
KINGDEE = src('https://investor.kingdee.com/static/temp/KingdeeInternationalAnnounces2026_1786444287826.pdf', 'Kingdee International',
              'Résultats intermédiaires 2026 (communiqué)', '2026-08-11', 'a_relire', "Chiffre +189 % repris de la recherche, communiqué non relu en entier.")
SEDAILY = src('https://en.sedaily.com/finance/2026/11/04/startups-build-their-own-erp-with-ai-cutting-saas', 'Seoul Economic Daily',
              'Startups Build Their Own ERP With AI, Cutting SaaS Subscription Costs', '2026-11-04', 'primaire', "Article lu ; anecdotes, pas d'enquête.")

AJOUTS = {
    'SC-111': {
        'signals': [
            "2026-12-07 · Confirmé par un extrait du rapport : 32 % des 1 719 répondants (97 pays, enquête du 4 mai au 8 juin 2026) ont renoncé à acheter "
            "au moins un logiciel ou une fonction pour le construire avec des agents de programmation ; 41 % dans la tech, 39 % dans la santé, 38 % dans "
            "les services professionnels et l'énergie ; près de la moitié chez les entreprises les plus avancées, contre 31 % ailleurs (déclaré). "
            "— McKinsey, The state of AI in 2026 (25/08/2026) ; secteurs via Forkast",
            "2026-12-07 · Chine : les éditeurs d'ERP absorbent l'IA au lieu d'être remplacés. Kingdee annonce +189 % sur un an pour ses produits « IA native » "
            "(résultats semestriels 2026) ; Yonyou refait son ERP autour de 63 agents métier (BIP 6, mars 2026). — Kingdee (11/08/2026) ; Yonyou",
            "2026-12-07 · Corée, déclaré : des jeunes entreprises remplacent des abonnements (validation, notes de frais, fonctions d'ERP) par des outils "
            "faits avec l'IA ; l'une économise environ 12 millions de wons par an. Anecdotes, pas d'enquête. — Seoul Economic Daily (04/11/2026)",
        ],
        'counterevidence': [
            "2026-12-07 · La bascule a une borne : Gartner prévoit qu'au plus 30 % des fonctions des applications d'entreprise seront remplacées par de l'IA "
            "sur mesure d'ici 2030, et que 90 % des agents construits avant 2028 seront à refaire ; dans l'enquête McKinsey, seuls 37 % voient un effet "
            "de l'IA sur leur résultat. — Gartner, Predicts 2026: Intelligent Applications (résumé secondaire) ; McKinsey (25/08/2026)",
            "2026-12-07 · Construire de zéro reste plus dur que corriger : sur 186 logiciels complets à bâtir à partir d'une spécification, les 13 meilleurs "
            "modèles réussissent de 11,7 % à 67,7 % des cas. — E2E-SWE, arXiv 2609.38335 (29/09/2026)",
        ],
        'sources': [FORKAST, GARTNER, E2E, KINGDEE, SEDAILY],
    },
    'SC-146': {
        'signals': [
            "2026-12-07 · Écrire un logiciel entier devient mesurable : sur 186 logiciels complets à bâtir à partir d'une simple spécification (11 langages), "
            "le meilleur des 13 modèles testés en réussit 67,7 %. — E2E-SWE, arXiv 2609.38335 (29/09/2026)",
        ],
        'counterevidence': [
            "2026-12-07 · Faire vivre coûte plus que faire : à durée de tâche égale, chaque doublement du coût de cycle de vie (développer, faire tourner, "
            "contrôler cent fois) fait perdre environ 12 à 16 points de réussite aux modèles ; ce coût explique mieux la difficulté que la durée humaine "
            "(55 % contre 41 % de la variance). — METR, mise à jour du 20/11/2026 (annexe F)",
        ],
        'sources': [E2E, METR],
    },
}
TITRES = {'signals': ('Signaux à surveiller', 'Signals to watch'), 'counterevidence': ('Éléments contradictoires', 'Counterevidence')}


def page(f, aj):
    if not os.path.exists(f):
        return False
    h = open(f, encoding='utf-8').read(); h0 = h
    for champ, titres in TITRES.items():
        for t in titres:
            tag = '<h3>%s</h3>' % t
            if tag not in h:
                continue
            bloc = ''.join('<p>' + html.escape(v, quote=True) + '</p>' for v in aj[champ] if html.escape(v, quote=True) not in h)
            if not bloc:
                continue
            i = h.find(tag) + len(tag)
            fin = min([x for x in (h.find('<h3>', i), h.find('</div>', i), h.find('</section>', i)) if x >= 0])
            h = h[:fin] + bloc + h[fin:]
    if h != h0:
        open(f, 'w', encoding='utf-8').write(h)
    return h != h0


def main():
    data = json.load(open(P, encoding='utf-8'))
    E = {e['id']: e for e in data['entries']}
    avant = {k: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for k, e in E.items()}
    fait = []
    for sid, aj in AJOUTS.items():
        e = E[sid]
        if aj['signals'][0] in e['signals']:
            continue
        e['signals'] += aj['signals']; e['counterevidence'] += aj['counterevidence']
        urls = {s.get('url') for s in e.get('secondary_sources', [])}
        e.setdefault('secondary_sources', []).extend(s for s in aj['sources'] if s['url'] not in urls)
        e['changes'].append({'date': D, 'by': PAR, 'what': 'signals, counterevidence, secondary_sources (construire ou acheter)'})
        fait.append(sid)
    if fait:
        data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                                  'summary': "SC-111 et SC-146 : construire ou acheter, palier par palier (McKinsey confirmé, Gartner, E2E-SWE, METR coût de cycle de vie, "
                                             "Kingdee et Yonyou, startups coréennes). Aucune probabilité changée."})
        assert avant == {k: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for k, e in E.items()}
        txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        open(P, 'w', encoding='utf-8').write(txt)
        open(CAP + 'dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    pages = [rel + sid.lower() + '.html' for sid, aj in AJOUTS.items() for rel in ('scenarios/', 'en/scenarios/')
             if page(CAP + 'dist/' + rel + sid.lower() + '.html', aj)]
    print('fait :', fait, 'pages :', pages)


if __name__ == '__main__':
    main()
