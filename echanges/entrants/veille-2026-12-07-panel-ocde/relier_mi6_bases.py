"""Sur quoi s'appuie l'« auto-amélioration récursive imminente » du discours de Blaise Metreweli, cheffe du MI6 (SIS), au Forum de Doha le 05/12/2026 (vu par Clément sur Reddit r/PauseAI, 07/12/2026).
Texte intégral lu à la source primaire (GOV.UK, API de contenu) le 07/12/2026. Copie de relier.py du même dossier.
Question de Clément (07/12/2026, 18 h 59) : sur quoi s'appuie-t-elle ? Le discours ne cite aucune étude ; bases probables lues : revue FRI (v2, 24/11/2026,\ndonnées au 20/11, qui cite les fiches système et politiques de sécurité d'OpenAI et Anthropic) et AISI (01/12/2026, cyber). Relie à SC-005 et SC-126. Aucune probabilité,
aucun rang ni verdict changé (assertion). Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/veille-2026-12-07-panel-ocde/relier_mi6_bases.py
"""
import html, json, os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
D = '2026-12-07'
PAR = "Claude (Anthropic), bases du discours du MI6, question de Clément du 07/12/2026, par PR"


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': D, 'note': note}


FRI = src('https://forecastingresearch.org/research/recursive-self-improvement', 'Simas Kučinskas, Nick Merrill, Josh Rosenberg (Forecasting Research Institute)',
          'How Close Is Recursive Self-Improvement? A Review of the Evidence (v2)', '2026-11-24', 'primaire',
          "Revue lue (données au 20/11/2026). Les déclarations d'OpenAI et d'Anthropic y sont citées avec page (fiche système GPT-6.2, fiche Mythos 5.2, "
          "S-1/A n° 2) ; ces documents n'ont pas été relus directement.")
AISI = src('https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date', 'AI Security Institute (Royaume-Uni)',
           'GPT-6 Astra and GPT-6.2 Astra solve Zero Energy, our hardest cyber range to date', '2026-12-01', 'primaire',
           "Billet lu : modèles testés sans leurs garde-fous cyber ; conçu avec le NCSC.")
REF = " — revue du Forecasting Research Institute (24/11/2026, données au 20/11)"

AJOUTS = {
    'SC-005': {
        'signals': [
            "2026-12-07 · Base probable du « imminent » du MI6, déclarée par les laboratoires eux-mêmes : le 10/11/2026, Anthropic dit avoir atteint son seuil "
            "d'« automatisation de la R&D en IA », sur la foi de ses prochains modèles (Mythos 5.2 seul ne l'atteint pas) ; OpenAI dit que GPT-6.2 Astra est son premier "
            "modèle publié à atteindre le niveau « élevé » d'auto-amélioration (le plus bas de ses deux niveaux)." + REF,
            "2026-12-07 · Mesuré de l'extérieur, mais sur des preuves en partie caviardées : selon METR (05/11/2026), Anthropic progresse environ deux fois plus vite "
            "qu'avant (1,3 à 3 fois), surtout grâce à son propre usage de l'IA. Déclaré : en août 2026, les salariés d'Anthropic estimaient la part de l'IA dans le travail "
            "de construction d'un modèle à 51 %, et attendaient 80 % fin 2027 (médiane)." + REF,
        ],
        'counterevidence': [
            "2026-12-07 · En novembre 2026, l'IA est un assistant de recherche très capable, mais les humains apportent encore l'essentiel du jugement de recherche, "
            "et les mesures publiques ne montrent pas d'accélération nette des capacités ; les seuils franchis sont définis par chaque laboratoire et reposent en partie "
            "sur des attentes. Anthropic écrit ne pas prévoir de laisser Claude concevoir seul ses successeurs sans supervision humaine réelle. Le discours du MI6 ne cite "
            "lui-même aucune étude." + REF,
        ],
        'sources': [FRI],
    },
    'SC-126': {
        'signals': [
            "2026-12-07 · Mesuré par l'État britannique, base probable des « failles découvertes par l'IA » du MI6 : deux modèles d'OpenAI (GPT-6 Astra, GPT-6.2 Astra) "
            "ont pris le contrôle, sans aide humaine et à chaque essai, du réseau simulé le plus sécurisé de l'AISI (conçu avec le NCSC, sans faille plantée) ; le modèle "
            "précédent (GPT-5.6 Sol) n'y arrivait jamais. Modèles testés sans leurs garde-fous cyber. — AI Security Institute (01/12/2026)",
        ],
        'counterevidence': [],
        'sources': [AISI],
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
        e['changes'].append({'date': D, 'by': PAR, 'what': 'signals, counterevidence, secondary_sources (bases du discours MI6)'})
        fait.append(sid)
    if fait:
        data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                                  'summary': "SC-005 et SC-126 : sur quoi s'appuie le discours du MI6 (seuils d'automatisation de la R&D déclarés par Anthropic et OpenAI, METR, "
                                             "revue FRI ; cyber range Zero Energy de l'AISI). Aucune probabilité changée."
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
