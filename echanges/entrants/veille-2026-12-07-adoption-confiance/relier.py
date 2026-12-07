"""Note de travail CAP « Adopter l'IA ne veut pas dire lui laisser la main » transmise par Clément le 07/12/2026 : deux chiffres neufs pour SC-138.
Pew (juin 2026) remplace la lecture « plateau » ; Arcep (Baromètre 2026) : 64 % vérifient. Copie de veille-2026-12-07-positifs/relier.py.
Aucune probabilité, aucun rang ni verdict changé (assertion). Idempotent.
Usage, depuis la racine de CAP : python3 -I bascule-ia/echanges/entrants/veille-2026-12-07-adoption-confiance/relier.py
"""
import html, json, os

CAP = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
P = CAP + 'docs/pro/bascule-ia/scenarios-top100.json'
D = '2026-12-07'
PAR = "Claude (Anthropic), note « adoption et confiance » transmise par Clément le 07/12/2026, par PR"


def src(url, author, title, date, reading, note):
    return {'url': url, 'author': author, 'title': title, 'date': date, 'reading': reading, 'consulted': D, 'note': note}


PEW = src('https://www.pewresearch.org/short-reads/2026/08/18/young-adults-in-the-us-are-increasingly-wary-of-ai/', 'Colleen McClain et Eugenie Park (Pew Research Center)',
          'Young adults in the U.S. are increasingly wary of AI, concerned it will take jobs', '2026-08-18', 'primaire',
          "Page lue : enquête du 22 au 28/06/2026, 3 488 adultes (American Trends Panel). Série « plus inquiets qu'enthousiastes » : 37, 38, 52, 51, 50, 52 % (2021-2026) ; 18-29 ans : 31, 29, 42, 39, 47, 55 %.")
ARCEP = src('https://www.arcep.fr/uploads/tx_gspublication/barometre-du-numerique-edition-2026_INFOGRAPHIE.pdf', 'Arcep, Arcom, CGE et ANCT (enquête CRÉDOC)',
            'Baromètre du numérique, édition 2026 (infographie)', '2026-02-09', 'primaire',
            "PDF lu : enquête du 5 au 21/06/2025, 4 145 personnes ; 48 % utilisent l'IA générative ; 64 % des utilisateurs vérifient souvent, voire toujours, les informations.")

AJOUTS = {
    'SC-138': {
        'signals': [
            "2026-12-07 · Mise à jour : le plateau de 2025 n'a pas duré. 52 % des Américains sont « plus inquiets qu'enthousiastes » en juin 2026 (50 % en 2025, 37 % en 2021), "
            "9 % seulement plus enthousiastes ; chez les 18-29 ans, la part passe de 31 % (2021) à 47 % (2025) puis 55 % (2026). Ancienne lecture (29/11) : « hausse puis plateau ». "
            "— Pew Research Center (18/08/2026, enquête du 22 au 28/06/2026)",
        ],
        'counterevidence': [
            "2026-12-07 · Nuance, France : la méfiance prend la forme de la vigilance plutôt que du rejet. 48 % de la population utilise l'IA générative, et 64 % des "
            "utilisateurs vérifient souvent, voire toujours, ses informations (juin 2025). — Arcep, Baromètre du numérique, édition 2026",
        ],
        'sources': [PEW, ARCEP],
    },
}
VIDE = '<p class="fnote">Non renseignés. Cette absence ne confirme pas le scénario.</p>'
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
            if h.startswith(VIDE, i):
                h = h[:i] + h[i + len(VIDE):]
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
        e['changes'].append({'date': D, 'by': PAR, 'what': 'signals, counterevidence, secondary_sources (Pew juin 2026, Arcep Baromètre 2026)'})
        fait.append(sid)
    if fait:
        data['changelog'].append({'date': D, 'version': data.get('schema_version'), 'by': PAR,
                                  'summary': "SC-138 : Pew juin 2026 (52 %, 55 % chez les 18-29 ans ; la lecture « plateau » est remplacée) et Arcep Baromètre 2026 (64 % des utilisateurs vérifient). Aucune probabilité changée."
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
