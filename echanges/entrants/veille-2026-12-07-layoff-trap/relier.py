"""Article « The AI Layoff Trap » (Falk, UPenn ; Tsoukalas, Boston University), arXiv 2603.20617, déposé le 21/03/2026
(vu par Clément dans un reel Instagram de pragmaticcoder.ai, 07/12/2026). Résumé lu à la source primaire (arXiv) le 07/12/2026.
Relie à SC-019 (érosion de la demande) et SC-017 (revenu universel). Modèle théorique, prépublication non relue par des pairs,
aucune mesure. Aucune probabilité, aucun rang ni verdict changé (assertion). Idempotent. Copie de relier_mi6.py.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/veille-2026-12-07-layoff-trap/relier.py
"""
import html, json, os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
D = '2026-12-07'
PAR = "Claude (Anthropic), article transmis par Clément le 07/12/2026 (reel Instagram), par PR"


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': D, 'note': note}


ART = src('https://arxiv.org/abs/2603.20617', 'Brett Hemenway Falk (University of Pennsylvania) | Gerry Tsoukalas (Boston University)',
          'The AI Layoff Trap (arXiv 2603.20617)', '2026-03-21', 'primaire',
          "Résumé lu sur arXiv. Modèle de théorie des jeux, prépublication non relue par des pairs : mécanisme démontré dans le modèle, aucune mesure.")
REF = " — Falk et Tsoukalas, « The AI Layoff Trap » (arXiv, 21/03/2026, prépublication)"

AJOUTS = {
    'SC-019': {
        'signals': [
            "2026-12-07 · Mécanisme modélisé, non mesuré : chaque entreprise garde toute l'économie de l'automatisation mais ne subit qu'une part de la "
            "baisse de demande qu'elle crée, le reste tombant sur ses concurrents. Des entreprises rationnelles, même conscientes du risque, automatisent "
            "donc au-delà de l'optimum collectif (dilemme du prisonnier), au détriment des salariés et des actionnaires. Plus de concurrence et une IA "
            "plus productive aggravent l'excès. Seule une taxe sur l'automatisation (pigouvienne) rétablit l'optimum ; ajustement des salaires, libre "
            "entrée, transferts et actionnariat salarié n'y suffisent pas forcément." + REF,
        ],
        'counterevidence': [
            "2026-12-07 · Objection au même mécanisme : l'économie réalisée n'est pas perdue ; elle paie un fournisseur d'IA et peut financer embauches, "
            "investissement, baisses de prix ou dividendes, et le salarié remplacé peut retrouver un emploi. Aucune mesure ne montre encore que la demande "
            "perdue dépasse le gain, ni sur quelle durée. Les auteurs disent que l'effet peut survivre en équilibre général, mais dans leur modèle seulement."
            + REF,
        ],
        'sources': [ART],
    },
    'SC-017': {
        'signals': [],
        'counterevidence': [
            "2026-12-07 · Selon un modèle théorique (non mesuré), des transferts aux ménages ne suffisent pas forcément à arrêter la course à "
            "l'automatisation qui érode la demande ; seule une taxe sur l'automatisation corrige l'incitation à sa source. Le revenu universel traiterait "
            "les suites, pas la cause." + REF,
        ],
        'sources': [ART],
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
        if (aj['signals'] or aj['counterevidence'])[0] in e['signals'] + e['counterevidence']:
            continue
        e['signals'] += aj['signals']; e['counterevidence'] += aj['counterevidence']
        urls = {s.get('url') for s in e.get('secondary_sources', [])}
        e.setdefault('secondary_sources', []).extend(s for s in aj['sources'] if s['url'] not in urls)
        e['changes'].append({'date': D, 'by': PAR, 'what': 'signals, counterevidence, secondary_sources (The AI Layoff Trap, arXiv)'})
        fait.append(sid)
    if fait:
        data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                                  'summary': "SC-019, SC-017 : « The AI Layoff Trap » (Falk et Tsoukalas, arXiv, 21/03/2026). "
                                             "Modèle théorique, prépublication, rien de mesuré ; objection de la réinjection notée. Aucune probabilité changée."
                                  })
        assert avant == {k: (e.get('rank'), json.dumps(e.get('probability')), json.dumps(e.get('tracking'))) for k, e in E.items()}
        txt = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        open(P, 'w', encoding='utf-8').write(txt)
        open(CAP + 'bascule-ia/dist/data/scenarios.json', 'w', encoding='utf-8', newline='').write(txt.replace('\n', '\r\n'))
    pages = [rel + sid.lower() + '.html' for sid, aj in AJOUTS.items() for rel in ('scenarios/', 'en/scenarios/')
             if page(CAP + 'bascule-ia/dist/' + rel + sid.lower() + '.html', aj)]
    print('fait :', fait, 'pages :', pages)


if __name__ == '__main__':
    main()
